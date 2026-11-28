import logging
import os

from pygelf import GelfTcpHandler

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger("app")

if os.getenv("GRAYLOG_ENABLED", "true").lower() == "true":
    logger.addHandler(
        GelfTcpHandler(
            host=os.getenv("GRAYLOG_HOST", "graylog"),
            port=int(os.getenv("GRAYLOG_PORT", "12201")),
            include_extra_fields=True,
        )
    )
