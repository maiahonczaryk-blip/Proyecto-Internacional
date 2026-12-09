"""Vidéo 2 (FR) — Présentation pour Agences & Courtiers (Brokers) · The Spain Connection."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, font,
                   header, step, tracked_len)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "fr-FR-YvesNeural"
RATE = "+5%"
PITCH = "+0Hz"
ESTILO_MUSICA = "brokers"
VOL_MUSICA = 0.30
ARCHIVO = "Presentation_Brokers_The_Spain_Connection_FR.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Présentation Agences & Brokers"


def escenas():
    S = []

    # 1 · COUVERTURE ------------------------------------------------------
    S.append(Scene("s01",
        "Bonjour ! Si vos clients rêvent d'acheter en Espagne, ceci est pour vous. Découvrez The Spain Connection : "
        "votre division internationale clés en main en Espagne. Sans cotisation, sans structure, sans risque.",
        Background("dark", REC + "portada.jpg", kb=(1.0, 1.2), pan=((0.6, 0.5), (0.35, 0.45))),
        [
            Pill("Alliance internationale d'agences", 120, 240, at=-0.3),
            Title("Votre division internationale\n*en Espagne*, clés en main", 120, 320, size=86, maxw=1650, at=0.0,
                  stagger=0.14),
            Text("Connectez vos agents à notre écosystème sur la Costa Blanca : suivi en temps réel et "
                 "*25 % de la commission acquéreur* versés à votre agence.", 120, 545, size=31, maxw=1050,
                 color=SOFT, hl=COL["orange_l"], at="rêvent"),
            Stat(120, 745, 360, 175, "{}%", [25], "De commission acquéreur pour votre agence", at="clés"),
            Stat(510, 745, 360, 175, "{}%", [100], "Suivi en temps réel agence & agents", at="division"),
            Stat(900, 745, 360, 175, "{} €", [0], "Zéro frais, licence ou coûts fixes", at="cotisation"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at="risque", anim="right"),
        ]))

    # 2 · L'OPPORTUNITÉ ---------------------------------------------------
    els = header("01 · L'opportunité", "Captez l'opération —\nne la *perdez* pas", False, size=72, maxw=1000)
    els += [
        Text("Des milliers d'acquéreurs internationaux achètent chaque année sur la côte méditerranéenne espagnole.",
             120, 410, size=28, maxw=960, color=COL["slate"], at="milliers"),
        Card(120, 530, 960, 190, [
            ("cross", 32, 34, 44, COL["red"]),
            ("t", 96, 36, "Le problème actuel", 28, 760, COL["navy"]),
            ("t", 96, 82, "La plupart des agences n'ont personne sur place en Espagne. *Le client cherche seul — et "
             "une autre agence encaisse.*", 23, 450, COL["slate"], {"maxw": 830, "lh": 1.42, "hl": COL["red"]}),
        ], at="Mais", accent=COL["red"]),
        Card(120, 750, 960, 200, [
            ("check", 32, 34, 44, COL["green"]),
            ("t", 96, 36, "Notre solution clés en main", 28, 760, WHITE),
            ("t", 96, 82, "Nous devenons *le département Espagne de votre agence* — vous protégez vos clients et "
             "fidélisez vos conseillers.", 23, 450, SOFT, {"maxw": 830, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="département"),
        Photo(1140, 170, 660, 780, REC + "oportunidad.jpg", kb=(1.0, 1.16), pan=((0.5, 0.3), (0.5, 0.6)),
              at=-0.2, tag="Costa Blanca · Alicante"),
    ]
    S.append(Scene("s02",
        "Chaque année, des milliers d'acquéreurs achètent sur la côte méditerranéenne espagnole. Mais lorsqu'un "
        "client pose des questions sur l'Espagne, la plupart des agences n'ont personne sur place, et l'opération "
        "vous échappe. Nous devenons le département Espagne de votre agence, et vous gardez le client.",
        Background("light"), els, header=HDR, page=1))

    # 3 · LE MODÈLE -------------------------------------------------------
    eslabones = [("Vos agents recommandent", "Chaque agent dispose d'un *lien de suivi unique* rattaché à votre "
                  "agence dès le clic 1.", "recommandent", "Vos agents"),
                 ("Nous gérons à 100 %", "Conférences, séjours VIP, avocats, prêts immobiliers et notaire à Alicante.",
                  "gérons", "The Spain Connection"),
                 ("Vous gagnez 25 %", "Votre agence perçoit *25 % de la commission acquéreur* à partager avec votre "
                  "agent.", "gagne", "Votre agence")]
    els = header("02 · Le modèle", "Trois étapes\n*simples*", True, size=84)
    for i, (t, b, k, tag) in enumerate(eslabones):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=29, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 555, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    checks = ["Sans licence espagnole", "Protection client 24 mois", "Paiement sous 30 jours ouvrés",
              "Zéro frais ni minimum"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("gagne", 0.2 + i * 0.3)))
    S.append(Scene("s03",
        "Cela fonctionne en trois étapes simples. Vos agents recommandent leurs clients via un lien de suivi "
        "unique. Nous gérons tout en Espagne : conférences, séjours VIP, avocats, prêts et notaire. Et votre "
        "agence gagne 25 % de la commission acquéreur.",
        Background("dark", B2C + "advisory_team_meeting.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · PLATEFORME ------------------------------------------------------
    feats = [("MON ÉQUIPE", "Suivez chaque conseiller", "agent"),
             ("TRAÇABILITÉ", "Liens personnels d'affiliation", "recommandation"),
             ("KANBAN EN DIRECT", "Pipeline acquéreurs en 6 étapes", "acquéreur"),
             ("CONFORMITÉ", "Contrats & versements", "clôture")]
    els = header("03 · Plateforme", "Contrôle total,\n*en temps réel*", True, size=80, maxw=760)
    for i, (tag, t, k) in enumerate(feats):
        els.append(Card(120, 440 + i * 108, 680, 92, [
            ("sq", 22, 18, i + 1, 56, COL["orange"] if i == 3 else COL["blue_l"], WHITE),
            ("tr", 100, 18, tag, 16, 720, COL["orange_l"], 2.6),
            ("t", 100, 42, t, 26, 700, WHITE),
        ], style="glass", r=18, at=k, anim="left"))
    etapas = ["Contacté", "Sélection", "Visite VIP", "Offre", "Notaire", "Clôturé"]
    px = 860
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 860, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=14,
                        at=("six", i * 0.16), anim="up", dist=20))
        px += int(tracked_len(e.upper(), font(14, 720), 14 * 0.16) + 28) + 10
        if i < 5:
            els.append(Text("→", px - 3, 862, size=20, weight=700, color=COL["orange_l"],
                            at=("six", i * 0.16 + 0.1), anim="fade"))
            px += 20
    els.append(Slideshow(870, 200, 930, 581, [
        (REC + "dashboard.jpg", 0.0, "Tableau de bord exécutif agence"),
        (REC + "referral.jpg", "recommandation", "Liens de suivi personnalisés"),
        (REC + "pipeline.jpg", "six", "Pipeline Kanban en 6 étapes"),
    ], kb=(1.0, 1.06), r=20, at=-0.2))
    S.append(Scene("s04",
        "Et vous gardez un contrôle total. Votre portail agence suit chaque agent, chaque recommandation et "
        "chaque acquéreur à travers un pipeline en six étapes, du premier clic jusqu'à la clôture.",
        Background("navy"), els, header=HDR, page=3))

    # 5 · CONFÉRENCES & SÉJOUR VIP ----------------------------------------
    els = header("04 · Moteur de conversion", "Conférences clients &\n*séjours VIP*", False, size=72,
                 maxw=1000)
    els += [
        Photo(120, 410, 330, 540, REC + "webinar_call.jpg", kb=(1.0, 1.12), at="conférences"),
        Card(470, 410, 520, 540, [
            ("tr", 34, 34, "« SPAIN UNLOCKED »", 17, 720, COL["blue"], 2.6),
            ("t", 34, 70, "Conférences en direct", 31, 780, COL["navy"]),
            ("check", 34, 150, 30, COL["blue"]), ("t", 80, 148, "Panel 360° : conseillers, avocats et spécialistes "
                                                  "crédit.", 22, 480, COL["slate"], {"maxw": 400, "lh": 1.4}),
            ("check", 34, 260, 30, COL["blue"]), ("t", 80, 258, "Chaque inscrit est *100 % attribué* à votre agent "
                                                  "et à votre agence.", 22, 480, COL["slate"],
                                                  {"maxw": 400, "lh": 1.4, "hl": COL["blue"]}),
            ("check", 34, 370, 30, COL["blue"]), ("t", 80, 368, "Acquéreurs qualifiés : visas, frais et financement "
                                                  "clarifiés.", 22, 480, COL["slate"], {"maxw": 400, "lh": 1.4}),
        ], at=("conférences", 0.3), accent=COL["blue"], accent_side="top"),
        Photo(1030, 410, 330, 540, REC + "viaje.jpg", kb=(1.0, 1.12), at="Alicante"),
        Card(1380, 410, 420, 540, [
            ("tr", 34, 34, "4–5 JOURS À ALICANTE", 17, 720, COL["orange_l"], 2.6),
            ("t", 34, 70, "Séjour VIP\nd'inspection", 31, 780, WHITE, {"lh": 1.15}),
            ("check", 34, 190, 30, COL["orange"]), ("t", 80, 188, "Visites privées de biens présélectionnés.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
            ("check", 34, 300, 30, COL["orange"]), ("t", 80, 298, "Rendez-vous avec Fuster & Associates et UCI.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
            ("check", 34, 410, 30, COL["orange"]), ("t", 80, 408, "Chaque visite et offre en direct sur le portail.",
                                                    22, 480, SOFT, {"maxw": 310, "lh": 1.4}),
        ], style="navy", at="VIP"),
    ]
    S.append(Scene("s05",
        "Vos agents n'ont pas besoin d'être experts non plus. Nos conférences en direct Spain Unlocked forment et "
        "qualifient vos acheteurs. Et lorsqu'ils sont prêts, nous les accueillons à Alicante pour un séjour VIP "
        "d'inspection.",
        Background("light"), els, header=HDR, page=4))

    # 6 · LES CHIFFRES ----------------------------------------------------
    filas = [("Appartement à Alicante", "350 000 €", "17 500 €", 4375, "appartement"),
             ("Villa premium Costa Blanca", "600 000 €", "30 000 €", 7500, "villa"),
             ("Villa de luxe front de mer", "1 200 000 €", "60 000 €", 15000, "mer")]
    els = header("05 · Les chiffres", "*25 %* de la commission\nacquéreur pour vous", False, size=66, maxw=1050)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [25], "de la commission acquéreur de 5 %, virés à votre agence à la "
             "signature", style="navy", num_size=96, label_size=21, at="chiffres"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "TYPE DE BIEN", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PRIX", 16, 720, COL["gray"], 2.4),
            ("tr", 1010, 26, "COMMISSION (5 %)", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "25 % POUR VOUS", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at=("chiffres", 0.3), anim="fade"),
    ]
    for i, (n, p, c, v, k) in enumerate(filas):
        y = 545 + i * 120
        els.append(Card(120, y, 1680, 100, [
            ("e", 30, 26, ["🏢", "🏡", "🌊"][i], 46),
            ("t", 96, 30, n, 28, 700, COL["navy"]),
            ("t", 720, 32, p, 26, 600, COL["slate"]),
            ("t", 1010, 32, c, 26, 600, COL["slate"]),
        ], at=k, anim="left"))
        els.append(Stat(1480, y + 12, 300, 76, "{} €", [v], "", style="blue", num_size=38, num_color=WHITE,
                        nx=28, ny=14, at=(k, 0.5), r=16, anim="scale"))
    els.append(chip(120, 912, 1680, 70, "check", "*Vous décidez du partage* — conservez, partagez ou reversez "
                    "l'intégralité à votre agent.", style="ice", size=23, at="partager"))
    S.append(Scene("s06",
        "Passons aux chiffres. Un appartement à trois cent cinquante mille euros rapporte à votre agence quatre "
        "mille trois cent soixante-quinze euros. Une villa à six cent mille euros, sept mille cinq cents euros. Et "
        "une villa face à la mer à un million deux cent mille euros ? Quinze mille euros. Et vous choisissez "
        "comment la partager avec votre agent.",
        Background("light"), els, header=HDR, page=5))

    # 7 · DÉMARRER --------------------------------------------------------
    pasos = [("Créez votre compte agence", "Inscrivez-vous sur *thespainconnection.com* avec le profil Broker / "
              "Agence.", "Créez"),
             ("Signez la Convention-Cadre", "Ajoutez vos infos fiscales et bancaires puis signez l'accord B2B.",
              "signez"),
             ("Connectez votre équipe", "Partagez votre lien avec vos agents et invitez vos clients au prochain "
              "webinaire.", "connectez")]
    els = header("06 · Commencez dès aujourd'hui", "Lancez votre division\n*Espagne aujourd'hui*", True, size=74,
                 maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=27, bsize=21, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "VOTRE LIEN DIRECT AVEC THE SPAIN CONNECTION", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Directeur Général · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="impatients", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Moins de 5 minutes", 34, 780, WHITE),
            ("t", 40, 86, "pour activer toute votre agence", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="cinq", anim="right"),
    ]
    S.append(Scene("s07",
        "Démarrer prend moins de cinq minutes. Créez votre compte agence, signez la convention et connectez votre "
        "équipe. Nous sommes impatients de vous accueillir sur la Costa Blanca !",
        Background("dark", IMG + "aerial.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=6))

    # 8 · CLÔTURE DE MARQUE -----------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Votre division internationale en Espagne, clés en main.", 260, 660, size=34, weight=500, color=SOFT,
             maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
