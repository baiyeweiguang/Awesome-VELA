# Planetary Reducer

**[Watch animation](https://baiyeweiguang.github.io/Awesome-VELA/works/planetary-reducer/reducer.svg)** · [Source](reducer.vela) · [Download SVG](https://github.com/baiyeweiguang/Awesome-VELA/raw/refs/heads/main/works/planetary-reducer/reducer.svg?download=1) · [简体中文](README_CN.md)

[![Planetary Reducer](preview.png)](https://baiyeweiguang.github.io/Awesome-VELA/works/planetary-reducer/reducer.svg)

Made by Codex with VELA 0.7. One file generates all geometry and labels for this 14-second loop. With the ring fixed, four turns of the sun drive the carrier one turn in the same direction. Simplified teeth and bores are for illustration only.

## Build notes

Run this command in this directory. No external modules are needed. The SVG here uses a development build of VELA 0.7 with mesh translation optimization. Other 0.7 builds may produce larger files.

```bash
vela build reducer.vela --no-imports --strict-refs --strict-svg --projection-digits 2 -O2 -o reducer.svg --jobs 5 --max-steps 24000M --max-allocation 120000M --max-output 160000000
```
