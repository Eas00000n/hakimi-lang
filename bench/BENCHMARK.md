# 哈基米语言 (Hakimi Lang) 100% 纯 `.hkm` 原生 AArch64 性能基准报告

> **零 C / 零 JS / 零 Shell / 零 Node / 零 LLVM / 零 libc**：连性能测量器与 SVG 跑分图生成器本身都是纯 `.hkm` 编写的 [`bench/跑分.hkm`](./跑分.hkm)！全部基准由三阶段自举产物 `build/hakimi-stage2` 在 `env PATH=/nonexistent` 下直接编译为**静态零-libc Linux AArch64 ELF-64 机器码**，并在同一空 `PATH` 环境下绑核实测。

<p align="center">
  <img src="../assets/hakimi-bench-chart.svg" alt="纯 .hkm 直出原生性能跑分图" width="100%" />
</p>

---

## 一键纯原生复现

```bash
# 1. 完成三阶段零工具链自举（确保 Seed == Stage-1 == Stage-2 == Stage-3）
env PATH=/nonexistent ./bootstrap/hakimi-seed 运行 --无限额度 bootstrap/自举验证.hkm

# 2. 运行 100% 纯 .hkm 原生 AArch64 基准（加 -- --大香蕉 自动生成 SVG 跑分图）
env PATH=/nonexistent ./build/hakimi-stage2 运行 --无限额度 bench/跑分.hkm -- --大香蕉 assets/hakimi-bench-chart.svg
```

---

## 测试方法与对标说明

- **测量工具**：[`bench/跑分.hkm`](./跑分.hkm)（纯 `.hkm` 源码，通过 `奥特曼直连` 直接调用 Linux AArch64 `sched_setaffinity` / `clone` / `execve` / `wait4` / `clock_gettime(CLOCK_MONOTONIC)` 完成绑核、进程级纳秒计时、页表/RSS 采样与校验和比对，零 C 依赖）。
- **历史同机对标基线**：
  - 同机 C `clang -O3` 参考数据归档于 [`bench/results_native.json`](./results_native.json)（与当前 `.hkm` 基准算法与校验和 100% 一致）。
  - **Blood 0.0.28 参考线**：`collatz(1..=1,000,000)` = **128.10 ms**（校验和 `131434424`）。
- **防鱼灾保护开关**：默认模式开启 100,000 步循环 / 2048 层递归 `🚨 吃429了` 保护；基准编译显式传入 `--无限额度` 关闭计步器以测纯算力天花板。

---

## 实测数据（Linux AArch64, Cortex-X925 CPU 15, `--无限额度`）

| 基准任务 | 校验和 | 🐱 Hakimi 原生 ELF (`ms`) | 历史同机 C `clang -O3` (`ms`) | Hakimi / C | ELF 体积 |
| :--- | :---: | ---: | ---: | ---: | ---: |
| **`collatz(1..=1,000,000)`** | `131434424` | **76.082** | 74.037 | **1.03×** | 41,304 B |
| **`collatz(1..50,000)`** | `5025114` | **3.202** | 3.388 | **0.95×**（反超 C） | 41,208 B |
| **`primes(30,000)`** | `3245` | **1.192** | 1.327 | **0.90×**（反超 C） | 41,768 B |
| **`fib(30)`** | `832040` | **5.079** | 1.734 | 2.93× | 41,144 B |
| **`loop_sum(500,000)`** | `125000250000` | **0.598** | 0.331 | 1.81× | 41,176 B |

- **Blood 0.0.28 目标达成**：`collatz(1M)` = **76.082 ms** <= `128.10 ms`（**1.68× Blood 0.0.28**）。

---

## 目录清单

| 文件 / 目录 | 说明 |
| :--- | :--- |
| [`bench/跑分.hkm`](./跑分.hkm) | 100% 纯 `.hkm` 绑核纳秒计时与校验和跑分器 |
| [`bench/programs/hakimi/`](./programs/hakimi/) | 5 个纯 `.hkm` 基准源码（`collatz_1m.hkm`, `fib.hkm`, `collatz.hkm`, `primes.hkm`, `loop_sum.hkm`） |
| [`bench/compile_samples/`](./compile_samples/) | 编译速度样本（`small.hkm`, `medium.hkm`, `large.hkm`） |
| [`bench/results_native.json`](./results_native.json) | 历史同机 C `clang -O3` 与原生对比归档 JSON |
