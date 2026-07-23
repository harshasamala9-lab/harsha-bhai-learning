"""
Harsha Bhai Learning - YouTube Video Downloader
Downloads all 46 Batch Script Tutorials from Automate With Rakesh playlist.
Usage: python download_videos.py
"""

import os
import subprocess
import sys

PLAYLIST_URL = "https://www.youtube.com/playlist?list=PLhTE7-JU1rhYK8uqs7YJwr22U9vJ5MyZV"
DOWNLOAD_DIR = os.path.join(os.path.dirname(__file__), "static", "videos")

YT_DLP_CMD = "yt-dlp"

MODULES = {
    "01_Getting_Started": range(1, 7),
    "02_Variables_Input": range(7, 10),
    "03_File_Operations": range(10, 16),
    "04_Arrays_Advanced": range(16, 26),
    "05_Advanced_Batch": range(26, 36),
    "06_RealWorld_Automation": range(36, 47),
}

def check_dependencies():
    try:
        subprocess.run([YT_DLP_CMD, "--version"], capture_output=True, check=True)
        print("[OK] yt-dlp found")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ yt-dlp not installed. Install with: pip install yt-dlp")
        return False


def create_module_dirs():
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    for module_name in MODULES.keys():
        module_path = os.path.join(DOWNLOAD_DIR, module_name)
        os.makedirs(module_path, exist_ok=True)
        print(f"  Created: {module_name}/")
    print(f"\n[OK] Download directory: {DOWNLOAD_DIR}")


def download_playlist():
    print(f"\n{'='*60}")
    print("  HARSHA BHAI LEARNING - VIDEO DOWNLOADER")
    print(f"{'='*60}")
    print(f"\n  Playlist: {PLAYLIST_URL}")
    print(f"  Target: {DOWNLOAD_DIR}")
    print(f"  Estimated: 46 videos (~500MB-1GB)")
    print(f"{'='*60}\n")

    cmd = [
        YT_DLP_CMD,
        PLAYLIST_URL,
        "--output", os.path.join(DOWNLOAD_DIR, "%(playlist_index)02d_%(title)s.%(ext)s"),
        "--format", "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
        "--limit-rate", "5M",
        "--embed-thumbnail",
        "--embed-metadata",
        "--no-overwrites",
        "--continue",
        "--ignore-errors",
        "--no-playlist-reverse",
        "--progress",
    ]

    print("Starting download... (this may take a while)\n")
    try:
        subprocess.run(cmd, check=True)
        print(f"\n[OK] All downloads complete!")
        print(f"  Videos saved to: {DOWNLOAD_DIR}")
    except subprocess.CalledProcessError as e:
        print(f"\n! Download completed with some errors: {e}")
    except KeyboardInterrupt:
        print("\n! Download interrupted by user")
        sys.exit(1)


def organize_by_module():
    print("\nOrganizing videos by module...")
    files = sorted([f for f in os.listdir(DOWNLOAD_DIR) if f.endswith(('.mp4', '.webm', '.mkv'))])

    for f in files:
        try:
            num = int(f.split('_')[0])
        except ValueError:
            continue

        for module_name, video_range in MODULES.items():
            if num in video_range:
                src = os.path.join(DOWNLOAD_DIR, f)
                dst = os.path.join(DOWNLOAD_DIR, module_name, f)
                if not os.path.exists(dst):
                    os.rename(src, dst)
                    print(f"  Moved: {f} → {module_name}/")
                break

    print("[OK] Organization complete!")


if __name__ == "__main__":
    if not check_dependencies():
        print("\nInstall yt-dlp first:")
        print("  pip install yt-dlp")
        print("  or download from: https://github.com/yt-dlp/yt-dlp/releases")
        sys.exit(1)

    create_module_dirs()
    download_playlist()
    organize_by_module()

    print(f"\n{'='*60}")
    print("  [OK] DONE! Videos are ready in static/videos/")
    print(f"  Next: Run 'python seed_data.py' to update lesson links")
    print(f"{'='*60}")
