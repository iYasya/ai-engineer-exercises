import { defineConfig } from "vitest/config";

// `npm test` runs the offline plan only. `integration` needs PostgreSQL, `live` calls a real
// model: run them with `npm run test:integration` and `npm run test:live`.
const suite = process.env.SUITE ?? "default";
const include: Record<string, string[]> = {
  default: ["tests/*.test.ts"],
  integration: ["tests/integration/**/*.test.ts"],
  live: ["tests/live/**/*.test.ts"],
};

export default defineConfig({
  test: { include: include[suite] ?? include["default"] },
});
