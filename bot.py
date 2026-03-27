from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

import os

TOKEN = os.getenv("TOKEN")
GROUP_ID = int(os.getenv("GROUP-ID"))

# Simpan mapping message_id grup -> user_id
message_map = {}

# ===============================
# USER -> GRUP (ANONIM)
# ===============================
async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.chat.type == "private":
        user_id = update.message.chat_id
        text = update.message.text

        sent = await context.bot.send_message(
            chat_id=GROUP_ID,
            text=f"Pesan masuk:\n\n{text}"
        )

        # Simpan mapping
        message_map[sent.message_id] = user_id
        print("Mapping disimpan:", message_map)


# ===============================
# GRUP -> USER (REPLY)
# ===============================
async def handle_group_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.chat.type in ["group", "supergroup"]:

        # HARUS reply
        if update.message.reply_to_message:
            replied_id = update.message.reply_to_message.message_id

            print("Reply ke ID:", replied_id)

            if replied_id in message_map:
                user_id = message_map[replied_id]

                await context.bot.send_message(
                    chat_id=user_id,
                    text=f"Balasan:\n\n{update.message.text}"
                )
            else:
                print("ID tidak ditemukan di map")


# ===============================
# MAIN
# ===============================
app = ApplicationBuilder().token(TOKEN).build()

# hanya dari PRIVATE
app.add_handler(
    MessageHandler(filters.TEXT & filters.ChatType.PRIVATE, forward_message)
)

# hanya dari GROUP
app.add_handler(
    MessageHandler(filters.TEXT & filters.ChatType.GROUPS, handle_group_reply)
)

app.run_polling()
