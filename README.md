# Elite Edge Strength

Football off-season progressive overload training system.

## Local Setup

```bash
pip install -r requirements.txt
python main.py
```

Open `http://localhost:8000` — default login: `coach` / `ironcoach123`

**Change the default password immediately after first login.**

## GitHub + Railway Deployment

1. Push this repo to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Select this repo
4. Railway auto-detects the Procfile and deploys
5. Add a PostgreSQL plugin in Railway (optional — SQLite works for single-server deploys)
6. Set environment variable: `SECRET_KEY=your-random-secret-here`

## Environment Variables (Production)

| Variable | Description |
|---|---|
| `SECRET_KEY` | Secret for session tokens — change from default |
| `DATABASE_URL` | PostgreSQL URL (optional — defaults to SQLite) |
| `PORT` | Auto-set by Railway/Render |

## Default Credentials

- Username: `coach`
- Password: `ironcoach123`

Change via Coach Portal → Settings after first login.
