# SPDX-FileCopyrightText: Copyright (c) 2026 Chi-Jen Chen
# SPDX-License-Identifier: Apache-2.0

"""The InSAR pack's part.

Core loads this module from a parts list and calls ``register(registry)`` once. The pack
registers nothing yet: it is a scaffold, and it is not in any parts list. It holds what is
the same everywhere on Earth; regional packs such as ``geonemo.packs.taiwan`` build on it.
Planned registrations, in the order they are built (see docs/index.md):

1. ``add_gkb_extensions``: the ground-deformation finding schema.
2. Catalog records for processed InSAR results (ASF HyP3 interferograms, MintPy time
   series), so agents and the console reach the images, not only their embeddings.
3. An MCP tool family for deformation lookups by coordinates and time.
4. A skill for reading InSAR results: coherence, line-of-sight limits, reference points.

Import heavy modules inside factory functions, so loading the part stays cheap.
"""

from __future__ import annotations


def register(registry) -> None:
    """Register the pack's parts. Nothing is registered until the first feature lands."""
    del registry
