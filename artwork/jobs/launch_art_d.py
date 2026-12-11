from pathlib import Path
import json
import subprocess

ROOT = Path('/Users/rafidchairullah/Work/Roblox/idle-kingdom-game')
PLUGIN = Path('/Users/rafidchairullah/Library/Application Support/kimi-desktop/daimon-share/daimon/runtime/kimi-code/home/plugins/managed/image_generation')
LAUNCHER = PLUGIN / 'scripts/image_generation_launch.py'
ITEM_STYLE = ('Single medieval fantasy inventory object, premium hand-painted game icon, realistic materials and finely observed wear, dark-fantasy aesthetic, muted steel leather wood and aged brass, controlled directional lighting with subtle edge highlights, three-quarter view, centered and fully visible, strong readable silhouette at small size, isolated on transparent background, no person, no pedestal, no frame, no border, no glow, no text, no logo, no watermark, no extra objects, no cartoon, no anime, no flat vector style. ')
ICON_STYLE = ('Single hand-painted medieval strategy game UI icon, premium realistic material rendering with restrained dark-fantasy styling, aged brass wood steel leather and parchment, simple bold readable silhouette, centered object filling about three quarters of the square, subtle directional lighting, isolated on transparent background, no circular badge, no frame, no border, no glow, no text, no letters, no numbers, no logo, no watermark, no cartoon, no anime, no flat vector style. ')
JOBS = [
    ('items', 'warhorse', ITEM_STYLE + 'A realistic medieval warhorse head and powerful arched neck in left-facing profile, dark destrier coat, battle-worn steel chanfron and muted crimson leather barding, detailed equine anatomy.'),
    ('items', 'elk', ITEM_STYLE + 'A realistic great elk head and neck in left-facing profile, tawny brown coat and large weathered bone antlers, simple worn leather harness, detailed animal anatomy.'),
    ('items', 'griffin', ITEM_STYLE + 'A realistic fantasy griffin head and partial wing in left-facing profile, ivory eagle head, sharp aged-gold beak, tawny feathered neck and layered wing, restrained leather harness, anatomically believable.'),
    ('items', 'salamander', ITEM_STYLE + 'A realistic large fantasy fire salamander head and forebody in left-facing profile, dark charcoal scaled skin with muted ember-orange dorsal ridges, amber eye, anatomically believable reptile, no flames.'),
    ('items', 'nightmare', ITEM_STYLE + 'A realistic supernatural black warhorse head and arched neck in left-facing profile, dark coat and mane with subtle smoky edges, one restrained ember-red eye, blackened steel bridle, anatomically believable, no large flames.'),
    ('items', 'chest', ITEM_STYLE + 'A closed medieval treasure coffer of dark aged oak, blackened iron bands, aged brass lock plate and rivets, slightly domed lid, believable joinery and wear.'),
    ('icons', 'keep', ICON_STYLE + 'A compact medieval stone keep with one central tower, battlements and dark slate roof.'),
    ('icons', 'estate', ICON_STYLE + 'A mature old oak tree with a thick textured trunk and restrained olive-green canopy.'),
    ('icons', 'holdings', ICON_STYLE + 'A tied sheaf of golden wheat with individual stalks and a rough cord.'),
    ('icons', 'research', ICON_STYLE + 'A small stack of three worn leather-bound scholarly books with aged parchment pages and brass clasps.'),
    ('icons', 'bank', ICON_STYLE + 'A heavy medieval iron-banded strongbox with a large aged brass lock, distinct from a treasure chest.'),
    ('icons', 'bounties', ICON_STYLE + 'A partly unrolled aged parchment bounty scroll with a dark red wax seal and no readable writing.'),
    ('icons', 'festival', ICON_STYLE + 'A small medieval festival pavilion tent with weathered muted crimson and ochre canvas and wooden pole.'),
    ('icons', 'quests', ICON_STYLE + 'A rolled and partly open aged map with faint abstract roads and terrain marks but no letters or readable symbols.'),
    ('icons', 'foes', ICON_STYLE + 'A realistic medieval heraldic dragon head in profile, dark scales, small horns and restrained ember eye, no fire.'),
    ('icons', 'expeditions', ICON_STYLE + 'A compact expedition campfire with two logs, small warm flame and a tiny iron kettle, no landscape.'),
    ('icons', 'rankings', ICON_STYLE + 'A medieval champion\'s aged brass goblet trophy with two handles and dark wood base.'),
    ('icons', 'war-chronicle', ICON_STYLE + 'An open thick leather-bound chronicle with aged parchment leaves, brass corners and a quill, no readable writing.'),
    ('icons', 'warband', ICON_STYLE + 'Two crossed historically grounded medieval steel swords with worn leather grips and aged brass guards.'),
    ('icons', 'barracks', ICON_STYLE + 'A medieval yew longbow with one simple arrow, worn leather grip and taut string, crossed diagonally.'),
]
results = []
for folder, name, description in JOBS:
    output = ROOT / 'artwork' / folder / f'{name}.png'
    command = ['python3', str(LAUNCHER), 'generate', '--description', description, '--size', '1024x1024',
               '--background', 'transparent', '--output', str(output)]
    completed = subprocess.run(command, text=True, capture_output=True)
    print(name, completed.stdout.strip(), completed.stderr.strip(), flush=True)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)
    result = {'name': name, 'output': str(output)}
    for line in completed.stdout.splitlines():
        if line.startswith('Job log: '):
            result['log'] = line.removeprefix('Job log: ')
        elif line.startswith('Job PID file: '):
            result['pid'] = line.removeprefix('Job PID file: ')
    results.append(result)
(ROOT / 'artwork/jobs/art-d.json').write_text(json.dumps(results, indent=2))
print(f'Launched {len(results)} artwork jobs.')
