import os
import telebot

# توکن ربات شما از بات‌فادر
TOKEN = 8691920154:AAGFwspvjj-GsYWC-qC71shXgM6IU6ZSo_E
bot = telebot.TeleBot(TOKEN)

# پاسخ به دستور /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام! من «ماماچت» هستم؛ همراه مهربان شما در روزهای تازه‌مادری. سوالت رو بپرس تا کمکت کنم 🌸")

# پاسخ به پیام‌های متنی عادی کاربران
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    user_text = message.text
    # فعلاً به صورت تست یک جواب ساده می‌دهیم تا بعداً هوش مصنوعی را وصل کنیم
    bot.reply_to(message, f"پیام شما دریافت شد: «{user_text}». به زودی پاسخ دقیق‌تر را از ماماچت دریافت می‌کنید! 🌸")

# اجرای ربات
if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()
