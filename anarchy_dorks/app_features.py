"""Feature inventory extracted from the user-supplied Anarchy Android package.

This is metadata, not an API implementation. UI route names found in a compiled
React Native bundle do not prove corresponding public API endpoints or payloads.
"""
from copy import deepcopy

_APP = {
    "package_name": "com.anarchyapps",
    "app_name": "Anarchy",
    "version_name": "3.5.35427",
    "version_code": 35427,
    "framework": "Expo / React Native",
    "api_base_seen_in_bundle": "https://api.anarchyapps.org/",
    "features_seen": [
        "community", "all-members", "online-members", "leaderboards",
        "wiki", "chat-thread", "my-chats", "public-chats", "wallet",
        "membership", "community wall/posts", "member profiles",
        "moderation tools", "notifications", "live audio/video"
    ],
    "live_media_evidence": ["LiveKit", "WebRTC / RTCPeerConnection"],
    "agora_sdk_detected": False,
    "source_recovery": "The JavaScript bundle is Hermes bytecode. Original source files are not included."
}

def app_feature_catalog():
    """Return a copy of the app feature inventory found during APK inspection."""
    return deepcopy(_APP)

def feature_status():
    """Separate features implemented in this SDK from app screens merely discovered."""
    return {
        "sdk_implemented": [
            "email/phone login request", "account profile", "wallet",
            "wallet history", "joined communities", "basic chat send/start",
            "check-in", "check-in repair", "daily lottery", "legacy compatibility"
        ],
        "discovered_but_not_api_verified": [
            "online members", "all community members", "leadership directory",
            "leaderboards", "wiki CRUD", "community wall feed and publishing",
            "private chat history and advanced thread management",
            "Agora integration"
        ],
        "live_media": "The APK contains LiveKit and WebRTC components. It does not show an Agora SDK.",
        "note": "Do not treat UI route strings as API endpoints. These features need official API docs or authorized live request traces."
    }
}
