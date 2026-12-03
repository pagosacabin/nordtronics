"""LoRa packet codec: framing, CRC-16/CCITT-FALSE, sequence counter, stream decoder.

Wire format (all multi-byte fields little endian):

    SYNC    2 bytes   0xCA 0xFE
    SEQ     2 bytes   unsigned
    LEN     1 byte    0..64
    PAYLOAD LEN bytes
    CRC16   2 bytes   over SYNC + SEQ + LEN + PAYLOAD
"""

from __future__ import annotations

from typing import List, Tuple

__all__ = [
    "MAX_PAYLOAD",
    "CodecError",
    "crc16",
    "encode",
    "decode",
    "SeqCounter",
    "StreamDecoder",
]

MAX_PAYLOAD = 64
SYNC = b"\xCA\xFE"
_HEADER_LEN = 5          # SYNC + SEQ + LEN
_CRC_LEN = 2
_MIN_FRAME = _HEADER_LEN + _CRC_LEN  # 7


class CodecError(Exception):
    """Raised when a frame cannot be decoded."""


def _build_crc_table() -> Tuple[int, ...]:
    table = []
    for byte in range(256):
        crc = byte << 8
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
        table.append(crc)
    return tuple(table)


_CRC_TABLE = _build_crc_table()


def crc16(data: bytes) -> int:
    """CRC-16/CCITT-FALSE: poly 0x1021, init 0xFFFF, no reflection, no final xor."""
    try:
        view = memoryview(data)
    except TypeError:
        raise CodecError("crc16 expects a bytes-like object") from None
    if view.ndim != 1 or view.format not in ("B", "b", "c"):
        try:
            view = memoryview(view.tobytes())
        except (TypeError, ValueError):
            raise CodecError("crc16 expects a bytes-like object") from None
    crc = 0xFFFF
    table = _CRC_TABLE
    for byte in view.tobytes():
        crc = ((crc << 8) & 0xFFFF) ^ table[((crc >> 8) ^ byte) & 0xFF]
    return crc


def _as_bytes(value, what: str) -> bytes:
    """Coerce a bytes-like value to bytes, raising ValueError otherwise."""
    if isinstance(value, bytes):
        return value
    if isinstance(value, (bytearray, memoryview)):
        return bytes(value)
    raise ValueError(f"{what} must be bytes-like, got {type(value).__name__}")


def encode(seq: int, payload: bytes) -> bytes:
    """Return one framed packet for *seq* and *payload*."""
    if isinstance(seq, bool) or not isinstance(seq, int):
        raise ValueError(f"seq must be an int, got {type(seq).__name__}")
    if not 0 <= seq <= 0xFFFF:
        raise ValueError(f"seq {seq} outside 0..65535")
    body_payload = _as_bytes(payload, "payload")
    if len(body_payload) > MAX_PAYLOAD:
        raise ValueError(
            f"payload of {len(body_payload)} bytes exceeds MAX_PAYLOAD ({MAX_PAYLOAD})"
        )

    body = SYNC + seq.to_bytes(2, "little") + bytes([len(body_payload)]) + body_payload
    return body + crc16(body).to_bytes(2, "little")


def decode(data: bytes) -> Tuple[int, bytes]:
    """Decode exactly one frame; trailing bytes are ignored."""
    try:
        view = memoryview(data)
    except TypeError:
        raise CodecError(
            f"decode expects a bytes-like object, got {type(data).__name__}"
        ) from None
    if view.ndim != 1 or view.format not in ("B", "b", "c"):
        try:
            view = memoryview(view.tobytes())
        except (TypeError, ValueError):
            raise CodecError("decode expects a bytes-like object") from None
    buf = view.tobytes()

    if len(buf) < _MIN_FRAME:
        raise CodecError(
            f"frame too short: {len(buf)} bytes, minimum is {_MIN_FRAME}"
        )
    if buf[0:2] != SYNC:
        raise CodecError(f"bad sync: {buf[0:2].hex()}")

    seq = int.from_bytes(buf[2:4], "little")
    length = buf[4]
    if length > MAX_PAYLOAD:
        raise CodecError(f"declared length {length} exceeds MAX_PAYLOAD ({MAX_PAYLOAD})")

    total = _HEADER_LEN + length + _CRC_LEN
    if len(buf) < total:
        raise CodecError(
            f"declared length {length} needs {total} bytes, only {len(buf)} available"
        )

    body = buf[: _HEADER_LEN + length]
    expected = int.from_bytes(buf[_HEADER_LEN + length : total], "little")
    actual = crc16(body)
    if actual != expected:
        raise CodecError(f"CRC mismatch: expected 0x{expected:04X}, computed 0x{actual:04X}")

    return seq, buf[_HEADER_LEN : _HEADER_LEN + length]


class SeqCounter:
    """Sequence numbers 0..65535, wrapping back to 0 after 65535."""

    __slots__ = ("_value",)

    def __init__(self, start: int = 0):
        if isinstance(start, bool) or not isinstance(start, int):
            raise ValueError(f"start must be an int, got {type(start).__name__}")
        if not 0 <= start <= 0xFFFF:
            raise ValueError(f"start {start} outside 0..65535")
        self._value = start

    def next(self) -> int:
        current = self._value
        self._value = (current + 1) & 0xFFFF
        return current

    @property
    def value(self) -> int:
        return self._value


class StreamDecoder:
    """Buffer arbitrary chunks and yield whole (seq, payload) frames."""

    __slots__ = ("_buf",)

    def __init__(self) -> None:
        self._buf = bytearray()

    def feed(self, chunk: bytes) -> List[Tuple[int, bytes]]:
        buf = self._buf
        if chunk:
            buf.extend(_as_bytes(chunk, "chunk"))

        frames: List[Tuple[int, bytes]] = []
        while True:
            # Need at least the sync word before anything can be decided.
            if len(buf) == 0:
                return frames
            if buf[0] != SYNC[0]:
                raise CodecError(f"bad sync byte 0x{buf[0]:02X}")
            if len(buf) < 2:
                return frames
            if buf[1] != SYNC[1]:
                raise CodecError(f"bad sync word {bytes(buf[0:2]).hex()}")

            if len(buf) < _HEADER_LEN:
                return frames

            length = buf[4]
            if length > MAX_PAYLOAD:
                raise CodecError(
                    f"declared length {length} exceeds MAX_PAYLOAD ({MAX_PAYLOAD})"
                )

            total = _HEADER_LEN + length + _CRC_LEN
            if len(buf) < total:
                return frames

            seq = int.from_bytes(buf[2:4], "little")
            payload = bytes(buf[_HEADER_LEN : _HEADER_LEN + length])
            expected = int.from_bytes(buf[_HEADER_LEN + length : total], "little")
            actual = crc16(bytes(buf[: _HEADER_LEN + length]))
            if actual != expected:
                raise CodecError(
                    f"CRC mismatch: expected 0x{expected:04X}, computed 0x{actual:04X}"
                )

            del buf[:total]
            frames.append((seq, payload))
