"""Checks the declared payload size and CRC-32 of hex-encoded telemetry frames."""
import zlib


def analyze(data):
    results = []
    for raw in data["frames"]:
        try:
            frame = bytes.fromhex(raw)
        except ValueError:
            results.append("invalid hex")
            continue
        if len(frame) < 6 or int.from_bytes(frame[:2],"big") != len(frame)-6:
            results.append("length mismatch")
            continue
        expected = int.from_bytes(frame[-4:],"big")
        results.append("valid" if zlib.crc32(frame[2:-4]) == expected else "checksum mismatch")
    return results
