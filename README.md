# Veytrix Ledger v5.0 — Web Beta

## Important beta limitation
This starter version stores transactions in the active Streamlit browser session only.
It does not permanently save records to a shared server CSV or database. Session data
may disappear when the session ends or the app restarts. Test with fictional data only.

## Run locally on Windows

1. Install Python if it is not already installed.
2. Open PowerShell in this folder.
3. Create a virtual environment:

   `python -m venv .venv`

4. Activate it:

   `.\.venv\Scripts\Activate.ps1`

5. Install dependencies:

   `python -m pip install -r requirements.txt`

6. Start the app:

   `python -m streamlit run app.py`

## Deploy using Streamlit Community Cloud

1. Create or sign in to GitHub.
2. Create a repository named `veytrix-ledger-beta`.
3. Upload `app.py`, `requirements.txt`, and `README.md`.
4. Open https://share.streamlit.io/ and connect GitHub.
5. Create an app using your repository, branch, and `app.py`.
6. Deploy and test the generated public URL in a private/incognito browser window.

Do not upload passwords, API keys, private business records, or your personal CSV data.

## Before using real businesses
Add authenticated accounts and durable database storage with access controls and backups.
Do not use a single shared CSV file for multiple public testers.
