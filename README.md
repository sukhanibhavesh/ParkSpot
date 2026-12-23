# ParkSpot

A web app for managing a shared parking facility: **3 levels, 150 spots (60 car + 90 bike)**. Employees and residents find and take a spot, and administrators see and control everything in real time. The **Park Map** shows each level as a floor plan and gives turn-by-turn directions between levels.

Built with Flask, SQLAlchemy and SQLite. The pages are rendered on the server (Jinja templates + Bootstrap), so the front end and back end live in one app.

## Features

**For users**
- Dashboard with live status of every spot, by level, section and vehicle type, with search.
- **Park Map**: click a spot to see an animated route from the entrance, up the ramps, where to *stay* on your level, and the way out. Includes a "suggest nearest free spot" button.
- Park and unpark in one click, optionally with a time limit (1, 2, 4 or 8 hours).
- **My Parking**: current spot, time parked, planned end, extend, and "locate on map".
- Profile: username, password and vehicle details.

**Rules the app enforces**
- Cars can only use car (4W) spots and bikes only bike (2W) spots.
- A taken spot cannot be taken again, and one user can hold one spot at a time.
- **Auto-release:** a banner warns 15 minutes before a planned end time. If the user neither extends nor unparks, the spot is freed 30 minutes after the planned end and the user and admins are notified.

**For administrators**
- Live spot management: free, occupy, block (including scheduled blocks), bulk actions.
- Manual assignment of a user to a spot.
- User management: add, edit, delete, search, company field.
- Real-time notification bell (parking, unparking, auto-releases).

## Parking layout

Each level has the same layout (3 levels, 50 spots each):

| Section | Type | Spots | IDs on level 1 |
|---|---|---|---|
| A | Car (4W) | 10 | `L1-A01` to `L1-A10` |
| B | Car (4W) | 10 | `L1-B01` to `L1-B10` |
| C | Bike (2W) | 15 | `L1-C01` to `L1-C15` |
| D | Bike (2W) | 15 | `L1-D01` to `L1-D15` |

Levels 2 and 3 use the prefixes `L2-` and `L3-`. Drive-in route: entrance (level 1) → left lane → ramp up (top-left) → arrive bottom-left of the next level. Drive-out route: right lane → ramp down (bottom-right) → arrive top-right of the level below → exit on level 1.

## Quick start (Windows, PowerShell)

Requirements: Python 3.10 or newer.

```powershell
git clone https://github.com/<your-account>/ParkSpot.git
cd ParkSpot
.\scripts\run.ps1
```

Then open **http://127.0.0.1:8000**.

`run.ps1` creates the virtual environment, installs packages when `requirements.txt` changes, and starts the app in auto-reload mode (code and template edits apply when you refresh). If PowerShell blocks the script, run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then `Get-ChildItem -Recurse | Unblock-File`.

### Manual start (any OS)

```bash
python -m venv venv
venv\Scripts\activate            # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python wsgi.py
```

### Demo data

```powershell
.\scripts\run.ps1 -Seed          # asks for YES, then wipes the database and starts the app
# or: python scripts/seed_data.py
```

This **deletes all data** and creates 150 spots, 80 demo employees (32 car users, 48 bike users) and about 40% occupancy.

## Logging in

| Database | Admin | Normal user |
|---|---|---|
| Fresh start (no seeding) | `bhavesh` / `admin123` (or your `ADMIN_PASSWORD`) | register on the login page |
| After seeding | `admin` / `admin123` | `emp001` to `emp032` (cars), `emp033` to `emp080` (bikes), all `password123` |

These are development defaults. **Change them before sharing or deploying the app.**

To try both sides at once, use two browsers (or one normal and one private window).

## Configuration

Copy `.env.example` to `.env` and edit it. Nothing is required for local use.

| Variable | Purpose | Default |
|---|---|---|
| `SECRET_KEY` | Signs login sessions. Set a long random value in production. | insecure dev value |
| `ADMIN_PASSWORD` | Password of the first admin, used only when the database is first created | `admin123` |
| `DATABASE_URL` | Database connection string | SQLite file `app.db` |
| `PORT` | Port to listen on | `8000` |

## Project structure

```text
ParkSpot/
├── wsgi.py                 Entry point; creates tables, the admin and any missing spots on startup
├── config.py               Settings (reads environment variables / .env)
├── requirements.txt        Runtime dependencies (requirements-dev.txt adds pytest)
├── Procfile                Production start command (gunicorn wsgi:app)
├── .env.example            Example settings
├── app/
│   ├── __init__.py         App factory, blueprints
│   ├── models.py           User, ParkingSpot, ParkingSession, Notification
│   ├── auth/               Back end: login, logout, register
│   ├── main/routes.py      Back end: dashboard, Park Map, parking rules, admin, notifications
│   ├── templates/          Front end: Jinja pages (base, index, park_map, my_parking, admin, profile, auth/)
│   └── static/             Front end: CSS and images
├── scripts/
│   ├── seed_data.py        Demo data (wipes the database)
│   ├── run.ps1             Start locally with auto-reload
│   └── update.ps1          Apply a downloaded ParkSpot.zip over this folder
├── tests/                  Automated tests (pytest)
├── migrations/             Alembic migrations (older than the current models, see Known limits)
├── docs/history/           Project history and earlier design notes
└── .github/workflows/      ci.yml (tests on push) and azure-webapps-python.yml (manual deploy)
```

## Main endpoints

| Route | Purpose |
|---|---|
| `/auth/login`, `/auth/register`, `/auth/logout` | Authentication |
| `/` | Dashboard |
| `/park-map`, `/park-map/data` | Park Map page and live spot data (JSON) |
| `/my-parking`, `/park/<id>?hours=N`, `/unpark`, `/extend` | Parking actions |
| `/profile` | Profile |
| `/admin` and `/admin/...` | Admin panel and actions (admin role only) |
| `/notifications` | Admin notification feed |
| `/health` | Health check |

All pages except `/health` require login.

## Tests

```powershell
pip install -r requirements-dev.txt
pytest
```

The tests use a temporary database and cover the parking rules, auto-release, login protection and the Park Map data.

## Deploying to Azure

The app is written for Azure App Service (Linux, Python 3.10).

1. Create the Web App and add the settings `SECRET_KEY` and `ADMIN_PASSWORD`.
2. Set the **Startup Command** to `gunicorn --bind 0.0.0.0:8000 --timeout 600 wsgi:app`.
3. In GitHub, add the secret `AZURE_WEBAPP_PUBLISH_PROFILE` (Settings > Secrets and variables > Actions) and run the workflow **Build and deploy Python app to Azure Web App** manually. Edit `app-name` in `.github/workflows/azure-webapps-python.yml` to match your Web App.

SQLite on a container can be lost on redeploy. For real use, point `DATABASE_URL` at a hosted database such as PostgreSQL.

## Known limits and ideas

- The database schema is created with `create_all`; the Alembic files in `migrations/` are out of date. Adding new columns to an existing database needs a manual migration for now.
- Forms and admin actions have no CSRF protection yet.
- Park and unpark use plain GET links; they should become POST requests.
- Auto-release runs when pages load, not on a timer.
- Admin form times are read as UTC.
- Ideas: advance reservations, QR check-in at each spot, visitor parking, usage reports, an AI parking assistant.

## History

How the project was built, and earlier design notes, are in `docs/history/`.
