from hivemind_bus_client import HiveMessageBusClient
from hivemind_bus_client.identity import NodeIdentity
from ovos_bus_client.message import Message
from ovos_plugin_manager.templates.language import LanguageDetector, LanguageTranslator
from ovos_plugin_manager.templates.solvers import QuestionSolver
from ovos_utils.log import LOG
from threading import Event
from typing import Optional


class HiveMindSolver(QuestionSolver):
    def __init__(self, config=None,
                 translator: Optional[LanguageTranslator] = None,
                 detector: Optional[LanguageDetector] = None,
                 priority: int = 70,
                 enable_tx: bool = False,
                 enable_cache: bool = False,
                 internal_lang: Optional[str] = None):
        super().__init__(config=config, translator=translator,
                         detector=detector, priority=priority,
                         enable_tx=enable_tx, enable_cache=enable_cache,
                         internal_lang=internal_lang)
        self.hm = None
        self._response = Event()
        self._responses = []
        if self.config.get("autoconnect"):
            self.connect()
        self._extend_timeout = False

    def bind(self, hm: HiveMessageBusClient):
        """if you want to re-use a open connection"""
        self.hm = hm

    def connect(self):
        """assume identity set beforehand, eg via
        `hivemind-client --app ovos-solver-hivemind-plugin set-identity`

        Keepalive websocket pings are enabled by default (10s interval / 5s
        timeout) so the connection survives gaps between queries. Hub
        implementations commonly drop idle clients ~15s after the last pong,
        so these defaults are set safely under that window. Set
        `websocket_ping_interval` to `0` in the config to disable keepalive
        (`None` does not disable it — the client resolves `None` back to its
        own default interval).
        """
        useragent = self.config.get("useragent", "ovos-hivemind-solver")
        ping_interval = self.config.get("websocket_ping_interval", 10)
        ping_timeout = self.config.get("websocket_ping_timeout", 5)
        identity = NodeIdentity(app_name="ovos-solver-hivemind-plugin")
        try:
            self.hm = HiveMessageBusClient(useragent=useragent,
                                            identity=identity,
                                            websocket_ping_interval=ping_interval,
                                            websocket_ping_timeout=ping_timeout)
        except TypeError as e:
            # only swallow the pre-keepalive-kwargs constructor signature;
            # a TypeError from a bad config value must propagate.
            # substring is CPython's stable "unexpected keyword argument"
            # wording (not locale-dependent); chosen over inspect.signature
            # so the check runs on the actual raised error, not a prediction
            # of what the constructor accepts
            if "unexpected keyword argument" not in str(e):
                raise
            LOG.warning("installed hivemind_bus_client does not support "
                        "websocket keepalive kwargs, connection may be "
                        "dropped by the hub during idle periods; "
                        "please upgrade hivemind_bus_client")
            self.hm = HiveMessageBusClient(useragent=useragent, identity=identity)
        self.hm.connect(site_id=self.config.get("site_id"))
        self.hm.on_mycroft("speak", self._receive_answer)
        self.hm.on_mycroft("ovos.utterance.handled", self._end_of_response)

    def _end_of_response(self, message):
        self._response.set()
        self._extend_timeout = False

    def _receive_answer(self, message):
        utt = message.data["utterance"]
        self._responses.append(utt)
        self._extend_timeout = True

    # abstract Solver methods
    def get_data(self, query, context=None):
        return {"answer": self.get_spoken_answer(query, context)}

    def get_spoken_answer(self, query, context=None, timeout=5):
        if self.hm is None:
            LOG.error("not connected to HiveMind")
            return
        self._response.clear()
        self._responses = []
        self._extend_timeout = False
        context = context or {}
        msg_context = {}
        if "session" in context:
            lang = context["session"].get("lang") or context.get("lang") or \
                self.config.get("lang", "en-us")
            msg_context["session"] = context["session"]
        else:
            lang = context.get("lang") or self.config.get("lang", "en-us")
        mycroft_msg = Message("recognizer_loop:utterance",
                              {"utterances": [query], "lang": lang},
                              msg_context)
        self.hm.emit_mycroft(mycroft_msg)
        self._response.wait(timeout=timeout)
        while self._extend_timeout:
            LOG.debug("waiting for end of intent handling...")
            self._extend_timeout = False
            self._response.wait(timeout=5)
        if self._responses:
            # merge multiple speak messages into one
            return "\n".join(self._responses)
        return None  # let next solver attempt


if __name__ == "__main__":
    cfg = {
        "autoconnect": True
    }
    bot = HiveMindSolver(config=cfg)
    print(bot.spoken_answer("what is the speed of light?"))
