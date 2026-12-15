"""Video 3 (NL) — Makelaar / Agent Presentatie · The Spain Connection · korte, warme, dynamische versie."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, font,
                   header, step, tracked_len)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "nl-NL-FennaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "brokers"
VOL_MUSICA = 0.30
ARCHIVO = "Realtor_Presentation_The_Spain_Connection_NL.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Makelaar Presentatie"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hallo! Vragen uw klanten u weleens naar kopen in Spanje? Nu kunt u hen helpen én ervoor betaald "
        "krijgen. Maak kennis met The Spain Connection: u verwijst door, wij regelen alles in Spanje en u "
        "verdient 15%.",
        Background("dark", IMG + "villa-sea.jpg", kb=(1.0, 1.2), pan=((0.6, 0.5), (0.35, 0.45))),
        [
            Pill("Internationale alliantie voor makelaars", 120, 240, at=-0.3),
            Title("Verdien aan klanten die\nkopen *in Spanje*", 120, 320, size=96, maxw=1600, at=0.0, stagger=0.14),
            Text("Verbind uw kopers met ons ecosysteem aan de Costa Blanca: realtime tracking en een "
                 "*verwijzingsfee van 15% direct aan u uitbetaald*.", 120, 545, size=31, maxw=1050, color=SOFT,
                 hl=COL["orange_l"], at="helpen"),
            Stat(120, 745, 360, 175, "{}%", [15], "Directe uitbetaling per afsluiting", at="verwijst"),
            Stat(510, 745, 360, 175, "{}%", [100], "Makelaar-tracking vanaf de eerste klik", at="alles"),
            Stat(900, 745, 360, 175, "€{}", [0], "Nul kosten, licenties of minima", at="15"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at=("15", 0.4), anim="right"),
        ]))

    # 2 · THE OPPORTUNITY -------------------------------------------------
    els = header("01 · De kans", "Behoud uw klant —\n*en de fee*", False, size=72, maxw=1000)
    els += [
        Text("Elk jaar kopen duizenden internationale kopers aan de Spaanse Middellandse Zeekust.",
             120, 410, size=28, maxw=960, color=COL["slate"], at="duizenden"),
        Card(120, 530, 960, 190, [
            ("cross", 32, 34, 44, COL["red"]),
            ("t", 96, 36, "Het gat vandaag", 28, 760, COL["navy"]),
            ("t", 96, 82, "Zonder iemand ter plaatse in Spanje kan *uw klant bij een online portaal belanden — "
             "en strijkt iemand anders de fee op.*", 23, 450, COL["slate"],
             {"maxw": 830, "lh": 1.42, "hl": COL["red"]}),
        ], at="Zonder", accent=COL["red"]),
        Card(120, 750, 960, 200, [
            ("check", 32, 34, 44, COL["green"]),
            ("t", 96, 36, "Onze kant-en-klare oplossing", 28, 760, WHITE),
            ("t", 96, 82, "Wij verzorgen *100% van het proces in Spanje* — en uw klanttoewijzing ligt vanaf de "
             "allereerste klik vast.", 23, 450, SOFT, {"maxw": 830, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="verzorgen"),
        Photo(1140, 170, 660, 780, B2C + "happy_buyer_couple.png", kb=(1.0, 1.16), pan=((0.4, 0.4), (0.6, 0.5)),
              at=-0.2, tag="Costa Blanca · Alicante"),
    ]
    S.append(Scene("s02",
        "Elk jaar kopen duizenden internationale kopers aan de Spaanse Middellandse Zeekust. Zonder iemand ter "
        "plaatse kunt u die klant verliezen aan een online portaal. Wij verzorgen het hele proces in Spanje, en "
        "uw klant blijft van u.",
        Background("light"), els, header=HDR, page=1))

    # 3 · HOW IT WORKS ----------------------------------------------------
    eslabones = [("U deelt uw link", "Uw *persoonlijke verwijzingslink* koppelt elke koper aan u — direct of "
                  "via een Ambassador.", "deelt", "U"),
                 ("Wij regelen 100%", "Webinars, VIP-tours, advocaten, hypotheken en de notaris in Alicante.",
                  "zorgen", "The Spain Connection"),
                 ("U verdient 15%", "*15% van de koperscommissie*, direct aan u uitbetaald — of via uw broker.",
                  "ontvangt", "Uw uitbetaling")]
    els = header("02 · Hoe het werkt", "Eenvoudig voor u,\n*door ons geregeld*", True, size=84)
    for i, (t, b, k, tag) in enumerate(eslabones):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 555, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    checks = ["Geen Spaanse licentie nodig", "24 maanden klantbescherming", "Betaald binnen 30 werkdagen",
              "Werkt onder een Ambassador"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("ontvangt", 0.3 + i * 0.3)))
    S.append(Scene("s03",
        "Het is heel eenvoudig. U deelt uw persoonlijke verwijzingslink. Wij zorgen voor alles in Spanje: "
        "webinars, VIP-tours, advocaten, hypotheken en de notaris. En u ontvangt 15% van de koperscommissie, "
        "direct aan u uitbetaald.",
        Background("dark", B2C + "vip_tour_car.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · PLATFORM --------------------------------------------------------
    feats = [("MIJN KLANTEN", "Directe koperregistratie", "makelaarsportaal"),
             ("TRACKING", "24 maanden klantbescherming", "doorverwezen"),
             ("LIVE KANBAN", "Elke koper, elke fase", "live"),
             ("FINANCIËN", "Controleer uw 15% uitbetaling", "notaris")]
    els = header("03 · Makelaarsportaal", "Volg elke stap,\n*live*", True, size=80, maxw=760)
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
                        at=("eerste", i * 0.16), anim="up", dist=20))
        px += int(tracked_len(e.upper(), font(15, 720), 15 * 0.16) + 30) + 12
        if i < 5:
            els.append(Text("→", px - 4, 862, size=22, weight=700, color=COL["orange_l"],
                            at=("eerste", i * 0.16 + 0.1), anim="fade"))
            px += 24
    els.append(Slideshow(870, 200, 930, 581, [
        (REC + "dashboard.jpg", 0.0, "Uw makelaarsdashboard"),
        (REC + "referral.jpg", "doorverwezen", "Uw persoonlijke verwijzingslink"),
        (REC + "pipeline.jpg", "live", "Live koperspipeline"),
    ], kb=(1.0, 1.06), r=20, at=-0.2))
    S.append(Scene("s04",
        "En u kunt elke stap volgen. Uw makelaarsportaal toont elke koper die u heeft doorverwezen, live, vanaf "
        "het eerste contact tot aan de notaris.",
        Background("navy"), els, header=HDR, page=3))

    # 5 · WHAT YOU EARN ---------------------------------------------------
    filas = [("Appartement in Alicante", "€350.000", "€17.500", 2625, "appartement"),
             ("Luxe villa aan de Costa Blanca", "€600.000", "€30.000", 4500, "villa"),
             ("Exclusieve villa aan zee", "€1.200.000", "€60.000", 9000, "zee")]
    els = header("04 · Wat u verdient", "*15%* van de koperscommissie,\ndirect naar u", False, size=66,
                 maxw=1100)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [15], "van de 5% koperscommissie, binnen 30 werkdagen aan u "
             "overgemaakt", style="navy", num_size=96, label_size=21, at="verdienen"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "WONINGTYPE", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PRIJS", 16, 720, COL["gray"], 2.4),
            ("tr", 1010, 26, "COMMISSIE (5%)", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "UW 15%", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at=("verdienen", 0.3), anim="fade"),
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
    els.append(chip(120, 912, 1680, 70, "check", "*Uitbetaling via broker nodig?* Dan sluiten we in plaats "
                    "daarvan een 25%-overeenkomst met uw kantoor.", style="ice", size=23, at="broker"))
    S.append(Scene("s05",
        "Wat kunt u dus verdienen? Een appartement van driehonderdvijftigduizend euro levert u tweeduizend "
        "zeshonderdvijfentwintig euro op. Een villa van zeshonderdduizend euro, vierduizend vijfhonderd. En een "
        "luxe villa aan zee van één komma twee miljoen euro? Negenduizend euro. En als uw markt dat vereist, "
        "kunnen wij in plaats daarvan via uw broker uitbetalen.",
        Background("light"), els, header=HDR, page=4))

    # 6 · GET STARTED -----------------------------------------------------
    pasos = [("Maak uw makelaarsaccount aan", "Meld u gratis aan op *thespainconnection.com* en kies het "
              "profiel Makelaar / Realtor.", "Maak"),
             ("Teken uw overeenkomst", "Vul uw gegevens in en teken uw Directe Makelaarsovereenkomst — of koppel "
              "uw broker.", "teken"),
             ("Deel uw link", "Stuur uw link naar kopers of nodig ze uit voor het volgende live webinar.", "deel")]
    els = header("05 · Aan de slag", "Activeer vandaag nog\nuw Spanje-*verwijzingslink*", True, size=78, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "UW DIRECTE VERBINDING MET SPANJE", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Algemeen Directeur · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="wachten", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Minder dan 5 minuten", 34, 780, WHITE),
            ("t", 40, 86, "om kopers door te verwijzen", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="vijf", anim="right"),
    ]
    S.append(Scene("s06",
        "Beginnen kost minder dan vijf minuten. Maak uw makelaarsaccount aan, teken uw overeenkomst en deel uw "
        "link. We kunnen niet wachten om uw klanten te verwelkomen aan de Costa Blanca!",
        Background("dark", IMG + "aerial.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=5))

    # 7 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s07", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("U verwijst door. Wij regelen Spanje. U verdient.", 260, 660, size=34, weight=500, color=SOFT,
             maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
