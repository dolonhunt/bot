import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")
FREE_CHANNEL_ID = os.getenv("FREE_CHANNEL_ID")
VIP_GROUP_ID = os.getenv("VIP_GROUP_ID")

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "💋 **Welcome to Zerin’s Desire Circle!** 💋\n\n"
        "A private world of passion and connection.\n\n"
        "✨ To explore more:\n"
        "• Use /vip to learn how to join the VIP Circle 💎\n"
        "• Use /help if you need assistance\n\n"
        "Respect & good vibes only ❤️"
    )
    await update.message.reply_text(welcome_text, parse_mode="Markdown")

# VIP command
async def vip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    vip_text = (
        "💎 **VIP Access – Zerin’s Desire Circle** 💎\n\n"
        "Want to experience Zerin live and exclusive?\n"
        "👉 Confirm your access with the admin before the next session.\n\n"
        "After confirmation, you’ll be added to the private group.\n\n"
        "💬 Contact @Zerin_Admin for access details."
    )
    await update.message.reply_text(vip_text, parse_mode="Markdown")

# Help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "📩 **Need help?**\n\n"
        "You can message the admin directly for any issues or questions.\n"
        "Admin contact: @Zerin_Admin"
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")

# Main function
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("vip", vip))
    app.add_handler(CommandHandler("help", help_command))

    print("🤖 Zerin’s Desire Circle Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
