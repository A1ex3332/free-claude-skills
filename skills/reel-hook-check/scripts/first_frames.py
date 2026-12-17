#!/usr/bin/env python3
"""Save the opening frames of a short video so the hook can be judged.

    python first_frames.py video.mp4 out_dir

Writes frame-0.0.jpg, frame-0.5.jpg, frame-1.0.jpg, frame-2.0.jpg, frame-3.0.jpg and info.txt.
Needs ffmpeg and ffprobe on PATH. Standard library only.
"""
import json
import os
import re
import shutil
import subprocess
import sys

TIMES = [0.0, 0.5, 1.0, 2.0, 3.0]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def loudness(video, start, length):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-ss", str(start)]
    if length:
        cmd += ["-t", str(length)]
    cmd += ["-i", video, "-vn", "-af", "ebur128", "-f", "null", "-"]
    found = re.findall(r"I:\s+(-?\d+(?:\.\d+)?) LUFS", run(cmd).stderr)
    return float(found[-1]) if found else None


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    video, out = sys.argv[1], sys.argv[2]
    if not os.path.isfile(video):
        sys.exit(f"No such file: {video}")
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} is not installed. Get it free from https://ffmpeg.org/download.html")
    os.makedirs(out, exist_ok=True)

    probe = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", video])
    data = json.loads(probe.stdout or "{}")
    vid = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    has_audio = any(s.get("codec_type") == "audio" for s in data.get("streams", []))
    length = float(data.get("format", {}).get("duration", 0) or 0)

    saved = []
    for t in TIMES:
        if length and t > length:
            continue
        name = os.path.join(out, f"frame-{t:.1f}.jpg")
        run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1", "-vf",
             "scale=540:-2", "-q:v", "3", name])
        if os.path.isfile(name):
            saved.append(name)

    lines = [
        f"file: {os.path.basename(video)}",
        f"length: {length:.2f} s",
        f"size: {vid.get('width', '?')}x{vid.get('height', '?')}",
        f"frame rate: {vid.get('avg_frame_rate', '?')}",
        f"audio: {'yes' if has_audio else 'NO AUDIO TRACK'}",
    ]
    if has_audio:
        first, whole = loudness(video, 0, 3), loudness(video, 0, None)
        lines.append(f"loudness first 3 s: {first} LUFS" if first is not None else "loudness first 3 s: not measured")
        lines.append(f"loudness whole video: {whole} LUFS" if whole is not None else "loudness whole video: not measured")
    lines.append("frames: " + ", ".join(os.path.basename(s) for s in saved))
    with open(os.path.join(out, "info.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
