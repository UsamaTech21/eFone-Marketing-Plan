-- ============================================================
--  Soft delete (Recycle Bin) — add deleted_at to editable tables
--  Run once in Supabase SQL Editor (safe to re-run)
-- ============================================================

-- Tasks
ALTER TABLE tasks ADD COLUMN IF NOT EXISTS deleted_at TIMESTAMPTZ;
CREATE INDEX IF NOT EXISTS tasks_deleted_idx ON tasks(deleted_at) WHERE deleted_at IS NOT NULL;

-- Keyword bank
ALTER TABLE marketing_keywords ADD COLUMN IF NOT EXISTS deleted_at TIMESTAMPTZ;
CREATE INDEX IF NOT EXISTS marketing_keywords_deleted_idx ON marketing_keywords(deleted_at) WHERE deleted_at IS NOT NULL;

-- Costing line items
ALTER TABLE costing_items ADD COLUMN IF NOT EXISTS deleted_at TIMESTAMPTZ;
CREATE INDEX IF NOT EXISTS costing_items_deleted_idx ON costing_items(deleted_at) WHERE deleted_at IS NOT NULL;

-- Verify:
-- SELECT 'tasks' AS t, count(*) FILTER (WHERE deleted_at IS NULL) AS active, count(*) FILTER (WHERE deleted_at IS NOT NULL) AS recycled FROM tasks
-- UNION ALL
-- SELECT 'keywords', count(*) FILTER (WHERE deleted_at IS NULL), count(*) FILTER (WHERE deleted_at IS NOT NULL) FROM marketing_keywords
-- UNION ALL
-- SELECT 'costing_items', count(*) FILTER (WHERE deleted_at IS NULL), count(*) FILTER (WHERE deleted_at IS NOT NULL) FROM costing_items;
