# ts-express

A TypeScript Express version of the `uv-py` service. It returns a greeting and the host's outbound IPv4 address.

## Setup and run

Install Node.js 20 or newer and npm, then run:

```sh
npm ci
npm run build
npm start
```

Visit http://localhost:8000/. The favicon endpoint returns HTTP 204.

## Tests

```sh
npm test
```

## Docker

```sh
docker build -t alpine:ts-express .
docker run --rm -p 8000:8000 alpine:ts-express
```

From the project root, `docker compose up --build web-ts` serves it on host port 8001.
