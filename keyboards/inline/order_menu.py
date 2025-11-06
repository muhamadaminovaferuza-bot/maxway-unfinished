from aiogram.types import InlineKeyboardMarkup, \
    InlineKeyboardButton


def get_pickup_type_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Yetkazib berish",
                    collback_data='yetkazib berish'),
                InlineKeyboardButton(text='Olib ketish',
                    callback_data='olib_ketish')
            ]
        ]
    )
