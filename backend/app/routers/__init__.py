"""
API routers
"""

from .auth import router as auth_router
from .users import router as users_router
from .files import router as files_router
from .reconciliations import router as reconciliations_router
from .mismatches import router as mismatches_router
from .risk import router as risk_router
from .graph import router as graph_router
from .reports import router as reports_router
from .audit import router as audit_router
from .dashboard import router as dashboard_router

__all__ = [
    "auth_router",
    "users_router",
    "files_router",
    "reconciliations_router",
    "mismatches_router",
    "risk_router",
    "graph_router",
    "reports_router",
    "audit_router",
    "dashboard_router",
]
