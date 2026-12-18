# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import sys as _sys

from backend.core import data_fetcher as _module

globals().update(_module.__dict__)
_sys.modules[__name__] = _module
