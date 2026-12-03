"""LoRa packet codec implementing the wire format described in SPEC.md.

Frame layout::

    SYNC    2 bytes   0xCA 0xFE
    SEQ     2 bytes   unsigned, little endian
    LEN     1 byte    payload length, 0..64
    PAYLOAD LEN bytes
    CRC16   2 bytes   CRC-16/CCITT-FALSE over SYNC+SEQ+LEN+PAYLOAD, little endian
"""

from __future__ import annotations

MAX_PAYLOAD = 64
SYNC = b"\xCA\xFE"
HEADER_LEN = 5  # sync + seq + len
CRC_LEN = 2
MIN_FRAME = HEADER_LEN + CRC_LEN  # 7 bytes: empty payload


class CodecError(Exception):
    """Raised when a byte buffer cannot be decoded as a valid frame."""


def crc16(data: bytes) -> int:
    """CRC-16/CCITT-FALSE: poly 0x1021, init 0xFFFF, no reflection, no xorout."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    return crc


def _as_bytes(value, what: str) -> bytes:
    """Coerce bytes-like input to bytes; raise ValueError/TypeError otherwise."""
    if isinstance(value, bytes):
        return value
    if isinstance(value, (bytearray, memoryview)):
        return bytes(value)
    raise TypeError(f"{what} must be bytes-like, got {type(value).__name__}")


def encode(seq: int, payload: bytes) -> bytes:
    """Return one framed packet for ``seq`` and ``payload``."""
    if isinstance(seq, bool) or not isinstance(seq, int):
        raise ValueError(f"seq must be an int in 0..65535, got {seq!r}")
    if not 0 <= seq <= 0xFFFF:
        raise ValueError(f"seq out of range 0..65535: {seq}")
    if isinstance(payload, str):
        raise TypeError("payload must be bytes-like, not str")
    payload = _as_bytes(payload, "payload")
    if len(payload) > MAX_PAYLOAD:
        raise ValueError(
            f"payload too long: {len(payload)} > {MAX_PAYLOAD}"
        )
    body = SYNC + seq.to_bytes(2, "little") + bytes([len(payload)]) + payload
    return body + crc16(body).to_bytes(2, "little")


def decode(data: bytes) -> tuple[int, bytes]:
    """Decode exactly one frame from ``data``; trailing bytes are ignored."""
    try:
        buf = _as_bytes(data, "data")
    except (TypeError, ValueError) as exc:
        raise CodecError(str(exc)) from exc

    if len(buf) < MIN_FRAME:
        raise CodecError(
            f"frame too short: {len(buf)} bytes, need at least {MIN_FRAME}"
        )
    if buf[:2] != SYNC:
        raise CodecError(f"bad sync: {bytes(buf[:2]).hex()}")
    length = buf[4]
    if length > MAX_PAYLOAD:
        raise CodecError(f"declared payload length {length} exceeds {MAX_PAYLOAD}")
    total = HEADER_LEN + length + CRC_LEN
    if len(buf) < total:
        raise CodecError(
            f"truncated frame: declared {total} bytes, got {len(buf)}"
        )
    body = buf[: HEADER_LEN + length]
    crc_received = buf[HEADER_LEN + length : total]
    crc_expected = crc16(body)
    if int.from_bytes(crc_received, "little") != crc_expected:
        raise CodecError(
            "crc mismatch: got "
            f"{int.from_bytes(crc_received, 'little'):#06x}, "
            f"expected {crc_expected:#06x}"
        )
    seq = int.from_bytes(buf[2:4], "little")
    return seq, body[HEADER_LEN:]


class SeqCounter:
    """Sequence numbers 0..65535 that wrap back to 0 after 65535."""

    def __init__(self, start: int = 0):
        if isinstance(start, bool) or not isinstance(start, int):
            raise ValueError(f"start must be an int in 0..65535, got {start!r}")
        if not 0 <= start <= 0xFFFF:
            raise ValueError(f"start out of range 0..65535: {start}")
        self._value = start

    def next(self) -> int:
        current = self._value
        self._value = (current + 1) & 0xFFFF
        return current

    @property
    def value(self) -> int:
        """The value that the next ``next()`` call will return."""
        return self._value


class StreamDecoder:
    """Incrementally decode whole frames from arbitrary byte chunks."""

    def __init__(self) -> None:
        self._buf = bytearray()

    def feed(self, chunk: bytes) -> list[tuple[int, bytes]]:
        try:
            self._buf.extend(_as_bytes(chunk, "chunk"))
        except (TypeError, ValueError) as exc:
            raise CodecError(str(exc)) from exc

        frames: list[tuple[int, bytes]] = []
        while True:
            if len(self._buf) < MIN_FRAME:
                break
            if bytes(self._buf[:2]) != SYNC:
                raise CodecError(f"bad sync: {bytes(self._buf[:2]).hex()}")
            length = self._buf[4]
            if length > MAX_PAYLOAD:
                raise CodecError(
                    f"declared payload length {length} exceeds {MAX_PAYLOAD}"
                )
            total = HEADER_LEN + length + CRC_LEN
            if len(self._buf) < total:
                break  # incomplete frame, wait for more bytes
            frame = bytes(self._buf[:total])
            seq, payload = decode(frame)
            del self._buf[:total]
            frames.append((seq, payload))
        return frames
