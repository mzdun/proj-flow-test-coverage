# Copyright (c) 2026 Marcin Zdun
# This code is licensed under MIT license (see LICENSE for details)

# pylint: disable=locally-disabled, import-error

"""
The **proj_flow_test_coverage.ext** replaces the ``"Test"`` step and introduces
``coveralls`` and ``github comments`` command.

The new step will fall back on already registered ``"Test"`` step, if coverage
set to ``"OFF"`` in run matrix or if ``"test.target"`` is not set in Flow config.

The ``coveralls`` command is able to upload a single parallel build report and
set a "done" state for given parallel Coveralls build.

The ``github comments`` does some house-keeping with ever-growing number of
bot-made issue comments.
"""

from proj_flow_test_coverage.ext import steps
from proj_flow_test_coverage.ext.cli import comments, coveralls

__all__ = ["comments", "coveralls", "steps"]
