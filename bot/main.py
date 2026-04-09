import telebot
import requests
from config import TOKEN_TG, W_API
from latlon import get_latlon


bot = telebot.TeleBot(TOKEN_TG)
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет, бот работает!")

@bot.message_handler(content_types=['text'])
def echo(message):
    lat, lon=get_latlon(message)
    if lat is None:
        bot.send_message(message.chat.id, "❌Город не найден")
    else:
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={W_API}&units=metric&lang=ru"
        data = requests.get(url).json()
        bot.send_message(message.chat.id, f"Город: {message.text} \n"
                                          f"Координаты твоего города📍: {data['coord']['lon']}, {data['coord']['lat']}, \n"
                                          f"Метеоусловия🌤: {data["weather"][0]["description"]}, \n"
                                          f"Температура🌡: {data["main"]["temp"]}°, \n"
                                          f"Ветер💨: {data["wind"]["speed"]} м/с, \n"
                                          )

print("Бот запущен")

bot.infinity_polling(none_stop=True)

