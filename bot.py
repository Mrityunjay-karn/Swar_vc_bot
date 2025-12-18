import asyncio, os
from pyrogram import Client, filters, idle
from pyrogram.types import Message
from youtubesearchpython import VideosSearch
from config import API_ID, API_HASH, BOT_TOKEN, ASSISTANT_SESSION
from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import InputAudioStream, InputStream

bot = Client("bot", api_id=36782624, api_hash="2ae4888ac62d0760b03bb887e86ff9bf", bot_token="8349322082:AAFulcySKLhExpB0FQANPN4l-M9CWr0pzNk")
assistant = Client(ASSISTANT_SESSION, api_id=33688785, api_hash="c796c86ddd4fb3edc1b59a7fc5cbbfcd")
pytgcalls = PyTgCalls(assistant)

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

async def download_song(query: str):
    results = VideosSearch(query, limit=1)
    res = (await results.next())["result"][0]
    title = res["title"]
    url = res["link"]
    file_path = os.path.join(DOWNLOAD_DIR, f"{title}.mp3")
    if os.path.exists(file_path):
        return file_path
    # yt-dlp download
    import yt_dlp
    ydl_opts = {
        "format": "bestaudio",
        "outtmpl": file_path,
        "quiet": True,
        "noplaylist": True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return file_path

@bot.on_message(filters.command("play") & filters.group)
async def play(_, message: Message):
    if len(message.command) < 2:
        await message.reply_text("❌ Usage: /play <song name>")
        return
    query = " ".join(message.command[1:])
    msg = await message.reply_text(f"🔎 Searching: {query}")
    try:
        file_path = await download_song(query)
        await msg.edit(f"✅ Downloaded: {os.path.basename(file_path)}\n🎵 Joining VC...")
        chat_id = message.chat.id
        if not pytgcalls.active_calls.get(chat_id):
            await pytgcalls.join_group_call(chat_id, InputStream(InputAudioStream(file_path)))
        else:
            await pytgcalls.change_stream(chat_id, InputStream(InputAudioStream(file_path)))
        await msg.edit(f"▶️ Now Playing: {os.path.basename(file_path)}")
    except Exception as e:
        await msg.edit(f"❌ Error: {e}")

async def main():
    await assistant.start()
    await pytgcalls.start()
    await bot.start()
    print("Bot running...")
    await idle()

if __name__ == "__main__":
    asyncio.run(main())
