"""
Run inside Unreal Editor Python console.
Checks assets in /Game/ against Tunguska Signal naming conventions.
Flags assets that don't follow the expected prefix rules.
"""

import unreal

PREFIXES = {
    "Blueprint": "BP_",
    "StaticMesh": "SM_",
    "SkeletalMesh": "SK_",
    "Material": "M_",
    "MaterialInstance": "MI_",
    "Texture2D": "T_",
    "SoundWave": "S_",
    "SoundCue": "SC_",
    "ParticleSystem": "PS_",
    "NiagaraSystem": "NS_",
    "DataTable": "DT_",
    "AnimSequence": "AS_",
    "AnimBlueprint": "ABP_",
}

asset_registry = unreal.AssetRegistryHelpers.get_asset_registry()
all_assets = asset_registry.get_assets_by_path("/Game", recursive=True)

violations = []

for asset_data in all_assets:
    cls = asset_data.asset_class_path.asset_name
    name = asset_data.asset_name

    expected_prefix = PREFIXES.get(str(cls))
    if expected_prefix and not str(name).startswith(expected_prefix):
        violations.append(f"  [{cls}] {name}  →  should start with {expected_prefix}")

if violations:
    print(f"\n--- Naming Violations ({len(violations)}) ---\n")
    for v in violations:
        print(v)
else:
    print("\nAll assets follow naming conventions.")

print("\n--- Done ---")
