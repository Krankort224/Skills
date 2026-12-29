# Method and source boundaries

Original instructions, presets, code and synthetic branches. The following pinned references informed the design through a supplied research review. No third-party implementation, examples, benchmark data or assets are bundled. License pointers document the reviewed sources, with no inherited file notices asserted for this independent implementation.

| Source at reviewed revision | Decision |
| --- | --- |
| [Mpayro · excel-write-verify](https://github.com/Mpayro/excel-skills/blob/63df594d3c8748aeb47d8be0070b51abcf625727/plugins/excel-skills/skills/excel-write-verify/SKILL.md), [MIT](https://github.com/Mpayro/excel-skills/blob/63df594d3c8748aeb47d8be0070b51abcf625727/LICENSE) | Combine a precondition, a permitted package difference and independent calculation. Check the old value for every assignment in the fixture. |
| [MiniMax · formula diagnostics](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/skills/minimax-xlsx/scripts/formula_check.py), [MIT](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/LICENSE) | Keep static checks separate from calculation. Use distinct input and output directories to avoid same-name conversion conflicts. |
| [Hermes · restructuring](https://github.com/NousResearch/hermes-agent/blob/a00791a9ab35395398ccbfa4df47636a893083d7/skills/productivity/microsoft-office/references/restructuring.md), [MIT](https://github.com/NousResearch/hermes-agent/blob/a00791a9ab35395398ccbfa4df47636a893083d7/LICENSE) | Map dependent objects explicitly. Require evidence of cache renewal after conversion. |
| [SpreadsheetBench · README](https://github.com/RUCKBReasoning/SpreadsheetBench/blob/49b73a94775fb489063f60ca1865e3a650079a79/README.md) | Reuse the idea of varying inputs. No dataset or evaluator transferred and no redistribution rights assumed. |

The separately marked proprietary combined Qwen XLSX skill is excluded. External dependencies remain separate installations under their own terms. Inspect the applicable distribution notices for Python (PSF), lxml (BSD and bundled native library notices), XlsxWriter (BSD), LibreOffice (MPL and component notices) and the selected fonts. No external executables, fonts or packages are redistributed here.
