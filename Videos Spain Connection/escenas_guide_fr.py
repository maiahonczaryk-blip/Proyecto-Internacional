"""Vidéo 1 (FR) — Guide d'Achat Espagne · The Spain Connection · version courte et dynamique."""
import motor
from motor import (COL, Background, Card, Group, Line, Logo, Pill, Scene, Slideshow, Stat, Text, Title, chip, header,
                   step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "fr-FR-YvetteNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "Guide_Achat_The_Spain_Connection_FR.mp4"

IMG = "images/guia/"
PROP = "images/guia/propiedades/"
REC = "Presentación Spain Connection/_recursos/img/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "Guide d'Achat · 2026"


def escenas():
    S = []

    # 1 · COUVERTURE ------------------------------------------------------
    S.append(Scene("s01",
        "Bonjour ! Vous envisagez d'acheter une maison en Espagne ? Simplifions les choses. Voici votre guide "
        "rapide pour acheter sur la Costa Blanca, avec une équipe proche à vos côtés à chaque étape.",
        Background("dark", IMG + "portada.jpg", kb=(1.0, 1.2), pan=((0.3, 0.5), (0.7, 0.45))),
        [
            Pill("Guide d'Achat · 2026", 120, 250, at=-0.3),
            Title("Votre maison en Espagne,\n*étape par étape*", 120, 330, size=102, maxw=1450, at=0.0, stagger=0.14),
        ]))
    S[-1].els += [
        Text("Tout ce qu'il faut pour acheter sereinement sur la Costa Blanca — avec une seule équipe à vos côtés.",
             120, 590, size=31, maxw=980, color=SOFT, at="Simplifions"),
        Stat(120, 770, 340, 150, "{}+", [320], "jours de soleil par an", at="Costa"),
        Stat(490, 770, 340, 150, "{}–{}", [4, 8], "semaines · parcours complet", at="proche"),
        Stat(860, 770, 340, 150, "{}%", [100], "achat à distance possible", at="côtés"),
        Card(1290, 790, 510, 110, [("img", 30, 18, REC + "remax-inmomas.png", 140, 74),
                                   ("img", 195, 12, REC + "fuster.png", 120, 86),
                                   ("img", 350, 20, REC + "uci.png", 130, 70)],
             style="white", r=20, at="étape", anim="right"),
    ]

    # 2 · ART DE VIVRE ----------------------------------------------------
    S.append(Scene("s02",
        "D'abord, l'art de vivre. Plus de 320 jours de soleil par an, de superbes plages Pavillon Bleu, une "
        "gastronomie remarquable et un système de santé de premier plan. À seulement un vol de chez vous.",
        Background("dark", IMG + "beach.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Art de vivre", "Soleil, mer et\n*qualité de vie*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Jours de soleil par an", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{} km", [200], "de plages Pavillon Bleu", icon="🏖️", num_size=70,
                 at="plages"),
            Stat(960, 520, 400, 200, "N° {}", [1], "Pays le plus sain (Bloomberg)", icon="🏥", num_size=70,
                 at="santé"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Liaisons aériennes depuis ALC", icon="✈️", num_size=70,
                 at="vol"),
            Card(120, 790, 1240, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "« Ici, l'art de vivre méditerranéen n'est pas un luxe — "
                                        "*c'est le quotidien*. »", 31, 600, WHITE,
                                        {"maxw": 1160, "hl": COL["orange_l"]})],
                 style="glass", r=18, at=("vol", -0.3), anim="left"),
        ], header=HDR, page=1))

    # 3 · COÛT DE LA VIE --------------------------------------------------
    S.append(Scene("s03",
        "Et votre budget va encore plus loin. Le quotidien coûte 40 à 60 % de moins qu'en Amérique du Nord ou "
        "dans les grandes métropoles. Un dîner pour deux dès 35 euros, et une belle maison trois chambres dès "
        "250 000 euros.",
        Background("dark", IMG + "terrace.jpg", kb=(1.04, 1.22), pan=((0.7, 0.5), (0.4, 0.5))),
        header("02 · Coût de la vie", "Votre budget va\n*beaucoup plus loin*", True, size=84) + [
            Stat(120, 470, 760, 230, "{}–{}%", [40, 60], "coût de la vie inférieur aux grandes métropoles",
                 num_size=118, label_size=27, at="40", count=1.4),
            Stat(120, 750, 400, 170, "{}–{} €", [35, 60], "Dîner gourmet pour deux", icon="🍽️", num_size=50,
                 at="dîner"),
            Stat(550, 750, 400, 170, "{}–{} €", [80, 150], "Mutuelle privée / mois", icon="🩺",
                 num_size=50, at=("dîner", 0.7)),
            Stat(980, 750, 400, 170, "{} 000 €", [250], "Maison 3 chambres, dès", icon="🏡", num_size=48,
                 at="trois"),
        ], header=HDR, page=2))

    # 4 · IMMOBILIER NEUF -------------------------------------------------
    props = [("Portamarina Arena", "Guardamar del Segura", "320 000 €", "Guardamar"),
             ("Towers III Poniente", "Benidorm · Playa Poniente", "385 000 €", "Benidorm"),
             ("Sierra Cortina Sky", "Finestrat · vue 180°", "600 000 €", "Finestrat"),
             ("Residencial Homes II", "Algorfa · Golf Resort", "650 000 €", "Algorfa")]
    els = header("03 · Immobilier neuf", "Programmes neufs\n*clés en main*", False, size=78, maxw=780)
    els += [
        Text("*+150 programmes vérifiés*, contrôlés par RE/MAX Inmomás et Fuster & Associates — au prix officiel "
             "promoteur.", 120, 425, size=26, maxw=780, color=COL["slate"], hl=COL["navy"],
             at="vérifiés"),
        chip(120, 555, 370, 84, "🛡️", "100 % garantie bancaire", at="garantis", size=22),
        chip(510, 555, 390, 84, "🏗️", "Garantie décennale 10 ans", at=("garantis", 0.4), size=22),
    ]
    for i, (n, loc, pr, k) in enumerate(props):
        els.append(Card(120, 668 + i * 84, 780, 72,
                        [("rect", 0, 0, 8, 72, COL["orange"] if i == 3 else COL["blue"], 0),
                         ("t", 34, 20, n, 24, 720, COL["navy"]),
                         ("t", 320, 23, loc, 20, 500, COL["slate"]),
                         ("t", 540, 19, pr, 26, 780, COL["blue"], {"maxw": 214, "align": "right"})],
                        r=16, at=k, anim="left"))
    els.append(Slideshow(980, 170, 820, 790, [
        (PROP + "portamarina-1.jpg", 0.0, "Portamarina Arena · Guardamar"),
        (PROP + "towers3-1.jpg", "Benidorm", "Towers III · Benidorm"),
        (PROP + "sierracortina-1.jpg", "Finestrat", "Sierra Cortina Sky · Finestrat"),
        (PROP + "homes2-1.jpg", "Algorfa", "Residencial Homes II · Algorfa"),
    ], kb=(1.02, 1.18), at=-0.2))
    S.append(Scene("s04",
        "Vous aimez l'immobilier neuf ? Accédez à plus de 150 programmes vérifiés, au prix officiel du promoteur "
        "et garantis par banque. Des appartements près de la plage à Guardamar et Benidorm, jusqu'aux penthouses "
        "à Finestrat et villas de golf à Algorfa.",
        Background("light"), els, header=HDR, page=3))

    # 5 · PROCESSUS D'ACHAT -----------------------------------------------
    pasos = [("Obtenez votre\nnuméro NIE", "2–4 semaines", "N.I.E."), ("Compte bancaire\nespagnol", "1–2 jours", "bancaire"),
             ("Sélection\nsur mesure", "1–2 semaines", "sélectionnons"),
             ("Audit juridique\ncomplet", "1 semaine", "avocats"), ("Signature chez\nle notaire", "1 jour", "notaire"),
             ("Recevez vos\nclés !", "Le jour même", "clés")]
    els = header("04 · Processus d'achat", "Plus simple que\n*vous ne le pensez*", False, size=76)
    x0, x1, ly = 230, 1690, 520
    sp = (x1 - x0) / 5
    els.append(Line(x0, ly, x1, ly, color=COL["line"], width=6, at=-0.2, dur=0.8))
    for i, (t, d, k) in enumerate(pasos):
        cx = x0 + i * sp
        last = i == len(pasos) - 1
        if i > 0:
            els.append(Line(cx - sp + 34, ly, cx - 34, ly, color=COL["blue"], width=6, at=(k, -0.4), dur=0.4))
        els.append(Group(int(cx - 130), ly - 34, 260, 230, [
            ("badge", 96, 0, i + 1, 68, COL["orange"] if last else COL["blue"], WHITE),
            ("t", 0, 92, t, 23, 720, COL["navy"], {"maxw": 260, "align": "center", "lh": 1.18}),
            ("t", 0, 162, d, 20, 600, COL["orange"] if last else COL["blue"], {"maxw": 260, "align": "center"}),
        ], at=k, anim="scale", dur=0.55))
    els += [
        Stat(120, 790, 640, 150, "{}–{} semaines", [4, 8], "Délai moyen de bout en bout", style="navy",
             num_size=50, at="quatre"),
        chip(800, 790, 1000, 150, "check", "*100 % réalisable à distance*",
             sub="Par procuration notariée — sans obligation de voyager.", style="light", size=30,
             at="distance"),
    ]
    S.append(Scene("s05",
        "Et acheter est plus simple qu'on ne le pense. Nous gérons votre N.I.E. et votre compte bancaire espagnol, "
        "sélectionnons des biens adaptés, et nos avocats vérifient tout avant la signature. Ensuite, le notaire "
        "et vos clés ! Cela prend quatre à huit semaines, même à distance.",
        Background("light", bignum="04"), els, header=HDR, page=4))

    # 6 · FRAIS ET TAXES --------------------------------------------------
    def tabla(x, y, w, emoji, titulo, filas, at):
        items = [("e", 32, 30, emoji, 48), ("t", 100, 34, titulo, 30, 760, COL["navy"])]
        yy = 112
        for i, (a, b) in enumerate(filas):
            if i:
                items.append(("line", 32, yy - 14, w - 32, yy - 14, COL["line"], 2))
            items.append(("t", 32, yy, a, 23, 500, COL["slate"], {"maxw": w - 230}))
            items.append(("t", w - 232, yy - 3, b, 28, 780, COL["blue"], {"maxw": 200, "align": "right"}))
            yy += 64
        return Card(x, y, w, yy + 10, items, at=at, anim="up")

    els = header("05 · Frais et taxes", "Des coûts clairs,\n*sans surprise*", False, size=76)
    els += [
        tabla(120, 440, 810, "🏠", "Ancien / Revente", [("ITP · Droits de mutation", "9 %"),
                                                         ("Notaire & Registre", "≈ 1,5 %"), ("Avocat", "≈ 1 %")],
              "frais"),
        tabla(990, 440, 810, "🏗️", "Immobilier neuf", [("TVA (IVA)", "10 %"), ("AJD · Droit de timbre", "1,4 %"),
                                                        ("Notaire, Registre & Avocat", "≈ 2,5 %")], ("frais", 0.4)),
        Stat(120, 830, 560, 130, "≈ {}–{} %", [12, 14], "en plus du prix, tout compris", style="navy",
             num_size=50, ny=18, at="12"),
        chip(720, 830, 1080, 130, "🏛️", "Taxe foncière IBI : 250–800 € / an",
             sub="Bien inférieure aux taxes foncières françaises ou nord-américaines", style="light", size=26,
             at="foncière"),
    ]
    S.append(Scene("s06",
        "Aucune surprise non plus sur les frais. Prévoyez environ 12 à 14 % en plus du prix pour les taxes et "
        "honoraires. Et la taxe foncière annuelle ? En général seulement 250 à 800 euros.",
        Background("light", bignum="05"), els, header=HDR, page=5))

    # 7 · VISAS ET ÉQUIPE -------------------------------------------------
    def socio(x, at, logo, txt):
        return Card(x, 690, 540, 230, [
            ("img", 30, 24, logo, 200, 90),
            ("line", 30, 134, 510, 134, COL["line"], 2),
            ("t", 30, 150, txt, 22, 600, COL["navy"], {"maxw": 480, "lh": 1.35}),
        ], style="white", at=at, anim="up")

    S.append(Scene("s07",
        "Envie de vous installer ? Nous vous accompagnons pour le NIE, la résidence ou le visa Nomade Digital et "
        "Non-Lucratif. Une seule équipe gère tout : RE/MAX Inmomás pour la recherche, Fuster et Associates pour "
        "le juridique, et U.C.I. pour votre financement.",
        Background("dark", IMG + "explanada.jpg", kb=(1.04, 1.22), pan=((0.6, 0.4), (0.4, 0.6)), veil="full"),
        header("06 · Résidence & équipe", "Une seule équipe\n*pour tout gérer*", True, size=86) + [
            chip(120, 470, 580, 150, "💻", "Visa Nomade Digital",
                 sub="Télétravailleurs · Loi Beckham 24 %", style="glass", size=27, at="Nomade"),
            chip(740, 470, 620, 150, "🌅", "Visa Non-Lucratif / Résidence UE",
                 sub="Retraités & revenus passifs · famille incluse", style="glass", size=27, at="Lucratif"),
            socio(120, "Inmomás", REC + "remax-inmomas.png", "Recherche & négociation · +30 ans"),
            socio(690, "Fuster", REC + "fuster.png", "Juridique, NIE, visas & fiscalité · +25 ans"),
            socio(1260, "financement", REC + "uci.png", "Prêts non-résidents jusqu'à 70 % LTV"),
        ], header=HDR, page=6))

    # 8 · PROCHAINE ÉTAPE --------------------------------------------------
    S.append(Scene("s08",
        "Prêt pour la prochaine étape ? Réservez un appel vidéo gratuit et sans engagement avec nous. Nous serons "
        "ravis de vous aider à trouver votre maison au soleil.",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("07 · Prochaine étape", "Votre maison en Méditerranée\n*vous attend*", True, size=76,
               maxw=1500) + [
            Card(120, 520, 1000, 240, [
                ("tr", 40, 36, "VOTRE CONTACT DIRECT", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Directeur Expansion Internationale", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="Réservez", anim="left"),
            Card(1160, 520, 640, 240, [
                ("t", 40, 44, "Réservez votre\nappel vidéo gratuit", 38, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="gratuit", anim="right"),
            Text("Nous serons ravis de vous aider à trouver *votre place au soleil*.", 120, 820, size=34,
                 weight=500, color=SOFT, hl=COL["orange_l"], maxw=1600, at="ravis"),
        ], header=HDR, page=7))

    # 9 · CLÔTURE DE MARQUE -----------------------------------------------
    S.append(Scene("s09", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Votre maison en Méditerranée, avec une seule équipe à vos côtés.", 260, 660, size=34,
             weight=500, color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
