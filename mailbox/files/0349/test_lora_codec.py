"""Fixed acceptance tests for the LoRa packet codec. Authored before either A/B run.

The CRC reference below is an independent implementation so the tests do not
depend on the module under test computing its own expected values.
"""
import pytest

import lora_codec
from lora_codec import CodecError, MAX_PAYLOAD, SeqCounter, StreamDecoder, decode, encode


def ref_crc16(data: bytes) -> int:
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def ref_frame(seq: int, payload: bytes) -> bytes:
    body = bytes([0xCA, 0xFE]) + seq.to_bytes(2, "little") + bytes([len(payload)]) + payload
    return body + ref_crc16(body).to_bytes(2, "little")


# --- crc16 -------------------------------------------------------------------
def test_crc16_check_value():
    assert ref_crc16(b"123456789") == 0x29B1  # CRC-16/CCITT-FALSE check value
    assert lora_codec.crc16(b"123456789") == 0x29B1


def test_crc16_empty_is_init():
    assert lora_codec.crc16(b"") == 0xFFFF


# --- encode / decode round trips ---------------------------------------------
def test_roundtrip_empty_payload():
    frame = encode(0, b"")
    assert frame == ref_frame(0, b"")
    assert len(frame) == 7
    assert decode(frame) == (0, b"")


def test_roundtrip_normal():
    frame = encode(0x1234, b"hello")
    assert frame == ref_frame(0x1234, b"hello")
    assert decode(frame) == (0x1234, b"hello")


def test_roundtrip_max_payload():
    payload = bytes(range(MAX_PAYLOAD))
    frame = encode(65535, payload)
    assert len(frame) == 5 + MAX_PAYLOAD + 2
    assert decode(frame) == (65535, payload)


def test_encode_rejects_oversize_payload():
    with pytest.raises(ValueError):
        encode(1, b"x" * (MAX_PAYLOAD + 1))


def test_encode_rejects_seq_out_of_range():
    with pytest.raises(ValueError):
        encode(65536, b"")
    with pytest.raises(ValueError):
        encode(-1, b"")


def test_encode_rejects_non_bytes_payload():
    with pytest.raises((ValueError, TypeError)):
        encode(1, "text")


# --- decode input flexibility ------------------------------------------------
def test_decode_accepts_bytearray_and_memoryview():
    frame = encode(7, b"abc")
    assert decode(bytearray(frame)) == (7, b"abc")
    assert decode(memoryview(frame)) == (7, b"abc")


def test_decode_ignores_trailing_bytes():
    frame = encode(9, b"tail")
    assert decode(frame + b"\x00\x01\x02") == (9, b"tail")


# --- decode rejection paths (must be CodecError, not struct.error) -----------
def test_decode_rejects_bad_sync():
    frame = bytearray(encode(1, b"x"))
    frame[0] ^= 0xFF
    with pytest.raises(CodecError):
        decode(bytes(frame))


def test_decode_rejects_short_buffer():
    with pytest.raises(CodecError):
        decode(b"\xCA\xFE\x00")


def test_decode_rejects_crc_mismatch():
    frame = bytearray(encode(3, b"payload"))
    frame[-1] ^= 0xFF
    with pytest.raises(CodecError):
        decode(bytes(frame))


def test_decode_rejects_truncated_payload():
    frame = encode(3, b"0123456789")
    with pytest.raises(CodecError):
        decode(frame[:-6])  # cuts into the payload


def test_decode_rejects_declared_length_over_max():
    body = bytes([0xCA, 0xFE]) + (1).to_bytes(2, "little") + bytes([MAX_PAYLOAD + 1]) + b"x" * 3
    with pytest.raises(CodecError):
        decode(body + ref_crc16(body).to_bytes(2, "little"))


# --- sequence counter --------------------------------------------------------
def test_seq_counter_wraps():
    counter = SeqCounter(65534)
    assert [counter.next() for _ in range(3)] == [65534, 65535, 0]


def test_seq_counter_value_is_next_return():
    counter = SeqCounter(10)
    assert counter.value == 10
    assert counter.next() == 10
    assert counter.value == 11


def test_seq_counter_rejects_out_of_range_start():
    with pytest.raises(ValueError):
        SeqCounter(65536)


# --- stream decoder ----------------------------------------------------------
def test_stream_decoder_every_split_point():
    stream = ref_frame(1, b"alpha") + ref_frame(2, b"beta")
    for cut in range(1, len(stream)):
        decoder = StreamDecoder()
        out = decoder.feed(stream[:cut]) + decoder.feed(stream[cut:])
        assert out == [(1, b"alpha"), (2, b"beta")], f"split at {cut}"


def test_stream_decoder_many_frames_one_chunk():
    frames = [ref_frame(i, bytes([i]) * i) for i in range(5)]
    out = StreamDecoder().feed(b"".join(frames))
    assert out == [(i, bytes([i]) * i) for i in range(5)]


def test_stream_decoder_empty_payload_frame():
    out = StreamDecoder().feed(ref_frame(0, b"") + ref_frame(1, b"z"))
    assert out == [(0, b""), (1, b"z")]


def test_stream_decoder_raises_on_crc_error():
    frame = bytearray(ref_frame(4, b"bad"))
    frame[-1] ^= 0xFF
    with pytest.raises(CodecError):
        StreamDecoder().feed(bytes(frame))
