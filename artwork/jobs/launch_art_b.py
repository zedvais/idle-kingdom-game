from pathlib import Path
import json
import subprocess

ROOT = Path('/Users/rafidchairullah/Work/Roblox/idle-kingdom-game')
PLUGIN = Path('/Users/rafidchairullah/Library/Application Support/kimi-desktop/daimon-share/daimon/runtime/kimi-code/home/plugins/managed/image_generation')
LAUNCHER = PLUGIN / 'scripts/image_generation_launch.py'
REFERENCE = 'https://www.kimi.com/apiv2-files/sign-obj/kimi-fs%2Ffiles%2Fblob%2Fedb5c878375cfe35840c06627923eb445157a2b08367656547a6041da83b7f02?filename=keep-05.png&sig=3Nsx6dDxXHN3lazTWlu4rQ3zCZrVKMiLFQFUXlVxcKM=&t=o'
SCENE_STYLE = ('Grounded dark-fantasy medieval strategy game environment concept art. Match the reference image\'s realistic materials, natural proportions, weathering, desaturated charcoal olive and muted ochre palette, and cinematic atmospheric light. Detailed hand-painted AAA game illustration, slightly elevated three-quarter establishing shot, no outlines, no vector shapes, no chibi, no cartoon, no anime, no UI, no frame, no text, no logo, no watermark. ')
PORTRAIT_STYLE = ('Grounded dark-fantasy medieval character portrait for a mature strategy game. Match the reference image\'s subdued cinematic color grade and realistic materials. Detailed hand-painted AAA character illustration, chest-up three-quarter view, natural anatomy and proportions, expressive weathered face, intricate historically plausible clothing with subtle wear, muted colors, soft directional rim light, dark atmospheric castle or wilderness backdrop, centered face and shoulders with breathing room, no outlines, no vector shapes, no chibi, no cartoon, no anime, no UI, no frame, no text, no logo, no watermark. ')
JOBS = [
    ('scenes', 'holding-smithy', '1536x1024', SCENE_STYLE + 'A working medieval blacksmith\'s forge built from soot-darkened stone and oak, open glowing furnace, anvil and hammer, tongs and metal billets, horseshoes and repaired armor, faint smoke drifting through rafters, warm fire against cool daylight, realistic sparks used sparingly.'),
    ('scenes', 'holding-tollbridge', '1536x1024', SCENE_STYLE + 'A fortified medieval stone toll bridge across a broad cold river, two arches, small gate tower and wooden toll barrier, merchant wagon waiting, wet stone and moss, wooded banks fading into mist, overcast diffused light.'),
    ('scenes', 'holding-markethall', '1536x1024', SCENE_STYLE + 'A prosperous medieval market hall in a cobbled town square, stone arches and dark timber upper floor, subdued canvas awnings, merchants and stalls with pottery grain and cloth, hand carts, worn masonry, late-afternoon cloud light, no readable signs.'),
    ('scenes', 'holding-glassworks', '1536x1024', SCENE_STYLE + 'A medieval glassworks with massive stone furnace and brick chimney, glassblower\'s workbench, blowpipes and subtle colored glass vessels, warm furnace glow, soot and ash, timber drying racks, cool industrial courtyard, historically grounded.'),
    ('scenes', 'holding-mint', '1536x1024', SCENE_STYLE + 'A fortified royal medieval mint, restrained limestone classical-medieval architecture, guarded iron-banded doors, coin dies and scales glimpsed in a secure workshop, small stacks of muted gold coins, armored clerk and guards, dignified not gaudy, cool daylight and warm interior.'),
    ('portraits', 'foe-01', '1024x1024', PORTRAIT_STYLE + 'Garrick, a burly middle-aged bearded forest reeve turned brigand leader, brown leather brigandine, fur-lined wool cloak, calm intimidating expression, old scar, forest colors.'),
    ('portraits', 'foe-02', '1024x1024', PORTRAIT_STYLE + 'Mad Hilda, an elderly hedge witch and occult scholar, lined intelligent face, silver-streaked dark hair, layered charcoal robes, bone charms and worn leather grimoire, unsettling knowing smile, restrained supernatural mood.'),
    ('portraits', 'foe-03', '1024x1024', PORTRAIT_STYLE + 'Wat Longshanks, a lean wiry veteran outlaw archer, weathered face and short beard, dark green hood, stitched leather armor, longbow over shoulder, alert sidelong gaze, forest mist.'),
    ('portraits', 'foe-04', '1024x1024', PORTRAIT_STYLE + 'Baron Vex, an aristocratic ruthless medieval warlord, clean-shaven angular face, blackened steel plate with muted crimson velvet, restrained silver detailing, cold calculating stare, no crown.'),
    ('portraits', 'foe-05', '1024x1024', PORTRAIT_STYLE + 'Orla Saltblade, a hardened female coastal mercenary captain, windburned face, dark braided hair, weathered navy wool and leather, curved dagger and small gold earring, confident restrained expression, sea mist.'),
    ('portraits', 'foe-06', '1024x1024', PORTRAIT_STYLE + 'Brother Cael, a fanatical excommunicated fire priest, gaunt middle-aged face, shaved head, ash-grey monastic robes with scorched crimson stole, iron censer, intense eyes, subtle candlelight, no flames covering face.'),
    ('portraits', 'foe-07', '1024x1024', PORTRAIT_STYLE + 'Grimsby Ironjaw, a massive brutal medieval pit fighter with a metal-reinforced lower jaw, scarred bald head, heavy scarred shoulders, dark leather and iron armor, believable human proportions, menacing stare.'),
    ('portraits', 'foe-08', '1024x1024', PORTRAIT_STYLE + 'Sir Aldous, an aging honorable knight and disciplined commander, grey beard, weathered face, polished but battle-worn steel plate, muted ivory surcoat with simple heraldic cross, resolute expression.'),
    ('portraits', 'foe-09', '1024x1024', PORTRAIT_STYLE + 'Ash Acolyte Mira, a young solemn female occult acolyte, pale face and dark hair beneath a charcoal hood, ash smudge on cheek, layered ritual robes and small brass censer, conflicted expression, candlelit darkness.'),
    ('portraits', 'foe-10', '1024x1024', PORTRAIT_STYLE + 'The Smoke Twins, two androgynous medieval assassins standing one slightly behind the other, matching charcoal hoods and layered leather, distinct faces, restrained smoke around shoulders, coordinated silent threat, natural anatomy.'),
    ('portraits', 'foe-11', '1024x1024', PORTRAIT_STYLE + 'Pyre-Judge Holt, a severe older religious magistrate, hollow cheeks and close-cropped grey hair, black judicial robes with dark red stole, heavy iron chain and closed law book, merciless expression, restrained ember light.'),
    ('portraits', 'foe-12', '1024x1024', PORTRAIT_STYLE + 'The Ember Prophet, a charismatic apocalyptic preacher, middle-aged olive-skinned man with dark unkempt beard, burnt orange and charcoal layered robes, ash markings, fervent luminous eyes, smoke and faint ember background, no giant magical effects.'),
    ('portraits', 'foe-13', '1024x1024', PORTRAIT_STYLE + 'Reeve Dunstan, a corrupt portly medieval tax official, soft clean-shaven face, expensive but dark brocade robe, fur collar, chain of office and coin ledger, smug suspicious expression, counting-house backdrop.'),
    ('portraits', 'foe-14', '1024x1024', PORTRAIT_STYLE + 'Lady Corva, an elegant female spymaster, sharp observant eyes, raven-black hair pinned beneath a dark veil, tailored black and muted violet noble dress, subtle silver raven brooch, composed enigmatic expression.'),
    ('portraits', 'foe-15', '1024x1024', PORTRAIT_STYLE + 'Marshal Brannoc, a veteran battlefield commander in his fifties, square scarred face, cropped grey hair and beard, practical dark steel plate and faded army surcoat, heavy gauntlets, stern disciplined expression.'),
]
results = []
for folder, name, size, description in JOBS:
    output = ROOT / 'artwork' / folder / f'{name}.png'
    command = ['python3', str(LAUNCHER), 'generate', '--description', description, '--size', size,
               '--background', 'opaque', '--reference-image', REFERENCE, '--output', str(output)]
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
(ROOT / 'artwork/jobs/art-b.json').write_text(json.dumps(results, indent=2))
print(f'Launched {len(results)} artwork jobs.')
