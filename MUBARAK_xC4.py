import requests
import json
import binascii
import time
import urllib3
import base64
import datetime
import re
import socket
import threading
import random
import os
import asyncio

from protobuf_decoder.protobuf_decoder import Parser
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from datetime import datetime
from google.protobuf.timestamp_pb2 import Timestamp

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# ═══════════════════════════════════════════════════════════════
#              ★ Global variables (shared bot_core ↔ main) ★
# ═══════════════════════════════════════════════════════════════

bot_uid = None
ToKen   = None
region  = None


# ═══════════════════════════════════════════════════════════════
#              ★ AES key and IV (API encryption) ★
# ═══════════════════════════════════════════════════════════════

Key = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
Iv  = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])


# ═══════════════════════════════════════════════════════════════
#                    ★ AES encryption utils ★
# ═══════════════════════════════════════════════════════════════


async def EnC_PacKeT(HeX, K, V):
    return AES.new(K, AES.MODE_CBC, V).encrypt(pad(bytes.fromhex(HeX), 16)).hex()


# ═══════════════════════════════════════════════════════════════
#              ★ UID / Varint encode-decode ★
# ═══════════════════════════════════════════════════════════════

async def EnC_Uid(H, Tp):
    e, H = [], int(H)
    while H:
        e.append((H & 0x7F) | (0x80 if H > 0x7F else 0))
        H >>= 7
    return bytes(e).hex() if Tp == 'Uid' else None


async def EnC_Vr(N):
    if N < 0:
        return b''
    H = []
    while True:
        BesTo = N & 0x7F
        N >>= 7
        if N:
            BesTo |= 0x80
        H.append(BesTo)
        if not N:
            break
    return bytes(H)


# ═══════════════════════════════════════════════════════════════
#              ★ Protobuf field builder ★
# ═══════════════════════════════════════════════════════════════

async def CrEaTe_VarianT(field_number, value):
    field_header = (field_number << 3) | 0
    return await EnC_Vr(field_header) + await EnC_Vr(value)


async def CrEaTe_LenGTh(field_number, value):
    field_header = (field_number << 3) | 2
    encoded_value = value.encode() if isinstance(value, str) else value
    return await EnC_Vr(field_header) + await EnC_Vr(len(encoded_value)) + encoded_value


async def CrEaTe_ProTo(fields):
    packet = bytearray()
    for field, value in fields.items():
        if isinstance(value, dict):
            nested_packet = await CrEaTe_ProTo(value)
            packet.extend(await CrEaTe_LenGTh(field, nested_packet))
        elif isinstance(value, int):
            packet.extend(await CrEaTe_VarianT(field, value))
        elif isinstance(value, str) or isinstance(value, bytes):
            packet.extend(await CrEaTe_LenGTh(field, value))
    return packet


# ═══════════════════════════════════════════════════════════════
#              ★ Hex & packet decoder ★
# ═══════════════════════════════════════════════════════════════

async def DecodE_HeX(H):
    R = hex(H)
    F = str(R)[2:]
    if len(F) == 1:
        F = "0" + F
        return F
    else:
        return F


async def Fix_PackEt(parsed_results):
    result_dict = {}
    for result in parsed_results:
        field_data = {}
        field_data['wire_type'] = result.wire_type
        if result.wire_type == "varint":
            field_data['data'] = result.data
        if result.wire_type == "string":
            field_data['data'] = result.data
        if result.wire_type == "bytes":
            field_data['data'] = result.data
        elif result.wire_type == 'length_delimited':
            field_data["data"] = await Fix_PackEt(result.data.results)
        result_dict[result.field] = field_data
    return result_dict


async def DeCode_PackEt(input_text):
    try:
        parsed_results = Parser().parse(input_text)
        parsed_results_dict = await Fix_PackEt(parsed_results)
        json_data = json.dumps(parsed_results_dict)
        return json_data
    except Exception as e:
        print(f"error {e}")
        return None


# ═══════════════════════════════════════════════════════════════
#              ★ Random helpers ★
# ═══════════════════════════════════════════════════════════════


async def xBunnEr():
    bN = [
        902000126, 902000154, 902000003, 902027018, 902027027, 902039014,
        902040027, 902042011, 902048021, 902048018, 902000027, 902000078,
        902000013, 902000093, 902000100, 902000117, 902000111, 902000151,
        902000207, 902000203, 902027016, 902027018, 902033016, 902027018,
        902027018, 902027018, 902027018, 902027018, 902027018, 902055006, 
        902055003
    ]
    return random.choice(bN)


# ═══════════════════════════════════════════════════════════════
#                    ★ Chat packets ★
# ═══════════════════════════════════════════════════════════════


# ═══════════════════════════════════════════════════════════════
#                    ★ Auth packets ★
# ═══════════════════════════════════════════════════════════════

async def AuthClan(CLan_Uid, AuTh, K, V):
    fields = {1: 3, 2: {1: int(CLan_Uid), 2: 1, 4: str(AuTh)}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '1201', K, V)


async def AutH_Chat(T, uid, code, K, V):
    fields = {1: T, 2: {1: uid, 3: "en", 4: str(code)}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '1215', K, V)


# ═══════════════════════════════════════════════════════════════
#                    ★ Squad packets ★
# ═══════════════════════════════════════════════════════════════


async def Emote_k(TarGeT, idT, K, V, region):
    fields = {1: 21, 2: {1: 804266360, 2: 909000001, 5: {1: TarGeT, 3: idT}}}
    body = (await CrEaTe_ProTo(fields)).hex()
    suffix = region_suffix(region)
    packet = await GeneRaTePk(body, "05" + suffix, K, V)
    if EMOTE_DUAL_HEADER and suffix != "15":
        legacy = await GeneRaTePk(body, "0515", K, V)
        if packet and legacy:
            return packet + legacy
    return packet


async def GeTSQDaTa(D):
    uid = D['5']['data']['1']['data']
    chat_code = D["5"]["data"]["17"]["data"]
    squad_code = D["5"]["data"]["31"]["data"]
    return uid, chat_code, squad_code


# ═══════════════════════════════════════════════════════════════
#              ★ Main packet generator ★
# ═══════════════════════════════════════════════════════════════


# ═══════════════════════════════════════════════════════════════
#   REGION → PACKET HEADER (same rule as the login packets)
#   BD / ID -> 0519 | IND -> 0514 | everything else -> 0515
# ═══════════════════════════════════════════════════════════════
def region_suffix(region):
    reg = str(region or 'BD').strip().upper()
    return '19' if reg in ('ID', 'BD') else '14' if reg == 'IND' else '15'


# Emotes are sent as ONE packet with the region header (same as the working
# newer TCP). Set this to True only if you want to also send the generic 0515
# copy of every emote as a second packet.
EMOTE_DUAL_HEADER = False


async def GeneRaTePk(Pk, N, K, V):
    PkEnc = await EnC_PacKeT(Pk, K, V)
    _ = await DecodE_HeX(int(len(PkEnc) // 2))
    if len(_) == 2:
        HeadEr = N + "000000"
    elif len(_) == 3:
        HeadEr = N + "00000"
    elif len(_) == 4:
        HeadEr = N + "0000"
    elif len(_) == 5:
        HeadEr = N + "000"
    else:
        print('ErroR => GeneRatinG ThE PacKeT !!')
        return None
    return bytes.fromhex(HeadEr + _ + PkEnc)


# ═══════════════════════════════════════════════════════════════
#                    ★ Squad operations ★
# ═══════════════════════════════════════════════════════════════

async def CreateNewSquad(K, V, region):
    fields = {
        1: 1,
        2: {
            2: '011d', 3: 1, 4: 3, 5: 'ar',
            8: {1: 'IDC4', 2: 145, 3: 'ME'},
            9: 1,
            10: '01030407090a0b12191a201d2729',
            11: 1, 13: 1,
            14: {
                1: {6: 56},
                2: 731,
                3: '745d59541601024c01015f02020d0905030304570608570d57060d53540402025f5707545301060613050645775945454c18021c051e1a0306491a4760785c53477d735a53486073421b5d5841075642426f5c63610914084e1f005e721f6001467e0c51634263771f5f554642434556660104040f13050445636e74634379505365047256665e405459657766510f615a5250420d11084858416a0d7a470c720065655c5f5a0370584559584a457f43675f460c16024e477a4258430c6050417a45545c47786456597a7a7163545907714109160849667377607d0b4a07657c5c45045f5d784f5b5665096464065875620411050d4d7f7444766661406a6205545d5b5f74507e0b0b535c67580877607d0a1a0148761e795678487f7871465874697177534971666d5a7574677075550d17034503781a675e60787f4d406d7a625d57797d441b47057b026d1a685a0d1102044b0d60040d706067756547767d66777b7f46007346667e43065e5c780813074c5606764057727546596364037054674d590161467f73416209077108',
                4: 'w]ZP', 6: 11, 7: '140b7d71715b751011',
                8: '1.126.8', 9: 3, 10: 2,
                11: '0362625351363559382b505637416456324b796f566c6364724541566d46795954394b384445494d7a4b646d4b4231562f2b5a727577754a307847426c36712b38683863796b56447967524f4e3676493259347a646974684371364b73464d33724e534a4c4274594f3256565a5465786235484c324c39544a7652514c55374a525663696154544d46776e594e4b4c35353150336c5831475150635668615a77396251674b4d30395a4b6a2f4d675a38656d66757a6e4b356f5a6734367841626a7761363273366235636469637867386a6d4e4944594c383638686e756c3044316a4e445636444a4a69614758456154782b5450696c6f69476f58333638497234563266697a63783934436f5562735039765855683438356a626233356a717a5577504365554c55776374534574456d68426c3957453943524873422b76504a39704863323479517a70446c74644779536f6a6a4f573166433343413733374e617255546d734a70355431686b35635853307134557a6f7a6b75684b6d42423067354f4563634b627a68506c585943712f666a59767531624174504d766437486f4e6e39696e53767679796c6156386e315837636b7978384575626b5868414734565069425961556a75667a2b75675a474164356872324c3156615434613143485745702f6b446142364849434b756f705770706c703151373265463252744f62544957487775305a6753474659514266396f6e48744e7a5035336e72457072366f6c5349455354393839414f494858313471384d4a5763546d514267486d6c3456454c617354426d6f2b36764149525752783664617256692f345147566f4c785944593359477a366e513d3d'
            },
            19: 329, 21: '374f5219', 24: {1: 21}
        }
    }
    packet = "05" + region_suffix(region)
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), packet, K, V)


# ═══════════════════════════════════════════════════════════════
# ⭐ FIXED: ChangeSquadTo5 — 8:5 (5 slots) + 13:329 restored
# ═══════════════════════════════════════════════════════════════
async def ChangeSquadTo5(uid, K, V, region):
    """Change squad size to 5 (FIXED)"""
    fields = {
        1: 17,
        2: {
            1: int(uid),
            2: 1,
            3: 4,           # Nu - 1 = 4 → total 5 slots
            4: 62,
            5: "\u001a",
            8: 5,           # ✅ max squad size = 5
            13: 329
        }
    }
    packet = "05" + region_suffix(region)
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), packet, K, V)


# ═══════════════════════════════════════════════════════════════
# ⭐ FIXED: SendInvite — dynamic region + max_size (5)
# ═══════════════════════════════════════════════════════════════
async def SendInvite(target_uid, K, V, region, max_size=5):
    """Invite a player to the squad (FIXED: region + 5 slots)"""
    fields = {
        1: 2,
        2: {
            1: int(target_uid),
            2: (region.upper() if region else "BD"),   # ✅ dynamic region
            4: int(max_size)                           # ✅ 5 (was wrongly 1 before)
        }
    }
    packet = "05" + region_suffix(region)
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), packet, K, V)


# ─── Short aliases ───
async def OpEnSq_new(K, V, region):
    return await CreateNewSquad(K, V, region)


async def cHSq_new(Nu, Uid, K, V, region):
    return await ChangeSquadTo5(Uid, K, V, region)


# ⭐ FIXED: Nu is now passed to SendInvite
async def SEnd_InV_new(Nu, Uid, K, V, region):
    return await SendInvite(Uid, K, V, region, max_size=Nu)


async def ExiT(idT, K, V):
    fields = {1: 7, 2: {1: idT}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0515', K, V)


# ═══════════════════════════════════════════════════════════════
#              ★ Join squad with team code ★
# ═══════════════════════════════════════════════════════════════


# ═══════════════════════════════════════════════════════════════
#         ★ OLD LEGACY: OpEnSq / cHSq / SEnd_InV ★
# ═══════════════════════════════════════════════════════════════


# ═══════════════════════════════════════════════════════════════
#         ★ OLD LEGACY: xSEndMsg / xSEndMsgsQ ★
# ═══════════════════════════════════════════════════════════════

async def xSEndMsg(Msg, Tp, Tp2, id, K, V):
    feilds = {1: id, 2: Tp2, 3: Tp, 4: Msg, 5: 1735129800, 7: 2, 9: {1: "[FFFFFF]MUBARAK", 2: int(await xBunnEr()), 3: 901048020, 4: 330, 5: 1001000001, 8: "xBesTo - C4", 10: 1, 11: 1, 13: {1: 2}, 14: {1: 12484827014, 2: 8, 3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"}, 12: 0}, 10: "en", 13: {3: 1}}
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
            1: "[FFFFFF]MUBARAK",
            2: avatar,
            3: 2,
            4: 329,
            5: 1001000001,
            6: 66,
            7: 66,
            8: "xBe4!sTo - C4",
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
                1: 3,
                2: 7,
                3: 170,
                4: 999,
                5: 1,
                6: region,
                7: 2,
                8: 2,
                9: 2
            }
        }
    }
    Pk = (await CrEaTe_ProTo(fields)).hex()
    Pk = "080112" + await EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return await GeneRaTePk(Pk, '1201', K, V)