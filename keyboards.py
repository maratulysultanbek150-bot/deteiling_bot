from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

menu_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="📝Оставить заявку", callback_data="заявка")],
        [InlineKeyboardButton(text="💰Услуги и цены", callback_data="цена")],
        [
            InlineKeyboardButton(
                text="📞Контакты / График", callback_data="номер телефона"
            )
        ],
    ]
)

services_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🚿Детейлинг-мойка", callback_data="детейлинг-мойка"
            )
        ],
        [
            InlineKeyboardButton(
                text="✨Полировка кузова", callback_data="полировка кузова"
            )
        ],
        [
            InlineKeyboardButton(
                text="🧼Химчистка салона", callback_data="химчистка салона"
            )
        ],
        [
            InlineKeyboardButton(
                text="🛡️Керамика / плёнка", callback_data="керамика / плёнка"
            )
        ],
    ]
)

order_moderation_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="❌ Отмена", callback_data="отмена"),
            InlineKeyboardButton(text="✅ Подтвердить", callback_data="принят"),
        ]
    ]
)


def get_worker_order_keyboard(client_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅Взять заказ",
                    callback_data=f"order_accept:{client_id}",
                ),
                InlineKeyboardButton(
                    text="❌Отменить",
                    callback_data=f"order_cancel:{client_id}",
                ),
            ]
        ]
    )
