# Android APK inspection: Anarchy 3.5.35427

## Package facts
- Android package: `com.anarchyapps`
- Version: `3.5.35427` (code `35427`)
- Minimum Android SDK: `32`
- App architecture: Expo / React Native
- Main app bundle: `assets/index.android.bundle` (Hermes bytecode)
- API host string found in bundle: `https://api.anarchyapps.org/`

## App features visible in the compiled bundle
The bundle contains route and feature strings for community pages, all members,
online members, leaderboards, wiki, wallet, membership, public chats, private
chat threads, community posts/wall, profiles, moderation and notifications.

These strings prove that the app contains related UI or navigation references.
They do **not** reveal complete request schemas, permissions, or server-side
endpoint behavior. This package therefore does not invent API calls for them.

## Real-time media
The APK includes LiveKit and WebRTC native components, including
`RTCPeerConnection`. No Agora SDK was detected in the supplied split APK.
An Agora client cannot be added by simply naming it in Python. It needs an
Agora project/app ID, token generation, and compatible native integration.
The library reports this distinction rather than claiming Agora is active.

## Why the APK is not a source project
The upload is an Android App Bundle-style split package containing `base.apk`
and ABI/language/density splits. The JavaScript bundle is Hermes bytecode.
The original React Native source tree, build scripts, and signing setup are not
included. Decompilation can expose resources and some strings, but cannot
reliably recreate the original app source or its server behavior.

## SDK status
`anarchy_dorks.app_feature_catalog()` returns the extracted app inventory.
`feature_status()` separates methods already implemented in the Python SDK
from app features that still require official API documentation or authorized
live request traces.

Do not use undocumented routes for bulk messaging, scraping, spam, access
control bypass, or actions against users who have not consented. Use only
accounts and communities you are authorized to manage.
