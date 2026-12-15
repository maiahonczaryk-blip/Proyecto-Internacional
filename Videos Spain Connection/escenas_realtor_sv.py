"""Video 3 (SV) — Fastighetsmäklarpresentation · The Spain Connection · kort, varm och dynamisk version."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, font,
                   header, step, tracked_len)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "sv-SE-SofieNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "brokers"
VOL_MUSICA = 0.30
ARCHIVO = "Realtor_Presentation_The_Spain_Connection_SV.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Presentation för mäklare"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hej! Frågar dina kunder någonsin om att köpa bostad i Spanien? Nu kan du hjälpa dem och få betalt för "
        "det. Möt The Spain Connection: du tipsar, vi sköter allt i Spanien och du tjänar 15 procent.",
        Background("dark", IMG + "villa-sea.jpg", kb=(1.0, 1.2), pan=((0.6, 0.5), (0.35, 0.45))),
        [
            Pill("Internationell allians för mäklare", 120, 240, at=-0.3),
            Title("Tjäna på dina kunder\nsom köper *i Spanien*", 120, 320, size=96, maxw=1600, at=0.0, stagger=0.14),
            Text("Koppla dina köpare till vårt ekosystem på Costa Blanca: spårning i realtid och *15% "
                 "tipsprovision utbetald direkt till dig*.", 120, 545, size=31, maxw=1050, color=SOFT,
                 hl=COL["orange_l"], at="hjälpa"),
            Stat(120, 745, 360, 175, "{}%", [15], "Direkt utbetalning till dig vid varje avslut", at="tipsar"),
            Stat(510, 745, 360, 175, "{}%", [100], "Spårning på mäklarnivå från första klicket", at="allt"),
            Stat(900, 745, 360, 175, "€{}", [0], "Inga avgifter, licenser eller minimikrav", at="15"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at=("15", 0.4), anim="right"),
        ]))

    # 2 · THE OPPORTUNITY -------------------------------------------------
    els = header("01 · Möjligheten", "Behåll din kund —\n*och arvodet*", False, size=72, maxw=1000)
    els += [
        Text("Tusentals internationella köpare köper bostad på Spaniens medelhavskust varje år.",
             120, 410, size=28, maxw=960, color=COL["slate"], at="tusentals"),
        Card(120, 530, 960, 190, [
            ("cross", 32, 34, 44, COL["red"]),
            ("t", 96, 36, "Glappet idag", 28, 760, COL["navy"]),
            ("t", 96, 82, "Utan någon på plats i Spanien *kan din kund hamna hos en nätportal — och någon annan "
             "tar arvodet.*", 23, 450, COL["slate"],
             {"maxw": 830, "lh": 1.42, "hl": COL["red"]}),
        ], at="Utan", accent=COL["red"]),
        Card(120, 750, 960, 200, [
            ("check", 32, 34, 44, COL["green"]),
            ("t", 96, 36, "Vår nyckelfärdiga lösning", 28, 760, WHITE),
            ("t", 96, 82, "Vi sköter *100% av processen i Spanien* — och din kundkoppling är låst från första "
             "klicket.", 23, 450, SOFT, {"maxw": 830, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="sköter"),
        Photo(1140, 170, 660, 780, B2C + "happy_buyer_couple.png", kb=(1.0, 1.16), pan=((0.4, 0.4), (0.6, 0.5)),
              at=-0.2, tag="Costa Blanca · Alicante"),
    ]
    S.append(Scene("s02",
        "Varje år köper tusentals internationella köpare bostad på Spaniens medelhavskust. Utan någon på plats "
        "riskerar du att förlora kunden till en nätportal. Vi sköter hela processen i Spanien, och din kund "
        "förblir din.",
        Background("light"), els, header=HDR, page=1))

    # 3 · HOW IT WORKS ----------------------------------------------------
    eslabones = [("Du delar din länk", "Din *personliga tipslänk* kopplar varje köpare till dig — direkt "
                  "eller under en ambassadör.", "delar", "Du"),
                 ("Vi sköter 100%", "Webbinarier, VIP-resor, jurister, bolån och notarie i Alicante.",
                  "tar", "The Spain Connection"),
                 ("Du tjänar 15%", "*15% av köparsidans provision*, utbetald direkt till dig — eller via din "
                  "broker.", "får", "Din utbetalning")]
    els = header("02 · Så fungerar det", "Enkelt för dig,\n*skött av oss*", True, size=84)
    for i, (t, b, k, tag) in enumerate(eslabones):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 555, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    checks = ["Ingen spansk licens krävs", "24 månaders kundskydd", "Utbetalning inom 30 bankdagar",
              "Fungerar under en ambassadör"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("får", 0.3 + i * 0.3)))
    S.append(Scene("s03",
        "Det är väldigt enkelt. Du delar din personliga tipslänk. Vi tar hand om allt i Spanien: webbinarier, "
        "VIP-resor, jurister, bolån och notarie. Och du får 15 procent av köparsidans provision, utbetalt "
        "direkt till dig.",
        Background("dark", B2C + "vip_tour_car.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · PLATFORM --------------------------------------------------------
    feats = [("MINA KUNDER", "Direkt registrering av köpare", "mäklarportal"),
             ("SPÅRNING", "24 månaders kundskydd", "tipsat"),
             ("LIVE KANBAN", "Varje köpare, varje steg", "live"),
             ("EKONOMI", "Följ din utbetalning på 15%", "notarien")]
    els = header("03 · Mäklarportal", "Följ varje steg,\n*live*", True, size=80, maxw=760)
    for i, (tag, t, k) in enumerate(feats):
        els.append(Card(120, 440 + i * 108, 680, 92, [
            ("sq", 22, 18, i + 1, 56, COL["orange"] if i == 3 else COL["blue_l"], WHITE),
            ("tr", 100, 18, tag, 16, 720, COL["orange_l"], 2.6),
            ("t", 100, 42, t, 26, 700, WHITE),
        ], style="glass", r=18, at=k, anim="left"))
    etapas = ["Kontaktad", "Alternativ", "VIP-resa", "Bud", "Notarie", "Avslut"]
    px = 860
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 860, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=15,
                        at=("första", i * 0.16), anim="up", dist=20))
        px += int(tracked_len(e.upper(), font(15, 720), 15 * 0.16) + 30) + 12
        if i < 5:
            els.append(Text("→", px - 4, 862, size=22, weight=700, color=COL["orange_l"],
                            at=("första", i * 0.16 + 0.1), anim="fade"))
            px += 24
    els.append(Slideshow(870, 200, 930, 581, [
        (REC + "dashboard.jpg", 0.0, "Din mäklarpanel"),
        (REC + "referral.jpg", "tipsat", "Din personliga tipslänk"),
        (REC + "pipeline.jpg", "live", "Live köparpipeline"),
    ], kb=(1.0, 1.06), r=20, at=-0.2))
    S.append(Scene("s04",
        "Och du kan följa varje steg. Din mäklarportal visar varje köpare du har tipsat om, live, från första "
        "kontakten ända fram till notarien.",
        Background("navy"), els, header=HDR, page=3))

    # 5 · WHAT YOU EARN ---------------------------------------------------
    filas = [("Lägenhet i Alicante", "€350 000", "€17 500", 2625, "lägenhet"),
             ("Premiumvilla på Costa Blanca", "€600 000", "€30 000", 4500, "villa"),
             ("Lyxvilla vid havet", "€1 200 000", "€60 000", 9000, "havet")]
    els = header("04 · Vad du tjänar", "*15%* av köparsidans\nprovision, direkt till dig", False, size=66,
                 maxw=1100)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [15], "av 5% köparprovision, utbetald till dig inom 30 bankdagar",
             style="navy", num_size=96, label_size=21, at="tjäna"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "BOSTADSTYP", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PRIS", 16, 720, COL["gray"], 2.4),
            ("tr", 1010, 26, "PROVISION (5%)", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "DINA 15%", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at=("tjäna", 0.3), anim="fade"),
    ]
    for i, (n, p, c, v, k) in enumerate(filas):
        y = 545 + i * 120
        els.append(Card(120, y, 1680, 100, [
            ("e", 30, 26, ["🏢", "🏡", "🌊"][i], 46),
            ("t", 96, 30, n, 28, 700, COL["navy"]),
            ("t", 720, 32, p, 26, 600, COL["slate"]),
            ("t", 1010, 32, c, 26, 600, COL["slate"]),
        ], at=k, anim="left"))
        els.append(Stat(1480, y + 12, 300, 76, "€{}", [v], "", style="blue", num_size=38, num_color=WHITE,
                        nx=28, ny=14, at=(k, 0.5), r=16, anim="scale"))
    els.append(chip(120, 912, 1680, 70, "check", "*Behöver du utbetalning via byrå?* Vi skriver istället "
                    "ett 25%-avtal med din ansvariga broker.", style="ice", size=23, at="byrå"))
    S.append(Scene("s05",
        "Så, vad kan du tjäna? En lägenhet för 350 000 euro ger dig 2 625 euro. En villa för 600 000 euro ger "
        "4 500. Och en lyxvilla vid havet för 1,2 miljoner euro? 9 000 euro. Och om din marknad kräver det kan "
        "vi betala ut via din byrå istället.",
        Background("light"), els, header=HDR, page=4))

    # 6 · GET STARTED -----------------------------------------------------
    pasos = [("Skapa ditt mäklarkonto", "Registrera dig gratis på *thespainconnection.com* och välj profilen "
              "Mäklare.", "Skapa"),
             ("Signera ditt avtal", "Lägg till dina uppgifter och signera ditt direktavtal — eller koppla din "
              "broker.", "signera"),
             ("Dela din länk", "Skicka din länk till köpare eller bjud in dem till nästa direktsända "
              "webbinarium.", "dela")]
    els = header("05 · Kom igång", "Aktivera din Spanienlänk\n*idag*", True, size=78, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "DIN DIREKTA KOPPLING TILL SPANIEN", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & VD · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="emot", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Under 5 minuter", 34, 780, WHITE),
            ("t", 40, 86, "för att börja tipsa köpare", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="fem", anim="right"),
    ]
    S.append(Scene("s06",
        "Att komma igång tar mindre än fem minuter. Skapa ditt mäklarkonto, signera ditt avtal och dela din "
        "länk. Vi ser fram emot att välkomna dina kunder till Costa Blanca!",
        Background("dark", IMG + "aerial.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=5))

    # 7 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s07", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Du tipsar. Vi sköter Spanien. Du tjänar.", 260, 660, size=34, weight=500, color=SOFT,
             maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
