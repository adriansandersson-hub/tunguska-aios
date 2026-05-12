# Tunguska Signal — MVP Plan

## First Priority: Proof Scene

Before the full demo, prove one small scene called Detector Walk.

**Detector Walk:** A third-person character walks through a foggy forest, raises a visible detector, receives a signal, identifies a dangerous Static Field anomaly, avoids it, reaches an abandoned house, finds a signal object, and hears the first strange audio fragment.

Target length: 2 to 4 minutes.

Level name: `L_Tunguska_ProofScene`

This prototype exists to prove the core feeling before the project grows.

## MVP Scope — Includes

- Third-person controller
- Close, heavy camera
- Flashlight
- Pistol and AK-74U
- Basic shooting
- Visible detector object
- Anomaly detection
- Artifact detection
- Audio-reader mode
- One forest-heavy zone
- Abandoned village houses
- One small research facility
- Mercenary text dialogue
- One to two dangerous anomalies
- Radio or uplink ending
- Cliffhanger

## MVP Scope — Excludes

- Multiplayer
- Full open world
- Vehicles
- Crafting
- Hunger and thirst systems
- Complex inventory
- Faction system
- Base building
- Voice acting
- Multiple endings
- Advanced ballistics
- Large underground lab
- Many enemy types
- Full economy
- Long RPG progression

## Build Phases

**Phase 0 — Project Setup**
Unreal project structure, input actions, folders, first test map.

**Phase 1 — Player Controller and Camera**
Third-person character, close camera, grounded movement, flashlight, basic interaction trace.

**Phase 2 — Forest Blockout**
Small linear-open forest path with fog, wet ground, pine silhouettes, broken road, abandoned house, anomaly area, and signal object.

**Phase 3 — Visible Detector V0**
Physical held object reacting through signal strength, beep rate, glow, direction, and instability.

**Phase 4 — Static Field Anomaly**
Warning radius, danger radius, detector warning, subtle visual distortion, low electrical hum, damage if entered.

**Phase 5 — Signal Object and Audio-Reader**
Detectable object, inspection, short distorted audio fragment, small objective update.

**Phase 6 — Proof Scene Objective Flow**
Simple objective text guiding through the full proof scene loop.

## Objective Flow

1. Move deeper into the forest.
2. Raise the detector.
3. Locate the signal source.
4. Avoid the anomaly.
5. Investigate the abandoned house.
6. Recover the signal trace.
7. Reestablish contact.

## Suggested Unreal Folder Structure

```
Content/
├── Blueprints/
├── Characters/
├── Detector/
├── Anomalies/
├── Interactables/
├── UI/
├── Audio/
├── Levels/
├── Materials/
└── Environment/
```

## Key Blueprint Classes

- `BP_Detector`
- `BPI_Detectable`
- `BP_SignalSource`
- `BP_Anomaly_StaticField`
