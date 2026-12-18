# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Public scope registry shared by discovery, protocol and host enrollment.

This names capabilities, not grants. Client ceilings, owner consent and per-tool
checks remain independent. Legacy research:read is storage-only, never public.
"""

PUBLIC_SCOPES = (
    "connection:read",
    "market:read",
    "market:history",
    "market:technical",
    "research:notes",
    "journal:read",
    "notes:write",
    "journal:write",
    "journal:delete",
    "portfolio:read",
    "portfolio:holdings",
    "portfolio:ledger",
    "portfolio:evidence",
    "portfolio:evidence:write",
    "portfolio:currency:write",
    "portfolio:base:write",
    "portfolio:report",
    "portfolio:accounts:write",
    "portfolio:accounts:delete",
    "portfolio:operations:write",
)
