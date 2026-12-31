#!/usr/bin/env python3
"""The publishing tool moved to https://github.com/Stealthx3/icesuite-release. This file only says so and stops, so a
command or script that still runs it here fails instead of publishing with old rules."""
import sys

sys.exit("icesuite.py: refused. The publishing tool, app catalog and config live in Stealthx3/icesuite-release now:\n"
         "  git clone https://github.com/Stealthx3/icesuite-release.git\n"
         "and run tools/icesuite.py there with the same arguments. Nothing was published.")
