HEADROOM 2.1.6 — LOCAL BUILD

Executable: Headroom.exe
Build source: D:\spideyy\_engineering-os\repos\tesuheee--headroom-ai-usage-monitor
Release archive: Headroom-v2.1.6.zip

IMPORTANT DATA ACCESS
When you launch Headroom and sign in/connect accounts, it reads:
- %USERPROFILE%\.claude\.credentials.json
- %USERPROFILE%\.codex\auth.json

It can refresh OAuth tokens and write refreshed credentials back to those files.
It calls Anthropic and OpenAI usage/token endpoints, and its Browser OAuth flow uses a localhost callback.
This app has been built locally from source. It has NOT been launched, signed in, added to Startup, or authorized to read/refresh credentials as part of this setup.

To use it, launch Headroom.exe manually. Review its settings and its credential behavior before enabling login.
