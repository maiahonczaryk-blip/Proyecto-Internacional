"""Video 1 (SV) — Köparguide · The Spain Connection · kort, varm och dynamisk version."""
import motor
from motor import (COL, Background, Card, Group, Line, Logo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "sv-SE-SofieNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "Buyers_Guide_The_Spain_Connection_SV.mp4"

IMG = "images/guia/"
PROP = "images/guia/propiedades/"
REC = "Presentación Spain Connection/_recursos/img/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Köparguide · 2026"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hej! Funderar du på en bostad i Spanien? Låt oss göra det enkelt. Här är din snabba guide till att "
        "köpa på Costa Blanca, med ett engagerat team vid din sida, hela vägen.",
        Background("dark", IMG + "portada.jpg", kb=(1.0, 1.2), pan=((0.3, 0.5), (0.7, 0.45))),
        [
            Pill("Köparguide · 2026", 120, 250, at=-0.3),
            Title("Din bostad i Spanien,\n*steg för steg*", 120, 330, size=106, maxw=1400, at=0.0, stagger=0.14),
        ]))
    S[-1].els += [
        Text("Allt du behöver för att köpa tryggt på Costa Blanca — med ett team vid din sida.",
             120, 590, size=32, maxw=940, color=SOFT, at="enkelt"),
        Stat(120, 770, 340, 150, "{}+", [320], "soldagar om året", at="Costa"),
        Stat(490, 770, 340, 150, "{}–{}", [4, 8], "veckor · hela processen", at="engagerat"),
        Stat(860, 770, 340, 150, "{}%", [100], "köp på distans möjligt", at="team"),
        Card(1290, 790, 510, 110, [("img", 30, 18, REC + "remax-inmomas.png", 140, 74),
                                   ("img", 195, 12, REC + "fuster.png", 120, 86),
                                   ("img", 350, 20, REC + "uci.png", 130, 70)],
             style="white", r=20, at="sida", anim="right"),
    ]

    # 2 · LIFESTYLE -------------------------------------------------------
    S.append(Scene("s02",
        "Först, livsstilen. Över 320 soldagar om året, vackra stränder med Blå Flagg, fantastisk mat och "
        "sjukvård i världsklass. Och hemresan är bara en flygresa bort.",
        Background("dark", IMG + "beach.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Livsstil", "Sol, hav och\n*ett bättre liv*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Soldagar om året", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{} km", [200], "stränder med Blå Flagg", icon="🏖️", num_size=70,
                 at="stränder"),
            Stat(960, 520, 400, 200, "Nr {}", [1], "Hälsosammaste landet (Bloomberg)", icon="🏥", num_size=70,
                 at="sjukvård"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Flygförbindelser från ALC", icon="✈️", num_size=70,
                 at="flygresa"),
            Card(120, 790, 1200, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "“Här är medelhavslivsstilen ingen lyx — "
                                        "*det är vardag*.”", 32, 600, WHITE,
                                        {"maxw": 1120, "hl": COL["orange_l"]})],
                 style="glass", r=18, at=("hemresan", -0.3), anim="left"),
        ], header=HDR, page=1))

    # 3 · COST OF LIVING --------------------------------------------------
    S.append(Scene("s03",
        "Ännu bättre är att pengarna räcker mycket längre här. Vardagen kostar cirka 40 till 60 procent mindre "
        "än i Sverige och Norden. Tänk dig en middag för två från 35 euro och ett fint hus med tre sovrum från "
        "omkring 250 000.",
        Background("dark", IMG + "terrace.jpg", kb=(1.04, 1.22), pan=((0.7, 0.5), (0.4, 0.5))),
        header("02 · Levnadskostnader", "Dina pengar räcker\n*mycket längre*", True, size=86) + [
            Stat(120, 470, 760, 230, "{}–{}%", [40, 60], "lägre levnadskostnader än i Sverige & Norden",
                 num_size=118, label_size=28, at="40", count=1.4),
            Stat(120, 750, 400, 170, "€{}–{}", [35, 60], "Gourmetmiddag för två", icon="🍽️", num_size=50,
                 at="middag"),
            Stat(550, 750, 400, 170, "€{}–{}", [80, 150], "Privat sjukförsäkring / mån", icon="🩺",
                 num_size=50, at=("middag", 0.7)),
            Stat(980, 750, 400, 170, "€{}K", [250], "Bostad med 3 sovrum, från", icon="🏡", num_size=50,
                 at="tre"),
        ], header=HDR, page=2))

    # 4 · NEW BUILDS ------------------------------------------------------
    props = [("Portamarina Arena", "Guardamar del Segura", "€320 000", "Guardamar"),
             ("Towers III Poniente", "Benidorm · Poniente Beach", "€385 000", "Benidorm"),
             ("Sierra Cortina Sky", "Finestrat · 180°-utsikt", "€600 000", "Finestrat"),
             ("Residencial Homes II", "Algorfa · Golf Resort", "€650 000", "Algorfa")]
    els = header("03 · Nyproduktion", "Nyckelfärdig\n*nyproduktion*", False, size=80, maxw=780)
    els += [
        Text("*150+ verifierade projekt*, granskade av RE/MAX Inmomás och Fuster & Associates — till "
             "byggherrens officiella pris.", 120, 425, size=26, maxw=780, color=COL["slate"], hl=COL["navy"],
             at="verifierade"),
        chip(120, 555, 370, 84, "🛡️", "100% bankgaranterat", at="bankgaranti", size=23),
        chip(510, 555, 390, 84, "🏗️", "10-årsgaranti", at=("bankgaranti", 0.4), size=23),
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
        "Gillar du nyproduktion? Du får tillgång till över 150 verifierade projekt, till byggherrens "
        "officiella pris och med full bankgaranti. Från strandnära lägenheter i Guardamar och Benidorm till "
        "fantastiska takvåningar i Finestrat och golfvillor i Algorfa.",
        Background("light"), els, header=HDR, page=3))

    # 5 · BUYING PROCESS --------------------------------------------------
    pasos = [("Skaffa ditt\nNIE-nummer", "2–4 veckor", "NIE"), ("Spanskt\nbankkonto", "1–2 dagar", "bankkonto"),
             ("Ditt personliga\nurval", "1–2 veckor", "urval"),
             ("Juridisk\ngranskning", "1 vecka", "jurister"), ("Signering hos\nnotarie", "1 dag", "notarien"),
             ("Få dina\nnycklar!", "Samma dag", "nycklar")]
    els = header("04 · Köpprocessen", "Enklare än\n*du tror*", False, size=76)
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
        Stat(120, 790, 640, 150, "{}–{} veckor", [4, 8], "Typisk tidslinje från start till mål", style="navy",
             num_size=52, at="fyra"),
        chip(800, 790, 1000, 150, "check", "*100% möjligt på distans*",
             sub="Med fullmakt — inget behov av att flyga till Spanien.", style="light", size=30, at="distans"),
    ]
    S.append(Scene("s05",
        "Och att köpa är enklare än du tror. Vi ordnar ditt NIE-nummer och ditt spanska bankkonto, tar fram ett "
        "urval bostäder som verkligen passar dig, och våra jurister granskar allt innan du skriver på. Sedan är "
        "det dags för notarien och dina nycklar! Det tar vanligtvis fyra till åtta veckor, och du kan till och "
        "med göra allt på distans.",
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

    els = header("05 · Kostnader & skatter", "Tydliga kostnader,\n*inga överraskningar*", False, size=76)
    els += [
        tabla(120, 440, 810, "🏠", "Begagnad bostad", [("ITP · Överlåtelseskatt", "9%"),
                                                      ("Notarie & fastighetsregister", "≈ 1,5%"),
                                                      ("Jurist", "≈ 1%")], "skatter"),
        tabla(990, 440, 810, "🏗️", "Nyproduktion", [("Moms (IVA)", "10%"), ("AJD · Stämpelskatt", "1,4%"),
                                                    ("Notarie, register & jurist", "≈ 2,5%")], ("skatter", 0.4)),
        Stat(120, 830, 560, 130, "≈ {}–{}%", [12, 14], "utöver priset, allt inkluderat", style="navy",
             num_size=50, ny=18, at="12"),
        chip(720, 830, 1080, 130, "🏛️", "IBI fastighetsskatt: €250–800 / år",
             sub="Betydligt lägre än i många nordiska och europeiska länder", style="light", size=27,
             at="årliga"),
    ]
    S.append(Scene("s06",
        "Inga överraskningar kring kostnaderna heller. Räkna med ungefär 12 till 14 procent utöver "
        "köpeskillingen för skatter och avgifter. Och den årliga fastighetsskatten? Vanligtvis bara 250 till "
        "800 euro.",
        Background("light", bignum="05"), els, header=HDR, page=5))

    # 7 · EU RESIDENCY & TEAM ---------------------------------------------
    def socio(x, at, logo, txt):
        return Card(x, 690, 540, 230, [
            ("img", 30, 24, logo, 200, 90),
            ("line", 30, 134, 510, 134, COL["line"], 2),
            ("t", 30, 150, txt, 22, 600, COL["navy"], {"maxw": 480, "lh": 1.35}),
        ], style="white", at=at, anim="up")

    S.append(Scene("s07",
        "Vill du bo här? Svenska och EU-medborgare behöver inget visum för att bo i Spanien; vi hjälper er med "
        "NIE-nummer, EU-registrering — Certificado de Registro UE — och skatterådgivning. Och du får ett enda "
        "team för allt: RE/MAX Inmomás för din bostadssökning, Fuster & Associates för juridik och UCI för ditt "
        "bolån.",
        Background("dark", IMG + "explanada.jpg", kb=(1.04, 1.22), pan=((0.6, 0.4), (0.4, 0.6)), veil="full"),
        header("06 · EU-vistelse & ditt team", "Ett team för\n*allt du behöver*", True, size=86) + [
            chip(120, 470, 580, 150, "🇪🇺", "Inget visum för EU-medborgare",
                 sub="Fri rörlighet · Certificado de Registro UE", style="glass", size=27, at="visum"),
            chip(740, 470, 620, 150, "📋", "NIE & skatterådgivning",
                 sub="EU-registrering & juridik med Fuster & Associates", style="glass", size=27,
                 at="skatterådgivning"),
            socio(120, "Inmomás", REC + "remax-inmomas.png", "Bostadssökning & förhandling · 30+ år"),
            socio(690, "Fuster", REC + "fuster.png", "Juridik, NIE, EU-registrering & skatt · 25+ år"),
            socio(1260, "bolån", REC + "uci.png", "Bolån för icke-bosatta upp till 70% belåningsgrad"),
        ], header=HDR, page=6))

    # 8 · NEXT STEP -------------------------------------------------------
    S.append(Scene("s08",
        "Så, redo för nästa steg? Boka ett kostnadsfritt, förutsättningslöst videosamtal med oss. Vi hjälper "
        "dig gärna att hitta din plats i solen.",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("07 · Ditt nästa steg", "Ditt hem vid Medelhavet\n*väntar på dig*", True, size=78,
               maxw=1500) + [
            Card(120, 520, 1000, 240, [
                ("tr", 40, 36, "DIN DIREKTA KONTAKT", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Internationell expansionschef", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="Boka", anim="left"),
            Card(1160, 520, 640, 240, [
                ("t", 40, 44, "Boka ditt gratis\nvideosamtal", 40, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="kostnadsfritt", anim="right"),
            Text("Vi hjälper dig gärna att hitta *din plats i solen*.", 120, 820, size=34, weight=500, color=SOFT,
                 hl=COL["orange_l"], maxw=1600, at="gärna"),
        ], header=HDR, page=7))

    # 9 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s09", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Ditt hem vid Medelhavet, med ett team vid din sida.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
