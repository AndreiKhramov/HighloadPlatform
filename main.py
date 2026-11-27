from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from pygelf import GelfTcpHandler
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()
logger.addHandler(GelfTcpHandler(host='127.0.0.1', port=12201))



app = FastAPI()


@app.get("/")
def read_root():
    logger.info("It's me")
    html_content = "Запрос"
    return HTMLResponse(content=html_content)
