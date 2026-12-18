#!/usr/bin/env python3
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Compatibility entrypoint for the GUI app."""

from trade_screens.gui import *  # noqa: F401,F403
from trade_screens.gui import main


if __name__ == "__main__":
    main()
