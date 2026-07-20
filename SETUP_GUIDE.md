# eFone Marketing Strategy — Deployment Guide

## Step 1: Supabase Setup (5 minutes, free)

### 1.1 Create project
1. Go to https://supabase.com → Sign up / Log in
2. Click **"New project"**
3. Name it: `efone-marketing`
4. Choose region: **Singapore** (closest to Pakistan)
5. Set a database password (save it somewhere)
6. Click **Create project** — wait ~2 minutes

### 1.2 Create the checklist table
1. In your Supabase project → click **SQL Editor** (left sidebar)
2. Paste and run this SQL:

```sql
-- Create the checklist progress table
CREATE TABLE checklist (
  item_id    TEXT PRIMARY KEY,
  checked    BOOLEAN DEFAULT FALSE,
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Allow anyone to read and write (no login required)
ALTER TABLE checklist ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Public read"  ON checklist FOR SELECT USING (true);
CREATE POLICY "Public write" ON checklist FOR INSERT WITH CHECK (true);
CREATE POLICY "Public update" ON checklist FOR UPDATE USING (true);
CREATE POLICY "Public delete" ON checklist FOR DELETE USING (true);

-- Enable real-time sync
ALTER TABLE checklist REPLICA IDENTITY FULL;
```

3. Click **Run** ✓

### 1.3 Get your API keys
1. Go to **Project Settings** → **API** (left sidebar)
2. Copy:
   - **Project URL** (looks like: `https://xxxxxxxxxxxx.supabase.co`)
   - **anon / public key** (long string starting with `eyJ...`)

### 1.4 Add keys to the HTML file
Open `eFone_Marketing_Strategy_Presentation.html` and find these two lines near the bottom:

```javascript
const SUPABASE_URL  = 'YOUR_SUPABASE_URL';
const SUPABASE_ANON = 'YOUR_SUPABASE_ANON_KEY';
```

Replace with your actual values:

```javascript
const SUPABASE_URL  = 'https://xxxxxxxxxxxx.supabase.co';
const SUPABASE_ANON = 'eyJhbGci...your-anon-key...';
```

---

## Step 2: Vercel Deployment (3 minutes, free)

### Option A — Drag and Drop (easiest)
1. Go to https://vercel.com → Sign up / Log in (use GitHub)
2. Click **"Add New" → "Project"**
3. Click **"Import from GitHub"** — OR — scroll down to **"Deploy without Git"**
4. Drag the entire `New eFone GMT and stratgy` folder
5. Click **Deploy** → done!

### Option B — GitHub (recommended for team)
1. Create a private GitHub repo: `efone-marketing-strategy`
2. Upload this folder to the repo
3. In Vercel → **Import Git Repository** → select the repo
4. Click **Deploy**
5. Every time you push to GitHub, Vercel auto-redeploys

---

## Step 3: Share with team

After deploy, you'll get a URL like:
`https://efone-marketing-xxxx.vercel.app`

Share this link with your team. Everyone's checklist progress syncs **live in real-time** — when one person checks a box, everyone else sees it update instantly.

---

## File structure for deployment

```
New eFone GMT and stratgy/
├── eFone_Marketing_Strategy_Presentation.html   ← main file
├── vercel.json                                   ← Vercel config
└── (eFone logo.png — place here if not in parent folder)
```

> **Note about the logo:** The logo is currently referenced as `../eFone logo.png`
> (one folder up). When deploying to Vercel, either:
> - Copy `eFone logo.png` into this folder and update the path to `eFone logo.png`
> - Or keep it as-is if you deploy the parent folder

---

## Supabase Free Tier Limits
- 500 MB database storage (more than enough)
- 50,000 monthly active users
- Real-time included
- **No credit card required**
