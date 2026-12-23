# Starter Prompt for Your Next AI Coding Tool

Copy and paste the prompt below into your next AI tool after opening this folder:

---

```text
You are picking up an existing Flask web application called **Project-ParkSpot** (Parking Digital Twin) in this folder.

Before making any changes, read:
1. README.md
2. handoff/PROJECT_HISTORY_AND_SUMMARY.md
3. app.py, config.py, app/models.py, app/main/routes.py, app/auth/routes.py, seed_data.py
4. Procfile, requirements.txt, .github/workflows/azure-webapps-python.yml

Key context:
- Flask 3.0.2 + Flask-SQLAlchemy 3.1.1 + SQLAlchemy 2.0.46 + Flask-Migrate 4.0.5 + Flask-Login 0.6.3 + SQLite (app.db).
- Active templates/static are in `app/templates/` and `app/static/`. Root `templates/` and `static/` are stale duplicates tracked in git—do NOT edit them (and we should clean them up once confirmed).
- `app.py` currently runs `init_db_if_empty()` at import time and only seeds admin `bhavesh` + 60 car spots, whereas `seed_data.py` drops/recreates tables and seeds 150 spots (60 cars + 90 bikes across 3 floors) + admin `admin` + 80 dummy employees (`emp001`–`emp080`).
- Local startup works on `http://127.0.0.1:8000` via `python app.py` (SQLAlchemy pinned to 2.0.46 for Python 3.14 compatibility).
- Azure deployment via GitHub Actions currently targets `Parking-Spot-Locator-v3` (Python 3.10 Linux). The last known open issue was an "Application Error" on Azure whose logs/portal session returned Forbidden.
- Git repo is clean on `master` at commit `40cb356` (remote: `https://github.com/BhaveshSukhani201/ParkingSpotLocator.git`). `README.md`, `HANDOFF_PROMPT.md`, `handoff/`, and `app.db` are not committed.

Please summarize your understanding briefly, verify the app runs locally (or identify any issues), and then ask me which of these to tackle first:
1. Fix the Azure deployment / startup issue (`init_db_if_empty` import-time blocking, Procfile, SQLite persistence vs external DB, Python 3.10 vs 3.14 pins)
2. Clean up repo debt (remove stale root `templates/` & `static/`, reconcile `app.py` vs `seed_data.py`, harden `SECRET_KEY` and credentials)
3. Build new features or UI improvements
```
