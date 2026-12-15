"""Build a character WITHOUT Roblox installed.

new_character.py / build_avatar.py read the classic R6 body shapes from the Roblox install folder. Every bundled
character already carries those same shapes in its avatar.json, so this borrows them from one (default: red) and
then runs the normal builder. Works for painted outfits ("outfit" in the recipe) and bundled hats/hair.

    python tools/offline_character.py avatars_classic/gus.json
"""
import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import build_avatar  # noqa: E402
from rbx import composite, mesh, outfit  # noqa: E402

FILES = {"Torso": "meshes/torso", "Left Arm": "meshes/leftarm", "Right Arm": "meshes/rightarm",
         "Left Leg": "meshes/leftleg", "Right Leg": "meshes/rightleg", "Head": "heads/head"}


def fake_content(donor="red"):
    parts = json.load(open(os.path.join(ROOT, "assets", "avatars_classic", donor, "avatar.json")))["parts"]
    root = tempfile.mkdtemp(prefix="rbx_content_")
    for part, rel in FILES.items():
        p = parts[part]
        path = os.path.join(root, "avatar", rel + ".mesh")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        json.dump({k: p[k] for k in ("verts", "normals", "uvs", "faces")}, open(path, "w"))
    os.makedirs(os.path.join(root, "avatar", "compositing"), exist_ok=True)
    return root


def install(donor="red"):
    root = fake_content(donor)
    real = mesh.parse_mesh

    def parse(data):
        if data[:1] == b"{":
            return dict(json.loads(data), version="json")
        return real(data)

    composite.roblox_content_dir = lambda: root
    outfit.roblox_content_dir = lambda: root
    build_avatar.parse_mesh = parse
    outfit.parse_mesh = parse


if __name__ == "__main__":
    install()
    for spec in sys.argv[1:]:
        build_avatar.build(spec, out_root=os.path.join(ROOT, "assets", "avatars_classic"))
