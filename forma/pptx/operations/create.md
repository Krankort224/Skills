# Composition

Start with the audience's question, the evidence that answers it and the implication supported by that evidence. Select a sequence of slides accordingly. For an engineering review, lead with the total and boundary, show component readings, then a schematic if it explains their relationship. Distinguish measurements, assumptions and calculated values. Give each slide one useful heading. Keep the source revision visible and put cell addresses, qualifications and presenter cues in native notes.

Use the approved sample or choose a [preset](presets.md). Keep the same semantic role consistent across slides.

- Establish canvas size and align recurring titles, content and footers through named layouts. Use an explicit reading order. On a wide screen try 30–34 pt titles, 20–24 pt body and 16–20 pt chart labels. Inspect at intended viewing size before reducing text. Check the longest names, sign, decimal separator, Cyrillic and raised unit characters.
- Use real tables for lookup, units in headers and aligned precision. Use a native chart for comparison with an editable workbook, explicit categories, meaningful baseline, direct labels and consistent scales across editions. Never silently turn a missing observation into zero.
- For diagrams trace source to terminal with native nodes and attached connectors. Place tags along clear segments. Distinguish joins from crossings, give direction and a legend, and use identifiers matching the schedule. Label schematic views without scale. Preserve a supplied measured drawing's aspect ratio, orientation, dimensions and provenance. Split a dense drawing into an overview and keyed details.
- Reconcile repeated numbers and alt text to the same input edition. [Verify](verify.md) every slide, including the native chart behind the rendered labels.

## Reuse a layout

The [local layout module](../scripts/layouts.cjs) creates a 16:9 deck. Use the [Node profile](../references/profiles.md) from the skill directory. The [gallery](../scripts/gallery.cjs) and [schedule](../scripts/flow.cjs) give working examples.

```js
const deck = require('./scripts/layouts.cjs')('technical')
deck.page('Statement', {
  heading: 'Airflow across three branches', detail: '1,510 m³/h',
  evidence: 'The three readings match the schedule total.',
  source: 'Synthetic schedule, revision 1', notes: '145 + 325 + 1040',
})
deck.save('statement.pptx')
```

Every page takes `heading` and `source`, plus optional `notes`. Supply these additional fields by role. Reuse the same layout for repeated pages.

| Layout | Additional fields | Use |
| --- | --- | --- |
| Title | detail | Topic and scope |
| Section | detail | Section number or boundary above the title |
| Statement | detail, evidence | One claim and its basis |
| Comparison | left, leftText, right, rightText | Matched options or periods |
| Table | detail | Takeaway and editable rows |
| Figure | detail | Caption below the native diagram |
| Chart | detail | Unit and direct labels |
| Summary | finding, basis, action | Conclusion and follow-up |

Table, Figure and Chart also require a third argument, a function receiving the slide and an exhibit rectangle in inches. Insert the native object there. Validate the exported table IDs and chart workbook for the actual data. The schedule fixture repairs only its own two-slide example. Use the gallery's synthetic values only for demonstration.
