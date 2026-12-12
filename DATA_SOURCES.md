# Data sources · 数据来源 · Datenquellen

[中文 README](README.md) · [English README](README_EN.md) · [Deutsche README](README_DE.md)

| Bundled table | Content and generator | Upstream sources |
|---|---|---|
| [`known_en.json`](scripts/known_en.json) | 3,901 general headwords and 1,750 additional CET-4 entries used for familiarity markers; see [exporter](research/export_known.py). | [KyleBing/english-vocabulary](https://github.com/KyleBing/english-vocabulary) · [BSD-3-Clause notice](https://github.com/KyleBing/english-vocabulary/blob/731240a848dca14e2cf17510f384312b788863c1/LICENSE) |
| [`p2g.json`](scripts/p2g.json) | Aggregate phoneme-to-spelling counts; see [exporter](research/export_p2g.py) and [counting code](research/e0_spelling.py). | [CMUdict notice](https://github.com/cmusphinx/cmudict/blob/master/LICENSE) · [wordfreq: program and data terms](https://github.com/rspeer/wordfreq#redistribution) |
| [`affix_rel.json`](scripts/affix_rel.json) | Morpheme-boundary proportions and sample counts; see [generator](research/build_affix_rel.py). | [MorphoLex-en terms (CC BY-NC-SA 4.0)](https://github.com/hugomailhot/MorphoLex-en/blob/master/LICENSE.md) · [Sánchez-Gutiérrez et al.](https://doi.org/10.3758/s13428-017-0981-8) |

These links identify input datasets and their published upstream terms. The exact source snapshots used for every bundled table are not pinned here. This page does not declare a project-wide license or determine redistribution terms for the derived tables.

中文：三份数据分别用于熟词标记、音素到拼写的统计、语素边界统计。各数据源的上游条款见表格；本页不声明 Word Forge 的统一许可证，也不判定派生数据的再分发条件。

Deutsch: Die drei Tabellen dienen der Erkennung vertrauter Wörter, der Laut-Schrift-Statistik und der Auswertung von Morphemgrenzen. Die genannten Bedingungen stammen aus den jeweiligen Quellen. Diese Seite legt weder eine projektweite Lizenz noch die Weitergabebedingungen für die abgeleiteten Tabellen fest.
