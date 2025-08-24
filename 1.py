import requests
import pandas as pd
import telebot
from io import StringIO   # ✅ دي بدل pandas.compat.StringIO

TOKEN = "8297846508:AAFyhdxHi3HA8gVOMEeNiIBTszloZiPgEqI"
bot = telebot.TeleBot(TOKEN)

# لينك جوجل شيت (خليه بصيغة export=download)
SHEET_URL = "https://docs.google.com/spreadsheets/d/1ngeiayHoB0GpEhwH7OxO9EY6ejpQEZgV/export?format=csv"

def load_data():
    response = requests.get(SHEET_URL)
    data = response.content.decode('utf-8')
    df = pd.read_csv(StringIO(data))   # ✅ هنا التغيير
    return df

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "اهلا! ابعتلي اسم الدولة وانا هقولك العاصمة 🌍")

@bot.message_handler(func=lambda msg: True)
def reply_capital(message):
    country = message.text.strip()
    df = load_data()
    row = df[df['الدولة'] == country]
    if not row.empty:
        capital = row.iloc[0]['العاصمة']
        bot.reply_to(message, f"عاصمة {country} هي: {capital}")
    else:
        bot.reply_to(message, "الدولة دي مش موجودة عندي 😢")

print("البوت شغال ✅")
bot.polling()