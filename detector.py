import mimetypes
import math
from collections import Counter

MAGIC = {
    b"\x1F\x8B": "gzip",
    b"\x42\x5A\x68": "bz2",
    b"\xFD\x37\x7A\x58\x5A\x00": "xz",
    b"\x28\xB5\x2F\xFD": "zstd"
}

def magic_type(path: str) -> str | None:
    with open(path, 'rb') as f:
        head = f.read(16)
        for m, t in MAGIC.items():
            if head.startswith(m):
                return t
    return None

def sample_stats(path: str, n=256*1024):
    with open(path, 'rb') as f:
        buf = f.read(n)
    if not buf:
        return {"entropy": 0, "text_ratio": 0}
    
    c = Counter(buf)
    total = len(buf)
    H = -sum((v/total) * math.log2(v/total) for v in c.values())
    text_ratio = sum(32 <= b <= 126 or b in (9, 10, 13) for b in buf) / total
    return {"entropy": H, "text_ratio": text_ratio}