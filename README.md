# Surgical world models as training simulators: literature tables, role map, and episode schema

Companion material for the review article

> Kim, K., Oh, N., and Jung, K.-H. *World models as training simulators for surgical robots.* Manuscript in preparation.

The article reviews physics-based surgical simulators, world models in general robot learning, and surgical world models against six requirements for a training simulator, and assembles published work into a roadmap to "simulation-grade" surgical data. This repository holds the parts of that work that are meant to be updated after publication.

## At a glance

**Role map.** Seven roles a world model can play in robot learning, with representative general-robotics results (top) and the surgical systems that hold each role (middle and bottom). Hatched cells are roles that no surgical system had filled as of November 2026.

![Role map of world models in robot learning](figures/role_map.png)

**The data behind surgical world models.** (A) Training-corpus size for representative world models and for Open-H-Embodiment, the largest open surgical-robot corpus. (B) Composition of Open-H-Embodiment by realism tier and by modality. (C) Presence of each channel a training simulator requires in twelve public surgical datasets.

![The data behind surgical world models](figures/data_behind_surgical_world_models.png)

The episode schema, acquisition tiers, and hardware-in-the-loop cycle are drawn in [`figures/simulation_grade_data.pdf`](figures/simulation_grade_data.pdf) (Figure 4 of the article).

## Contents

| Path | Content |
|---|---|
| `tables/supplementary_tables_S1-S4.pdf` | Supplementary Tables S1–S4 as submitted: physics-based surgical simulators (S1), surgical world models on the role map (S2), public surgical datasets and the channels a training simulator requires (S3), and the episode schema by acquisition tier (S4) |
| `tables/*.tex` | LaTeX sources of the four tables |
| `figures/role_map.pdf`, `.png` | Role map of world models in robot learning (Figure 2 of the article) |
| `figures/data_behind_surgical_world_models.pdf`, `.png` | The data behind surgical world models (Figure 3 of the article) |
| `figures/simulation_grade_data.pdf` | Episode schema, acquisition tiers, and the hardware-in-the-loop cycle (Figure 4 of the article) |
| `tables/requirement_items.csv`, `tables/requirement_items.md` | What the sources of every row of S1 and S2 report under requirements R1–R6, item by item, with the page of the source (Supplementary File S2); definitions and recording rules in the `.md` file |
| `schema/episode_schema.json` | The simulation-grade episode schema (Supplementary File S1): field names, data types, units, minimum rates, synchronization tolerances, and the value source of each feature |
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
