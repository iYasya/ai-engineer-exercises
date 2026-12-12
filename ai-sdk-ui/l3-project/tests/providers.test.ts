/** Test plan (project point 4): provider chosen by config, usage and cost per message. */
import { describe, it } from "vitest";
import { TODO } from "./helpers";

describe("provider config, usage and cost", () => {
  it.skip("loadProviderConfig reads provider, model and prices from the environment", () => {
    throw new Error(TODO);
  });

  it.skip("a missing or unknown provider throws a clear error", () => {
    throw new Error(TODO);
  });

  it.skip("resolveModel returns a model for each supported provider without calling the network", () => {
    throw new Error(TODO);
  });

  it.skip("toMessageUsage computes cost in micro-dollars from the explicit prices", () => {
    throw new Error(TODO);
  });

  it.skip("undefined token counts do not produce NaN", () => {
    throw new Error(TODO);
  });

  it.skip("usage and cost are stored for every finished assistant message", () => {
    throw new Error(TODO);
  });

  it.skip("switching the provider config changes no UI-facing code or message shape", () => {
    throw new Error(TODO);
  });
});
