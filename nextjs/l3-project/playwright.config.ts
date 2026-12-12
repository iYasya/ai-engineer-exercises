import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./e2e",
  // TODO: webServer that starts the standalone build against a throwaway PostgreSQL.
  use: { baseURL: process.env.BASE_URL ?? "http://localhost:3000" },
});
