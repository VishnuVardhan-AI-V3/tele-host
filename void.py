from telethon.sessions import StringSession
from telethon import TelegramClient, events
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
STRING_SESSION = os.environ["STRING_SESSION"]
session = "autosave"

client = TelegramClient(
    StringSession(STRING_SESSION),
    API_ID,
    API_HASH
)


@client.on(events.NewMessage)
async def auto(event):

    if not event.is_private:
        return

    if not event.media:
        return

    path = None

    try:
        path = await event.download_media()

        if not path:
            return

        await client.send_file(
            "me",
            path,
            silent=True,
            supports_streaming=True,
            force_document=False
        )

        print(f"Saved: {path}")

    except Exception as e:
        print(f"Error: {e}")

    finally:
        if path and os.path.isfile(path):
            os.remove(path)


async def main():
    print("running")

    await client.start()
    print("Connected!")

    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
