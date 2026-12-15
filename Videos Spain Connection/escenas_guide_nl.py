"""Video 1 (NL) — Kopersgids · The Spain Connection · korte, warme, dynamische versie."""
import motor
from motor import (COL, Background, Card, Group, Line, Logo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "nl-NL-FennaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "Buyers_Guide_The_Spain_Connection_NL.mp4"

IMG = "images/guia/"
PROP = "images/guia/propiedades/"
REC = "Presentación Spain Connection/_recursos/img/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Kopersgids · 2026"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hallo! Denkt u aan een woning in Spanje? Wij maken het eenvoudig. Hier is uw snelle gids voor kopen "
        "aan de Costa Blanca, met één betrokken team aan uw zijde, van begin tot eind.",
        Background("dark", IMG + "portada.jpg", kb=(1.0, 1.2), pan=((0.3, 0.5), (0.7, 0.45))),
        [
            Pill("Kopersgids · 2026", 120, 250, at=-0.3),
            Title("Uw woning in Spanje,\n*stap voor stap*", 120, 330, size=106, maxw=1400, at=0.0, stagger=0.14),
        ]))
    S[-1].els += [
        Text("Alles wat u nodig heeft om met vertrouwen te kopen aan de Costa Blanca — met één team aan uw zijde.",
             120, 590, size=32, maxw=940, color=SOFT, at="eenvoudig"),
        Stat(120, 770, 340, 150, "{}+", [320], "zonnige dagen per jaar", at="Costa"),
        Stat(490, 770, 340, 150, "{}–{}", [4, 8], "weken · volledig proces", at="betrokken"),
        Stat(860, 770, 340, 150, "{}%", [100], "aankoop op afstand mogelijk", at="team"),
        Card(1290, 790, 510, 110, [("img", 30, 18, REC + "remax-inmomas.png", 140, 74),
                                   ("img", 195, 12, REC + "fuster.png", 120, 86),
                                   ("img", 350, 20, REC + "uci.png", 130, 70)],
             style="white", r=20, at="zijde", anim="right"),
    ]

    # 2 · LIFESTYLE -------------------------------------------------------
    S.append(Scene("s02",
        "Allereerst, de levensstijl. Meer dan 320 zonnige dagen per jaar, prachtige Blauwe Vlag-stranden, "
        "heerlijk eten en gezondheidszorg van wereldklasse. En thuis is slechts één vlucht verwijderd.",
        Background("dark", IMG + "beach.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Levensstijl", "Zon, zee en\n*een beter leven*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Zonnige dagen per jaar", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{} km", [200], "aan Blauwe Vlag-stranden", icon="🏖️", num_size=70,
                 at="stranden"),
            Stat(960, 520, 400, 200, "Nº {}", [1], "Gezondste land (Bloomberg)", icon="🏥", num_size=70,
                 at="gezondheidszorg"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Vluchtverbindingen vanaf ALC", icon="✈️", num_size=70,
                 at="vlucht"),
            Card(120, 790, 1200, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "“Hier is de mediterrane levensstijl geen luxe — "
                                        "*het is het dagelijks leven*.”", 32, 600, WHITE,
                                        {"maxw": 1120, "hl": COL["orange_l"]})],
                 style="glass", r=18, at=("thuis", -0.3), anim="left"),
        ], header=HDR, page=1))

    # 3 · COST OF LIVING --------------------------------------------------
    S.append(Scene("s03",
        "Nog beter: uw geld is hier veel meer waard. Het dagelijks leven kost ongeveer 40 tot 60% minder dan in "
        "Nederland of België. Denk aan een diner voor twee vanaf 35 euro, en een mooie woning met drie slaapkamers "
        "vanaf zo'n 250.000 euro.",
        Background("dark", IMG + "terrace.jpg", kb=(1.04, 1.22), pan=((0.7, 0.5), (0.4, 0.5))),
        header("02 · Kosten van levensonderhoud", "Uw geld is hier\n*veel meer waard*", True, size=86) + [
            Stat(120, 470, 760, 230, "{}–{}%", [40, 60], "lager levensonderhoud dan in Nederland of België",
                 num_size=118, label_size=28, at="40", count=1.4),
            Stat(120, 750, 400, 170, "€{}–{}", [35, 60], "Culinair diner voor twee", icon="🍽️", num_size=50,
                 at="diner"),
            Stat(550, 750, 400, 170, "€{}–{}", [80, 150], "Particuliere zorgverzekering / mnd", icon="🩺",
                 num_size=50, at=("diner", 0.7)),
            Stat(980, 750, 400, 170, "€{}K", [250], "Woning met 3 slaapkamers, vanaf", icon="🏡", num_size=50,
                 at="drie"),
        ], header=HDR, page=2))

    # 4 · NEW BUILDS ------------------------------------------------------
    props = [("Portamarina Arena", "Guardamar del Segura", "€320.000", "Guardamar"),
             ("Towers III Poniente", "Benidorm · Poniente-strand", "€385.000", "Benidorm"),
             ("Sierra Cortina Sky", "Finestrat · 180° uitzicht", "€600.000", "Finestrat"),
             ("Residencial Homes II", "Algorfa · Golf Resort", "€650.000", "Algorfa")]
    els = header("03 · Nieuwbouw", "Instapklare\n*nieuwbouw*", False, size=80, maxw=780)
    els += [
        Text("*150+ gecontroleerde projecten*, getoetst door RE/MAX Inmomás en Fuster & Associates — tegen de "
             "officiële prijs van de ontwikkelaar.", 120, 425, size=26, maxw=780, color=COL["slate"], hl=COL["navy"],
             at="gecontroleerde"),
        chip(120, 555, 370, 84, "🛡️", "100% bankgarantie", at="bankgarantie", size=23),
        chip(510, 555, 390, 84, "🏗️", "10 jaar garantie", at=("bankgarantie", 0.4), size=23),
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
        "Liefhebber van nieuwbouw? U krijgt toegang tot meer dan 150 gecontroleerde projecten, tegen de "
        "officiële prijs van de ontwikkelaar en volledig met bankgarantie. Van appartementen aan het strand in "
        "Guardamar en Benidorm tot schitterende penthouses in Finestrat en golfvilla's in Algorfa.",
        Background("light"), els, header=HDR, page=3))

    # 5 · BUYING PROCESS --------------------------------------------------
    pasos = [("Uw NIE-nummer\naanvragen", "2–4 weken", "NIE"), ("Spaanse\nbankrekening", "1–2 dagen", "bankrekening"),
             ("Uw persoonlijke\nselectie", "1–2 weken", "selecteren"),
             ("Juridische\ndue diligence", "1 week", "advocaten"), ("Ondertekening\nbij notaris", "1 dag", "notaris"),
             ("Uw sleutels\nin ontvangst!", "Dezelfde dag", "sleutels")]
    els = header("04 · Aankoopproces", "Eenvoudiger dan\n*u denkt*", False, size=76)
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
        Stat(120, 790, 640, 150, "{}–{} weken", [4, 8], "Gemiddelde doorlooptijd van begin tot eind", style="navy",
             num_size=52, at="vier"),
        chip(800, 790, 1000, 150, "check", "*100% op afstand mogelijk*",
             sub="Met een volmacht — u hoeft niet naar Spanje te vliegen.", style="light", size=30, at="afstand"),
    ]
    S.append(Scene("s05",
        "En kopen is eenvoudiger dan u denkt. Wij regelen uw NIE-nummer en uw Spaanse bankrekening, selecteren "
        "woningen die echt bij u passen en onze advocaten controleren alles voordat u tekent. Daarna volgt de "
        "notaris, en uw sleutels! Meestal duurt het vier tot acht weken, en u kunt het zelfs volledig op afstand "
        "doen.",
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

    els = header("05 · Kosten & belastingen", "Duidelijke kosten,\n*geen verrassingen*", False, size=76)
    els += [
        tabla(120, 440, 810, "🏠", "Bestaande bouw", [("ITP · Overdrachtsbelasting", "9%"),
                                                       ("Notaris & Kadaster", "≈ 1,5%"), ("Advocaat", "≈ 1%")],
              "belastingen"),
        tabla(990, 440, 810, "🏗️", "Nieuwbouw", [("BTW (IVA)", "10%"), ("AJD · Zegelrecht", "1,4%"),
                                                 ("Notaris, Kadaster & Advocaat", "≈ 2,5%")],
              ("belastingen", 0.4)),
        Stat(120, 830, 560, 130, "≈ {}–{}%", [12, 14], "bovenop de koopprijs, all-in", style="navy",
             num_size=50, ny=18, at="12"),
        chip(720, 830, 1080, 130, "🏛️", "IBI onroerendezaakbelasting: €250–800 / jaar",
             sub="Aanzienlijk lager dan de gebruikelijke aanslag in Nederland of België", style="light", size=27,
             at="jaarlijkse"),
    ]
    S.append(Scene("s06",
        "Ook bij de kosten geen verrassingen. Reken op ongeveer 12 tot 14% bovenop de koopprijs voor belastingen "
        "en bijkomende kosten. En uw jaarlijkse onroerendezaakbelasting? Meestal slechts 250 tot 800 euro.",
        Background("light", bignum="05"), els, header=HDR, page=5))

    # 7 · EU RESIDENCY & TEAM ---------------------------------------------
    def socio(x, at, logo, txt):
        return Card(x, 690, 540, 230, [
            ("img", 30, 24, logo, 200, 90),
            ("line", 30, 134, 510, 134, COL["line"], 2),
            ("t", 30, 150, txt, 22, 600, COL["navy"], {"maxw": 480, "lh": 1.35}),
        ], style="white", at=at, anim="up")

    S.append(Scene("s07",
        "Wilt u hier wonen? EU-burgers hebben geen visum nodig om in Spanje te wonen; wij regelen uw "
        "NIE-nummer, EU-ingezetenschapsverklaring — het Certificado de Registro UE — en fiscale begeleiding met "
        "Fuster & Associates. En u heeft één team voor alles: RE/MAX Inmomás voor uw zoektocht, Fuster & "
        "Associates voor het juridische deel en UCI voor uw hypotheek.",
        Background("dark", IMG + "explanada.jpg", kb=(1.04, 1.22), pan=((0.6, 0.4), (0.4, 0.6)), veil="full"),
        header("06 · EU-verblijf & uw team", "Eén team voor\n*alles*", True, size=86) + [
            chip(120, 470, 580, 150, "🇪🇺", "Geen visum voor EU-burgers",
                 sub="Vrij wonen · Certificado de Registro UE", style="glass", size=27, at="visum"),
            chip(740, 470, 620, 150, "📋", "NIE & fiscale begeleiding",
                 sub="EU-registratie & fiscaal advies met Fuster & Associates", style="glass", size=27, at="fiscale"),
            socio(120, "Inmomás", REC + "remax-inmomas.png", "Zoektocht & onderhandeling · 30+ jaar"),
            socio(690, "juridische", REC + "fuster.png", "Juridisch, NIE, EU-registratie & belastingen · 25+ jaar"),
            socio(1260, "hypotheek", REC + "uci.png", "Hypotheken voor niet-ingezetenen tot 70% LTV"),
        ], header=HDR, page=6))

    # 8 · NEXT STEP -------------------------------------------------------
    S.append(Scene("s08",
        "Klaar voor de volgende stap? Plan een gratis en vrijblijvend videogesprek met ons in. Wij helpen u graag "
        "uw plek onder de zon te vinden.",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("07 · Uw volgende stap", "Uw woning aan de Middellandse Zee\n*wacht op u*", True, size=78,
               maxw=1500) + [
            Card(120, 520, 1000, 240, [
                ("tr", 40, 36, "UW DIRECTE CONTACTPERSOON", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Directeur Internationale Expansie", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="Plan", anim="left"),
            Card(1160, 520, 640, 240, [
                ("t", 40, 44, "Plan uw gratis\nvideogesprek", 40, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="gratis", anim="right"),
            Text("Wij helpen u graag *uw plek onder de zon* te vinden.", 120, 820, size=34, weight=500, color=SOFT,
                 hl=COL["orange_l"], maxw=1600, at="graag"),
        ], header=HDR, page=7))

    # 9 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s09", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Uw woning aan de Middellandse Zee, met één team aan uw zijde.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
