"""Video 3 (IT) — Presentazione Agente / Realtor · The Spain Connection · taglio breve e dinamico."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, font,
                   header, step, tracked_len)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "it-IT-ElsaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "brokers"
VOL_MUSICA = 0.30
ARCHIVO = "Realtor_Presentation_The_Spain_Connection_IT.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Presentazione Agente"


def escenas():
    S = []

    # 1 · COPERTINA -------------------------------------------------------
    S.append(Scene("s01",
        "Ciao! I tuoi clienti ti chiedono mai di acquistare in Spagna? Ora puoi aiutarli ed essere retribuito per "
        "questo. Scopri The Spain Connection: tu segnali, noi facciamo tutto in Spagna e tu guadagni il 15%.",
        Background("dark", IMG + "villa-sea.jpg", kb=(1.0, 1.2), pan=((0.6, 0.5), (0.35, 0.45))),
        [
            Pill("Alleanza internazionale per agenti", 120, 240, at=-0.3),
            Title("Monetizza i tuoi clienti\nche comprano *in Spagna*", 120, 320, size=96, maxw=1600, at=0.0,
                  stagger=0.14),
            Text("Collega i tuoi acquirenti al nostro ecosistema sulla Costa Blanca: tracciamento in tempo reale e "
                 "*15% di compenso pagato direttamente a te*.", 120, 545, size=31, maxw=1050, color=SOFT,
                 hl=COL["orange_l"], at="aiutarli"),
            Stat(120, 745, 360, 175, "{}%", [15], "Compenso diretto per l'agente su ogni rogito", at="segnali"),
            Stat(510, 745, 360, 175, "{}%", [100], "Tracciamento dell'agente dal primo clic", at="tutto"),
            Stat(900, 745, 360, 175, "€{}", [0], "Zero costi, licenze o minimi", at="15"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at=("15", 0.4), anim="right"),
        ]))

    # 2 · L'OPPORTUNITÀ ---------------------------------------------------
    els = header("01 · L'opportunità", "Mantieni il cliente —\n*e il compenso*", False, size=72, maxw=1000)
    els += [
        Text("Migliaia di acquirenti internazionali acquistano ogni anno sulla costa mediterranea spagnola.",
             120, 410, size=28, maxw=960, color=COL["slate"], at="migliaia"),
        Card(120, 530, 960, 190, [
            ("cross", 32, 34, 44, COL["red"]),
            ("t", 96, 36, "Il divario attuale", 28, 760, COL["navy"]),
            ("t", 96, 82, "Senza nessuno sul posto in Spagna, *il tuo cliente può finire su un portale online — "
             "e qualcun altro incassa il compenso.*", 23, 450, COL["slate"],
             {"maxw": 830, "lh": 1.42, "hl": COL["red"]}),
        ], at="Senza", accent=COL["red"]),
        Card(120, 750, 960, 200, [
            ("check", 32, 34, 44, COL["green"]),
            ("t", 96, 36, "La nostra soluzione chiavi in mano", 28, 760, WHITE),
            ("t", 96, 82, "Gestiamo *il 100% del processo in Spagna* — e la paternità del cliente è garantita "
             "sin dal primo clic.", 23, 450, SOFT, {"maxw": 830, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="gestiamo"),
        Photo(1140, 170, 660, 780, B2C + "happy_buyer_couple.png", kb=(1.0, 1.16), pan=((0.4, 0.4), (0.6, 0.5)),
              at=-0.2, tag="Costa Blanca · Alicante"),
    ]
    S.append(Scene("s02",
        "Ogni anno migliaia di acquirenti internazionali comprano sulla costa mediterranea spagnola. Senza "
        "nessuno sul posto, rischi di perdere quel cliente verso un portale online. Noi gestiamo l'intero "
        "processo in Spagna e il cliente resta tuo.",
        Background("light"), els, header=HDR, page=1))

    # 3 · COME FUNZIONA ---------------------------------------------------
    eslabones = [("Condividi il tuo link", "Il tuo *link di segnalazione personale* associa ogni acquirente "
                  "a te — direttamente o sotto un Ambassador.", "Condividi", "Tu"),
                 ("Gestiamo tutto al 100%", "Webinar, tour VIP, avvocati, mutui e notaio ad Alicante.",
                  "occupiamo", "The Spain Connection"),
                 ("Guadagni il 15%", "*15% della commissione lato acquirente*, pagato direttamente a te — o "
                  "tramite il tuo broker.", "ricevi", "Il tuo compenso")]
    els = header("02 · Come funziona", "Semplice per te,\n*gestito da noi*", True, size=84)
    for i, (t, b, k, tag) in enumerate(eslabones):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 555, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    checks = ["Nessuna licenza spagnola", "Protezione cliente 24 mesi", "Pagato entro 30 gg lavorativi",
              "Valido anche con Ambassador"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("ricevi", 0.3 + i * 0.3)))
    S.append(Scene("s03",
        "È davvero semplice. Condividi il tuo link di segnalazione personale. Noi ci occupiamo di tutto in "
        "Spagna: webinar, tour VIP, avvocati, mutui e notaio. E ricevi il 15% della commissione lato "
        "acquirente, pagato direttamente a te.",
        Background("dark", B2C + "vip_tour_car.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · PIATTAFORMA -----------------------------------------------------
    feats = [("I MIEI CLIENTI", "Registrazione istantanea acquirenti", "portale"),
             ("TRACCIAMENTO", "Protezione cliente 24 mesi", "segnalato"),
             ("KANBAN LIVE", "Ogni acquirente, in ogni fase", "vivo"),
             ("FINANZA", "Verifica il tuo compenso del 15%", "notaio")]
    els = header("03 · Portale agente", "Segui ogni fase,\n*dal vivo*", True, size=80, maxw=760)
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
                        at=("primo", i * 0.16), anim="up", dist=20))
        px += int(tracked_len(e.upper(), font(15, 720), 15 * 0.16) + 30) + 12
        if i < 5:
            els.append(Text("→", px - 4, 862, size=22, weight=700, color=COL["orange_l"],
                            at=("primo", i * 0.16 + 0.1), anim="fade"))
            px += 24
    els.append(Slideshow(870, 200, 930, 581, [
        (REC + "dashboard.jpg", 0.0, "La tua dashboard agente"),
        (REC + "referral.jpg", "segnalato", "Il tuo link di segnalazione personale"),
        (REC + "pipeline.jpg", "vivo", "Pipeline acquirenti dal vivo"),
    ], kb=(1.0, 1.06), r=20, at=-0.2))
    S.append(Scene("s04",
        "E puoi seguire ogni fase. Il tuo portale agente mostra dal vivo ogni acquirente che hai segnalato, dal "
        "primo contatto fino al notaio.",
        Background("navy"), els, header=HDR, page=3))

    # 5 · QUANTO GUADAGNI -------------------------------------------------
    filas = [("Appartamento ad Alicante", "€350.000", "€17.500", 2625, "appartamento"),
             ("Villa premium sulla Costa Blanca", "€600.000", "€30.000", 4500, "villa"),
             ("Villa di lusso fronte mare", "€1.200.000", "€60.000", 9000, "mare")]
    els = header("04 · Quanto guadagni", "*15%* della commissione lato\nacquirente, diretto a te", False, size=66,
                 maxw=1100)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [15], "della commissione acquirente del 5%, bonificata entro 30 "
             "giorni lavorativi", style="navy", num_size=96, label_size=21, at="guadagnare"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "TIPO DI IMMOBILE", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PREZZO", 16, 720, COL["gray"], 2.4),
            ("tr", 1010, 26, "COMMISSIONE (5%)", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "IL TUO 15%", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at=("guadagnare", 0.3), anim="fade"),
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
    els.append(chip(120, 912, 1680, 70, "check", "*Serve il pagamento tramite broker?* Firmiamo un accordo al "
                    "25% con il tuo Managing Broker.", style="ice", size=23, at="broker"))
    S.append(Scene("s05",
        "Quindi, quanto puoi guadagnare? Un appartamento da trecentocinquantamila euro ti riconosce "
        "duemilaseicentoventicinque euro. Una villa da seicentomila euro, quattromilacinquecento. E una villa "
        "fronte mare da un milione e duecentomila euro? Novemila euro. E se il tuo mercato lo richiede, possiamo "
        "pagare tramite il tuo broker.",
        Background("light"), els, header=HDR, page=4))

    # 6 · INIZIA ORA ------------------------------------------------------
    pasos = [("Crea il tuo account agente", "Registrati gratis su *thespainconnection.com* e scegli il profilo "
              "Agente / Realtor.", "Crea"),
             ("Firma il tuo accordo", "Inserisci i tuoi dati e firma il tuo Accordo Agente Diretto — o collega "
              "il tuo broker.", "firma"),
             ("Condividi il tuo link", "Invia il tuo link agli acquirenti o invitali al prossimo webinar dal vivo.",
              "condividi")]
    els = header("05 · Inizia ora", "Attiva il tuo link di\nsegnalazione Spagna *oggi*", True, size=78, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "IL TUO COLLEGAMENTO DIRETTO CON LA SPAGNA", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Managing Director · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="vediamo", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Meno di 5 minuti", 34, 780, WHITE),
            ("t", 40, 86, "per iniziare a segnalare acquirenti", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="cinque", anim="right"),
    ]
    S.append(Scene("s06",
        "Iniziare richiede meno di cinque minuti. Crea il tuo account agente, firma l'accordo e condividi il tuo "
        "link. Non vediamo l'ora di accogliere i tuoi clienti sulla Costa Blanca!",
        Background("dark", IMG + "aerial.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=5))

    # 7 · CHIUSURA DI MARCA -----------------------------------------------
    S.append(Scene("s07", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Tu segnali. Noi gestiamo la Spagna. Tu guadagni.", 260, 660, size=34, weight=500, color=SOFT,
             maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
