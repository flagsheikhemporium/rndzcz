# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from backend.screener.routes import router as legacy_router
from backend.screener.router import router

__all__ = ["router", "legacy_router"]
