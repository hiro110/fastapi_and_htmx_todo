"""
Presentation Layer - HTTP Interface

This layer contains:
- API Routes: FastAPI routers and endpoints
- Dependencies: Use case factories for dependency injection

Dependencies: All layers (Application, Domain, Infrastructure)
This is the outermost layer that handles HTTP requests/responses.
"""

from .api.todos import router

__all__ = ["router"]
