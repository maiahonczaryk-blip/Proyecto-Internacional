"""Vidéo 4 (FR) — Présentation pour Ambassadeurs Internationaux · The Spain Connection."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "fr-FR-YvesNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.30
ARCHIVO = "Presentation_Ambassadeurs_The_Spain_Connection_FR.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Programme Ambassadeurs"


def escenas():
    S = []

    # 1 · COUVERTURE ------------------------------------------------------
    S.append(Scene("s01",
        "Bonjour ! Vous connaissez des agences, agents ou investisseurs attirés par l'Espagne ? Alors ceci est "
        "pour vous. Devenez Ambassadeur International The Spain Connection, et bâtissez votre propre réseau "
        "immobilier vers l'Espagne.",
        Background("dark", IMG + "cover-sunset.jpg", kb=(1.0, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        [
            Pill("Programme Exécutif Ambassadeurs", 120, 240, at=-0.3),
            Title("Bâtissez votre propre\n*réseau* international", 120, 320, size=92, maxw=1600, at=0.0, stagger=0.14),
            Text("Développez votre parapluie d'agences, agents, apporteurs et acheteurs — et percevez *15 % net sur "
                 "votre réseau, ou 25 % en client direct*.", 120, 545, size=31, maxw=1080, color=SOFT,
                 hl=COL["orange_l"], at="attirés"),
            Stat(120, 745, 360, 175, "{}% / {}%", [15, 25], "Honoraires réseau · client direct",
                 at="Ambassadeur"),
            Stat(510, 745, 360, 175, "{}", [4], "Canaux : agences, agents, apporteurs & acheteurs",
                 at="bâtissez"),
            Stat(900, 745, 360, 175, "{}%", [100], "Traçabilité multiniveau du parapluie", at="réseau"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at=("réseau", 0.5), anim="right"),
        ]))

    # 2 · LE RÔLE ---------------------------------------------------------
    els = header("01 · Le rôle", "Un connecteur,\n*pas un agent*", False, size=76, maxw=1000)
    els += [
        Text("Un partenaire exécutif de croissance qui ouvre des portes sur son marché — et gagne sur chaque vente "
             "de son réseau.", 120, 410, size=28, maxw=960, color=COL["slate"], at="connecteur"),
        Card(120, 540, 960, 190, [
            ("e", 32, 32, "🤝", 48),
            ("t", 100, 36, "Vous ouvrez les portes", 28, 760, COL["navy"]),
            ("t", 100, 82, "Présentez l'alliance aux *agences, équipes de mandataires, apporteurs et investisseurs* "
             "avec nos supports clés en main.", 23, 450, COL["slate"], {"maxw": 820, "lh": 1.42, "hl": COL["blue"]}),
        ], at="portes", accent=COL["blue"]),
        Card(120, 760, 960, 190, [
            ("e", 32, 32, "☀️", 48),
            ("t", 100, 36, "Nous gérons tout en Espagne", 28, 760, WHITE),
            ("t", 100, 82, "Conférences, visites VIP, juridique, financement et signature — *pilotés par notre équipe à "
             "Alicante*.", 23, 450, SOFT, {"maxw": 820, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="Alicante"),
        Photo(1140, 170, 660, 780, REC + "espana.jpg", kb=(1.0, 1.14), pan=((0.5, 0.3), (0.5, 0.6)),
              at=-0.2, tag="Alicante · Costa Blanca"),
    ]
    S.append(Scene("s02",
        "En tant qu'Ambassadeur, vous êtes un connecteur, pas un agent. Vous ouvrez des portes sur votre marché, et "
        "notre équipe à Alicante s'occupe de tout le reste : conférences, visites VIP, juridique, crédit et clôture.",
        Background("light"), els, header=HDR, page=1))

    # 3 · CANAUX DE CROISSANCE --------------------------------------------
    canales = [("Agences · 25 %", "Intégrez des cabinets complets. Leurs agents et partenaires associés *restent "
                "dans votre parapluie*.", "agences", "Canal 1"),
               ("Agents 15 % · Apport. 10 %", "Connectez des agents directs et des apporteurs en relocation, "
                "juridique ou patrimoine.", "agents", "Canal 2"),
               ("Acheteurs directs · 25 %", "Recommandez un client directement et *encaissez 25 % intégral* au lieu de "
                "15 %.", "directement", "Canal 3")]
    els = header("02 · Votre parapluie", "Trois leviers pour\n*développer votre réseau*", True, size=80)
    for i, (t, b, k, tag) in enumerate(canales):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=28, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
    checks = ["Sans licence espagnole", "Vos partenaires gardent 100 %", "Traçabilité multiniveau auto",
              "Zéro cotisation ni quota"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("apporteurs", 0.4 + i * 0.35)))
    S.append(Scene("s03",
        "Vous développez votre parapluie de trois manières. Intégrez des agences complètes, qui gagnent 25 %. "
        "Connectez des agents à 15 % et des apporteurs à 10 %. Ou recommandez un acheteur directement, et touchez "
        "25 % intégral.",
        Background("dark", B2C + "advisory_team_meeting.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · VOS REVENUS -----------------------------------------------------
    filas = [("Phase de lancement", "Directs & premiers partenaires", "3 / an", 9000, "Trois#2"),
             ("Parapluie en croissance", "3–4 agences actives", "8 / an", 24000, ("Trois#2", 1.2)),
             ("Réseau régional établi", "Agences, agents & acheteurs", "15 / an", 45000, "Quinze")]
    els = header("03 · Vos revenus", "Bâtissez une fois,\n*encaissez à chaque vente*", False, size=66, maxw=1100)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [15], "nets sur chaque vente de votre réseau — vos partenaires "
             "conservent 100 % de leur part", style="navy", num_size=96, label_size=21, at="net"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "ÉTAPE DU RÉSEAU", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PROFIL", 16, 720, COL["gray"], 2.4),
            ("tr", 1110, 26, "VENTES", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "VOTRE 15 % NET", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at="moyenne", anim="fade"),
    ]
    for i, (n, p, c, v, k) in enumerate(filas):
        y = 545 + i * 120
        els.append(Card(120, y, 1680, 100, [
            ("e", 30, 26, ["🌱", "📈", "👑"][i], 46),
            ("t", 96, 30, n, 28, 700, COL["navy"]),
            ("t", 720, 33, p, 22, 500, COL["slate"]),
            ("t", 1110, 32, c, 26, 600, COL["slate"]),
        ], at=k, anim="left"))
        els.append(Stat(1480, y + 12, 300, 76, "{} €", [v], "", style="blue", num_size=38, num_color=WHITE,
                        nx=28, ny=14, at=(k[0], k[1] + 0.5) if isinstance(k, tuple) else (k, 0.5), r=16,
                        anim="scale"))
    els.append(chip(120, 912, 1680, 70, "check", "*Vente moyenne de 400 000 € → 3 000 € nets par clôture*, "
                    "virés sous 30 jours ouvrés après le notaire.", style="ice", size=23, at="clôture"))
    S.append(Scene("s04",
        "Et voici le meilleur. Vous gagnez 15 % net sur chaque vente de votre réseau, sans jamais réduire la part "
        "de vos partenaires. Pour une vente moyenne de quatre cent mille euros, cela représente trois mille euros "
        "par clôture. Trois ventes par an font neuf mille euros. Quinze ventes ? Quarante-cinq mille euros.",
        Background("light"), els, header=HDR, page=3))

    # 5 · PORTAIL & CONFÉRENCES -------------------------------------------
    feats = [("LIEN MAÎTRE", "Liens pour chaque type de partenaire", "partenaire"),
             ("MULTINIVEAU", "Chaque acheteur rattaché à vous", "acheteur"),
             ("FINANCES", "Pipeline, honoraires & export Excel", "honoraire"),
             ("CONFÉRENCES", "Webinaires B2B & clients, séjours VIP", "conférence")]
    els = header("04 · Portail exécutif", "Pilotez votre réseau,\n*en direct*", True, size=68, maxw=710)
    for i, (tag, t, k) in enumerate(feats):
        els.append(Card(120, 440 + i * 108, 680, 92, [
            ("sq", 22, 18, i + 1, 56, COL["orange"] if i == 3 else COL["blue_l"], WHITE),
            ("tr", 100, 18, tag, 16, 720, COL["orange_l"], 2.6),
            ("t", 100, 42, t, 25, 700, WHITE),
        ], style="glass", r=18, at=k, anim="left"))
    els += [
        Pill("« Beyond Borders » · B2B", 870, 860, fill=(255, 255, 255, 46), size=15, at="professionnels",
             anim="up", dist=20),
        Pill("« Spain Unlocked » · acquéreurs", 1280, 860, fill=COL["orange"], size=15, at="acquéreurs",
             anim="up", dist=20),
        Slideshow(870, 200, 930, 581, [
            (REC + "dashboard.jpg", 0.0, "Tableau de bord exécutif"),
            (REC + "pipeline.jpg", "honoraire", "Pipeline & honoraires en direct"),
            (REC + "webinar_call.jpg", "conférence", "Conférences en direct"),
        ], kb=(1.0, 1.06), r=20, at=-0.2),
    ]
    S.append(Scene("s05",
        "Vous visualisez tout dans votre espace exécutif : chaque partenaire, chaque acheteur et chaque honoraire, "
        "en direct. Et nous animons deux séries de conférences en ligne, pour professionnels et pour acquéreurs, "
        "ainsi que des séjours VIP à Alicante.",
        Background("navy"), els, header=HDR, page=4))

    # 6 · DÉMARRER --------------------------------------------------------
    pasos = [("Activez votre profil", "Visitez *thespainconnection.com* et notre direction active votre "
              "compte.", "Activez"),
             ("Signez votre convention", "Ajoutez vos données fiscales et bancaires pour signer votre accord à 15 %.",
              "signez"),
             ("Partagez vos 4 liens", "Présentez l'alliance aux agences, agents et apporteurs grâce à nos "
              "conférences.", "partager")]
    els = header("05 · Commencez", "Devenez Ambassadeur\n*aujourd'hui*", True, size=80, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=27, bsize=21, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "DIRECTION DE L'EXPANSION INTERNATIONALE", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Directeur Général · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="direction", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Ouvrez la voie", 34, 780, WHITE),
            ("t", 40, 86, "avec l'appui complet d'Alicante", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="accompagner", anim="right"),
    ]
    S.append(Scene("s06",
        "Prêt à prendre la tête ? Activez votre profil, signez votre convention et commencez à partager vos liens. "
        "Notre équipe de direction à Alicante est là pour vous accompagner à chaque étape.",
        Background("dark", IMG + "castle.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=5))

    # 7 · CLÔTURE DE MARQUE -----------------------------------------------
    S.append(Scene("s07", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Bâtissez votre réseau une fois. Encaissez à chaque clôture.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
