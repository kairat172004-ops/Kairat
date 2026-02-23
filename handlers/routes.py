from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
import asyncio

router = Router()


subscribers = set()

async def notifier():
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await router.bot.send_message(user_id, "Это рассылка!")
                except Exception as e:
                    print(f"Ошибка при отправке сообщения пользователю {user_id}: {e}")
                
        await asyncio.sleep(60)  # Отправлять рассылку каждые 60 секунд
    

@router.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "привет!\n"
        "я могу помочь тебе с рассылками.\n\n"
        "команды:\n"
        "/subscribe - подписаться на рассылку\n"
        "/unsubscribe - отписаться от рассылки\n"
        "/subscribers - показать количество подписчиков"
        )
    
@router.message(Command("subscribe"))
async def subscribe_command(message: Message):
    user_id = message.from_user.id
    if user_id in subscribers:
        await message.answer("Вы уже подписаны на рассылку.")
    else:
        subscribers.add(user_id)
        await message.answer("Вы успешно подписались на рассылку!") 


@router.message(Command("unsubscribe"))
async def unsubscribe_command(message: Message):
    user_id = message.from_user.id
    if user_id in subscribers:
        subscribers.remove(user_id)
        await message.answer("Вы успешно отписались от рассылки.")
    else:
        await message.answer("Вы не были подписаны на рассылку.")


@router.message(Command("subscribers"))
async def subscribers_command(message: Message):
    count = len(subscribers)
    await message.answer(f"Количество подписчиков: {count}") 