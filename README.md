# 📖 راهنمای DMbot

## ساختار پروژه

```
DMbot/
├── main.py              ← نقطه ورود، هندلرها رو ثبت می‌کنه
├── config.py            ← تنظیمات، متغیرها، دیتابیس‌ها
├── requirements.txt
├── Procfile             ← برای Railway
├── handlers/
│   ├── commands.py      ← /start  /panel  /settings
│   ├── messages.py      ← فوروارد پیام کاربر + پیام‌های ادمین
│   ├── callbacks.py     ← همه دکمه‌های inline
│   └── poll.py          ← ساخت و پردازش نظرسنجی
└── utils/
    ├── helpers.py       ← توابع کمکی (سکه، پروفایل، توکن، ...)
    └── keyboards.py     ← همه کیبوردهای inline
```

---

## 🚀 چطور فیچر جدید اضافه کنم؟

### ✅ مثال: اضافه کردن یه دستور جدید مثل /info

**گام ۱** — تابع رو در `handlers/commands.py` بنویس:

```python
async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("این ربات DMbot هست!")
```

**گام ۲** — در `main.py` ثبت کن:

```python
from handlers.commands import start, panel, settings, info   # اضافه کن

app.add_handler(CommandHandler("info", info))                # اضافه کن
```

تمام! فایل‌های دیگه دست نخورده موندن.

---

### ✅ مثال: اضافه کردن دکمه جدید به منوی کاربر

**گام ۱** — در `utils/keyboards.py` دکمه رو اضافه کن:

```python
def main_menu_keyboard():
    return kb(
        [btn("📨 ارسال پیام به ادمین", "goto_send")],
        [btn("🛒 خرید اشتراک",        "show_plans")],
        [btn("👤 حساب من",            "my_account")],
        [btn("🤖 ربات من",            "my_bots")],
        [btn("⚙️ تنظیمات",           "open_settings")],
        [btn("❓ سوالات متداول",      "faq")],   # ← دکمه جدید
    )
```

**گام ۲** — در `handlers/callbacks.py` پردازشش کن:

```python
if data == "faq":
    await query.edit_message_text("❓ سوالات متداول:\n\n...")
    return
```

---

### ✅ مثال: اضافه کردن پلن اشتراک جدید

فقط در `config.py`:

```python
subscription_plans = {
    "plan1": {"name": "اشتراک یک ماهه",  "days": 30,  "price": "۴۰,۰۰۰ تومان",  "description": "دسترسی کامل ۳۰ روزه"},
    "plan2": {"name": "اشتراک سه ماهه", "days": 90,  "price": "۱۰۰,۰۰۰ تومان", "description": "دسترسی کامل ۹۰ روزه"},  # ← پلن جدید
}
```

بقیه کد خودش پلن جدید رو میشناسه!

---

### ✅ مثال: اضافه کردن هندلر کاملاً جدید (فایل جداگانه)

**گام ۱** — فایل جدید `handlers/shop.py` بساز:

```python
from telegram import Update
from telegram.ext import ContextTypes

async def show_shop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🛍 فروشگاه...")
```

**گام ۲** — در `main.py` import و ثبت کن:

```python
from handlers.shop import show_shop
app.add_handler(CommandHandler("shop", show_shop))
```

---

## ⚠️ نکات مهم

- توکن ربات در `config.py` هست — برای امنیت بیشتر از **Environment Variable** در Railway استفاده کن
- داده‌ها **فقط در حافظه** نگه داشته میشن — اگه ربات ری‌استارت بشه، اطلاعات پاک میشه
- برای ذخیره دائمی، **SQLite** یا **MongoDB** اضافه کن

## 🔧 دیپلوی روی Railway

1. همه فایل‌ها رو به ریپوی گیت‌هاب push کن
2. در Railway از ریپو deploy کن
3. Environment Variable با اسم `BOT_TOKEN` تنظیم کن
4. در `config.py` مقدار رو از env بخون:

```python
import os
BOT_TOKEN = os.environ.get("BOT_TOKEN", "توکن_پیش‌فرض")
```
