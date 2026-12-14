import socket
from contextlib import asynccontextmanager
from fastapi import FastAPI,Response
import uvicorn

HOST = "0.0.0.0"
PORT = 3000


def get_host_ip() -> str:
    # Connects a UDP socket to determine the active outbound network interface IP
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
        except Exception:
            # Fallback to hostname resolution
            return socket.gethostbyname(socket.gethostname())


@asynccontextmanager
async def lifespan(app: FastAPI):
    current_ip = get_host_ip()
    print(f"You are running on HOST: {current_ip}:{PORT}")
    yield


app = FastAPI(lifespan=lifespan)

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return Response(status_code=204)

@app.get("/")
def read_root():
    return {
        "message": "Hello, Uday!",
        "host_ip": get_host_ip(),
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host=HOST, port=PORT, reload=True)
