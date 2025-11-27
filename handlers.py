from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config import ADMIN_ID, WELCOME_MESSAGE, FAQ_DATA

user_stats = {"messages": 0, "users": set()}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_stats["users"].add(update.effective_user.id)
    
    keyboard = [
        [InlineKeyboardButton("ℹ️ О нас", callback_data="about"), InlineKeyboardButton("💎 Услуги/Цены", callback_data="services")],
        [InlineKeyboardButton("🛍 Сделать заказ", callback_data="order"), InlineKeyboardButton("📞 Контакты", callback_data="contacts")],
        [InlineKeyboardButton("🔥 Акции", callback_data="promo"), InlineKeyboardButton("❓ Помощь", callback_data="help")]
    ]
    
    if update.effective_user.id == ADMIN_ID:
        keyboard.append([InlineKeyboardButton("⚙️ Панель управления", callback_data="admin")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "⚡️ *VYKO БОТ: ТВОЙ КЛЮЧ К АВТОМАТИЗАЦИИ*\n\n"
        "Привет! 👋\n"
        "*Хватит тратить время на рутину.*\n\n"
        "Я беру на себя всю скучную работу:\n"
        "✓ Отвечаю на вопросы 24/7\n"
        "✓ Ловлю спам и мат в чатах\n"
        "✓ Превращаю подписчиков в клиентов\n"
        "✓ Работаю пока ты спишь, ешь и занимаешься бизнесом\n\n"
        "*Твоё время стоит дороже.* Освободи его для того, что действительно важно — для роста и стратегии.\n\n"
        "👇 *Выбери действие ниже* — и давай запустим твой рост!",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "menu":
        keyboard = []
        
        if update.effective_user.id == ADMIN_ID:
            keyboard.append([InlineKeyboardButton("⚙️ Панель управления", callback_data="admin")])
        
        keyboard.append([InlineKeyboardButton("« Назад", callback_data="back")])
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        menu_text = (
            "📋 *Главное меню*\n\n"
            "💰 *Цена:*\n200₽\n400₽\n1200₽\n2000₽\n\n"
            "🕐 *График:*\nПн-Пт: 9:00 - 18:00\nСб-Вс: выходной\n\n"
            "🚚 *Доставка:*\nПо всей России от 3 дней\n\n"
            "💬 *Контакты:*\n@vykoers\n🚀 Пишите, всегда на связи!"
        )
        
        await query.edit_message_text(menu_text, reply_markup=reply_markup, parse_mode="Markdown")
    
    elif query.data == "faq":
        faq_text = "❓ *Частые вопросы:*\n\n"
        for keyword, answer in FAQ_DATA.items():
            faq_text += f"• {keyword.capitalize()}\n"
        faq_text += "\nПросто напишите ключевое слово в чат!"
        
        keyboard = [[InlineKeyboardButton("« Назад", callback_data="menu")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(faq_text, reply_markup=reply_markup, parse_mode="Markdown")
    
    elif query.data == "about":
        keyboard = [[InlineKeyboardButton("« Вернуться в меню", callback_data="back")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "📖 ВСЁ НАЧАЛОСЬ С ТОГО, ЧТО МЫ САМИ УСТАЛИ ОТ РУТИНЫ\n\n"
            "Отвечать на одни и те же вопросы, банить спамеров, терять заявки в личных сообщениях... Знакомо? Нам — тоже. Именно из этого раздражения и родился «Стартап Бот».\n\n"
            "Мы не просто «IT-ребята». Мы — бывшие маркетологи, продажники и управленцы, которые нашли способ делать свою работу в 3 раза эффективнее.\n\n"
            "С 2025 года мы передали наши находки 32+ клиентам. Теперь их боты:\n"
            "• Конвертируют подписчиков в заявки.\n"
            "• Следят за порядком в чатах 24/7.\n"
            "• Освобождают время для творчества и стратегии.\n\n"
            "Мы знаем ваши боли изнутри. И мы знаем, как их решить.",
            reply_markup=reply_markup
        )
    
    elif query.data == "services":
        keyboard = [[InlineKeyboardButton("« Вернуться в меню", callback_data="back")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🎯 Наши основные направления:\n\n"
            "• Базовая консультация — 500 ₽\n"
            "• Профессиональная настройка — 1900 ₽\n"
            "• Полное сопровождение — 3900 ₽/мес\n\n"
            "💡 Нужна индивидуальная консультация? Нажмите кнопку \"Контакты\" ниже!",
            reply_markup=reply_markup
        )
    
    elif query.data == "order":
        keyboard = [[InlineKeyboardButton("« Вернуться в меню", callback_data="back")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🛍 Чтобы сделать заказ, свяжитесь с нами:\n\n"
            "💬 @vykoers\n\n"
            "Мы ответим в течение 15 минут и поможем с выбором!",
            reply_markup=reply_markup
        )
    
    elif query.data == "contacts":
        keyboard = [[InlineKeyboardButton("« Вернуться в меню", callback_data="back")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "📞 Связаться с нами:\n\n"
            "• Владелец: @vykoers\n\n"
            "🕐 Время работы: Пн-Пт с 9:00 до 18:00\n\n"
            "Отвечаем в течение 15 минут!",
            reply_markup=reply_markup
        )
    
    elif query.data == "promo":
        keyboard = [[InlineKeyboardButton("« Вернуться в меню", callback_data="back")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🔥 Актуальные акции:\n\n"
            "Следите за обновлениями! Скоро здесь появятся специальные предложения.",
            reply_markup=reply_markup
        )
    
    elif query.data == "help":
        keyboard = [
            [InlineKeyboardButton("1️⃣ Вопрос о услугах", callback_data="help_1")],
            [InlineKeyboardButton("2️⃣ Уточнить цену", callback_data="help_2")],
            [InlineKeyboardButton("3️⃣ Техподдержка", callback_data="help_3")],
            [InlineKeyboardButton("4️⃣ Сотрудничество", callback_data="help_4")],
            [InlineKeyboardButton("5️⃣ Связаться с менеджером", callback_data="help_5")],
            [InlineKeyboardButton("« Вернуться в меню", callback_data="back")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "❓ Чем могу помочь? Выберите тему:",
            reply_markup=reply_markup
        )
    
    elif query.data == "help_1":
        keyboard = [[InlineKeyboardButton("« Назад к темам", callback_data="help")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🎯 ЧЕМ МЫ МОЖЕМ ПОМОЧЬ?\n\nВыбирайте решение под вашу задачу:\n\n"
            "• БАЗОВАЯ КОНСУЛЬТАЦИЯ (500₽)\n  — Разберем вашу ситуацию\n  — Предложим варианты решения\n  — Составим план действий\n  Идеально для старта\n\n"
            "• ПРОФЕССИОНАЛЬНАЯ НАСТРОЙКА (1900₽)\n  — Готовый рабочий бот за 24 часа\n  — Автоответчик + модерация + кнопки\n  — Обучение управлению\n  ✅ Самый популярный вариант!\n\n"
            "• ПОЛНОЕ СОПРОВОЖДЕНИЕ (3900₽/мес)\n  — Бот + постоянная поддержка\n  — Регулярные обновления\n  — Статистика и аналитика\n  Для серьезного роста\n\n"
            "👇 Напишите @vykoers для заказа!",
            reply_markup=reply_markup
        )
    
    elif query.data == "help_2":
        keyboard = [[InlineKeyboardButton("« Назад к темам", callback_data="help")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "💎 НАШИ ЦЕНЫ\n\nПрозрачно и без скрытых платежей!\n\n"
            "• БАЗОВАЯ КОНСУЛЬТАЦИЯ — 500 ₽\n  / 30-40 минут глубокого разбора вашей задачи\n\n"
            "• ПРОФ НАСТРОЙКА БОТА — 1 900 ₽\n  / Готовый бот за 24 часа + обучение\n\n"
            "• ПОЛНОЕ СОПРОВОЖДЕНИЕ — 3 900 ₽/мес\n  / Бот + поддержка + обновления + аналитика\n\n"
            "💡 При заказе настройки — консультация в подарок!\n\n"
            "📞 Нужен индивидуальный расчет? @vykoers",
            reply_markup=reply_markup
        )
    
    elif query.data == "help_3":
        keyboard = [[InlineKeyboardButton("« Назад к темам", callback_data="help")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🛠️ ТЕХНИЧЕСКАЯ ПОДДЕРЖКА\n\nРешаем вопросы быстро и по делу!\n\n"
            "Чем могу помочь:\n• Исправление ошибок в боте\n• Вопросы по настройке\n• Добавление новых функций\n• Обучение работе с панелью управления\n\n"
            "📞 Для оперативной помощи:\n— Напишите @vykoers техподдержка\n— Опишите проблему подробно\n— Приложите скриншот (если есть)\n\n"
            "⏱ Время ответа: до 2 часов в рабочее время",
            reply_markup=reply_markup
        )
    
    elif query.data == "help_4":
        keyboard = [[InlineKeyboardButton("« Назад к темам", callback_data="help")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🤝 СОТРУДНИЧЕСТВО\n\nМы открыты к партнерским программам!\n\n"
            "Рассмотрим варианты:\n• Партнерские продажи (до 30% с заказа)\n• White-label решения под ваш бренд\n• Оптовые заказы на несколько ботов\n• Техническая поддержка ваших клиентов\n\n"
            "💼 Условия:\n— Стабильный поток заказов\n— Ваша экспертность в нише\n— Готовность к долгосрочной работе\n\n"
            "📊 Обсудим детали? @vykoers",
            reply_markup=reply_markup
        )
    
    elif query.data == "help_5":
        keyboard = [[InlineKeyboardButton("« Назад к темам", callback_data="help")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "👨💼 СВЯЗЬ С МЕНЕДЖЕРОМ\n\nЕвгений, основатель проекта\n\n"
            "Решаю вопросы:\n— Подбор решения под ваш бюджет\n— Скидки при комплексном заказе\n— Срочные проекты (готовность за 12 часов)\n— Корпоративные решения\n\n"
            "📞 Как связаться:\n— Telegram: @vykoers\n— Время связи: Пн-Пт, 10:00-19:00\n\n"
            "💬 Напишите мне сразу в ЛС и кратко опишите задачу — отвечу в течение 15 минут!",
            reply_markup=reply_markup
        )
    
    elif query.data == "admin":
        if update.effective_user.id == ADMIN_ID:
            keyboard = [
                [InlineKeyboardButton("📊 Статистика", callback_data="stats")],
                [InlineKeyboardButton("📢 Рассылка", callback_data="broadcast")],
                [InlineKeyboardButton("⚙️ Настройки", callback_data="settings")],
                [InlineKeyboardButton("« Назад", callback_data="menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(
                "⚙️ *Панель управления*\n\n"
                "Добро пожаловать, администратор!",
                reply_markup=reply_markup,
                parse_mode="Markdown"
            )
        else:
            await query.answer("❌ Доступ запрещён!", show_alert=True)
    
    elif query.data == "stats":
        keyboard = [[InlineKeyboardButton("« Назад", callback_data="admin")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "📊 *Статистика бота*\n\n"
            f"👥 Уникальных пользователей: {len(user_stats['users'])}\n"
            f"💬 Всего сообщений: {user_stats['messages']}\n\n"
            "✅ Бот работает в штатном режиме",
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    elif query.data == "broadcast":
        keyboard = [[InlineKeyboardButton("« Назад", callback_data="admin")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "📢 *Рассылка сообщений*\n\n"
            "Отправьте сообщение боту, и оно будет разослано всем пользователям.\n\n"
            "_Функция в разработке_",
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    elif query.data == "settings":
        keyboard = [
            [InlineKeyboardButton("✉️ Приветствие", callback_data="edit_welcome")],
            [InlineKeyboardButton("🚫 Фильтр мата", callback_data="filter_settings")],
            [InlineKeyboardButton("« Назад", callback_data="admin")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "⚙️ *Настройки бота*\n\n"
            "Выберите параметр для настройки:",
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    elif query.data == "edit_welcome":
        keyboard = [[InlineKeyboardButton("« Назад", callback_data="settings")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            f"✉️ *Текущее приветствие:*\n\n{WELCOME_MESSAGE.format(name='Пользователь')}\n\n"
            "Чтобы изменить, отредактируйте WELCOME_MESSAGE в config.py",
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    elif query.data == "filter_settings":
        from config import BAD_WORDS, MAX_MESSAGES_PER_MINUTE
        keyboard = [[InlineKeyboardButton("« Назад", callback_data="settings")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🚫 *Настройки фильтров*\n\n"
            f"Запрещённых слов: {len(BAD_WORDS)}\n"
            f"Лимит сообщений: {MAX_MESSAGES_PER_MINUTE}/мин\n\n"
            "Настройте в config.py",
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    elif query.data == "back":
        keyboard = [
            [InlineKeyboardButton("ℹ️ О нас", callback_data="about"), InlineKeyboardButton("💎 Услуги/Цены", callback_data="services")],
            [InlineKeyboardButton("🛍 Сделать заказ", callback_data="order"), InlineKeyboardButton("📞 Контакты", callback_data="contacts")],
            [InlineKeyboardButton("🔥 Акции", callback_data="promo"), InlineKeyboardButton("❓ Помощь", callback_data="help")]
        ]
        
        if update.effective_user.id == ADMIN_ID:
            keyboard.append([InlineKeyboardButton("⚙️ Панель управления", callback_data="admin")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "⚡️ *VYKO БОТ: ТВОЙ КЛЮЧ К АВТОМАТИЗАЦИИ*\n\n"
            "Привет! 👋\n"
            "*Хватит тратить время на рутину.*\n\n"
            "Я беру на себя всю скучную работу:\n"
            "✓ Отвечаю на вопросы 24/7\n"
            "✓ Ловлю спам и мат в чатах\n"
            "✓ Превращаю подписчиков в клиентов\n"
            "✓ Работаю пока ты спишь, ешь и занимаешься бизнесом\n\n"
            "*Твоё время стоит дороже.* Освободи его для того, что действительно важно — для роста и стратегии.\n\n"
            "👇 *Выбери действие ниже* — и давай запустим твой рост!",
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )

async def welcome_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        await update.message.reply_text(
            WELCOME_MESSAGE.format(name=member.first_name)
        )
