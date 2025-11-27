from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import ContextTypes
from config import BAD_WORDS, MAX_MESSAGES_PER_MINUTE

user_messages = {}

async def check_spam(user_id: int) -> bool:
    now = datetime.now()
    if user_id not in user_messages:
        user_messages[user_id] = []
    
    user_messages[user_id] = [t for t in user_messages[user_id] if now - t < timedelta(minutes=1)]
    user_messages[user_id].append(now)
    
    return len(user_messages[user_id]) > MAX_MESSAGES_PER_MINUTE

def check_bad_words(text: str) -> bool:
    text_lower = text.lower()
    return any(word in text_lower for word in BAD_WORDS)

async def moderate_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    if not update.message or not update.message.text:
        return False
    
    user_id = update.effective_user.id
    text = update.message.text
    
    if check_bad_words(text):
        await update.message.delete()
        await update.message.chat.send_message(
            f"⚠️ {update.effective_user.first_name}, пожалуйста, следите за своей речью!"
        )
        return True
    
    if await check_spam(user_id):
        await update.message.delete()
        await update.message.chat.send_message(
            f"⚠️ {update.effective_user.first_name}, не спамьте, пожалуйста!"
        )
        return True
    
    return False
