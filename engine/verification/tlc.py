"""TLC 形式化背书：官方 tla2tools.jar 的发现、按需拉取与复核（正/反两例）。

规格：engine/docs/Pipeline.tla（v3）；不变量配置：Pipeline.cfg。
Python 侧等价穷举：engine/scheduler/model_check.py（可达状态集合交叉对账）。

jar 不随仓库分发（runtime/ 已被 .gitignore 忽略）：由 fetch 子命令从 TLA+
官方发布渠道下载并按 SHA-256 锁定；也可用环境变量 TLA2TOOLS_JAR 显式指定。

Windows 中文路径下必须以「spec 所在目录为 cwd + jar/cfg/metadir 全绝对路径」
调用 TLC，否则 SANY 报模块名与文件名不匹配（实证坑，见
engine/docs/engineering-runbook.md L3）。
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / "engine" / "docs" / "Pipeline.tla"
CFG = ROOT / "engine" / "docs" / "Pipeline.cfg"
VENDOR_DIR = ROOT / "runtime" / "vendor"
JAR_NAME = "tla2tools.jar"
# 版本化资产 URL：不用 /releases/latest/download/——latest 可变，上游一发版旧锁定即失配
# （实证 2026-12-31 v1.8.0 发布后 fetch 拒绝落位）。对齐 runbook L3「官方源固定 URL」。
OFFICIAL_URL = ("https://github.com/tlaplus/tlaplus/releases"
                "/download/v1.8.0/tla2tools.jar")
# v1.8.0「The Clarke release」，published 2026-12-31T14:54:24Z，4,516,775B。
# 实证：正向 distinct=32 == BFS states=32、generated=49；反向注入恒假不变量被拦。
KNOWN_SHA256 = "31fe0a81bb10c68f42b1a3fbfb9b3134122e866bfe6191869291b4d41a55191c"
SUCCESS = "Model checking completed. No error has been found."
STAT_RE = re.compile(r"(\d+) states generated, (\d+) distinct states found")


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_jar() -> Path | None:
    """显式优先：TLA2TOOLS_JAR 环境变量；其次 runtime/vendor/。"""
    env = os.environ.get("TLA2TOOLS_JAR")
    if env:
        p = Path(env)
        if not p.is_file():
            raise SystemExit(f"TLA2TOOLS_JAR 指向的文件不存在：{p}")
        return p
    p = VENDOR_DIR / JAR_NAME
    return p if p.is_file() else None


def fetch() -> int:
    """从官方源下载 jar 并按 KNOWN_SHA256 锁定（幂等）。"""
    VENDOR_DIR.mkdir(parents=True, exist_ok=True)
    target = VENDOR_DIR / JAR_NAME
    if target.is_file():
        if sha256_of(target) == KNOWN_SHA256:
            print(f"[OK] {target} 已存在且哈希与锁定值一致，无需下载")
            return 0
        print(f"[WARN] 现有 jar 哈希与锁定值不符，重新下载：{target}")
        target.unlink()
    part = VENDOR_DIR / (JAR_NAME + ".part")
    print(f"[..] 下载 {OFFICIAL_URL}")
    urllib.request.urlretrieve(OFFICIAL_URL, part)
    digest = sha256_of(part)
    if digest != KNOWN_SHA256:
        part.unlink()
        raise SystemExit(f"下载内容哈希 {digest} 与官方锁定值不符，拒绝落位")
    part.replace(target)
    (VENDOR_DIR / "SHA256SUMS").write_text(
        f"{KNOWN_SHA256}  {JAR_NAME}\n# source: {OFFICIAL_URL}\n",
        encoding="utf-8")
    print(f"[OK] 已落位 {target}（SHA-256 {digest}）")
    return 0


def run_tlc(jar: Path, spec: Path, cfg: Path, scratch: Path) -> dict:
    """在 spec 所在目录内以绝对路径调用 TLC（规避中文路径解析坑）。

    scratch 只承载 metadir；spec/cfg 由调用方放置，不被清理。
    """
    meta = scratch / "metadir"
    if meta.exists():
        shutil.rmtree(meta)
    meta.mkdir(parents=True)
    cmd = ["java", "-Dfile.encoding=UTF-8", "-cp", str(jar.resolve()),
           "tlc2.TLC", "-config", str(cfg.resolve()), "-metadir",
           str(meta.resolve()), "-cleanup", "-nowarning", spec.name]
    proc = subprocess.run(cmd, cwd=str(spec.parent), capture_output=True,
                          text=True, encoding="utf-8", errors="replace",
                          timeout=600)
    out = proc.stdout + proc.stderr
    m = STAT_RE.search(out)
    return {"code": proc.returncode, "out": out,
            "ok": SUCCESS in out and proc.returncode == 0,
            "generated": int(m.group(1)) if m else None,
            "distinct": int(m.group(2)) if m else None}


def check(jar: Path) -> dict:
    """正向复核正式规格，并与 BFS 穷举交叉对账。"""
    from engine.scheduler import model_check
    res = run_tlc(jar, SPEC, CFG, ROOT / "runtime" / "scratch_tlc" / "positive")
    assert res["ok"], f"TLC 未通过正式规格：\n{res['out'][-800:]}"
    states, _edges, violations = model_check.explore()
    assert not violations, f"BFS 穷举发现违例：{violations[:3]}"
    assert res["distinct"] == states, (
        f"TLC 可达状态 {res['distinct']} 与 BFS 穷举 {states} 不一致（规格漂移）")
    res["bfs_states"] = states
    return res


def negative_probe(jar: Path) -> None:
    """反向用例：注入恒假不变量 Bogus == travel > phase，TLC 必须拦截。"""
    scratch = ROOT / "runtime" / "scratch_tlc" / "negative"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)
    tla = SPEC.read_text(encoding="utf-8")
    assert "FailIsTerminal == failed => done = FALSE" in tla
    (scratch / SPEC.name).write_text(tla.replace(
        "FailIsTerminal == failed => done = FALSE",
        "FailIsTerminal == failed => done = FALSE\n\nBogus == travel > phase"),
        encoding="utf-8")
    cfg = CFG.read_text(encoding="utf-8")
    assert "    FailIsTerminal" in cfg
    (scratch / CFG.name).write_text(cfg.replace(
        "    FailIsTerminal", "    FailIsTerminal\n    Bogus"), encoding="utf-8")
    res = run_tlc(jar, scratch / SPEC.name, scratch / CFG.name, scratch)
    assert res["code"] != 0 and "violated" in res["out"].lower(), (
        f"注入恒假不变量后 TLC 未拦截，反向用例失效：\n{res['out'][-800:]}")


def doctor() -> int:
    jar = find_jar()
    if jar is None:
        print("[缺失] tla2tools.jar：运行 `python -m engine.verification.tlc fetch`"
              " 或设置 TLA2TOOLS_JAR")
    else:
        mark = "OK" if sha256_of(jar) == KNOWN_SHA256 else "HASH-MISMATCH"
        print(f"[{mark}] {jar}")
    ver = subprocess.run(["java", "-version"], capture_output=True, text=True)
    lines = (ver.stderr or ver.stdout).splitlines()
    print(f"java: {lines[0] if lines else '不可用'}")
    return 0


def self_test() -> int:
    jar = find_jar()
    assert jar, ("缺少 tla2tools.jar：设置 TLA2TOOLS_JAR 或运行 "
                 "`python -m engine.verification.tlc fetch`")
    assert sha256_of(jar) == KNOWN_SHA256, "jar 哈希与官方锁定值不符"
    res = check(jar)
    print(f"[OK] TLC 正向通过：distinct={res['distinct']} "
          f"== BFS states={res['bfs_states']}（generated={res['generated']}）")
    negative_probe(jar)
    print("[OK] TLC 反向拦截：注入恒假不变量被拒（证明门禁不是橡皮章）")
    return 0


def _cli_check() -> int:
    jar = find_jar()
    assert jar, "缺少 tla2tools.jar：先运行 fetch 或设置 TLA2TOOLS_JAR"
    res = check(jar)
    print(f"[OK] TLC 正向通过：distinct={res['distinct']} "
          f"== BFS states={res['bfs_states']}")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    actions = {"fetch": fetch, "doctor": doctor, "selftest": self_test,
               "check": _cli_check}
    raise SystemExit(actions[cmd]())
