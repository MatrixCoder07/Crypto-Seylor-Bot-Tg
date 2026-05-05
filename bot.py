"""
Seylor Change Bot (v6 — Final)
"""

import logging
import json
import os
import random
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, ContextTypes, ConversationHandler, filters,
)
from config import (
    BOT_TOKEN, GROUP_ID, CHANNEL_LINK, CHANNEL_ID, REVIEWS_LINK,
    COINS, CURRENCIES, DEFAULT_CURRENCY, COMMISSION_PERCENT, MIN_AMOUNT_USD,
    BANNERS_RU, BANNERS_UA, TEXTS,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SELECT_LANG, CHECK_SUB, MAIN, SELECT_COIN, ENTER_AMOUNT, ENTER_WALLET = range(6)
USERS_FILE = "users.json"

BINANCE_PAIRS = {
    "bitcoin":          "BTCUSDT",
    "the-open-network": "TONUSDT",
    "tether":           None,
    "ethereum":         "ETHUSDT",
    "ripple":           "XRPUSDT",
    "binancecoin":      "BNBUSDT",
    "solana":           "SOLUSDT",
    "tron":             "TRXUSDT",
    "dogecoin":         "DOGEUSDT",
}

FIAT_PAIRS = {
    "uah": "USDTUAH",
    "rub": "USDTRUB",
}


# ──────────────────────────────────────────────
# Пользователи
# ──────────────────────────────────────────────
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def get_user(tg_id):
    users = load_users()
    uid = str(tg_id)
    if uid not in users:
        existing = {u["bot_id"] for u in users.values()}
        while True:
            bot_id = str(random.randint(10000000, 99999999))
            if bot_id not in existing:
                break
        users[uid] = {"bot_id": bot_id, "lang": None, "currency": DEFAULT_CURRENCY}
        save_users(users)
    return users[uid]

def update_user(tg_id, **kwargs):
    users = load_users()
    uid = str(tg_id)
    if uid not in users:
        get_user(tg_id)
        users = load_users()
    users[uid].update(kwargs)
    save_users(users)


# ──────────────────────────────────────────────
# Хелперы
# ──────────────────────────────────────────────
def t(lang, key):
    return TEXTS.get(lang, TEXTS["ru"]).get(key, "")

def get_lang(context):
    return context.user_data.get("lang", "ru")

def get_currency(context):
    return context.user_data.get("currency", DEFAULT_CURRENCY)

def cur_symbol(currency):
    return CURRENCIES[currency]["symbol"]

def get_banner(lang, key):
    if lang == "ua":
        return BANNERS_UA.get(key)
    return BANNERS_RU.get(key)

def get_usdt_to_fiat(currency):
    if currency == "usd":
        return 1.0
    pair = FIAT_PAIRS.get(currency)
    if pair:
        try:
            r = requests.get("https://api.binance.com/api/v3/ticker/price",
                             params={"symbol": pair}, timeout=5)
            if r.status_code == 200:
                return float(r.json()["price"])
        except Exception:
            pass
    return {"uah": 41.5, "rub": 90.0}.get(currency, 1.0)

def get_all_prices(currency):
    try:
        r = requests.get("https://api.binance.com/api/v3/ticker/price", timeout=10)
        r.raise_for_status()
        tickers = {item["symbol"]: float(item["price"]) for item in r.json()}
        fiat = get_usdt_to_fiat(currency)
        result = {}
        for coin_id, pair in BINANCE_PAIRS.items():
            if pair is None:
                result[coin_id] = {"price_usd": 1.0, "price_cur": fiat}
            elif pair in tickers:
                usd = tickers[pair]
                result[coin_id] = {"price_usd": usd, "price_cur": usd * fiat}
        return result
    except Exception as e:
        logger.error(f"Binance error: {e}")
        return {}

def get_price(coin_id, currency):
    try:
        pair = BINANCE_PAIRS.get(coin_id)
        fiat = get_usdt_to_fiat(currency)
        if pair is None:
            return fiat, 1.0
        r = requests.get("https://api.binance.com/api/v3/ticker/price",
                         params={"symbol": pair}, timeout=5)
        r.raise_for_status()
        usd = float(r.json()["price"])
        return usd * fiat, usd
    except Exception as e:
        logger.error(f"Binance error: {e}")
        return None, None

async def check_subscription(bot, user_id):
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        return member.status not in ("left", "kicked")
    except Exception as e:
        logger.error(f"Sub check error: {e}")
        return False

async def send_section(query, banner_id, text, keyboard):
    chat = query.message.chat
    try:
        await query.message.delete()
    except Exception:
        pass
    if banner_id:
        try:
            await chat.send_photo(
                photo=banner_id, caption=text,
                reply_markup=keyboard, parse_mode="Markdown",
            )
            return
        except Exception as e:
            logger.error(f"send_section photo error: {e}")
    await chat.send_message(
        text, reply_markup=keyboard, parse_mode="Markdown",
    )

async def send_colored_menu(chat_id, text, lang):
    payload = {
        "chat_id": chat_id,
        "parse_mode": "Markdown",
        "reply_markup": {
            "inline_keyboard": [
                [{"text": t(lang, "btn_exchange"), "callback_data": "menu_exchange", "style": "primary"}],
                [
                    {"text": t(lang, "btn_profile"), "callback_data": "menu_profile", "style": "success"},
                    {"text": t(lang, "btn_reviews"),  "callback_data": "menu_reviews",  "style": "success"},
                ],
                [{"text": t(lang, "btn_rates"), "callback_data": "menu_rates", "style": "primary"}],
                [
                    {"text": t(lang, "btn_about"),   "callback_data": "menu_about",   "style": "danger"},
                    {"text": t(lang, "btn_support"), "callback_data": "menu_support", "style": "danger"},
                ],
            ]
        }
    }
    import json as _json
    banner = get_banner(lang, "main")
    reply_markup_str = _json.dumps(payload["reply_markup"])

    logger.info(f"send_colored_menu: banner={banner[:20] if banner else None}, chat_id={chat_id}")
    if banner:
        try:
            r = requests.post(
                f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto",
                data={
                    "chat_id": str(chat_id),
                    "photo": banner,
                    "caption": text,
                    "parse_mode": "Markdown",
                    "reply_markup": reply_markup_str,
                },
                timeout=10
            )
            logger.info(f"sendPhoto response: {r.status_code} | {r.text[:300]}")
            if r.ok:
                return True
            logger.error(f"sendPhoto failed: {r.text}")
        except Exception as e:
            logger.error(f"sendPhoto exception: {e}")

    # Fallback
    try:
        r = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            data={
                "chat_id": str(chat_id),
                "text": text,
                "parse_mode": "Markdown",
                "reply_markup": reply_markup_str,
            },
            timeout=10
        )
        logger.info(f"sendMessage response: {r.status_code}")
        return r.ok
    except Exception as e:
        logger.error(f"sendMessage exception: {e}")
        return False


# ──────────────────────────────────────────────
# Клавиатуры
# ──────────────────────────────────────────────
def lang_keyboard():
    return InlineKeyboardMarkup([[
        InlineKeyboardButton("🇷🇺 Русский",    callback_data="lang_ru"),
        InlineKeyboardButton("🇺🇦 Українська", callback_data="lang_ua"),
    ]])

def subscribe_keyboard(lang):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(t(lang, "subscribe_btn"), url=CHANNEL_LINK)],
        [InlineKeyboardButton(t(lang, "check_btn"),     callback_data="check_sub")],
    ])

def back_keyboard(lang):
    return InlineKeyboardMarkup([[InlineKeyboardButton(t(lang, "back"), callback_data="back_main")]])

def coins_keyboard(lang):
    symbols = list(COINS.keys())
    rows = []
    i = 0
    for count in [2, 1, 2, 1, 2, 1]:
        row = []
        for _ in range(count):
            if i >= len(symbols):
                break
            s = symbols[i]
            # Короткое имя для кнопки
            name = COINS[s]["name"]
            row.append(InlineKeyboardButton(f"🔹 {name.split(' ', 1)[1]}", callback_data=f"coin_{s}"))
            i += 1
        if row:
            rows.append(row)
        if i >= len(symbols):
            break
    rows.append([InlineKeyboardButton(t(lang, "back"), callback_data="back_main")])
    return InlineKeyboardMarkup(rows)

def profile_keyboard(lang):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(t(lang, "btn_change_lang"),     callback_data="profile_lang")],
        [InlineKeyboardButton(t(lang, "btn_change_currency"), callback_data="profile_currency")],
        [InlineKeyboardButton(t(lang, "back"), callback_data="back_main")],
    ])

def currency_keyboard(lang):
    rows = []
    for cur_key, cur_data in CURRENCIES.items():
        name = cur_data[f"name_{lang}"]
        rows.append([InlineKeyboardButton(name, callback_data=f"setcur_{cur_key}")])
    rows.append([InlineKeyboardButton(t(lang, "back"), callback_data="menu_profile")])
    return InlineKeyboardMarkup(rows)

def back_to_exchange_keyboard(lang):
    return InlineKeyboardMarkup([[InlineKeyboardButton(t(lang, "back"), callback_data="back_exchange")]])


# ──────────────────────────────────────────────
# /start
# ──────────────────────────────────────────────
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    ud = get_user(user.id)
    context.user_data["lang"]     = ud.get("lang")
    context.user_data["currency"] = ud.get("currency", DEFAULT_CURRENCY)
    context.user_data["bot_id"]   = ud.get("bot_id")

    if not context.user_data["lang"]:
        await update.message.reply_text(
            TEXTS["ru"]["choose_lang"],
            reply_markup=lang_keyboard(), parse_mode="Markdown",
        )
        return SELECT_LANG

    subscribed = await check_subscription(context.bot, user.id)
    if not subscribed:
        lang = context.user_data["lang"]
        await update.message.reply_text(
            t(lang, "subscribe"),
            reply_markup=subscribe_keyboard(lang), parse_mode="Markdown",
        )
        return CHECK_SUB

    lang = context.user_data["lang"]
    await send_colored_menu(update.effective_chat.id, t(lang, "welcome"), lang)
    return MAIN


# ──────────────────────────────────────────────
# Выбор языка
# ──────────────────────────────────────────────
async def select_language(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    lang = query.data.replace("lang_", "")
    context.user_data["lang"] = lang
    update_user(update.effective_user.id, lang=lang)

    # Если пришли из профиля — возвращаем в профиль
    if context.user_data.get("from_profile"):
        context.user_data["from_profile"] = False
        await query.answer(t(lang, "lang_set"), show_alert=True)
        ud = get_user(update.effective_user.id)
        lang_name = "🇷🇺 Русский" if lang == "ru" else "🇺🇦 Українська"
        currency = context.user_data.get("currency", DEFAULT_CURRENCY)
        cur_name = CURRENCIES[currency][f"name_{lang}"]
        text = t(lang, "profile_text").format(
            user_id=ud["bot_id"], lang=lang_name, currency=cur_name,
        )
        banner = get_banner(lang, "profile")
        try:
            await query.message.delete()
        except Exception:
            pass
        banner = get_banner(lang, "profile")
        if banner:
            try:
                await query.message.chat.send_photo(
                    photo=banner, caption=text,
                    reply_markup=profile_keyboard(lang), parse_mode="Markdown",
                )
                return MAIN
            except Exception:
                pass
        await query.message.chat.send_message(
            text, reply_markup=profile_keyboard(lang), parse_mode="Markdown",
        )
        return MAIN

    subscribed = await check_subscription(context.bot, update.effective_user.id)
    if not subscribed:
        await query.answer()
        await query.edit_message_text(
            t(lang, "subscribe"),
            reply_markup=subscribe_keyboard(lang), parse_mode="Markdown",
        )
        return CHECK_SUB

    await query.answer()
    try:
        await query.message.delete()
    except Exception:
        pass
    await send_colored_menu(query.message.chat.id, t(lang, "welcome"), lang)
    return MAIN


# ──────────────────────────────────────────────
# Проверка подписки
# ──────────────────────────────────────────────
async def check_sub_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    lang = get_lang(context)
    subscribed = await check_subscription(context.bot, update.effective_user.id)
    if not subscribed:
        await query.answer(t(lang, "not_subscribed"), show_alert=True)
        return CHECK_SUB
    await query.answer()
    try:
        await query.message.delete()
    except Exception:
        pass
    await send_colored_menu(query.message.chat.id, t(lang, "welcome"), lang)
    return MAIN


# ──────────────────────────────────────────────
# Главное меню
# ──────────────────────────────────────────────
async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    lang = get_lang(context)
    currency = get_currency(context)

    if data == "menu_exchange":
        try:
            await query.message.delete()
        except Exception:
            pass
        banner = get_banner(lang, "exchange")
        if banner:
            try:
                await query.message.chat.send_photo(
                    photo=banner, caption=t(lang, "exchange"),
                    reply_markup=coins_keyboard(lang), parse_mode="Markdown",
                )
                return SELECT_COIN
            except Exception:
                pass
        await query.message.chat.send_message(
            t(lang, "exchange"),
            reply_markup=coins_keyboard(lang),
            parse_mode="Markdown",
        )
        return SELECT_COIN

    elif data == "menu_reviews":
        banner = get_banner(lang, "reviews")
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton(t(lang, "reviews_btn"), url=REVIEWS_LINK)],
            [InlineKeyboardButton(t(lang, "back"), callback_data="back_main")],
        ])
        await send_section(query, banner, t(lang, "reviews"), keyboard)

    elif data == "menu_rates":
        all_prices = get_all_prices(currency)
        text = t(lang, "rates_title")
        for symbol, coin in COINS.items():
            cid = coin["coingecko_id"]
            coin_data = all_prices.get(cid, {})
            price_cur = coin_data.get("price_cur")
            if price_cur:
                text += f"{coin['name']}\n  └ `{price_cur:,.4f} {cur_symbol(currency)}`\n\n"
            else:
                text += f"{coin['name']}: {t(lang, 'rates_unavailable')}\n\n"
        text = text.rstrip("\n") + "\n" + t(lang, "rates_footer")
        await send_section(query, get_banner(lang, "rates"), text, back_keyboard(lang))

    elif data == "menu_about":
        await send_section(query, get_banner(lang, "about"), t(lang, "about"), back_keyboard(lang))

    elif data == "menu_support":
        await send_section(query, get_banner(lang, "support"), t(lang, "support"), back_keyboard(lang))

    elif data == "menu_profile":
        ud = get_user(update.effective_user.id)
        lang_name = "🇷🇺 Русский" if lang == "ru" else "🇺🇦 Українська"
        cur_name = CURRENCIES[currency][f"name_{lang}"]
        text = t(lang, "profile_text").format(
            user_id=ud["bot_id"], lang=lang_name, currency=cur_name,
        )
        await send_section(query, get_banner(lang, "profile"), text, profile_keyboard(lang))

    elif data == "profile_lang":
        context.user_data["from_profile"] = True
        try:
            await query.message.delete()
        except Exception:
            pass
        await query.message.chat.send_message(
            TEXTS["ru"]["choose_lang"],
            reply_markup=lang_keyboard(), parse_mode="Markdown",
        )
        return SELECT_LANG

    elif data == "profile_currency":
        await query.edit_message_caption(
            t(lang, "choose_currency"),
            reply_markup=currency_keyboard(lang),
            parse_mode="Markdown",
        ) if query.message.photo else await query.edit_message_text(
            t(lang, "choose_currency"),
            reply_markup=currency_keyboard(lang),
            parse_mode="Markdown",
        )

    elif data.startswith("setcur_"):
        new_cur = data.replace("setcur_", "")
        context.user_data["currency"] = new_cur
        update_user(update.effective_user.id, currency=new_cur)
        cur_name = CURRENCIES[new_cur][f"name_{lang}"]
        await query.answer(t(lang, "currency_set").format(currency=cur_name), show_alert=True)
        # Возврат в профиль
        ud = get_user(update.effective_user.id)
        lang_name = "🇷🇺 Русский" if lang == "ru" else "🇺🇦 Ританська"
        text = t(lang, "profile_text").format(
            user_id=ud["bot_id"], lang=lang_name, currency=cur_name,
        )
        await send_section(query, get_banner(lang, "profile"), text, profile_keyboard(lang))

    elif data == "back_main":
        try:
            await query.message.delete()
        except Exception:
            pass
        await send_colored_menu(query.message.chat.id, t(lang, "welcome"), lang)

    return MAIN


# ──────────────────────────────────────────────
# Шаг 1: выбор монеты
# ──────────────────────────────────────────────
async def select_coin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    lang = get_lang(context)
    currency = get_currency(context)

    if query.data == "back_main":
        try:
            await query.message.delete()
        except Exception:
            pass
        await send_colored_menu(query.message.chat.id, t(lang, "welcome"), lang)
        return MAIN

    if query.data == "back_exchange":
        try:
            await query.message.delete()
        except Exception:
            pass
        banner = get_banner(lang, "exchange")
        if banner:
            try:
                await query.message.chat.send_photo(
                    photo=banner, caption=t(lang, "exchange"),
                    reply_markup=coins_keyboard(lang), parse_mode="Markdown",
                )
                return SELECT_COIN
            except Exception:
                pass
        await query.message.chat.send_message(
            t(lang, "exchange"),
            reply_markup=coins_keyboard(lang),
            parse_mode="Markdown",
        )
        return SELECT_COIN

    symbol = query.data.replace("coin_", "")
    coin = COINS.get(symbol)
    if not coin:
        return SELECT_COIN

    price_cur, price_usd = get_price(coin["coingecko_id"], currency)
    if not price_cur:
        await query.message.reply_text("⚠️ Не удалось получить курс. Попробуйте позже.")
        return SELECT_COIN

    min_coins = MIN_AMOUNT_USD / price_usd if price_usd else 0
    # Короткий тикер для отображения
    ticker = symbol.upper().replace("_TRC", "").replace("_ERC", "")

    context.user_data.update({
        "symbol": symbol, "ticker": ticker,
        "coin": coin, "price_cur": price_cur,
        "price_usd": price_usd, "min_coins": min_coins,
    })

    try:
        await query.message.delete()
    except Exception:
        pass
    await query.message.chat.send_message(
        t(lang, "enter_amount").format(
            coin_name=coin["name"],
            symbol=ticker,
            price=f"{price_cur:,.4f}",
            cur_symbol=cur_symbol(currency),
            min_usd=MIN_AMOUNT_USD,
            min_coins=f"{min_coins:.6g}",
        ),
        reply_markup=back_to_exchange_keyboard(lang),
        parse_mode="Markdown",
    )
    return ENTER_AMOUNT


# ──────────────────────────────────────────────
# Шаг 2: ввод суммы
# ──────────────────────────────────────────────
async def enter_amount(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = get_lang(context)
    currency = get_currency(context)
    text = update.message.text.strip().replace(",", ".")

    try:
        amount = float(text)
        if amount <= 0:
            raise ValueError
    except ValueError:
        await update.message.reply_text(t(lang, "amount_error"))
        return ENTER_AMOUNT

    coin      = context.user_data["coin"]
    ticker    = context.user_data["ticker"]
    price_cur = context.user_data["price_cur"]
    price_usd = context.user_data["price_usd"]
    min_coins = context.user_data["min_coins"]

    amount_usd = amount * price_usd
    if amount_usd < MIN_AMOUNT_USD:
        await update.message.reply_text(
            t(lang, "min_amount_error").format(
                min_usd=MIN_AMOUNT_USD,
                amount_cur=f"{amount * price_cur:,.4f}",
                cur_symbol=cur_symbol(currency),
                min_coins=f"{min_coins:.6g}",
                symbol=ticker,
            ),
            parse_mode="Markdown",
        )
        return ENTER_AMOUNT

    gross      = amount * price_cur
    commission = gross * COMMISSION_PERCENT / 100
    net        = gross - commission

    context.user_data.update({"amount": amount, "net_cur": net, "gross_cur": gross})

    wallet = coin.get("wallet", "Не указан")

    # Определяем сеть для USDT
    symbol = context.user_data["symbol"]
    network_note = ""
    if symbol == "usdt_trc":
        network_note = "\n_Сеть: TRC20_"
    elif symbol == "usdt_erc":
        network_note = "\n_Сеть: ERC20_"

    await update.message.reply_text(
        t(lang, "order_details").format(
            amount=amount, symbol=ticker,
            price=f"{price_cur:,.4f}",
            cur_symbol=cur_symbol(currency),
            gross=f"{gross:,.2f}",
            commission=COMMISSION_PERCENT,
            comm_val=f"{commission:,.2f}",
            net=f"{net:,.2f}",
        ) + f"\n`{wallet}`{network_note}\n\n" + t(lang, "after_wallet"),
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton(t(lang, "btn_paid"), callback_data="paid")],
            [InlineKeyboardButton(t(lang, "back"),     callback_data="back_exchange")],
        ]),
        parse_mode="Markdown",
    )
    return ENTER_WALLET


# ──────────────────────────────────────────────
# Шаг 3а: «Я оплатил»
# ──────────────────────────────────────────────
async def paid_pressed(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    lang = get_lang(context)

    if query.data == "back_exchange":
        try:
            await query.message.delete()
        except Exception:
            pass
        banner = get_banner(lang, "exchange")
        if banner:
            try:
                await query.message.chat.send_photo(
                    photo=banner, caption=t(lang, "exchange"),
                    reply_markup=coins_keyboard(lang), parse_mode="Markdown",
                )
                return SELECT_COIN
            except Exception:
                pass
        await query.message.chat.send_message(
            t(lang, "exchange"),
            reply_markup=coins_keyboard(lang),
            parse_mode="Markdown",
        )
        return SELECT_COIN

    await query.edit_message_text(
        t(lang, "enter_requisites"), parse_mode="Markdown",
    )
    return ENTER_WALLET


# ──────────────────────────────────────────────
# Шаг 3б: реквизиты
# ──────────────────────────────────────────────
async def receive_wallet(update: Update, context: ContextTypes.DEFAULT_TYPE):
    client_wallet = update.message.text.strip()
    user     = update.effective_user
    lang     = get_lang(context)
    currency = get_currency(context)
    symbol   = context.user_data["symbol"]
    ticker   = context.user_data["ticker"]
    coin     = context.user_data["coin"]
    amount   = context.user_data["amount"]
    net      = context.user_data["net_cur"]
    gross    = context.user_data["gross_cur"]
    ud       = get_user(user.id)

    await update.message.reply_text(
        t(lang, "order_accepted"),
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton(t(lang, "main_menu"), callback_data="back_main")],
        ]),
        parse_mode="Markdown",
    )

    # Сеть для USDT
    network = ""
    if symbol == "usdt_trc":
        network = " (TRC20)"
    elif symbol == "usdt_erc":
        network = " (ERC20)"

    group_text = (
        f"🔔 *Новая заявка на обмен!*\n\n"
        f"👤 Клиент: [{user.full_name}](tg://user?id={user.id})\n"
        f"💱 Монета: *{coin['name']}{network}*\n"
        f"📤 Сумма: `{amount} {ticker}`\n"
        f"💵 Сумма брутто: `{gross:,.2f} {cur_symbol(currency)}`\n"
        f"💰 К выплате: `{net:,.2f} {cur_symbol(currency)}`\n"
        f"💳 Валюта: {currency.upper()}\n"
        f"👛 Реквизиты: `{client_wallet}`"
    )

    keyboard = InlineKeyboardMarkup([[
        InlineKeyboardButton("✅ Выплачено", callback_data=f"done_{user.id}_{net:.2f}_{currency}"),
        InlineKeyboardButton("❌ Отклонить", callback_data=f"reject_{user.id}"),
    ]])

    try:
        await context.bot.send_message(
            chat_id=GROUP_ID, text=group_text,
            parse_mode="Markdown", reply_markup=keyboard,
        )
    except Exception as e:
        logger.error(f"Group send error: {e}")
        await update.message.reply_text(f"⚠️ DEBUG: `{e}`", parse_mode="Markdown")

    return MAIN


# ──────────────────────────────────────────────
# Кнопки в группе
# ──────────────────────────────────────────────
async def group_action(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data.startswith("done_"):
        parts      = data.split("_", 3)
        user_id    = int(parts[1])
        amount_str = parts[2]
        currency   = parts[3] if len(parts) > 3 else "usd"
        sym        = cur_symbol(currency)
        ud         = get_user(user_id)
        lang       = ud.get("lang", "ru")
        try:
            await context.bot.send_message(
                chat_id=user_id,
                text=t(lang, "order_confirmed").format(amount=amount_str, cur_symbol=sym),
                parse_mode="Markdown",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton(t(lang, "main_menu"), callback_data="back_main")],
                ]),
            )
        except Exception as e:
            logger.error(f"Client notify error: {e}")
        await query.edit_message_text(
            query.message.text + f"\n\n✅ *Выплачено {amount_str} {sym}*",
            parse_mode="Markdown",
        )

    elif data.startswith("reject_"):
        user_id = int(data.split("_", 1)[1])
        ud      = get_user(user_id)
        lang    = ud.get("lang", "ru")
        try:
            await context.bot.send_message(
                chat_id=user_id,
                text=t(lang, "order_rejected"),
                parse_mode="Markdown",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton(t(lang, "main_menu"), callback_data="back_main")],
                ]),
            )
        except Exception as e:
            logger.error(f"Client notify error: {e}")
        await query.edit_message_text(
            query.message.text + "\n\n❌ *Отклонено*",
            parse_mode="Markdown",
        )


# ──────────────────────────────────────────────
# Отмена
# ──────────────────────────────────────────────
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = get_lang(context)
    await update.message.reply_text(t(lang, "cancel"))
    await send_colored_menu(update.effective_chat.id, t(lang, "welcome"), lang)
    return MAIN


# ──────────────────────────────────────────────
# Запуск
# ──────────────────────────────────────────────
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            SELECT_LANG: [
                CallbackQueryHandler(select_language, pattern="^lang_"),
            ],
            CHECK_SUB: [
                CallbackQueryHandler(check_sub_handler, pattern="^check_sub$"),
            ],
            MAIN: [
                CallbackQueryHandler(menu_handler, pattern="^menu_|^back_main$|^profile_|^setcur_"),
                CallbackQueryHandler(select_language, pattern="^lang_"),
            ],
            SELECT_COIN: [
                CallbackQueryHandler(select_coin, pattern="^coin_|^back_"),
            ],
            ENTER_AMOUNT: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, enter_amount),
                CallbackQueryHandler(select_coin, pattern="^back_exchange$"),
            ],
            ENTER_WALLET: [
                CallbackQueryHandler(paid_pressed, pattern="^paid$|^back_exchange$"),
                MessageHandler(filters.TEXT & ~filters.COMMAND, receive_wallet),
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
        per_message=False,
    )

    app.add_handler(conv)
    app.add_handler(CallbackQueryHandler(group_action, pattern="^done_|^reject_"))


    # Глобальный обработчик back_main (для сообщений вне ConversationHandler)
    async def global_back_main(update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        lang = get_lang(context)
        if not lang:
            ud = get_user(update.effective_user.id)
            lang = ud.get("lang", "ru")
            context.user_data["lang"] = lang
            context.user_data["currency"] = ud.get("currency", DEFAULT_CURRENCY)
        try:
            await query.message.delete()
        except Exception:
            pass
        await send_colored_menu(query.message.chat.id, t(lang, "welcome"), lang)

    app.add_handler(CallbackQueryHandler(global_back_main, pattern="^back_main$"))


    logger.info(f"✅ Бот запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
