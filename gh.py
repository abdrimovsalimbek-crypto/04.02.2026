# from aiogram import Bot, Dispatcher, executor, types
# from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
# import asyncio
# import random

# API_TOKEN = "8202579706:AAHpuhKx7Hpct_mxo3saMSI0zMRhAM06zoc"

# bot = Bot(token=API_TOKEN)
# dp = Dispatcher(bot)

# # ================= 📚 QUESTIONS =================

# questions =[
#     {"question": "Pythonni kim yaratgan?", "options": ["Guido van Rossum", "Dennis Ritchie", "Bjarne Stroustrup", "James Gosling"], "answer": "Guido van Rossum"},
#     {"question": "Python qaysi yilda yaratilgan?", "options": ["1991", "1989", "2000", "1995"], "answer": "1991"},
#     {"question": "Python fayl kengaytmasi?", "options": [".py", ".java", ".c", ".txt"], "answer": ".py"},
#     {"question": "print() funksiyasi nima uchun?", "options": ["Natija chiqaradi", "O‘qiydi", "O‘chiradi", "Saqlaydi"], "answer": "Natija chiqaradi"},
#     {"question": "Pythonda izoh (#) nima uchun?", "options": ["Izoh yozish", "Kod bajarish", "File ochish", "Funksiya chaqirish"], "answer": "Izoh yozish"},
#     {"question": "List elementlari indeks bilan boshlanadi?", "options": ["0", "1", "–1", "Hech biri"], "answer": "0"},
#     {"question": "Tuple o‘zgarmas turdami?", "options": ["Ha", "Yo‘q", "Faqat sonlarda", "Faqat stringda"], "answer": "Ha"},
#     {"question": "Dictionary juftlar jamlanmasi?", "options": ["Ha", "Yo‘q", "List ekan", "Tuple ekan"], "answer": "Ha"},
#     {"question": "Python qaysi type bilan ishlamaydi?", "options": ["int", "float", "char", "str"], "answer": "char"},
#     {"question": "‘if’ operatori nima qiladi?", "options": ["Shartni tekshiradi", "Loop yaratadi", "Funksiyani chaqiradi", "File ochadi"], "answer": "Shartni tekshiradi"},
#     {"question": "Python sikllari qaysilar?", "options": ["for va while", "loop va do", "repeat va until", "switch"], "answer": "for va while"},
#     {"question": "len() funksiyasi nima beradi?", "options": ["Uzunlik", "Kenglik", "Og‘irlik", "Hech narsa"], "answer": "Uzunlik"},
#     {"question": "float type qanday qiymat?", "options": ["Haqiqiy son", "Butun son", "Matn", "Boolean"], "answer": "Haqiqiy son"},
#     {"question": "Pythonni interpretatsiya qilinadimi?", "options": ["Ha", "Yo‘q", "Faqat kompayler", "Faqat bytecode"], "answer": "Ha"},
#     {"question": "Python modulini chaqirish uchun?", "options": ["import", "require", "include", "use"], "answer": "import"},
#     {"question": "‘def’ nima uchun?", "options": ["Funksiya e’lon qilish", "Sikl yaratish", "Shart tekshirish", "O‘chirish"], "answer": "Funksiya e’lon qilish"},
#     {"question": "Pythonda lambda nima?", "options": ["Anonim funksiya", "List turi", "Class", "Module"], "answer": "Anonim funksiya"},
#     {"question": "Exception tutish uchun?", "options": ["try/except", "if/else", "for/else", "switch"], "answer": "try/except"},
#     {"question": "Generator nima?", "options": ["Iterator", "String", "File", "Error"], "answer": "Iterator"},
#     {"question": "List comprehension nima?", "options": ["Qisqa list yaratish", "Iterator", "Dictionary", "Set"], "answer": "Qisqa list yaratish"},
#     {"question": "Set duplicate elementni saqlaydimi?", "options": ["Yo‘q", "Ha", "Faqat string", "Noma’lum"], "answer": "Yo‘q"},
#     {"question": "Class e’lon qilish uchun kalit so‘z?", "options": ["class", "struct", "object", "module"], "answer": "class"},
#     {"question": "OOPda inkapsulyatsiya nima?", "options": ["Ma’lumotni yashirish", "Merosi", "Polimorfizm", "Abstraksiya"], "answer": "Ma’lumotni yashirish"},
#     {"question": "open() funksiyasi nima qiladi?", "options": ["File ochadi", "File yopadi", "Natija chiqaradi", "Sort qiladi"], "answer": "File ochadi"},
#     {"question": "List copy qilish uchun?", "options": ["copy()", "clone()", "duplicate()", "replicate()"], "answer": "copy()"},
#     {"question": "Python virtual muhit nima?", "options": ["Isolated env", "Operating system", "RAM", "CPU"], "answer": "Isolated env"},
#     {"question": "GIL nima?", "options": ["Global Interpreter Lock", "Garbage Collector", "Graphical Interface", "None"], "answer": "Global Interpreter Lock"},
#     {"question": "extend() listda nima qiladi?", "options": ["Element qo‘shadi", "O‘chiradi", "Sort qiladi", "Hech narsa"], "answer": "Element qo‘shadi"},
#     {"question": "json modul nima uchun?", "options": ["JSON bilan ishlash", "XML bilan ishlash", "OS moduli", "SYS moduli"], "answer": "JSON bilan ishlash"},
#     {"question": "__init__ metodi nima?", "options": ["Constructor", "Destructor", "Sort", "Filter"], "answer": "Constructor"},
#     {"question": "PEP8 nima?", "options": ["Style guide", "Operator", "Function", "Format"], "answer": "Style guide"},
#     {"question": "Multithreading Python’da bormi?", "options": ["Ha, GIL bilan", "Yo‘q", "Faqat C++ da", "Faqat Java da"], "answer": "Ha, GIL bilan"},
#     {"question": "Virtual env qanday yaratiladi?", "options": ["python -m venv", "pip install", "env create", "run venv"], "answer": "python -m venv"},
#     {"question": "Decorator nima?", "options": ["Funksiyani o‘rash", "List", "Tuple", "Set"], "answer": "Funksiyani o‘rash"},
#     {"question": "map() funksiyasi nima qiladi?", "options": ["Funksiyani qo‘llaydi", "Sort", "Filter", "Delete"], "answer": "Funksiyani qo‘llaydi"},
#     {"question": "filter() nima qiladi?", "options": ["Shart bo‘yicha tanlaydi", "Sort", "Map", "Delete"], "answer": "Shart bo‘yicha tanlaydi"},
#     {"question": "zip() funksiyasi nima?", "options": ["Iterator tuplelar", "Sort", "Reverse", "Split"], "answer": "Iterator tuplelar"},
#     {"question": "List slicing sintaksisi?", "options": ["a[1:3]", "a{1:3}", "a<1:3>", "a(1:3)"], "answer": "a[1:3]"},
#     {"question": "__str__ metodi nima?", "options": ["Stringga o‘tkazadi", "Length beradi", "Delete qiladi", "Compare qiladi"], "answer": "Stringga o‘tkazadi"},
#     {"question": "Comprehension faqat list uchunmi?", "options": ["Yo‘q", "Ha", "Faqat dict", "Faqat set"], "answer": "Yo‘q"},
#     {"question": "Yield kaliti nimani yaratadi?", "options": ["Generator", "Return", "Break", "Continue"], "answer": "Generator"},
#     {"question": "@staticmethod qachon ishlatiladi?", "options": ["Static method", "Class method", "Instance method", "Module"], "answer": "Static method"},
#     {"question": "@classmethod nima qiladi?", "options": ["Classga tegishli method", "Static method", "Instance method", "None"], "answer": "Classga tegishli method"},
#     {"question": "Super() nima qiladi?", "options": ["Parent method chaqiradi", "Print", "Delete", "Sort"], "answer": "Parent method chaqiradi"},
#     {"question": "setdefault() nima?", "options": ["Kalit qo‘shadi", "Index oladi", "Sort qiladi", "Count"], "answer": "Kalit qo‘shadi"},
#     {"question": "Exception qanday chiqariladi?", "options": ["raise", "throw", "except", "catch"], "answer": "raise"},
#     {"question": "finally bloki nima qiladi?", "options": ["Har doim bajariladi", "Faqat errorda", "Faqat to‘g‘ri javobda", "Hech qachon"], "answer": "Har doim bajariladi"},
#     {"question": "assert nima qiladi?", "options": ["Tekshiradi shart", "Print qiladi", "Save qiladi", "O‘chiradi"], "answer": "Tekshiradi shart"},
#     {"question": "python3 va python farqi nimada?", "options": ["Versiyada", "Language’da", "Syntax’da yo‘q", "Hech narsa"], "answer": "Versiyada"},
#     {"question": "__repr__ metodi nima uchun?", "options": ["Objektni rasmiy ko‘rinish", "Stringga o‘tkazadi", "Sort qiladi", "Filter"], "answer": "Objektni rasmiy ko‘rinish"},
#     {"question": "Listda element indeksini olish uchun?", "options": ["index()", "find()", "search()", "loc()"], "answer": "index()"},
#     {"question": "Pythonda slice negative indeks bilan?", "options": ["Ha", "Yo‘q", "Faqat listda", "Faqat stringda"], "answer": "Ha"},
#     {"question": "Pythonda comment bir qator uchun?", "options": ["#", "//", "/*", "<!--"], "answer": "#"},
#     {"question": "Stringni teskari qilish usuli?", "options": ["s[::-1]", "reverse()", "flip()", "s.reverse"], "answer": "s[::-1]"},
#     {"question": "Dictionarydan kalitni olish uchun?", "options": ["keys()", "values()", "items()", "get()"], "answer": "keys()"},
#     {"question": "values() nima beradi?", "options": ["Qiymatlar ro‘yxati", "Kalitlar", "Itemlar", "Length"], "answer": "Qiymatlar ro‘yxati"},
#     {"question": "items() nimani beradi?", "options": ["(key, value) juftlar", "Faqat key", "Faqat value", "Index"], "answer": "(key, value) juftlar"},
#     {"question": "pop() listdan nima qiladi?", "options": ["O‘chiradi", "Qo‘shadi", "Sort qiladi", "Filter"], "answer": "O‘chiradi"},
#     {"question": "remove() va pop() farqi?", "options": ["remove qiymat bo‘yicha", "pop index bo‘yicha", "pop qiymat bo‘yicha", "remove index bo‘yicha"], "answer": "remove qiymat bo‘yicha"},
#     {"question": "sort() nima qiladi?", "options": ["Tartiblaydi", "O‘chiradi", "Qo‘shadi", "Topadi"], "answer": "Tartiblaydi"},
#     {"question": "reverse() nima qiladi?", "options": ["Teskari qiladi", "Sort qiladi", "O‘chiradi", "Qo‘shadi"], "answer": "Teskari qiladi"},
#     {"question": "split() nima qiladi?", "options": ["String bo‘linadi", "Sort qiladi", "O‘chiradi", "Qo‘shadi"], "answer": "String bo‘linadi"},
#     {"question": "join() nima qiladi?", "options": ["Listni stringga birlashtiradi", "Sort qiladi", "O‘chiradi"], "answer": "Listni stringga birlashtiradi"},
#     {"question": "strip() nima qiladi?", "options": ["Bo‘shliq olib tashlaydi", "Qo‘shadi", "O‘chiradi"], "answer": "Bo‘shliq olib tashlaydi"},
#     {"question": "isdigit() nima tekshiradi?", "options": ["Raqammi", "Harfxami", "Boolean", "None"], "answer": "Raqammi"},
#     {"question": "isalpha() nima tekshiradi?", "options": ["Harfxami", "Raqammi", "Operator", "None"], "answer": "Harfxami"},
#     {"question": "format() funksiyasi nima?", "options": ["String formatlash", "List formatlash", "Tuple formatlash"], "answer": "String formatlash"},
#     {"question": "f-string format qaysi?", "options": ["f'Hello {name}'", "“Hello” + name", "%s"], "answer": "f'Hello {name}'"},
#     {"question": "Pythonda modul qaysi kengaytmada?", "options": [".py", ".exe", ".txt"], "answer": ".py"},
#     {"question": "Raise qilinadigan error turi?", "options": ["ValueError", "None", "LoopError"], "answer": "ValueError"},
#     {"question": "Listda slice yaratish uchun?", "options": ["a[start:end]", "a{start:end}", "a<start:end>"], "answer": "a[start:end]"},
#     {"question": "Python dasturi qayerda bajariladi?", "options": ["Interpreter", "Compiler"], "answer": "Interpreter"},
#     {"question": "print(x, end='!') nima qiladi?", "options": ["Oxiriga ! qo‘yadi", "Boshlaydi !", "O‘chiradi"], "answer": "Oxiriga ! qo‘yadi"},
#     {"question": "OOPda polymorphism nima?", "options": ["Bir nechta shakl", "Yagona shakl", "Sort", "Filter"], "answer": "Bir nechta shakl"},
#     {"question": "Abstraksiya nima?", "options": ["Muammolarni yashirish", "Show code", "Debug"], "answer": "Muammolarni yashirish"},
#     {"question": "__add__ metodi nima uchun?", "options": ["+ operatori", "– operatori", "* operatori"], "answer": "+ operatori"},
#     {"question": "Context manager uchun kalit?", "options": ["with", "for", "if"], "answer": "with"},
#     {"question": "__enter__ va __exit__ funksiyalari nima?", "options": ["Context manager", "Loop", "Condition"], "answer": "Context manager"},
#     {"question":"HTML nimani anglatadi?","options":["Hyper Text Markup Language","High Text Machine Language","Hyperlinks Text Mark Language"],"answer":"Hyper Text Markup Language"},
#     {"question":"HTML nima uchun ishlatiladi?","options":["Veb sahifa tuzish","Server yaratish","Ma’lumot saqlash"],"answer":"Veb sahifa tuzish"},
#     {"question":"HTML fayl kengaytmasi?","options":[".html",".css",".js"],"answer":".html"},
#     {"question":"HTMLda sarlavha tegi qaysi?","options":["<h1>","<p>","<div>"],"answer":"<h1>"},
#     {"question":"Eng katta sarlavha qaysi?","options":["h1","h6","h3"],"answer":"h1"},
#     {"question":"Paragraf tegi?","options":["<p>","<div>","<span>"],"answer":"<p>"},
#     {"question":"Qatorni sindirish tegi?","options":["<br>","<hr>","<p>"],"answer":"<br>"},
#     {"question":"Gorizontal chiziq tegi?","options":["<hr>","<br>","<line>"],"answer":"<hr>"},
#     {"question":"Link tegi?","options":["<a>","<link>","<href>"],"answer":"<a>"},
#     {"question":"Rasm qo‘shish tegi?","options":["<img>","<image>","<pic>"],"answer":"<img>"},
#     {"question":"img tegi qaysi atributsiz ishlamaydi?","options":["src","alt","width"],"answer":"src"},
#     {"question":"Ro‘yxat tegi (tartibsiz)?","options":["<ul>","<ol>","<li>"],"answer":"<ul>"},
#     {"question":"Tartibli ro‘yxat?","options":["<ol>","<ul>","<list>"],"answer":"<ol>"},
#     {"question":"Ro‘yxat elementi?","options":["<li>","<ul>","<ol>"],"answer":"<li>"},
#     {"question":"Jadval tegi?","options":["<table>","<tr>","<td>"],"answer":"<table>"},
#     {"question":"Jadval qatori?","options":["<tr>","<td>","<th>"],"answer":"<tr>"},
#     {"question":"Jadval ustuni?","options":["<td>","<tr>","<table>"],"answer":"<td>"},
#     {"question":"Form tegi?","options":["<form>","<input>","<button>"],"answer":"<form>"},
#     {"question":"Input tegi nima qiladi?","options":["Ma’lumot kiritish","Ma’lumot chiqarish","Saqlash"],"answer":"Ma’lumot kiritish"},
#     {"question":"Button tegi?","options":["<button>","<input>","<click>"],"answer":"<button>"},
#     {"question":"CSS nimani anglatadi?","options":["Cascading Style Sheets","Creative Style System","Computer Style Sheet"],"answer":"Cascading Style Sheets"},
#     {"question":"CSS nima uchun kerak?","options":["Dizayn berish","Backend yozish","Ma’lumot saqlash"],"answer":"Dizayn berish"},
#     {"question":"CSS fayl kengaytmasi?","options":[".css",".html",".js"],"answer":".css"},
#     {"question":"CSS qayerga yoziladi?","options":["head","body","footer"],"answer":"head"},
#     {"question":"Inline CSS qayerda yoziladi?","options":["style atributida","headda","faylda"],"answer":"style atributida"},
#     {"question":"Class selektori belgisi?","options":[".","#","*"],"answer":"."},
#     {"question":"ID selektori belgisi?","options":["#",".","@"],"answer":"#"},
#     {"question":"Hamma elementni tanlash belgisi?","options":["*","#","."],"answer":"*"},
#     {"question":"Rang berish xossasi?","options":["color","background","font"],"answer":"color"},
#     {"question":"Orqa fon rangi?","options":["background-color","color","bg"],"answer":"background-color"},
#     {"question":"Matn o‘lchami?","options":["font-size","text-size","size"],"answer":"font-size"},
#     {"question":"Shrift turi?","options":["font-family","font-style","text-font"],"answer":"font-family"},
#     {"question":"Qalin matn?","options":["font-weight","font-bold","text-weight"],"answer":"font-weight"},
#     {"question":"Markazga tekislash?","options":["text-align:center","align:center","center"],"answer":"text-align:center"},
#     {"question":"Tashqi bo‘shliq?","options":["margin","padding","border"],"answer":"margin"},
#     {"question":"Ichki bo‘shliq?","options":["padding","margin","space"],"answer":"padding"},
#     {"question":"Chegara?","options":["border","outline","edge"],"answer":"border"},
#     {"question":"Elementni yashirish?","options":["display:none","visibility:show","hide"],"answer":"display:none"},
#     {"question":"Flexbox yoqish?","options":["display:flex","position:flex","flex:on"],"answer":"display:flex"},
#     {"question":"Element joylashuvi?","options":["position","float","align"],"answer":"position"},
#     {"question":"Absolute pozitsiya?","options":["position:absolute","position:fixed","position:static"],"answer":"position:absolute"},
#     {"question":"Fixed nimaga bog‘liq?","options":["Oyna","Parent","Body"],"answer":"Oyna"},
#     {"question":"Responsive dizayn nima?","options":["Moslashuvchan dizayn","Rasm dizayn","Statik dizayn"],"answer":"Moslashuvchan dizayn"},
#     {"question":"Media query nima?","options":["Ekran moslash","Rang berish","Shrift o‘zgartirish"],"answer":"Ekran moslash"},
#     {"question":"Hover qachon ishlaydi?","options":["Sichqoncha ustida","Bosilganda","Yuklanganda"],"answer":"Sichqoncha ustida"},
#     {"question":"Cursor pointer nima?","options":["Qo‘l belgisi","Yuklanish","Kutish"],"answer":"Qo‘l belgisi"},
#     {"question":"Z-index nima qiladi?","options":["Qatlam tartibi","Rang","O‘lcham"],"answer":"Qatlam tartibi"},
#     {"question":"Opacity nima?","options":["Shaffoflik","Rang","Soyya"],"answer":"Shaffoflik"},
#     {"question":"Display block nima?","options":["Yangi qatordan","Yonma-yon","Yashiradi"],"answer":"Yangi qatordan"},
#     {"question":"Inline element?","options":["span","div","section"],"answer":"span"},
#     {"question":"Block element?","options":["div","span","a"],"answer":"div"},
#     {"question":"Semantic teg qaysi?","options":["header","div","span"],"answer":"header"},
#     {"question":"Footer nima?","options":["Pastki qism","Yuqori qism","Yon qism"],"answer":"Pastki qism"},
#     {"question": "List flatten qilish uchun?", "options": ["Comprehension", "sort", "filter"], "answer": "Comprehension"},
#     {"question": "Pythonda regex uchun modul?", "options": ["re", "regex", "os"], "answer": "re"},
#     {"question": "Bytes va string farqi?", "options": ["Bytes – binar", "String – unicode"], "answer": "Bytes – binar"},
#     {"question": "Bytearray nima?", "options": ["O‘zgarmas bytes", "O‘zgarmas string"], "answer": "O‘zgarmas bytes"},
#     {"question": "Hashable object nimadir?", "options": ["O‘zgarmas"], "answer": "O‘zgarmas"},
#     {"question": "List shallow copy haqida?", "options": ["Ikkita referens"], "answer": "Ikkita referens"},
#     {"question": "deepcopy qaysidan?", "options": ["Duplicate modul","copy modul","Bytes","Math"], "answer": "copy modul"},
#     {"question": "map va list comprehension qaysi tez?", "options": ["list comprehension","Tuple","List"], "answer": "list comprehension"},
#     {"question": "PEP8 tavsiya qilgan narsa?", "options": ["1 space","4 space indent","3 space indent"], "answer": "4 space indent"},
#     {"question": "async def nima?", "options": ["JSK funksiya","funksiyz","Async funksiya"], "answer": "Async funksiya"},
#     {"question": "await nima?", "options": ["key","Vlue","Coroutine kutadi"], "answer": "Coroutine kutadi"},
#     {"question": "Coroutine nima?", "options": ["Async task","Async text","mesegge"], "answer": "Async task"},
#     {"question": "Thread vs Process farqi?", "options": ["Import kutuxona","Process mustaqil","Time book"], "answer": "Process mustaqil"},
#     {"question": "GIL nima uchun kerak?", "options": ["Thread sinxronizatsiya"], "answer": "Thread sinxronizatsiya"},
#     {"question": "Mutable type nima?", "options": ["O‘zgarmas emas","O'zgaradi","Hech biri"], "answer": "O‘zgarmas emas"},
#     {"question": "Immutable type nima?", "options": ["O'zgaradi","O‘zgarmas","Hech biri"], "answer": "O‘zgarmas"},
#     {"question": "open() default rejimi?", "options": ["'r'", "w", "a"], "answer": "'r'"},
#     {"question": "read() va readline() farqi?", "options": ["Uchta qator","bitta qator","ikkita qator"], "answer": "bitta qator"},
#     {"question": "write() nima qiladi?", "options": ["Yozadi","Yozmaydi","Hech biri"], "answer": "Yozadi"},
#     {"question": "OS moduli nima qiladi?", "options": ["OS bilan ishlaydi","OOP bilan ishlaydi","Modul bilan ishlaydi"], "answer": "OS bilan ishlaydi"},
#     {"question": "sys.argv nima?", "options": ["Argumentlar ro‘yxati","Modullar ro'yhati","Hech biri"], "answer": "Argumentlar ro‘yxati"},
#     {"question": "List to string uchun?", "options": ["Split","join()","string"], "answer": "join()"},
#     {"question": "enumerate() nima?", "options": ["Index bilan iterator","Index bilan emas"], "answer": "Index bilan iterator"},
#     {"question": "eval() nima?", "options": ["Ifoda bajarmaydi","Ifodani bajaradi","Ikkisi ham to'gri"], "answer": "Ifodani bajaradi"},
#     {"question": "exec() nima?", "options": ["Biror narsani qiladi","Hech nima qilmaydi","Kod satrini bajaradi"], "answer": "Kod satrini bajaradi"},
#     {"question": "hash() nima?", "options": ["Hash qiymat","Modul qiymat","Value qiymat"], "answer": "Hash qiymat"},
#     {"question": "dir() nima beradi?", "options": ["List ro'yhat","Attribute ro‘yxat","Tuple royhat"], "answer": "Attribute ro‘yxat"}
# ]
# for q in questions:
#     random.shuffle(q["options"])

# # ================= 📊 USER DATA =================
# user_data = {}

# # ================= 🚫 BLOCK LIST =================
# BLOCKED_USERNAMES = ["@abbosakhmedov1", "scammer123"]
# BLOCKED_USER_IDS = []

# # Normalize username (kichik harf va @ olib tashlash)
# BLOCKED_USERNAMES = [u.lower().replace("@", "") for u in BLOCKED_USERNAMES]

# def is_blocked(user: types.User):
#     if user.id in BLOCKED_USER_IDS:
#         return True
#     if user.username and user.username.lower().replace("@", "") in BLOCKED_USERNAMES:
#         return True
#     return False

# # ================= ▶️ START =================
# @dp.message_handler(commands=["start"])
# async def start_test(message: types.Message):
#     user = message.from_user

#     if is_blocked(user):
#         await message.answer("⛔ Siz botdan foydalanish huquqiga ega emassiz. Siz bot yaratuvchisi tomaonidan blocklangansiz!")
#         return

#     user_id = user.id
#     user_data[user_id] = {"index": 0, "score": 0, "paused": False, "task": None}
#     await send_question(user_id)

# # ================= ❓ SEND QUESTION =================
# async def send_question(user_id):
#     if user_data[user_id]["paused"]:
#         return

#     index = user_data[user_id]["index"]
#     q = questions[index]

#     kb = InlineKeyboardMarkup(row_width=1)
#     for opt in q["options"]:
#         kb.add(InlineKeyboardButton(opt, callback_data=opt))
#     kb.add(InlineKeyboardButton("⏸ Stop", callback_data="STOP"))

#     await bot.send_message(
#         user_id,
#         f"📝 Savol {index+1}/{len(questions)}\n\n{q['question']}",
#         reply_markup=kb
#     )

#     user_data[user_id]["task"] = asyncio.create_task(question_timeout(user_id))

# # ================= ⏰ TIMEOUT =================
# async def question_timeout(user_id):
#     try:
#         await asyncio.sleep(30)
#         if user_data[user_id]["paused"]:
#             return
#         await bot.send_message(user_id, "⏰ Vaqt tugadi!")
#         await next_question(user_id)
#     except asyncio.CancelledError:
#         pass

# # ================= ⏸ STOP =================
# @dp.callback_query_handler(lambda c: c.data == "STOP")
# async def stop_test(call: types.CallbackQuery):
#     user = call.from_user
#     if is_blocked(user):
#         await call.answer("⛔ Siz blocklandingiz!", show_alert=True)
#         return

#     user_id = user.id
#     task = user_data[user_id].get("task")
#     if task:
#         task.cancel()

#     user_data[user_id]["paused"] = True

#     kb = InlineKeyboardMarkup().add(InlineKeyboardButton("▶️ Davom etish", callback_data="RESUME"))
#     await call.message.answer("⏸ Test to‘xtatildi", reply_markup=kb)
#     await call.answer()

# # ================= ▶️ RESUME =================
# @dp.callback_query_handler(lambda c: c.data == "RESUME")
# async def resume_test(call: types.CallbackQuery):
#     user = call.from_user
#     if is_blocked(user):
#         await call.answer("⛔ Siz blocklandingiz!", show_alert=True)
#         return

#     user_id = user.id
#     user_data[user_id]["paused"] = False

#     await call.answer("▶️ Davom etyapti")
#     await send_question(user_id)

# # ================= 🧠 ANSWER =================
# @dp.callback_query_handler(lambda c: c.data not in ["STOP", "RESUME"])
# async def check_answer(call: types.CallbackQuery):
#     user = call.from_user
#     if is_blocked(user):
#         await call.answer("⛔ Siz blocklandingiz!", show_alert=True)
#         return

#     user_id = user.id
#     if user_data[user_id]["paused"]:
#         await call.answer("⏸ Test to‘xtatilgan", show_alert=True)
#         return

#     task = user_data[user_id].get("task")
#     if task:
#         task.cancel()

#     index = user_data[user_id]["index"]
#     correct = questions[index]["answer"]

#     if call.data == correct:
#         user_data[user_id]["score"] += 1
#         await call.answer("✅ To‘g‘ri!", show_alert=True)
#     else:
#         await call.answer(f"❌ Noto‘g‘ri!\nTo‘g‘ri javob: {correct}", show_alert=True)

#     await next_question(user_id)

# # ================= ➡️ NEXT QUESTION =================
# async def next_question(user_id):
#     user_data[user_id]["index"] += 1

#     if user_data[user_id]["index"] < len(questions):
#         await send_question(user_id)
#     else:
#         await bot.send_message(
#             user_id,
#             f"🎉 Test tugadi!\nNatija: {user_data[user_id]['score']}/{len(questions)}"
#         )
#         del user_data[user_id]

# # ================= 🚀 RUN =================
# if __name__ == "__main__":
#     print("✅ Bot STOP / RESUME + BLOCK bilan ishga tushdi")
#     executor.start_polling(dp, skip_updates=True)


























from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = "TOKENINGIZNI_QOYING"

# /start bosilganda
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("👍 Ha", callback_data="ha"),
            InlineKeyboardButton("👎 Yo'q", callback_data="yoq")
        ]
    ]
    markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Tanlang:",
        reply_markup=markup
    )

# tugma bosilganda
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "ha":
        await query.edit_message_text("Siz 'ha' ni tanladingiz.")
    elif query.data == "yoq":
        await query.edit_message_text("Siz 'yo‘q' ni tanladingiz.")

app = ApplicationBuilder().token(TOKEN).build()

# ✅ TO‘G‘RI QATORLAR
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

app.run_polling()
