
import re

from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram import F


from loader import dp, baza
from states.user_states import OrderStates
from keyboards.inline.order_menu import get_pickup_type_kb

@dp.callback_query(F.data =='order')
async def order_hendler(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Ismingizni KIriting:")
    await call.answer("Malumotrlarni toldiring")
    await state.set_state(OrderStates.name)



@dp.message(OrderStates.name)
async def order_name_hendler(messege: Message, state: FSMContext):
    name = messege.text
    await state.update_data({"name": name})
    await messege.answer("Telefon raqamingizni kiriting")

    await state.set_state(OrderStates.phone_number)



@dp.message(OrderStates.phone_number)
async def order_number_hendler(messege: Message, state: FSMContext):
    text =messege.text
    pattern = r'^(?:\+?998[\s\-]?)?(?:\(?\d{2}\)?[\s\-]?)?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}$'
    pattern = re.compile(pattern)
    if bool(pattern.match(text)):
        await state.update_data({'phone_number': text})
        await messege.answer("yetkazib berish yoki olib ketish",
                             reply_markup=get_pickup_type_kb())
        await state.set_state(OrderStates.pickup_type)
    else:
        await messege.answer("Mahalliy operatorlar raqamini kiriting  ")


@dp.collback_query(OrderStates.pickup_type)
async def pickup_type_hendler(call: CallbackQuery,
                            state: FSMContext):
    pickup_type = call.data 
    if pickup_type == 'olib_ketish':
        pass
    elif pickup_type == 'yetkazib_berish':
       pass