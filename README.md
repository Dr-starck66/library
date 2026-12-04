# ASTRA MOTION TRANSFER — LimX Oli reproducibility review
Public review snapshot | 3 December 2026 | Simulation only

This branch contains only the audited benchmark archive and this entry point. It does not expose the private ASTRA repository. The frozen archive retains its original internal review labels; the owner has authorized public access to this benchmark for reproducibility review. No broader open-source license or rights to unrelated ASTRA technology are granted.

## Download and integrity
Download `oli-reproducibility-20261203.zip` from this branch (108,529 bytes).
SHA-256: `51c2e46d23b89ba12a3efdc2162df5291c7f58d3f42d8516db5f694654231d4c`

```sh
sha256sum oli-reproducibility-20261203.zip
unzip oli-reproducibility-20261203.zip -d oli-review
cd oli-review
```

Read README_REVIEW.md, THIRD_PARTY.md, paired_audit/REPRODUCE.md and paired_audit/REPRODUCE_PLANTED.md before setup. Python 3.13, Node 24.19.0, pinned dependencies in paired_audit/requirements.txt. Follow the setup instructions and the pinned external-input manifests, then run:

```sh
python paired_audit/reproduce_independent.py multisession --root /tmp/oli-inputs --output /tmp/oli-retest
```

Use `holdout` instead of `multisession` for the smaller study. External motion recordings, robot meshes and upstream GMR source are not bundled. Respect provider terms. Original data acquisition and eligibility metadata are included.

## Scope and limitations
The archived audit reports 16 replication simulations with zero numerical difference on isolated copies of pinned inputs. On 4 December 2026, all 36 file hashes, the archive SHA-256, and ZIP integrity were rechecked. A fully fresh network bootstrap and independent third-party reproduction have not yet been demonstrated. The archive includes adverse results and historical joint-limit exceedances; safety candidates V1–V3 are development evidence, not hardware safety validation. The later V4 results are NOT reproduced by this frozen package. No physical robot operation or hardware readiness is claimed.

Model: LimX humanoid-description cfbacf6a8bf0e52f7fac98dcd34eedac0b9e9d30 (Apache-2.0).
GMR: LimX fork 81f8197a6e0258e8b7b2496396c8bb7e644e4e28 (MIT).
CMU Graphics Lab Motion Capture Database: https://mocap.cs.cmu.edu/ (external provider terms apply).
