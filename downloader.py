#!/usr/bin/env python3
"""
Simple Link Downloader
-----------------------
Give it a link, it downloads the video (or just audio) from it.
Powered by yt-dlp, which supports YouTube, Twitter/X, TikTok, Instagram,
Facebook, Reddit, and hundreds of other sites.

SETUP (run once):
    pip install yt-dlp

USAGE:
    python3 downloader.py
    (then paste the link when asked)

    or directly:
    python3 downloader.py "https://example.com/video-link"
    python3 downloader.py "https://example.com/video-link" --audio
"""

import sys
import os

try:
    import yt_dlp
except ImportError:
    print("yt-dlp is not installed. Run this first:\n")
    print("    pip install yt-dlp\n")
    sys.exit(1)


DOWNLOAD_FOLDER = "downloads"


def download(url: str, audio_only: bool = False):
    os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

    if audio_only:
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": os.path.join(DOWNLOAD_FOLDER, "%(title)s.%(ext)s"),
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
        }
    else:
        ydl_opts = {
            "format": "bestvideo+bestaudio/best",
            "outtmpl": os.path.join(DOWNLOAD_FOLDER, "%(title)s.%(ext)s"),
            "merge_output_format": "mp4",
        }

    print(f"\nDownloading {'audio' if audio_only else 'video'} from:\n{url}\n")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"\n✅ Done! Check the '{DOWNLOAD_FOLDER}' folder.")
    except Exception as e:
        print(f"\n❌ Something went wrong: {e}")


def main():
    args = sys.argv[1:]

    if args:
        url = args[0]
        audio_only = "--audio" in args
    else:
        url = input("Paste the link here: ").strip()
        choice = input("Download as (v)ideo or (a)udio only? [v/a]: ").strip().lower()
        audio_only = choice.startswith("a")

    if not url:
        print("No link given. Exiting.")
        return

    download(url, audio_only)


if __name__ == "__main__":
    main()
