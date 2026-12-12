import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    include: ["tests/**/*.test.ts"],
    // Tests that need a running backend are named *.live.test.ts; run them with `LIVE=1 npm test`.
    exclude: process.env.LIVE ? ["node_modules/**"] : ["tests/**/*.live.test.ts", "node_modules/**"],
  },
});
