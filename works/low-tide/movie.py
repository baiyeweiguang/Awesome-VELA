"""Render Low Tide. VELA creates all animation and sound. Chromium only
rasterizes the compiled SVG. FFmpeg adds fine grain and multiplexes the WAV.
"""

import argparse
import base64
import os
import shutil
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
FRAMES = BUILD / "frames"
SVG, WAV, MOVIE = (BUILD / f"low-tide.{ext}" for ext in ("svg", "wav", "mp4"))
FPS, DURATION = 30, 12
TOTAL = FPS * DURATION


def compile_work():
    BUILD.mkdir(exist_ok=True)
    subprocess.run([
        sys.executable, "-m", "vela", "build", "low-tide.vela",
        "--max-steps", "500M", "--strict-refs", "--strict-svg",
        "--manifest", "build/details.json",
    ], cwd=ROOT, check=True)


def exposure(i):
    """Keep every shutter interval within its own frame and shot."""
    count, shutter = (
        (13, .41) if i < 60 else (7, .40) if i < 168 else
        (4, .405) if i < 252 else (7, .455)
    )
    return [(i + .5 + shutter * ((j + .5) / count - .5)) / FPS
            for j in range(count)]


def shoot(frames):
    from playwright.sync_api import sync_playwright

    chrome = (os.environ.get("CHROMIUM") or shutil.which("chromium")
              or shutil.which("google-chrome"))
    args = [
        "--disable-background-timer-throttling", "--disable-backgrounding-occluded-windows",
        "--disable-renderer-backgrounding", "--hide-scrollbars", "--force-color-profile=srgb",
        "--disable-gpu", "--no-first-run", "--disable-dev-shm-usage", "--disable-smooth-scrolling",
    ]
    size = {"width": 1920, "height": 1080}
    with sync_playwright() as driver:
        browser = driver.chromium.launch(executable_path=chrome, args=args, headless=True)
        page = browser.new_page(viewport=size, device_scale_factor=1)
        page.evaluate((ROOT / "lens.js").read_text(encoding="utf-8"),
                      {"w": size["width"], "h": size["height"], "svg": SVG.read_text(encoding="utf-8")})
        for i in frames:
            frame = page.evaluate("times => shoot(times)", exposure(i))
            (FRAMES / f"{i:04d}.png").write_bytes(base64.b64decode(frame))
            if i % 20 == 0:
                print(f"Frame {i:03d}", flush=True)
        browser.close()


def expose(start, stop, workers):
    FRAMES.mkdir(parents=True, exist_ok=True)
    frames = range(start, stop)
    with ProcessPoolExecutor(workers) as pool:
        list(pool.map(shoot, [frames[k::workers] for k in range(workers)]))


def encode():
    if not all((FRAMES / f"{i:04d}.png").exists() for i in range(TOTAL)):
        raise SystemExit("Render all 360 frames before encoding.")
    filters = ("scale=in_range=pc:out_range=tv:out_color_matrix=bt709:"
               "flags=accurate_rnd+full_chroma_int+lanczos,format=yuv420p,"
               "noise=c0s=4:c0f=t+u:c0_seed=41775")
    subprocess.run([
        "ffmpeg", "-nostdin", "-y", "-loglevel", "warning",
        "-framerate", str(FPS), "-i", FRAMES / "%04d.png", "-i", WAV,
        "-map", "0:v:0", "-map", "1:a:0", "-t", str(DURATION),
        "-vf", filters, "-c:v", "libx264", "-preset", "medium", "-crf", "15",
        "-tune", "animation", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", "-color_range", "tv",
        "-x264-params", "keyint=90:min-keyint=1:scenecut=35", "-force_key_frames", "2,5.6,8.4",
        "-c:a", "aac", "-ar", "48000", "-b:a", "256k", "-movflags", "+faststart",
        "-metadata", "title=Low Tide · 低潮时分",
        "-metadata", "comment=Original VELA 0.6 animation and synthesized stereo soundtrack", MOVIE,
    ], cwd=ROOT, check=True)
    print(MOVIE)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["all", "build", "frames", "encode"], nargs="?", default="all")
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--start", type=int, default=0, help="first frame")
    parser.add_argument("--stop", type=int, default=TOTAL, help="exclusive end frame")
    a = parser.parse_args()
    if a.jobs < 1 or not 0 <= a.start < a.stop <= TOTAL:
        parser.error("Use positive jobs and 0 <= start < stop <= 360.")
    if a.stage in ("all", "build"):
        compile_work()
    if a.stage in ("all", "frames"):
        expose(a.start, a.stop, min(a.jobs, a.stop - a.start))
    if a.stage in ("all", "encode"):
        encode()
