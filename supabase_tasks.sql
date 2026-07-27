-- ============================================================
--  eFone Team Tasks — Supabase Schema (Personal calendar)
--  Run in: Supabase Dashboard > SQL Editor
-- ============================================================

CREATE TABLE IF NOT EXISTS tasks (
  id           UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  team_role    TEXT NOT NULL CHECK (team_role IN ('designer','writer','marketer','seo_dev')),
  title        TEXT NOT NULL,
  description  TEXT NOT NULL DEFAULT '',
  task_type    TEXT NOT NULL DEFAULT 'task',
  status       TEXT NOT NULL DEFAULT 'todo'
               CHECK (status IN ('todo','in_progress','review','done','blocked')),
  priority     TEXT NOT NULL DEFAULT 'medium'
               CHECK (priority IN ('low','medium','high','critical')),
  week_number  INT,
  deleted_at   TIMESTAMPTZ,
  created_at   TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at   TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS tasks_team_role_idx ON tasks(team_role);
CREATE INDEX IF NOT EXISTS tasks_week_idx ON tasks(week_number);
CREATE INDEX IF NOT EXISTS tasks_deleted_idx ON tasks(deleted_at) WHERE deleted_at IS NOT NULL;

ALTER TABLE tasks ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "tasks_select" ON tasks;
DROP POLICY IF EXISTS "tasks_insert" ON tasks;
DROP POLICY IF EXISTS "tasks_update" ON tasks;
DROP POLICY IF EXISTS "tasks_delete" ON tasks;
CREATE POLICY "tasks_select" ON tasks FOR SELECT USING (true);
CREATE POLICY "tasks_insert" ON tasks FOR INSERT WITH CHECK (true);
CREATE POLICY "tasks_update" ON tasks FOR UPDATE USING (true);
CREATE POLICY "tasks_delete" ON tasks FOR DELETE USING (true);

ALTER TABLE tasks REPLICA IDENTITY FULL;

DO $$
BEGIN
  BEGIN
    ALTER PUBLICATION supabase_realtime ADD TABLE tasks;
  EXCEPTION WHEN duplicate_object THEN NULL;
  END;
END $$;
