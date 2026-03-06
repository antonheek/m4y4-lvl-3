from logic import DB_Manager
from config import *
from telebot import TeleBot
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
from telebot import types

bot = TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def start(message):
    print("Привет,это бот консультант по фильмам!")

   
bot.polling()