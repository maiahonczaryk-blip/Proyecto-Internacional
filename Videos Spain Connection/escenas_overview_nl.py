"""Video 5 (NL) — Wat is The Spain Connection? · Algemeen overzicht · korte, warme, dynamische versie."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Stat, Text, Title, chip, header, step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "nl-NL-FennaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "What_is_The_Spain_Connection_NL.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "The Spain Connection"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hallo, en welkom bij The Spain Connection! Wij zijn de internationale divisie van RE/MAX Inmomás, aan "
        "de prachtige Costa Blanca in Spanje. Onze missie is simpel: kopers en vastgoedprofessionals uit "
        "Nederland, België en Europa eenvoudig en veilig verbinden met Spanje.",
        Background("dark", B2C + "alicante_premium_hero.png", kb=(1.0, 1.2), pan=((0.5, 0.35), (0.5, 0.6))),
        [
            Pill("door RE/MAX Inmomás · Costa Blanca, Spanje", 120, 240, at=-0.3),
            Title("Uw brug\nnaar *Spanje*", 120, 320, size=110, maxw=1400, at=0.0, stagger=0.14),
            Text("Kopers en vastgoedprofessionals uit Nederland, België en Europa verbinden met Spanje — "
                 "*eenvoudig en veilig*.", 120, 570, size=32, maxw=1000, color=SOFT, hl=COL["orange_l"], at="missie"),
            Stat(120, 745, 360, 175, "{}+", [30], "jaar RE/MAX Inmomás aan de Costa Blanca",
                 at="internationale"),
            Stat(510, 745, 360, 175, "{}", [4], "kantoren aan de Costa Blanca", at="Costa"),
            Stat(900, 745, 360, 175, "{}+", [115], "lokale vastgoedmakelaars", at="prachtige"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at="verbinden", anim="right"),
        ]))

    # 2 · WHY SPAIN -------------------------------------------------------
    S.append(Scene("s02",
        "Waarom Spanje? Meer dan 320 zonnige dagen per jaar, een kostenplaatje voor levensonderhoud dat 40 tot "
        "60% lager ligt dan in Nederland of België, het gezondste land ter wereld en vluchten door heel Europa. Geen "
        "wonder dat zoveel Nederlanders en Belgen verliefd worden op de Costa Blanca.",
        Background("dark", IMG + "promenade.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Waarom Spanje", "Zon, besparing en\n*een beter leven*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Zonnige dagen per jaar", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{}–{}%", [40, 60], "Lager levensonderhoud dan in Nederland of België", icon="💶",
                 num_size=70, at="40"),
            Stat(960, 520, 400, 200, "Nº {}", [1], "Gezondste land (Bloomberg)", icon="🏥", num_size=70,
                 at="gezondste"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Vluchtverbindingen vanaf Alicante", icon="✈️", num_size=70,
                 at="vluchten"),
            Card(120, 790, 1200, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "Veilige, beloopbare steden · Blauwe Vlag-stranden · *vrij "
                                        "wonen in de EU*", 32, 600, WHITE,
                                        {"maxw": 1120, "hl": COL["orange_l"]})],
                 style="glass", r=18, at="wonder", anim="left"),
        ], header=HDR, page=1))

    # 3 · HOW IT WORKS ----------------------------------------------------
    flujo = [("Professionals & kopers", "Brokers, makelaars, ambassadors en partners in Nederland, België en "
              "Europa *verbinden hun klanten*.", "Professionals", "Nederland, België & EU"),
             ("Ons platform", "Elke doorverwijzing wordt *in realtime gevolgd* — vanaf de allereerste klik tot "
              "aan de notaris.", "platform", "The Spain Connection"),
             ("Ons team in Spanje", "Webinars, VIP-tours, juridisch, hypotheken en oplevering — *volledig ter "
              "plaatse* in Alicante.", "team", "Costa Blanca")]
    els = header("02 · Hoe het werkt", "Eén brug,\n*van begin tot eind*", True, size=84)
    for i, (t, b, k, tag) in enumerate(flujo):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 300, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 560, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    etapas = ["Webinar", "Selectie", "VIP-bezoek", "Bod", "Notaris", "Sleutels!"]
    px = 120
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 800, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=17,
                        at=("sleuteloverdracht", -1.2 + i * 0.2), anim="up", dist=20))
        px += int(motor.tracked_len(e.upper(), motor.font(17, 720), 17 * 0.16) + 34) + 12
        if i < 5:
            els.append(Text("→", px - 2, 801, size=26, weight=700, color=COL["orange_l"],
                            at=("sleuteloverdracht", -1.1 + i * 0.2), anim="fade"))
            px += 30
    S.append(Scene("s03",
        "Zo werkt het. Professionals in Nederland, België en Europa verbinden hun klanten via ons platform, waar elke "
        "doorverwijzing in realtime wordt gevolgd. En ons team in Spanje regelt alles ter plaatse, van het "
        "eerste webinar tot aan de sleuteloverdracht.",
        Background("navy"), els, header=HDR, page=2))

    # 4 · PARTNERS --------------------------------------------------------
    socios = [(REC + "remax-inmomas.png", "Vastgoed", "Vindt, onderhandelt en sluit de juiste woning. 30+ "
               "jaar, 4 kantoren, 115+ makelaars.", "Inmomás"),
              (REC + "fuster.png", "Juridisch & fiscaal", "Due diligence, NIE, EU-registratie, contracten en "
               "fiscaal advies. 25+ jaar.", "Fuster"),
              (REC + "uci.png", "Hypotheken", "Hypotheken voor niet-ingezetenen tot 70% LTV, met check binnen 48 "
               "uur.", "hypotheken"),
              (REC + "holidays.png", "Vakantieverhuur", "Inrichting, toeristenvergunning en volledig beheer van "
               "vakantieverhuur.", "Holidays")]
    els = header("03 · Onze partners", "Eén team van\n*vertrouwde experts*", False, size=76)
    for i, (lg, area, txt, k) in enumerate(socios):
        els.append(Card(120 + i * 425, 440, 400, 390, [
            ("img", 30, 30, lg, 340, 110),
            ("line", 30, 170, 370, 170, COL["line"], 2),
            ("tr", 30, 196, area.upper(), 17, 720, COL["blue"], 2.6),
            ("t", 30, 236, txt, 23, 480, COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], at=k, accent=COL["orange"] if i == 3 else COL["blue"], accent_side="top"))
    S.append(Scene("s04",
        "Achter dit alles staat een team van vertrouwde partners. RE/MAX Inmomás vindt en onderhandelt over de "
        "juiste woning. Fuster & Associates verzorgt het juridische deel, EU-registratie en belastingen. UCI biedt "
        "hypotheken voor niet-ingezetenen. En Inmomás Holidays kan uw woning inrichten en verhuren.",
        Background("light", bignum="03"), els, header=HDR, page=3))

    # 5 · ROLES -----------------------------------------------------------
    roles = [("Brokers", "25%", "Een kant-en-klare Spanje-divisie voor het hele kantoor — makelaars verwijzen, "
              "het kantoor verdient.", "Brokers", "🏢"),
             ("Makelaars", "15%", "Verwijs uw eigen klanten door met een persoonlijke link en ontvang directe "
              "uitbetaling.", "Makelaars", "🤝"),
             ("Ambassadors", "15% / 25%", "Bouw een netwerk van brokers, makelaars en kopers — en verdien "
              "daaroverheen mee.", "Ambassadors", "👑"),
             ("Partners", "10%", "Relocatie-, juridische of fiscale professionals die klanten naar Spanje "
              "doorverwijzen.", "samenwerkingspartners", "🧭")]
    els = header("04 · Een rol voor iedereen", "Wie kan zich aansluiten\n*bij het netwerk*?", False, size=76)
    for i, (t, fee, b, k, e) in enumerate(roles):
        dark = i == 2
        els.append(Card(120 + i * 425, 440, 400, 400, [
            ("e", 30, 30, e, 56),
            ("t", 30, 110, t, 32, 780, WHITE if dark else COL["navy"]),
            ("t", 30, 160, fee, 46, 800, COL["orange"] if dark else COL["blue"]),
            ("line", 30, 232, 370, 232, (255, 255, 255, 60) if dark else COL["line"], 2),
            ("t", 30, 254, b, 22, 480, SOFT if dark else COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], style="navy" if dark else "light", at=k, anim="up"))
    els.append(chip(120, 875, 1680, 80, "check", "*Geen Spaanse licentie, geen kosten, geen minima* — elke "
                    "afsluiting wordt binnen 30 werkdagen per internationale overschrijving betaald.", style="ice",
                    size=23, at=("doorverwijzing", 0.3)))
    S.append(Scene("s05",
        "En er is een rol voor iedereen. Brokers krijgen een kant-en-klare Spanje-divisie en verdienen 25%. "
        "Makelaars verwijzen hun eigen klanten door en verdienen 15%. Ambassadors bouwen een heel netwerk op en "
        "verdienen daaroverheen mee. En samenwerkingspartners, zoals relocatie- of belastingadviseurs, verdienen "
        "10% op elke doorverwijzing.",
        Background("light", bignum="04"), els, header=HDR, page=4))

    # 6 · FOR BUYERS ------------------------------------------------------
    S.append(Scene("s06",
        "En voor kopers? Eén betrokken team, vanaf het eerste videogesprek tot de sleutels. Meer dan 150 "
        "gecontroleerde nieuwbouwprojecten, een helder proces van vier tot acht weken en de mogelijkheid om 100% "
        "op afstand te kopen.",
        Background("dark", B2C + "key_handover_villa.png", kb=(1.04, 1.2), pan=((0.6, 0.5), (0.4, 0.5))),
        header("05 · Voor kopers", "Vanaf het eerste gesprek\n*tot uw sleutels*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [150], "Gecontroleerde nieuwbouwprojecten", icon="🏡", num_size=70,
                 at="150"),
            Stat(540, 520, 400, 200, "{}–{}", [4, 8], "Weken · volledig aankoopproces", icon="🗓️", num_size=70,
                 at="vier"),
            Stat(960, 520, 400, 200, "{}%", [100], "Aankoop op afstand mogelijk", icon="💻", num_size=70, count=0.9,
                 at="mogelijkheid"),
            chip(120, 780, 1240, 110, "🛡️", "*Eén vast aanspreekpunt* — vastgoed, juridisch, hypotheek en "
                 "nazorg.", style="glass", size=27, at="betrokken"),
        ], header=HDR, page=5))

    # 7 · CONNECT ---------------------------------------------------------
    S.append(Scene("s07",
        "Of u nu zelf een woning koopt of anderen helpt kopen, wij verwelkomen u graag. Bezoek "
        "thespainconnection.com, en laten we u verbinden met Spanje!",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("06 · Laten we verbinden", "Uw verbinding met Spanje\n*begint hier*", True, size=80, maxw=1500) + [
            chip(120, 480, 820, 130, "🏡", "Een woning kopen?", sub="Plan een vrijblijvend, gratis videogesprek.",
                 style="glass", size=30, at="koopt"),
            chip(980, 480, 820, 130, "💼", "Bent u vastgoedprofessional?",
                 sub="Registreer gratis en kies uw profiel: Broker, Makelaar of Ambassador.", style="glass",
                 size=30, at="helpt"),
            Card(120, 660, 1000, 240, [
                ("tr", 40, 36, "UW DIRECTE CONTACTPERSOON", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Broker & Algemeen Directeur · RE/MAX Inmomás", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="verwelkomen", anim="left"),
            Card(1160, 660, 640, 240, [
                ("t", 40, 44, "Laten we u verbinden\nmet Spanje", 40, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="Bezoek", anim="right"),
        ], header=HDR, page=6))

    # 8 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Uw brug naar Spanje — voor kopers en vastgoedprofessionals.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
