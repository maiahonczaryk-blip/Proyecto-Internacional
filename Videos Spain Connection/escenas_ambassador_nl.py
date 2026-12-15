"""Video 4 (NL) — Internationale Ambassador Presentatie · The Spain Connection · korte, warme, dynamische versie."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "nl-NL-FennaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.30
ARCHIVO = "Ambassador_Presentation_The_Spain_Connection_NL.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Ambassador Programma"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hallo! Kent u brokers, makelaars of investeerders die van Spanje houden? Dan is dit iets voor u. Word "
        "International Ambassador van The Spain Connection en bouw uw eigen vastgoednetwerk op met Spanje.",
        Background("dark", IMG + "cover-sunset.jpg", kb=(1.0, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        [
            Pill("Executive Ambassador Programma", 120, 240, at=-0.3),
            Title("Bouw uw eigen\ninternationale *netwerk*", 120, 320, size=96, maxw=1600, at=0.0, stagger=0.14),
            Text("Laat uw koepel van brokers, makelaars, samenwerkingspartners en kopers groeien — en verdien "
                 "*15% over uw netwerk, of 25% bij directe kopers*.", 120, 545, size=31, maxw=1080, color=SOFT,
                 hl=COL["orange_l"], at="houden"),
            Stat(120, 745, 360, 175, "{}% / {}%", [15, 25], "Netwerkfee · directe-kopersfee", at="Ambassador"),
            Stat(510, 745, 360, 175, "{}", [4], "Kanalen: brokers, makelaars, partners & kopers",
                 at="bouw"),
            Stat(900, 745, 360, 175, "{}%", [100], "Multi-tier koepeltracking", at="vastgoednetwerk"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at=("vastgoednetwerk", 0.5), anim="right"),
        ]))

    # 2 · THE ROLE --------------------------------------------------------
    els = header("01 · De rol", "Een verbinder,\n*geen makelaar*", False, size=76, maxw=1000)
    els += [
        Text("Een strategische groeipartner die deuren opent in de eigen markt — en verdient aan elke afsluiting "
             "in het netwerk.", 120, 410, size=28, maxw=960, color=COL["slate"], at="verbinder"),
        Card(120, 540, 960, 190, [
            ("e", 32, 32, "🤝", 48),
            ("t", 100, 36, "U opent de deuren", 28, 760, COL["navy"]),
            ("t", 100, 82, "Introduceer de alliantie bij *makelaarskantoren, makelaarsteams, partners en "
             "investeerders* met onze kant-en-klare presentaties.", 23, 450, COL["slate"],
             {"maxw": 820, "lh": 1.42, "hl": COL["blue"]}),
        ], at="deuren", accent=COL["blue"]),
        Card(120, 760, 960, 190, [
            ("e", 32, 32, "☀️", 48),
            ("t", 100, 36, "Wij doen alles in Spanje", 28, 760, WHITE),
            ("t", 100, 82, "Webinars, VIP-tours, juridisch, hypotheken en afronding — *verzorgd door ons team "
             "in Alicante*.", 23, 450, SOFT, {"maxw": 820, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="Alicante"),
        Photo(1140, 170, 660, 780, REC + "espana.jpg", kb=(1.0, 1.14), pan=((0.5, 0.3), (0.5, 0.6)),
              at=-0.2, tag="Alicante · Costa Blanca"),
    ]
    S.append(Scene("s02",
        "Als Ambassador bent u een verbinder, geen makelaar. U opent deuren in uw markt, en ons team in Alicante "
        "regelt de rest: webinars, VIP-tours, juridisch advies, hypotheken en de afronding.",
        Background("light"), els, header=HDR, page=1))

    # 3 · GROWTH CHANNELS -------------------------------------------------
    canales = [("Makelaarskantoren · 25%", "Sluit hele kantoren aan. Hun makelaars en gekoppelde partners worden "
                "*gevolgd binnen uw koepel*.", "makelaarskantoren", "Kanaal 1"),
               ("Makelaars 15% · Partners 10%", "Verbind directe makelaars en relocatie-, juridische of fiscale "
                "samenwerkingspartners.", "Verbind", "Kanaal 2"),
               ("Directe kopers · 25%", "Verwijs zelf een koper door en *u verdient de volledige 25%* in plaats "
                "van 15%.", "direct", "Kanaal 3")]
    els = header("02 · Uw koepel", "Drie manieren om\n*uw netwerk te laten groeien*", True, size=82)
    for i, (t, b, k, tag) in enumerate(canales):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=29, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
    checks = ["Geen Spaanse licentie nodig", "Partners behouden 100% van hun fee",
              "Automatische multi-tier tracking", "Geen kosten of quota"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("samenwerkingspartners", 0.4 + i * 0.35)))
    S.append(Scene("s03",
        "U kunt uw koepel op drie manieren laten groeien. Sluit hele makelaarskantoren aan, die 25% verdienen. "
        "Verbind makelaars tegen 15% en samenwerkingspartners tegen 10%. Of verwijs zelf direct een koper door, "
        "en verdien de volledige 25% zelf.",
        Background("dark", B2C + "advisory_team_meeting.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · YOUR INCOME -----------------------------------------------------
    filas = [("Startfase", "Directe contacten + eerste partners", "3 / jaar", 9000, "Drie#2"),
             ("Groeiende koepel", "3–4 actieve makelaarskantoren", "8 / jaar", 24000, ("Drie#2", 1.2)),
             ("Gevestigd regionaal netwerk", "Brokers, makelaars & kopers", "15 / jaar", 45000, "Vijftien")]
    els = header("03 · Uw inkomen", "Bouw het één keer op,\n*verdien bij elke afsluiting*", False, size=68,
                 maxw=1100)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [15], "netto op elke afsluiting in uw netwerk — partners behouden "
             "100% van hun fee", style="navy", num_size=96, label_size=21, at="netto"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "NETWERKFASE", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PROFIEL", 16, 720, COL["gray"], 2.4),
            ("tr", 1110, 26, "AFSLUITINGEN", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "UW NETTO 15%", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at="gemiddelde", anim="fade"),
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
    els.append(chip(120, 912, 1680, 70, "check", "*€400.000 gemiddelde verkoop → €3.000 netto per afsluiting*, "
                    "binnen 30 werkdagen na de notaris overgemaakt.", style="ice", size=23, at="per"))
    S.append(Scene("s04",
        "En dit is het mooiste. U verdient 15% netto bij elke afsluiting in uw netwerk, en uw partners verliezen "
        "nooit één cent van hun eigen vergoeding. Bij een gemiddelde verkoop van vierhonderdduizend euro is dat "
        "drieduizend euro per afsluiting. Drie afsluitingen per jaar is negenduizend. Vijftien afsluitingen? "
        "Vijfenveertigduizend euro.",
        Background("light"), els, header=HDR, page=3))

    # 5 · PORTAL & WEBINARS -----------------------------------------------
    feats = [("MASTERLINK", "Links voor elk partnertype", "partner"),
             ("MULTI-TIER", "Elke koper naar u herleid", "koper"),
             ("FINANCIËN", "Pipeline, fees & Excel-export", "fee"),
             ("WEBINARS", "B2B- & koperswebinars, VIP-reizen", "webinar")]
    els = header("04 · Directieportaal", "Zie uw hele\nnetwerk, *live*", True, size=80, maxw=760)
    for i, (tag, t, k) in enumerate(feats):
        els.append(Card(120, 440 + i * 108, 680, 92, [
            ("sq", 22, 18, i + 1, 56, COL["orange"] if i == 3 else COL["blue_l"], WHITE),
            ("tr", 100, 18, tag, 16, 720, COL["orange_l"], 2.6),
            ("t", 100, 42, t, 26, 700, WHITE),
        ], style="glass", r=18, at=k, anim="left"))
    els += [
        Pill("“Beyond Borders” · B2B-webinars", 870, 860, fill=(255, 255, 255, 46), size=15, at="professionals",
             anim="up", dist=20),
        Pill("“Spain Unlocked” · koperswebinars", 1300, 860, fill=COL["orange"], size=15, at="kopers", anim="up",
             dist=20),
        Slideshow(870, 200, 930, 581, [
            (REC + "dashboard.jpg", 0.0, "Directiedashboard"),
            (REC + "pipeline.jpg", "fee", "Live pipeline & fees"),
            (REC + "webinar_call.jpg", "webinar", "Live webinars"),
        ], kb=(1.0, 1.06), r=20, at=-0.2),
    ]
    S.append(Scene("s05",
        "U ziet alles in uw directieportaal: elke partner, elke koper en elke fee, live. En wij ondersteunen dit "
        "alles met twee live webinarseries, één voor professionals en één voor kopers, plus VIP-reizen naar "
        "Alicante.",
        Background("navy"), els, header=HDR, page=4))

    # 6 · GET STARTED -----------------------------------------------------
    pasos = [("Activeer uw profiel", "Bezoek *thespainconnection.com* en ons leiderschapsteam activeert uw "
              "account.", "Activeer"),
             ("Teken uw overeenkomst", "Vul uw fiscale en bankgegevens in om uw 15% B2B-overeenkomst te "
              "formaliseren.", "teken"),
             ("Deel uw 4 links", "Presenteer de alliantie aan brokers, makelaars en partners — en haak aan bij "
              "onze webinars.", "delen")]
    els = header("05 · Aan de slag", "Word vandaag nog\n*Ambassador*", True, size=80, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "LEIDERSCHAP INTERNATIONALE EXPANSIE", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Algemeen Directeur · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="leiderschapsteam", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Loop voorop", 34, 780, WHITE),
            ("t", 40, 86, "met volledige steun vanuit Alicante", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="ondersteunen", anim="right"),
    ]
    S.append(Scene("s06",
        "Klaar om voorop te lopen? Activeer uw profiel, teken uw overeenkomst en begin met het delen van uw "
        "links. Ons leiderschapsteam in Alicante staat klaar om u bij elke stap te ondersteunen.",
        Background("dark", IMG + "castle.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=5))

    # 7 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s07", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Bouw uw netwerk één keer op. Verdien bij elke afsluiting.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
