/** File bytes live outside the table (disk, a volume or object storage). */
export interface FileStorage {
  put(key: string, bytes: Uint8Array): Promise<void>;
  /** `null` when the key is unknown. */
  get(key: string): Promise<Uint8Array | null>;
  delete(key: string): Promise<void>;
}

/** Test infrastructure, already working. */
export class InMemoryFileStorage implements FileStorage {
  readonly files = new Map<string, Uint8Array>();

  async put(key: string, bytes: Uint8Array): Promise<void> {
    this.files.set(key, bytes);
  }
  async get(key: string): Promise<Uint8Array | null> {
    return this.files.get(key) ?? null;
  }
  async delete(key: string): Promise<void> {
    this.files.delete(key);
  }
}

/**
 * Production `FileStorage` on a local directory (a Docker volume in the container).
 * Keys come from the server, but still map them safely: a key that would resolve outside `rootDir`
 * (`..`, absolute paths) is rejected. `get` of a missing file returns `null`; `delete` of a missing
 * file is a no-op. Server-only (uses `node:fs`); swap it for an object-storage adapter if you prefer.
 */
export class LocalDiskFileStorage implements FileStorage {
  constructor(readonly rootDir: string) {}

  put(_key: string, _bytes: Uint8Array): Promise<void> {
    throw new Error("not implemented");
  }
  get(_key: string): Promise<Uint8Array | null> {
    throw new Error("not implemented");
  }
  delete(_key: string): Promise<void> {
    throw new Error("not implemented");
  }
}
