"""Video 2 (IT) — Presentazione Broker · The Spain Connection · taglio breve e dinamico."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, font,
                   header, step, tracked_len)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "it-IT-ElsaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "brokers"
VOL_MUSICA = 0.30
ARCHIVO = "Broker_Presentation_The_Spain_Connection_IT.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Presentazione Broker"


def escenas():
    S = []

    # 1 · COPERTINA -------------------------------------------------------
    S.append(Scene("s01",
        "Ciao! Se i tuoi clienti sognano la Spagna, questo messaggio è per te. Scopri The Spain Connection: la tua "
        "divisione internazionale chiavi in mano in Spagna. Nessun costo, nessuna spesa fissa e nessun rischio.",
        Background("dark", REC + "portada.jpg", kb=(1.0, 1.2), pan=((0.6, 0.5), (0.35, 0.45))),
        [
            Pill("Alleanza internazionale per agenzie", 120, 240, at=-0.3),
            Title("La tua divisione internazionale\nchiavi in mano *in Spagna*", 120, 320, size=92, maxw=1600,
                  at=0.0, stagger=0.14),
            Text("Collega i tuoi agenti al nostro ecosistema sulla Costa Blanca: tracciamento in tempo reale e "
                 "*25% della commissione lato acquirente* alla tua agenzia.", 120, 545, size=31, maxw=1050,
                 color=SOFT, hl=COL["orange_l"], at="sognano"),
            Stat(120, 745, 360, 175, "{}%", [25], "Commissione lato acquirente per l'agenzia", at="chiavi"),
            Stat(510, 745, 360, 175, "{}%", [100], "Tracciamento broker e agenti in tempo reale", at="divisione"),
            Stat(900, 745, 360, 175, "€{}", [0], "Zero costi, licenze o spese fisse", at="costo"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at="rischio", anim="right"),
        ]))

    # 2 · L'OPPORTUNITÀ ---------------------------------------------------
    els = header("01 · L'opportunità", "Cattura l'operazione —\nnon *perderla*", False, size=72, maxw=1000)
    els += [
        Text("Migliaia di acquirenti italiani ed europei acquistano ogni anno sulla costa mediterranea spagnola.",
             120, 410, size=28, maxw=960, color=COL["slate"], at="migliaia"),
        Card(120, 530, 960, 190, [
            ("cross", 32, 34, 44, COL["red"]),
            ("t", 96, 36, "Il problema attuale", 28, 760, COL["navy"]),
            ("t", 96, 82, "La maggior parte delle agenzie non ha nessuno sul posto in Spagna. *Il cliente fa da "
             "solo — e incassa un'altra agenzia.*", 23, 450, COL["slate"],
             {"maxw": 830, "lh": 1.42, "hl": COL["red"]}),
        ], at="Ma", accent=COL["red"]),
        Card(120, 750, 960, 200, [
            ("check", 32, 34, 44, COL["green"]),
            ("t", 96, 36, "La nostra soluzione chiavi in mano", 28, 760, WHITE),
            ("t", 96, 82, "Diventiamo *il dipartimento Spagna della tua agenzia* — proteggi i tuoi clienti e "
             "fidelizzi i tuoi agenti.", 23, 450, SOFT, {"maxw": 830, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="dipartimento"),
        Photo(1140, 170, 660, 780, REC + "oportunidad.jpg", kb=(1.0, 1.16), pan=((0.5, 0.3), (0.5, 0.6)),
              at=-0.2, tag="Costa Blanca · Alicante"),
    ]
    S.append(Scene("s02",
        "Ogni anno migliaia di acquirenti italiani ed europei comprano sulla costa mediterranea spagnola. Ma quando un "
        "cliente chiede della Spagna, la maggior parte delle agenzie non ha nessuno sul posto, e l'affare sfuma. "
        "Noi diventiamo il dipartimento Spagna della tua agenzia, e tu mantieni il cliente.",
        Background("light"), els, header=HDR, page=1))

    # 3 · IL MODELLO ------------------------------------------------------
    eslabones = [("I tuoi agenti segnalano", "Ogni agente riceve un *link di tracciamento univoco* legato alla "
                  "tua agenzia sin dal primo clic.", "segnalano", "I tuoi agenti"),
                 ("Gestiamo tutto al 100%", "Webinar, viaggi VIP, avvocati, mutui e notaio ad Alicante.",
                  "gestiamo", "The Spain Connection"),
                 ("Guadagni il 25%", "La tua agenzia guadagna il *25% della commissione lato acquirente* da "
                  "condividere con il tuo agente.", "guadagna", "La tua agenzia")]
    els = header("02 · Il modello", "Tre semplici\n*passaggi*", True, size=84)
    for i, (t, b, k, tag) in enumerate(eslabones):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 555, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    checks = ["Nessuna licenza spagnola", "Protezione cliente 24 mesi", "Pagato entro 30 gg lavorativi",
              "Zero costi o minimi"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("guadagna", 0.2 + i * 0.3)))
    S.append(Scene("s03",
        "Funziona in tre semplici passaggi. I tuoi agenti segnalano i clienti con un link di tracciamento univoco. "
        "Noi gestiamo tutto in Spagna: webinar, viaggi VIP, avvocati, mutui e notaio. E la tua agenzia guadagna "
        "il 25% della commissione lato acquirente.",
        Background("dark", B2C + "advisory_team_meeting.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · PIATTAFORMA -----------------------------------------------------
    feats = [("IL MIO TEAM", "Traccia ogni agente", "agente"), ("TRACCIAMENTO", "Link di segnalazione personali",
              "segnalazione"),
             ("KANBAN LIVE", "Pipeline acquirenti in 6 fasi", "acquirente"),
             ("CONFORMITÀ", "Documenti e pagamenti", "rogito")]
    els = header("03 · Piattaforma", "Controllo totale,\n*in tempo reale*", True, size=80, maxw=760)
    for i, (tag, t, k) in enumerate(feats):
        els.append(Card(120, 440 + i * 108, 680, 92, [
            ("sq", 22, 18, i + 1, 56, COL["orange"] if i == 3 else COL["blue_l"], WHITE),
            ("tr", 100, 18, tag, 16, 720, COL["orange_l"], 2.6),
            ("t", 100, 42, t, 26, 700, WHITE),
        ], style="glass", r=18, at=k, anim="left"))
    etapas = ["Contattato", "Opzioni", "Visita VIP", "Offerta", "Notaio", "Chiuso"]
    px = 860
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 860, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=15,
                        at=("sei", i * 0.16), anim="up", dist=20))
        px += int(tracked_len(e.upper(), font(15, 720), 15 * 0.16) + 30) + 12
        if i < 5:
            els.append(Text("→", px - 4, 862, size=22, weight=700, color=COL["orange_l"],
                            at=("sei", i * 0.16 + 0.1), anim="fade"))
            px += 24
    els.append(Slideshow(870, 200, 930, 581, [
        (REC + "dashboard.jpg", 0.0, "Dashboard executive broker"),
        (REC + "referral.jpg", "segnalazione", "Link di segnalazione tracciabili"),
        (REC + "pipeline.jpg", "sei", "Pipeline Kanban in 6 fasi"),
    ], kb=(1.0, 1.06), r=20, at=-0.2))
    S.append(Scene("s04",
        "E mantieni il controllo totale. Il tuo portale broker traccia ogni agente, ogni segnalazione e ogni "
        "acquirente attraverso una pipeline in sei fasi, dal primo clic fino al rogito.",
        Background("navy"), els, header=HDR, page=3))

    # 5 · WEBINAR E VIAGGIO VIP -------------------------------------------
    els = header("04 · Motore di conversione", "Webinar clienti &\n*viaggi VIP*", False, size=72, maxw=1000)
    els += [
        Photo(120, 410, 330, 540, REC + "webinar_call.jpg", kb=(1.0, 1.12), at="webinar"),
        Card(470, 410, 520, 540, [
            ("tr", 34, 34, "“SPAIN UNLOCKED”", 17, 720, COL["blue"], 2.6),
            ("t", 34, 70, "Webinar dal vivo", 32, 780, COL["navy"]),
            ("check", 34, 150, 30, COL["blue"]), ("t", 80, 148, "Panel 360°: consulenti, avvocati e specialisti "
                                                  "mutui.", 22, 480, COL["slate"], {"maxw": 400, "lh": 1.4}),
            ("check", 34, 260, 30, COL["blue"]), ("t", 80, 258, "Ogni iscrizione è *tracciata al 100%* al tuo "
                                                  "agente e alla tua agenzia.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4, "hl": COL["blue"]}),
            ("check", 34, 370, 30, COL["blue"]), ("t", 80, 368, "Acquirenti qualificati: risposte su NIE, "
                                                  "residenza UE, tasse e mutui.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4}),
        ], at=("webinar", 0.3), accent=COL["blue"], accent_side="top"),
        Photo(1030, 410, 330, 540, REC + "viaje.jpg", kb=(1.0, 1.12), at="Alicante"),
        Card(1380, 410, 420, 540, [
            ("tr", 34, 34, "4–5 GIORNI AD ALICANTE", 17, 720, COL["orange_l"], 2.6),
            ("t", 34, 70, "Viaggio VIP di\nsopralluogo", 32, 780, WHITE, {"lh": 1.15}),
            ("check", 34, 190, 30, COL["orange"]), ("t", 80, 188, "Tour privato di proprietà selezionate su "
                                                    "misura.", 22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
            ("check", 34, 300, 30, COL["orange"]), ("t", 80, 298, "Incontri con Fuster & Associates e UCI.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
            ("check", 34, 410, 30, COL["orange"]), ("t", 80, 408, "Ogni visita e offerta, live nel tuo portale.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
        ], style="navy", at="VIP"),
    ]
    S.append(Scene("s05",
        "I tuoi agenti non devono essere esperti. I nostri webinar dal vivo Spain Unlocked formano e qualificano "
        "i tuoi acquirenti. E quando sono pronti, li accogliamo ad Alicante per un viaggio VIP di sopralluogo.",
        Background("light"), els, header=HDR, page=4))

    # 6 · I NUMERI --------------------------------------------------------
    filas = [("Appartamento ad Alicante", "€350.000", "€17.500", 4375, "appartamento"),
             ("Villa premium sulla Costa Blanca", "€600.000", "€30.000", 7500, "villa"),
             ("Villa di lusso fronte mare", "€1.200.000", "€60.000", 15000, "mare")]
    els = header("05 · I numeri", "*25%* della commissione lato\nacquirente per te", False, size=66, maxw=1050)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [25], "della commissione acquirente del 5%, bonificata alla tua "
             "agenzia al rogito", style="navy", num_size=96, label_size=21, at="numeri"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "TIPO DI IMMOBILE", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PREZZO", 16, 720, COL["gray"], 2.4),
            ("tr", 1010, 26, "COMMISSIONE (5%)", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "IL TUO 25%", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at=("numeri", 0.3), anim="fade"),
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
    els.append(chip(120, 912, 1680, 70, "check", "*Decidi tu la ripartizione* — trattienila, condividila o "
                    "assegnala interamente al tuo agente.", style="ice", size=23, at="suddividerli"))
    S.append(Scene("s06",
        "Ora, i numeri. Un appartamento da trecentocinquantamila euro fa guadagnare alla tua agenzia "
        "quattromilatrecentosettantacinque euro. Una villa da seicentomila euro, settemilacinquecento. E una "
        "villa fronte mare da un milione e duecentomila euro? Quindicimila euro. E sei tu a decidere come "
        "suddividerli con il tuo agente.",
        Background("light"), els, header=HDR, page=5))

    # 7 · INIZIA ORA ------------------------------------------------------
    pasos = [("Crea il tuo account broker", "Registrati gratis su *thespainconnection.com* e scegli il profilo "
              "Broker.", "Crea"),
             ("Firma l'Accordo Master", "Carica i tuoi dati fiscali e bancari e firma l'accordo B2B.", "firma"),
             ("Collega il tuo team", "Condividi il link con i tuoi agenti e invita i clienti al prossimo webinar.",
              "collega")]
    els = header("06 · Inizia ora", "Lancia la tua divisione Spagna\n*oggi stesso*", True, size=78, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "IL TUO CONTATTO DIRETTO CON THE SPAIN CONNECTION", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Managing Director · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="vediamo", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Meno di 5 minuti", 34, 780, WHITE),
            ("t", 40, 86, "per attivare tutta la tua agenzia", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="cinque", anim="right"),
    ]
    S.append(Scene("s07",
        "Iniziare richiede meno di cinque minuti. Crea il tuo account broker, firma l'accordo e collega il tuo "
        "team. Non vediamo l'ora di darti il benvenuto sulla Costa Blanca!",
        Background("dark", IMG + "aerial.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=6))

    # 8 · CHIUSURA DI MARCA -----------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("La tua divisione internazionale chiavi in mano in Spagna.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
