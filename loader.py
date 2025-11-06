from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from database.db_api import Database


TOKEN = "8067255293:AAHGF9xh-A9-ZzQ1q-4NW9Qq5BRlbIkc_Xc"
ADMIN = 5874299329
dp = Dispatcher()
baza = Database('database/main.db')
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))


