import logging
from datetime import timezone, timedelta

try:
    import pytz
    TEHRAN_TZ = pytz.timezone("Asia/Tehran")
except ImportError:
    TEHRAN_TZ = timezone(timedelta(hours=3, minutes=30))

# ── تنظیمات اصلی ───────────────────────────────────────────────────────────
BOT_TOKEN = "8977895133:AAHdVjMrr-9-ceXXviV5Zt5I_vP93HxQqZY"
ADMIN_CHAT_ID = 1143598012

bot_config = {
    "card_number": "6037-XXXX-XXXX-XXXX",
    "card_owner": "نام صاحب کارت"
}

# ── پلن‌های اشتراک ──────────────────────────────────────────────────────────
# برای اضافه کردن پلن جدید، کافیه یه آیتم جدید اینجا اضافه کنی
subscription_plans = {
    "plan1": {
        "name": "اشتراک یک ماهه",
        "days": 30,
        "price": "۴۰,۰۰۰ تومان",
        "description": "دسترسی کامل ۳۰ روزه"
    }
}

# ── سطح اولویت پیام ─────────────────────────────────────────────────────────
PRIORITY_LEVELS = {
    "normal": {"label": "🟢 عادی",  "emoji": "🟢", "cost": 0,  "title": "عادی"},
    "vip":    {"label": "🟡 ویژه",  "emoji": "🟡", "cost": 10, "title": "ویژه"},
    "urgent": {"label": "🔴 فوری",  "emoji": "🔴", "cost": 30, "title": "فوری"},
}

# ── دیتابیس‌های درون‌حافظه ──────────────────────────────────────────────────
# (برای استفاده از دیتابیس واقعی، این‌ها رو جایگزین کن)
users_db = {}
blocked_users = set()
reply_to = {}
message_map = {}
group_mode = {}
user_mode = {}
user_coins = {}
user_history = {}
pending_poll = {}
poll_votes = {}
user_subscriptions = {}
pending_receipts = {}
pending_receipt_input = set()
pending_coin_add = {}
bot_state = {"active": True}
user_profiles = {}
bot_tokens = {}
user_bot_tokens = {}
user_submitting_token = set()
pending_note_input = {}

# ── لاگ ─────────────────────────────────────────────────────────────────────
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.WARNING
)
