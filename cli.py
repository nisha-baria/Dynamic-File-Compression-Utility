import argparse
import time
from src.compress import compress_file
from src.verify import decompress_file, verify_manifest

def run_cli():
    parser = argparse.ArgumentParser(description="DFC: Adaptive Compression Pipeline Package Route")
    subparsers = parser.add_subparsers(dest="cmd", required=True)
    
    # Compress Parser
    cp = subparsers.add_parser("compress")
    cp.add_argument("--src", required=True)
    cp.add_argument("--out", default="compressed_files")
    cp.add_argument("--mode", choices=["auto", "fast", "max"], default="auto")
    
    # Decompress Parser
    dp = subparsers.add_parser("decompress")
    dp.add_argument("--src", required=True)
    dp.add_argument("--out", default="decompressed_files")
    
    # Verify Parser
    vp = subparsers.add_parser("verify")
    vp.add_argument("--manifest", required=True)
    
    args = parser.parse_args()
    
    if args.cmd == "compress":
        t0 = time.time()
        m = compress_file(args.src, args.out, args.mode)
        ratio = m["out_bytes"] / max(1, m["orig_bytes"])
        print(f"[SUCCESS] {m['codec']} ratio={ratio:.2f} time={time.time()-t0:.2f}s")
    elif args.cmd == "decompress":
        decompress_file(args.src, args.out)
    elif args.cmd == "verify":
        ok = verify_manifest(args.manifest)
        print(f"INTEGRITY CHECK: {'PASSED' if ok else 'FAILED'}")