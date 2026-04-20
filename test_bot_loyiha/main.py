from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio

dp=Dispatcher(storage=MemoryStorage())

test=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="📃 Testni Boshlash",callback_data="testt")]
    ]
)

@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.answer("Assalomu alaykum test botga xush kelibsiz",reply_markup=test)

class TestState(StatesGroup):
    q1=State()
    q2=State()
    q3=State()
    q4=State()
    q5=State()
    q6=State()
    q7=State()
    q8=State()
    q9=State()
    q10=State()

@dp.callback_query(F.data == "testt")
async def start_test(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("1-savol:\nPythonda list qanday yoziladi?")
    await state.set_state(TestState.q1)
    await callback.answer()

@dp.message(TestState.q1)
async def q1(message:Message,state:FSMContext):
    await state.update_data(q1=message.text)
    await message.answer("2-savol:\nFunksiya qanday yoziladi?")
    await state.set_state(TestState.q2)

@dp.message(TestState.q2)
async def q2(message:Message,state:FSMContext):
    await state.update_data(q2=message.text)
    await message.answer("3-savol:\nprint() nima qiladi?")
    await state.set_state(TestState.q3)

@dp.message(TestState.q3)
async def q3(message:Message,state:FSMContext):
    await state.update_data(q3=message.text)
    await message.answer("4-savol:\nKomment qanday yoziladi?")
    await state.set_state(TestState.q4)

@dp.message(TestState.q4)
async def q4(message:Message,state:FSMContext):
    await state.update_data(q4=message.text)
    await message.answer("5-savol:\nOzgaruvchi belgisi? (=, ==, :)")
    await state.set_state(TestState.q5)

@dp.message(TestState.q5)
async def q5(message:Message,state:FSMContext):
    await state.update_data(q5=message.text)
    await message.answer("6-savol:\nif nima uchun ishlatiladi?")
    await state.set_state(TestState.q6)

@dp.message(TestState.q6)
async def q6(message:Message,state:FSMContext):
    await state.update_data(q6=message.text)
    await message.answer("7-savol:\nString qanday yoziladi?")
    await state.set_state(TestState.q7)

@dp.message(TestState.q7)
async def q7(message:Message,state:FSMContext):
    await state.update_data(q7=message.text)
    await message.answer("8-savol:\nlen() nima qiladi?")
    await state.set_state(TestState.q8)

@dp.message(TestState.q8)
async def q8(message:Message,state:FSMContext):
    await state.update_data(q8=message.text)
    await message.answer("9-savol:\nfor sikli nima qiladi?")
    await state.set_state(TestState.q9)

@dp.message(TestState.q9)
async def q9(message:Message,state:FSMContext):
    await state.update_data(q9=message.text)
    await message.answer("10-savol:\ninput() nima qiladi?")
    await state.set_state(TestState.q10)

@dp.message(TestState.q10)
async def q10(message:Message,state:FSMContext):
    await state.update_data(q10=message.text)

    data = await state.get_data()

    await message.answer(
        "Test tugadi ✅\n"
        f"1: {data['q1']}\n"
        f"2: {data['q2']}\n"
        f"3: {data['q3']}\n"
        f"4: {data['q4']}\n"
        f"5: {data['q5']}\n"
        f"6: {data['q6']}\n"
        f"7: {data['q7']}\n"
        f"8: {data['q8']}\n"
        f"9: {data['q9']}\n"
        f"10: {data['q10']}"
    )

    await state.clear()

# JAVOBLAR
# 1 "[] yoki list()" 
# 2 "def funksiya_nomi():"
# 3 "malumot chiqaradi"
# 4 "#"
# 5 "="
# 6 "shart"
# 7 ' yoki "
# 8 "Uzunlik"
# 9 "Takrorlash"
# 10 "Foydalanuvchidan malumot oladi"

async def main():
    bot=Bot(token="8751974918:AAE9yp-xNhn5VfOO3tJfQ5vfoZKrNEenwJg")

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())