<!--
SPDX-FileCopyrightText: Copyright (c) 2026 Chi-Jen Chen
SPDX-License-Identifier: Apache-2.0
-->

# Taiwan pack

The Taiwan pack (`geonemo-pack-taiwan`, imported as `geonemo.packs.taiwan`) is a community
pack for the GeoNeMo Toolkit. It is not part of NVIDIA's GeoNeMo release. It adds Taiwan
slope-hazard data and Sentinel-1 InSAR deformation, so an agent can answer one question with
evidence: has the ground around a place moved in the past year, and does the movement
follow rainfall?

The pack is a scaffold. It registers nothing and is not in any parts list yet.

## Planned parts

| Order | Part | Registered through | Data |
|---|---|---|---|
| 1 | Slope-deformation finding | `add_gkb_extensions` | Velocity, extent, relation to hazard areas, evidence images |
| 2 | Slope-hazard areas | A collection layer | Open government data on debris-flow and large-scale landslide areas, after its reuse terms are confirmed |
| 3 | InSAR deformation | Catalog records with GeoTIFF media | Sentinel-1 interferograms from ASF HyP3, turned into time series with MintPy |
| 4 | Lookups by coordinates | An MCP tool family | The records above |
| 5 | Slope reading | A skill | Deformation, hazard areas and rainfall read together |

InSAR processing runs outside the server. Custom GPU tools are not yet an extension point
of the Toolkit, so the pack imports processed results.

## Limits

Ground movement measured by InSAR is a starting point for a geotechnical reading, not a
hazard assessment. C-band coherence is often lost on vegetated slopes.
