import dgram from "node:dgram";
import dns from "node:dns/promises";
import os from "node:os";
import express, { Express, Request, Response, NextFunction } from "express";

const HOST: string = "0.0.0.0";
const PORT: number = 3000;

/** Find the outbound IPv4 address, falling back to hostname resolution. */
export async function getHostIp(): Promise<string> {
  const socket: dgram.Socket = dgram.createSocket("udp4");
  try {
    return await new Promise<string>((resolve, reject) => {
      socket.once("error", reject);
      socket.connect(80, "8.8.8.8", () => resolve(socket.address().address));
    });
  } catch {
    return (await dns.lookup(os.hostname(), { family: 4 })).address;
  } finally {
    socket.close();
  }
}

/** Create the HTTP application with its IP address provider. */
export function createApp(ipProvider: () => Promise<string> = getHostIp): Express {
  const app: Express = express();
  app.get("/favicon.ico", (_req: Request, res: Response): void => { res.sendStatus(204); });
  app.get("/", (_req: Request, res: Response, next: NextFunction): void => {
    ipProvider().then((ip: string) => res.json({ message: "Hello, Uday!", host_ip: ip })).catch(next);
  });
  return app;
}

if (require.main === module) {
  getHostIp().then((ip: string): void => {
    createApp().listen(PORT, HOST, (): void => console.log(`You are running on HOST: ${ip}:${PORT}`));
  }).catch((error: unknown): void => {
    console.error("Failed to determine host IP:", error);
    process.exitCode = 1;
  });
}
