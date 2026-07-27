# -*- coding: utf-8 -*-
"""Seed keyword-aligned Personal tasks into Supabase (replaces non-business tasks)."""
from pathlib import Path
from urllib.parse import quote
import json
import sys

try:
    import psycopg2
    import psycopg2.extras
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "psycopg2-binary", "-q"])
    import psycopg2
    import psycopg2.extras


def normalize_dsn(raw: str) -> str:
    raw = (raw or "").strip()
    if "?" in raw:
        base, query = raw.split("?", 1)
        parts = [p for p in query.split("&") if not p.lower().startswith("pgbouncer=")]
        raw = base + (("?" + "&".join(parts)) if parts else "")
    scheme, rest = raw.split("://", 1)
    creds, hostpart = rest.rsplit("@", 1)
    user, password = creds.split(":", 1) if ":" in creds else (creds, "")
    return f"{scheme}://{user}:{quote(password, safe='')}@{hostpart}"


def default_tasks():
    """Keyword-bank aligned tasks. No competitor comparison content."""
    T = []  # team_role, title, task_type, priority, week_number, description

    def add(role, title, typ, pri, week, desc=""):
        T.append({
            "team_role": role,
            "title": title,
            "task_type": typ,
            "priority": pri,
            "status": "todo",
            "week_number": week,
            "description": desc,
        })

    # --- DESIGNER (12) ---
    add("designer", "Carousel: How to get a US number from Pakistan", "carousel", "critical", 1, "KW: how to get a USA phone number in Pakistan")
    add("designer", "Carousel: Real US/Canada number from $3.99", "carousel", "critical", 1, "KW: Get a real US or Canada number from $3.99")
    add("designer", "Carousel: 5 reasons freelancers need a US number", "carousel", "high", 1, "KW: us number for freelancers")
    add("designer", "Post graphic: Pricing $3.99 + Unlimited calling $9.99", "design", "critical", 1, "KW: unlimited us canada calling")
    add("designer", "Carousel: Call US clients with a local-looking number", "carousel", "high", 2, "KW: call us clients from pakistan")
    add("designer", "Carousel: Second line for work, keep personal private", "carousel", "medium", 2, "KW: second line for work")
    add("designer", "Carousel: US number for Upwork and Fiverr clients", "carousel", "high", 2, "KW: phone number for upwork clients")
    add("designer", "Carousel: Setup your number in 3 minutes", "carousel", "high", 1, "KW: how to get us phone number without sim")
    add("designer", "Carousel: Unlimited US/CA calling add-on explainer", "carousel", "medium", 3, "KW: unlimited us canada calling / $9.99")
    add("designer", "Post: US number for freelancers in India", "design", "medium", 3, "KW: best app to get a US number in India")
    add("designer", "Month 1 value stack + referral teaser post", "design", "medium", 4, "Content pillar: consolidate")
    add("designer", "8 Meta ad creatives (PK freelancer hooks)", "ads", "high", 4, "KW: virtual number for freelancer")

    # --- WRITER (14) ---
    add("writer", "Blog: How to Get a USA Phone Number in Pakistan (2026)", "blog", "critical", 1, "KW: how to get a USA phone number in Pakistan")
    add("writer", "Blog: How to Get a US Phone Number from India", "blog", "critical", 2, "KW: how to get a US phone number from India")
    add("writer", "Blog: How to Get a USA Number in Bangladesh", "blog", "critical", 2, "KW: how to get a USA number in Bangladesh")
    add("writer", "Blog: Virtual Number for Freelancers (Complete Guide)", "blog", "critical", 1, "KW: virtual number for freelancer")
    add("writer", "Blog: US Number for Client Calls (Why It Matters)", "blog", "high", 2, "KW: US number for client calls")
    add("writer", "Blog: How to Call US Clients from Pakistan Cheaply", "blog", "high", 2, "KW: call us clients from pakistan")
    add("writer", "Blog: Buy USA Canada Number from Pakistan", "blog", "high", 1, "KW: buy USA Canada number from Pakistan")
    add("writer", "Blog: Second Phone Number App Guide", "blog", "high", 3, "KW: second phone number app")
    add("writer", "Blog: Unlimited US/Canada Calling from $9.99 Explained", "blog", "medium", 3, "KW: unlimited us canada calling")
    add("writer", "Blog: US Phone Number for LLC Owners Abroad", "blog", "medium", 3, "KW: us phone number for llc")
    add("writer", "Write /personal landing page copy ($3.99 framing)", "content", "critical", 1, "KW: virtual us phone number")
    add("writer", "Write pricing page copy (Personal tiers + add-ons)", "content", "critical", 1, "KW: cheap us canada phone number app")
    add("writer", "Pakistan country page copy (/pakistan)", "content", "high", 2, "KW: get US Canada number from Pakistan")
    add("writer", "India + Bangladesh country page copy", "content", "high", 3, "KW: canada number india / us number bangladesh")

    # --- MARKETER (16) ---
    add("marketer", "Reel: How to buy USA/Canada number from Pakistan", "reel", "critical", 1, "KW: how to buy a Canada/USA number from Pakistan")
    add("marketer", "Reel: Get your US number in 3 minutes (app walkthrough)", "reel", "critical", 1, "KW: second phone number app")
    add("marketer", "Reel: Call a US client from Pakistan (live demo)", "reel", "high", 2, "KW: call us clients from pakistan")
    add("marketer", "Reel: Unlimited US/CA calling add-on $9.99", "reel", "high", 3, "KW: unlimited us canada calling")
    add("marketer", "Reel: SMS + voicemail on your US number", "reel", "medium", 2, "KW: receive sms usa")
    add("marketer", "Reel: Second line for freelancers", "reel", "medium", 2, "KW: freelancer phone number")
    add("marketer", "Reel: Canada number for freelance work", "reel", "medium", 3, "KW: canada virtual phone number")
    add("marketer", "Reel: Full eFone app walkthrough (60 sec)", "reel", "medium", 4, "KW: virtual phone number app")
    add("marketer", "Lock Week 1 content calendar + publish Day 1", "task", "critical", 1, "Content calendar kickoff")
    add("marketer", "Join 5 Facebook freelancer / Upwork groups", "task", "high", 1, "Organic PK audience")
    add("marketer", "Cross-post Week 1-2 Reels to TikTok + YouTube Shorts", "task", "medium", 2, "Repurpose master IG")
    add("marketer", "Reddit/Quora: 10 answers using LLMO phrasing", "content", "high", 3, "KW: LLMO how-to questions")
    add("marketer", "Publish Week 2 carousel + post schedule", "task", "high", 2, "KW: virtual number for freelancer")
    add("marketer", "Publish Week 3 LLC/freelancer story content", "task", "medium", 3, "KW: us phone number for llc")
    add("marketer", "Week 4 testimonial + value stack posts", "task", "medium", 4, "Content pillar: social proof")
    add("marketer", "Prep Month 2 Meta ads from top organic Reels", "ads", "high", 5, "KW: virtual number for freelancer")

    # --- SEO + DEV (18) ---
    add("seo_dev", "ASO: App Store + Play Store metadata", "seo", "critical", 1, "KW: second phone number / us number")
    add("seo_dev", "ASO: Apple keyword field (no competitor brands)", "seo", "critical", 1, "KW: virtual,second,freelancer,pakistan,india,bangladesh")
    add("seo_dev", "ASO: Play Store description (keyword-first 3 lines)", "seo", "critical", 1, "KW: virtual us phone number")
    add("seo_dev", "ASO: Upload 5 iPhone screenshots (Hero to Setup)", "design", "critical", 1, "ASO P0 screens")
    add("seo_dev", "Fix /personal page: $3.99 framing + strong CTA", "dev", "critical", 1, "KW: buy usa phone number")
    add("seo_dev", "Publish pricing page (Personal + add-ons)", "dev", "critical", 1, "KW: cheap international calling app")
    add("seo_dev", "FAQ schema on /personal + pricing", "seo", "high", 2, "KW: LLMO FAQ")
    add("seo_dev", "Create Pakistan country page (/pakistan)", "seo", "critical", 2, "KW: how to get us phone number from pakistan")
    add("seo_dev", "Create India country page (/india)", "seo", "critical", 2, "KW: how to get a US phone number from India")
    add("seo_dev", "Create Bangladesh country page (/bangladesh)", "seo", "high", 3, "KW: how to get usa number in bangladesh")
    add("seo_dev", "SEO landing: Virtual US phone number", "seo", "high", 2, "KW: virtual us phone number")
    add("seo_dev", "SEO landing: Second phone number app", "seo", "high", 3, "KW: second phone number app")
    add("seo_dev", "SEO landing: US number without SIM", "seo", "medium", 3, "KW: how to get us phone number without sim")
    add("seo_dev", "LLMO: FAQ block on key pages (PK/IN/BD how-to)", "content", "high", 3, "KW: LLMO question bank")
    add("seo_dev", "GEO: Quotable facts in first 60 words (all key pages)", "seo", "high", 2, "KW: real us phone number from $3.99")
    add("seo_dev", "In-app review prompt after 3rd successful call", "dev", "high", 1, "ASO trust")
    add("seo_dev", "Install Meta Pixel + Google Ads conversion tracking", "dev", "high", 4, "Month 2 ads prep")
    add("seo_dev", "Submit Product Hunt + 2 directories", "seo", "medium", 3, "Off-page SEO")

    return T


def is_business_title(title: str) -> bool:
    t = (title or "").lower()
    if t.startswith("[biz]") or "[business]" in t:
        return True
    keys = ["business phone", "efone business", "/business", "cloud pbx", "pbx", "bpo ", "ai help desk", "per seat"]
    return any(k in t for k in keys)


def main():
    env = Path(__file__).with_name(".env").read_text(encoding="utf-8")
    vals = {}
    for line in env.splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            vals[k.strip()] = v.strip()
    db = normalize_dsn(vals.get("DIRECT_URL") or vals.get("DATABASE_URL") or "")
    tasks = default_tasks()
    print("tasks_to_insert", len(tasks))

    conn = psycopg2.connect(db)
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

    cur.execute("SELECT id, title FROM tasks")
    existing = cur.fetchall()
    biz_ids = [r["id"] for r in existing if is_business_title(r["title"])]
    personal_ids = [r["id"] for r in existing if r["id"] not in biz_ids]
    print("existing_total", len(existing), "delete_personal", len(personal_ids), "keep_business", len(biz_ids))

    if personal_ids:
        cur.execute("DELETE FROM tasks WHERE id = ANY(%s::uuid[])", (personal_ids,))

    insert_sql = """
        INSERT INTO tasks (team_role, title, description, task_type, status, priority, week_number)
        VALUES (%(team_role)s, %(title)s, %(description)s, %(task_type)s, %(status)s, %(priority)s, %(week_number)s)
    """
    psycopg2.extras.execute_batch(cur, insert_sql, tasks)
    conn.commit()

    cur.execute("SELECT team_role, count(*) AS c FROM tasks GROUP BY 1 ORDER BY 1")
    print("by_role", {r["team_role"]: r["c"] for r in cur.fetchall()})
    cur.execute("SELECT count(*) FROM tasks")
    print("total_tasks", cur.fetchone()["count"])
    cur.close()
    conn.close()
    print("SEED_OK")


if __name__ == "__main__":
    main()
