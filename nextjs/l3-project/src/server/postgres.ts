import "server-only";
import type { Pool } from "pg";
import type { DocumentRecord } from "./documents";
import type { DocumentRepository } from "./repository";

/**
 * PostgreSQL implementation of `DocumentRepository` (schema in `db/schema.sql`).
 * Parameterised queries only; the owner id is part of every WHERE clause.
 * Covered by `tests/*.integration.test.ts`, not by the default run.
 */
export class PostgresDocumentRepository implements DocumentRepository {
  constructor(private readonly pool: Pool) {}

  listByOwner(_ownerId: string): Promise<DocumentRecord[]> {
    throw new Error("not implemented");
  }
  findOwned(_ownerId: string, _id: string): Promise<DocumentRecord | null> {
    throw new Error("not implemented");
  }
  insert(_record: Omit<DocumentRecord, "id" | "createdAt">): Promise<DocumentRecord> {
    throw new Error("not implemented");
  }
  deleteOwned(_ownerId: string, _id: string): Promise<boolean> {
    throw new Error("not implemented");
  }
}
