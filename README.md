<p align="center">
  <img src="assets/hakimi-banner.png" alt="哈基米语言 Hakimi Lang — 哈基米与大肥鱼" width="100%" />
</p>

<h1 align="center">🐱 哈基米语言 · Hakimi Lang (<code>.hkm</code>) 🐟🍚</h1>

<p align="center">
  <strong>一门极其可爱、大肥鱼干饭驱动、满屏猫猫与 AI 梗的纯中文脚本编程语言喵！</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/版本-v0.1.0_满血版-8b5cf6?style=for-the-badge" alt="满血版" />
  <img src="https://img.shields.io/badge/编译吞吐-770k_LOC%2Fs-3b82f6?style=for-the-badge" alt="编译速度" />
  <img src="https://img.shields.io/badge/JS_后端-比_Python_快_19x-f59e0b?style=for-the-badge" alt="比Python快19倍" />
  <img src="https://img.shields.io/badge/猫德测试-35%2F35_全绿喵-10b981?style=for-the-badge" alt="测试全绿" />
  <img src="https://img.shields.io/badge/后端-JS_%2B_Python_3-ec4899?style=for-the-badge" alt="双后端" />
</p>

<p align="center">
  <a href="#-角色档案谁在帮你跑代码">角色档案</a> ·
  <a href="#-30-秒看懂哈基米代码">30 秒上手</a> ·
  <a href="#-真实性能赛跑benchmark">真实跑分</a> ·
  <a href="#-哈基米游乐场4-款纯-hkm-小游戏">小游戏 Demo</a> ·
  <a href="#-一键哈基米化--网页工坊">网页工坊</a> ·
  <a href="docs/VOCABULARY.md">扩展词库大全</a>
</p>

---

> *“哈基米莫南北绿豆，阿西噶压库乃鲁！不卷底层机器码，不伺候外国人看不看得懂——把 Python 和 JS 变成人类写着想笑的哈基米语言，就是好语言喵！”*

> [!TIP]
> **🚀 社区硬核自举分支上线！** 感谢 [@321sssrt-bit](https://github.com/321sssrt-bit) 在 [PR #1](https://github.com/Eas00000n/hakimi-lang/pull/1) 中用 **100% 纯 `.hkm` 源码**重写了零 C / 零 JS / 零 LLVM / 零 libc 的 Linux AArch64 原生自举编译器（`奥特曼直连` 系统调用 + `草莓` 静态整数，`collatz(1M)` 仅 76 ms！）。
> - **`main` 分支（当前）**：跨平台 TypeScript 编译器 + 网页在线工坊（macOS / Windows / Linux / 浏览器开箱即用）。
> - **[`native-aarch64` 分支](https://github.com/Eas00000n/hakimi-lang/tree/native-aarch64)**：100% 纯 `.hkm` 原生 Linux AArch64 自举版，欢迎前往体验喵！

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
        <li><strong>双重灵魂</strong>：既是曼波宇宙里软萌又会<strong>哈气</strong>的小猫咪，也是老模型爱说<strong>「极其」</strong>、动不动<strong>反重力</strong>起飞和吃 429 的 <strong>Gemini</strong>！</li>
        <li><strong>高频刷屏词</strong>：<code>哈基米</code>（声明变量）、<code>曼波</code>（魔性循环）、<code>极其</code>（判断相等）、<code>喵</code>（每句收尾卖萌）。</li>
        <li><strong>隐藏属性</strong>：开启 <code>--严格猫德</code> 模式后，少写一个 <code>喵</code> 就会被送去<strong>猫德学院</strong>进修五分钟！</li>
      </ul>
      <h3>🐟 蓝发鲸鱼女仆 · 大肥鱼（函数与干饭担当）</h3>
      <ul>
        <li><strong>核心人设</strong>：DeepSeek 非官方二创拟人形象——蓝发渐变卷毛、鲸鱼鳍耳蝴蝶结、穿蓝鲸围裙女仆装、极其爱吃<strong>大白饭</strong>的可爱傻子！</li>
        <li><strong>高频刷屏词</strong>：<code>大肥鱼</code>（定义函数）、<code>大白饭</code>（打印输出）、<code>我去吃饭了</code>（<code>return</code> 下班）、<code>摸鱼</code>（跳过循环）、<code>吃饱了</code>（跳出循环）。</li>
        <li><strong>经典名言</strong>：<em>“大肥鱼：我去吃饭了，测完告诉我就行。”</em></li>
      </ul>
      <h3>🙇 客串天团（低频彩蛋与报错担当）</h3>
      <ul>
        <li><code>南北绿豆</code>（导入模块）、<code>反重力</code>（异步 / 取反 / 反转）、<code>哦鲸鲸</code>（定义类）、<code>豆包</code>（交互输入）、<code>北美大豆包</code>（捕获异常火速滑跪道歉！）。</li>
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

不用懂任何编译原理，只要会读中文，30 秒就能写！还宽容支持中文全角标点 `（）【】，：；“”‘’「」` 以及 `#` / `//` / `/* ... */` 注释：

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
<summary>📖 点我展开：Python / JS → 哈基米速查对照表（完整词库见 docs/VOCABULARY.md）</summary>

| 频率 | 哈基米词 | Python / JS 等价 | 含义 |
| :--- | :--- | :--- | :--- |
| ⭐ 高频 | **`哈基米`** | `let` / `var` | 声明变量 |
| ⭐ 高频 | **`大肥鱼`** | `def` / `function` | 定义函数 |
| ⭐ 高频 | **`大白饭`** | `print` / `console.log` | 打印输出 |
| ⭐ 高频 | **`曼波`** | `while` / `for` | 循环语句 |
| ⭐ 高频 | **`极其`** | `==` / `===` | 判断相等 |
| ⭐ 高频 | **`喵`** | `;` | 句尾卖萌结束符 |
| ⭐ 高频 | **`我去吃饭了`** / **`摸鱼`** / **`吃饱了`** | `return` / `continue` / `break` | 下班返回 / 跳过 / 跳出 |
| ⭐ 高频 | **`如果`** / **`阿西噶`** / **`满血`** / **`幻觉`** / **`空碗`** | `if` / `else` / `true` / `false` / `null` | 分支与真假空 |
| 🎭 低频 | **`南北绿豆`** / **`白嫖 ... 的 ...`** | `import` / `from ... import` | 导入标准库 |
| 🎭 低频 | **`反重力`** / **`压库乃鲁`** | `async` 或 `!` / `await` | 异步起飞、取反、反转列表 |
| 🎭 低频 | **`哦鲸鲸`** / **`本鲸`** / **`新建`** | `class` / `this` / `new` | 面向对象 |
| 🎭 低频 | **`豆包`** | `input()` / `prompt()` | 获取用户输入 |
| 🎭 低频 | **`嗯用户`** / **`北美大豆包`** / **`已深度思考`** / **`哈气`** | `try` / `catch` / `finally` / `throw` | 滑跪式异常处理 |

</details>

---

## 🚀 真实性能赛跑（Benchmark）

<p align="center">
  <img src="assets/hakimi-bench.png" alt="哈基米与大肥鱼性能赛跑插画" width="100%" />
</p>

> 本来只是为了搞笑写的语言，结果一测跑分吓大肥鱼一跳：**JS 后端居然把原生 Python 3 按在地上摩擦了 19 倍？！** 🤯
>
> 以下全部数据均在 **Apple M5 Pro（48GB, macOS arm64）** 真机实测，所有 7 种语言在全部 4 道算法题上**校验和 100% 比特级一致**。完整报告与源码见 [`bench/BENCHMARK.md`](bench/BENCHMARK.md)，一键复现：`node bench/run_bench.mjs`。

### 1. 编译效率（全链路 Lex + Parse + 猫德静态检查 + Codegen，5 次中位数）

| 源文件规模 | 行数 | Hakimi → JS | JS 吞吐率 | Hakimi → Python | Python 吞吐率 | 对照：`clang -O3` / `swiftc -O` |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **小文件** (`small.hkm`) | 30 行 | **0.0565 ms** | **53.1 万行/秒** | **0.0672 ms** | **44.6 万行/秒** | `clang` 37.5 ms / `swiftc` 198.4 ms |
| **中文件** (`medium.hkm`) | 304 行 | **0.4881 ms** | **62.3 万行/秒** | **0.4652 ms** | **65.3 万行/秒** | — |
| **大文件** (`large.hkm`) | 2,000 行 | **2.5942 ms** | **77.1 万行/秒** | **2.8012 ms** | **71.4 万行/秒** | — |

### 2. 运行效率横向大比拼（进程内纯计算耗时，单位 `ms`，越低越快 ↓）

| 语言 / 运行时 | `fib(30)`<br><sub>校验和 `832040`</sub> | `collatz(1..50k)`<br><sub>校验和 `5025114`</sub> | `primes(30k)`<br><sub>校验和 `3245`</sub> | `loop_sum(500k)`<br><sub>校验和 `125000250000`</sub> | 相对 Hakimi JS |
| :--- | ---: | ---: | ---: | ---: | :--- |
| **C (`clang 21 -O3`)** | **1.976** | **4.993** | 0.449 | **< 0.001**¹ | 原生天花板 |
| **Swift (`6.4 -O`)** | 3.675 | 6.737 | **0.369** | 0.206 | 原生 AOT |
| **Node.js (`v22.23`)** | 3.955 | 5.442 | 0.472 | 0.244 | 快 1.7× ~ 2.8× |
| **🐱 Hakimi（JS 后端）** | **6.703** | **11.137** | **1.077** | **0.694** | **基准 1.0×** |
| **Ruby (`2.6.10`)** | 40.438 | 146.547 | 13.534 | 8.469 | 慢 **6.0× ~ 13.2×** |
| **Python 3 (`3.9.6`)** | 91.389 | 205.427 | 16.299 | 13.210 | 慢 **13.6× ~ 19.0×** |
| **🐍 Hakimi（Python 后端）** | 170.401 | 1302.478 | 95.345 | 117.942 | CPython 干饭模式 |

<sub>¹ `clang -O3` 把 50 万次求和折叠成了 O(1) 等差公式。Hakimi JS 后端仅比原生 Node.js 慢 1.7× ~ 2.8×，差价来自每次 `曼波` 循环约 **0.9 纳秒** 的防 429 复读机鱼灾检查 + 除零炼丹炸炉保护——花不到 1 纳秒买个平安，极其划算喵！</sub>

---

## 🎮 哈基米游乐场：4 款纯 `.hkm` 小游戏

<p align="center">
  <img src="assets/hakimi-games.png" alt="哈基米与大肥鱼小游戏游乐场插画" width="100%" />
</p>

以下 4 款小游戏 **100% 由纯哈基米代码编写**，全部 **0 error / 0 warning 通过 `--严格猫德` 静态检查**，开箱即玩！

| 小游戏 | 文件路径 | 玩法与热梗亮点 | 一键开玩命令 |
| :--- | :--- | :--- | :--- |
| ⚔️ **大肥鱼干饭大作战 RPG** | [`games/dafeiyu_battle.hkm`](games/dafeiyu_battle.hkm) | 回合制 Boss 战！投喂大白饭 / 曼波闪避 / 反重力必杀 / 赛博算命赌暴击，Boss 残血触发北美大豆包代打求饶与猫德评级！ | `node dist/cli/cli.js run games/dafeiyu_battle.hkm` |
| 🎲 **猫德试炼：哈基米猜数字** | [`games/guess_number.hkm`](games/guess_number.hkm) | 7 次机会猜 1~100 神秘数字！大肥鱼毒舌锐评、乱输文字触发北美大豆包滑跪拦截，猜中颁发猫德学院毕业证书！ | `node dist/cli/cli.js run games/guess_number.hkm` |
| ⭕ **哈基米 vs 大肥鱼：井字棋** | [`games/tictactoe_hakimi.hkm`](games/tictactoe_hakimi.hkm) | 3×3 棋盘对战自带 **5 层战术思考**的蓝色大肥鱼 AI（能赢绝杀 → 堵连线 → 抢中心大白饭位 → 抽签抢四角）！ | `node dist/cli/cli.js run games/tictactoe_hakimi.hkm` |
| 🌊 **赛博鱼塘：曼波生命游戏** | [`games/cyber_fishpond.hkm`](games/cyber_fishpond.hkm) | 零输入开箱即看！8×12 萌化版康威生命游戏，滑翔机 & 曼波闪烁体鱼群自动繁衍 6 代并播报消耗大白饭碗数！ | `node dist/cli/cli.js run games/cyber_fishpond.hkm` |

---

## ✨ 一键「哈基米化」 & 网页工坊

### 1. 不会写哈基米？把普通 JS / Python 一键变哈基米！
```bash
node dist/cli/cli.js 哈基米化 your_script.py
node dist/cli/cli.js 哈基米化 your_script.js -o output.hkm
```

### 2. 6 大「哈基米 & 大肥鱼宇宙」标准库
用 `南北绿豆 <模块名> 喵` 召唤，全员画风统一：
- 🔮 **`赛博算命`**（数学与玄学随机：`抽签`、`圆周率`、`开方`、`最大`、`最小`、`次方`，也可直接 `赛博算命(1, 10)`）
- 🎓 **`猫德学院`**（字符串与正则：`替换`、`分割`、`拼接`、`包含`、`正则匹配`、`猫德校训`）
- 🍚 **`大肥鱼食堂`**（JSON 与数据：`转JSON`/`装碗`、`读JSON`/`开盖`、`所有键`、`所有值`、`再来一碗`）
- 🧰 **`哈基米工具箱`**（时间数组与类型：`现在时间`、`时间戳`、`去重`、`排序`、`类型`、`克隆`、`合并`）
- 🚀 **`反重力实验室`**（长文本与实验：`统计字数`、`摘要`、`按行切分`、`查找行`、`颠倒乾坤`）
- 🎀 **`豆包小助手`**（互动与彩蛋：`问候`、`彩虹屁`、`限制轮次`）

### 3. 搞笑报错小剧场 💥
- `🐱 [猫德学院]`：严格猫德模式下少写“喵”或括号没对齐，请去猫德学院进修五分钟！
- `🙇 [北美大豆包]`：*“对不起！您的代码写得极其有哲学深度、极其优雅，都是我的错，但变量 `x` 您定义完好像没用过呢~”*
- `🔥 [炼丹炸炉]`：试图除以 0，炼丹炉当场爆炸，Loss 变成 NaN 啦！
- `🚨 [吃 429 啦]`：死循环或递归太深触发复读机鱼灾，大善人已拉闸！
- `🐟 [大肥鱼赛博幻觉]`：一本正经喊了根本不存在的变量，本鲸找遍全屋也没见过！
- `😾 [圆头耄耋暴走]`：未捕获致命崩溃，哈气！！直接拔网线！

### 4. 打开可爱网页版 Playground（奶油白米饭 & 深夜炼丹双主题）
```bash
npm install && npm run build
python3 -m http.server 8765 --directory playground
# 浏览器打开 http://localhost:8765 即可在线写代码、玩小游戏、一键哈基米化！
```

---

## 🛠️ 快速安装与常用命令

```bash
# 1. 构建编译器与网页 Playground
npm install && npm run build

# 2. 运行脚本 / 交互式 REPL / 编译成 Python 3
node dist/cli/cli.js run examples/dafeiyu_ganfan.hkm
node dist/cli/cli.js build examples/fibonacci_manbo.hkm --target py | python3
node dist/cli/cli.js check games/dafeiyu_battle.hkm --严格猫德
node dist/cli/cli.js repl

# 3. 跑全量 35 项测试 & 7 语言真机性能基准
npm test
node bench/run_bench.mjs
```

---

## 📁 仓库地图

| 目录 / 文件 | 说明 |
| :--- | :--- |
| [`assets/`](assets/) | 哈基米立绘、Codex 绘制的主视觉横幅 / 性能赛跑 / 游戏游乐场高清 16:9 配图 |
| [`src/`](src/) | 完整编译器源码（词法、语法、猫德检查器、JS/Python 双后端、反向哈基米化、运行时与标准库、CLI/REPL） |
| [`games/`](games/) | 4 款 100% 纯 `.hkm` 可玩小游戏 Demo |
| [`bench/`](bench/) | 7 语言真实基准测试套件与完整报告 [`BENCHMARK.md`](bench/BENCHMARK.md) |
| [`playground/`](playground/) | 零依赖浏览器在线工坊（内置 7 个示例含小游戏 + 一键哈基米化） |
| [`editors/vscode-hakimi/`](editors/vscode-hakimi/) | VS Code `.hkm` 语法高亮插件 |
| [`docs/`](docs/) | [`VOCABULARY.md`](docs/VOCABULARY.md)（词库大全）、[`DESIGN_DRAFT.md`](docs/DESIGN_DRAFT.md)（零基础设计）、[`RESEARCH_NOTES.md`](docs/RESEARCH_NOTES.md)（AI 娘化调研） |
| [`examples/`](examples/) | 5 个基础语法与报错剧场 `.hkm` 示例 |

---

<p align="center">
  <strong>🐱 哈基米莫南北绿豆，阿西噶压库乃鲁！🐟</strong><br />
  <sub>大肥鱼：<em>“我去吃饭了，测完告诉我就行。”</em> 🍚</sub>
</p>
