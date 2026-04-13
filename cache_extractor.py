import os
import shutil
import time
from pathlib import Path
from config import CACHE_PATH

def extract_latest_cache(output_filename="final_video.mp4"):
    """
    Finds the largest and most recent file in the CapCut MotionBlurCache 
    and copies it to the current directory.
    """
    if not CACHE_PATH.exists():
        print(f"Error: Cache path not found: {CACHE_PATH}")
        return

    # Filter files in the cache directory
    files = [f for f in CACHE_PATH.iterdir() if f.is_file()]
    if not files:
        print("No files found in cache.")
        return

    # Sort by modification time (most recent first)
    # Usually the final rendered cache is the largest one among the recent ones
    files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    
    # Heuristic: Take the largest file among the 3 most recent files
    top_recent = files[:5]
    largest_file = max(top_recent, key=lambda x: x.stat().st_size)
    
    print(f"Found potential cache: {largest_file.name} ({largest_file.stat().st_size / 1024 / 1024:.2f} MB)")
    
    dest_path = Path.cwd() / output_filename
    shutil.copy2(largest_file, dest_path)
    print(f"✅ Extracted to: {dest_path}")

if __name__ == "__main__":
    print("Searching for latest CapCut cache file...")
    extract_latest_cache()
