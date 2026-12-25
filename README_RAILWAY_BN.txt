MUBARAK TCP BOT — RAILWAY DEPLOY GUIDE (বাংলা)
============================================

এই সংস্করণে Railway Dockerfile ব্যবহার করে Python + ffmpeg + FastAPI চালাবে।
Dashboard-এর Start/Stop/Status/Logs থাকবে।

১) GitHub-এ Private repository তৈরি করুন
-----------------------------------------
- https://github.com এ লগইন করুন।
- New repository নির্বাচন করুন এবং Private রাখুন।
- এই ZIP extract করে সব ফাইল repository-তে upload/push করুন।
- আসল UID/password/API key কখনো GitHub-এ দেবেন না। এই ZIP-এর JSON config-গুলো placeholder করা।

২) Railway-তে deploy করুন
-------------------------
- https://railway.com এ লগইন করুন।
- New Project → Deploy from GitHub Repo নির্বাচন করুন।
- আপনার private MUBARAK bot repository নির্বাচন করুন।
- Railway Dockerfile ও railway.json নিজে detect করবে।
- Build/Deploy শেষ হওয়া পর্যন্ত Deployments/Logs দেখুন।

৩) Railway Variables সেট করুন
-----------------------------
Service → Variables → New Variable থেকে নিচেরগুলো যোগ করুন:

MUBARAK_WEB_TOKEN       = লম্বা random secret (নিজে তৈরি করুন)
MUBARAK_BOT_UID         = আপনার Bot UID
MUBARAK_BOT_PASSWORD    = আপনার Bot password
MUBARAK_BOT_REGION      = আপনার account region (যেমন BD)
MUBARAK_BOT_LOGIN_MODE  = auto
MUBARAK_GEMINI_API_KEY  = (AI feature ব্যবহার করলে)
MUBARAK_YT_API_URL      = (optional remote YouTube API URL)
MUBARAK_YT_API_KEY      = (optional remote YouTube API key)

সব Variable যোগ করে Railway-তে Deploy Changes চাপুন।
MUBARAK_WEB_TOKEN কাউকে দেবেন না।

৪) Public URL তৈরি করুন
-----------------------
Service → Settings → Networking → Generate Domain চাপুন।
Railway HTTPS domain তৈরি করলে সেটি মোবাইল Chrome-এ খুলুন।
Web token দিয়ে dashboard-এ login করুন। Chrome menu → Install app / Add to Home screen।

৫) Bot চালানো
-------------
Dashboard থেকে Start চাপলে মূল main.py launcher চালু হবে। Stop চাপলে সেটি বন্ধ হবে।
Status ও Logs দিয়ে অবস্থা দেখুন।

গুরুত্বপূর্ণ Railway সীমাবদ্ধতা
-----------------------------
- Bot ও web panel একই Railway service/container-এ চলে। এক Uvicorn worker রাখা হয়েছে।
- Railway container-এর local filesystem স্থায়ী storage নয়; redeploy/restart হলে log/cache মুছে যেতে পারে।
- PWA interface প্রথমবার load হওয়ার পর cache হতে পারে; কিন্তু Bot, API, TCP login ও music চালাতে সার্ভার/ইন্টারনেট লাগবে।
- Railway plan/resource/usage limits আপনার account অনুযায়ী প্রযোজ্য।
- এই build-এ original bot login বা remote game service connection Railway-তে live test করা হয়নি। Deploy logs দেখে verify করতে হবে।
- Bot-এর third-party service rules ও Railway acceptable-use rules মেনে ব্যবহার করুন।

সিকিউরিটি
---------
- GitHub repository Private রাখুন।
- আসল credentials শুধু Railway Variables-এ রাখুন।
- কোনো public issue/chat-এ token বা password পাঠাবেন না।
- আগে কোথাও real credentials প্রকাশ হয়ে থাকলে সেগুলো rotate করুন।
