from openai import OpenAI
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

TELEGRAM_TOKEN = "8986961462:AAGqw7yAigzi9wMm5iX4DPQJqbuArO_2Wo0"
OPENAI_API_KEY ="import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))"


client = OpenAI(api_key=OPENAI_API_KEY)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
    {"role": "system", "content": "You are a helpful English-speaking assistant."},
    {"role": "user", "content": user_message}
]
    )

    reply = response.choices[0].message.content

    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("NovAI is running...")

app.run_polling()