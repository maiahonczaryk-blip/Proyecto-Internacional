"""Video 5 (IT) — Che cos'è The Spain Connection? · Panoramica generale · taglio breve e dinamico."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Stat, Text, Title, chip, header, step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "es"

VOZ = "it-IT-ElsaNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "What_is_The_Spain_Connection_IT.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "The Spain Connection"


def escenas():
    S = []

    # 1 · COPERTINA -------------------------------------------------------
    S.append(Scene("s01",
        "Ciao, e benvenuti in The Spain Connection! Siamo la divisione internazionale di RE/MAX Inmomás, sulla "
        "splendida Costa Blanca spagnola. La nostra missione è semplice: collegare acquirenti italiani ed europei "
        "e professionisti immobiliari con la Spagna, in modo semplice e sicuro.",
        Background("dark", B2C + "alicante_premium_hero.png", kb=(1.0, 1.2), pan=((0.5, 0.35), (0.5, 0.6))),
        [
            Pill("by RE/MAX Inmomás · Costa Blanca, Spagna", 120, 240, at=-0.3),
            Title("Il tuo ponte\nverso la *Spagna*", 120, 320, size=110, maxw=1400, at=0.0, stagger=0.14),
            Text("Colleghiamo acquirenti italiani ed europei e professionisti immobiliari con la Spagna — *in modo "
                 "semplice e sicuro*.", 120, 570, size=32, maxw=1000, color=SOFT, hl=COL["orange_l"], at="missione"),
            Stat(120, 745, 360, 175, "{}+", [30], "anni di RE/MAX Inmomás sulla Costa Blanca",
                 at="internazionale"),
            Stat(510, 745, 360, 175, "{}", [4], "sedi in tutta la Costa Blanca", at="Costa"),
            Stat(900, 745, 360, 175, "{}+", [115], "agenti immobiliari locali", at="splendida"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at="collegare", anim="right"),
        ]))

    # 2 · PERCHÉ LA SPAGNA ------------------------------------------------
    S.append(Scene("s02",
        "Allora, perché la Spagna? Oltre 320 giorni di sole all'anno, un costo della vita dal 40 al 60% inferiore "
        "rispetto alle grandi città in Italia ed Europa, il paese più sano al mondo e voli per tutta Europa. Non "
        "sorprende che così tanti italiani ed europei si stiano innamorando della Costa Blanca.",
        Background("dark", IMG + "promenade.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Perché la Spagna", "Sole, risparmio e\n*una vita migliore*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Giorni di sole all'anno", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{}–{}%", [40, 60], "Costo inferiore alle grandi città in Italia ed Europa",
                 icon="💶", num_size=70, at="40"),
            Stat(960, 520, 400, 200, "Nº {}", [1], "Paese più sano (Bloomberg)", icon="🏥", num_size=70,
                 at="sano"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Collegamenti aerei da Alicante", icon="✈️", num_size=70,
                 at="voli"),
            Card(120, 790, 1200, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "Città sicure e vivibili · Spiagge Bandiera Blu · *libera "
                                        "circolazione UE*", 32, 600, WHITE,
                                        {"maxw": 1120, "hl": COL["orange_l"]})],
                 style="glass", r=18, at="sorprende", anim="left"),
        ], header=HDR, page=1))

    # 3 · COME FUNZIONA ---------------------------------------------------
    flujo = [("Professionisti e acquirenti", "Broker, agenti, ambassador e collaboratori in Italia ed Europa "
              "*collegano i loro clienti*.", "professionisti", "Italia ed Europa"),
             ("La nostra piattaforma", "Ogni segnalazione è *tracciata in tempo reale* — dal primo clic fino al "
              "notaio.", "piattaforma", "The Spain Connection"),
             ("Il nostro team in Spagna", "Webinar, tour VIP, legale, mutui e rogito — *tutto sul posto* ad "
              "Alicante.", "team", "Costa Blanca")]
    els = header("02 · Come funziona", "Un unico ponte,\n*dall'inizio alla fine*", True, size=84)
    for i, (t, b, k, tag) in enumerate(flujo):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 300, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 560, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    etapas = ["Webinar", "Selezione", "Visita VIP", "Offerta", "Notaio", "Chiavi!"]
    px = 120
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 800, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=17,
                        at=("chiavi", -1.2 + i * 0.2), anim="up", dist=20))
        px += int(motor.tracked_len(e.upper(), motor.font(17, 720), 17 * 0.16) + 34) + 12
        if i < 5:
            els.append(Text("→", px - 2, 801, size=26, weight=700, color=COL["orange_l"],
                            at=("chiavi", -1.1 + i * 0.2), anim="fade"))
            px += 30
    S.append(Scene("s03",
        "Ecco come funziona. I professionisti in Italia ed Europa collegano i loro clienti attraverso la nostra "
        "piattaforma, dove ogni segnalazione viene tracciata in tempo reale. E il nostro team in Spagna si occupa "
        "di tutto sul posto, dal primo webinar fino alla consegna delle chiavi.",
        Background("navy"), els, header=HDR, page=2))

    # 4 · PARTNER ---------------------------------------------------------
    socios = [(REC + "remax-inmomas.png", "Immobiliare", "Trova, negozia e chiude la casa giusta. Oltre 30 "
               "anni, 4 sedi, 115+ agenti.", "Inmomás"),
              (REC + "fuster.png", "Legale e fiscale", "Due diligence, NIE, registrazione UE, contratti e "
               "consulenza fiscale. Oltre 25 anni.", "Fuster"),
              (REC + "uci.png", "Mutui", "Mutui per non residenti fino al 70% LTV, con pre-valutazione in "
               "48 ore.", "mutui"),
              (REC + "holidays.png", "Affitti turistici", "Arredamento, licenza turistica e gestione completa degli "
               "affitti brevi.", "Holidays")]
    els = header("03 · I nostri partner", "Un team di\n*esperti di fiducia*", False, size=76)
    for i, (lg, area, txt, k) in enumerate(socios):
        els.append(Card(120 + i * 425, 440, 400, 390, [
            ("img", 30, 30, lg, 340, 110),
            ("line", 30, 170, 370, 170, COL["line"], 2),
            ("tr", 30, 196, area.upper(), 17, 720, COL["blue"], 2.6),
            ("t", 30, 236, txt, 23, 480, COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], at=k, accent=COL["orange"] if i == 3 else COL["blue"], accent_side="top"))
    S.append(Scene("s04",
        "Dietro a tutto c'è un team di partner fidati. RE/MAX Inmomás trova e negozia la casa giusta. Fuster "
        "and Associates si occupa di aspetti legali, registrazione UE e imposte. U.C.I. offre mutui per non "
        "residenti. E Inmomás Holidays può arredare e mettere a reddito il tuo immobile.",
        Background("light", bignum="03"), els, header=HDR, page=3))

    # 5 · RUOLI -----------------------------------------------------------
    roles = [("Broker", "25%", "Una divisione Spagna chiavi in mano per tutta l'agenzia — gli agenti "
              "segnalano, l'agenzia guadagna.", "broker", "🏢"),
             ("Agenti", "15%", "Segnala i tuoi clienti con un link personale e ricevi il compenso direttamente.",
              "agenti", "🤝"),
             ("Ambassador", "15% / 25%", "Costruisci una rete di broker, agenti e acquirenti — e guadagna su "
              "tutta la rete.", "ambassador", "👑"),
             ("Collaboratori", "10%", "Professionisti di relocation, legali o fiscali che segnalano clienti in "
              "Spagna.", "collaboratori", "🧭")]
    els = header("04 · Un ruolo per tutti", "Chi può entrare\n*nella rete*?", False, size=76)
    for i, (t, fee, b, k, e) in enumerate(roles):
        dark = i == 2
        els.append(Card(120 + i * 425, 440, 400, 400, [
            ("e", 30, 30, e, 56),
            ("t", 30, 110, t, 32, 780, WHITE if dark else COL["navy"]),
            ("t", 30, 160, fee, 46, 800, COL["orange"] if dark else COL["blue"]),
            ("line", 30, 232, 370, 232, (255, 255, 255, 60) if dark else COL["line"], 2),
            ("t", 30, 254, b, 22, 480, SOFT if dark else COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], style="navy" if dark else "light", at=k, anim="up"))
    els.append(chip(120, 875, 1680, 80, "check", "*Nessuna licenza spagnola, zero costi, nessun minimo* — ogni "
                    "rogito viene pagato con bonifico internazionale entro 30 giorni lavorativi.", style="ice",
                    size=23, at=("segnalazione", 0.3)))
    S.append(Scene("s05",
        "E c'è un ruolo per tutti. I broker ottengono una divisione Spagna chiavi in mano e guadagnano il 25%. "
        "Gli agenti segnalano i propri clienti e guadagnano il 15%. Gli ambassador costruiscono un'intera rete e "
        "guadagnano su tutta la rete. E i collaboratori, come consulenti fiscali o di relocation, guadagnano il "
        "10% su ogni segnalazione.",
        Background("light", bignum="04"), els, header=HDR, page=4))

    # 6 · PER GLI ACQUIRENTI ----------------------------------------------
    S.append(Scene("s06",
        "E per gli acquirenti? Un team dedicato, dalla prima videochiamata fino alle chiavi. Oltre 150 nuovi "
        "complessi verificati, un processo chiaro da quattro a otto settimane e la possibilità di acquistare al "
        "100% a distanza.",
        Background("dark", B2C + "key_handover_villa.png", kb=(1.04, 1.2), pan=((0.6, 0.5), (0.4, 0.5))),
        header("05 · Per gli acquirenti", "Dalla prima chiamata\n*alle tue chiavi*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [150], "Nuovi complessi verificati", icon="🏡", num_size=70,
                 at="150"),
            Stat(540, 520, 400, 200, "{}–{}", [4, 8], "Settimane · processo di acquisto completo", icon="🗓️",
                 num_size=70, at="quattro"),
            Stat(960, 520, 400, 200, "{}%", [100], "Acquisto a distanza possibile", icon="💻", num_size=70,
                 count=0.9, at="possibilità"),
            chip(120, 780, 1240, 110, "🛡️", "*Un unico referente* — immobile, legale, mutuo e post-vendita.",
                 style="glass", size=27, at="dedicato"),
        ], header=HDR, page=5))

    # 7 · CONNETTITI ------------------------------------------------------
    S.append(Scene("s07",
        "Quindi, che tu stia acquistando una casa o aiutando altri ad acquistarne una, saremo felici di darti il "
        "benvenuto. Visita thespainconnection.com e colleghiamoci con la Spagna!",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("06 · Connettiamoci", "Il tuo collegamento con la Spagna\n*inizia qui*", True, size=80, maxw=1500) + [
            chip(120, 480, 820, 130, "🏡", "Vuoi acquistare una casa?", sub="Prenota una videochiamata gratuita "
                 "e senza impegno.", style="glass", size=30, at="acquistando"),
            chip(980, 480, 820, 130, "💼", "Sei un professionista immobiliare?",
                 sub="Registrati gratis e scegli il tuo profilo: Broker, Agente o Ambassador.", style="glass",
                 size=30, at="aiutando"),
            Card(120, 660, 1000, 240, [
                ("tr", 40, 36, "IL TUO CONTATTO DIRETTO", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Broker & Managing Director · RE/MAX Inmomás", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="benvenuto", anim="left"),
            Card(1160, 660, 640, 240, [
                ("t", 40, 44, "Colleghiamoci\ncon la Spagna", 40, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="Visita", anim="right"),
        ], header=HDR, page=6))

    # 8 · CHIUSURA DI MARCA -----------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Il tuo ponte verso la Spagna — per acquirenti e professionisti immobiliari.", 260, 660, size=34,
             weight=500, color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
