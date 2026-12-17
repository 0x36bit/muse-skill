#!/usr/bin/env python3
"""Kinetic-black segment renderer for Lampu Kuning.

Adapted from the kinetic-black style in satyaxbt/reel-skills (MIT License,
see LICENSE-reel-skills.txt): black canvas, huge type landing beat by beat,
one accent colour, slow push-in. Rewritten for Lampu Kuning rules: amber
accent, Plus Jakarta Sans, sentence-case subtitle, NO progress bar, numbers
always in sans-serif. No showcase/story content from the repo is included.

Usage:
    python3 kinetic_black.py config.json output.mp4

Config (see example.json):
    duration   total seconds (float)
    fps        default 30
    beats[]    each: start, end (seconds, locked to TTS phrase timing),
               kicker (small caps label, optional),
               lines[]  {text, accent: bool, size: optional px},
               number   {from, to, decimals, prefix, suffix, label} optional
                        count-up shown big in amber,
               subtitle sentence-case line shown bottom (optional)
Output: 1080x1920 H.264 + silent AAC 48kHz stereo (mix VO/SFX in the
main episode render; loudnorm -14 LUFS happens there).
"""
import json, math, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1080, 1920
BLACK, WHITE, DIM = (0, 0, 0), (255, 255, 255), (107, 107, 112)
AMBER = (255, 196, 0)          # Lampu Kuning accent (repo used #ff4b2b)
SAFE_X = 70                    # left/right margin
TOP = 300                      # below hook-title card zone
SUB_Y = 1560                   # subtitle baseline zone, above Shorts UI

def font(size, italic=False):
    name = "PlayfairDisplay-Italic600.ttf" if italic else "PlusJakartaSans-var.ttf"
    f = ImageFont.truetype(str(HERE / "fonts" / name), int(size))
    if not italic:
        try:
            f.set_variation_by_name("ExtraBold")
        except Exception:
            pass
    return f

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease_out(x):
    return 1 - (1 - clamp(x)) ** 3

def fit_size(draw, text, max_w, start):
    size = start
    while size > 40:
        if draw.textlength(text, font=font(size)) <= max_w:
            return size
        size -= 8
    return size

def fmt_number(v, decimals):
    s = f"{v:,.{decimals}f}"
    # Indonesian format: 115,8 and 1.074
    s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return s

def draw_beat(draw, beat, t):
    start, end = beat["start"], beat["end"]
    u = t - start
    push = 1.0 + 0.02 * clamp(u / max(end - start, 0.01))  # slow 2% push
    y = TOP
    if beat.get("kicker"):
        a = ease_out(u / 0.12)
        col = tuple(int(c * a) for c in DIM)
        draw.text((SAFE_X, y), beat["kicker"].upper(), font=font(44), fill=col)
        y += 90
    lines = beat.get("lines", [])
    for i, line in enumerate(lines):
        # lines land staggered, pop-in <=80ms feel (scale via size, alpha via colour)
        lt = u - i * 0.22
        if lt < 0:
            continue
        p = ease_out(lt / 0.08)
        base = line.get("size", 190)
        size = fit_size(draw, line["text"], W - 2 * SAFE_X, base) * (0.92 + 0.08 * p) * push
        colour = AMBER if line.get("accent") else WHITE
        # earlier lines dim once the next line has landed
        if i < len(lines) - 1 and u > (i + 1) * 0.22 + 0.3:
            colour = tuple(int(c * 0.55) for c in colour)
        colour = tuple(int(c * p) for c in colour)
        draw.text((SAFE_X, y), line["text"], font=font(size), fill=colour)
        y += size * 1.08
    num = beat.get("number")
    if num:
        p = ease_out(clamp((u - 0.25) / max(end - start - 0.6, 0.3)))
        v = num.get("from", 0) + (num["to"] - num.get("from", 0)) * p
        txt = num.get("prefix", "") + fmt_number(v, num.get("decimals", 0)) + num.get("suffix", "")
        size = fit_size(draw, txt, W - 2 * SAFE_X, 330) * push
        y += 30
        draw.text((SAFE_X, y), txt, font=font(size), fill=AMBER)
        y += size * 1.22
        if num.get("label"):
            draw.text((SAFE_X, y), num["label"], font=font(58), fill=WHITE)
    if beat.get("subtitle"):
        a = ease_out(u / 0.08)
        col = tuple(int(c * a) for c in WHITE)
        words = beat["subtitle"].split()
        sub_size = 64
        while sub_size > 40:
            rows, cur = [], ""
            for w in words:
                trial = (cur + " " + w).strip()
                if draw.textlength(trial, font=font(sub_size)) > W - 2 * SAFE_X and cur:
                    rows.append(cur); cur = w
                else:
                    cur = trial
            if cur: rows.append(cur)
            if len(rows) <= 2: break
            sub_size -= 6
        for j, row in enumerate(rows):
            draw.text((W // 2, SUB_Y + j * int(sub_size * 1.28)), row, font=font(sub_size),
                      fill=col, anchor="ma", stroke_width=2, stroke_fill=(0, 0, 0))

def main():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    out = sys.argv[2]
    fps = cfg.get("fps", 30)
    duration = cfg["duration"]
    frames = int(duration * fps)
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
         "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
         "-t", str(duration), "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-crf", "17", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-movflags", "+faststart", "-shortest", out],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for n in range(frames):
        t = n / fps
        img = Image.new("RGB", (W, H), BLACK)
        draw = ImageDraw.Draw(img)
        for beat in cfg["beats"]:
            if beat["start"] <= t < beat["end"]:
                draw_beat(draw, beat, t)
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        sys.exit("ffmpeg failed")
    print(f"OK {out} {duration}s {W}x{H} {fps}fps")

if __name__ == "__main__":
    main()
