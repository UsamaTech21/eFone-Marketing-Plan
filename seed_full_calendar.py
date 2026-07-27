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

CAROUSEL_DATA = [
    {  # W1
        "topic": "How to get a US number from Pakistan",
        "kw": "how to get a USA phone number in Pakistan",
        "slides": [
            "Page 1 (Hook)\nHeadline: Get a US Number From Pakistan\nSub: No SIM · No US address · From $3.99/mo",
            "Page 2\nDownload eFone.app (Official) on iPhone or Android",
            "Page 3\nCreate account → choose US or Canada (+1) number",
            "Page 4\nVerify email — your line is active in minutes",
            "Page 5\nReceive SMS & OTP codes on your US/Canada number",
            "Page 6 (Proof)\nCall US clients with +1 caller ID · Unlimited US/CA from $9.99",
            "Page 7 (CTA)\nStart from $3.99/mo · eFone.app · Install now",
        ],
        "caption": """Still using your personal PK number for Upwork clients?

Get a real US or Canada +1 line from $3.99/mo — no SIM, no US address.

Save this 7-step carousel ↓
1) Install eFone.app
2) Pick US or Canada
3) Receive OTP/SMS on your line
4) Call clients — they see +1

Unlimited US/CA calling add-on from $9.99.
Share with a freelancer in Pakistan 🇵🇰

#USNumberPakistan #VirtualNumber #UpworkPakistan #FreelancerPakistan #SecondNumber #eFone""",
    },
    {  # W2
        "topic": "5 reasons freelancers need a US number",
        "kw": "us number for freelancers",
        "slides": [
            "Page 1 (Hook)\nHeadline: 5 Reasons Freelancers Need a US Number\nSub: Upwork · Fiverr · Remote client work",
            "Page 2\n#1 — US clients answer +1, not +92/+91/+880",
            "Page 3\n#2 — Receive OTP & SMS verification on your line",
            "Page 4\n#3 — Separate work calls from personal WhatsApp",
            "Page 5\n#4 — Professional caller ID on Zoom & phone",
            "Page 6 (CTA)\n#5 — From $3.99/mo · No contract · eFone.app",
        ],
        "caption": """5 reasons every freelancer needs a US number 👇

Clients trust a +1. You get OTP on the same line. Personal number stays private.

US/Canada number from $3.99/mo.
Unlimited US/CA calling from $9.99.

Save & send to your freelancer group.
#Freelancer #USNumber #Upwork #Fiverr #RemoteWork #eFone""",
    },
    {  # W3
        "topic": "Call US clients with a local-looking number",
        "kw": "call us clients from pakistan",
        "slides": [
            "Page 1 (Hook)\nHeadline: US Clients Ignore Unknown Numbers\nSub: Fix it with a real +1 line",
            "Page 2\nYour PK/IN/BD code → low answer rate on cold calls",
            "Page 3\nA US or Canada number → clients pick up faster",
            "Page 4\nHD calls over Wi‑Fi — call from home or co-working",
            "Page 5 (Proof)\nUnlimited US/CA calling add-on from $9.99/mo",
            "Page 6 (CTA)\nGet +1 from $3.99 · eFone.app Official",
        ],
        "caption": """Calling US clients from Pakistan?

They see your local number and skip.

Switch to a real +1 caller ID from $3.99/mo.
Add unlimited US/Canada calling from $9.99.

Link in bio → eFone.app
#CallUSClients #USNumber #FreelancerPakistan #VoIP #eFone""",
    },
    {  # W4
        "topic": "Real US/Canada number from $3.99",
        "kw": "Get a real US or Canada number from $3.99",
        "slides": [
            "Page 1 (Hook)\nHeadline: Real US/Canada Number\nSub: From $3.99/mo — not a fake app line",
            "Page 2\nDedicated +1 for calls, SMS & voicemail",
            "Page 3\nReceive OTP verification on your number",
            "Page 4\nFree eFone-to-eFone calls worldwide",
            "Page 5 (Proof)\nUnlimited US/CA calling add-on $9.99 · Cancel anytime",
            "Page 6 (CTA)\nGet your number · eFone.app · Install now",
        ],
        "caption": """Real US or Canada number — from $3.99/mo.

✓ Calls + SMS + OTP
✓ Visual voicemail
✓ No SIM required
✓ Unlimited US/CA calling from $9.99

Official app: eFone.app
#VirtualNumber #USNumber #CanadaNumber #eFone""",
    },
    {  # W5
        "topic": "Setup your number in 3 minutes",
        "kw": "how to get us phone number without sim",
        "slides": [
            "Page 1 (Hook)\nHeadline: US Number in 3 Minutes\nSub: No SIM · No US address needed",
            "Page 2\nStep 1 — Install eFone.app & sign up",
            "Page 3\nStep 2 — Select US or Canada number plan",
            "Page 4\nStep 3 — Start calling & receiving SMS/OTP",
            "Page 5 (Proof)\nWorks on Wi‑Fi from PK, India, Bangladesh",
            "Page 6 (CTA)\nFrom $3.99/mo · eFone.app Official",
        ],
        "caption": """3-minute setup — US or Canada number, no SIM.

1. Install eFone.app
2. Pick your +1 line ($3.99/mo)
3. Call & receive OTP instantly

Save for later setup 📌
#SecondPhoneNumber #NoSIM #USNumber #eFone""",
    },
    {  # W6
        "topic": "Second line for work, keep personal private",
        "kw": "second line for work",
        "slides": [
            "Page 1 (Hook)\nHeadline: Second Line for Work\nSub: Keep personal number private",
            "Page 2\nStop giving clients your personal WhatsApp number",
            "Page 3\nDedicated US/Canada line for Upwork & Fiverr",
            "Page 4\nVoicemail & SMS stay on work line only",
            "Page 5 (Proof)\nFrom $3.99/mo · No second phone needed",
            "Page 6 (CTA)\nGet work line · eFone.app",
        ],
        "caption": """One phone. Two lines. Zero drama.

Work: US/Canada +1 on eFone
Personal: stays personal

From $3.99/mo. No contract.
#SecondLine #WorkLife #Freelancer #eFone""",
    },
    {  # W7
        "topic": "US number for Upwork and Fiverr clients",
        "kw": "phone number for upwork clients",
        "slides": [
            "Page 1 (Hook)\nHeadline: Upwork & Fiverr Need a US Line\nSub: Calls + OTP on one number",
            "Page 2\nVerify platforms with SMS on your +1",
            "Page 3\nCall clients — professional US/Canada caller ID",
            "Page 4\nKeep gig work separate from family calls",
            "Page 5\nFree eFone-to-eFone when both users have app",
            "Page 6 (Proof)\nNumber from $3.99 · Unlimited US/CA from $9.99",
            "Page 7 (CTA)\nStart on eFone.app · Install now",
        ],
        "caption": """Upwork or Fiverr freelancer?

You need a US/Canada number for:
→ OTP / SMS verification
→ Client calls with +1 caller ID
→ Privacy from personal number

From $3.99/mo on eFone.app (Official)
#Upwork #Fiverr #USNumber #Freelancer #eFone""",
    },
    {  # W8
        "topic": "Unlimited US/CA calling add-on $9.99",
        "kw": "unlimited us canada calling",
        "slides": [
            "Page 1 (Hook)\nHeadline: Unlimited US & Canada Calling\nSub: Add-on from $9.99/mo",
            "Page 2\nBase: US/Canada number from $3.99/mo",
            "Page 3\nAdd-on: call US & Canada as much as you need",
            "Page 4\nPerfect for daily client calls & follow-ups",
            "Page 5 (Proof)\nHD over Wi‑Fi · No per-minute surprise bills",
            "Page 6 (CTA)\nGet number first · eFone.app",
        ],
        "caption": """Already have your eFone number?

Add unlimited US & Canada calling from $9.99/mo.

No credit packs. No confusion.
Number from $3.99 + calling add-on $9.99.

eFone.app — Official
#UnlimitedCalling #USNumber #CanadaNumber #eFone""",
    },
    {  # W9
        "topic": "US number for freelancers in India",
        "kw": "best app to get a US number in India",
        "slides": [
            "Page 1 (Hook)\nHeadline: US Number for India Freelancers\nSub: Upwork · Remote US clients",
            "Page 2\nGet +1 from India — no US visa needed",
            "Page 3\nReceive OTP & client SMS on US/Canada line",
            "Page 4\nCall US clients with local-looking caller ID",
            "Page 5 (Proof)\nFrom $3.99/mo · Works on Wi‑Fi/data",
            "Page 6 (CTA)\nInstall eFone.app · Official",
        ],
        "caption": """Freelancers in India 🇮🇳 — US clients want a +1.

Get US or Canada number from $3.99/mo.
Unlimited US/CA calling from $9.99.

No SIM. Setup in minutes.
#IndiaFreelancer #USNumber #UpworkIndia #eFone""",
    },
    {  # W10
        "topic": "Canada number for freelance work",
        "kw": "canada virtual phone number",
        "slides": [
            "Page 1 (Hook)\nHeadline: Need a Canada Number?\nSub: For freelance & remote work",
            "Page 2\nReal +1 Canada line — calls, SMS, OTP",
            "Page 3\nGreat for Toronto/Vancouver remote clients",
            "Page 4\nSame app: US or Canada — you choose",
            "Page 5 (Proof)\nFrom $3.99/mo · Unlimited CA/US from $9.99",
            "Page 6 (CTA)\nGet Canada number · eFone.app",
        ],
        "caption": """Working with Canadian clients?

Get a Canada virtual number from $3.99/mo.
Calls, SMS, OTP — one app.

Unlimited US/Canada calling add-on $9.99.
#CanadaNumber #Freelancer #RemoteWork #eFone""",
    },
    {  # W11
        "topic": "US number Bangladesh — start calling clients",
        "kw": "us phone number bangladesh",
        "slides": [
            "Page 1 (Hook)\nHeadline: Bangladesh → US Client Calls\nSub: Real +1 from Dhaka or anywhere",
            "Page 2\nNo US address · No SIM card required",
            "Page 3\nReceive verification SMS on your US line",
            "Page 4\nCall US/Canada clients with trusted caller ID",
            "Page 5 (Proof)\nFrom $3.99/mo · Wi‑Fi calling HD quality",
            "Page 6 (CTA)\nStart today · eFone.app Official",
        ],
        "caption": """Freelancers in Bangladesh 🇧🇩

Get a US or Canada number from $3.99/mo.
Call clients. Receive OTP. Keep personal number private.

eFone.app — link in bio
#BangladeshFreelancer #USNumber #RemoteWork #eFone""",
    },
    {  # W12
        "topic": "Value stack: number + calls + no contract",
        "kw": "real us phone number",
        "slides": [
            "Page 1 (Hook)\nHeadline: Everything in One App\nSub: eFone Personal — simple pricing",
            "Page 2\nUS/Canada number — from $3.99/mo",
            "Page 3\nCalls · SMS · OTP · Visual voicemail",
            "Page 4\nUnlimited US/CA calling — from $9.99/mo add-on",
            "Page 5\nFree eFone-to-eFone calls worldwide",
            "Page 6 (Proof)\nNo contract · Cancel anytime · eFone.app Official",
            "Page 7 (CTA)\nGet started from $3.99 · Install now",
        ],
        "caption": """Month 3 recap — what you get with eFone Personal:

📞 US/Canada number from $3.99
📱 SMS + OTP on your line
🌍 Unlimited US/CA calling from $9.99
🆓 Free eFone-to-eFone calls

No contract. Official: eFone.app
#VirtualNumber #Freelancer #USNumber #eFone""",
    },
]

POST_DATA = [
    {  # W1
        "topic": "Pricing: from $3.99 + Unlimited calling $9.99",
        "kw": "unlimited us canada calling",
        "image": "Line 1: Simple pricing. No surprises.\nLine 2: US/Canada number from $3.99/mo\nLine 3: Unlimited US/CA calling from $9.99/mo\nFooter: eFone.app · Official",
        "caption": """Transparent pricing — no credit packs.

US/Canada number: from $3.99/mo
Unlimited US/CA calling add-on: from $9.99/mo

Install eFone.app · link in bio
#USNumber #Pricing #Freelancer #eFone""",
    },
    {  # W2
        "topic": "No SIM. No US address. Number in minutes.",
        "kw": "how to get us phone number without sim",
        "image": "Line 1: No SIM card needed\nLine 2: No US or Canada address\nLine 3: Your +1 line in minutes\nFooter: From $3.99/mo · eFone.app",
        "caption": """You don't need to move abroad for a US number.

No SIM. No US address.
Pick US or Canada → start calling from $3.99/mo.

#VirtualNumber #NoSIM #USNumber #eFone""",
    },
    {  # W3
        "topic": "US clients answer when they see a +1 number",
        "kw": "US number for client calls",
        "image": "Line 1: +1 caller ID = higher answer rate\nLine 2: Call from PK / IN / BD\nLine 3: Clients see a US or Canada number\nFooter: eFone.app",
        "caption": """Cold call from a local code? Ignored.

Call from a real +1? Answered.

Get your US/Canada line from $3.99/mo.
#ClientCalls #USNumber #Freelancer #eFone""",
    },
    {  # W4
        "topic": "Keep personal number private — second line for work",
        "kw": "second line for work",
        "image": "Line 1: Work line ≠ Personal line\nLine 2: US/Canada number for clients\nLine 3: WhatsApp stays personal\nFooter: From $3.99 · eFone.app",
        "caption": """Stop mixing client calls with family WhatsApp.

Second line for work — from $3.99/mo.
Keep your personal number private.

#SecondLine #Freelancer #Privacy #eFone""",
    },
    {  # W5
        "topic": "Freelancers in PK: get a USA number for client calls",
        "kw": "how to get a USA phone number in Pakistan",
        "image": "Line 1: Pakistan freelancers 🇵🇰\nLine 2: Get a USA +1 for client work\nLine 3: From $3.99/mo · No SIM\nFooter: eFone.app Official",
        "caption": """Pakistani freelancer? US clients expect a +1.

Get yours from $3.99/mo on eFone.app.
Unlimited US/CA calling from $9.99.

#FreelancerPakistan #USNumber #Upwork #eFone""",
    },
    {  # W6
        "topic": "India freelancers: US number for Upwork clients",
        "kw": "how to get a US phone number from India",
        "image": "Line 1: India freelancers 🇮🇳\nLine 2: US number for Upwork & calls\nLine 3: OTP + SMS on your +1 line\nFooter: From $3.99 · eFone.app",
        "caption": """India-based Upwork freelancer?

US/Canada number from $3.99/mo.
Receive OTP. Call clients with +1 caller ID.

#IndiaFreelancer #Upwork #USNumber #eFone""",
    },
    {  # W7
        "topic": "Bangladesh: USA number for freelancing",
        "kw": "how to get a USA number in Bangladesh",
        "image": "Line 1: Bangladesh freelancers 🇧🇩\nLine 2: USA/Canada number for gigs\nLine 3: Wi‑Fi calling · From $3.99\nFooter: eFone.app",
        "caption": """Freelancing from Bangladesh?

Get a US or Canada number from $3.99/mo.
Call international clients professionally.

#BangladeshFreelancer #USNumber #eFone""",
    },
    {  # W8
        "topic": "Wifi + US number = call clients from anywhere",
        "kw": "wifi calling us number",
        "image": "Line 1: HD calls over Wi‑Fi\nLine 2: US/Canada number on your phone\nLine 3: Home · café · co-working\nFooter: eFone.app · From $3.99",
        "caption": """Good Wi‑Fi + eFone = client calls anywhere.

No SIM swap. Real +1 line from $3.99/mo.
Unlimited US/CA calling from $9.99.

#WiFiCalling #USNumber #RemoteWork #eFone""",
    },
    {  # W9
        "topic": "What is a virtual US phone number?",
        "kw": "virtual us phone number",
        "image": "Line 1: Virtual ≠ Fake\nLine 2: Real +1 for calls, SMS, OTP\nLine 3: Runs in an app — no SIM\nFooter: eFone.app · $3.99/mo",
        "caption": """Virtual US number = real +1 line in an app.

Use it for client calls, SMS, and OTP verification.
From $3.99/mo on eFone.app.

#VirtualNumber #USPhoneNumber #eFone""",
    },
    {  # W10
        "topic": "Second phone number app — what to look for",
        "kw": "second phone number app",
        "image": "Line 1: Checklist for freelancers\nLine 2: ✓ Real US/CA number\nLine 3: ✓ OTP/SMS · ✓ No contract\nFooter: eFone.app Official",
        "caption": """Picking a second number app? Look for:

✓ Real US/Canada +1
✓ OTP & SMS receive
✓ Clear pricing ($3.99 / $9.99)
✓ No competitor lock-in

eFone.app — Official
#SecondPhoneNumber #App #Freelancer #eFone""",
    },
    {  # W11
        "topic": "LLC abroad? You still need a US contact number",
        "kw": "us phone number for llc",
        "image": "Line 1: LLC in the US?\nLine 2: You still need a +1 contact line\nLine 3: Banks, clients, vendors call this\nFooter: From $3.99 · eFone.app",
        "caption": """US LLC from abroad?

You need a reliable US contact number for banks, vendors, and clients.

From $3.99/mo · eFone.app
#LLC #USNumber #Entrepreneur #eFone""",
    },
    {  # W12
        "topic": "Month wrap: install eFone.app Official",
        "kw": "virtual phone number app",
        "image": "Line 1: 3 months of freelancer tips\nLine 2: Ready for your US/Canada line?\nLine 3: From $3.99/mo · Install now\nFooter: eFone.app · Official app",
        "caption": """3-month content wrap 🎯

If you saved our tips — time to get your number.

US/Canada from $3.99/mo.
Unlimited US/CA calling from $9.99.

Official app only: eFone.app
#USNumber #Freelancer #eFone""",
    },
]

REEL_DATA = [
    {  # W1
        "topic": "How to buy USA/Canada number from Pakistan",
        "kw": "how to buy a Canada/USA number from Pakistan",
        "seconds": 45,
        "hook": "Pakistani freelancer? Here's how to get a US number in under 3 minutes.",
        "problem": "Clients don't pick up when they see a +92 number.",
        "demo": "Screen-record: App Store → eFone → sign up → pick US number → show dialer with +1.",
        "on_screen": ["US number from Pakistan?", "Install eFone.app", "Pick US or Canada", "From $3.99/mo", "eFone.app Official"],
        "caption": """How to buy a USA/Canada number from Pakistan (45s walkthrough)

From $3.99/mo · No SIM · eFone.app Official
#USNumberPakistan #Reels #Freelancer #eFone""",
    },
    {  # W2
        "topic": "Get your US number in 3 minutes",
        "kw": "second phone number app",
        "seconds": 40,
        "hook": "3 minutes. One app. Real US number.",
        "problem": "Still using personal WhatsApp for Upwork clients?",
        "demo": "Fast cuts: install → account → number selection → first test call.",
        "on_screen": ["3 min setup", "No SIM needed", "US/Canada +1", "$3.99/mo", "Link in bio"],
        "caption": """US number in 3 minutes — screen demo.

eFone.app · From $3.99/mo
#SecondPhoneNumber #USNumber #Reels #eFone""",
    },
    {  # W3
        "topic": "Call a US client from Pakistan (live demo)",
        "kw": "call us clients from pakistan",
        "seconds": 50,
        "hook": "Watch me call a US client from Lahore — they see +1.",
        "problem": "Local caller ID kills your answer rate.",
        "demo": "Place real or staged call; show outgoing +1 on screen; mention Wi‑Fi.",
        "on_screen": ["Calling from PK", "Client sees +1", "HD Wi‑Fi call", "Unlimited from $9.99", "eFone.app"],
        "caption": """Live demo: calling a US client from Pakistan with eFone.

Number from $3.99 · Unlimited US/CA from $9.99
#CallUSClients #FreelancerPakistan #eFone""",
    },
    {  # W4
        "topic": "Unlimited US/CA calling add-on $9.99",
        "kw": "unlimited us canada calling",
        "seconds": 35,
        "hook": "Call the US & Canada unlimited — $9.99 add-on.",
        "problem": "Tired of per-minute credits?",
        "demo": "Show pricing screen: $3.99 number + $9.99 unlimited add-on.",
        "on_screen": ["Number $3.99", "Unlimited $9.99", "No surprise bills", "eFone Personal", "Official app"],
        "caption": """Unlimited US & Canada calling add-on explained in 35s.

eFone.app — Official
#UnlimitedCalling #USNumber #eFone""",
    },
    {  # W5
        "topic": "SMS + voicemail on your US number",
        "kw": "receive sms usa",
        "seconds": 40,
        "hook": "Your US number can receive SMS & OTP — here's proof.",
        "problem": "Platforms send verification codes — you need a real inbox.",
        "demo": "Show incoming SMS/OTP notification on US line + voicemail screen.",
        "on_screen": ["Receive SMS", "OTP verify", "Visual voicemail", "One US/CA line", "eFone.app"],
        "caption": """SMS + OTP + voicemail on your US/Canada number.

From $3.99/mo · eFone.app
#OTP #SMS #USNumber #eFone""",
    },
    {  # W6
        "topic": "Second line for freelancers",
        "kw": "freelancer phone number",
        "seconds": 35,
        "hook": "Freelancers: stop giving clients your personal number.",
        "problem": "One number for everything = no boundaries.",
        "demo": "Split screen: personal phone vs eFone work line with +1.",
        "on_screen": ["Work line", "Personal stays private", "From $3.99", "Upwork · Fiverr", "eFone.app"],
        "caption": """Second line for freelancers — 35s.

US/Canada from $3.99/mo
#Freelancer #SecondLine #eFone""",
    },
    {  # W7
        "topic": "Canada number for freelance work",
        "kw": "canada virtual phone number",
        "seconds": 40,
        "hook": "Need a Canada number for freelance clients?",
        "problem": "Canadian clients want a local +1 — not your personal cell.",
        "demo": "Select Canada in app → show number → sample outbound call.",
        "on_screen": ["Canada +1", "Freelance ready", "SMS & calls", "$3.99/mo", "eFone.app"],
        "caption": """Canada virtual number for freelancers — setup demo.

eFone.app Official
#CanadaNumber #Freelancer #eFone""",
    },
    {  # W8
        "topic": "Full eFone app walkthrough",
        "kw": "virtual phone number app",
        "seconds": 60,
        "hook": "Full eFone Personal walkthrough in 60 seconds.",
        "problem": "Too many apps — here's one for number + calls + SMS.",
        "demo": "Complete tour: home → dialer → messages → voicemail → settings → pricing.",
        "on_screen": ["eFone tour", "Calls", "SMS/OTP", "Voicemail", "From $3.99", "eFone.app"],
        "caption": """60s full app walkthrough — eFone Personal.

Official: eFone.app
#AppDemo #VirtualNumber #eFone""",
    },
    {  # W9
        "topic": "US number India — setup on phone",
        "kw": "best app to get a US number in India",
        "seconds": 45,
        "hook": "India freelancer — get a US number on your phone now.",
        "problem": "US clients expect +1 on calls and contracts.",
        "demo": "Install from Play/App Store in India → pick US → test SMS receive.",
        "on_screen": ["India → US number", "Upwork ready", "OTP on +1", "$3.99/mo", "eFone.app"],
        "caption": """US number setup for India freelancers (45s).

eFone.app · Official
#IndiaFreelancer #USNumber #eFone""",
    },
    {  # W10
        "topic": "Bangladesh freelancer gets USA number",
        "kw": "how to get a USA number in Bangladesh",
        "seconds": 45,
        "hook": "Bangladesh → USA number in minutes. No SIM.",
        "problem": "International clients want a US line, not personal BD number.",
        "demo": "BD context hook → app signup → US number active → first call.",
        "on_screen": ["BD freelancer", "USA +1 line", "Wi‑Fi calls", "From $3.99", "eFone.app"],
        "caption": """Bangladesh freelancer gets a USA number — walkthrough.

eFone.app Official
#BangladeshFreelancer #USNumber #eFone""",
    },
    {  # W11
        "topic": "No SIM needed — US number abroad",
        "kw": "how to get us phone number without sim",
        "seconds": 35,
        "hook": "No SIM. No US address. Still get a +1.",
        "problem": "People think you need a physical SIM in America.",
        "demo": "Show app-only setup; emphasize Wi‑Fi/data calling.",
        "on_screen": ["No SIM", "No US address", "Real +1", "$3.99/mo", "eFone.app"],
        "caption": """US number abroad without a SIM — 35s.

eFone.app
#NoSIM #VirtualNumber #eFone""",
    },
    {  # W12
        "topic": "Why freelancers need a +1 number",
        "kw": "us number for freelancers",
        "seconds": 40,
        "hook": "If you freelance for US clients — you need this.",
        "problem": "Trust, OTP, and answer rate all suffer without +1.",
        "demo": "Talking head + b-roll: Upwork logo area (no trademark abuse) → app → +1 call.",
        "on_screen": ["Freelancers need +1", "OTP + calls", "From $3.99", "Free eFone-to-eFone", "Install now"],
        "caption": """Why freelancers need a +1 number — 40s recap.

Month 3 CTA: eFone.app · From $3.99/mo
#Freelancer #USNumber #eFone""",
    },
]

MARKETER_OPS = {
    1: "GUIDE — Week 1\n1. Join these 5 Facebook groups (search & request join):\n   · Upwork Pakistan Freelancers\n   · Fiverr Sellers Pakistan\n   · Remote Work Pakistan\n   · Freelancers India (US clients)\n   · Bangladesh Freelancers Community\n2. Read group rules — no spam links on day 1.\n3. Introduce yourself as eFone team sharing US-number tips (value first).\n4. Track group names + join date in sheet.",
    4: "GUIDE — Week 4\n1. Pick top 3 Month 1 Reels by views/saves.\n2. Upload same files to TikTok + YouTube Shorts within 24h.\n3. Use identical caption; adjust hashtags per platform.\n4. Pin comment: Official app eFone.app · from $3.99/mo.",
    5: "GUIDE — Week 5\n1. Export analytics: best hook, best geo, best CTA from Month 1 Reels.\n2. Brief designer on winning visual style for Month 2.\n3. Draft Meta ad angles (3 variants): PK freelancer / OTP use case / $3.99 price.\n4. Do NOT launch ads until /personal + pricing pages live.",
    8: "GUIDE — Week 8\n1. Spreadsheet: each Week 1–8 post — reach, saves, link clicks.\n2. Mark WIN / KILL for formats.\n3. Double down: top carousel + top reel topic for Month 3.\n4. Share 1-page summary with writer + designer.",
    9: "GUIDE — Week 9\n1. Clone winning Reel format (hook structure + pacing) for Weeks 9–12.\n2. Schedule 3 Reels/week minimum.\n3. Test one Urdu/English mix hook for PK audience.\n4. CTA always: eFone.app Official · $3.99.",
    12: "GUIDE — Week 12\n1. Export Keyword Bank — which phrases have content live.\n2. Review App Store / Play Store rank movement (manual search).\n3. List top 5 blogs + top 3 Reels — propose Month 4 repeat.\n4. Present 3-month ROI: installs, link clicks, reviews gained.",
}

# (week, title, priority, description) — marketer · see Influencer Marketing section in portal
INFLUENCER_TASKS = [
    (2, "Influencer (Free): Build creator list + barter offer sheet", "high", """GUIDE — Free barter setup (see portal → Influencer Marketing → Section A)

1. BUILD LIST (50 creators minimum):
   Columns: Name · Platform · Handle · Followers · Geo (PK/IN/BD) · Niche · Email/DM · Status
   Sources: Instagram #UpworkPakistan #FreelancerPakistan #FreelancerIndia · TikTok same · YouTube "freelance Pakistan"
   Filter: posted in last 30 days · tutorial/tool content · NOT meme-only accounts

2. BARER OFFER SHEET (internal doc — copy from portal):
   Tier 1: 1 month FREE US/Canada number ($3.99 value) → 1 Reel 30–60s
   Tier 2: 1 month number + 1 month Unlimited US/CA calling ($9.99) → Reel + 3 Stories
   Tier 3: 3 months (approval only) → YouTube or 2 Reels/month

3. TRACKING SHEET headers: Creator · Tier · Account provisioned? · Video URL · Publish date · Views @7d · Notes

CTA: Sheet live + shared with team before Week 3 outreach."""),

    (3, "Influencer (Free): Outreach first 20 creators", "high", """GUIDE — DM / email wave 1

1. Pick top 20 from list (10 PK · 5 IN · 5 BD) — micro 1k–25k preferred for free tier.

2. PASTE outreach (portal → Influencer → Free brief template). Personalize first line with their last Reel topic.

3. OFFER: Tier 1 default. Tier 2 only if 10k+ and engagement rate looks strong.

4. LOG every message: Sent date · Reply Y/N · Tier offered · Next follow-up date

5. FOLLOW-UP rule: if no reply in 3 days → 1 short follow-up. Max 2 touches then move on.

TARGET: 5+ positive replies this week.

Rules: No competitor names · No fake OTP promises · Official app eFone.app only."""),

    (4, "Influencer (Free): Onboard first 3 creators + send video brief", "critical", """GUIDE — Activate free accounts + brief

FOR EACH AGREED CREATOR (goal: 3 this week):
1. Collect: full name · email for eFone account · preferred US or Canada · platform handles
2. Request comp account from ops/admin — 1 month number plan (Tier 1) or + unlimited (Tier 2)
3. Confirm they installed app + number active — screenshot proof
4. SEND VIDEO BRIEF:
   Hook options (pick one):
   · "How I call US clients from [Pakistan/India/BD] with a +1"
   · "US number for Upwork — no SIM setup"
   · "Second line for freelance work"
   Must show: install → pick number → call OR SMS screen
   Must say: "Official eFone.app · from $3.99/mo after free month"
   Length: 30–60s · vertical · captions on
5. Set publish deadline: within 14 days of activation
6. Add to tracking sheet

CTA: 3 creators live on free plan with signed brief (WhatsApp OK)."""),

    (5, "Influencer (Free): Follow up + onboard 3 more creators", "high", """GUIDE — Wave 2 free onboarding

1. Follow up all Week 3 outreach — target 3 additional YES replies (total pipeline 6+ active)

2. Onboard same as Week 4 checklist (comp account + brief + deadline)

3. CHASE Week 4 creators: remind publish date · offer hook help if stuck

4. Prepare @efoneapp repost plan for when first video lands (Story reshare + caption credit)

TARGET: 6 creators on free plan · at least 1 video submitted for review by end of week."""),

    (6, "Influencer (Free): Publish + repost first creator videos", "high", """GUIDE — Go live with creator content

1. REVIEW submitted videos before they post:
   ✓ Shows real eFone app · ✓ Says eFone.app Official · ✓ Mentions $3.99 after free month
   ✗ No competitor names · ✗ No "free forever" claim
   Request edits if needed — max 1 revision round.

2. After publish: save URL · screenshot views at 24h and 7d

3. REPOST from @efoneapp:
   · Story share with "Creator spotlight"
   · Optional feed repost with credit line

4. PIN best comment on creator post: "Official app — eFone.app · US/Canada from $3.99/mo"

5. Update tracking sheet — mark WIN if 2k+ views @7d (nano) or 10k+ (micro)

TARGET: 3–5 creator videos live · metrics logged."""),

    (7, "Influencer: Free pilot ROI review + paid rate card", "high", """GUIDE — Decide who gets paid (portal Section B)

1. SCORE each free video:
   Views @7d · Saves · Comments quality · Did creator audience ask "how to get?"
   Tag: RENEW (paid candidate) · FREE AGAIN · STOP

2. BUILD PAID RATE CARD (internal):
   Nano 1k–10k: $25–$75 / Reel
   Micro 10k–50k: $75–$200 / Reel
   Mid 50k–150k: $200–$500 + free plan
   Rule: only pay creators who already published free video OR show 2+ similar brand Reels

3. DRAFT 1-page paid agreement (WhatsApp acceptable):
   Deliverable · fee · 50% on publish / 50% after 7d metrics · usage rights 90 days for Meta ads if fee ≥$100

4. Shortlist top 3 for paid Week 8 outreach

CTA: Rate card approved · top 3 list ready."""),

    (8, "Influencer (Paid): Close first 2 nano deals", "critical", """GUIDE — First paid creator contracts

1. Contact top 3 from Week 7 — offer paid nano package ($25–$75) using their FREE video script that worked

2. NEGOTIATE:
   · 1 Reel + 2 Stories · bio link eFone.app 7 days
   · Payment: JazzCash/bank/PayPal as available · 50/50 split
   · Ad usage rights if paying ≥$100

3. Send paid brief add-ons (portal Section B): hook · demo · price · CTA · #ad disclosure required for paid

4. Set publish window: Week 9

TARGET: 2 signed paid deals · dates confirmed."""),

    (9, "Influencer (Paid): Wave 1 — creators publish", "high", """GUIDE — Paid content goes live

1. Remind creators 48h before publish — send final CTA line + link

2. Review draft if they share pre-publish

3. Day of publish: monitor · engage first 10 comments · Story reshare from @efoneapp

4. Track: paid spend · views @24h/@7d · link clicks (if trackable) · store installs spike

5. Compare to organic Reels baseline — tag WIN/KILL for paid scale decision

TARGET: 2 paid Reels live · metrics in sheet."""),

    (10, "Influencer (Paid): Whitelist top video for Meta ads", "high", """GUIDE — Turn best influencer clip into ad

1. Pick #1 performer from free + paid (highest saves + completion rate)

2. Get written permission for Meta whitelisting (should be in paid agreement)

3. Hand off to ads lead: 9:16 file + caption + landing /personal

4. Run small test: $10/day · PK 22–38 · Upwork/Fiverr interests · 5 days

5. Kill if CPA > 2× target · scale if CPA < $1.50 number purchase

CTA: Whitelist live OR documented reason not to run."""),

    (11, "Influencer: Wave 2 — expand geo (IN/BD paid + free)", "medium", """GUIDE — Second market wave

1. FREE: onboard 2 new creators (1 India · 1 Bangladesh) — Tier 1 barter

2. PAID: 1 micro deal in India OR Bangladesh ($75–$150) using winning script translated/adapted

3. Localize hook: Hindi/Urdu/Bengali optional for first 3 seconds — English captions rest

4. Cross-post winning PK creator video to TikTok if not done yet

TARGET: 2 new geo videos live · 1 paid IN/BD test."""),

    (12, "Influencer: 3-month report — renew / kill list", "medium", """GUIDE — Influencer channel review

1. EXPORT sheet: all creators · free vs paid · spend · best views · estimated installs

2. RENEW list (Month 4): top 3 creators for repeat paid · preferred tier/fee

3. KILL list: creators with <1k views or off-brand content — do not re-contact

4. RECOMMEND budget: suggest Month 4 paid influencer budget based on best CPA

5. Present 1-page summary to team with 2 example video links

CTA: Report shared · renew/kill decisions documented."""),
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
     "GUIDE — 5 screens\n1. Hero: Get a real US or Canada number\n2. Price: from $3.99\n3. Use case: Call US clients\n4. Features: Calls / SMS / OTP / Voicemail\n5. Setup in under 3 minutes\nAvoid: group call, Business tier pricing, enterprise features."),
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


def carousel_guide(data):
    slides_txt = "\n".join(data["slides"])
    return f"""CAROUSEL GUIDE — {len(data["slides"])} pages
Keyword: {data["kw"]}
Topic: {data["topic"]}

SLIDES (copy text onto each page — designer fills visuals):
{slides_txt}

DESIGN NOTES:
- Colors: blue #2563eb + cyan #0891b2 + white · max 6–8 words per headline
- Page 1 = stop scroll · last page = CTA only · mobile-readable type
- No competitor logos or brand names

CAPTION (Instagram / Facebook — paste as-is):
{data["caption"]}

HASHTAGS (add 2–4 from bank if needed): #VirtualNumber #USNumber #Freelancer #eFone"""


def post_guide(data):
    return f"""STATIC POST — FINAL COPY
Keyword: {data["kw"]}

IMAGE TEXT (put on creative exactly):
{data["image"]}

LAYOUT: Full-bleed brand background · phone mock optional · high contrast · logo bottom-right

CAPTION (paste as-is):
{data["caption"]}"""


def reel_guide(data):
    s = data["seconds"]
    cards = "\n".join(f"{i}. {t}" for i, t in enumerate(data["on_screen"], 1))
    return f"""REEL / VIDEO GUIDE — {s} seconds
Keyword: {data["kw"]}
Topic: {data["topic"]}

HOOK (0–3s — say or show on screen):
{data["hook"]}

PROBLEM (3–8s):
{data["problem"]}

DEMO / B-ROLL (8–{s - 10}s):
{data["demo"]}

PRICE BEAT (~{s - 12}s):
US/Canada number from $3.99/mo · Unlimited US/CA calling add-on from $9.99/mo

CTA (last 3s):
eFone.app — Official · Link in bio · Install now

ON-SCREEN TEXT CARDS:
{cards}

EDITING:
- 9:16 vertical · 1080×1920 · jump cuts every 1.5–2s
- Burned-in captions · soft brand music −18dB · 2s end card with logo

CAPTION (paste as-is):
{data["caption"]}"""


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
        c_data = CAROUSEL_DATA[w - 1]
        tasks.append(dict(
            team_role="designer",
            title=f"Carousel: {c_data['topic']}",
            task_type="carousel",
            priority="high",
            status="todo",
            week_number=w,
            description=carousel_guide(c_data),
        ))
        # post
        p_data = POST_DATA[w - 1]
        tasks.append(dict(
            team_role="designer",
            title=f"Post: {p_data['topic']}",
            task_type="design",
            priority="medium",
            status="todo",
            week_number=w,
            description=post_guide(p_data),
        ))
        # reel
        r_data = REEL_DATA[w - 1]
        tasks.append(dict(
            team_role="marketer",
            title=f"Reel: {r_data['topic']} ({r_data['seconds']}s)",
            task_type="reel",
            priority="high",
            status="todo",
            week_number=w,
            description=reel_guide(r_data),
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
            description=MARKETER_OPS[w],
        ))

    for week, title, pri, desc in INFLUENCER_TASKS:
        tasks.append(dict(
            team_role="marketer",
            title=title,
            task_type="task",
            priority=pri,
            status="todo",
            week_number=week,
            description=desc,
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
