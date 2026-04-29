import os
import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes, CommandHandler

BOT_TOKEN = os.environ.get("BOT_TOKEN")
logging.basicConfig(level=logging.INFO)

# При команде /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📸 Привет! Отправь мне фотографию решения задачи.\n"
        "Я принимаю только фото. Спасибо!"
    )

# Если прислали фото
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(f"✅ {user.first_name}, твоя работа получена! Учитель проверит позже.")

# Если прислали что-то другое (текст, видео, файл и т.д.)
async def handle_other(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Пожалуйста, отправь именно **фотографию** решения. Другие форматы не принимаются.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(MessageHandler(filters.ALL, handle_other))  # все остальные сообщения
    app.run_polling()

if __name__ == "__main__":
    main()
