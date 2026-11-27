# Changelog

Additions and corrections to the literature tables, the role map, and the schema, newest first.

## 2026-11-27 — corrections after checking every cited source against its full text

- **S1 (physics-based simulators).** Mussin et al.: MPM step time 1.7–5.9 ms (was 2.1–5.9). TET: landmark error is an RMSE of 11.8 mm (rigid registration 5.9 mm, static model 14.2 mm), not a median. ORBIT-Surgical needle lift is marked as a state-based policy.
- **S2 (surgical world models).** FoMo-FD follows the accepted journal version: 95.6% detection, 2.5% false alarms; status is now J. SurgVista is conditioned on instrument keypoint trajectories taken from video, not on robot kinematics; its row moved to the pseudo-action group (after SAW), with GraSP, SurgToolLoc-2022, and CholecTrack20 as data and no simulator role. VisuoSpatial Foresight: 7,115 episodes (was 7,003). SurgWM: data given as SurgToolLoc-2022; the approximate hour count was removed. Cosmos-H-Dreams: training a policy on generated episodes is listed as future work.
- **S3 (datasets).** StereoMIS: 16 sequences (3 porcine, 3 human), was 11. Note a now says the Open-H entries were checked against the dataset cards and metadata of the release.
- **S4 (schema by tier).** OR-X removed from the Tier 2 precedents (its public page does not support the claim). Caption wording made explicit for the column "In Open-H v3".
- **S5 (governance checklist).** FedSurg cited in its journal version (Medical Image Analysis 115, 104290) and described as generalizing poorly to an unseen centre. Lee et al. 2024 moved to the sentence on autonomy levels (86% of the surgical robots cleared by the FDA from 2015 to 2023 were at the lowest level).
- **Captions of S1 and S2.** The evidence grades (RC, RO, SQ, OL, QD) are defined in the captions, from strongest to weakest.
- **Figure.** `figures/simulation_grade_data.pdf`: OR-X removed from the Tier 2 precedents in panel B.
- References that were preprints and have since been accepted are cited in their accepted versions in the supplementary PDF.

## 2026-11-25 — v1.0-submission

- Tables S1–S4, the role map, the episode schema (version 0.4), and the governance checklist as submitted with the manuscript. Literature cut-off: November 2026.
- Figures 2–4 of the article added (role map and data figure shown in the README).
