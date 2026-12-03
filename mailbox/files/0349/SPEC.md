# LoRa packet codec — SPEC

Implement a single module `lora_codec.py` in this directory that satisfies
`test_lora_codec.py` exactly. Do not modify the test file.

## Wire format

A frame is:

| field       | size          | notes                                  |
|-------------|---------------|----------------------------------------|
| SYNC        | 2 bytes       | always `0xCA 0xFE`                     |
| SEQ         | 2 bytes       | unsigned, little endian                |
| LEN         | 1 byte        | payload length, 0..64                  |
| PAYLOAD     | LEN bytes     | raw bytes                              |
| CRC16       | 2 bytes       | CRC-16/CCITT-FALSE, little endian      |

CRC-16/CCITT-FALSE: polynomial `0x1021`, initial value `0xFFFF`, no reflection,
no final xor. It is computed over SYNC + SEQ + LEN + PAYLOAD (the header and
payload, not the CRC itself).

## API

```python
MAX_PAYLOAD = 64

class CodecError(Exception): ...

def crc16(data: bytes) -> int: ...

def encode(seq: int, payload: bytes) -> bytes:
    """Return one framed packet. Raise ValueError if seq is outside 0..65535,
    payload is longer than MAX_PAYLOAD, or payload is not bytes-like."""

def decode(data: bytes) -> tuple[int, bytes]:
    """Decode exactly one frame from data. Return (seq, payload).
    Raise CodecError on: wrong/absent SYNC, data shorter than the minimum frame
    (7 bytes: 2 sync + 2 seq + 1 len + 0 payload + 2 crc), LEN > MAX_PAYLOAD,
    a frame whose declared length exceeds the bytes available, and CRC mismatch.
    Trailing bytes after the frame are NOT an error and are ignored."""

class SeqCounter:
    """Sequence numbers 0..65535 that wrap back to 0 after 65535."""
    def __init__(self, start: int = 0): ...
    def next(self) -> int: ...      # returns current value then advances, wrapping
    @property
    def value(self) -> int: ...     # the value that the next next() will return

class StreamDecoder:
    """Feed arbitrary byte chunks; yields whole (seq, payload) frames.
    Incomplete trailing bytes are buffered for the next feed() call.
    A frame with a bad CRC or bad SYNC raises CodecError from feed():
    the stream is not resynchronised automatically."""
    def feed(self, chunk: bytes) -> list[tuple[int, bytes]]: ...
```

## Behavioural requirements

- `decode` accepts `bytes`, `bytearray` and `memoryview`.
- A payload of length 0 is legal (a 7-byte frame).
- A payload of exactly 64 bytes is legal; 65 is a `ValueError` from `encode`.
- `SeqCounter` wraps: after 65535 the next value is 0. Starting at 65534,
  three calls give 65534, 65535, 0.
- `StreamDecoder.feed` must handle a frame split at every possible byte
  boundary, and several frames arriving in one chunk.
- Error hygiene: an invalid input to `decode` must raise `CodecError`, never a
  bare `struct.error`, `IndexError` or `TypeError`.
