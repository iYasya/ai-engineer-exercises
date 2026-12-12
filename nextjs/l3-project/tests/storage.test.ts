import { describe, it } from "vitest";

// Use a fresh temporary directory per test (`fs.mkdtemp` under `os.tmpdir()`).
describe("LocalDiskFileStorage", () => {
  it.skip("put then get returns the same bytes", () => {});
  it.skip("get of an unknown key returns null and delete of it is a no-op", () => {});
  it.skip("rejects a key that would escape rootDir", () => {});
});
