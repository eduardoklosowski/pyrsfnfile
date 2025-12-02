from enum import Enum, auto

class SpecialTreatment(Enum):
    DEFAULT = auto()
    NORMAL = auto()
    USING_NOT_ENABLED_CERT = auto()
    NOT_CRYPT_BROADCAST = auto()
    NOT_CRYPT = auto()
    NOT_COMPRESS = auto()
    NOT_COMPRESS_AND_NOT_CRYPT = auto()
    COMPRESS = auto()
    COMPRESS_WITHOUT_CRYPT = auto()

class Compressors(Enum):
    PLAIN = auto()
    GZIP = auto()

class Encoders(Enum):
    PLAIN = auto()
    UTF16BE = auto()

class EncryptParams:
    special_treatment: SpecialTreatment
    crypt: bool
    compressor: Compressors
    encoder: Encoders
    verify_certs: bool

class DecryptParams:
    decompress: bool
    decode: bool
    verify_header: bool
    verify_certs: bool
    verify_sign: bool

def encrypt(src_cert: bytes, src_key: bytes, dst_cert: bytes, params: EncryptParams, file: bytes, /) -> bytes: ...
def decrypt(src_cert: bytes, dst_cert: bytes, dst_key: bytes, params: DecryptParams, file: bytes, /) -> bytes: ...
