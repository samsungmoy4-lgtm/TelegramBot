import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Вставь сюда свой токен от BotFather
TOKEN = "8747800866:AAEIUvGHKKJF91Dm7oU-3Nk0yUYqCUTmXn4"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    # Создаем кнопку со ссылкой
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(
        text="Перейти на сайт ", 
        url="https://script.google.com/macros/s/AKfycbwTlFVzKpsk9eW4XaVluP5m0cbcxCiN4efn86CP0IxFW7XExGoOz1yOm_9oJcE7syKFfA/exec") # Замени на свою ссылку
    )

    await message.answer(
        f"Привет, {message.from_user.full_name}! Нажми на кнопку ниже:",
        reply_markup=builder.as_markup()
    )

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())