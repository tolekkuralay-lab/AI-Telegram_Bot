import telebot

from google import genai



этот ответ не виден друг



BOT_TOKEN ="8826934801:AAF7Gu04q3jKgNYd2-Q17hqFvQqAVPGoLPA"

GEMINI_KEY = "AlzaSyAJkWikpcLkYQxUMEBFptm9wOxVkW-bfao"



bot = telebot.TeleBot(BOT_TOKEN)

client = genai.Client(api_key=GEMINI_KEY)



user_chats = {}



def get_or_create_chat(user_id):

if user_id not in user_chats:

user_chats[user_id] = client.chats.create(model="gemini-2.5-flash")

return user_chats[user_id]



@bot.message_handler(commands=['start', 'reset'])

def send_welcome(message):

user_id = message.from_user.id

user_chats[user_id] = client.chats.create(model="gemini-2.5-flash")

bot.reply_to(message, "Привет! Контекст чата создан или сброшен. О чем поговорим?")                                                                                                                              @bot.message_handler(func=lambda message: True)

def handle_message(message):

user_id = message.from_user.id

chat_session = get_or_create_chat(user_id)



try:

response = chat_session.send_message(message.text)

bot.reply_to(message, response.text)

except Exception as e:

bot.reply_to(message, f"Произошла ошибка при обращении к ИИ: {е}")



if_name _== "_main_":

print("Бот запущен и готов к работе ... ")

bot.infinity_polling()