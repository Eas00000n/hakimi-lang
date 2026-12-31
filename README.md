<p align="center">
  <img src="assets/hakimi-banner.png" alt="哈基米语言 Hakimi Lang — 哈基米与大肥鱼" width="100%" />
</p>

<h1 align="center">🐱 哈基米语言 · Hakimi Lang (<code>.hkm</code>) 🐟🍚</h1>

<p align="center">
  <strong>100% 纯 <code>.hkm</code> 源码 · 零 C / 零 JS / 零 Shell / 零 LLVM / 零 libc 的全中文原生 AArch64 自举编程语言喵！</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/版本-v1.0.0--native_100%25纯.hkm自举版-8b5cf6?style=for-the-badge" alt="纯原生自举版" />
  <img src="https://img.shields.io/badge/自举不动点-Seed%3D%3DStage2%3D%3DStage3_1202280B-3b82f6?style=for-the-badge" alt="三阶段自举不动点" />
  <img src="https://img.shields.io/badge/原生测试-320%2F320_纯.hkm全绿喵-10b981?style=for-the-badge" alt="原生测试全绿" />
  <img src="https://img.shields.io/badge/严格猫德-54%2F54_零报错-f59e0b?style=for-the-badge" alt="严格猫德" />
  <img src="https://img.shields.io/badge/性能-collatz(1M)_76.1ms_(1.68x_Blood)-ec4899?style=for-the-badge" alt="原生性能" />
</p>

<p align="center">
  <a href="#-角色档案谁在帮你跑代码">角色档案</a> ·
  <a href="#-30-秒看懂哈基米代码">30 秒上手</a> ·
  <a href="#-真实原生性能赛跑benchmark">原生跑分</a> ·
  <a href="#-哈基米游乐场4-款纯-hkm-小游戏">小游戏 Demo</a> ·
  <a href="#-一键哈基米化--六大宇宙标准库">哈基米化与标准库</a> ·
  <a href="docs/NATIVE_SPEC.md">原生规范</a> ·
  <a href="docs/VOCABULARY.md">扩展词库</a>
</p>

---

> *“哈基米莫南北绿豆，阿西噶压库乃鲁！全仓库 100% 纯 `.hkm` 源码（零 C、零 JS、零 Python、零 Shell、零 Makefile）——`env PATH=/nonexistent` 下不靠 gcc、不靠 Node、不靠 LLVM、不靠 libc，拷贝到仓库外任意空目录也能独立编译运行，自己把自己编成 1.20 MB 机器码，还能把 `collatz(1M)` 跑到 76.1 ms（1.68× Blood 0.0.28）喵！”*

---

## 🎀 角色档案：谁在帮你跑代码？

<table>
  <tr>
    <td width="235" align="center">
      <img src="assets/hakimi-mascot.jpg" alt="哈基米猫娘官方立绘" width="210" />
      <br />
      <sub><strong>看板娘 · 哈基米 (Hakimi)</strong></sub>
    </td>
    <td>
      <h3>🐱 哈基米（变量、循环与口癖担当）</h3>
      <ul>
        <li><strong>双重灵魂</strong>：既是曼波宇宙里软萌又会<strong>哈气</strong>的小猫咪，也是动不动说<strong>「极其」</strong>、<strong>反重力</strong>起飞和吃 429 的模型梗集大成者！</li>
        <li><strong>高频刷屏词</strong>：<code>哈基米</code>（声明变量）、<code>曼波</code>（魔性循环）、<code>极其</code>（判断相等）、<code>喵</code>（每句收尾卖萌）。</li>
        <li><strong>隐藏属性</strong>：开启 <code>--严格猫德</code> 模式后，少写一个 <code>喵</code> 就会被送去<strong>猫德学院</strong>进修五分钟！</li>
      </ul>
      <h3>🐟 蓝发鲸鱼女仆 · 大肥鱼（函数与干饭担当）</h3>
      <ul>
        <li><strong>核心人设</strong>：DeepSeek 非官方二创拟人形象——蓝发渐变卷毛、鲸鱼鳍耳蝴蝶结、穿蓝鲸围裙女仆装、极其爱吃<strong>大白饭</strong>的可爱傻子！</li>
        <li><strong>高频刷屏词</strong>：<code>大肥鱼</code>（定义函数）、<code>大白饭</code>（打印输出）、<code>我去吃饭了</code>（<code>return</code> 下班）、<code>摸鱼</code>（跳过循环）、<code>吃饱了</code>（跳出循环）。</li>
        <li><strong>经典名言</strong>：<em>“大肥鱼：我去吃饭了，测完告诉我就行。”</em></li>
      </ul>
      <h3>🍓 OpenAI 梗原生底层扩展（零-libc 自举底座）</h3>
      <ul>
        <li>可选静态类型：<code>草莓</code>（<code>i64</code>）、<code>浮点</code>（<code>f64</code>）、<code>字节</code>（<code>u8</code>）、<code>布尔</code>、<code>文字</code>、<code>闭源指针</code>（原始地址）、<code>空</code>（不写类型也自动局部推断并去装箱！）。</li>
        <li>零-libc 系统调用与底层原语：<code>奥特曼直连</code>（Linux AArch64 <code>svc #0</code>）、<code>闭源内存</code>、<code>读字节</code>/<code>写字节</code>/<code>读32</code>/<code>写32</code>/<code>读整数</code>/<code>写整数</code>、<code>查成分</code>/<code>套壳</code>/<code>超类</code>。</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <img src="assets/dafeiyu-mascot.jpg" alt="蓝发鲸鱼女仆大肥鱼三视图设定" width="92%" />
      <br />
      <sub><strong>官方干饭担当 · 蓝发鲸鱼女仆「大肥鱼」角色三视图</strong></sub>
    </td>
  </tr>
</table>

---

## 🐾 30 秒看懂哈基米代码

不用懂任何编译原理，只要会读中文，30 秒就能写！同时宽容支持中文全角标点 `（）【】，：；“”‘’「」` 以及 `#` / `//` / `/* ... */` 注释：

```hakimi
# 🐱🐟🍚 欢迎来到哈基米世界！
哈基米 子代理 = 10 喵  /* 越多越好喵，我的额度用不完 */

大肥鱼 喂大肥鱼(目标碗数) {
    哈基米 已吃 = 0 喵

    曼波 (已吃 < 目标碗数) {
        已吃 = 已吃 + 1 喵

        如果 已吃 极其 2 {
            大白饭("第 2 碗吃一半突然摸鱼打盹（DeepSleep）...") 喵
            摸鱼 喵
        }

        如果 已吃 极其 目标碗数 {
            大白饭("大肥鱼炫完最后第 " + 已吃 + " 碗大白饭，极其满足！") 喵
        } 阿西噶 {
            大白饭("大肥鱼炫了第 " + 已吃 + " 碗大白饭，真香~") 喵
        }
    }

    我去吃饭了 已吃 喵
}

哈基米 名字 = 豆包("请问怎么称呼你呀？") 喵
大白饭("你好呀，" + 名字 + "！今天总共炫了 " + 喂大肥鱼(4) + " 碗饭！") 喵
```

<details>
<summary>📖 点我展开：Python / JS / 系统语言 → 哈基米速查对照表（完整词库见 docs/VOCABULARY.md）</summary>

| 分类 | 哈基米词 | 等价语义 | 含义 |
| :--- | :--- | :--- | :--- |
| ⭐ 高频 | **`哈基米`** | `let` / `var` | 声明变量（可选 `: 草莓` 等类型标注） |
| ⭐ 高频 | **`大肥鱼`** | `fn` / `def` | 定义函数（可选 `-> 草莓` 返回类型） |
| ⭐ 高频 | **`大白饭`** | `print` / `println` | 原生 `write(1, ...)` 打印输出 |
| ⭐ 高频 | **`曼波`** | `while` / `for` | 条件循环与 `曼波 项 在 列表` 遍历 |
| ⭐ 高频 | **`极其`** | `==` / `===` | 判断相等 |
| ⭐ 高频 | **`喵`** | `;` | 句尾卖萌结束符（`--严格猫德` 必填） |
| ⭐ 高频 | **`我去吃饭了`** / **`摸鱼`** / **`吃饱了`** | `return` / `continue` / `break` | 下班返回 / 跳过 / 跳出 |
| ⭐ 高频 | **`如果`** / **`阿西噶`** / **`满血`** / **`幻觉`** / **`空碗`** | `if` / `else` / `true` / `false` / `null` | 分支与真假空 |
| 🎭 低频 | **`南北绿豆`** / **`白嫖 ... 的 ...`** / **`开源菩萨`** | `import` / `from ... import` / `export` | 跨文件模块与宇宙标准库导入导出 |
| 🎭 低频 | **`反重力`** / **`压库乃鲁`** | `async` 或 `!` / `await` | 逻辑取反、反转列表与兼容异步修饰 |
| 🎭 低频 | **`哦鲸鲸`** / **`继承`** / **`本鲸`** / **`超类`** / **`新建`** | `class` / `extends` / `this` / `super` / `new` | 面向对象 |
| 🎭 低频 | **`豆包`** | `input()` / `readline` | 读取标准输入（EOF 优雅降级为 `"神秘路人"`） |
| 🎭 低频 | **`嗯用户`** / **`北美大豆包`** / **`已深度思考`** / **`哈气`** / **`彻底怒了`** | `try` / `catch` / `finally` / `throw` / `panic` | 原生栈展开滑跪式异常处理 |
| 🍓 底层 | **`草莓` / `浮点` / `字节` / `布尔` / `文字` / `闭源指针`** | `i64` / `f64` / `u8` / `bool` / `str` / `ptr` | OpenAI 梗可选静态类型（默认自动推断） |
| 🍓 底层 | **`奥特曼直连` / `闭源内存` / `查成分` / `套壳`** | `svc #0` / `mmap` / `typeof` / `instanceof` | 零-libc 原生系统调用、内存与运行时反射 |

</details>

---

## 🚀 真实原生性能赛跑（Benchmark）

<p align="center">
  <img src="assets/hakimi-bench.png" alt="哈基米与大肥鱼性能赛跑插画" width="100%" />
</p>

<p align="center">
  <img src="assets/hakimi-bench-chart.svg" alt="纯 .hkm 零依赖实时生成的哈基米风原生性能跑分图" width="100%" />
</p>

> Stage-2 自举编译器在 **`env PATH=/nonexistent`** 下直接产出**静态零-libc Linux AArch64 ELF-64 机器码**，对热点整数函数自动执行局部类型推断 + 寄存器分配 + 无分支 `csel`/`csinc` 生成。默认编译开启 100,000 步循环 / 2048 层递归 `🚨 吃429了` 防鱼灾保护；传入 `--无限额度` 关闭计步即可火力全开。
>
> 以下数据在 **Linux AArch64（Cortex-X925 大核绑核 CPU 15，warmup=2，7 次中位数，由纯 `.hkm` 跑分器 [`bench/跑分.hkm`](bench/跑分.hkm) 直调 `sched_setaffinity` + `clock_gettime` + `wait4` 实测，开启 `--无限额度`）** 下采集，全部 5 项基准校验和与历史同机 `clang -O3` 基线 **100% 逐字一致**。完整历史对比 JSON 见 [`bench/results_native.json`](bench/results_native.json)，一键纯原生复现：`env PATH=/nonexistent ./build/hakimi-stage2 运行 --无限额度 bench/跑分.hkm`。

| 基准任务 | 校验和（100% 一致） | 🐱 Hakimi 原生 ELF (`ms`) | 历史同机 C `clang -O3` (`ms`) | Hakimi / C | ELF 体积 |
| :--- | :---: | ---: | ---: | ---: | ---: |
| **`collatz(1..=1,000,000)`** | `131434424` | **76.082** | 74.037 | **1.03×** | 41,304 B |
| **`collatz(1..50,000)`** | `5025114` | **3.202** | 3.388 | **0.95×**（反超 C） | 41,208 B |
| **`primes(30,000)`** | `3245` | **1.192** | 1.327 | **0.90×**（反超 C） | 41,768 B |
| **`fib(30)`** | `832040` | **5.079** | 1.734 | 2.93× | 41,144 B |
| **`loop_sum(500,000)`** | `125000250000` | **0.598** | 0.331 | 1.81× | 41,176 B |

- **Blood 0.0.28 对标线（`collatz(1M)` = `128.10 ms`）**：Hakimi 原生 ELF 实测 **75~76 ms**，达到 **1.68~1.70× Blood 0.0.28** 速度，且静态零-libc 可执行体运行仅触发 6 页内核微缺页（`ru_minflt=6`）！
- **三阶段纯原生自举不动点实测**：
  - `bootstrap/hakimi-seed`（静态零-libc 原生自举种子）→ `build/hakimi-stage1` → `build/hakimi-stage2` → `build/hakimi-stage3`，全程在 **`env PATH=/nonexistent`** 下由纯 `.hkm` 验证程序 [`bootstrap/自举验证.hkm`](bootstrap/自举验证.hkm) 独立驱动。
  - `Seed == Stage-1 == Stage-2 == Stage-3` **逐字节完全一致**（**1,202,280 字节**，`SHA-256: 397949b7917d7ccde94a2130782a4eacc9ad605868e4327fc1914e5f0923ccc8`，内嵌全部 12 个 `stdlib/*.hkm`，可拷贝到源码树外独立运行）
  - `file`：`ELF 64-bit LSB executable, ARM aarch64, statically linked`
  - `ldd`：`not a dynamic executable`（零 libc、零动态库、零外部汇编器/链接器）

---

## 🎮 哈基米游乐场：4 款纯 `.hkm` 小游戏

<p align="center">
  <img src="assets/hakimi-games.png" alt="哈基米与大肥鱼小游戏游乐场插画" width="100%" />
</p>

以下 4 款小游戏 **100% 由纯哈基米代码编写**，全部 **0 error 通过 `--严格猫德`**，在 `env PATH=/nonexistent` 下直接由 Stage-2 编成静态零-libc ELF 开箱即玩！

| 小游戏 | 文件路径 | 玩法与热梗亮点 | 一键原生开玩命令 |
| :--- | :--- | :--- | :--- |
| ⚔️ **大肥鱼干饭大作战 RPG** | [`games/dafeiyu_battle.hkm`](games/dafeiyu_battle.hkm) | 回合制 Boss 战！投喂大白饭 / 曼波闪避 / 反重力必杀 / 赛博算命赌暴击，残血触发北美大豆包求饶与猫德评级！ | `./build/hakimi-stage2 运行 games/dafeiyu_battle.hkm` |
| 🎲 **猫德试炼：哈基米猜数字** | [`games/guess_number.hkm`](games/guess_number.hkm) | 7 次机会猜 1~100 神秘数字！大肥鱼毒舌锐评、乱输文字触发北美大豆包滑跪拦截，猜中颁发猫德学院毕业证！ | `./build/hakimi-stage2 运行 games/guess_number.hkm` |
| ⭕ **哈基米 vs 大肥鱼：井字棋** | [`games/tictactoe_hakimi.hkm`](games/tictactoe_hakimi.hkm) | 3×3 棋盘对战自带 **5 层战术思考**的蓝色大肥鱼 AI（能赢绝杀 → 堵连线 → 抢中心大白饭位 → 抽签抢四角）！ | `./build/hakimi-stage2 运行 games/tictactoe_hakimi.hkm` |
| 🌊 **赛博鱼塘：曼波生命游戏** | [`games/cyber_fishpond.hkm`](games/cyber_fishpond.hkm) | 零输入开箱即看！8×12 萌化版康威生命游戏，滑翔机 & 曼波闪烁体鱼群自动繁衍 6 代并播报消耗大白饭碗数！ | `./build/hakimi-stage2 运行 games/cyber_fishpond.hkm` |

---

## ✨ 一键「哈基米化」 & 六大宇宙标准库

### 1. 一键「哈基米化」 + 三后端统一单二进制
同一份静态零-libc 原生二进制 `build/hakimi-stage2` 内置 **原生 AArch64（默认）**、**JS (`--target js`)**、**Python 3 (`--target py`)** 三后端与零正则 **一键哈基米化**：
```bash
# 把普通 Python / JS 一键变成严格猫德 .hkm，再直接编成原生 ELF！
printf 'def add(a, b):\n    return a + b\nprint("ok", add(20, 22))\n' > /tmp/your_script.py
env PATH=/nonexistent ./build/hakimi-stage2 哈基米化 /tmp/your_script.py -o /tmp/output.hkm
env PATH=/nonexistent ./build/hakimi-stage2 编译 /tmp/output.hkm -o /tmp/output.elf
env PATH=/nonexistent /tmp/output.elf

# 也可导出独立可运行的 JS 或 Python 3 源码
env PATH=/nonexistent ./build/hakimi-stage2 编译 examples/hello.hkm --target js -o /tmp/hello.js
env PATH=/nonexistent ./build/hakimi-stage2 编译 examples/fibonacci_manbo.hkm --target py -o /tmp/fib.py
```

### 2. 6 大「哈基米 & 大肥鱼宇宙」纯原生标准库
全部由纯 `--严格猫德` `.hkm` 基于 Linux AArch64 系统调用写成，用 `南北绿豆 <模块名> 喵` 召唤：
- 🔮 **`赛博算命`**（`stdlib/赛博算命.hkm`：`抽签`、`圆周率`、`开方`、`绝对值`、`最大`、`最小`、`次方`，基于 `getrandom` 真随机）
- 🎓 **`猫德学院`**（`stdlib/猫德学院.hkm`：`替换`、`分割`、`拼接`、`包含`、`去空格`、`纯 .hkm 正则匹配`、`猫德校训`）
- 🍚 **`大肥鱼食堂`**（`stdlib/大肥鱼食堂.hkm`：纯 `.hkm` JSON 编解码 `转JSON`/`装碗`、`读JSON`/`开盖`、`所有键`、`所有值`、`深拷贝`/`再来一碗`）
- 🧰 **`哈基米工具箱`**（`stdlib/哈基米工具箱.hkm`：`现在时间`、`时间戳`、`去重`、`排序`、`类型`、`克隆`、`合并`）
- 🚀 **`反重力实验室`**（`stdlib/反重力实验室.hkm`：`统计字数`、`摘要`、`按行切分`、`查找行`、`颠倒乾坤`）
- 🎀 **`豆包小助手`**（`stdlib/豆包小助手.hkm`：`问候`、`彩虹屁`、`限制轮次`）

### 3. 搞笑报错小剧场 💥（9 大原味人设全保留）
- `🐱 [猫德学院]`：严格猫德模式下少写「喵」或词法/语法破戒，请去猫德学院进修五分钟！
- `🙇 [北美大豆包]`：*“对不起！您的代码写得极其有哲学深度、极其优雅，都是我的错，但变量 `x` 您定义完好像没用过呢~”*
- `🔥 [炼丹炸炉]`：试图除以 0，炼丹炉当场爆炸，Loss 变成 NaN 啦！
- `🚨 [吃 429 了]`：死循环或递归太深触发复读机鱼灾，大善人已拉闸！
- `🐟 [大肥鱼赛博幻觉]`：一本正经喊了根本不存在的变量或模块，本鲸找遍全屋也没见过！
- `😾 [圆头耄耋暴走]`：未捕获致命崩溃 / `彻底怒了` 暴走，哈气！！直接拔网线！
- 其余彩蛋人设：`🎀 [克娘拒绝文学]`、`🍚 [服务器繁忙]`、`😭 [哈基米抑郁了]`。

---

## 🛠️ 快速构建与一键全量验证

**彻底零外部工具链**——不需要 `gcc`、`clang`、`make`、`bash`、`node` 或 `python3`！在**仓库根目录**下，直接用自带的静态零-libc 原生种子 [`bootstrap/hakimi-seed`](bootstrap/hakimi-seed) 就能在 **`env PATH=/nonexistent`** 下完成三阶段自举、54/54 严格猫德审查、全量端到端测试与性能跑分；产物 `build/hakimi-stage2` 内嵌全部标准库源码，可直接拷贝到源码树外独立运行：

```bash
# 1. 一键纯 .hkm 三阶段自举不动点校验 + 54/54 严格猫德门禁 + 320 项原生测试 + 5 示例 + 4 游戏 + 全端到端对抗门禁（需在仓库根目录执行）
env PATH=/nonexistent ./bootstrap/hakimi-seed 运行 --无限额度 bootstrap/自举验证.hkm

# 2. 一键纯 .hkm 原生 AArch64 性能基准（加 -- --大香蕉 可由纯 .hkm 零依赖直出上方 SVG 跑分图！）
env PATH=/nonexistent ./build/hakimi-stage2 运行 --无限额度 bench/跑分.hkm
env PATH=/nonexistent ./build/hakimi-stage2 运行 --无限额度 bench/跑分.hkm -- --大香蕉 assets/hakimi-bench-chart.svg

# 3. 日常使用静态零-libc 原生编译器（零依赖，可拷贝到仓库外空 PATH 环境独立运行）
env PATH=/nonexistent ./build/hakimi-stage2 运行 examples/dafeiyu_ganfan.hkm
env PATH=/nonexistent ./build/hakimi-stage2 编译 examples/errors_showcase.hkm -o /tmp/showcase && /tmp/showcase
printf '奥特曼直连(94, 0, 0, 0, 0, 0, 0) 喵\n' > /tmp/bare.hkm
env PATH=/nonexistent ./build/hakimi-stage2 编译 --闭源底座 /tmp/bare.hkm -o /tmp/bare && /tmp/bare   # 极简 480B 零运行时 ELF
env PATH=/nonexistent ./build/hakimi-stage2 检查 --严格猫德 compiler/*.hkm stdlib/*.hkm tests/*.hkm
env PATH=/nonexistent ./build/hakimi-stage2 交互
```

---

## 📁 仓库地图（100% 纯 `.hkm` 源码，0 行 C / Shell / JS / Python）

| 目录 / 文件 | 说明 |
| :--- | :--- |
| [`compiler/`](compiler/) | **100% 纯 `.hkm` 原生自举编译器**（17 个模块：词法、语法、猫德检查、字节流、AArch64 编码器、ELF-64 输出、内嵌源码、原生分析与代码生成、JS/Python 独立后端、零正则哈基米化、原生 REPL、统一 CLI；全员 0 error 通过 `--严格猫德`） |
| [`stdlib/`](stdlib/) | **100% 纯 `.hkm` 零-libc Linux AArch64 运行时与 6 大宇宙标准库**（`系统调用.hkm`、`内存.hkm`、`诊断.hkm`、`动态值.hkm`、`运行时.hkm`、`标准库.hkm` 及 6 个静态可导入宇宙模块） |
| [`bootstrap/`](bootstrap/) | [`hakimi-seed`](bootstrap/hakimi-seed)（1.20 MB 静态零-libc AArch64 自举种子二进制）与纯 `.hkm` 全量验收器 [`自举验证.hkm`](bootstrap/自举验证.hkm) |
| [`tests/`](tests/) | **100% 纯 `.hkm` 原生测试套**（`核心语言测试.hkm` 50 项 + `原生底座测试.hkm` 53 项 + `前端测试.hkm` 217 项 = **320/320 全绿** + 跨文件 `模块夹具/`） |
| [`bench/`](bench/) | 纯 `.hkm` 绑核纳秒跑分器 [`跑分.hkm`](bench/跑分.hkm)、5 个纯 `.hkm` 基准源码 [`programs/hakimi/`](bench/programs/hakimi/) 与历史对照数据 [`results_native.json`](bench/results_native.json) |
| [`examples/`](examples/) | 5 个纯 `.hkm` 语法与报错剧场示例（全部原生编译运行通过） |
| [`games/`](games/) | 4 款 100% 纯 `.hkm` 可玩小游戏（全部原生编译运行通过） |
| [`docs/`](docs/) | [`NATIVE_SPEC.md`](docs/NATIVE_SPEC.md)（零-libc AArch64 原生契约）、[`VOCABULARY.md`](docs/VOCABULARY.md)（含 OpenAI 梗原生扩展词表）、[`DESIGN_DRAFT.md`](docs/DESIGN_DRAFT.md) |
| [`assets/`](assets/) | 哈基米立绘、主视觉横幅 / 性能赛跑 / 游戏游乐场高清配图 |
| [`editors/vscode-hakimi/`](editors/vscode-hakimi/) | VS Code `.hkm` 语法高亮插件 |

---

<p align="center">
  <strong>🐱 哈基米莫南北绿豆，阿西噶压库乃鲁！🐟</strong><br />
  <sub>大肥鱼：<em>“我去吃饭了，测完告诉我就行。”</em> 🍚</sub>
</p>
