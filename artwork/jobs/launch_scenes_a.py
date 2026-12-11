from pathlib import Path
import json
import subprocess

ROOT = Path('/Users/rafidchairullah/Work/Roblox/idle-kingdom-game')
PLUGIN = Path('/Users/rafidchairullah/Library/Application Support/kimi-desktop/daimon-share/daimon/runtime/kimi-code/home/plugins/managed/image_generation')
LAUNCHER = PLUGIN / 'scripts/image_generation_launch.py'
REFERENCE = 'https://www.kimi.com/apiv2-files/sign-obj/kimi-fs%2Ffiles%2Fblob%2Fedb5c878375cfe35840c06627923eb445157a2b08367656547a6041da83b7f02?filename=keep-05.png&sig=3Nsx6dDxXHN3lazTWlu4rQ3zCZrVKMiLFQFUXlVxcKM=&t=o'
STYLE = ('Grounded dark-fantasy medieval strategy game environment concept art. Match the reference image\'s realistic materials, natural proportions, weathering, restrained detail, desaturated charcoal olive and muted ochre palette, and cinematic atmospheric light. Detailed hand-painted AAA game illustration, slightly elevated three-quarter establishing shot, entire subject readable, no outlines, no flat vector shapes, no chibi, no cartoon, no anime, no UI, no frame, no text, no logo, no watermark. ')
JOBS = {
    'keep-01': 'A humble fortified timber lord\'s hall at dawn, rough-hewn dark oak walls, steep aged thatch roof, small timber palisade, muddy track, chopping blocks and a few villagers for scale, northern forest and low mist.',
    'keep-02': 'A rugged palisade fort on a grassy rise, tall sharpened oak stakes, reinforced timber gatehouse, modest great hall behind the wall, iron-banded gate, muddy road, wind-bent trees, cold morning haze.',
    'keep-03': 'A compact Norman stone tower keep with a timber great hall beside it, weathered grey stone, narrow arrow windows, partial wooden palisade, rocky ground, low northern hills and thin fog.',
    'keep-04': 'A motte-and-bailey castle, stone shell keep atop a steep grass-covered earth mound, timber bridge and fortified lower bailey, worn paths, tiny sentries, forested valley beyond, brooding sky.',
    'keep-06': 'A large formidable mountain fortress with six towers, layered curtain walls, blue-black slate roofs, carved weathered stone, deep ravine and stone approach road, waterfalls in the far distance, dramatic but natural cloud light.',
    'keep-07': 'A high medieval royal citadel on a rocky plateau, elegant tall limestone towers, dark burgundy slate roofs, restrained aged brass trim, massive defensive walls, banners moving in wind, vast misty realm below, golden dusk breaking through clouds.',
    'keep-08': 'The Sunspire Palace, an awe-inspiring late medieval royal palace-fortress of pale weathered marble and limestone, tall graceful spires with aged golden roofs, intricate buttresses, royal gardens and a long processional bridge, sunrise through mist, majestic but believable architecture, not a fairy-tale castle.',
    'building-lumbercamp': 'A working medieval lumber camp at the edge of an ancient forest, hand-hewn log piles, saw pit, timber crane, canvas shelter, chopping block with axe, muddy wheel ruts, wood chips, two distant workers, cool soft daylight.',
    'building-quarry': 'A medieval stone quarry cut into a rugged hillside, stepped rock faces, hand crane and timber windlass, carts loaded with limestone, chisels and dust, small workers for scale, overcast daylight and layered distant hills.',
    'building-farm': 'A medieval grain farm with weathered timber barn, uneven wheat fields, wooden fences, hand cart and sheaves, distant farmhouse with smoke, wind moving the crop, muted late-summer colors under a wide cloudy sky.',
    'building-mine': 'A fortified medieval iron mine entrance in a dark rocky hillside, heavy oak supports, ore cart on wooden rails, lanterns, scattered tools and rock spoil, damp stone and mineral seams, cold exterior mist meeting warm tunnel light.',
    'building-storehouse': 'A substantial medieval warehouse beside a muddy yard, stone footing and dark timber upper story, iron-banded double doors, stacked crates and barrels, hand crane lifting supplies, restrained warm window light, overcast day.',
    'building-granary': 'A medieval fortified granary with raised stone silos and dark timber loft, steep weathered tile roof, grain sacks and hand cart, scattered wheat, ravens circling high above, cool cloudy daylight.',
    'building-cellar': 'A hidden medieval stone cellar entrance built into a grassy embankment, heavy oak trapdoor and worn steps descending underground, barrels and provisions barely visible below, subtle warm torchlight, damp moss and rain-darkened stone.',
    'building-walls': 'A long medieval defensive curtain wall and gatehouse across a rugged frontier, individual weathered stone blocks, battlements and hoardings, iron-banded gates, two watchfires, tiny sentries, misty forest beyond, natural proportions.',
    'building-towers': 'Two imposing medieval watchtowers guarding a valley road, weathered limestone, dark slate roofs and battlements, signal brazier, wooden palisade connection, distant pine forest, low cloud and cold atmospheric light.',
    'holding-field': 'Productive medieval tenant fields at harvest, rolling rows of wheat, small wattle-and-daub farmstead, wooden fences, hay sheaves and ox cart, a few distant peasants, soft overcast light, believable rural landscape.',
    'holding-mill': 'A medieval watermill beside a fast shallow river, weathered stone and dark timber mill house, mossy working wooden water wheel, narrow stone bridge, sacks of grain, wet river rocks, fine mist and diffused daylight.',
    'holding-tavern': 'A prosperous medieval roadside tavern at blue hour, timber-framed plaster walls, steep aged tile roof, warm amber windows, wrought-iron hanging sign without letters, barrels and tethered horses, wet cobbled road, welcoming but grounded atmosphere.',
}
results = []
for name, subject in JOBS.items():
    output = ROOT / 'artwork/scenes' / f'{name}.png'
    command = [
        'python3', str(LAUNCHER), 'generate',
        '--description', STYLE + subject,
        '--size', '1536x1024', '--background', 'opaque',
        '--reference-image', REFERENCE,
        '--output', str(output),
    ]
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
(ROOT / 'artwork/jobs/scenes-a.json').write_text(json.dumps(results, indent=2))
print(f'Launched {len(results)} scene jobs.')
