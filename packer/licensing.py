from __future__ import annotations

from pathlib import Path

from .source import Song

# The stock's licence, and the default for a source folder with no SOURCE.json. A fetched source carries its own
# (sources.license_of), in this shape: `use` is "open", "granted" or "personal" (sources.json says what each allows), `terms` the sentence a reader must not miss.
LICENSE = {
    "license": "CC-BY-NC-SA-3.0",
    "license_url": "https://creativecommons.org/licenses/by-nc-sa/3.0/",
    "attribution": "Nine Inch Nails",
    "source_url": "https://www.nin.com/",
    "use": "open",
    "terms": "The source license is ShareAlike and NonCommercial: anything built from these clips carries the same terms and may not be used commercially. Attribute the artist.",
}


def license_line(license: dict[str, str]) -> str:
    return f"{license['license']} ({license['license_url']})" if license.get("license_url") else license["license"]


def write_asset_license(pack_dir: Path, song: Song, license: dict[str, str] = LICENSE) -> None:
    text = f"""# Asset license

This file covers the audio clips in this folder. It does not license the packer software.

- Song: {song.title}
- Artist: {license['attribution']}
- Album: {song.album}
- Source: {license['source_url']}
- License: {license_line(license)}
- Attribution required: {license['attribution']}

The clips are derivatives of the original multitrack release, cut on the bar grid or on detected activity, otherwise unprocessed. {license['terms']}
"""
    (pack_dir / "LICENSE-ASSETS.md").write_text(text, encoding="utf-8", newline="\n")
