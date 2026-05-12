"""
Run inside Unreal Editor Python console.
Phase 0 / Phase 2 setup: places a Directional Light, Exponential Height Fog,
and Sky Atmosphere in the current level if they are not already present.

Safe to re-run — skips placement if actors of that type already exist.
"""

import unreal

editor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors = editor_subsystem.get_all_level_actors()

existing_classes = {actor.get_class().get_name() for actor in actors}

spawn_location = unreal.Vector(0.0, 0.0, 0.0)
spawn_rotation = unreal.Rotator(0.0, 0.0, 0.0)

# Directional Light (sun / overcast sky source)
if "DirectionalLight" not in existing_classes:
    dl = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.DirectionalLight,
        unreal.Vector(0, 0, 1000),
        unreal.Rotator(-45, -60, 0),
    )
    dl.set_actor_label("DirectionalLight_Sun")
    print("Placed: DirectionalLight_Sun")
else:
    print("Already exists: DirectionalLight")

# Exponential Height Fog (zone fog layer)
if "ExponentialHeightFog" not in existing_classes:
    fog = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.ExponentialHeightFog,
        spawn_location,
        spawn_rotation,
    )
    fog.set_actor_label("EHF_TunguskaFog")

    fog_component = fog.get_component_by_class(unreal.ExponentialHeightFogComponent)
    if fog_component:
        fog_component.set_editor_property("fog_density", 0.04)
        fog_component.set_editor_property("fog_height_falloff", 0.2)
        fog_component.set_editor_property("start_distance", 200.0)

    print("Placed: EHF_TunguskaFog (density 0.04, cold grey — tune in editor)")
else:
    print("Already exists: ExponentialHeightFog")

# Sky Atmosphere
if "SkyAtmosphere" not in existing_classes:
    sky = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.SkyAtmosphere,
        spawn_location,
        spawn_rotation,
    )
    sky.set_actor_label("SkyAtmosphere_Tunguska")
    print("Placed: SkyAtmosphere_Tunguska")
else:
    print("Already exists: SkyAtmosphere")

print("\nAtmosphere setup complete. Tune fog colour and density in editor.")
print("Target look: cold, blue-grey, low-contrast, heavy overcast.")
