import logging

from fastapi import FastAPI, HTTPException


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)
logger = logging.getLogger("opstronic-test-app")

app = FastAPI(title="OpsTronic Faulty Test App")


@app.get("/")
def health_check():
    logger.info("Health check requested")
    return {
        "status": "running",
        "message": "This intentionally faulty test app is ready. Visit /boom to trigger an error.",
    }


@app.get("/boom")
def boom():
    logger.error("Intentional failure triggered at /boom")
    logger.error("This runtime exception is expected. Use it to test OpsTronic monitoring.")
    raise RuntimeError("BOOM: intentional runtime exception for OpsTronic testing")


@app.get("/handled-error")
def handled_error():
    logger.error("Intentional handled 500 triggered at /handled-error")
    raise HTTPException(
        status_code=500,
        detail="Intentional handled 500 response for OpsTronic testing",
    )
