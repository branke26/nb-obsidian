#!/usr/bin/env python3
"""规则面残留扫描：按本次改动提供的旧词或旧路径，检查规则副本是否同步。

用法：
  python -B rule_scan.py --term "旧词" [--term "旧路径"] [--json]

扫描范围按目录动态发现，不写死单文件：
- 库根 *.md（含 AGENTS.md、SYSTEM_MANIFEST.md、系统说明与维护手册）
- Binder 目录顶层 *.md 与 skills/ 整棵目录
- 规则文档（库根 *.md、Binder 顶层 *.md）里提到的所有 nb-* Skill 加上 nb-obsidian-*，每个 Skill 整棵目录（新增子目录、未来新 Skill 自动纳入）

退出码：0 无命中，1 有命中，2 参数或路径错误。
"""
import argparse
import json
import os
import re
import stat
import sys
from pathlib import Path

BOT_DIR = Path(__file__).resolve().parents[2]
SKILLS_SRC = Path.home() / ".agents" / "skills"
EXCLUDE_DIRS = {"__pycache__", ".git", "node_modules", ".pytest_cache", ".venv", "venv"}
MAX_BYTES = 5 * 1024 * 1024


def vault_root() -> Path:
    env = os.environ.get("OBSIDIAN_VAULT_PATH")
    if env:
        return Path(env)
    return Path.home() / "Desktop" / "Obsidian"


def walk_files(root: Path):
    if not root.is_dir():
        return []
    out = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root)
        if any(part in EXCLUDE_DIRS for part in rel.parts):
            continue
        out.append(p)
    return out


def collect():
    groups = []
    vault = vault_root()
    groups.append(("vault", vault, sorted(p for p in vault.glob("*.md") if p.is_file())))
    groups.append(("binder", BOT_DIR, sorted(p for p in BOT_DIR.glob("*.md") if p.is_file())))
    skills_root = BOT_DIR / "skills"
    groups.append(("binder-skills", skills_root, walk_files(skills_root)))
    names = {d.name for d in SKILLS_SRC.glob("nb-obsidian-*") if d.is_dir()}
    for doc in list(vault.glob("*.md")) + list(BOT_DIR.glob("*.md")):
        text = read_text(doc)
        if text:
            names.update(re.findall(r"\bnb-[a-z0-9]+(?:-[a-z0-9]+)*\b", text))
    for name in sorted(names):
        d = SKILLS_SRC / name
        if d.is_dir():
            groups.append((f"user-skill:{name}", d, walk_files(d)))
    return groups


def read_text(path: Path):
    try:
        if path.stat().st_size > MAX_BYTES:
            return None
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError):
        return None


def main():
    ap = argparse.ArgumentParser(description="规则面残留扫描")
    ap.add_argument("--term", action="append", required=True, help="旧词、旧路径或正则；可重复")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    try:
        pattern = re.compile("|".join(args.term), re.IGNORECASE)
    except re.error as exc:
        print(f"无效的 --term 正则：{exc}", file=sys.stderr)
        return 2

    groups = collect()
    if not groups:
        print("未找到扫描范围", file=sys.stderr)
        return 2

    # Check binder skill copies/junctions for stale drift against skills/
    junction_warnings = []
    src_root = BOT_DIR / "skills"
    src_bytes = {
        f.relative_to(src_root).as_posix(): f.read_bytes()
        for f in walk_files(src_root)
    } if src_root.is_dir() else {}
    for sub in (".agents/skills", ".claude/skills"):
        p = BOT_DIR / sub
        if not p.exists():
            continue
        info = p.lstat()
        is_link = stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & 0x400)
        if is_link:
            continue
        dst_bytes = {f.relative_to(p).as_posix(): f.read_bytes() for f in walk_files(p)}
        drifted = sorted(k for k in (set(src_bytes) | set(dst_bytes)) if src_bytes.get(k) != dst_bytes.get(k))
        if drifted:
            junction_warnings.append(f"{p} (drifted: {', '.join(drifted)})")

    hits = []
    for label, root, files in groups:
        for path in files:
            text = read_text(path)
            if not text:
                continue
            try:
                rel = path.relative_to(root).as_posix()
            except ValueError:
                rel = path.name
            shown = f"[{label}] {rel}"
            for lineno, line in enumerate(text.splitlines(), 1):
                if pattern.search(line):
                    hits.append({"scope": label, "path": str(path), "file": shown,
                                 "line": lineno, "text": line.strip()})

    if args.json:
        print(json.dumps({
            "terms": args.term,
            "count": len(hits),
            "hits": hits,
            "junction_warnings": junction_warnings,
        }, ensure_ascii=False, indent=2))
    else:
        files_scanned = sum(len(f) for _, _, f in groups)
        print(f"扫描 {files_scanned} 个文件，命中 {len(hits)} 处")
        for w in junction_warnings:
            print(f"[JUNCTION-WARNING] 非联接副本目录: {w}")
        for h in hits:
            print(f"{h['file']}:{h['line']}: {h['text'][:200]}")
    return 1 if (hits or junction_warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
