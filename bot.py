
import os
import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⭐ Telegram Stars",
                callback_data="stars"
            )
        ],
        [
            InlineKeyboardButton(
                text="💎 Telegram Premium",
                callback_data="premium"
            )
        ],
        [
            InlineKeyboardButton(
                text="🎁 Мои подарки",
                callback_data="gifts"
            )
        ],
        [
            InlineKeyboardButton(
                text="📦 Мои заказы",
                callback_data="orders"
            )
        ],
        [
            InlineKeyboardButton(
                text="👤 Профиль",
                callback_data="profile"
            ),
            InlineKeyboardButton(
                text="🆘 Поддержка",
                callback_data="support"
            )
        ]
    ])


def purchase_menu(product):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🙋 Купить себе",
                callback_data=f"self_{product}"
            )
        ],
        [
            InlineKeyboardButton(
                text="🎁 Подарить другу",
                callback_data=f"gift_{product}"
            )
        ],
        [
            InlineKeyboardButton(
                text="⬅️ Назад",
                callback_data="home"
            )
        ]
    ])


def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅️ Главное меню",
                callback_data="home"
            )
        ]
    ])


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "⭐ <b>NEXORA STARS</b>\n\n"
        "Добро пожаловать в наш магазин!\n\n"
        "Здесь ты сможешь ознакомиться с услугами "
        "Telegram Stars и Telegram Premium.\n\n"
        "Выбирай нужный раздел 👇",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


@dp.callback_query(F.data == "home")
async def home(callback: CallbackQuery):
    await callback.message.edit_text(
        "⭐ <b>NEXORA STARS</b>\n\n"
        "Выбери нужный раздел 👇",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data == "stars")
async def stars(callback: CallbackQuery):
    await callback.message.edit_text(
        "⭐ <b>TELEGRAM STARS</b>\n\n"
        "Выбери, для кого предназначена покупка:",
        reply_markup=purchase_menu("stars"),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data == "premium")
async def premium(callback: CallbackQuery):
    await callback.message.edit_text(
        "💎 <b>TELEGRAM PREMIUM</b>\n\n"
        "Выбери, для кого предназначена подписка:",
        reply_markup=purchase_menu("premium"),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("self_"))
async def buy_self(callback: CallbackQuery):
    product = callback.data.replace("self_", "")

    name = (
        "Telegram Stars ⭐"
        if product == "stars"
        else "Telegram Premium 💎"
    )

    await callback.message.edit_text(
        f"🛍 <b>{name}</b>\n\n"
        "Ты выбрал покупку для себя.\n\n"
        "Этот раздел пока находится в разработке. "
        "Реальные покупки будут доступны после "
        "подключения официального способа оформления.",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("gift_"))
async def gift(callback: CallbackQuery):
    product = callback.data.replace("gift_", "")

    name = (
        "Telegram Stars ⭐"
        if product == "stars"
        else "Telegram Premium 💎"
    )

    await callback.message.edit_text(
        f"🎁 <b>Подарок: {name}</b>\n\n"
        "Здесь можно будет оформить подарок "
        "другу или близкому человеку.\n\n"
        "В следующей версии добавим ввод "
        "Telegram username получателя.",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data == "gifts")
async def gifts(callback: CallbackQuery):
    await callback.message.edit_text(
        "🎁 <b>МОИ ПОДАРКИ</b>\n\n"
        "Здесь будут отображаться отправленные "
        "и полученные подарки.",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data == "orders")
async def orders(callback: CallbackQuery):
    await callback.message.edit_text(
        "📦 <b>МОИ ЗАКАЗЫ</b>\n\n"
        "Пока у тебя нет заказов.",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data == "profile")
async def profile(callback: CallbackQuery):
    user = callback.from_user

    username = (
        f"@{user.username}"
        if user.username
        else "Не установлен"
    )

    await callback.message.edit_text(
        "👤 <b>ТВОЙ ПРОФИЛЬ</b>\n\n"
        f"Имя: {user.first_name}\n"
        f"Username: {username}\n"
        f"ID: <code>{user.id}</code>\n\n"
        "Добро пожаловать в NEXORA STARS!",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@dp.callback_query(F.data == "support")
async def support(callback: CallbackQuery):
    await callback.message.edit_text(
        "🆘 <b>ПОДДЕРЖКА NEXORA</b>\n\n"
        "Если у тебя возник вопрос, "
        "здесь скоро появится связь с администратором.",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
  
