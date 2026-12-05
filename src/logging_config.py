# import logging
# import os
# from dotenv import load_dotenv
#
# load_dotenv()
#
# from pygelf import GelfTcpHandler
#
# logging.basicConfig(
#     level=os.getenv("LOG_LEVEL", "INFO"),
#     format="%(asctime)s | %(levelname)s | %(message)s",
# )
#
# logger = logging.getLogger("app")
#
# if os.getenv("GRAYLOG_ENABLED", "true").lower() == "true":
#     logger.addHandler(
#         GelfTcpHandler(
#             host=os.getenv("GRAYLOG_HOST", "graylog"),
#             port=int(os.getenv("GRAYLOG_PORT", "12201")),
#             include_extra_fields=True,
#         )
#     )

import os
import logging
from pygelf import GelfTcpHandler
from dotenv import load_dotenv

load_dotenv()

class AppLogger:
    _initialized = False

    @classmethod
    def setup(cls) -> None:
        if cls._initialized:
            return

        log_level_name = os.getenv("LOG_LEVEL", "INFO").upper()
        level = getattr(logging, log_level_name, logging.INFO)

        graylog_enabled = (
            os.getenv("GRAYLOG_ENABLED", "true").lower() == "true"
        )

        logger = logging.getLogger()
        logger.setLevel(level)

        formatter = logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
        )

        if graylog_enabled:
            host = os.getenv("GRAYLOG_HOST", "graylog")
            port = int(os.getenv("GRAYLOG_PORT", "12201"))

            handler = GelfTcpHandler(
                host=host,
                port=port,
                include_extra_fields=True,
            )
            handler.setLevel(level)
            handler.setFormatter(formatter)
            logger.addHandler(handler)

        cls._initialized = True

    @staticmethod
    def get_logger(name: str):
        return logging.getLogger(name)