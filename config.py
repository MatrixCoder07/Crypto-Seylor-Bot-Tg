# ══════════════════════════════════════════════
#  КОНФИГУРАЦИЯ БОТА
# ══════════════════════════════════════════════

BOT_TOKEN = "8650487001:AAGFkOYwV03H1hje4QRJzELn-dk5fy4szV4"
GROUP_ID = -1003760334188

CHANNEL_USERNAME = "SeylorChange"
CHANNEL_LINK     = "https://t.me/SeylorChange"
CHANNEL_ID       = -1003785366457
REVIEWS_LINK     = "https://t.me/SeylorChangeReviews"

COMMISSION_PERCENT = 1.8
MIN_AMOUNT_USD = 5.0

# Баннеры RU
BANNERS_RU = {
    "main":    "AgACAgIAAxkBAANzafmSZp84NsZz9XliOjmZJA4giNMAAhYWaxur78FL4JwyzZBdFXsBAAMCAAN3AAM7BA",
    "exchange":"AgACAgIAAxkBAAN1afmTq_tBUEbzp3lLMI3QDM-2WNoAAhcWaxur78FL-FxbGcZHFBcBAAMCAAN3AAM7BA",
    "rates":   "AgACAgIAAxkBAAN3afmTtus2SLm3Mfnoi8cAAQJkz9UIAAIYFmsbq-_BS80pN2jZRHNXAQADAgADdwADOwQ",
    "about":   "AgACAgIAAxkBAAN5afmTwsDOAiSbmGaiUJUNe6hb5EcAAhkWaxur78FLkIXjkJoKA1IBAAMCAAN3AAM7BA",
    "support": "AgACAgIAAxkBAAN7afmTy1ejAxnpwJ_jz6VF3TrWfGgAAhoWaxur78FLzCvU61u81BsBAAMCAAN3AAM7BA",
    "reviews": "AgACAgIAAxkBAAN9afmUJekn5GNgwsbgSc8vLgycLMkAAhsWaxur78FLm2XAvGYhTZcBAAMCAAN3AAM7BA",
    "profile": "AgACAgIAAxkBAAN_afmUMMdWhHp0e1Hx9AcPKkmhv5wAAhwWaxur78FLHumJe1_ffKUBAAMCAAN3AAM7BA",
}

# Баннеры UA
BANNERS_UA = {
    "main":    "AgACAgIAAxkBAAOFafmUbz9uUT_PfeuZrLNr6HCLOG8AAiAWaxur78FLTlCrEEcPBw8BAAMCAAN3AAM7BA",
    "exchange":"AgACAgIAAxkBAAOJafmUuZ-_yLyZ1-9RSzVSbjEO-UMAAiEWaxur78FLzn5gClfQ0rMBAAMCAAN3AAM7BA",
    "rates":   "AgACAgIAAxkBAAODafmUZ8iNqKnBTQhutfKHmzBjGSIAAiIWaxur78FLN6oT5hBoJD4BAAMCAAN3AAM7BA",
    "about":   "AgACAgIAAxkBAAOBafmUXCWEXffOeRzOOzQiqUaXgmkAAiMWaxur78FLx7SOt2pfWH0BAAMCAAN3AAM7BA",
    "support": "AgACAgIAAxkBAAONafmUzzRjOSbj2UxwrBdlSYUffJwAAiUWaxur78FL38k5DpP0HKoBAAMCAAN3AAM7BA",
    "reviews": "AgACAgIAAxkBAAOLafmUwoWoU5iS1ZFI2dA7429pYAADJhZrG6vvwUsz_jPm1k0IZAEAAwIAA3cAAzsE",
    "profile": "AgACAgIAAxkBAAOHafmUfd_PPrbEbW-3J-XtULj2byMAAicWaxur78FLxH0H9A6_A5MBAAMCAAN3AAM7BA",
}

COINS = {
    "btc":      {"name": "💎 Bitcoin (BTC)",      "coingecko_id": "bitcoin",          "wallet": "bc1qz9jsvhl4dgcr96a3l8wgexe32zzcmmnv0sx2hr"},
    "ton":      {"name": "💎 Toncoin (TON)",      "coingecko_id": "the-open-network", "wallet": "UQBwAiMDcKD-nrqc7kIQuz0vNujLfRXeN5FlZdNM2ZYn3v-q"},
    "usdt_trc": {"name": "💎 Tether TRC20 (USDT)","coingecko_id": "tether",           "wallet": "TPjTWJcFKMYHPS48YV8SW6K9CGsFgaQSu2"},
    "usdt_erc": {"name": "💎 Tether ERC20 (USDT)","coingecko_id": "tether",           "wallet": "0x0f78E770c98Bc97244264758a2CBEbD8DeC86850"},
    "eth":      {"name": "💎 Ethereum (ETH)",     "coingecko_id": "ethereum",         "wallet": "0x0f78E770c98Bc97244264758a2CBEbD8DeC86850"},
    "xrp":      {"name": "💎 XRP (XRP)",          "coingecko_id": "ripple",           "wallet": "rDAiU1NmUFXpHnBVsGf1ikSJGFySF1qULa"},
    "bnb":      {"name": "💎 BNB (BNB)",          "coingecko_id": "binancecoin",      "wallet": "0x0f78E770c98Bc97244264758a2CBEbD8DeC86850"},
    "sol":      {"name": "💎 Solana (SOL)",       "coingecko_id": "solana",           "wallet": "ANHip85HFasmExQN85aSPELt9DMoWqViQZThv6e3V1nx"},
    "trx":      {"name": "💎 TRON (TRX)",         "coingecko_id": "tron",             "wallet": "TPjTWJcFKMYHPS48YV8SW6K9CGsFgaQSu2"},
    "doge":     {"name": "💎 Dogecoin (DOGE)",    "coingecko_id": "dogecoin",         "wallet": "DRUP3VEWdt6eY1VTe4NJsDCXtDCEAt3Vy2"},
}

CURRENCIES = {
    "usd": {"symbol": "$",  "coingecko": "usd", "name_ru": "Доллар ($)",  "name_ua": "Долар ($)"},
    "uah": {"symbol": "₴",  "coingecko": "uah", "name_ru": "Гривна (₴)",  "name_ua": "Гривня (₴)"},
    "rub": {"symbol": "₽",  "coingecko": "rub", "name_ru": "Рубль (₽)",   "name_ua": "Рубль (₽)"},
}

DEFAULT_CURRENCY = "usd"

TEXTS = {
    "ru": {
        "choose_lang":    "🌍 Выберите язык / Оберіть мову:",
        "subscribe": (
            "📢 *Для использования бота необходимо подписаться на наш канал!*\n\n"
            "*После подписки нажмите кнопку ✅ Я подписался*"
        ),
        "subscribe_btn":  "📢 Подписаться на канал",
        "check_btn":      "✅ Я подписался",
        "not_subscribed": "❌ Вы не подписаны на канал. Подпишитесь и нажмите кнопку снова.",
        "welcome": (
            "👋 *Добро пожаловать в Seylor Change — современный сервис обмена криптовалюты!*\n\n"
            "Здесь вы можете быстро и безопасно обменять криптовалюту по актуальному рыночному курсу.\n\n"
            "Выберите нужный раздел ниже 👇"
        ),
        "exchange":      "💸 *Обмен криптовалюты*\n\nВыберите криптовалюту, которую хотите обменять 👇",
        "reviews": (
            "💬 *Отзывы клиентов*\n\n"
            "Если у вас возникают сомнения насчёт нашего сервиса — рекомендуем ознакомиться "
            "с честными отзывами наших клиентов. Это позволит вам лично убедиться в нашей "
            "надёжности и прозрачности работы."
        ),
        "reviews_btn":   "💬 Посмотреть",
        "about": (
            "ℹ️ *О нас*\n\n"
            "Seylor Change — надёжный сервис обмена криптовалюты.\n\n"
            "Мы работаем быстро, честно и прозрачно: каждая заявка обрабатывается "
            "нашими модераторами в течение 10 минут.\n\n"
            "За время работы мы заслужили доверие сотен клиентов. "
            "Ваша безопасность — наш главный приоритет. 🔒"
        ),
        "support": (
            "👨‍💻 *Техническая поддержка*\n\n"
            "Возникла проблема или есть вопрос?\n\n"
            "Напишите нашему менеджеру @SeylorManager и в ближайшее время он ответит."
        ),
        "rates_title":       "💰 *Актуальные курсы:*\n\n",
        "rates_footer":      "\n✅ *Курсы обновляются в реальном времени*",
        "rates_unavailable": "_недоступен_",
        "back":              "◀️ Назад",
        "main_menu":         "🏠 Главное меню",
        "btn_exchange":      "💸 Обменять",
        "btn_reviews":       "💬 Отзывы",
        "btn_rates":         "💰 Курсы валют",
        "btn_about":         "ℹ️ О нас",
        "btn_support":       "👨‍💻 Поддержка",
        "btn_profile":       "👤 Профиль",
        "profile_text": (
            "👤 *Ваш профиль*\n\n"
            "🆔 Ваш ID: `{user_id}`\n"
            "🌍 Язык: {lang}\n"
            "💰 Валюта: {currency}\n\n"
            "Что хотите изменить?"
        ),
        "btn_change_lang":     "🌍 Сменить язык",
        "btn_change_currency": "💰 Сменить валюту",
        "choose_currency":     "💰 *Выберите предпочтительную валюту:*",
        "currency_set":        "✅ Валюта изменена на {currency}",
        "lang_set":            "✅ Язык изменён",
        "enter_amount": (
            "💎 *{coin_name}*\n\n"
            "Текущий курс: `1 {symbol} = {price} {cur_symbol}`\n\n"
            "Введите количество *{symbol}*, которое хотите обменять:\n"
            '_(Например: "0.5")_\n\n'
            "⚠️ Минимальная сумма: *${min_usd}* _(≈ {min_coins} {symbol})_"
        ),
        "amount_error": "❌ Введите корректное число больше 0.",
        "min_amount_error": (
            "❌ *Минимальная сумма обмена — ${min_usd}*\n\n"
            "Ваша сумма: `{amount_cur} {cur_symbol}`\n"
            "Минимум: `{min_coins} {symbol}` _(≈ ${min_usd})_\n\n"
            "Введите большее количество 👇"
        ),
        "order_details": (
            "📋 *Детали обмена*\n\n"
            "Вы отдаёте: `{amount} {symbol}`\n"
            "Курс: `{price} {cur_symbol}`\n"
            "Сумма: `{gross} {cur_symbol}`\n"
            "Комиссия ({commission}%): `-{comm_val} {cur_symbol}`\n"
            "💰 *Вы получите: {net} {cur_symbol}*\n\n"
            "📤 *Отправьте {symbol} на кошелёк:*"
        ),
        "after_wallet":    "После отправки нажмите кнопку 👇",
        "btn_paid":        "✅ Я оплатил",
        "enter_requisites": (
            "👛 *Введите свои реквизиты для получения денег*\n\n"
            "Укажите номер карты и имя владельца"
        ),
        "order_accepted": (
            "⏳ *Заявка принята!*\n\n"
            "Модераторы проверят оплату и переведут деньги на ваши реквизиты.\n"
            "Обычно это занимает до 10 минут.\n\n"
            "Как только оплата будет подтверждена — вы получите уведомление. 🔔"
        ),
        "order_confirmed": (
            "✅ *Оплата подтверждена!*\n\n"
            "Деньги отправлены на ваши реквизиты.\n"
            "Сумма: *{amount} {cur_symbol}*\n\n"
            "Спасибо за обмен! 🎉\nНажмите /start чтобы обменять ещё."
        ),
        "order_rejected": (
            "❌ *Заявка отклонена.*\n\n"
            "Оплата не была подтверждена.\n"
            "Если есть вопросы — обратитесь в тех. поддержку.\n\n"
            "Нажмите /start чтобы попробовать снова."
        ),
        "cancel": "❌ Отменено. Нажмите /start чтобы начать заново.",
    },
    "ua": {
        "choose_lang":    "🌍 Виберіть мову / Выберите язык:",
        "subscribe": (
            "📢 *Для використання бота необхідно підписатися на наш канал!*\n\n"
            "*Після підписки натисніть кнопку ✅ Я підписався*"
        ),
        "subscribe_btn":  "📢 Підписатися на канал",
        "check_btn":      "✅ Я підписався",
        "not_subscribed": "❌ Ви не підписані на канал. Підпишіться та натисніть кнопку знову.",
        "welcome": (
            "👋 *Ласкаво просимо до Seylor Change — сучасний сервіс обміну криптовалюти!*\n\n"
            "Тут ви можете швидко та безпечно обміняти криптовалюту за актуальним ринковим курсом.\n\n"
            "Оберіть потрібний розділ нижче 👇"
        ),
        "exchange":      "💸 *Обмін криптовалюти*\n\nОберіть криптовалюту, яку хочете обміняти 👇",
        "reviews": (
            "💬 *Відгуки клієнтів*\n\n"
            "Якщо у вас виникають сумніви щодо нашого сервісу — рекомендуємо ознайомитися "
            "з чесними відгуками наших клієнтів. Це дозволить вам особисто переконатися в нашій "
            "надійності та прозорості роботи."
        ),
        "reviews_btn":   "💬 Переглянути",
        "about": (
            "ℹ️ *Про нас*\n\n"
            "Seylor Change — надійний сервіс обміну криптовалюти.\n\n"
            "Ми працюємо швидко, чесно та прозоро: кожна заявка обробляється "
            "нашими модераторами протягом 10 хвилин.\n\n"
            "За час роботи ми заслужили довіру сотень клієнтів. "
            "Ваша безпека — наш головний пріоритет. 🔒"
        ),
        "support": (
            "👨‍💻 *Технічна підтримка*\n\n"
            "Виникла проблема або є питання?\n\n"
            "Напишіть нашому менеджеру @SeylorManager і найближчим часом він відповість."
        ),
        "rates_title":       "💰 *Актуальні курси:*\n\n",
        "rates_footer":      "\n_Курси оновлюються в реальному часі_",
        "rates_unavailable": "_недоступний_",
        "back":              "◀️ Назад",
        "main_menu":         "🏠 Головне меню",
        "btn_exchange":      "💸 Обміняти",
        "btn_reviews":       "💬 Відгуки",
        "btn_rates":         "💰 Курси валют",
        "btn_about":         "ℹ️ Про нас",
        "btn_support":       "👨‍💻 Підтримка",
        "btn_profile":       "👤 Профіль",
        "profile_text": (
            "👤 *Ваш профіль*\n\n"
            "🆔 Ваш ID: `{user_id}`\n"
            "🌍 Мова: {lang}\n"
            "💰 Валюта: {currency}\n\n"
            "Що хочете змінити?"
        ),
        "btn_change_lang":     "🌍 Змінити мову",
        "btn_change_currency": "💰 Змінити валюту",
        "choose_currency":     "💰 *Оберіть бажану валюту:*",
        "currency_set":        "✅ Валюту змінено на {currency}",
        "lang_set":            "✅ Мову змінено",
        "enter_amount": (
            "💎 *{coin_name}*\n\n"
            "Поточний курс: `1 {symbol} = {price} {cur_symbol}`\n\n"
            "Введіть кількість *{symbol}*, яку хочете обміняти:\n"
            '_(Наприклад: "0.5")_\n\n'
            "⚠️ Мінімальна сума: *${min_usd}* _(≈ {min_coins} {symbol})_"
        ),
        "amount_error": "❌ Введіть коректне число більше 0.",
        "min_amount_error": (
            "❌ *Мінімальна сума обміну — ${min_usd}*\n\n"
            "Ваша сума: `{amount_cur} {cur_symbol}`\n"
            "Мінімум: `{min_coins} {symbol}` _(≈ ${min_usd})_\n\n"
            "Введіть більшу кількість 👇"
        ),
        "order_details": (
            "📋 *Деталі обміну*\n\n"
            "Ви віддаєте: `{amount} {symbol}`\n"
            "Курс: `{price} {cur_symbol}`\n"
            "Сума: `{gross} {cur_symbol}`\n"
            "Комісія ({commission}%): `-{comm_val} {cur_symbol}`\n"
            "💰 *Ви отримаєте: {net} {cur_symbol}*\n\n"
            "📤 *Відправте {symbol} на гаманець:*"
        ),
        "after_wallet":    "Після відправки натисніть кнопку 👇",
        "btn_paid":        "✅ Я оплатив",
        "enter_requisites": (
            "👛 *Введіть свої реквізити для отримання грошей*\n\n"
            "Вкажіть номер картки та ім'я власника"
        ),
        "order_accepted": (
            "⏳ *Заявку прийнято!*\n\n"
            "Модератори перевірять оплату та переведуть гроші на ваші реквізити.\n"
            "Зазвичай це займає до 10 хвилин.\n\n"
            "Як тільки оплата буде підтверджена — ви отримаєте повідомлення. 🔔"
        ),
        "order_confirmed": (
            "✅ *Оплату підтверджено!*\n\n"
            "Гроші відправлено на ваші реквізити.\n"
            "Сума: *{amount} {cur_symbol}*\n\n"
            "Дякуємо за обмін! 🎉\nНатисніть /start щоб обміняти ще."
        ),
        "order_rejected": (
            "❌ *Заявку відхилено.*\n\n"
            "Оплату не було підтверджено.\n"
            "Якщо є питання — зверніться до тех. підтримки.\n\n"
            "Натисніть /start щоб спробувати знову."
        ),
        "cancel": "❌ Скасовано. Натисніть /start щоб почати знову.",
    },
}
