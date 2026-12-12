import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    include: ["tests/**/*.test.ts"],
    // Tests that need the real stack (Compose, S3-compatible storage) are named *.integration.test.ts;
    // run them with `INTEGRATION=1 npx vitest run`.
    exclude: process.env.INTEGRATION
      ? ["node_modules/**"]
      : ["tests/**/*.integration.test.ts", "node_modules/**"],
  },
});
