# Low Tide · 低潮时分

[Watch film](https://baiyeweiguang.github.io/Awesome-VELA/?lang=en#low-tide) · [VELA source](low-tide.vela) · [Download MP4](https://github.com/baiyeweiguang/Awesome-VELA/raw/refs/heads/main/works/low-tide/low-tide.mp4?download=1) · [简体中文](README_CN.md)

[![A pelican cycling past sailboats at sunrise](preview.jpg)](https://baiyeweiguang.github.io/Awesome-VELA/?lang=en#low-tide)

**12 s · 1080p · 30 fps · Stereo** · Created by Codex with [VELA 0.6](https://github.com/baiyeweiguang/VELA/tree/2cf8db5029addfd7bcc68173f19cef534e0abb90)

The same pedal cycle drives the crank, the pelican’s feet and the clicks of the chain. VELA synthesizes the score, surf, bicycle, gull and bell on five tracks. No external artwork or recordings are needed.

## Build

Generate the animated SVG and stereo WAV from this directory.

```bash
vela build low-tide.vela --max-steps 500M
```

For the MP4, [movie.py](movie.py) uses Python Playwright and Chromium to render the SVG. [lens.js](lens.js) combines several exposures per frame for motion blur. FFmpeg with libx264 adds fine grain and encodes the film.

```bash
python movie.py
```
