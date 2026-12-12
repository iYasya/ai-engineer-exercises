-- TODO: predictions table with a unique key (entity_id, score_date) so the upsert is idempotent,
-- plus model_version and scored_at columns.
CREATE TABLE IF NOT EXISTS predictions (
    -- TODO
);
