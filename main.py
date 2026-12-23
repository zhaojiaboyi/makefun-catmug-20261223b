import os
import struct
import tempfile
from pathlib import Path

PNG_SIG = b"\x89PNG\r\n\x1a\n"
FALLBACK = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000a49444154789c6360000000020001e221bc3300000000"
    "49454e44ae426082"
)


def load_png() -> bytes:
    src = Path(__file__).resolve().parent / "entry.png"
    try:
        data = src.read_bytes()
    except OSError:
        return FALLBACK
    if len(data) > 1024 * 1024 or not data.startswith(PNG_SIG):
        return FALLBACK
    try:
        width, height = struct.unpack(">II", data[16:24])
    except struct.error:
        return FALLBACK
    if not (0 < width <= 1024 and 0 < height <= 1024):
        return FALLBACK
    return data


def main() -> int:
    payload = load_png()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    fd, tmp = tempfile.mkstemp(dir=out, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    os.chmod(target, 0o644)
    if target.read_bytes() != payload:
        raise RuntimeError("entry.png read-back mismatch")
    print(f"entry.png written ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
