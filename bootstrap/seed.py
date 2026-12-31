#!/usr/bin/env python3
"""
哈基米语言 (Hakimi Lang) 单文件零依赖可读引导器 (bootstrap/seed.py)

用途：
  不依赖任何预编译二进制种子（bootstrap/hakimi-seed）、不依赖 C/LLVM/Node.js，
  仅凭标准 Python 3 直接读取并执行仓库内可读源码 compiler/*.hkm，从零重建原生编译器
  Stage-1（支持 Linux ARM64 ELF-64 / macOS ARM64 自签名 Mach-O / Windows x86-64 PE32+），
  随后由 Stage-1 原地自举验证 Stage-1 == Stage-2 == Stage-3 逐字节不动点，彻底消除二进制信任链顾虑。

示例：
  python3 bootstrap/seed.py 自举编译 build/hakimi-stage1
  python3 bootstrap/seed.py 自举编译 build/hakimi-macos --target macos-arm64
  python3 bootstrap/seed.py 自举编译 build/hakimi-win64.exe --target windows-x64
"""

from __future__ import annotations

import math
import os
import platform
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

# =========================================================================
# 1. 虚拟平面内存（供 字节流.hkm / 编码器.hkm / ELF输出 / MachO输出 / PE输出 使用）
# =========================================================================

class VirtualMem:
    def __init__(self) -> None:
        self.base = 0x10000000
        self.buf = bytearray(8 * 1024 * 1024)
        self.top = 16
        self.str_cache: dict[str, int] = {}

    def _ensure(self, end_off: int) -> None:
        if end_off <= len(self.buf):
            return
        new_len = len(self.buf)
        while new_len < end_off:
            new_len *= 2
        self.buf.extend(b"\x00" * (new_len - len(self.buf)))

    def alloc(self, size: int) -> int:
        size = int(size)
        if size <= 0:
            return 0
        aligned = (size + 15) & ~15
        off = self.top
        self.top += aligned
        self._ensure(self.top)
        return self.base + off

    def addr_of_str(self, s: Any) -> int:
        if isinstance(s, int):
            return s
        if not isinstance(s, str):
            s = _hkm_str(s)
        cached = self.str_cache.get(s)
        if cached is not None:
            return cached
        raw = s.encode("utf-8")
        # 保留 16 字节 HkmStr 头以便 (ptr - 16) 等底层操作也能成立
        hdr = self.alloc(16 + len(raw) + 1)
        off = hdr - self.base
        struct.pack_into("<qq", self.buf, off, 1, len(raw))
        self.buf[off + 16 : off + 16 + len(raw)] = raw
        self.buf[off + 16 + len(raw)] = 0
        data_ptr = hdr + 16
        self.str_cache[s] = data_ptr
        return data_ptr

    def read_u8(self, ptr: int, off: int = 0) -> int:
        return self.buf[ptr + off - self.base]

    def write_u8(self, ptr: int, off: int, val: int) -> None:
        self.buf[ptr + off - self.base] = int(val) & 0xFF

    def read_u32(self, ptr: int, off: int = 0) -> int:
        return struct.unpack_from("<I", self.buf, ptr + off - self.base)[0]

    def write_u32(self, ptr: int, off: int, val: int) -> None:
        struct.pack_into("<I", self.buf, ptr + off - self.base, int(val) & 0xFFFFFFFF)

    def read_i64(self, ptr: int, off: int = 0) -> int:
        return struct.unpack_from("<q", self.buf, ptr + off - self.base)[0]

    def write_i64(self, ptr: int, off: int, val: int) -> None:
        struct.pack_into("<Q", self.buf, ptr + off - self.base, int(val) & 0xFFFFFFFFFFFFFFFF)

    def memcpy(self, dst: int, src: int, n: int) -> None:
        n = int(n)
        if n <= 0 or dst == src:
            return
        d = dst - self.base
        s = src - self.base
        self.buf[d : d + n] = bytes(self.buf[s : s + n])

    def read_bytes(self, ptr: int, n: int) -> bytes:
        s = ptr - self.base
        return bytes(self.buf[s : s + int(n)])

    def str_from_mem(self, ptr: int, n: int) -> str:
        n = int(n)
        if n <= 0:
            return ""
        return self.read_bytes(ptr, n).decode("utf-8", errors="surrogateescape")


MEM = VirtualMem()

# =========================================================================
# 2. 哈基米运行期辅助（严格对齐 stdlib/动态值.hkm 的 UTF-8 字节语义）
# =========================================================================

def _detect_host_platform() -> int:
    sys_name = platform.system().lower()
    if sys_name == "darwin":
        return 1
    if sys_name == "windows":
        return 2
    return 0


HOST_PLATFORM = _detect_host_platform()
ARGV: list[str] = []


class HkmThrow(Exception):
    def __init__(self, val: Any) -> None:
        super().__init__(str(val))
        self.val = val


class HkmObj(dict):
    """兼容 JS/HKM 对象属性访问与字典下标访问，缺键返回 None（空碗）。"""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._class_name: str | None = None

    def __getattr__(self, key: str) -> Any:
        return self.get(key, None)

    def __setattr__(self, key: str, val: Any) -> None:
        if key == "_class_name":
            super().__setattr__(key, val)
        else:
            self[key] = val


class HkmList(list):
    def push(self, *items: Any) -> int:
        self.extend(items)
        return len(self)

    def join(self, sep: str = ",") -> str:
        return _hkm_str(sep).join(_hkm_str(x) for x in self)

    def slice(self, start: Any = 0, end: Any = None) -> "HkmList":
        n = len(self)
        s = int(start) if start is not None else 0
        e = n if end is None else int(end)
        if s < 0:
            s = max(0, n + s)
        if e < 0:
            e = max(0, n + e)
        return HkmList(self[s:e])


def _hkm_str(v: Any) -> str:
    if v is None:
        return "空碗"
    if isinstance(v, bool):
        return "满血" if v else "幻觉"
    if isinstance(v, str):
        return v
    if isinstance(v, float):
        if math.isnan(v):
            return "NaN"
        if v.is_integer():
            return str(int(v))
        return f"{v:.6f}".rstrip("0").rstrip(".")
    return str(v)


def _hkm_truthy(v: Any) -> bool:
    if v is None or v is False:
        return False
    if v is True:
        return True
    if isinstance(v, (int, float)):
        return v != 0 and not (isinstance(v, float) and math.isnan(v))
    if isinstance(v, str):
        return len(v) > 0
    return True


def _hkm_add(a: Any, b: Any) -> Any:
    if isinstance(a, str) or isinstance(b, str):
        return _hkm_str(a) + _hkm_str(b)
    if a is None:
        a = 0
    if b is None:
        b = 0
    return a + b


def _hkm_div(a: Any, b: Any) -> Any:
    if isinstance(a, int) and not isinstance(a, bool) and isinstance(b, int) and not isinstance(b, bool):
        if b == 0:
            raise HkmThrow("炼丹炸炉：除以 0")
        q = abs(a) // abs(b)
        return -q if (a < 0) ^ (b < 0) else q
    return a / b


def _hkm_mod(a: Any, b: Any) -> Any:
    if isinstance(a, int) and not isinstance(a, bool) and isinstance(b, int) and not isinstance(b, bool):
        if b == 0:
            raise HkmThrow("炼丹炸炉：对 0 取余")
        r = abs(a) % abs(b)
        return -r if a < 0 else r
    return a % b


def _hkm_eq(a: Any, b: Any) -> bool:
    if isinstance(a, bool) != isinstance(b, bool):
        return False
    return a == b


def _hkm_get_attr(obj: Any, attr: str) -> Any:
    if obj is None:
        return None
    if isinstance(obj, str):
        if attr == "length":
            return len(obj.encode("utf-8"))
        return None
    if isinstance(obj, list):
        if attr == "length":
            return len(obj)
        return getattr(obj, attr, None)
    if isinstance(obj, dict):
        return obj.get(attr, None)
    return getattr(obj, attr, None)


def _hkm_set_attr(obj: Any, attr: str, val: Any) -> Any:
    if isinstance(obj, dict):
        obj[attr] = val
    else:
        setattr(obj, attr, val)
    return val


def _hkm_get_item(obj: Any, key: Any) -> Any:
    if obj is None:
        return None
    if isinstance(obj, list):
        idx = int(key)
        return obj[idx] if 0 <= idx < len(obj) else None
    if isinstance(obj, dict):
        return obj.get(_hkm_str(key), None)
    if isinstance(obj, str):
        raw = obj.encode("utf-8")
        idx = int(key)
        if 0 <= idx < len(raw):
            return raw[idx : idx + 1].decode("utf-8", errors="surrogateescape")
        return ""
    return obj[key]


def _hkm_set_item(obj: Any, key: Any, val: Any) -> Any:
    if isinstance(obj, list):
        idx = int(key)
        while len(obj) <= idx:
            obj.append(None)
        obj[idx] = val
    elif isinstance(obj, dict):
        obj[_hkm_str(key)] = val
    else:
        obj[key] = val
    return val


def _hkm_call_method(obj: Any, name: str, *args: Any) -> Any:
    if isinstance(obj, str):
        raw = obj.encode("utf-8")
        n = len(raw)
        if name == "slice":
            s = int(args[0]) if len(args) >= 1 and args[0] is not None else 0
            e = int(args[1]) if len(args) >= 2 and args[1] is not None else n
            if s < 0:
                s = max(0, n + s)
            if e < 0:
                e = max(0, n + e)
            s = max(0, min(n, s))
            e = max(0, min(n, e))
            return raw[s:e].decode("utf-8", errors="surrogateescape") if s < e else ""
        if name == "indexOf":
            sub = _hkm_str(args[0]).encode("utf-8")
            start = int(args[1]) if len(args) >= 2 and args[1] is not None else 0
            return raw.find(sub, max(0, start))
        if name == "includes":
            return _hkm_str(args[0]).encode("utf-8") in raw
        if name == "startsWith":
            return raw.startswith(_hkm_str(args[0]).encode("utf-8"))
        if name == "endsWith":
            return raw.endswith(_hkm_str(args[0]).encode("utf-8"))
        if name == "trim":
            return obj.strip(" \t\r\n\v\f\u3000\ufeff\u00a0")
        if name == "toUpperCase":
            return obj.upper()
        if name == "toLowerCase":
            return obj.lower()
        if name == "repeat":
            return obj * max(0, int(args[0]))
        if name in ("replace", "replaceAll"):
            return obj.replace(_hkm_str(args[0]), _hkm_str(args[1]))
        if name == "split":
            sep = _hkm_str(args[0]) if args and args[0] is not None else ""
            if sep == "":
                return HkmList(list(obj))
            return HkmList(obj.split(sep))
    if isinstance(obj, list):
        if name == "push":
            obj.extend(args)
            return len(obj)
        if name == "pop":
            return obj.pop() if obj else None
        if name == "join":
            sep = _hkm_str(args[0]) if args else ","
            return sep.join(_hkm_str(x) for x in obj)
        if name == "slice":
            n = len(obj)
            s = int(args[0]) if len(args) >= 1 and args[0] is not None else 0
            e = int(args[1]) if len(args) >= 2 and args[1] is not None else n
            if s < 0:
                s = max(0, n + s)
            if e < 0:
                e = max(0, n + e)
            return HkmList(obj[s:e])
        if name == "includes":
            return any(_hkm_eq(x, args[0]) for x in obj)
        if name == "indexOf":
            for i, x in enumerate(obj):
                if _hkm_eq(x, args[0]):
                    return i
            return -1
    if isinstance(obj, dict) and name == "has" and not callable(getattr(type(obj), "has", None)):
        return _hkm_str(args[0]) in obj
    if isinstance(obj, dict) and name in ("keys", "values") and not callable(getattr(type(obj), name, None)):
        return HkmList(obj.keys() if name == "keys" else obj.values())
    fn = getattr(obj, name, None)
    if callable(fn):
        return fn(*args)
    if isinstance(obj, dict) and name in obj and callable(obj[name]):
        return obj[name](*args)
    raise HkmThrow(f"未知方法：{name} on {type(obj).__name__}")


def _hkm_iter(v: Any) -> list[Any]:
    if isinstance(v, list):
        return v
    if isinstance(v, str):
        return list(v)
    if isinstance(v, dict):
        return list(v.keys())
    return []


def _hkm_ganfan(a: Any, b: Any) -> Any:
    if isinstance(a, list):
        a.append(b)
        return a
    return _hkm_add(a, b)


def _hkm_typeof(v: Any) -> str:
    if v is None:
        return "空碗"
    if isinstance(v, bool):
        return "布尔"
    if isinstance(v, (int, float)):
        return "数字"
    if isinstance(v, str):
        return "文字"
    if isinstance(v, list):
        return "列表"
    if callable(v):
        return "大肥鱼"
    return "对象"


def _hkm_new(cls: Any, *args: Any) -> Any:
    inst = cls()
    init = getattr(inst, "初始化", None)
    if callable(init):
        init(*args)
    return inst


def _hkm_write_u8(p: int, a: int, b: Any = None) -> int:
    if b is None:
        MEM.write_u8(p, 0, a)
    else:
        MEM.write_u8(p, a, b)
    return 0


def _hkm_write_u32(p: int, a: int, b: Any = None) -> int:
    if b is None:
        MEM.write_u32(p, 0, a)
    else:
        MEM.write_u32(p, a, b)
    return 0


def _hkm_write_i64(p: int, a: int, b: Any = None) -> int:
    if b is None:
        MEM.write_i64(p, 0, a)
    else:
        MEM.write_i64(p, a, b)
    return 0


def _hkm_builtin_env() -> dict[str, Any]:
    return {
        "满血": True,
        "幻觉": False,
        "空碗": None,
        "中间迷失": None,
        "闭源内存": MEM.alloc,
        "读字节": lambda p, off=0: MEM.read_u8(p, off),
        "写字节": _hkm_write_u8,
        "读32": lambda p, off=0: MEM.read_u32(p, off),
        "写32": _hkm_write_u32,
        "读整数": lambda p, off=0: MEM.read_i64(p, off),
        "写整数": _hkm_write_i64,
        "复制内存": lambda d, s, n: MEM.memcpy(d, s, n) or 0,
        "取地址": MEM.addr_of_str,
        "文字字节长": lambda s: len(_hkm_str(s).encode("utf-8")),
        "从内存造文字": MEM.str_from_mem,
        "无符号大于": lambda a, b: (int(a) & 0xFFFFFFFFFFFFFFFF) > (int(b) & 0xFFFFFFFFFFFFFFFF),
        "无符号右移": lambda a, b: (int(a) & 0xFFFFFFFFFFFFFFFF) >> (int(b) & 63),
        "当前平台": lambda: HOST_PLATFORM,
        "启动参数个数": lambda: len(ARGV),
        "启动参数": lambda i: ARGV[int(i)] if 0 <= int(i) < len(ARGV) else "",
        "文字": _hkm_str,
        "数字": lambda x: float(x) if isinstance(x, str) and "." in x else int(x),
        "降智": lambda x: int(x),
        "胖宝宝": lambda x: len(x) if isinstance(x, (list, dict)) else len(_hkm_str(x)),
        "大白饭": lambda *xs: print(" ".join(_hkm_str(x) for x in xs)),
        "大狗叫": lambda *xs: (" ".join(_hkm_str(x) for x in xs)).upper() + "！！！",
        "打窝": lambda lst, val: (lst.append(val) or lst),
        "豆包": lambda prompt="": input(prompt) if sys.stdin.isatty() else "神秘路人",
        "奥特曼直连": lambda *xs: 0,
        "_HkmObj": HkmObj,
        "_HkmList": HkmList,
        "_HkmThrow": HkmThrow,
        "_add": _hkm_add,
        "_div": _hkm_div,
        "_mod": _hkm_mod,
        "_eq": _hkm_eq,
        "_truthy": _hkm_truthy,
        "_ga": _hkm_get_attr,
        "_sa": _hkm_set_attr,
        "_gi": _hkm_get_item,
        "_si": _hkm_set_item,
        "_cm": _hkm_call_method,
        "_iter": _hkm_iter,
        "_gf": _hkm_ganfan,
        "_typeof": _hkm_typeof,
        "_new": _hkm_new,
        "_ushr": lambda a, b: (int(a) & 0xFFFFFFFFFFFFFFFF) >> (int(b) & 63),
        "_neg": lambda a: -a,
        "_bitnot": lambda a: ~int(a),
        "_antigrav": lambda a: (not _hkm_truthy(a)) if isinstance(a, bool) else (HkmList(reversed(a)) if isinstance(a, list) else (a[::-1] if isinstance(a, str) else not _hkm_truthy(a))),
    }


# =========================================================================
# 3. 精简 .hkm 词法分析器（支持全角中文标点、数字后缀/进制、注释与全部关键词）
# =========================================================================

KEYWORDS = {
    "哈基米", "大肥鱼", "如果", "阿西噶", "曼波", "在", "我去吃饭了", "吃饱了", "摸鱼",
    "满血", "幻觉", "空碗", "中间迷失", "并且", "又极其", "或者", "极其", "干饭",
    "反重力", "压库乃鲁", "哦鲸鲸", "继承", "本鲸", "本喵", "超类", "新建",
    "南北绿豆", "叫", "白嫖", "的", "开源菩萨", "闭源",
    "嗯用户", "北美大豆包", "已深度思考", "哈气", "彻底怒了",
    "查成分", "套壳", "外包", "画大饼", "换个主题", "拔网线", "喵",
}

TYPE_NAMES = {"草莓", "浮点", "字节", "布尔", "文字", "闭源指针", "空", "任意", "字节流"}

FULLWIDTH_MAP = {
    "（": "(", "）": ")", "【": "[", "】": "]", "，": ",", "：": ":", "；": ";",
    "！": "!", "？": "?", "＝": "=", "＋": "+", "－": "-", "＊": "*", "／": "/",
    "＜": "<", "＞": ">", "｛": "{", "｝": "}",
}


def tokenize(src: str) -> list[tuple[str, str]]:
    tokens: list[tuple[str, str]] = []
    i = 0
    n = len(src)
    while i < n:
        ch = src[i]
        if ch in " \t\r\n\ufeff":
            i += 1
            continue
        # 注释: #, //, /* ... */
        if ch == "#":
            while i < n and src[i] != "\n":
                i += 1
            continue
        if ch == "/" and i + 1 < n and src[i + 1] == "/":
            while i < n and src[i] != "\n":
                i += 1
            continue
        if ch == "/" and i + 1 < n and src[i + 1] == "*":
            i += 2
            while i + 1 < n and not (src[i] == "*" and src[i + 1] == "/"):
                i += 1
            i += 2
            continue
        # 字符串: "...", '...', “...”, ‘...’, 「...」
        if ch in ('"', "'", "“", "‘", "「"):
            close = {'"': '"', "'": "'", "“": "”", "‘": "’", "「": "」"}[ch]
            raw_mode = ch == "「"
            i += 1
            buf: list[str] = []
            while i < n and src[i] != close:
                if not raw_mode and src[i] == "\\" and i + 1 < n:
                    nxt = src[i + 1]
                    esc = {"n": "\n", "r": "\r", "t": "\t", "\\": "\\", '"': '"', "'": "'", "0": "\0"}
                    if nxt in esc:
                        buf.append(esc[nxt])
                        i += 2
                    elif nxt == "x" and i + 3 < n:
                        buf.append(chr(int(src[i + 2 : i + 4], 16)))
                        i += 4
                    elif nxt == "u" and i + 5 < n:
                        buf.append(chr(int(src[i + 2 : i + 6], 16)))
                        i += 6
                    else:
                        buf.append(nxt)
                        i += 2
                else:
                    buf.append(src[i])
                    i += 1
            if i < n:
                i += 1
            tokens.append(("STR", "".join(buf)))
            continue
        # 数字
        if ch.isdigit():
            j = i
            if ch == "0" and i + 1 < n and src[i + 1] in "xXbBoO":
                j += 2
                while j < n and (src[j].isalnum() or src[j] == "_"):
                    j += 1
                tokens.append(("INT", src[i:j]))
                i = j
                continue
            is_float = False
            while j < n and (src[j].isdigit() or src[j] == "_"):
                j += 1
            if j < n and src[j] == "." and j + 1 < n and src[j + 1].isdigit():
                is_float = True
                j += 1
                while j < n and (src[j].isdigit() or src[j] == "_"):
                    j += 1
            if j < n and src[j] in "eE":
                is_float = True
                j += 1
                if j < n and src[j] in "+-":
                    j += 1
                while j < n and src[j].isdigit():
                    j += 1
            tokens.append(("FLOAT" if is_float else "INT", src[i:j]))
            i = j
            continue
        # 标识符 / 中文关键词
        if ch == "_" or ch == "$" or ch.isalpha() or ord(ch) > 127:
            mapped = FULLWIDTH_MAP.get(ch)
            if mapped is not None:
                tokens.append(("OP", mapped))
                i += 1
                continue
            j = i + 1
            while j < n:
                c2 = src[j]
                if c2 in FULLWIDTH_MAP or c2 in " \t\r\n()[]{},:;.+-*/%&|^~!<>?=\"'“”‘’「」#":
                    break
                j += 1
            word = src[i:j]
            if word == "干饭" and j < n and src[j] == "=":
                tokens.append(("OP", "干饭="))
                i = j + 1
                continue
            tokens.append(("KW" if word in KEYWORDS else "ID", word))
            i = j
            continue
        # 多字符运算符
        three = src[i : i + 3]
        if three in (">>>", "===", "!=="):
            tokens.append(("OP", three))
            i += 3
            continue
        two = src[i : i + 2]
        if two in ("==", "!=", "<=", ">=", "&&", "||", "<<", ">>", "+=", "-=", "*=", "/=", "%=", "->", "=>"):
            tokens.append(("OP", two))
            i += 2
            continue
        tokens.append(("OP", ch))
        i += 1
    tokens.append(("EOF", ""))
    return tokens


# =========================================================================
# 4. 精简递归下降解析器 -> 直接产出可执行 Python 3 源码
# =========================================================================

PY_RESERVED = {
    "False", "None", "True", "and", "as", "assert", "async", "await", "break",
    "class", "continue", "def", "del", "elif", "else", "except", "finally",
    "for", "from", "global", "if", "import", "in", "is", "lambda", "nonlocal",
    "not", "or", "pass", "raise", "return", "try", "while", "with", "yield",
}


def py_id(name: str) -> str:
    if name in ("本鲸", "本喵"):
        return "self"
    if name in PY_RESERVED:
        return f"_h_{name}"
    return name


class Transpiler:
    def __init__(self, tokens: list[tuple[str, str]], mod_path: Path) -> None:
        self.toks = tokens
        self.pos = 0
        self.mod_path = mod_path
        self.lines: list[str] = []
        self.exports: list[str] = []
        self.globals_in_mod: set[str] = set()
        self.tmp_id = 0
        self.class_stack: list[tuple[str, str | None]] = []

    def peek(self, off: int = 0) -> tuple[str, str]:
        p = self.pos + off
        return self.toks[p] if p < len(self.toks) else ("EOF", "")

    def next(self) -> tuple[str, str]:
        t = self.peek()
        self.pos += 1
        return t

    def match(self, val: str) -> bool:
        k, v = self.peek()
        if k != "STR" and v == val:
            self.pos += 1
            return True
        return False

    def expect(self, val: str) -> None:
        t = self.next()
        if t[0] == "STR" or t[1] != val:
            ctx = self.toks[max(0, self.pos - 5) : self.pos + 5]
            raise SyntaxError(f"{self.mod_path}: 期望 {val!r} 但遇到 {t!r} near {ctx}")

    def eat_semi(self) -> None:
        while self.peek()[0] != "STR" and self.peek()[1] in ("喵", ";"):
            self.pos += 1

    def skip_type_ann(self) -> None:
        if self.match(":"):
            t = self.next()
            if self.match("<"):
                depth = 1
                while depth > 0 and self.peek()[0] != "EOF":
                    v = self.next()[1]
                    if v == "<":
                        depth += 1
                    elif v == ">":
                        depth -= 1

    def skip_ret_ann(self) -> None:
        if self.match("->"):
            self.next()

    def fresh(self, prefix: str = "_t") -> str:
        self.tmp_id += 1
        return f"{prefix}{self.tmp_id}"

    def transpile_module(self) -> str:
        # 第一遍预扫描顶层 哈基米 / 大肥鱼 / 哦鲸鲸 / 白嫖 / 南北绿豆 名称，供函数内 global 声明
        self._prescan_globals()
        self.pos = 0
        out: list[str] = ["__exports__ = _HkmObj()"]
        while self.peek()[0] != "EOF":
            self.eat_semi()
            if self.peek()[0] == "EOF":
                break
            out.extend(self.parse_stmt(0, top_level=True))
        for name in self.exports:
            out.append(f"__exports__[{name!r}] = {py_id(name)}")
        return "\n".join(out) + "\n"

    def _prescan_globals(self) -> None:
        depth = 0
        i = 0
        n = len(self.toks)
        while i < n:
            k, v = self.toks[i]
            if v == "{":
                depth += 1
            elif v == "}":
                depth = max(0, depth - 1)
            elif depth == 0:
                if v in ("哈基米", "大肥鱼", "哦鲸鲸") and i + 1 < n and self.toks[i + 1][0] in ("ID", "KW"):
                    self.globals_in_mod.add(self.toks[i + 1][1])
                elif v == "白嫖":
                    j = i + 2
                    if j < n and self.toks[j][1] == "的":
                        j += 1
                        while j < n and self.toks[j][1] not in ("喵", ";", "EOF"):
                            if self.toks[j][0] in ("ID", "KW") and self.toks[j][1] != ",":
                                self.globals_in_mod.add(self.toks[j][1])
                            j += 1
                elif v == "南北绿豆":
                    if i + 3 < n and self.toks[i + 2][1] == "叫":
                        self.globals_in_mod.add(self.toks[i + 3][1])
                    elif i + 1 < n and self.toks[i + 1][0] in ("ID", "KW"):
                        self.globals_in_mod.add(self.toks[i + 1][1])
            i += 1

    def parse_block_stmts(self, ind: int) -> list[str]:
        self.expect("{")
        body: list[str] = []
        while not self.is_tok("}") and self.peek()[0] != "EOF":
            self.eat_semi()
            if self.is_tok("}"):
                break
            body.extend(self.parse_stmt(ind))
        self.expect("}")
        if not body:
            body.append(" " * ind + "pass")
        return body

    def parse_stmt(self, ind: int, top_level: bool = False) -> list[str]:
        pad = " " * ind
        exported = False
        while self.is_tok("开源菩萨", "闭源", "反重力"):
            tok = self.next()[1]
            if tok == "开源菩萨":
                exported = True
        k, v = self.peek()
        if k == "STR":
            stmt = self.parse_assign_stmt(pad)
            self.eat_semi()
            return stmt

        if v == "白嫖":
            self.next()
            mod_str = self.next()[1]
            self.expect("的")
            names: list[str] = []
            while True:
                nm = self.next()[1]
                alias = nm
                if self.match("叫"):
                    alias = self.next()[1]
                names.append((nm, alias))
                if not self.match(","):
                    break
            self.eat_semi()
            tmp = self.fresh("_mod")
            res = [f"{pad}{tmp} = __import_hkm__({mod_str!r}, {str(self.mod_path)!r})"]
            for nm, alias in names:
                res.append(f"{pad}{py_id(alias)} = {tmp}[{nm!r}]")
                if exported:
                    self.exports.append(alias)
            return res

        if v == "南北绿豆":
            self.next()
            target = self.next()
            alias = target[1]
            if self.match("叫"):
                alias = self.next()[1]
            self.eat_semi()
            if exported:
                self.exports.append(alias)
            return [f"{pad}{py_id(alias)} = __import_hkm__({target[1]!r}, {str(self.mod_path)!r})"]

        if v == "哈基米":
            self.next()
            name = self.next()[1]
            self.skip_type_ann()
            if self.match("="):
                expr = self.parse_expr()
            else:
                expr = "None"
            self.eat_semi()
            if exported:
                self.exports.append(name)
            return [f"{pad}{py_id(name)} = {expr}"]

        if v == "大肥鱼":
            return self.parse_func(ind, exported=exported, is_method=False)

        if v == "哦鲸鲸":
            return self.parse_class(ind, exported=exported)

        if v == "如果":
            self.next()
            cond = self.parse_expr()
            res = [f"{pad}if _truthy({cond}):"]
            res.extend(self.parse_block_stmts(ind + 4))
            while self.peek()[1] == "阿西噶":
                self.next()
                if self.peek()[1] == "如果":
                    self.next()
                    c2 = self.parse_expr()
                    res.append(f"{pad}elif _truthy({c2}):")
                    res.extend(self.parse_block_stmts(ind + 4))
                else:
                    res.append(f"{pad}else:")
                    res.extend(self.parse_block_stmts(ind + 4))
                    break
            return res

        if v == "曼波":
            self.next()
            # 曼波 x 在 iter { ... } vs 曼波 (cond) { ... }
            if self.peek()[0] in ("ID", "KW") and self.peek(1)[1] == "在":
                var_name = self.next()[1]
                self.next()  # 在
                it_expr = self.parse_expr()
                res = [f"{pad}for {py_id(var_name)} in _iter({it_expr}):"]
                res.extend(self.parse_block_stmts(ind + 4))
                return res
            cond = self.parse_expr()
            res = [f"{pad}while _truthy({cond}):"]
            res.extend(self.parse_block_stmts(ind + 4))
            return res

        if v == "我去吃饭了":
            self.next()
            if self.is_tok("喵", ";", "}") or self.peek()[0] == "EOF":
                self.eat_semi()
                return [f"{pad}return None"]
            expr = self.parse_expr()
            self.eat_semi()
            return [f"{pad}return {expr}"]

        if v == "吃饱了":
            self.next()
            self.eat_semi()
            return [f"{pad}break"]

        if v == "摸鱼":
            self.next()
            self.eat_semi()
            return [f"{pad}continue"]

        if v == "嗯用户":
            self.next()
            res = [f"{pad}try:"]
            res.extend(self.parse_block_stmts(ind + 4))
            if self.match("北美大豆包"):
                err_name = "_e_unused"
                if self.match("("):
                    err_name = self.next()[1]
                    self.expect(")")
                elif self.peek()[0] == "ID":
                    err_name = self.next()[1]
                etmp = self.fresh("_exc")
                res.append(f"{pad}except _HkmThrow as {etmp}:")
                res.append(f"{pad}    {py_id(err_name)} = {etmp}.val")
                res.extend(self.parse_block_stmts(ind + 4))
            if self.match("已深度思考"):
                res.append(f"{pad}finally:")
                res.extend(self.parse_block_stmts(ind + 4))
            return res

        if v in ("哈气", "彻底怒了"):
            self.next()
            expr = self.parse_expr()
            self.eat_semi()
            return [f"{pad}raise _HkmThrow({expr})"]

        if v == "拔网线":
            self.next()
            code = "1"
            if not self.is_tok("喵", ";", "}") and self.peek()[0] != "EOF":
                code = self.parse_expr()
            self.eat_semi()
            return [f"{pad}sys.exit(int({code}))"]

        if v in ("画大饼", "换个主题"):
            self.next()
            if not self.is_tok("喵", ";", "}") and self.peek()[0] != "EOF":
                self.parse_expr()
            self.eat_semi()
            return [f"{pad}pass"]

        if v == "{":
            return self.parse_block_stmts(ind)

        # 表达式语句（含赋值）
        stmt = self.parse_assign_stmt(pad)
        self.eat_semi()
        return stmt

    def parse_func(self, ind: int, exported: bool, is_method: bool) -> list[str]:
        pad = " " * ind
        self.expect("大肥鱼")
        name = self.next()[1]
        self.expect("(")
        params: list[str] = []
        if is_method:
            params.append("self")
        while self.peek()[1] != ")":
            pname = self.next()[1]
            self.skip_type_ann()
            if self.match("="):
                dval = self.parse_expr()
                params.append(f"{py_id(pname)}={dval}")
            else:
                params.append(f"{py_id(pname)}=None")
            if not self.match(","):
                break
        self.expect(")")
        self.skip_ret_ann()
        if exported and not is_method:
            self.exports.append(name)
        sig = ", ".join(params + ["*_extra_args"]) if params else "*_extra_args"
        res = [f"{pad}def {py_id(name)}({sig}):"]
        # 扫描函数体内的局部变量（哈基米 / 参数），其余模块级变量声明为 global
        save = self.pos
        body_locals = self._scan_func_locals() | {p.split("=")[0] for p in params}
        self.pos = save
        gvars = [py_id(g) for g in sorted(self.globals_in_mod) if py_id(g) not in body_locals]
        if gvars:
            res.append(f"{pad}    global {', '.join(gvars)}")
        res.extend(self.parse_block_stmts(ind + 4))
        return res

    def _scan_func_locals(self) -> set[str]:
        locs: set[str] = set()
        if not self.is_tok("{"):
            return locs
        depth = 0
        i = self.pos
        n = len(self.toks)
        while i < n:
            k, v = self.toks[i]
            if k != "STR":
                if v == "{":
                    depth += 1
                elif v == "}":
                    depth -= 1
                    if depth == 0:
                        break
                elif v == "哈基米" and i + 1 < n:
                    locs.add(py_id(self.toks[i + 1][1]))
                elif v == "曼波" and i + 2 < n and self.toks[i + 2][0] != "STR" and self.toks[i + 2][1] == "在":
                    locs.add(py_id(self.toks[i + 1][1]))
                elif v == "北美大豆包" and i + 2 < n and self.toks[i + 1][0] != "STR" and self.toks[i + 1][1] == "(":
                    locs.add(py_id(self.toks[i + 2][1]))
            i += 1
        return locs

    def parse_class(self, ind: int, exported: bool) -> list[str]:
        pad = " " * ind
        self.expect("哦鲸鲸")
        name = self.next()[1]
        base: str | None = None
        if self.match("继承"):
            base = self.next()[1]
        if exported:
            self.exports.append(name)
        self.expect("{")
        self.class_stack.append((name, base))
        base_py = py_id(base) if base else "_HkmObj"
        res = [f"{pad}class {py_id(name)}({base_py}):"]
        fields: list[tuple[str, str]] = []
        methods: list[str] = []
        while not self.is_tok("}") and self.peek()[0] != "EOF":
            self.eat_semi()
            if self.is_tok("}"):
                break
            while self.is_tok("开源菩萨", "闭源", "反重力"):
                self.next()
            if self.is_tok("哈基米"):
                self.next()
                fname = self.next()[1]
                self.skip_type_ann()
                fval = self.parse_expr() if self.match("=") else "None"
                self.eat_semi()
                fields.append((fname, fval))
            elif self.is_tok("大肥鱼"):
                methods.extend(self.parse_func(ind + 4, exported=False, is_method=True))
            else:
                self.next()
        self.expect("}")
        self.class_stack.pop()
        res.append(f"{pad}    def __init__(self):")
        res.append(f"{pad}        super().__init__()")
        res.append(f"{pad}        self._class_name = {name!r}")
        for fn, fv in fields:
            res.append(f"{pad}        self[{fn!r}] = {fv}")
        res.extend(methods)
        return res

    # ---- 赋值与表达式 ----

    def parse_assign_stmt(self, pad: str) -> list[str]:
        lhs = self.parse_expr()
        k, op = self.peek()
        if k == "OP" and op in ("=", "+=", "-=", "*=", "/=", "%=", "干饭="):
            self.next()
            rhs = self.parse_expr()
            if op == "=":
                return [f"{pad}{self._assign_code(lhs, rhs)}"]
            if op == "干饭=":
                return [f"{pad}{self._assign_code(lhs, f'_gf({lhs}, {rhs})')}"]
            if op == "+=":
                return [f"{pad}{self._assign_code(lhs, f'_add({lhs}, {rhs})')}"]
            if op == "/=":
                return [f"{pad}{self._assign_code(lhs, f'_div({lhs}, {rhs})')}"]
            if op == "%=":
                return [f"{pad}{self._assign_code(lhs, f'_mod({lhs}, {rhs})')}"]
            bop = op[0]
            return [f"{pad}{self._assign_code(lhs, f'({lhs} {bop} {rhs})')}"]
        return [f"{pad}{lhs}"]

    def _assign_code(self, lhs: str, rhs: str) -> str:
        # 识别 _ga(obj, 'prop') 与 _gi(obj, key) 转成 _sa / _si
        if lhs.startswith("_ga(") and lhs.endswith(")"):
            return f"_sa({lhs[4:-1]}, {rhs})"
        if lhs.startswith("_gi(") and lhs.endswith(")"):
            return f"_si({lhs[4:-1]}, {rhs})"
        return f"{lhs} = {rhs}"

    def parse_expr(self) -> str:
        return self.parse_or()

    def is_tok(self, *vals: str) -> bool:
        k, v = self.peek()
        return k != "STR" and v in vals

    def parse_or(self) -> str:
        left = self.parse_and()
        while self.is_tok("||", "或者"):
            self.next()
            right = self.parse_and()
            left = f"(lambda _v: _v if _truthy(_v) else ({right}))({left})"
        return left

    def parse_and(self) -> str:
        left = self.parse_bitor()
        while self.is_tok("&&", "并且", "又极其"):
            self.next()
            right = self.parse_bitor()
            left = f"(lambda _v: ({right}) if _truthy(_v) else _v)({left})"
        return left

    def parse_bitor(self) -> str:
        left = self.parse_bitxor()
        while self.is_tok("|"):
            self.next()
            left = f"({left} | {self.parse_bitxor()})"
        return left

    def parse_bitxor(self) -> str:
        left = self.parse_bitand()
        while self.is_tok("^"):
            self.next()
            left = f"({left} ^ {self.parse_bitand()})"
        return left

    def parse_bitand(self) -> str:
        left = self.parse_eq()
        while self.is_tok("&"):
            self.next()
            left = f"({left} & {self.parse_eq()})"
        return left

    def parse_eq(self) -> str:
        left = self.parse_cmp()
        while self.is_tok("==", "===", "极其", "!=", "!=="):
            op = self.next()[1]
            right = self.parse_cmp()
            if op in ("==", "===", "极其"):
                left = f"_eq({left}, {right})"
            else:
                left = f"(not _eq({left}, {right}))"
        return left

    def parse_cmp(self) -> str:
        left = self.parse_shift()
        while self.is_tok("<", "<=", ">", ">=", "套壳"):
            op = self.next()[1]
            right = self.parse_shift()
            if op == "套壳":
                left = f"isinstance({left}, {right})"
            else:
                left = f"({left} {op} {right})"
        return left

    def parse_shift(self) -> str:
        left = self.parse_add()
        while self.is_tok("<<", ">>", ">>>"):
            op = self.next()[1]
            right = self.parse_add()
            if op == ">>>":
                left = f"_ushr({left}, {right})"
            else:
                left = f"({left} {op} {right})"
        return left

    def parse_add(self) -> str:
        left = self.parse_mul()
        while self.is_tok("+", "-", "干饭"):
            op = self.next()[1]
            right = self.parse_mul()
            if op == "+":
                left = f"_add({left}, {right})"
            elif op == "干饭":
                left = f"_gf({left}, {right})"
            else:
                left = f"({left} - {right})"
        return left

    def parse_mul(self) -> str:
        left = self.parse_unary()
        while self.is_tok("*", "/", "%"):
            op = self.next()[1]
            right = self.parse_unary()
            if op == "*":
                left = f"({left} * {right})"
            elif op == "/":
                left = f"_div({left}, {right})"
            else:
                left = f"_mod({left}, {right})"
        return left

    def parse_unary(self) -> str:
        k, op = self.peek()
        if k != "STR" and op == "!":
            self.next()
            return f"(not _truthy({self.parse_unary()}))"
        if k != "STR" and op == "-":
            self.next()
            return f"_neg({self.parse_unary()})"
        if k != "STR" and op == "+":
            self.next()
            return self.parse_unary()
        if k != "STR" and op == "~":
            self.next()
            return f"_bitnot({self.parse_unary()})"
        if k == "KW" and op == "查成分":
            self.next()
            return f"_typeof({self.parse_unary()})"
        if k == "KW" and op == "反重力":
            self.next()
            return f"_antigrav({self.parse_unary()})"
        if k == "KW" and op in ("压库乃鲁", "外包"):
            self.next()
            return self.parse_unary()
        if k == "KW" and op == "新建":
            self.next()
            cls_expr = self.parse_primary()
            while self.is_tok("."):
                self.next()
                attr = self.next()[1]
                cls_expr = f"_ga({cls_expr}, {attr!r})"
            args: list[str] = []
            if self.match("("):
                while not self.is_tok(")"):
                    args.append(self.parse_expr())
                    if not self.match(","):
                        break
                self.expect(")")
            return f"_new({cls_expr}, {', '.join(args)})" if args else f"_new({cls_expr})"
        return self.parse_postfix()

    def parse_postfix(self) -> str:
        expr = self.parse_primary()
        while True:
            k, v = self.peek()
            if k == "OP" and v == ".":
                self.next()
                attr = self.next()[1]
                if self.is_tok("("):
                    self.next()
                    args: list[str] = []
                    while not self.is_tok(")"):
                        args.append(self.parse_expr())
                        if not self.match(","):
                            break
                    self.expect(")")
                    if expr == "__SUPER__":
                        _, base = self.class_stack[-1]
                        arg_s = ", ".join(["self"] + args)
                        expr = f"{py_id(base)}.{py_id(attr)}({arg_s})"
                    else:
                        arg_s = ", ".join([expr, repr(attr)] + args)
                        expr = f"_cm({arg_s})"
                else:
                    expr = f"_ga({expr}, {attr!r})"
            elif k == "OP" and v == "[":
                self.next()
                idx = self.parse_expr()
                self.expect("]")
                expr = f"_gi({expr}, {idx})"
            elif k == "OP" and v == "(":
                self.next()
                args = []
                while not self.is_tok(")"):
                    args.append(self.parse_expr())
                    if not self.match(","):
                        break
                self.expect(")")
                if expr == "__SUPER__":
                    _, base = self.class_stack[-1]
                    arg_s = ", ".join(["self"] + args)
                    expr = f"{py_id(base)}.初始化({arg_s})"
                else:
                    expr = f"{expr}({', '.join(args)})"
            else:
                break
        return expr

    def parse_primary(self) -> str:
        k, v = self.peek()
        if k == "INT":
            self.next()
            return v.replace("_", "")
        if k == "FLOAT":
            self.next()
            return v.replace("_", "")
        if k == "STR":
            self.next()
            return repr(v)
        if v == "满血":
            self.next()
            return "True"
        if v == "幻觉":
            self.next()
            return "False"
        if v in ("空碗", "中间迷失"):
            self.next()
            return "None"
        if v in ("本鲸", "本喵"):
            self.next()
            return "self"
        if v == "超类":
            self.next()
            return "__SUPER__"
        if v == "(":
            # 检查是否是箭头函数 (a, b) => expr
            save = self.pos
            if self._is_arrow_fn():
                return self._parse_arrow_fn()
            self.pos = save
            self.next()
            inner = self.parse_expr()
            self.expect(")")
            return f"({inner})"
        if v == "[":
            self.next()
            elems: list[str] = []
            while not self.is_tok("]"):
                elems.append(self.parse_expr())
                if not self.match(","):
                    break
            self.expect("]")
            return f"_HkmList([{', '.join(elems)}])"
        if v == "{":
            self.next()
            pairs: list[str] = []
            while not self.is_tok("}"):
                kk, kv = self.next()
                key_s = repr(kv)
                if self.match(":"):
                    val_s = self.parse_expr()
                else:
                    val_s = py_id(kv)
                pairs.append(f"{key_s}: {val_s}")
                if not self.match(","):
                    break
            self.expect("}")
            return f"_HkmObj({{{', '.join(pairs)}}})"
        if k in ("ID", "KW"):
            self.next()
            return py_id(v)
        raise SyntaxError(f"{self.mod_path}: 意外词元 {(k, v)!r} near {self.toks[max(0, self.pos-4):self.pos+4]}")

    def _is_arrow_fn(self) -> bool:
        i = self.pos + 1
        while i < len(self.toks) and self.toks[i][1] != ")":
            if self.toks[i][1] in ("{", "}", "喵", ";"):
                return False
            i += 1
        return i + 1 < len(self.toks) and self.toks[i + 1][1] == "=>"

    def _parse_arrow_fn(self) -> str:
        self.expect("(")
        params: list[str] = []
        while self.peek()[1] != ")":
            params.append(py_id(self.next()[1]))
            self.skip_type_ann()
            if not self.match(","):
                break
        self.expect(")")
        self.expect("=>")
        body = self.parse_expr()
        return f"(lambda {', '.join(params)}: {body})"


# =========================================================================
# 5. 模块加载器与宿主最小系统垫片（直接运行仓库里的 compiler/*.hkm）
# =========================================================================

ROOT = Path(__file__).resolve().parent.parent
LOADED_MODULES: dict[str, HkmObj] = {}


def _make_host_syscall_module() -> HkmObj:
    m = HkmObj()

    def _read_file(path: str) -> str:
        p = Path(path)
        if not p.is_file():
            return ""
        return p.read_text(encoding="utf-8")

    def _write_file(path: str, ptr: int, length: int, mode: int = 420) -> int:
        p = Path(path)
        if p.parent and str(p.parent) not in ("", "."):
            p.parent.mkdir(parents=True, exist_ok=True)
        if mode == 493 and p.exists():
            try:
                p.unlink()
            except OSError:
                pass
        p.write_bytes(MEM.read_bytes(ptr, length))
        if mode == 493 and HOST_PLATFORM != 2:
            os.chmod(p, 0o755)
        return 0

    def _write_text(path: str, content: str) -> int:
        p = Path(path)
        if p.parent and str(p.parent) not in ("", "."):
            p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(_hkm_str(content), encoding="utf-8")
        return 0

    def _exec_with_args(prog: str, args: Any) -> int:
        cmd = [prog] + [_hkm_str(x) for x in (args or [])]
        return subprocess.run(cmd).returncode

    m["读文件"] = _read_file
    m["写文件"] = _write_file
    m["写文本文件"] = _write_text
    m["文件存在"] = lambda path: Path(path).exists()
    m["写标准输出"] = lambda s: (sys.stdout.write(_hkm_str(s)), sys.stdout.flush(), None)[2]
    m["写标准错误"] = lambda s: (sys.stderr.write(_hkm_str(s)), sys.stderr.flush(), None)[2]
    m["读标准输入一行"] = lambda: input()
    m["系统_读输入行"] = lambda: input()
    m["系统_读输入行或空碗"] = lambda: None
    m["退出进程"] = lambda code=0: sys.exit(int(code))
    m["系统_退出"] = lambda code=0: sys.exit(int(code))
    m["系统_删文件"] = lambda ptr: (Path(MEM.str_from_mem(ptr, _cstrlen(ptr))).unlink(missing_ok=True), 0)[1]
    m["系统_取进程号"] = lambda: os.getpid()
    m["系统_临时目录"] = lambda: tempfile.gettempdir()
    m["系统_执行并等待"] = lambda prog: _exec_with_args(prog, [])
    m["系统_执行带参数"] = _exec_with_args
    m["系统_映射内存"] = MEM.alloc
    m["系统_释放内存"] = lambda a, l: 0
    m["系统_输出行"] = lambda s: print(_hkm_str(s))
    m["系统_错误输出行"] = lambda s: print(_hkm_str(s), file=sys.stderr)
    m["取纳秒时间"] = lambda: time.monotonic_ns()
    m["创建目录"] = lambda path: (Path(path).mkdir(parents=True, exist_ok=True), 0)[1]
    return m


def _cstrlen(ptr: int) -> int:
    n = 0
    while MEM.read_u8(ptr, n) != 0:
        n += 1
    return n


def _make_host_dynval_module() -> HkmObj:
    m = HkmObj()
    m["浮点转位"] = lambda v: struct.unpack("<q", struct.pack("<d", float(v)))[0]
    m["位转浮点"] = lambda bits: struct.unpack("<d", struct.pack("<Q", int(bits) & 0xFFFFFFFFFFFFFFFF))[0]
    return m


def import_hkm(rel_or_name: str, from_file: str) -> HkmObj:
    base_dir = Path(from_file).resolve().parent
    target = (base_dir / rel_or_name).resolve()
    key = str(target)
    if key in LOADED_MODULES:
        return LOADED_MODULES[key]

    rel_norm = target.relative_to(ROOT).as_posix() if str(target).startswith(str(ROOT)) else target.name
    if rel_norm == "stdlib/系统调用.hkm":
        mod = _make_host_syscall_module()
        LOADED_MODULES[key] = mod
        return mod
    if rel_norm == "stdlib/动态值.hkm":
        mod = _make_host_dynval_module()
        LOADED_MODULES[key] = mod
        return mod

    src = target.read_text(encoding="utf-8")
    toks = tokenize(src)
    py_code = Transpiler(toks, target).transpile_module()
    ns = _hkm_builtin_env()
    ns["sys"] = sys
    ns["__import_hkm__"] = import_hkm
    # 先占位防止循环引用
    placeholder = HkmObj()
    LOADED_MODULES[key] = placeholder
    exec(compile(py_code, str(target), "exec"), ns)
    exports = ns.get("__exports__", HkmObj())
    placeholder.update(exports)
    return placeholder


def main() -> None:
    global ARGV
    # 避免中文 Windows / GBK 重定向环境下输出猫咪 Emoji 触发 UnicodeEncodeError
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            try:
                _stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass
    # 允许在任意目录调用，自动定位仓库根目录下的 compiler/命令行.hkm
    cli_path = ROOT / "compiler" / "命令行.hkm"
    raw_args = sys.argv[1:]
    # 兼容简写：`python3 bootstrap/seed.py --target <t> -o <out>` 等价于 `自举编译 ...`
    if raw_args and raw_args[0] in ("--target", "-t", "--目标", "-o", "--输出"):
        raw_args = ["自举编译"] + raw_args
    ARGV = [str(cli_path)] + raw_args
    try:
        import_hkm("命令行.hkm", str(cli_path))
    except HkmThrow as exc:
        print(f"😾 [seed.py 未捕获哈基米异常] {exc.val}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
