<div align="center">

# ANARCHY DORKS

**A unified Python SDK for the Anarchy API**

Legacy ZAnarchy compatibility · Sync and async clients · Community tools

<p>
  <a href="https://pypi.org/project/anarchy-dorks/"><img src="https://img.shields.io/pypi/v/anarchy-dorks?style=for-the-badge&color=b8323e" alt="PyPI version"></a>
  <a href="https://pypi.org/project/anarchy-dorks/"><img src="https://img.shields.io/pypi/pyversions/anarchy-dorks?style=for-the-badge&color=b8323e" alt="Python versions"></a>
  <a href="https://github.com/mascuudshibane-prog/Anarchy-dorks-/actions"><img src="https://img.shields.io/github/actions/workflow/status/mascuudshibane-prog/Anarchy-dorks-/tests.yml?style=for-the-badge&label=tests&color=b8323e" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-b8323e?style=for-the-badge" alt="MIT License"></a>
</p>

<p>
  <a href="#installation"><img src="https://img.shields.io/badge/INSTALL-READ%20GUIDE-b8323e?style=for-the-badge" alt="Install"></a>
  <a href="https://github.com/mascuudshibane-prog/Anarchy-dorks-"><img src="https://img.shields.io/badge/GITHUB-SOURCE-b8323e?style=for-the-badge" alt="GitHub source"></a>
  <a href="https://github.com/mascuudshibane-prog/Anarchy-dorks-/issues"><img src="https://img.shields.io/badge/SUPPORT-ISSUES-b8323e?style=for-the-badge" alt="Support"></a>
</p>

</div>

---

## Overview

Anarchy Dorks brings the two supplied code archives into one installable Python distribution.

- **`anarchy_dorks.core`** provides the smaller synchronous and asynchronous SDK.
- **`anarchy_dorks.legacy`** preserves the supplied ZAnarchy API tree for compatibility.
- Both packages target `https://api.anarchyapps.org`.
- The package includes check-in and lottery helpers, websocket support in the legacy layer, examples, and offline tests.

> **Compatibility note:** The legacy layer is preserved from the supplied source archive. Its methods have not all been independently validated against the live service. Do not treat a successful import or unit test as proof that every API endpoint works.

## Installation

Install from PyPI after the first release is published:

```bash
python -m pip install --upgrade anarchy-dorks
```

Install from the GitHub source:

```bash
python -m pip install git+https://github.com/mascuudshibane-prog/Anarchy-dorks-.git
```

For Termux or Pydroid 3, use the same pip command inside the Python environment you run your script with.

## Quick start

### Core client

```python
import os
from anarchy_dorks import Client

client = Client()
client.login(
    os.environ["ANARCHY_EMAIL"],
    os.environ["ANARCHY_PASSWORD"],
)

print(client.get_wallet_info())

for community in client.sub_clients(size=100):
    community_id = community.get("ndcId") or community.get("communityId")
    if not community_id:
        continue

    sub = client.get_sub_client(community_id)
    print("Check-in:", sub.check_in())
    print("Lottery:", sub.lottery())

client.close()
```

### Async client

```python
import asyncio
import os
from anarchy_dorks import AsyncClient

async def main():
    client = AsyncClient()
    await client.login(
        os.environ["ANARCHY_EMAIL"],
        os.environ["ANARCHY_PASSWORD"],
    )
    sub = client.get_sub_client("YOUR_COMMUNITY_ID")
    print(await sub.check_in())
    print(await sub.lottery())
    await client.close()

asyncio.run(main())
```

### Legacy ZAnarchy compatibility

```python
from anarchy_dorks import LegacyClient, LegacySubClient

client = LegacyClient(socket_enabled=False)
client.login("EMAIL_ADDRESS", "PASSWORD")

# The legacy SubClient reads the authenticated legacy header state.
sub = LegacySubClient(comId="YOUR_COMMUNITY_ID")
print(sub.get_user_info(userId="USER_ID"))
```

For SID login, pass the SID as the first positional argument:

```python
client.login("YOUR_SESSION_ID")
```

The legacy login method accepts an `identifier` argument. It does not define `login_sid()` or a `sid=` keyword parameter.

## Package structure

```text
anarchy_dorks/
├── core/          # Sync and async SDK
├── legacy/        # Full supplied ZAnarchy compatibility tree
└── __init__.py
examples/           # Usage examples
tests/              # Offline unit tests
docs/               # Project notes
```

## Development and tests

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
```

The test suite checks local request construction, signing behavior, API host restrictions, and package exports. It does not make authenticated live API calls.

## Security and responsible use

- Use only accounts and communities you own or are authorized to manage.
- Keep passwords, session IDs, device IDs, and private keys out of source control.
- Never paste a real SID into public issues or logs.
- Respect platform rate limits and community rules.
- Review every state-changing operation before running it.

## Publishing to PyPI

The package name is `anarchy-dorks` and the import name is `anarchy_dorks`. Before the first upload, confirm the name is available in your PyPI account.

```bash
python -m pip install --upgrade build twine
python -m build
python -m twine check dist/*
python -m twine upload dist/*
```

If the name is already owned by another PyPI user, choose an available distribution name and update the `project.name` field in `pyproject.toml` before building.

## License

MIT. See [LICENSE](LICENSE).


## Android APK feature inventory

The supplied Anarchy 3.5.35427 split APK was inspected. The compiled app bundle contains UI/navigation references for online members, all members, leadership, leaderboards, wiki, community wall/posts, private/public chat, wallet, membership, profiles, moderation, and notifications. These strings do not prove undocumented API endpoints or request schemas.

The APK contains LiveKit and WebRTC components. An Agora SDK was not detected. The original React Native source project is not included in the APK upload. See `docs/ANDROID_APK_INSPECTION.md` and use `app_feature_catalog()` / `feature_status()` to inspect the inventory and implementation status.
