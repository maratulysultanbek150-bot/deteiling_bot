import asyncio
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from keyboards import menu_kb

CATALOG_TEXT = """ Услуги и цены студии детейлинга X:

Комплексная мойка (детейлинг-мойка) — от X ₸
Полировка кузова (восстановительная / защитная) — от X ₸
Нанесение керамики / жидкого стекла — от X ₸
Глубокая химчистка салона — от X ₸
Оклейка антигравийной плёнкой (зоны риска / весь кузов) — от X ₸

Точная стоимость зависит от класса и состояния авто."""

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Приветствую, это бот студии детейлинга X \nВыберите нужный раздел ниже",
        reply_markup=menu_kb,
    )


@router.callback_query(F.data == "price")
async def catalog(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(CATALOG_TEXT)
