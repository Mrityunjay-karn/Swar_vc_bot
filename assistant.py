import asyncio
from pyrogram import Client, filters
from pytgcalls import PyTgCalls
from youtubesearchpython import VideosSearch
from pytgcalls.types import AudioPiped
import yt_dlp

# -----------------------
# Session string or bot token
# -----------------------
app = Client("BQICDNEAZ5GkA0dA0SrwdoQMCeM4SU_t9LFOI3OuGMZOWuDiT6YjTW-4z62GN12-AD2ZGj1KlXpdOSwiwpCeZV_lXoDTU0mWXK0eiTlGKOnQMeD8SK-daA9RcPRYq4cphgw203r48gY1Z9UApm-sKlbBKBnigw5ObTqb6zTikuyGSVnCclq4LMo-aldnKEKpJK74RfyLCvchdN7nLr5HbR0txghubTqVd-fi52Hh9JBOJdB42cIV_7CNAa_UJAeLCWt502L3tpweiTnWeas5KqP8E0gzw54OjTWB2EqTpZXLczJ6LFRAJvRDX8mjWklI8oLre1hTbEtxAapDrIAt0_SSXOvhIAAAAAH286R_AA")  # Agar tumhare paas string session hai
pytgcalls = PyTgCalls(app)

# Dictionary to keep track of group calls
active_calls = {}

# -----------------------
# Function to join all admin VC groups
# -----------------------
async def join_all_groups():
    async for dialog in app.get_dialogs():
        chat = dialog.chat
        # Only supergroups or groups where bot is admin and can manage VC
        if chat.type in ["supergroup", "group"] and chat.permissions and chat.permissions.can_manage_voice_chats:
            try:
                print(f"Joining VC in: {chat.title} ({chat.id})")
                await pytgcalls.join_group_call(
                    chat.id,
                    AudioPiped("silence.mp3")  # silent audio to join VC
                )
                active_calls[chat.id] = True
            except Exception as e:
                print(f"Failed to join {chat.title}: {e}")

# -----------------------
# Function to search YouTube and download audio
# -----------------------
def get_audio_url(query):
    results = VideosSearch(query, limit=1).result()
    url = results['result'][0]['link']

    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': True,
        'noplaylist': True,
        'extract_flat': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info['url']

# -----------------------
# Message handler for /play command
# -----------------------
@app.on_message(filters.command("play") & filters.group)
async def play(client, message):
    if message.chat.id not in active_calls:
        await message.reply_text("VC is not active. Bot cannot play music here!")
        return
    
    if len(message.command) < 2:
        await message.reply_text("Usage: /play <song name>")
        return

    query = " ".join(message.command[1:])
    await message.reply_text(f"Searching for: {query} 🎵")

    try:
        audio_url = get_audio_url(query)
        await pytgcalls.change_stream(
            message.chat.id,
            AudioPiped(audio_url)
        )
        await message.reply_text(f"Now playing: {query}")
    except Exception as e:
        await message.reply_text(f"Failed to play: {e}")

# -----------------------
# Main function
# -----------------------
async def main():
    await app.start()
    await pytgcalls.start()
    await join_all_groups()
    print("Assistant is running in all groups!")
    await asyncio.Event().wait()  # Keep running

asyncio.run(main())
