#!/usr/bin/env python3
"""QC file final: resolusi, fps, audio AAC 48kHz stereo, loudness, blackdetect.
Pakai: python3 qc_video.py path/final_upload.mp4"""
import json, subprocess, sys
path = sys.argv[1]
info = json.loads(subprocess.check_output(
    ["ffprobe", "-v", "quiet", "-print_format", "json",
     "-show_format", "-show_streams", path], text=True))
streams = {s["codec_type"]: s for s in info["streams"]}
r = subprocess.run(["ffmpeg", "-i", path, "-af", "loudnorm=print_format=json",
                    "-f", "null", "-"], capture_output=True, text=True)
import re
def _num(key):
    m = re.search(rf'"{key}"\s*:\s*"(-?[\d.]+|-inf)"', r.stderr)
    return None if not m or m.group(1) == "-inf" else float(m.group(1))
b = subprocess.run(["ffmpeg", "-i", path, "-vf", "blackdetect=d=0.5:pix_th=0.05",
                    "-an", "-f", "null", "-"], capture_output=True, text=True)
print(json.dumps({
    "duration_sec": round(float(info["format"]["duration"]), 2),
    "resolution": f"{streams['video']['width']}x{streams['video']['height']}",
    "fps": eval(streams["video"]["avg_frame_rate"]),
    "audio": f"{streams['audio']['codec_name']} {streams['audio']['sample_rate']}Hz "
             f"{streams['audio']['channels']}ch",
    "lufs": _num("input_i"), "true_peak_db": _num("input_tp"),
    "black_segments": b.stderr.count("black_start"),
}, indent=2))
