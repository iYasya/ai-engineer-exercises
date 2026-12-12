import { describe, it } from "vitest";

describe("service token", () => {
  it.skip("signs a token with sub, tenant, aud, iss and exp = iat + ttl", () => {});
  it.skip("verifies a token it signed and returns the claims", () => {});
  it.skip("rejects a missing token", () => {});
  it.skip("rejects a token signed with another secret", () => {});
  it.skip("rejects an expired token", () => {});
  it.skip("rejects a token minted for another audience", () => {});
  it.skip("rejects a token without a tenant claim", () => {});
});

describe("tenant isolation", () => {
  it.skip("assertSameTenant accepts the owning tenant", () => {});
  it.skip("assertSameTenant throws tenant_mismatch for another tenant", () => {});
});
