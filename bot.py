import telebot
from telebot import apihelper

TOKEN = "8730194289:AAFNoQ9ojNnrjsiioCysg1KeX7W_OpfLfqQ"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я Архивариус КГХ. Работаю на Render!")

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "/search - поиск\n/ask - вопрос\n/report - справка")

print("Бот запущен!")
bot.infinity_polling()