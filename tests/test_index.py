import json

from packer.index import build_index
from packer.pack import BuildConfig, build_pack
from packer.source import find_songs


def test_build_index(nin_root, tmp_path):
    packs = tmp_path / "packs"
    build_pack(find_songs(nin_root)[0], packs, BuildConfig(voice=False))
    index = build_index(packs)
    loaded = json.loads((packs / "index.json").read_text())
    assert [p["id"] for p in loaded["packs"]] == ["discipline"]
    assert loaded["packs"][0]["stems"][0] == {"name": "drums", "role": "drums", "clips": 6, "kinds": {"l1": 4, "l2": 2}}
    first = loaded["clips"][0]
    assert first["file"].startswith("discipline/drums/") and first["sound"] == "discipline_drums_l1_001"
    assert first["section"] == "intro" and first["bars"] == 1 and first["transcript"] is None
    assert len(loaded["clips"]) == index["packs"][0]["clipCount"]
    md = (packs / "INDEX.md").read_text()
    assert "discipline" in md and "| drums | drums | 6 |" in md
