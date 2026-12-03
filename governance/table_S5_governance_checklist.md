# Supplementary Table S5. Conditions for pooling simulation-grade surgical data across institutions

Companion to the governance section of *World models as training simulators for surgical robots*. The table lists, for each party, what pooling would ask of it, what it would gain, the risk it would bear, and the mitigation; the second part lists the consent, linkage, and export rules assumed for Tier 4 (clinical recording) data; the third lists conditions for releasing models trained on clinical data.

Abbreviations: GDPR, General Data Protection Regulation (European Union); HIPAA, Health Insurance Portability and Accountability Act (United States); EAES, European Association for Endoscopic Surgery; SAGES, Society of American Gastrointestinal and Endoscopic Surgeons; QI, quality improvement; TRE, trusted research environment; DUA, data-use agreement.

## Part A. Incentives, risks, and mitigations by party

| Party | Contribution | Gains | Risk borne | Mitigation |
|---|---|---|---|---|
| Hospitals | Curated Tier 3–4 episodes with outcome linkage | Authorship and citation credit agreed in advance; access to models trained on pooled data; QI value | Curation cost; data-protection and reputational exposure | Standard DUA; honest-broker linkage inside the institution (Part B); TRE access instead of download where required |
| Surgeons | Teleoperation records, including take-overs and boundary violations | Feedback on their own performance; credit | Recorded take-overs and boundary violations are a discoverable record of error | Operator identity removed on export; use restricted to research and QI; legal protection where it exists; safety-event fields optional |
| Vendors | Device logs, force telemetry (da Vinci 5; Kneuertz et al., 2025), proprietary simulators | A shared benchmark for the autonomy features they would have to certify | Competitive and regulatory exposure | Embargoes; field-of-use clauses; aggregated releases; TREs. No data-access agreement for surgical-robot telemetry has been published, so pooling would need a new one |
| Patients | Their recorded procedures and linked outcomes | Indirect benefit only | Residual re-identification risk | Stated consent model per dataset; quasi-identifier coarsening; never-exported fields (Part B) |
| Convener (Open-H consortium, SAGES, or EAES) | A standard DUA and the schema extension | A common benchmark and dataset | Perceived bias | Published DUA; governance metric = number of institutions and platforms contributing episodes in the schema, starting from the >50 institutions already contributing to Open-H (Open-H-Embodiment Consortium et al., 2026) |

## Part B. Consent, outcome linkage, and export rules (Tier 4)

| Item | Rule assumed here |
|---|---|
| Ethics determination | Each institution's ethics board determines whether recording is research or QI. |
| Consent model | Stated per dataset: opt-in, or notice with opt-out where approved. In the dataset paper and the cards of the four clinical procedure sets of Open-H-Embodiment we found no statement of consent or ethics approval (searched on 3 December 2026); the absence of a statement does not show that consent or approval was lacking. |
| Outcome linkage | Done inside the institution by an honest broker who holds the re-identification key; only linked outcomes without direct identifiers leave. While the key exists, such data are pseudonymized in the terms of GDPR and remain personal data. This is the opposite of the de-identification that SAGES prescribes for video, and so would need explicit governance. |
| Safety-event fields | Boundary violations and operator take-overs are optional, recorded under QI governance where it exists, and exported without operator identity. |
| Quasi-identifiers | Flagged in the provenance channel (institution, exact dates, device serial numbers, rare pathology, operator) and coarsened or withheld on export. |
| Never exported | Direct identifiers; the re-identification key; exact dates; operator identity. |
| Jurisdiction | An international consortium would have to satisfy both GDPR and HIPAA, which may mean Tier 4 access through a TRE rather than download. |
| Out-of-body frames | Removed before any release (Lavanchy et al., 2023). |

## Part C. Releasing models trained on clinical data

| Item | Rule assumed here |
|---|---|
| Disclosure risk | Generative models can memorize and reproduce training examples (Carlini et al., 2023); releasing weights of a world model trained on Tier 4 video can disclose frames the custodian never released. |
| Required statement | Every release states its mitigation: de-duplication, a memorization audit, differentially private training at some cost in fidelity (Dwork and Roth, 2014), or release of evaluators rather than generators. |
| Federated training | Can bridge institutions where data cannot move (Rieke et al., 2020), but generalization to an unseen centre in the FedSurg challenge was poor (Kirchner et al., 2027; Kassem et al., 2023) and it has been shown for classifiers; for multi-billion-parameter video world models its communication, compute, and audit costs have not been tested. Its first uses are likelier for evaluators, reward models, and fine-tuning adapters than for full pre-training. |
| Regulatory evidence | The autonomy considered is task-level under surgeon supervision (level 2 of Yang et al., 2017); in a review of surgical robots cleared by the FDA from 2015 to 2023, 86% were at the lowest of the five levels of that review's own scale (Lee et al., 2024). A physics-based simulator is judged as a computational model under ASME V&V 40 and the FDA credibility guidance (stated context of use; validation proportionate to the decision); that guidance does not cover data-driven models, for which we regard Gate 1's measurement-based validation as the nearest equivalent. The review bears on whether a policy can be trained; patient benefit can be established only by clinical evaluation. |

## References

- Carlini, N., Hayes, J., Nasr, M., Jagielski, M., Sehwag, V., Tramèr, F., et al. (2023). Extracting training data from diffusion models. In *32nd USENIX Security Symposium*, 5253–5270.
- Dwork, C., and Roth, A. (2014). The algorithmic foundations of differential privacy. *Foundations and Trends in Theoretical Computer Science* 9, 211–487. doi:10.1561/0400000042
- Kassem, H., Alapatt, D., Mascagni, P., AI4SafeChole Consortium, Karargyris, A., and Padoy, N. (2023). Federated cycling (FedCy): semi-supervised federated learning of surgical phases. *IEEE Transactions on Medical Imaging* 42, 1920–1931.
- Kirchner, M., Hoffmann, H., Jenke, A. C., Saldanha, O. L., Pfeiffer, K., Kanjo, W., et al. (2027). Federated learning for surgical vision in appendicitis classification: results of the FedSurg EndoVis 2024 challenge. *Medical Image Analysis* 115, 104290. doi:10.1016/j.media.2026.104290
- Kneuertz, P. J., Mostellar, R., Merritt, R. E., Servais, E. L., Mitzman, B., Villamizar, N. R., et al. (2025). Force in robotic thoracic surgery: a one year analysis of DaVinci 5 force feedback. *Journal of Robotic Surgery* 19, 632. doi:10.1007/s11701-025-02781-9
- Lavanchy, J. L., Vardazaryan, A., Mascagni, P., AI4SafeChole Consortium, Mutter, D., and Padoy, N. (2023). Preserving privacy in surgical video analysis using a deep learning classifier to identify out-of-body scenes in endoscopic videos. *Scientific Reports* 13, 9235.
- Lee, A., Baker, T. S., Bederson, J. B., and Rapoport, B. I. (2024). Levels of autonomy in FDA-cleared surgical robots: a systematic review. *npj Digital Medicine* 7, 103.
- Open-H-Embodiment Consortium, Nelson, N., Chen, J.-T., Haworth, J., Chen, X., Zbinden, L., et al. (2026). Open-H-Embodiment: a large-scale dataset for enabling foundation models in medical robotics. arXiv [Preprint] arXiv:2604.21017.
- Rieke, N., Hancox, J., Li, W., Milletarì, F., Roth, H. R., Albarqouni, S., et al. (2020). The future of digital health with federated learning. *npj Digital Medicine* 3, 119. doi:10.1038/s41746-020-00323-1
- Yang, G.-Z., Cambias, J., Cleary, K., Daimler, E., Drake, J., Dupont, P. E., et al. (2017). Medical robotics: regulatory, ethical, and legal considerations for increasing levels of autonomy. *Science Robotics* 2, eaam8638. doi:10.1126/scirobotics.aam8638

