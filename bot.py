import os
from dotenv import load_dotenv
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# 🔹 Негізгі меню
def get_main_keyboard():
    keyboard = [
        ["❓ Жиі қойылатын сұрақтар"],
        ["🎓 Мамандықтар"],
        ["🗺️ Университет картасы"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# 🔹 Мамандықтар меню
def get_specialties_menu():
    keyboard = [
        ["📚 Педагогикалық", "💼 Экономика"],
        ["⚖️ Құқық", "💻 IT"],
        ["⚙️ Инженерия", "⛽ Мұнай-газ"],
        ["🏗️ Құрылыс", "🐾 Ветеринария"],
        ["🚆 Көлік", "🎨 Дизайн"],
        ["⬅️ Артқа"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# 🔹 START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Сәлем! Университет ботына қош келдіңіз 👋",
        reply_markup=get_main_keyboard()
    )

# 🔹 Хабарларды өңдеу
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    # --- Негізгі батырмалар ---
    if text == "❓ Жиі қойылатын сұрақтар":
        await update.message.reply_text(
            "❓ Жиі сұрақтар:\n\n"
            "• Құжаттар қалай тапсырылады?\n"
            "• Грант қалай алынады?\n"
            "• Қандай мамандықтар бар?"
        )

    elif text == "🎓 Мамандықтар":
        await update.message.reply_text(
            "Бағыт таңдаңыз 👇",
            reply_markup=get_specialties_menu()
        )

    elif text == "🗺️ Университет картасы":
        await update.message.reply_text(
            "📍 Университет картасы:\nhttps://2gis.kz"
        )

    # --- Мамандықтар ---
    elif text == "📚 Педагогикалық":
        await update.message.reply_text(
            "📚 Педагогикалық:\n\n"
            "6B01111 — Педагогика және психология\n"
            "6B01211 — Мектепке дейінгі оқыту\n"
            "6B01311 — Бастауыш оқыту\n"
            "6B01421 — Дене шынықтыру\n"
            "6B01711 — Қазақ тілі\n"
            "6B01721 — Орыс тілі\n"
            "6B01731 — Шетел тілі"
        )

    elif text == "💼 Экономика":
        await update.message.reply_text(
            "💼 Экономика:\n\n"
            "6B04111 — Мемлекеттік басқару\n"
            "6B04131 — Қаржы\n"
            "6B04141 — Есеп және аудит"
        )

    elif text == "⚖️ Құқық":
        await update.message.reply_text(
            "⚖️ Құқық:\n\n"
            "6B04211 — Азаматтық құқық\n"
            "6B04212 — Қылмыстық құқық\n"
            "6B04213 — Мемлекеттік құқық"
        )

    elif text == "💻 IT":
        await update.message.reply_text(
            "💻 IT:\n\n"
            "6B06121 — Ақпараттық жүйелер\n"
            "6B06141 — Компьютерлік инженерия"
        )

    elif text == "⚙️ Инженерия":
        await update.message.reply_text(
            "⚙️ Инженерия:\n\n"
            "6B07111 — Автоматтандыру\n"
            "6B07112 — Мұнай-газ автоматтандыру"
        )

    elif text == "⛽ Мұнай-газ":
        await update.message.reply_text(
            "⛽ Мұнай-газ:\n\n"
            "6B07211 — Мұнай-газ ісі\n"
            "6B07222 — Тау-кен\n"
            "6B07231 — Геология"
        )

    elif text == "🏗️ Құрылыс":
        await update.message.reply_text(
            "🏗️ Құрылыс:\n\n"
            "6B07311 — Құрылыс"
        )

    elif text == "🐾 Ветеринария":
        await update.message.reply_text(
            "🐾 Ветеринария:\n\n"
            "6B09131 — Ветеринария"
        )

    elif text == "🚆 Көлік":
        await update.message.reply_text(
            "🚆 Көлік:\n\n"
            "Темір жол\nАвтомобиль көлігі"
        )

    elif text == "🎨 Дизайн":
        await update.message.reply_text(
            "🎨 Дизайн:\n\n"
            "6B02111 — Сәулет дизайны"
        )

    elif text == "⬅️ Артқа":
        await update.message.reply_text(
            "Басты меню 👇",
            reply_markup=get_main_keyboard()
        )

    else:
        await update.message.reply_text("Түсінбедім 🤔")

# 🔹 MAIN
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("✅ Бот жұмыс істеп тұр")
app.run_polling()