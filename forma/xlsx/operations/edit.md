# Edit with a preservation plan

**Adapt.** Match roles to named ranges or stable table columns. Establish replaceable cells, protected formulas, reusable row patterns and overflow rules. Map [styles](presets.md) by meaning. Numeric style IDs are workbook-local. On a copy apply only the intended attributes, retaining data types, number formats, validation, protection, filters, print settings and existing conditional rules unless in scope. Check a populated row, an empty row and an overflow case before extending the pattern.

Inspect first. Define source fingerprint, sheet identity, expected old formula or typed value, intended replacement, permitted dependent changes and protected content. Stop a conflicting write if the baseline differs. Save to a new destination.

Before choosing a writer inspect content types, relationships, extensions and opaque parts. Check VBA and macro sheets, signatures, encryption, Power Query and custom XML, data models, connections, external links, embedded objects, controls, slicers, drawings, comments, pivot caches and shared or spilled arrays. If fidelity is uncertain, test an unchanged round trip on a disposable copy. Use a preserving application or a narrowly validated package change. Preserve the original format and protection. For a signed file establish signature consequences and the authorized signing route first. If no writer qualifies, report the exposed objects and keep a proposed change list separate.

For a scalar change validate type, units and constraints. Avoid mutating a shared string in place if unrelated cells use it. For a formula compare its original expression and attributes, write invariant function names and separators for OOXML and map its downstream consumers. Account for recalculation flags, caches and any explicit chain changes. Never substitute constants for editable formulas.

## Insertion, deletion and moves

1. Map each surviving record and field to its new location. Identify deletions, new rows, range expansion at both boundaries, totals, hidden rows and filtered records. Distinguish copying from moving and structural insertion. A dollar anchor controls copying and can still move on insertion.
2. Trace both sides of references across sheets. Check relative, absolute, mixed and structured forms, local and global names, whole-column ranges, table headers and totals, arrays, spills and indirect text references. Translate with a compatible engine or parser, avoiding blind string substitution.
3. Update table and filter bounds, chart series and drawing anchors, validation lists, conditional formulas and their origin, summaries, pivot sources and cache policy, print areas and breaks. Include dependencies outside the moved block. Avoid splitting array formulas or introducing duplicate field names.
4. Reopen and compare the expected map at the first, middle and last affected records plus the untouched margins. Recalculate with a distinguishing value in the new or surviving boundary record. A deleted target needs an explicit replacement or a reported unresolved reference. [Verify](verify.md) formulas, data, objects and print output separately.
