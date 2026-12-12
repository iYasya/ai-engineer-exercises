-- Skeleton schema, mounted into PostgreSQL by docker-compose.yml.

CREATE TABLE documents (
    id         uuid PRIMARY KEY,
    filename   text NOT NULL,
    content    bytea NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
    -- TODO: status, parsed text, summary, embeddings
);

CREATE TABLE outbox (
    id         bigserial PRIMARY KEY,
    event_id   uuid NOT NULL UNIQUE,
    payload    jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now(),
    sent_at    timestamptz
    -- TODO: partial index on unsent rows
);

CREATE TABLE processed_events (
    consumer text NOT NULL,
    event_id uuid NOT NULL,
    PRIMARY KEY (consumer, event_id)  -- the unique constraint the consumers rely on
);
