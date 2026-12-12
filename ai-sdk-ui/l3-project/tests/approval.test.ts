/** Test plan (project point 3): drive `streamText` with a `scriptedModel` that proposes a mutating tool. */
import { describe, it } from "vitest";
import { TODO } from "./helpers";

describe("confirmation of actions that change data", () => {
  it.skip("a mutating tool call stops at approval-requested and does not execute", () => {
    throw new Error(TODO);
  });

  it.skip("read-only tools run without approval", () => {
    throw new Error(TODO);
  });

  it.skip("an approved call executes once and its result goes back to the model", () => {
    throw new Error(TODO);
  });

  it.skip("a denied call never executes and the model is told it was denied", () => {
    throw new Error(TODO);
  });

  it.skip("execute re-checks permissions even after approval", () => {
    throw new Error(TODO);
  });

  it.skip("an approval forged in the browser is rejected (signature or unknown id)", () => {
    throw new Error(TODO);
  });

  it.skip("approvalSecret throws when the secret is missing", () => {
    throw new Error(TODO);
  });

  it.skip("FakeOpsData shows no email sent and no order cancelled without approval", () => {
    throw new Error(TODO);
  });
});
