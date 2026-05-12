# Decisions Log

Append-only. Never delete entries. Add newest at the top.

---

## 2026-05-12 — AIOS setup completed: CLAUDE.md, slash commands, CLI helpers, Phase 1-5 scripts

**Decision:** Complete the tunguska-aios AIOS layer with CLAUDE.md, Claude Code slash commands, CLI helpers, and additional Unreal Python scripts for upcoming build phases.

**Why:** The project brain was missing the Claude Code-specific entry point (CLAUDE.md), the four planned slash commands (/onboard-tunguska, /audit-tunguska, /level-up-tunguska, /scope-guard), and all CLI helpers. The Unreal Python scripts only covered Phase 0 audit tasks — Phase 2-5 placeholder/setup scripts were missing.

**What it includes:** CLAUDE.md at repo root; .claude/commands/ with four slash commands; scripts/cli/ with status.sh, log-decision.sh, new-session.sh; scripts/unreal-python/ additions: setup_atmosphere.py, spawn_anomaly_placeholder.py, report_signal_sources.py.

---

## 2026-05-12 — AIOS repo created

**Decision:** Create a shared GitHub repo (`tunguska-aios`) as the project brain for Tunguska Signal.

**Why:** Both brothers working on separate machines. Shared markdown context + scripts + decisions log solves coordination without needing live calls. Codex in VS Code reads the context files via @ mentions.

**What it includes:** context/, decisions/, scripts/unreal-python/, scripts/cli/, reports/, prompts/

**Tool choice:** Codex (VS Code) as primary AI assistant. Claude Code on Adrian's machine for strategy. No MCP, no Remote Control API, no automation yet.

---
