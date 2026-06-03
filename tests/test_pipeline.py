import os
from pathlib import Path
from src.compress import sha256_file

def test_directory_structure():
    """Verify standard diagnostic layout bounds."""
    assert Path("src/detector.py").exists()
    assert Path("src/strategy.py").exists()
    assert Path("src/compress.py").exists()
    assert Path("src/verify.py").exists()

def test_cryptographic_checksum():
    """Ensure consistency across local text tracking arrays."""
    temp_file = Path("tests/dummy.txt")
    temp_file.parent.mkdir(exist_ok=True)
    temp_file.write_text("Testing telemetry trace configuration logs asset structure execution.")
    
    hash_v = sha256_file(str(temp_file))
    assert len(hash_v) == 64
    
    if temp_file.exists():
        temp_file.unlink()