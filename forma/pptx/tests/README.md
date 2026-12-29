# Repeatable checks

Use [the local profiles](../references/profiles.md). Run `python -B -m unittest discover -s tests -v` from this skill or provide the absolute test path. The suite creates temporary inputs and rereads the saved copies. It covers the following cases.

- two layouts populated through existing placeholders while the table, series, notes, themes and relationships remain protected
- an isolated middle-run change with exact XML restoration, preserved first-run weight, last-run link and placeholder index, plus a stale input
- slide permutation retaining all parts except the presentation list
- misplaced notes-master list and extra, missing, duplicate or unresolved bar chart axes
- separate slide and notes master theme parts with the same generated palette. Test reopening the generated deck in PowerPoint as well as XML schema validation. Sharing one part can pass schema validation and still prevent opening.
- a broken axis crossing, tied maxima and zero flows preserved as numbers in the embedded book
- malformed and shortened table ranges, changed column count or header and a missing worksheet binding inside the chart workbook
- a false cache at the last point, a bad range, a truncated but internally consistent value series with an extra category, and a missing workbook

The isolated text mutation intentionally leaves related data unchanged. For a full revision regenerate from the checked source and compare every occurrence. Test a changed third input, a tie and a revised series range. Try deleting a note or changing an unrequested label and confirm preservation review fails even with the right total.

## Presets

[Preset tests](test_presets.py) cover all four themes, eight named layouts, a long Cyrillic caption, low flows, focused views and malformed profiles. They exercise slide and layout inheritance, an indirect theme color, a signed package, a content-free draft, a blocked overwrite and the preservation of native objects, links, notes and data after a restyle.

Run from the skill directory with a new output directory. Substitute checked values from the source workbook after recalculation. Confirm the three inputs and total against A1:A3 and A5 on the example sheet Расчёт and verify units. The runnable [fixture](../scripts/flow.cjs) writes an editable table, a three-run paragraph, notes and a native chart with embedded data.

```sh
out=$(mktemp -d)
for preset in technical corporate minimal academic
do
  node scripts/gallery.cjs "$out/$preset-gallery.pptx" "$preset"
  python -B scripts/deck.py audit "$out/$preset-gallery.pptx"
  node scripts/flow.cjs "$out/$preset.pptx" 145 325 1040 1510 1 "$preset"
  python -B scripts/deck.py audit "$out/$preset.pptx"
done
node scripts/flow.cjs "$out/tiny.pptx" 1 1 1 3 1 technical
node scripts/flow.cjs "$out/zero.pptx" 0 1 0 1 1 technical
node scripts/flow.cjs "$out/revised.pptx" 145 325 1140 1610 2 technical
python -B scripts/deck.py audit "$out/revised.pptx"
```

Compare both editions with the source independently. Check every chart label, table value, note, revision, unit and total. [Inspect renders](../operations/verify.md) and test object editing in the target host where available. Repeat after copying this directory alone with its assets into a temporary location.

For each gallery inspect eight slides and confirm a long figure caption fits above the source. On slide six check that the three components and aggregate are legible. For the small totals verify the columns remain proportional, each zero has a numeric label and the baseline stays at zero. Rebuild a preset's preview from its rendered gallery with `pdftoppm -f 6 -l 6 -singlefile -scale-to 800 -png "$pdf" "$out/$preset"`.

Use [preset commands](../operations/presets.md) on an independent template with inherited text. Compare the draft with the theme and slide. Try a second slide number, change the selected master and repeat. Confirm that no source text or links entered the draft. Review before applying. Compare the restyled copy with the original package and render every page. Test repeated instances of one layout and the longest actual category labels before adapting the schedule example.
