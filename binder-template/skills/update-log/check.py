#!/usr/bin/env python3
"""比对 Binder 自身规则与系统 Skill 的文件快照。

用法：
  python -B check.py diff [--json]        对比基线，列出新增/变动/删除；有差异退出码 2
  python -B check.py snapshot             用当前文件刷新基线
  python -B check.py init --zip <ZIP>     以备份 ZIP 中的旧状态重建基线
"""
import argparse
import hashlib
import json
import os
import sys
import zipfile
from datetime import datetime
from pathlib import Path

BOT_DIR = Path(__file__).resolve().parents[2]
SKILLS_SRC = Path.home() / ".agents" / "skills"
BASELINE = BOT_DIR / "memory" / "update-baseline.json"

WATCHED_FILES = ("SOUL.md", "MEMORY.md")
WATCHED_SKILLS = ("nb-obsidian-save", "nb-obsidian-capture", "nb-obsidian-tender", "nb-precise-naming")
EXCLUDE_DIRS = {"__pycache__", ".git", "node_modules", ".pytest_cache", ".venv", "venv"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def snapshot_current() -> dict:
    files = {}
    for name in WATCHED_FILES:
        p = BOT_DIR / name
        if p.is_file():
            files[name] = sha256_file(p)
    for skill in WATCHED_SKILLS:
        root = SKILLS_SRC / skill
        if not root.is_dir():
            continue
        for p in sorted(root.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(root)
            if any(part in EXCLUDE_DIRS for part in rel.parts):
                continue
            files[f"{skill}/{rel.as_posix()}"] = sha256_file(p)
    return files


def snapshot_from_zip(zip_path: Path) -> dict:
    files = {}
    with zipfile.ZipFile(zip_path) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            name = info.filename.replace("\\", "/")
            if name.startswith("binder/") and name[len("binder/"):] in WATCHED_FILES:
                files[name[len("binder/"):]] = sha256_bytes(zf.read(info))
            elif name.startswith("skills/"):
                parts = name.split("/")
                if len(parts) >= 3 and parts[1] in WATCHED_SKILLS:
                    files["/".join(parts[1:])] = sha256_bytes(zf.read(info))
    return files


def load_baseline() -> dict:
    if not BASELINE.is_file():
        return {}
    with BASELINE.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def write_baseline(files: dict, source: str = "current") -> None:
    payload = {
        "updated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "source": source,
        "files": dict(sorted(files.items())),
    }
    BASELINE.parent.mkdir(parents=True, exist_ok=True)
    tmp = BASELINE.with_suffix(".json.tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    os.replace(tmp, BASELINE)


def compare(old: dict, new: dict) -> dict:
    old_keys, new_keys = set(old), set(new)
    return {
        "changed": sorted(k for k in old_keys & new_keys if old[k] != new[k]),
        "added": sorted(new_keys - old_keys),
        "removed": sorted(old_keys - new_keys),
        "unchanged": len(old_keys & new_keys & {k for k in new_keys if old.get(k) == new[k]}),
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Binder 规则与 Skill 快照比对")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_diff = sub.add_parser("diff")
    p_diff.add_argument("--json", action="store_true")
    sub.add_parser("snapshot")
    p_init = sub.add_parser("init")
    p_init.add_argument("--zip", required=True)
    args = ap.parse_args()

    if args.cmd == "snapshot":
        cur = snapshot_current()
        write_baseline(cur)
        print(f"baseline updated: {len(cur)} files")
        return 0

    if args.cmd == "init":
        zpath = Path(args.zip)
        files = snapshot_from_zip(zpath)
        write_baseline(files, source=f"zip:{zpath.name}")
        print(f"baseline initialized from {zpath.name}: {len(files)} files")
        return 0

    base = load_baseline()
    if not base.get("files"):
        msg = "no baseline; run init or snapshot first"
        print(json.dumps({"error": msg}, ensure_ascii=False) if args.json else msg)
        return 3
    result = compare(base["files"], snapshot_current())
    changed_any = result["changed"] or result["added"] or result["removed"]
    if args.json:
        print(json.dumps({
            "baseline_updated_at": base.get("updated_at"),
            **result,
        }, ensure_ascii=False))
    else:
        print(f"baseline {base.get('updated_at')} ({base.get('source')})")
        for k in result["changed"]:
            print(f"changed {k}")
        for k in result["added"]:
            print(f"added {k}")
        for k in result["removed"]:
            print(f"removed {k}")
        if not changed_any:
            print(f"no changes ({result['unchanged']} files)")
    return 2 if changed_any else 0


if __name__ == "__main__":
    sys.exit(main())
