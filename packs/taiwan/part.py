# SPDX-FileCopyrightText: Copyright (c) 2026 Chi-Jen Chen
# SPDX-License-Identifier: Apache-2.0

"""The Taiwan pack's part.

Core loads this module from a parts list and calls ``register(registry)`` once. The pack
registers nothing yet: it is a scaffold, and it is not in any parts list. Planned
registrations, in the order they are built (see docs/index.md):

1. ``add_gkb_extensions``: the slope-deformation finding schema.
2. A collection layer for Taiwan slope-hazard areas from open government data.
3. An MCP tool family for lookups by coordinates, so agents do not page through records.
4. A skill that reads deformation, hazard areas and rainfall together.

Import heavy modules inside factory functions, so loading the part stays cheap.
"""

from __future__ import annotations


def register(registry) -> None:
    """Register the pack's parts. Nothing is registered until the first feature lands."""
    del registry
