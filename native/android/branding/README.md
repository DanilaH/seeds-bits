# Launcher artwork

The selected RuStore 1.1.5 icon is D «Золото». Two yellow tiles show 4 and 6 above a striped sunflower seed on green.

- `store/icon-512.png` and `launcher-art.png` are the identical opaque 512 px master. The legacy splash uses the lossless WebP export via `seed-mark.xml`.
- `icon-{48,72,96,144,192}.png` are Lanczos exports for both standard and round legacy launcher resources. Vite also bundles the 96 and 192 px files for the browser and touch icon.
- `adaptive-art.png` is a 432 px layer with the whole icon centered at 240 px and 96 px edge bleed on every side. Android masks the layer on adaptive launchers and the system splash. The transparent adaptive foreground leaves the artwork in the background layer.
- Both WebP exports must match the decoded RGB of their PNG source. Keep the store master square without pre-applied masks.
