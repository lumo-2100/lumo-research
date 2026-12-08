#!/usr/bin/env python3
"""Push 前脱敏硬门：拦截本机路径、密钥、旧署名、疑似私钥/钱包地址与内部元数据。"""
from __future__ import annotations
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "__pycache__"}
SELF = Path(__file__).resolve()
RULES = [
    ("本机绝对路径", re.compile(r"/Users/[A-Za-z0-9._-]+|~/Desktop", re.I)),
    ("私有仓或个人账号名", re.compile(r"\b(?:alpha-hunter|content-workbench|ai-context|personal-agent-os|lumo-grokbot-skills|published-corpus|fanfan09132022-arch)\b", re.I)),
    ("旧署名或串台名", re.compile(r"Partrick_btc|胖星|洛谦Lumo", re.I)),
    ("内部工作流字段", re.compile(r"\b(?:skill_run_id|selected_variant|9-image-creator/output)\b")),
    ("疑似密钥或Token", re.compile(r"(?:gho_|ghp_|github_pat_|sk-[A-Za-z0-9]|AIza[A-Za-z0-9]|ntn_|secret_)[A-Za-z0-9_-]{8,}")),
    ("疑似EVM地址", re.compile(r"\b0x[a-fA-F0-9]{40}\b")),
]

hits = []
for p in sorted(ROOT.rglob("*")):
    if not p.is_file() or p.resolve() == SELF or any(d in p.parts for d in SKIP_DIRS):
        continue
    if p.suffix.lower() not in {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".js", ".ts", ".mjs", ".sh"}:
        continue
    text = p.read_text(encoding="utf-8", errors="ignore")
    for ln, line in enumerate(text.splitlines(), 1):
        for label, pat in RULES:
            m = pat.search(line)
            if m:
                hits.append(f"{p.relative_to(ROOT)}:{ln} [{label}] {m.group(0)[:40]}")

if hits:
    print("✗ 脱敏门拦截，禁止推送：\n  " + "\n  ".join(hits[:20]), file=sys.stderr)
    sys.exit(2)
print(f"✓ 脱敏扫描通过（{ROOT.name}，0 违规）")
