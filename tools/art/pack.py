# Paints every icon, item, chest and picture and packs them into a few
# 1024 x 1024 image sheets for Roblox, plus src/client/AtlasMap.luau
# (where each picture sits on its sheet).
#
#   python3 tools/art/pack.py <out folder> <repo>
#
# Upload the sheet PNGs in Studio and paste their ids into
# Assets.Sheets (src/client/Assets.luau).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from painter import Painter
import icons, items, scenes

out, repo = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)

# ---- small square pictures: 128 px cells, 8 x 8 per sheet
small = [("icon:" + k, fn) for k, fn in icons.I.items()]
small += [("item:" + k, fn) for k, fn in items.ITEMS.items()]
small += [("chest:" + k, fn) for k, fn in items.CHESTS.items()]

# ---- big pictures: 512 x 256 cells, 2 x 4 per sheet
PICS = []
for level in range(1, 9):
    PICS.append((f"pic:keep:{level}", "keep%d" % level))
for key in ("lumbercamp", "quarry", "farm", "mine", "storehouse", "granary", "cellar", "walls", "towers"):
    PICS.append((f"pic:building:{key}", key))
for key in ("field", "mill", "tavern", "smithy", "tollbridge", "markethall", "glassworks", "mint"):
    PICS.append((f"pic:holding:{key}", key))
for tier in range(1, 5):
    PICS.append((f"pic:realm:{tier}", "realm%d" % tier))
ALIASES = {"pic:holding:quarry": "pic:building:quarry", "pic:realm:5": "pic:keep:8"}

entries = {}
sheets = []

def new_sheet(prefix):
    name = f"{prefix}{sum(1 for s in sheets if s[0].startswith(prefix)) + 1}"
    img = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    sheets.append((name, img))
    return name, img

cell = 128
for index, (key, fn) in enumerate(small):
    slot = index % 64
    if slot == 0:
        name, img = new_sheet("small")
    p = Painter(cell)
    fn(p)
    x, y = (slot % 8) * cell, (slot // 8) * cell
    img.alpha_composite(p.finish(), (x, y))
    entries[key] = (name, x, y, cell, cell)
    print("painted", key, flush=True)

W, H = 512, 256
for index, (key, scene) in enumerate(PICS):
    slot = index % 8
    if slot == 0:
        name, img = new_sheet("pictures")
    p = Painter(H, margin=0, width=W, ss=2)
    scenes.S[scene](p)
    x, y = (slot % 2) * W, (slot // 2) * H
    img.alpha_composite(p.finish(width=0, shadow=False), (x, y))
    entries[key] = (name, x, y, W, H)
    print("painted", key, flush=True)
for alias, target in ALIASES.items():
    entries[alias] = entries[target]

for name, img in sheets:
    img.save(os.path.join(out, f"IdleKingdom_{name}.png"))

lines = [
    "-- Made by tools/art/pack.py: where each painted picture sits on its",
    "-- image sheet. Do not edit by hand; run the script again instead.",
    "-- { sheet, x, y, width, height } in sheet pixels.",
    "return {",
]
for key in sorted(entries):
    s, x, y, w, h = entries[key]
    lines.append(f'\t["{key}"] = {{ "{s}", {x}, {y}, {w}, {h} }},')
lines.append("}")
with open(os.path.join(repo, "src/client/AtlasMap.luau"), "w") as f:
    f.write("\n".join(lines) + "\n")
print("sheets:", [s[0] for s in sheets])
