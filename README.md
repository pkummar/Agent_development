# 🤖 Daily AI Newsletter Agent

Sends a fresh AI newsletter to your inbox every morning at 7 AM IST, powered by Claude + web search.

---

## Setup (5 minutes)

### Step 1 — Create a GitHub repository

1. Go to [github.com/new](https://github.com/new)
2. Name it `ai-newsletter` (or anything you like)
3. Set it to **Private**
4. Click **Create repository**

### Step 2 — Upload these files

Upload both files maintaining this structure:
```
your-repo/
├── .github/
│   └── workflows/
│       └── daily-newsletter.yml
└── newsletter.py
```

### Step 3 — Get your API key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Click **API Keys** → **Create Key**
3. Copy the key (starts with `sk-ant-...`)

### Step 4 — Set up Gmail App Password

1. Go to your Google Account → **Security**
2. Enable **2-Step Verification** (required)
3. Search for **"App passwords"**
4. Create one for "Mail" → copy the 16-character password

### Step 5 — Add GitHub Secrets

In your GitHub repo → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

Add these 4 secrets:

| Secret Name | Value |
|---|---|
| `ANTHROPIC_API_KEY` | Your Anthropic API key (`sk-ant-...`) |
| `EMAIL_SENDER` | Your Gmail address |
| `EMAIL_APP_PASSWORD` | The 16-char Gmail app password |
| `EMAIL_RECIPIENT` | Email where you want to receive newsletters |

### Step 6 — Test it manually

1. Go to your repo → **Actions** tab
2. Click **Daily AI Newsletter** → **Run workflow** → **Run workflow**
3. Watch it run (takes ~30 seconds)
4. Check your inbox!

---

## Schedule

The workflow runs at **1:30 AM UTC = 7:00 AM IST** every day.

To change the time, edit `.github/workflows/daily-newsletter.yml` and update the cron line:
```yaml
- cron: "30 1 * * *"   # 1:30 UTC = 7:00 AM IST
```

Use [crontab.guru](https://crontab.guru) to convert your preferred time to UTC.

---

## Customise topics

Edit the `TOPICS` list in `newsletter.py` to add or remove coverage areas.

---

## Cost estimate

- ~2,000 tokens per newsletter
- Claude Sonnet: ~$0.003 per run
- **~$0.09/month** for daily delivery
