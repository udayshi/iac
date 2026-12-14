import assert from "node:assert/strict";
import { AddressInfo } from "node:net";
import { once } from "node:events";
import { test } from "node:test";
import { createApp } from "./main";

test("returns the greeting and host IP, and suppresses the favicon", async (): Promise<void> => {
  const server = createApp(async (): Promise<string> => "192.0.2.1").listen(0, "127.0.0.1");
  try {
    await once(server, "listening");
    const url: string = `http://127.0.0.1:${(server.address() as AddressInfo).port}`;
    const response: globalThis.Response = await fetch(url);
    assert.equal(response.status, 200);
    assert.deepEqual(await response.json(), { message: "Hello, Uday!", host_ip: "192.0.2.1" });
    const favicon: globalThis.Response = await fetch(`${url}/favicon.ico`);
    assert.equal(favicon.status, 204);
    assert.equal(await favicon.text(), "");
    //assert.equal(false, true)
  } finally {
    server.close();
  }
});

test("returns an error when IP lookup fails", async (): Promise<void> => {
  const server = createApp(async (): Promise<string> => { throw new Error("lookup failed"); }).listen(0, "127.0.0.1");
  try {
    await once(server, "listening");
    const port: number = (server.address() as AddressInfo).port;
    assert.equal((await fetch(`http://127.0.0.1:${port}/`)).status, 500);
  } finally {
    server.close();
  }
});
