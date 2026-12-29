# Sources and provenance

This skill's text and Python implementation are original. No external code or prose is vendored.

- https://github.com/drharunyuksel/docx-report-skill — inspiration for unified design tokens and reusable typography, table and page components. Upstream advertises MIT licensing.
- https://github.com/KaguraNanaga/format-agent-skill — conceptual separation of source roles, formatting intent, deterministic mutation and preflight. No implementation is copied; the earlier repository investigation identified PolyForm Noncommercial terms.
- https://python-docx.readthedocs.io/en/latest/ — authoritative API reference for the high-level editing library.
- https://learn.microsoft.com/en-us/office/open-xml/word/structure-of-a-wordprocessingml-document — authoritative WordprocessingML structure reference.
- The environment's documents skill, when available — rendering and specialized editing guidance; discovered at execution time, not vendored or assumed universally installed.

Preset values are authored design defaults, not regulatory compliance claims. Example content is demonstration material. Personal portfolio content is never included in this shared skill.


## Review and comparison

The review code, working instructions and synthetic fixtures are original. The following are method comparisons only. No third-party runtime, fixture, schema, model or notice file is bundled.

| Source at the examined revision | Decision |
| --- | --- |
| [Word baseline](https://github.com/Krankort224/Skills/tree/d905a051a4310bc86723d9d642f4103f16f12c42/forma/word) · repository MIT | Move the existing library, examples, toolkit and tests intact. |
| [Anthropic DOCX](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/docx/SKILL.md) · adjacent LICENSE.txt, Apache-2.0 | Compare editing tasks. Keep a bounded local change profile. |
| [MiniMax template guide](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/skills/minimax-docx/references/scenario_c_apply_template.md) · MIT | Separate structural filling from visual borrowing. |
| [Hermes comments](https://github.com/NousResearch/hermes-agent/blob/a00791a9ab35395398ccbfa4df47636a893083d7/skills/productivity/microsoft-office/scripts/docx_comments.py) · MIT | Check anchor and body independently. Limit local writes to classic comments. |
| [docx-trackdiff](https://github.com/stephenlzc/docx-trackdiff/blob/1b873b586b1c12b6e831f4bac8c121be102a39ab/scripts/verify_tracked.py) · MIT | Test both projections with case-sensitive references and protected parts. |
| [WordEval](https://github.com/microsoft/WordEval/blob/97fbcdad451e1d263810aa671640f7fa682a83e9/README.md) · MIT code | Test native object state when Word is available. No external test data. |
