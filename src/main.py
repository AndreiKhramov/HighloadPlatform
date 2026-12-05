from fastapi import FastAPI

from src.logging_config import AppLogger

app = FastAPI(title="Andrey Project")


@app.get("/healthcheck")
def healthcheck():
    logger = AppLogger.get_logger(__name__)
    logger.info("Что-то делаем")
    return {"status": "ok"}
