from pathlib import Path
import json
import subprocess

ROOT = Path('/Users/rafidchairullah/Work/Roblox/idle-kingdom-game')
PLUGIN = Path('/Users/rafidchairullah/Library/Application Support/kimi-desktop/daimon-share/daimon/runtime/kimi-code/home/plugins/managed/image_generation')
LAUNCHER = PLUGIN / 'scripts/image_generation_launch.py'
REFERENCE = 'https://www.kimi.com/apiv2-files/sign-obj/kimi-fs%2Ffiles%2Fblob%2Fedb5c878375cfe35840c06627923eb445157a2b08367656547a6041da83b7f02?filename=keep-05.png&sig=3Nsx6dDxXHN3lazTWlu4rQ3zCZrVKMiLFQFUXlVxcKM=&t=o'
PORTRAIT_STYLE = ('Grounded dark-fantasy medieval character portrait for a mature strategy game. Match the reference image\'s subdued cinematic color grade and realistic materials. Detailed hand-painted AAA character illustration, chest-up three-quarter view, natural anatomy and proportions, expressive weathered face, intricate historically plausible clothing with subtle wear, muted colors, soft directional rim light, dark atmospheric backdrop, centered face and shoulders, no outlines, no chibi, no cartoon, no anime, no UI, no frame, no text, no logo, no watermark. ')
ITEM_STYLE = ('Single medieval fantasy inventory object, premium hand-painted game icon, realistic materials and finely observed wear, dark-fantasy aesthetic, muted steel leather wood and aged brass, controlled directional lighting with subtle edge highlights, three-quarter view, centered and fully visible, strong readable silhouette at small size, isolated object on transparent background, no person, no hand, no pedestal, no frame, no border, no glow, no text, no rune letters, no logo, no watermark, no extra objects, no cartoon, no anime, no flat vector style. ')
JOBS = [
    ('portraits', 'foe-16', PORTRAIT_STYLE + 'The Iron Baron, a massive imposing industrial feudal warlord, heavy blackened plate armor with restrained aged brass rivets, broad scarred face and short iron-grey beard, war hammer at shoulder, tyrannical composed expression, smoke-dark foundry backdrop.', True),
    ('portraits', 'foe-17', PORTRAIT_STYLE + 'The Pale Herald, a gaunt severe royal messenger, ashen face and colorless eyes, faded ivory ceremonial robes with tarnished silver trim, long curved signaling horn, solemn ominous expression, misty ruined abbey backdrop.', True),
    ('portraits', 'foe-18', PORTRAIT_STYLE + 'Dame Sorrow, a beautiful but weathered widowed noblewoman knight, pale face and dark auburn hair, blackened ceremonial plate over deep charcoal mourning dress, single wilted dark red rose, controlled grief and resolve.', True),
    ('portraits', 'foe-19', PORTRAIT_STYLE + 'The Gravewarden, an ancient crypt guardian with a deeply lined corpse-pale face, hooded soot-black robes beneath old funerary armor, tarnished skull-shaped clasp, iron lantern and keys, unsettling stillness, catacomb backdrop.', True),
    ('portraits', 'foe-20', PORTRAIT_STYLE + 'The Hollow King, an ancient deathly medieval monarch, gaunt pale face with dark sunken eyes, cracked aged gold crown, eroded royal armor and decayed black velvet mantle, cold regal menace, ruined throne-room backdrop, restrained supernatural atmosphere.', True),
    ('items', 'sword', ITEM_STYLE + 'A historically grounded medieval arming sword with straight double-edged steel blade, subtle central fuller, worn leather grip, modest aged brass crossguard and pommel, diagonal point-up composition.', False),
    ('items', 'spear', ITEM_STYLE + 'A medieval ash-wood spear with long leaf-shaped steel head, socket and small iron butt cap, diagonal point-up composition.', False),
    ('items', 'axe', ITEM_STYLE + 'A medieval one-handed bearded war axe, forged steel cutting head with nicks, dark stained ash haft wrapped in worn leather, diagonal composition.', False),
    ('items', 'mace', ITEM_STYLE + 'A medieval flanged steel mace with six heavy flanges, aged iron socket and dark leather grip, small brass pommel, diagonal composition.', False),
    ('items', 'hammer', ITEM_STYLE + 'A medieval war hammer with hardened steel blunt face and rear spike, reinforced dark oak haft, worn leather hand grip, diagonal composition.', False),
    ('items', 'halberd', ITEM_STYLE + 'A medieval halberd with spear spike, forged axe blade and rear hook, long dark ash shaft with iron langets, diagonal point-up composition.', False),
    ('items', 'bow', ITEM_STYLE + 'A medieval yew longbow with natural laminated wood grain, worn leather grip and taut linen bowstring, elegant curved silhouette, diagonal composition, no arrow.', False),
    ('items', 'staff', ITEM_STYLE + 'A medieval battle-mage staff of dark gnarled hardwood with aged brass ferrules and a small smoky quartz crystal secured in a practical metal claw, restrained magical character, diagonal composition.', False),
    ('items', 'tunic', ITEM_STYLE + 'A medieval adventurer\'s leather brigandine tunic, stitched dark brown leather panels, wool sleeves, modest steel buckles and worn belt, displayed as an empty garment with natural volume.', False),
    ('items', 'mail', ITEM_STYLE + 'A medieval riveted chainmail hauberk, thousands of subtle steel rings, natural heavy draped form, worn leather belt and charcoal padded collar, displayed as an empty garment.', False),
    ('items', 'plate', ITEM_STYLE + 'A late medieval steel plate cuirass with articulated pauldrons, tasteful fluting, worn edges and dark leather straps, displayed as empty armor with natural volume, no full person.', False),
    ('items', 'robe', ITEM_STYLE + 'A medieval occult scholar\'s heavy charcoal wool robe and deep hood, layered folds, faded muted burgundy inner lining, small aged brass clasps, empty garment with natural volume.', False),
    ('items', 'horse', ITEM_STYLE + 'A realistic medieval riding horse head and arched neck in left-facing profile, rich bay coat, dark mane, worn leather bridle with restrained aged brass fittings, detailed equine anatomy.', False),
    ('items', 'pony', ITEM_STYLE + 'A realistic sturdy medieval pony head and short arched neck in left-facing profile, pale dun coat and flaxen mane, simple worn leather halter, detailed equine anatomy, not cute or cartoonish.', False),
    ('items', 'mule', ITEM_STYLE + 'A realistic medieval pack mule head and neck in left-facing profile, grey-brown coat, long ears, coarse dark mane, practical weathered pack bridle, detailed animal anatomy.', False),
]
results = []
for folder, name, description, use_reference in JOBS:
    output = ROOT / 'artwork' / folder / f'{name}.png'
    command = ['python3', str(LAUNCHER), 'generate', '--description', description, '--size', '1024x1024',
               '--background', 'transparent' if folder == 'items' else 'opaque', '--output', str(output)]
    if use_reference:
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
(ROOT / 'artwork/jobs/art-c.json').write_text(json.dumps(results, indent=2))
print(f'Launched {len(results)} artwork jobs.')
