import asyncio
import json
import logging
import traceback

from aiogram import Bot, Dispatcher
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart

from config import BOT_TOKEN, ADMIN_ID

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ---------------- START ----------------
@dp.message(CommandStart())
async def start(message: Message):
    try:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="🚀 Открыть магазин",
                        web_app={"url": "https://kunekiken.github.io/shop1/"}
                    )
                ]
            ]
        )
        await message.answer(
            "🎮 Магазин готов!\nНажми кнопку ниже:",
            reply_markup=keyboard
        )
    except Exception as e:
        logging.error(traceback.format_exc())


# ---------------- ОБРАБОТЧИК ВСЕХ СООБЩЕНИЙ ----------------
@dp.message()
async def handle_all_messages(message: Message):
    print("\n" + "="*50)
    print(f"СООБЩЕНИЕ: type={message.content_type}")
    
    if message.web_app_data:
        raw = message.web_app_data.data
        print(f"🔥 WEB_APP_DATA получен: {raw}")
        data = json.loads(raw)
        user_id = message.from_user.id if message.from_user else None
        text = (
            "🆕 <b>НОВЫЙ ЗАКАЗ</b>\n\n"
            f"🎮 Товар: {data.get('product')}\n"
            f"💰 Цена: ${data.get('price')}\n"
            f"🆔 Game ID: {data.get('gameId')}\n"
            f"👤 Username: @{data.get('username')}\n"
            f"📩 User ID: {user_id}"
        )
        await bot.send_message(ADMIN_ID, text, parse_mode="HTML")
        await message.answer("✅ Заказ принят!")
    
    elif message.text and "НОВЫЙ ЗАКАЗ" in message.text:
        print("📩 ЗАКАЗ ТЕКСТОМ!")
        await bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
        await message.answer("✅ Заказ принят! Админ скоро свяжется с тобой.")
    
    else:
        await message.answer("Нажми /start чтобы открыть магазин")


# ---------------- ЗАПУСК ----------------
async def main():
    logging.info("БОТ ЗАПУЩЕН")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())