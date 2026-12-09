"""Vidéo 3 (FR) — Présentation pour Agents & Mandataires · The Spain Connection."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Slideshow, Stat, Text, Title, chip, font,
                   header, step, tracked_len)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "fr-FR-YvetteNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "brokers"
VOL_MUSICA = 0.30
ARCHIVO = "Presentation_Agents_The_Spain_Connection_FR.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Présentation Agents & Mandataires"


def escenas():
    S = []

    # 1 · COUVERTURE ------------------------------------------------------
    S.append(Scene("s01",
        "Bonjour ! Vos clients vous parlent parfois d'acheter en Espagne ? Désormais vous pouvez les aider et "
        "être rémunéré pour cela. Découvrez The Spain Connection : vous recommandez, nous gérons tout en Espagne, "
        "et vous gagnez 15 %.",
        Background("dark", IMG + "villa-sea.jpg", kb=(1.0, 1.2), pan=((0.6, 0.5), (0.35, 0.45))),
        [
            Pill("Alliance internationale pour agents", 120, 240, at=-0.3),
            Title("Rentabilisez vos clients\nqui achètent *en Espagne*", 120, 320, size=90, maxw=1650, at=0.0,
                  stagger=0.14),
            Text("Connectez vos acquéreurs à notre écosystème Costa Blanca : suivi en temps réel et *15 % "
                 "d'honoraires versés directement à vous*.", 120, 545, size=31, maxw=1050, color=SOFT,
                 hl=COL["orange_l"], at="aider"),
            Stat(120, 745, 360, 175, "{}%", [15], "Versement direct à l'agent sur chaque vente", at="recommandez"),
            Stat(510, 745, 360, 175, "{}%", [100], "Traçabilité par agent dès le clic 1", at="tout"),
            Stat(900, 745, 360, 175, "{} €", [0], "Zéro cotisation, licence ou minimum", at="15"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at=("15", 0.4), anim="right"),
        ]))

    # 2 · L'OPPORTUNITÉ ---------------------------------------------------
    els = header("01 · L'opportunité", "Gardez votre client —\n*et les honoraires*", False, size=72, maxw=1000)
    els += [
        Text("Des milliers d'acquéreurs internationaux achètent chaque année sur la côte méditerranéenne espagnole.",
             120, 410, size=28, maxw=960, color=COL["slate"], at="milliers"),
        Card(120, 530, 960, 190, [
            ("cross", 32, 34, 44, COL["red"]),
            ("t", 96, 36, "Le manque aujourd'hui", 28, 760, COL["navy"]),
            ("t", 96, 82, "Sans relais local en Espagne, *votre client risque de passer par un portail en ligne — "
             "et un autre encaisse les honoraires.*", 23, 450, COL["slate"],
             {"maxw": 830, "lh": 1.42, "hl": COL["red"]}),
        ], at="Sans", accent=COL["red"]),
        Card(120, 750, 960, 200, [
            ("check", 32, 34, 44, COL["green"]),
            ("t", 96, 36, "Notre solution clés en main", 28, 760, WHITE),
            ("t", 96, 82, "Nous gérons *100 % du processus en Espagne* — et votre attribution client reste "
             "verrouillée dès le premier clic.", 23, 450, SOFT, {"maxw": 830, "lh": 1.42, "hl": COL["orange_l"]}),
        ], style="navy", at="gérons"),
        Photo(1140, 170, 660, 780, B2C + "happy_buyer_couple.png", kb=(1.0, 1.16), pan=((0.4, 0.4), (0.6, 0.5)),
              at=-0.2, tag="Costa Blanca · Alicante"),
    ]
    S.append(Scene("s02",
        "Chaque année, des milliers d'acquéreurs internationaux achètent sur la côte méditerranéenne espagnole. "
        "Sans relais sur place, vous risquez de perdre ce client au profit d'un portail en ligne. Nous gérons tout "
        "en Espagne, et votre client reste le vôtre.",
        Background("light"), els, header=HDR, page=1))

    # 3 · COMMENT ÇA MARCHE -----------------------------------------------
    eslabones = [("Vous partagez votre lien", "Votre *lien de recommandation* rattache chaque acheteur à vous — "
                  "en direct ou sous un Ambassadeur.", "partagez", "Vous"),
                 ("Nous gérons à 100 %", "Conférences, visites VIP, avocats, financement et notaire à Alicante.",
                  "occupons", "The Spain Connection"),
                 ("Vous gagnez 15 %", "*15 % de la commission acquéreur*, versés directement à vous — ou via votre "
                  "agence.", "recevez", "Votre paiement")]
    els = header("02 · Comment ça marche", "Simple pour vous,\n*géré par nous*", True, size=84, maxw=1500)
    for i, (t, b, k, tag) in enumerate(eslabones):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 290, i + 1, t, b, style="glass", tag=tag, tsize=29, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 555, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    checks = ["Sans licence espagnole", "Protection client 24 mois", "Virement sous 30 jours ouvrés",
              "Compatible Ambassadeur"]
    for i, t in enumerate(checks):
        els.append(chip(120 + i * 425, 790, 400, 96, "check", t, style="glass2", size=22,
                        at=("recevez", 0.3 + i * 0.3)))
    S.append(Scene("s03",
        "C'est très simple. Vous partagez votre lien de recommandation personnel. Nous nous occupons de tout en "
        "Espagne : conférences, visites VIP, avocats, prêts immobiliers et notaire. Et vous recevez 15 % de la "
        "commission acquéreur, directement.",
        Background("dark", B2C + "vip_tour_car.png", kb=(1.04, 1.22), veil="full"),
        els, header=HDR, page=2))

    # 4 · PLATEFORME ------------------------------------------------------
    feats = [("MES ACQUÉREURS", "Enregistrement client instantané", "portail"),
             ("TRAÇABILITÉ", "Protection client 24 mois", "recommandé"),
             ("KANBAN EN DIRECT", "Chaque client, chaque étape", "direct"),
             ("FINANCES", "Suivez vos 15 % d'honoraires", "notaire")]
    els = header("03 · Espace agent", "Chaque étape,\n*en direct*", True, size=78, maxw=720)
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
                        at=("premier", i * 0.16), anim="up", dist=20))
        px += int(tracked_len(e.upper(), font(14, 720), 14 * 0.16) + 28) + 10
        if i < 5:
            els.append(Text("→", px - 3, 862, size=20, weight=700, color=COL["orange_l"],
                            at=("premier", i * 0.16 + 0.1), anim="fade"))
            px += 20
    els.append(Slideshow(870, 200, 930, 581, [
        (REC + "dashboard.jpg", 0.0, "Votre espace agent"),
        (REC + "referral.jpg", "recommandé", "Votre lien personnalisé"),
        (REC + "pipeline.jpg", "direct", "Pipeline acquéreurs en direct"),
    ], kb=(1.0, 1.06), r=20, at=-0.2))
    S.append(Scene("s04",
        "Et vous suivez chaque étape. Votre portail agent affiche chaque acquéreur que vous avez recommandé, en "
        "direct, du premier contact jusqu'au notaire.",
        Background("navy"), els, header=HDR, page=3))

    # 5 · VOS GAINS -------------------------------------------------------
    filas = [("Appartement à Alicante", "350 000 €", "17 500 €", 2625, "appartement"),
             ("Villa premium Costa Blanca", "600 000 €", "30 000 €", 4500, "villa"),
             ("Villa de luxe front de mer", "1 200 000 €", "60 000 €", 9000, "mer")]
    els = header("04 · Vos honoraires", "*15 %* de la commission\nacquéreur, en direct", False, size=66,
                 maxw=1100)
    els += [
        Stat(1260, 175, 540, 230, "{}%", [15], "de la commission acquéreur de 5 %, virés sous 30 jours ouvrés",
             style="navy", num_size=96, label_size=21, at="gagner"),
        Card(120, 450, 1680, 74, [
            ("tr", 36, 26, "TYPE DE BIEN", 16, 720, COL["gray"], 2.4),
            ("tr", 720, 26, "PRIX", 16, 720, COL["gray"], 2.4),
            ("tr", 1010, 26, "COMMISSION (5 %)", 16, 720, COL["gray"], 2.4),
            ("tr", 1400, 26, "VOTRE 15 %", 16, 720, COL["blue"], 2.4),
        ], style="ice", r=16, at=("gagner", 0.3), anim="fade"),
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
    els.append(chip(120, 912, 1680, 70, "check", "*Paiement via votre agence requis ?* Nous signons un accord "
                    "à 25 % avec votre directeur d'agence.", style="ice", size=23, at="agence"))
    S.append(Scene("s05",
        "Combien pouvez-vous gagner ? Un appartement à trois cent cinquante mille euros vous rapporte deux mille "
        "six cent vingt-cinq euros. Une villa à six cent mille euros, quatre mille cinq cents euros. Et une villa "
        "face à la mer à un million deux cent mille euros ? Neuf mille euros. Et si votre statut l'exige, nous "
        "pouvons régler via votre agence.",
        Background("light"), els, header=HDR, page=4))

    # 6 · DÉMARRER --------------------------------------------------------
    pasos = [("Créez votre compte agent", "Inscrivez-vous sur *thespainconnection.com* avec le profil Agent / "
              "Mandataire.", "Créez"),
             ("Signez votre convention", "Ajoutez vos données et signez l'Accord Direct Agent — ou liez votre "
              "agence.", "signez"),
             ("Partagez votre lien", "Envoyez votre lien aux acquéreurs ou invitez-les à la prochaine conférence.",
              "partagez")]
    els = header("05 · Commencez", "Activez votre lien de\nrecommandation *aujourd'hui*", True, size=74, maxw=1500)
    for i, (t, b, k) in enumerate(pasos):
        els.append(step(120 + i * 570, 440, 540, 260, i + 1, t, b, style="glass",
                        fill=COL["orange"] if i == 2 else COL["blue_l"], tsize=27, bsize=21, at=k))
    els += [
        Card(120, 740, 1080, 210, [
            ("tr", 40, 32, "VOTRE CONNEXION DIRECTE AVEC L'ESPAGNE", 16, 720, COL["blue"], 2.6),
            ("t", 40, 62, "José Martínez", 38, 780, COL["navy"]),
            ("t", 40, 114, "Broker & Directeur Général · RE/MAX Inmomás", 22, 500, COL["slate"]),
            ("t", 40, 154, "+34 647 86 19 68   ·   jose.martinez@remax.es", 24, 650, COL["blue"]),
        ], style="white", contact=True, at="impatients", anim="left"),
        Card(1240, 740, 560, 210, [
            ("t", 40, 36, "Moins de 5 minutes", 34, 780, WHITE),
            ("t", 40, 86, "pour commencer à recommander", 23, 500, WHITE),
            ("t", 40, 146, "thespainconnection.com", 25, 700, WHITE),
        ], style="orange", at="cinq", anim="right"),
    ]
    S.append(Scene("s06",
        "Démarrer prend moins de cinq minutes. Créez votre compte agent, signez votre convention et partagez "
        "votre lien. Nous sommes impatients d'accueillir vos clients sur la Costa Blanca !",
        Background("dark", IMG + "aerial.jpg", kb=(1.02, 1.2), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=5))

    # 7 · CLÔTURE DE MARQUE -----------------------------------------------
    S.append(Scene("s07", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Vous recommandez. Nous gérons l'Espagne. Vous encaissez.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
