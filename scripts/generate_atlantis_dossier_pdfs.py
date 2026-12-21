"""
Genera los dosieres personalizables del piso en venta en Habitat Atlantis (Benalúa, Alicante)
Vivienda V2.1 · Portal 1 · Planta 2ª Letra B (94 m² const. · 2 dorm. · 2 baños · Terraza 9,2 m²)
en 8 idiomas (ES, EN, FR, NL, RU, BG, IT, SV) en formato 16:9 (960x540 pt).
"""
import os
import sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Videos Spain Connection"))
import motor  # noqa: E402

W, H = 1920, 1080
IMGS = "/tmp/atlantis_imgs"
PLANO = "/tmp/atlantis_plano-1.png"
REC = os.path.join(ROOT, "Presentación Spain Connection", "_recursos", "img")
PDF_DIR = os.path.join(ROOT, "pdfs")

NAVY = (22, 48, 78)
NAVY_D = (14, 30, 50)
BLUE = (6, 114, 197)
ORANGE = (254, 137, 51)
SLATE = (75, 90, 112)
LIGHT_BG = (244, 247, 251)
LINE = (222, 232, 244)
WHITE = (255, 255, 255)
SOFT = (255, 255, 255, 228)


def fnt(size, w=400):
    return motor.font(size, w)


def cover_img(path, tw, th, radius=0):
    im = Image.open(path).convert("RGB")
    iw, ih = im.size
    sc = max(tw / iw, th / ih)
    nw, nh = round(iw * sc), round(ih * sc)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0, y0 = (nw - tw) // 2, (nh - th) // 2
    im = im.crop((x0, y0, x0 + tw, y0 + th)).convert("RGBA")
    if radius > 0:
        mask = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, tw, th], radius=radius, fill=255)
        im.putalpha(mask)
    return im


def contain_img(path, crop_box, tw, th, bg=WHITE):
    im = Image.open(path).convert("RGB")
    if crop_box:
        im = im.crop(crop_box)
    iw, ih = im.size
    sc = min(tw / iw, th / ih)
    nw, nh = round(iw * sc), round(ih * sc)
    im = im.resize((nw, nh), Image.LANCZOS)
    out = Image.new("RGB", (tw, th), bg)
    out.paste(im, ((tw - nw) // 2, (th - nh) // 2))
    return out


def wrap_text(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textlength(test, font=font) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, font, fill, maxw, lh=1.38):
    lines = wrap_text(draw, text, font, maxw)
    step = round(font.size * lh)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += step
    return y


def pill(draw, x, y, text, bg=BLUE, fg=WHITE, size=18):
    fn = fnt(size, 750)
    tw = draw.textlength(text.upper(), font=fn)
    pw = round(tw + 34)
    ph = round(size + 18)
    draw.rounded_rectangle([x, y, x + pw, y + ph], radius=ph // 2, fill=bg)
    draw.text((x + 17, y + 8), text.upper(), font=fn, fill=fg)
    return pw


def footer(draw, page_num, total_pages, lang):
    draw.line([(90, H - 64), (W - 90, H - 64)], fill=LINE, width=2)
    draw.text((90, H - 46), UI[lang]["footer"], font=fnt(18, 500), fill=SLATE)
    pstr = f"{page_num:02d} / {total_pages:02d}"
    pw = draw.textlength(pstr, font=fnt(18, 700))
    draw.text((W - 90 - pw, H - 46), pstr, font=fnt(18, 700), fill=NAVY)


UI = {
    "es": {
        "file": "Dossier_Habitat_Atlantis_ES.pdf",
        "cover_pill": "EN VENTA · HABITAT ATLANTIS · BENALÚA, ALICANTE",
        "cover_t1": "Tu piso de diseño", "cover_t2": "en Habitat Atlantis",
        "cover_sub": "Vivienda en 2ª planta (94 m² construidos) con 2 dormitorios, 2 baños y terraza de 9,2 m² en urbanización privada con piscina en la azotea y gimnasio.",
        "s1_v": "94,0 m²", "s1_l": "const. · 64,5 m² útiles",
        "s2_v": "2 dorm. · 2 baños", "s2_l": "Planta 2ª · Terraza 9,2 m²",
        "s3_v": "Piscina en 7ª", "s3_l": "solárium y gimnasio",
        "feat": "VIVIENDA V2.1 · EN VENTA",
        "loc_pill": "01 · LA URBANIZACIÓN Y SU ENTORNO",
        "loc_t": "En el corazón de Benalúa, Alicante",
        "loc_pts": [
            ("Centro urbano a pie", "Entre la zona comercial de Maisonnave, Óscar Esplà y Plaza de los Luceros."),
            ("Cerca del mar y ocio", "A pocos minutos del Puerto Deportivo y del Parque del Mar."),
            ("Conexión total", "Junto a la estación del AVE, conexión directa al aeropuerto y accesos A-79, A-31, A-70 y AP-7."),
            ("Arquitectura AIC EQUIP", "Urbanización moderna con diseño contemporáneo, luminosidad y certificado sostenible AENOR.")
        ],
        "com_pill": "02 · ZONAS COMUNES DE LA URBANIZACIÓN",
        "com_t": "Piscina en cubierta y gimnasio privado",
        "com_sub": "Disfruta del clima mediterráneo desde la séptima planta: piscina para adultos con iluminación sumergida, solárium ajardinado y gimnasio totalmente equipado.",
        "com_tags": ["Piscina en planta 7ª", "Solárium con vistas al mar", "Gimnasio equipado", "Garaje con preinstalación VE"],
        "int_pill": "03 · INTERIORES Y LUZ NATURAL",
        "int_t": "Espacios abiertos pensados para vivir",
        "int_sub": "Amplias cristaleras, tarima laminada Floor Step, gres porcelánico Ape Group en cocina y baños, y sanitarios Porcelanosa-Noken.",
        "typ_pill": "04 · PLANO Y DISTRIBUCIÓN DE LA VIVIENDA",
        "typ_t": "Vivienda V2.1 · Portal 1 · Planta 2ª B",
        "typ_badge": "2 DORMITORIOS · 2 BAÑOS",
        "typ_stats": [("Construidos", "94,0 m²"), ("Útiles interior", "64,5 m²"), ("Terraza cubierta", "9,2 m²"), ("Salón / Cocina", "28,7 m²")],
        "typ_rooms_t": "DISTRIBUCIÓN POR ESTANCIAS",
        "typ_rooms": [
            ("Salón-comedor / Cocina abierta", "28,7 m² con salida directa a terraza"),
            ("Dormitorio principal (1)", "11,6 m²"),
            ("Dormitorio doble (2)", "10,3 m²"),
            ("Baño principal (1) y Baño (2)", "4,0 m² y 3,7 m²"),
            ("Vestíbulo + Distribuidor", "1,8 m² + 4,0 m²")
        ],
        "typ_note": "Consultar precio y condiciones de venta · Urbanización Habitat Atlantis.",
        "cal_pill": "05 · CALIDADES Y EFICIENCIA",
        "cal_t": "Acabados de primer nivel y aerotermia",
        "cal_items": [
            ("Fachada SATE y Climalit", "Aislamiento térmico y acústico con rotura de puente térmico y persiana motorizada en salón."),
            ("Cocina totalmente equipada", "Encimera de cuarzo compacto, placa de inducción, campana, horno y microondas integrado."),
            ("Baños Porcelanosa-Noken", "Mueble con lavabo integrado, plato de ducha Krion, mampara Roca y grifo termostático."),
            ("Aerotermia y fotovoltaica", "ACS por aerotermia, aire acondicionado por conductos (máquinas incluidas) y apoyo solar.")
        ],
        "cal_img1": "Cocina amueblada con encimera de cuarzo",
        "cal_img2": "Baño principal Porcelanosa-Noken",
        "back_pill": "SOLICITA PRECIO Y VISITA PRIVADA",
        "back_t": "¿Te gustaría visitar este piso en Habitat Atlantis?",
        "back_sub": "Contacta directamente para conocer el precio, recibir el plano completo o concertar una visita.",
        "footer": "Habitat Atlantis · Piso Planta 2ª B · Benalúa, Alicante · RE/MAX Inmomás & The Spain Connection"
    },
    "en": {
        "file": "Dossier_Habitat_Atlantis_EN.pdf",
        "cover_pill": "FOR SALE · HABITAT ATLANTIS · BENALÚA, ALICANTE",
        "cover_t1": "Your designer home", "cover_t2": "at Habitat Atlantis",
        "cover_sub": "2nd-floor apartment (94 m² built) with 2 bedrooms, 2 bathrooms and a 9.2 m² terrace in a private residence with rooftop pool and gym.",
        "s1_v": "94.0 m²", "s1_l": "built · 64.5 m² usable",
        "s2_v": "2 beds · 2 baths", "s2_l": "2nd floor · 9.2 m² terrace",
        "s3_v": "Rooftop Pool", "s3_l": "7th-floor solarium & gym",
        "feat": "UNIT V2.1 · FOR SALE",
        "loc_pill": "01 · THE RESIDENCE & LOCATION",
        "loc_t": "In the heart of Benalúa, Alicante",
        "loc_pts": [
            ("Walkable city center", "Between Maisonnave shopping avenue, Óscar Esplà and Plaza de los Luceros."),
            ("By the sea & parks", "Minutes from Alicante Marina and Parque del Mar."),
            ("Seamless connectivity", "Near the AVE high-speed station, direct airport link and A-79, A-31, A-70 & AP-7."),
            ("AIC EQUIP Architecture", "Modern gated building with natural light and AENOR Sustainable Building certification.")
        ],
        "com_pill": "02 · COMMUNAL AMENITIES",
        "com_t": "Rooftop pool & private fitness studio",
        "com_sub": "Enjoy the Mediterranean climate from the 7th-floor rooftop: adult pool with underwater lighting, landscaped solarium and fully equipped gym.",
        "com_tags": ["7th-floor rooftop pool", "Sea-view solarium", "Equipped gym", "EV-ready garage"],
        "int_pill": "03 · INTERIORS & NATURAL LIGHT",
        "int_t": "Open living spaces built for comfort",
        "int_sub": "Floor-to-ceiling windows, Floor Step laminate flooring, Ape Group porcelain tiles in kitchen & baths, and Porcelanosa-Noken fixtures.",
        "typ_pill": "04 · FLOOR PLAN & LAYOUT",
        "typ_t": "Apartment V2.1 · Portal 1 · 2nd Floor B",
        "typ_badge": "2 BEDROOMS · 2 BATHROOMS",
        "typ_stats": [("Built Area", "94.0 m²"), ("Usable Interior", "64.5 m²"), ("Covered Terrace", "9.2 m²"), ("Living / Kitchen", "28.7 m²")],
        "typ_rooms_t": "ROOM-BY-ROOM BREAKDOWN",
        "typ_rooms": [
            ("Open living / kitchen", "28.7 m² opening onto terrace"),
            ("Primary bedroom (1)", "11.6 m²"),
            ("Second bedroom (2)", "10.3 m²"),
            ("Bathrooms 1 & 2", "4.0 m² and 3.7 m²"),
            ("Foyer + Hallway", "1.8 m² + 4.0 m²")
        ],
        "typ_note": "Contact us for asking price and viewing availability · Habitat Atlantis.",
        "cal_pill": "05 · SPECIFICATIONS & EFFICIENCY",
        "cal_t": "Premium finishes & aerothermal climate",
        "cal_items": [
            ("SATE Facade & Climalit", "Thermal & acoustic insulation with thermal break and motorized living-room blinds."),
            ("Fully fitted kitchen", "Compact quartz worktop, induction hob, extractor hood, oven & integrated microwave."),
            ("Porcelanosa-Noken baths", "Integrated vanity unit, Krion shower tray, Roca screen and thermostatic shower."),
            ("Aerothermal & solar", "Aerothermal hot water, ducted A/C heat pump (units included) and rooftop solar.")
        ],
        "cal_img1": "Fitted kitchen with compact quartz worktop",
        "cal_img2": "Porcelanosa-Noken primary bathroom",
        "back_pill": "REQUEST PRICE & PRIVATE VIEWING",
        "back_t": "Would you like to tour this apartment?",
        "back_sub": "Get in touch directly for the asking price, full floor plan or to arrange a private viewing.",
        "footer": "Habitat Atlantis · 2nd Floor B · Benalúa, Alicante · RE/MAX Inmomás & The Spain Connection"
    },
    "fr": {
        "file": "Dossier_Habitat_Atlantis_FR.pdf",
        "cover_pill": "À VENDRE · HABITAT ATLANTIS · BENALÚA, ALICANTE",
        "cover_t1": "Votre appartement", "cover_t2": "à Habitat Atlantis",
        "cover_sub": "Appartement au 2e étage (94 m² construits) avec 2 chambres, 2 salles de bain et terrasse de 9,2 m² dans une résidence avec piscine sur le toit et salle de sport.",
        "s1_v": "94,0 m²", "s1_l": "const. · 64,5 m² utiles",
        "s2_v": "2 ch. · 2 sdb", "s2_l": "2e étage · Terrasse 9,2 m²",
        "s3_v": "Piscine 7e", "s3_l": "solarium & salle de sport",
        "feat": "LOT V2.1 · À VENDRE",
        "loc_pill": "01 · LA RÉSIDENCE & SON CADRE",
        "loc_t": "Au cœur de Benalúa, Alicante",
        "loc_pts": [
            ("Centre-ville à pied", "Entre l'avenue commerçante Maisonnave, Óscar Esplà et Plaza de los Luceros."),
            ("Proche mer et loisirs", "À quelques minutes du port de plaisance et du Parque del Mar."),
            ("Connexion directe", "Proche gare AVE, accès direct aéroport et autoroutes A-79, A-31, A-70, AP-7."),
            ("Architecture AIC EQUIP", "Résidence moderne baignée de lumière avec certification durable AENOR.")
        ],
        "com_pill": "02 · ESPACES COMMUNS",
        "com_t": "Piscine sur le toit et salle de sport",
        "com_sub": "Profitez du climat méditerranéen au 7e étage : piscine éclairée, solarium paysager et salle de sport entièrement équipée.",
        "com_tags": ["Piscine au 7e étage", "Solarium vue mer", "Salle de sport équipée", "Garage pré-équipé VE"],
        "int_pill": "03 · INTÉRIEURS & LUMIÈRE",
        "int_t": "Des espaces ouverts pensés pour vivre",
        "int_sub": "Grandes baies vitrées, parquet stratifié Floor Step, grès cérame Ape Group en cuisine et bains, et robinetterie Porcelanosa-Noken.",
        "typ_pill": "04 · PLAN ET DISTRIBUTION DU BIEN",
        "typ_t": "Appartement V2.1 · Portal 1 · 2e Étage B",
        "typ_badge": "2 CHAMBRES · 2 SALLES DE BAIN",
        "typ_stats": [("Construits", "94,0 m²"), ("Utiles int.", "64,5 m²"), ("Terrasse couv.", "9,2 m²"), ("Séjour / Cuisine", "28,7 m²")],
        "typ_rooms_t": "SURFACE PAR PIÈCE",
        "typ_rooms": [
            ("Séjour / Cuisine ouverte", "28,7 m² ouvrant sur terrasse"),
            ("Chambre principale (1)", "11,6 m²"),
            ("Deuxième chambre (2)", "10,3 m²"),
            ("Salles de bain 1 & 2", "4,0 m² et 3,7 m²"),
            ("Entrée + Dégagement", "1,8 m² + 4,0 m²")
        ],
        "typ_note": "Contactez-nous pour le prix et les disponibilités de visite · Habitat Atlantis.",
        "cal_pill": "05 · PRESTATIONS & ÉNERGIE",
        "cal_t": "Finitions haut de gamme et aérothermie",
        "cal_items": [
            ("Façade SATE & Climalit", "Isolation thermique/acoustique à rupture de pont thermique et volets motorisés au salon."),
            ("Cuisine équipée", "Plan en quartz compact, plaque induction, hotte, four électrique et micro-ondes intégré."),
            ("Bains Porcelanosa-Noken", "Meuble vasque intégré, receveur Krion, paroi Roca et mitigeur thermostatique."),
            ("Aérothermie & solaire", "Eau chaude par aérothermie, climatisation gainable (unités incluses) et panneaux solaires.")
        ],
        "cal_img1": "Cuisine équipée avec plan en quartz",
        "cal_img2": "Salle de bain Porcelanosa-Noken",
        "back_pill": "DEMANDEZ LE PRIX ET UNE VISITE",
        "back_t": "Souhaitez-vous visiter cet appartement ?",
        "back_sub": "Contactez-moi directement pour connaître le prix, recevoir le plan complet ou organiser une visite.",
        "footer": "Habitat Atlantis · 2e Étage B · Benalúa, Alicante · RE/MAX Inmomás & The Spain Connection"
    },
    "nl": {
        "file": "Dossier_Habitat_Atlantis_NL.pdf",
        "cover_pill": "TE KOOP · HABITAT ATLANTIS · BENALÚA, ALICANTE",
        "cover_t1": "Uw designappartement", "cover_t2": "in Habitat Atlantis",
        "cover_sub": "Appartement op de 2e verdieping (94 m² bruto) met 2 slaapkamers, 2 badkamers en 9,2 m² terras in een complex met dakzwembad en fitness.",
        "s1_v": "94,0 m²", "s1_l": "bruto · 64,5 m² netto",
        "s2_v": "2 slpk. · 2 badk.", "s2_l": "2e etage · 9,2 m² terras",
        "s3_v": "Dakzwembad", "s3_l": "7e etage · solarium & gym",
        "feat": "WONING V2.1 · TE KOOP",
        "loc_pill": "01 · HET COMPLEX & DE OMGEVING",
        "loc_t": "In het hart van Benalúa, Alicante",
        "loc_pts": [
            ("Centrum op loopafstand", "Tussen winkelstraat Maisonnave, Óscar Esplà en Plaza de los Luceros."),
            ("Dicht bij zee & haven", "Op enkele minuten van de jachthaven en Parque del Mar."),
            ("Snelle verbindingen", "Nabij het AVE-station, directe luchthavenroute en A-79, A-31, A-70 & AP-7."),
            ("Architectuur AIC EQUIP", "Modern complex met veel lichtinval en AENOR Duurzaam Gebouw-certificaat.")
        ],
        "com_pill": "02 · GEMEENSCHAPPELIJKE RUIMTES",
        "com_t": "Zwembad op het dak en privéfitness",
        "com_sub": "Geniet van het Mediterrane klimaat op de 7e verdieping: zwembad met onderwaterverlichting, zonneterras en compleet ingerichte fitnessruimte.",
        "com_tags": ["Zwembad op 7e etage", "Zonneterras met zeezicht", "Ingerichte fitness", "Garage klaar voor EV"],
        "int_pill": "03 · INTERIEUR & LICHT",
        "int_t": "Lichte leefruimtes voor optimaal wooncomfort",
        "int_sub": "Grote raampartijen, Floor Step laminaatvloer, Ape Group porseleinen tegels en sanitair van Porcelanosa-Noken.",
        "typ_pill": "04 · PLATTEGROND & INDELING",
        "typ_t": "Appartement V2.1 · Portal 1 · 2e Verdieping B",
        "typ_badge": "2 SLAAPKAMERS · 2 BADKAMERS",
        "typ_stats": [("Bruto opp.", "94,0 m²"), ("Netto binnen", "64,5 m²"), ("Overdekt terras", "9,2 m²"), ("Woonkamer/Keuken", "28,7 m²")],
        "typ_rooms_t": "INDELING PER RUIMTE",
        "typ_rooms": [
            ("Open woonkamer / keuken", "28,7 m² met toegang tot terras"),
            ("Hoofdslaapkamer (1)", "11,6 m²"),
            ("Tweede slaapkamer (2)", "10,3 m²"),
            ("Badkamers 1 & 2", "4,0 m² en 3,7 m²"),
            ("Hal + Gang", "1,8 m² + 4,0 m²")
        ],
        "typ_note": "Neem contact op voor de vraagprijs en bezichtiging · Habitat Atlantis.",
        "cal_pill": "05 · AFWERKING & ENERGIE",
        "cal_t": "Hoogwaardige afwerking en aerothermie",
        "cal_items": [
            ("SATE-gevel & Climalit", "Thermische/akoestische isolatie en elektrische rolluiken in de woonkamer."),
            ("Complete keuken", "Werkblad van compact kwarts, inductiekookplaat, afzuigkap, oven en magnetron."),
            ("Porcelanosa-Noken", "Badmeubel, Krion douchebak met Roca-wand en thermostaatkraan."),
            ("Aerothermie & zon", "Warm water via aerothermie, kanaalairco (units inbegrepen) en zonnepanelen.")
        ],
        "cal_img1": "Ingerichte keuken met kwarts werkblad",
        "cal_img2": "Porcelanosa-Noken hoofdbadkamer",
        "back_pill": "VRAAG PRIJS EN BEZICHTIGING AAN",
        "back_t": "Wilt u dit appartement bezichtigen?",
        "back_sub": "Neem direct contact op voor de vraagprijs, plattegrond of een privébezichtiging.",
        "footer": "Habitat Atlantis · 2e Etage B · Benalúa, Alicante · RE/MAX Inmomás & The Spain Connection"
    },
    "ru": {
        "file": "Dossier_Habitat_Atlantis_RU.pdf",
        "cover_pill": "В ПРОДАЖЕ · HABITAT ATLANTIS · БЕНАЛУА, АЛИКАНТЕ",
        "cover_t1": "Дизайнерская квартира", "cover_t2": "в Habitat Atlantis",
        "cover_sub": "Квартира на 2-м этаже (94 м² общая) с 2 спальнями, 2 ванными и террасой 9,2 м² в комплексе с бассейном на крыше и фитнес-залом.",
        "s1_v": "94,0 м²", "s1_l": "общая · 64,5 м² жилая",
        "s2_v": "2 сп. · 2 ван.", "s2_l": "2-й этаж · терраса 9,2 м²",
        "s3_v": "Бассейн 7 эт.", "s3_l": "солярий и фитнес-зал",
        "feat": "КВАРТИРА V2.1 · В ПРОДАЖЕ",
        "loc_pill": "01 · КОМПЛЕКС И ЛОКАЦИЯ",
        "loc_t": "В самом сердце Беналуа, Аликанте",
        "loc_pts": [
            ("Всё рядом пешком", "Между торговой улицей Майсоннаве, Оскар Эспла и площадью Лусерос."),
            ("Море и парки", "В нескольких минутах от яхтенного порта и парка дель Мар."),
            ("Транспортная доступность", "Рядом вокзал AVE, прямой выезд в аэропорт и на трассы A-79, A-31, A-70, AP-7."),
            ("Архитектура AIC EQUIP", "Современный дом с панорамным светом и сертификатом устойчивости AENOR.")
        ],
        "com_pill": "02 · ОБЩИЕ ЗОНЫ КОМПЛЕКСА",
        "com_t": "Бассейн на крыше и фитнес-зал",
        "com_sub": "Средиземноморский климат на уровне 7-го этажа: бассейн с подсветкой, озеленённый солярий и полностью оборудованный спортзал.",
        "com_tags": ["Бассейн на 7-м этаже", "Солярий с видом на море", "Оборудованный зал", "Гараж с подготовкой EV"],
        "int_pill": "03 · ИНТЕРЬЕР И СВЕТ",
        "int_t": "Продуманное пространство для жизни",
        "int_sub": "Панорамное остекление, ламинат Floor Step, керамогранит Ape Group в кухне и ванных, сантехника Porcelanosa-Noken.",
        "typ_pill": "04 · ПЛАНИРОВКА КВАРТИРЫ",
        "typ_t": "Квартира V2.1 · Подъезд 1 · 2-й этаж B",
        "typ_badge": "2 СПАЛЬНИ · 2 ВАННЫЕ",
        "typ_stats": [("Общая пл.", "94,0 м²"), ("Жилая пл.", "64,5 м²"), ("Терраса", "9,2 м²"), ("Гостиная/Кухня", "28,7 м²")],
        "typ_rooms_t": "ПЛОЩАДЬ ПОМЕЩЕНИЙ",
        "typ_rooms": [
            ("Гостиная-кухня", "28,7 м² с выходом на террасу"),
            ("Главная спальня (1)", "11,6 м²"),
            ("Вторая спальня (2)", "10,3 м²"),
            ("Ванные 1 и 2", "4,0 м² и 3,7 м²"),
            ("Прихожая + Коридор", "1,8 м² + 4,0 м²")
        ],
        "typ_note": "Уточняйте актуальную цену и время просмотра · Habitat Atlantis.",
        "cal_pill": "05 · ОТДЕЛКА И ЭНЕРГОЭФФЕКТИВНОСТЬ",
        "cal_t": "Премиальные материалы и аэротермия",
        "cal_items": [
            ("Фасад SATE и Climalit", "Тепло- и шумоизоляция с терморазрывом, электрожалюзи в гостиной."),
            ("Кухня под ключ", "Столешница из кварца, индукция, вытяжка, духовка и встроенная СВЧ."),
            ("Ванные Porcelanosa", "Тумба с раковиной, поддон Krion, перегородка Roca и термостат."),
            ("Аэротермия и солнце", "Горячая вода на аэротермии, канальный климат (блоки включены) и солнечные панели.")
        ],
        "cal_img1": "Кухня со столешницей из кварца",
        "cal_img2": "Главная ванная Porcelanosa-Noken",
        "back_pill": "ЗАПРОСИТЬ ЦЕНУ И ПРОСМОТР",
        "back_t": "Хотите посмотреть эту квартиру?",
        "back_sub": "Свяжитесь со мной напрямую для уточнения цены, получения плана или организации просмотра.",
        "footer": "Habitat Atlantis · 2-й этаж B · Беналуа, Аликанте · RE/MAX Inmomás & The Spain Connection"
    },
    "bg": {
        "file": "Dossier_Habitat_Atlantis_BG.pdf",
        "cover_pill": "ПРОДАВА СЕ · HABITAT ATLANTIS · БЕНАЛУА, АЛИКАНТЕ",
        "cover_t1": "Вашият модерен дом", "cover_t2": "в Habitat Atlantis",
        "cover_sub": "Апартамент на 2-ри етаж (94 м² обща площ) с 2 спални, 2 бани и тераса 9,2 м² в комплекс с басейн на покрива и фитнес.",
        "s1_v": "94,0 м²", "s1_l": "обща · 64,5 м² чиста",
        "s2_v": "2 сп. · 2 бани", "s2_l": "2-ри етаж · тераса 9,2 м²",
        "s3_v": "Басейн 7 ет.", "s3_l": "солариум и фитнес",
        "feat": "ИМОТ V2.1 · ПРОДАВА СЕ",
        "loc_pill": "01 · КОМПЛЕКСЪТ И СРЕДАТА",
        "loc_t": "В сърцето на Беналуа, Аликанте",
        "loc_pts": [
            ("Градски център пеша", "Между търговския булевард Майсонаве, Оскар Еспла и площад Лусерос."),
            ("Близо до морето", "На минути от яхтеното пристанище и Парк дел Мар."),
            ("Отлична свързаност", "До гара AVE, директна връзка с летището и магистрали A-79, A-31, A-70, AP-7."),
            ("Архитектура AIC EQUIP", "Модерна сграда с много светлина и сертификат за устойчивост AENOR.")
        ],
        "com_pill": "02 · ОБЩИ ЧАСТИ",
        "com_t": "Басейн на покрива и фитнес зала",
        "com_sub": "Насладете се на средиземноморския климат от 7-ия етаж: басейн с подводно осветление, озеленен солариум и оборудван фитнес.",
        "com_tags": ["Басейн на 7-и етаж", "Солариум с морска гледка", "Оборудван фитнес", "Гараж с подготовка за EV"],
        "int_pill": "03 · ИНТЕРИОР И СВЕТЛИНА",
        "int_t": "Светли пространства, създадени за комфорт",
        "int_sub": "Големи прозорци, ламиниран паркет Floor Step, гранитогрес Ape Group и санитария Porcelanosa-Noken.",
        "typ_pill": "04 · ПЛАН И РАЗПРЕДЕЛЕНИЕ",
        "typ_t": "Апартамент V2.1 · Вход 1 · 2-ри етаж B",
        "typ_badge": "2 СПАЛНИ · 2 БАНИ",
        "typ_stats": [("Обща площ", "94,0 м²"), ("Чиста площ", "64,5 м²"), ("Тераса", "9,2 м²"), ("Дневна/Кухня", "28,7 м²")],
        "typ_rooms_t": "ПЛОЩ ПО ПОМЕЩЕНИЯ",
        "typ_rooms": [
            ("Дневна с отворена кухня", "28,7 м² с излаз на тераса"),
            ("Главна спалня (1)", "11,6 м²"),
            ("Втора спалня (2)", "10,3 м²"),
            ("Бани 1 и 2", "4,0 м² и 3,7 м²"),
            ("Антре + Коридор", "1,8 м² + 4,0 м²")
        ],
        "typ_note": "Свържете се за цена и организиране на оглед · Habitat Atlantis.",
        "cal_pill": "05 · КАЧЕСТВО И ЕФЕКТИВНОСТ",
        "cal_t": "Висок клас довършителни работи",
        "cal_items": [
            ("Фасада SATE и Climalit", "Топло- и шумоизолация с термомост и моторизирани щори в хола."),
            ("Оборудвана кухня", "Плот от компактен кварц, индукция, аспиратор, фурна и микровълнова."),
            ("Бани Porcelanosa", "Шкаф с мивка, поддушово корито Krion, параван Roca и термостат."),
            ("Аеротермия и солар", "Топла вода с аеротермия, канална климатизация (включена) и соларни панели.")
        ],
        "cal_img1": "Оборудвана кухня с кварцов плот",
        "cal_img2": "Главна баня Porcelanosa-Noken",
        "back_pill": "ПОИСКАЙТЕ ЦЕНА И ОГЛЕД",
        "back_t": "Искате ли да разгледате този апартамент?",
        "back_sub": "Свържете се директно за цена, пълна документация или организиране на частен оглед.",
        "footer": "Habitat Atlantis · 2-ри етаж B · Беналуа, Аликанте · RE/MAX Inmomás & The Spain Connection"
    },
    "it": {
        "file": "Dossier_Habitat_Atlantis_IT.pdf",
        "cover_pill": "IN VENDITA · HABITAT ATLANTIS · BENALÚA, ALICANTE",
        "cover_t1": "La tua casa di design", "cover_t2": "a Habitat Atlantis",
        "cover_sub": "Appartamento al 2° piano (94 m² comm.) con 2 camere, 2 bagni e terrazza di 9,2 m² in residence privato con piscina panoramica e palestra.",
        "s1_v": "94,0 m²", "s1_l": "comm. · 64,5 m² utili",
        "s2_v": "2 cam. · 2 bagni", "s2_l": "2° piano · Terrazza 9,2 m²",
        "s3_v": "Piscina 7° p.", "s3_l": "solarium e palestra",
        "feat": "UNITÀ V2.1 · IN VENDITA",
        "loc_pill": "01 · IL RESIDENCE E LA ZONA",
        "loc_t": "Nel cuore di Benalúa, Alicante",
        "loc_pts": [
            ("Centro città a piedi", "Tra viale Maisonnave, Óscar Esplà e Plaza de los Luceros."),
            ("Vicino a mare e parchi", "A pochi minuti dal Porto Turistico e dal Parque del Mar."),
            ("Collegamenti rapidi", "Vicino alla stazione AVE, aeroporto diretto e autostrade A-79, A-31, A-70, AP-7."),
            ("Architettura AIC EQUIP", "Edificio moderno luminoso con certificazione sostenibile AENOR.")
        ],
        "com_pill": "02 · SPAZI COMUNI DEL RESIDENCE",
        "com_t": "Piscina panoramica e palestra privata",
        "com_sub": "Goditi il clima mediterraneo dal 7° piano: piscina con illuminazione subacquea, solarium verde e palestra completamente attrezzata.",
        "com_tags": ["Piscina al 7° piano", "Solarium vista mare", "Palestra attrezzata", "Garage predisposto EV"],
        "int_pill": "03 · INTERNI E LUCE",
        "int_t": "Spazi aperti pensati per il comfort",
        "int_sub": "Ampie vetrate, pavimento laminato Floor Step, gres porcellanato Ape Group in cucina e bagni, sanitari Porcelanosa-Noken.",
        "typ_pill": "04 · PLANIMETRIA E DISTRIBUZIONE",
        "typ_t": "Appartamento V2.1 · Scala 1 · 2° Piano B",
        "typ_badge": "2 CAMERE · 2 BAGNI",
        "typ_stats": [("Commerciali", "94,0 m²"), ("Utili interni", "64,5 m²"), ("Terrazza cop.", "9,2 m²"), ("Living / Cucina", "28,7 m²")],
        "typ_rooms_t": "DETTAGLIO AMBIENTI",
        "typ_rooms": [
            ("Soggiorno / Cucina a vista", "28,7 m² con uscita su terrazza"),
            ("Camera padronale (1)", "11,6 m²"),
            ("Seconda camera (2)", "10,3 m²"),
            ("Bagni 1 e 2", "4,0 m² e 3,7 m²"),
            ("Ingresso + Disimpegno", "1,8 m² + 4,0 m²")
        ],
        "typ_note": "Contattaci per prezzo aggiornato e visita privata · Habitat Atlantis.",
        "cal_pill": "05 · CAPITOLATO ED EFFICIENZA",
        "cal_t": "Finiture di pregio e aerotermia",
        "cal_items": [
            ("Facciata SATE & Climalit", "Isolamento termico/acustico a taglio termico e tapparelle motorizzate in salone."),
            ("Cucina attrezzata", "Top in quarzo compatto, induzione, cappa, forno e microonde integrato."),
            ("Bagni Porcelanosa-Noken", "Mobile con lavabo, piatto doccia Krion, box Roca e miscelatore termostatico."),
            ("Aerotermia & solare", "Acqua calda in aerotermia, clima canalizzato (macchine incluse) e pannelli solari.")
        ],
        "cal_img1": "Cucina attrezzata con top in quarzo",
        "cal_img2": "Bagno padronale Porcelanosa-Noken",
        "back_pill": "RICHIEDI PREZZO E VISITA PRIVATA",
        "back_t": "Ti piacerebbe visitare questo appartamento?",
        "back_sub": "Contattami direttamente per conoscere il prezzo, ricevere la planimetria o fissare una visita.",
        "footer": "Habitat Atlantis · 2° Piano B · Benalúa, Alicante · RE/MAX Inmomás & The Spain Connection"
    },
    "sv": {
        "file": "Dossier_Habitat_Atlantis_SV.pdf",
        "cover_pill": "TILL SALU · HABITAT ATLANTIS · BENALÚA, ALICANTE",
        "cover_t1": "Din designlägenhet", "cover_t2": "i Habitat Atlantis",
        "cover_sub": "Lägenhet på våning 2 (94 m² byggyta) med 2 sovrum, 2 badrum och 9,2 m² terrass i förening med takpool och gym.",
        "s1_v": "94,0 m²", "s1_l": "byggyta · 64,5 m² boyta",
        "s2_v": "2 sov. · 2 bad", "s2_l": "Våning 2 · Terrass 9,2 m²",
        "s3_v": "Takpool v.7", "s3_l": "solarium & gym",
        "feat": "LGH V2.1 · TILL SALU",
        "loc_pill": "01 · FÖRENINGEN & LÄGET",
        "loc_t": "I hjärtat av Benalúa, Alicante",
        "loc_pts": [
            ("Gångavstånd till allt", "Mellan shoppinggatan Maisonnave, Óscar Esplà och Plaza de los Luceros."),
            ("Nära hav & parker", "Bara minuter från småbåtshamnen och Parque del Mar."),
            ("Smidiga förbindelser", "Nära AVE-tågstation, direktväg till flygplatsen samt A-79, A-31, A-70, AP-7."),
            ("Arkitektur AIC EQUIP", "Modern fastighet med generöst ljusinsläpp och AENOR-certifiering.")
        ],
        "com_pill": "02 · GEMENSAMMA YTOR",
        "com_t": "Takpool och privat gym",
        "com_sub": "Njut av medelhavsklimatet från sjunde våningen: pool med undervattensbelysning, grönskande solterrass och fullt utrustat gym.",
        "com_tags": ["Pool på våning 7", "Solterrass med havsutsikt", "Utrustat gym", "Garage förberett för elbil"],
        "int_pill": "03 · INTERIÖR & LJUS",
        "int_t": "Öppna ytor skapade för trivsel",
        "int_sub": "Stora glaspartier, Floor Step laminatgolv, Ape Group klinker i kök och bad samt inredning från Porcelanosa-Noken.",
        "typ_pill": "04 · PLANRITNING & PLANLÖSNING",
        "typ_t": "Lägenhet V2.1 · Trapphus 1 · Våning 2 B",
        "typ_badge": "2 SOVRUM · 2 BADRUM",
        "typ_stats": [("Byggyta", "94,0 m²"), ("Boyta", "64,5 m²"), ("Täckt terrass", "9,2 m²"), ("Vardagsrum/Kök", "28,7 m²")],
        "typ_rooms_t": "RUMSFÖRDELNING",
        "typ_rooms": [
            ("Öppet vardagsrum / kök", "28,7 m² med utgång till terrass"),
            ("Master bedroom (1)", "11,6 m²"),
            ("Sovrum (2)", "10,3 m²"),
            ("Badrum 1 & 2", "4,0 m² och 3,7 m²"),
            ("Hall + Korridor", "1,8 m² + 4,0 m²")
        ],
        "typ_note": "Kontakta oss för pris och privat visning · Habitat Atlantis.",
        "cal_pill": "05 · MATERIALVAL & EFFEKTIVITET",
        "cal_t": "Hög standard och aerotermi",
        "cal_items": [
            ("SATE-fasad & Climalit", "Termisk och akustisk isolering samt motordriven persienn i vardagsrum."),
            ("Komplett kök", "Bänkskiva i kompakt kvarts, induktionshäll, fläkt, ugn och mikrovågsugn."),
            ("Porcelanosa-Noken", "Kommod, Krion duschkar med Roca-vägg och termostatblandare."),
            ("Aerotermi & solenergi", "Varmvatten via aerotermi, kanaliserad AC (enheter ingår) och solpaneler.")
        ],
        "cal_img1": "Komplett kök med kvartsbänkskiva",
        "cal_img2": "Master badrum Porcelanosa-Noken",
        "back_pill": "BEGÄR PRIS & PRIVAT VISNING",
        "back_t": "Vill du se den här lägenheten?",
        "back_sub": "Kontakta mig direkt för prisuppgift, fullständig planritning eller en privat visning.",
        "footer": "Habitat Atlantis · Våning 2 B · Benalúa, Alicante · RE/MAX Inmomás & The Spain Connection"
    }
}


def slide_cover(lang):
    u = UI[lang]
    im = Image.new("RGBA", (W, H), NAVY_D)
    bg = cover_img(os.path.join(IMGS, "img-017.png"), W, H)
    im.paste(bg, (0, 0))

    grad_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad_ov)
    for x in range(W):
        p = max(0.0, min(1.0, 1.0 - (x / (W * 0.95))))
        a = round(235 * (p ** 0.72) + 88)
        gd.line([(x, 0), (x, H)], fill=(14, 30, 50, min(244, a)))
    im = Image.alpha_composite(im, grad_ov)

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    cards = [
        (100, 725, 425, 895, u["s1_v"], u["s1_l"]),
        (450, 725, 795, 895, u["s2_v"], u["s2_l"]),
        (820, 725, 1140, 895, u["s3_v"], u["s3_l"]),
    ]
    for x0, y0, x1, y1, _, _ in cards:
        od.rounded_rectangle([x0, y0, x1, y1], radius=20, fill=(255, 255, 255, 28), outline=(255, 255, 255, 75), width=2)
    od.rounded_rectangle([1205, 115, 1820, 715], radius=26, fill=(255, 255, 255, 26), outline=(255, 255, 255, 85), width=2)
    im = Image.alpha_composite(im, ov)
    dr = ImageDraw.Draw(im)

    pill(dr, 100, 125, u["cover_pill"], bg=BLUE, size=17)
    dr.text((100, 210), u["cover_t1"], font=fnt(86, 800), fill=WHITE)
    dr.text((100, 310), u["cover_t2"], font=fnt(86, 800), fill=ORANGE)
    draw_wrapped(dr, 100, 448, u["cover_sub"], fnt(28, 450), SOFT, 1000, lh=1.42)

    for x0, y0, _, _, val, lbl in cards:
        dr.text((x0 + 26, y0 + 34), val, font=fnt(34, 800), fill=ORANGE)
        dr.text((x0 + 26, y0 + 92), lbl, font=fnt(19, 500), fill=WHITE)

    pill(dr, 1235, 145, u["feat"], bg=ORANGE, size=14)
    p1 = cover_img(os.path.join(IMGS, "img-025.png"), 555, 285, radius=18)
    p2 = cover_img(os.path.join(IMGS, "img-000.png"), 268, 200, radius=16)
    p3 = cover_img(os.path.join(IMGS, "img-016.png"), 268, 200, radius=16)
    im.paste(p1, (1235, 198), p1)
    im.paste(p2, (1235, 498), p2)
    im.paste(p3, (1522, 498), p3)

    dr.rounded_rectangle([1205, 745, 1820, 895], radius=22, fill=WHITE)
    remax = Image.open(os.path.join(REC, "remax-inmomas.png")).convert("RGBA")
    remax.thumbnail((220, 102), Image.LANCZOS)
    sc = Image.open(os.path.join(REC, "sc-logo.png")).convert("RGBA")
    sc.thumbnail((200, 102), Image.LANCZOS)
    im.paste(remax, (1255, 820 - remax.height // 2), remax)
    im.paste(sc, (1545, 820 - sc.height // 2), sc)
    return im.convert("RGB")


def slide_location(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)

    ph1 = cover_img(os.path.join(IMGS, "img-000.png"), 860, 520, radius=20)
    ph2 = cover_img(os.path.join(IMGS, "img-014.png"), 860, 360, radius=20)
    im.paste(ph1, (90, 72), ph1)
    im.paste(ph2, (90, 614), ph2)

    rx, rw = 990, 840
    dr.rounded_rectangle([rx, 72, rx + rw, 974], radius=22, fill=WHITE, outline=LINE, width=2)
    px = rx + 44
    pill(dr, px, 110, u["loc_pill"], bg=BLUE, size=15)
    y = draw_wrapped(dr, px, 165, u["loc_t"], fnt(46, 800), NAVY, rw - 88, lh=1.18) + 28
    for title, desc in u["loc_pts"]:
        dr.rounded_rectangle([px, y, rx + rw - 44, y + 132], radius=16, fill=(241, 246, 252))
        dr.rectangle([px, y + 18, px + 6, y + 114], fill=ORANGE)
        dr.text((px + 24, y + 18), title, font=fnt(24, 800), fill=NAVY)
        draw_wrapped(dr, px + 24, y + 54, desc, fnt(19, 480), SLATE, rw - 130, lh=1.35)
        y += 150

    footer(dr, 2, total, lang)
    return im


def slide_communal(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)
    pill(dr, 90, 68, u["com_pill"], bg=BLUE, size=16)
    dr.text((90, 120), u["com_t"], font=fnt(48, 800), fill=NAVY)
    draw_wrapped(dr, 90, 186, u["com_sub"], fnt(23, 450), SLATE, 1740, lh=1.38)

    p1 = cover_img(os.path.join(IMGS, "img-017.png"), 850, 560, radius=22)
    p2 = cover_img(os.path.join(IMGS, "img-018.png"), 850, 560, radius=22)
    im.paste(p1, (90, 290), p1)
    im.paste(p2, (980, 290), p2)

    tx = 90
    for tag in u["com_tags"]:
        pw = pill(dr, tx, 890, tag, bg=NAVY, size=16)
        tx += pw + 18

    footer(dr, 3, total, lang)
    return im


def slide_interiors(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)
    pill(dr, 90, 68, u["int_pill"], bg=BLUE, size=16)
    dr.text((90, 120), u["int_t"], font=fnt(48, 800), fill=NAVY)
    draw_wrapped(dr, 90, 186, u["int_sub"], fnt(23, 450), SLATE, 1740, lh=1.38)

    photos = [
        ("img-025.png", 90, 285, 855, 330),
        ("img-016.png", 975, 285, 855, 330),
        ("img-021.png", 90, 638, 560, 330),
        ("img-019.png", 680, 638, 560, 330),
        ("img-022.png", 1270, 638, 560, 330),
    ]
    for fn, x, y, w, h in photos:
        ph = cover_img(os.path.join(IMGS, fn), w, h, radius=18)
        im.paste(ph, (x, y), ph)

    footer(dr, 4, total, lang)
    return im


def slide_floorplan(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)

    # Left: Floor plan card (cropped cleanly from LBEN_ZHABVTACM_V2-1_VIX-1-X-P02-B_V.15.pdf)
    dr.rounded_rectangle([90, 72, 950, 974], radius=22, fill=WHITE, outline=LINE, width=2)
    plan = contain_img(PLANO, (760, 360, 1780, 2100), 800, 840, bg=WHITE)
    im.paste(plan, (120, 102))

    # Right: Apartment specs & room breakdown
    rx, rw = 990, 840
    dr.rounded_rectangle([rx, 72, rx + rw, 974], radius=22, fill=WHITE, outline=LINE, width=2)
    px = rx + 44
    pw = pill(dr, px, 106, u["typ_pill"], bg=BLUE, size=15)
    pill(dr, px + pw + 12, 106, u["typ_badge"], bg=(22, 163, 74), size=15)
    dr.text((px, 160), u["typ_t"], font=fnt(40, 800), fill=NAVY)

    # 2x2 stat boxes
    bw, bh = 366, 94
    for i, (k, v) in enumerate(u["typ_stats"]):
        bx = px + (i % 2) * (bw + 20)
        by = 236 + (i // 2) * (bh + 16)
        dr.rounded_rectangle([bx, by, bx + bw, by + bh], radius=14, fill=(241, 246, 252))
        dr.text((bx + 20, by + 14), k.upper(), font=fnt(14, 750), fill=BLUE)
        dr.text((bx + 20, by + 40), v, font=fnt(28, 800), fill=ORANGE if i == 0 else NAVY)

    # Room list
    ry = 474
    dr.line([(px, ry - 14), (rx + rw - 44, ry - 14)], fill=LINE, width=2)
    dr.text((px, ry), u["typ_rooms_t"], font=fnt(16, 800), fill=BLUE)
    ry += 40
    for rname, rval in u["typ_rooms"]:
        dr.rounded_rectangle([px, ry, rx + rw - 44, ry + 58], radius=12, fill=(248, 250, 252))
        dr.ellipse([px + 18, ry + 24, px + 26, ry + 32], fill=ORANGE)
        dr.text((px + 40, ry + 17), rname, font=fnt(20, 700), fill=NAVY)
        vw = dr.textlength(rval, font=fnt(19, 600))
        dr.text((rx + rw - 64 - vw, ry + 18), rval, font=fnt(19, 600), fill=SLATE)
        ry += 68

    dr.rounded_rectangle([px, 876, rx + rw - 44, 940], radius=14, fill=NAVY)
    dr.text((px + 24, 896), u["typ_note"], font=fnt(19, 600), fill=WHITE)

    footer(dr, 5, total, lang)
    return im


def slide_specs(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)
    pill(dr, 90, 68, u["cal_pill"], bg=BLUE, size=16)
    dr.text((90, 122), u["cal_t"], font=fnt(48, 800), fill=NAVY)

    # Left: 4 quality cards (2x2)
    cw, ch = 520, 355
    for i, (t, desc) in enumerate(u["cal_items"]):
        c, r = i % 2, i // 2
        x = 90 + c * (cw + 28)
        y = 216 + r * (ch + 28)
        dr.rounded_rectangle([x, y, x + cw, y + ch], radius=20, fill=WHITE, outline=LINE, width=2)
        dr.rectangle([x, y, x + cw, y + 8], fill=ORANGE if i % 2 else BLUE)
        dr.text((x + 30, y + 34), t, font=fnt(26, 800), fill=NAVY)
        dr.line([(x + 30, y + 82), (x + cw - 30, y + 82)], fill=LINE, width=2)
        draw_wrapped(dr, x + 30, y + 106, desc, fnt(21, 480), SLATE, cw - 60, lh=1.42)

    # Right: 2 rich visual photo cards (Kitchen + Bathroom)
    px, pw = 1190, 640
    for idx, (img_fn, cap) in enumerate([("img-021.png", u["cal_img1"]), ("img-022.png", u["cal_img2"])]):
        py = 216 + idx * 383
        ph = cover_img(os.path.join(IMGS, img_fn), pw, 355, radius=20)
        im.paste(ph, (px, py), ph)
        # dark caption pill at bottom of photo
        ov = Image.new("RGBA", (pw, 66), (14, 30, 50, 210))
        mask = Image.new("L", (pw, 66), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, -20, pw, 66], radius=20, fill=255)
        im.paste(ov, (px, py + 355 - 66), mask)
        dr.text((px + 24, py + 355 - 46), cap, font=fnt(20, 700), fill=WHITE)

    footer(dr, 6, total, lang)
    return im


def slide_back(lang, total):
    u = UI[lang]
    im = Image.new("RGBA", (W, H), NAVY)
    bg = cover_img(os.path.join(IMGS, "img-017.png"), W, H)
    im.paste(bg, (0, 0))
    ov = Image.new("RGBA", (W, H), (14, 30, 50, 212))
    im = Image.alpha_composite(im, ov)
    dr = ImageDraw.Draw(im)

    pw_fn = fnt(17, 750)
    pw_w = round(dr.textlength(u["back_pill"].upper(), font=pw_fn) + 34)
    pill(dr, round((W - pw_w) / 2), 120, u["back_pill"], bg=ORANGE, size=17)

    tw = dr.textlength(u["back_t"], font=fnt(48, 800))
    dr.text(((W - tw) / 2, 192), u["back_t"], font=fnt(48, 800), fill=WHITE)

    sw = dr.textlength(u["back_sub"], font=fnt(23, 450))
    dr.text(((W - sw) / 2, 272), u["back_sub"], font=fnt(23, 450), fill=SOFT)

    dr.rounded_rectangle([430, 574, 1490, 766], radius=26, fill=WHITE)
    dr.text((480, 628), "RE/MAX Inmomás · The Spain Connection", font=fnt(30, 800), fill=NAVY)
    dr.text((480, 680), "www.remaxinmomas.com  ·  Habitat Atlantis Alicante", font=fnt(22, 500), fill=BLUE)

    dr.text((90, H - 52), u["footer"], font=fnt(18, 500), fill=SOFT)
    pstr = f"{total:02d} / {total:02d}"
    pw = dr.textlength(pstr, font=fnt(18, 700))
    dr.text((W - 90 - pw, H - 52), pstr, font=fnt(18, 700), fill=WHITE)
    return im.convert("RGB")


def build_pdf(lang):
    total = 7
    pages = [
        slide_cover(lang),
        slide_location(lang, total),
        slide_communal(lang, total),
        slide_interiors(lang, total),
        slide_floorplan(lang, total),
        slide_specs(lang, total),
        slide_back(lang, total),
    ]
    out_path = os.path.join(PDF_DIR, UI[lang]["file"])
    os.makedirs(PDF_DIR, exist_ok=True)
    pages[0].save(out_path, "PDF", resolution=144.0, save_all=True, append_images=pages[1:])
    print(f"✅ {out_path} ({len(pages)} págs, {os.path.getsize(out_path)//1024} KB)")


if __name__ == "__main__":
    for code in UI:
        build_pdf(code)
