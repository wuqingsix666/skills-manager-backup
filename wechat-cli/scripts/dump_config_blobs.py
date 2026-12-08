"""Dump WeChat Config.Cipher blobs and brute-verify passphrase candidates via PBKDF2."""
import ctypes
import ctypes.wintypes as wt
import hashlib
import hmac as hmac_mod
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wcdb_key_tool_windows import (
    collect_db_files, verify_enc_key, WINDOWS_CONFIG_CIPHER_NAME,
    _find_bytes_in_regions, _iter_windows_region_chunks, _u64_from,
    WINDOWS_MAX_USER_ADDRESS, WINDOWS_CONFIG_BLOB_MAX,
)

DB_DIR = r"D:\WeChat\xwechat_files\wxid_sjn3l0z8xvmv22_adc9\db_storage"
DUMP_DIR = r"C:/Users/admin/AppData/Local/Temp/config_dump"
os.makedirs(DUMP_DIR, exist_ok=True)

kernel32 = ctypes.windll.kernel32
MEM_COMMIT = 0x1000
READABLE = {0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80}


class MBI(ctypes.Structure):
    _fields_ = [
        ("BaseAddress", ctypes.c_uint64), ("AllocationBase", ctypes.c_uint64),
        ("AllocationProtect", wt.DWORD), ("_pad1", wt.DWORD),
        ("RegionSize", ctypes.c_uint64), ("State", wt.DWORD),
        ("Protect", wt.DWORD), ("Type", wt.DWORD), ("_pad2", wt.DWORD),
    ]


def read_mem(h, addr, sz):
    buf = ctypes.create_string_buffer(sz)
    n = ctypes.c_size_t(0)
    if kernel32.ReadProcessMemory(h, ctypes.c_uint64(addr), buf, sz, ctypes.byref(n)):
        return buf.raw[: n.value]
    return None


def enum_regions(h):
    regs = []
    addr = 0
    mbi = MBI()
    while addr < 0x7FFFFFFFFFFF:
        if kernel32.VirtualQueryEx(h, ctypes.c_uint64(addr), ctypes.byref(mbi), ctypes.sizeof(mbi)) == 0:
            break
        if mbi.State == MEM_COMMIT and mbi.Protect in READABLE and 0 < mbi.RegionSize < 500 * 1024 * 1024:
            regs.append((mbi.BaseAddress, mbi.RegionSize))
        nxt = mbi.BaseAddress + mbi.RegionSize
        if nxt <= addr:
            break
        addr = nxt
    return regs


def get_pids():
    import subprocess
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Weixin.exe", "/FO", "CSV", "/NH"],
                       capture_output=True, text=True, errors="replace", encoding="mbcs")
    pids = []
    for line in r.stdout.strip().split("\n"):
        if not line.strip():
            continue
        p = line.strip('"').split('","')
        if len(p) >= 5:
            pids.append((int(p[1]), int(p[4].replace(",", "").replace(" K", "").strip() or "0")))
    pids.sort(key=lambda x: x[1], reverse=True)
    return pids


def main():
    db_files, salt_to_dbs = collect_db_files(DB_DIR)
    print(f"DB files: {len(db_files)}, salts: {len(salt_to_dbs)}")
    salts = list(salt_to_dbs.keys())
    # 选一个数据库的 page1 用于快速验证
    page1_by_salt = {s: p1 for _rel, _path, _sz, s, p1 in db_files}
    test_salt = salts[0]
    test_page1 = page1_by_salt[test_salt]

    hex_re = re.compile(rb"[xX]'([0-9a-fA-F]{64,192})'")
    blobs = []
    blob_idx = 0

    for pid, mem_kb in get_pids():
        h = kernel32.OpenProcess(0x0010 | 0x0400, False, pid)
        if not h:
            print(f"[WARN] cannot open pid {pid}")
            continue
        try:
            regions = enum_regions(h)
            needle_addrs = _find_bytes_in_regions(regions, lambda b, s, _h=h: read_mem(_h, b, s), WINDOWS_CONFIG_CIPHER_NAME)
            print(f"[*] pid={pid} needle occurrences: {len(needle_addrs)}")
            if not needle_addrs:
                continue
            pair_patterns = [
                struct.pack("<Q", addr) + struct.pack("<Q", len(WINDOWS_CONFIG_CIPHER_NAME))
                for addr in needle_addrs
            ]
            for base, data in _iter_windows_region_chunks(regions, lambda b, s, _h=h: read_mem(_h, b, s), overlap=0x80):
                for pattern in pair_patterns:
                    pos = data.find(pattern)
                    while pos >= 0:
                        qaddr = base + pos
                        node_base = qaddr - 0x10
                        node = read_mem(h, node_base, 0x50)
                        if node and len(node) >= 0x40:
                            if _u64_from(node, 0x10) in needle_addrs and _u64_from(node, 0x18) == len(WINDOWS_CONFIG_CIPHER_NAME):
                                config_ptr = _u64_from(node, 0x28)
                                if 0x10000 <= config_ptr < WINDOWS_MAX_USER_ADDRESS:
                                    obj = read_mem(h, config_ptr + 0x88, 0x28)
                                    if obj and len(obj) >= 0x18:
                                        data_ptr = _u64_from(obj, 0x8)
                                        data_len = _u64_from(obj, 0x10)
                                        if 0 < data_len <= WINDOWS_CONFIG_BLOB_MAX and 0x10000 <= data_ptr < WINDOWS_MAX_USER_ADDRESS:
                                            blob = read_mem(h, data_ptr, int(data_len))
                                            if blob and len(blob) == data_len:
                                                fn = os.path.join(DUMP_DIR, f"blob_{blob_idx:03d}_pid{pid}_ptr{config_ptr:x}_len{data_len}.bin")
                                                with open(fn, "wb") as f:
                                                    f.write(blob)
                                                blobs.append(blob)
                                                blob_idx += 1
                        pos = data.find(pattern, pos + 1)
        finally:
            kernel32.CloseHandle(h)

    print(f"Total blobs dumped: {len(blobs)}")

    # 分析1：直接找 hex 字符串
    print("\n=== Hex string candidates (x'...' or bare hex) ===")
    hex_cands = set()
    for blob in blobs:
        for m in hex_re.finditer(blob):
            hex_cands.add(m.group(1).decode("ascii").lower())
        for m in re.finditer(rb"([0-9a-fA-F]{64,192})", blob):
            hex_cands.add(m.group(1).decode("ascii").lower())
    print(f"unique hex strings: {len(hex_cands)}")
    for c in list(hex_cands)[:30]:
        print(f"  {c[:64]}... len={len(c)//2}B")

    # 分析2：blob 内 32 字节窗口高熵候选，PBKDF2 验证
    print("\n=== PBKDF2 verify passphrase candidates from blobs ===")
    found = None
    checked = 0
    for blob in blobs:
        for start in range(0, len(blob) - 31, 4):
            cand = blob[start:start + 32]
            if len(set(cand)) < 15 or cand == b"\x00" * 32 or cand == b"\xff" * 32:
                continue
            checked += 1
            enc = hashlib.pbkdf2_hmac("sha512", cand, bytes.fromhex(test_salt), 256000, dklen=32)
            if verify_enc_key(enc, test_page1):
                print(f"[+] PASS  pid=?, blob_offset={start}, salt={test_salt}")
                print(f"    passphrase_hex={cand.hex()}")
                found = cand
                break
        if found:
            break
    print(f"candidates checked: {checked}, found: {found is not None}")

    # 分析3：如果 blob 内没找到，尝试对全部 32 字节窗口（跨所有 blob）粗筛后验证
    if not found:
        print("\n=== Coarse passphrase scan (all windows, entropy filter) ===")
        checked = 0
        for blob in blobs:
            for start in range(0, len(blob) - 31, 1):
                cand = blob[start:start + 32]
                if len(set(cand)) < 15 or cand == b"\x00" * 32 or cand == b"\xff" * 32:
                    continue
                checked += 1
                enc = hashlib.pbkdf2_hmac("sha512", cand, bytes.fromhex(test_salt), 256000, dklen=32)
                if verify_enc_key(enc, test_page1):
                    print(f"[+] PASS blob_offset={start}")
                    print(f"    passphrase_hex={cand.hex()}")
                    found = cand
                    break
            if found:
                break
        print(f"coarse candidates checked: {checked}, found: {found is not None}")

    if found:
        with open(os.path.join(DUMP_DIR, "passphrase_hex.txt"), "w") as f:
            f.write(found.hex())


if __name__ == "__main__":
    main()
