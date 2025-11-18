import os
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters
from bot.handlers import start, handle_message, handle_photo


def main():

    TOKEN = os.environ.get("TELEGRAM_TOKEN")
    if not TOKEN:
        raise RuntimeError("TELEGRAM_TOKEN bulunamadı!")

    app = ApplicationBuilder().token(TOKEN).build()

    # Komut
    app.add_handler(CommandHandler("start", start))

    # Metin mesajları
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Fotoğraf mesajları
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    print("Bot çalışıyor...")
    app.run_polling()


if __name__ == "__main__":
    main()
