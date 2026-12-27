"""Anarchy Dorks unified SDK.

Core is the small explicit client; legacy exposes the full ZAnarchy API surface.
Both target the Anarchy API host. Use only accounts you own or are authorized to operate.
"""
__version__ = "1.1.0"
from .core import Client, AsyncClient, SubClient, AsyncSubClient
from .app_features import app_feature_catalog, feature_status
from .legacy import Client as LegacyClient, SubClient as LegacySubClient, ACM
from .core.exceptions import (
    AnarchyError, APIError, AuthenticationError, NotLoggedIn,
    UnsupportedFeature, ProtocolError
)
__all__ = [
    "Client", "AsyncClient", "SubClient", "AsyncSubClient",
    "app_feature_catalog", "feature_status",
    "LegacyClient", "LegacySubClient", "ACM",
    "AnarchyError", "APIError", "AuthenticationError", "NotLoggedIn",
    "UnsupportedFeature", "ProtocolError"
]
