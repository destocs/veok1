from telegram import Update
from telegram.ext import ContextTypes
from config import FAQ_DATA

async def check_faq(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    if not update.message or not update.message.text:
        return False
    
    text = update.message.text.lower()
    
    for keyword, answer in FAQ_DATA.items():
        if keyword in text:
            from telegram import InlineKeyboardButton, InlineKeyboardMarkup
            keyboard = [
                [InlineKeyboardButton("ℹ️ О нас", callback_data="about"), InlineKeyboardButton("💎 Услуги/Цены", callback_data="services")],
                [InlineKeyboardButton("🛍 Сделать заказ", callback_data="order"), InlineKeyboardButton("📞 Контакты", callback_data="contacts")],
                [InlineKeyboardButton("🔥 Акции", callback_data="promo"), InlineKeyboardButton("❓ Помощь", callback_data="help")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await update.message.reply_text(answer, reply_markup=reply_markup)
            return True
    
    return False
