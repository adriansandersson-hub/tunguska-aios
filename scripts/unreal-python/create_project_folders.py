"""
Run inside Unreal Editor Python console.
Creates the standard Tunguska Signal content folder structure.
"""

import unreal

folders = [
    "/Game/Blueprints",
    "/Game/Characters",
    "/Game/Detector",
    "/Game/Anomalies",
    "/Game/Interactables",
    "/Game/UI",
    "/Game/Audio",
    "/Game/Levels",
    "/Game/Materials",
    "/Game/Environment",
    "/Game/Environment/Forest",
    "/Game/Environment/Buildings",
    "/Game/Environment/Props",
]

asset_tools = unreal.AssetToolsHelpers.get_asset_tools()

for folder in folders:
    if not unreal.EditorAssetLibrary.does_directory_exist(folder):
        unreal.EditorAssetLibrary.make_directory(folder)
        print(f"Created: {folder}")
    else:
        print(f"Already exists: {folder}")

print("Done. Folder structure ready.")
