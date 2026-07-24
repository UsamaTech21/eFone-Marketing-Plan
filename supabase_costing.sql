-- ============================================================
--  eFone Costing Calculator — Supabase Schema
--  Run ONCE in: Supabase Dashboard > SQL Editor > New query
--  Safe to re-run (IF NOT EXISTS + DROP POLICY IF EXISTS)
-- ============================================================

-- 1. SCENARIOS
CREATE TABLE IF NOT EXISTS costing_scenarios (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name        TEXT NOT NULL DEFAULT 'Base Case',
  is_active   BOOLEAN NOT NULL DEFAULT TRUE,
  assumptions JSONB NOT NULL DEFAULT '{}'::jsonb,
  updated_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 2. LINE ITEMS
--    sections: plan | addon | fixed | variable | market | custom | product (legacy)
CREATE TABLE IF NOT EXISTS costing_items (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  scenario_id UUID NOT NULL REFERENCES costing_scenarios(id) ON DELETE CASCADE,
  section     TEXT NOT NULL CHECK (section IN ('product','plan','addon','fixed','variable','market','custom')),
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

-- 3. MIGRATE existing DBs: widen section CHECK to include plan + addon
DO $$
DECLARE
  conname TEXT;
BEGIN
  SELECT c.conname INTO conname
  FROM pg_constraint c
  JOIN pg_class t ON c.conrelid = t.oid
  WHERE t.relname = 'costing_items'
    AND c.contype = 'c'
    AND pg_get_constraintdef(c.oid) ILIKE '%section%';

  IF conname IS NOT NULL THEN
    EXECUTE format('ALTER TABLE costing_items DROP CONSTRAINT %I', conname);
  END IF;

  ALTER TABLE costing_items
    ADD CONSTRAINT costing_items_section_check
    CHECK (section IN ('product','plan','addon','fixed','variable','market','custom'));
EXCEPTION
  WHEN duplicate_object THEN NULL;
END $$;

-- 4. RLS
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

-- 5. REALTIME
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

-- Seed is handled by the portal JS on first load / Reset to seed.
-- Verify:
-- SELECT * FROM costing_scenarios;
-- SELECT * FROM costing_items;
