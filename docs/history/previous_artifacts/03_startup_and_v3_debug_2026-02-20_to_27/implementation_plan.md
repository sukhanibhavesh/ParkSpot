# Fix ParkSpot Startup Issue & Azure Deployment

> [!WARNING]
> **Deployment Mismatch Detected**: Changing the `app-name` to `Project-ParkSpot` requires an updated Publish Profile to match the new Azure resource.

The application is failing to start locally because it's running on Python 3.14.3 (alpha/dev version), which has compatibility issues with SQLAlchemy 2.0.23. The `AssertionError` in SQLAlchemy indicates it doesn't support some of the changes in the `typing` module in Python 3.14.

## Proposed Changes

### [User Action: Create Azure Web App]

To host your app, please use these specific details in the **Create Web App** wizard in Azure:

| Field | Value |
| :--- | :--- |
| **Subscription** | Your chosen subscription |
| **Resource Group** | Select an existing one or create new (e.g., `ParkSpot-RG`) |
| **Name** | `Parking-Spot-Locator-v3` |
| **Publish** | **Code** |
| **Runtime stack** | **Python 3.10** |
| **Operating System** | **Linux** |
| **Region** | Select one close to you (e.g., `Central India`) |
| **Pricing Plan** | **Basic (B1)** or **Free (F1)** for testing |

### [Renaming and Azure Configuration]

#### [MODIFY] [azure-webapps-python.yml](file:///C:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/.github/workflows/azure-webapps-python.yml)
- Update `app-name` to `Parking-Spot-Locator-v3`.

### [User Action Required: GitHub Secrets]
- **Update Secret**: The GitHub secret `AZURE_WEBAPP_PUBLISH_PROFILE` MUST be updated with the publish profile from the new **Project-ParkSpot** Azure resource.

### [Dependency Fix]

#### [MODIFY] [requirements.txt](file:///C:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/requirements.txt)
- Keep SQLAlchemy at 2.0.46 for Python 3.14 compatibility.

## Verification Plan

### Automated Tests
- Run `venv\Scripts\python.exe app.py` and verify it starts without the `AssertionError`.
- Check if the application is accessible on `http://127.0.0.1:8000`.

### Manual Verification
- Verify that the login page loads.
- Verify that the dashboard loads after login.
