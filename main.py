from KahootPY.kahoot import client
import asyncio
import random
import string

# === CONFIGURATION ===
GAME_PIN = input("Game PIN: ")
BOT_NAME = input("Bot name prefix: ")
BOT_AMOUNT = int(input("How many bots?: "))

# === RANDOM SUFFIX GENERATOR ===
def random_suffix(length=4):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

# === BOT FUNCTION ===
async def launch_bot(bot_id):
    bot = client()
    nickname = f"{BOT_NAME}{bot_id}_{random_suffix()}"

    @bot.on("ready")
    def on_ready():
        print(f"[+] Bot {nickname} joined.")

    @bot.on("question_start")
    def on_question(question):
        question.answer(0)  # Always picks the first answer

    try:
        await bot.join(GAME_PIN, nickname)
        await bot.run()
    except Exception as e:
        print(f"[!] Bot {bot_id} failed: {e}")

# === MAIN EXECUTION ===
async def main():
    tasks = [launch_bot(i + 1) for i in range(BOT_AMOUNT)]
    await asyncio.gather(*tasks)

asyncio.run(main())
