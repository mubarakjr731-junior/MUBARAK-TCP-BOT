MUBARAK TCP BOT — WEB EDITION + RAILWAY
==========================

This package preserves the original MUBARAK TCP BOT Python files and adds a
mobile-friendly PWA dashboard with authenticated Start/Stop/Status/Logs.

IMPORTANT SECURITY
------------------
- The uploaded UID/password file has been replaced with placeholders.
  Put your own bot credentials into YOUR_UID_AND_PASSWORD.json on the server.
- MUBARAK_yt_api.json key has also been replaced with a placeholder. Add your
  own valid key if the bot requires it.
- Do not publish credentials, .env files, or this private bot project publicly.
- Use HTTPS (Caddy/Nginx reverse proxy with a valid TLS certificate) before
  exposing the dashboard to the internet. Do not expose port 8000 directly.
- The web token is separate from the bot account password.

RAILWAY DEPLOYMENT
------------------
See README_RAILWAY_BN.txt for GitHub → Railway setup and environment variables.
The included Dockerfile installs ffmpeg and binds the web panel to Railway $PORT.

LOCAL SETUP (Linux / VPS)
-------------------------
1. Install Python 3.10+ and ffmpeg.
   Ubuntu: sudo apt update && sudo apt install -y python3 python3-venv ffmpeg
2. Extract this ZIP and enter the MUBARAK_WEB_EDITION folder.
3. Create a virtual environment:
   python3 -m venv .venv
   source .venv/bin/activate
4. Install packages:
   pip install -r requirements.txt
5. Edit YOUR_UID_AND_PASSWORD.json and enter your own UID/password/region, or set MUBARAK_BOT_UID, MUBARAK_BOT_PASSWORD and MUBARAK_BOT_REGION environment variables.
6. Set a long random web token:
   export MUBARAK_WEB_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(36))')"
   Keep the printed token private.
7. Start the panel:
   uvicorn web_server:app --host 127.0.0.1 --port 8000
8. Configure Caddy/Nginx to proxy your HTTPS domain to 127.0.0.1:8000.
9. Open the HTTPS domain on Android Chrome. Use browser menu > Install app
   or Add to Home Screen.

LOCAL TEST ONLY
---------------
For testing on the same computer only:
   uvicorn web_server:app --host 127.0.0.1 --port 8000
Then open http://127.0.0.1:8000
Do not use plain HTTP over a public network.

HOW IT WORKS
------------
- Start runs the original main.py launcher (which starts MUBARAK_bot.py).
- Stop sends a graceful stop signal to the launcher.
- Status and Logs are read from the web process.
- The PWA caches its static interface after the first successful visit.
- API requests are not cached. Offline mode does NOT run the bot offline.
- Keep one Uvicorn worker only: process state is held in memory.
- Keep this service running under systemd or another process supervisor.
- The current dashboard provides Start/Stop/Status/Logs. Music and arbitrary
  bot chat commands are not exposed as web controls in this initial version.

FILES
-----
Dockerfile          Railway container build (Python + ffmpeg)
railway.json        Railway health check and deploy settings
README_RAILWAY_BN.txt Bengali Railway deploy guide
web_server.py       FastAPI control server
web/                PWA dashboard and offline cache
main.py             Original launcher
MUBARAK_bot.py         Original bot
Pb2/                Original protocol files

TROUBLESHOOTING
---------------
- If login fails, verify your bot UID/password/region and account access.
- If music does not work, verify ffmpeg is installed and available in PATH.
- If API says server token is not configured, set MUBARAK_WEB_TOKEN in the
  environment used to start Uvicorn.
- If bot is still running after closing browser, that is expected: the
  server process controls the bot, not the browser tab.
