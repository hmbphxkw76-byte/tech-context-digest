"""聚合门禁：一条命令跑完全部自检。

严格口径：存在已发布产物却无台账、或无内容层产物时，对应检查判失败；
骨架期尚无产物时输出 skip，不伪造绿灯。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from engine.scheduler import plan as sched_plan
from engine.scheduler import runner, state as sched_state
from engine.verification import blueprint_parity, governance_model as gov_model
from engine.tools import (checklists, contracts, fingerprint, gates, governance,
                          ledger, ledger_merge, policy, retrieval, snapshots)
from engine.tools import skeleton
from engine.tools.report_render import doc_pair_problems, reference_problems
from engine.tools.independence import report_problems

ROOT = Path(__file__).resolve().parents[1]

# 外部参考区标记文件：含此文件的目录（任意深度）视为外部项目汇聚的参考素材，
# 非本流水线自产产出，不计入「已发布产物」与台账对账。
EXTERNAL_REFERENCE_MARKER = "EXTERNAL_REFERENCE.md"

# 报告命名与唯一性：日期前缀 YYYY-MM-DD；reports/ 下的清单类 md 不属报告。
REPORT_FILE_RE = re.compile(r"^(?P<day>\d{4}-\d{2}-\d{2})-(?P<slug>.+?)(?P<ext>\.(?:md|html))$")
NON_REPORT_NAMES = {"manual-checklist.md"}


def external_reference_dirs() -> list[str]:
    """含标记的目录，相对 content/ 的路径（任意深度，如 regions/japan）。"""
    base = ROOT / "content"
    if not base.exists():
        return []
    return sorted({p.parent.relative_to(base).as_posix()
                   for p in base.rglob(EXTERNAL_REFERENCE_MARKER)})


def _in_external(rel: str, roots: set[str]) -> bool:
    return any(rel == r or rel.startswith(r + "/") for r in roots)


def _import_self_test(module_path: str):
    def run() -> int:
        import importlib
        return importlib.import_module(module_path).self_test()
    return run


def published_products() -> list[Path]:
    base = ROOT / "content"
    if not base.exists():
        return []
    excluded = set(external_reference_dirs())
    out = []
    for p in base.rglob("*.html"):
        rel = p.relative_to(base).as_posix()
        if _in_external(rel, excluded):
            continue
        out.append(p)
    return sorted(out)


def check_ledger_condition() -> tuple[str, str]:
    """有产物却无台账 → fail；无产物 → skip。"""
    ok, problems = ledger.verify_chain()
    if published_products():
        return ("FAIL" if not ok else "OK",
                "；".join(problems) or "台账链完整")
    return "SKIP", "尚无已发布产物，台账对账在下一次产出后生效"


def run_dirs() -> list[Path]:
    base = ROOT / "runtime" / "agent"
    return sorted(p for p in base.glob("*/*") if p.is_dir()) if base.exists() else []


def _load_json(path: Path) -> dict | None:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def check_run_products() -> tuple[str, str]:
    """对已落盘运行产物做跨契约复验：阶段门重放、状态合法、回执指纹一致。

    runtime 不入库，本检查只在本地提供「本次 run 真的过了门」的证据。
    """
    runs = run_dirs()
    if not runs:
        return "SKIP", "运行期目录为空（runtime 不入库）"
    problems: list[str] = []
    checked = 0
    for run in runs:
        rid = f"{run.parent.name}/{run.name}"
        c0, c1, c2, c3 = (_load_json(run / f"{n}.json") for n in ("C0", "C1", "C2", "C3"))
        c4, c5, c6 = (_load_json(run / f"{n}.json") for n in ("C4", "C5", "C6"))
        c7, c8 = _load_json(run / "C7.json"), _load_json(run / "C8.json")
        st = _load_json(run / "state.json")
        if not any((c1, c2, c3, c4, c5, c6)):
            continue
        checked += 1
        if c1:
            problems.extend(f"{rid} C1：{p}" for p in policy.check_items(
                c1.get("items", []), theme=str((c0 or {}).get("theme", ""))))
        struct = None
        _theme = str((c0 or {}).get("theme", ""))
        if _theme and all((c2, c4, c5, c6)):
            try:
                struct = skeleton.load_structure(_theme)
            except Exception as exc:  # noqa: BLE001 - 注册表缺陷要如实报出
                problems.append(f"{rid} 骨架注册表不可用：{exc}")
        if all((c2, c4, c5, c6)):
            # _tickets 必须与生产路径对齐（runner._gate_problems）：否则带 ticket_id 的
            # 合法 claim 会被复验误判为「引用不存在的补证工单」。见治理评审 2026-12-31-bi-zhi P1。
            if struct is not None:
                payload_pre = {"_structure": struct, "_structure_hint": run.parent.name}
            else:
                payload_pre = {}
            payload = {"period": (c0 or {}).get("period", ""),
                       "theme": (c0 or {}).get("theme", ""),
                       "candidates": c2.get("items", []), "claims": c4.get("claims", []),
                       "conflicts": c4.get("conflicts"),
                       "units": c5.get("units", []), "draft": c6,
                       "_tickets": retrieval.load_tickets(run / "retrieval_tickets.json"),
                       **payload_pre}
            if c7:
                payload["deck"] = c7
            replay = gates.run_pipeline_gates(payload)
            for gate_name, items in replay.items():
                problems.extend(f"{rid} {gate_name}：{p}" for p in items)
        if st:
            if st.get("status") not in ("planned", "running", "accepted", "failed", "escalated"):
                problems.append(f"{rid} state.status 非法：{st.get('status')!r}")
            if st.get("status") == "failed" and not (run / "failures.jsonl").exists():
                problems.append(f"{rid} 失败但缺 failures.jsonl 留痕")
            # G4 人工清单绑 run（合成验证夹具豁免：无对应真实签发）
            if st.get("status") == "accepted" and c8 and not rid.startswith("verify-"):
                mcp = str(c8.get("manual_checklist_path", "") or "")
                if mcp:
                    cp = ROOT / mcp
                    if not cp.is_file():
                        problems.append(f"{rid} 人工清单缺失：{mcp}")
                    else:
                        missing = checklists.unchecked_items(cp)
                        if missing:
                            problems.append(
                                f"{rid} 人工清单未勾选 {len(missing)} 项，例如 {missing[0]!r}")
        if c8:
            actual = fingerprint.fingerprint_paths(c8.get("artifact_paths", []))
            stale = {k: v for k, v in c8.get("fingerprints", {}).items()
                     if actual.get(k) != v}
            if stale:
                problems.append(f"{rid} C8 指纹与当前产物不一致：{sorted(stale)}")
    if checked == 0:
        return "SKIP", "无完整可复验的运行产物"
    detail = f"复验 {checked} 个 run"
    if problems:
        detail += "；" + "；".join(problems[:5])
    return ("FAIL" if problems else "OK"), detail


def _registered_dimension_ids() -> set[str]:
    """主题 id ∪ 各 profile 的 regions/industries 取值，作为矩阵白名单。"""
    ids: set[str] = set()
    for p in sorted(policy.THEMES_DIR.glob("*/profile.json")):
        data = json.loads(p.read_text(encoding="utf-8"))
        if data.get("theme_id"):
            ids.add(str(data["theme_id"]))
        for key in ("regions", "industries"):
            for item in data.get(key) or []:
                if isinstance(item, dict) and item.get("id"):
                    ids.add(str(item["id"]))
                elif isinstance(item, str):
                    ids.add(item)
    return ids


def check_matrix_dimensions() -> tuple[str, str]:
    """content/ 一级目录须为已注册区域/行业/主题，或为外部参考区标记目录。"""
    base = ROOT / "content"
    if not base.exists():
        return "SKIP", "内容层尚未产出"
    dirs = [d.name for d in sorted(base.iterdir()) if d.is_dir()]
    problems = gates.matrix_dimension_segments(
        dirs, _registered_dimension_ids() | {"regions", "industries"},
        set(external_reference_dirs()))
    detail = f"一级维度段 {len(dirs)} 个"
    return ("FAIL" if problems else "OK"), detail + (
        "；" + "；".join(problems[:5]) if problems else "")


def check_content_layer() -> tuple[str, str]:
    products = published_products()
    if not products:
        return "SKIP", "内容层尚未产出"
    missing = [str(p.relative_to(ROOT)) for p in products if not p.exists()]
    ext_total = len(list((ROOT / "content").rglob("*.html"))) if (ROOT / "content").exists() else 0
    ext_n = ext_total - len(products)
    detail = f"产物 {len(products)} 份"
    if ext_n > 0:
        detail += f"（另有外部参考区 {ext_n} 份，不计入自产产物）"
    return ("FAIL" if missing else "OK", detail +
            (f"；缺失 {missing}" if missing else ""))


# 核心资产保护（AGENTS.md 硬约束）：这些路径不得删除，缺失即 FAIL。
# fact_cards / vocabulary 已于 v3.1 平台化重建移除；若日后重建则重新纳入保护。
PROTECTED_PATHS = ("content", "data", "engine/templates")
PROTECTED_FILES = ("engine/run_log/ledger.jsonl",
                    "engine/run_log/governance_gaps.json",
                    "engine/run_log/audit_basis.json")
OPTIONAL_PROTECTED = ("engine/fact_cards", "engine/vocabulary")


def _has_files(path: Path) -> bool:
    return path.is_file() if path.suffix else path.is_dir() and any(path.rglob("*"))


def check_protected_assets() -> tuple[str, str]:
    """核心资产存在性：受保护目录不得被删空（机器化 AGENTS.md「不得删除」条款）。"""
    missing = [p for p in PROTECTED_PATHS if not (ROOT / p).exists()
               or not _has_files(ROOT / p)]
    missing += [p for p in PROTECTED_FILES if not (ROOT / p).is_file()
                or (ROOT / p).stat().st_size == 0]
    rebuilt = [p for p in OPTIONAL_PROTECTED if (ROOT / p).exists()]
    detail = f"受保护 {len(PROTECTED_PATHS)} 目录 + {len(PROTECTED_FILES)} 文件"
    if rebuilt:
        detail += f"；重建目录在保 {len(rebuilt)} 项"
    return ("FAIL" if missing else "OK", detail +
            (f"；缺失或空 {missing}" if missing else ""))


def check_content_render() -> tuple[str, str]:
    """内容层双份产物一致性：同名 md/html 必须逐句一致（模板硬约束的门禁化）。

    仅覆盖自产产物（外部参考区豁免）；无配对时 SKIP，不伪造绿灯。
    """
    pairs = 0
    problems: list[str] = []
    for html_path in published_products():
        md_path = html_path.with_suffix(".md")
        if not md_path.exists():
            continue
        pairs += 1
        rel = html_path.relative_to(ROOT).as_posix()
        doc = html_path.read_text(encoding="utf-8")
        legacy = 'name="engine-render"' not in doc
        for problem in doc_pair_problems(md_path.read_text(encoding="utf-8"), doc,
                                          require_refs=not legacy):
            problems.append(f"{rel}：{problem}")
    if pairs == 0:
        return "SKIP", "无可配对的 md/html 产物"
    detail = f"配对 {pairs} 组"
    return ("FAIL" if problems else "OK"), detail + (
        "；" + "；".join(problems[:3]) if problems else "")


def check_reference_links() -> tuple[str, str]:
    """来源引用规范门禁：带 `engine-render` 标记的发布物必须有可核验参考文献块。

    校验真实链接、访问日期、权威等级标注，以及正文上标与文献表的一一对应（断链即报）。
    只审计经 report_render 产出的 HTML，deck 等其它形态豁免。
    """
    audited = 0
    unmarked = 0
    problems: list[str] = []
    for html_path in published_products():
        doc = html_path.read_text(encoding="utf-8")
        if 'name="engine-render"' not in doc:
            unmarked += 1
            continue
        audited += 1
        rel = html_path.relative_to(ROOT).as_posix()
        for problem in reference_problems(doc):
            problems.append(f"{rel}：{problem}")
    if audited == 0:
        return "SKIP", "无经报告渲染器的发布物"
    detail = f"审计 {audited} 份"
    if unmarked:
        detail += f"（另有 {unmarked} 份无渲染标记产物不纳入本门禁：汇总页／呈现件／自测件按设计豁免，遗留件登记于 verification/SKILL.md 接受边界）"
    return ("FAIL" if problems else "OK"), detail + (
        "；" + "；".join(problems[:3]) + ("…" if len(problems) > 3 else "")
        if problems else "")


def check_summary() -> tuple[str, str]:
    """汇总页一致性：content/index.html 必须由 build_summary 生成且为最新（防手改／陈旧）。"""
    from engine.tools import build_summary
    ok, detail = build_summary.check()
    return ("OK" if ok else "FAIL"), detail


def check_independence(base: Path | None = None) -> tuple[str, str]:
    """发布物外部独立性（蓝图 §1.2）：不得残留外部 repo 链接／名称／编号与未登记域名。"""
    root = (base / "content") if base is not None else ROOT / "content"
    problems, scanned, archived = report_problems(root)
    detail = f"扫描内容层 {scanned} 份＋归档 {archived} 份"
    return ("FAIL" if problems else "OK"), detail + (
        "；" + "；".join(problems[:4]) + ("…" if len(problems) > 4 else "") if problems else "")


def check_report_uniqueness(base: Path | None = None) -> tuple[str, str]:
    """报告唯一性与命名：regions 报告须 `YYYY-MM-DD-<slug>`；同目录同主题仅一份。

    行业视图（industries）暂不强制日期前缀（基线件形态豁免），但同主题多日期版本并存同样拦截；
    无日期前缀文件不参与唯一性分组（md/html 配对不算重复）。
    """
    content = (base / "content") if base is not None else ROOT / "content"
    if not content.exists():
        return "SKIP", "内容层尚未产出"
    dated: dict[tuple[str, str], list[str]] = {}
    naming: list[str] = []
    files = 0
    for path in sorted(p for p in content.rglob("*") if p.is_file()):
        rel_parts = path.relative_to(content).parts
        if "reports" not in rel_parts or path.suffix not in (".md", ".html"):
            continue
        if path.name in NON_REPORT_NAMES:
            continue
        rel = path.relative_to(content).as_posix()
        scope = "regions" if "regions" in rel_parts else "industries"
        match = REPORT_FILE_RE.match(path.name)
        if match is None:
            if scope == "regions":
                naming.append(rel)
            continue
        dated.setdefault((rel_parts[0], match.group("slug")), []).append(rel)
        files += 1
    duplicates = [f"{key[0]}/{key[1]}：{sorted(names)}"
                  for key, names in sorted(dated.items()) if len(names) > 1]
    problems = [f"命名不符 {n}" for n in naming[:5]] + [f"多版本并存 {d}" for d in duplicates[:5]]
    detail = f"报告 {files} 份／主题 {len(dated)}"
    return ("FAIL" if problems else "OK"), detail + ("；" + "；".join(problems) if problems else "")


def check_governance_ledger() -> tuple[str, str]:
    """治理台账机器判据：结构合法 + 无超时未闭 + 无重复未升级 + 无待处理回归。

    台账缺失（骨架期）按既有口径 SKIP，不伪造绿灯；一旦建立即受约束。
    """
    if not governance.STATE_PATH.is_file():
        return "SKIP", "治理台账尚未建立（首次必治时创建）"
    try:
        doc = governance.load()
        problems = governance.validate(doc)
        sess = doc["session"]
        n_open = len(governance.open_gaps(doc))
        # 常量一致性：台账里的预算/上限必须与代码常量同源，
        # 否则「手改 limit 放大」就能让预算永不触发（等同绕过 R1/R2）。
        for key, want in (("round_limit", governance.ROUND_LIMIT),
                          ("repeat_limit", governance.REPEAT_LIMIT),
                          ("max_cycles", governance.CYCLE_LIMIT)):
            if doc.get(key) != want:
                problems.append(
                    f"{key}={doc.get(key)!r} 与代码常量 {want} 不一致：台账可能被手改")
        # R1：轮次预算**无条件**校验——没有未闭项却空转到越界同样违规。
        limit = doc.get("round_limit")
        if (isinstance(limit, int) and not isinstance(limit, bool)
                and sess.get("round", 0) >= limit
                and sess.get("phase") not in ("done", "escalated")):
            problems.append(
                f"自动推进步数已达上限：round={sess.get('round')} >= limit={limit}，"
                f"且会话未终态——任何情况下都不得再自动推进，必须升级人工")
        # R2：同一 gap 累计复现满上限却未升级（终局项不计）。
        rlimit = doc.get("repeat_limit")
        for g in governance.open_gaps(doc):
            if isinstance(rlimit, int) and not isinstance(rlimit, bool) \
                    and g["occurrences"] >= rlimit:
                problems.append(
                    f"{g['gap_id']} 累计复现 {g['occurrences']} 次未升级："
                    f"必须转人工裁定")
        # R3（真回归）：机器门禁由绿转红的项未处置。
        if sess.get("regressed"):
            problems.append("存在真回归未处置：门禁出现由绿转红的项，须人工裁定")
        # 口径冲突：审计无未闭项但机器判据仍红。
        if (n_open == 0 and sess.get("last_verify") == "fail"
                and sess.get("phase") not in ("done", "escalated")):
            problems.append("口径冲突：无未闭 gap 但最近 verify 为 fail，须人工裁定")
        # 终态一致性：done/escalated 不得留有未闭项；收敛必须建立在机器校验为绿之上。
        if sess.get("phase") in ("done", "escalated") and n_open:
            problems.append(
                f"终态不一致：phase={sess.get('phase')} 却仍有 {n_open} 个未闭 gap")
        if (sess.get("phase") == "done"
                and sess.get("last_verify") != "ok"):
            problems.append("终态不一致：done 但 last_verify 不是 ok（不得把红当成绿）")
        detail = (f"未闭 {n_open}／总计 {len(doc['gaps'])}；"
                  f"phase={sess['phase']} round={sess['round']}")
    except Exception as exc:  # noqa: BLE001 - 损坏台账必须 FAIL，不得拖垮整体
        return "FAIL", f"台账不可读或结构异常：{type(exc).__name__}: {exc}"
    return ("FAIL" if problems else "OK"), detail + (
        "；" + "；".join(problems[:4]) if problems else "")


def _theme_check() -> tuple[str, str]:
    profiles = sorted(policy.THEMES_DIR.glob("*/profile.json"))
    if not profiles:
        return "SKIP", "尚未配置主题"
    problems = policy.check_themes()
    detail = f"主题 {len(profiles)} 个"
    return ("FAIL" if problems else "OK"), (detail + "；" + "；".join(problems[:3])
                                              if problems else detail)


def check_audit_basis() -> tuple[str, str]:
    """检查项级闭集基线：结构合法、与台账同源，且历史 gap 均已绑定登记检查项。"""
    try:
        basis = governance.load_basis()
    except Exception as exc:  # noqa: BLE001 - 基线不可读必须 FAIL，不得静默
        return "FAIL", f"审计基线不可读：{type(exc).__name__}: {exc}"
    problems = governance.basis_problems(basis)
    doc = governance.load()
    if doc.get("basis_version") != basis.get("version"):
        problems.append(
            f"台账 basis_version={doc.get('basis_version')!r} 与基线 "
            f"{basis.get('version')!r} 不同源")
    known = governance.check_ids(basis)
    unbound = [g["gap_id"] for g in doc.get("gaps", [])
               if g.get("check_id") not in known]
    if unbound:
        problems.append(
            f"{len(unbound)} 条 gap 未绑定登记检查项：{unbound[:3]}")
    n_checks = len(known)
    detail = (f"基线 {basis.get('version')}／维度 {len(basis.get('dimensions', []))}／"
              f"检查项 {n_checks}；台账 basis_version={doc.get('basis_version')}")
    return ("FAIL" if problems else "OK"), detail + (
        "；" + "；".join(problems[:3]) if problems else "")


def check_registry_tier() -> tuple[str, str]:
    """登记源 tier 自报一致性：registry.tier 须等主题白名单 tier（防自报越级）。"""
    problems = policy.registry_tier_problems()
    total = policy.registry_source_count()
    detail = f"登记源 {total} 条"
    if problems:
        return "FAIL", detail + "；" + "；".join(problems[:3]) \
            + ("…" if len(problems) > 3 else "")
    return "OK", detail + "；tier 与白名单一致"


def run_all() -> dict:
    checks: list[tuple[str, str, object]] = [
        ("contracts", "契约 C0–C8 与不变量", contracts.self_test),
        ("policy", "来源政策唯一裁决", policy.self_test),
        ("source_match", "采集路由与核验动作", _import_self_test("engine.tools.source_match")),
        ("gates", "阶段门 G1–G5", gates.self_test),
        ("ledger", "台账哈希链", ledger.self_test),
        ("ledger_merge", "台账并发缝合", ledger_merge.self_test),
        ("fingerprint", "产物指纹", fingerprint.self_test),
        ("snapshots", "快照登记核验", snapshots.self_test),
        ("report_render", "报告渲染与一致性", _import_self_test("engine.tools.report_render")),
        ("review", "复盘登记与召回", _import_self_test("engine.tools.review")),
        ("retrieval", "缺口补证工单一致性", _import_self_test("engine.tools.retrieval")),
        ("checklists", "人工清单勾选解析", _import_self_test("engine.tools.checklists")),
        ("plan", "执行单与阶段绑定", sched_plan.self_test),
        ("store", "契约版本化归档", _import_self_test("engine.scheduler.store")),
        ("state", "状态机与续跑", sched_state.self_test),
        ("rehearsal", "编排演练（含 G2 拦截）", runner.self_test),
        ("model", "编排状态机不变量穷举", _import_self_test("engine.scheduler.model_check")),
        ("formal_tlc", "TLC 形式化背书（正/反两例）", _import_self_test("engine.verification.tlc")),
        ("aggregation", "行业聚合编排", _import_self_test("engine.tools.aggregate_industry")),
        ("llm_gate", "LLM 通道硬门禁", _import_self_test("engine.agents.llm_gate")),
        ("agents", "CrewAI 七单元装配", _import_self_test("engine.agents.roles")),
        ("crew", "CrewAI 顺序 crew 装配", _import_self_test("engine.agents.crew")),
        ("independence", "发布物外部独立性自检", _import_self_test("engine.tools.independence")),
        ("skeleton", "报告骨架与注册表逐字一致", skeleton.self_test),
        ("blueprint_parity", "蓝图表格↔代码常量一致（唯一事实源）",
         _import_self_test("engine.verification.blueprint_parity")),
        ("governance", "治理闭环台账与收敛判定", governance.self_test),
        ("gov_model", "治理闭环收敛穷举（无环/预算有界）",
         _import_self_test("engine.verification.governance_model")),
        ("gov_formal", "治理闭环 TLC 正反两例", gov_model.formal_self_test),
    ]
    results = []
    passed = True
    for name, desc, fn in checks:
        try:
            code = fn()
            code = 0 if code is None else int(code)
            error = None
        except Exception as exc:  # noqa: BLE001 - 汇总层必须兜住断言失败
            code, error = 1, f"{type(exc).__name__}: {exc}"
        ok = code == 0
        passed = passed and ok
        results.append((name, desc, "OK" if ok else f"FAIL {error or ''}"))

    for name, desc, (status, detail) in [
        # 必须最先执行：e2e 合成 run 自带违规教学样本，跑完即清理，
        # 否则会被其后的 run_products / evidence_audit 当合规产物误报。
        ("e2e_regression", "端到端回归（夹具/主题零代码）", check_e2e_regression()),
        ("ledger_condition", "台账对账条件检查", check_ledger_condition()),
        ("matrix_dimensions", "矩阵维度段合法性", check_matrix_dimensions()),
        ("report_uniqueness", "报告唯一性与命名", check_report_uniqueness()),
        ("protected_assets", "核心资产存在性", check_protected_assets()),
        ("content_layer", "内容层存在性", check_content_layer()),
        ("content_render", "内容层双份产物一致性", check_content_render()),
        ("summary", "汇总页生成一致性", check_summary()),
        ("reference_links", "来源引用链接完整性", check_reference_links()),
        ("themes", "主题白名单可解析", _theme_check()),
        ("registry_tier", "登记源 tier 与白名单一致", check_registry_tier()),
        ("audit_basis", "闭集审计基线与台账同源", check_audit_basis()),
        ("checklists", "人工清单留痕", checklists.check_manual_checklists()),
        ("run_products", "运行产物跨契约复验", check_run_products()),
        ("gov_ledger", "治理台账合法性与收敛约束", check_governance_ledger()),
        ("evidence_audit", "证据强度对抗审计", check_evidence_audit()),
        ("independence", "发布物外部独立性", check_independence()),
    ]:
        ok = status != "FAIL"
        passed = passed and ok
        results.append((name, desc, f"{status} {detail}"))

    print("== engine 平台门禁 ==")
    for name, desc, status in results:
        print(f"[{status:<4}] {name:<18} {desc}")
    print(f"== {'全部通过' if passed else '存在失败'} ==")
    return {"passed": passed, "results": results}


def check_evidence_audit() -> tuple[str, str]:
    """证据强度对抗审计：数字/日期在快照中无据（W7/W5）即 FAIL；其余只计数。"""
    from engine.tools import evidence_audit as ea

    hard: list[str] = []
    soft = {"W6换算未标注": 0, "W2锚点过短": 0, "W6纪年换算": 0,
            "W4非官方类型": 0, "W3单源官方": 0, "W8多源缺口径": 0}
    total_findings = 0
    # runtime 不入库：缺失（冷启动）时按既有口径 SKIP，不得抛异常（对齐 run_dirs():73-75）。
    bases = sorted(ea.RUNS_DIR.iterdir()) if ea.RUNS_DIR.is_dir() else []
    if not bases:
        return "SKIP", "运行期目录为空（runtime 不入库）"
    for base in bases:
        if base.name.startswith("verify-"):
            continue
        if not (base / "1" / "C4.json").exists():
            continue
        rep = ea.audit_run(base.name)
        if rep is None:
            continue
        for f in rep["findings"]:
            total_findings += 1
            for w in f["why"]:
                key = w.split(":")[0].split("(")[0]
                if key in ("W7无据", "W5日期无据"):
                    hard.append(f"{rep['run_id']}/{f['claim_id']}:{w}")
                elif key in soft:
                    soft[key] += 1
    if hard:
        return "FAIL", (f"真无据 {len(hard)} 条（" + "；".join(hard[:4])
                        + ("…" if len(hard) > 4 else "") + "）")
    detail = "；".join(f"{k} {v}" for k, v in soft.items() if v)
    return "OK", f"薄弱项合计 {total_findings}（{detail}）；真无据 0"


def _data_layer_snapshot() -> dict[str, str]:
    """生产数据层快照（data/processed 全树 + 台账文件）：用于证明门禁自身零污染。"""
    import hashlib

    snap: dict[str, str] = {}
    targets = [ROOT / "data" / "processed", ROOT / "engine" / "run_log" / "ledger.jsonl"]
    for target in targets:
        if target.is_file():
            snap[target.relative_to(ROOT).as_posix()] = hashlib.sha256(
                target.read_bytes()).hexdigest()
        elif target.is_dir():
            for f in sorted(target.rglob("*")):
                if f.is_file():
                    snap[f.relative_to(ROOT).as_posix()] = hashlib.sha256(
                        f.read_bytes()).hexdigest()
    return snap


def check_e2e_regression() -> tuple[str, str]:
    """端到端回归门禁：让「底座绿、e2e 红」的资产失效无法潜伏。

    背景：G1（e2e theme 夹具硬编码）曾在 verify 全绿下长期潜伏，直到手跑才暴露。
    本门禁把轻量 e2e 集（doctor + 三主题 theme）并入聚合门禁；端到端回归为必过项，
    不接受环境变量旁路（旁路会让「底座绿」失去完整性背书）。
    """
    import subprocess
    import sys

    script = ROOT / "engine" / "verification" / "scripts" / "drive_e2e.py"
    if not script.is_file():
        return "FAIL", f"缺少驱动脚本：{script}"
    modes = (("doctor",), ("theme", "economy"), ("theme", "japan"),
             ("theme", "technology"))
    before = _data_layer_snapshot()
    failures: list[str] = []
    for args in modes:
        proc = subprocess.run([sys.executable, str(script), *args],
                              capture_output=True, text=True, encoding="utf-8",
                              errors="replace")
        if proc.returncode != 0:
            tail = [ln for ln in (proc.stdout or "").splitlines() if ln.strip()][-2:]
            failures.append(f"{' '.join(args)} rc={proc.returncode}｜{' / '.join(tail)}")
    detail = f"modes={len(modes)}"
    if failures:
        return "FAIL", detail + "；" + "；".join(failures[:3])
    # 必须清理：合成 run（verify-*）含故意违规的教学样本（block/gap），留在运行期
    # 会被 run_products 当合规产物复验而误报（实证见治理评审 2027-01-01-bi-zhi-6）；
    # 其 RUN_ACCEPTED/RECEIPT 事件同写真库，须一并清账，否则每跑一次门禁即污染台账。
    subprocess.run([sys.executable, str(script), "cleanup"],
                   capture_output=True, text=True)
    ledger.compact(drop=lambda e: 'verify-' in e.get('run_id', ''))
    # 零残留（合成 run 隔离的机器背书）：门禁自身不得改动生产数据层，
    # 否则「跑一次门禁就多一处污染」会反复制造假 gap（历史 G-B/registry 复现即此类）。
    after = _data_layer_snapshot()
    drift = sorted(
        [f"新增 {k}" for k in after if k not in before]
        + [f"删除 {k}" for k in before if k not in after]
        + [f"变更 {k}" for k in after if k in before and after[k] != before[k]])
    if drift:
        return "FAIL", detail + "；生产数据层残留/漂移 " + "；".join(drift[:3])
    return "OK", detail + "；数据层零残留"


def self_test() -> int:
    outcome = run_all()
    assert outcome["passed"], outcome
    print("[OK] 聚合门禁自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
