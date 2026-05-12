# Tunguska Signal — Project Brain

## What This Repo Is

This is `tunguska-aios` — the project brain and tool layer for **Tunguska Signal**, a third-person anomaly exploration game built in Unreal Engine 5.

This repo does NOT contain the game. It contains:
- Project context and decisions
- Session prompts and slash commands
- Unreal Python scripts (run inside UE5 Editor)
- CLI helpers
- Audit and planning tools

The Unreal project lives separately as `TunguskaSignal` (not yet created as of Phase 0).

---

## The Game (One Paragraph)

Tunguska Signal is a grounded third-person Zonecore exploration game. The player is a deniable state contractor sent into a restricted Siberian zone to investigate unknown signals from abandoned research facilities. The signature mechanic is a visible physical detector. The zone is stronger than the player. The feeling is cold, wet, heavy, mysterious.

---

## Current Phase

**Pre-production / Phase 0 — Project Setup**

The Unreal project does not exist yet. The proof scene has not been built.

See `context/current-status.md` for the live status.

---

## The One Critical Milestone

**The Proof Scene** (`L_Tunguska_ProofScene`)

A player walks through a foggy forest, raises a visible detector, receives a signal, identifies one Static Field anomaly, avoids it, reaches an abandoned house, finds a signal object, hears the first audio fragment.

Target: 2–4 minutes. No combat. No enemies. No full inventory.

**This must work before anything else is built.**

---

## Active Constraints

1. Do not start Phase 2 before Phase 0 and Phase 1 are complete.
2. Do not import asset packs before the level is blocked out.
3. Do not build combat before the proof scene feeling is confirmed.
4. Do not build inventory, faction systems, or base building.
5. Do not start with MCP, Remote Control API, or live Unreal automation.
6. Keep the Unreal landscape at ~504m × 504m (505×505 resolution, scale 100/100/100). No 1km map yet.
7. Blueprints-first. Move to C++ only when systems are stable or performance demands it.

---

## Build Order

```
Phase 0  Unreal project structure, input actions, folders, first test map
Phase 1  Third-person character, close camera, grounded movement, flashlight, interaction trace
Phase 2  Forest blockout — fog, wet ground, pine silhouettes, broken road, abandoned house
Phase 3  Visible Detector V0 — held object, signal strength, beep rate, glow, instability
Phase 4  Static Field Anomaly — warning radius, damage, subtle visual distortion, hum
Phase 5  Signal Object + Audio-Reader — interaction, distorted audio fragment, objective update
Phase 6  Proof Scene Objective Flow — simple objective text through the full loop
```

Stop after Phase 6. Playtest. Only then expand toward combat and research station.

---

## File Map

| Path | Purpose |
|---|---|
| `context/current-status.md` | Live phase, what exists, next step — update every session |
| `context/game-concept.md` | Full design vision |
| `context/mvp-plan.md` | Scope, phases, Blueprint class names |
| `context/zone-1-layout.md` | Level layout and act structure |
| `context/assets.md` | Asset import log and placement rules |
| `decisions/log.md` | Append-only decisions log |
| `prompts/session-start.md` | Paste at start of every Codex session |
| `prompts/session-end.md` | Paste at end of every session |
| `scripts/unreal-python/` | Run these inside the UE5 Editor Python console |
| `scripts/cli/` | Run these from terminal |
| `reports/` | Session notes, audit outputs, screenshots |

---

## Slash Commands

| Command | Use |
|---|---|
| `/onboard-tunguska` | Orient a new session — reads status, reports what's built and what's next |
| `/audit-tunguska` | Scope and level audit — checks proof scene readiness, flags bloat |
| `/level-up-tunguska` | Decides the highest-value next step given current state |
| `/scope-guard` | Evaluates whether a new idea belongs in the proof scene, MVP, or never |

---

## Unreal Python Scripts (run inside UE5 Editor)

| Script | When to run |
|---|---|
| `create_project_folders.py` | Phase 0 — first time setting up content folders |
| `validate_asset_names.py` | Anytime — checks naming convention violations |
| `list_level_actors.py` | Anytime — audits actors in the current level |
| `setup_atmosphere.py` | Phase 0/2 — places directional light, fog, sky in test map |
| `spawn_anomaly_placeholder.py` | Phase 2/4 — drops a Static Field trigger volume placeholder |
| `report_signal_sources.py` | Phase 3/5 — lists all BP_SignalSource actors and locations |

---

## Rules for Working in This Repo

- Update `context/current-status.md` at the end of every session.
- Log every major decision in `decisions/log.md` (append at top, never delete).
- Do not edit `.uasset` or `.umap` binary files. Use Python scripts and Blueprint plans only.
- Do not add content that belongs in the game, not the AIOS (textures, meshes, etc.).
- Keep scripts small, focused, and safe to re-run.
