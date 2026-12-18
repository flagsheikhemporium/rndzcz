# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
class MockFMPClient:
    async def get_quote(self, symbol: str):
        return {"symbol": symbol, "price": 100.0}

    async def _get(self, endpoint: str, params=None):
        return []
