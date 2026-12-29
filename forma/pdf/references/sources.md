# Provenance and dependencies

Original prose, scripts and synthetic examples. The following sources informed the design. No external implementation, skill, weights, fonts, sample pages or benchmark records are redistributed.

| Pinned material | Decision | Upstream terms |
| --- | --- | --- |
| [Hermes PDF](https://github.com/NousResearch/hermes-agent/blob/a00791a9ab35395398ccbfa4df47636a893083d7/skills/productivity/pdf/SKILL.md) | Consulted operation coverage and form review. Keep page and region classification independent. | [MIT, Nous Research](https://github.com/NousResearch/hermes-agent/blob/a00791a9ab35395398ccbfa4df47636a893083d7/LICENSE) |
| [Docling](https://github.com/docling-project/docling/blob/1576517131461757620d1acec062f25e3cf16d82/docling/.agents/skills/docling/SKILL.md) | Separate structured extraction from OCR fallback. No model dependency. | [MIT, Docling Contributors](https://github.com/docling-project/docling/blob/1576517131461757620d1acec062f25e3cf16d82/LICENSE) |
| [Open PDF Studio](https://github.com/OpenAEC-Foundation/open-pdf-studio/blob/f09e0664b29ada7b40a3c661d0fe3bb534821599/README.md) | Use scale and annotation behavior as review questions. No editor integration. | [LGPL v3](https://github.com/OpenAEC-Foundation/open-pdf-studio/blob/f09e0664b29ada7b40a3c661d0fe3bb534821599/LICENSE.md), README specifies or later |
| [Revision Lens](https://github.com/akapoor308/revision-lens/blob/d098782695ccddaade17c625bc8155dd2a5128cd/README.md) | Compare insertions and deletions. Use independent keys for moves. | [MIT, Revision Lens contributors](https://github.com/akapoor308/revision-lens/blob/d098782695ccddaade17c625bc8155dd2a5128cd/LICENSE) |
| [OmniDocBench](https://github.com/opendatalab/OmniDocBench/blob/66489b1cba746369d3312e8238248143e086d130/README.md) | Separate region, text, table and order checks. No official benchmark score. | [Apache-2.0 code](https://github.com/opendatalab/OmniDocBench/blob/66489b1cba746369d3312e8238248143e086d130/LICENSE). Dataset and model reuse unassessed and excluded. |

For PDF 1.7 coordinates, page objects and measurement dictionaries consult [ISO 32000-1:2008, especially §12.9](https://opensource.adobe.com/dc-acrobat-sdk-docs/standards/pdfstandards/pdf/PDF32000_2008.pdf#page=487). Reference only.

## Local dependency reference

Python 3.12 profile. Check actual installed releases and notices before deployment. These version identifiers describe compatible inputs, not a redistribution grant.

- Structure and rendering use pypdf 6.21.4 (BSD-3-Clause), pdfplumber 0.11.9 (MIT), pypdfium2 5.13.0 (BSD-3-Clause / Apache-2.0, separate PDFium and third-party notices) and Pillow 13.0.0 (MIT-CMU).
- Creation examples use ReportLab 4.4.10 (BSD) and a local DejaVu Sans TTF (Bitstream Vera terms and DejaVu additions). Confirm embedding rights for the supplied font.
- Optional recognition uses Tesseract 5.5.0 (Apache-2.0). The Debian English language package carries a separate Apache-2.0 notice. Check the actual language asset independently. Record font and trained data fingerprints when reproducing results. No other weights, datasets or external services are required.
