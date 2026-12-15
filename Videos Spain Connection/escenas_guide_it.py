"""Video 1 (IT) — Guida all'acquisto · The Spain Connection · taglio breve e dinamico."""
import motor
from motor import (COL, Background, Card, Group, Line, Logo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "it-IT-ElsaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "Buyers_Guide_The_Spain_Connection_IT.mp4"

IMG = "images/guia/"
PROP = "images/guia/propiedades/"
REC = "Presentación Spain Connection/_recursos/img/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Guida all'acquisto · 2026"


def escenas():
    S = []

    # 1 · COPERTINA -------------------------------------------------------
    S.append(Scene("s01",
        "Ciao! Stai pensando a una casa in Spagna? Rendiamolo semplice. Ecco la tua guida rapida per acquistare "
        "sulla Costa Blanca, con un team dedicato al tuo fianco, in ogni fase.",
        Background("dark", IMG + "portada.jpg", kb=(1.0, 1.2), pan=((0.3, 0.5), (0.7, 0.45))),
        [
            Pill("Guida all'acquisto · 2026", 120, 250, at=-0.3),
            Title("La tua casa in Spagna,\n*passo dopo passo*", 120, 330, size=106, maxw=1400, at=0.0,
                  stagger=0.14),
        ]))
    S[-1].els += [
        Text("Tutto ciò che ti serve per acquistare con fiducia sulla Costa Blanca — con un team al tuo fianco.",
             120, 590, size=32, maxw=940, color=SOFT, at="semplice"),
        Stat(120, 770, 340, 150, "{}+", [320], "giorni di sole all'anno", at="Costa"),
        Stat(490, 770, 340, 150, "{}–{}", [4, 8], "settimane · processo completo", at="dedicato"),
        Stat(860, 770, 340, 150, "{}%", [100], "acquisto a distanza possibile", at="team"),
        Card(1290, 790, 510, 110, [("img", 30, 18, REC + "remax-inmomas.png", 140, 74),
                                   ("img", 195, 12, REC + "fuster.png", 120, 86),
                                   ("img", 350, 20, REC + "uci.png", 130, 70)],
             style="white", r=20, at="fianco", anim="right"),
    ]

    # 2 · STILE DI VITA ---------------------------------------------------
    S.append(Scene("s02",
        "Prima di tutto, lo stile di vita. Oltre 320 giorni di sole all'anno, splendide spiagge Bandiera Blu, "
        "cucina straordinaria e sanità di livello mondiale. E casa tua è a un solo volo di distanza.",
        Background("dark", IMG + "beach.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Stile di vita", "Sole, mare e\n*una vita migliore*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Giorni di sole all'anno", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{} km", [200], "di spiagge Bandiera Blu", icon="🏖️", num_size=70,
                 at="spiagge"),
            Stat(960, 520, 400, 200, "Nº {}", [1], "Paese più sano (Bloomberg)", icon="🏥", num_size=70,
                 at="sanità"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Collegamenti aerei da ALC", icon="✈️", num_size=70,
                 at="volo"),
            Card(120, 790, 1200, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "“Qui lo stile di vita mediterraneo non è un lusso — "
                                        "*è la quotidianità*.”", 32, 600, WHITE,
                                        {"maxw": 1120, "hl": COL["orange_l"]})],
                 style="glass", r=18, at=("casa", -0.3), anim="left"),
        ], header=HDR, page=1))

    # 3 · COSTO DELLA VITA ------------------------------------------------
    S.append(Scene("s03",
        "Ancora meglio, qui il tuo budget rende molto di più. La vita quotidiana costa circa dal 40 al 60% in meno "
        "rispetto alle grandi città in Italia ed Europa. Pensa a una cena per due da 35 euro e a una splendida casa "
        "con tre camere da circa 250.000 euro.",
        Background("dark", IMG + "terrace.jpg", kb=(1.04, 1.22), pan=((0.7, 0.5), (0.4, 0.5))),
        header("02 · Costo della vita", "Il tuo budget rende\n*molto di più*", True, size=86) + [
            Stat(120, 470, 760, 230, "{}–{}%", [40, 60], "costo inferiore alle grandi città in Italia ed Europa",
                 num_size=118, label_size=28, at="40", count=1.4),
            Stat(120, 750, 400, 170, "€{}–{}", [35, 60], "Cena gourmet per due", icon="🍽️", num_size=50,
                 at="cena"),
            Stat(550, 750, 400, 170, "€{}–{}", [80, 150], "Polizza sanitaria / mese", icon="🩺",
                 num_size=50, at=("cena", 0.7)),
            Stat(980, 750, 400, 170, "€{}K", [250], "Casa con 3 camere, da", icon="🏡", num_size=50,
                 at="tre"),
        ], header=HDR, page=2))

    # 4 · NUOVE COSTRUZIONI -----------------------------------------------
    props = [("Portamarina Arena", "Guardamar del Segura", "€320.000", "Guardamar"),
             ("Towers III Poniente", "Benidorm · Spiaggia Poniente", "€385.000", "Benidorm"),
             ("Sierra Cortina Sky", "Finestrat · vista 180°", "€600.000", "Finestrat"),
             ("Residencial Homes II", "Algorfa · Golf Resort", "€650.000", "Algorfa")]
    els = header("03 · Nuove costruzioni", "Nuovi complessi\n*chiavi in mano*", False, size=80, maxw=780)
    els += [
        Text("*150+ complessi verificati*, controllati da RE/MAX Inmomás e Fuster & Associates — al prezzo "
             "ufficiale del costruttore.", 120, 425, size=26, maxw=780, color=COL["slate"], hl=COL["navy"],
             at="verificati"),
        chip(120, 555, 370, 84, "🛡️", "Garanzia bancaria 100%", at="bancaria", size=23),
        chip(510, 555, 390, 84, "🏗️", "Garanzia 10 anni", at=("bancaria", 0.4), size=23),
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
        "Ami le nuove costruzioni? Avrai accesso a oltre 150 complessi verificati, al prezzo ufficiale del "
        "costruttore e con garanzia bancaria totale. Dagli appartamenti sul mare a Guardamar e Benidorm, fino agli "
        "splendidi attici a Finestrat e alle ville da golf ad Algorfa.",
        Background("light"), els, header=HDR, page=3))

    # 5 · PROCESSO DI ACQUISTO --------------------------------------------
    pasos = [("Ottieni il\ntuo NIE", "2–4 settimane", "N.I.E."), ("Conto bancario\nspagnolo", "1–2 giorni", "bancario"),
             ("La tua selezione\npersonale", "1–2 settimane", "selezioniamo"),
             ("Due diligence\nlegale", "1 settimana", "avvocati"), ("Firma dal\nnotaio", "1 giorno", "notaio"),
             ("Ritira le\ntue chiavi!", "Lo stesso giorno", "chiavi")]
    els = header("04 · Processo di acquisto", "Più semplice di\n*quanto pensi*", False, size=76)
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
        Stat(120, 790, 640, 150, "{}–{} settimane", [4, 8], "Tempistica tipica dall'inizio alla fine",
             style="navy", num_size=52, at="quattro"),
        chip(800, 790, 1000, 150, "check", "*100% fattibile a distanza*",
             sub="Con procura notarile — senza bisogno di volare in Spagna.", style="light", size=30,
             at="distanza"),
    ]
    S.append(Scene("s05",
        "E acquistare è più facile di quanto pensi. Gestiamo il tuo N.I.E. e il conto bancario spagnolo, "
        "selezioniamo case davvero su misura per te e i nostri avvocati controllano tutto prima della firma. Poi "
        "si va dal notaio e ricevi le chiavi! Di solito richiede dalle quattro alle otto settimane e puoi farlo "
        "anche interamente a distanza.",
        Background("light", bignum="04"), els, header=HDR, page=4))

    # 6 · COSTI -----------------------------------------------------------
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

    els = header("05 · Costi e imposte", "Costi chiari,\n*nessuna sorpresa*", False, size=76)
    els += [
        tabla(120, 440, 810, "🏠", "Usato", [("ITP · Imposta di trasferimento", "9%"),
                                              ("Notaio e Catasto", "≈ 1,5%"), ("Avvocato", "≈ 1%")], "imposte"),
        tabla(990, 440, 810, "🏗️", "Nuova costruzione", [("IVA", "10%"), ("AJD · Imposta di bollo", "1,4%"),
                                                          ("Notaio, Catasto e Avvocato", "≈ 2,5%")],
              ("imposte", 0.4)),
        Stat(120, 830, 560, 130, "≈ {}–{}%", [12, 14], "sul prezzo, tutto incluso", style="navy",
             num_size=50, ny=18, at="12"),
        chip(720, 830, 1080, 130, "🏛️", "Imposta IBI: €250–800 / anno",
             sub="Molto più bassa rispetto a molte città in Italia ed Europa", style="light", size=27, at="annuale"),
    ]
    S.append(Scene("s06",
        "Nessuna sorpresa nemmeno sui costi. Considera circa dal 12 al 14% oltre al prezzo tra imposte e spese. "
        "E la tassa annuale sulla proprietà? Di solito solo tra 250 e 800 euro.",
        Background("light", bignum="05"), els, header=HDR, page=5))

    # 7 · RESIDENZA UE E TEAM ---------------------------------------------
    def socio(x, at, logo, txt):
        return Card(x, 690, 540, 230, [
            ("img", 30, 24, logo, 200, 90),
            ("line", 30, 134, 510, 134, COL["line"], 2),
            ("t", 30, 150, txt, 22, 600, COL["navy"], {"maxw": 480, "lh": 1.35}),
        ], style="white", at=at, anim="up")

    S.append(Scene("s07",
        "Vuoi vivere qui? Come cittadini dell'Unione Europea non serve alcun visto per vivere in Spagna; gestiamo "
        "NIE, Certificato di Registro UE e consulenza fiscale con Fuster and Associates. E avrai un unico team per "
        "tutto: RE/MAX Inmomás per la ricerca, Fuster and Associates per gli aspetti legali e U.C.I. per il "
        "mutuo.",
        Background("dark", IMG + "explanada.jpg", kb=(1.04, 1.22), pan=((0.6, 0.4), (0.4, 0.6)), veil="full"),
        header("06 · Residenza UE e il tuo team", "Un unico team\n*per tutto*", True, size=86) + [
            chip(120, 470, 580, 150, "🇪🇺", "Nessun visto per cittadini UE",
                 sub="Libera circolazione · Certificato di Registro UE", style="glass", size=27, at="visto"),
            chip(740, 470, 620, 150, "📋", "NIE e consulenza fiscale",
                 sub="Registrazione UE & legale con Fuster & Associates", style="glass", size=27, at="fiscale"),
            socio(120, "Inmomás", REC + "remax-inmomas.png", "Ricerca e negoziazione immobile · 30+ anni"),
            socio(690, "legali", REC + "fuster.png", "Legale, NIE, registro UE e imposte · 25+ anni"),
            socio(1260, "mutuo", REC + "uci.png", "Mutui per non residenti fino al 70% LTV"),
        ], header=HDR, page=6))

    # 8 · PROSSIMO PASSO --------------------------------------------------
    S.append(Scene("s08",
        "Allora, pronto per il tuo prossimo passo? Prenota una videochiamata gratuita e senza impegno con noi. "
        "Saremo felici di aiutarti a trovare il tuo posto al sole.",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("07 · Il tuo prossimo passo", "La tua casa nel Mediterraneo\n*ti sta aspettando*", True, size=78,
               maxw=1500) + [
            Card(120, 520, 1000, 240, [
                ("tr", 40, 36, "IL TUO CONTATTO DIRETTO", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Direttore Espansione Internazionale", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="Prenota", anim="left"),
            Card(1160, 520, 640, 240, [
                ("t", 40, 44, "Prenota la tua\nvideochiamata", 40, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="gratuita", anim="right"),
            Text("Saremo felici di aiutarti a trovare *il tuo posto al sole*.", 120, 820, size=34, weight=500,
                 color=SOFT, hl=COL["orange_l"], maxw=1600, at="felici"),
        ], header=HDR, page=7))

    # 9 · CHIUSURA DI MARCA -----------------------------------------------
    S.append(Scene("s09", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("La tua casa nel Mediterraneo, con un unico team al tuo fianco.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
