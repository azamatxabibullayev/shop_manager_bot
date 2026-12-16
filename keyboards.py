from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def main_menu_keyboard():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Do'konlar bo'limi")],
            [KeyboardButton(text="Savdo kompleks to'lovlari")],
            [KeyboardButton(text="Elektr energiya hisoblari")],
            [KeyboardButton(text="Monitoring")]
        ],
        resize_keyboard=True
    )
    return kb


def admin_menu_keyboard():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Do'konlarni ro'yhatga olish")],
            [KeyboardButton(text="Tariflarni o'zgartirish")],
            [KeyboardButton(text="Statistika")]
        ],
        resize_keyboard=True
    )
    return kb


def shops_inline_keyboard(shops: list):
    builder = InlineKeyboardBuilder()
    for shop in shops:
        builder.button(text=f"{shop['shop_number']}", callback_data=f"shop_{shop['id']}")
    builder.adjust(3)
    return builder.as_markup()
