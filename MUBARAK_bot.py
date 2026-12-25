# ═══════════════════════════════════════════════════════════════
# main.py — MUBARAK TCP  |  TCP BOT
# © 2026 MUBARAK — All rights reserved
# ═══════════════════════════════════════════════════════════════

import asyncio
import datetime as _dt
import time
import sys
import os
import json
from cfonts import render
import signal
import builtins as _builtins

# ── Quiet console: after the banner only important lines are shown ──
_raw_print = _builtins.print
_QUIET = False
_KEEP_PREFIXES = ("✅ ONLINE connected", "✅ CHAT connected", "✅ AuthClan", "[CLAN]", "❌", "⚠")


def _quiet_print(*args, **kwargs):
    if not _QUIET:
        return _raw_print(*args, **kwargs)
    text = " ".join(str(a) for a in args).lstrip()
    if text.startswith(_KEEP_PREFIXES):
        return _raw_print(*args, **kwargs)


_builtins.print = _quiet_print

import MUBARAK_core as login_engine
import random


# ═══════════════════════════════════════════════════════════════
#   ★ BOT CORE (moved from bot_core.py — all logic lives here) ★
# ═══════════════════════════════════════════════════════════════

# ═══════════════════════════════════════════════════════════════
# bot_core.py (1/3) — MUBARAK-Tᴄᴩ SUPER BOT
# © 2025 MUBARAK-Tᴄᴩ — All rights reserved
# ═══════════════════════════════════════════════════════════════

import asyncio, random, json, os, time, math, pickle
import aiohttp
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

from MUBARAK_xC4 import *
from MUBARAK_xP import JoinSq, OpenCh, MsqSq, ExitSq, PrOtO
from MUBARAK_byte import Encrypt_ID, encrypt_api
from Pb2 import DEcwHisPErMsG_pb2, sQ_pb2
import MUBARAK_music   # music / mic (voice) system

import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def get_random_color():
    return random.choice([
        "[FF0000]", "[00FF00]", "[0000FF]", "[FFFF00]",
        "[FF00FF]", "[00FFFF]", "[FF66CC]", "[FFD700]", "[FFFFFF]",
        "[FFA500]", "[800080]", "[00FF7F]", "[FF1493]",
        "[1E90FF]", "[ADFF2F]", "[DC143C]", "[4B0082]",
        "[7FFF00]", "[FF4500]", "[2E8B57]", "[00BFFF]",
        "[BA55D3]", "[FF69B4]", "[40E0D0]", "[7B68EE]",
        "[8B0000]", "[006400]", "[00008B]", "[2F4F4F]",
        "[191970]", "[800000]", "[008080]", "[ADD8E6]",
        "[90EE90]", "[FFB6C1]", "[E6E6FA]", "[FFFACD]",
        "[F0FFF0]", "[FFE4E1]", "[D8BFD8]", "[39FF14]",
        "[FE019A]", "[00F5FF]", "[BF00FF]", "[FF3131]",
        "[CCFF00]", "[FF10F0]", "[00FFEF]", "[C71585]",
        "[E0115F]", "[B57EDC]", "[FFBF00]", "[DE3163]",
        "[9FE2BF]", "[6495ED]", "[CCCCFF]", "[F4A460]",
        "[FA8072]", "[20B2AA]", "[87CEEB]", "[9370DB]",
        "[FF7F50]", "[6A5ACD]", "[3CB371]", "[A52A2A]",
        "[5F9EA0]", "[D2691E]", "[FF8C00]", "[9932CC]",
        "[8FBC8F]", "[E9967A]", "[00CED1]", "[9400D3]",
        "[FF00FF]", "[66CDAA]", "[000080]", "[BDB76B]",
        "[FFDEAD]", "[FAFAD2]", "[E0FFFF]", "[F5F5DC]",
        "[FF6347]", "[4682B4]", "[EE82EE]", "[9ACD32]",
        "[FFCC00]", "[FF3399]", "[33CCFF]", "[66FF66]",
        "[CC33FF]", "[FF6666]", "[00CC99]", "[3399FF]"
    ])


h1_color = get_random_color()
h2_color = get_random_color()
h3_color = get_random_color()
h4_color = get_random_color()


# ═══════════════════════════════════════════════════════════════
# GLOBALS
# ═══════════════════════════════════════════════════════════════

online_writer = None
whisper_writer = None
spam_running = False
bot_uid = None
ToKen = None
region = None
# ═══════════════════════════════════════════════════════════════
# ADMIN CONFIG — set 2-3 admin UIDs + gender here
# gender "male" -> bot says "Sir", "female" -> bot says "Madam"
# empty ("") slots are ignored; fill in a UID when needed
# ═══════════════════════════════════════════════════════════════
ADMIN_LIST = [
    ("2163638507", "male"),   # ⚠️ Admin 1 (main/owner)
    ("13424165613", "female"),              # ⚠️ Admin 2 — active once a UID is set
    ("", "male"),              # ⚠️ Admin 3 — active once a UID is set
]
ADMIN_UIDS = {u: g for u, g in ADMIN_LIST if u}

admin_uid = next(iter(ADMIN_UIDS), "2163638507")   # main admin/owner (for legacy code)


def is_admin_uid(check_uid):
    return str(check_uid) in ADMIN_UIDS


def admin_honorific(check_uid):
    gender = ADMIN_UIDS.get(str(check_uid), "male")
    return "Madam" if gender == "female" else "Sir"

pending_ghost_future = None
ghost_team_id = None
ghost_squad_code = None

ban_task = None
ban_running = False
ban_targets = set()
evo_cycle_running = False
evo_cycle_task = None
freeze_running = False
freeze_task = None
fast_spam_running = False
fast_spam_task = None
custom_spam_running = False
custom_spam_task = None
msg_spam_running = False
msg_spam_task = None
mg_spam_task = None
reject_spam_running = False
reject_spam_task = None
emote_hijack = False
bot_enabled = True

# ═══════════════════════════════════════════════════════════════
# Language: the bot always replies in English
# ═══════════════════════════════════════════════════════════════
BOT_LANG = "en"


def set_bot_lang(region):
    global BOT_LANG
    BOT_LANG = "en"  # the bot always replies in English


def L(bn_text, en_text):
    """Returns the English text (the bot is English-only)."""
    return bn_text if BOT_LANG == "bn" else en_text


BOT_UID_FOR_HI = None
BOT_PW_FOR_HI  = None

BLOCK_EMOTE_UID = admin_uid
CACHE_FILE      = "status_cache.pkl"
CACHE_TIMEOUT   = 30

_clan_msg_key = None
_clan_msg_iv = None
_clan_msg_bot_uid = None
_clan_msg_clan_id = None
_clan_message_task = None

BADGE_VALUES = {
    "s1": 1048576,
    "s2": 32768,
    "s3": 2048,
    "s4": 64,
    "s5": 262144
}
BADGE_REQUESTS = 5
PACKET_DELAY_ULTRA_FAST = 0.1

EVO_IDS = [
    909000063, 909000075, 909040010, 909000081, 909039011,
    909045001, 909038012, 909042008, 909051003, 909035012,
    909000098, 909033002, 909037011, 909049010, 909041005,
    909038010, 909033001, 909035007, 909000090, 909000085,
    909000068, 909056007, 909056011, 909056012, 909056013,
    909056014, 909056015
]


_last_evo_for = {}


def pick_evo_emote(player_uid):
    """Random evo-gun emote, never the same twice in a row for the same player."""
    pool = [e for e in EVO_IDS if e != _last_evo_for.get(str(player_uid))] or list(EVO_IDS)
    choice = random.choice(pool)
    _last_evo_for[str(player_uid)] = choice
    return choice


# ═══════════════════════════════════════════════════════════════
# EMOTE SYSTEMS
# ═══════════════════════════════════════════════════════════════

GENERAL_EMOTES_MAP = {}
EMOTE_MAP          = {}
NAME_TO_EMOTE_ID   = {}
EMOTE_MENU         = {}

try:
    with open("emotes.json", "r", encoding="utf-8") as _f:
        _raw = json.load(_f)
    for _num, _info in _raw.items():
        _id   = int(_info["id"])
        _name = str(_info.get("name", f"emote_{_num}"))
        GENERAL_EMOTES_MAP[str(_num)] = _id
        EMOTE_MAP[int(_num)]          = _id
        EMOTE_MENU[str(_num)]         = _name
        _n = _name.lower().strip()
        if _n and not _n.startswith("emote_") and _n not in NAME_TO_EMOTE_ID:
            NAME_TO_EMOTE_ID[_n] = _id
    print(f"✅ Loaded {len(GENERAL_EMOTES_MAP)} emotes from emotes.json")
    print(f"✅ Built {len(NAME_TO_EMOTE_ID)} name→emote mappings")
except Exception as _e:
    print(f"❌ emotes.json load error: {_e}")

try:
    with open("emote_menu.json", "r", encoding="utf-8") as _f:
        EMOTE_MENU = json.load(_f)
except Exception:
    EMOTE_MENU = {}

NAME_EMOTES = {
    "ak": 909000063, "scar": 909000068, "mp40": 909000075,
    "m1014": 909000081, "xm8": 909000085, "famas": 909000090,
    "ump": 909000098, "m1887": 909035007, "woodpecker": 909042008,
    "groza": 909041005, "m4a1": 909033001, "thompson": 909038010,
    "g18": 909038012, "parafal": 909045001, "p90": 909049010,
    "m60": 909051003, "fist": 909037011, "ring": 909050009,
    "heart": 909038004, "love": 909000010, "dance": 909000027,
    "hello": 909000001, "hi": 909000001, "money": 909000129,
    "lol": 909000002, "sad": 909038005, "angry": 909000014,
    "chicken": 909000006, "dab": 909000005, "selfie": 909000040,
    "shower": 909051004, "flower": 909051002, "petals": 909051013,
}
NUMBER_EMOTES = GENERAL_EMOTES_MAP


EVO_DISPLAY_NAMES = {
    "100": "100 Emote", "ak": "AK-47", "scar": "SCAR", "mp40": "MP40", "chromasonicshot": "Chroma Sonic Shot",
    "dracossoul": "Draco's Soul", "m10_red": "M10 Red", "bornoflight": "Born Of Light",
    "bloodwraith": "Blood Wraith", "chosenvictor": "Chosen Victor",
    "weaponmagician": "Weapon Magician", "drachentear": "Drachen Tear", "groza": "Groza",
    "fireborn": "Fireborn", "cindersummon": "Cinder Summon", "g18": "G18",
    "cyclone": "Cyclone", "p90surfer": "P90 Surfer", "m60": "M60",
    "howlersrage": "Howler's Rage", "realtiger": "Real Tiger",
}


def _pretty_emote_name(name):
    n = str(name).strip()
    return EVO_DISPLAY_NAMES.get(n.lower(), n.replace("_", " ").title())


def get_menu_page(page=1, per_page=5):
    try:
        items = sorted(EMOTE_MENU.items(), key=lambda x: int(x[0]))
    except Exception:
        items = list(EMOTE_MENU.items())

    total_items = len(items)
    if total_items == 0:
        return "[B][C][FF0000]❌ Emote menu is empty."

    total_pages = max(1, math.ceil(total_items / per_page))
    try:
        page = int(page)
    except Exception:
        page = 1
    page = max(1, min(page, total_pages))

    start = (page - 1) * per_page
    end = start + per_page

    text = "[B][C][FFD700]━━━━━━━━━━━━━━━━━━\n"
    text += "[B][C][FF4500]🔫 EVO EMOTE MENU\n"
    text += "[B][C][FFD700]━━━━━━━━━━━━━━━━━━\n"
    for num, name in items[start:end]:
        text += f"[C][00FFFF]{int(num):02d} [FFFFFF]⬩➤ [FFFF00]{_pretty_emote_name(name)}\n"
    text += "[B][C][FFD700]━━━━━━━━━━━━━━━━━━\n"
    nav = [f"[FFFFFF]Page {page}/{total_pages}"]
    if page > 1:
        nav.append(f"[00FF00]◀ /menu {page-1}")
    if page < total_pages:
        nav.append(f"[00FF00]/menu {page+1} ▶")
    text += "[C]" + "   ".join(nav) + "\n"
    text += "[C][FFFFFF]Send the number to get the emote"
    return text


# ═══════════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════════

def get_random_avatar():
    avatar_list = [
        902050001, 902050002, 902050003, 902039016, 902050004,
        902047011, 902047010, 902049015, 902050006, 902049020
    ]
    return random.choice(avatar_list)


def get_random_sticker():
    sticker_packs = [
        ("1200000001", 1, 24),
        ("1200000004", 1, 15),
        ("1200000002", 1, 13),
    ]
    pack_id, start, end = random.choice(sticker_packs)
    sticker_no = random.randint(start, end)
    return f"[1={pack_id}-{sticker_no}]"


async def encrypt_packet(packet_hex, key, iv):
    cipher = AES.new(key, AES.MODE_CBC, iv)
    packet_bytes = bytes.fromhex(packet_hex)
    padded_packet = pad(packet_bytes, AES.block_size)
    return cipher.encrypt(padded_packet).hex()


# ═══════════════════════════════════════════════════════════════
# AUTH TOKEN BUILDERS
# ═══════════════════════════════════════════════════════════════

def _ob56_suffix(region):
    reg = str(region or 'BD').upper()
    return '19' if reg in ('ID', 'BD') else '14' if reg == 'IND' else '15'


def _to_bytes_key(v):
    if isinstance(v, str):
        try:
            return bytes.fromhex(v)
        except Exception:
            return v.encode()
    return v


def build_ob55_online_auth(account_uid, token, kts, key, iv, region='BD'):
    """OB56 online-server login packet (73xx + uid + ts + 0000 + ts + len + enc)."""
    K, V = _to_bytes_key(key), _to_bytes_key(iv)
    enc_token = AES.new(K, AES.MODE_CBC, V).encrypt(pad(token.encode("utf-8"), 16))
    uid_hex = f"{int(account_uid):016x}"
    ts_hex = f"{int(kts):08x}"
    enc_len = f"{len(enc_token):08x}"
    pkt = bytes.fromhex(f"73{_ob56_suffix(region)}{uid_hex}{ts_hex}00000000{ts_hex}{enc_len}{enc_token.hex()}")
    return pkt, enc_token


def create_auth_token_chat(account_id, jwt_token, timestamp, key, iv, region='BD'):
    """OB56 chat-server login packet (92xx + uid + ts + len + enc), returns a hex string."""
    try:
        K, V = _to_bytes_key(key), _to_bytes_key(iv)
        ct = AES.new(K, AES.MODE_CBC, V).encrypt(pad(jwt_token.encode('utf-8'), AES.block_size))
        uid_hex = f"{int(account_id):016x}"
        ts_hex = f"{int(timestamp):08x}"
        len_hex = f"{len(ct):08x}"
        return f"92{_ob56_suffix(region)}{uid_hex}{ts_hex}{len_hex}{ct.hex()}"
    except Exception as e:
        print(f"[AUTH TOKEN ERROR] {e}")
        return None


async def _keepalive_loop(writer, reg, interval):
    """Regular 'I am alive' signal — without it the server drops the connection (the bot goes offline)."""
    ka = bytes.fromhex('02' + _ob56_suffix(reg))
    try:
        while True:
            if writer is None or writer.is_closing():
                return
            writer.write(ka)
            await writer.drain()
            await asyncio.sleep(interval)
    except asyncio.CancelledError:
        return
    except Exception:
        return


async def cHTypE(H):
    if not H:
        return 'Squid'
    elif H == 1:
        return 'CLan'
    elif H == 2:
        return 'PrivaTe'


async def DecodeWhisperMessage(hex_packet):
    packet = bytes.fromhex(hex_packet)
    proto = DEcwHisPErMsG_pb2.DecodeWhisper()
    proto.ParseFromString(packet)
    return proto


async def GeTSQDaTa(D):
    try:
        return D['5']['data']['1']['data'], D['5']['data']['17']['data'], D['5']['data']['31']['data']
    except KeyError:
        return None, None, None


# ═══════════════════════════════════════════════════════════════
# PACKET BUILDERS
# ═══════════════════════════════════════════════════════════════

async def NewClanChatPacket(message_text, key, iv, clan_id=3102281341):
    fields = {
        1: 16801068917, 2: 18, 4: 1,
        5: {
            1: 16801068917, 2: clan_id, 3: 1, 4: 'MUBARAK-Tᴄᴩ',
            5: 1785944381, 7: 6,
            9: {
                1: message_text, 4: 301, 8: '♧MUBARAK-Tᴄᴩ♧', 13: '',
                14: {1: 16801068917},
                18: {1: 16801068917, 3: 1, 4: ''}
            },
            10: 'ar', 13: {2: 1, 3: 1}, 14: '',
            16: int(time.time() * 1000)
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0515', key, iv)


async def AuthClan(clan_id, clan_compiled_data, key, iv):
    if isinstance(clan_compiled_data, str):
        try:
            clan_compiled_data = clan_compiled_data.encode(
                'latin-1', errors='surrogateescape'
            )
        except Exception:
            clan_compiled_data = clan_compiled_data.encode(
                'utf-8', errors='surrogateescape'
            )
    fields = {1: 3, 2: {1: int(clan_id), 2: 1, 4: clan_compiled_data}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '1201', key, iv)


async def SEndMsG(H, message, Uid, chat_id, key, iv):
    TypE = await cHTypE(H)
    if TypE == 'Squid':
        return await xSEndMsgsQ(message, chat_id, key, iv, region or "BD")
    elif TypE == 'CLan':
        try:
            return await xSEndMsg(message, 1, chat_id, chat_id, key, iv)
        except Exception as e:
            print(f"Guild old packet error, fallback: {e}")
            return await NewClanChatPacket(message, key, iv, chat_id)
    elif TypE == 'PrivaTe':
        return await xSEndMsg(message, 2, Uid, Uid, key, iv)


async def SEndPacKeT(OnLinE, ChaT, TypE, PacKeT):
    if TypE == 'ChaT' and ChaT:
        whisper_writer.write(PacKeT); await whisper_writer.drain()
    elif TypE == 'OnLine':
        online_writer.write(PacKeT); await online_writer.drain()


async def safe_send_message(chat_type, message, uid, chat_id, key, iv, max_retries=3):
    for attempt in range(max_retries):
        try:
            packet = await SEndMsG(chat_type, message, uid, chat_id, key, iv)
            if packet:
                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', packet)
                return True
        except Exception as e:
            print(f"❌ Send fail (attempt {attempt+1}): {e}")
            if attempt < max_retries - 1:
                await asyncio.sleep(0.5)
    return False


# ═══════════════════════════════════════════════════════════════
# WELCOME (Fixed Boxes)
# ═══════════════════════════════════════════════════════════════

HELP_DELAY = 0.15
WELCOME_DELAY = 1
WELCOME_COOLDOWN = 1800

WELCOME_TEXT = (
    "[B][C][FFFF00]╔═══════════════╗\n"
    "[B][C][FFFF00]       [FFFFFF]MUBARAK-Tᴄᴩ Bot\n"
    "[B][C][FFFF00]       [FFFFFF]Welcome User\n"
    "[B][C][FFFF00]╚═══════════════╝\n"
    "\n"
    "[B][C][FFFFFF]Hello, Welcome to MUBARAK-Tᴄᴩ!\n"
    "\n"
    "[B][C][00FFFF]╭─── ✦ FEATURES ✦ ───╮\n"
    "[B][FFFFFF]  ⬩➤ AI System\n"
    "[B][FFFFFF]  ⬩➤ Fun Commands\n"
    "[B][FFFFFF]  ⬩➤ Tools System\n"
    "[B][FFFFFF]  ⬩➤ Download System\n"
    "[B][FFFFFF]  ⬩➤ Fast Response\n"
    "[B][C][00FFFF]╰───────────────╯\n"
    "\n"
    "[B][C][FFFFFF]Type [ffff00]/help [ffffff]to see all commands\n"
    "[B][C][FFFFFF]Type menu to open menu\n"
    "\n"
    "[B][C][00FF00]━━━━━━━━━━━━━━━━━\n"
    "[B][C][FFD700]     Lᴜᴄᴋʏ-Pʀᴇᴍɪᴜᴍ-Tᴄᴩ  \n"
    "[B][C][FFFFFF]     Fᴀꜱᴛ • Sᴇᴄᴜʀᴇ • Sᴍᴀʀᴛ\n"
    "[B][C][00FF00]━━━━━━━━━━━━━━━━━"
)
WELCOMED = {}


async def send_welcome(chat_code, key, iv, delay=None):
    now = time.time()
    last = WELCOMED.get(chat_code)
    if last and now - last < WELCOME_COOLDOWN:
        return
    WELCOMED[chat_code] = now
    await asyncio.sleep(WELCOME_DELAY if delay is None else delay)
    await safe_send_message(0, WELCOME_TEXT, None, chat_code, key, iv)


# ═══════════════════════════════════════════════════════════════
# ⭐ CLAN AUTO MESSAGE ⭐
# ═══════════════════════════════════════════════════════════════

async def clan_message_loop():
    global _clan_msg_key, _clan_msg_iv, _clan_msg_bot_uid, _clan_msg_clan_id
    try:
        await asyncio.sleep(5)
        if _clan_msg_clan_id and _clan_msg_clan_id > 0 and _clan_msg_key and _clan_msg_iv:
            clan_msg = """[B][C][FFFF00]╔═══════════════╗
[B][C][FFFF00]       [FFFFFF]Lᴜᴄᴋʏ-Pʀᴇᴍɪᴜᴍ-Tᴄᴩ
[B][C][FFFF00]       [FFFFFF]Wᴇʟᴄᴏᴍᴇ Uꜱᴇʀ
[B][C][FFFF00]╚═══════════════╝

[B][C][FFFFFF]Hello, Welcome to MUBARAK-Tᴄᴩ!

[B][C][00FFFF]╭─── ✦ FEATURES ✦ ───╮
[B][FFFFFF]  ⬩➤ Fun Commands
[B][FFFFFF]  ⬩➤ Tools System
[B][FFFFFF]  ⬩➤ Download System
[B][FFFFFF]  ⬩➤ Fast Response
[B][C][00FFFF]╰───────────────╯

[B][C][FFFFFF]Type [FFFF00]/help [FFFFFF]to see all commands
[B][C][FFFFFF]Type menu to open menu

[B][C][00FF00]━━━━━━━━━━━━━━━━━
[B][C][FFD700]      Lᴜᴄᴋʏ-Pʀᴇᴍɪᴜᴍ-Tᴄᴩ
[B][C][FFFFFF]      Fᴀꜱᴛ • Sᴇᴄᴜʀᴇ • Sᴍᴀʀᴛ
[B][C][00FF00]━━━━━━━━━━━━━━━━━"""
            await safe_send_message(1, clan_msg, _clan_msg_bot_uid, _clan_msg_clan_id, _clan_msg_key, _clan_msg_iv)
            print(f"[CLAN] Startup message sent to clan {_clan_msg_clan_id}")

        while True:
            await asyncio.sleep(18000)  # 5 hours
            if _clan_msg_clan_id and _clan_msg_clan_id > 0 and _clan_msg_key and _clan_msg_iv:
                clan_msg = """[B][C][FFFF00]╔═══════════════╗
[B][C][FFFF00]       [FFFFFF]Lᴜᴄᴋʏ-Pʀᴇᴍɪᴜᴍ-Tᴄᴩ
[B][C][FFFF00]       [FFFFFF]Wᴇʟᴄᴏᴍᴇ Uꜱᴇʀ
[B][C][FFFF00]╚═══════════════╝

[B][C][FFFFFF]Hello, Welcome to MUBARAK-Tᴄᴩ!

[B][C][00FFFF]╭─── ✦ FEATURES ✦ ───╮
[B][FFFFFF]  ⬩➤ Fun Commands
[B][FFFFFF]  ⬩➤ Tools System
[B][FFFFFF]  ⬩➤ Download System
[B][FFFFFF]  ⬩➤ Fast Response
[B][C][00FFFF]╰───────────────╯

[B][C][FFFFFF]Type [FFFF00]/help [FFFFFF]to see all commands
[B][C][FFFFFF]Type menu to open menu

[B][C][00FF00]━━━━━━━━━━━━━━━━━
[B][C][FFD700]      Lᴜᴄᴋʏ-Pʀᴇᴍɪᴜᴍ-Tᴄᴩ
[B][C][FFFFFF]      Fᴀꜱᴛ • Sᴇᴄᴜʀᴇ • Sᴍᴀʀᴛ
[B][C][00FF00]━━━━━━━━━━━━━━━━━"""
                await safe_send_message(1, clan_msg, _clan_msg_bot_uid, _clan_msg_clan_id, _clan_msg_key, _clan_msg_iv)
                print(f"[CLAN] 5-hour message sent to clan {_clan_msg_clan_id}")
    except asyncio.CancelledError:
        print("[CLAN] Message loop cancelled")
    except Exception as e:
        print(f"[CLAN] Message loop error: {e}")


# ═══════════════════════════════════════════════════════════════
# BANNER FUNCTIONS
# ═══════════════════════════════════════════════════════════════


async def DEVIL(client_id, key, iv):
    banner_text = f"""   
.
.
.
[B][C][00FF00]★  A Y A N   B O T ★
[00FF00]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][FF9900]W E L C O M E   T O
[B][C][E75480]A Y A N ' S   G U I L D
[81DACA]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][00FF00]H A V E   A   N I C E   D A Y
[CCFFCC]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][81DACA]P O W E R E D   B Y   A Y A N
[FFFF00]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][00FF00]F O L L O W   M E   O N   T I K T O K
[B][C][FFFFFF]@lite_72
[00008B]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][81DACA]S T A Y   A N D   H A V E   F U N
[B][C][00FF00]W I T H   T H E   G U I L D
        """
    fields = {
        1: 5,
        2: {1: int(client_id), 2: 1, 3: int(client_id), 4: banner_text}
    }
    packet = await CrEaTe_ProTo(fields)
    packet_hex = packet.hex()
    encrypted_packet = await EnC_PacKeT(packet_hex, key, iv)
    header_length = len(encrypted_packet) // 2
    header_length_final = await DecodE_HeX(header_length)
    if len(header_length_final) == 2:
        final_packet = "0515000000" + header_length_final + encrypted_packet
    elif len(header_length_final) == 3:
        final_packet = "051500000" + header_length_final + encrypted_packet
    elif len(header_length_final) == 4:
        final_packet = "05150000" + header_length_final + encrypted_packet
    elif len(header_length_final) == 5:
        final_packet = "0515000" + header_length_final + encrypted_packet
    else:
        final_packet = "0515000000" + header_length_final + encrypted_packet
    return bytes.fromhex(final_packet)


async def DEVIL1(client_id, key, iv):
    gay_text = f"""   
.
.
.
[B][C][00FF00]★  A Y A N   B O T ★
[00FF00]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][FF9900]W E L C O M E   T O
[B][C][E75480]A Y A N ' S   G U I L D
[81DACA]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][00FF00]H A V E   A   N I C E   D A Y
[CCFFCC]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][81DACA]P O W E R E D   B Y   A Y A N
[FFFF00]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][00FF00]F O L L O W   M E   O N   T I K T O K
[B][C][FFFFFF]@lite_72
[00008B]━━━━━━━━━━━━━━━━━━━━━━━━━━
[B][C][81DACA]S T A Y   A N D   H A V E   F U N
[B][C][00FF00]W I T H   T H E   G U I L D
        """
    fields = {1: int(client_id), 2: 5, 4: 50, 5: {1: int(client_id), 2: gay_text}}
    packet = await CrEaTe_ProTo(fields)
    packet_hex = packet.hex()
    encrypted_packet = await EnC_PacKeT(packet_hex, key, iv)
    header_length = len(encrypted_packet) // 2
    header_length_final = await DecodE_HeX(header_length)
    if len(header_length_final) == 2:
        final_packet = "0515000000" + header_length_final + encrypted_packet
    elif len(header_length_final) == 3:
        final_packet = "051500000" + header_length_final + encrypted_packet
    elif len(header_length_final) == 4:
        final_packet = "05150000" + header_length_final + encrypted_packet
    elif len(header_length_final) == 5:
        final_packet = "0515000" + header_length_final + encrypted_packet
    else:
        final_packet = "0515000000" + header_length_final + encrypted_packet
    return bytes.fromhex(final_packet)


# ═══════════════════════════════════════════════════════════════
# bot_core.py (2/3) — MUBARAK-Tᴄᴩ SUPER BOT
# © 2025 MUBARAK-Tᴄᴩ — All rights reserved
# ═══════════════════════════════════════════════════════════════

# ═══════════════════════════════════════════════════════════════
# BADGE COMMAND FUNCTIONS
# ═══════════════════════════════════════════════════════════════

async def request_join_with_badge(target_uid, badge_value, key, iv, region):
    fields = {
        1: 33,
        2: {
            1: int(target_uid),
            2: region.upper(),
            3: 1,
            4: 1,
            5: bytes([1, 7, 9, 10, 11, 18, 25, 26, 32]),
            6: "iG:[C][B][FF0000] MUBARAK-Tᴄᴩ",
            7: 330,
            8: 1000,
            10: region.upper(),
            11: bytes([49, 97, 99, 52, 98, 56, 48, 101, 99, 102, 48, 52, 55, 56, 97, 52, 52, 50, 48, 51, 98, 102, 56, 102, 97, 99, 54, 49, 50, 48, 102, 53]),
            12: 1,
            13: int(target_uid),
            14: {
                1: 2203434355,
                2: 8,
                3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"
            },
            16: 1,
            17: 1,
            18: 312,
            19: 46,
            23: bytes([16, 1, 24, 1]),
            24: int(get_random_avatar()),
            26: "",
            28: "",
            31: {
                1: 1,
                2: int(badge_value)
            },
            32: int(badge_value),
            34: {
                1: int(target_uid),
                2: 8,
                3: bytes([15, 6, 21, 8, 10, 11, 19, 12, 17, 4, 14, 20, 7, 2, 1, 5, 16, 3, 13, 18])
            }
        },
        10: "en",
        13: {
            2: 1,
            3: 1
        }
    }
    packet = (await CrEaTe_ProTo(fields)).hex()
    packet_type = "05" + region_suffix(region)
    return await GeneRaTePk(packet, packet_type, key, iv)


# ═══════════════════════════════════════════════════════════════
# FULL PACKET BUILDERS
# ═══════════════════════════════════════════════════════════════


async def SKANHAIYAAccepted(uid, code, K, V, region):
    fields = {
        1: 4,
        2: {
            1: int(uid), 3: int(uid),
            4: "rYUW\u0017\t\u0007NR\u000f\u0005\u0004\\W\u0002\u000fV\u0004TPQ\u0003\u000f\u0005\u0004]\u0005\u000b\u0000\u0002W\u0005\r\nVY\u0004\u0007\u0007\u0007\u0017\u0001\bNQ\fS\u0005\u000e\u0006\f\u0005\rT\u0002\r\u0000TS\u0007U\u0004X\u0006RY\u0005\u0003\u0003SW\u0000\u000eQ\u0000^\u0014\u0003\u0004JXS\u000f\u0000g{gqfePblEZJp{_xU\bmQW\f\u0007\u000f\u0015\u0007H\\U^CHXh@Ax`\u000f~\rPN~Nz\\\u001fr_ckPU\u000b\u0015\u0005\u0003Ekfp\u007fcY\u0001nWV\u0002\u0005azE~N\u0007HTg\u0007w}@\u0002{\t\u0013\u0001NeNP]DUf|]ugINs{\u0001\\rAgB_\u0004fA]\u0004\r\u001a\u0000HpOv\\\u0005|gS\u0019\\A\u007fWW\u0003\u007fTqFGi\u0004Qr\u0019dW\u0004\u0011\rD\u0002yeZ]A\u0016a\u0007Ungeg\u0007E\\P\u001b\u000b\u0004\u0005dd\ff\r\u000f\u0017\t\u000fNRyZd\u0012tZ\fe\u0007AGv\u007fw]{P\u001c\u007f\u000ff\u0005ZJK\u0004\u0005\u0014\u0001Jgq\u001frymsB\u0001\u000fd`\u001bj~[}\u0004SDZ|IxKB\u0000\n\u0011\u0002J^`tjYN\u0007WQdE[PQ\u0002_{VP`S\t\u007f\u001dP\n\u000f\u000f\u0015\u0004\u0004L{V\u0003@yP[rgJ{Hpk\u0001\u000bw\u0001Agt_\u0003HxPc\u000b\u0017\u0005E`y\ngWoy\u0006S{A\u001b``Y\u0002Xzw}dDWOKsg\t\u0013\u000eNf\u000e\\`\u0005AwJc\u0003BM\u0001^\u0000R\u0002Qoh]tbS~`G\r\u001a\u0004HibAQ\u000f^XNt~kDUWaeaNqcLQ]Py[G\u0004",
            8: 1,
            9: {
                1: "08FBA33CFF105FDD02030A01111100000003000100020000B687046B0D6D2083467625141101030175a63c900e748c3f6a311e04000000ff00040202cacfa16d",
                2: 197,
                3: "735154531406054a035305025a0e50560f5100040250020f5e0401520653000303505e0d520302501500064d705548424e1f051a001e12040a441d45677f5a56477574565e4f6274451d585849005a4f456d5b64670c1400496d017842740c670100040069536e72586c02016e657e566b524403081500044d0d515b637f757c19095c7c510b00417f565e5e066f5b584d6e02400a160e4d58496d0177400e750763605c575d0f7d5f475e5f4c407f4b60534b0b140549751e66407a4860726e44400e6103557e515c646f43577106077b60051b0f4b4e474e58457e4f615c01406000051e0361516e7b67614e040102540c1609004a0e40730f62517f446a135179507e706850547f7e7a67795553597c0a1206445b456640046265725c4d505d446d50737b7c42035970486370645e0b12034d506f5c7a1c554f574b0e765a0f0a7364505203477569456c6c420f0a1604014b647149136c186f795f5d78755e550e7842545e53747b08705f7f5d0a14004a08666b5a5b5f00045c7f5e584d72584262705f56055c61475564790515004b76514178587f52797a0f077a070953507d7f4d784f794f667b4256081b0e4a75627d4778417a06717574747c4c78557b4b7a0a697f0e714573600a",
                4: "{Y_R", 6: 13, 7: "1c6f017306741513", 8: "2.126.22", 9: 2, 10: 1,
                11: "036262535136784d584e38742b416456324b796f566c6537392f763672324d4773683377706379634f6b6b6f7447397934523930517432797246474c464c624c777a7747344d4d5257623146756d2b6556777a62597736743973492b787059612f55596e43465a59485235713348705830306c485a6f3632565145574e7145705866414c38734a754646575247386d376f5444566a4c484c576e714c52576f4e653236437a734c346a4144482b71694b55384d71476c5936546669544863716c487a345568463869396a365233366d49774b71746c36714f797568513854367945714b69742f45466d2b3636634b787649304f384d6c41385166454b6253467366477a2f30684e6a543873305369722f3962635a2f4679376c752f61632f366765704d415734566b442b36374f535756473665377a775a79312b797a42334b70632b7571782b577437414d39727761644439575765704570567849526d66654f5847627775787a68574b5664344c49586f415a364b387063647450627953575857455135706a542b653669365a2f6177444a3179356f774d5a534f64487262392b7877424a4d444f7848565a7a483372547a30314a316738517675466b656c3042433746473630683456427041494457487956684e794b4f5145507139467a4a6272686b316146306768766578512f6a2f484767426a5268675134645243372b477a5a687a2b77505967376454746f2b494d56363774642b54435653314234346b4148395a6d415872763758615941626477644e664f533170484875736b7336346f72463452534d3772656345417661484e61484854314c5545686e786a5a616d4d4f303d"
            },
            10: str(code),
            11: {1: "IDC3", 2: 84, 3: "BD"},
            13: "en", 16: "374f5219",
            20: {1: 21}, 23: "a_1477547277882450725", 27: {1: 2, 2: 8}
        }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0515', K, V)


async def leave_channel_req(channel_id, channel_type, key, iv):
    fields = {1: 4, 2: {1: int(channel_id), 2: int(channel_type), 3: "en"}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '1215', key, iv)


async def send_sticker_packet(target_uid, chat_id, key, iv, nickname="MUBARAK-Tᴄᴩ"):
    try:
        sticker_value = get_random_sticker()
        fields = {
            1: 1,
            2: {
                1: int(target_uid), 2: int(chat_id),
                5: int(time.time()),
                8: f'{{"StickerStr" : "{sticker_value}", "type":"Sticker"}}',
                9: {
                    1: f"[C][B][FF0000]{nickname}", 2: get_random_avatar(), 4: 330, 5: 827001007,
                    8: "MUBARAK-Tᴄᴩ TEAM", 10: 1, 11: 66, 12: 66, 13: {1: 2},
                    14: {1: 1158053040, 2: 8, 3: b"\x10\x15\x08\x0a\x0b\x15\x0c\x0f\x11\x04\x07\x02\x03\x0d\x0e\x12\x01\x05\x06"}
                },
                10: "en", 13: {2: 2, 3: 1}, 14: {}
            }
        }
        packet_hex = (await CrEaTe_ProTo(fields)).hex()
        encrypted = await encrypt_packet(packet_hex, key, iv)
        pl = len(encrypted) // 2
        hl = f"{pl:04x}"
        prefix = "121500" + ("0" * (6 - len(hl)))
        return bytes.fromhex(prefix + hl + encrypted)
    except Exception as e:
        print(f"❌ Sticker error: {e}")
        return None


async def animation_packet(animation_id, key, iv):
    fields = {1: 88, 2: {1: {1: int(animation_id)}}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted = await encrypt_packet(packet_hex, key, iv)
    pl = len(encrypted) // 2
    hl = format(pl, 'x')
    final = "051500" + "0" * (6 - len(hl)) + hl + encrypted
    return bytes.fromhex(final)


async def Look_Changer(bundle_id, key, iv, look_type=1, region="bd"):
    fields = {1: 88, 2: {1: {1: bundle_id, 2: look_type}, 2: 2}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted = await encrypt_packet(packet_hex, key, iv)
    hl = await DecodE_HeX(len(encrypted) // 2)
    pt = "05" + region_suffix(region)
    if len(hl) == 2:
        h = f"{pt}000000"
    elif len(hl) == 3:
        h = f"{pt}00000"
    elif len(hl) == 4:
        h = f"{pt}0000"
    elif len(hl) == 5:
        h = f"{pt}000"
    else:
        h = f"{pt}000000"
    return bytes.fromhex(h + hl + encrypted)


async def convert_kyro_to_your_system(target_uid, chat_id, key, iv, nickname="MUBARAK-Tᴄᴩ", title_id=None):
    try:
        if title_id is None:
            available_titles = [905090075, 904990072, 904990069, 905190079, 904090014, 904090015,
                                904090024, 904090025, 904090026, 904090027, 904990070, 904990071]
            title_id = random.choice(available_titles)
        fields = {
            1: 1,
            2: {
                1: int(target_uid), 2: int(chat_id),
                5: int(time.time()),
                8: f'{{"TitleID":{title_id},"type":"Title"}}',
                9: {
                    1: f"[C][B][FF0000]{nickname}", 2: get_random_avatar(), 4: 330, 5: 827001007,
                    8: "MUBARAK-Tᴄᴩ TEAM", 10: 1, 11: 1, 13: {1: 2},
                    14: {1: 1158053040, 2: 8, 3: b"\x10\x15\x08\x0a\x0b\x15\x0c\x0f\x11\x04\x07\x02\x03\x0d\x0e\x12\x01\x05\x06"}
                },
                10: "en", 13: {2: 2, 3: 1}, 14: {}
            }
        }
        packet_hex = (await CrEaTe_ProTo(fields)).hex()
        encrypted = await encrypt_packet(packet_hex, key, iv)
        pl = len(encrypted) // 2
        hl = f"{pl:04x}"
        prefix = "121500" + ("0" * (6 - len(hl)))
        return bytes.fromhex(prefix + hl + encrypted)
    except Exception as e:
        print(f"❌ Title error: {e}")
        return None


# ═══════════════════════════════════════════════════════════════
# 3bot_core.py — MUBARAK-Tᴄᴩ SUPER BOT (Loops)
# ═══════════════════════════════════════════════════════════════


async def evo_gun_cycle(uids, evo_ids_list, key, iv, region):
    global evo_cycle_running
    cc = 0
    while evo_cycle_running:
        cc += 1
        for emote_id in evo_ids_list:
            if not evo_cycle_running:
                break
            for uid_str in uids:
                try:
                    H = await Emote_k(int(uid_str), int(emote_id), key, iv, region)
                    await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                except Exception as e:
                    print(f"Emote error: {e}")
            if evo_cycle_running:
                for i in range(5):
                    if not evo_cycle_running:
                        break
                    await asyncio.sleep(1)
        if evo_cycle_running:
            await asyncio.sleep(2)


# ═══════════════════════════════════════════════════════════════
# 4bot_core.py — MUBARAK-Tᴄᴩ SUPER BOT (API + Helpers)
# ═══════════════════════════════════════════════════════════════


def get_available_room(hex_packet):
    try:
        return json.dumps(PrOtO(hex_packet))
    except Exception as e:
        print(f"get_available_room error: {e}")
        return None


def get_player_status(packet):
    j = get_available_room(packet)
    if not j:
        return "OFFLINE"
    p = json.loads(j)
    try:
        data = p["5"]["data"]["1"]["data"]
        st   = data["3"]["data"]
        if st == 1:
            return "SOLO"
        if st == 2:
            if "9" in data and "data" in data["9"]:
                gc = data["9"]["data"]
                mx = data["10"]["data"] + 1
                return f"INSQUAD ({gc}/{mx})"
            return "INSQUAD"
        if st in (3, 5):
            return "INGAME"
        if st == 4:
            return "IN ROOM"
        if st in (6, 7):
            return "IN SOCIAL ISLAND MODE"
        return "NOTFOUND"
    except Exception:
        return "OFFLINE"


def get_idroom_by_idplayer(packet):
    try:
        p = json.loads(get_available_room(packet))
        return p["5"]["data"]["1"]["data"]["15"]["data"]
    except Exception:
        return None


def get_leader(packet):
    try:
        p = json.loads(get_available_room(packet))
        return p["5"]["data"]["1"]["data"]["8"]["data"]
    except Exception:
        return None


def save_to_cache(player_id, data):
    cache = {}
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "rb") as f:
                cache = pickle.load(f)
        except Exception:
            cache = {}
    data["saved_at"] = time.time()
    cache[str(player_id)] = data
    with open(CACHE_FILE, "wb") as f:
        pickle.dump(cache, f)


# ═══════════════════════════════════════════════════════════════
# /mimic helpers
# ═══════════════════════════════════════════════════════════════


# ═══════════════════════════════════════════════════════════════
# 4bot_core.py (C) — /hi + /check
# ═══════════════════════════════════════════════════════════════


BAN_PERIOD_MAP_BN = {
    1: "Permanent (banned this week)", 2: "Permanent (banned this month)",
    3: "Permanent (banned in the last 3 months)", 4: "Permanent (banned in the last 6 months)",
    5: "Permanent (banned in the last year)", 6: "Permanent", 0: "Permanent",
}
BAN_PERIOD_MAP_EN = {
    1: "Permanent (banned this week)", 2: "Permanent (banned this month)",
    3: "Permanent (banned in the last 3 months)", 4: "Permanent (banned in the last 6 months)",
    5: "Permanent (banned in the last year)", 6: "Permanent", 0: "Permanent",
}


# ═══════════════════════════════════════════════════════════════
# 5bot_core.py — MUBARAK-Tᴄᴩ SUPER BOT (Online TCP Handler)
# ═══════════════════════════════════════════════════════════════

async def TcPOnLine(ip, port, key, iv, AutHToKen, reconnect_delay=0.5):
    global online_writer, whisper_writer, region
    global pending_ghost_future, ghost_team_id, ghost_squad_code
    global emote_hijack, bot_uid

    ka_task = None
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            online_writer = writer
            token_bytes = bytes.fromhex(AutHToKen) if isinstance(AutHToKen, str) else AutHToKen
            writer.write(token_bytes)
            await writer.drain()
            print(f"✅ ONLINE connected to {ip}:{port}")
            ka_task = asyncio.create_task(_keepalive_loop(writer, region, 3.0))

            while True:
                data = await reader.read(9999)
                if not data:
                    break
                hex_data = data.hex()

                if hex_data.startswith("0f00") and len(hex_data) > 100:
                    try:
                        print("📡 Received status response packet")
                        proto_part = f'08{hex_data.split("08", 1)[1]}'
                        parsed = get_available_room(proto_part)
                        if parsed:
                            pj = json.loads(parsed)
                            if "2" in pj and pj["2"]["data"] == 15:
                                player_id     = pj["5"]["data"]["1"]["data"]["1"]["data"]
                                player_status = get_player_status(proto_part)
                                entry = {
                                    "status":      player_status,
                                    "packet":      proto_part,
                                    "timestamp":   time.time(),
                                    "full_packet": hex_data,
                                    "parsed_json": pj,
                                }
                                d1 = pj["5"]["data"]["1"]["data"]
                                if (d1.get("3", {}).get("data") == 1 and
                                        d1.get("11", {}).get("data") == 1):
                                    entry["special_state"] = "SOLO_WITH_FLAG_1"
                                if "IN ROOM" in player_status:
                                    rid = get_idroom_by_idplayer(proto_part)
                                    if rid:
                                        entry["room_id"] = rid
                                elif "INSQUAD" in player_status:
                                    lid = get_leader(proto_part)
                                    if lid:
                                        entry["leader_id"] = lid
                                save_to_cache(player_id, entry)
                                print(f"✅ Cached status: {player_id} = {player_status}")
                    except Exception as e:
                        print(f"❌ status parse error: {e}")
                    continue

                if not hex_data.startswith("0500"):
                    continue

                try:
                    packet_json = json.loads(await DeCode_PackEt(hex_data[10:]))
                except Exception:
                    continue

                try:
                    if ('5' in packet_json and 'data' in packet_json['5'] and
                        '1' in packet_json['5']['data'] and '8' in packet_json['5']['data']):
                        owner = packet_json['5']['data']['1']['data']
                        code = packet_json['5']['data']['8']['data']
                        print(f"📩 Squad invite from {owner}")
                        join_pkt = await SKANHAIYAAccepted(owner, code, key, iv, region)
                        if join_pkt and online_writer:
                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', join_pkt)
                except Exception:
                    pass

                try:
                    uid_g, chat_code, squad_code = await GeTSQDaTa(packet_json)
                    if uid_g is not None:
                        try:
                            MUBARAK_music.on_squad_joined(uid_g, chat_code, region, bot_uid)
                        except Exception:
                            pass
                        INV_JOIN = await AutH_Chat(3, uid_g, chat_code, key, iv)
                        await SEndPacKeT(whisper_writer, online_writer, 'ChaT', INV_JOIN)
                        asyncio.create_task(send_welcome(uid_g, key, iv))

                        try:
                            p1 = await DEVIL1(uid_g, key, iv)
                            p2 = await DEVIL(uid_g, key, iv)
                            if p1 and online_writer:
                                online_writer.write(p1)
                                await online_writer.drain()
                                await asyncio.sleep(0.2)
                            if p2 and online_writer:
                                online_writer.write(p2)
                                await online_writer.drain()
                        except Exception:
                            pass
                except Exception:
                    pass

                try:
                    if pending_ghost_future and not pending_ghost_future.done():
                        f5 = packet_json.get('5', {}).get('data', {})
                        if '31' in f5:
                            ghost_squad_code = f5['31'].get('data')
                        if '1' in f5:
                            ghost_team_id = f5['1'].get('data')
                        if ghost_team_id and ghost_squad_code:
                            pending_ghost_future.set_result(True)
                except Exception:
                    pass

                try:
                    if packet_json.get('4', {}).get('data') == 8:
                        f5 = packet_json.get('5', {}).get('data', {})
                        if f5.get('2', {}).get('data') == 5:
                            chat_code = f5.get('17', {}).get('data')
                            if chat_code is not None:
                                WELCOMED.pop(chat_code, None)
                                MUBARAK_music.on_kicked()
                                LeAvE = await leave_channel_req(chat_code, 3, key, iv)
                                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', LeAvE)
                                print("🚪 Kicked! Left the channel")
                except Exception:
                    pass

            if ka_task:
                ka_task.cancel()
            writer.close()
            await writer.wait_closed()
            online_writer = None
        except Exception as e:
            print(f"Online error: {ip}:{port} - {e}")
            if ka_task:
                ka_task.cancel()
            online_writer = None
        await asyncio.sleep(reconnect_delay)


# ═══════════════════════════════════════════════════════════════
# 6bot_core.py — Chat TCP Handler (Part A)
# ═══════════════════════════════════════════════════════════════

async def TcPChaT(ip, port, AutHToKen, key, iv, ready_event, region,
                  clan_id=None, clan_data=None, reconnect_delay=0.5):
    global whisper_writer, online_writer, spm_tasks, ToKen, bot_uid
    global bot_enabled, emote_hijack, spam_targets
    global evo_cycle_running, evo_cycle_task, ban_task, ban_running, ban_targets
    global fast_spam_running, fast_spam_task
    global custom_spam_running, custom_spam_task
    global msg_spam_running, msg_spam_task, mg_spam_task
    global reject_spam_running, reject_spam_task
    global freeze_running, freeze_task
    global _clan_message_task, _clan_msg_key, _clan_msg_iv
    global _clan_msg_bot_uid, _clan_msg_clan_id

    print(f"📡 {region} → TCP CHAT connecting...")

    chat_ka_task = None
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            whisper_writer = writer
            bytes_payload = bytes.fromhex(AutHToKen) if isinstance(AutHToKen, str) else AutHToKen
            whisper_writer.write(bytes_payload)
            await whisper_writer.drain()
            ready_event.set()
            print(f"✅ CHAT connected to {ip}:{port}")
            chat_ka_task = asyncio.create_task(_keepalive_loop(writer, region, 8.0))

            if clan_id and clan_data:
                try:
                    pK = await AuthClan(clan_id, clan_data, key, iv)
                    whisper_writer.write(pK)
                    await whisper_writer.drain()
                    print(f"✅ AuthClan sent for clan {clan_id}")
                except Exception as e:
                    print(f"❌ AuthClan failed: {e}")
            else:
                if not getattr(TcPChaT, "_no_clan_notice_shown", False):
                    print("ℹ️ No clan_id/clan_data — clan chat unavailable (notice shown once)")
                    TcPChaT._no_clan_notice_shown = True

            if clan_id and clan_id > 0:
                if _clan_message_task is None or _clan_message_task.done():
                    _clan_msg_key = key
                    _clan_msg_iv = iv
                    _clan_msg_bot_uid = int(bot_uid) if bot_uid else 0
                    _clan_msg_clan_id = int(clan_id)
                    _clan_message_task = asyncio.create_task(clan_message_loop())
                    print(f"[CLAN] Auto-message task started for clan {_clan_msg_clan_id}")


            while True:
                data = await reader.read(9999)
                if not data:
                    break
                if not data.hex().startswith("120000"):
                    continue

                try:
                    response = await DecodeWhisperMessage(data.hex()[10:])
                    uid = response.Data.uid
                    chat_id = response.Data.Chat_ID
                    XX = response.Data.chat_type
                    inPuTMsG = response.Data.msg.lower()
                    msg_raw = response.Data.msg
                except Exception:
                    continue

                try:
                    msg_str = await DeCode_PackEt(data.hex()[10:])
                    chatdata = json.loads(msg_str) if msg_str else {}

                    if "5" in chatdata and "data" in chatdata["5"]:
                        inner = chatdata["5"]["data"]

                        if "8" in inner and "data" in inner["8"]:
                            raw_data = inner["8"]["data"]
                            try:
                                data_json = json.loads(raw_data)
                                packet_type = data_json.get("type")

                                if packet_type == "Sticker":
                                    target_uid = inner["1"]["data"]
                                    if str(target_uid) != str(bot_uid) and EVO_IDS:
                                        emote_id = pick_evo_emote(target_uid)
                                        emote_packet = await Emote_k(int(target_uid), int(emote_id), key, iv, region)
                                        if emote_packet and online_writer:
                                            online_writer.write(emote_packet)
                                            await online_writer.drain()
                                            print(f"🎭 Sticker Reply: Emote {emote_id} sent to {target_uid}")

                                        if is_admin_uid(target_uid):
                                            honorific = admin_honorific(target_uid)
                                            sticker_reply = f"[B][C][00FF00]✅ Eᴍᴏᴛᴇ Sᴇɴᴛ Sᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ {honorific}! 🎭"
                                        else:
                                            STICKER_REPLIES = [
                                                "[B][C][00FF00]Wᴏᴡ! Nɪᴄᴇ Eᴍᴏᴛᴇ, Yᴏᴜ! ✨",
                                                "[B][C][FFD700]Hᴀʜᴀ, Yᴏᴜʀ Eᴍᴏᴛᴇ Iꜱ Sᴏ Cᴜᴛᴇ! 🥰",
                                                "[B][C][00FFFF]Tʜᴀᴛ Eᴍᴏᴛᴇ Lᴏᴏᴋꜱ Gʀᴇᴀᴛ! 😄",
                                                "[B][C][FF69B4]Yᴏᴜʀ Eᴍᴏᴛᴇ Mᴀᴅᴇ Mʏ Dᴀʏ! 💖",
                                                "[B][C][7FFFD4]Nɪᴄᴇ Oɴᴇ Bʀᴏ, Tʜᴀᴛ Eᴍᴏᴛᴇ Wᴀꜱ Fᴜɴ! 🎉",
                                                "[B][C][FFA500]Tʜɪꜱ Eᴍᴏᴛᴇ Iꜱ Aᴡᴇꜱᴏᴍᴇ! 🔥",
                                                "[B][C][ADFF2F]Yᴏᴜ Aʀᴇ Hᴀᴠɪɴɢ Sᴏ Mᴜᴄʜ Fᴜɴ Wɪᴛʜ Eᴍᴏᴛᴇꜱ! 😊",
                                                "[B][C][FF1493]Bᴇᴀᴜᴛɪꜰᴜʟ Eᴍᴏᴛᴇ! Sᴇɴᴅ Mᴏʀᴇ! 🌟",
                                            ]
                                            sticker_reply = random.choice(STICKER_REPLIES)
                                        await safe_send_message(XX, sticker_reply, target_uid, chat_id, key, iv)

                                elif packet_type == "Title":
                                    sender_uid = inner["1"]["data"]
                                    title_id = data_json.get("TitleID")

                                    if str(sender_uid) != str(bot_uid):
                                        try:
                                            nickname = response.Data.Details.Nickname
                                        except Exception:
                                            nickname = "Player"

                                        if is_admin_uid(sender_uid):
                                            honorific = admin_honorific(sender_uid)
                                            ADMIN_TITLE_REPLIES = [
                                                f"[B][C][00FF00]Wᴇʟᴄᴏᴍᴇ {honorific} ⬩➤ {nickname} [FFFF00]Yᴏᴜʀ Tɪᴛʟᴇ Lᴏᴏᴋꜱ Bᴇᴀᴜᴛɪꜰᴜʟ! ⭐",
                                                f"[B][C][00FFFF]{honorific} {nickname}, Tʜᴀᴛ Tɪᴛʟᴇ Lᴏᴏᴋꜱ Aᴡᴇꜱᴏᴍᴇ! 👑",
                                                f"[B][C][FFD700]{honorific} {nickname}! Yᴏᴜʀ Sᴛʏʟᴇ Iꜱ Tʜᴇ Bᴇꜱᴛ! 🔥",
                                                f"[B][C][FF69B4]Wᴇʟᴄᴏᴍᴇ {honorific} {nickname}, Yᴏᴜ Lᴏᴏᴋ Gʀᴇᴀᴛ Tᴏᴅᴀʏ! ✨",
                                            ]
                                            reply_msg = random.choice(ADMIN_TITLE_REPLIES)
                                        else:
                                            TITLE_REPLIES = [
                                                f"[B][C][00FF00]Wᴏᴡ {nickname}, Tʜᴀᴛ Tɪᴛʟᴇ Iꜱ Bᴇᴀᴜᴛɪꜰᴜʟ! ✨",
                                                f"[B][C][FFD700]Nɪᴄᴇ Tɪᴛʟᴇ {nickname}! Lᴏᴏᴋꜱ Gʀᴇᴀᴛ 😊",
                                                f"[B][C][00FFFF]{nickname} Yᴏᴜʀ Tɪᴛʟᴇ Iꜱ Aᴡᴇꜱᴏᴍᴇ! 🔥",
                                                f"[B][C][FF69B4]Hᴀʜᴀ {nickname}, I Lᴏᴠᴇᴅ Tʜᴀᴛ Tɪᴛʟᴇ! 🎉",
                                                f"[B][C][ADFF2F]{nickname} Yᴏᴜʀ Tɪᴛʟᴇ Lᴏᴏᴋꜱ Gʀᴇᴀᴛ! 😄",
                                                f"[B][C][7FFFD4]Bᴇᴀᴜᴛɪꜰᴜʟ Tɪᴛʟᴇ {nickname}! Sʜᴏᴡ Mᴇ Mᴏʀᴇ! 🌟",
                                            ]
                                            reply_msg = random.choice(TITLE_REPLIES)

                                        await safe_send_message(XX, reply_msg, sender_uid, chat_id, key, iv)
                                        await asyncio.sleep(0.5)

                                        title_packet = await convert_kyro_to_your_system(
                                            target_uid=sender_uid,
                                            chat_id=chat_id,
                                            key=key,
                                            iv=iv,
                                            nickname="MUBARAK-Tᴄᴩ",
                                            title_id=title_id
                                        )
                                        if title_packet and whisper_writer:
                                            whisper_writer.write(title_packet)
                                            await whisper_writer.drain()
                                            print(f"✅ Title {title_id} copied from {sender_uid}")

                                        if EVO_IDS:
                                            emote_id = pick_evo_emote(sender_uid)
                                            emote_pkt = await Emote_k(int(sender_uid), int(emote_id), key, iv, region)
                                            if emote_pkt and online_writer:
                                                online_writer.write(emote_pkt)
                                                await online_writer.drain()
                                                print(f"🎭 Title Reply: Emote {emote_id} sent to {sender_uid}")
                            except Exception:
                                pass
                except Exception:
                    pass

                if not bot_enabled and not inPuTMsG.strip().startswith('/on'):
                    if inPuTMsG.strip() != '/on':
                        continue

                # ═══════════════════════════════════════════════
                # /menu
                # ═══════════════════════════════════════════════
                if inPuTMsG.strip().startswith('/menu'):
                    parts = inPuTMsG.strip().split()
                    page = 1
                    if len(parts) >= 2:
                        try:
                            page = int(parts[1])
                        except Exception:
                            page = 1
                    try:
                        menu_text = get_menu_page(page, per_page=5)
                        await safe_send_message(XX, menu_text, uid, chat_id, key, iv)
                        print(f"📋 /menu page {page} sent")
                    except Exception as e:
                        print(f"/menu error: {e}")
                        await safe_send_message(
                            XX, f"[B][C][FF0000]❌ Menu error: {str(e)[:60]}",
                            uid, chat_id, key, iv
                        )

                # ═══════════════════════════════════════════════
                # /on  /off
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() == '/on':
                    if not is_admin_uid(uid):
                        await safe_send_message(
                            XX, "[B][C][FF0000]❌ Only admin can use /on",
                            uid, chat_id, key, iv
                        )
                    else:
                        bot_enabled = True
                        await safe_send_message(
                            XX, "[B][C][FFFFFF]✅ Bot is now ON",
                            uid, chat_id, key, iv
                        )

                elif inPuTMsG.strip() == '/off':
                    if not is_admin_uid(uid):
                        await safe_send_message(
                            XX, "[B][C][FF0000]❌ Only admin can use /off",
                            uid, chat_id, key, iv
                        )
                    else:
                        bot_enabled = False
                        await safe_send_message(
                            XX, "[B][C][FF0000]⛔ Bot is now OFF",
                            uid, chat_id, key, iv
                        )

                # ═══════════════════════════════════════════════
                # /help
                # ═══════════════════════════════════════════════
                if inPuTMsG.strip() in ("/help", "help", "bot help", "/lucky"):
                    h1 = """[B][C][00BFFF]━━━ SQUAD ━━━
[C][B][FFFFFF]┣ ⬩➤ /join <uid> [00FFFF]» join squad
[C][B][FFFFFF]┣ ⬩➤ /5 [00FFFF]» 5-player squad
[C][B][FFFFFF]┣ ⬩➤ /exit [00FFFF]» leave
[B][C][00BFFF]━━━━━━━━━━━━━━"""

                    h3 = """[B][C][FFA500]━━━ MORE ━━━
[C][B][FFFFFF]┣ ⬩➤ /b <1-13> [00FFFF]» bundle
[C][B][FFFFFF]┣ ⬩➤ /menu [00FFFF]» evo emote menu
[C][B][FFFFFF]┣ ⬩➤ /help [00FFFF]» this menu
[C][B][FFFFFF]┣ ⬩➤ /love <name> [00FFFF]» love
[C][B][FFFFFF]┣ ⬩➤ /gali <name> [00FFFF]» funny roast
[C][B][FFFFFF]┣ ⬩➤ /ai <text> [00FFFF]» ask AI
[C][B][FFFFFF]┣ ⬩➤ /play3, 4.. [00FFFF]» voice
[B][C][FFA500]━━━━━━━━━━━━━"""

                    h_music = """[B][C][FF1493]━━━ MUSIC ━━━
[C][B][FFFFFF]┣ ⬩➤ /play <song> [00FFFF]» play song
[C][B][FFFFFF]┣ ⬩➤ /pause [00FFFF]» pause music
[C][B][FFFFFF]┣ ⬩➤ /resume [00FFFF]» resume music
[C][B][FFFFFF]┣ ⬩➤ /stop [00FFFF]» stop music
[C][B][FFFFFF]┣ ⬩➤ /play 2 [00FFFF]» long audio
[C][B][FFFFFF]┣ ⬩➤ /say <text> [00FFFF]» bot speaks
[C][B][FFFFFF]┣ ⬩➤ /music [00FFFF]» music status
[B][C][FF1493]━━━━━━━━━━━━━━"""

                    h4 = """[B][C][9370DB]━━ ADMIN ONLY ━━
[C][B][FFFFFF]┣ ⬩➤ /on [00FFFF]» turn bot on
[C][B][FFFFFF]┣ ⬩➤ /off [00FFFF]» turn bot off
[B][C][9370DB]━━━━━━━━━━━━━━━"""

                    h5 = """[B][C][FFD700]════════════════
[C][B][FFFFFF]★ A Y A N   T C P   B O T ★
[B][C][FFD700]════════════════
[C][B][FFFFFF]YouTube: @mubarak_talha
[C][B][FFFFFF]TikTok: @lite_72
[C][B][FFFFFF]Telegram: @itstalha71
[B][C][FFD700]════════════════"""

                    asyncio.create_task(MUBARAK_music.speak_help())
                    for m in (h1, h3, h_music, h4, h5):
                        try:
                            P = await SEndMsG(XX, m, uid, chat_id, key, iv)
                            if P:
                                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', P)
                            await asyncio.sleep(HELP_DELAY)
                        except Exception:
                            pass


                # ═══════════════════════════════════════════════
                # MUSIC / MIC:  /play <song>  /stop  /say <text>  /music
                # ═══════════════════════════════════════════════
                elif MUBARAK_music.is_music_command(inPuTMsG):
                    async def _music_reply(_text, _XX=XX, _uid=uid, _cid=chat_id):
                        await safe_send_message(_XX, _text, _uid, _cid, key, iv)
                    try:
                        await MUBARAK_music.handle_command(msg_raw, _music_reply)
                    except Exception as e:
                        print(f"❌ Music command error: {e}")

                # ═══════════════════════════════════════════════
                # /5 - create a 5-player squad — ⭐ FULLY FIXED ⭐
                # ═══════════════════════════════════════════════
                elif inPuTMsG.split()[:1] == ['/join']:
                    parts = inPuTMsG.split()
                    target = parts[1] if len(parts) > 1 else str(uid)
                    if not is_admin_uid(uid):
                        note = "[B][C][FF0000]Only admin can use /join"
                    elif not target.isdigit():
                        note = "[B][C][FFFFFF]Usage: /join <uid>"
                    else:
                        # one request only; the squad leader has to accept it
                        pkt = await request_join_with_badge(int(target), 1048576, key, iv, region)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', pkt)
                        note = f"[B][C][00FF00]Join request sent to {target}. Accept it in game."
                    await safe_send_message(XX, note, uid, chat_id, key, iv)

                elif inPuTMsG.strip().startswith('/5') and not inPuTMsG.strip().startswith('/50'):
                    try:
                        await safe_send_message(
                            XX,
                            f"[B][C]{get_random_color()}\n\n5 Pʟᴀʏᴇʀꜱ Gʀᴩ Cʀᴇᴀᴛᴇɪɴɢ...\n",
                            uid, chat_id, key, iv
                        )

                        # Step 1: Bot opens squad (bot = captain)
                        PAc = await OpEnSq_new(key, iv, region)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', PAc)
                        await asyncio.sleep(1.5)

                        # Step 2: Upgrade squad to 5 slots
                        # ⭐ FIX: captain = bot_uid (previously wrongly uid = admin)
                        captain = int(bot_uid) if bot_uid else int(uid)
                        C = await cHSq_new(5, captain, key, iv, region)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', C)
                        print(f"[TEAM5] Upgrade packet sent with captain={captain}")
                        await asyncio.sleep(1.5)

                        # Step 3: Invite the admin (3 retries for packet loss)
                        for attempt in range(3):
                            V = await SEnd_InV_new(5, uid, key, iv, region)
                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', V)
                            print(f"[TEAM5] Invite attempt {attempt+1} → uid={uid} (region={region})")
                            await asyncio.sleep(1.0)

                        await asyncio.sleep(1.0)

                        # Step 4: Bot exits → admin becomes new captain
                        E = await ExiT(None, key, iv)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', E)

                        await safe_send_message(
                            XX,
                            "[B][C][00FF00]✅ 5 Pʟᴀʏᴇʀ ɢʀᴩ ᴄʀᴇᴀᴛᴇ Sᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ!\n"
                            "[B][C][FFFF00]📩 Iɴᴠɪᴛᴇ Sᴇɴᴅ Sᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ ",
                            uid, chat_id, key, iv
                        )
                    except Exception as e:
                        print(f"Team5 error: {e}")
                        await safe_send_message(
                            XX,
                            f"[B][C][FF0000]❌ Team5 error: {str(e)[:80]}",
                            uid, chat_id, key, iv
                        )


                # ═══════════════════════════════════════════════
                # /exit  /leave
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/exit') or inPuTMsG.startswith('/leave'):
                    exit_message = (
                        f"[B][C]{get_random_color()}\n✅ Lᴇᴀᴠɪɴɢ ᴛʜᴇ Sǫᴜᴀᴅ!\n"
                        f"[B][C]{get_random_color()}\n✅ Sᴇᴇ Yᴏᴜ Sᴏᴏɴ, Tᴀᴋᴇ Cᴀʀᴇ! 👋"
                    )
                    await safe_send_message(XX, exit_message, uid, chat_id, key, iv)
                    async def leave_after_goodbye(w=whisper_writer, o=online_writer, u=uid):
                        await MUBARAK_music.say_goodbye()
                        await SEndPacKeT(w, o, 'OnLine', await ExiT(u, key, iv))
                        MUBARAK_music.on_kicked()
                    asyncio.create_task(leave_after_goodbye())


                # ═══════════════════════════════════════════════
                # /evos  /sevos
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/evos'):
                    parts = inPuTMsG.strip().split()
                    uids = [str(uid)]
                    for p in parts[1:]:
                        if p.isdigit() and len(p) >= 7:
                            uids.append(p)
                    if evo_cycle_task and not evo_cycle_task.done():
                        evo_cycle_running = False
                        evo_cycle_task.cancel()
                        await asyncio.sleep(0.3)
                    evo_cycle_running = True
                    evo_cycle_task = asyncio.create_task(
                        evo_gun_cycle(uids, EVO_IDS, key, iv, region)
                    )
                    await safe_send_message(
                        XX, "[B][C][FFFFFF]✅ Evo cycle started",
                        uid, chat_id, key, iv
                    )

                elif inPuTMsG.strip() == '/sevos':
                    if evo_cycle_task and not evo_cycle_task.done():
                        evo_cycle_running = False
                        evo_cycle_task.cancel()
                        await safe_send_message(
                            XX, "[B][C][FFFFFF]✅ Evo cycle stopped",
                            uid, chat_id, key, iv
                        )

                # ═══════════════════════════════════════════════
                # /e <uid> <name/emote_id> | /e <name/emote_id>
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/e '):
                    parts = inPuTMsG.strip().split()
                    try:
                        if len(parts) < 2:
                            await safe_send_message(
                                XX,
                                "[B][C][FF0000]Usage: /e <name> or /e <uid> <name/id>",
                                uid, chat_id, key, iv
                            )
                            continue

                        last = parts[-1].lower()

                        is_raw_id = last.isdigit() and 900000000 <= int(last) <= 999999999
                        is_num = last.isdigit() and last in NUMBER_EMOTES
                        is_name = last in NAME_EMOTES or last in NAME_TO_EMOTE_ID

                        if not (is_raw_id or is_num or is_name):
                            await safe_send_message(
                                XX,
                                f"[B][C][FF0000]❌ Emote '{last}' not found",
                                uid, chat_id, key, iv
                            )
                            continue

                        tgt_uids = [int(uid)] if len(parts) == 2 else [
                            int(p) for p in parts[1:-1] if p.isdigit()
                        ]

                        if is_raw_id:
                            emote_id = int(last)
                        elif is_num:
                            emote_id = NUMBER_EMOTES.get(last)
                        else:
                            emote_id = NAME_EMOTES.get(last) or NAME_TO_EMOTE_ID.get(last)

                        sc = 0
                        for t in tgt_uids:
                            try:
                                H = await Emote_k(t, int(emote_id), key, iv, region)
                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                sc += 1
                                await asyncio.sleep(0.1)
                            except Exception:
                                pass

                        if sc > 0:
                            await safe_send_message(
                                XX,
                                f"[B][C][FFFFFF]✅ {sc} Pʟᴀʏᴇʀ ᴇᴍᴏᴛᴇ Sᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ!!",
                                uid, chat_id, key, iv
                            )
                    except Exception as e:
                        print(f"E cmd error: {e}")

                # ═══════════════════════════════════════════════
                # /evo <uid> <1-21>
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/evo ') and not inPuTMsG.startswith('/evos'):
                    parts = inPuTMsG.strip().split()
                    try:
                        num = None
                        uids_l = []
                        for p in parts[1:]:
                            if p.isdigit():
                                if len(p) <= 2 and num is None:
                                    num = p
                                else:
                                    uids_l.append(p)
                        if not num or not uids_l:
                            await safe_send_message(
                                XX,
                                "[B][C][FF0000]Usage: /evo <uid> <1-21>",
                                uid, chat_id, key, iv
                            )
                            continue
                        num_i = int(num)
                        if num_i not in EMOTE_MAP:
                            await safe_send_message(
                                XX,
                                "[B][C][FF0000]❌ Number must be between 1 and 21",
                                uid, chat_id, key, iv
                            )
                            continue
                        emote_id = EMOTE_MAP[num_i]
                        for t in uids_l:
                            try:
                                H = await Emote_k(int(t), int(emote_id), key, iv, region)
                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                await asyncio.sleep(0.1)
                            except Exception:
                                pass
                        await safe_send_message(
                            XX,
                            f"[B][C][FFFFFF]✅ Evo emote {num_i} sent",
                            uid, chat_id, key, iv
                        )
                    except Exception as e:
                        print(f"Evo error: {e}")


                # ═══════════════════════════════════════════════
                # /b <1-13> (bundle)
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/b '):
                    parts = inPuTMsG.strip().split()
                    bundle_ids = {
                        "1": 914000002, "2": 914000003, "3": 914038001,
                        "4": 914039001, "5": 914042001, "6": 914044001,
                        "7": 914047001, "8": 914047002, "9": 914048001,
                        "10": 914050001, "11": 914051001, "12": 914053001,
                        "13": 914055001
                    }
                    if len(parts) < 2:
                        await safe_send_message(
                            XX, "[B][C][FFFFFF]Usage: /b <1-13>",
                            uid, chat_id, key, iv
                        )
                    elif parts[1] in bundle_ids:
                        bid = bundle_ids[parts[1]]
                        try:
                            anim_pkt = await animation_packet(bid, key, iv)
                            if anim_pkt and online_writer:
                                online_writer.write(anim_pkt)
                                await online_writer.drain()
                            await asyncio.sleep(3)
                            b_pkt = await Look_Changer(bid, key, iv, look_type=1, region=region)
                            if b_pkt and online_writer:
                                online_writer.write(b_pkt)
                                await online_writer.drain()
                            await safe_send_message(
                                XX,
                                f"[B][C][FFFFFF]✅ Bundle {parts[1]} sent!",
                                uid, chat_id, key, iv
                            )
                        except Exception as e:
                            print(f"Bundle error: {e}")
                    else:
                        await safe_send_message(
                            XX, "[B][C][FF0000]❌ Bundle not found",
                            uid, chat_id, key, iv
                        )

                # ═══════════════════════════════════════════════
                # /sticker
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/sticker'):
                    try:
                        pkt = await send_sticker_packet(uid, chat_id, key, iv)
                        if pkt and whisper_writer:
                            whisper_writer.write(pkt)
                            await whisper_writer.drain()
                    except Exception as e:
                        print(f"Sticker error: {e}")


                # ═══════════════════════════════════════════════
                # Numeric emote
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().isdigit() or (
                    inPuTMsG.strip().count('*') == 1 and
                    all(p.isdigit() for p in inPuTMsG.strip().split('*'))
                ):
                    number_part = inPuTMsG.strip()
                    emote_id = None
                    times = 1
                    if '*' in number_part:
                        parts = number_part.split('*')
                        number = parts[0]
                        times = min(int(parts[1]), 100)
                    else:
                        number = number_part
                    if number in NUMBER_EMOTES:
                        emote_id = NUMBER_EMOTES[number]
                    elif number.isdigit() and 900_000_000 <= int(number) <= 999_999_999:
                        emote_id = int(number)
                    if emote_id:
                        try:
                            if is_admin_uid(uid):
                                honorific = admin_honorific(uid)
                                numeric_reply = f"[B][C][00FF00]✅ Eᴍᴏᴛᴇ Sᴇɴᴛ Sᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ {honorific}!"
                            else:
                                NORMAL_NUMERIC_REPLIES = [
                                    "[B][C][FAFAFA]Fʜᴀᴀᴀᴀᴀᴀ!! 😎",
                                    "[B][C][00FFFF]Eᴍᴏᴛᴇ Sᴇɴᴛ! ✅",
                                    "[B][C][FFD700]Nɪᴄᴇ Oɴᴇ! Eᴍᴏᴛᴇ Rᴇᴀᴅʏ! 🔥",
                                    "[B][C][FF69B4]Hᴇʀᴇ Yᴏᴜ Gᴏ, Yᴏᴜʀ Eᴍᴏᴛᴇ Iꜱ Oɴ Iᴛꜱ Wᴀʏ! 🎭",
                                    "[B][C][ADFF2F]Dᴏɴᴇ! Eɴᴊᴏʏ Yᴏᴜʀ Eᴍᴏᴛᴇ! 😄",
                                ]
                                numeric_reply = random.choice(NORMAL_NUMERIC_REPLIES)
                            await safe_send_message(
                                XX,
                                numeric_reply,
                                uid, chat_id, key, iv
                            )
                            for _ in range(times):
                                H = await Emote_k(int(uid), int(emote_id), key, iv, region)
                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                await asyncio.sleep(0.05)
                            print(f"✅ Number emote: {number} → {emote_id} x{times}")
                        except Exception as e:
                            print(f"Number emote error: {e}")

                # ═══════════════════════════════════════════════
                # Name emote
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().lower() in NAME_TO_EMOTE_ID:
                    try:
                        emote_id = NAME_TO_EMOTE_ID[inPuTMsG.strip().lower()]
                        H = await Emote_k(int(uid), int(emote_id), key, iv, region)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                        print(f"✅ Name emote: {inPuTMsG.strip()} → {emote_id}")
                    except Exception as e:
                        print(f"Name emote error: {e}")

                else:
                    if inPuTMsG.strip().startswith('/') and len(inPuTMsG.strip()) > 2:
                        pass

            if chat_ka_task:
                chat_ka_task.cancel()
            writer.close()
            await writer.wait_closed()
            whisper_writer = None
        except Exception as e:
            print(f"Chat error: {ip}:{port} - {e}")
            if chat_ka_task:
                chat_ka_task.cancel()
            whisper_writer = None
        await asyncio.sleep(reconnect_delay)


# ═══════════════════════════════════════════════════════════════
# 9bot_core.py — Legacy Squad/Chat Packets
# ═══════════════════════════════════════════════════════════════


async def xSEndMsg(Msg, Tp, Tp2, id, K, V):
    feilds = {
        1: id, 2: Tp2, 3: Tp, 4: Msg, 5: 1735129800, 7: 2,
        9: {
            1: "[FFFFFF]MUBARAK-Tᴄᴩ", 2: int(await xBunnEr()), 3: 901048020, 4: 330,
            5: 1001000001, 8: "MUBARAK-Tᴄᴩ - C4", 10: 1, 11: 1, 13: {1: 2},
            14: {
                1: 12484827014, 2: 8,
                3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"
            },
            12: 0
        },
        10: "en", 13: {3: 1}
    }
    Pk = (await CrEaTe_ProTo(feilds)).hex()
    Pk = "080112" + await EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return await GeneRaTePk(Pk, '1201', K, V)


async def xSEndMsgsQ(Msg, id, K, V, region="BD"):
    avatar = await xBunnEr()

    fields = {
        1: id,
        2: id,
        4: Msg,
        5: 1756580149,
        8: 904990072,
        9: {
            1: "[FFFFFF]MUBARAK-Tᴄᴩ",
            2: avatar,
            3: 2,
            4: 329,
            5: 1001000001,
            6: 66,
            7: 66,
            8: "MUBARAK-Tᴄᴩ - C4",
            9: 66,
            10: 66,
            11: 66,
            12: 66,
            13: {1: 68, 2: 67},
            14: {
                1: 1158053040,
                2: 8,
                3: b"\x10\x15\x08\x0A\x0B\x15\x0C\x0F\x11\x04\x07\x02\x03\x0D\x0E\x12\x01\x05\x06"
            }
        },
        10: "en",
        13: {66: 66, 66: 66},
        14: {
            11: {
                1: 3, 2: 7, 3: 170, 4: 999, 5: 1,
                6: region, 7: 2, 8: 2, 9: 2
            }
        }
    }

    Pk = (await CrEaTe_ProTo(fields)).hex()
    Pk = "080112" + await EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return await GeneRaTePk(Pk, '1201', K, V)


# ═══════════════════════════════════════════════════════════════
# END OF bot_core.py — MUBARAK-Tᴄᴩ
# © 2025 MUBARAK-Tᴄᴩ — All rights reserved
# ═══════════════════════════════════════════════════════════════

# ═══════════════════════════════════════════════════════════════
#   ★ MAIN (login + startup) ★
# ═══════════════════════════════════════════════════════════════

# Login credentials are stored separately in YOUR_UID_AND_PASSWORD.json
CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "YOUR_UID_AND_PASSWORD.json")


def load_login_config():
    name = "YOUR_UID_AND_PASSWORD.json"
    # Railway deployments should use service Variables, not committed secrets.
    config = {}
    if not (os.environ.get("MUBARAK_BOT_UID") and os.environ.get("MUBARAK_BOT_PASSWORD")):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as config_file:
                config = json.load(config_file)
        except FileNotFoundError:
            raise RuntimeError(f"{name} file not found and Railway login variables are not configured.")
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"Invalid JSON in {name}: {exc}")

    uid = str(os.environ.get("MUBARAK_BOT_UID", config.get("uid", ""))).strip()
    password = str(os.environ.get("MUBARAK_BOT_PASSWORD", config.get("pass", ""))).strip()
    region_value = str(os.environ.get("MUBARAK_BOT_REGION", config.get("region", ""))).strip()
    login_mode = str(os.environ.get("MUBARAK_BOT_LOGIN_MODE", config.get("login_mode", "auto"))).strip().lower()
    if login_mode not in ("auto", "main", "alt"):
        login_mode = "auto"

    if not uid or not password or not region_value:
        raise RuntimeError(f"{name} must contain non-empty uid, pass and region fields.")
    if uid.upper().startswith("PASTE") or password.upper().startswith("PASTE"):
        raise RuntimeError(f"Open {name} and paste your own UID and password first.")

    return uid, password, region_value, login_mode


def log(level, message):
    icons = {
        "INFO":  ("\033[1;36m", "ℹ"),
        "OK":    ("\033[1;32m", "✔"),
        "WAIT":  ("\033[1;33m", "⏳"),
        "WARN":  ("\033[1;33m", "⚠"),
        "ERROR": ("\033[1;31m", "✘"),
        "BOT":   ("\033[1;35m", "★"),
    }
    color, icon = icons.get(level, ("\033[1;37m", "•"))
    reset = "\033[0m"
    ts = time.strftime("%H:%M:%S")
    _raw_print(f"\033[1;90m[{ts}]{reset} {color}{icon} {level:<5}{reset} │ {message}")


def print_banner():
    """Display MUBARAK TCP in large letters with brief information below."""
    os.system("clear")
    _raw_print()
    _raw_print(render("MUBARAK", colors=["red", "white"], align="center"))
    _raw_print(render("TCP", colors=["yellow", "white"], align="center"))
    _raw_print()
    _raw_print(f"\033[1;35m{'═' * 60}\033[0m")
    _raw_print(f"\033[1;33m{'TCP BOT  •  PREMIUM'.center(60)}\033[0m")
    _raw_print(f"\033[1;35m{'═' * 60}\033[0m")
    _raw_print(f"\033[1;37m{'EVO  •  TEAM  •  MATCH  •  ONLINE'.center(60)}\033[0m")
    _raw_print(f"\033[1;35m{'═' * 60}\033[0m")
    _raw_print(f"\033[1;36m{'© MUBARAK PREMIUM'.center(60)}\033[0m")
    _raw_print(f"\033[1;35m{'═' * 60}\033[0m")
    _raw_print()


def print_box(title, lines, color="\033[1;35m"):
    width = 58
    reset = "\033[0m"
    _raw_print(f"\n{color}┌{'─' * width}┐{reset}")
    _raw_print(f"{color}│{reset} {title.center(width - 1)}{color}│{reset}")
    _raw_print(f"{color}├{'─' * width}┤{reset}")
    for line in lines:
        _raw_print(f"{color}│{reset} {line:<{width - 1}}{color}│{reset}")
    _raw_print(f"{color}└{'─' * width}┘{reset}")


def print_line(title, value, icon="➤"):
    _raw_print(f"  {icon} \033[1;36m{title:<14}\033[0m : \033[1;33m{value}\033[0m")


# ═══════════════════════════════════════════════════════════════
#   ★ ACTIVE / OFFLINE STATUS NOTICE (friends + clan chat) ★
# ═══════════════════════════════════════════════════════════════

SERVER_URL = None
_bc_key = None
_bc_iv = None
_bc_clan_id = None
_bc_ready = False
_friend_cache = []

STATUS_ACTIVE_MSG = (
    "[B][C][00FFFF]━━━━━━━━━━━━━━━\n"
    "[B][C][FFFFFF]Welcome to [FFD700]MUBARAK TCP BOT\n"
    "[B][C][00FF00]● [FFFFFF]Status : [00FF00]ACTIVE\n"
    "[B][C][00FFFF]━━━━━━━━━━━━━━━"
)
STATUS_OFFLINE_MSG = (
    "[B][C][00FFFF]━━━━━━━━━━━━━━━\n"
    "[B][C][FFFFFF]Bye from [FFD700]MUBARAK TCP BOT\n"
    "[B][C][FF0000]● [FFFFFF]Status : [FF0000]OFFLINE\n"
    "[B][C][00FFFF]━━━━━━━━━━━━━━━"
)


async def fetch_friend_uids():
    """Best-effort download of the bot's friend list (GetFriend). Returns a list of UIDs."""
    if not ToKen or not bot_uid:
        return []
    try:
        from Pb2 import GetFriend_Res_pb2 as _gfr
    except Exception:
        return []
    kb = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
    ib = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
    enc_uid = Encrypt_ID(bot_uid)
    bodies = [f"08{enc_uid}1001", f"08{enc_uid}", "0801"]
    bases = [b for b in (SERVER_URL, "https://clientbp.ggpolarbear.com") if b]
    headers = {
        "Authorization": f"Bearer {ToKen}", "X-Unity-Version": "2018.4.11f1",
        "X-GA": "v1 1", "ReleaseVersion": "OB56",
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Dalvik/2.1.0 (Linux; Android 9)",
    }
    for base in bases:
        url = base.rstrip("/") + "/GetFriend"
        if not url.startswith("http"):
            url = "https://" + url
        for body in bodies:
            try:
                cipher = AES.new(kb, AES.MODE_CBC, ib)
                data = cipher.encrypt(pad(bytes.fromhex(body), AES.block_size))
                timeout = aiohttp.ClientTimeout(total=10)
                async with aiohttp.ClientSession(timeout=timeout) as session:
                    async with session.post(url, headers=headers, data=data, ssl=False) as r:
                        if r.status != 200:
                            continue
                        raw = await r.read()
                msg = _gfr.GetFriend()
                msg.ParseFromString(raw)
                uids = [str(p.PlayerUid) for p in msg.PlayerList if p.PlayerUid]
                if uids:
                    return uids
            except Exception:
                continue
    return []


async def _send_status_notice(active):
    msg = STATUS_ACTIVE_MSG if active else STATUS_OFFLINE_MSG
    if not (whisper_writer and _bc_key and bot_uid):
        return
    delay = 0.5 if active else 0.12
    if _bc_clan_id:
        await safe_send_message(1, msg, bot_uid, _bc_clan_id, _bc_key, _bc_iv, max_retries=1)
        await asyncio.sleep(delay)
    for fid in list(_friend_cache):
        await safe_send_message(2, msg, fid, fid, _bc_key, _bc_iv, max_retries=1)
        await asyncio.sleep(delay)


async def startup_status_notice():
    global _bc_ready, _friend_cache
    await asyncio.sleep(6)
    try:
        _friend_cache = await fetch_friend_uids()
        if not _friend_cache:
            print("⚠ Friend list not available - active notice goes to the clan chat only")
        await _send_status_notice(True)
        _bc_ready = True
    except Exception as e:
        print(f"❌ Active notice error: {e}")


async def offline_status_notice():
    global _bc_ready
    if not _bc_ready:
        return
    _bc_ready = False
    try:
        await asyncio.wait_for(_send_status_notice(False), timeout=10)
    except Exception:
        pass


async def MaiiiinE():
    global bot_uid, ToKen, region, _QUIET, SERVER_URL, _bc_key, _bc_iv, _bc_clan_id
    _QUIET = False

    print_banner()
    try:
        Uid, Pw, REGION_PREF, LOGIN_MODE = load_login_config()
        set_bot_lang(REGION_PREF)
    except RuntimeError as e:
        log("ERROR", str(e))
        return

    log("INFO", "Login process is starting...")
    log("INFO", f"Target region: {REGION_PREF}")

    result = None
    login_started = time.monotonic()
    method_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MUBARAK_login_method.txt")
    methods = ["main", "alt"] if LOGIN_MODE == "auto" else [LOGIN_MODE]
    try:
        with open(method_file) as f:
            if LOGIN_MODE == "auto" and f.read().strip() == "alt":
                methods = ["alt", "main"]
    except OSError:
        pass
    for method in methods:
        try:
            if method == "main":
                engine = login_engine
            else:
                import MUBARAK_login_alt as engine
            result = await asyncio.wait_for(engine.do_login(Uid, Pw, REGION_PREF), 35)
        except Exception as e:
            log("ERROR", f"{method} login error: {e!r}")
        if result:
            try:
                with open(method_file, "w") as f:
                    f.write(method)
            except OSError:
                pass
            break
        if method == "main":
            login_engine.vc_clear()
        log("WARN", f"{method} login failed")

    if not result:
        log("ERROR", "Login failed.")
        await asyncio.sleep(10)
        return

    bot_uid = result["bot_uid"]
    ToKen = result["token"]
    region = result["region"]

    key         = result["key"]
    iv          = result["iv"]
    timestamp   = result["timestamp"]
    online_ip   = result["online_ip"]
    online_port = result["online_port"]
    chat_ip     = result["chat_ip"]
    chat_port   = result["chat_port"]
    acc_name    = result["account_name"]
    clan_id     = result.get("clan_id")
    clan_data   = result.get("clan_data")

    os.system("clear")

    RESET  = "\033[0m"
    GREEN  = "\033[1;32m"
    PURPLE = "\033[1;35m"

    # ── Big MUBARAK banner + account info (the only things shown) ──
    _raw_print()
    _raw_print(render("MUBARAK", colors=["red", "white"], align="center"))
    _raw_print(render("TCP", colors=["yellow", "white"], align="center"))
    _raw_print()
    _raw_print(f"{PURPLE}{'═' * 60}{RESET}")
    _raw_print(f"\033[1;33m{'BOT ONLINE'.center(60)}\033[0m")
    _raw_print(f"{PURPLE}{'═' * 60}{RESET}")

    print_box("ACCOUNT INFORMATION", [
        f"UID          : {result['bot_uid']}",
        f"NAME         : {acc_name}",
        f"REGION       : {result['region']}",
        f"CLAN ID      : {clan_id or 'None'}",
        f"OWNER        : MUBARAK",
        f"LOGIN TIME   : {time.monotonic() - login_started:.1f}s",
    ], GREEN)
    _raw_print()
    print_line("Status", "\033[1;32m● RUNNING\033[0m")
    _raw_print()

    _QUIET = True
    MUBARAK_music.on_bot_online(bot_uid, region)

    SERVER_URL = result.get("server_url")
    _bc_key, _bc_iv = key, iv
    try:
        _bc_clan_id = int(clan_id) if clan_id else None
    except Exception:
        _bc_clan_id = None

    ChatAutH = create_auth_token_chat(
        int(result["bot_uid"]), result["token"],
        int(timestamp), key, iv, region=result["region"]
    )
    OnlineAutH, _ = build_ob55_online_auth(
        int(result["bot_uid"]), result["token"],
        int(timestamp), key, iv, region=result["region"]
    )

    ready_event = asyncio.Event()
    t1 = asyncio.create_task(
        TcPChaT(
            chat_ip, chat_port, ChatAutH, key, iv,
            ready_event, result["region"],
            clan_id=clan_id,
            clan_data=clan_data,
        )
    )

    await ready_event.wait()
    await asyncio.sleep(1)

    t2 = asyncio.create_task(
        TcPOnLine(online_ip, online_port, key, iv, OnlineAutH)
    )
    t3 = asyncio.create_task(startup_status_notice())

    await asyncio.gather(t1, t2)


async def StarTinG():
    attempt = 0
    loop = asyncio.get_running_loop()
    main_task = asyncio.current_task()

    async def _graceful_exit():
        await offline_status_notice()
        main_task.cancel()

    def _on_signal():
        asyncio.ensure_future(_graceful_exit())

    for _sig in (signal.SIGTERM, signal.SIGINT):
        try:
            loop.add_signal_handler(_sig, _on_signal)
        except (NotImplementedError, RuntimeError, ValueError):
            pass

    while True:
        attempt += 1
        try:
            log("BOT", f"Starting session #{attempt}")
            await asyncio.wait_for(MaiiiinE(), timeout=7 * 60 * 60)
        except asyncio.TimeoutError:
            await offline_status_notice()
            log("WARN", "Session ended. Restarting...")
            await asyncio.sleep(3)
        except asyncio.CancelledError:
            log("WARN", "Bot has been stopped.")
            return
        except KeyboardInterrupt:
            log("WARN", "Bot has been stopped.")
            sys.exit(0)
        except Exception as e:
            log("ERROR", f"Error: {e}")
            await asyncio.sleep(5)


if __name__ == '__main__':
    try:
        asyncio.run(StarTinG())
    except KeyboardInterrupt:
        print("\nBot has been stopped.")