# Key art

Rendered 3D key art that replaces the rejected round 0 characters. Every design and screen starts from it.

| Picture | Use |
| --- | --- |
| [Title](title.png) | Juno in mid-air, Trike cheering, packed arena |
| [Number Dunk](number-dunk.png) | One sum, three numbered basketballs |

The owner has not approved this look yet. Work continues in the meantime. Apply their feedback when it arrives.

Transparent cut-outs and empty arena plates for building screens are in [cutouts](cutouts/): `juno-dunk`, `juno-dribble`,
`trike`, `ball`, `plate-front` and `plate-side`, all WebP. The side plate already contains the hoop.

## Known gaps

- Juno's hair is too smooth on top and her jersey needs cloth folds.
- Trike's hands and feet are too simple.
- In Number Dunk the nearest fans look like pegs, and Juno should look at the hoop.

- Only Juno and Trike exist so far. Show no other hero or dinosaur until each has its own rendered art.

## Render again

The characters are sculpted in code and rendered with Blender 5.3 (Cycles). From `docs/art/source`:

```bash
MODE=title blender -b -P head.py -- title.png 1800 80
MODE=play blender -b -P head.py -- number-dunk.png 1800 80
```

The scripts select a Metal GPU and load Arial Rounded Bold from macOS. On another system, change both first.
