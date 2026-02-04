from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import asyncio
import random

API_TOKEN = "8202579706:AAHpuhKx7Hpct_mxo3saMSI0zMRhAM06zoc"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# ================= 📚 QUESTIONS ===============
    
questions = {

                "python": {
            
                    "basic": [
                        {"question": "Pythonni kim yaratgan?", "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"], "answer": "Guido van Rossum"},
                        {"question": "Python qaysi yilda yaratilgan?", "options": ["1991", "1989", "1995", "2000"], "answer": "1991"},
                        {"question": "Python fayl kengaytmasi?", "options": [".py", ".pt", ".java", ".txt"], "answer": ".py"},
                        {"question": "print() funksiyasi nima qiladi?", "options": ["Natija chiqaradi", "O‘chiradi", "Saqlaydi", "O‘qiydi"], "answer": "Natija chiqaradi"},
                        {"question": "Izoh qaysi belgi bilan yoziladi?", "options": ["#", "//", "<!--", "/*"], "answer": "#"},
                        {"question": "List indeksi nimadan boshlanadi?", "options": ["0", "1", "-1", "2"], "answer": "0"},
                        {"question": "Tuple qanday tur?", "options": ["O‘zgarmas", "O‘zgaruvchan", "Float", "None"], "answer": "O‘zgarmas"},
                        {"question": "List qaysi qavs bilan yoziladi?", "options": ["[]", "()", "{}", "<>"], "answer": "[]"},
                        {"question": "Dictionary qaysi qavs bilan yoziladi?", "options": ["{}", "[]", "()", "<>"], "answer": "{}"},
                        {"question": "len() funksiyasi nima qaytaradi?", "options": ["Uzunlik", "Qiymat", "Index", "Type"], "answer": "Uzunlik"},
                        {"question": "int type nima?", "options": ["Butun son", "Haqiqiy son", "Matn", "Boolean"], "answer": "Butun son"},
                        {"question": "float type nima?", "options": ["Haqiqiy son", "Butun son", "String", "Tuple"], "answer": "Haqiqiy son"},
                        {"question": "str type nimani bildiradi?", "options": ["Matn", "Son", "List", "Dict"], "answer": "Matn"},
                        {"question": "Boolean qiymatlar?", "options": ["True va False", "1 va 0", "Yes va No"], "answer": "True va False"},
                        {"question": "input() nima qiladi?", "options": ["Ma’lumot oladi", "Chop etadi", "O‘chiradi"], "answer": "Ma’lumot oladi"},
                        {"question": "if operatori nima qiladi?", "options": ["Shart tekshiradi", "Sikl", "Funksiya"], "answer": "Shart tekshiradi"},
                        {"question": "for nima?", "options": ["Sikl", "Shart", "Funksiya"], "answer": "Sikl"},
                        {"question": "while nima?", "options": ["Sikl", "List", "Tuple"], "answer": "Sikl"},
                        {"question": "type() nima qiladi?", "options": ["Type qaytaradi", "Qiymat", "Index"], "answer": "Type qaytaradi"},
                        {"question": "Python case-sensitive mi?", "options": ["Ha", "Yo‘q"], "answer": "Ha"}
                    ],
            
                    "middle": [
                        {"question": "List comprehension nima?", "options": ["Qisqa list yaratish", "Iterator"], "answer": "Qisqa list yaratish"},
                        {"question": "map() nima qiladi?", "options": ["Funksiya qo‘llaydi", "Sort"], "answer": "Funksiya qo‘llaydi"},
                        {"question": "filter() nima qiladi?", "options": ["Shart bo‘yicha tanlaydi", "Delete"], "answer": "Shart bo‘yicha tanlaydi"},
                        {"question": "zip() nima?", "options": ["Iterator", "List"], "answer": "Iterator"},
                        {"question": "try/except nima uchun?", "options": ["Xatoni ushlash", "Loop"], "answer": "Xatoni ushlash"},
                        {"question": "raise nima qiladi?", "options": ["Exception chiqaradi", "Print"], "answer": "Exception chiqaradi"},
                        {"question": "finally qachon ishlaydi?", "options": ["Har doim", "Faqat errorda"], "answer": "Har doim"},
                        {"question": "assert nima qiladi?", "options": ["Shart tekshiradi", "Print"], "answer": "Shart tekshiradi"},
                        {"question": "append() nima qiladi?", "options": ["Oxiriga qo‘shadi", "O‘chiradi"], "answer": "Oxiriga qo‘shadi"},
                        {"question": "extend() nima qiladi?", "options": ["Bir nechta qo‘shadi", "Bitta"], "answer": "Bir nechta qo‘shadi"},
                        {"question": "pop() nima qiladi?", "options": ["O‘chiradi", "Qo‘shadi"], "answer": "O‘chiradi"},
                        {"question": "remove() nima qiladi?", "options": ["Qiymat bo‘yicha o‘chiradi", "Index"], "answer": "Qiymat bo‘yicha o‘chiradi"},
                        {"question": "keys() nima beradi?", "options": ["Kalitlar", "Qiymatlar"], "answer": "Kalitlar"},
                        {"question": "values() nima beradi?", "options": ["Qiymatlar", "Kalitlar"], "answer": "Qiymatlar"},
                        {"question": "items() nima beradi?", "options": ["(key,value)", "Index"], "answer": "(key,value)"},
                        {"question": "split() nima qiladi?", "options": ["Stringni bo‘ladi", "List"], "answer": "Stringni bo‘ladi"},
                        {"question": "join() nima qiladi?", "options": ["Listni string qiladi", "Stringni list"], "answer": "Listni string qiladi"},
                        {"question": "strip() nima qiladi?", "options": ["Bo‘shliqni olib tashlaydi", "Qo‘shadi"], "answer": "Bo‘shliqni olib tashlaydi"},
                        {"question": "enumerate() nima?", "options": ["Indexli iterator", "List"], "answer": "Indexli iterator"},
                        {"question": "with nima?", "options": ["Context manager", "Loop"], "answer": "Context manager"}
                    ],
            
                    "extreme": [
                        {"question": "Regex moduli?", "options": ["re", "os"], "answer": "re"},
                        {"question": "GIL nimani anglatadi?", "options": ["Global Interpreter Lock", "Garbage"], "answer": "Global Interpreter Lock"},
                        {"question": "Mutable type?", "options": ["list", "tuple"], "answer": "list"},
                        {"question": "Immutable type?", "options": ["tuple", "list"], "answer": "tuple"},
                        {"question": "deepcopy qayerdan?", "options": ["copy", "math"], "answer": "copy"},
                        {"question": "shallow copy nima?", "options": ["Referens nusxa", "To‘liq nusxa"], "answer": "Referens nusxa"},
                        {"question": "async def nima?", "options": ["Async funksiya", "Oddiy"], "answer": "Async funksiya"},
                        {"question": "await nima qiladi?", "options": ["Coroutine kutadi", "Loop"], "answer": "Coroutine kutadi"},
                        {"question": "Coroutine nima?", "options": ["Async task", "Thread"], "answer": "Async task"},
                        {"question": "Thread vs Process?", "options": ["Process mustaqil", "Thread mustaqil"], "answer": "Process mustaqil"},
                        {"question": "eval() nima?", "options": ["Ifodani bajaradi", "O‘chiradi"], "answer": "Ifodani bajaradi"},
                        {"question": "exec() nima?", "options": ["Kod bajaradi", "Kod o‘qiydi"], "answer": "Kod bajaradi"},
                        {"question": "hash() nima beradi?", "options": ["Hash qiymat", "Index"], "answer": "Hash qiymat"},
                        {"question": "dir() nima beradi?", "options": ["Attribute ro‘yxati", "Qiymatlar"], "answer": "Attribute ro‘yxati"},
                        {"question": "__repr__ nima?", "options": ["Rasmiy ko‘rinish", "Oddiy"], "answer": "Rasmiy ko‘rinish"},
                        {"question": "PEP8 nima?", "options": ["Style guide", "Compiler"], "answer": "Style guide"},
                        {"question": "Virtual env nima?", "options": ["Izolyatsiya muhit", "OS"], "answer": "Izolyatsiya muhit"},
                        {"question": "sys.argv nima?", "options": ["Argumentlar", "Modullar"], "answer": "Argumentlar"},
                        {"question": "Context manager kaliti?", "options": ["with", "for"], "answer": "with"},
                        {"question": "__enter__ va __exit__ nima?", "options": ["Context manager", "Loop"], "answer": "Context manager"}
                    ]
                },
            
                "html": {
                    "basic": [
                        {"question": "HTML nimani anglatadi?", "options": ["Hyper Text Markup Language", "High Text"], "answer": "Hyper Text Markup Language"},
                        {"question": "HTML fayl kengaytmasi?", "options": [".html", ".css"], "answer": ".html"},
                        {"question": "Sarlavha tegi?", "options": ["<h1>", "<p>"], "answer": "<h1>"},
                        {"question": "Paragraf tegi?", "options": ["<p>", "<div>"], "answer": "<p>"},
                        {"question": "Link tegi?", "options": ["<a>", "<link>"], "answer": "<a>"},
                        {"question": "Rasm tegi?", "options": ["<img>", "<image>"], "answer": "<img>"},
                        {"question": "Ro‘yxat tegi?", "options": ["<ul>", "<div>"], "answer": "<ul>"},
                        {"question": "Qator tegi?", "options": ["<br>", "<hr>"], "answer": "<br>"},
                        {"question": "Jadval tegi?", "options": ["<table>", "<div>"], "answer": "<table>"},
                        {"question": "Forma tegi?", "options": ["<form>", "<input>"], "answer": "<form>"},
                        {"question": "Input tegi?", "options": ["<input>", "<enter>"], "answer": "<input>"},
                        {"question": "Button tegi?", "options": ["<button>", "<btn>"], "answer": "<button>"},
                        {"question": "Block element?", "options": ["div", "span"], "answer": "div"},
                        {"question": "Inline element?", "options": ["span", "div"], "answer": "span"},
                        {"question": "Bold tegi?", "options": ["<b>", "<i>"], "answer": "<b>"},
                        {"question": "Italic tegi?", "options": ["<i>", "<b>"], "answer": "<i>"},
                        {"question": "Title qayerda yoziladi?", "options": ["<head>", "<body>"], "answer": "<head>"},
                        {"question": "Meta tegi qayerda?", "options": ["<head>", "<body>"], "answer": "<head>"},
                        {"question": "HTML komment?", "options": ["<!-- -->", "//"], "answer": "<!-- -->"},
                        {"question": "HTML case-sensitive mi?", "options": ["Yo‘q", "Ha"], "answer": "Yo‘q"}
                    ]
                },
            
                "css": {
                    "basic": [
                        {"question": "CSS nimani anglatadi?", "options": ["Cascading Style Sheets", "Creative Style"], "answer": "Cascading Style Sheets"},
                        {"question": "Rang berish?", "options": ["color", "font"], "answer": "color"},
                        {"question": "Class belgisi?", "options": [".", "#"], "answer": "."},
                        {"question": "ID belgisi?", "options": ["#", "."], "answer": "#"},
                        {"question": "Orqa fon rangi?", "options": ["background-color", "color"], "answer": "background-color"},
                        {"question": "Shrift o‘lchami?", "options": ["font-size", "text-size"], "answer": "font-size"},
                        {"question": "Matn rangi?", "options": ["color", "text"], "answer": "color"},
                        {"question": "Markazga tekislash?", "options": ["text-align:center", "align:center"], "answer": "text-align:center"},
                        {"question": "Display property?", "options": ["display", "position"], "answer": "display"},
                        {"question": "Yashirish?", "options": ["display:none", "hide"], "answer": "display:none"},
                        {"question": "Margin nima?", "options": ["Tashqi bo‘shliq", "Ichki"], "answer": "Tashqi bo‘shliq"},
                        {"question": "Padding nima?", "options": ["Ichki bo‘shliq", "Tashqi"], "answer": "Ichki bo‘shliq"},
                        {"question": "Border nima?", "options": ["Chegara", "Fon"], "answer": "Chegara"},
                        {"question": "Width nima?", "options": ["Kenglik", "Balandlik"], "answer": "Kenglik"},
                        {"question": "Height nima?", "options": ["Balandlik", "Kenglik"], "answer": "Balandlik"},
                        {"question": "Position static defaultmi?", "options": ["Ha", "Yo‘q"], "answer": "Ha"},
                        {"question": "CSS komment?", "options": ["/* */", "//"], "answer": "/* */"},
                        {"question": "Inline CSS qayerda?", "options": ["style atribut", "file"], "answer": "style atribut"},
                        {"question": "External CSS?", "options": ["link", "script"], "answer": "link"},
                        {"question": "Hover qaysi?", "options": [":hover", "::hover"], "answer": ":hover"}
        ]
    }
}



# ================= 📊 USER DATA =================
user_data = {}

# ================= ▶️ START =================
@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("🐍 Python", callback_data="cat_python"),
        InlineKeyboardButton("🌐 HTML", callback_data="cat_html"),
        InlineKeyboardButton("🎨 CSS", callback_data="cat_css")
    )
    await message.answer("📚 Bo‘limni tanlang:", reply_markup=kb)

# ================= 📚 CATEGORY =================
@dp.callback_query_handler(lambda c: c.data.startswith("cat_"))
async def choose_level(call: types.CallbackQuery):
    category = call.data.split("_")[1]

    user_data[call.from_user.id] = {
        "category": category,
        "level": None,
        "questions": [],
        "index": 0,
        "score": 0,
        "paused": False,
        "task": None
    }

    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("🟢 Basic", callback_data="lvl_basic"),
        InlineKeyboardButton("🟡 Middle", callback_data="lvl_middle"),
        InlineKeyboardButton("🔴 Extreme", callback_data="lvl_extreme")
    )

    await call.message.answer("🎯 Darajani tanlang:", reply_markup=kb)
    await call.answer()

# ================= 🎯 LEVEL =================
@dp.callback_query_handler(lambda c: c.data.startswith("lvl_"))
async def start_test(call: types.CallbackQuery):
    level = call.data.split("_")[1]
    user_id = call.from_user.id

    user_data[user_id]["level"] = level
    cat = user_data[user_id]["category"]

    qs = questions[cat][level]
    random.shuffle(qs)
    user_data[user_id]["questions"] = qs

    await send_question(user_id)
    await call.answer()

# ================= ❓ SEND QUESTION =================
async def send_question(user_id):
    data = user_data[user_id]

    if data["paused"]:
        return

    index = data["index"]
    qs = data["questions"]

    if index >= len(qs):
        await bot.send_message(
            user_id,
            f"🎉 Test tugadi!\nNatija: {data['score']}/{len(qs)}"
        )
        del user_data[user_id]
        return

    q = qs[index]
    kb = InlineKeyboardMarkup(row_width=1)

    for opt in q["options"]:
        kb.add(InlineKeyboardButton(opt, callback_data=opt))

    kb.add(InlineKeyboardButton("⏸ Stop", callback_data="STOP"))

    await bot.send_message(
        user_id,
        f"❓ Savol {index+1}/{len(qs)}\n\n{q['question']}",
        reply_markup=kb
    )

    data["task"] = asyncio.create_task(question_timeout(user_id))

# ================= ⏰ TIMEOUT =================
async def question_timeout(user_id):
    try:
        await asyncio.sleep(30)
        if user_data[user_id]["paused"]:
            return
        await bot.send_message(user_id, "⏰ Vaqt tugadi!")
        await next_question(user_id)
    except asyncio.CancelledError:
        pass

# ================= ⏸ STOP =================
@dp.callback_query_handler(lambda c: c.data == "STOP")
async def stop_test(call: types.CallbackQuery):
    user_id = call.from_user.id

    task = user_data[user_id].get("task")
    if task:
        task.cancel()

    user_data[user_id]["paused"] = True

    kb = InlineKeyboardMarkup().add(
        InlineKeyboardButton("▶️ Davom etish", callback_data="RESUME")
    )

    await call.message.answer("⏸ Test to‘xtatildi", reply_markup=kb)
    await call.answer()

# ================= ▶️ RESUME =================
@dp.callback_query_handler(lambda c: c.data == "RESUME")
async def resume_test(call: types.CallbackQuery):
    user_id = call.from_user.id
    user_data[user_id]["paused"] = False

    await call.answer("▶️ Davom etyapti")
    await send_question(user_id)

# ================= 🧠 ANSWER =================
@dp.callback_query_handler(lambda c: c.data not in ["STOP", "RESUME"])
async def check_answer(call: types.CallbackQuery):
    user_id = call.from_user.id

    if user_data[user_id]["paused"]:
        await call.answer("⏸ Test to‘xtatilgan", show_alert=True)
        return

    task = user_data[user_id].get("task")
    if task:
        task.cancel()

    data = user_data[user_id]
    q = data["questions"][data["index"]]

    if call.data == q["answer"]:
        data["score"] += 1
        await call.answer("✅ To‘g‘ri!", show_alert=True)
    else:
        await call.answer(
            f"❌ Noto‘g‘ri!\nTo‘g‘ri javob: {q['answer']}",
            show_alert=True
        )

    await next_question(user_id)

# ================= ➡️ NEXT =================
async def next_question(user_id):
    user_data[user_id]["index"] += 1
    await send_question(user_id)

# ================= 🚀 RUN =================
if __name__ == "__main__":
    print("✅ Quiz bot ishga tushdi")
    executor.start_polling(dp, skip_updates=True)
