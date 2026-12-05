from aiogram.fsm.state import State, StatesGroup


class OrderForm(StatesGroup):
    service = State()
    name_car = State()
    user_name = State()
    phone_number = State()
    coments = State()
