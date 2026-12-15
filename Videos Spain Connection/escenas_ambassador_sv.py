"""Video 4 (SV) — Internationell ambassadörspresentation · The Spain Connection · kort, varm och dynamisk version."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "sv-SE-SofieNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.30
ARCHIVO = "Ambassador_Presentation_The_Spain_Connection_SV.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Ambassadörsprogram"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hej! Känner du brokers, fastighetsmäklare eller investerare som älskar Spanien? Då är det här för dig. "
        "Bli internationell ambassadör för The Spain Connection och bygg ditt eget fastighetsnätverk mot Spanien.",
        Background("dark", IMG + "cover-sunset.jpg", kb=(1.0, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        [
            Pill("Exklusivt ambassadörsprogram", 120, 240, at=-0.3),
            Title("Bygg ditt eget\ninternationella *nätverk*", 120, 320, size=96, maxw=1600, at=0.0, stagger=0.14),
            Text("Bygg ditt paraply av brokers, mäklare, samarbetspartners och köpare — och tjäna *15% i hela "
                 "ditt nätverk, eller 25% på direkta köpare*.", 120, 545, size=31, maxw=1080, color=SOFT,
                 hl=COL["orange_l"], at="älskar"),
            Stat(120, 745, 360, 175, "{}% / {}%", [15, 25], "Nätverksarvode · arvode för direktköpare",
                 at="ambassadör"),
            Stat(510, 745, 360, 175, "{}", [4], "Kanaler: brokers, mäklare, partners & köpare",
                 at="bygg"),
            Stat(900, 745, 360, 175, "{}%", [100], "Paraplyspårning i flera nivåer", at="fastighetsnätverk"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at=("fastighetsnätverk", 0.5), anim="right"),
        ]))

    # 2 · THE ROLE --------------------------------------------------------
    els = header("01 · Rollen", "En dörröppnare,\n*inte en mäklare*", False, size=76, maxw=1000)
    els += [
        Text("En affärsinriktad tillväxtpartner som öppnar dörrar på sin hemmamarknad — och tjänar på varje "
             "avslut i sitt nätverk.", 120, 410, size=28, maxw=960, color=COL["slate"], at="dörröppnare"),
        Card(120, 540, 960, 190, [
            ("e", 32, 32, "🤝", 48),
            ("t", 100, 36, "Du öppnar dörrarna", 28, 760, COL["navy"]),
            ("t", 100, 82, "Presentera alliansen för *mäklarbyråer, mäklarteam, samarbetspartners och "
             "investerare* med vårt färdiga material.", 23, 450, COL["slate"],
             {"maxw": 820, "lh": 1.42, "hl": COL["blue"]}),
        ], at="dörrar", accent=COL["blue"]),
        Card(120, 760, 960, 190, [
            ("e", 32, 32, "☀️", 48),
            ("t", 100, 36, "Vi sköter allt i Spanien", 28, 760, WHITE),
            ("t", 100, 82, "Webbinarier, VIP-resor, juridik, bolån och tillträde — *skött av vårt team i "
             "Alicante*.", 23, 450, SOFT, {"maxw": 820, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="Alicante"),
        Photo(1140, 170, 660, 780, REC + "espana.jpg", kb=(1.0, 1.14), pan=((0.5, 0.3), (0.5, 0.6)),
              at=-0.2, tag="Alicante · Costa Blanca"),
    ]
    S.append(Scene("s02",
        "Som ambassadör är du en dörröppnare, inte en mäklare. Du öppnar dörrar på din marknad, och vårt team i "
        "Alicante sköter allt annat: webbinarier, VIP-resor, juridik, bolån och tillträde.",
        Background("light"), els, header=HDR, page=1))

    # 3 · GROWTH CHANNELS -------------------------------------------------
    canales = [("Mäklarbyråer · 25%", "Anslut hela kontor. Deras mäklare och kopplade partners *spåras under "
                "ditt paraply*.", "mäklarbyråer", "Kanal 1"),
               ("Mäklare 15% · Partners 10%", "Koppla direktanslutna fastighetsmäklare samt omlokaliserings-, "
                "juridik- eller skattepartners.", "fastighetsmäklare", "Kanal 2"),
               ("Direkta köpare · 25%", "Tipsa om en köpare själv och *tjäna hela 25%* istället för 15%.",
                "direkt", "Kanal 3")]
    els = header("02 · Ditt paraply", "Tre sätt att\n*växa ditt nätverk*", True, size=82)
    for i, (t, b, k, tag) in enumerate(canales):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=29, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
    checks = ["Ingen spansk licens krävs", "Partners behåller 100% av sitt arvode",
              "Automatisk spårning i flera nivåer", "Inga avgifter eller kvoter"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("samarbetspartners", 0.4 + i * 0.35)))
    S.append(Scene("s03",
        "Du kan bygga ditt paraply på tre sätt. Anslut hela mäklarbyråer, som tjänar 25 procent. Koppla "
        "fastighetsmäklare till 15 procent och samarbetspartners till 10 procent. Eller tipsa om en köpare "
        "direkt, så tjänar du hela 25 procent själv.",
        Background("dark", B2C + "advisory_team_meeting.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · YOUR INCOME -----------------------------------------------------
    filas = [("Lansering", "Direktkontakter + första partners", "3 / år", 9000, "Tre"),
             ("Växande paraply", "3–4 aktiva mäklarbyråer", "8 / år", 24000, ("Tre", 1.2)),
             ("Etablerat regionalt nätverk", "Brokers, mäklare & köpare", "15 / år", 45000, "Femton")]
    els = header("03 · Din intäkt", "Bygg det en gång,\n*tjäna på varje avslut*", False, size=68, maxw=1100)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [15], "netto på varje avslut i ditt nätverk — partners behåller 100% "
             "av sitt arvode", style="navy", num_size=96, label_size=21, at="netto"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "NÄTVERKSFAS", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PROFIL", 16, 720, COL["gray"], 2.4),
            ("tr", 1110, 26, "AVSLUT", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "DINA 15% NETTO", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at="genomsnittlig", anim="fade"),
    ]
    for i, (n, p, c, v, k) in enumerate(filas):
        y = 545 + i * 120
        els.append(Card(120, y, 1680, 100, [
            ("e", 30, 26, ["🌱", "📈", "👑"][i], 46),
            ("t", 96, 30, n, 28, 700, COL["navy"]),
            ("t", 720, 33, p, 23, 500, COL["slate"]),
            ("t", 1110, 32, c, 26, 600, COL["slate"]),
        ], at=k, anim="left"))
        els.append(Stat(1480, y + 12, 300, 76, "€{}", [v], "", style="blue", num_size=38, num_color=WHITE,
                        nx=28, ny=14, at=(k[0], k[1] + 0.5) if isinstance(k, tuple) else (k, 0.5), r=16,
                        anim="scale"))
    els.append(chip(120, 912, 1680, 70, "check", "*€400 000 i genomsnittlig försäljning → €3 000 netto per "
                    "avslut*, utbetalt inom 30 bankdagar efter notarie.", style="ice", size=23, at="per"))
    S.append(Scene("s04",
        "Och här är det bästa. Du tjänar 15 procent netto på varje avslut i ditt nätverk, och dina partners "
        "förlorar aldrig en enda krona av sitt. Med en genomsnittlig försäljning på 400 000 euro blir det "
        "3 000 euro per avslut. Tre avslut om året är 9 000. Femton avslut? 45 000 euro.",
        Background("light"), els, header=HDR, page=3))

    # 5 · PORTAL & WEBINARS -----------------------------------------------
    feats = [("HUVUDLÄNK", "Länkar för varje partnertyp", "partner"),
             ("FLERNIVÅ", "Varje köpare spåras till dig", "köpare"),
             ("EKONOMI", "Pipeline, arvoden & Excel-export", "arvode"),
             ("WEBBINARIER", "B2B- & köparwebbinarier, VIP-resor", "webbinarieserier")]
    els = header("04 · Ambassadörsportal", "Se hela ditt\nnätverk, *live*", True, size=80, maxw=760)
    for i, (tag, t, k) in enumerate(feats):
        els.append(Card(120, 440 + i * 108, 680, 92, [
            ("sq", 22, 18, i + 1, 56, COL["orange"] if i == 3 else COL["blue_l"], WHITE),
            ("tr", 100, 18, tag, 16, 720, COL["orange_l"], 2.6),
            ("t", 100, 42, t, 26, 700, WHITE),
        ], style="glass", r=18, at=k, anim="left"))
    els += [
        Pill("“Beyond Borders” · B2B-webbinarier", 870, 860, fill=(255, 255, 255, 46), size=15,
             at="branschfolk", anim="up", dist=20),
        Pill("“Spain Unlocked” · köparwebbinarier", 1300, 860, fill=COL["orange"], size=15, at="köpare#2",
             anim="up", dist=20),
        Slideshow(870, 200, 930, 581, [
            (REC + "dashboard.jpg", 0.0, "Ambassadörspanel"),
            (REC + "pipeline.jpg", "arvode", "Live pipeline & arvoden"),
            (REC + "webinar_call.jpg", "webbinarieserier", "Direktsända webbinarier"),
        ], kb=(1.0, 1.06), r=20, at=-0.2),
    ]
    S.append(Scene("s05",
        "Du ser allt i din ambassadörsportal: varje partner, varje köpare och varje arvode, live. Och vi driver "
        "allt med två direktsända webbinarieserier, en för branschfolk och en för köpare, plus VIP-resor till "
        "Alicante.",
        Background("navy"), els, header=HDR, page=4))

    # 6 · GET STARTED -----------------------------------------------------
    pasos = [("Aktivera din profil", "Besök *thespainconnection.com* så aktiverar vårt ledningsteam ditt "
              "konto.", "Aktivera"),
             ("Signera ditt avtal", "Lägg till skatte- och bankuppgifter för att formalisera ditt 15% "
              "B2B-avtal.", "signera"),
             ("Dela dina 4 länkar", "Presentera alliansen för brokers, mäklare och partners — och koppla på våra "
              "webbinarier.", "dela")]
    els = header("05 · Kom igång", "Bli ambassadör\n*idag*", True, size=80, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "INTERNATIONELL EXPANSIONSLEDNING", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & VD · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="ledningsteam", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Ta täten", 34, 780, WHITE),
            ("t", 40, 86, "med fullt stöd från Alicante", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="stötta", anim="right"),
    ]
    S.append(Scene("s06",
        "Redo att ta täten? Aktivera din profil, signera ditt avtal och börja dela dina länkar. Vårt "
        "ledningsteam i Alicante finns här för att stötta dig i varje steg.",
        Background("dark", IMG + "castle.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=5))

    # 7 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s07", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Bygg ditt nätverk en gång. Tjäna på varje avslut.", 260, 660, size=34, weight=500, color=SOFT,
             maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
