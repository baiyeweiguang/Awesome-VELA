# 月湾琴旅 · Moonlit Bay

[在线试玩](https://baiyeweiguang.github.io/Awesome-VELA/works/moonlit-bay/piano.svg) · [VELA 源码](piano.vela) · [下载 SVG](https://github.com/baiyeweiguang/Awesome-VELA/raw/refs/heads/main/works/moonlit-bay/piano.svg?download=1) · [English](README.md)

[![月光洒在湖面上，彩色音符落向琴键](preview.webp)](https://baiyeweiguang.github.io/Awesome-VELA/works/moonlit-bay/piano.svg)

在**节奏挑战**中，音符底边触及金线时按下对应琴键。也可以切换到**自由弹奏**即兴演奏，或选择**自动演奏**，以 92 BPM 听完《星灯小夜曲》的 72 个音符。

| 操作 | 功能 |
| --- | --- |
| `A S D F G H J K` | 白键，从 C4 到 C5 |
| `W E T Y U` | 黑键 |
| `空格` · `R` · `M` | 开始或暂停 · 重奏 · 静音 |

触屏支持多指和弦与滑奏。下载的 SVG 可在浏览器中独立离线运行。

## 构建

VELA 在编译时生成画面、乐谱和两张波表。按键时，Web Audio 读取波表实时合成琴声。整个游戏包含在一个 SVG 文件里。

```bash
vela build piano.vela -o piano.svg --strict-refs --strict-svg
```

构建版本为 [VELA a1dc267](https://github.com/baiyeweiguang/VELA/tree/a1dc267d3f547b34b2980bdb0a20733ac2c2b00c)。
