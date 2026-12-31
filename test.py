#!/usr/bin/env python3
"""
Member 2: Automated Test Suite for huff.py
Runs compress and decompress in separate subprocesses and verifies byte-for-byte fidelity.
"""

import os
import subprocess
import sys
import tempfile

HUFF_CMD = [sys.executable, os.path.join(os.path.dirname(__file__), "huffman_compression_decompression.py")]


def run_huff(*args):
    return subprocess.run(
        [*HUFF_CMD, *args],
        capture_output=True,
        text=True,
        check=False,
    )


def verify_roundtrip(tmp_dir, name, raw_data):
    in_path = os.path.join(tmp_dir, f"{name}.in")
    huf_path = os.path.join(tmp_dir, f"{name}.huf")
    out_path = os.path.join(tmp_dir, f"{name}.out")

    with open(in_path, "wb") as f:
        f.write(raw_data)

    # Step 1: Compress in a fresh process
    res_c = run_huff("compress", in_path, huf_path)
    assert res_c.returncode == 0, f"[{name}] Compress failed: {res_c.stderr}"

    # Verify original file was kept unchanged
    with open(in_path, "rb") as f:
        assert f.read() == raw_data, f"[{name}] Original file was modified!"

    with open(huf_path, "rb") as f:
        archive_bytes = f.read()

    # Step 2: Decompress in a separate fresh process
    res_d = run_huff("decompress", huf_path, out_path)
    assert res_d.returncode == 0, f"[{name}] Decompress failed: {res_d.stderr}"

    with open(out_path, "rb") as f:
        restored_bytes = f.read()

    # Compare original and restored byte for byte
    assert restored_bytes == raw_data, f"[{name}] Byte-for-byte mismatch!"
    return len(raw_data), len(archive_bytes), archive_bytes


def main():
    with tempfile.TemporaryDirectory() as tmp:
        print("=== Running Valid Round-Trip Tests ===\n")

        # 1. Empty file -> 7-byte archive, empty restored file
        orig, arch, huf = verify_roundtrip(tmp, "empty", b"")
        assert arch == 7 and huf == b"HUF1\n0\n", f"Unexpected empty archive: {huf!r}"
        print(f"[PASS] Empty file: original={orig}B, archive={arch}B, saved=N/A")

        # 2. One repeated byte -> 1,000 copies of 'A', no payload
        orig, arch, huf = verify_roundtrip(tmp, "single_byte", b"A" * 1000)
        assert huf == b"HUF1\n1\n65 1000\n", f"Expected no payload, got {huf!r}"
        saved = 100 * (1 - arch / orig)
        print(f"[PASS] One repeated byte: original={orig}B, archive={arch}B, saved={saved:.2f}%")

        # 3. BANANA -> exact 22-byte header + 2-byte payload (0x9B 0x00)
        orig, arch, huf = verify_roundtrip(tmp, "banana", b"BANANA")
        expected_banana = b"HUF1\n3\n65 3\n66 1\n78 2\n\x9b\x00"
        assert huf == expected_banana, f"BANANA mismatch: got {huf!r}"
        saved = 100 * (1 - arch / orig)
        print(f"[PASS] BANANA: original={orig}B, archive={arch}B, saved={saved:.2f}%")

        # 4. Equal frequencies (ABCD) -> single payload byte 0x1B
        orig, arch, huf = verify_roundtrip(tmp, "abcd", b"ABCD")
        payload = huf.split(b"\n")[-1]
        assert payload == b"\x1b", f"Expected payload 0x1B, got {payload.hex()}"
        saved = 100 * (1 - arch / orig)
        print(f"[PASS] Equal frequencies (ABCD): original={orig}B, archive={arch}B, saved={saved:.2f}%")

        # 5. Binary data (0..255 in ascending order)
        orig, arch, huf = verify_roundtrip(tmp, "binary_256", bytes(range(256)))
        saved = 100 * (1 - arch / orig)
        print(f"[PASS] Binary data (0..255): original={orig}B, archive={arch}B, saved={saved:.2f}%")

        # 6. Repetitive text (BANANA * 1000) -> archive < 6,000 bytes
        orig, arch, huf = verify_roundtrip(tmp, "banana_1000", b"BANANA" * 1000)
        assert arch < 6000, f"Expected archive < 6000 bytes, got {arch}"
        saved = 100 * (1 - arch / orig)
        print(f"[PASS] Repetitive BANANA x1000: original={orig}B, archive={arch}B, saved={saved:.2f}%")

        print("\n=== Running Damaged Archive & Error Tests ===\n")
        # 7a. Damaged signature
        bad_sig = os.path.join(tmp, "bad_sig.huf")
        out1 = os.path.join(tmp, "out1.txt")
        with open(bad_sig, "wb") as f:
            f.write(b"HUF2\n3\n65 3\n66 1\n78 2\n\x9b\x00")
        res = run_huff("decompress", bad_sig, out1)
        assert res.returncode != 0 and not os.path.exists(out1)
        print(f"[PASS] Invalid signature rejected: {res.stderr.strip()}")

        # 7b. Missing required table line
        missing_line = os.path.join(tmp, "missing_line.huf")
        out2 = os.path.join(tmp, "out2.txt")
        with open(missing_line, "wb") as f:
            f.write(b"HUF1\n3\n65 3\n66 1\n\x9b\x00")
        res = run_huff("decompress", missing_line, out2)
        assert res.returncode != 0 and not os.path.exists(out2)
        print(f"[PASS] Missing table line rejected: {res.stderr.strip()}")

        # 7c. Removed final payload byte from BANANA
        truncated = os.path.join(tmp, "truncated.huf")
        out3 = os.path.join(tmp, "out3.txt")
        with open(truncated, "wb") as f:
            f.write(b"HUF1\n3\n65 3\n66 1\n78 2\n\x9b")
        res = run_huff("decompress", truncated, out3)
        assert res.returncode != 0 and not os.path.exists(out3)
        print(f"[PASS] Truncated payload rejected: {res.stderr.strip()}")

        print("\nAll tests passed successfully!")


if __name__ == "__main__":
    main()