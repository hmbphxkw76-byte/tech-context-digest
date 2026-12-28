"""产物指纹：字节一致性校验，支撑发布回执与确定性检查。"""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fingerprint_file(path: Path, normalize_crlf: bool = True) -> str:
    data = path.read_bytes()
    if normalize_crlf:
        data = data.replace(b"\r\n", b"\n")
    return sha256_bytes(data)


def fingerprint_paths(paths: list[str], root: Path = ROOT) -> dict[str, str]:
    out = {}
    for rel in paths:
        target = root / rel
        if target.exists():
            out[rel] = fingerprint_file(target)
    return out


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "sample.md"
        p.write_bytes(b"a\r\nb\r\n")
        assert fingerprint_file(p) == fingerprint_file_bytes(b"a\nb\n")
    print("[OK] 指纹自检通过")
    return 0


def fingerprint_file_bytes(data: bytes) -> str:
    return sha256_bytes(data.replace(b"\r\n", b"\n"))


if __name__ == "__main__":
    raise SystemExit(self_test())
