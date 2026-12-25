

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
import sys
import psutil

from protobuf_decoder.protobuf_decoder import Parser
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from datetime import datetime
from google.protobuf.timestamp_pb2 import Timestamp

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# ═══════════════════════════════════════════════════════════════
#              ★ AES key and IV (API encryption) ★
# ═══════════════════════════════════════════════════════════════

Key = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
Iv  = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])


# ═══════════════════════════════════════════════════════════════
#              ★ Color & device generator (MUBARAK) ★
# ═══════════════════════════════════════════════════════════════


# ═══════════════════════════════════════════════════════════════
#              ★ AES encryption / decryption ★
# ═══════════════════════════════════════════════════════════════


def EnC_PacKeT(HeX, K, V):
    """Encrypts a TCP packet"""
    return AES.new(K, AES.MODE_CBC, V).encrypt(pad(bytes.fromhex(HeX), 16)).hex()


# ═══════════════════════════════════════════════════════════════
#              ★ UID / Varint encode-decode ★
# ═══════════════════════════════════════════════════════════════

def EnC_Uid(H, Tp):
    """Converts a UID to varint hex"""
    e, H = [], int(H)
    while H:
        e.append((H & 0x7F) | (0x80 if H > 0x7F else 0))
        H >>= 7
    return bytes(e).hex() if Tp == 'Uid' else None


def EnC_Vr(N):
    """Converts a number to varint bytes"""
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
#              ★ Protobuf field builder (MUBARAK) ★
# ═══════════════════════════════════════════════════════════════

def CrEaTe_VarianT(field_number, value):
    """Build a varint field"""
    field_header = (field_number << 3) | 0
    return EnC_Vr(field_header) + EnC_Vr(value)


def CrEaTe_LenGTh(field_number, value):
    """Build a length-delimited field"""
    field_header = (field_number << 3) | 2
    encoded_value = value.encode() if isinstance(value, str) else value
    return EnC_Vr(field_header) + EnC_Vr(len(encoded_value)) + encoded_value


def CrEaTe_ProTo(fields):
    """Dictionary → protobuf body"""
    packet = bytearray()
    for field, value in fields.items():
        if isinstance(value, dict):
            nested_packet = CrEaTe_ProTo(value)
            packet.extend(CrEaTe_LenGTh(field, nested_packet))
        elif isinstance(value, int):
            packet.extend(CrEaTe_VarianT(field, value))
        elif isinstance(value, str) or isinstance(value, bytes):
            packet.extend(CrEaTe_LenGTh(field, value))
    return packet


# ═══════════════════════════════════════════════════════════════
#              ★ Hex & packet decoder ★
# ═══════════════════════════════════════════════════════════════

def DecodE_HeX(H):
    """Number → 2-digit hex string"""
    R = hex(H)
    F = str(R)[2:]
    if len(F) == 1:
        F = "0" + F
        return F
    else:
        return F


def Fix_PackEt(parsed_results):
    """protobuf parse result fix"""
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
            field_data["data"] = Fix_PackEt(result.data.results)
        result_dict[result.field] = field_data
    return result_dict


def DeCode_PackEt(input_text):
    """Parses a hex packet and returns JSON"""
    try:
        parsed_results = Parser().parse(input_text)
        parsed_results_dict = Fix_PackEt(parsed_results)
        return json.dumps(parsed_results_dict)
    except Exception as e:
        print(f"error {e}")
        return None


# ═══════════════════════════════════════════════════════════════
#              ★ Helpers — banner, color, message ★
# ═══════════════════════════════════════════════════════════════

def xBunnEr():
    """Returns a banner ID"""
    bN = [902000306]
    return random.choice(bN)


# ═══════════════════════════════════════════════════════════════
#              ★ Chat / squad packets ★
# ═══════════════════════════════════════════════════════════════

def OpenCh(idT, sq, K, V):
    """Open chat"""
    fields = {1: 3, 2: {1: idT, 3: "fr", 4: sq}}
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()), '1215', K, V)


def ExitSq(id, K, V):
    """Leave the squad"""
    fields = {1: 7, 2: {1: int(11037044965)}}
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()), '0515', K, V)


def MsqSq(msg, idT, K, V):
    """Squad message"""
    fields = {
        1: 1,
        2: {
            1: 12404281032,
            2: idT,
            4: msg,
            7: 2,
            10: "fr",
            9: {
                1: "C4 TEAM",
                2: xBunnEr(),
                4: 330,
                5: 909000014,
                8: "C4 TEAM",
                10: 1,
                11: 1,
                12: {1: 2},
                14: {
                    1: 1158053040,
                    2: 8,
                    3: "\u0010\u0015\b\n\u000b\u0015\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"
                }
            },
            13: {1: 2, 2: 1},
            14: {}
        }
    }
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()), '1215', K, V)


def JoinSq(code, key, iv):
    """Join a squad with a team code"""
    fields = {}
    fields[1] = 4
    fields[2] = {}
    fields[2][4] = bytes.fromhex("01090a0b121920")
    fields[2][5] = str(code)
    fields[2][6] = 6
    fields[2][8] = 1
    fields[2][9] = {}
    fields[2][9][2] = 800
    fields[2][9][6] = 11
    fields[2][9][8] = "1.111.1"
    fields[2][9][9] = 5
    fields[2][9][10] = 1
    return GeneRaTePk(str(CrEaTe_ProTo(fields).hex()), '0515', key, iv)


# ═══════════════════════════════════════════════════════════════
#              ★ UID formatter & proto parser ★
# ═══════════════════════════════════════════════════════════════


def _V(b, i):
    """varint reader (internal)"""
    r = s = 0
    while True:
        c = b[i]
        i += 1
        r |= (c & 0x7F) << s
        if c < 0x80:
            break
        s += 7
    return r, i


def PrOtO(hx):
    """Low-level protobuf parser"""
    b, i, R = bytes.fromhex(hx), 0, {}
    while i < len(b):
        H, i = _V(b, i)
        F, T = H >> 3, H & 7
        if T == 0:
            R[F], i = _V(b, i)
        elif T == 2:
            L, i = _V(b, i)
            S = b[i:i + L]
            i += L
            try:
                R[F] = S.decode()
            except Exception:
                try:
                    R[F] = PrOtO(S.hex())
                except Exception:
                    R[F] = S
        elif T == 5:
            R[F] = int.from_bytes(b[i:i + 4], 'little')
            i += 4
        else:
            raise ValueError(f'Unknown wire type: {T}')
    return R


# ═══════════════════════════════════════════════════════════════
#              ★ Main packet generator (MUBARAK) ★
# ═══════════════════════════════════════════════════════════════

def GeneRaTePk(Pk, N, K, V):
    """Encrypts the packet + adds the header, returns final bytes"""
    PkEnc = EnC_PacKeT(Pk, K, V)
    _ = DecodE_HeX(int(len(PkEnc) // 2))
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
#              ★ Guild access check ★
# ═══════════════════════════════════════════════════════════════


# ═══════════════════════════════════════════════════════════════
#              ★ Bot restart & time helpers ★
# ═══════════════════════════════════════════════════════════════


# ═══════════════════════════════════════════════════════════════
#                    ★ MUBARAK — END OF FILE ★
# ═══════════════════════════════════════════════════════════════