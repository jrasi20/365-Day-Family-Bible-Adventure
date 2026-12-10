"""Import Jane's generated art and audio from _incoming/ into the app, web-sized and loudness-matched.

    py scripts/import_assets.py          # converts everything it recognises, then bumps the app version
    py scripts/import_assets.py --dry    # just list what would happen

Recognised names (any image/audio extension): icon, realm-1..4, gate-wide, badge-<key>, week-01..52,
home/quest/huddle/celebrate (music), seal/step/unlock/whoosh (sound effects), vo-* (narration).
Originals stay in _incoming/ (never published). Needs Pillow and ffmpeg.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
INC = ROOT / "_incoming"
IMG = ROOT / "app" / "assets" / "img"
AUD = ROOT / "app" / "assets" / "audio"
MUS = ROOT / "app" / "assets" / "music"
BADGES = {"first-step", "one-week", "huddle-hero", "prayer-partner", "soap-explorer", "steady-steps", "answered",
          "faithful-month", "quarter-journey", "ot-explorer", "halfway", "nt-explorer", "year-of-faith"}
MUSIC = {"home", "quest", "huddle", "celebrate", "finale"}
SFX = {"seal", "step", "unlock", "whoosh"}
DRY = "--dry" in sys.argv


def webp(src, dest, max_w, quality=84, alpha=False):
    im = Image.open(src)
    im = im.convert("RGBA" if alpha else "RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not DRY:
        im.save(dest, "WEBP", quality=quality, method=6)
    return f"{src.name} -> {dest.relative_to(ROOT)} ({im.width}x{im.height})"


def mp3(src, dest, lufs):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not DRY:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=11",
                        "-ar", "44100", "-b:a", "128k", str(dest)], check=True)
    return f"{src.name} -> {dest.relative_to(ROOT)} ({lufs} LUFS)"


def main():
    if not INC.exists():
        print("No _incoming folder yet."); return
    done, skipped = [], []
    for f in sorted(INC.iterdir()):
        if not f.is_file():
            continue
        stem, ext = f.stem.lower().replace(" ", "-"), f.suffix.lower()
        is_img, is_aud = ext in {".png", ".jpg", ".jpeg", ".webp"}, ext in {".mp3", ".wav", ".m4a", ".ogg", ".flac"}
        if is_img and stem == "icon":
            im = Image.open(f).convert("RGB")
            for size, name in ((512, "icon-512.png"), (192, "icon-192.png"), (180, "apple-touch-icon.png")):
                if not DRY:
                    im.resize((size, size), Image.LANCZOS).save(IMG / name)
            done.append(f"{f.name} -> icons 512/192/180")
        elif is_img and re.fullmatch(r"realm-[1-4]", stem):
            done.append(webp(f, IMG / f"{stem}.webp", 2000))
        elif is_img and stem == "gate-wide":
            done.append(webp(f, IMG / "hero-family.webp", 2000))
        elif is_img and re.fullmatch(r"week-\d{2}", stem) and 1 <= int(stem[5:]) <= 52:
            done.append(webp(f, IMG / "weeks" / f"{stem}.webp", 1600, 80))
        elif is_img and stem.startswith("badge-") and stem[6:] in BADGES:
            done.append(webp(f, IMG / "badges" / f"{stem[6:]}.webp", 512, 88, alpha=True))
        elif is_aud and stem in MUSIC:
            done.append(mp3(f, MUS / f"{stem}.mp3", -16))
        elif is_aud and (stem in SFX or stem.startswith("vo-")):
            done.append(mp3(f, AUD / f"{stem}.mp3", -14 if stem.startswith("vo-") else -16))
        else:
            skipped.append(f.name)
    for d in done:
        print("  +", d)
    for s in skipped:
        print("  ? not recognised:", s)
    if done and not DRY:
        subprocess.run([sys.executable, str(ROOT / "scripts" / "bump_version.py")], check=True)


if __name__ == "__main__":
    main()
