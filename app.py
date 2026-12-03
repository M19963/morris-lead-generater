
from flask import Flask, redirect, request, session, render_template_string
import requests, os, json, random
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "morris_lead_secret_2026_77ws9u8fzf1tow")

CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID", "77ws9u8fzf1tow")
CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET", "PASTE_YOUR_SECRET_HERE")
REDIRECT_URI = os.getenv("REDIRECT_URI", "https://morris-lead-generater.onrender.com/callback")

MEGALINK_URL = "https://olsplink.com/p/1/316210"
PAGE_NAME = "Morris Nama - Affiliat System"
TOKEN_FILE = "/tmp/linkedin_token.json"

# 4 rotating posts for OLSP - auto-post daily picks one randomly

# 8 rotating posts for OLSP - auto-post daily picks one randomly
POST_TEMPLATES = [
    f"""🚀 Earn your first commission online, even if you've never sold anything.

I used to think making money online was only for 'tech people'. Then I found one simple link that does the hard part.

With MegaLink you get paid $5 for each training video and $5 for each live class - up to $30 BEFORE you sell anything. That's more than 4x the $7 you pay.

- No product creation
- No funnel building  
- AI writes your posts
- Tracking automatic
- Live coaching Tue/Thu/Sat

From Lusaka to worldwide, beginners are getting proof. Want the link?
Comment 'INFO' or check: {MEGALINK_URL}

#AffiliateMarketing #SideHustle #MakeMoneyOnline #OLSP #MegaLink #WorkFromHome #Zambia""",

    f"""Most courses take your money and leave you alone. MegaLink pays you UP TO $30 BEFORE you sell anything.

2 videos x $5 = $10
4 live sessions x $5 = $20
Total $30 - more than 4x the $7 you pay today.

- Your personal tracked link
- Automatic click, lead & commission tracking
- 100% commissions on MegaLink
- AI Marketing Material Generator writes your posts
- Viral Hub - members help your post get seen
- 30-Day First Commission Challenge - one action a day

Thousands started with one link. Yours is ready today.
Check: {MEGALINK_URL}

#MakeMoneyOnline #OLSP #AffiliateMarketing #SideHustle""",

    f"""The gap that stops most people:

Typical course:
1. Build audience (you don't have)
2. Create daily content (you don't know what to post)
3. Drive traffic
4. Write persuasive posts
5. Set up funnel

You stop at step 1.

MegaLink loop:
1. AI creates (posts, hooks, captions)
2. Viral system shares (members engage)
3. Challenge guides (one action a day)
4. Link tracks (clicks, leads, commissions)

Create. Share. Engage. Repeat.

One link. One daily action.
Start: {MEGALINK_URL}

From Morris Nama - Lusaka, Zambia 🌍

#OLSP #MegaLink #WorkFromHome""",

    f"""Complete beginners are finally getting their first proof online.

Beverly: $16,000 in commissions - started as complete beginner with same MegaLink.
Andy: From uncertainty to consistent monthly commissions.

They had:
- One tracked link
- Free traffic training
- Live coaching Tue/Thu/Sat
- Willingness to take action

What they didn't need:
- Large audience
- Own products
- Paid ads
- Tech skills

The MegaLink: small early wins create momentum.

30-day guarantee - Give it 30 days or money back.

Want to see how it works?
👉 {MEGALINK_URL}

#AffiliateMarketing #MakeMoneyOnline #OLSP #SideHustle #Zambia #EarnOnline""",

    f"""I was skeptical too... $7 to make money online? Sounds too good.

Then I watched the 2 training videos inside MegaLink and got paid $5 each. That's $10 back instantly.

Then I joined 4 live classes - $5 each = $20 more.

$30 total - before I sold anything.

The system:
✅ Tracks every click on my link {MEGALINK_URL}
✅ Shows me where leads come from
✅ Pays 100% commissions
✅ AI writes my daily posts so I don't get stuck

From Lusaka, Zambia - working from my phone between jobs.

If you're tired of watching others win, comment 'HOW' or check my link.

#OLSP #MegaLink #Testimonial #AffiliateMarketing #Zambia""",

    f"""Is MegaLink legit? I get this question daily.

Facts:

- Price: $7 one-time (not monthly)
- You get: Tracked link + training + live coaching
- Payback: Up to $30 for completing training (2 videos + 4 lives)
- Commission: 100% on MegaLink sales
- Guarantee: 30 days money back
- Founder: Wayne Crow - 20+ years online
- Community: Thousands active daily in Viral Hub

What it is NOT:
❌ Get rich quick
❌ Pyramid (you get training + tools)
❌ Need to recruit friends

What it IS:
✅ Learn while you earn
✅ One link to share
✅ Done-for-you tracking

I use it. Link: {MEGALINK_URL}
Questions? Comment below.

#FAQ #OLSP #MegaLink #IsItLegit #AffiliateMarketing""",

    f"""From Lusaka, Zambia to worldwide 🌍

No office. No boss. Just my phone, my MegaLink, and 1 hour a day.

Morning routine:
- Check clicks on {MEGALINK_URL} 
- Post AI-generated content (1 click)
- Engage in Viral Hub (5 mins)
- Attend live training if I can (Tue/Thu/Sat)

Evening:
- See new leads tracked automatically
- Some watch training → I get $5
- Some join → I get commission

Not millions yet, but first commissions while learning? That's real.

If you're in Zambia, Africa, or anywhere - one link works everywhere.

Want same?
👉 {MEGALINK_URL}

#WorkFromHome #Lusaka #Zambia #OLSP #MegaLink #DigitalNomad #SideHustle""",

    f"""⏰ Last chance to see this?

LinkedIn doesn't show every post to everyone. So if you see this, take action.

The MegaLink offer:
- $7 today
- Get up to $30 back for training (2 vids + 4 lives)
- Keep 100% commissions
- 30-day guarantee

After 30 days, you either have proof or your money back. No risk.

But after you scroll, this post is gone in feed.

So:
1. Save this post
2. Click: {MEGALINK_URL}
3. Watch first video (get $5 back)
4. Comment 'STARTED' so I can help you

From Morris Nama - I reply to every comment.

#LastChance #OLSP #MegaLink #AffiliateMarketing #TakeAction #Zambia"""
]

def save_token(token, person_id):

def save_token(token, person_id):
    try:
        with open(TOKEN_FILE, 'w') as f:
            json.dump({"access_token": token, "person_id": person_id, "saved_at": datetime.now().isoformat()}, f)
        print(f"Token saved: person_id={person_id}")
    except Exception as e:
        print(f"Save token error: {e}")

def load_token():
    try:
        if os.path.exists(TOKEN_FILE):
            with open(TOKEN_FILE, 'r') as f:
                data = json.load(f)
                return data.get("access_token"), data.get("person_id")
    except Exception as e:
        print(f"Load token error: {e}")
    return None, None

def do_auto_post():
    """Daily auto-post job - runs at 7am Lusaka time"""
    token, person_id = load_token()
    if not token or not person_id:
        print("Daily auto-post: No token/person_id saved, skipping. User needs to login again.")
        return
    
    post_text = random.choice(POST_TEMPLATES)
    urn = f"urn:li:person:{person_id}"
    post_data = {
        "author": urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {"com.linkedin.ugc.ShareContent": {"shareCommentary": {"text": post_text},"shareMediaCategory": "NONE"}},
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
    }
    try:
        r = requests.post("https://api.linkedin.com/v2/ugcPosts", headers={"Authorization": f"Bearer {token}","Content-Type":"application/json"}, json=post_data)
        print(f"Daily auto-post result: {r.status_code} - {r.text[:200]}")
        # Save log
        with open("/tmp/auto_post_log.txt", "a") as log:
            log.write(f"{datetime.now()}: {r.status_code} - {r.text[:100]}\n")
    except Exception as e:
        print(f"Daily auto-post error: {e}")

# Scheduler - 7am Lusaka = 05:00 UTC (Lusaka is UTC+2)
scheduler = BackgroundScheduler()
scheduler.add_job(do_auto_post, 'cron', hour=5, minute=0, id='daily_post')  # 05:00 UTC = 07:00 CAT
# Also add a test job every 6 hours for free tier wake-up (optional)
scheduler.start()
print("Scheduler started - Daily post at 05:00 UTC (07:00 Lusaka)")

HTML = """
<!DOCTYPE html><html><head><title>Morris Lead Generater - Daily Auto</title>
<style>body{font-family:Arial;background:#0f1a2b;color:white;padding:20px} .card{background:#16223a;padding:20px;border-radius:14px;margin:14px 0;border:1px solid #22345e} button{background:#0a66c2;color:white;border:0;padding:12px 20px;border-radius:10px;cursor:pointer;font-weight:bold} .green{background:#22c55e;color:black} .ok{color:#22c55e} .warn{color:#facc15} textarea{width:95%;background:#0f1a2b;color:white;border:1px solid #22345e;border-radius:8px;padding:12px} .badge{background:#22c55e;color:black;padding:4px 10px;border-radius:20px;font-size:12px;font-weight:bold}</style>
</head><body>
<h1>✅ Morris Lead Generater - Daily Auto-Post <span class="badge">NEW</span></h1>
<div class="card">Client ID: <b>77ws9u8fzf1tow</b> | Status: {% if token %} <span class="ok">Connected - ID: {{ person_id }}</span> {% else %} <span class="warn">Not connected - Click Login</span> {% endif %}<br>MegaLink: {{ link }} | Page: {{ page }}<br>Daily Auto-Post: <b>07:00 AM Lusaka (CAT)</b> | 05:00 UTC | 4 rotating templates</div>

<div class="card"><h3>1. Login & Daily Setup</h3>
{% if not token %}
<a href="/login"><button>Login with LinkedIn</button></a>
{% else %}
<p class="ok">✅ Connected! Person URN: urn:li:person:{{ person_id }}</p>
<p>✅ Token saved for daily auto-post - Even when you close browser, it will post daily at 7am Lusaka!</p>
<a href="/auto-post"><button class="green">🚀 Post NOW (Test)</button></a>
<a href="/toggle-daily"><button>Toggle Daily: {{ daily_status }}</button></a>
<a href="/debug"><button>Debug</button></a>
<a href="/logs"><button>View Auto-Post Logs</button></a>
{% endif %}
</div>

<div class="card"><h3>2. Today's Post Preview (Rotates daily among 4 templates)</h3>
<textarea rows="14">{{ post }}</textarea>
<p><small>Tomorrow will pick a different template automatically. 8 templates total to avoid LinkedIn duplicate detection.</small></p>
</div>

<div class="card"><h3>3. How Daily Auto-Post Works (Free Tier Note)</h3>
<ul>
<li>✅ Scheduler runs at 05:00 UTC = 07:00 CAT Lusaka time</li>
<li>✅ Picks random template from 8 OLSP posts (to avoid spam filter)</li>
<li>✅ Posts to your LinkedIn automatically - even if your computer is off!</li>
<li>⚠️ Free Render spins down after 15 mins - First daily post may be 50 sec late, but will still post. Upgrade to $7/month if you want exact 7am.</li>
<li>⚠️ LinkedIn token expires after 60 days - You need to Login again every 2 months (LinkedIn rule)</li>
<li>✅ To stop daily: Click Toggle Daily or delete app</li>
</ul>
</div>

<div class="card"><h3>4. 8 Rotating Templates Included</h3>
<ol>
<li>Earn first commission - $30 before you sell</li>
<li>Most courses take money and leave you - MegaLink pays you</li>
<li>The gap - Why typical courses fail vs MegaLink loop</li>
<li>Case studies - Beverly $16k, beginners getting proof</li>
<li>Testimonial - I was skeptical too, got $30 back</li>
<li>FAQ - Is MegaLink legit? Facts</li>
<li>Lifestyle - From Lusaka to worldwide, phone + 1hr/day</li>
<li>Urgency - Last chance, save this post</li>
</ol>
<p>All include your MegaLink: {{ link }}</p>
</div>
</body></html>
"""

@app.route("/")
def home():
    token, person_id = load_token()
    # Also check session
    session_token = session.get("access_token")
    session_person = session.get("person_id")
    display_token = token or session_token
    display_person = person_id or session_person or "None"
    
    # Check if daily job is active
    try:
        job = scheduler.get_job('daily_post')
        daily_status = "ON ✅" if job else "OFF"
    except:
        daily_status = "Unknown"
    
    preview = random.choice(POST_TEMPLATES)
    return render_template_string(HTML, token=display_token, person_id=display_person, link=MEGALINK_URL, page=PAGE_NAME, post=preview, daily_status=daily_status)

@app.route("/login")
def login():
    auth_url = f"https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}&scope=openid%20profile%20w_member_social%20email&state=morris_nama"
    return redirect(auth_url)

@app.route("/callback")
def callback():
    code = request.args.get("code")
    if not code:
        return "No code", 400
    token_url = "https://www.linkedin.com/oauth/v2/accessToken"
    data = {"grant_type": "authorization_code","code": code,"redirect_uri": REDIRECT_URI,"client_id": CLIENT_ID,"client_secret": CLIENT_SECRET}
    r = requests.post(token_url, data=data)
    token_data = r.json()
    access_token = token_data.get("access_token")
    if not access_token:
        return f"Token error: {token_data}", 400
    
    session["access_token"] = access_token
    
    try:
        userinfo = requests.get("https://api.linkedin.com/v2/userinfo", headers={"Authorization": f"Bearer {access_token}"}).json()
        person_id = userinfo.get("sub")
        if person_id:
            session["person_id"] = person_id
            save_token(access_token, person_id)
        else:
            me = requests.get("https://api.linkedin.com/v2/me", headers={"Authorization": f"Bearer {access_token}"}).json()
            person_id = me.get("id")
            session["person_id"] = person_id
            save_token(access_token, person_id)
    except Exception as e:
        print(f"Error: {e}")
        session["person_id"] = None
    
    return redirect("/")

@app.route("/debug")
def debug():
    token, person_id = load_token()
    session_token = session.get("access_token")
    return f"<h3>Debug</h3><p>File token exists: {bool(token)}</p><p>File person_id: {person_id}</p><p>Session token: {bool(session_token)}</p><p>Session person_id: {session.get('person_id')}</p><a href='/'>Back</a>"

@app.route("/logs")
def logs():
    try:
        with open("/tmp/auto_post_log.txt", "r") as f:
            content = f.read()[-2000:]
    except:
        content = "No logs yet - daily posts will appear here after 7am"
    return f"<h3>Auto-Post Logs</h3><pre>{content}</pre><a href='/'>Back</a>"

@app.route("/toggle-daily")
def toggle_daily():
    job = scheduler.get_job('daily_post')
    if job:
        scheduler.remove_job('daily_post')
        return "Daily auto-post turned OFF <a href='/'>Back</a>"
    else:
        scheduler.add_job(do_auto_post, 'cron', hour=5, minute=0, id='daily_post')
        return "Daily auto-post turned ON - 07:00 Lusaka daily <a href='/'>Back</a>"

@app.route("/auto-post")
def auto_post():
    token, person_id = load_token()
    if not token:
        token = session.get("access_token")
    if not person_id:
        person_id = session.get("person_id")
    
    if not token or not person_id:
        return f"No token/person_id. Please <a href='/login'>Login again</a>"
    
    post_text = random.choice(POST_TEMPLATES)
    urn = f"urn:li:person:{person_id}"
    post_data = {
        "author": urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {"com.linkedin.ugc.ShareContent": {"shareCommentary": {"text": post_text},"shareMediaCategory": "NONE"}},
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
    }
    r = requests.post("https://api.linkedin.com/v2/ugcPosts", headers={"Authorization": f"Bearer {token}","Content-Type":"application/json"}, json=post_data)
    if r.status_code == 201:
        return f"<h3 style='color:green'>✅ SUCCESS! Daily template posted!</h3><pre>{r.text}</pre><p>Check LinkedIn now!</p><a href='/'>Back</a>"
    else:
        return f"<h3>Post Result {r.status_code}:</h3><pre>{r.text}</pre><a href='/'>Back</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)), debug=True)
