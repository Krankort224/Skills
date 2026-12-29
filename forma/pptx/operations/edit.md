# Targeted edits

Begin with the [source inventory](source.md). List allowed parts, objects, values and follow-on changes. Record the expected original text or data at each address.

- Within a shape, map requested character spans to paragraph, run and offset. Preserve unaffected prefixes and suffixes, run properties, spaces, language and hyperlink IDs. If a match spans runs, allocate the replacement explicitly across them. Retain each intended link on the appropriate text. A field or ambiguous link boundary needs separate handling. Never flatten the paragraph or clear unspecified shapes.
- For table changes retain cell identity, spans, borders and header semantics. For a chart, resolve its workbook and actual formulas first. Update the authorized cells and all affected series, category references, caches and labels. Recalculate formulas with a compatible engine and compare the independently expected values. A local correction to an isolated text example does not refresh the rest of a report.
- For a reorder, permute the complete slide ID entries. Keep slide parts, relationship targets, media, notes and comments attached. Review section boundaries, custom shows, navigation links, page fields and references such as “next slide” separately.

Save to a new file, reopen and [compare](verify.md). Recheck all affected slides after each correction.
