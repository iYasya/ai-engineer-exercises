import { defineConfig } from "@playwright/test";

// TODO: set `webServer` to start the fake model server (`startFakeBackendServer` in
// e2e/fake-backend-server.ts) and the Next.js app with `BACKEND_URL` pointing at it.
export default defineConfig({
  testDir: "e2e",
  use: { baseURL: process.env.BASE_URL ?? "http://localhost:8080" },
});
