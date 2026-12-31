# Visual style

A reader should be able to follow a page from its pictures alone.

## Color has one meaning

| Color | Meaning | Hex |
|---|---|---|
| Blue | Compute: arithmetic on the chip, prefill, and the speed it produces | `#257de0` |
| Aqua | Memory: size, bandwidth, KV cache, decode | `#00b894` |
| Violet | Network and storage links | `#6a4ce2` |
| Gray | Waiting or idle time | `#a9a9a9` |
| Orange | Money: cost, price, revenue, valuation | `#f47230` |
| Yellow | A guess: draft tokens, work that may be thrown away | `#f2a600` |
| Green, with a ✓ or a word | Kept, finished, useful | `#008a17` |
| Red, with a ✕ or a word | Rejected, failed, wasted | `#ec4647` |
| Dark or mid gray fill | Neutral: model weights, structure, anything without one of the meanings above | `#555555`, `#8a8a8a` |

**Timelines** use the same dots everywhere, named in the subtitle: blue for a product or a technical step, orange for money, violet for another party (a purchase, a partner, an owner, a foundation), green for adoption or for something opened to everybody, red for something dropped or a problem, gray for the rest.

The hues come from a palette checked for color-blind separation. Green and orange are too close for some readers, so never place them side by side without labels. Color never carries meaning alone: add a word or a mark.

## Rules

1. **The title states the takeaway**, not the topic. "Output was 22% of tokens and 65% of revenue", not "Token breakdown".
2. **One axis.** Two measures with different units become two charts.
3. **Every picture has** a source and date printed on it, alt text that could replace it, and a caption that starts `**Figure N. Takeaway.**` and ends with source and date.
4. **Every picture has a script.** `make visuals` rebuilds all of them. Data comes from `data/`, never from numbers typed into a chart, except for labeled models and schematics.
5. **Text must fit.** `svgkit.py` and `chartkit.py` measure text and stop the build when a label overflows or overlaps.
6. **Look at it.** Render with `scripts/viz/shoot.mjs`, open the picture, fix it, then record the date in the `viewed` column of `data/visuals.csv`.
7. **Animations** are SVG, 6 to 14 seconds, loop, and still make sense as a single frame. They use no scripts, so GitHub plays them.
8. **Interactive pages** are one self-contained HTML file: no outside files, light and dark, keyboard friendly, no sideways scrolling on a phone.
9. **Say "simplified", "illustrative" or "model"** on the picture when it is one.

## Tools

| Need | Use |
|---|---|
| Diagram or animation | `scripts/viz/svgkit.py` |
| Before and after, table of near misses, row of boxes (stories and cases) | `scripts/viz/story_kit.py` |
| Chart from data | `scripts/viz/chartkit.py` |
| Flow with many steps on github.com | Mermaid block, checked by `scripts/checks/check_mermaid.mjs` |
| Look at the result | `node scripts/viz/shoot.mjs OUTDIR FILE` (add `@3` to an animation for the frame at 3 seconds) |
