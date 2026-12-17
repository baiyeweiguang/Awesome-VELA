# 低潮时分 · Low Tide

[观看短片](https://baiyeweiguang.github.io/Awesome-VELA/?lang=zh#low-tide) · [VELA 源码](low-tide.vela) · [下载 MP4](https://github.com/baiyeweiguang/Awesome-VELA/raw/refs/heads/main/works/low-tide/low-tide.mp4?download=1) · [English](README.md)

[![日出时分，骑车的鹈鹕从帆船前经过](preview.jpg)](https://baiyeweiguang.github.io/Awesome-VELA/?lang=zh#low-tide)

**12 秒 · 1080p · 30 帧/秒 · 立体声** · Codex 使用 [VELA 0.6](https://github.com/baiyeweiguang/VELA/tree/2cf8db5029addfd7bcc68173f19cef534e0abb90) 创作

曲柄转动、蹼足踩踏和链条啮合声共用同一个踏板周期。配乐、海浪、自行车、海鸥和车铃分五轨合成，画面和声音均无需外部素材。

## 构建

在本目录生成动态 SVG 和立体声 WAV。

```bash
vela build low-tide.vela --max-steps 500M
```

导出 MP4 时，[movie.py](movie.py) 通过 Python Playwright 调用 Chromium 渲染 SVG，[lens.js](lens.js) 在每帧内叠加多次曝光形成运动模糊，最后由支持 libx264 的 FFmpeg 添加轻微颗粒并编码。

```bash
python movie.py
```
