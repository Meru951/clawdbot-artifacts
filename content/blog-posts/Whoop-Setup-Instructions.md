# Connecting WHOOP to Claire
**Generated:** 25 January 2026  
**For setup:** Monday 26 January 2026

---

## What You'll Get

Once connected, Claire can access:
- **Recovery scores** — daily readiness (0-100%)
- **Sleep data** — duration, stages, efficiency, disturbances
- **Strain scores** — daily exertion (0-21 scale)
- **Workouts** — activity type, duration, heart rate, calories
- **Heart rate** — resting HR, HRV trends

---

## Setup Steps (15-20 minutes)

### Step 1: Create a WHOOP Developer Account

1. Go to: **https://developer.whoop.com**
2. Click **"Get Started"** or **"Sign Up"**
3. Sign in with your WHOOP account credentials (same as the app)
4. Accept the developer terms

### Step 2: Register Your Personal App

1. Once logged in, go to **Dashboard** → **Create App** (or similar)
2. Fill in:
   - **App Name:** `Claire Personal` (or whatever you like)
   - **Description:** `Personal health data access`
   - **Redirect URI:** `http://localhost:3000/callback` (we'll use this for auth)
   - **App Type:** Select "Personal" or "Development" if available
3. Submit and note down:
   - **Client ID:** `xxxxxxxx`
   - **Client Secret:** `xxxxxxxx`

### Step 3: Share Credentials with Claire

Send Claire (in Telegram) the following:
```
WHOOP Client ID: [paste here]
WHOOP Client Secret: [paste here]
```

Claire will store these securely and set up the OAuth flow.

### Step 4: Authorize Access

Claire will send you an authorization link. Click it to:
1. Log in to WHOOP (if not already)
2. Review what data the app can access
3. Click **"Authorize"**

You'll be redirected and Claire will confirm the connection is active.

---

## What Happens Next

Once connected, you can ask Claire things like:
- "How was my sleep last night?"
- "What's my recovery score today?"
- "Show me my strain this week"
- "Compare my HRV over the last month"

---

## Privacy Notes

- Only YOU can see your WHOOP data through Claire
- Claire stores only the access tokens, not your health data
- You can revoke access anytime from WHOOP app settings
- Data is fetched on-demand, not continuously stored

---

## Troubleshooting

**Can't find "Create App" on developer.whoop.com?**
→ Some accounts need approval first. Look for "Request Access" or "Join Waitlist"

**OAuth error during authorization?**
→ Make sure the redirect URI matches exactly: `http://localhost:3000/callback`

**Token expired?**
→ Tell Claire "refresh my WHOOP connection" — she'll re-authorize

---

*Once you have the Client ID and Secret, send them to Claire and she'll handle the rest!*
