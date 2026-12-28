# Selecting HVAC requirements

Use this procedure when an obligation, design limit or compliance claim can change a decision. General balances take supplied physical conditions and project constraints. They remain usable while jurisdiction or a provision is unresolved.

## Identify the governing basis

1. Establish the actual jurisdiction, region, municipality, site and approving authority from the project record. Identify work type, use of each part, stage, relevant dates and transition provisions. Check the right measure of height, depth, area or capacity for each trigger. A language, file location, unit system or code mentioned as an analogy is insufficient.
2. Define the decision and its interfaces. For an exhaust riser, identify served uses, emissions, adjacent occupancies, shared paths, operating cases and compartment crossings. Screen building, sanitary, environmental, fire, equipment, installation and testing obligations independently. For a replacement, check if it changes duty, risk, interfaces or classification even when ports match.
3. Select the implemented [jurisdiction module](normative/index.md). For an uncovered location, use the actual primary publications or project-provided authority for that place. Mark dependent conclusions open until verified. A missing catalog entry does not establish absence of a requirement.
4. Within a catalog select the relevant record by question. Read the file's common scope and evidence limits, the complete heading through the next peer or higher heading, or the complete table row with its header and notes. Recover clipped content and follow material definitions, exclusions and dated cross-references. Inspect the controlling provision itself before relying on a limit. A register abstract supports discovery, a publication identifies an act, and a tested product declaration applies to its stated configuration.

## Statutum for HVAC decisions

Once the [governing basis](#identify-the-governing-basis) is established, use Statutum first to find and read covered provisions. Keep the jurisdiction catalog for applicability routes, record boundaries and primary sources. The library can locate text even when a public viewer fails. Registration, availability and binding force are separate checks. For a document-only question identify the requested text without assigning jurisdiction to a project.

### Choose the text

1. Use the host's read-only `statutum-mcp` when available. Discover its actual tools. Credentials and connection settings stay with the host. Do not pass secrets, upload project data, publish source copies or make catalog access a prerequisite for independent design.
2. Resolve a project only from the supplied or confirmed project identity. Use `list_projects` to disambiguate and `get_project(project)` to check the matching ID, start, version and relevant pins, paging as necessary. There is no implicit active project. An only result, directory name or similar label is insufficient. If an assigned project is inaccessible (`project_not_found`), report the missing project basis. A separate general lookup cannot establish its selection.
3. Use `search_catalog(q)` with the designation including year or a distinctive title and, when known, the project ID. Distinguish similar numbers by issuer, date and title. Read `get_edition(edition)` for identity, sources, related editions and limitations. A record may lack text. Follow replacements only after checking the applicable transition.
4. Call `select_revision` with the returned edition ID and **one** basis. For the assigned project pass `project` and check its pin or selection basis. For an independent as-of inquiry pass `date` (prefer YYYY-MM-DD from evidence). Never combine project and date. With neither, latest is for discovery. To compare a project pin with a historical date, run separate selections and explain any difference. Follow an explicitly requested revision for reading without treating it as governing by default.
5. Inspect `basis`, `warning`, `state` and the returned revision independently. For `manual`, null revision, `no_rank`, `unavailable`, `no_effective_revision`, uncertain dates or a conflict, inspect options and `list_revisions(edition)`. Check amendments, effective intervals (exclusive end), adopting acts and project evidence. A scheduled, candidate or latest result cannot settle applicability on its own. Preserve uncertainty even when the warning is empty. If unresolved, keep alternatives conditional and identify what would decide between them.

### Read and cite

Use the returned opaque IDs unchanged. Inspect `get_revision(edition, revision)` for source and block information. Locate the clause with `search_revision(edition, revision, q)`. Match the exact number, parent section and subject. A mention inside another paragraph is a lead. Use `read_fragment(edition, revision, fragment)`, exhaust its continuations, then walk adjacent blocks, definitions, referenced clauses and notes to the decision boundary. A page of hits, one paragraph or the end of one cursor does not establish that boundary.

For paged calls keep the same arguments and follow `next_cursor` as `cursor`. Check tool errors and structured errors. Restart the affected query after `stale_cursor` or a release change. For `reduce_limit` restart with a smaller supported page or batch. If access, indexing or a tool fails, try the available exact-address route, the primary publication or an authorized project copy. Report any missing text and affected decision. An empty search cannot prove an exemption.

A `verified` fragment describes that text only. For `unverified`, `image_only`, missing text, damaged notation or uncertain boundaries, check the corresponding original before relying on the claim. Preserve the authoritative citation separately from the returned Statutum `url`. Give the designation, edition and revision, selection basis and date or project context, exact clause or table location, applicable qualifications, warnings and link to the read passage. Use the returned fragment URL for an exact block. A batch URL may point to the provision start. Keep project-specific decisions in project records. Share only permitted references and the necessary findings.

### Extended reading when available

Use only operations advertised by the connected server. The preceding route also works with the basic nine tools.

- For a topic spanning documents, `search_concepts` takes one to six phrases and optional project. Check coverage, remaining hits and selection warnings. Validate each edition against the actual basis, especially for a date query. Use `read_provisions` with one to four exact triples of edition, revision and fragment, passing the assigned project when applicable. On `revision_mismatch` refresh the project selection and search again.
- Use `get_toc` for headings, `read_provision` for surrounding blocks and `get_links` for references. Treat boundaries as suggestions. Check truncation, remaining blocks, links and graphics separately. Inspect unresolved links. For `page_only` verify logical boundaries against the original. For an oversized block use `read_fragment`.
- Page through `read_markup` on the relevant block. Check header scope, spans, units, footnotes, variables and graphic warnings. Missing markup, restrictions or incomplete images require original inspection. For PDF regions or sheets use the original PDF SHA-256 from the revision or binding, `list_drawings` to resolve the page and area, then `read_drawing` with that hash and area. Verify caption, adjacent context and legend. Inspect embedded assets in the authorized reader. A media hash cannot substitute for the PDF hash.

### Check an air requirement

For a confirmed Russian ventilation task select the system record and relevant building, sanitary and fire routes. For example, search `СП 60.13330.2020` and locate `7.1.1` within the resolved revision. Check paragraph number, surrounding conditions, definitions and references. If an explicit fragment is verified but the revision is disputed, report the text status and the date conflict independently. Do not silently apply the newest version.

Before passing a table value to [the engineering check](#turn-a-provision-into-a-check), identify the served room, occupancy or process, operating mode, row and column with units, footnotes, denominator, averaging time and point of measurement. Reconcile outdoor air, total supply and transfer separately. Keep the source address and scope with the calculation. A change of use or operation reopens selection.

**Change test.** A search finds a table row but the note distinguishing occupied and standby modes is outside the excerpt. Retrieve it or mark both dependent checks open. If the formula lacks a denominator or exponent, obtain the original. Continue unrelated mass and energy checks using explicit assumptions. When a wall or door defines the air path, agree the actual opening state and clear geometry with architecture under the same project basis.

## Turn a provision into a check

Keep the **source**, **applicability decision** and **engineering response** together in the project's existing records.

| Record | Minimum evidence |
| --- | --- |
| Authority | Issuer, document ID and edition, amendment, primary URL, exact clause/table/row with notes, source role and date checked |
| Applicability | Jurisdiction, use, work type, trigger and metric, dates and transitional rules, relevant exclusion or exception, binding or agreed basis |
| Check | Object, operating state, required variable and units, measurement location, direction of inequality, calculation or test method and tolerance |
| Result | Actual value or bounded range, revision and evidence, pass, fail, inapplicable with reason, or open with the missing fact and affected decision |

Distinguish a legally applicable obligation, an accepted means of substantiation, a contractual requirement, an engineering assumption and a manufacturer's limitation. For a dated reference establish the edition actually invoked. For an undated reference check the governing rules for amendments and replacement. Publication, effective date, current register status and the project's governing date answer different questions. Recheck the authority when those dates change.

Where two limits differ, first compare definitions, time bases, control volumes and operating states. Apply both when they genuinely govern together. If the resulting feasible interval is empty, record the conflicting provisions, test compliant alternatives and return the unresolved authority question for resolution. A stricter-looking number can belong to a different population or measurement point.

## Worked selection

A project gives a required outdoor-air delivery of 90 L/s to a teaching zone but no jurisdiction. At 240 L/s of uniformly mixed supply with an outdoor fraction of 0.30, delivery is 72 L/s. The 18 L/s shortfall against the **project brief** is demonstrable. Statutory adequacy is open. At the same supply rate a fraction of 0.375 would meet that one constraint. Recheck other zones, humidity, relief and plant capacity.

For a confirmed Russian school, follow [building and activity](normative/ru/index.md#school), select the actual room and population, establish the applicable edition and review the measurement basis. A change to a catering room introduces capture and replacement air and a separate sanitary branch. Preserve the original design basis until the new inputs are established. Record which part of the prior assessment can still be used.
