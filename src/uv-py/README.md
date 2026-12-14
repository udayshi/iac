# uv-py

A small FastAPI application that returns a greeting and the host IP address.

## Setup and run

Install Python 3.11 or newer and [uv](https://docs.astral.sh/uv/), then run:

```sh
uv sync --locked
uv run python main.py
```

The application listens on port 3000. Visit http://localhost:3000/.

## Docker

```sh
docker build -t uv-py .
docker run --rm -p 3000:3000 uv-py
```

## Tests

Run the automated tests from this directory:

```sh
uv run pytest -v
```
