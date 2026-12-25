# -*- coding: utf-8 -*-
"""MUBARAK TCP BOT launcher with crash auto-restart."""

import os
import signal
import subprocess
import sys
import time
from pathlib import Path

BOT_FILE = "MUBARAK_bot.py"
RESTART_AFTER_SECONDS = 1 * 60 * 60 + 59 * 60  # 1 hour 59 minutes
RETRY_DELAY_SECONDS = 5
STOP_WAIT_SECONDS = 20
CHECK_INTERVAL_SECONDS = 1

BASE_DIR = Path(__file__).resolve().parent
stop_requested = False


def log(message):
    print(f"[MUBARAK LAUNCHER] {message}", flush=True)


def request_stop(signum, frame):
    global stop_requested
    stop_requested = True
    log(f"Shutdown signal received ({signum}). Stopping safely...")


def stop_child(child):
    if child is None or child.poll() is not None:
        return

    log("Sending stop signal to bot...")
    try:
        if os.name == "posix":
            os.killpg(child.pid, signal.SIGTERM)
        else:
            child.terminate()
    except ProcessLookupError:
        return
    except Exception as exc:
        log(f"Could not send graceful stop signal: {exc}")
        try:
            child.terminate()
        except Exception:
            pass

    try:
        child.wait(timeout=STOP_WAIT_SECONDS)
    except subprocess.TimeoutExpired:
        log("Bot did not stop in time; forcing it to stop...")
        try:
            if os.name == "posix":
                os.killpg(child.pid, signal.SIGKILL)
            else:
                child.kill()
        except ProcessLookupError:
            pass
        child.wait()


def start_child():
    bot_path = BASE_DIR / BOT_FILE
    if not bot_path.is_file():
        log(f"ERROR: {BOT_FILE} was not found beside main.py.")
        raise SystemExit(1)

    log(f"Starting {BOT_FILE}...")
    kwargs = {
        "args": [sys.executable, "-u", str(bot_path)],
        "cwd": str(BASE_DIR),
    }
    if os.name == "posix":
        kwargs["start_new_session"] = True
    return subprocess.Popen(**kwargs)


def main():
    global stop_requested
    signal.signal(signal.SIGTERM, request_stop)
    signal.signal(signal.SIGINT, request_stop)

    bot_path = BASE_DIR / BOT_FILE
    if not bot_path.is_file():
        log(f"ERROR: Missing {BOT_FILE}. Keep it in the same folder as main.py.")
        return 1

    log("Launcher is running.")
    log("Scheduled restart: every 1 hour 59 minutes.")
    log("Unexpected exit/crash: retry after 5 seconds.")

    while not stop_requested:
        child = start_child()
        started_at = time.monotonic()
        restart_reason = None

        while not stop_requested:
            return_code = child.poll()
            if return_code is not None:
                restart_reason = f"Bot process exited (code {return_code})."
                break

            if time.monotonic() - started_at >= RESTART_AFTER_SECONDS:
                restart_reason = "Scheduled 1 hour 59 minute restart reached."
                break

            time.sleep(CHECK_INTERVAL_SECONDS)

        if stop_requested:
            stop_child(child)
            break

        log(restart_reason or "Restart requested.")
        stop_child(child)
        if stop_requested:
            break

        log(f"Restarting in {RETRY_DELAY_SECONDS} seconds...")
        for _ in range(RETRY_DELAY_SECONDS):
            if stop_requested:
                break
            time.sleep(1)

    log("Launcher stopped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
