# Project-ParkSpot — Complete Project History & Technical Summary

## 1. Repository & Origin Metadata
- **Original local path**: `C:\Users\BhaveshS\.gemini\antigravity\scratch\parking_digital_twin`
- **Handoff path**: `C:\Users\BhaveshS\.gemini\antigravity\scratch\parkspot_handoff`
- **GitHub remote**: `https://github.com/BhaveshSukhani201/ParkingSpotLocator.git`
- **Branch**: `master`
- **HEAD commit**: `40cb356` (`2026-02-23`) — *Enable detailed gunicorn logging for Azure debugging* (26 commits total; full log in [GIT_HISTORY.txt](./GIT_HISTORY.txt))
- **Azure Web App target (latest)**: `Parking-Spot-Locator-v3` (`https://parking-spot-locator-v3-ffgddnhse5gwgnes.centralindia-01.azurewebsites.net`)

## 2. Tech Stack & Dependencies
From `requirements.txt` and `.python_version`:
- Python target on Azure: `3.10` (local machine ran Python `3.14.3` during debugging)
- `Flask==3.0.2`
- `Flask-SQLAlchemy==3.1.1`
- `SQLAlchemy==2.0.46` *(upgraded from 2.0.23 for Python 3.14 typing compatibility)*
- `Flask-Login==0.6.3`
- `Flask-Migrate==4.0.5` *(added in `37f73dd` to fix Azure startup error)*
- `Flask-WTF==1.2.1`, `wtforms==3.1.2`, `email-validator==2.1.1`
- `Werkzeug==3.0.1`
- `gunicorn==21.2.0`
- `python-dotenv==1.0.1`
- Database: SQLite (`app.db` via `config.py`, overridable via `DATABASE_URL`)

## 3. Database Schema (`app/models.py`)
- **`User`**: `id`, `username` (unique), `email` (unique), `password_hash`, `role` (`'admin'`/`'user'`), `license_plate`, `first_name`, `last_name`, `employee_id` (unique), `phone_number`, `address`, `status` (`'active'`), `vehicle_type` (`'Car'`/`'Bike'`), `company`
  - Relationships: `sessions` (`ParkingSession`), `notifications` (`Notification`)
- **`ParkingSpot`**: `id`, `spot_number` (unique), `spot_type` (`'2W'`/`'4W'`), `floor` (int, default `1`), `status` (`'free'`/`'occupied'`/`'blocked'`), `occupied_by_user_id` (FK `user.id`), `blocked_at`, `blocked_until`
  - Relationships: `occupant` (`User`), `sessions` (backref from `ParkingSession`)
- **`ParkingSession`**: `id`, `user_id` (FK `user.id`), `spot_id` (FK `parking_spot.id`), `start_time`, `planned_end_time`, `end_time`, `status` (`'active'`/`'completed'`)
- **`Notification`**: `id`, `recipient_id` (FK `user.id`), `message`, `timestamp`, `is_read`

Migrations present in `migrations/versions/`:
- `1f50dfd9f67f_users_and_spots.py`
- `96326c7258e1_add_floor_to_spots.py`
*(Note: `company`, `blocked_at`, `blocked_until`, `planned_end_time`, and `Notification` were added directly via scripts/recreate rather than Alembic revisions.)*

## 4. Application Routes
### Auth blueprint (`app/auth/routes.py`, prefix `/auth`)
- `GET/POST /auth/login`
- `GET /auth/logout`
- `GET/POST /auth/register`

### Main blueprint (`app/main/routes.py`)
- `GET /health` — JSON health check (`{'status': 'ok', 'message': 'Project-ParkSpot is healthy'}`)
- `GET /` and `GET /index` — Dashboard/floor map, search (`?q=`), floor filter (`?floor=`), locate deep-link (`?locate=<spot_id>`), auto-frees expired scheduled blocks (`auto_free_expired_blocks()`)
- `GET /my-parking` — Current user's active spot & session duration
- `GET /park/<int:spot_id>` — Park current user & notify all admins
- `GET /unpark` — End active session, free spot & notify all admins
- `GET /notifications` — Latest 10 notifications (JSON, polled every 15s from sidebar)
- `POST /notifications/read` — Mark all notifications read (JSON)
- `GET /profile` & `POST /profile/update` — Edit profile, username (uniqueness validated), password, vehicle details
- `GET /admin` — Tabbed Admin Management Suite (role-checked)
- `POST /admin/override` — Form-based single-spot block/free override
- `POST /admin/bulk_update` — Form-based comma-separated bulk block/free
- `POST /admin/bulk_update_id` — JSON bulk block/free by `spot_ids` returning updated KPI counts
- `POST /admin/assign_spot` — Form-based manual user-to-spot assignment
- `GET /toggle_spot/<int:spot_id>` — Toggle spot between `free` and `blocked`
- `POST /admin/update_status/<int:spot_id>` — JSON status transition (`free`/`occupied`/`blocked`) supporting manual occupancy with `user_identifier` (username, plate, or employee ID), `start_time`, `end_time`, and scheduled blocking
- `POST /admin/user/add`, `POST /admin/user/update/<int:user_id>`, `POST /admin/user/delete/<int:user_id>` — User CRUD (prevents self-delete)

## 5. Chronological Work History
### Phase 1 — Feb 9, 2026: Initial Build & Map (`previous_artifacts/01_initial_build_2026-02-09/`)
- Built Flask app factory, models, auth, parking/unparking, search, admin dashboard.
- Upgraded from initial C-Series (60 car) / T-Series (110 bike) layout to 3 floors (`L{floor}-A/B` cars, `L{floor}-C/D` bikes).
- Rebranded to **ParkSpot**, generated `login_background.png`, hid sidebar on auth pages.
- Built floor plan UI (entrance/exit markers, central driveway/transition zone, 4-column car zone, grouped bike racks, spot detail modal).
- Expanded `seed_data.py` to 80 dummy users with ~40% random occupancy.

### Phase 2 — Feb 10–19, 2026: Features, Admin Suite & Git/Azure Setup (`previous_artifacts/02_features_and_azure_2026-02-10_to_20/`)
- Fixed sidebar visibility pre/post login.
- Added dashboard spot-type filtering, control bar redesign, font size tuning.
- Built Admin real-time status modals, scheduled blocking (`blocked_at`/`blocked_until` + auto-expiry), and tabbed Admin Management Suite.
- Added **Profile Management Suite** (username uniqueness check, password update, vehicle details).
- Added **My Parking** page, dashboard parked banner, and `?locate=` floor-switch + blue pulse animation + modal open.
- Added **Admin Real-Time Notifications** (`Notification` model, bell badge, 15s polling, mark-all-read, redesigned dropdown).
- Added **User Management CRUD** with `company` field, modals, search, and delete confirmation.
- Added **Bulk Spot Management** (checkboxes, floating bar, JSON endpoint) and fixed `"Invalid status"` + bulk block string mismatch bugs; replaced native `confirm()` with Bootstrap modals.
- Removed Spot Override UI card (backend route `/admin/override` still exists).
- Added `requirements.txt`, `Procfile`, `deployment_guide.md`, temporary `localtunnel` link (removed), reset `bhavesh` password to `admin123`, exported `backend.zip`/`frontend.zip` during that session.
- Initialized Git, connected GitHub (`BhaveshSukhani201/ParkingSpotLocator`), added Azure GitHub Actions workflow, renamed entry point to `app.py`, added auto DB init.

### Phase 3 — Feb 20–27, 2026: Startup Fixes & Azure v3 Debugging (`previous_artifacts/03_startup_and_v3_debug_2026-02-20_to_27/`)
- Upgraded `SQLAlchemy` to `2.0.46` to fix Python 3.14 `AssertionError`; verified local startup at `http://127.0.0.1:8000`.
- Rebranded UI strings to **Project-ParkSpot** (`d5f7df4`).
- Standardized UTF-8 encodings, added `/health`, added `Flask-Migrate==4.0.5`, enabled gunicorn access/error logs in `Procfile` (`--bind 0.0.0.0:$PORT --timeout 600 --access-logfile - --error-logfile - app:app`).
- Cycled Azure target names across deployments: `ParkSpot` → `parkspot-f6fbbhcyadcycrat` → `ParkSpot-Locator-v2` / `parkspot-locator-v2-dudqedcvhydnd8ga` → `Parking-Spot-Locator-v3` (`6fa33c7`).
- Deployment to `Parking-Spot-Locator-v3` succeeded via GitHub Actions, but the live app returned "Application Error".

## 6. Known Issues, Inconsistencies & Open Tasks
1. **Azure "Application Error" unresolved**: Debugging was blocked by **Forbidden** errors when accessing Azure Portal and logs; `/health` on live Azure was not yet verified. (App may also need a manual Start in Azure Portal if stopped by quota limits.)
2. **Stale duplicate `templates/` and `static/` folders**: Root `templates/` (Feb 11–17) and `static/` are tracked in git, while Flask loads `app/templates/` (Feb 16–20, includes `Project-ParkSpot` rebrand) and `app/static/`. Root copies should likely be removed in a cleanup commit.
3. **`app.py` vs `seed_data.py` seeding mismatch**:
   - `app.py` `init_db_if_empty()` runs **at import time** (lines 40–44, despite earlier commit messages saying DB init was deferred) and only creates admin `bhavesh` / `admin123` + 60 car spots (`L{floor}-A/B01..10`) — no bike spots and no dummy users.
   - `seed_data.py` drops/recreates all tables and creates 150 spots (60 cars + 90 bikes), admin `admin` / `admin123`, and `emp001`–`emp080` / `password123` (~40% occupied).
4. **Alembic migrations lag behind `models.py`**: Running `flask db upgrade` on a blank DB won't match current `app/models.py` without generating a new baseline or migration.
5. **SQLite persistence on Azure Linux**: Ephemeral/redeployment resets can affect `app.db` unless Azure persistent storage (`/home`) or an external database (e.g., Postgres) is configured.
6. **Hardcoded secrets/defaults**: `config.py` falls back to `SECRET_KEY = 'you-will-never-guess'`; dev credentials are hardcoded in `app.py` and `seed_data.py`.
7. **Publish Profiles excluded**: 9 `.PublishSettings` XML files remain locally in `C:\Users\BhaveshS\Downloads\` (`ParkSpot` through `(5)`, `ParkSpot-Locator-v2`, `ParkSpot-Locator-v2 (1)`, `Parking-Spot-Locator-v3`). They are intentionally NOT copied into this folder so deployment secrets don't accidentally get shared or committed.
8. **Minor code note**: In `app/main/routes.py`, `admin_update_status` and `admin_bulk_update_id` return JSON while form routes redirect; `park()`/`unpark()` are `GET` routes (worth converting to `POST` with CSRF protection if hardening).
