# Execution profiles

Choose per operation. Use trusted small files in a private workspace. Keep untrusted inputs isolated, disable active content and link refresh. No external upload or global installation is needed.

- **Native editor.** A compatible local presentation application can instantiate layouts, edit linked objects and inspect reading order. Work on a copy and compare parts after saving. Test application-specific features in the target application. A LibreOffice rendering does not establish PowerPoint behavior.
- **Package inspection and edits.** [deck.py](../scripts/deck.py) uses Python 3.12 and lxml 6.1.1. The [preset commands](../operations/presets.md) share that Python profile. Only chart audit needs openpyxl 3.1.5. The profile assumes ordinary Transitional PPTX part paths, internal relative links and files that fit in memory. It neither executes macros nor evaluates formulas. It is not a sandbox or schema validator.
- **Synthetic creation.** [flow.cjs](../scripts/flow.cjs) uses Node.js 24, pptxgenjs 4.0.1 and jszip 3.10.1. The [layouts](../scripts/layouts.cjs) read the selected Markdown preset locally. Keep Node dependencies resolvable from the script directory. The fixture accepts three integer flows and a checked positive sum for system П1. Adapt the source captions, ranges and composition for other inputs. For the known A1:B5 example the generator restores the worksheet table binding, header and range and supplies missing default cell formats. Do not apply these repairs to arbitrary inputs.
- **Visual checks.** Export copies with an available compatible renderer. One Linux route uses LibreOffice Impress and Poppler. Use fresh profile and output directories, inspect page count, text and fonts, then [review every page](../operations/verify.md).

```sh
stage=$(mktemp -d)
mkdir "$stage/pdf"
soffice -env:UserInstallation="file://$stage/profile" --headless --convert-to pdf --outdir "$stage/pdf" example.pptx
pdfinfo "$stage/pdf/example.pdf"
pdffonts "$stage/pdf/example.pdf"
pdftotext -layout "$stage/pdf/example.pdf" -
pdftoppm -scale-to 1600 -png "$stage/pdf/example.pdf" "$stage/page"
```

## Package commands

Use paths from the skill directory or pass the script by absolute path. Keep output outside the skill. JSON reports may contain private text and URLs.

```sh
python -B scripts/deck.py inventory "$source" --summary
python -B scripts/deck.py inventory "$source"
python -B scripts/deck.py edit "$source" --plan "$plan" --output "$copy"
python -B scripts/deck.py diff "$source" --output "$copy"
python -B scripts/deck.py audit "$copy"
```

The summary reports slide order and visibility, layouts and counts of objects, tables, charts and external links without text or URLs. Full inventory lists part hashes, relationships, themes and local shapes. It includes field text in the run list. For editing, inspect the underlying paragraph first. Each edit addresses a slide part, shape ID, zero-based ordinary text run across paragraphs (excluding fields), expected full text and replacement. A plan can alternatively specify a complete slide permutation by part path. The following plan exercises an isolated run.

```json
{"runs":[["ppt/slides/slide1.xml",3,1,"1510","1610"]]}
```

Diff reports changed part paths including additions and removals. Review the actual differences. Audit checks notes-master order and the two axis references on 2D bar charts. It follows conventional chart links and compares dense one-dimensional A1 references against literal embedded cells. For worksheet tables it checks bindings, bounds, column counts and headers. It flags series crossing a table boundary and tables extending past populated cells. Review intentional exceptions separately.

This is a targeted audit. Check external books, dynamic ranges, scatter axes, true multilevel categories, sparse data, fields, chart extensions and inherited styles separately. An empty chart set needs reconciliation with the expected inventory.
