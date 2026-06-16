"""
DMbot — نقطه ورود اصلی
─────────────────────────────────────────────────────────────────────────────
برای اجرا:
    python main.py

برای Railway:
    دستور Procfile رو ببین.
─────────────────────────────────────────────────────────────────────────────
"""

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    PollAnswerHandler,
    filters,
)

import config as cfg
from handlers.commands import start, panel, settings
from handlers.messages import handle_admin_text, forward_message
from handlers.callbacks import button_handler
from handlers.poll import handle_poll_answer


def main():
    app = ApplicationBuilder().token(cfg.BOT_TOKEN).build()

    # ── دستورات ─────────────────────────────────────────────────────────────
    app.add_handler(CommandHandler("start",    start))
    app.add_handler(CommandHandler("panel",    panel))
    app.add_handler(CommandHandler("settings", settings))

    # ── دکمه‌های inline ──────────────────────────────────────────────────────
    app.add_handler(CallbackQueryHandler(button_handler))

    # ── نظرسنجی ─────────────────────────────────────────────────────────────
    app.add_handler(PollAnswerHandler(handle_poll_answer))

    # ── پیام‌های متنی ────────────────────────────────────────────────────────
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_admin_text))

    # ── پیام‌های غیرمتنی (عکس، فایل، ...) ──────────────────────────────────
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND & ~filters.TEXT, forward_message))

    print("✅ ربات روشن شد و منتظر پیامه...")
    app.run_polling(allowed_updates=["message", "callback_query", "poll_answer"])


if __name__ == "__main__":
    main()
