"""
Run inside Unreal Editor Python console.
Phase 2 / Phase 4: spawns a trigger volume placeholder for the Static Field anomaly.

The placeholder is a BoxComponent-based actor with a clear label so you can
find it in the Outliner and replace it with BP_Anomaly_StaticField when that
Blueprint is built.

Drop this in the scene, then manually position it at the anomaly site on the
forest path — roughly 150-200m from player spawn along the route.

Safe to run multiple times (places a new actor each time — move or delete extras).
"""

import unreal

ANOMALY_LABEL = "PLACEHOLDER_StaticField_01"
SPAWN_LOCATION = unreal.Vector(5000.0, 2000.0, 100.0)  # adjust after placing
SPAWN_ROTATION = unreal.Rotator(0.0, 0.0, 0.0)

# Spawn a simple TriggerVolume as the placeholder geometry
trigger = unreal.EditorLevelLibrary.spawn_actor_from_class(
    unreal.TriggerVolume,
    SPAWN_LOCATION,
    SPAWN_ROTATION,
)
trigger.set_actor_label(ANOMALY_LABEL)

# Scale to represent the danger radius (~500cm radius sphere equivalent)
trigger.set_actor_scale3d(unreal.Vector(10.0, 10.0, 5.0))

print(f"Placed: {ANOMALY_LABEL}")
print(f"  Location: {SPAWN_LOCATION}")
print(f"  Scale: 10x10x5 (represents ~500cm warning zone)")
print("")
print("Next steps:")
print("  1. Move this volume to the anomaly site on the forest path.")
print("  2. When BP_Anomaly_StaticField is built, replace this volume with it.")
print("  3. The outer scale = warning radius (detector reacts).")
print("     The inner ~40% = danger radius (player takes damage).")
