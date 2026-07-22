-- ============================================================
--  eFone Costing Calculator — Supabase Schema
--  Run ONCE in: Supabase Dashboard > SQL Editor > New query
-- ============================================================

-- 1. SCENARIOS
CREATE TABLE IF NOT EXISTS costing_scenarios (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name        TEXT NOT NULL DEFAULT 'Base Case',
  is_active   BOOLEAN NOT NULL DEFAULT TRUE,
  assumptions JSONB NOT NULL DEFAULT '{}'::jsonb,
  updated_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 2. LINE ITEMS (products, fixed, variable, market helpers)
CREATE TABLE IF NOT EXISTS costing_items (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  scenario_id UUID NOT NULL REFERENCES costing_scenarios(id) ON DELETE CASCADE,
  section     TEXT NOT NULL CHECK (section IN ('product','fixed','variable','market','custom')),
  label       TEXT NOT NULL DEFAULT '',
  price       NUMERIC NOT NULL DEFAULT 0,
  cogs        NUMERIC NOT NULL DEFAULT 0,
  qty         NUMERIC NOT NULL DEFAULT 0,
  rate        NUMERIC NOT NULL DEFAULT 0,
  amount      NUMERIC NOT NULL DEFAULT 0,
  driver      TEXT NOT NULL DEFAULT 'flat',
  notes       TEXT NOT NULL DEFAULT '',
  sort_order  INT NOT NULL DEFAULT 0,
  meta        JSONB NOT NULL DEFAULT '{}'::jsonb,
  updated_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS costing_items_scenario_idx ON costing_items(scenario_id);
CREATE INDEX IF NOT EXISTS costing_items_section_idx ON costing_items(scenario_id, section);

-- 3. RLS
ALTER TABLE costing_scenarios ENABLE ROW LEVEL SECURITY;
ALTER TABLE costing_items ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "costing_scenarios_select" ON costing_scenarios;
DROP POLICY IF EXISTS "costing_scenarios_insert" ON costing_scenarios;
DROP POLICY IF EXISTS "costing_scenarios_update" ON costing_scenarios;
DROP POLICY IF EXISTS "costing_scenarios_delete" ON costing_scenarios;
CREATE POLICY "costing_scenarios_select" ON costing_scenarios FOR SELECT USING (true);
CREATE POLICY "costing_scenarios_insert" ON costing_scenarios FOR INSERT WITH CHECK (true);
CREATE POLICY "costing_scenarios_update" ON costing_scenarios FOR UPDATE USING (true);
CREATE POLICY "costing_scenarios_delete" ON costing_scenarios FOR DELETE USING (true);

DROP POLICY IF EXISTS "costing_items_select" ON costing_items;
DROP POLICY IF EXISTS "costing_items_insert" ON costing_items;
DROP POLICY IF EXISTS "costing_items_update" ON costing_items;
DROP POLICY IF EXISTS "costing_items_delete" ON costing_items;
CREATE POLICY "costing_items_select" ON costing_items FOR SELECT USING (true);
CREATE POLICY "costing_items_insert" ON costing_items FOR INSERT WITH CHECK (true);
CREATE POLICY "costing_items_update" ON costing_items FOR UPDATE USING (true);
CREATE POLICY "costing_items_delete" ON costing_items FOR DELETE USING (true);

-- 4. REALTIME
ALTER TABLE costing_scenarios REPLICA IDENTITY FULL;
ALTER TABLE costing_items REPLICA IDENTITY FULL;

DO $$
BEGIN
  BEGIN
    ALTER PUBLICATION supabase_realtime ADD TABLE costing_scenarios;
  EXCEPTION WHEN duplicate_object THEN NULL;
  END;
  BEGIN
    ALTER PUBLICATION supabase_realtime ADD TABLE costing_items;
  EXCEPTION WHEN duplicate_object THEN NULL;
  END;
END $$;

-- Seed is handled by the portal JS on first load if tables are empty.
-- Verify:
-- SELECT * FROM costing_scenarios;
-- SELECT * FROM costing_items;
