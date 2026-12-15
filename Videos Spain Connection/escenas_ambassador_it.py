"""Video 4 (IT) — Presentazione Ambassador Internazionale · The Spain Connection · taglio breve e dinamico."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "it-IT-ElsaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.30
ARCHIVO = "Ambassador_Presentation_The_Spain_Connection_IT.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Programma Ambassador"


def escenas():
    S = []

    # 1 · COPERTINA -------------------------------------------------------
    S.append(Scene("s01",
        "Ciao! Conosci broker, agenti immobiliari o investitori che amano la Spagna? Allora questo fa per te. "
        "Diventa Ambassador Internazionale di The Spain Connection e costruisci la tua rete immobiliare con la "
        "Spagna.",
        Background("dark", IMG + "cover-sunset.jpg", kb=(1.0, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        [
            Pill("Programma Executive Ambassador", 120, 240, at=-0.3),
            Title("Costruisci la tua\n*rete internazionale*", 120, 320, size=96, maxw=1600, at=0.0, stagger=0.14),
            Text("Fai crescere il tuo ombrello di broker, agenti, collaboratori e acquirenti — e guadagna il "
                 "*15% su tutta la rete, o il 25% sugli acquirenti diretti*.", 120, 545, size=31, maxw=1080,
                 color=SOFT, hl=COL["orange_l"], at="amano"),
            Stat(120, 745, 360, 175, "{}% / {}%", [15, 25], "Compenso rete · compenso diretto", at="Ambassador"),
            Stat(510, 745, 360, 175, "{}", [4], "Canali: broker, agenti, collaboratori e acquirenti",
                 at="costruisci"),
            Stat(900, 745, 360, 175, "{}%", [100], "Tracciamento ombrello multilivello", at="rete"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at=("rete", 0.5), anim="right"),
        ]))

    # 2 · IL RUOLO --------------------------------------------------------
    els = header("01 · Il ruolo", "Un connettore,\n*non un agente*", False, size=76, maxw=1000)
    els += [
        Text("Un partner executive di sviluppo che apre le porte nel proprio mercato — e guadagna su ogni "
             "rogito della propria rete.", 120, 410, size=28, maxw=960, color=COL["slate"], at="connettore"),
        Card(120, 540, 960, 190, [
            ("e", 32, 32, "🤝", 48),
            ("t", 100, 36, "Tu apri le porte", 28, 760, COL["navy"]),
            ("t", 100, 82, "Presenta l'alleanza a *agenzie broker, team di agenti, collaboratori e investitori* "
             "con i nostri materiali pronti all'uso.", 23, 450, COL["slate"],
             {"maxw": 820, "lh": 1.42, "hl": COL["blue"]}),
        ], at="porte", accent=COL["blue"]),
        Card(120, 760, 960, 190, [
            ("e", 32, 32, "☀️", 48),
            ("t", 100, 36, "Noi facciamo tutto in Spagna", 28, 760, WHITE),
            ("t", 100, 82, "Webinar, tour VIP, legale, mutui e rogito — *gestiti dal nostro team ad Alicante*.",
             23, 450, SOFT, {"maxw": 820, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="Alicante"),
        Photo(1140, 170, 660, 780, REC + "espana.jpg", kb=(1.0, 1.14), pan=((0.5, 0.3), (0.5, 0.6)),
              at=-0.2, tag="Alicante · Costa Blanca"),
    ]
    S.append(Scene("s02",
        "Come Ambassador sei un connettore, non un agente. Tu apri le porte nel tuo mercato, e il nostro team ad "
        "Alicante si occupa di tutto il resto: webinar, tour VIP, legale, mutui e rogito.",
        Background("light"), els, header=HDR, page=1))

    # 3 · CANALI DI CRESCITA ----------------------------------------------
    canales = [("Agenzie broker · 25%", "Integra intere agenzie. I loro agenti e collaboratori collegati sono "
                "*tracciati sotto il tuo ombrello*.", "agenzie", "Canale 1"),
               ("Agenti 15% · Collab. 10%", "Collega agenti diretti e collaboratori di relocation, legali o "
                "fiscali.", "agenti", "Canale 2"),
               ("Acquirenti diretti · 25%", "Segnala tu stesso un acquirente e *guadagni l'intero 25%* invece "
                "del 15%.", "direttamente", "Canale 3")]
    els = header("02 · Il tuo ombrello", "Tre modi per\n*far crescere la tua rete*", True, size=82)
    for i, (t, b, k, tag) in enumerate(canales):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=29, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
    checks = ["Nessuna licenza spagnola", "I partner mantengono il 100%", "Tracciamento multilivello",
              "Zero costi o quote"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("collaboratori", 0.4 + i * 0.35)))
    S.append(Scene("s03",
        "Puoi far crescere la tua rete in tre modi. Inserisci intere agenzie broker, che guadagnano il 25%. "
        "Collega agenti al 15% e collaboratori al 10%. Oppure segnala direttamente un acquirente, e guadagni tu "
        "l'intero 25%.",
        Background("dark", B2C + "advisory_team_meeting.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · IL TUO REDDITO --------------------------------------------------
    filas = [("Fase di lancio", "Contatti diretti + primi partner", "3 / anno", 9000, "Tre#2"),
             ("Rete in crescita", "3–4 agenzie broker attive", "8 / anno", 24000, ("Tre#2", 1.2)),
             ("Rete regionale consolidata", "Broker, agenti e acquirenti", "15 / anno", 45000, "Quindici")]
    els = header("03 · Il tuo reddito", "Costruiscila una volta,\n*guadagna su ogni rogito*", False, size=68,
                 maxw=1100)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [15], "netti su ogni rogito della tua rete — i partner mantengono il "
             "100% del loro compenso", style="navy", num_size=96, label_size=21, at="netto"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "FASE DELLA RETE", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PROFILO", 16, 720, COL["gray"], 2.4),
            ("tr", 1110, 26, "ROGITI", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "IL TUO 15% NETTO", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at="media", anim="fade"),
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
    els.append(chip(120, 912, 1680, 70, "check", "*Vendita media €400.000 → €3.000 netti a rogito*, bonificati "
                    "entro 30 giorni lavorativi dal notaio.", style="ice", size=23, at="rogito#2"))
    S.append(Scene("s04",
        "Ed ecco la parte migliore. Guadagni il 15% netto su ogni rogito nella tua rete, e i tuoi partner non "
        "perdono un centesimo della loro quota. Con una vendita media di quattrocentomila euro, sono tremila euro "
        "a rogito. Tre rogiti all'anno fanno novemila euro. Quindici rogiti? Quarantacinquemila euro.",
        Background("light"), els, header=HDR, page=3))

    # 5 · PORTALE E WEBINAR -----------------------------------------------
    feats = [("LINK MASTER", "Link per ogni tipo di partner", "partner"),
             ("MULTILIVELLO", "Ogni acquirente tracciato a te", "acquirente"),
             ("FINANZA", "Pipeline, compensi ed export Excel", "compenso"),
             ("WEBINAR", "Webinar B2B e acquirenti, viaggi VIP", "webinar")]
    els = header("04 · Portale executive", "Vedi tutta la tua\nrete, *dal vivo*", True, size=80, maxw=760)
    for i, (tag, t, k) in enumerate(feats):
        els.append(Card(120, 440 + i * 108, 680, 92, [
            ("sq", 22, 18, i + 1, 56, COL["orange"] if i == 3 else COL["blue_l"], WHITE),
            ("tr", 100, 18, tag, 16, 720, COL["orange_l"], 2.6),
            ("t", 100, 42, t, 26, 700, WHITE),
        ], style="glass", r=18, at=k, anim="left"))
    els += [
        Pill("“Beyond Borders” · Webinar B2B", 870, 860, fill=(255, 255, 255, 46), size=15, at="professionisti",
             anim="up", dist=20),
        Pill("“Spain Unlocked” · Webinar acquirenti", 1300, 860, fill=COL["orange"], size=15, at="acquirenti",
             anim="up", dist=20),
        Slideshow(870, 200, 930, 581, [
            (REC + "dashboard.jpg", 0.0, "Dashboard executive"),
            (REC + "pipeline.jpg", "compenso", "Pipeline e compensi dal vivo"),
            (REC + "webinar_call.jpg", "webinar", "Webinar dal vivo"),
        ], kb=(1.0, 1.06), r=20, at=-0.2),
    ]
    S.append(Scene("s05",
        "Vedrai tutto nel tuo portale executive: ogni partner, ogni acquirente e ogni compenso, dal vivo. E "
        "alimentiamo il tutto con due serie di webinar dal vivo, una per professionisti e una per acquirenti, "
        "oltre ai viaggi VIP ad Alicante.",
        Background("navy"), els, header=HDR, page=4))

    # 6 · INIZIA ORA ------------------------------------------------------
    pasos = [("Attiva il tuo profilo", "Visita *thespainconnection.com* e il nostro team direttivo attiverà il "
              "tuo account.", "Attiva"),
             ("Firma il tuo accordo", "Inserisci i tuoi dati fiscali e bancari per formalizzare il tuo accordo "
              "B2B al 15%.", "firma"),
             ("Condividi i tuoi 4 link", "Presenta l'alleanza a broker, agenti e partner — e collegati ai nostri "
              "webinar.", "condividere")]
    els = header("05 · Inizia ora", "Diventa Ambassador\n*oggi stesso*", True, size=80, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=28, bsize=22, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "DIREZIONE ESPANSIONE INTERNAZIONALE", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Managing Director · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="direttivo", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Guida la crescita", 34, 780, WHITE),
            ("t", 40, 86, "con supporto completo da Alicante", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="supportarti", anim="right"),
    ]
    S.append(Scene("s06",
        "Pronto a fare da apripista? Attiva il tuo profilo, firma l'accordo e inizia a condividere i tuoi link. "
        "Il nostro team direttivo ad Alicante è qui per supportarti in ogni fase.",
        Background("dark", IMG + "castle.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=5))

    # 7 · CHIUSURA DI MARCA -----------------------------------------------
    S.append(Scene("s07", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Costruisci la tua rete una volta. Guadagna su ogni rogito.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
