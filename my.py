import os
import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# ---- НАСТРОЙКИ ----
# Токен будет передан через переменную окружения
BOT_TOKEN = os.environ.get("BOT_TOKEN")
# Включаем логирование для отслеживания состояния бота
logging.basicConfig(level=logging.INFO)
# --------------------

# --- ФУНКЦИЯ-ОБРАБОТЧИК ---
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    # Проверяем, что пользователь прислал именно фото
    if update.message.photo:
        await update.message.reply_text(f"✅ {user.first_name}, ваша работа принята! Я проверю её позже.")
    else:
        await update.message.reply_text("📸 Пожалуйста, отправь решение в виде фотографии.")
# --------------------------

# --- ТОЧКА ВХОДА ДЛЯ ЗАПУСКА ---
def main():
    # Создаем экземпляр приложения
    app = Application.builder().token(BOT_TOKEN).build()
    # Добавляем обработчик сообщений, который будет реагировать на фото
    app.add_handler(MessageHandler(filters.PHOTO, handle_message))
    # Запускаем бота в режиме Long Polling
    app.run_polling()

if __name__ == "__main__":
    main()
