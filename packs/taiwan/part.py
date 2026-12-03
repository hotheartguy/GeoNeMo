# SPDX-FileCopyrightText: Copyright (c) 2026 Chi-Jen Chen
# SPDX-License-Identifier: Apache-2.0

"""The Taiwan pack's part.

Core loads this module from a parts list and calls ``register(registry)`` once. The pack
registers nothing yet: it is a scaffold, and it is not in any parts list. It requires the
InSAR pack (``geonemo.packs.insar``), which holds what is the same everywhere: InSAR results
and the ground-deformation finding. This pack adds what is particular to Taiwan. Planned
registrations, in the order they are built (see docs/index.md):

1. ``add_gkb_extensions``: the slope reading, which links a ground-deformation finding to
   Taiwan hazard areas and rainfall.
2. A collection layer for Taiwan slope-hazard areas from open government data.
3. An MCP tool family for lookups by TWD97 coordinates and land parcel.
4. A skill that reads deformation, hazard areas and rainfall together, with Taiwan's
   reading rules.

Import heavy modules inside factory functions, so loading the part stays cheap.
"""

from __future__ import annotations


def register(registry) -> None:
    """Register the pack's parts. Nothing is registered until the first feature lands."""
    del registry
