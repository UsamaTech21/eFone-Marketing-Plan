-- ============================================================
--  eFone Keyword Bank — Supabase Schema (Personal)
--  Run in: Supabase Dashboard > SQL Editor
--  Rows that remain after UI delete/edit = FINAL keywords
-- ============================================================

CREATE TABLE IF NOT EXISTS marketing_keywords (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  phrase      TEXT NOT NULL,
  lane        TEXT NOT NULL CHECK (lane IN ('aso','seo','llmo','content')),
  priority    TEXT NOT NULL DEFAULT 'P1' CHECK (priority IN ('P0','P1','P2')),
  geo         TEXT NOT NULL DEFAULT 'all' CHECK (geo IN ('all','pk','in','bd','general')),
  notes       TEXT NOT NULL DEFAULT '',
  sort_order  INT NOT NULL DEFAULT 0,
  updated_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE UNIQUE INDEX IF NOT EXISTS marketing_keywords_phrase_lane_uidx
  ON marketing_keywords (lower(phrase), lane);

CREATE INDEX IF NOT EXISTS marketing_keywords_lane_idx ON marketing_keywords(lane);
CREATE INDEX IF NOT EXISTS marketing_keywords_priority_idx ON marketing_keywords(priority);

ALTER TABLE marketing_keywords ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "marketing_keywords_select" ON marketing_keywords;
DROP POLICY IF EXISTS "marketing_keywords_insert" ON marketing_keywords;
DROP POLICY IF EXISTS "marketing_keywords_update" ON marketing_keywords;
DROP POLICY IF EXISTS "marketing_keywords_delete" ON marketing_keywords;
CREATE POLICY "marketing_keywords_select" ON marketing_keywords FOR SELECT USING (true);
CREATE POLICY "marketing_keywords_insert" ON marketing_keywords FOR INSERT WITH CHECK (true);
CREATE POLICY "marketing_keywords_update" ON marketing_keywords FOR UPDATE USING (true);
CREATE POLICY "marketing_keywords_delete" ON marketing_keywords FOR DELETE USING (true);

ALTER TABLE marketing_keywords REPLICA IDENTITY FULL;

DO $$
BEGIN
  BEGIN
    ALTER PUBLICATION supabase_realtime ADD TABLE marketing_keywords;
  EXCEPTION WHEN duplicate_object THEN NULL;
  END;
END $$;

-- Seed is handled by the portal UI (Reset seed / first load).
-- Verify: SELECT lane, priority, count(*) FROM marketing_keywords GROUP BY 1,2 ORDER BY 1,2;
