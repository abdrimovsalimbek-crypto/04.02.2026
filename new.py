from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
TOKEN = "TOKENINGIZNI_QOYING"

# /start bosilganda
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton("👍 Ha", callback_data="ha"),
            InlineKeyboardButton("👎 Yo'q", callback_data="yoq")
        ]
    ]

    markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Tanlang:",
        reply_markup=markup
    )
# tugma bosilganda
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "ha":
        await query.edit_message_text(text="Siz 'ha' ni tanladingiz.")
    elif query.data == "yoq":
        await query.edit_message_text(text="siz 'yoq' ni tanladingiz.")

app = ApplicationBuilder().token(TOKEN).build()

app.a