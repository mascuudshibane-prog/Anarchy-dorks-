class AnarchyError(Exception): """Base SDK exception."""
class AuthenticationError(AnarchyError): pass
class NotLoggedIn(AnarchyError): pass
class APIError(AnarchyError):
    def __init__(self, status_code, message, payload=None):
        self.status_code, self.payload = status_code, payload
        super().__init__(f"Anarchy API {status_code}: {message}")
class UnsupportedFeature(AnarchyError):
    """The feature is not verified/implemented for Anarchy's API."""
class ProtocolError(AnarchyError): pass
