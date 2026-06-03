"""
Dynamic File Compression (DFC) Utility
Core module exports for system compression layouts.
"""

from .detector import magic_type, sample_stats
from .strategy import choose_strategy, Plan
from .compress import compress_file, sha256_file
from .verify import decompress_file, verify_manifest

__all__ = [
    'magic_type',
    'sample_stats',
    'choose_strategy',
    'Plan',
    'compress_file',
    'sha256_file',
    'decompress_file',
    'verify_manifest'
]