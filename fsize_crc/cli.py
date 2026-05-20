import argparse
import os
import zlib
import sys
from pathlib import Path

def calculate_crc32(filepath):
    """Calculate CRC32 of a file."""
    crc = 0
    try:
        with open(filepath, 'rb') as f:
            # Using a larger buffer size for speed
            for chunk in iter(lambda: f.read(65536), b""):
                crc = zlib.crc32(chunk, crc)
    except (OSError, IOError) as e:
        return f"Error: {e}"
    return f"{crc & 0xFFFFFFFF:08x}"

def get_file_info(filepath):
    """Get file size and CRC."""
    try:
        stat = filepath.stat()
        size = stat.st_size
        crc = calculate_crc32(filepath)
        return size, crc
    except Exception as e:
        return None, f"Error: {e}"

def scan_directory(directory, recursive=False):
    """Scan directory and yield file information."""
    path = Path(directory)
    if not path.is_dir():
        print(f"Error: {directory} is not a directory", file=sys.stderr)
        return

    # Use rglob for recursive, glob for non-recursive
    files = path.rglob("*") if recursive else path.glob("*")

    for p in files:
        if p.is_file():
            size, crc = get_file_info(p)
            yield p, size, crc

def main():
    parser = argparse.ArgumentParser(description="Scan a folder and list file sizes and CRCs.")
    parser.add_argument("directory", nargs="?", default=".", help="Directory to scan (default: current directory)")
    parser.add_argument("-r", "--recursive", action="store_true", help="Scan subdirectories recursively")

    args = parser.parse_args()

    # Formatting header
    header = f"{'File Path':<60} {'Size (Bytes)':>15} {'CRC32':>10}"
    print(header)
    print("-" * len(header))

    try:
        for p, size, crc in scan_directory(args.directory, args.recursive):
            size_str = str(size) if size is not None else "N/A"
            print(f"{str(p):<60} {size_str:>15} {crc:>10}")
    except KeyboardInterrupt:
        print("\nInterrupted by user.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
