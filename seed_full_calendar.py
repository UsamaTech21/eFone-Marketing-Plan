# -*- coding: utf-8 -*-
"""Generate 3-month content calendar (12 weeks) with per-task guides, seed Supabase."""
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

ROOT = Path(__file__).parent

# Cadence: each week = 3 blogs + 1 carousel + 1 post + 1 reel (+ SEO backlink most weeks)

BLOGS = [
    # M1 W1-4
    ("How to Get a USA Phone Number in Pakistan (2026 Guide)", "how to get a USA phone number in Pakistan", "pk"),
    ("Buy USA Canada Number from Pakistan — Step by Step", "buy USA Canada number from Pakistan", "pk"),
    ("Virtual Number for Freelancers: Complete Guide", "virtual number for freelancer", "all"),
    ("How to Call US Clients from Pakistan Cheaply", "call us clients from pakistan", "pk"),
    ("How to Get a US Phone Number from India", "how to get a US Phone Number from India", "in"),
    ("Second Phone Number App: What Freelancers Need", "second phone number app", "all"),
    ("How to Get a USA Number in Bangladesh", "how to get a USA number in Bangladesh", "bd"),
    ("US Number for Client Calls (Why It Matters)", "US number for client calls", "all"),
    ("Get Canadian Phone Number from India", "get canadian phone number from india", "in"),
    ("US Phone Number Without a SIM Card", "how to get us phone number without sim", "all"),
    ("Unlimited US/Canada Calling from $9.99 Explained", "unlimited us canada calling", "all"),
    ("US Phone Number for LLC Owners Abroad", "us phone number for llc", "all"),
    # M2 W5-8
    ("Best App to Get a US Number in India (2026)", "best app to get a US number in India", "in"),
    ("Canada Phone Number Pakistan — Freelancer Guide", "canada phone number pakistan", "pk"),
    ("Wifi Calling with a US Number from Abroad", "wifi calling us number", "all"),
    ("Phone Number for Upwork Clients (Calls & SMS)", "phone number for upwork clients", "all"),
    ("US Number Bangladesh: Freelancer Setup Guide", "us phone number bangladesh", "bd"),
    ("Cheap International Calling App for US/CA", "cheap international calling app", "all"),
    ("Real US Phone Number from Abroad — Checklist", "real us phone number", "all"),
    ("Dedicated US Number for Remote Work", "dedicated us number", "all"),
    ("Fiverr Phone Number: Call Clients Like a Local", "fiverr phone number", "all"),
    ("American Phone Number for South Asia Freelancers", "american phone number", "all"),
    ("Call Canada Clients from Pakistan / India", "call canada clients", "all"),
    ("Second Line for Work: Keep Personal Number Private", "second line for work", "all"),
    # M3 W9-12
    ("US Number from Abroad: Full 2026 Playbook", "us number from abroad", "all"),
    ("+1 Phone Number App Guide for Freelancers", "+1 phone number", "all"),
    ("How Do I Get a US Number in Pakistan? (FAQ)", "how do I get a US number in Pakistan", "pk"),
    ("How to Buy Canada/USA Number from Pakistan", "how to buy a Canada/USA number from Pakistan", "pk"),
    ("Virtual US Phone Number — Features That Matter", "virtual us phone number", "all"),
    ("Canada Virtual Phone Number for Freelancers", "canada virtual phone number", "all"),
    ("US Number for Freelancers in India — Pricing & Setup", "us number for freelancers", "in"),
    ("Get US Canada Number from Pakistan (Quick Start)", "get US Canada number from Pakistan", "pk"),
    ("How to Get USA Cell Number While Living in Pakistan", "how to get a USA cell number while living in Pakistan", "pk"),
    ("Freelancer Phone Number: US Presence Without Moving", "freelancer phone number", "all"),
    ("Receive SMS on USA Number from Overseas", "receive sms usa", "all"),
    ("Cheap US Canada Phone Number App — Plans from $3.99", "cheap us canada phone number app", "all"),
]

CAROUSELS = [
    ("How to get a US number from Pakistan", "how to get a USA phone number in Pakistan", 7),
    ("5 reasons freelancers need a US number", "us number for freelancers", 6),
    ("Call US clients with a local-looking number", "call us clients from pakistan", 6),
    ("Real US/Canada number from $3.99", "Get a real US or Canada number from $3.99", 6),
    ("Setup your number in 3 minutes", "how to get us phone number without sim", 6),
    ("Second line for work, keep personal private", "second line for work", 6),
    ("US number for Upwork and Fiverr clients", "phone number for upwork clients", 7),
    ("Unlimited US/CA calling add-on $9.99", "unlimited us canada calling", 6),
    ("US number for freelancers in India", "best app to get a US number in India", 6),
    ("Canada number for freelance work", "canada virtual phone number", 6),
    ("US number Bangladesh — start calling clients", "us phone number bangladesh", 6),
    ("Value stack: number + calls + no contract", "real us phone number", 7),
]

POSTS = [
    ("Pricing: from $3.99 + Unlimited calling $9.99", "unlimited us canada calling"),
    ("No SIM. No US address. Number in minutes.", "how to get us phone number without sim"),
    ("US clients answer when they see a +1 number", "US number for client calls"),
    ("Keep personal number private — second line for work", "second line for work"),
    ("Freelancers in PK: get a USA number for client calls", "how to get a USA phone number in Pakistan"),
    ("India freelancers: US number for Upwork clients", "how to get a US phone number from India"),
    ("Bangladesh: USA number for freelancing", "how to get a USA number in Bangladesh"),
    ("Wifi + US number = call clients from anywhere", "wifi calling us number"),
    ("What is a virtual US phone number?", "virtual us phone number"),
    ("Second phone number app — what to look for", "second phone number app"),
    ("LLC abroad? You still need a US contact number", "us phone number for llc"),
    ("Month wrap: install eFone.app Official", "virtual phone number app"),
]

REELS = [
    ("How to buy USA/Canada number from Pakistan", "how to buy a Canada/USA number from Pakistan", 45),
    ("Get your US number in 3 minutes", "second phone number app", 40),
    ("Call a US client from Pakistan (live demo)", "call us clients from pakistan", 50),
    ("Unlimited US/CA calling add-on $9.99", "unlimited us canada calling", 35),
    ("SMS + voicemail on your US number", "receive sms usa", 40),
    ("Second line for freelancers", "freelancer phone number", 35),
    ("Canada number for freelance work", "canada virtual phone number", 40),
    ("Full eFone app walkthrough", "virtual phone number app", 60),
    ("US number India — setup on phone", "best app to get a US number in India", 45),
    ("Bangladesh freelancer gets USA number", "how to get a USA number in Bangladesh", 45),
    ("No SIM needed — US number abroad", "how to get us phone number without sim", 35),
    ("Why freelancers need a +1 number", "us number for freelancers", 40),
]

SEO_BACKLINKS = [
    (1, "Submit eFone to Product Hunt (Personal angle)", "high"),
    (2, "List on AlternativeTo + SaaSHub directories", "high"),
    (3, "Guest outreach: 10 Pakistani freelancer blogs", "medium"),
    (4, "Quora: 5 answers with LLMO how-to phrasing (no spam)", "high"),
    (5, "Reddit: helpful answers in freelance communities", "medium"),
    (6, "Pitch 5 'apps for freelancers' listicles", "medium"),
    (7, "Build resource page + request backlinks", "medium"),
    (8, "HARO / journalist requests: virtual number experts", "low"),
    (9, "Guest post: US number for remote workers (publish)", "high"),
    (10, "Directory batch: 5 more SaaS / VoIP listings", "medium"),
    (11, "Recover/redirect high-value efone.ca backlinks", "high"),
    (12, "Month 3 backlink audit + top 10 opportunities", "medium"),
]

FOUNDATION = [
    ("seo_dev", "ASO: App Store + Play Store metadata", "seo", "critical", 1,
     "GUIDE\n1. App Store Connect → title ≤30: eFone: US & Canada Number\n2. Subtitle ≤30: Call, SMS & OTP Verify (no price in subtitle)\n3. Keyword field (97 chars, no competitor brands, no title/subtitle repeats):\n   virtual,second,2nd,sms,otp,verify,receive,wifi,voip,upwork,fiverr,client,pakistan,india,bangladesh\n4. Paste full long description from Audit → App Store ASO Pack.\n5. Promo text ($3.99) + mention free eFone-to-eFone + OTP in description + SS4.\nCTA: Submit for review after screenshots."),
    ("seo_dev", "ASO: Upload 5 iPhone screenshots (Hero → Setup)", "design", "critical", 1,
     "GUIDE — 5 screens\n1. Hero: Get a real US or Canada number\n2. Price: from $3.99\n3. Use case: Call US clients\n4. Features: Calls / SMS / Voicemail\n5. Setup in under 3 minutes\nAvoid: group call, Business tier pricing, enterprise features."),
    ("seo_dev", "Fix /personal page: $3.99 framing + strong CTA", "dev", "critical", 1,
     "GUIDE\nAbove the fold: Personal value prop + from $3.99.\nAdd FAQ (LLMO questions).\nCTA: Get your number → install / signup.\nNo Business homepage messaging."),
    ("seo_dev", "Publish pricing page (Personal + add-ons)", "dev", "critical", 1,
     "GUIDE\nShow Personal tiers from $3.99.\nAdd-on: Unlimited US/CA calling from $9.99.\nClear CTA. No competitor comparison tables."),
    ("writer", "Write /personal landing page copy ($3.99 framing)", "content", "critical", 1,
     "GUIDE\nFirst 40–60 words: quotable GEO fact (US/Canada number from $3.99).\nSections: who it's for, how it works, pricing, FAQ, CTA.\nKeywords: virtual us phone number, second phone number."),
    ("marketer", "Lock Week 1 content calendar + publish Day 1", "task", "critical", 1,
     "GUIDE\n1. Confirm Week 1 carousel + post + reel ready.\n2. Schedule IG (master) then cross-post FB.\n3. Caption from task guide. Track in calendar."),
]


def blog_guide(title, kw, geo):
    return f"""HOW TO COMPLETE THIS BLOG
1. Target keyword: {kw}
2. Geo focus: {geo.upper() if geo != 'all' else 'Global / all markets'}
3. Sample title (you can update): {title}
4. Structure:
   - Answer the search query in first 2 lines
   - Steps / how-to body (scannable H2s)
   - Pricing mention: from $3.99 · Unlimited US/CA calling from $9.99
   - FAQ: 3–5 questions from LLMO bank (how people ask AI)
   - CTA: Get your US/Canada number on eFone.app (Official)
5. Rules: No competitor brand comparisons. Personal product only (not Business tier). No free-forever promise.
6. Length: 1,200–1,800 words. Internal link to /personal + pricing.
7. After publish: add URL to Keyword Bank notes for that SEO phrase."""


def carousel_guide(topic, kw, pages):
    slides = []
    for i in range(1, pages + 1):
        if i == 1:
            slides.append(f"Page {i} (Hook): Bold headline about {topic}. Sub: for freelancers in PK/IN/BD.")
        elif i == pages:
            slides.append(f"Page {i} (CTA): Get your number from $3.99 · eFone.app Official · Install now")
        elif i == pages - 1:
            slides.append(f"Page {i} (Proof/Offer): Unlimited US/CA calling from $9.99 · No SIM · No contract")
        else:
            slides.append(f"Page {i}: One clear benefit or step related to «{topic}». Keep text ≤12 words.")
    slides_txt = "\n".join(slides)
    return f"""CAROUSEL GUIDE — {pages} pages
Keyword: {kw}
Topic: {topic}

SLIDES:
{slides_txt}

DESIGN NOTES:
- Brand colors; readable on mobile
- Page 1 = stop scroll; last page = CTA only
- No competitor logos/names

CAPTION (Instagram / Facebook):
{topic} — for freelancers who need a real US or Canada number.

From $3.99. Unlimited US/CA calling add-on from $9.99.
No SIM. No US address. eFone.app is Official.

Save this · Share with a freelancer friend
#USNumber #VirtualNumber #FreelancerPakistan #Upwork #SecondNumber #eFone

HASHTAGS (mix 8–12): #VirtualNumber #USNumber #CanadaNumber #Freelancer #Upwork #Fiverr #RemoteWork #SecondPhoneNumber"""


def post_guide(topic, kw):
    return f"""STATIC POST — IMAGE CONTENT
Keyword: {kw}

IMAGE TEXT (on creative):
Line 1: {topic}
Line 2: US/Canada number from $3.99
Line 3 (small): Unlimited calling add-on from $9.99
Footer: eFone.app · Official

LAYOUT: Full-bleed brand background, product/phone mock if available, high contrast text. No competitor mentions.

CAPTION:
{topic}

If US clients ignore local numbers, get a real +1 line.
Plans from $3.99. Unlimited US & Canada calling from $9.99.

Link in bio → eFone.app

#USPhoneNumber #VirtualNumber #Freelancer #RemoteWork #eFone"""


def reel_guide(topic, kw, seconds):
    # rough beat sheet by seconds
    beats = max(4, seconds // 8)
    return f"""REEL / VIDEO GUIDE — {seconds} seconds
Keyword / search intent: {kw}
Topic: {topic}

FORMAT: 9:16 vertical · captions on-screen · face or screen-record OK

SCRIPT / VOICEOVER (read naturally):
[0–3s HOOK] Stop losing US clients because of a local number.
[3–8s PROBLEM] Freelancers in Pakistan, India, and Bangladesh get ignored on calls.
[8–{seconds-12}s DEMO] Show: open eFone → pick US or Canada number → call/SMS ready.
[Price beat] From $3.99. Unlimited US/Canada calling add-on from $9.99.
[{seconds-8}s–{seconds-3}s] No SIM. No US address. Official app: eFone.app
[LAST 3s CTA] Get your number today. Link in bio.

ON-SCREEN TEXT BEATS (~{beats} cards):
1. Hook question or pain
2. «US/Canada number»
3. «From $3.99»
4. Demo label
5. CTA: eFone.app Official

EDITING GUIDE:
- Jump cuts every 1.5–2.5s
- Burned-in captions (large)
- Soft brand music under VO (−18dB)
- End card 2s with logo + CTA
- Export 1080×1920, 30fps

CAPTION:
{topic} ({seconds}s)

Real US/Canada number for freelancers — from $3.99.
Unlimited US/CA calling from $9.99.

#USNumber #VirtualNumber #Freelancer #Reels #eFone"""


def seo_guide(title, week):
    return f"""SEO / BACKLINK TASK
Week {week}: {title}

HOW TO DO IT:
1. Use Personal positioning only (not Business tier).
2. Anchor / bio: eFone.app Official · US/Canada number from $3.99
3. Link to /personal or relevant how-to blog when possible.
4. Track URL + date in a simple sheet.
5. No spammy comments; value-first answers (LLMO phrasing).

SUCCESS: Live listing or published mention with dofollow or brand citation."""


def build_tasks():
    tasks = []
    # Foundation week 1
    for role, title, typ, pri, week, desc in FOUNDATION:
        tasks.append(dict(team_role=role, title=title, task_type=typ, priority=pri,
                          status="todo", week_number=week, description=desc))

    for w in range(1, 13):
        # 3 blogs
        for i in range(3):
            idx = (w - 1) * 3 + i
            title, kw, geo = BLOGS[idx]
            tasks.append(dict(
                team_role="writer",
                title=f"Blog: {title}",
                task_type="blog",
                priority="critical" if w <= 2 and i == 0 else "high",
                status="todo",
                week_number=w,
                description=blog_guide(title, kw, geo),
            ))
        # carousel
        c_topic, c_kw, pages = CAROUSELS[w - 1]
        tasks.append(dict(
            team_role="designer",
            title=f"Carousel: {c_topic}",
            task_type="carousel",
            priority="high",
            status="todo",
            week_number=w,
            description=carousel_guide(c_topic, c_kw, pages),
        ))
        # post
        p_topic, p_kw = POSTS[w - 1]
        tasks.append(dict(
            team_role="designer",
            title=f"Post: {p_topic}",
            task_type="design",
            priority="medium",
            status="todo",
            week_number=w,
            description=post_guide(p_topic, p_kw),
        ))
        # reel
        r_topic, r_kw, secs = REELS[w - 1]
        tasks.append(dict(
            team_role="marketer",
            title=f"Reel: {r_topic} ({secs}s)",
            task_type="reel",
            priority="high",
            status="todo",
            week_number=w,
            description=reel_guide(r_topic, r_kw, secs),
        ))
        # SEO backlink
        bw, btitle, bpri = SEO_BACKLINKS[w - 1]
        tasks.append(dict(
            team_role="seo_dev",
            title=f"Backlinks: {btitle}",
            task_type="seo",
            priority=bpri,
            status="todo",
            week_number=w,
            description=seo_guide(btitle, w),
        ))

    # Extra marketer publish ops per month
    for w, title in [
        (1, "Join 5 Facebook freelancer / Upwork groups"),
        (4, "Cross-post Month 1 Reels to TikTok + YouTube Shorts"),
        (5, "Prep Month 2 Meta ads from top organic Reels"),
        (8, "Month 2 content performance review (keep winners)"),
        (9, "Scale winning Reels formats into Month 3"),
        (12, "3-month content + keyword ranking review"),
    ]:
        tasks.append(dict(
            team_role="marketer",
            title=title,
            task_type="task",
            priority="medium",
            status="todo",
            week_number=w,
            description=f"GUIDE\nOperational task for Week {w}.\nAlign all posts with Keyword Bank.\nReport what worked (saves, shares, link clicks).",
        ))

    return tasks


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


def is_business_title(title: str) -> bool:
    t = (title or "").lower()
    if t.startswith("[biz]") or "[business]" in t:
        return True
    keys = ["business phone", "efone business", "/business", "cloud pbx", "pbx", "bpo ", "ai help desk", "per seat"]
    return any(k in t for k in keys)


def main():
    tasks = build_tasks()
    out = Path(__file__).with_name("task_calendar_seed.json")
    out.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", out.name, "count", len(tasks))
    by_week = {}
    for t in tasks:
        by_week[t["week_number"]] = by_week.get(t["week_number"], 0) + 1
    print("by_week", dict(sorted(by_week.items())))

    env = Path(__file__).with_name(".env").read_text(encoding="utf-8")
    vals = {}
    for line in env.splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            vals[k.strip()] = v.strip()
    db = normalize_dsn(vals.get("DIRECT_URL") or vals.get("DATABASE_URL") or "")
    conn = psycopg2.connect(db)
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT id, title FROM tasks")
    existing = cur.fetchall()
    personal_ids = [r["id"] for r in existing if not is_business_title(r["title"])]
    print("delete_personal", len(personal_ids))
    if personal_ids:
        cur.execute("DELETE FROM tasks WHERE id = ANY(%s::uuid[])", (personal_ids,))
    sql = """INSERT INTO tasks (team_role, title, description, task_type, status, priority, week_number)
             VALUES (%(team_role)s, %(title)s, %(description)s, %(task_type)s, %(status)s, %(priority)s, %(week_number)s)"""
    psycopg2.extras.execute_batch(cur, sql, tasks)
    conn.commit()
    cur.execute("SELECT count(*) AS c FROM tasks")
    print("total_tasks", cur.fetchone()["c"])
    cur.execute("SELECT week_number, count(*) AS c FROM tasks GROUP BY 1 ORDER BY 1")
    print("db_by_week", {r["week_number"]: r["c"] for r in cur.fetchall()})
    cur.close()
    conn.close()
    print("SEED_OK")


if __name__ == "__main__":
    main()
