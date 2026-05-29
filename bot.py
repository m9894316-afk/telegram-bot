from telegram import Update, KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)

TOKEN = "8528124475:AAG85EqyIykd2Qh5qlb_AIvBl-86OPkp9Yc"
ADMIN_ID = 8070931135

PHONE, FULLNAME, AGE, CITY, ADDRESS, INTRO, EXPERIENCE, PHOTO = range(8)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[KeyboardButton("ارسال شماره", request_contact=True)]]
    reply_markup = ReplyKeyboardMarkup(kb, resize_keyboard=True, one_time_keyboard=True)

    await update.message.reply_text("شماره خود را ارسال کنید", reply_markup=reply_markup)
    return PHONE


async def phone_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["phone"] = update.message.contact.phone_number
    await update.message.reply_text("نام؟")
    return FULLNAME


async def fullname_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["fullname"] = update.message.text
    await update.message.reply_text("سن؟")
    return AGE


async def age_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["age"] = update.message.text
    await update.message.reply_text("شهر؟")
    return CITY


async def city_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["city"] = update.message.text
    await update.message.reply_text("آدرس؟")
    return ADDRESS


async def address_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["address"] = update.message.text
    await update.message.reply_text("چطور آشنا شدی؟")
    return INTRO


async def intro_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["intro"] = update.message.text
    await update.message.reply_text("سابقه؟")
    return EXPERIENCE


async def experience_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["experience"] = update.message.text
    await update.message.reply_text("عکس بفرست")
    return PHOTO


async def photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user

    text = (
        "عضو جدید:\n\n"
        f"نام: {context.user_data.get('fullname')}\n"
        f"شماره: {context.user_data.get('phone')}\n"
        f"سن: {context.user_data.get('age')}\n"
        f"شهر: {context.user_data.get('city')}\n"
        f"آدرس: {context.user_data.get('address')}\n"
        f"آشنایی: {context.user_data.get('intro')}\n"
        f"سابقه: {context.user_data.get('experience')}\n"
        f"یوزرنیم: @{user.username}\n"
        f"آیدی: {user.id}"
    )

    await context.bot.send_message(chat_id=ADMIN_ID, text=text)

    if update.message.photo:
        await context.bot.send_photo(chat_id=ADMIN_ID, photo=update.message.photo[-1].file_id)

    await update.message.reply_text("ثبت شد")
    return ConversationHandler.END


app = ApplicationBuilder().token(TOKEN).build()

conv = ConversationHandler(
    entry_points=[CommandHandler("start", start)],
    states={
        PHONE: [MessageHandler(filters.CONTACT, phone_handler)],
        FULLNAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, fullname_handler)],
        AGE: [MessageHandler(filters.TEXT & ~filters.COMMAND, age_handler)],
        CITY: [MessageHandler(filters.TEXT & ~filters.COMMAND, city_handler)],
        ADDRESS: [MessageHandler(filters.TEXT & ~filters.COMMAND, address_handler)],
        INTRO: [MessageHandler(filters.TEXT & ~filters.COMMAND, intro_handler)],
        EXPERIENCE: [MessageHandler(filters.TEXT & ~filters.COMMAND, experience_handler)],
        PHOTO: [MessageHandler(filters.PHOTO, photo_handler)],
    },
    fallbacks=[],
)

app.add_handler(conv)
app.run_polling()