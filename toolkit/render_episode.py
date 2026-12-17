#!/usr/bin/env python3
"""Render episode vertikal 1080x1920 dari episode.json (pipeline kita).

Dua mode:
- clipsbox: latar terang, stickman kepala bulat bergerak per frame (jalan,
  gestur, kedip, mulut bergerak saat dialog), subtitle potongan pendek.
- lampu-kuning: kanvas gelap editorial, kartu hook persisten, kartu berita
  dengan highlighter, diagram batang, subtitle emas.

Audio: file VO per adegan bila ada (field "vo"), bila tidak ada dibuat nada
penanda senyap agar struktur file final tetap AAC 48 kHz stereo. Loudness
dinormalisasi -14 LUFS / TP -1 dB. Output: final_upload.mp4,
preview_light.mp4, thumbnail.jpg, contact_sheet.jpg, qc.json.

Contoh:
  python3 render_episode.py examples/clipsbox_episode.json --out out/contoh
  python3 render_episode.py examples/lampu_kuning_episode.json --out out/lk --scale 0.5
"""
import argparse, json, math, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]

def font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def lerp(a, b, t): return a + (b - a) * t

def bg_gradient(img, top, bottom):
    d = ImageDraw.Draw(img)
    for y in range(img.height):
        t = y / img.height
        d.line([(0, y), (img.width, y)],
               fill=tuple(int(lerp(top[i], bottom[i], t)) for i in range(3)))

def draw_stickman(d, cx, cy, s, t, speaking, shirt=(124, 58, 237)):
    """Stickman kepala bulat: jalan di tempat, ayun lengan, kedip, mulut."""
    bob = math.sin(t * 6) * 8 * s
    cy += bob
    swing = math.sin(t * 6) * 0.7
    hip = (cx, cy + 150 * s); shoulder = (cx, cy + 20 * s)
    # kaki
    for sign, ph in ((1, 0), (-1, math.pi)):
        a = math.sin(t * 6 + ph) * 0.65
        knee = (hip[0] + math.sin(a) * 95 * s, hip[1] + 95 * s)
        foot = (knee[0] + math.sin(a - 0.4) * 85 * s, knee[1] + 95 * s)
        d.line([hip, knee, foot], fill=(20, 20, 30), width=max(3, int(16 * s)))
    # torso (kaos)
    d.line([shoulder, hip], fill=shirt, width=max(4, int(58 * s)))
    # lengan
    for sign, ph in ((1, math.pi), (-1, 0)):
        a = math.sin(t * 6 + ph) * 0.8
        elbow = (shoulder[0] + sign * 80 * s, shoulder[1] + 85 * s + math.sin(a) * 20 * s)
        hand = (elbow[0] + sign * 55 * s, elbow[1] + 80 * s - abs(math.sin(a)) * 45 * s)
        d.line([shoulder, elbow, hand], fill=(20, 20, 30), width=max(3, int(14 * s)))
        d.ellipse([hand[0]-16*s, hand[1]-16*s, hand[0]+16*s, hand[1]+16*s],
                  fill=(255, 214, 170), outline=(20, 20, 30), width=3)
    # kepala
    r = 95 * s; head = (cx, cy - 95 * s)
    d.ellipse([head[0]-r, head[1]-r, head[0]+r, head[1]+r],
              fill=(255, 255, 255), outline=(20, 20, 30), width=max(3, int(9 * s)))
    blink = (t % 3.1) < 0.12
    for ex in (-34, 34):
        if blink:
            d.line([(head[0]+ex*s-16*s, head[1]-8*s), (head[0]+ex*s+16*s, head[1]-8*s)],
                   fill=(20, 20, 30), width=max(2, int(7 * s)))
        else:
            d.ellipse([head[0]+ex*s-11*s, head[1]-22*s, head[0]+ex*s+11*s, head[1]+2*s],
                      fill=(20, 20, 30))
    if speaking:
        open_h = (14 + abs(math.sin(t * 13)) * 26) * s
        d.ellipse([head[0]-26*s, head[1]+34*s, head[0]+26*s, head[1]+34*s+open_h],
                  fill=(120, 30, 30), outline=(20, 20, 30), width=3)
    else:
        d.arc([head[0]-30*s, head[1]+18*s, head[0]+30*s, head[1]+62*s],
              15, 165, fill=(20, 20, 30), width=max(2, int(7 * s)))

def subtitle_chunks(text, n=3):
    words = text.split()
    return [" ".join(words[i:i+n]) for i in range(0, len(words), n)] or [""]

def draw_subtitle(d, text, scene_t, dur, scale, gold=False):
    chunks = subtitle_chunks(text)
    idx = min(len(chunks) - 1, int(scene_t / max(dur, 0.01) * len(chunks)))
    chunk = chunks[idx]
    fnt = font(int(64 * scale))
    tw = d.textlength(chunk, font=fnt)
    x, y = (W * scale - tw) / 2, H * scale - 470 * scale
    for dx, dy in ((-3,0),(3,0),(0,-3),(0,3)):
        d.text((x+dx, y+dy), chunk, font=fnt, fill=(0, 0, 0))
    d.text((x, y), chunk, font=fnt, fill=(255, 205, 0) if gold else (255, 255, 255))

def draw_card(d, box, radius, fill):
    d.rounded_rectangle(box, radius=radius, fill=fill)

def frame_clipsbox(ep, scene, t, scale):
    img = Image.new("RGB", (int(W*scale), int(H*scale)))
    bg_gradient(img, tuple(scene.get("bg_top", [135, 206, 250])),
                tuple(scene.get("bg_bottom", [255, 243, 205])))
    d = ImageDraw.Draw(img)
    s = scale
    # matahari + awan bergerak (parallax)
    d.ellipse([820*s, 190*s, 980*s, 350*s], fill=(255, 214, 64))
    for i, (cx, cy, sp) in enumerate([(220, 300, 22), (640, 430, 14), (120, 560, 30)]):
        x = ((cx + t * sp) % 1250 - 90) * s
        d.ellipse([x, cy*s, x+240*s, cy*s+90*s], fill=(255, 255, 255))
    # tanah + jalan
    d.rectangle([0, 1420*s, W*s, H*s], fill=(96, 186, 92))
    d.rectangle([0, 1560*s, W*s, 1700*s], fill=(90, 90, 100))
    for i in range(6):
        x = ((i * 220 - t * 260) % 1320 - 120) * s
        d.rectangle([x, 1620*s, x+110*s, 1645*s], fill=(255, 255, 255))
    # papan nama
    if scene.get("sign"):
        draw_card(d, [70*s, 700*s, 1010*s, 830*s], int(28*s), (255, 255, 255))
        fnt = font(int(58*s))
        txt = scene["sign"]
        d.text(((W*s - d.textlength(txt, font=fnt))/2, 735*s), txt, font=fnt, fill=(20, 20, 30))
    # badge angka muncul saat adegan berjalan
    if scene.get("badge") and t > 0.6:
        pop = min(1.0, (t - 0.6) * 5)
        txt = scene["badge"]
        fnt = font(int(56*s))
        while d.textlength(txt, font=fnt) > 880*s and fnt.size > 28*s:
            fnt = font(fnt.size - 4)
        bw = min(960*s, d.textlength(txt, font=fnt) + 90*s) * pop
        bh = 110*s*pop
        draw_card(d, [(W*s-bw)/2, 855*s, (W*s+bw)/2, 855*s+bh], int(30*s), (220, 38, 38))
        if pop > 0.7:
            d.text(((W*s - d.textlength(txt, font=fnt))/2, 880*s), txt, font=fnt, fill=(255,255,255))
    speaking = bool(scene.get("dialogue"))
    draw_stickman(d, (360 if scene.get("dialogue") else 540)*s, 1150*s, 1.05*s, t, speaking,
                  tuple(scene.get("shirt", [124, 58, 237])))
    if scene.get("dialogue"):
        draw_card(d, [560*s, 1020*s, 1020*s, 1210*s], int(36*s), (255,255,255))
        fnt = font(int(46*s))
        for i, line in enumerate(wrap(d, scene["dialogue"], fnt, 390*s)[:3]):
            d.text((600*s, (1045+i*56)*s), line, font=fnt, fill=(20,20,30))
    draw_subtitle(d, scene.get("narration", ""), t, scene["duration"], s)
    return img

def frame_lampu(ep, scene, t, scale):
    img = Image.new("RGB", (int(W*scale), int(H*scale)), (12, 12, 16))
    d = ImageDraw.Draw(img); s = scale
    # garis aksen bergerak halus
    for i in range(5):
        y = (520 + i * 210 + math.sin(t + i) * 8) * s
        d.line([(0, y), (W*s, y)], fill=(38, 38, 48), width=max(1, int(3*s)))
    # kartu hook persisten
    draw_card(d, [60*s, 170*s, 1020*s, 430*s], int(36*s), (255, 255, 255))
    fnt = font(int(62*s))
    for i, line in enumerate(wrap(d, ep["hook"], fnt, 880*s)[:3]):
        d.text((100*s, (205+i*74)*s), line, font=fnt, fill=(10, 10, 14))
    # kartu berita + highlighter menyapu
    if scene.get("news"):
        draw_card(d, [80*s, 560*s, 1000*s, 900*s], int(24*s), (245, 240, 228))
        fnt2 = font(int(46*s))
        lines = wrap(d, scene["news"], fnt2, 840*s)[:4]
        sweep = min(1.0, t / 1.2)
        for i, line in enumerate(lines):
            y = (600 + i * 62) * s
            if i == 0:
                d.rectangle([115*s, y, 115*s + d.textlength(line, font=fnt2)*sweep, y+56*s],
                            fill=(255, 220, 0))
            d.text((120*s, y), line, font=fnt2, fill=(25, 25, 30))
    # diagram batang naik
    bars = scene.get("bars") or []
    if bars:
        base = 1300*s; maxv = max(b[1] for b in bars) or 1
        bw = 760*s / len(bars)
        for i, (label, val) in enumerate(bars):
            grow = min(1.0, max(0.0, (t - i*0.35) / 0.8))
            bh = 340*s * (val / maxv) * grow
            x = 160*s + i * bw
            d.rectangle([x, base-bh, x+bw*0.62, base], fill=(255, 190, 0))
            fnt3 = font(int(40*s))
            d.text((x, base+18*s), label, font=fnt3, fill=(255,255,255))
    if scene.get("stamp") and t > 0.8:
        fnt4 = font(int(72*s)); txt = scene["stamp"]
        tw = d.textlength(txt, font=fnt4)
        d.rounded_rectangle([(W*s-tw)/2-30*s, 455*s, (W*s+tw)/2+30*s, 555*s],
                            radius=int(18*s), outline=(230, 40, 40), width=max(3, int(8*s)))
        d.text(((W*s-tw)/2, 470*s), txt, font=fnt4, fill=(230, 40, 40))
    draw_subtitle(d, scene.get("narration", ""), t, scene["duration"], s, gold=True)
    return img

def probe(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", path], text=True)
    return json.loads(out)

def loudness(path):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", "loudnorm=print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    mi = re.search(r'"input_i"\s*:\s*"(-?[\d.]+|-inf)"', r.stderr)
    mt = re.search(r'"input_tp"\s*:\s*"(-?[\d.]+|-inf)"', r.stderr)
    def num(m):
        if not m or m.group(1) == "-inf": return None
        return float(m.group(1))
    return num(mi), num(mt)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--out", required=True)
    ap.add_argument("--scale", type=float, default=1.0, help="0.5 untuk smoke test cepat")
    args = ap.parse_args()
    ep = json.load(open(args.episode))
    mode = ep.get("mode", "clipsbox")
    scenes = ep["scenes"]
    total = sum(sc["duration"] for sc in scenes)
    os.makedirs(args.out, exist_ok=True)
    scale = args.scale
    frame_fn = frame_lampu if mode == "lampu-kuning" else frame_clipsbox

    with tempfile.TemporaryDirectory() as td:
        # audio: gabung VO per adegan, atau senyap penanda
        vo_files = [sc.get("vo") for sc in scenes]
        audio = os.path.join(td, "audio.wav")
        if all(vo_files):
            lst = os.path.join(td, "list.txt")
            with open(lst, "w") as f:
                for v in vo_files:
                    f.write(f"file '{os.path.abspath(v)}'\n")
            subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat",
                                   "-safe", "0", "-i", lst, "-ar", "48000", "-ac", "2", audio])
        else:
            subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                                   "-i", "anullsrc=r=48000:cl=stereo",
                                   "-t", str(total), audio])
            print("CATATAN: VO tidak lengkap, audio senyap penanda. "
                  "Isi field vo per adegan untuk file produksi.")
        raw = os.path.join(td, "raw.mp4")
        proc = subprocess.Popen(
            ["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS),
             "-i", "-", "-i", audio, "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-r", str(FPS), "-c:a", "aac", "-ar", "48000", "-ac", "2",
             "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-shortest",
             "-movflags", "+faststart", raw], stdin=subprocess.PIPE)
        thumbs = []
        elapsed = 0.0
        for si, scene in enumerate(scenes):
            n = int(round(scene["duration"] * FPS))
            for i in range(n):
                t = i / FPS
                img = frame_fn(ep, scene, t, scale)
                if i == n // 2:
                    thumbs.append(img.copy())
                img.save(proc.stdin, "PNG")
            elapsed += scene["duration"]
            print(f"adegan {si+1}/{len(scenes)} selesai ({elapsed:.1f}s)")
        proc.stdin.close(); proc.wait()
        if proc.returncode != 0:
            sys.exit("ffmpeg gagal")
        final = os.path.join(args.out, "final_upload.mp4")
        if scale != 1.0:
            subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", raw,
                                   "-vf", f"scale={W}:{H}", "-c:v", "libx264",
                                   "-pix_fmt", "yuv420p", "-c:a", "copy",
                                   "-movflags", "+faststart", final])
        else:
            os.replace(raw, final)
    preview = os.path.join(args.out, "preview_light.mp4")
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", final,
                           "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "30",
                           "-preset", "veryfast", "-c:a", "aac", "-b:a", "96k",
                           "-movflags", "+faststart", preview])
    # thumbnail dari frame tengah adegan pertama + judul
    th = thumbs[0].resize((W, H))
    d = ImageDraw.Draw(th)
    fnt = font(92)
    for i, line in enumerate(wrap(d, ep.get("thumbnail_text", ep["hook"]), fnt, 920)[:3]):
        d.text((80, 240 + i * 110), line, font=fnt, fill=(255, 220, 0),
               stroke_width=8, stroke_fill=(0, 0, 0))
    th.save(os.path.join(args.out, "thumbnail.jpg"), quality=88)
    # contact sheet
    cols = min(4, len(thumbs)); rows = math.ceil(len(thumbs) / cols)
    sheet = Image.new("RGB", (cols * 270, rows * 480), (20, 20, 20))
    for i, im in enumerate(thumbs):
        sheet.paste(im.resize((270, 480)), ((i % cols) * 270, (i // cols) * 480))
    sheet.save(os.path.join(args.out, "contact_sheet.jpg"), quality=85)
    info = probe(final)
    streams = {s["codec_type"]: s for s in info["streams"]}
    lufs, tp = loudness(final)
    qc = {
        "file": "final_upload.mp4",
        "duration_sec": round(float(info["format"]["duration"]), 2),
        "width": streams["video"]["width"], "height": streams["video"]["height"],
        "fps": eval(streams["video"]["avg_frame_rate"]),
        "audio": {"codec": streams["audio"]["codec_name"],
                  "sample_rate": int(streams["audio"]["sample_rate"]),
                  "channels": streams["audio"]["channels"]},
        "lufs": lufs, "true_peak_db": tp,
        "preview_mb": round(os.path.getsize(preview) / 1e6, 2),
        "vo_complete": all(vo_files),
        "checks": {
            "1080x1920": streams["video"]["width"] == W and streams["video"]["height"] == H,
            "aac_48k_stereo": streams["audio"]["sample_rate"] == "48000"
                              and streams["audio"]["channels"] == 2,
            "preview_under_10mb": os.path.getsize(preview) < 10_000_000,
        },
    }
    json.dump(qc, open(os.path.join(args.out, "qc.json"), "w"), indent=2)
    print(json.dumps(qc, indent=2))
    if not all(qc["checks"].values()):
        sys.exit("QC GAGAL, lihat qc.json")
    print("OK:", final)

if __name__ == "__main__":
    main()
