# Reddit API - How to Get API Keys 🔑

## Quick Reference Guide

This guide shows you exactly how to get Reddit API credentials for the Bangalore Flat Search Bot.

---

## Prerequisites

- A Reddit account (create one at [reddit.com](https://reddit.com) if needed)
- 5 minutes of time

---

## Step-by-Step Instructions

### Step 1: Log into Reddit

1. Go to [https://reddit.com](https://reddit.com)
2. Sign in with your account

### Step 2: Navigate to Reddit Apps Page

1. Go directly to: [https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)
2. Or navigate: Account Settings → Apps

### Step 3: Create a New Application

1. Scroll to the bottom of the page
2. Click the **"create app"** or **"create another app"** button

### Step 4: Fill Out the Application Form

Enter the following information:

| Field | Value | Notes |
|-------|-------|-------|
| **Name** | `bangalore-flat-finder` | Any name you want |
| **App type** | Select **"script"** | ⚠️ IMPORTANT: Must be "script" |
| **Description** | (Optional) | e.g., "Bot to find flats in Bangalore" |
| **About URL** | (Leave blank) | Not required |
| **Redirect URI** | `http://localhost:8080` | ⚠️ REQUIRED even for scripts |

### Step 5: Click "Create App"

Click the **"create app"** button at the bottom of the form.

### Step 6: Get Your Credentials

After creating the app, you'll see your application details. You need **two pieces of information**:

#### 1. Client ID
- **Location**: Appears directly under your app name
- **Format**: A short random string (14 characters)
- **Example**: `AbCd1234EfGh56`
- **Screenshot**: Look for a random string under the app name

#### 2. Client Secret
- **Location**: Next to the word "secret"
- **Format**: A longer random string (~27 characters)
- **Example**: `aBcDeFgHiJkLmNoPqRsTuVwXyZ0`
- **⚠️ IMPORTANT**: Keep this SECRET! Don't share it publicly.

### Visual Guide

```
┌─────────────────────────────────────────┐
│ bangalore-flat-finder             edit  │
│ AbCd1234EfGh56  ← This is Client ID     │
│                                          │
│ secret: aBcDeFgHiJkLmNoPqRsTuVwXyZ0    │
│         ↑ This is Client Secret          │
│                                          │
│ redirect uri: http://localhost:8080      │
└─────────────────────────────────────────┘
```

---

## What to Do Next

### Option 1: Use the Setup Script (Recommended)

Run the interactive setup script:

```bash
cd /Users/mayankmittal/Documents/script_files/flat_search
./setup.sh
```

The script will ask for your credentials and configure everything for you.

### Option 2: Manual Configuration

1. **Copy the template:**
   ```bash
   cp .env.example .env
   ```

2. **Edit the .env file:**
   ```bash
   nano .env  # or use any text editor
   ```

3. **Fill in your credentials:**
   ```
   REDDIT_CLIENT_ID=AbCd1234EfGh56
   REDDIT_CLIENT_SECRET=aBcDeFgHiJkLmNoPqRsTuVwXyZ0
   REDDIT_USER_AGENT=bangalore-flat-finder/1.0
   REDDIT_SUBREDDITS=bangalore,BangaloreHousing
   ```

4. **Save the file** (Ctrl+X, then Y, then Enter in nano)

---

## Troubleshooting

### "I don't see my app after creating it"

- Refresh the page
- Make sure you're logged into the correct Reddit account
- Check if you got any error messages during creation

### "Where is the Client ID?"

The Client ID is the **short random string directly under your app name**. It's NOT labeled "Client ID" on the page, but it's the 14-character string you see.

### "I can't find the Client Secret"

Look for the word **"secret:"** on your app details page. The value immediately after "secret:" is your Client Secret.

### "The redirect URI is required but I'm not building a web app"

This is normal! Reddit requires it even for script applications. Just use `http://localhost:8080` as instructed.

### "I shared my Client Secret by accident!"

1. Go back to [https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)
2. Find your app
3. Click "edit"
4. Click "delete app" 
5. Create a new app with new credentials

---

## Security Best Practices

### ✅ DO:
- Keep your `.env` file private
- Use a dedicated Reddit account for the bot
- Generate new credentials periodically (every few months)
- Add `.env` to `.gitignore` (already done)

### ❌ DON'T:
- Share your Client Secret publicly
- Commit `.env` file to Git/GitHub
- Use the same credentials across multiple projects
- Hardcode credentials in your Python scripts

---

## Common Subreddits for Bangalore Housing

Once you have your credentials configured, you'll want to specify which subreddits to monitor. Here are some suggestions:

| Subreddit | Focus | Activity Level |
|-----------|-------|----------------|
| `bangalore` | General Bangalore discussions | High |
| `BangaloreHousing` | Housing-specific | Medium |
| `r4rindia` | Roommate finding | Medium |
| `IndianHousing` | India-wide housing | Low-Medium |

**Recommended configuration**:
```
REDDIT_SUBREDDITS=bangalore,BangaloreHousing,r4rindia
```

---

## Testing Your Configuration

After setting up your credentials, test that everything works:

```bash
python3 main.py --once
```

This will:
1. Authenticate with Reddit
2. Run a single search
3. Display any found posts
4. Show summary statistics

If you see "✅ Successfully authenticated with Reddit API", you're all set!

---

## Need Help?

If you encounter issues:

1. ✅ Check that `.env` file exists and contains your credentials
2. ✅ Verify Client ID and Client Secret are copied correctly (no extra spaces)
3. ✅ Make sure your app type is set to "script" in Reddit
4. ✅ Confirm the redirect URI is set to `http://localhost:8080`
5. ✅ Check `logs/flat_search.log` for detailed error messages

---

## Summary Checklist

- [ ] Created Reddit account
- [ ] Went to https://www.reddit.com/prefs/apps
- [ ] Clicked "create app"
- [ ] Set app type to **"script"**
- [ ] Set redirect URI to **"http://localhost:8080"**
- [ ] Copied Client ID (14 characters)
- [ ] Copied Client Secret (~27 characters)
- [ ] Ran `./setup.sh` or manually configured `.env`
- [ ] Tested with `python3 main.py --once`
- [ ] Saw "✅ Successfully authenticated with Reddit API"

If all checkboxes are checked, you're ready to start monitoring! 🎉
