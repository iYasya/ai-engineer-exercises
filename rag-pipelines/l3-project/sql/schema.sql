-- TODO: apply with psql or from the store's `init_schema`. Decide the embedding dimension
-- (it must match the embedder) and the index type (HNSW vs IVFFlat) and justify it.
CREATE EXTENSION IF NOT EXISTS vector;

-- TODO: documents(doc_id PK, title, link, content_hash, acl_groups text[], indexed_at)
-- TODO: chunks(chunk_id PK, doc_id FK ON DELETE CASCADE, ord, text, section, page, link,
--              embedding vector(N)) + an ANN index on embedding
