from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from keyboards import menu_kb, services_kb, order_moderation_kb
from states import OrderForm
from texts import CATALOG_TEXT, CONTACTS_TEXT
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.enums import ParseMode

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Приветствую, это бот студии детейлинга X \nВыберите нужный раздел ниже:",
        reply_markup=menu_kb,
    )


@router.callback_query(F.data == "цена")
async def catalog(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(CATALOG_TEXT)


@router.callback_query(F.data == "номер телефона")
async def get_phone(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(CONTACTS_TEXT, parse_mode=ParseMode.HTML)


@router.callback_query(F.data == "заявка")
async def start_order(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(OrderForm.service)
    await callback.message.answer("Выберите нужную услугу:", reply_markup=services_kb)


@router.callback_query(OrderForm.service)
async def set_service(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.update_data(service=callback.data)
    await state.set_state(OrderForm.name_car)
    await callback.message.answer("Назовите модель и марку машины:")


@router.message(OrderForm.name_car)
async def set_name_car(message: Message, state: FSMContext):
    await state.update_data(name_car=message.text)
    await state.set_state(OrderForm.user_name)
    await message.answer("Как вас зовут:")


@router.message(OrderForm.user_name)
async def set_user_name(message: Message, state: FSMContext):
    await state.update_data(user_name=message.text)
    await state.set_state(OrderForm.phone_number)
    await message.answer("Введите ваш номер телефона:")


@router.message(OrderForm.phone_number)
async def set_phone_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    await state.set_state(OrderForm.coments)
    await message.answer(
        "Напишите дополнительный коментарий/сообщение к заказу (необязательно):"
    )


@router.message(OrderForm.coments)
async def set_comments(message: Message, state: FSMContext):
    await state.update_data(coments=message.text)
    data = await state.get_data()
    await state.clear()
    await message.answer(
        f"""Ваша услуга: {data['service']}.
Ваша машина: {data['name_car']}.
Ваше имя: {data['user_name']}.
Ваш телефон: {data['phone_number']}.
Сообщение к заказу: {data['coments']}""",
        reply_markup=order_moderation_kb,
    )
