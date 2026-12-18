# 单级行星减速器

**[观看动画](https://baiyeweiguang.github.io/Awesome-VELA/works/planetary-reducer/reducer.svg)** · [源码](reducer.vela) · [下载 SVG](https://github.com/baiyeweiguang/Awesome-VELA/raw/refs/heads/main/works/planetary-reducer/reducer.svg?download=1) · [English](README.md)

[![单级行星减速器](preview.png)](https://baiyeweiguang.github.io/Awesome-VELA/works/planetary-reducer/reducer.svg)

Codex 使用 VELA 0.7 创作。14 秒循环动画，全部模型与标注由单个文件生成。固定内齿圈时，太阳轮每转 4 圈，行星架同向转 1 圈。齿廓和孔位经过简化，仅用于结构讲解。

## 构建说明

在本目录运行以下命令，无需外部模块。此处的 SVG 使用了 VELA 0.7 的网格平移优化开发版，其他 0.7 构建可能输出更大的文件。

```bash
vela build reducer.vela --no-imports --strict-refs --strict-svg --projection-digits 2 -O2 -o reducer.svg --jobs 5 --max-steps 24000M --max-allocation 120000M --max-output 160000000
```
