<!--
SPDX-FileCopyrightText: Copyright (c) 2026 Chi-Jen Chen
SPDX-License-Identifier: Apache-2.0
-->

# InSAR pack

The InSAR pack (`geonemo-pack-insar`, imported as `geonemo.packs.insar`) is a community pack
for the GeoNeMo Toolkit. It is not part of NVIDIA's GeoNeMo release. It brings processed
InSAR ground-deformation results from Sentinel-1 and NISAR into the catalog, so an agent can
ask whether the ground at a place has moved, and publish the answer with its evidence.

Nothing in this pack is tied to a country. Regional packs, such as the Taiwan pack, add local
hazard data and local reading rules on top of it.

The pack is a scaffold. It registers nothing and is not in any parts list yet.

## Planned parts

| Order | Part | Registered through | Data |
|---|---|---|---|
| 1 | Ground-deformation finding | `add_gkb_extensions` | Line-of-sight velocity, extent, period, coherence, limits, evidence records |
| 2 | InSAR results | Catalog records with GeoTIFF media | Sentinel-1 interferograms from ASF HyP3, turned into time series with MintPy |
| 3 | Deformation lookups | An MCP tool family | The records above, by coordinates and time |
| 4 | InSAR reading | A skill | Coherence, line-of-sight limits, reference points |

The first version supports one processing route: ASF HyP3 with MintPy. InSAR processing runs
outside the server, because custom GPU tools are not yet an extension point of the Toolkit.
NISAR L-band results are planned once enough acquisitions have built up for time series.

## Limits

InSAR measures movement along the satellite's line of sight, relative to a reference point.
It is a starting point for a reading, not a hazard assessment. C-band coherence is often lost
on vegetated slopes.
