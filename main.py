import telebot
from telebot import types

token = "8637638363:AAE9VEKMCuZRZRlXheFvyAjBySCbrcmGBK8"
bot = telebot.TeleBot(token)


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "salom")
    markups = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("/toshkent")
    btn2 = types.KeyboardButton("/andijon")
    btn3 = types.KeyboardButton("/fargona")
    btn6 = types.KeyboardButton("/buxoro")
    btn7 = types.KeyboardButton("/xorazm")
    btn8 = types.KeyboardButton("/qoraqalpogiston")
    btn9 = types.KeyboardButton("/navoiy")
    btn10 = types.KeyboardButton("/jizzax")
    btn11 = types.KeyboardButton("/sirdaryo")
    btn12 = types.KeyboardButton("/surxondaryo")
    btn4 = types.KeyboardButton("/namangan")
    btn5 = types.KeyboardButton("/samarqand")
    btn13 = types.KeyboardButton("/qashqadaryo")

    markups.add(
        btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9, btn10, btn11, btn12, btn13
    )

    bot.send_message(message.chat.id,"siz xohlagan viloyat nomini tanlang va tugmani bosing shunda wikipediadan qisqa ma`lumot keladi!!!!", reply_markup=markups)


@bot.message_handler(commands=["jizzax"])
def jizzax(message):
    bot.send_message(
        message.chat.id,
        "Jizzax viloyati – Oʻzbekiston Respublikasi tarkibidagi viloyat. Respublikaning markaziy qismida joylashgan. 1973-yil 28-dekabrda viloyat sifatida tashkil etilgan. Shimoliy-sharqda Qozogʻiston Respublikasi va Sirdaryo viloyati, janubi-gʻarbda Samarqand, Navoiy viloyatlari, janubi-sharqda Tojikiston Respublikasi bilan chegaradosh. Maydon 21,2 ming km2. Aholisi 1 mln 521 ming kishi (2024). Jizzax viloyatida 12 ta tuman bor.",
    )


@bot.message_handler(commands=["toshkent"])
def toshkent(message):
    bot.send_message(
        message.chat.id,
        "Toshkent viloyati — Oʻzbekiston Respublikasi tarkibidagi viloyat. Respublikaning shimoli-sharqida. 1938-yil 15-yanvarda tashkil kilingan. Shimoliy va shimoli-gʻarbdan Qozogʻiston Respublikasi, shimoli-sharqdan Qirgʻiziston Respublikasi, sharqdan Namangan viloyati, janubidan Tojikiston Respublikasi, janubi-gʻarbdan Sirdaryo viloyati bilan chegaradosh. Maydoni (Toshkent shahri maydonisiz) 15,3 ming km². Aholisi (Toshkent shahri aholisisiz) 3.080 million kishidan ziyod (2024). Viloyat tarkibida 15 ta tuman bor.",
    )


@bot.message_handler(commands=["samarqand"])
def samarqand(message):
    bot.send_message(
        message.chat.id,
        "2016-yil 1-yanvar holatiga ko'ra , Samarqand viloyati aholisi 3 584 600 kishini tashkil etadi, bu uni O'zbekistondagi eng katta mintaqaga aylantiradi. Ulardan 1 520 000 kishi shaharlarda va 2 980 000 kishi qishloq joylarda yashaydi. Samarqand viloyati Oʻzbekistonning markaziy qismida, Zarafshon daryosi havzasida joylashgan . U shimoldan Navoiy viloyatining Nurota tumani , shimoli-gʻarbdan Navoiy viloyatining Xatirchi va Karmana tumanlari, gʻarbdan Navoiy viloyatining Qiziltepa tumani , janubdan Qashqadaryo viloyatining Muborak , Koson , Chiroqchi va Kitob tumanlari , sharqdan Tojikiston Respublikasining Soʻgʻd viloyatining Panjikent tumani va shimoli-sharqdan Jizzax viloyatining Baxmal , Gʻallaorol va Forish tumanlari bilan chegaradosh .",
    )


@bot.message_handler(commands=["qashqadaryo"])
def qashqadaryo(message):
    bot.send_message(
        message.chat.id,
        "Oʻzbekiston Respublikasi tarkibidagi viloyat. 1924-yil 1-noyabrda tashkil etilgan. Qashqadaryo viloyati o‘zbekiston tarkibida eng birinchi tashkil etilgan viloyatdir. Respublikaning janubi-gʻarbida Qashqadaryo havzasida, Pomir-Oloy togʻ tizmasining gʻarbiy chekkasida, Amudaryo va Zarafshon daryolari, Hisor va Zarafshon tizma togʻlari orasida joylashgan. Shimoli-gʻarbdan Buxoro va janubi-sharqdan Surxondaryo viloyatlari, janubi-gʻarb va gʻarbdan Turkmaniston Respublikasi, sharqdan Tojikiston Respublikasi hamda Samarqand viloyati bilan chegaradosh. Maydoni - 28,5 ming km². Aholisi - 3,697,658 kishi.",
    )


@bot.message_handler(commands=["qoraqalpogiston"])
def qoraqalpogiston(message):
    bot.send_message(
        message.chat.id,
        "Qoraqalpogʻiston (rasman: Qoraqalpogʻiston Respublikasi) — Oʻzbekiston Respublikasi tarkibidagi Suveren Respublika. Maydoni 166,6 ming km². Aholisi 2 million (2024). Respublika poytaxti — Nukus shahri. Tarkibida 16 tuman, 12 shahar, 14 shaharcha va 124 fuqarolar yigʻini bor.Qoraqalpogʻiston Qizilqum choʻlining shimoli-gʻarbiy, Ustyurt platosining janubi-sharqiy qismi va Amudaryo deltasida joylashgan. Orol dengizining janubiy qismi Qoraqalpogʻiston hududida.",
    )


@bot.message_handler(commands=["namangan"])
def namangan(message):
    bot.send_message(
        message.chat.id,
        "Namangan — O‘zbekistonning sharqiy qismida, Farg‘ona vodiysining shimoliy chekkasida joylashgan qadimiy va navqiron shahar. Namangan viloyatining ma’muriy, iqtisodiy va madaniy markazi hisoblangan ushbu shahar, aholi soni bo‘yicha mamlakatimizda Toshkentdan keyin ikkinchi o‘rinda turadi. O‘zining betakror tabiati, mehmondo‘st xalqi va qadimiy hunarmandchilik an’analari bilan mashhur bo‘lgan Namangan bugungi kunda zamonaviy sanoat va tadbirkorlik markaziga aylanib bormoqda.",
    )


@bot.message_handler(commands=["sirdaryo"])
def sirdaryo(message):
    bot.send_message(
        message.chat.id,
        "Sirdaryo viloyati — Oʻzbekiston Respublikasi tarkibidagi viloyat. 1963-yil 16-fevralda tashkil etilgan. Shimolidan Qozogʻiston Respublikasi, sharqdan Toshkent viloyati, janubidan Tojikiston Respublikasi va gʻarbdan Jizzax viloyati bilan chegaradosh. Maydoni 4.28 ming km. Aholisi 925 mingga yaqin kishi (2024). Tarkibida 8 tuman (Boyovut, Guliston, Mirzaobod, Oqoltin, Sayxunobod, Sirdaryo, Xovos, Sardoba), 5 shahar (Guliston, Baxt, Sirdaryo, Shirin, Yangiyer) 7 shaharcha (Boyovut, Dehqonobod, Doʻstlik, Paxtaobod, Sardoba, Sayxun, Xovos) va 75 qishloq fuqarolari yigʻini bor (2004). Markazi — Guliston shahri.",
    )


@bot.message_handler(commands=["andijon"])
def andijon(message):
    bot.send_message(
        message.chat.id,
        "Andijon viloyati — Oʻzbekiston Respublikasi tarkibidagi ma'muriy-hududiy birlik, viloyat [2]. Fargʻona vodiysining sharqiy qismida joylashgan. 1941-yil 6-martda tashkil etilgan. Maydoni 4,27 ming km². Aholisi taxminan 3,6 million kishi (2026-yil 26-holatiga koʻra). Andijon viloyatida 3 ta viloyatga bo‘ysinuvchi shahar, 14 tuman, 11 ta tumanga bo‘ysinuvchi shaharlar, 79 ta shaharchalar, 455 ta Qishloq aholi punktlari bor (2024 yil holatiga). Markazi — Andijon shahri.",
    )


@bot.message_handler(commands=["surxondaryo"])
def surxondaryo(message):
    bot.send_message(
        message.chat.id,
        "Surxondaryo viloyati — Oʻzbekiston Respublikasi tarkibidagi viloyat. 1941-yil 6-martda tashkil etilgan (1925-yil 29-iyundan Surxondaryo okrugi boʻlgan). Respublikaning janubi-sharqida, Surxon-Sherobod vodiysida joylashgan. Viloyat nomi vohadan oqib oʻtuvchi “Surxon” (fors-tojik: “qizil”) daryosi nomidan kelib chiqqan. Janubidan Amudaryo boʻylab Afgʻoniston, shimoliy, shimoli-sharq va sharqdan Tojikiston, janubi-gʻarbdan Turkmaniston, shimoli-gʻarbdan Qashqadaryo viloyati bilan chegaradosh. Maydoni 20,1 ming km². Aholisi 2 million 907 ming kishi (2024-yil 1-Iyun holatiga koʻra). Tarkibida 14 ta tuman (Angor, Bandixon, Boysun, Denov, Jarqoʻrgʻon, Muzrabot, Oltinsoy, Sariosiyo, Termiz, Uzun, Sherobod, Shoʻrchi, Qiziriq, Qumqoʻrgʻon), 8 ta shahar (Boysun, Denov, Jarqoʻrgʻon, Termiz, Shargʻun, Sherobod, Shoʻrchi, Qumqoʻrgʻon), 114 ta shaharcha, 865 ta qishloq aholi punktlari mavjud (2020). Markazi — Termiz shahri.",
    )


@bot.message_handler(commands=["xorazm"])
def xorazm(message):
    bot.send_message(
        message.chat.id,
        "Xorazm viloyati — Oʻzbekiston Respublikasi tarkibidagi viloyat. 1925-yil fevraldan 1938-yil yanvargacha Xorazm okrugi, 1938-yil 15-yanvarda viloyat maqomiga oʻtkazilgan. Viloyat shimol va shimoli- g'arbdan Qoraqalpogʻiston respublikasi, janub va janubi-g'arbdan Turkmaniston respublikasining Toshhovuz viloyati, janubi-sharqdan Turkmaniston respublikasining Lebap viloyati, sharqdan Buxoro viloyati bilan chegaradosh. Shaharlari — Urganch, Xiva, Hazorasp va Pitnak.Umumiy maydoni — 6,05 ming kvadrat kilometr. Maʼmuriy markazi — Urganch shahri.Xorazmning turizm markazi-Xiva shahri.Xorazmning sanoat markazi-Pitnak shahri.Xorazmning savdo va biznes markazi-Hazorasp shahri.",
    )


@bot.message_handler(commands=["fargona"])
def fargona(message):
    bot.send_message(
        message.chat.id,
        "Fargʻona viloyati – Oʻzbekiston Respublikasi tarkibidagi viloyat. 1938-yil 15-yanvarda tashkil etilgan boʻlib Oʻzbekistonning eng zich viloyatlaridan biridir. Respublikaning sharqida, Fargʻona vodiysining janubida joylashgan. Shimoldan Namangan, Andijon viloyatlari, janub va sharqdan Qirgʻiziston, gʻarbdan Tojikiston Respublikalari bilan chegaradosh. Maydoni 6,8 ming km2. Aholisi 2026-yil holatiga koʻra taxminan 4.5 mln kishi.Viloyat aholisi yiliga o‘rtacha 1,8–2 foizga oshib bormoqda. Tarkibida 15 tuman, 4 shahar (Margʻilon, Fargʻona, Quvasoy, Qoʻqon), 5 tumanga boʻysunuvchi shahar (Beshariq,Rishton,Yaypan,Quva,Hamza,25 dan ortiq shaharcha, 164 qishloq fuqarolari yigʻini bor (2019). Markazi – Fargʻona shahri.",
    )


@bot.message_handler(commands=["buxoro"])
def buxoro(message):
    bot.send_message(
        message.chat.id,
        "Buxoro viloyati – Oʻzbekiston Respublikasining 12 viloyatlaridan biri. Oʻzbekiston viloyatlari ichida chegarasining kattaligi boʻyicha Navoiy viloyatidan keyin ikkinchi oʻrinda turadi. 1938-yil 15-yanvarda tashkil etilgan. Buxoro viloyati hududi asosan Qizilqum choʻlida joylashgan. Janubi-sharqini Zarafshon vodiysi egallagan. Shimoli-gʻarbda Xorazm viloyati va Qoraqalpogʻiston Respublikasi, shimol va sharqdan Navoiy viloyati, janubi-sharqda Qashqadaryo viloyati, janubi-gʻarbda Turkmaniston bilan chegaradosh. Maydoni 40,2 ming km2. Aholisi 2.107.000kishi[1] (2026-yil 1-yanvar). Buxoro viloyati tarkibida 11 ta tuman (Buxoro, Vobkent, Jondor, Kogon, Olot, Peshkoʻ, Romitan, Shofirkon, Qorovulbozor, Qorakoʻl, Gʻijduvon), 11 ta shahar (Buxoro, Kogon, Galaosiyo, Vobkent, Gazli, Olot, Romitan, Shofirkon, Qorakoʻl, Qorovulbozor, Gʻijduvon), 68 ta shaharcha (shulardan Jondor, Zafarobod, Yangibozor), 1473 ta qishloq aholi punktlari bor. Buxoro viloyati aholisining etnik tarkibini asosan oʻzbeklar va ruslar, forslar (eroniylar), turkmanlar, tojiklar, ukrainlar, koreyslar, tatarlar va boshqalar tashkil etadi. Markazi – Buxoro shahri.",
    )


@bot.message_handler(commands=["navoiy"])
def navoiy(message):
    bot.send_message(
        message.chat.id,
        "Navoiy viloyati — Oʻzbekiston Respublikasi tarkibidagi viloyat. Respublikaning markaziy qismida joylashgan. 1982-yil 20-aprelda tashkil etilgan. Maydoni 111 ming km². Aholisi 1 milliondan ortiq kishi. Markazi — Navoiy shahri.",
    )


bot.infinity_polling()
