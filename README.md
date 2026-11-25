# Surgical world models as training simulators: literature tables, role map, and episode schema

Companion material for the review article

> Kim, K., Oh, N., and Jung, K.-H. *World Models as Training Simulators for Surgical Robots: A Review and a Data Roadmap.* Submitted to *Frontiers in Robotics and AI* (Biomedical Robotics).

The article reviews physics-based surgical simulators, world models in general robot learning, and surgical world models against six requirements for a training simulator, and proposes a roadmap to "simulation-grade" surgical data. This repository holds the parts of that work that are meant to be updated after publication.

## Contents

| Path | Content |
|---|---|
| `tables/supplementary_tables_S1-S4.pdf` | Supplementary Tables S1–S4 as submitted: physics-based surgical simulators (S1, with the rating rubric for requirements R1–R6), surgical world models on the role map (S2), public surgical datasets and the channels a training simulator requires (S3), and the episode schema by acquisition tier (S4) |
| `tables/*.tex` | LaTeX sources of the four tables |
| `figures/role_map.pdf` | Role map of world models in robot learning (Figure 2 of the article) |
| `schema/episode_schema.json` | The simulation-grade episode schema (Supplementary File S1): field names, data types, units, minimum rates, and synchronization tolerances |
| `governance/table_S5_governance_checklist.md` | Supplementary Table S5: governance checklist |
| `CHANGELOG.md` | Additions and corrections after the cut-off date, with their dates |

## Cut-off date and updates

The inventory in the article is dated **November 2026**. Systems and datasets that appear after that date are added to the tables here and recorded in `CHANGELOG.md`; the requirements, the role map, and the gates of the article are the fixed criteria against which they are read. The first commit of this repository (2026-11-25, `v1.0-submission` in `CHANGELOG.md`) holds the files that accompany the submitted manuscript.

Corrections and additions are welcome through issues or pull requests. Please include a citable source for any number.

## Citation

Please cite the article. A full reference will be added here on publication.

## Licence

Text, tables, figures, and the schema are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers in the tables are as reported by the cited sources; ratings and assessments are the authors'.

## Contact

Kyungwon Kim, Clinical Robotics and Embodied AI Research Center, Samsung Medical Center, Seoul, Republic of Korea (gmkgw93@gmail.com)
