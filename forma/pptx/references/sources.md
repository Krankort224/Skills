# Source decisions

Original prose, code, presets and tests under the Skills MIT license. The following pinned comparisons and the supplied Forma office research informed the design. No upstream code, assets, benchmark data or schema files are redistributed.

| Reference | License record | Decision |
| --- | --- | --- |
| [pptx-from-layouts](https://github.com/tristan-mcinnis/pptx-from-layouts-skill/blob/46e7c6638305bcb424f257b5c49dcd2603dc71ea/README.md) | [MIT](https://github.com/tristan-mcinnis/pptx-from-layouts-skill/blob/46e7c6638305bcb424f257b5c49dcd2603dc71ea/LICENSE) | Profile before mapping. Enumerate all masters and layouts. Avoid clearing unspecified blocks. |
| [Hermes](https://github.com/NousResearch/hermes-agent/blob/a00791a9ab35395398ccbfa4df47636a893083d7/skills/productivity/microsoft-office/SKILL.md) | [MIT](https://github.com/NousResearch/hermes-agent/blob/a00791a9ab35395398ccbfa4df47636a893083d7/LICENSE) | Separate local operations. Require explicit replacement per run when matching across formatting boundaries. |
| [office-kit](https://github.com/office-kit/pptx/blob/bdfded702d915473ae6068f8a8e5313cc72234b8/skill/SKILL.md) | [MIT](https://github.com/office-kit/pptx/blob/bdfded702d915473ae6068f8a8e5313cc72234b8/LICENSE) | Inspect rendered edits and check package structure independently. Browser preview and SDK validation remain optional external profiles. |
| [PPTBench](https://github.com/SynthGL/PPTBench/blob/8b16dc5bf91af4ecbc3a7ea9015da8d282bb95e2/src/pptbench/scoring.py#L343) | [MIT](https://github.com/SynthGL/PPTBench/blob/8b16dc5bf91af4ecbc3a7ea9015da8d282bb95e2/LICENSE) | Test target accuracy and protected relationships, notes, opaque parts and embedded data separately. Use synthetic multilingual fixtures. |

The [execution profiles](profiles.md) name optional external dependencies. Retain their distribution notices if packaging them separately. No commercial fonts or third-party templates are bundled.
