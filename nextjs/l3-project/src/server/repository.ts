import type { DocumentRecord } from "./documents";

/**
 * Metadata store. The real one is PostgreSQL (`postgres.ts`); tests use `InMemoryDocumentRepository`.
 * Every method takes the owner id: a document of another owner is simply "not found".
 */
export interface DocumentRepository {
  /** Newest first. */
  listByOwner(ownerId: string): Promise<DocumentRecord[]>;
  /** `null` when the document does not exist or belongs to someone else. */
  findOwned(ownerId: string, id: string): Promise<DocumentRecord | null>;
  insert(record: Omit<DocumentRecord, "id" | "createdAt">): Promise<DocumentRecord>;
  /** Returns whether a row was deleted. */
  deleteOwned(ownerId: string, id: string): Promise<boolean>;
}

/** Test infrastructure, already working. */
export class InMemoryDocumentRepository implements DocumentRepository {
  private readonly rows: DocumentRecord[] = [];
  private nextId = 1;

  async listByOwner(ownerId: string): Promise<DocumentRecord[]> {
    return this.rows
      .filter((r) => r.ownerId === ownerId)
      .sort((a, b) => b.createdAt.getTime() - a.createdAt.getTime() || Number(b.id) - Number(a.id));
  }

  async findOwned(ownerId: string, id: string): Promise<DocumentRecord | null> {
    return this.rows.find((r) => r.id === id && r.ownerId === ownerId) ?? null;
  }

  async insert(record: Omit<DocumentRecord, "id" | "createdAt">): Promise<DocumentRecord> {
    const row: DocumentRecord = { ...record, id: String(this.nextId++), createdAt: new Date() };
    this.rows.push(row);
    return row;
  }

  async deleteOwned(ownerId: string, id: string): Promise<boolean> {
    const i = this.rows.findIndex((r) => r.id === id && r.ownerId === ownerId);
    if (i < 0) return false;
    this.rows.splice(i, 1);
    return true;
  }
}
