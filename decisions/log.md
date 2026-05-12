# Decisions Log

Append-only. Never delete entries. Add newest at the top.

---

## 2026-05-12 — AIOS repo created

**Decision:** Create a shared GitHub repo (`tunguska-aios`) as the project brain for Tunguska Signal.

**Why:** Both brothers working on separate machines. Shared markdown context + scripts + decisions log solves coordination without needing live calls. Codex in VS Code reads the context files via @ mentions.

**What it includes:** context/, decisions/, scripts/unreal-python/, scripts/cli/, reports/, prompts/

**Tool choice:** Codex (VS Code) as primary AI assistant. Claude Code on Adrian's machine for strategy. No MCP, no Remote Control API, no automation yet.

---
