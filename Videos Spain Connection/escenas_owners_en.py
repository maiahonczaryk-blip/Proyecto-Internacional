"""Owners Video (EN) — Sell your property to the world with RE/MAX Inmomás & The Spain Connection."""
import motor
from motor import (COL, Background, Card, Logo, Pill, Scene, Stat, Text, Title, chip, header, step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.65, 0.6, "en"

VOZ = "en-US-AvaMultilingualNeural"
RATE = "+0%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.30
ARCHIVO = "Property_Owners_The_Spain_Connection_EN.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
OBRA = REC + "obra-nueva/"
FLAGS = "Videos Spain Connection/flags/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "RE/MAX Inmomás · The Spain Connection"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "If you own a home on the Costa Blanca, imagine showing it not just here in Spain, but directly to "
        "buyers around the world. Welcome to The Spain Connection, the international division of Remax Inmomás.",
        Background("dark", IMG + "villa-sea.jpg", kb=(1.0, 1.18), pan=((0.5, 0.4), (0.5, 0.58))),
        [
            Pill("For property owners in Spain · RE/MAX Inmomás", 120, 225, at=-0.3),
            Title("Your property,\nin front of *the world*", 120, 305, size=104, maxw=1450, at=0.0, stagger=0.14),
            Text("The leading force on the Costa Blanca, paired with an *international network of brokers and "
                 "agents* presenting your home in 50+ countries.", 120, 560, size=31, maxw=1050,
                 color=SOFT, hl=COL["orange_l"], at="world"),
            Stat(120, 740, 360, 180, "{}+", [35], "years of experience on the Costa Blanca", at="Spain"),
            Stat(510, 740, 360, 180, "{}", [5], "strategic offices", at="The"),
            Stat(900, 740, 360, 180, "{}+", [130], "local real estate agents", at="division"),
            Card(1320, 740, 480, 180, [
                ("img", 45, 26, REC + "remax-inmomas.png", 390, 128),
            ], style="white", r=22, at="international", anim="right"),
        ]))

    # 2 · LOCAL STRENGTH --------------------------------------------------
    S.append(Scene("s02",
        "It all starts with the peace of mind of being in great hands. With Remax Inmomás, you have over "
        "thirty-five years of experience, five offices, and more than one hundred and thirty agents working "
        "every day for your home across the Costa Blanca.",
        Background("dark", OBRA + "palmanova-1.jpg", kb=(1.03, 1.18), pan=((0.45, 0.4), (0.55, 0.6))),
        header("01 · Local strength", "The leading force\non the *Costa Blanca*", True, size=86) + [
            Card(1340, 155, 460, 175, [
                ("img", 35, 22, REC + "remax-inmomas.png", 390, 131),
            ], style="white", r=22, at="hands", anim="right"),
            Stat(120, 500, 530, 220, "{}+", [35], "Years of experience and local leadership", icon="🏆",
                 num_size=76, at="thirty"),
            Stat(695, 500, 530, 220, "{}", [5], "Offices covering the entire Costa Blanca", icon="🏢",
                 num_size=76, at="five"),
            Stat(1270, 500, 530, 220, "{}+", [130], "Dedicated agents protecting your property's value", icon="🤝",
                 num_size=76, at="hundred"),
            chip(120, 785, 1680, 105, "📍", "*Unmatched local coverage* — expert valuation, editorial "
                 "presentation and direct reach to domestic buyers.", style="glass", size=26, at="Costa"),
        ], header=HDR, page=1))

    # 3 · ONE STEP FURTHER: THE SPAIN CONNECTION --------------------------
    flujo = [
        ("Your home at Inmomás", "We craft *luxury photography and editorial materials* ready for the global "
         "stage.", "step", "Costa Blanca"),
        ("The Spain Connection", "Your property enters our B2B platform and *connects in real time* with our "
         "network.", "Spain", "Global Platform"),
        ("Brokers worldwide", "Trusted agencies and advisors abroad *showcase your home* directly to their "
         "buyers.", "abroad", "Active Selling"),
    ]
    els = header("02 · One step further", "From the Costa Blanca\n*straight to the world*", True, size=82)
    els.append(Card(1120, 150, 680, 195, [
        ("rect", 0, 0, 8, 195, COL["orange"], 0),
        ("t", 36, 24, "1 in every 2", 58, 800, COL["orange"]),
        ("t", 36, 102, "properties in the province of Alicante\nis bought by a foreign buyer.", 24, 560, WHITE,
         {"maxw": 610, "lh": 1.35}),
    ], style="glass", r=20, at="Alicante", anim="right"))
    for i, (t, b, k, tag) in enumerate(flujo):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 300, i + 1, t, b, style="glass", tag=tag, tsize=29, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 560, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    etapas = ["Your property", "Bespoke dossier", "Global brokers", "Direct buyer", "VIP tour", "Sold!"]
    px = 120
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 805, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=16,
                        at=("abroad", 0.2 + i * 0.18), anim="up", dist=20))
        px += int(motor.tracked_len(e.upper(), motor.font(16, 720), 16 * 0.16) + 32) + 10
        if i < 5:
            els.append(Text("→", px - 2, 806, size=24, weight=700, color=COL["orange_l"],
                            at=("abroad", 0.28 + i * 0.18), anim="fade"))
            px += 28
    S.append(Scene("s03",
        "In the province of Alicante, one in every two properties is bought by a foreign buyer. That is why we "
        "take it one step further. With The Spain Connection, we connect your home directly with brokers and "
        "agents abroad.",
        Background("navy"), els, header=HDR, page=2))

    # 4 · DOSSIERS & ACTIVE SELLING ---------------------------------------
    tarjetas = [
        ("Bespoke dossiers", "📄", "Each international advisor receives refined, co-branded dossiers in their "
         "language to present your home.", "dossiers"),
        ("Private briefings", "💻", "Your property is actively featured in one-on-one client sessions and "
         "exclusive buyer webinars.", "sessions"),
        ("High-intent buyers", "🎯", "We reach families and investors already looking to buy in Spain, rather "
         "than waiting on portals.", "clients"),
    ]
    els = header("03 · Curated presentation", "Your home in *dossiers*\naround the world", True, size=76)
    for i, (t, ic, b, k) in enumerate(tarjetas):
        els.append(Card(120 + i * 575, 445, 530, 395, [
            ("e", 34, 34, ic, 56),
            ("t", 34, 118, t, 31, 780, WHITE),
            ("line", 34, 178, 496, 178, (255, 255, 255, 60), 2),
            ("t", 34, 208, b, 24, 480, SOFT, {"maxw": 462, "lh": 1.48}),
        ], style="glass", accent=COL["orange"] if i == 1 else COL["blue"], accent_side="top", at=k, anim="up"))
    els.append(chip(120, 880, 1680, 78, "✨", "*Thoughtful, active promotion* — your home presented "
                    "personally to qualified international buyers.", style="glass", size=23,
                    at="clients"))
    S.append(Scene("s04",
        "We don't just wait for someone to scroll past a listing. Those advisors actively present your home. They "
        "use bespoke dossiers with their own brand, and host private sessions with high-intent clients.",
        Background("dark", IMG + "terrace.jpg", kb=(1.02, 1.16), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=3))

    # 5 · 50+ COUNTRIES WITH FLAGS ----------------------------------------
    paises = [
        ("us", "United States"), ("ca", "Canada"), ("pr", "Puerto Rico"), ("mx", "Mexico"),
        ("ar", "Argentina"), ("co", "Colombia"), ("ve", "Venezuela"), ("cl", "Chile"),
        ("br", "Brazil"), ("fr", "France"), ("be", "Belgium"), ("nl", "Netherlands"),
        ("ch", "Switzerland"), ("de", "Germany"), ("it", "Italy"), ("gb", "United Kingdom"),
        ("ie", "Ireland"), ("se", "Sweden"), ("no", "Norway"), ("dk", "Denmark"),
        ("pt", "Portugal"), ("ua", "Ukraine"), ("bg", "Bulgaria"), ("ae", "UAE"),
    ]
    els = header("04 · International reach", "Your home across *50+*\nworldwide markets", True, size=74)
    for i, (code, nombre) in enumerate(paises):
        col = i % 6
        row = i // 6
        x = 120 + col * 285
        y = 435 + row * 105
        els.append(Card(x, y, 265, 88, [
            ("img", 14, 16, FLAGS + f"{code}.png", 56, 56),
            ("t", 82, 30, nombre, 21, 650, WHITE),
        ], style="glass", r=16, at=("countries", i * 0.14), anim="up", dist=18))
    els.append(chip(120, 880, 1680, 74, "🌐", "*50+ connected countries* with agencies and advisors presenting "
                    "Costa Blanca properties every day.", style="glass", size=23, at="Emirates"))
    S.append(Scene("s05",
        "That way, your property reaches more than fifty countries. From the United States, Canada, Puerto Rico, "
        "or Mexico, to Argentina, Colombia, Venezuela, Chile, and Brazil. And across Europe and the Middle East: "
        "France, Belgium, the Netherlands, Switzerland, Germany, Italy, the UK, Ireland, Sweden, Ukraine, "
        "Bulgaria, Poland, Algeria, and the United Arab Emirates.",
        Background("navy"), els, header=HDR, page=4))

    # 6 · NO BARRIERS FOR THE BUYER ---------------------------------------
    socios = [
        (REC + "remax-inmomas.png", "End-to-end care", "We coordinate private viewings, negotiation and closing "
         "with your advisor.", "buyer"),
        (REC + "fuster.png", "Legal & tax", "Fuster & Associates handles NIE, contracts, power of attorney and "
         "notary.", "Fuster"),
        (REC + "uci.png", "Financing", "U.C.I. provides non-resident mortgages up to 70% LTV.", "mortgages"),
        (REC + "holidays.png", "After-sales", "Inmomás Holidays manages styling, furnishing and rental "
         "yield.", "tours"),
    ]
    els = header("05 · Seamless closing", "Removing every barrier\n*so you sell with ease*", False, size=76)
    for i, (lg, area, txt, k) in enumerate(socios):
        els.append(Card(120 + i * 425, 440, 400, 390, [
            ("img", 30, 30, lg, 340, 110),
            ("line", 30, 170, 370, 170, COL["line"], 2),
            ("tr", 30, 196, area.upper(), 17, 720, COL["blue"], 2.6),
            ("t", 30, 236, txt, 23, 480, COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], at=k, accent=COL["orange"] if i == 3 else COL["blue"], accent_side="top"))
    S.append(Scene("s06",
        "And when the right buyer appears, our team removes every barrier. Legal and tax guidance with Fuster and "
        "Associates, non-resident mortgages with U.C.I., private VIP tours, and closing at the notary.",
        Background("light", bignum="05"), els, header=HDR, page=5))

    # 7 · YOUR DIRECT CONTACT ---------------------------------------------
    S.append(Scene("s07",
        "Put the strength of Remax Inmomás and the reach of our global network to work for your home. Let's talk "
        "today and bring your property to the audience it deserves.",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("06 · Let's talk", "Bring your property\n*to the world it deserves*", True, size=80, maxw=1500) + [
            chip(120, 480, 820, 130, "🏡", "Thinking of selling?",
                 sub="We design a bespoke local and international marketing plan for your home.", style="glass",
                 size=29, at="strength"),
            chip(980, 480, 820, 130, "🌍", "Local power + global reach",
                 sub="35+ years, 5 offices & 130+ agents + brokers in 50+ countries.", style="glass",
                 size=29, at="global"),
            Card(120, 660, 1000, 240, [
                ("tr", 40, 36, "YOUR DIRECT CONTACT", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Broker & Managing Director · RE/MAX Inmomás", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="talk", anim="left"),
            Card(1160, 660, 640, 240, [
                ("t", 40, 44, "Sell with\nThe Spain Connection", 38, 780, WHITE, {"lh": 1.14}),
                ("t", 40, 166, "www.remaxinmomas.com", 25, 650, WHITE),
            ], style="orange", at="deserves", anim="right"),
        ], header=HDR, page=6))

    # 8 · BRAND CLOSING ---------------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("RE/MAX Inmomás & The Spain Connection — Your property, in front of buyers around the world.",
             220, 660, size=32, weight=500, color=SOFT, maxw=1480, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
