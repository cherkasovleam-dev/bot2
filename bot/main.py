import telebot
from config import TOKEN_TG

bot = telebot.TeleBot(TOKEN_TG)
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет, бот работает!")

@bot.message_handler(content_types=['text'])
def echo(message):
    bot.send_message(message.chat.id, message.text)

print("Бот запущен")

bot.infinity_polling(none_stop=True)

