#═══════════════════════════════════════════════════════════════

"""Generated protocol buffer code — MUBARAK Edition."""

# ─── Protobuf core imports ───
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder

# @@protoc_insertion_point(imports)


# ═══════════════════════════════════════════════════════════════
#              ★ Initialize symbol database ★
# ═══════════════════════════════════════════════════════════════

_sym_db = _symbol_database.Default()


# ═══════════════════════════════════════════════════════════════
#        ★ Descriptor definition (RemoveFriend message) ★
# ═══════════════════════════════════════════════════════════════
#
#  Message structure :
#  ┌─────────────────────────────────────────┐
#  │  RemoveFriend                           │
#  ├─────────────────────────────────────────┤
#  │  AuthorUid  : int64  (field 1)          │
#  │  TargetUid  : int64  (field 2)          │
#  └─────────────────────────────────────────┘
#
#  AuthorUid → UID of the one who removes the friend
#  TargetUid → UID of the friend to be removed
# ═══════════════════════════════════════════════════════════════

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(
    b'\n\x16RemoveFriend_Req.proto'
    b'\"4\n\x0cRemoveFriend'
    b'\x12\x11\n\tAuthorUid\x18\x01 \x01(\x03'
    b'\x12\x11\n\tTargetUid\x18\x02 \x01(\x03'
    b'b\x06proto3'
)


# ═══════════════════════════════════════════════════════════════
#              ★ Message & enum builder (MUBARAK) ★
# ═══════════════════════════════════════════════════════════════

_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'RemoveFriend_Req_pb2', _globals)


# ═══════════════════════════════════════════════════════════════
#              ★ C-Descriptor support check ★
# ═══════════════════════════════════════════════════════════════

if _descriptor._USE_C_DESCRIPTORS == False:
    DESCRIPTOR._options = None

    # Set the serialized range of the RemoveFriend message
    _globals['_REMOVEFRIEND']._serialized_start = 26
    _globals['_REMOVEFRIEND']._serialized_end   = 78


# @@protoc_insertion_point(module_scope)


# ═══════════════════════════════════════════════════════════════
#                    ★ MUBARAK — END OF FILE ★
# ═══════════════════════════════════════════════════════════════