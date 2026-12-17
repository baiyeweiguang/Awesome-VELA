# Moonlit Bay · 月湾琴旅

[Play](https://baiyeweiguang.github.io/Awesome-VELA/works/moonlit-bay/piano.svg) · [VELA source](piano.vela) · [Download SVG](https://github.com/baiyeweiguang/Awesome-VELA/raw/refs/heads/main/works/moonlit-bay/piano.svg?download=1) · [简体中文](README_CN.md)

[![Colored notes fall toward a piano keyboard by a moonlit lake](preview.webp)](https://baiyeweiguang.github.io/Awesome-VELA/works/moonlit-bay/piano.svg)

In **节奏挑战** (Rhythm), play each note as its lower edge touches the gold line. Choose **自由弹奏** (Free play) to improvise or **自动演奏** (Autoplay) to hear all 72 notes of *星灯小夜曲* at 92 BPM.

| Control | Action |
| --- | --- |
| `A S D F G H J K` | White keys from C4 to C5 |
| `W E T Y U` | Black keys |
| `Space` · `R` · `M` | Start or pause · Restart · Mute |

Touch supports chords and slides. The downloaded SVG runs offline as a standalone browser document.

## Build

VELA generates the scene, score and two wavetables at compile time. Web Audio uses those tables to synthesize each keystroke. The entire game fits in one SVG.

```bash
vela build piano.vela -o piano.svg --strict-refs --strict-svg
```

Built with [VELA a1dc267](https://github.com/baiyeweiguang/VELA/tree/a1dc267d3f547b34b2980bdb0a20733ac2c2b00c).
