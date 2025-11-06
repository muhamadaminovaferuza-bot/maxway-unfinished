from aiogram.types import Message, CallbackQuery
from aiogram import F
from aiogram.fsm.context import FSMContext
from states.admin_states import CategoryCreateState, CategoryDeleteState

from keyboards.inline.confirmation_kb import get_confirmation_kb
from keyboards.inline.category_deletion_kb import get_categories_menu
from states.admin_states import AddProductsStates
from loader import dp, ADMIN, baza
