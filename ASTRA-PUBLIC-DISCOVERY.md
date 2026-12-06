# ASTRA Ω — Public research notes and independent reproduction

A concise introduction for researchers, developers and technical communities. All links point to selected public repositories. These notes describe documented evidence, not newly executed benchmarks.

## 1. Computational genomics: interpreting ambiguous historical gene labels

BIO-MIMIC X records sequence provenance and examines candidate mappings between reference assemblies. A documented axolotl HAND1/HAND2 case reports 28,830 matching bases across 28,853 local alignment columns for a candidate HAND1 window. This does not establish a unique genome-wide mapping.

**Independent reproduction question:** How should candidate-window comparisons be evaluated against alternative paralogs and reference assemblies before assigning gene identity?

- [Research repository](https://github.com/Dr-starck66/bio-mimic-x-discovery-factory)
- [Methods and limitations](https://github.com/Dr-starck66/bio-mimic-x-discovery-factory/blob/main/reports/factory/HAND1-HAND2-ALIGNMENT-EVIDENCE-2026-11-01.md)
- [Implementation](https://github.com/Dr-starck66/bio-mimic-x-discovery-factory/blob/main/validation/hand1_hand2_global_alignment.py)

## 2. 3D reconstruction: experimental CPU Gaussian splatting

SplatForge documents an experimental PyTorch CPU optimization path using COLMAP poses and points, with an existing GPU deployment option. Its reported five-view synthetic fixture produced a decreasing optimization loss; it is not a real-photo benchmark or a demonstration of parity with CUDA.

**Independent reproduction question:** Which small, openly licensed multi-view datasets and CPU baselines would best quantify the quality/runtime trade-off?

- [Project, commands and limitations](https://github.com/Dr-starck66/splatforge-platform#readme)
- [CPU trainer](https://github.com/Dr-starck66/splatforge-platform/blob/main/tools/train_colmap_cpu.py)

## 3. Digital humanities: mapping documentary evidence

AUREUS-X describes a geohistorical application with archive queries, geocoding, clustering and explicit provenance levels. Its README documents the intended workflow, not an independently validated archaeological discovery.

**Independent reproduction question:** How should a geohistorical retrieval system be scored for source attribution, location uncertainty and duplicate documentary evidence?

- [Project and architecture](https://github.com/Dr-starck66/aureus-x#readme)

## Collaboration

Constructive technical feedback, reproduction attempts and relevant openly licensed datasets are welcome through the corresponding repository issue tracker. Please avoid posting personal or restricted data.

[Return to the public ASTRA research portfolio](https://github.com/Dr-starck66/library/blob/main/ASTRA-PROFILE-README.md)


**SplatForge reproduction resource:** [CPU reproduction checklist](https://github.com/Dr-starck66/splatforge-platform/blob/main/docs/CPU-REPRODUCTION.md).
