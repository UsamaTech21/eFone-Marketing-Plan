-- ============================================================
--  eFone Personal Marketing Portal — Supabase Schema
--  Run this ONCE in: Supabase Dashboard > SQL Editor > New query
-- ============================================================


-- 1. CHECKLIST PROGRESS TABLE
--    Stores each checkbox state (shared across all team members)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS checklist (
  item_id    TEXT        PRIMARY KEY,           -- matches the HTML checkbox id (c1, c2 ...)
  checked    BOOLEAN     NOT NULL DEFAULT FALSE,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


-- 2. ROW LEVEL SECURITY
--    We use public (anon key) access — no login required.
--    Anyone with the site link can read & update progress.
-- ------------------------------------------------------------
ALTER TABLE checklist ENABLE ROW LEVEL SECURITY;

-- Allow reading all rows
CREATE POLICY "public_select"
  ON checklist FOR SELECT
  USING (true);

-- Allow inserting new rows
CREATE POLICY "public_insert"
  ON checklist FOR INSERT
  WITH CHECK (true);

-- Allow updating any row
CREATE POLICY "public_update"
  ON checklist FOR UPDATE
  USING (true);

-- Allow deleting any row (used by Reset button)
CREATE POLICY "public_delete"
  ON checklist FOR DELETE
  USING (true);


-- 3. ENABLE REAL-TIME
--    Required so that when one team member checks a box,
--    all other open browsers update instantly without refresh.
-- ------------------------------------------------------------
ALTER TABLE checklist REPLICA IDENTITY FULL;

-- Add the table to Supabase's real-time publication
ALTER PUBLICATION supabase_realtime ADD TABLE checklist;


-- 4. VERIFY — Run this to confirm setup worked
-- ------------------------------------------------------------
-- SELECT * FROM checklist;
-- (Should return 0 rows — empty table, ready to use)


-- ============================================================
--  DONE (checklist). Also run:
--    supabase_tasks.sql      — team tasks + calendar
--    supabase_keywords.sql   — keyword bank
--    supabase_costing.sql    — costing calculator
--    supabase_soft_delete.sql — recycle bin (deleted_at columns)
-- ============================================================
