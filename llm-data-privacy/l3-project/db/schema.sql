-- Skeleton. Metadata stays after retention; content lives in a separate table partitioned by
-- month, so retention drops whole content partitions with DROP TABLE instead of a mass DELETE.
-- TODO: indexes on user_id, and a helper that creates next month's content partition.
CREATE TABLE conversation_metadata (
    conversation_id text PRIMARY KEY,
    user_id         text NOT NULL,
    created_at      timestamptz NOT NULL,
    tokens          integer NOT NULL,
    cost            numeric NOT NULL,
    prompt_version  text NOT NULL
);

CREATE TABLE conversation_contents (
    conversation_id text NOT NULL,
    user_id         text NOT NULL,
    created_at      timestamptz NOT NULL,
    content         text NOT NULL,
    PRIMARY KEY (conversation_id, created_at)
) PARTITION BY RANGE (created_at);

-- CREATE TABLE conversation_contents_2026_01 PARTITION OF conversation_contents
--     FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');

-- Erasure targets beside the conversations (see `PgVectorIndex` and `AnthropicFileStorage`).
-- TODO: set the vector dimension to your embedding model's.
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE ticket_embeddings (
    id        text PRIMARY KEY,
    user_id   text NOT NULL,
    chunk     text NOT NULL,
    embedding vector(1024) NOT NULL
);

-- Files uploaded to the provider (Files API) per user: the API itself cannot list by user.
CREATE TABLE provider_files (
    file_id text PRIMARY KEY,
    user_id text NOT NULL
);
