#!/usr/bin/env python3
"""Export sanitized Obsidian Knowledge System assets (rules, templates, skills, CLI, Binder template)
from the local live environment into this shareable Git repository.

Strictly excludes all private vault notes, personal MEMORY.md, BrAn.KE, local-env.md, secrets, and ZIPs.
"""
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
HOME = Path.home()
VAULT = HOME / "Desktop" / "Obsidian"
SKILLS_SRC = HOME / ".agents" / "skills"
BINDER_SRC = HOME / ".orca" / "bots" / "binder"

VAULT_SYSTEM_FILES = [
    "AGENTS.md",
    "CLAUDE.md",
    "SYSTEM_MANIFEST.md",
    ".gitignore",
]

EXPORT_SKILLS = [
    # 核心 2 件套
    "nb-obsidian-capture",
    "nb-obsidian-tender",
    # 可选增强 4 件套
    "nb-obsidian-save",
    "nb-precise-naming",
    "nb-outline-distiller",
    "nb-article-relation",
]

EXCLUDE_DIRS = {"__pycache__", ".git", "node_modules", ".pytest_cache", ".venv", "venv", "data", "_legacy"}
EXCLUDE_FILES = {"local-env.md", ".env", "keep.txt", "folders.txt", "settings.txt", "key.txt"}
SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    re.compile(r"gsk_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"(?i)bearer\s+[A-Za-z0-9._-]{20,}"),
]


def clean_dir(path: Path):
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def copy_tree_filtered(src: Path, dst: Path):
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if any(part in EXCLUDE_DIRS for part in rel.parts):
            continue
        if p.is_dir():
            continue
        name_low = p.name.casefold()
        if p.name in EXCLUDE_FILES or name_low.endswith((".pyc", ".pyo", ".log", ".zip")):
            continue
        if any(tok in name_low for tok in ("secret", "cookie", "credential", "password", ".env")):
            continue
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, out)


def write_templates():
    tdir = REPO / "templates"
    clean_dir(tdir)
    (tdir / "!Treasure.md").write_text(
        "\n| 编号 | 类型 | 内容 | 语境 | 关联 | 参考 |\n"
        "| --- | --- | --- | --- | --- | --- |\n",
        encoding="utf-8",
    )
    (tdir / "!Index-Raw.md").write_text(
        "\n| 编号 | 文件 | 主题 | 提要 |\n"
        "| --- | --- | --- | --- |\n",
        encoding="utf-8",
    )
    (tdir / "!Index-领域模板.md").write_text(
        "## 最近更新\n\n"
        "```dataview\n"
        'TABLE WITHOUT ID file.link AS "笔记", dateformat(file.mtime, "yyyy-MM-dd HH:mm") AS "修改时间"\n'
        'WHERE startswith(file.path, this.file.folder + "/") AND file.path != this.file.path\n'
        "SORT file.mtime DESC, file.name ASC\n"
        "LIMIT 5\n"
        "```\n\n"
        "## 内容列表\n\n"
        "```dataview\n"
        "TABLE WITHOUT ID\n"
        '  file.link AS "笔记",\n'
        '  choice(file.folder = this.file.folder, "—", replace(file.folder, this.file.folder + "/", "")) AS "子目录",\n'
        '  join(nonnull(list(type, status, source)), " · ") AS "标注",\n'
        '  dateformat(file.mtime, "yyyy-MM-dd") AS "更新"\n'
        'WHERE startswith(file.path, this.file.folder + "/") AND !startswith(file.name, "!Index-")\n'
        "SORT file.mtime DESC\n"
        "```\n\n"
        "## 主题浏览\n\n"
        "| 主题 | 笔记 |\n"
        "| --- | --- |\n"
        "| 示例主题 | |\n",
        encoding="utf-8",
    )
    (tdir / "YYYY-随记.md").write_text(
        "<!-- 思考捕获按日期置顶插入在此处，手写随记保留原样 -->\n",
        encoding="utf-8",
    )


def write_binder_template():
    bdir = REPO / "binder-template"
    clean_dir(bdir)
    if (BINDER_SRC / "SOUL.md").is_file():
        shutil.copy2(BINDER_SRC / "SOUL.md", bdir / "SOUL.md")
    (bdir / "MEMORY.template.md").write_text(
        "## 主人偏好与文字风格\n\n"
        "- 在此记录长期个人偏好（不抄写系统规则或表头规范，不存敏感信息或凭证）。\n\n"
        "## 挂起与未完事项\n\n"
        "目前没有已登记的挂起事项。\n\n"
        "## 巡检说明\n\n"
        "- 增量基线是 `memory/scan-state.json`。\n"
        "- 后台巡检只读，交互核清变化后再更新基线。\n",
        encoding="utf-8",
    )
    for skill_name in ("binder-ops", "update-log"):
        src = BINDER_SRC / "skills" / skill_name
        if src.is_dir():
            copy_tree_filtered(src, bdir / "skills" / skill_name)


def privacy_audit():
    issues = []
    for p in sorted(REPO.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(REPO).as_posix()
        if rel.startswith((".git/", "_local_backups/")) or rel.endswith(".zip"):
            continue
        if p.name == "MEMORY.md" or p.name == "local-env.md":
            issues.append(f"Forbidden private file exported: {rel}")
        try:
            txt = p.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(txt):
                issues.append(f"Potential secret pattern in {rel}")
    return issues


def main():
    # 1. Vault system docs (NEVER private notes)
    vdir = REPO / "vault"
    clean_dir(vdir)
    for fname in VAULT_SYSTEM_FILES:
        src = VAULT / fname
        if src.is_file():
            shutil.copy2(src, vdir / fname)

    # 2. Empty templates
    write_templates()

    # 3. Core + optional enhancement skills
    sdir = REPO / "skills"
    clean_dir(sdir)
    for name in EXPORT_SKILLS:
        src = SKILLS_SRC / name
        if src.is_dir():
            copy_tree_filtered(src, sdir / name)

    # 4. Sanitized Binder template
    write_binder_template()

    # 5. Privacy & secret gate
    issues = privacy_audit()
    if issues:
        print("PRIVACY AUDIT FAILED:", file=sys.stderr)
        for item in issues:
            print("  -", item, file=sys.stderr)
        sys.exit(1)

    exported = [
        p.relative_to(REPO).as_posix()
        for p in sorted(REPO.rglob("*"))
        if p.is_file() and not p.relative_to(REPO).as_posix().startswith((".git/", "_local_backups/")) and not p.name.endswith(".zip")
    ]
    print(f"Export complete & privacy audit passed: {len(exported)} files ready.")


if __name__ == "__main__":
    main()
