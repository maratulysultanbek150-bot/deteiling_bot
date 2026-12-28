from aiogram import Router, F, Bot
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from keyboards import (
    menu_kb,
    services_kb,
    order_moderation_kb,
    get_worker_order_keyboard,
)
from states import OrderForm
from texts import CATALOG_TEXT, CONTACTS_TEXT, order_text
from config import WORKER_ID
from aiogram.fsm.context import FSMContext
from aiogram.enums import ParseMode
from validators import is_valid_phone, is_valid_text
import logging

router = Router()

logger = logging.getLogger(__name__)


# Приветствие и выдача меню
@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Приветствую, это бот студии детейлинга X \nВыберите нужный раздел ниже:",
        reply_markup=menu_kb,
    )


# Варианты разделов
@router.callback_query(F.data == "цена")
async def catalog(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(CATALOG_TEXT)
    await callback.message.answer(text="Главное меню:", reply_markup=menu_kb)


@router.callback_query(F.data == "номер телефона")
async def get_phone(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(CONTACTS_TEXT, parse_mode=ParseMode.HTML)
    await callback.message.answer(text="Главное меню:", reply_markup=menu_kb)


# Начало заявки (сценария)
@router.callback_query(F.data == "заявка")
async def start_order(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.answer()
    await state.set_state(OrderForm.service)
    await callback.message.answer("🛠️Выберите нужную услугу:", reply_markup=services_kb)


@router.callback_query(OrderForm.service)
async def set_service(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.edit_text(f"🛠️Услуга выбрана.", reply_markup=None)
    await state.update_data(service=callback.data)
    await state.set_state(OrderForm.name_car)
    await callback.message.answer("🚗Назовите модель и марку машины:")


@router.message(OrderForm.name_car)
async def set_name_car(message: Message, state: FSMContext):
    if not is_valid_text(message.text):
        await message.answer(
            "❌Отправьте название марки и модели машины текстом (от 2 символов):"
        )
        return

    await state.update_data(name_car=message.text)
    await state.set_state(OrderForm.user_name)
    await message.answer("👤Как вас зовут:")


@router.message(OrderForm.user_name)
async def set_user_name(message: Message, state: FSMContext):
    if not is_valid_text(message.text, min_len=2, max_len=50):
        await message.answer("❌Введите имя текстом (от 2 символов):")
        return
    await state.update_data(user_name=message.text)
    await state.set_state(OrderForm.phone_number)
    await message.answer("📞Введите ваш номер телефона:")


@router.message(OrderForm.phone_number)
async def set_phone_number(message: Message, state: FSMContext):
    if not is_valid_phone(message.text):
        await message.answer(
            "❌Введите корректный номер телефона текстом (от 10 цифр):"
        )
        return

    await state.update_data(phone_number=message.text)
    order_data = await state.get_data()
    await message.answer(
        f"""🛠️Услуга: {order_data.get('service')}.
🚗Машина: {order_data.get('name_car')}
👤Имя: {order_data.get('user_name')}.
📞Телефон: {order_data.get('phone_number')}.""",
        reply_markup=order_moderation_kb,
    )


@router.callback_query(F.data.in_({"принят", "отмена"}))
async def order_verify(callback: CallbackQuery, state: FSMContext, bot: Bot):
    await callback.answer()
    if callback.data == "принят":
        order_data = await state.get_data()
        await bot.send_message(
            chat_id=WORKER_ID,
            text=order_text(order_data),
            reply_markup=get_worker_order_keyboard(callback.from_user.id),
        )
        await state.clear()
        await callback.message.edit_text("✅Заявка отправлена, ожидайте ответа.")
        logger.info("Новая заявка от user_id=%s", callback.from_user.id)
    else:
        await state.clear()
        await callback.message.edit_text("❌заявка отменена.")

    await callback.message.answer(text="Главное меню:", reply_markup=menu_kb)


@router.callback_query(
    F.data.startswith("order_accept:") | F.data.startswith("order_cancel:")
)
async def worker_response(callback: CallbackQuery, bot: Bot):
    data, client_id_str = callback.data.split(":", maxsplit=1)
    client_id = int(client_id_str)
    await callback.answer()
    if callback.data.startswith("order_accept:"):
        await bot.send_message(
            chat_id=client_id,
            text="⏳Ваша заявка принята! Мастер скоро свяжется с вами для уточнения удобного времени. ",
        )
        await callback.message.edit_reply_markup(reply_markup=None)
        await callback.message.answer(
            "✅Заявка принята, свяжитесь с клиентом в ближайшее время."
        )

    else:
        await bot.send_message(
            chat_id=client_id,
            text="❌Заявка отменена работником. Вы можете написать нам напрямую или попробовать оставить заявку позже.",
        )
        await callback.message.edit_reply_markup(reply_markup=None)
        await callback.message.answer("❌Заявка отклонена.")
