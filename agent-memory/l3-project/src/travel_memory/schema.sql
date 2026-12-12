-- TODO: finish the schema; `db.apply_schema` runs this file. Needs `CREATE EXTENSION vector`.
-- Every table carries `user_id`, and every query in the code filters by it.

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS messages (
    user_id   text   NOT NULL,
    thread_id text   NOT NULL,
    seq       int    NOT NULL,
    role      text   NOT NULL,
    content   jsonb  NOT NULL,
    tokens    int    NOT NULL,
    tool_name text,
    PRIMARY KEY (user_id, thread_id, seq)
);

-- TODO: memories (user_id, key, value, kind, importance, source_thread_id, updated_at,
--       embedding vector(64)), a UNIQUE (user_id, key) for the upsert, and a vector index.
