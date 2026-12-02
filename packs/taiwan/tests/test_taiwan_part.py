# SPDX-FileCopyrightText: Copyright (c) 2026 Chi-Jen Chen
# SPDX-License-Identifier: Apache-2.0

"""The Taiwan pack's part loads cheaply and registers nothing while it is a scaffold."""

import importlib
import sys


class RecordingRegistry:
    """Records every registry method the part calls."""

    def __init__(self):
        self.calls = []

    def __getattr__(self, name):
        def record(*args, **kwargs):
            self.calls.append(name)

        return record


def test_register_adds_nothing_yet():
    from geonemo.packs.taiwan import part

    registry = RecordingRegistry()
    part.register(registry)
    assert registry.calls == []


def test_loading_the_part_imports_no_server_modules():
    for name in [name for name in sys.modules if name.startswith("geonemo.packs.taiwan")]:
        del sys.modules[name]
    before = set(sys.modules)
    importlib.import_module("geonemo.packs.taiwan.part")
    loaded = set(sys.modules) - before
    assert loaded <= {"geonemo.packs.taiwan", "geonemo.packs.taiwan.part"}
