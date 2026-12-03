<!--
SPDX-FileCopyrightText: Copyright (c) 2026 Chi-Jen Chen
SPDX-License-Identifier: Apache-2.0
-->

# Taiwan pack

The Taiwan pack (`geonemo-pack-taiwan`, imported as `geonemo.packs.taiwan`) is a community
pack for the GeoNeMo Toolkit. It is not part of NVIDIA's GeoNeMo release. It builds on the
{doc}`InSAR pack </_parts/insar/index>`, which brings ground-deformation results into
the catalog anywhere on Earth, and adds Taiwan slope-hazard data and rainfall. With both, an
agent can answer one question with evidence: has the ground around a place in Taiwan moved
in the past year, and does the movement follow rainfall?

The pack is a scaffold. It registers nothing and is not in any parts list yet.

## Planned parts

| Order | Part | Registered through | Data |
|---|---|---|---|
| 1 | Slope reading | `add_gkb_extensions` | A ground-deformation finding linked to hazard areas and rainfall, with a classification and its reasons |
| 2 | Slope-hazard areas | A collection layer | Open government data on debris-flow and large-scale landslide areas, after its reuse terms are confirmed |
| 3 | Taiwan lookups | An MCP tool family | Lookups by TWD97 coordinates and land parcel |
| 4 | Slope reading procedure | A skill | Deformation, hazard areas and rainfall read together, with Taiwan's reading rules |

## Limits

A slope reading is a starting point for a geotechnical assessment, not the assessment. The
InSAR pack's limits apply.
