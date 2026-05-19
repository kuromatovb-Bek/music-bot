import telebot
from telebot.types import (
    InlineKeyboardMarkup, InlineKeyboardButton,
    ReplyKeyboardMarkup, KeyboardButton
)
import yt_dlp
import os
import tempfile
from datetime import datetime

BOT_TOKEN = "8857730167:AAE5NHB8o3cEEYQ0WGSdir5ptHov7ET3SbY"

bot = telebot.TeleBot(BOT_TOKEN)

TEXTS = {
    "uz": {
        "welcome_choose_lang": "🌐 Tilni tanlang:",
        "welcome": "👋 Salom, <b>{name}</b>!\n\n🎵 <b>Music Bot</b>ga xush kelibsiz!\n\n🔍 Qo'shiq nomi yozing\n🎬 Video havola yuboring\n\n📌 Komandalar:\n🔥 /top — Trend qo'shiqlar\n❤️ /favorites — Sevimlilar\n🕐 /history — Oxirgi qidiruvlar\n🌐 /lang — Tilni o'zgartirish",
        "searching": "🔍 Qidirilmoqda: <b>{query}</b>...",
        "not_found": "❌ Hech narsa topilmadi.",
        "downloading": "⏳ Yuklanmoqda: <b>{title}</b>...",
        "sending": "📤 Yuborilmoqda...",
        "too_large": "⚠️ Fayl 50MB dan katta.",
        "error": "❌ Xato: {err}",
        "video_downloading": "⏳ Video yuklanmoqda...",
        "top_title": "🔥 <b>Bugungi Top Qo'shiqlar</b>\n\n",
        "fav_added": "❤️ Sevimlilarga qo'shildi!",
        "fav_already": "✅ Allaqachon bor!",
        "fav_empty": "😔 Sevimlilar ro'yxati bo'sh.",
        "fav_title": "❤️ <b>Sevimli Qo'shiqlar</b>\n\n",
        "history_empty": "📭 Qidiruv tarixi yo'q.",
        "history_title": "🕐 <b>Oxirgi Qidiruvlar</b>\n\n",
        "btn_favorites": "❤️ Sevimlilarga",
        "no_results_session": "❌ Avval qidiring.",
        "unknown": "🤔 Qo'shiq nomini yozing yoki /help",
    },
    "ru": {
        "welcome_choose_lang": "🌐 Выберите язык:",
        "welcome": "👋 Привет, <b>{name}</b>!\n\n🎵 Добро пожаловать в <b>Music Bot</b>!\n\n🔍 Напишите название песни\n🎬 Отправьте ссылку на видео\n\n📌 Команды:\n🔥 /top — Тренды\n❤️ /favorites — Избранное\n🕐 /history — История\n🌐 /lang — Сменить язык",
        "searching": "🔍 Поиск: <b>{query}</b>...",
        "not_found": "❌ Ничего не найдено.",
        "downloading": "⏳ Загрузка: <b>{title}</b>...",
        "sending": "📤 Отправка...",
        "too_large": "⚠️ Файл больше 50МБ.",
        "error": "❌ Ошибка: {err}",
        "video_downloading": "⏳ Загрузка видео...",
        "top_title": "🔥 <b>Топ Песни Сегодня</b>\n\n",
        "fav_added": "❤️ Добавлено в избранное!",
        "fav_already": "✅ Уже есть!",
        "fav_empty": "😔 Избранное пусто.",
        "fav_title": "❤️ <b>Избранные Песни</b>\n\n",
        "history_empty": "📭 История пуста.",
        "history_title": "🕐 <b>История Поиска</b>\n\n",
        "btn_favorites": "❤️ В избранное",
        "no_results_session": "❌ Сначала выполните поиск.",
        "unknown": "🤔 Напишите название песни или /help",
    },
    "tg": {
        "welcome_choose_lang": "🌐 Забонро интихоб кунед:",
        "welcome": "👋 Салом, <b>{name}</b>!\n\n🎵 Хуш омадед ба <b>Music Bot</b>!\n\n🔍 Номи суруд нависед\n🎬 Линки видео бифиристед\n\n📌 Фармонҳо:\n🔥 /top — Трендҳо\n❤️ /favorites — Дӯстдоштаҳо\n🕐 /history — Таърих\n🌐 /lang — Забон",
        "searching": "🔍 Ҷустуҷӯ: <b>{query}</b>...",
        "not_found": "❌ Чизе ёфт нашуд.",
        "downloading": "⏳ Бор карда мешавад: <b>{title}</b>...",
        "sending": "📤 Фиристода мешавад...",
        "too_large": "⚠️ Файл аз 50МБ калон аст.",
        "error": "❌ Хато: {err}",
        "video_downloading": "⏳ Видео бор карда мешавад...",
        "top_title": "🔥 <b>Суруди Маъруф</b>\n\n",
        "fav_added": "❤️ Илова шуд!",
        "fav_already": "✅ Аллакай мавҷуд!",
        "fav_empty": "😔 Рӯйхат холист.",
        "fav_title": "❤️ <b>Суруди Дӯстдошта</b>\n\n",
        "history_empty": "📭 Таърих холист.",
        "history_title": "🕐 <b>Таърихи Ҷустуҷӯ</b>\n\n",
        "btn_favorites": "❤️ Ба дӯстдоштаҳо",
        "no_results_session": "❌ Аввал ҷустуҷӯ кунед.",
        "unknown": "🤔 Номи суруд нависед ё /help",
    },
    "en": {
        "welcome_choose_lang": "🌐 Choose language:",
        "welcome": "👋 Hello, <b>{name}</b>!\n\n🎵 Welcome to <b>Music Bot</b>!\n\n🔍 Type a song name\n🎬 Send a video link\n\n📌 Commands:\n🔥 /top — Trending\n❤️ /favorites — Favorites\n🕐 /history — History\n🌐 /lang — Language",
        "searching": "🔍 Searching: <b>{query}</b>...",
        "not_found": "❌ Nothing found.",
        "downloading": "⏳ Downloading: <b>{title}</b>...",
        "sending": "📤 Sending...",
        "too_large": "⚠️ File is larger than 50MB.",
        "error": "❌ Error: {err}",
        "video_downloading": "⏳ Downloading video...",
        "top_title": "🔥 <b>Today's Top Songs</b>\n\n",
        "fav_added": "❤️ Added to favorites!",
        "fav_already": "✅ Already saved!",
        "fav_empty": "😔 Favorites list is empty.",
        "fav_title": "❤️ <b>Favorite Songs</b>\n\n",
        "history_empty": "📭 No search history.",
        "history_title": "🕐 <b>Recent Searches</b>\n\n",
        "btn_favorites": "❤️ Add to favorites",
        "no_results_session": "❌ Please search first.",
        "unknown": "🤔 Type a song name or /help",
    },
}

TOP_SONGS = {
    "uz": [
        "Shoxruxbek Ergashev - Charchadim ona",
        "Ulug'bek Rahmatullayev - Sevaman",
        "Dilnoza Yusupova - Yoningdaman",
        "Jahongir Otajonov - Onam",
        "Ziyoda - Ko'zlaringda",
        "Mansur - Qaytaman",
        "Bahrom Nazarov - Sog'indim",
        "Shodmon Hamza - Hayot",
        "Muazzam Ali - Ayriliq",
        "Feruza Jumaniyozova - Yuragim",
    ],
    "ru": [
        "Артём Качер — Рыбачка",
        "Niletto — Красивая",
        "JONY — Комета",
        "Miyagi — Рапапам",
        "OG Buda — Малиновый",
        "Скриптонит — Зарядка",
        "MORGENSHTERN — Cadillac",
        "Элджей — Розовое вино",
        "INSTASAMKA — За деньги да",
        "RSAC — На Гелике",
    ],
    "tg": [
        "Abror Zufarov - Dildora",
        "Manija - Warrior",
        "Firuz Nazarov - Zindagi",
        "Shabnam Surayo - Dilbar",
        "Daleram - Nazanin",
        "Vohid Abdullayev - Dar Dilam",
        "Zafar - Yori Man",
        "Avaz Oxun - Bahor",
        "Jahongir - Modari",
        "Sitorai Tojikiston - Ishq",
    ],
    "en": [
        "The Weeknd - Blinding Lights",
        "Harry Styles - As It Was",
        "Dua Lipa - Levitating",
        "Ed Sheeran - Shape of You",
        "Billie Eilish - bad guy",
        "Ariana Grande - 7 rings",
        "Post Malone - Sunflower",
        "Drake - God's Plan",
        "Taylor Swift - Shake It Off",
        "Justin Bieber - Peaches",
    ],
}

user_data = {}

def get_user(chat_id):
    if chat_id not in user_data:
        user_data[chat_id] = {
            "lang": None,
            "search_results": [],
            "last_query": "",
            "history": [],
            "favorites": [],
            "top_songs": [],
            "pending_fav": {},
        }
    return user_data[chat_id]

def t(chat_id, key, **kwargs):
    lang = get_user(chat_id).get("lang") or "uz"
    text = TEXTS.get(lang, TEXTS["uz"]).get(key, key)
    if kwargs:
        text = text.format(**kwargs)
    return text

def format_duration(seconds):
    if not seconds:
        return "?:??"
    mins, secs = divmod(int(seconds), 60)
    return f"{mins}:{secs:02d}"

# ✅ YouTube bot detection bypass
YDL_COMMON = {
    "extractor_args": {
        "youtube": {
            "player_client": ["ios", "web"],
        }
    },
    "http_headers": {
        "User-Agent": (
            "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) "
            "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 "
            "Mobile/15E148 Safari/604.1"
        ),
    },
}

def search_music(query, count=10):
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "extract_flat": True,
        **YDL_COMMON,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch{count}:{query}", download=False)
        results = []
        for entry in info.get("entries", []):
            vid_id = entry.get("id", "")
            results.append({
                "title": entry.get("title", "Nomsiz"),
                "url": f"https://www.youtube.com/watch?v={vid_id}",
                "duration": entry.get("duration", 0),
            })
        return results

def download_audio(url, tmpdir):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(tmpdir, "music.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        **YDL_COMMON,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get("title", "Music")
        duration = info.get("duration", 0)
        for f in os.listdir(tmpdir):
            full_path = os.path.join(tmpdir, f)
            if os.path.isfile(full_path):
                return full_path, title, duration
    return None, None, 0

def build_results_text(chat_id, results, query):
    lines = [f"🎵 <b>{query}</b>\n"]
    for i, r in enumerate(results, 1):
        dur = format_duration(r["duration"])
        title = r["title"][:55]
        lines.append(f"<b>{i}.</b> <i>{title}</i>  <b>{dur}</b>")
    return "\n".join(lines)

def build_number_keyboard():
    markup = InlineKeyboardMarkup(row_width=5)
    row1 = [InlineKeyboardButton(str(i), callback_data=f"pick_{i}") for i in range(1, 6)]
    row2 = [InlineKeyboardButton(str(i), callback_data=f"pick_{i}") for i in range(6, 11)]
    markup.add(*row1)
    markup.add(*row2)
    return markup

def lang_keyboard():
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("🇺🇿 O'zbek", callback_data="lang_uz"),
        InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru"),
        InlineKeyboardButton("🇹🇯 Тоҷикӣ", callback_data="lang_tg"),
        InlineKeyboardButton("🇬🇧 English", callback_data="lang_en"),
    )
    return markup

@bot.message_handler(commands=["start"])
def cmd_start(message):
    chat_id = message.chat.id
    get_user(chat_id)["lang"] = None
    bot.send_message(
        chat_id,
        "🌐 <b>Tilni tanlang / Выберите язык / Забонро интихоб кунед / Choose language:</b>",
        parse_mode="HTML",
        reply_markup=lang_keyboard()
    )

@bot.message_handler(commands=["lang"])
def cmd_lang(message):
    chat_id = message.chat.id
    bot.send_message(
        chat_id,
        "🌐 <b>Tilni tanlang / Выберите язык / Забонро интихоб кунед / Choose language:</b>",
        parse_mode="HTML",
        reply_markup=lang_keyboard()
    )

@bot.message_handler(commands=["top"])
def cmd_top(message):
    chat_id = message.chat.id
    lang = get_user(chat_id).get("lang") or "uz"
    songs = TOP_SONGS.get(lang, TOP_SONGS["uz"])
    get_user(chat_id)["top_songs"] = songs
    text = t(chat_id, "top_title")
    for i, song in enumerate(songs, 1):
        text += f"<b>{i}.</b> {song}\n"
    markup = InlineKeyboardMarkup(row_width=5)
    row1 = [InlineKeyboardButton(f"▶️{i}", callback_data=f"top_{i-1}") for i in range(1, 6)]
    row2 = [InlineKeyboardButton(f"▶️{i}", callback_data=f"top_{i-1}") for i in range(6, 11)]
    markup.add(*row1)
    markup.add(*row2)
    bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=markup)

@bot.message_handler(commands=["favorites"])
def cmd_favorites(message):
    chat_id = message.chat.id
    favs = get_user(chat_id).get("favorites", [])
    if not favs:
        bot.send_message(chat_id, t(chat_id, "fav_empty"), parse_mode="HTML")
        return
    text = t(chat_id, "fav_title")
    markup = InlineKeyboardMarkup(row_width=1)
    for i, fav in enumerate(favs[-10:], 1):
        title = fav["title"][:45]
        text += f"<b>{i}.</b> {title}\n"
        markup.add(InlineKeyboardButton(f"▶️ {title[:35]}", callback_data=f"fav_{i-1}"))
    bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=markup)

@bot.message_handler(commands=["history"])
def cmd_history(message):
    chat_id = message.chat.id
    history = get_user(chat_id).get("history", [])
    if not history:
        bot.send_message(chat_id, t(chat_id, "history_empty"), parse_mode="HTML")
        return
    text = t(chat_id, "history_title")
    markup = InlineKeyboardMarkup(row_width=1)
    for query in reversed(history[-10:]):
        text += f"🔍 {query}\n"
        markup.add(InlineKeyboardButton(f"🔄 {query[:40]}", callback_data=f"redo_{query[:50]}"))
    bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=markup)

@bot.message_handler(commands=["help"])
def cmd_help(message):
    chat_id = message.chat.id
    lang = get_user(chat_id).get("lang") or "uz"
    help_texts = {
        "uz": "📖 <b>Yordam</b>\n\n🔍 Qo'shiq nomi yozing\n🎬 YouTube/Instagram/TikTok havolasi yuboring\n\n/top — Trendlar\n/favorites — Sevimlilar\n/history — Tarix\n/lang — Til",
        "ru": "📖 <b>Помощь</b>\n\n🔍 Напишите название песни\n🎬 Отправьте ссылку YouTube/Instagram/TikTok\n\n/top — Тренды\n/favorites — Избранное\n/history — История\n/lang — Язык",
        "tg": "📖 <b>Ёрӣ</b>\n\n🔍 Номи суруд нависед\n🎬 Линки YouTube/Instagram/TikTok\n\n/top — Трендҳо\n/favorites — Дӯстдоштаҳо\n/history — Таърих\n/lang — Забон",
        "en": "📖 <b>Help</b>\n\n🔍 Type a song name\n🎬 Send YouTube/Instagram/TikTok link\n\n/top — Trending\n/favorites — Favorites\n/history — History\n/lang — Language",
    }
    bot.send_message(chat_id, help_texts.get(lang, help_texts["uz"]), parse_mode="HTML")

@bot.callback_query_handler(func=lambda c: c.data.startswith("lang_"))
def cb_lang(call):
    chat_id = call.message.chat.id
    lang = call.data.split("_")[1]
    get_user(chat_id)["lang"] = lang
    bot.answer_callback_query(call.id, "✅")
    bot.delete_message(chat_id, call.message.message_id)
    name = call.from_user.first_name or "Friend"
    bot.send_message(chat_id, t(chat_id, "welcome").format(name=name), parse_mode="HTML")

@bot.callback_query_handler(func=lambda c: c.data.startswith("pick_"))
def cb_pick(call):
    chat_id = call.message.chat.id
    index = int(call.data.split("_")[1]) - 1
    results = get_user(chat_id).get("search_results", [])
    if not results or index >= len(results):
        bot.answer_callback_query(call.id, t(chat_id, "no_results_session"))
        return
    chosen = results[index]
    bot.answer_callback_query(call.id, "⏳")
    bot.edit_message_reply_markup(chat_id, call.message.message_id, reply_markup=None)
    _download_and_send_audio(chat_id, chosen["url"], chosen["title"])

@bot.callback_query_handler(func=lambda c: c.data.startswith("top_"))
def cb_top(call):
    chat_id = call.message.chat.id
    index = int(call.data.split("_")[1])
    songs = get_user(chat_id).get("top_songs", [])
    if not songs or index >= len(songs):
        bot.answer_callback_query(call.id, "❌")
        return
    query = songs[index]
    bot.answer_callback_query(call.id, "🔍")
    status = bot.send_message(chat_id, t(chat_id, "searching", query=query), parse_mode="HTML")
    try:
        results = search_music(query, count=1)
        if results:
            bot.delete_message(chat_id, status.message_id)
            _download_and_send_audio(chat_id, results[0]["url"], results[0]["title"])
        else:
            bot.edit_message_text(t(chat_id, "not_found"), chat_id, status.message_id)
    except Exception as e:
        bot.edit_message_text(t(chat_id, "error", err=str(e)[:200]), chat_id, status.message_id)

@bot.callback_query_handler(func=lambda c: c.data.startswith("fav_"))
def cb_fav(call):
    chat_id = call.message.chat.id
    index = int(call.data.split("_")[1])
    favs = get_user(chat_id).get("favorites", [])
    recent = favs[-10:]
    if index >= len(recent):
        bot.answer_callback_query(call.id, "❌")
        return
    chosen = recent[index]
    bot.answer_callback_query(call.id, "⏳")
    _download_and_send_audio(chat_id, chosen["url"], chosen["title"])

@bot.callback_query_handler(func=lambda c: c.data.startswith("redo_"))
def cb_redo(call):
    chat_id = call.message.chat.id
    query = call.data[5:]
    bot.answer_callback_query(call.id, "🔍")
    _do_search(chat_id, query)

@bot.callback_query_handler(func=lambda c: c.data.startswith("addfav_"))
def cb_add_fav(call):
    chat_id = call.message.chat.id
    key = call.data[7:]
    ud = get_user(chat_id)
    pending = ud.get("pending_fav", {})
    fav_data = pending.get(key)
    if not fav_data:
        bot.answer_callback_query(call.id, "❌")
        return
    favs = ud.setdefault("favorites", [])
    if not any(f["url"] == fav_data["url"] for f in favs):
        favs.append({**fav_data, "added": str(datetime.now())})
        bot.answer_callback_query(call.id, t(chat_id, "fav_added"))
    else:
        bot.answer_callback_query(call.id, t(chat_id, "fav_already"))
    bot.edit_message_reply_markup(chat_id, call.message.message_id, reply_markup=None)

@bot.message_handler(func=lambda m: m.text and any(x in m.text for x in [
    "youtube.com", "youtu.be", "instagram.com", "tiktok.com"
]))
def handle_video_link(message):
    chat_id = message.chat.id
    url = message.text.strip()
    status_msg = bot.send_message(chat_id, t(chat_id, "video_downloading"), parse_mode="HTML")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            ydl_opts = {
                "format": "best[ext=mp4]/best",
                "outtmpl": os.path.join(tmpdir, "video.%(ext)s"),
                "noplaylist": True,
                "quiet": True,
                **YDL_COMMON,
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get("title", "Video")
            video_file = next(
                (os.path.join(tmpdir, f) for f in os.listdir(tmpdir)
                 if os.path.isfile(os.path.join(tmpdir, f))), None
            )
            if not video_file:
                bot.edit_message_text(t(chat_id, "not_found"), chat_id, status_msg.message_id)
                return
            if os.path.getsize(video_file) > 50 * 1024 * 1024:
                bot.edit_message_text(t(chat_id, "too_large"), chat_id, status_msg.message_id)
                return
            bot.edit_message_text(t(chat_id, "sending"), chat_id, status_msg.message_id)
            with open(video_file, "rb") as vf:
                bot.send_video(chat_id, vf, caption=f"🎬 {title}",
                               supports_streaming=True, timeout=120)
            bot.delete_message(chat_id, status_msg.message_id)
    except Exception as e:
        bot.edit_message_text(t(chat_id, "error", err=str(e)[:200]), chat_id, status_msg.message_id)

@bot.message_handler(func=lambda message: True)
def handle_text(message):
    chat_id = message.chat.id
    if not get_user(chat_id).get("lang"):
        bot.send_message(
            chat_id,
            "🌐 <b>Avval tilni tanlang / Сначала выберите язык:</b>",
            parse_mode="HTML",
            reply_markup=lang_keyboard()
        )
        return
    query = message.text.strip()
    _do_search(chat_id, query)

def _do_search(chat_id, query):
    status_msg = bot.send_message(chat_id, t(chat_id, "searching", query=query), parse_mode="HTML")
    try:
        results = search_music(query, count=10)
        if not results:
            bot.edit_message_text(t(chat_id, "not_found"), chat_id, status_msg.message_id)
            return
        ud = get_user(chat_id)
        ud["search_results"] = results
        ud["last_query"] = query
        history = ud.setdefault("history", [])
        if query not in history:
            history.append(query)
        if len(history) > 30:
            history.pop(0)
        text = build_results_text(chat_id, results, query)
        bot.edit_message_text(text, chat_id, status_msg.message_id,
                              parse_mode="HTML", reply_markup=build_number_keyboard())
    except Exception as e:
        bot.edit_message_text(t(chat_id, "error", err=str(e)[:200]), chat_id, status_msg.message_id)

def _download_and_send_audio(chat_id, url, display_title):
    status_msg = bot.send_message(
        chat_id, t(chat_id, "downloading", title=display_title[:40]), parse_mode="HTML"
    )
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            audio_file, title, duration = download_audio(url, tmpdir)
            if not audio_file:
                bot.edit_message_text(t(chat_id, "not_found"), chat_id, status_msg.message_id)
                return
            if os.path.getsize(audio_file) > 50 * 1024 * 1024:
                bot.edit_message_text(t(chat_id, "too_large"), chat_id, status_msg.message_id)
                return
            dur_str = format_duration(duration)
            bot.edit_message_text(t(chat_id, "sending"), chat_id, status_msg.message_id)
            fav_key = url[-20:]
            get_user(chat_id)["pending_fav"][fav_key] = {"url": url, "title": title}
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(
                t(chat_id, "btn_favorites"),
                callback_data=f"addfav_{fav_key}"
            ))
            with open(audio_file, "rb") as af:
                bot.send_audio(chat_id, af, title=title,
                               caption=f"🎵 {title}\n⏱ {dur_str}",
                               reply_markup=markup, timeout=120)
            bot.delete_message(chat_id, status_msg.message_id)
    except Exception as e:
        bot.edit_message_text(t(chat_id, "error", err=str(e)[:200]), chat_id, status_msg.message_id)

if __name__ == "__main__":
    print("🎵 Music Bot ishga tushdi!")
    bot.infinity_polling()
