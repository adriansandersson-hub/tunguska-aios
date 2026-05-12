"""
Run inside Unreal Editor Python console.
Phase 3 / Phase 5: lists all BP_SignalSource actors in the current level.

Used to verify that signal objects are placed at correct locations
before wiring up the detector logic.

Also reports any TriggerVolume actors labelled as anomaly placeholders.
"""

import unreal

editor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = editor_subsystem.get_all_level_actors()

signal_sources = []
anomaly_placeholders = []

for actor in actors:
    cls = actor.get_class().get_name()
    label = actor.get_actor_label()
    loc = actor.get_actor_location()

    if "SignalSource" in cls or "SignalSource" in label:
        signal_sources.append((label, cls, loc))

    if "StaticField" in label or "Anomaly" in label or "PLACEHOLDER" in label:
        anomaly_placeholders.append((label, cls, loc))

print("\n--- Signal Sources ---\n")
if signal_sources:
    for label, cls, loc in signal_sources:
        print(f"  {label:50}  [{cls}]  ({loc.x:.0f}, {loc.y:.0f}, {loc.z:.0f})")
else:
    print("  None found. Place BP_SignalSource actors in the level.")

print("\n--- Anomaly Placeholders / BP_Anomaly_StaticField ---\n")
if anomaly_placeholders:
    for label, cls, loc in anomaly_placeholders:
        print(f"  {label:50}  [{cls}]  ({loc.x:.0f}, {loc.y:.0f}, {loc.z:.0f})")
else:
    print("  None found. Run spawn_anomaly_placeholder.py to place one.")

print("\n--- Summary ---")
print(f"  Signal sources:         {len(signal_sources)}")
print(f"  Anomaly volumes:        {len(anomaly_placeholders)}")
print("\nProof scene needs: at least 1 signal source + 1 anomaly volume.")
