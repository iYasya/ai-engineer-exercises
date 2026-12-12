"""Create the vector extension, the chunks table and the HNSW index.

TODO:
- revision / down_revision identifiers;
- upgrade(): `CREATE EXTENSION IF NOT EXISTS vector`, the `chunks` table (id uuid, tenant_id,
  doc_type, content, embedding vector(1536)), a B-tree on (tenant_id, doc_type);
- the HNSW index with `vector_cosine_ops`, created with `CREATE INDEX CONCURRENTLY`, which cannot
  run inside a transaction: wrap it in `with op.get_context().autocommit_block():`;
- downgrade(): drop the index, the table; leave the extension alone.
"""
