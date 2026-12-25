MUBARAK TCP BOT
============

SETUP
-----
1. pip install -r requirements.txt
2. Open YOUR_UID_AND_PASSWORD.json and paste your own bot UID and password
   (region: BD, IND, SG, ... ).
3. Start with:  python main.py

YOUR_UID_AND_PASSWORD.json
--------------------------
uid         = bot account UID
pass        = bot account password
region      = account region
login_mode  = auto (default) | main | alt
              auto = main login first, alternative login if it fails
              alt  = use only the alternative login (try this if the bot
                     logs in but emotes do not work)

COMMANDS
--------
Squad : /join <uid> (admin)  /5  /exit
Emote : 1,2,3...  <name>  /e <uid> <emote>  /evo <uid> <1-21>  /evos  /sevos  /sticker  /menu
Bundle: /b <1-13>
Admin : /on  /off
Help  : /help (also read aloud)
Fun   : /love <name>   /gali <name> (playful roast)
AI    : /ai <question>  (put your Gemini key in MUBARAK_ai.json)
Voice : /play3, /play4 ... plays voice2/MUBARAK3.mp3, MUBARAK4.mp3 ...
Bye   : /exit plays a goodbye voice (own file: MUBARAK_bye.mp3)
Music : /play <song>  /play 2  /pause  /resume  /stop  /say <text>  /music

MUSIC / MIC SYSTEM
------------------
Invite the bot to your squad, then in squad chat:
  /play <song name>   the bot searches YouTube, downloads the song and plays
                      it live in the squad voice (a YouTube link also works)
  /stop               stop the music
  /say <text>         the bot speaks the text in the squad voice (TTS)
  /music              music help + status
Needs ffmpeg installed on the server (Termux: pkg install ffmpeg,
Ubuntu: sudo apt install ffmpeg, Windows: add ffmpeg to PATH).
The bot leaves the voice channel by itself after 5 idle minutes and
re-joins automatically on the next /play.

AUTO FEATURES
-------------
* Sticker / title replies: a random evo-gun emote (different each time).
* When the bot becomes ACTIVE it sends "Welcome to MUBARAK TCP BOT - Status:
  ACTIVE" (green dot) to the clan chat and to every friend. When it stops
  (Ctrl+C, stop, or the 7-hour restart) it sends the same with a red OFFLINE.
  Offline notice cannot be sent if the process is killed or the network dies.

FILES
-----
main.py                 launcher (restarts the bot only if it crashes)
MUBARAK_bot.py             bot code
MUBARAK_core.py            main login
MUBARAK_login_alt.py       alternative login
MUBARAK_music.py           music / mic (voice) system
Pb2/                    protocol helper files

SOCIAL
------
YouTube: @mubarak_talha | TikTok: @lite_72 | Telegram: @itstalha71
Owner: MUBARAK

NEW MUSIC FEATURES
------------------
/play <song>   plays the song, then similar songs nonstop until /stop
/play 2        loops MUBARAK.mp3 (put your long audio beside main.py with this name)
/stop, /stop 2 stops everything
+20 / -50      sets volume (saved, stays after restarts)
The music state is saved in MUBARAK_music_state.json and continues after a restart.

Save disk space, shrink the long audio before uploading:
  ffmpeg -i big.mp3 -ac 1 -b:a 32k MUBARAK.mp3
Remove packages that are no longer needed:
  pip uninstall -y google python-telegram-bot Pillow pytz google-play-scraper PyJWT
  pip cache purge
