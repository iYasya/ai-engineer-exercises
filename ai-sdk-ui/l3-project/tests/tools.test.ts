/** Test plan (project point 2): at least four tools with Zod schemas. Call tool `execute` functions directly with `FakeOpsData`. */
import { describe, it } from "vitest";
import { TODO } from "./helpers";

describe("tools: schemas, permissions, rendering inputs", () => {
  it.skip("there are at least four tools, two of them in MUTATING_TOOLS, each with an inputSchema", () => {
    throw new Error(TODO);
  });

  it.skip("invalid tool input is rejected by the schema before execute runs", () => {
    throw new Error(TODO);
  });

  it.skip("searchDocs returns matching snippets from the data layer", () => {
    throw new Error(TODO);
  });

  it.skip("showOrders returns serializable order rows filtered by status", () => {
    throw new Error(TODO);
  });

  it.skip("a viewer cannot use a tool that needs operator rights", () => {
    throw new Error(TODO);
  });

  it.skip("tools take the actor from the session, never from the model's input", () => {
    throw new Error(TODO);
  });

  it.skip("an unknown order id comes back as a tool error, not a crash", () => {
    throw new Error(TODO);
  });

  it.skip("can() denies unknown actions and unknown roles", () => {
    throw new Error(TODO);
  });
});
