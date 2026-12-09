"""Vidéo 5 (FR) — Qu'est-ce que The Spain Connection ? · Vue d'ensemble · version courte et dynamique."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Stat, Text, Title, chip, header, step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "fr-FR-YvetteNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "Que_es_The_Spain_Connection_FR.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "The Spain Connection"


def escenas():
    S = []

    # 1 · COUVERTURE ------------------------------------------------------
    S.append(Scene("s01",
        "Bonjour et bienvenue chez The Spain Connection ! Nous sommes la division internationale de RE/MAX Inmomás, "
        "sur la magnifique Costa Blanca. Notre mission est simple : connecter les acquéreurs et professionnels de "
        "l'immobilier internationaux à l'Espagne, facilement et en toute sécurité.",
        Background("dark", B2C + "alicante_premium_hero.png", kb=(1.0, 1.2), pan=((0.5, 0.35), (0.5, 0.6))),
        [
            Pill("par RE/MAX Inmomás · Costa Blanca, Espagne", 120, 240, at=-0.3),
            Title("Votre passerelle\nvers *l'Espagne*", 120, 320, size=106, maxw=1450, at=0.0, stagger=0.14),
            Text("Nous connectons acquéreurs et professionnels de l'immobilier avec l'Espagne — *simplement et "
                 "sereinement*.", 120, 570, size=31, maxw=1020, color=SOFT, hl=COL["orange_l"], at="mission"),
            Stat(120, 745, 360, 175, "{}+", [30], "ans de RE/MAX Inmomás sur la Costa Blanca",
                 at="internationale"),
            Stat(510, 745, 360, 175, "{}", [4], "bureaux sur la Costa Blanca", at="Costa"),
            Stat(900, 745, 360, 175, "{}+", [115], "conseillers immobiliers locaux", at="magnifique"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at="connecter", anim="right"),
        ]))

    # 2 · POURQUOI L'ESPAGNE ----------------------------------------------
    S.append(Scene("s02",
        "Alors, pourquoi l'Espagne ? Plus de 320 jours de soleil par an, un coût de la vie 40 à 60 % inférieur à "
        "l'Amérique du Nord, le pays le plus sain au monde et des vols vers toute l'Europe. Pas étonnant que "
        "tant de familles tombent sous le charme de la Costa Blanca.",
        Background("dark", IMG + "promenade.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Pourquoi l'Espagne", "Soleil, économies et\n*qualité de vie*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Jours de soleil par an", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{}–{}%", [40, 60], "Coût de la vie réduit face au marché nord-américain",
                 icon="💶", num_size=70, at="40"),
            Stat(960, 520, 400, 200, "N° {}", [1], "Pays le plus sain (Bloomberg)", icon="🏥", num_size=70,
                 at="sain"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Liaisons aériennes depuis Alicante", icon="✈️", num_size=70,
                 at="vols"),
            Card(120, 790, 1240, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "Villes sûres · plages Pavillon Bleu · *visas de "
                                        "résidence*", 32, 600, WHITE,
                                        {"maxw": 1160, "hl": COL["orange_l"]})],
                 style="glass", r=18, at="charme", anim="left"),
        ], header=HDR, page=1))

    # 3 · COMMENT ÇA MARCHE -----------------------------------------------
    flujo = [("Professionnels & acheteurs", "Agences, mandataires, ambassadeurs et partenaires "
              "*connectent leurs clients*.", "professionnels", "Réseau Partenaires"),
             ("Notre plateforme", "Chaque recommandation est *suivie en temps réel* — du premier clic jusqu'au "
              "notaire.", "plateforme", "The Spain Connection"),
             ("Notre équipe en Espagne", "Conférences, visites VIP, juridique, crédit et acte — *tout sur place* à "
              "Alicante.", "équipe", "Costa Blanca")]
    els = header("02 · Comment ça marche", "Une seule passerelle,\n*de bout en bout*", True, size=84)
    for i, (t, b, k, tag) in enumerate(flujo):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 300, i + 1, t, b, style="glass", tag=tag, tsize=29, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 560, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    etapas = ["Webinaire", "Sélection", "Visite VIP", "Offre", "Notaire", "Clés !"]
    px = 120
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 800, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=17,
                        at=("clés", -1.2 + i * 0.2), anim="up", dist=20))
        px += int(motor.tracked_len(e.upper(), motor.font(17, 720), 17 * 0.16) + 34) + 12
        if i < 5:
            els.append(Text("→", px - 2, 801, size=26, weight=700, color=COL["orange_l"],
                            at=("clés", -1.1 + i * 0.2), anim="fade"))
            px += 30
    S.append(Scene("s03",
        "Voici comment cela fonctionne. Les professionnels connectent leurs clients via notre plateforme, où chaque "
        "recommandation est suivie en temps réel. Et notre équipe en Espagne gère tout sur place, de la première "
        "conférence jusqu'à la remise des clés.",
        Background("navy"), els, header=HDR, page=2))

    # 4 · PARTENAIRES -----------------------------------------------------
    socios = [(REC + "remax-inmomas.png", "Immobilier", "Trouve, négocie et finalise le bien idéal. +30 ans "
               "d'expérience, 4 bureaux et 115+ conseillers.", "Inmomás"),
              (REC + "fuster.png", "Juridique & fiscal", "Audit juridique, NIE, visas, contrats et conseil fiscal. "
               "Plus de 25 ans.", "Fuster"),
              (REC + "uci.png", "Prêts immobiliers", "Crédits non-résidents jusqu'à 70 % LTV, avec pré-étude en "
               "48 heures.", "prêts"),
              (REC + "holidays.png", "Gestion locative", "Ameublement, licence touristique et gestion complète "
               "de location saisonnière.", "Holidays")]
    els = header("03 · Nos partenaires", "Une équipe d'experts\n*de confiance*", False, size=76)
    for i, (lg, area, txt, k) in enumerate(socios):
        els.append(Card(120 + i * 425, 440, 400, 390, [
            ("img", 30, 30, lg, 340, 110),
            ("line", 30, 170, 370, 170, COL["line"], 2),
            ("tr", 30, 196, area.upper(), 17, 720, COL["blue"], 2.6),
            ("t", 30, 236, txt, 23, 480, COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], at=k, accent=COL["orange"] if i == 3 else COL["blue"], accent_side="top"))
    S.append(Scene("s04",
        "Derrière tout cela, une équipe de partenaires reconnus. RE/MAX Inmomás recherche et négocie le bon bien. "
        "Fuster et Associates gère le juridique, les visas et la fiscalité. U.C.I. propose les prêts pour "
        "non-résidents. Et Inmomás Holidays meuble et loue votre propriété.",
        Background("light", bignum="03"), els, header=HDR, page=3))

    # 5 · RÔLES -----------------------------------------------------------
    roles = [("Agences", "25%", "Une division Espagne clés en main pour tout le cabinet — les agents "
              "recommandent, l'agence encaisse.", "agences", "🏢"),
             ("Agents / Mandataires", "15%", "Recommandez vos clients avec votre lien personnel et percevez "
              "directement.", "agents", "🤝"),
             ("Ambassadeurs", "15% / 25%", "Bâtissez un réseau d'agences, d'agents et de clients — et gagnez sur "
              "l'ensemble.", "ambassadeurs", "👑"),
             ("Apporteurs / CGP", "10%", "Conseillers en relocation, juridique ou patrimoine recommandant vers "
              "l'Espagne.", "apporteurs", "🧭")]
    els = header("04 · Un rôle pour chacun", "Qui peut rejoindre\n*le réseau* ?", False, size=76)
    for i, (t, fee, b, k, e) in enumerate(roles):
        dark = i == 2
        els.append(Card(120 + i * 425, 440, 400, 400, [
            ("e", 30, 30, e, 56),
            ("t", 30, 110, t, 28, 780, WHITE if dark else COL["navy"]),
            ("t", 30, 160, fee, 44, 800, COL["orange"] if dark else COL["blue"]),
            ("line", 30, 232, 370, 232, (255, 255, 255, 60) if dark else COL["line"], 2),
            ("t", 30, 254, b, 22, 480, SOFT if dark else COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], style="navy" if dark else "light", at=k, anim="up"))
    els.append(chip(120, 875, 1680, 80, "check", "*Sans licence espagnole, sans frais, sans minimum* — chaque "
                    "vente est réglée par virement international sous 30 jours ouvrés.", style="ice", size=23,
                    at=("recommandation", 0.3)))
    S.append(Scene("s05",
        "Il existe un rôle pour chaque profil. Les agences bénéficient d'une division Espagne clés en main à 25 %. "
        "Les agents recommandent leurs clients et perçoivent 15 %. Les ambassadeurs développent tout un réseau, et "
        "les apporteurs reçoivent 10 % sur chaque recommandation.",
        Background("light", bignum="04"), els, header=HDR, page=4))

    # 6 · POUR LES ACQUÉREURS ---------------------------------------------
    S.append(Scene("s06",
        "Et pour les acquéreurs ? Une équipe proche, du premier appel vidéo jusqu'aux clés. Plus de 150 programmes "
        "neufs vérifiés, un parcours clair de quatre à huit semaines, et la possibilité d'acheter à 100 % à distance.",
        Background("dark", B2C + "key_handover_villa.png", kb=(1.04, 1.2), pan=((0.6, 0.5), (0.4, 0.5))),
        header("05 · Pour les acquéreurs", "Du premier appel\n*jusqu'aux clés*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [150], "Programmes neufs vérifiés", icon="🏡", num_size=70,
                 at="150"),
            Stat(540, 520, 400, 200, "{}–{}", [4, 8], "Semaines · processus complet", icon="🗓️", num_size=70,
                 at="quatre"),
            Stat(960, 520, 400, 200, "{}%", [100], "Achat à distance possible", icon="💻", num_size=70,
                 count=0.9, at="distance"),
            chip(120, 780, 1280, 110, "🛡️", "*Un interlocuteur unique* — bien, juridique, prêt et "
                 "service après-vente.", style="glass", size=27, at="proche"),
        ], header=HDR, page=5))

    # 7 · REJOINDRE -------------------------------------------------------
    S.append(Scene("s07",
        "Que vous achetiez un bien ou que vous accompagniez des clients vers l'Espagne, nous serons ravis de vous "
        "accueillir. Visitez thespainconnection.com, et connectez-vous à l'Espagne !",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("06 · Connectons-nous", "Votre lien avec l'Espagne\n*commence ici*", True, size=80, maxw=1500) + [
            chip(120, 480, 820, 130, "🏡", "Vous achetez un bien ?", sub="Réservez une visioconférence gratuite et "
                 "sans engagement.", style="glass", size=30, at="achetiez"),
            chip(980, 480, 820, 130, "💼", "Professionnel de l'immobilier ?",
                 sub="Inscription gratuite : Agence, Agent ou Ambassadeur.", style="glass",
                 size=30, at="accompagniez"),
            Card(120, 660, 1000, 240, [
                ("tr", 40, 36, "VOTRE CONTACT DIRECT", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Broker & Directeur Général · RE/MAX Inmomás", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="accueillir", anim="left"),
            Card(1160, 660, 640, 240, [
                ("t", 40, 44, "Connectez-vous\nà l'Espagne", 40, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="Visitez", anim="right"),
        ], header=HDR, page=6))

    # 8 · CLÔTURE DE MARQUE -----------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Votre passerelle vers l'Espagne — pour acquéreurs et professionnels.", 260, 660, size=34,
             weight=500, color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
