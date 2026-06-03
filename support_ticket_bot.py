from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)
import random

TOKEN = "Your_Token_Here"
ADMIN_ID = YOUR_TELEGRAM_ID   #YOUR TELEGRAM ID

TICKET = 1

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎫 Welcome to Support Ticket Bot!\n\nUse /newticket to create a support ticket."
    )

async def new_ticket(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Please describe your issue:"
    )
    return TICKET

async def save_ticket(update: Update, context: ContextTypes.DEFAULT_TYPE):
    issue = update.message.text

    ticket_id = random.randint(1000, 9999)

    with open("data/tickets.txt", "a", encoding="utf-8") as file:
        file.write(
            f"Ticket ID: {ticket_id}\n"
            f"User: {update.effective_user.full_name}\n"
            f"Issue: {issue}\n"
            f"{'-'*30}\n"
        )

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=(
            f"🎫 New Support Ticket\n\n"
            f"Ticket ID: {ticket_id}\n"
            f"User: {update.effective_user.full_name}\n"
            f"Issue:\n{issue}"
        ),
    )

    await update.message.reply_text(
        f"✅ Ticket created successfully!\n\nYour Ticket ID is #{ticket_id}"
    )

    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Ticket creation cancelled.")
    return ConversationHandler.END

def main():
    app = Application.builder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("newticket", new_ticket)],
        states={
            TICKET: [
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    save_ticket,
                )
            ]
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(conv_handler)

    print("Support Ticket Bot Running...")
    app.run_polling()

if __name__ == "__main__":
    main()