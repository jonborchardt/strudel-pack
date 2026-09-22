import json

from packer.features import analyze_pack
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
    assert first["album"] == "The Slip" and loaded["packs"][0]["album"] == "The Slip"
    assert len(loaded["clips"]) == index["packs"][0]["clipCount"]
    md = (packs / "INDEX.md").read_text()
    assert "discipline" in md and "| drums | drums | 6 |" in md
    assert first["brightness"] is None and first["feel"] == [] and first["moods"] == []  # not analyzed yet

    m = analyze_pack(packs / "discipline")
    met = m["stems"][0]["clips"][0]["metrics"]
    assert met["centroidHz"] > 0 and "pitchHz" not in met  # drums are not tonal
    loaded = json.loads((packs / "index.json").read_text())  # index rebuilt by analyze_pack's caller normally; do it here
    loaded = build_index(packs)
    first = loaded["clips"][0]
    assert all(0 <= first[a] <= 1 for a in ("density", "brightness", "weight", "articulation", "width"))
    assert first["register"] is None and isinstance(first["feel"], list) and "metrics" not in first
