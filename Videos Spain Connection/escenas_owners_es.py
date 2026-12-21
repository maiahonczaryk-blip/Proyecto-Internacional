"""Vídeo Propietarios (ES) — Vende tu propiedad al mundo con RE/MAX Inmomás y The Spain Connection."""
import motor
from motor import (COL, Background, Card, Logo, Pill, Scene, Stat, Text, Title, chip, header, step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.65, 0.6, "es"

VOZ = "es-ES-AlvaroNeural"
RATE = "+0%"
PITCH = "-1Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.30
ARCHIVO = "Propietarios_The_Spain_Connection_ES.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
OBRA = REC + "obra-nueva/"
FLAGS = "Videos Spain Connection/flags/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "RE/MAX Inmomás · The Spain Connection"


def escenas():
    S = []

    # 1 · PORTADA ---------------------------------------------------------
    S.append(Scene("s01",
        "Si tienes una casa en la Costa Blanca, imagina que no solo la vendemos aquí en España, sino ante "
        "compradores de todo el mundo. Bienvenido a The Spain Connection, la división internacional de Rímax "
        "Inmomás.",
        Background("dark", IMG + "villa-sea.jpg", kb=(1.0, 1.18), pan=((0.5, 0.4), (0.5, 0.58))),
        [
            Pill("Para propietarios en España · RE/MAX Inmomás", 120, 225, at=-0.3),
            Title("Tu propiedad,\nante *todo el mundo*", 120, 305, size=104, maxw=1450, at=0.0, stagger=0.14),
            Text("La fuerza líder de la Costa Blanca, unida a una *red internacional de brokers y agentes* que "
                 "presentan tu hogar ante compradores de más de 50 países.", 120, 560, size=31, maxw=1050,
                 color=SOFT, hl=COL["orange_l"], at="mundo"),
            Stat(120, 740, 360, 180, "{}+", [35], "años de experiencia en la Costa Blanca", at="España"),
            Stat(510, 740, 360, 180, "{}", [5], "oficinas estratégicas", at="Spain"),
            Stat(900, 740, 360, 180, "{}+", [130], "agentes inmobiliarios locales", at="división"),
            Card(1320, 740, 480, 180, [
                ("img", 45, 26, REC + "remax-inmomas.png", 390, 128),
            ], style="white", r=22, at="internacional", anim="right"),
        ]))

    # 2 · FUERZA LOCAL ----------------------------------------------------
    S.append(Scene("s02",
        "Todo empieza con la tranquilidad de estar en buenas manos. Con Rímax Inmomás tienes más de treinta y "
        "cinco años de experiencia, cinco oficinas y más de ciento treinta agentes trabajando cada día por tu "
        "propiedad en toda la Costa Blanca.",
        Background("dark", OBRA + "palmanova-1.jpg", kb=(1.03, 1.18), pan=((0.45, 0.4), (0.55, 0.6))),
        header("01 · Fuerza local", "El respaldo líder\nen la *Costa Blanca*", True, size=86) + [
            Card(1340, 155, 460, 175, [
                ("img", 35, 22, REC + "remax-inmomas.png", 390, 131),
            ], style="white", r=22, at="manos", anim="right"),
            Stat(120, 500, 530, 220, "{}+", [35], "Años de experiencia y liderazgo local", icon="🏆",
                 num_size=76, at="treinta"),
            Stat(695, 500, 530, 220, "{}", [5], "Oficinas cubriendo toda la Costa Blanca", icon="🏢",
                 num_size=76, at="cinco"),
            Stat(1270, 500, 530, 220, "{}+", [130], "Agentes inmobiliarios defendiendo tu valor", icon="🤝",
                 num_size=76, at="ciento"),
            chip(120, 785, 1680, 105, "📍", "*Máxima cobertura local* — valoración experta, presentación "
                 "editorial y acceso directo a compradores nacionales.", style="glass", size=26, at="Costa"),
        ], header=HDR, page=1))

    # 3 · UN PASO MÁS ALLÁ: THE SPAIN CONNECTION --------------------------
    flujo = [
        ("Tu hogar en Inmomás", "Cuidamos cada detalle con *fotografía y materiales de lujo* listos para el "
         "mercado global.", "paso", "Costa Blanca"),
        ("The Spain Connection", "Tu propiedad entra en nuestra plataforma B2B y se *conecta en tiempo real* "
         "con la red.", "Spain", "Plataforma Global"),
        ("Brokers internacionales", "Agencias y asesores en el extranjero *presentan tu casa* directamente a sus "
         "compradores.", "extranjero", "Venta Activa"),
    ]
    els = header("02 · Damos un paso más", "De la Costa Blanca\n*directo al mundo*", True, size=82)
    els.append(Card(1120, 150, 680, 195, [
        ("rect", 0, 0, 8, 195, COL["orange"], 0),
        ("t", 36, 24, "1 de cada 2", 58, 800, COL["orange"]),
        ("t", 36, 102, "propiedades en la provincia de Alicante\nla compra un extranjero.", 24, 560, WHITE,
         {"maxw": 610, "lh": 1.35}),
    ], style="glass", r=20, at="Alicante", anim="right"))
    for i, (t, b, k, tag) in enumerate(flujo):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 300, i + 1, t, b, style="glass", tag=tag, tsize=29, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 560, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    etapas = ["Tu propiedad", "Dosier exclusivo", "Brokers globales", "Comprador directo", "Visita VIP", "¡Vendida!"]
    px = 120
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 805, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=16,
                        at=("extranjero", 0.2 + i * 0.18), anim="up", dist=20))
        px += int(motor.tracked_len(e.upper(), motor.font(16, 720), 16 * 0.16) + 32) + 10
        if i < 5:
            els.append(Text("→", px - 2, 806, size=24, weight=700, color=COL["orange_l"],
                            at=("extranjero", 0.28 + i * 0.18), anim="fade"))
            px += 28
    S.append(Scene("s03",
        "En la provincia de Alicante, una de cada dos propiedades la compra un extranjero. Por eso hoy damos un "
        "paso más allá. Con The Spain Connection conectamos tu casa directamente con brokers y agentes en el "
        "extranjero.",
        Background("navy"), els, header=HDR, page=2))

    # 4 · DOSIERES Y PROMOCIÓN ACTIVA -------------------------------------
    tarjetas = [
        ("Dosieres personalizados", "📄", "Cada asesor internacional recibe dosieres elegantes, en su idioma y "
         "con su marca, para mostrar tu vivienda.", "dosieres"),
        ("Sesiones privadas", "💻", "Tu propiedad se presenta activamente en reuniones con clientes y webinars "
         "exclusivos de inversión.", "sesiones"),
        ("Compradores cualificados", "🎯", "Llegamos a familias e inversores que ya buscan en España, sin "
         "esperar pasivamente en un portal.", "clientes"),
    ]
    els = header("03 · Presentación exclusiva", "Tu vivienda en *dosieres*\npor todo el mundo", True, size=76)
    for i, (t, ic, b, k) in enumerate(tarjetas):
        els.append(Card(120 + i * 575, 445, 530, 395, [
            ("e", 34, 34, ic, 56),
            ("t", 34, 118, t, 31, 780, WHITE),
            ("line", 34, 178, 496, 178, (255, 255, 255, 60), 2),
            ("t", 34, 208, b, 24, 480, SOFT, {"maxw": 462, "lh": 1.48}),
        ], style="glass", accent=COL["orange"] if i == 1 else COL["blue"], accent_side="top", at=k, anim="up"))
    els.append(chip(120, 880, 1680, 78, "✨", "*Promoción activa y cuidada* — tu hogar presentado cara a "
                    "cara ante compradores internacionales de alto nivel.", style="glass", size=23,
                    at="nivel"))
    S.append(Scene("s04",
        "No esperamos simplemente a que alguien encuentre tu anuncio. Esos asesores presentan tu vivienda de "
        "forma activa. Lo hacen con dosieres personalizados con su propia marca, y en sesiones privadas con "
        "clientes de alto nivel.",
        Background("dark", IMG + "terrace.jpg", kb=(1.02, 1.16), pan=((0.5, 0.4), (0.5, 0.6))),
        els, header=HDR, page=3))

    # 5 · +50 PAÍSES CON BANDERAS ------------------------------------------
    paises = [
        ("us", "EE. UU."), ("ca", "Canadá"), ("pr", "Puerto Rico"), ("mx", "México"),
        ("ar", "Argentina"), ("co", "Colombia"), ("ve", "Venezuela"), ("cl", "Chile"),
        ("br", "Brasil"), ("fr", "Francia"), ("be", "Bélgica"), ("nl", "Holanda"),
        ("ch", "Suiza"), ("de", "Alemania"), ("it", "Italia"), ("gb", "Reino Unido"),
        ("ie", "Irlanda"), ("se", "Suecia"), ("no", "Noruega"), ("dk", "Dinamarca"),
        ("pt", "Portugal"), ("ua", "Ucrania"), ("bg", "Bulgaria"), ("ae", "Emiratos"),
    ]
    els = header("04 · Presencia internacional", "Tu casa en *+50 países*\nde todo el mundo", True, size=74)
    for i, (code, nombre) in enumerate(paises):
        col = i % 6
        row = i // 6
        x = 120 + col * 285
        y = 435 + row * 105
        els.append(Card(x, y, 265, 88, [
            ("img", 14, 16, FLAGS + f"{code}.png", 56, 56),
            ("t", 82, 30, nombre, 21, 650, WHITE),
        ], style="glass", r=16, at=("países", i * 0.14), anim="up", dist=18))
    els.append(chip(120, 880, 1680, 74, "🌐", "*+50 países conectados* con agencias y asesores ofreciendo "
                    "propiedades de la Costa Blanca cada día.", style="glass", size=23, at="Emiratos"))
    S.append(Scene("s05",
        "Así tu propiedad llega a más de cincuenta países. Desde Estados Unidos, Canadá, Puerto Rico o México, "
        "hasta Argentina, Colombia, Venezuela, Chile y Brasil. Y en Europa y Oriente Medio: Francia, Bélgica, "
        "Holanda, Suiza, Alemania, Italia, Reino Unido, Irlanda, Suecia, Ucrania, Bulgaria, Polonia, Argelia y "
        "Emiratos Árabes.",
        Background("navy"), els, header=HDR, page=4))

    # 6 · SIN BARRERAS PARA EL COMPRADOR ----------------------------------
    socios = [
        (REC + "remax-inmomas.png", "Gestión integral", "Coordinamos visitas privadas, negociación y cierre con tu "
         "asesor.", "comprador"),
        (REC + "fuster.png", "Legal y fiscal", "Fuster y Asociados gestiona NIE, contratos, poderes y firma en "
         "notaría.", "Fuster"),
        (REC + "uci.png", "Financiación", "U.C.I. facilita hipotecas para no residentes hasta el 70%.", "hipotecas"),
        (REC + "holidays.png", "Posventa y valor", "Inmomás Holidays gestiona interiorismo, puesta a punto y "
         "alquiler.", "visitas"),
    ]
    els = header("05 · Cierre impecable", "Eliminamos cada barrera\n*para vender mejor*", False, size=76)
    for i, (lg, area, txt, k) in enumerate(socios):
        els.append(Card(120 + i * 425, 440, 400, 390, [
            ("img", 30, 30, lg, 340, 110),
            ("line", 30, 170, 370, 170, COL["line"], 2),
            ("tr", 30, 196, area.upper(), 17, 720, COL["blue"], 2.6),
            ("t", 30, 236, txt, 23, 480, COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], at=k, accent=COL["orange"] if i == 3 else COL["blue"], accent_side="top"))
    S.append(Scene("s06",
        "Y cuando aparece el comprador ideal, nuestro equipo quita cualquier barrera. Asesoría legal y fiscal con "
        "Fuster y Asociados, hipotecas para no residentes con U.C.I., visitas privadas y firma ante notario.",
        Background("light", bignum="05"), els, header=HDR, page=5))

    # 7 · TU CONTACTO DIRECTO ---------------------------------------------
    S.append(Scene("s07",
        "Pon la fuerza de Rímax Inmomás y el alcance de nuestra red global a trabajar para ti. Hablemos hoy "
        "mismo y llevemos tu casa al lugar que merece.",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("06 · Hablemos", "Lleva tu propiedad\n*al lugar que merece*", True, size=80, maxw=1500) + [
            chip(120, 480, 820, 130, "🏡", "¿Valoramos tu propiedad?",
                 sub="Diseñamos un plan de comercialización local e internacional a medida.", style="glass",
                 size=29, at="fuerza"),
            chip(980, 480, 820, 130, "🌍", "Fuerza local + alcance global",
                 sub="35+ años, 5 oficinas y 130+ agentes + brokers en +50 países.", style="glass",
                 size=29, at="global"),
            Card(120, 660, 1000, 240, [
                ("tr", 40, 36, "TU CONTACTO DIRECTO", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Broker y Director General · RE/MAX Inmomás", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="Hablemos", anim="left"),
            Card(1160, 660, 640, 240, [
                ("t", 40, 44, "Vende con\nThe Spain Connection", 38, 780, WHITE, {"lh": 1.14}),
                ("t", 40, 166, "www.remaxinmomas.com", 25, 650, WHITE),
            ], style="orange", at="merece", anim="right"),
        ], header=HDR, page=6))

    # 8 · CIERRE DE MARCA -------------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("RE/MAX Inmomás & The Spain Connection — Tu propiedad, ante compradores de todo el mundo.",
             220, 660, size=32, weight=500, color=SOFT, maxw=1480, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
