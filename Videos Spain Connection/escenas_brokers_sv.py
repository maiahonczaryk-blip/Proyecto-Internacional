"""Video 2 (SV) — Mäklarbyråpresentation · The Spain Connection · kort, varm och dynamisk version."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, font,
                   header, step, tracked_len)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "sv-SE-SofieNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "brokers"
VOL_MUSICA = 0.30
ARCHIVO = "Broker_Presentation_The_Spain_Connection_SV.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Mäklarpresentation"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hej! Om dina kunder drömmer om Spanien är det här för dig. Möt The Spain Connection: er nyckelfärdiga "
        "internationella avdelning i Spanien. Inga avgifter, inga fasta kostnader och ingen risk.",
        Background("dark", REC + "portada.jpg", kb=(1.0, 1.2), pan=((0.6, 0.5), (0.35, 0.45))),
        [
            Pill("Internationell mäklarallians", 120, 240, at=-0.3),
            Title("Er nyckelfärdiga internationella\navdelning *i Spanien*", 120, 320, size=92, maxw=1600, at=0.0,
                  stagger=0.14),
            Text("Koppla era mäklare till vårt ekosystem på Costa Blanca: spårning i realtid och *25% av "
                 "köparsidans provision* till er byrå.", 120, 545, size=31, maxw=1050, color=SOFT,
                 hl=COL["orange_l"], at="drömmer"),
            Stat(120, 745, 360, 175, "{}%", [25], "Av köparsidans provision till ert kontor",
                 at="nyckelfärdiga"),
            Stat(510, 745, 360, 175, "{}%", [100], "Spårning för byrå & mäklare i realtid", at="avdelning"),
            Stat(900, 745, 360, 175, "€{}", [0], "Inga avgifter, licenser eller fasta kostnader",
                 at="avgifter"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at="risk", anim="right"),
        ]))

    # 2 · THE OPPORTUNITY -------------------------------------------------
    els = header("01 · Möjligheten", "Ta affären —\n*förlora* den inte", False, size=72, maxw=1000)
    els += [
        Text("Tusentals svenska, nordiska och europeiska köpare köper bostad på Spaniens medelhavskust varje år.",
             120, 410, size=28, maxw=960, color=COL["slate"], at="tusentals"),
        Card(120, 530, 960, 190, [
            ("cross", 32, 34, 44, COL["red"]),
            ("t", 96, 36, "Problemet idag", 28, 760, COL["navy"]),
            ("t", 96, 82, "De flesta kontor har ingen på plats i Spanien. *Kunden går vidare på egen hand — "
             "och en annan byrå får betalt.*", 23, 450, COL["slate"], {"maxw": 830, "lh": 1.42, "hl": COL["red"]}),
        ], at="Men", accent=COL["red"]),
        Card(120, 750, 960, 200, [
            ("check", 32, 34, 44, COL["green"]),
            ("t", 96, 36, "Vår nyckelfärdiga lösning", 28, 760, WHITE),
            ("t", 96, 82, "Vi blir *ert kontors Spanienavdelning* — ni skyddar er kundbas och behåller era "
             "mäklares lojalitet.", 23, 450, SOFT, {"maxw": 830, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="Spanienavdelning"),
        Photo(1140, 170, 660, 780, REC + "oportunidad.jpg", kb=(1.0, 1.16), pan=((0.5, 0.3), (0.5, 0.6)),
              at=-0.2, tag="Costa Blanca · Alicante"),
    ]
    S.append(Scene("s02",
        "Varje år köper tusentals svenskar, nordbor och europeiska köpare bostad på Spaniens medelhavskust. Men när "
        "en kund frågar om Spanien saknar de flesta byråer någon på plats, så affären går helt enkelt förlorad. "
        "Vi blir ert kontors Spanienavdelning, och ni behåller kunden.",
        Background("light"), els, header=HDR, page=1))

    # 3 · THE MODEL -------------------------------------------------------
    eslabones = [("Era mäklare tipsar", "Varje mäklare får en *unik spårningslänk* under er byrå, från första "
                  "klicket.", "tipsar", "Era mäklare"),
                 ("Vi sköter 100%", "Webbinarier, VIP-resor, jurister, bolån och notarie i Alicante.",
                  "sköter", "The Spain Connection"),
                 ("Ni tjänar 25%", "Er byrå tjänar *25% av köparsidans provision* att dela med er mäklare.",
                  "tjänar", "Er byrå")]
    els = header("02 · Modellen", "Tre enkla\n*steg*", True, size=84)
    for i, (t, b, k, tag) in enumerate(eslabones):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 555, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    checks = ["Ingen spansk licens krävs", "24 månaders kundskydd", "Utbetalning inom 30 bankdagar",
              "Inga avgifter eller minimikrav"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("tjänar", 0.2 + i * 0.3)))
    S.append(Scene("s03",
        "Det fungerar i tre enkla steg. Era mäklare tipsar om kunder via en unik spårningslänk. Vi sköter allt "
        "i Spanien: webbinarier, VIP-resor, jurister, bolån och notarie. Och er byrå tjänar 25 procent av "
        "köparsidans provision.",
        Background("dark", B2C + "advisory_team_meeting.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · PLATFORM --------------------------------------------------------
    feats = [("MITT TEAM", "Följ varje mäklare", "mäklare"), ("SPÅRNING", "Personliga tipslänkar", "tips"),
             ("LIVE KANBAN", "Köparpipeline i 6 steg", "köpare"), ("COMPLIANCE", "Dokument & utbetalningar", "avslut")]
    els = header("03 · Plattformen", "Full kontroll,\n*i realtid*", True, size=80, maxw=760)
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
                        at=("sexstegs", i * 0.16), anim="up", dist=20))
        px += int(tracked_len(e.upper(), font(15, 720), 15 * 0.16) + 30) + 12
        if i < 5:
            els.append(Text("→", px - 4, 862, size=22, weight=700, color=COL["orange_l"],
                            at=("sexstegs", i * 0.16 + 0.1), anim="fade"))
            px += 24
    els.append(Slideshow(870, 200, 930, 581, [
        (REC + "dashboard.jpg", 0.0, "Broker-panel"),
        (REC + "referral.jpg", "tips", "Spårbara tipslänkar"),
        (REC + "pipeline.jpg", "sexstegs", "Kanban-pipeline i 6 steg"),
    ], kb=(1.0, 1.06), r=20, at=-0.2))
    S.append(Scene("s04",
        "Och ni behåller full kontroll. Er mäklarportal spårar varje mäklare, varje tips och varje köpare "
        "genom en sexstegs-pipeline, från första klicket hela vägen till avslut.",
        Background("navy"), els, header=HDR, page=3))

    # 5 · WEBINARS & VIP TRIP ---------------------------------------------
    els = header("04 · Konverteringsmotor", "Kundwebbinarier &\n*VIP-resor*", False, size=72, maxw=1000)
    els += [
        Photo(120, 410, 330, 540, REC + "webinar_call.jpg", kb=(1.0, 1.12), at="webbinarier"),
        Card(470, 410, 520, 540, [
            ("tr", 34, 34, "“SPAIN UNLOCKED”", 17, 720, COL["blue"], 2.6),
            ("t", 34, 70, "Direktsända webbinarier", 32, 780, COL["navy"]),
            ("check", 34, 150, 30, COL["blue"]), ("t", 80, 148, "360°-panel: rådgivare, jurister och "
                                                  "bolånespecialister.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4}),
            ("check", 34, 260, 30, COL["blue"]), ("t", 80, 258, "Varje anmälan är *100% spårad* till er "
                                                  "mäklare och byrå.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4, "hl": COL["blue"]}),
            ("check", 34, 370, 30, COL["blue"]), ("t", 80, 368, "Kvalificerade köpare: svar på NIE, EU-registrering, "
                                                  "skatter och finansiering.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4}),
        ], at=("webbinarier", 0.3), accent=COL["blue"], accent_side="top"),
        Photo(1030, 410, 330, 540, REC + "viaje.jpg", kb=(1.0, 1.12), at="Alicante"),
        Card(1380, 410, 420, 540, [
            ("tr", 34, 34, "4–5 DAGAR I ALICANTE", 17, 720, COL["orange_l"], 2.6),
            ("t", 34, 70, "VIP-visningsresa", 32, 780, WHITE, {"lh": 1.15}),
            ("check", 34, 190, 30, COL["orange"]), ("t", 80, 188, "Privat visning av handplockade bostäder.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
            ("check", 34, 300, 30, COL["orange"]), ("t", 80, 298, "Möten med Fuster & Associates och UCI.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
            ("check", 34, 410, 30, COL["orange"]), ("t", 80, 408, "Varje visning och bud, live i er portal.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
        ], style="navy", at="VIP"),
    ]
    S.append(Scene("s05",
        "Era mäklare behöver inte heller vara experter. Våra direktsända webbinarier Spain Unlocked utbildar och "
        "kvalificerar era köpare. Och när de är redo välkomnar vi dem till Alicante på en VIP-visningsresa.",
        Background("light"), els, header=HDR, page=4))

    # 6 · THE NUMBERS -----------------------------------------------------
    filas = [("Lägenhet i Alicante", "€350 000", "€17 500", 4375, "lägenhet"),
             ("Premiumvilla på Costa Blanca", "€600 000", "€30 000", 7500, "villa"),
             ("Lyxvilla vid havet", "€1 200 000", "€60 000", 15000, "havet")]
    els = header("05 · Siffrorna", "*25%* av köparsidans\nprovision till er", False, size=66, maxw=1050)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [25], "av 5% köparprovision, utbetald till er byrå vid tillträde",
             style="navy", num_size=96, label_size=21, at="siffrorna"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "BOSTADSTYP", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PRIS", 16, 720, COL["gray"], 2.4),
            ("tr", 1010, 26, "PROVISION (5%)", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "25% TILL ER", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at=("siffrorna", 0.3), anim="fade"),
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
    els.append(chip(120, 912, 1680, 70, "check", "*Ni bestämmer fördelningen* — behåll allt, dela eller ge "
                    "allt till er mäklare.", style="ice", size=23, at="delar"))
    S.append(Scene("s06",
        "Nu till siffrorna. En lägenhet för 350 000 euro ger er byrå 4 375 euro. En villa för 600 000 euro ger "
        "7 500. Och en lyxvilla vid havet för 1,2 miljoner euro? 15 000 euro. Och ni bestämmer själva hur ni "
        "delar med er mäklare.",
        Background("light"), els, header=HDR, page=5))

    # 7 · GET STARTED -----------------------------------------------------
    pasos = [("Skapa ert mäklarkonto", "Registrera er gratis på *thespainconnection.com* och välj profilen "
              "Broker.", "Skapa"),
             ("Signera huvudavtalet", "Ladda upp skatte- och bankuppgifter och signera B2B-avtalet.", "signera"),
             ("Koppla in ert team", "Dela er länk med mäklarna och bjud in kunder till nästa webbinarium.",
              "koppla")]
    els = header("06 · Kom igång", "Lansera er Spanienavdelning\n*idag*", True, size=78, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "ER DIREKTLÄNK TILL THE SPAIN CONNECTION", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & VD · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="emot", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Under 5 minuter", 34, 780, WHITE),
            ("t", 40, 86, "för att aktivera hela kontoret", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="fem", anim="right"),
    ]
    S.append(Scene("s07",
        "Att komma igång tar mindre än fem minuter. Skapa ert mäklarkonto, signera avtalet och koppla in ert "
        "team. Vi ser fram emot att välkomna er till Costa Blanca!",
        Background("dark", IMG + "aerial.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=6))

    # 8 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Er nyckelfärdiga internationella avdelning i Spanien.", 260, 660, size=34, weight=500, color=SOFT,
             maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
