import telebot
import os
import random
import string
from dotenv import load_dotenv
from telebot import types

load_dotenv()
TOKEN = os.getenv("TOKEN") 
bot = telebot.TeleBot(TOKEN)

# Головне меню
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🔮 куля")
    btn2 = types.KeyboardButton("🎮 Гра")
    btn3 = types.KeyboardButton("🔑 Пароль")
    markup.add(btn1, btn2, btn3)
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id, 
        "Привіт! Обери функцію, яка тебе цікавить:", 
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    if message.text == "🔮 Магічна куля":
        bot.send_message(message.chat.id, "Задай мені будь-яке питання, на яке можна відповісти 'Так' або 'Ні'.")
    
    elif message.text.endswith('?') or message.text.lower().startswith('чи '):
        answers = ["Так", "Ні", "Безумовно", "Спробуй пізніше", "Схоже, що так", "Мої джерела кажуть ні"]
        bot.reply_to(message, f"{random.choice(answers)}")

    elif message.text == "🎮 Гра":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("Камінь", "Ножиці", "Папір", " Назад")
        bot.send_message(message.chat.id, "Обирай свій варіант:", reply_markup=markup)

    elif message.text in ["Камінь", "Ножиці", "Папір"]:
        bot_choice = random.choice(["Камінь", "Ножиці", "Папір"])
        user_choice = message.text
        if user_choice == bot_choice:
            res = "Нічия!"
        elif (user_choice == "Камінь" and bot_choice == "Ножиці") or \
             (user_choice == "Ножиці" and bot_choice == "Папір") or \
             (user_choice == "Папір" and bot_choice == "Камінь"):
            res = "Ти переміг! 🎉"
        else:
            res = "Я переміг!"
        bot.send_message(message.chat.id, f"Ти: {user_choice}, Я: {bot_choice}. {res}")

    elif message.text == "🔑 Пароль":
        bot.send_message(message.chat.id, "Надішли число (наприклад, 12), щоб отримати пароль.")

    elif message.text.isdigit():
        length = int(message.text)
        if 4 <= length <= 64:
            chars = string.ascii_letters + string.digits + string.punctuation
            password = "".join(random.choice(chars) for _ in range(length))
            bot.send_message(message.chat.id, f"Твій пароль: `{password}`")
        else:
            bot.send_message(message.chat.id, "Довжина має бути від 4 до 64.")

    elif message.text == "Назад":
        bot.send_message(message.chat.id, "Повертаємось в меню:", reply_markup=main_menu())

    else:
        bot.send_message(message.chat.id, "Обери варіант з меню або надішли число для пароля.")

if __name__ == "__main__":
    print("Бот запущений...")
    bot.infinity_polling()