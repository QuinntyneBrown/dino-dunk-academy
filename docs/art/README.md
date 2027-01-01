# Key art

Rendered 3D key art that replaces the rejected round 0 characters. Every design and screen starts from it.

| Picture | Use |
| --- | --- |
| [Title](title.png) | Juno in mid-air, Trike cheering, packed arena |
| [Number Dunk](number-dunk.png) | One sum, three numbered basketballs |

The owner has not approved this look yet. Work continues in the meantime. Apply their feedback when it arrives.

Transparent cut-outs and empty arena plates for building screens are in [cutouts](cutouts/): `juno-dunk`, `juno-dribble`,
`trike`, `ball`, `plate-front` and `plate-side`, all WebP. The side plate already contains the hoop.

More pictures, rendered from the same scripts for the round 0 screens. The owner has not seen them yet:

| Picture | Use |
| --- | --- |
| `juno-oops` | Juno after a near miss |
| `amara-hold`, `amara-leap` | Amara, with curly puffs |
| `safiya-hold`, `safiya-leap` | Safiya, with a sport hijab |
| `mei-hold`, `mei-leap` | Mei, with a ponytail |
| `plates` | Plates, a second dino teammate |
| `rex` | Rex, the friendly captain of the rival team |
| `court-side`, `court-front` | A sunny neighbourhood court for Home Court. The hoop stands where it does in `plate-side` and `plate-front` |
| `map-day`, `map-night` | The city with all twelve courts on one path. The `-tall` versions are for phones held upright |
| `locker` | The empty locker room |
| `star`, `star-open`, `cup` | A star, a star still to win, and a trophy |
| `jersey-*`, `shoes-*`, `band-*`, `trail-*` | Outfits and ball trails for the locker room |
| `clue-cup`, `clue-ship` | The picture clues for two Spell and Score words |

## Known gaps

- Juno's hair is too smooth on top and her jersey needs cloth folds.
- Trike's hands and feet are too simple.
- In Number Dunk the nearest fans look like pegs, and Juno should look at the hoop.
- In `juno-oops` there are small marks beside her lips, and Mei's hairline is patchy and her ponytail looks solid, not like strands.
- Show no hero, dinosaur or place until it has its own rendered art here.

## Pictures still missing

Until these exist, the designs reuse a picture from the tables above.

| Picture | Used instead |
| --- | --- |
| A hero who uses a wheelchair and one with a hearing aid (Tala and Rosie in the [detailed design](../detailed-designs/play/use-locker-room/README.md)) | Nothing. The designs show four heroes, not six |
| The dinos Stretch and Swoop | Nothing. The designs show two teammates, not four |
| Each hero wearing each jersey, pair of shoes and hair accessory | The item by itself, beside her |
| Near-miss poses for Amara, Safiya and Mei | Their standing pose, and Juno on the error pages |
| Calling, cheering and near-miss poses for the dinos | One pose each |
| A hero with empty hands after her shot, and the ball in the net | Her dunk pose, still holding the ball |
| Twelve different courts at play height | One neighbourhood court and the arena |
| The neighbourhood court at night | The arena |
| A picture for each sticker and each word that can have one | Seven stickers from existing art; `clue-cup`, `clue-ship` and the ball for words |
| Signature moves and celebrations for each hero | Her leap |

## Render again

The characters are sculpted in code and rendered with Blender 5.3 (Cycles). From `docs/art/source`:

```bash
MODE=title blender -b -P head.py -- title.png 1800 80
MODE=play blender -b -P head.py -- number-dunk.png 1800 80
```

The title and Number Dunk scripts load Arial Rounded Bold from macOS. On another system, change the font first.
macOS renders on a Metal GPU, and any other system on the processor.

The other pictures choose what to draw with a variable. `Q` lowers the detail for a quick look:

```bash
WHO=ruby Q=.75 blender -b -P cast.py -- ruby.png 640 40
WHO=rex Q=.9 blender -b -P dinos.py -- rex.png 860 48
Q=.9 blender -b -P things.py -- things 420 40
WHAT=plate-side-home blender -b -P places.py -- court-side.png 1920 32
python pack.py <renders folder> ../cutouts
```

`cast.py` takes `juno`, `ruby` (Amara), `amina` (Safiya) or `mei`, and a `POSE` of `spin`, `chest`, `leap` or `oops`.
`pack.py` needs Pillow. It trims each render, gives it its final name and saves it as WebP.
