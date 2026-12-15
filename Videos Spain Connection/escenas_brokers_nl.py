"""Video 2 (NL) — Broker Presentatie · The Spain Connection · korte, warme, dynamische versie."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, font,
                   header, step, tracked_len)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "nl-NL-FennaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "brokers"
VOL_MUSICA = 0.30
ARCHIVO = "Broker_Presentation_The_Spain_Connection_NL.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Broker Presentatie"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hallo! Dromen uw klanten over Spanje? Dan is dit iets voor u. Maak kennis met The Spain Connection: uw "
        "kant-en-klare internationale divisie in Spanje. Geen kosten, geen overhead en geen risico.",
        Background("dark", REC + "portada.jpg", kb=(1.0, 1.2), pan=((0.6, 0.5), (0.35, 0.45))),
        [
            Pill("Internationale makelaarsalliantie", 120, 240, at=-0.3),
            Title("Uw kant-en-klare internationale\ndivisie *in Spanje*", 120, 320, size=92, maxw=1600, at=0.0,
                  stagger=0.14),
            Text("Verbind uw makelaars met ons ecosysteem aan de Costa Blanca: realtime tracking en *25% van de "
                 "koperscommissie* uitbetaald aan uw kantoor.", 120, 545, size=31, maxw=1050, color=SOFT,
                 hl=COL["orange_l"], at="Dromen"),
            Stat(120, 745, 360, 175, "{}%", [25], "Koperscommissie voor uw kantoor", at="klare"),
            Stat(510, 745, 360, 175, "{}%", [100], "Realtime tracking voor kantoor & makelaar", at="divisie"),
            Stat(900, 745, 360, 175, "€{}", [0], "Nul kosten, licenties of vaste lasten", at="kosten"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at="risico", anim="right"),
        ]))

    # 2 · THE OPPORTUNITY -------------------------------------------------
    els = header("01 · De kans", "Verzilver de deal —\n*verlies* hem niet", False, size=72, maxw=1000)
    els += [
        Text("Elk jaar kopen duizenden Nederlandse, Belgische en internationale kopers aan de Spaanse Middellandse Zeekust.",
             120, 410, size=28, maxw=960, color=COL["slate"], at="duizenden"),
        Card(120, 530, 960, 190, [
            ("cross", 32, 34, 44, COL["red"]),
            ("t", 96, 36, "Het probleem vandaag", 28, 760, COL["navy"]),
            ("t", 96, 82, "De meeste kantoren hebben niemand ter plaatse in Spanje. *De klant gaat alleen verder — "
             "en een ander kantoor wordt betaald.*", 23, 450, COL["slate"],
             {"maxw": 830, "lh": 1.42, "hl": COL["red"]}),
        ], at="Maar", accent=COL["red"]),
        Card(120, 750, 960, 200, [
            ("check", 32, 34, 44, COL["green"]),
            ("t", 96, 36, "Onze kant-en-klare oplossing", 28, 760, WHITE),
            ("t", 96, 82, "Wij worden *de Spanje-afdeling van uw kantoor* — u beschermt uw klantenbestand en houdt "
             "uw makelaars loyaal.", 23, 450, SOFT, {"maxw": 830, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="afdeling"),
        Photo(1140, 170, 660, 780, REC + "oportunidad.jpg", kb=(1.0, 1.16), pan=((0.5, 0.3), (0.5, 0.6)),
              at=-0.2, tag="Costa Blanca · Alicante"),
    ]
    S.append(Scene("s02",
        "Elk jaar kopen duizenden Nederlandse, Belgische en internationale kopers aan de Spaanse Middellandse Zeekust. "
        "Maar wanneer een klant naar Spanje vraagt, hebben de meeste kantoren niemand ter plaatse, waardoor de "
        "transactie zo de deur uitloopt. Wij worden de Spanje-afdeling van uw kantoor, zodat u de klant behoudt.",
        Background("light"), els, header=HDR, page=1))

    # 3 · THE MODEL -------------------------------------------------------
    eslabones = [("Uw makelaars verwijzen", "Elke makelaar krijgt een *unieke trackinglink* onder uw kantoor, "
                  "vanaf klik één.", "verwijzen", "Uw makelaars"),
                 ("Wij regelen 100%", "Webinars, VIP-reizen, advocaten, hypotheken en de notaris in Alicante.",
                  "regelen", "The Spain Connection"),
                 ("U verdient 25%", "Uw kantoor verdient *25% van de koperscommissie* om te delen met uw makelaar.",
                  "verdient", "Uw kantoor")]
    els = header("02 · Het model", "Drie eenvoudige\n*stappen*", True, size=84)
    for i, (t, b, k, tag) in enumerate(eslabones):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 555, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    checks = ["Geen Spaanse licentie nodig", "24 maanden klantbescherming", "Betaald binnen 30 werkdagen",
              "Geen kosten of minima"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("verdient", 0.2 + i * 0.3)))
    S.append(Scene("s03",
        "Het werkt in drie eenvoudige stappen. Uw makelaars verwijzen klanten door met een unieke trackinglink. "
        "Wij regelen alles in Spanje: webinars, VIP-reizen, advocaten, hypotheken en de notaris. En uw "
        "makelaarskantoor verdient 25% van de koperscommissie.",
        Background("dark", B2C + "advisory_team_meeting.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · PLATFORM --------------------------------------------------------
    feats = [("MIJN TEAM", "Volg elke makelaar", "makelaar"), ("TRACKING", "Persoonlijke verwijzingslinks", "doorverwijzing"),
             ("LIVE KANBAN", "Koperspipeline in 6 fasen", "koper"), ("COMPLIANCE", "Documenten & uitbetalingen", "afronding")]
    els = header("03 · Platform", "Volledige controle,\n*in realtime*", True, size=80, maxw=760)
    for i, (tag, t, k) in enumerate(feats):
        els.append(Card(120, 440 + i * 108, 680, 92, [
            ("sq", 22, 18, i + 1, 56, COL["orange"] if i == 3 else COL["blue_l"], WHITE),
            ("tr", 100, 18, tag, 16, 720, COL["orange_l"], 2.6),
            ("t", 100, 42, t, 26, 700, WHITE),
        ], style="glass", r=18, at=k, anim="left"))
    etapas = ["Gecontacteerd", "Opties", "VIP-bezoek", "Bod", "Notaris", "Afgerond"]
    px = 860
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 860, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=15,
                        at=("zesfasen", i * 0.16), anim="up", dist=20))
        px += int(tracked_len(e.upper(), font(15, 720), 15 * 0.16) + 30) + 12
        if i < 5:
            els.append(Text("→", px - 4, 862, size=22, weight=700, color=COL["orange_l"],
                            at=("zesfasen", i * 0.16 + 0.1), anim="fade"))
            px += 24
    els.append(Slideshow(870, 200, 930, 581, [
        (REC + "dashboard.jpg", 0.0, "Directiedashboard voor brokers"),
        (REC + "referral.jpg", "doorverwijzing", "Traceerbare verwijzingslinks"),
        (REC + "pipeline.jpg", "zesfasen", "Kanban-pipeline in 6 fasen"),
    ], kb=(1.0, 1.06), r=20, at=-0.2))
    S.append(Scene("s04",
        "En u behoudt de volledige controle. Uw brokerportaal volgt elke makelaar, elke doorverwijzing en elke "
        "koper via een zesfasen-pipeline, vanaf de eerste klik tot aan de afronding.",
        Background("navy"), els, header=HDR, page=3))

    # 5 · WEBINARS & VIP TRIP ---------------------------------------------
    els = header("04 · Conversiemotor", "Klantwebinars &\n*VIP-reizen*", False, size=72, maxw=1000)
    els += [
        Photo(120, 410, 330, 540, REC + "webinar_call.jpg", kb=(1.0, 1.12), at="webinars"),
        Card(470, 410, 520, 540, [
            ("tr", 34, 34, "“SPAIN UNLOCKED”", 17, 720, COL["blue"], 2.6),
            ("t", 34, 70, "Live webinars", 32, 780, COL["navy"]),
            ("check", 34, 150, 30, COL["blue"]), ("t", 80, 148, "360°-panel: adviseurs, advocaten en "
                                                  "hypotheekspecialisten.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4}),
            ("check", 34, 260, 30, COL["blue"]), ("t", 80, 258, "Elke aanmelding is *100% gekoppeld* aan uw "
                                                  "makelaar en kantoor.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4, "hl": COL["blue"]}),
            ("check", 34, 370, 30, COL["blue"]), ("t", 80, 368, "Gekwalificeerde kopers: NIE, EU-registratie, "
                                                  "belastingen en financiering beantwoord.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4}),
        ], at=("webinars", 0.3), accent=COL["blue"], accent_side="top"),
        Photo(1030, 410, 330, 540, REC + "viaje.jpg", kb=(1.0, 1.12), at="Alicante"),
        Card(1380, 410, 420, 540, [
            ("tr", 34, 34, "4–5 DAGEN IN ALICANTE", 17, 720, COL["orange_l"], 2.6),
            ("t", 34, 70, "VIP-inspectiereis", 32, 780, WHITE, {"lh": 1.15}),
            ("check", 34, 190, 30, COL["orange"]), ("t", 80, 188, "Privérondleiding langs zorgvuldig "
                                                    "geselecteerde woningen.", 22, 480, SOFT,
                                                    {"maxw": 310, "lh": 1.4}),
            ("check", 34, 300, 30, COL["orange"]), ("t", 80, 298, "Gesprekken met Fuster & Associates en UCI.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
            ("check", 34, 410, 30, COL["orange"]), ("t", 80, 408, "Elke bezichtiging en elk bod live in uw "
                                                    "portaal.", 22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
        ], style="navy", at="VIP"),
    ]
    S.append(Scene("s05",
        "Uw makelaars hoeven ook geen experts te zijn. Onze live webinars 'Spain Unlocked' informeren en "
        "kwalificeren uw kopers. En zodra ze er klaar voor zijn, verwelkomen we hen in Alicante voor een "
        "VIP-inspectiereis.",
        Background("light"), els, header=HDR, page=4))

    # 6 · THE NUMBERS -----------------------------------------------------
    filas = [("Appartement in Alicante", "€350.000", "€17.500", 4375, "appartement"),
             ("Luxe villa aan de Costa Blanca", "€600.000", "€30.000", 7500, "villa"),
             ("Exclusieve villa aan zee", "€1.200.000", "€60.000", 15000, "zee")]
    els = header("05 · De cijfers", "*25%* van de koperscommissie\nvoor uw kantoor", False, size=66, maxw=1050)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [25], "van de 5% koperscommissie, bij afronding naar uw kantoor "
             "overgemaakt", style="navy", num_size=96, label_size=21, at="cijfers"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "WONINGTYPE", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PRIJS", 16, 720, COL["gray"], 2.4),
            ("tr", 1010, 26, "COMMISSIE (5%)", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "25% VOOR U", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at=("cijfers", 0.3), anim="fade"),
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
    els.append(chip(120, 912, 1680, 70, "check", "*U bepaalt de verdeling* — houd het, deel het of geef alles "
                    "aan uw makelaar.", style="ice", size=23, at="verdeelt"))
    S.append(Scene("s06",
        "Nu de cijfers. Een appartement van driehonderdvijftigduizend euro levert uw kantoor vierduizend "
        "driehonderdvijfenzeventig euro op. Een villa van zeshonderdduizend euro, zevenduizend vijfhonderd. En een "
        "luxe villa aan zee van één komma twee miljoen euro? Vijftienduizend euro. En u bepaalt hoe u dit "
        "verdeelt met uw makelaar.",
        Background("light"), els, header=HDR, page=5))

    # 7 · GET STARTED -----------------------------------------------------
    pasos = [("Maak uw brokeraccount aan", "Meld u gratis aan op *thespainconnection.com* en kies het profiel "
              "Broker.", "Maak"),
             ("Teken de mantelovereenkomst", "Upload uw fiscale en bankgegevens en onderteken de "
              "B2B-overeenkomst.", "teken"),
             ("Verbind uw team", "Deel uw link met uw makelaars en nodig klanten uit voor het volgende webinar.",
              "verbind")]
    els = header("06 · Aan de slag", "Lanceer uw Spanje-divisie\n*vandaag nog*", True, size=78, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "UW DIRECTE LIJN MET THE SPAIN CONNECTION", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Algemeen Directeur · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="wachten", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Minder dan 5 minuten", 34, 780, WHITE),
            ("t", 40, 86, "om uw hele kantoor te activeren", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="vijf", anim="right"),
    ]
    S.append(Scene("s07",
        "Beginnen kost minder dan vijf minuten. Maak uw brokeraccount aan, teken de overeenkomst en verbind uw "
        "team. We kunnen niet wachten om u te verwelkomen aan de Costa Blanca!",
        Background("dark", IMG + "aerial.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=6))

    # 8 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Uw kant-en-klare internationale divisie in Spanje.", 260, 660, size=34, weight=500, color=SOFT,
             maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
