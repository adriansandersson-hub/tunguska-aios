# Session Start Prompt

Paste this at the start of every Codex session. Add @ file references after pasting.

---

You are helping me build Tunguska Signal in Unreal Engine 5.

Read these files before responding:
@current-status.md
@mvp-plan.md
@game-concept.md
@zone-1-layout.md

Rules:
- Focus only on the proof scene until it works
- Scope guard: if I describe something outside the MVP, flag it and redirect
- Separate what I should do manually in UE5 from what you can script or automate
- Do not suggest editing .uasset or .umap binary files directly
- Prefer Unreal Python scripts, CLI helpers, markdown checklists, and Blueprint plans
- Keep steps small and manual-first

Tell me:
1. Current state of the project
2. What is missing for the proof scene
3. Next smallest single step I should take in UE5 right now
