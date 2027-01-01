# Luke informational diagrams

Editable TikZ sources and vector PDF assets, created 2026-12-23. These are native book graphics, not outputs from Banana, Blender or Claude Design. Main Scripture text and chapter order are preserved.

- `luke-journey`: chapter 9, narrative milestones from Luke 9:51; 13:22; 17:11; 18:35; 19:1-44. Arrows mean narrative progression, not reconstructed geography or duration.
- `luke-lost-found`: chapter 15, the three parables read from 15:1-2 to the open ending at 15:28-32. Avoid a probability/value chart.
- `luke-passion-resurrection`: chapter 22, a selective narrative sequence across Luke 22-24. It does not assert a detailed chronology, exact trial locations or the identity of Emmaus.

Build each `.tex` using XeLaTeX. The builder's Pandoc resource path resolves `figures/*.pdf` from the canonical manuscript directory. All diagrams use editable labels and embedded text; no raster illustration is required.

- `luke-sites-map.pdf` / `.png`: extracted from the final front map. Editable source remains in the repository file `templates/pdf/gospel-of-luke.latex`; the map is a relative-location schematic. Emmaus is explicitly unpinned.
