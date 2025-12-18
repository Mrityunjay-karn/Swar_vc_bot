from pyrogram import Client

API_ID =33688785
API_HASH = "c796c86ddd4fb3edc1b59a7fc5cbbfcd"

with Client(
    name="string_session",
    api_id=33688785,
    api_hash="c796c86ddd4fb3edc1b59a7fc5cbbfcd",
    in_memory=True
) as app:
    print("\n✅ YE AAPKI SESSION STRING HAI:\n")
    print(app.export_session_string())
