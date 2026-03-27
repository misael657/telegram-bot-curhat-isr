from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8782158210:AAHOCmxwtEgxw_tV2pF25nVtNLVDT56Njf4"
GROUP_ID = -1003886287381

async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        text = update.message.text

        await context.bot.send_message(
            chat_id=GROUP_ID,
            text=f"Pesan masuk:\n\n{text}"
        )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_message))

app.run_polling()