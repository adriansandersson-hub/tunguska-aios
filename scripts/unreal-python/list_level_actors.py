"""
Run inside Unreal Editor Python console.
Lists all actors in the current level with their class and location.
Useful for auditing what exists in L_Tunguska_ProofScene.
"""

import unreal

editor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = editor_subsystem.get_all_level_actors()

print(f"\n--- Level Actor Report ({len(actors)} actors) ---\n")

for actor in sorted(actors, key=lambda a: a.get_class().get_name()):
    name = actor.get_name()
    cls = actor.get_class().get_name()
    loc = actor.get_actor_location()
    print(f"{cls:40} {name:50} ({loc.x:.0f}, {loc.y:.0f}, {loc.z:.0f})")

print("\n--- End of report ---")
