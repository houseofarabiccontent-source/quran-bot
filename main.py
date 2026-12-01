import os
import random
import threading
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")

AYAT = [
    "﴿ اليَومَ أَكمَلتُ لَكُم دينَكُم وَأَتمَمتُ عَلَيكُم نِعمَتى وَرَضيتُ لَكُمُ الإِسلٰمَ دينًا ﴾",
    "﴿ أَلا بِذِكرِ اللَّهِ تَطمَئِنُّ القُلوبُ ﴾",
    "﴿ إِنَّ مَعَ العُسرِ يُسرًا ﴾",
    "﴿ وَقُل رَبِّ زِدنى عِلمًا ﴾",
    "﴿ وَتَوَكَّل عَلَى اللَّهِ وَكَفى بِاللَّهِ وَكيلًا ﴾",
    "﴿ وَمَن يَتَّقِ اللَّهَ يَجعَل لَهُ مَخرَجًا ﴾",
    "﴿ فَاذكُرونى أَذكُركُم ﴾",
    "﴿ وَاصبِر فَإِنَّ اللَّهَ لا يُضيعُ أَجرَ المُحسِنينَ ﴾",
]

HADITH = [
    "إن من أفضل أيامكم يوم الجمعة، فأكثروا عليَّ من الصلاة فيه، فإن صلاتكم معروضة عليَّ.\n\nصححه الألباني.",
    "خيركم من تعلم القرآن وعلمه.\n\nمتفق عليه.",
    "الدين النصيحة.\n\nصحيح مسلم.",
    "من كان يؤمن بالله واليوم الآخر فليقل خيرًا أو ليصمت.\n\nمتفق عليه.",
    "لا يؤمن أحدكم حتى يحب لأخيه ما يحب لنفسه.\n\nمتفق عليه.",
    "أحب الأعمال إلى الله أدومها وإن قل.\n\nمتفق عليه.",
    "الكلمة الطيبة صدقة.\n\nمتفق عليه.",
    "خيركم خيركم لأهله.\n\nصححه الألباني.",
    "اتق الله حيثما كنت.\n\nصححه الألباني.",
    "الطهور شطر الإيمان.\n\nصحيح مسلم.",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بيك في بوت علمني القرآن والسنة 🌙\n\n"
        "الأوامر:\n"
        "/ayah - آية\n"
        "/hadith - حديث صحيح قصير\n"
        "/dua - دعاء"
    )

async def ayah(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(AYAT))

async def hadith(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(HADITH))

async def dua(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("اللهم اجعل القرآن ربيع قلوبنا ونور صدورنا 🤲")

async def auto_post(context: ContextTypes.DEFAULT_TYPE):
    if not CHANNEL_ID:
        return
    if random.random() < 0.5:
        await context.bot.send_message(CHANNEL_ID, random.choice(AYAT))
    else:
        await context.bot.send_message(CHANNEL_ID, random.choice(HADITH))

def run_bot():
    app_bot = ApplicationBuilder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(CommandHandler("ayah", ayah))
    app_bot.add_handler(CommandHandler("hadith", hadith))
    app_bot.add_handler(CommandHandler("dua", dua))
    if CHANNEL_ID:
        app_bot.job_queue.run_repeating(auto_post, interval=3600, first=10)
    app_bot.run_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
