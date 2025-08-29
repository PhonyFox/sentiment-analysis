from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "REDACTED_TELEGRAM_BOT_TOKEN"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    html_message = """
<b>HTML Example:</b>
<i>Italic text</i>
<u>Underlined text</u>
<a href="https://example.com">Click here</a>
<code>Inline code</code>
<pre>
Block of code
Line 2
Line 3
</pre>
"""

    markdown_message = (
        "*MarkdownV2 Example:*\n"
        "_Italic text_\n"
        "*Bold text*\n"
        "`Inline code`\n"
        "```\nBlock of code\nLine 2\nLine 3\n```\n"
        "[Click here](https://example.com)"
    )

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("Show HTML Alert", callback_data="html_alert")],
        [InlineKeyboardButton("Show Markdown Alert", callback_data="md_alert")]
    ])

    await update.message.reply_text(
        html_message,
        parse_mode="HTML",
        reply_markup=keyboard
    )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if query.data == "html_alert":
        await query.answer(
            text="This is an alert using HTML formatting!\n<b>Bold!</b> <i>Italic!</i>",
            show_alert=True
        )
    elif query.data == "md_alert":
        await query.answer(
            text="This is an alert using MarkdownV2 formatting!\n*Bold!* _Italic!_ `Code`",
            show_alert=True
        )

if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_callback))
    app.run_polling()
