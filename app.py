
from flask import Flask, redirect, request, session, render_template_string
import requests, os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "morris_lead_secret_2026_77ws9u8fzf1tow")

CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID", "77ws9u8fzf1tow")
CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET", "PASTE_YOUR_SECRET_HERE")
REDIRECT_URI = os.getenv("REDIRECT_URI", "https://morris-lead-generater.onrender.com/callback")

MEGALINK_URL = "https://olsplink.com/p/1/316210"
PAGE_NAME = "Morris Nama - Affiliat System"

leads_db = []

TEMPLATES = {
    "post": f"""🚀 Earn your first commission online, even if you've never sold anything.

I used to think making money online was only for 'tech people'. Then I found one simple link that does the hard part.

With MegaLink you get paid $5 for each training video and $5 for each live class - up to $30 BEFORE you sell anything. That's more than 4x the $7 you pay.

- No product creation
- No funnel building  
- AI writes your posts
- Tracking automatic
- Live coaching Tue/Thu/Sat

From Lusaka to worldwide, beginners are getting proof. Want the link?

Comment 'INFO' or check: {MEGALINK_URL}

#AffiliateMarketing #SideHustle #MakeMoneyOnline #OLSP #MegaLink #WorkFromHome #Zambia"""
}

HTML = """
<!DOCTYPE html><html><head><title>Morris Lead Generater - Live</title>
<style>body{font-family:Arial;background:#0f1a2b;color:white;padding:20px} .card{background:#16223a;padding:20px;border-radius:14px;margin:14px 0;border:1px solid #22345e} button{background:#0a66c2;color:white;border:0;padding:12px 20px;border-radius:10px;cursor:pointer;font-weight:bold} .green{background:#22c55e;color:black} .ok{color:#22c55e} .warn{color:#facc15} textarea{width:95%;background:#0f1a2b;color:white;border:1px solid #22345e;border-radius:8px;padding:12px}</style>
</head><body>
<h1>✅ Morris Lead Generater - READY TO DEPLOY</h1>
<div class="card">Client ID: <b>77ws9u8fzf1tow</b> | Status: {% if token %} <span class="ok">Connected - {{ profile }}</span> {% else %} <span class="warn">Not connected - Click Login</span> {% endif %}<br>MegaLink: {{ link }} | Page: {{ page }}</div>

<div class="card"><h3>1. Login with LinkedIn</h3>
{% if not token %}
<a href="/login"><button>Login with LinkedIn</button></a>
<p>This will authorize auto-posting to your LinkedIn.</p>
{% else %}
<p class="ok">✅ Connected! You can now auto-post.</p>
<a href="/auto-post"><button class="green">🚀 Auto-Post MegaLink to LinkedIn NOW</button></a>
{% endif %}
</div>

<div class="card"><h3>2. Post Preview (Will be posted to your LinkedIn)</h3>
<textarea rows="14">{{ post }}</textarea>
</div>

<div class="card"><h3>3. After Posting - Leads</h3>
<p>After you auto-post, people who comment 'INFO' or 'interested' will be hot leads. Track them manually for now (LinkedIn API doesn't allow auto-reading comments without extra approval).</p>
<p>Total leads tracked: {{ total }}</p>
</div>

<div class="card"><h3>Deployment Checklist</h3>
<ul>
<li>✅ Client ID: 77ws9u8fzf1tow - Added</li>
<li>✅ Redirect URLs: Added (localhost + render)</li>
<li>✅ Products: Share on LinkedIn + Sign In - Added</li>
<li>⏳ Client Secret: Paste yours in .env (from Auth tab)</li>
<li>⏳ Deploy to Render.com - See guide</li>
</ul>
</div>
</body></html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, token=session.get("access_token"), profile=session.get("profile_name",""), link=MEGALINK_URL, page=PAGE_NAME, post=TEMPLATES["post"], total=len(leads_db))

@app.route("/login")
def login():
    auth_url = f"https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}&scope=openid%20profile%20w_member_social%20email&state=morris_nama"
    return redirect(auth_url)

@app.route("/callback")
def callback():
    code = request.args.get("code")
    if not code:
        return "No code - try again", 400
    token_url = "https://www.linkedin.com/oauth/v2/accessToken"
    data = {"grant_type": "authorization_code","code": code,"redirect_uri": REDIRECT_URI,"client_id": CLIENT_ID,"client_secret": CLIENT_SECRET}
    r = requests.post(token_url, data=data)
    token_data = r.json()
    access_token = token_data.get("access_token")
    if access_token:
        session["access_token"] = access_token
        session["profile_name"] = "Morris Nama"
        return redirect("/")
    return f"Token error: {token_data} <br>Check your Client Secret in .env", 400

@app.route("/auto-post")
def auto_post():
    token = session.get("access_token")
    if not token:
        return redirect("/login")
    # Get profile
    me = requests.get("https://api.linkedin.com/v2/me", headers={"Authorization": f"Bearer {token}"}).json()
    person_id = me.get("id")
    urn = f"urn:li:person:{person_id}"
    post_data = {
        "author": urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {"com.linkedin.ugc.ShareContent": {"shareCommentary": {"text": TEMPLATES["post"]},"shareMediaCategory": "NONE"}},
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
    }
    r = requests.post("https://api.linkedin.com/v2/ugcPosts", headers={"Authorization": f"Bearer {token}","Content-Type":"application/json"}, json=post_data)
    return f"<h3>Post Result:</h3><pre>{r.text}</pre><br><a href='/'>Back</a> - If success, check your LinkedIn profile!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
