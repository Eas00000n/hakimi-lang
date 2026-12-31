# Hakimi Lang Native Self-Hosted Specification (`NATIVE_SPEC.md`)

> Unified single-binary, **100% pure `.hkm` / 0-C / 0-JS / 0-TS / 0-Shell / 0-Node / 0-LLVM / 0-libc** Linux AArch64 native compiler specification.
> Shared contract for `bootstrap/hakimi-seed` (prebuilt static zero-libc seed), `stdlib/` (pure `.hkm` runtime & 6 universe modules), `compiler/` (pure `.hkm` self-hosted compiler), and `tests/` / `bootstrap/` / `bench/`.

---

## 1. Design Priorities

1. **Preserve 100% Authentic Hakimi / DeepSeek / OpenAI Memes**:
   - All original Hakimi keywords, full-width Chinese punctuation, `--严格猫德` (Strict Cat Virtue) enforcement, all 9 error personas, all 6 stdlib universe modules, all 5 `examples/*.hkm`, and all 4 `games/*.hkm` run natively with zero Node/Python/libc.
   - New low-level & static-typing constructs use **OpenAI-meme naming** clearly distinguished from original Hakimi/DeepSeek memes.
2. **Native Performance**:
   - Unannotated integer hot loops (`collatz`, `fib`, `primes`, `loop_sum`) automatically infer `草莓` (`i64`) and emit unboxed AArch64 register code achieving **>= 1.0× Blood 0.0.28** (`collatz(1M) <= 128.10 ms`).
3. **True 3-Stage Zero-Libc Fixpoint**:
   - Under `env PATH=/nonexistent`: `bootstrap/hakimi-seed` -> `build/hakimi-stage1` -> `build/hakimi-stage2` -> `build/hakimi-stage3`, with byte-identical `Seed == Stage-1 == Stage-2 == Stage-3`.

---

## 2. Lexical Specification & `--严格猫德`

### 2.1 Comments & Whitespace
- Line comments: `# ...` and `// ...` until newline.
- Block comments: `/* ... */` (unterminated triggers `LEX_UNTERMINATED_COMMENT` under `🐱 猫德学院`).
- Whitespace: ASCII space/tab/VT/FF/CR/LF plus `\u00A0`, `\u3000`, `\uFEFF`.

### 2.2 Literals
- **Numbers**:
  - Decimal integers: `0`, `42`, `1000000` (optional `_` digit separator allowed: `1_000_000`).
  - Hexadecimal / binary integers (for low-level ELF / AArch64 encoding): `0xD2800000`, `0b1010`.
  - Floating-point: `3.14`, `0.01`, `1e-5`.
- **Strings**:
  - Quote pairs: `"..."`, `'...'`, `“...”`, `‘...’`, `「...」`.
  - Escapes: `\n`, `\t`, `\r`, `\\`, `\"`, `\'`, `\0`, `\xHH`, `\uHHHH`.
  - UTF-8 encoded internally; guaranteed NUL-terminated at `len` byte offset for zero-copy Linux syscalls.

### 2.3 Full-Width Chinese Punctuation & Operators
Full-width equivalents map identically to ASCII tokens:
- `（` -> `(`, `）` -> `)`, `【` -> `[`, `】` -> `]`, `，` -> `,`, `：` -> `:`, `；` -> `;`, `！` -> `!`.

Operators:
- Arithmetic: `+`, `-`, `*`, `/`, `%`
- Assignment: `=`, `+=`, `-=`, `*=`, `/=`, `%=`
- Comparison: `极其` (`==`), `==`, `!=`, `<`, `<=`, `>`, `>=`
- Logical: `并且` / `又极其` (`&&`), `或者` (`||`), `!` / `反重力` (unary negation/reverse)
- Bitwise (for native compiler & ELF encoding): `&`, `|`, `^`, `~`, `<<`, `>>`, `>>>`
- Arrows & access: `->` (return type annotation), `=>` (lambda), `.`, `:`, `,`, `;`
- Hakimi special operator: `干饭` (binary: array push if LHS is list; string concat if either side is string; addition if numeric).

### 2.4 Keywords

#### Original Hakimi / DeepSeek Keywords (100% Preserved)
| Category | Keywords | Semantics |
|---|---|---|
| Core | `哈基米` | Variable declaration (`let`/`var`) |
| Core | `大肥鱼` | Function / method declaration (`fn`) |
| Core | `曼波` | Loop: `曼波 (cond) { ... }` (`while`) or `曼波 x 在 iter { ... }` (`for-in`) |
| Core | `极其` | Strict equality (`===` / `==`) |
| Core | `喵` | Statement terminator (`;`), mandatory under `--严格猫德` |
| Control | `我去吃饭了` | `return [expr]` |
| Control | `如果` / `阿西噶` / `否则` | `if` / `else` (`阿西噶 如果` = `else if`) |
| Control | `在` | Iterator binder in `曼波 项 在 集合 { ... }` |
| Control | `摸鱼` / `吃饱了` | `continue` / `break` |
| Literals | `满血` / `幻觉` / `空碗` / `中间迷失` | `true` / `false` / `null` / `null` |
| Logic/Ops | `并且` / `又极其` / `或者` / `干饭` | `&&` / `&&` / `||` / push-or-concat-or-add |
| OOP | `哦鲸鲸` / `继承` / `本鲸` / `本喵` / `新建` | `class` / `extends` / `this` / `this` / `new` |
| Modules | `南北绿豆` / `白嫖` / `的` / `叫` / `开源菩萨` / `闭源` | `import` / `from-import` / `of` / `as` / `export` / `private` |
| Errors | `嗯用户` / `北美大豆包` / `已深度思考` / `哈气` / `彻底怒了` | `try` / `catch` / `finally` / `throw` / `panic` |
| Runtime | `反重力` / `压库乃鲁` / `画大饼` / `拔网线` / `外包` / `换个主题` | `async` or unary `!`/reverse / `await` / `todo` / `exit` / `spawn` / `reset` |

#### OpenAI-Meme Extension Keywords
| Keyword | Semantics |
|---|---|
| `查成分` | `typeof(expr)` — returns `"数字"`, `"文字"`, `"布尔"`, `"空碗"`, `"大肥鱼"`, `"列表"`, `"对象"`, `"闭源指针"` (or JS compat in `--target js`) |
| `套壳` | `expr 套壳 ClassName` (`instanceof` check) |
| `超类` | `super(...)` / `super.method(...)` inside subclass methods |

### 2.5 `--严格猫德` (Strict Cat Virtue) & Error Personas
Under `--严格猫德` (or `--strict-cat`):
- Every non-block statement (`哈基米`, assignment, expression statement, `我去吃饭了`, `摸鱼`, `吃饱了`, `南北绿豆`, `白嫖`, `哈气`, `彻底怒了`, `画大饼`, `拔网线`, `换个主题`) **MUST** end with `喵`. Missing `喵` is an **error** (`CAT001`, `🐱 猫德学院`); without `--严格猫德` it is a warning or allowed.
- Block statements (`如果`, `曼波`, `大肥鱼`, `哦鲸鲸`, `嗯用户`) do NOT require a trailing `喵`.
- All 9 error personas & icons MUST be preserved verbatim:
  1. `🐱` `猫德学院` — syntax / missing `喵` / strict cat virtue violations
  2. `🐟` `大肥鱼赛博幻觉` — undefined variable / missing module / missing file
  3. `🔥` `炼丹炸炉` — divide by zero (`RT001`), mod by zero (`RT002`), step 0 (`RT005`)
  4. `🚨` `吃429了` — loop step quota exceeded / stack overflow (`RT429`)
  5. `🎀` `克娘拒绝文学` — policy / forbidden operation refusal
  6. `🍚` `服务器繁忙` — rate limit / `豆包小助手.限制轮次` exceeded (`STD602`)
  7. `😾` `圆头耄耋暴走` — type error / `彻底怒了` fatal panic (`RT999`) / JSON parse failure (`STD301`)
  8. `🙇` `北美大豆包` — catch / apology / fallback notices
  9. `😭` `哈基米抑郁了` — empty/unreachable/depressed code warnings

---

## 3. Optional OpenAI-Meme Static Type System & Inference

Type annotations are **completely optional**. Unannotated `.hkm` scripts work out of the box.

### 3.1 Type Keywords (OpenAI Memes)
| Type Name | Native Type | Width / Representation | Description |
|---|---|---|---|
| `草莓` | `i64` | 64-bit signed integer | OpenAI Strawberry / o1 integer |
| `浮点` | `f64` | 64-bit IEEE-754 double | Floating-point number |
| `字节` | `u8` | 8-bit unsigned (zero-extended in regs) | Raw byte |
| `布尔` | `bool` | 64-bit `0` (`幻觉`) or `1` (`满血`) | Boolean |
| `文字` | `str` | 64-bit ptr to `HkmStr { len: i64, data: u8[] }` (NUL-terminated) | Immutable UTF-8 string |
| `闭源指针` | `ptr` | 64-bit raw address (`uint64_t`/`int64_t`) | Raw memory address (OpenAI closed-source pointer) |
| `空` | `void` | No value (`0` in register) | Void return type |
| `任意` | `HkmVal` | Tagged dynamic value (list, map, class instance, string, int, float, bool, null, closure) | Default dynamic type |

### 3.2 Annotation Syntax
```hakimi
# Typed variable declaration
哈基米 计数: 草莓 = 0 喵
哈基米 缓冲: 闭源指针 = 闭源内存(4096) 喵

# Typed function declaration (param types and -> return type are each optional)
开源菩萨 大肥鱼 加法(甲: 草莓, 乙: 草莓) -> 草莓 {
    我去吃饭了 甲 + 乙 喵
}

# Typed class fields (optional)
哦鲸鲸 字节缓冲 {
    哈基米 数据: 闭源指针 喵
    哈基米 长度: 草莓 喵
    哈基米 容量: 草莓 喵
}
```
Note: `:` is also used in object literals `{ 键: 值 }`; in parameter lists `(名: 类型, ...)` and `哈基米 名: 类型 = 初始值 喵`, the token after `:` is parsed as a type name (`草莓`/`浮点`/`字节`/`布尔`/`文字`/`闭源指针`/`空`/`任意`, or a class name).

### 3.3 Automatic Local Type Inference (Zero-Overhead Fast Path)
- If a variable or function has no explicit type annotations:
  - Integer literals (`0`, `1`, `50000`), integer arithmetic (`+`, `-`, `*`, `/`, `%`, bitwise), integer comparisons (`<`, `<=`, `>`, `>=`, `极其`, `!=`) on integer variables infer **`草莓` (`i64`)**.
  - A function whose parameters are only used in `草莓` operations and called with `草莓` arguments (or recursively with `草莓`) is specialized to **unboxed `i64` registers** (AArch64 `x0..x7`, `add`/`sub`/`mul`/`sdiv`/`msub`/`cmp`).
  - Division `/` on two `草莓` integers performs integer division (matching `collatz.hkm` where `n % 2 极其 0` then `n = n / 2` stays exact integer; for non-divisible dynamic values, dynamic `浮点` division or `降智(...)` applies). Division by literal/runtime `0` checks and raises `🔥 炼丹炸炉` (`RT001`) unless statically proven non-zero (e.g. `/ 2`).
  - Variables initialized to `[]`, `{}`, `新建 ...`, string concatenation with mixed types, or heterogeneous assignments infer **`任意` (`HkmVal`)** and seamlessly bridge with unboxed `草莓`/`文字`/`布尔` values via automatic boxing/unboxing at boundaries.

---

## 4. OpenAI-Meme Low-Level Native Intrinsics

These intrinsics are recognized natively by `compiler/` (and compiled identically across `bootstrap/hakimi-seed` and every self-hosted stage).

### 4.1 Direct Linux AArch64 Syscall (`svc #0`)
- `奥特曼直连(号: 草莓, 参0?: 草莓, 参1?: 草莓, 参2?: 草莓, 参3?: 草莓, 参4?: 草莓, 参5?: 草莓) -> 草莓`
  - Invokes Linux AArch64 `svc #0` with `x8 = 号`, `x0..x5 = 参0..参5` (omitted trailing arguments default to `0`).
  - Returns raw `x0` as signed `草莓` (`i64`). Negative values in `[-4095, -1]` indicate `-errno`.

### 4.2 Raw Memory & Pointer Intrinsics
| Intrinsic | Signature | Semantics |
|---|---|---|
| `闭源内存` | `(字节数: 草莓) -> 闭源指针` | Allocates `字节数` bytes of zeroed RW memory (via anonymous `mmap` or internal bump arena; returns `0` on failure). |
| `读字节` | `(地址: 闭源指针, 偏移?: 草莓) -> 草莓` | Loads unsigned byte `*(u8*)(地址 + 偏移)` zero-extended to `i64` (`0..255`). Default `偏移 = 0`. |
| `写字节` | `(地址: 闭源指针, 偏移: 草莓, 值: 草莓) -> 空` | Stores `(u8)值` to `*(u8*)(地址 + 偏移)`. (2-arg form `写字节(地址, 值)` uses `偏移 = 0`.) |
| `读32` | `(地址: 闭源指针, 偏移?: 草莓) -> 草莓` | Loads unsigned 32-bit little-endian integer zero-extended to `i64`. |
| `写32` | `(地址: 闭源指针, 偏移: 草莓, 值: 草莓) -> 空` | Stores low 32 bits little-endian at `地址 + 偏移`. |
| `读整数` | `(地址: 闭源指针, 偏移?: 草莓) -> 草莓` | Loads signed 64-bit little-endian integer `*(i64*)(地址 + 偏移)`. Default `偏移 = 0`. |
| `写整数` | `(地址: 闭源指针, 偏移: 草莓, 值: 草莓) -> 空` | Stores 64-bit little-endian `值` at `地址 + 偏移`. (2-arg form uses `偏移 = 0`.) |
| `复制内存` | `(目标: 闭源指针, 源: 闭源指针, 字节数: 草莓) -> 空` | Copies `字节数` bytes from `源` to `目标` (overlap-safe byte copy). |
| `取地址` | `(值) -> 闭源指针` | For `文字`: returns raw pointer to its NUL-terminated UTF-8 byte data. For `闭源指针`/`草莓`: returns the address value directly. |
| `文字字节长` | `(串: 文字) -> 草莓` | Returns exact UTF-8 byte length of `串` (O(1) from string header). |
| `从内存造文字` | `(地址: 闭源指针, 字节长: 草莓) -> 文字` | Allocates a new `文字` containing a NUL-terminated copy of `[地址 .. 地址 + 字节长)`. |
| `无符号大于` | `(甲: 草莓, 乙: 草莓) -> 布尔` | Unsigned 64-bit `((uint64_t)甲 > (uint64_t)乙)` — e.g., `无符号大于(r, -4096)` for `mmap` error check. |
| `无符号右移` | `(甲: 草莓, 位: 草莓) -> 草莓` | Logical right shift `((uint64_t)甲 >> (位 & 63))` (also available as `>>>`). |

### 4.3 Process Entrypoint Arguments (`argc` / `argv`)
| Intrinsic | Signature | Semantics |
|---|---|---|
| `启动参数个数` | `() -> 草莓` | Returns `argc` (total count including `argv[0]`). |
| `启动参数` | `(索引: 草莓) -> 文字` | Returns `argv[索引]` as `文字`, or `""` if `索引 < 0` or `索引 >= argc`. |

### 4.4 Canonical Linux AArch64 Syscall Numbers (Reference)
| Name | Syscall # (`x8`) | Args (`x0..x5`) |
|---|---|---|
| `getcwd` | `17` | `buf, size` |
| `ioctl` | `29` | `fd, req, arg` |
| `mkdirat` | `34` | `dirfd(-100), pathname, mode` |
| `unlinkat` | `35` | `dirfd(-100), pathname, flags` |
| `faccessat` | `48` | `dirfd(-100), pathname, mode, flags` |
| `fchmod` | `52` | `fd, mode` |
| `fchmodat` | `53` | `dirfd(-100), pathname, mode, flags` |
| `openat` | `56` | `dirfd(-100), pathname, flags, mode` (`O_RDONLY=0`, `O_WRONLY|O_CREAT|O_TRUNC=577` (`0x241`), `mode=0644/0755`) |
| `close` | `57` | `fd` |
| `read` | `63` | `fd, buf, count` |
| `write` | `64` | `fd, buf, count` |
| `fstat` | `80` | `fd, statbuf` (`st_size` at offset `48` on Linux AArch64!) |
| `exit` | `93` | `status` |
| `exit_group` | `94` | `status` |
| `nanosleep` | `101` | `req_timespec, rem_timespec` |
| `clock_gettime` | `113` | `clk_id(1=MONOTONIC, 0=REALTIME), tp` |
| `getpid` | `172` | — |
| `munmap` | `215` | `addr, length` |
| `clone` | `220` | `flags, stack, ptid, tls, ctid` |
| `execve` | `221` | `filename, argv, envp` |
| `mmap` | `222` | `addr(0), len, prot(3=RW), flags(34=PRIVATE|ANON), fd(-1), off(0)` |
| `wait4` | `260` | `pid, wstatus, options, rusage` |
| `getrandom` | `278` | `buf, buflen, flags(0)` |

---

## 5. Multi-File Modules & Imports

### 5.1 Export
Prefix any top-level `哈基米`, `大肥鱼`, or `哦鲸鲸` with `开源菩萨`:
```hakimi
开源菩萨 哈基米 常量 = 42 喵
开源菩萨 大肥鱼 工具函数(x: 草莓) -> 草莓 { 我去吃饭了 x + 1 喵 }
开源菩萨 哦鲸鲸 节点 { ... }
```

### 5.2 Module Import Forms
1. **Built-in Universe Module** (bare identifier, no quotes):
   ```hakimi
   南北绿豆 赛博算命 喵
   南北绿豆 猫德学院 叫 猫院 喵
   ```
   Binds one of the 6 Hakimi stdlib universe modules (`赛博算命`, `猫德学院`, `大肥鱼食堂`, `哈基米工具箱`, `反重力实验室`, `豆包小助手`).
2. **File Module Namespace Import** (string path):
   ```hakimi
   南北绿豆 "./词法定义.hkm" 叫 词定 喵
   南北绿豆 "../stdlib/系统调用.hkm" 喵   # default alias = filename stem "系统调用"
   ```
   Access exports as `词定.词法类型`, `系统调用.写文件(...)`, etc.
3. **File Named Import (`白嫖`)**:
   ```hakimi
   白嫖 "./词法定义.hkm" 的 词法类型, 关键词表 喵
   白嫖 "../stdlib/内存.hkm" 的 分配 叫 内存分配, 字节缓冲 喵
   ```
   Imports specific `开源菩萨` symbols directly into the importing file's top-level scope.

### 5.3 Resolution & Initialization Order
- File paths in `南北绿豆` / `白嫖` are resolved relative to the directory of the importing `.hkm` file.
- Each canonical file path is parsed and initialized **at most once** (DFS post-order: dependencies initialize before importers).
- Top-level statements in the entry `.hkm` file execute after all imported modules initialize.

---

## 6. Builtins & 6 Stdlib Universe Modules Contract

### 6.1 Always-Available Builtins
Every `.hkm` program can call these without importing:
- `大白饭(a, b, ...)` — formats values space-separated and prints with trailing `\n` to stdout (`满血`/`幻觉`/`空碗`, strings raw, numbers decimal, lists `[a, b]`, maps `{ k: v }`).
- `豆包(提示?) -> 文字` — prints prompt (if TTY), reads a line from stdin; if EOF/non-TTY empty, prints fallback notice and returns `"神秘路人"`.
- `胖宝宝(值) -> 草莓` — UTF-8 codepoint length for `文字`, element count for list, key count for map/object, `0` for `空碗`.
- `大狗叫(a, b, ...) -> 文字` — joins formatted args with space, uppercases ASCII, appends `"！！！"`, prints and returns it.
- `DeepSleep(秒数)` — sleeps `clamp(秒数, 0, 10)` seconds via `nanosleep` (syscall 101).
- `打窝(列表, 项) -> 列表` — appends `项` to `列表` in place and returns `列表`.
- `蒸馏(列表, 函, 映射函?) -> 列表` — filters and/or maps `列表` (if `函` returns all booleans -> filter; if `映射函` given -> filter then map; otherwise map).
- `降智(值) -> 草莓` — truncates number / numeric string to integer (`i64`).
- `赛博算命(甲?, 乙?)` — random float `[0,1)`, random int `[甲, 乙]` inclusive, random `[0, 甲)`, or random element from list/string (seeded from `getrandom` syscall 278 / `clock_gettime`).
- `范围(起, 终?, 步?) -> 列表` — integer range list; raises `🔥 炼丹炸炉` (`RT005`) if step is 0.
- `数字(值)` — parses string to integer/float (`草莓`/`浮点`).
- `文字(值) -> 文字` — converts any value to its Hakimi formatted string.

### 6.2 Six Stdlib Universe Modules (`南北绿豆 <模块名> 喵`)
1. `赛博算命`: `抽签`, `算一卦`, `赛博算命`, `圆周率`, `开方`, `绝对值`, `向下取整`, `向上取整`, `四舍五入`, `最大`, `最小`, `次方` (also directly callable as `赛博算命(...)`).
2. `猫德学院`: `替换`, `分割`, `拼接`, `包含`, `去空格`, `变大写`, `变小写`, `正则匹配`, `猫德校训`.
3. `大肥鱼食堂`: `转JSON`, `装碗`, `读JSON`, `开盖`, `所有键`, `所有值`, `深拷贝`, `再来一碗`.
4. `哈基米工具箱`: `现在时间`, `时间戳`, `格式化日期`, `去重`, `排序`, `类型`, `克隆`, `合并`.
5. `反重力实验室`: `统计字数`, `摘要`, `按行切分`, `查找行`, `颠倒乾坤`.
6. `豆包小助手`: `问候`, `彩虹屁`, `限制轮次`.

### 6.3 String / List / Map Member Helpers (Native & Script Parity)
To keep both scripts and compiler `.hkm` ergonomic:
- String: `.length` (or `文字字节长`/`胖宝宝`), `.slice(start, end?)`, `.includes(sub)`, `.startsWith(pre)`, `.endsWith(suf)`, `.indexOf(sub)`, `.split(sep)`, `.trim()`, `.push` N/A, `s[i]` (byte or char access).
- List (`[]`): `.length`, `.push(x)` (or `list 干饭 x`), `.pop()`, `.slice(start, end?)`, `.join(sep)`, `.includes(x)`, `.concat(other)`, `.reverse()`, `list[i]`, `list[i] = v`.
- Map / Object (`{}`): `obj.key`, `obj[key]`, `obj[key] = val`, `obj.has(k)` / `obj.get(k)` / `obj.set(k, v)`.

---

## 7. Unified CLI Contract (`hakimi`)

Single static zero-libc Linux AArch64 ELF-64 binary (`build/hakimi-stage2` / `build/hakimi`):

```
hakimi <文件.hkm> [--严格猫德] [--无限额度]             # 快捷运行 (native compile & exec or JIT-free temp exec)
hakimi 运行|run <文件.hkm> [--严格猫德] [--无限额度]    # 编译并在原生环境运行 .hkm
hakimi 编译|build <文件.hkm> [选项]                     # 默认 --target native
    --target|-t|--目标 native|js|py                     # 输出目标（默认 native）
    -o|--out|--输出 <路径>                              # 输出文件路径（native 默认 ./a.out；js/py 省略则输出 stdout）
    --严格猫德|--strict-cat                             # 启用严格猫德检查
hakimi 检查|check <文件.hkm...> [--严格猫德]            # 词法、语法、猫德静态检查（不生成产物）
hakimi 哈基米化|hakimify <文件.js|.py> [-o <输出.hkm>]  # JS / Python -> 严格猫德 .hkm 逆向转换
hakimi 交互|repl [--严格猫德]                           # 原生交互终端 REPL
hakimi 自举编译 [输出二进制路径]                        # 纯原生自举编译 compiler/命令行.hkm -> 静态零-libc ELF-64
hakimi --help | -h                                      # 帮助信息
hakimi --version | -v                                   # 版本信息 (v1.0.0-native)
```

Exit codes: `0` on success, non-zero (`1` or `拔网线(code)`) on compile/check/runtime error.

---

## 8. Native Linux AArch64 ELF-64 ABI

- **Format**: ELF-64 little-endian, `e_type = ET_EXEC (2)`, `e_machine = EM_AARCH64 (183)`, static executable (NO `PT_INTERP`, NO `PT_DYNAMIC`, `ldd` reports `not a dynamic executable`).
- **Memory layout**:
  - `LOAD_BASE = 0x400000` (4 KiB aligned).
  - Segment 1 (`PT_LOAD`, `PF_R | PF_X`): ELF header + Program headers + `_start` + compiled machine code + read-only data (strings, constants).
  - Segment 2 (`PT_LOAD`, `PF_R | PF_W`, optional or `.bss` via `p_memsz > p_filesz`): writable globals (`_hkm_argc`, `_hkm_argv`, bump heap pointer/end, module globals, exception handler stack).
- **`_start` sequence**:
  1. Read `argc = *(uint64_t*)sp`, `argv = sp + 8`.
  2. Store into global `_hkm_argc` and `_hkm_argv`.
  3. Align `sp` downward to 16-byte boundary (`and sp, sp, #-16`).
  4. `bl _hkm_main` (returns exit code in `x0`, default `0`).
  5. `mov x8, #94` (`SYS_exit_group`); `svc #0`.
- **Calling Convention**: Standard AAPCS64 (`x0..x7` args, `x0` return, `x19..x28` callee-saved, `x29` FP, `x30` LR, 16-byte aligned SP at call sites).
- **Zero external tools**: Stage-1/Stage-2/Stage-3 emit ELF-64 bytes directly in memory and write them via `openat` + `write` + `fchmod(fd, 0755)` + `close`, succeeding under `env PATH=/nonexistent`.

---

## 9. Bootstrap Chain & Verification Contract

Run from the repository root (create `build/` first if invoking `自举编译` manually, or let `bootstrap/自举验证.hkm` create it automatically):

```
[Prep   ] mkdir -p build
[Seed   ] bootstrap/hakimi-seed  (prebuilt static zero-libc AArch64 ELF-64)
[Stage-1] env PATH=/nonexistent ./bootstrap/hakimi-seed 自举编译 build/hakimi-stage1
[Stage-2] env PATH=/nonexistent ./build/hakimi-stage1 自举编译 build/hakimi-stage2
[Stage-3] env PATH=/nonexistent ./build/hakimi-stage2 自举编译 build/hakimi-stage3
[Verify ] Seed == Stage-1 == Stage-2 == Stage-3  (byte-identical fixpoint via bootstrap/自举验证.hkm!)
```

---

## 10. Concrete Binary ABI, Tagged Value Layout & Runtime Hook Contract

*(Pinned contract shared 1:1 by `bootstrap/hakimi-seed`, `stdlib/*.hkm`, and `compiler/*.hkm` native AArch64 backend.)*

### 10.1 Tagged Value (`任意` / `HkmVal`) 64-Bit Representation
Unboxed locals/params/returns (`草莓`, `字节`, `布尔`, `闭源指针`, and inferred-int functions) stay **unboxed** in 64-bit registers (`x0..x7`).
Dynamic `任意` values use a uniform 64-bit tagged word:

| Bit Pattern | Meaning | Decode / Layout |
|---|---|---|
| `(v & 1) == 1` | **Small 63-bit signed int** (`草莓`) | `n = v >> 1` (arithmetic right shift); encode `v = (n << 1) | 1` |
| `v == 0` | `空碗` (`null` / `undefined`) | Immediate constant `0` |
| `v == 2` | `幻觉` (`false`) | Immediate constant `2` |
| `v == 4` | `满血` (`true`) | Immediate constant `4` |
| `v >= 0x1000` (8-byte aligned, low 3 bits `000`) | **Heap / `.rodata` Object Pointer** | First 8 bytes = `kind (i64)` tag (see below) |

#### Heap / `.rodata` Object Layouts (All 8-byte aligned)
- **`kind == 1` (`文字` / `HkmStr`)**:
  - `[+0]`: `i64 kind = 1`
  - `[+8]`: `i64 byte_len`
  - `[+16 .. +16+byte_len]`: UTF-8 bytes followed by `\0` (NUL-terminated)
  - **Zero-cost unification**: Typed `文字` and boxed string `任意` have the **exact same 64-bit pointer**. `取地址(s)` returns `s + 16`; `文字字节长(s)` returns `*(i64*)(s + 8)`.
- **`kind == 2` (`浮点` / `HkmFloat`)**:
  - `[+0]`: `i64 kind = 2`
  - `[+8]`: `f64 bits` (IEEE-754 64-bit double)
- **`kind == 3` (`列表` / `HkmList`)**:
  - `[+0]`: `i64 kind = 3`
  - `[+8]`: `i64 len`
  - `[+16]`: `i64 cap`
  - `[+24]`: `闭源指针 data` (`HkmVal[cap]`)
- **`kind == 4` (`对象` / `HkmObj` — maps & `哦鲸鲸` class instances)**:
  - `[+0]`: `i64 kind = 4`
  - `[+8]`: `i64 count`
  - `[+16]`: `i64 cap`
  - `[+24]`: `闭源指针 entries` (array of 16-byte `{ 文字 key, 任意 val }` pairs)
  - `[+32]`: `文字 class_name` (`0` for plain `{}` map, class name `HkmStr*` for `哦鲸鲸` instance)
- **`kind == 5` (`大肥鱼` / `HkmFn` function reference)**:
  - `[+0]`: `i64 kind = 5`
  - `[+8]`: `闭源指针 fn_addr`
  - `[+16]`: `文字 name`
  - `[+24]`: `闭源指针 env` (`0` for non-capturing functions)
- **`kind == 6` (`错误` / `HkmErr`)**:
  - `[+0]`: `i64 kind = 6`
  - `[+8]`: `文字 message`
  - `[+16]`: `文字 persona`
  - `[+24]`: `文字 code`
- **`kind == 7` (`64位整数` / `HkmInt64`)** (for full 64-bit `草莓` values outside 63-bit immediate range):
  - `[+0]`: `i64 kind = 7`
  - `[+8]`: `i64 val` (full 64-bit signed integer, e.g. `INT64_MAX` / `INT64_MIN`)

### 10.2 Bitwise Operators & Division Semantics
- **Bitwise operators** (first-class operators in the native AArch64 compiler): `&`, `|`, `^`, `~`, `<<`, `>>` (arithmetic), `>>>` (logical, also `无符号右移(x, n)`).
- **Division `/` and `%`**:
  - Unboxed `草莓`: signed 64-bit integer `/` and `%` (runtime 0-check unless statically non-zero constant, throwing `🔥 炼丹炸炉 RT001`/`RT002`).
  - Dynamic `任意`: `运行时_除(a, b)` checks `b == 0` -> throws `RT001`; if both ints and `a % b == 0` -> returns int `任意`, else returns `浮点` `任意` (exact JS-compatible semantics for `降智((lo + hi) / 2)` and `hp * 0.7`).

### 10.3 Named Dynamic Runtime Hooks (Shared by `stdlib/动态值.hkm` & Native Backend)
All hooks follow AAPCS64 (`x0..x7`, return `x0`):
- `运行时_装箱整数(n: 草莓) -> 任意` / `运行时_拆箱整数(v: 任意) -> 草莓`
- `运行时_装箱布尔(b: 布尔) -> 任意` / `运行时_真值(v: 任意) -> 布尔`
- `运行时_加(a: 任意, b: 任意) -> 任意` (numeric add or string concat if either side is `文字`)
- `运行时_减(a: 任意, b: 任意) -> 任意`
- `运行时_乘(a: 任意, b: 任意) -> 任意`
- `运行时_除(a: 任意, b: 任意) -> 任意`
- `运行时_取余(a: 任意, b: 任意) -> 任意`
- `运行时_比较(a: 任意, b: 任意) -> 草莓` (`-1`, `0`, `1`)
- `运行时_相等(a: 任意, b: 任意) -> 布尔`
- `运行时_干饭(a: 任意, b: 任意) -> 任意`
- `运行时_反重力(a: 任意) -> 任意`
- `运行时_新列表(初容: 草莓) -> 任意`
- `运行时_列表推入(列: 任意, 项: 任意) -> 任意`
- `运行时_新对象(类名: 文字) -> 任意`
- `运行时_取下标(容器: 任意, 键: 任意) -> 任意`
- `运行时_设下标(容器: 任意, 键: 任意, 值: 任意) -> 空`
- `运行时_取成员(对象: 任意, 名: 文字) -> 任意`
- `运行时_设成员(对象: 任意, 名: 文字, 值: 任意) -> 空`
- `运行时_转文字(v: 任意) -> 文字`
- `运行时_字符串拼接(a: 文字, b: 文字) -> 文字`
- `运行时_查成分(v: 任意) -> 文字`
- `运行时_套壳(v: 任意, 类名: 文字) -> 布尔`
- `运行时_抛异常(值: 任意) -> 空`
- `运行时_彻底怒了(消息: 任意) -> 空`

### 10.4 Exception Unwinding ABI (`嗯用户` / `北美大豆包` / `已深度思考` / `哈气`)
- **Native AArch64**: Linked 128-byte exception frame stack headed by global pointer `_hkm_exc_head`:
  - Frame layout: `[+0] prev_frame`, `[+8..+80] x19..x28`, `[+88] x29(fp)`, `[+96] x30(lr)`, `[+104] sp`, `[+112] handler_pc`.
  - `运行时_抛异常(val)` writes `val` to `_hkm_last_exc`, pops `_hkm_exc_head`, restores `x19..x29` and `sp`, and jumps via `br handler_pc`. If `_hkm_exc_head == 0`, writes formatted error message to stderr (`fd=2`) and invokes `exit_group(1)`.

### 10.5 Globals, Classes & Closures Guidance for Self-Hosting
- Top-level `哈基米` declarations are true mutable module-level globals (RW `.bss`/`.data` slots in native AArch64 ELF).
- `哦鲸鲸` classes with `初始化` + methods + `本鲸` + `继承`/`超类` are supported in the native AArch64 backend.
- **Self-hosting rule**: `compiler/*.hkm` and `stdlib/*.hkm` should avoid capturing outer local variables in nested `大肥鱼` closures — use top-level `大肥鱼` functions, `哦鲸鲸` state objects, or module-level `哈基米` globals instead. Non-capturing lambdas `(x) => expr` are supported.

### 10.6 Compiler File-IO & Buffer API (`stdlib/系统调用.hkm` & `stdlib/内存.hkm`)
- `stdlib/系统调用.hkm` exports: `读文件(路径: 文字) -> 文字`, `写文件(路径: 文字, 数据: 闭源指针, 长度: 草莓, 权限: 草莓) -> 草莓` (`0755 = 493`, `0644 = 420`), `写文本文件(路径: 文字, 内容: 文字) -> 草莓`, `文件存在(路径: 文字) -> 布尔`, `写标准输出(文本: 文字)`, `写标准错误(文本: 文字)`, `读标准输入一行() -> 文字`, `退出进程(码: 草莓)`, `取纳秒时间() -> 草莓`, `取随机字节(缓冲: 闭源指针, 长度: 草莓) -> 草莓`, `休眠毫秒(毫秒: 草莓)`, `创建目录(路径: 文字) -> 草莓`, `设文件权限(路径: 文字, 权限: 草莓) -> 草莓`.
- `stdlib/内存.hkm` exports: `分配(字节数: 草莓) -> 闭源指针`, `字节缓冲` (class/helpers for growable byte buffer: `推字节`, `推32`, `推64`, `推文字`, `数据指针`, `长度`), `整数转文字(n: 草莓) -> 文字`, `文字转整数(s: 文字) -> 草莓`.
