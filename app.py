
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
<h1>✅ Morris Lead Generater - FIXED v3</h1>
<div class="card">Client ID: <b>77ws9u8fzf1tow</b> | Status: {% if token %} <span class="ok">Connected - ID: {{ person_id }}</span> {% else %} <span class="warn">Not connected - Click Login</span> {% endif %}<br>MegaLink: {{ link }} | Page: {{ page }}</div>

<div class="card"><h3>1. Login with LinkedIn</h3>
{% if not token %}
<a href="/login"><button>Login with LinkedIn</button></a>
{% else %}
<p class="ok">✅ Connected! Person URN: urn:li:person:{{ person_id }}</p>
<a href="/auto-post"><button class="green">🚀 Auto-Post MegaLink to LinkedIn NOW</button></a>
<br><br><a href="/debug"><button>Debug - Show My LinkedIn Data</button></a>
{% endif %}
</div>

<div class="card"><h3>2. Post Preview</h3>
<textarea rows="14">{{ post }}</textarea>
</div>
</body></html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, token=session.get("access_token"), person_id=session.get("person_id","None"), link=MEGALINK_URL, page=PAGE_NAME, post=TEMPLATES["post"])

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
    
    # FIX: Get person ID immediately and store in session
    try:
        # OpenID Connect userinfo - this returns sub which is the person ID
        userinfo = requests.get("https://api.linkedin.com/v2/userinfo", headers={"Authorization": f"Bearer {access_token}"}).json()
        print(f"DEBUG userinfo: {userinfo}")
        person_id = userinfo.get("sub")
        if person_id:
            session["person_id"] = person_id
            session["profile_name"] = userinfo.get("name","Morris")
        else:
            # Fallback to /v2/me
            me = requests.get("https://api.linkedin.com/v2/me", headers={"Authorization": f"Bearer {access_token}"}).json()
            print(f"DEBUG me: {me}")
            person_id = me.get("id")
            session["person_id"] = person_id
    except Exception as e:
        print(f"Error getting person ID: {e}")
        session["person_id"] = None
    
    return redirect("/")

@app.route("/debug")
def debug():
    token = session.get("access_token")
    if not token:
        return "Not logged in <a href='/login'>Login</a>"
    userinfo = requests.get("https://api.linkedin.com/v2/userinfo", headers={"Authorization": f"Bearer {token}"}).json()
    me = requests.get("https://api.linkedin.com/v2/me", headers={"Authorization": f"Bearer {token}"}).json()
    return f"<h3>Debug Info</h3><p>Token: {token[:20]}...</p><p>Session person_id: {session.get('person_id')}</p><p>userinfo: {userinfo}</p><p>/me: {me}</p><a href='/'>Back</a>"

@app.route("/auto-post")
def auto_post():
    token = session.get("access_token")
    person_id = session.get("person_id")
    if not token or not person_id:
        return f"No token or person_id. person_id={person_id}. Please <a href='/login'>Login again</a> then try <a href='/debug'>Debug</a> to see data"
    
    urn = f"urn:li:person:{person_id}"
    post_data = {
        "author": urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {"com.linkedin.ugc.ShareContent": {"shareCommentary": {"text": TEMPLATES["post"]},"shareMediaCategory": "NONE"}},
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
    }
    r = requests.post("https://api.linkedin.com/v2/ugcPosts", headers={"Authorization": f"Bearer {token}","Content-Type":"application/json"}, json=post_data)
    result = r.text
    status = r.status_code
    if status == 201:
        return f"<h3 style='color:green'>✅ SUCCESS! Post created!</h3><pre>{result}</pre><p>Check your LinkedIn profile now!</p><a href='/'>Back</a>"
    else:
        return f"<h3>Post Result (Status {status}):</h3><pre>{result}</pre><p>Debug: person_id={person_id}, urn={urn}</p><a href='/debug'>Debug</a> | <a href='/'>Back</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
