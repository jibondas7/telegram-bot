import telebot

TOKEN = "8520944422:AAFEX-OZrncpsxR_vLQ6PEzhJ4PjzlnkSuA"
ADMIN_ID = 8404630419

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🤖 Bot is running successfully!")

print("Bot is running...")
bot.infinity_polling()