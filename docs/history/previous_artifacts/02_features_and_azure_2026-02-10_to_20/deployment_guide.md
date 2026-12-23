# 🚀 Hosting your ParkSpot Application

Since your application uses **SQLite** for the database, there are two primary ways to host it:

## Option 1: PythonAnywhere (Recommended for SQLite)
PythonAnywhere is ideal for your current setup because it provides persistent storage for the `app.db` file.

1.  **Create an Account**: Go to [pythonanywhere.com](https://www.pythonanywhere.com/).
2.  **Upload Files**: Use their dashboard or a Git repository to upload the `parking_digital_twin` folder.
3.  **Create Virtualenv**: Open a Bash console and run:
    ```bash
    mkvirtualenv --python=/usr/bin/python3.10 my-virtualenv
    pip install -r requirements.txt
    ```
4.  **Configure Web App**:
    - Select "Manual Configuration".
    - Point the "WSGI configuration file" to your `run.py` (you'll need to adapt it slightly for their format).
    - Set the "Virtualenv" path.

## Option 2: Render (Modern, requires external DB)
Render is powerful and modern, but is **ephemeral**. Any changes to your `app.db` will be lost when the server restarts.

> [!IMPORTANT]
> To use Render permanently, you should switch from SQLite to an external database like **Render PostgreSQL**.

1.  **Push to GitHub**: Upload your code to a private or public GitHub repository.
2.  **Connect to Render**: Log in to [render.com](https://render.com/) and create a "Web Service".
3.  **Configuration**:
    - **Build Command**: `pip install -r requirements.txt`
    - **Start Command**: `gunicorn run:app`
4.  **Persistent Disk (SQLite Fix)**: If you insist on SQLite on Render, you must add a "Persistent Disk" and configure your app to store the database in that specific mount path (e.g., `/var/lib/parking/app.db`).

## 🛠️ Essential Files Created
I have added the following files to your project to make this easier:
- **[requirements.txt](file:///c:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/requirements.txt)**: Lists all necessary libraries.
- **[Procfile](file:///c:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/Procfile)**: Tells servers how to start your app.
