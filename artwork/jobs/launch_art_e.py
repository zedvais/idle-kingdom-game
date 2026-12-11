from pathlib import Path
import json
import subprocess

ROOT = Path('/Users/rafidchairullah/Work/Roblox/idle-kingdom-game')
PLUGIN = Path('/Users/rafidchairullah/Library/Application Support/kimi-desktop/daimon-share/daimon/runtime/kimi-code/home/plugins/managed/image_generation')
LAUNCHER = PLUGIN / 'scripts/image_generation_launch.py'
REFERENCE = 'https://www.kimi.com/apiv2-files/sign-obj/kimi-fs%2Ffiles%2Fblob%2Fedb5c878375cfe35840c06627923eb445157a2b08367656547a6041da83b7f02?filename=keep-05.png&sig=3Nsx6dDxXHN3lazTWlu4rQ3zCZrVKMiLFQFUXlVxcKM=&t=o'
ICON_STYLE = ('Single hand-painted medieval strategy game UI icon, premium realistic material rendering with restrained dark-fantasy styling, aged brass wood steel leather and parchment, simple bold readable silhouette, centered object filling about three quarters of the square, subtle directional lighting, isolated on transparent background, no circular badge, no frame, no border, no glow, no text, no letters, no numbers, no logo, no watermark, no cartoon, no anime, no flat vector style. ')
JOBS = [
    ('icons', 'inventory', ICON_STYLE + 'A weathered medieval leather adventurer\'s backpack with stitched seams, brass buckles and rolled wool blanket.'),
    ('icons', 'relic-hall', ICON_STYLE + 'An ancient ceremonial bronze amphora with two handles, subtle verdigris and restrained aged-gold bands.'),
    ('icons', 'market', ICON_STYLE + 'A medieval merchant\'s balance scale in aged brass with two small weighing pans and dark wood base.'),
    ('icons', 'royal-pass', ICON_STYLE + 'A medieval royal medal of aged gold with a small embossed crown and dark burgundy ribbon.'),
    ('icons', 'shop', ICON_STYLE + 'A single deep smoky-blue faceted gemstone with restrained bright edge reflections.'),
    ('icons', 'profile', ICON_STYLE + 'A medieval heater shield with dark weathered wood, blackened steel rim and a simple aged brass heraldic chevron.'),
    ('icons', 'rebirth', ICON_STYLE + 'An eight-pointed aged brass celestial star with a small smoky crystal center, elegant and restrained, no radiating glow.'),
    ('icons', 'mail', ICON_STYLE + 'A folded aged parchment letter sealed with dark crimson wax, no writing.'),
    ('icons', 'skills', ICON_STYLE + 'A medieval riveted steel gauntlet in a raised closed fist, natural armor articulation and worn leather cuff.'),
    ('icons', 'pass', ICON_STYLE + 'A small aged parchment royal writ with folded corners and a gold wax seal, no writing.'),
    ('icons', 'gold', ICON_STYLE + 'A modest pile of worn medieval gold coins with one coin leaning against the pile, muted antique gold.'),
    ('icons', 'crowns', ICON_STYLE + 'A medieval royal crown in aged gold with dark velvet interior and small smoky garnets, realistic metalwork.'),
    ('icons', 'energy', ICON_STYLE + 'A single forged aged-brass lightning bolt emblem with beveled realistic metal edges.'),
    ('icons', 'stamina', ICON_STYLE + 'A medieval steel dagger with narrow double-edged blade, dark leather grip and aged brass guard, diagonal point-up.'),
    ('icons', 'health', ICON_STYLE + 'A medieval heraldic heart formed from deep garnet-red enamel with a thin aged brass rim, not glossy or cute.'),
    ('icons', 'xp', ICON_STYLE + 'A five-pointed medieval aged-brass star badge with hammered metal texture and a small steel center rivet.'),
    ('icons', 'soldier', ICON_STYLE + 'A medieval infantryman\'s worn steel bascinet helmet with narrow dark eye slit and aged brass rivets.'),
    ('icons', 'warn', ICON_STYLE + 'A triangular medieval blackened-iron warning marker with an aged brass exclamation symbol, no text.'),
    ('scenes', 'backdrop', 'A vast grounded dark-fantasy medieval kingdom panorama at blue hour, layered forested hills and distant weathered castle on the far right, subtle warm windows, low mist, deep charcoal and desaturated olive palette, soft cinematic atmospheric light, large areas of calm dark sky and shadow suitable behind a game interface, detailed hand-painted AAA environment concept art, natural proportions, no central hero object, no UI, no frame, no text, no logo, no watermark, no cartoon, no anime. Match the reference image\'s restrained color grade and realistic materials.'),
    ('effects', 'mist', 'A single soft wispy cloud of translucent cool grey mist, delicate feathered edges, subtle natural turbulence, isolated on transparent background, no solid shape, no ground, no sky, no frame, no text, no logo, no watermark.'),
]
results = []
for folder, name, description in JOBS:
    output = ROOT / 'artwork' / folder / f'{name}.png'
    size = '1536x1024' if name == 'backdrop' else '1024x1024'
    background = 'opaque' if name == 'backdrop' else 'transparent'
    command = ['python3', str(LAUNCHER), 'generate', '--description', description, '--size', size,
               '--background', background, '--output', str(output)]
    if name == 'backdrop':
        command += ['--reference-image', REFERENCE]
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
(ROOT / 'artwork/jobs/art-e.json').write_text(json.dumps(results, indent=2))
print(f'Launched {len(results)} artwork jobs.')
