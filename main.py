import asyncio
from os import getenv
from dotenv import load_dotenv
from quiz_data import b_test1
from aiogram import Bot, Dispatcher,F,Router
from aiogram.filters import Command
from aiogram.types import Message, BotCommand, CallbackQuery
from buttons import menu, Beginner, Pre_Intermediate, Upper_Intermediate
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.fsm.state import StatesGroup,State
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

class QuizState(StatesGroup):
    index=State()

router=Router()
load_dotenv()

TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher(storage=MemoryStorage())
dp.include_router(router)

async def set_commands(bot:Bot):
    commands=[
        BotCommand(command="start",description="Botni ishga tushirish"),
        BotCommand(command="help", description="Yordam"),

    ]
    await bot.set_my_commands(commands)

#Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom😊 {message.from_user.first_name}", reply_markup=menu)

@dp.message(Command("help"))
async def command_help_handler(message: Message) -> None:
    await message.answer("Sizga qanday yordam bera olaman?")

@dp.message(F.text=="Beginner")
async def bgn_beginner(msg: Message) -> None:
    await msg.answer("Beginnerlar uchun quizlar🐣", reply_markup=Beginner)

@dp.message(F.text=="To be Past")
async def tb_back(msg: Message):
    await msg.answer("To be Past savollari", reply_markup=menu)

def test1_keyboard(options):
    buttons=[]
    for opt in options:
        buttons.append(
            [InlineKeyboardButton(text=opt,callback_data=opt)]
        )
    return InlineKeyboardMarkup(inline_keyboard=buttons)

@router.message(F.text=="To be-Present")
async def send_quiz(msg:Message,state: FSMContext):
    await state.set_state(QuizState.index)
    await state.update_data(index=0)

    quiz=b_test1["To be Present"][0]
    await msg.answer(quiz["question"],reply_markup=test1_keyboard(quiz["options"]))

@router.callback_query(F.data,QuizState.index)
async def check_answer(call:CallbackQuery,state: FSMContext) -> None:
    data=await state.get_data()
    index=data["index"]

    quiz_list=b_test1["To be Present"]
    correct_answer=quiz_list[index]["answer"]

    if call.data==correct_answer:
        await call.answer("To'g'ri✅")
    else:
        await call.answer("Noto'g'ri❌")

    index+=1
    if index<len(quiz_list):
        await state.update_data(index=index)
        next_quiz=quiz_list[index]
        await call.message.answer(
            next_quiz["question"],
reply_markup=test1_keyboard(next_quiz["options"]))
    else:
        await call.message.answer("Test tugadi🎉")
        await state.clear()

@dp.message(F.text=="Pre-Intermediate")
async def pre_intermediate(msg: Message):
    await msg.answer("Pre-Intermediatelar uchun quizlar🐻", reply_markup=Pre_Intermediate)

@dp.message(F.text=="Word order")
async def tp_back(msg: Message):
    await msg.answer("Word order savollari", reply_markup=menu)

def test2_keyboard(options):
    buttons=[]
    for opt in options:
        buttons.append(
            [InlineKeyboardButton(text=opt,callback_data=opt)]
        )
    return InlineKeyboardMarkup(inline_keyboard=buttons)

@router.message(F.text=="Word order")
async def send_quiz(msg:Message,state: FSMContext):
    await state.set_state(QuizState.index)
    await state.update_data(index=0)

    quiz=b_test1["Word order"][0]
    await msg.answer(quiz["question"],reply_markup=test2_keyboard(quiz["options"]))

@router.callback_query(F.data,QuizState.index)
async def check_answer(call:CallbackQuery,state: FSMContext) -> None:
    data=await state.get_data()
    index=data["index"]

    quiz_list=b_test1["Word order"]
    correct_answer=quiz_list[index]["answer"]

    if call.data==correct_answer:
        await call.answer("To'g'ri✅")
    else:
        await call.answer("Noto'g'ri❌")

    index += 1
    if index < len(quiz_list):
        await state.update_data(index=index)
        next_quiz = quiz_list[index]
        await call.message.answer(
            next_quiz["question"],
            reply_markup=test2_keyboard(next_quiz["options"]))
    else:
        await call.message.answer("Test tugadi🎉")
        await state.clear()


@dp.message(F.text == "Upper-Intermediate")
async def upr_intermediate(msg: Message):
    await msg.answer("Upper-Intermediatelar uchun quizlar🦅", reply_markup=Upper_Intermediate)


@dp.message(F.text == "🔙")
async def bk_back(msg: Message):
    await msg.answer("Bosh sahifaga qaytish", reply_markup=menu)


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await set_commands(bot)
    await dp.start_polling(bot)


if __name__ == "__main__":
    print("Main ishladi")
    asyncio.run(main())