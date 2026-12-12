import { describe, it } from "vitest";

// Needs `docker compose -f deploy/docker-compose.yml up` and INTEGRATION=1.
describe("compose stack", () => {
  it.skip("tokens arrive gradually through nginx, not in one piece", () => {});
  it.skip("a file uploaded with a presigned URL reaches S3-compatible storage and gets indexed", () => {});
});
