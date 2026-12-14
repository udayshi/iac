FROM alpine:latest

RUN apk add --no-cache nodejs npm
WORKDIR /app

COPY package.json package-lock.json tsconfig.json ./
RUN npm ci
COPY main.ts main.test.ts ./
RUN npm test && npm prune --omit=dev && rm -f dist/main.test.js

RUN mkdir -p /home/appuser \
    && chown -R 10001:10001 /app /home/appuser \
    && chmod 0000 /tmp \
    && rm -rf /sbin/apk /etc/apk /lib/apk /usr/share/apk /var/cache/apk \
    /usr/sbin/adduser /usr/sbin/addgroup /usr/sbin/deluser /usr/sbin/delgroup

ENV HOME=/home/appuser \
    USER=appuser
USER 10001:10001
EXPOSE 8000
ENTRYPOINT ["node", "dist/main.js"]
