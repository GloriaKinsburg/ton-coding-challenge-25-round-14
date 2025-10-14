import asyncio
import datetime

async def userbot():
    print(" Userbot started. Type something below.")
    while True:
        msg = input("> ").strip().lower()
        if msg == "/ping":
            print("pong ")
        elif msg == "time":
            print("", datetime.datetime.now().strftime("%H:%M:%S"))
        elif msg in ("quit", "exit"):
            print(" Userbot stopped.")
            break
        else:
            print(f" Echo: {msg}")

asyncio.run(userbot())
