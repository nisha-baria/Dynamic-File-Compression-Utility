from dataclasses import dataclass
from src.detector import magic_type, sample_stats, mimetypes

@dataclass
class Plan:
    codec: str
    level: int
    chunk: int
    store: bool = False

def choose_strategy(path: str, mode="auto") -> Plan:
    mt = magic_type(path)
    if mt in {"gzip", "bz2", "xz", "zstd"}:
        return Plan(codec="store", level=0, chunk=0, store=True)
    
    mime, _ = mimetypes.guess_type(path)
    mime = mime or "application/octet-stream"
    s = sample_stats(path)
    texty = s["text_ratio"] > 0.7 and s["entropy"] < 7.7

    if mode == "fast":
        return Plan(codec="zstd", level=3, chunk=1024*1024)
    if mode == "max":
        return Plan(codec="lzma", level=7, chunk=1024*1024)
        
    if "text" in mime or texty or mime in {"application/json", "text/csv"}:
        return Plan(codec="zstd", level=6, chunk=2*1024*1024)
        
    return Plan(codec="gzip", level=6, chunk=1024*1024)