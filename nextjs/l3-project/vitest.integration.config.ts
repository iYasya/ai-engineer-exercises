import { defineConfig, mergeConfig } from "vitest/config";
import base from "./vitest.config";

// Needs a running PostgreSQL (`DATABASE_URL`); deselected from the default `npm test`.
export default mergeConfig(
  base,
  defineConfig({
    test: { include: ["tests/**/*.integration.test.ts"], exclude: ["node_modules/**"] },
  }),
);
