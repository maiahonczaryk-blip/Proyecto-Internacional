"""Видео 1 (BG) — Наръчник на купувача · The Spain Connection · кратка, топла и динамична версия."""
import motor
from motor import (COL, Background, Card, Group, Line, Logo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "bg-BG-KalinaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "Buyers_Guide_The_Spain_Connection_BG.mp4"

IMG = "images/guia/"
PROP = "images/guia/propiedades/"
REC = "Presentación Spain Connection/_recursos/img/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Наръчник на купувача · 2026"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Здравейте! Обмисляте покупка на дом в Испания? Нека го направим лесно. Ето вашият бърз наръчник за "
        "покупка на Costa Blanca — с един приветлив екип до вас през целия път.",
        Background("dark", IMG + "portada.jpg", kb=(1.0, 1.2), pan=((0.3, 0.5), (0.7, 0.45))),
        [
            Pill("Наръчник на купувача · 2026", 120, 250, at=-0.3),
            Title("Вашият дом в Испания,\n*стъпка по стъпка*", 120, 330, size=106, maxw=1400, at=0.0, stagger=0.14),
        ]))
    S[-1].els += [
        Text("Всичко необходимо, за да купувате уверено на Costa Blanca — с един екип до вас.",
             120, 590, size=32, maxw=940, color=SOFT, at="лесно"),
        Stat(120, 770, 340, 150, "{}+", [320], "слънчеви дни годишно", at="Costa"),
        Stat(490, 770, 340, 150, "{}–{}", [4, 8], "седмици · пълен процес", at="приветлив"),
        Stat(860, 770, 340, 150, "{}%", [100], "дистанционна покупка", at="екип"),
        Card(1290, 790, 510, 110, [("img", 30, 18, REC + "remax-inmomas.png", 140, 74),
                                   ("img", 195, 12, REC + "fuster.png", 120, 86),
                                   ("img", 350, 20, REC + "uci.png", 130, 70)],
             style="white", r=20, at="път", anim="right"),
    ]

    # 2 · LIFESTYLE -------------------------------------------------------
    S.append(Scene("s02",
        "Първо — начинът на живот. Над 320 слънчеви дни годишно, прекрасни плажове със Син флаг, чудесна кухня "
        "и здравеопазване от световна класа. А домът е само на един полет разстояние.",
        Background("dark", IMG + "beach.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Начин на живот", "Слънце, море и\n*по-добър живот*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Слънчеви дни годишно", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{} км", [200], "плажове със Син флаг", icon="🏖️", num_size=70,
                 at="плажове"),
            Stat(960, 520, 400, 200, "№ {}", [1], "Най-здравословна страна (Bloomberg)", icon="🏥", num_size=70,
                 at="здравеопазване"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Полетни връзки от ALC", icon="✈️", num_size=70,
                 at="полет"),
            Card(120, 790, 1200, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "„Тук средиземноморският живот не е лукс — "
                                        "*той е ежедневие*.“", 32, 600, WHITE,
                                        {"maxw": 1120, "hl": COL["orange_l"]})],
                 style="glass", r=18, at=("домът", -0.3), anim="left"),
        ], header=HDR, page=1))

    # 3 · COST OF LIVING --------------------------------------------------
    S.append(Scene("s03",
        "Още по-добре — парите ви стигат за много повече тук. Ежедневието струва с около 40 до 60% по-малко, "
        "отколкото в големите градове в Европа. Вечеря за двама започва от 35 евро, а уютен дом с три спални — "
        "от около 250 000.",
        Background("dark", IMG + "terrace.jpg", kb=(1.04, 1.22), pan=((0.7, 0.5), (0.4, 0.5))),
        header("02 · Разходи за живот", "Парите ви стигат\n*за много повече*", True, size=86) + [
            Stat(120, 470, 760, 230, "{}–{}%", [40, 60], "по-ниски разходи от големите градове в Европа",
                 num_size=118, label_size=28, at="40", count=1.4),
            Stat(120, 750, 400, 170, "{}–{} €", [35, 60], "Гурме вечеря за двама", icon="🍽️", num_size=50,
                 at="Вечеря"),
            Stat(550, 750, 400, 170, "{}–{} €", [80, 150], "Частна здравна грижа / мес.", icon="🩺",
                 num_size=50, at=("Вечеря", 0.7)),
            Stat(980, 750, 400, 170, "{}K €", [250], "Дом с 3 спални, от", icon="🏡", num_size=50,
                 at="три"),
        ], header=HDR, page=2))

    # 4 · NEW BUILDS ------------------------------------------------------
    props = [("Portamarina Arena", "Guardamar del Segura", "320 000 €", "Guardamar"),
             ("Towers III Poniente", "Benidorm · Плаж Poniente", "385 000 €", "Benidorm"),
             ("Sierra Cortina Sky", "Finestrat · панорама 180°", "600 000 €", "Finestrat"),
             ("Residencial Homes II", "Algorfa · Golf Resort", "650 000 €", "Algorfa")]
    els = header("03 · Ново строителство", "Завършени\n*нови проекти*", False, size=80, maxw=780)
    els += [
        Text("*150+ проверени проекта*, одитирани от RE/MAX Inmomás и Fuster & Associates — на официална цена "
             "на строителя.", 120, 425, size=26, maxw=780, color=COL["slate"], hl=COL["navy"],
             at="проверени"),
        chip(120, 555, 370, 84, "🛡️", "100% банкова гаранция", at="банкова", size=22),
        chip(510, 555, 390, 84, "🏗️", "10-годишна гаранция", at=("банкова", 0.4), size=22),
    ]
    for i, (n, loc, pr, k) in enumerate(props):
        els.append(Card(120, 668 + i * 84, 780, 72,
                        [("rect", 0, 0, 8, 72, COL["orange"] if i == 3 else COL["blue"], 0),
                         ("t", 34, 20, n, 24, 720, COL["navy"]),
                         ("t", 320, 23, loc, 20, 500, COL["slate"]),
                         ("t", 540, 19, pr, 26, 780, COL["blue"], {"maxw": 214, "align": "right"})],
                        r=16, at=k, anim="left"))
    els.append(Slideshow(980, 170, 820, 790, [
        (PROP + "portamarina-1.jpg", 0.0, "Portamarina Arena · Guardamar"),
        (PROP + "towers3-1.jpg", "Benidorm", "Towers III · Benidorm"),
        (PROP + "sierracortina-1.jpg", "Finestrat", "Sierra Cortina Sky · Finestrat"),
        (PROP + "homes2-1.jpg", "Algorfa", "Residencial Homes II · Algorfa"),
    ], kb=(1.02, 1.18), at=-0.2))
    S.append(Scene("s04",
        "Харесвате новото строителство? Получавате достъп до над 150 проверени проекта на официална цена на "
        "строителя и с пълна банкова гаранция. От крайбрежни апартаменти в Guardamar и Benidorm до впечатляващи "
        "пентхауси във Finestrat и голф вили в Algorfa.",
        Background("light"), els, header=HDR, page=3))

    # 5 · BUYING PROCESS --------------------------------------------------
    pasos = [("Получавате\nNIE номер", "2–4 седмици", "NIE"), ("Испанска\nбанкова сметка", "1–2 дни", "банкова"),
             ("Лична селекция\nот имоти", "1–2 седмици", "подберем"),
             ("Правна\nпроверка", "1 седмица", "юристи"), ("Нотариално\nизповядване", "1 ден", "нотариусът"),
             ("Вземате\nключовете!", "Същия ден", "ключовете")]
    els = header("04 · Процес на покупка", "По-лесно, отколкото\n*си мислите*", False, size=76)
    x0, x1, ly = 230, 1690, 520
    sp = (x1 - x0) / 5
    els.append(Line(x0, ly, x1, ly, color=COL["line"], width=6, at=-0.2, dur=0.8))
    for i, (t, d, k) in enumerate(pasos):
        cx = x0 + i * sp
        last = i == len(pasos) - 1
        if i > 0:
            els.append(Line(cx - sp + 34, ly, cx - 34, ly, color=COL["blue"], width=6, at=(k, -0.4), dur=0.4))
        els.append(Group(int(cx - 130), ly - 34, 260, 230, [
            ("badge", 96, 0, i + 1, 68, COL["orange"] if last else COL["blue"], WHITE),
            ("t", 0, 92, t, 24, 720, COL["navy"], {"maxw": 260, "align": "center", "lh": 1.18}),
            ("t", 0, 162, d, 20, 600, COL["orange"] if last else COL["blue"], {"maxw": 260, "align": "center"}),
        ], at=k, anim="scale", dur=0.55))
    els += [
        Stat(120, 790, 640, 150, "{}–{} седмици", [4, 8], "Обичаен срок от начало до край", style="navy",
             num_size=52, at="четири"),
        chip(800, 790, 1000, 150, "check", "*100% осъществимо дистанционно*",
             sub="С пълномощно — без нужда да летите до Испания.", style="light", size=30, at="дистанционно"),
    ]
    S.append(Scene("s05",
        "А покупката е по-лесна, отколкото си мислите. Ще уредим вашия NIE номер и испанската ви банкова сметка, "
        "ще подберем имоти точно за вас, а нашите юристи ще проверят всичко преди подписване. Следват "
        "нотариусът и ключовете ви! Обикновено отнема от четири до осем седмици и можете да го направите изцяло "
        "дистанционно.",
        Background("light", bignum="04"), els, header=HDR, page=4))

    # 6 · COSTS -----------------------------------------------------------
    def tabla(x, y, w, emoji, titulo, filas, at):
        items = [("e", 32, 30, emoji, 48), ("t", 100, 34, titulo, 30, 760, COL["navy"])]
        yy = 112
        for i, (a, b) in enumerate(filas):
            if i:
                items.append(("line", 32, yy - 14, w - 32, yy - 14, COL["line"], 2))
            items.append(("t", 32, yy, a, 23, 500, COL["slate"], {"maxw": w - 230}))
            items.append(("t", w - 232, yy - 3, b, 28, 780, COL["blue"], {"maxw": 200, "align": "right"}))
            yy += 64
        return Card(x, y, w, yy + 10, items, at=at, anim="up")

    els = header("05 · Разходи и данъци", "Ясни разходи,\n*без изненади*", False, size=76)
    els += [
        tabla(120, 440, 810, "🏠", "Вторичен пазар", [("ITP · Данък прехвърляне", "9%"),
                                                      ("Нотариус и имотен регистър", "≈ 1,5%"),
                                                      ("Адвокат", "≈ 1%")], "данъци"),
        tabla(990, 440, 810, "🏗️", "Ново строителство", [("ДДС", "10%"),
                                                         ("AJD · Гербов налог", "1,4%"),
                                                         ("Нотариус, регистър и адвокат", "≈ 2,5%")],
              ("данъци", 0.4)),
        Stat(120, 830, 560, 130, "≈ {}–{}%", [12, 14], "върху цената, всичко включено", style="navy",
             num_size=50, ny=18, at="12"),
        chip(720, 830, 1080, 130, "🏛️", "Годишен данък IBI: 250–800 € / год.",
             sub="Много по-нисък от типичния имотен данък в големите европейски градове", style="light", size=27,
             at="годишният"),
    ]
    S.append(Scene("s06",
        "Няма изненади и при разходите. Предвидете около 12 до 14% върху цената за данъци и такси. А годишният "
        "данък сгради? Обикновено само 250 до 800 евро.",
        Background("light", bignum="05"), els, header=HDR, page=5))

    # 7 · EU RESIDENCY & TEAM ---------------------------------------------
    def socio(x, at, logo, txt):
        return Card(x, 690, 540, 230, [
            ("img", 30, 24, logo, 200, 90),
            ("line", 30, 134, 510, 134, COL["line"], 2),
            ("t", 30, 150, txt, 22, 600, COL["navy"], {"maxw": 480, "lh": 1.35}),
        ], style="white", at=at, anim="up")

    S.append(Scene("s07",
        "Искате да живеете тук? Като граждани на ЕС не се нуждаете от виза, за да живеете в Испания; съдействаме "
        "за NIE номер, Удостоверение за регистрация в ЕС и данъчна консултация с Fuster & Associates. И ще имате "
        "един екип за всичко: RE/MAX Inmomás за търсенето, Fuster & Associates за правната част и UCI за вашата "
        "ипотека.",
        Background("dark", IMG + "explanada.jpg", kb=(1.04, 1.22), pan=((0.6, 0.4), (0.4, 0.6)), veil="full"),
        header("06 · Престой в ЕС и вашият екип", "Един екип за\n*всичко*", True, size=86) + [
            chip(120, 470, 580, 150, "🇪🇺", "Без виза за граждани на ЕС",
                 sub="Свободно движение · Удостоверение за регистрация в ЕС", style="glass", size=27, at="виза"),
            chip(740, 470, 620, 150, "📋", "NIE и данъчна консултация",
                 sub="Регистрация в ЕС и данъци с Fuster & Associates", style="glass", size=27, at="данъчна"),
            socio(120, "Inmomás", REC + "remax-inmomas.png", "Търсене на имот и преговори · 30+ години"),
            socio(690, "правната", REC + "fuster.png", "Право, NIE, регистрация в ЕС и данъци · 25+ години"),
            socio(1260, "ипотека", REC + "uci.png", "Ипотеки за нерезиденти до 70% LTV"),
        ], header=HDR, page=6))

    # 8 · NEXT STEP -------------------------------------------------------
    S.append(Scene("s08",
        "Готови ли сте за следващата стъпка? Запазете безплатен видеоразговор с нас без ангажимент. Ще се "
        "радваме да ви помогнем да откриете своето място под слънцето.",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("07 · Следващата стъпка", "Вашият дом на Средиземноморието\n*ви очаква*", True, size=74,
               maxw=1550) + [
            Card(120, 520, 1000, 240, [
                ("tr", 40, 36, "ВАШИЯТ ДИРЕКТЕН КОНТАКТ", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Директор международно развитие", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="Запазете", anim="left"),
            Card(1160, 520, 640, 240, [
                ("t", 40, 44, "Запазете безплатен\nвидеоразговор", 40, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="безплатен", anim="right"),
            Text("Ще се радваме да ви помогнем да откриете *своето място под слънцето*.", 120, 820, size=34,
                 weight=500, color=SOFT, hl=COL["orange_l"], maxw=1600, at="радваме"),
        ], header=HDR, page=7))

    # 9 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s09", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Вашият дом на Средиземноморието, с един екип до вас.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
