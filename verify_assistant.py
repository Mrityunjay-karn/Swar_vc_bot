from pyrogram import Client

API_ID =33688785           # Telegram API ID
API_HASH = "c796c86ddd4fb3edc1b59a7fc5cbbfcd"    # Telegram API Hash
STRING_SESSION = "BQICDNEAZ5GkA0dA0SrwdoQMCeM4SU_t9LFOI3OuGMZOWuDiT6YjTW-4z62GN12-AD2ZGj1KlXpdOSwiwpCeZV_lXoDTU0mWXK0eiTlGKOnQMeD8SK-daA9RcPRYq4cphgw203r48gY1Z9UApm-sKlbBKBnigw5ObTqb6zTikuyGSVnCclq4LMo-aldnKEKpJK74RfyLCvchdN7nLr5HbR0txghubTqVd-fi52Hh9JBOJdB42cIV_7CNAa_UJAeLCWt502L3tpweiTnWeas5KqP8E0gzw54OjTWB2EqTpZXLczJ6LFRAJvRDX8mjWklI8oLre1hTbEtxAapDrIAt0_SSXOvhIAAAAAH286R_AA"  # Assistant string session
GROUP_ID = -1002630584957    # Tumhara group ID ya username

app = Client("assistant", session_string=STRING_SESSION, api_id=API_ID, api_hash=API_HASH)

with app:
    chat = app.get_chat(GROUP_ID)
    print(f"✅ Assistant is in group: {chat.title}")
