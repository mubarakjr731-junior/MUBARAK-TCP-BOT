# -*- coding: utf-8 -*-
"""MUBARAK TCP BOT: authenticated local web control panel."""
import hmac
import os
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE = Path(__file__).resolve().parent
WEB = BASE / "web"
LOG_FILE = BASE / "web_bot.log"
TOKEN = os.environ.get("MUBARAK_WEB_TOKEN", "")
LOCK = threading.RLock()
bot_process = None
log_handle = None

app = FastAPI(title="MUBARAK TCP BOT Web Panel", docs_url=None, redoc_url=None)

def require_auth(x_mubarak_token: str):
    if not TOKEN:
        raise HTTPException(status_code=503, detail="Server admin has not configured MUBARAK_WEB_TOKEN.")
    if not hmac.compare_digest(x_mubarak_token, TOKEN):
        raise HTTPException(status_code=401, detail="Invalid web access token.")

def is_running():
    global bot_process
    return bot_process is not None and bot_process.poll() is None

@app.get("/api/status")
def status(x_mubarak_token: str = Header(default="")):
    require_auth(x_mubarak_token)
    with LOCK:
        return {"running": is_running(), "pid": bot_process.pid if is_running() else None}

@app.post("/api/start")
def start(x_mubarak_token: str = Header(default="")):
    global bot_process, log_handle
    require_auth(x_mubarak_token)
    with LOCK:
        if is_running():
            return {"ok": True, "message": "Bot is already running."}
        if not (BASE / "main.py").is_file():
            raise HTTPException(status_code=500, detail="main.py was not found.")
        log_handle = open(LOG_FILE, "a", encoding="utf-8", buffering=1)
        kwargs = {"cwd": str(BASE), "stdout": log_handle, "stderr": subprocess.STDOUT}
        if os.name == "posix":
            kwargs["start_new_session"] = True
        bot_process = subprocess.Popen([sys.executable, "-u", "main.py"], **kwargs)
        return {"ok": True, "message": "Bot launcher started.", "pid": bot_process.pid}

@app.post("/api/stop")
def stop(x_mubarak_token: str = Header(default="")):
    global bot_process, log_handle
    require_auth(x_mubarak_token)
    with LOCK:
        if not is_running():
            return {"ok": True, "message": "Bot is already stopped."}
        try:
            if os.name == "posix":
                os.killpg(bot_process.pid, signal.SIGTERM)
            else:
                bot_process.terminate()
            bot_process.wait(timeout=30)
        except subprocess.TimeoutExpired:
            if os.name == "posix":
                os.killpg(bot_process.pid, signal.SIGKILL)
            else:
                bot_process.kill()
            bot_process.wait(timeout=10)
        finally:
            if log_handle:
                log_handle.close()
                log_handle = None
        return {"ok": True, "message": "Bot launcher stopped."}

@app.get("/api/logs")
def logs(x_mubarak_token: str = Header(default="")):
    require_auth(x_mubarak_token)
    if not LOG_FILE.exists():
        return {"logs": "No log output yet."}
    try:
        with open(LOG_FILE, "rb") as f:
            f.seek(0, os.SEEK_END)
            size = f.tell()
            f.seek(max(0, size - 16000))
            data = f.read().decode("utf-8", errors="replace")
        return {"logs": data}
    except OSError as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.get("/api/health")
def health():
    return {"ok": True, "service": "MUBARAK TCP BOT Web Panel"}

app.mount("/", StaticFiles(directory=WEB, html=True), name="web")
