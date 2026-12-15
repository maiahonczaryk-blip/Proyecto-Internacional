"""Video 5 (SV) — Vad är The Spain Connection? · Översikt · kort, varm och dynamisk version."""
import motor
from motor import (COL, Background, Card, Logo, Photo, Pill, Scene, Stat, Text, Title, chip, header, step)

motor.LEAD, motor.TAIL, motor.NUM_LOCALE = 0.6, 0.55, "fr"

VOZ = "sv-SE-SofieNeural"
RATE = "+4%"
PITCH = "+0Hz"
ESTILO_MUSICA = "guia"
VOL_MUSICA = 0.32
ARCHIVO = "What_is_The_Spain_Connection_SV.mp4"

IMG = "images/guia/"
REC = "Presentación Spain Connection/_recursos/img/"
B2C = "B2C/images/"
WHITE = COL["white"]
SOFT = (255, 255, 255, 228)
HDR = "The Spain Connection"


def escenas():
    S = []

    # 1 · COVER -----------------------------------------------------------
    S.append(Scene("s01",
        "Hej och välkommen till The Spain Connection! Vi är den internationella avdelningen hos RE/MAX Inmomás, "
        "på Spaniens vackra Costa Blanca. Vårt uppdrag är enkelt: att koppla samman svenska, nordiska och "
        "europeiska köpare och fastighetsmäklare med Spanien, smidigt och tryggt.",
        Background("dark", B2C + "alicante_premium_hero.png", kb=(1.0, 1.2), pan=((0.5, 0.35), (0.5, 0.6))),
        [
            Pill("av RE/MAX Inmomás · Costa Blanca, Spanien", 120, 240, at=-0.3),
            Title("Din bro\ntill *Spanien*", 120, 320, size=110, maxw=1400, at=0.0, stagger=0.14),
            Text("Vi kopplar samman svenska, nordiska och europeiska köpare och fastighetsmäklare med Spanien — "
                 "*smidigt och tryggt*.", 120, 570, size=32, maxw=1000, color=SOFT, hl=COL["orange_l"], at="uppdrag"),
            Stat(120, 745, 360, 175, "{}+", [30], "år med RE/MAX Inmomás på Costa Blanca",
                 at="internationella"),
            Stat(510, 745, 360, 175, "{}", [4], "kontor längs hela Costa Blanca", at="Costa"),
            Stat(900, 745, 360, 175, "{}+", [115], "lokala fastighetsmäklare", at="vackra"),
            Card(1340, 780, 460, 110, [("img", 26, 18, REC + "remax-inmomas.png", 130, 74),
                                       ("img", 176, 12, REC + "fuster.png", 110, 86),
                                       ("img", 310, 20, REC + "uci.png", 124, 70)],
                 style="white", r=20, at="koppla", anim="right"),
        ]))

    # 2 · WHY SPAIN -------------------------------------------------------
    S.append(Scene("s02",
        "Varför just Spanien? Över 320 soldagar om året, 40 till 60 procent lägre levnadskostnader än i Sverige "
        "och Norden, världens hälsosammaste land och flygförbindelser till hela Europa. Inte konstigt att så "
        "många svenskar och nordbor förälskar sig i Costa Blanca.",
        Background("dark", IMG + "promenade.jpg", kb=(1.05, 1.22), pan=((0.5, 0.3), (0.5, 0.7))),
        header("01 · Varför Spanien", "Sol, besparingar och\n*ett bättre liv*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [320], "Soldagar om året", icon="☀️", num_size=70, at="320"),
            Stat(540, 520, 400, 200, "{}–{}%", [40, 60], "Lägre levnadskostnader än i Sverige & Norden", icon="💶",
                 num_size=70, at="40"),
            Stat(960, 520, 400, 200, "Nr {}", [1], "Hälsosammaste landet (Bloomberg)", icon="🏥", num_size=70,
                 at="hälsosammaste"),
            Stat(1380, 520, 400, 200, "{}+", [150], "Flygförbindelser från Alicante", icon="✈️", num_size=70,
                 at="flygförbindelser"),
            Card(120, 790, 1200, 110, [("rect", 0, 0, 8, 110, COL["orange"], 0),
                                       ("t", 44, 28, "Trygga, promenadvänliga städer · Blå Flagg-stränder · "
                                        "*fri rörlighet inom EU*", 32, 600, WHITE,
                                        {"maxw": 1120, "hl": COL["orange_l"]})],
                 style="glass", r=18, at="konstigt", anim="left"),
        ], header=HDR, page=1))

    # 3 · HOW IT WORKS ----------------------------------------------------
    flujo = [("Mäklare & köpare", "Brokers, fastighetsmäklare, ambassadörer och samarbetspartners i "
              "Sverige, Norden och Europa *kopplar sina kunder*.", "Mäklare", "Sverige, Norden & EU"),
             ("Vår plattform", "Varje tips *följs i realtid* — från första klicket ända till notarien.",
              "plattform", "The Spain Connection"),
             ("Vårt team i Spanien", "Webbinarier, VIP-resor, juridik, bolån och tillträde — *allt på plats* i "
              "Alicante.", "team", "Costa Blanca")]
    els = header("02 · Så fungerar det", "En enda bro,\n*från start till mål*", True, size=84)
    for i, (t, b, k, tag) in enumerate(flujo):
        x = 120 + i * 570
        els.append(step(x, 440, 510, 300, i + 1, t, b, style="glass", tag=tag, tsize=30, bsize=22,
                        fill=COL["orange"] if i == 2 else COL["blue_l"], at=k))
        if i < 2:
            els.append(Text("→", x + 520, 560, size=46, weight=700, color=COL["orange"], at=(k, 0.5),
                            anim="left", dist=20))
    etapas = ["Webbinarium", "Urval", "VIP-resa", "Bud", "Notarie", "Nycklar!"]
    px = 120
    for i, e in enumerate(etapas):
        els.append(Pill(e, px, 800, fill=COL["orange"] if i == 5 else (255, 255, 255, 46), size=17,
                        at=("nycklarna", -1.2 + i * 0.2), anim="up", dist=20))
        px += int(motor.tracked_len(e.upper(), motor.font(17, 720), 17 * 0.16) + 34) + 12
        if i < 5:
            els.append(Text("→", px - 2, 801, size=26, weight=700, color=COL["orange_l"],
                            at=("nycklarna", -1.1 + i * 0.2), anim="fade"))
            px += 30
    S.append(Scene("s03",
        "Så här fungerar det. Mäklare och partners i Sverige, Norden och Europa kopplar sina kunder via vår plattform, "
        "där varje tips följs i realtid. Och vårt team i Spanien tar hand om allt på plats, från det första "
        "webbinariet ända fram till nycklarna.",
        Background("navy"), els, header=HDR, page=2))

    # 4 · PARTNERS --------------------------------------------------------
    socios = [(REC + "remax-inmomas.png", "Fastighetsförmedling", "Hittar, förhandlar och slutför köpet av "
               "rätt bostad. 30+ år, 4 kontor, 115+ mäklare.", "Inmomás"),
              (REC + "fuster.png", "Juridik & skatt", "Due diligence, NIE, EU-registrering, avtal och "
               "skatterådgivning. 25+ år.", "Fuster"),
              (REC + "uci.png", "Bolån", "Bolån för icke-bosatta upp till 70% belåningsgrad, med förhandsbesked "
               "på 48 timmar.", "bolån"),
              (REC + "holidays.png", "Semesteruthyrning", "Möblering, turistlicens och komplett "
               "uthyrningsförvaltning.", "Holidays")]
    els = header("03 · Våra partners", "Ett team av\n*betrodda experter*", False, size=76)
    for i, (lg, area, txt, k) in enumerate(socios):
        els.append(Card(120 + i * 425, 440, 400, 390, [
            ("img", 30, 30, lg, 340, 110),
            ("line", 30, 170, 370, 170, COL["line"], 2),
            ("tr", 30, 196, area.upper(), 17, 720, COL["blue"], 2.6),
            ("t", 30, 236, txt, 23, 480, COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], at=k, accent=COL["orange"] if i == 3 else COL["blue"], accent_side="top"))
    S.append(Scene("s04",
        "Bakom allt står ett team av pålitliga partners. RE/MAX Inmomás hittar och förhandlar fram rätt bostad. "
        "Fuster & Associates sköter juridik, NIE, EU-registrering och skatter. UCI ordnar bolån för icke-bosatta. Och "
        "Inmomás Holidays kan möblera och hyra ut din bostad.",
        Background("light", bignum="03"), els, header=HDR, page=3))

    # 5 · ROLES -----------------------------------------------------------
    roles = [("Brokers", "25%", "En nyckelfärdig Spanienavdelning för hela kontoret — mäklarna tipsar, byrån "
              "tjänar.", "Brokers", "🏢"),
             ("Fastighetsmäklare", "15%", "Tipsa om dina egna kunder med en personlig länk och få betalt direkt.",
              "Fastighetsmäklare", "🤝"),
             ("Ambassadörer", "15% / 25%", "Bygg ett nätverk av brokers, mäklare och köpare — och tjäna på hela "
              "nätverket.", "Ambassadörer", "👑"),
             ("Samarbetspartners", "10%", "Omlokaliserings-, juridik- eller skatteexperter som tipsar om kunder "
              "till Spanien.", "samarbetspartners", "🧭")]
    els = header("04 · En roll för alla", "Vem kan gå med\n*i nätverket*?", False, size=76)
    for i, (t, fee, b, k, e) in enumerate(roles):
        dark = i == 2
        els.append(Card(120 + i * 425, 440, 400, 400, [
            ("e", 30, 30, e, 56),
            ("t", 30, 110, t, 32, 780, WHITE if dark else COL["navy"]),
            ("t", 30, 160, fee, 46, 800, COL["orange"] if dark else COL["blue"]),
            ("line", 30, 232, 370, 232, (255, 255, 255, 60) if dark else COL["line"], 2),
            ("t", 30, 254, b, 22, 480, SOFT if dark else COL["slate"], {"maxw": 340, "lh": 1.45}),
        ], style="navy" if dark else "light", at=k, anim="up"))
    els.append(chip(120, 875, 1680, 80, "check", "*Ingen spansk licens, inga avgifter, inga minimikrav* — "
                    "varje avslut betalas via internationell banköverföring inom 30 bankdagar.", style="ice",
                    size=23, at=("varje", 0.3)))
    S.append(Scene("s05",
        "Och det finns en roll för alla. Brokers får en nyckelfärdig Spanienavdelning och tjänar 25 procent. "
        "Fastighetsmäklare tipsar om sina egna kunder och tjänar 15 procent. Ambassadörer bygger ett helt nätverk "
        "och tjänar på hela ledet. Och samarbetspartners, som omlokaliserings- eller skatterådgivare, tjänar "
        "10 procent på varje tips.",
        Background("light", bignum="04"), els, header=HDR, page=4))

    # 6 · FOR BUYERS ------------------------------------------------------
    S.append(Scene("s06",
        "Och för köparna? Ett personligt team, från det första videosamtalet till nycklarna. Över 150 "
        "verifierade nyproduktioner, en tydlig process på fyra till åtta veckor och möjligheten att köpa helt på "
        "distans.",
        Background("dark", B2C + "key_handover_villa.png", kb=(1.04, 1.2), pan=((0.6, 0.5), (0.4, 0.5))),
        header("05 · För köpare", "Från första samtalet\n*till dina nycklar*", True, size=86) + [
            Stat(120, 520, 400, 200, "{}+", [150], "Verifierade nyproduktioner", icon="🏡", num_size=70,
                 at="150"),
            Stat(540, 520, 400, 200, "{}–{}", [4, 8], "Veckor · hela köpprocessen", icon="🗓️", num_size=70,
                 at="fyra"),
            Stat(960, 520, 400, 200, "{}%", [100], "Köp på distans möjligt", icon="💻", num_size=70, count=0.9,
                 at="möjligheten"),
            chip(120, 780, 1240, 110, "🛡️", "*En enda kontaktpunkt* — bostad, juridik, bolån och "
                 "eftermarknad.", style="glass", size=27, at="personligt"),
        ], header=HDR, page=5))

    # 7 · CONNECT ---------------------------------------------------------
    S.append(Scene("s07",
        "Så oavsett om du ska köpa en bostad eller hjälpa andra att köpa en, ser vi fram emot att välkomna dig. "
        "Besök thespainconnection.com, så kopplar vi samman dig med Spanien!",
        Background("dark", IMG + "sunset-walk.jpg", kb=(1.02, 1.18), pan=((0.4, 0.5), (0.6, 0.5))),
        header("06 · Kontakta oss", "Din koppling till Spanien\n*börjar här*", True, size=80, maxw=1500) + [
            chip(120, 480, 820, 130, "🏡", "Köpa bostad?", sub="Boka ett kostnadsfritt, förutsättningslöst "
                 "videosamtal.", style="glass", size=30, at="köpa"),
            chip(980, 480, 820, 130, "💼", "Fastighetsmäklare?",
                 sub="Registrera dig gratis och välj profil: Broker, Mäklare eller Ambassadör.", style="glass",
                 size=30, at="hjälpa"),
            Card(120, 660, 1000, 240, [
                ("tr", 40, 36, "DIN DIREKTA KONTAKT", 17, 720, COL["blue"], 2.6),
                ("t", 40, 70, "José Martínez", 42, 780, COL["navy"]),
                ("t", 40, 126, "Broker & VD · RE/MAX Inmomás", 23, 500, COL["slate"]),
                ("t", 40, 172, "+34 647 86 19 68   ·   jose.martinez@remax.es", 25, 650, COL["blue"]),
            ], style="white", contact=True, at="välkomna", anim="left"),
            Card(1160, 660, 640, 240, [
                ("t", 40, 44, "Låt oss koppla\nsamman dig med Spanien", 40, 780, WHITE, {"lh": 1.12}),
                ("t", 40, 166, "www.thespainconnection.com", 25, 650, WHITE),
            ], style="orange", at="Besök", anim="right"),
        ], header=HDR, page=6))

    # 8 · BRAND OUTRO -----------------------------------------------------
    S.append(Scene("s08", "", Background("navy"), [
        Logo(REC + "sc-logo-blanco.png", 960, 330, w=620, align="center", anim="scale", at=-0.5, dur=0.9),
        Text("Din bro till Spanien — för köpare och fastighetsmäklare.", 260, 660, size=34, weight=500,
             color=SOFT, maxw=1400, align="center", at=-0.1),
        Card(560, 760, 800, 110, [("img", 40, 18, REC + "remax-inmomas.png", 150, 74),
                                  ("img", 250, 12, REC + "fuster.png", 130, 86),
                                  ("img", 420, 20, REC + "uci.png", 130, 70),
                                  ("img", 590, 24, REC + "holidays.png", 170, 62)],
             style="white", r=20, at=0.3),
    ], hold=3.2, chrome=False))
    return S
