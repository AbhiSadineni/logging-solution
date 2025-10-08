from typing import Any, Dict, Optional, Union, List, AsyncIterator
from fastapi import FastAPI, Request
from fastapi.responses import Response, StreamingResponse
import logging, time, json

app = FastAPI()

logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s | %(message)s",
    handlers=[
        logging.FileHandler("/app/logs/app.log"),
        logging.StreamHandler()  # Also keep console output
    ]
)
logger = logging.getLogger("myapp")

# built into starlette
@app.middleware("http")
async def log_requests(request: Request, call_next: Any) -> Response:
    start: float = time.time()

    body: Optional[Union[Dict[str, Any], List[Any], str]] = None
    try:
        body = await request.json()
    except Exception:
        pass

    response: Response = await call_next(request)
    duration_ms: float = round((time.time() - start) * 1000, 2)

    log_data: Dict[str, Any] = {
        "method": request.method,
        "path": request.url.path,
        "status_code": response.status_code,
        "duration_ms": duration_ms,
        "request_body": body,
    }

    # Read and reattach response body if possible
    if isinstance(response, StreamingResponse) and hasattr(response, "body_iterator"):
        try:
            # body_iterator may be AsyncIterator[bytes] or Iterator[bytes]
            chunks: list[bytes] = [chunk async for chunk in response.body_iterator]  # type: ignore
            body_bytes: bytes = b"".join(chunks)
            async def async_body_iterator() -> AsyncIterator[bytes]:
                yield body_bytes
            response.body_iterator = async_body_iterator()  
            try:
                log_data["response_body"] = json.loads(body_bytes.decode())
            except Exception:
                log_data["response_body"] = body_bytes.decode(errors="ignore")
        except Exception:
            pass

    logger.info(json.dumps(log_data))
    return response


# Example route
@app.post("/predict")
async def predict(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {"ok": True, "input": payload}

@app.post("/hello")
def hello() -> Dict[str, Any]:
    return {"ok": True, "message": "Hello, World!"}