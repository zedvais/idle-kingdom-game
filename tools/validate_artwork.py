#!/usr/bin/env python3
"""Verify the generated catalog, optimized files, and item-art coverage."""

from pathlib import Path
import re

from PIL import Image

PROJECT = Path(__file__).resolve().parent.parent
OPTIMIZED = PROJECT / "artwork" / "optimized"
CATALOG = PROJECT / "src" / "client" / "ArtAssets.luau"
ITEM_ART = PROJECT / "src" / "client" / "ItemArt.luau"

BUILDINGS = ["lumbercamp", "quarry", "farm", "mine", "storehouse", "granary", "cellar", "walls", "towers"]
HOLDINGS = ["field", "mill", "tavern", "smithy", "quarry", "tollbridge", "markethall", "glassworks", "mint"]
ITEMS = ["axe", "bow", "chest", "elk", "griffin", "halberd", "hammer", "horse", "mace", "mail", "mule", "nightmare", "plate", "pony", "robe", "salamander", "spear", "staff", "sword", "tunic", "warhorse"]


def quoted_list(source: str, assignment: str) -> list[str]:
    match = re.search(
        r"for _, key in \{([^}]+)\} do\n(?:\s*local filename[^\n]+\n)?\s*"
        + re.escape(assignment),
        source,
    )
    assert match, f"Could not find catalog loop for {assignment}"
    return re.findall(r'"([^"]+)"', match.group(1))


def main() -> None:
    source = CATALOG.read_text()
    expected = {"effects/mist.png", "scenes/backdrop.jpg", "items/chest.png"}
    expected.update(f"scenes/keep-{level:02d}.jpg" for level in range(1, 9))
    expected.update(f"scenes/building-{key}.jpg" for key in BUILDINGS)
    expected.update(
        f"scenes/{'building-quarry' if key == 'quarry' else 'holding-' + key}.jpg"
        for key in HOLDINGS
    )
    expected.update(f"items/{key}.png" for key in ITEMS)
    expected.update(f"portraits/foe-{stage:02d}.jpg" for stage in range(1, 21))

    assert quoted_list(source, "ArtAssets.Pictures.building[key]") == BUILDINGS
    assert quoted_list(source, "ArtAssets.Pictures.holding[key]") == HOLDINGS
    assert quoted_list(source, "ArtAssets.ItemTypes[key]") == ITEMS
    assert "for level = 1, 8 do" in source
    assert "for stage = 1, 20 do" in source

    icon_block = re.search(r"local iconFiles = \{(.*?)\n\}", source, re.S)
    assert icon_block, "Missing icon catalog"
    icon_entries = re.findall(
        r'(?:\["([^"]+)"\]|(\w+))\s*=\s*"([^"]+)"', icon_block.group(1)
    )
    assert icon_entries, "No icons mapped"
    for spaced_key, plain_key, filename in icon_entries:
        key = spaced_key or plain_key
        folder = "" if filename.startswith("items/") else "icons/"
        relative = f"{folder}{filename}.png"
        expected.add(relative)
        assert (OPTIMIZED / relative).is_file(), f"Icon {key} points to missing {relative}"

    actual = {str(path.relative_to(OPTIMIZED)) for path in OPTIMIZED.rglob("*") if path.is_file()}
    assert len(expected) == 100, f"Catalog should contain 100 files, has {len(expected)}"
    assert actual == expected, f"Missing: {sorted(expected - actual)}; unmapped: {sorted(actual - expected)}"

    for relative in sorted(actual):
        path = OPTIMIZED / relative
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            assert max(image.size) <= 1024, f"Image exceeds 1024 px: {relative}"
            if relative.startswith(("items/", "icons/", "effects/")):
                assert image.mode == "RGBA", f"Transparent art is not RGBA: {relative}"

    drawn_types = set(re.findall(r'return \w+, "(\w+)"', ITEM_ART.read_text()))
    expected_types = set(ITEMS) - {"chest"}
    assert drawn_types == expected_types, (
        f"Item archetype mismatch; missing {sorted(expected_types - drawn_types)}, "
        f"unexpected {sorted(drawn_types - expected_types)}"
    )

    total_bytes = sum((OPTIMIZED / relative).stat().st_size for relative in actual)
    print(f"Validated {len(actual)} catalog images; every path exists and opens correctly.")
    print(f"Validated {len(icon_entries)} icon/alias mappings and {len(drawn_types)} gear archetypes.")
    print(f"Optimized artwork: {total_bytes / 1_000_000:.1f} MB")


if __name__ == "__main__":
    main()
