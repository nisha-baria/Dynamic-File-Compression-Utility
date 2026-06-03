import os
import gzip
import bz2
import lzma
import zstandard as zstd
import brotli
import hashlib
import json
from pathlib import Path
from src.strategy import choose_strategy

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1<<20), b''):
            h.update(b)
    return h.hexdigest()

def compress_file(src: str, dst_folder: str, mode="auto") -> dict:
    p = Path(src)
    plan = choose_strategy(src, mode)
    out_dir = Path(dst_folder)
    out_dir.mkdir(exist_ok=True)
    
    ext_map = {"zstd": ".zst", "gzip": ".gz", "lzma": ".xz", "bz2": ".bz2", "store": ".store"}
    dst = out_dir / (p.name + ext_map.get(plan.codec, ".bin"))
    
    if plan.store:
        with open(src, 'rb') as fi, open(dst, 'wb') as fo:
            fo.write(fi.read())
    elif plan.codec == "zstd":
        cctx = zstd.ZstdCompressor(level=plan.level)
        with open(src, 'rb') as fi, open(dst, 'wb') as fo:
            with cctx.stream_writer(fo) as zw:
                for chunk in iter(lambda: fi.read(plan.chunk), b''):
                    zw.write(chunk)
    elif plan.codec == "gzip":
        with open(src, 'rb') as fi, gzip.open(dst, 'wb', compresslevel=plan.level) as fo:
            for chunk in iter(lambda: fi.read(plan.chunk), b''):
                fo.write(chunk)
                
    man = {
        "source": str(p.resolve()), "output": str(dst.resolve()),
        "codec": plan.codec, "level": plan.level,
        "sha256": sha256_file(src),
        "orig_bytes": p.stat().st_size, "out_bytes": dst.stat().st_size
    }
    
    with open(str(dst) + ".dfc.json", "w") as f:
        json.dump(man, f, indent=2)
    return man