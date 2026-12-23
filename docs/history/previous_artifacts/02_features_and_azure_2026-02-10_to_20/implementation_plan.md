# Azure Deployment Stability & Recovery

Directly address the "Application Error" and "Resource not found" issues by optimizing startup and deployment configuration.

## Proposed Changes

### Application Logic
#### [MODIFY] [app.py](file:///c:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/app.py)
- Move `setup_db()` out of the global scope to prevent blocking Azure's startup probe.
- Add a specific route check or lazy initialization.

#### [MODIFY] [Procfile](file:///c:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/Procfile)
- Use a robust gunicorn command: `web: gunicorn --bind=0.0.0.0 --timeout 600 app:app`.

### Deployment Workflow
#### [MODIFY] [.github/workflows/azure-webapps-python.yml](file:///c:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/.github/workflows/azure-webapps-python.yml)
- Set `app-name: 'ParkSpot'` explicitly to match the portal and Publish Profile.
- Remove `slot-name` to target the production environment directly.

## Verification Plan

### Manual Verification
1. Push changes and monitor GitHub Actions.
2. Confirm the app is live at the production URL.
3. Access the `/health` endpoint to verify responsiveness.
