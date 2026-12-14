# uv-py

A small FastAPI application that returns a greeting and the host IP address.

## Setup and run

Install Python 3.11 or newer and [uv](https://docs.astral.sh/uv/), then run:

```sh
uv sync --locked
uv run python main.py
```

The application listens on port 8000. Visit http://localhost:8000/.

## Docker

```sh
docker build -t uv-py .
docker run --rm -p 8000:8000 uv-py
```

## Tests

There is no automated test suite yet. To smoke-test a running application, run:

```sh
curl http://localhost:8000/
```
