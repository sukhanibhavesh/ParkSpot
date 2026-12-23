# Git and Azure Connection Plan

Connect the ParkSpot application to a remote Git repository and prepare it for deployment to Azure App Service.

## Proposed Changes

### Git Integration
- **[NEW] [.gitignore](file:///c:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/.gitignore)**: Added standard exclusion rules for Python/Flask.
- **Local Repository**: Initialized Git and performed initial commit.

### Azure Deployment (via GitHub Actions)
- **[NEW] [azure-webapps-python.yml](file:///c:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/.github/workflows/azure-webapps-python.yml)**: Create a workflow file for automated deployment.
- **Environment config**: Ensure `gunicorn` is used in production.

## 🏁 Final Steps to Go Live

Now that everything is configured, follow these steps to trigger the deployment:

### 1. Configure GitHub Secrets
1.  Go to your GitHub repository: [BhaveshSukhani201/ParkingSpotLocator](https://github.com/BhaveshSukhani201/ParkingSpotLocator).
2.  Go to **Settings** > **Secrets and variables** > **Actions**.
3.  Click **New repository secret**.
4.  **Name**: `AZURE_WEBAPP_PUBLISH_PROFILE`.
5.  **Value**: Paste the contents of the **Publish Profile XML file** you downloaded from the Azure Portal (Overview > Get publish profile).

### 2. Push the Code (Windows Instructions)
1.  Open **Windows PowerShell** or **Command Prompt**.
2.  Navigate to your project folder (if not already there):
    ```powershell
    cd "C:\Users\BhaveshS\.gemini\antigravity\scratch\parking_digital_twin"
    ```
3.  Run the push command:
    ```bash
    git push -u origin master
    ```

## 🔍 Verification
- **GitHub Actions**: Once you push, go to the [Actions tab](https://github.com/BhaveshSukhani201/ParkingSpotLocator/actions) in your GitHub repository. You will see a workflow running called "Build and deploy Python app".
- **Azure Status**: When the workflow finishes (turns green), your app will be live at:
  [https://parkspot.azurewebsites.net](https://parkspot.azurewebsites.net)
