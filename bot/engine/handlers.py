from aiogram import Router, types, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from .db_requests import register_user

router = Router()

@router.message(CommandStart())
async def bot_start(message: types.Message, state: FSMContext):
    await register_user(message.from_user.id, message.from_user.username, message.from_user.full_name)
    await state.clear()
    
    await message.answer("Hello")

@router.message(F.text)
async def echo(message: types.Message):
    await message.answer(message.text)