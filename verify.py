import gzip
import lzma
import zstandard as zstd
import json
from pathlib import Path
from src.compress import sha256_file

def decompress_file(src: str, target_dir: str):
    p = Path(src)
    t_dir = Path(target_dir)
    t_dir.mkdir(exist_ok=True)
    
    # Detach extension
    out_name = p.stem
    dst = t_dir / out_name
    
    if src.endswith(".zst"):
        d = zstd.ZstdDecompressor()
        with open(src, 'rb') as fi, open(dst, 'wb') as fo:
            with d.stream_reader(fi) as dr:
                for b in iter(lambda: dr.read(1<<20), b''):
                    fo.write(b)
    elif src.endswith(".gz"):
        with gzip.open(src, 'rb') as fi, open(dst, 'wb') as fo:
            fo.write(fi.read())
    elif src.endswith(".store"):
        with open(src, 'rb') as fi, open(dst, 'wb') as fo:
            fo.write(fi.read())
            
    print(f"Extraction completed safely: {dst}")

def verify_manifest(manifest_path: str) -> bool:
    with open(manifest_path, 'r') as f:
        man = json.load(f)
    
    tmp_verify = man["output"] + ".tmp"
    decompress_file(man["output"], Path(tmp_verify).parent)
    
    v_path = Path(man["output"]).parent / Path(man["output"]).stem
    calc_hash = sha256_file(str(v_path))
    
    match = calc_hash == man["sha256"]
    if v_path.exists():
        v_path.unlink()
    return match