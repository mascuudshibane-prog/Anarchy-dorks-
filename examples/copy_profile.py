"""Copy a public profile into a community where your account has permission.

Run with: python examples/copy_profile.py
Never share your password or SID.
"""
from getpass import getpass
from io import BytesIO

import httpx

from anarchy_dorks import LegacyClient, LegacySubClient


def download_image(url: str | None) -> BytesIO | None:
    if not url:
        return None
    response = httpx.get(url, timeout=20, follow_redirects=True)
    response.raise_for_status()
    return BytesIO(response.content)


def community_id_from_link(client: LegacyClient, link: str) -> str:
    info = client.get_from_code(link)
    if getattr(info, "comId", None):
        return str(info.comId)
    path = getattr(info, "path", "")
    parts = path.strip("/").split("/")
    if len(parts) < 2:
        raise ValueError("Could not determine community ID from link")
    return str(parts[1])


def main() -> None:
    client = LegacyClient(socket_enabled=False)
    method = input("Login with (1) email or (2) SID: ").strip()

    if method == "1":
        email = input("Email: ").strip()
        password = getpass("Password: ")
        client.login(email, password)
    elif method == "2":
        sid = getpass("SID: ").strip()
        # LegacyClient.login accepts SID as the first positional identifier.
        client.login(sid)
    else:
        raise ValueError("Choose 1 or 2")

    profile_link = input("Profile link: ").strip()
    target_community_link = input("Target community link: ").strip()

    profile_code = client.get_from_code(profile_link)
    link_info = profile_code.json["extensions"]["linkInfo"]
    source_community_id = str(link_info["ndcId"])
    user_id = str(link_info["objectId"])
    target_community_id = community_id_from_link(client, target_community_link)

    source = LegacySubClient(comId=source_community_id)
    profile = source.get_user_info(userId=user_id).json

    icon = download_image(profile.get("icon"))
    gallery = []
    for item in profile.get("mediaList") or []:
        if isinstance(item, list) and len(item) > 1:
            media_url = item[1]
            if isinstance(media_url, str) and media_url.startswith(("https://", "http://")):
                image = download_image(media_url)
                if image:
                    gallery.append(image)

    target = LegacySubClient(comId=target_community_id)
    style = (profile.get("extensions") or {}).get("style") or {}
    background_color = style.get("backgroundColor")
    background_image = None
    background_media = style.get("backgroundMediaList") or []
    if background_media and isinstance(background_media[0], list) and len(background_media[0]) > 1:
        background_image = background_media[0][1]

    if background_color:
        target.edit_profile(backgroundColor=background_color)
    elif background_image:
        target.edit_profile(backgroundImage=background_image)

    target.edit_profile(
        nickname=profile.get("nickname"),
        content=profile.get("content"),
        icon=icon,
        imageList=gallery or None,
    )
    print("Profile copied successfully.")


if __name__ == "__main__":
    main()
