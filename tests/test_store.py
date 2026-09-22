import json

from packer.index import build_index
from packer.pack import BuildConfig, build_pack
from packer.source import find_songs
from packer.store import export_pack, find, load_index, table


def test_find_and_export(nin_root, tmp_path):
    packs = tmp_path / "packs"
    build_pack(find_songs(nin_root)[0], packs, BuildConfig(voice=False))
    build_index(packs)
    index = load_index(packs)

    l1 = find(index, {"role": "drums", "kind": "l1"})
    assert [c["startBar"] for c in l1] == [3, 4, 5, 6]
    assert find(index, {"section": "CH", "kind": "l1", "stem": "drums"}) == l1[2:]  # substring, case-insensitive
    top = find(index, {"bars": ">1"}, sort="startBar", desc=True, limit=1)
    assert len(top) == 1 and top[0]["startBar"] == 5 and top[0]["kind"] == "l2"
    assert table(l1).splitlines()[0].startswith("sound")

    dest = tmp_path / "out" / "mypack"
    chosen = l1[:2] + find(index, {"kind": "hit"})
    m = export_pack(index, packs, chosen, dest)
    assert sorted(p.name for p in dest.glob("*.wav")) == sorted(f"{c['sound']}.wav" for c in chosen)
    pj = json.loads((dest / "pack.json").read_text())
    assert pj["license"] == "CC-BY-NC-SA-3.0" and pj["deploy"] is False
    assert pj["samples"]["discipline_drums_l1_001"] == {"bars": 1}
    assert json.loads((dest / "strudel.json").read_text())["discipline_drums_l1_001"] == "discipline_drums_l1_001.wav"
    assert m["clips"][0]["file"] == "discipline_drums_l1_001.wav" and m["clips"][0]["section"] == "intro"
    assert m["packs"][0]["id"] == "discipline" and "Discipline" in (dest / "LICENSE-ASSETS.md").read_text()
