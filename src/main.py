from fastapi import FastAPI

from src.logging_config import logger

app = FastAPI(title="Andrey Project")


@app.get("/healthcheck")
def healthcheck():
    logger.info("healthcheck competed")
    return {"status": "ok"}
