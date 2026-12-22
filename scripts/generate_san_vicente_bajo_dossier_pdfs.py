"""
Genera los dosieres personalizables del bajo con terrazas y bodega en San Vicente del Raspeig (Alicante)
en 8 idiomas (ES, EN, FR, NL, RU, BG, IT, SV) en formato 16:9 (960x540 pt)
con estética moderna & elegante de The Spain Connection, sin datos identificativos
y con hipervínculo clicable al enlace de referido de Vicente.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Videos Spain Connection"))
import motor  # noqa: E402

W, H = 1920, 1080
IMGS = os.path.join(ROOT, "Bajo G Carreters", "Fotos_Spain_Connection_BajoG_Carreters")
REC = os.path.join(ROOT, "Presentación Spain Connection", "_recursos", "img")
PDF_DIR = os.path.join(ROOT, "pdfs")
GEORGIA = "/System/Library/Fonts/Supplemental/Georgia.ttf"
GEORGIA_B = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"

VICENTE_REF_URL = "https://thespainconnection.com/referral?ref=LOC-ALCOCEL-3UJ0"

# The Spain Connection — Modern Editorial Luxury Palette
NAVY = (18, 38, 63)           # Deep Mediterranean Navy (#12263F)
NAVY_D = (11, 24, 41)         # Deepest Obsidian Navy (#0B1829)
SC_BLUE = (6, 114, 197)       # Spain Connection Deep Blue (#0672C5)
SC_WAVE = (10, 137, 246)      # Spain Connection Bright Wave (#0A89F6)
SC_ORANGE = (254, 137, 51)    # Spain Connection Sun Orange (#FE8933)
GOLD = (196, 158, 96)         # Warm Champagne Gold (#C49E60)
SLATE = (75, 90, 112)         # Corporate Slate (#4B5A70)
LIGHT_BG = (247, 248, 250)    # Crisp Alabaster (#F7F8FA)
WARM_CARD = (242, 245, 250)   # Soft Ice Card (#F2F5FA)
LINE = (222, 230, 240)        # Subtle Hairline Border (#DEE6F0)
WHITE = (255, 255, 255)
SOFT = (238, 243, 249, 235)


def fnt(size, w=400):
    return motor.font(size, w)


_serif_cache = {}


def serif(size):
    use_bold = size >= 44
    key = (size, use_bold)
    if key not in _serif_cache:
        path = GEORGIA_B if use_bold else GEORGIA
        _serif_cache[key] = ImageFont.truetype(path, size)
    return _serif_cache[key]


def img_path(name):
    return os.path.join(IMGS, name)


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


def contain_crop_img(path, crop_box, tw, th, bg=WHITE):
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


def draw_wrapped(draw, x, y, text, font, fill, maxw, lh=1.40):
    lines = wrap_text(draw, text, font, maxw)
    step = round(font.size * lh)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += step
    return y


def pill(draw, x, y, text, bg=SC_BLUE, fg=WHITE, size=15):
    fn = fnt(size, 750)
    tw = draw.textlength(text.upper(), font=fn)
    pw = round(tw + 34)
    ph = round(size + 18)
    draw.rounded_rectangle([x, y, x + pw, y + ph], radius=ph // 2, fill=bg)
    draw.text((x + 17, y + 8), text.upper(), font=fn, fill=fg)
    return pw


def header_kicker(draw, x, y, text, accent=SC_ORANGE, fg=SC_BLUE):
    draw.rectangle([x, y + 7, x + 36, y + 10], fill=accent)
    draw.text((x + 48, y), text.upper(), font=fnt(15, 750), fill=fg)


def paste_logos(im, x_right, y_top, max_w=132, max_h=44, gap=22):
    remax = Image.open(os.path.join(REC, "remax-inmomas.png")).convert("RGBA")
    remax.thumbnail((max_w, max_h), Image.LANCZOS)
    sc = Image.open(os.path.join(REC, "sc-logo.png")).convert("RGBA")
    sc.thumbnail((max_w, max_h), Image.LANCZOS)
    im.paste(remax, (x_right - remax.width - sc.width - gap, y_top), remax)
    im.paste(sc, (x_right - sc.width, y_top), sc)


def footer(draw, im, page_num, total_pages, lang):
    draw.line([(90, H - 64), (W - 90, H - 64)], fill=LINE, width=2)
    draw.text((90, H - 46), UI[lang]["footer"], font=fnt(17, 500), fill=SLATE)
    pstr = f"{page_num:02d} / {total_pages:02d}"
    pw = draw.textlength(pstr, font=fnt(17, 750))
    draw.text((W - 90 - pw, H - 46), pstr, font=fnt(17, 750), fill=NAVY)
    if 2 <= page_num < total_pages:
        paste_logos(im, W - 90, 60, max_w=132, max_h=44, gap=22)


# ==============================================================================
# 8-LANGUAGE LOCALIZATION DICTIONARY (BLIND / NO IDENTIFYING DETAILS)
# ==============================================================================
UI = {
    "es": {
        "file": "Dossier_Bajo_Jardin_San_Vicente_ES.pdf",
        "footer": "Residencia Privada · San Vicente del Raspeig (Alicante) · RE/MAX Inmomás & The Spain Connection",
        "cover_pill": "SELECCIÓN EXCLUSIVA · SAN VICENTE DEL RASPEIG, ALICANTE",
        "cover_t1": "Tu jardín privado",
        "cover_t2": "junto a la piscina",
        "cover_sub": "Planta baja a estrenar (223,93 m² útiles totales) con 3 dormitorios, 2 baños, dos terrazas privadas de 121 m², bodega conectada de 40,85 m² y garaje.",
        "s1_v": "223,93 m²", "s1_l": "superficie útil total",
        "s2_v": "121,34 m²", "s2_l": "2 terrazas · acceso piscina",
        "s3_v": "480.000 €", "s3_l": "3 dorm. · bodega · garaje",
        "feat": "OBRA TERMINADA · A ESTRENAR",

        "p2_kicker": "01 · LA PROPIEDAD Y SU ENTORNO",
        "p2_title": "Amplitud de chalet con la comodidad de un residencial privado",
        "p2_badge": "480.000 € · EN VENTA",
        "p2_desc": "Ubicada en una tranquila zona residencial del norte de San Vicente del Raspeig, a solo 10 minutos del centro de Alicante. Obra terminada y lista para estrenar.",
        "p2_pts": [
            ("Vivienda de 102,59 m² útiles", "Salón-comedor con cocina abierta preparada para isla, 3 dormitorios y 2 baños completos."),
            ("Conexión total con el exterior", "Dos terrazas privadas (aprox. 94 m² y 27 m²) con puerta directa a la zona de piscina."),
            ("Bodega privada de 40,85 m²", "Conectada por escalera interior y con acceso directo desde la plaza de garaje."),
            ("Entorno residencial consolidado", "Urbanización cerrada con piscina, jardines, pérgola, zona infantil y todos los servicios cerca."),
        ],

        "p3_kicker": "02 · VIDA EXTERIOR Y PISCINA",
        "p3_title": "121 m² de terrazas privadas y salida directa a la piscina",
        "p3_sub": "Un espacio exterior poco habitual en planta baja: dos orientaciones, comedor al aire libre, zona de estar y acceso propio al jardín comunitario.",
        "p3_cards": [
            ("TERRAZA PRINCIPAL · ~94 M²", "Comedor exterior, zona chill-out, punto de agua, enchufes adicionales y puerta privada hacia la piscina."),
            ("SEGUNDA TERRAZA · ~27 M²", "Zona de lavado independiente y posibilidad de cerramiento según estatutos de la comunidad."),
            ("URBANIZACIÓN PRIVADA", "Recinto cerrado con piscina de adultos e infantil, pradera de césped, pérgola y área de juegos."),
        ],

        "p4_kicker": "03 · BODEGA PRIVADA Y GARAJE",
        "p4_title": "Una bodega conectada de 40,85 m² que multiplica tu hogar",
        "p4_sub": "Solo dos viviendas en todo el residencial cuentan con este espacio adicional conectado directamente con la casa y el garaje.",
        "p4_dark_tag": "VERSATILIDAD EXCLUSIVA",
        "p4_dark_t": "Despacho, gimnasio, sala de cine o suite de invitados",
        "p4_dark_pts": [
            "Escalera interior privada que comunica directamente con la planta principal.",
            "Preinstalación de aire acondicionado y puerta corredera ya incorporadas.",
            "Plaza de garaje subterránea incluida justo junto a la bodega: entra en casa sin salir a la calle.",
            "Ascensor comunitario con acceso directo a la planta de sótano.",
        ],

        "p5_kicker": "04 · PLANO Y SUPERFICIES",
        "p5_title": "Distribución equilibrada en dos niveles conectados",
        "p5_tbl_title": "SUPERFICIES ÚTILES",
        "p5_rows": [
            ("Vivienda (planta baja)", "102,59 m²"),
            ("Terrazas privadas (2)", "121,34 m²"),
            ("Bodega conectada (sótano)", "40,85 m²"),
            ("Superficie útil total", "223,93 m²"),
            ("Dormitorios / Baños", "3 / 2"),
            ("Garaje subterráneo", "1 plaza incluida"),
        ],
        "p5_dist_title": "DISTRIBUCIÓN CLAVE",
        "p5_dist": [
            "Salón-comedor diáfano con cocina abierta para isla",
            "3 dormitorios luminosos y 2 baños completos",
            "Escalera interior directa hacia la bodega de 40,85 m²",
            "Salida privada desde la terraza a la piscina comunitaria",
        ],
        "p5_note": "Plano orientativo sin escala. Imágenes ilustrativas de la promoción.",

        "p6_kicker": "05 · MEJORAS Y CALIDADES INCLUIDAS",
        "p6_title": "Más de 13.800 € en mejoras personalizadas incluidas",
        "p6_sub": "La vivienda incorpora acabados superiores añadidos sobre la memoria original para ofrecer mayor confort y durabilidad.",
        "p6_items": [
            ("01 · Pavimento continuo", "Suelo porcelánico imitación madera en toda la vivienda."),
            ("02 · Duchas de gran formato", "Platos de ducha de 150 y 160 cm en lugar de bañera."),
            ("03 · Detalles en baños", "Hornacinas integradas en los dos cuartos de baño."),
            ("04 · Carpintería interior", "Puerta corredera acristalada en el salón-comedor."),
            ("05 · Acceso a piscina", "Puerta privada directa desde la terraza principal."),
            ("06 · Exterior equipado", "Punto de agua y tomas eléctricas extra en terraza."),
            ("07 · Lavadero independiente", "Zona de lavado habilitada en la segunda terraza."),
            ("08 · Bodega y cierre", "A/A preinstalado en bodega y opción de cerrar terrazas."),
        ],

        "back_pill": "AGENDA UNA VISITA PRIVADA",
        "back_title": "¿Te gustaría conocer esta vivienda?",
        "back_sub": "Solicita dossier técnico, disponibilidad o concierta una visita presencial o por videollamada.",
    },

    "en": {
        "file": "Dossier_Bajo_Jardin_San_Vicente_EN.pdf",
        "footer": "Private Residence · San Vicente del Raspeig (Alicante) · RE/MAX Inmomás & The Spain Connection",
        "cover_pill": "EXCLUSIVE SELECTION · SAN VICENTE DEL RASPEIG, ALICANTE",
        "cover_t1": "Your private garden",
        "cover_t2": "right by the pool",
        "cover_sub": "Brand-new ground-floor residence (223.93 m² total usable area) with 3 bedrooms, 2 bathrooms, 121 m² of private terraces, a 40.85 m² connected basement and garage.",
        "s1_v": "223.93 m²", "s1_l": "total usable area",
        "s2_v": "121.34 m²", "s2_l": "2 terraces · pool access",
        "s3_v": "€480,000", "s3_l": "3 beds · basement · garage",
        "feat": "COMPLETED · READY TO MOVE IN",

        "p2_kicker": "01 · THE PROPERTY & LOCATION",
        "p2_title": "Villa-like space with the ease of a gated community",
        "p2_badge": "€480,000 · FOR SALE",
        "p2_desc": "Set in a quiet residential area in northern San Vicente del Raspeig, just 10 minutes from Alicante city centre. Newly completed and ready to move into.",
        "p2_pts": [
            ("102.59 m² usable living space", "Open-plan living-dining room with kitchen ready for an island, 3 bedrooms and 2 full bathrooms."),
            ("Seamless indoor-outdoor flow", "Two private terraces (approx. 94 m² and 27 m²) with a private gate straight to the pool."),
            ("40.85 m² private basement", "Connected via an interior staircase and with direct access from your underground parking space."),
            ("Established residential setting", "Gated complex with pool, landscaped gardens, pergola, children's area and all amenities nearby."),
        ],

        "p3_kicker": "02 · OUTDOOR LIVING & POOL ACCESS",
        "p3_title": "121 m² of private terraces with direct access to the pool",
        "p3_sub": "Rare ground-floor outdoor living: dual-aspect terraces, alfresco dining, lounge area and your own private gate to the communal gardens.",
        "p3_cards": [
            ("MAIN TERRACE · ~94 M²", "Outdoor dining & chill-out space, water point, extra power outlets and private gate to the pool."),
            ("SECOND TERRACE · ~27 M²", "Separate laundry area and community bylaws allowing the terraces to be enclosed."),
            ("GATED COMMUNITY", "Private complex featuring adults' and children's pools, lawns, pergola and play area."),
        ],

        "p4_kicker": "03 · PRIVATE BASEMENT & GARAGE",
        "p4_title": "A 40.85 m² connected basement that expands your lifestyle",
        "p4_sub": "Only two homes in the entire development feature this private lower-level space linked directly to both the home and garage.",
        "p4_dark_tag": "RARE VERSATILITY",
        "p4_dark_t": "Home office, private gym, cinema room or guest suite",
        "p4_dark_pts": [
            "Private interior staircase connecting directly to the main ground-floor level.",
            "Pre-installed air conditioning and sliding door already fitted.",
            "Underground parking space included right beside the basement: step straight into your home.",
            "Community lift serving the underground garage level.",
        ],

        "p5_kicker": "04 · FLOOR PLAN & AREAS",
        "p5_title": "Balanced layout across two connected levels",
        "p5_tbl_title": "USABLE AREAS",
        "p5_rows": [
            ("Main residence (ground floor)", "102.59 m²"),
            ("Private terraces (2)", "121.34 m²"),
            ("Connected basement", "40.85 m²"),
            ("Total usable area", "223.93 m²"),
            ("Bedrooms / Bathrooms", "3 / 2"),
            ("Underground parking", "1 space included"),
        ],
        "p5_dist_title": "KEY LAYOUT",
        "p5_dist": [
            "Open-plan living-dining & kitchen prepared for an island",
            "3 bright bedrooms and 2 full walk-in shower bathrooms",
            "Direct interior staircase to the 40.85 m² basement room",
            "Private gate from main terrace to the community pool",
        ],
        "p5_note": "Illustrative floor plan, not to scale. Images are for illustration purposes.",

        "p6_kicker": "05 · BESPOKE UPGRADES INCLUDED",
        "p6_title": "Over €13,800 in custom upgrades already included",
        "p6_sub": "Superior finishes added beyond standard developer specifications for enhanced comfort, style and everyday practicality.",
        "p6_items": [
            ("01 · Continuous flooring", "Wood-effect porcelain tiles throughout the entire home."),
            ("02 · Walk-in showers", "150 cm and 160 cm walk-in showers replacing bathtubs."),
            ("03 · Bathroom niches", "Built-in recessed shower niches in both bathrooms."),
            ("04 · Interior glazing", "Glazed sliding door in the main living-dining room."),
            ("05 · Direct pool gate", "Private gate from the terrace straight to the pool area."),
            ("06 · Equipped terrace", "Water point and extra electrical sockets outdoors."),
            ("07 · Laundry area", "Dedicated independent laundry zone on Terrace 2."),
            ("08 · Basement & glazing", "AC pre-installation in basement + option to enclose terraces."),
        ],

        "back_pill": "BOOK A PRIVATE VIEWING",
        "back_title": "Would you like to visit this home?",
        "back_sub": "Request full technical details, availability, or schedule an in-person or video-call viewing.",
    },

    "fr": {
        "file": "Dossier_Bajo_Jardin_San_Vicente_FR.pdf",
        "footer": "Résidence Privée · San Vicente del Raspeig (Alicante) · RE/MAX Inmomás & The Spain Connection",
        "cover_pill": "SÉLECTION EXCLUSIVE · SAN VICENTE DEL RASPEIG, ALICANTE",
        "cover_t1": "Votre jardin privé",
        "cover_t2": "au bord de la piscine",
        "cover_sub": "Rez-de-chaussée neuf (223,93 m² utiles au total) avec 3 chambres, 2 salles de bains, 121 m² de terrasses privées, sous-sol relié de 40,85 m² et garage.",
        "s1_v": "223,93 m²", "s1_l": "surface utile totale",
        "s2_v": "121,34 m²", "s2_l": "2 terrasses · accès piscine",
        "s3_v": "480 000 €", "s3_l": "3 ch. · sous-sol · garage",
        "feat": "ACHEVÉ · PRÊT À EMMÉNAGER",

        "p2_kicker": "01 · LA PROPRIÉTÉ ET SON CADRE",
        "p2_title": "Les volumes d'une villa dans une résidence sécurisée",
        "p2_badge": "480 000 € · À VENDRE",
        "p2_desc": "Situé dans un quartier résidentiel calme au nord de San Vicente del Raspeig, à 10 minutes du centre d'Alicante. Construction achevée, prêt à vivre.",
        "p2_pts": [
            ("102,59 m² habitables utiles", "Séjour-salle à manger avec cuisine ouverte prévue pour îlot, 3 chambres et 2 salles de bains."),
            ("Vie dedans-dehors fluide", "Deux terrasses privées (env. 94 m² et 27 m²) avec portillon privé vers la piscine."),
            ("Sous-sol privé de 40,85 m²", "Relié par escalier intérieur avec accès direct depuis votre place de parking."),
            ("Cadre résidentiel complet", "Résidence fermée avec piscine, jardins, pergola, aire de jeux et services à proximité."),
        ],

        "p3_kicker": "02 · EXTÉRIEURS ET PISCINE",
        "p3_title": "121 m² de terrasses privées et accès direct à la piscine",
        "p3_sub": "Un espace extérieur rare en rez-de-chaussée : double exposition, salle à manger d'été, salon lounge et accès direct aux jardins.",
        "p3_cards": [
            ("TERRASSE PRINCIPALE · ~94 M²", "Espace repas et détente, point d'eau, prises supplémentaires et porte privée vers la piscine."),
            ("DEUXIÈME TERRASSE · ~27 M²", "Buanderie indépendante et possibilité de fermer les terrasses selon le règlement."),
            ("RÉSIDENCE PRIVÉE", "Domaine fermé avec piscines adultes et enfants, pelouses, pergola et aire de jeux."),
        ],

        "p4_kicker": "03 · SOUS-SOL PRIVÉ ET GARAGE",
        "p4_title": "Un espace relié de 40,85 m² qui agrandit votre maison",
        "p4_sub": "Seuls deux logements de toute la résidence disposent de ce niveau inférieur relié directement à la maison et au garage.",
        "p4_dark_tag": "POLYVALENCE RARE",
        "p4_dark_t": "Bureau, salle de sport, home-cinéma ou suite d'invités",
        "p4_dark_pts": [
            "Escalier intérieur privé reliant directement le rez-de-chaussée principal.",
            "Pré-installation de climatisation et porte coulissante déjà installées.",
            "Place de parking souterraine incluse juste à côté : entrez chez vous sans sortir.",
            "Ascenseur desservant directement le niveau du sous-sol.",
        ],

        "p5_kicker": "04 · PLAN ET SURFACES",
        "p5_title": "Distribution équilibrée sur deux niveaux reliés",
        "p5_tbl_title": "SURFACES UTILES",
        "p5_rows": [
            ("Logement (rez-de-chaussée)", "102,59 m²"),
            ("Terrasses privées (2)", "121,34 m²"),
            ("Sous-sol relié", "40,85 m²"),
            ("Surface utile totale", "223,93 m²"),
            ("Chambres / Salles de bains", "3 / 2"),
            ("Parking souterrain", "1 place incluse"),
        ],
        "p5_dist_title": "POINTS CLÉS DU PLAN",
        "p5_dist": [
            "Séjour lumineux avec cuisine ouverte prévue pour îlot",
            "3 chambres et 2 salles de bains avec douches à l'italienne",
            "Escalier intérieur direct vers l'espace de 40,85 m²",
            "Portillon privé de la terrasse vers la piscine commune",
        ],
        "p5_note": "Plan indicatif sans échelle. Images d'illustration du programme.",

        "p6_kicker": "05 · AMÉLIORATIONS INCLUSES",
        "p6_title": "Plus de 13 800 € d'options sur mesure déjà incluses",
        "p6_sub": "Des finitions supérieures ajoutées au cahier des charges initial pour un confort et une durabilité accrus.",
        "p6_items": [
            ("01 · Sol continu", "Grès cérame imitation bois dans toute la maison."),
            ("02 · Grandes douches", "Receveurs extra-plats de 150 et 160 cm."),
            ("03 · Niches intégrées", "Niches murales dans les deux salles de bains."),
            ("04 · Porte vitrée", "Porte coulissante vitrée dans le séjour."),
            ("05 · Accès piscine", "Portillon privé direct depuis la grande terrasse."),
            ("06 · Terrasse équipée", "Point d'eau et prises électriques extérieures."),
            ("07 · Buanderie", "Zone buanderie dédiée sur la seconde terrasse."),
            ("08 · Sous-sol & fermeture", "Pré-clim au sous-sol et fermeture de terrasse autorisée."),
        ],

        "back_pill": "PLANIFIER UNE VISITE PRIVÉE",
        "back_title": "Souhaitez-vous visiter ce bien ?",
        "back_sub": "Demandez le dossier complet ou organisez une visite sur place ou par appel vidéo.",
    },

    "nl": {
        "file": "Dossier_Bajo_Jardin_San_Vicente_NL.pdf",
        "footer": "Privéresidentie · San Vicente del Raspeig (Alicante) · RE/MAX Inmomás & The Spain Connection",
        "cover_pill": "EXCLUSIEVE SELECTIE · SAN VICENTE DEL RASPEIG, ALICANTE",
        "cover_t1": "Uw eigen privétuin",
        "cover_t2": "direct aan het zwembad",
        "cover_sub": "Gloednieuwe gelijkvloerse woning (223,93 m² totaal bruikbaar) met 3 slaapkamers, 2 badkamers, 121 m² privéterras, verbonden kelderruimte van 40,85 m² en garage.",
        "s1_v": "223,93 m²", "s1_l": "totale bruikbare oppervlakte",
        "s2_v": "121,34 m²", "s2_l": "2 terrassen · zwembadtoegang",
        "s3_v": "€ 480.000", "s3_l": "3 slpk. · kelder · garage",
        "feat": "OPGELEVERD · INSTAPKLAAR",

        "p2_kicker": "01 · DE WONING & OMGEVING",
        "p2_title": "De ruimte van een villa met het gemak van een afgesloten complex",
        "p2_badge": "€ 480.000 · TE KOOP",
        "p2_desc": "Gelegen in een rustige woonwijk ten noorden van San Vicente del Raspeig, op slechts 10 minuten van Alicante-centrum. Volledig afgewerkt en instapklaar.",
        "p2_pts": [
            ("102,59 m² woonoppervlakte", "Open woon-eetkamer met keuken voor kookeiland, 3 slaapkamers en 2 badkamers."),
            ("Naadloos binnen-buitenleven", "Twee privéterrassen (ca. 94 m² en 27 m²) met eigen poort naar het zwembad."),
            ("Privékelder van 40,85 m²", "Verbonden via een binnentrap met directe toegang vanaf de ondergrondse parkeerplaats."),
            ("Complete woonomgeving", "Afgesloten complex met zwembad, tuinen, pergola, speeltuin en alle voorzieningen nabij."),
        ],

        "p3_kicker": "02 · BUITENLEVEN & ZWEMBAD",
        "p3_title": "121 m² aan privéterrassen met directe toegang tot het zwembad",
        "p3_sub": "Zeldzame buitenruimte op de begane grond: dubbele oriëntatie, eethoek buiten, loungezone en eigen toegang tot de tuin.",
        "p3_cards": [
            ("HOOFDTERRAS · ~94 M²", "Buiteneethoek, loungezone, waterpunt, extra stopcontacten en privépoort naar het zwembad."),
            ("TWEEDE TERRAS · ~27 M²", "Apporte wasruimte en mogelijkheid om terrassen af te sluiten volgens de statuten."),
            ("AFGESLOTEN RESIDENTIE", "Privécomplex met zwembaden, gazons, pergola en kinderspeelplaats."),
        ],

        "p4_kicker": "03 · PRIVÉKELDER & GARAGE",
        "p4_title": "Een verbonden benedenverdieping van 40,85 m²",
        "p4_sub": "Slechts twee woningen in het hele complex beschikken over deze extra ruimte die direct verbonden is met huis en garage.",
        "p4_dark_tag": "UNIEKE VEELZIJDIGHEID",
        "p4_dark_t": "Thuiskantoor, fitnessruimte, bioscoop of gastenverblijf",
        "p4_dark_pts": [
            "Privé binnentrap die rechtstreeks naar de woonverdieping leidt.",
            "Voorbereiding voor airconditioning en schuifdeur reeds aanwezig.",
            "Ondergrondse parkeerplaats direct naast de kelder inbegrepen: binnendoor naar huis.",
            "Lift aanwezig met directe toegang tot het kelderniveau.",
        ],

        "p5_kicker": "04 · PLATTEGROND & OPPERVLAKTEN",
        "p5_title": "Evenwichtige indeling over twee verbonden niveaus",
        "p5_tbl_title": "BRUIKBARE OPPERVLAKTEN",
        "p5_rows": [
            ("Woning (begane grond)", "102,59 m²"),
            ("Privéterrassen (2)", "121,34 m²"),
            ("Verbonden kelderruimte", "40,85 m²"),
            ("Totaal bruikbaar", "223,93 m²"),
            ("Slaapkamers / Badkamers", "3 / 2"),
            ("Ondergrondse garage", "1 plaats inbegrepen"),
        ],
        "p5_dist_title": "INDELING",
        "p5_dist": [
            "Open woon-eetkamer met keuken voorbereid voor kookeiland",
            "3 lichte slaapkamers en 2 badkamers met inloopdouche",
            "Rechtstreekse binnentrap naar de kelder van 40,85 m²",
            "Privépoort vanaf het hoofdterras naar het zwembad",
        ],
        "p5_note": "Indicatieve plattegrond, niet op schaal. Afbeeldingen dienen ter illustratie.",

        "p6_kicker": "05 · INBEGREPEN UPGRADES",
        "p6_title": "Ruim € 13.800 aan maatwerkupgrades inbegrepen",
        "p6_sub": "Hoogwaardige extra afwerkingen bovenop de standaard oplevering voor maximaal wooncomfort.",
        "p6_items": [
            ("01 · Doorlopende vloer", "Houtlook porseleinen vloertegels door de hele woning."),
            ("02 · Ruime inloopdouches", "Douchebakken van 150 en 160 cm i.p.v. ligbad."),
            ("03 · Badkamernissen", "Ingebouwde nissen in beide badkamers."),
            ("04 · Glazen schuifdeur", "Stijlvolle glazen schuifdeur in de woonkamer."),
            ("05 · Zwembadpoort", "Eigen directe toegang vanaf het terras naar het zwembad."),
            ("06 · Voorzien terras", "Waterpunt en extra stopcontacten buiten."),
            ("07 · Aparte wasruimte", "Praktische waszone op het tweede terras."),
            ("08 · Kelder & afsluiting", "Airco-voorbereiding in kelder + terrasafsluiting toegestaan."),
        ],

        "back_pill": "PLAN EEN PRIVÉBEZICHTIGING",
        "back_title": "Wilt u deze woning bezichtigen?",
        "back_sub": "Vraag meer informatie aan of plan een bezichtiging ter plaatse of via videogesprek.",
    },

    "ru": {
        "file": "Dossier_Bajo_Jardin_San_Vicente_RU.pdf",
        "footer": "Частная резиденция · Сан-Висенте-дель-Распеч (Аликанте) · RE/MAX Inmomás & The Spain Connection",
        "cover_pill": "ЭКСКЛЮЗИВНОЕ ПРЕДЛОЖЕНИЕ · САН-ВИСЕНТЕ, АЛИКАНТЕ",
        "cover_t1": "Ваш частный сад",
        "cover_t2": "рядом с бассейном",
        "cover_sub": "Новая квартира на первом этаже (223,93 м² полезной площади): 3 спальни, 2 ванные, две террасы 121 м², цокольный зал 40,85 м² и гараж.",
        "s1_v": "223,93 м²", "s1_l": "общая полезная площадь",
        "s2_v": "121,34 м²", "s2_l": "2 террасы · выход к бассейну",
        "s3_v": "480 000 €", "s3_l": "3 спальни · зал · гараж",
        "feat": "ДОМ СДАН · ГОТОВ К ЗАСЕЛЕНИЮ",

        "p2_kicker": "01 · ОБЪЕКТ И ЛОКАЦИЯ",
        "p2_title": "Простор виллы и комфорт закрытого жилого комплекса",
        "p2_badge": "480 000 € · ПРОДАЖА",
        "p2_desc": "Расположена в спокойном жилом районе на севере Сан-Висенте-дель-Распеч, всего в 10 минутах от центра Аликанте. Дом сдан и готов к проживанию.",
        "p2_pts": [
            ("102,59 м² жилой площади", "Гостиная-столовая с открытой кухней под остров, 3 спальни и 2 ванные комнаты."),
            ("Две приватные террасы", "Около 94 м² и 27 м² с собственной калиткой прямо к зоне бассейна."),
            ("Приватный цоколь 40,85 м²", "Соединён внутренней лестницей и имеет прямой вход из подземного паркинга."),
            ("Закрытая территория", "Бассейн, зелёные зоны, пергола, детская площадка и вся инфраструктура рядом."),
        ],

        "p3_kicker": "02 · ТЕРРАСЫ И БАССЕЙН",
        "p3_title": "121 м² частных террас и прямой выход к бассейну",
        "p3_sub": "Редкий формат для квартиры: летняя столовая, лаунж-зона, две стороны света и собственный выход к общему саду.",
        "p3_cards": [
            ("ГЛАВНАЯ ТЕРРАСА · ~94 М²", "Обеденная и лаунж-зона, вывод воды, дополнительные розетки и калитка к бассейну."),
            ("ВТОРАЯ ТЕРРАСА · ~27 М²", "Отдельная постирочная зона и разрешение устава на остекление террас."),
            ("ЗАКРЫТЫЙ КОМПЛЕКС", "Взрослый и детский бассейны, газоны, пергола и игровая зона."),
        ],

        "p4_kicker": "03 · ЦОКОЛЬНЫЙ ЗАЛ И ГАРАЖ",
        "p4_title": "Приватный зал 40,85 м², расширяющий пространство дома",
        "p4_sub": "Лишь две квартиры во всём комплексе имеют подобный уровень, напрямую соединённый с жильём и паркингом.",
        "p4_dark_tag": "УНИКАЛЬНАЯ ПЛАНИРОВКА",
        "p4_dark_t": "Кабинет, тренажёрный зал, кинозал или гостевая зона",
        "p4_dark_pts": [
            "Внутренняя лестница напрямую соединяет цоколь с основным этажом.",
            "Предустановка кондиционера и раздвижная дверь уже выполнены.",
            "Подземное парковочное место рядом со входом в цоколь включено в стоимость.",
            "Лифт спускается непосредственно на уровень подземного гаража.",
        ],

        "p5_kicker": "04 · ПЛАНИРОВКА И ПЛОЩАДИ",
        "p5_title": "Продуманная планировка на двух связанных уровнях",
        "p5_tbl_title": "ПОЛЕЗНАЯ ПЛОЩАДЬ",
        "p5_rows": [
            ("Жилая часть (1-й этаж)", "102,59 м²"),
            ("Частные террасы (2)", "121,34 м²"),
            ("Цокольный зал", "40,85 м²"),
            ("Общая полезная площадь", "223,93 м²"),
            ("Спальни / Ванные", "3 / 2"),
            ("Подземный паркинг", "1 место включено"),
        ],
        "p5_dist_title": "ОСНОВНЫЕ ЗОНЫ",
        "p5_dist": [
            "Гостиная с кухней открытого плана под остров",
            "3 светлые спальни и 2 ванные с просторным душем",
            "Прямая внутренняя лестница в цоколь 40,85 м²",
            "Собственный выход с террасы к бассейну комплекса",
        ],
        "p5_note": "Ориентировочный план без масштаба. Изображения носят ознакомительный характер.",

        "p6_kicker": "05 · ВКЛЮЧЁННЫЕ УЛУЧШЕНИЯ",
        "p6_title": "Индивидуальные улучшения на сумму более 13 800 €",
        "p6_sub": "Повышенный уровень отделки сверх базовой комплектации для максимального комфорта.",
        "p6_items": [
            ("01 · Единый пол", "Керамогранит под дерево во всей квартире."),
            ("02 · Просторный душ", "Душевые зоны 150 и 160 см вместо ванны."),
            ("03 · Ниши в ванных", "Встроенные ниши в обеих ванных комнатах."),
            ("04 · Стеклянная дверь", "Раздвижная стеклянная дверь в гостиной."),
            ("05 · Выход к бассейну", "Частная калитка с основной террасы."),
            ("06 · Вода и электрика", "Вывод воды и розетки на террасе."),
            ("07 · Постирочная", "Отдельная зона стирки на второй террасе."),
            ("08 · Цоколь и остекление", "Трасса под кондиционер и право остеклить террасы."),
        ],

        "back_pill": "ЗАПИСАТЬСЯ НА ПРОСМОТР",
        "back_title": "Хотите познакомиться с этим домом?",
        "back_sub": "Запросите подробную информацию или организуйте личный либо онлайн-просмотр.",
    },

    "bg": {
        "file": "Dossier_Bajo_Jardin_San_Vicente_BG.pdf",
        "footer": "Частна резиденция · Сан Висенте дел Распейг (Аликанте) · RE/MAX Inmomás & The Spain Connection",
        "cover_pill": "ЕКСКЛУЗИВЕН ИЗБОР · САН ВИСЕНТЕ ДЕЛ РАСПЕЙГ, АЛИКАНТЕ",
        "cover_t1": "Вашата частна градина",
        "cover_t2": "до самия басейн",
        "cover_sub": "Нов партерен имот (223,93 м² обща полезна площ) с 3 спални, 2 бани, две тераси от 121 м², свързано сутеренно ниво 40,85 м² и гараж.",
        "s1_v": "223,93 м²", "s1_l": "обща полезна площ",
        "s2_v": "121,34 м²", "s2_l": "2 тераси · достъп до басейн",
        "s3_v": "480 000 €", "s3_l": "3 спални · сутерен · гараж",
        "feat": "ЗАВЪРШЕНО · ГОТОВО ЗА ЖИВЕЕНЕ",

        "p2_kicker": "01 · ИМОТЪТ И СРЕДАТА",
        "p2_title": "Простор на къща с удобството на затворен комплекс",
        "p2_badge": "480 000 € · ЗА ПРОДАЖБА",
        "p2_desc": "Разположен в тих жилищен район в северната част на Сан Висенте дел Распейг, само на 10 минути от центъра на Аликанте. Напълно завършен.",
        "p2_pts": [
            ("102,59 м² жилищна площ", "Дневна с отворена кухня за остров, 3 спални и 2 напълно оборудвани бани."),
            ("Директна връзка с двора", "Две частни тераси (ок. 94 м² и 27 м²) със собствена врата към басейна."),
            ("Частно сутеренно ниво 40,85 м²", "Свързано с вътрешно стълбище и директен достъп от подземния гараж."),
            ("Затворен жилищен комплекс", "Басейн, озеленени градини, пергола, детска площадка и всички удобства наблизо."),
        ],

        "p3_kicker": "02 · ВЪНШЕН ЖИВОТ И БАСЕЙН",
        "p3_title": "121 м² частни тераси с директен излаз към басейна",
        "p3_sub": "Рядко срещано външно пространство на партер: двойно изложение, трапезария на открито, зона за отдих и собствен достъп.",
        "p3_cards": [
            ("ОСНОВНА ТЕРАСА · ~94 М²", "Външна трапезария и релакс зона, точка за вода, контакти и врата към басейна."),
            ("ВТОРА ТЕРАСА · ~27 М²", "Самостоятелна перална зона и възможност за остъкляване според правилника."),
            ("ЗАТВОРЕН КОМПЛЕКС", "Басейни за възрастни и деца, тревни площи, пергола и детски кът."),
        ],

        "p4_kicker": "03 · ЧАСТЕН СУТЕРЕН И ГАРАЖ",
        "p4_title": "Свързано ниво от 40,85 м², което разширява дома ви",
        "p4_sub": "Само два имота в целия комплекс разполагат с това допълнително пространство с директна връзка към дома и гаража.",
        "p4_dark_tag": "ИЗКЛЮЧИТЕЛНА ГЪВКАВОСТ",
        "p4_dark_t": "Офис, фитнес, кино зала или стая за гости",
        "p4_dark_pts": [
            "Вътрешно стълбище, свързващо директно с основния етаж.",
            "Предварителна инсталация за климатик и плъзгаща врата.",
            "Включено подземно паркомясто точно до сутерена: влизате директно у дома.",
            "Асансьор в сградата с достъп до подземното ниво.",
        ],

        "p5_kicker": "04 · РАЗПРЕДЕЛЕНИЕ И ПЛОЩИ",
        "p5_title": "Балансирано разпределение на две свързани нива",
        "p5_tbl_title": "ПОЛЕЗНИ ПЛОЩИ",
        "p5_rows": [
            ("Жилищна част (партер)", "102,59 м²"),
            ("Частни тераси (2)", "121,34 м²"),
            ("Свързан сутерен", "40,85 м²"),
            ("Обща полезна площ", "223,93 м²"),
            ("Спални / Бани", "3 / 2"),
            ("Подземен гараж", "1 място включено"),
        ],
        "p5_dist_title": "ОСНОВНИ ПОМЕЩЕНИЯ",
        "p5_dist": [
            "Дневна с отворена кухня, подготвена за остров",
            "3 светли спални и 2 бани с големи душ кабини",
            "Вътрешно стълбище към сутерена от 40,85 м²",
            "Собствен излаз от терасата към общия басейн",
        ],
        "p5_note": "Ориентировъчен план без мащаб. Изображенията са илюстративни.",

        "p6_kicker": "05 · ВКЛЮЧЕНИ ПОДОБРЕНИЯ",
        "p6_title": "Над 13 800 € персонализирани подобрения в цената",
        "p6_sub": "Допълнителни висококачествени довършителни работи за по-голям комфорт и практичност.",
        "p6_items": [
            ("01 · Подова настилка", "Гранитогрес тип дърво в целия апартамент."),
            ("02 · Големи душове", "Душ корита 150 и 160 см вместо вана."),
            ("03 · Ниши в баните", "Вградени ниши и в двете бани."),
            ("04 · Стъклена врата", "Плъзгаща стъклена врата в дневната."),
            ("05 · Връзка с басейна", "Частна врата от основната тераса."),
            ("06 · Външни изводи", "Точка за вода и контакти на терасата."),
            ("07 · Перално помещение", "Отделна зона за пране на втората тераса."),
            ("08 · Сутерен и затваряне", "Подготовка за климатик и право на остъкляване."),
        ],

        "back_pill": "ЗАПАЗЕТЕ ЧАСТЕН ОГЛЕД",
        "back_title": "Бихте ли искали да видите този имот?",
        "back_sub": "Поискайте техническо досие или насрочете оглед на място или чрез видеоразговор.",
    },

    "it": {
        "file": "Dossier_Bajo_Jardin_San_Vicente_IT.pdf",
        "footer": "Residenza Privata · San Vicente del Raspeig (Alicante) · RE/MAX Inmomás & The Spain Connection",
        "cover_pill": "SELEZIONE ESCLUSIVA · SAN VICENTE DEL RASPEIG, ALICANTE",
        "cover_t1": "Il tuo giardino privato",
        "cover_t2": "a bordo piscina",
        "cover_sub": "Piano terra di nuova costruzione (223,93 m² utili totali) con 3 camere, 2 bagni, due terrazze private di 121 m², taverna collegata di 40,85 m² e garage.",
        "s1_v": "223,93 m²", "s1_l": "superficie utile totale",
        "s2_v": "121,34 m²", "s2_l": "2 terrazze · accesso piscina",
        "s3_v": "480.000 €", "s3_l": "3 camere · taverna · garage",
        "feat": "ULTIMATO · PRONTO DA ABITARE",

        "p2_kicker": "01 · LA PROPRIETÀ E IL CONTESTO",
        "p2_title": "Gli spazi di una villa con il comfort di un residence privato",
        "p2_badge": "480.000 € · IN VENDITA",
        "p2_desc": "Situato in una tranquilla zona residenziale a nord di San Vicente del Raspeig, a soli 10 minuti dal centro di Alicante. Ultimato e pronto per essere abitato.",
        "p2_pts": [
            ("102,59 m² abitabili utili", "Soggiorno-pranzo con cucina a vista predisposta per isola, 3 camere e 2 bagni completi."),
            ("Continuità interno-esterno", "Due terrazze private (circa 94 m² e 27 m²) con cancelletto privato verso la piscina."),
            ("Taverna privata di 40,85 m²", "Collegata tramite scala interna con accesso diretto dal posto auto coperto."),
            ("Contesto residenziale curato", "Complesso recintato con piscina, giardini, pergola, area giochi e tutti i servizi vicini."),
        ],

        "p3_kicker": "02 · VITA ALL'APERTO E PISCINA",
        "p3_title": "121 m² di terrazze private con accesso diretto alla piscina",
        "p3_sub": "Uno spazio esterno raro al piano terra: doppia esposizione, zona pranzo all'aperto, area lounge e accesso privato al giardino.",
        "p3_cards": [
            ("TERRAZZA PRINCIPALE · ~94 M²", "Zona pranzo e relax, punto acqua, prese extra e cancelletto privato verso la piscina."),
            ("SECONDA TERRAZZA · ~27 M²", "Zona lavanderia indipendente e possibilità di chiusura secondo il regolamento condominiale."),
            ("RESIDENCE PRIVATO", "Complesso chiuso con piscina adulti e bambini, prato, pergola e area giochi."),
        ],

        "p4_kicker": "03 · TAVERNA PRIVATA E GARAGE",
        "p4_title": "Un ambiente collegato di 40,85 m² che amplifica la casa",
        "p4_sub": "Solo due unità in tutto il complesso dispongono di questo livello inferiore collegato direttamente all'abitazione e al garage.",
        "p4_dark_tag": "VERSATILITÀ UNICA",
        "p4_dark_t": "Studio privato, palestra, sala cinema o suite per ospiti",
        "p4_dark_pts": [
            "Scala interna privata che collega direttamente al piano principale.",
            "Predisposizione aria condizionata e porta scorrevole già installate.",
            "Posto auto sotterraneo incluso proprio accanto alla taverna: entri in casa al coperto.",
            "Ascensore condominiale con sbarco diretto al piano interrato.",
        ],

        "p5_kicker": "04 · PLANIMETRIA E SUPERFICI",
        "p5_title": "Distribuzione equilibrata su due livelli collegati",
        "p5_tbl_title": "SUPERFICI UTILI",
        "p5_rows": [
            ("Abitazione (piano terra)", "102,59 m²"),
            ("Terrazze private (2)", "121,34 m²"),
            ("Taverna collegata (interrato)", "40,85 m²"),
            ("Superficie utile totale", "223,93 m²"),
            ("Camere / Bagni", "3 / 2"),
            ("Garage sotterraneo", "1 posto incluso"),
        ],
        "p5_dist_title": "DISTRIBUZIONE CHIAVE",
        "p5_dist": [
            "Zona giorno open-space con cucina predisposta per isola",
            "3 camere luminose e 2 bagni con ampie docce walk-in",
            "Scala interna diretta verso la taverna di 40,85 m²",
            "Accesso privato dalla terrazza alla piscina comune",
        ],
        "p5_note": "Planimetria indicativa fuori scala. Immagini illustrative del complesso.",

        "p6_kicker": "05 · MIGLIORIE INCLUSE",
        "p6_title": "Oltre 13.800 € di finiture extra già incluse nel prezzo",
        "p6_sub": "Dotazioni superiori aggiunte al capitolato originale per garantire comfort, eleganza e funzionalità.",
        "p6_items": [
            ("01 · Pavimento continuo", "Gres porcellanato effetto legno in tutta la casa."),
            ("02 · Ampie docce", "Piatti doccia da 150 e 160 cm al posto della vasca."),
            ("03 · Nicchie nei bagni", "Nicchie integrate in entrambi i bagni."),
            ("04 · Porta vetrata", "Porta scorrevole vetrata nella zona giorno."),
            ("05 · Accesso piscina", "Cancelletto privato dalla terrazza principale."),
            ("06 · Terrazza attrezzata", "Punto acqua e prese elettriche esterne."),
            ("07 · Lavanderia", "Area lavanderia dedicata sulla seconda terrazza."),
            ("08 · Taverna e chiusura", "Predisposizione A/C e facoltà di chiudere le terrazze."),
        ],

        "back_pill": "PRENOTA UNA VISITA PRIVATA",
        "back_title": "Desideri visitare questa proprietà?",
        "back_sub": "Richiedi la scheda completa o fissa una visita in presenza oppure in videochiamata.",
    },

    "sv": {
        "file": "Dossier_Bajo_Jardin_San_Vicente_SV.pdf",
        "footer": "Privat Residens · San Vicente del Raspeig (Alicante) · RE/MAX Inmomás & The Spain Connection",
        "cover_pill": "EXKLUSIVT URVAL · SAN VICENTE DEL RASPEIG, ALICANTE",
        "cover_t1": "Din privata trädgård",
        "cover_t2": "intill poolen",
        "cover_sub": "Nyproducerad markplansbostad (223,93 m² total bruksarea) med 3 sovrum, 2 badrum, 121 m² privata terrasser, anslutet källarplan på 40,85 m² och garage.",
        "s1_v": "223,93 m²", "s1_l": "total bruksarea",
        "s2_v": "121,34 m²", "s2_l": "2 terrasser · poolutgång",
        "s3_v": "480 000 €", "s3_l": "3 sovrum · källare · garage",
        "feat": "FÄRDIGSTÄLLD · INFLYTTNINGSKLAR",

        "p2_kicker": "01 · BOSTADEN & OMRÅDET",
        "p2_title": "Villakänsla med bekvämligheten i ett privat bostadsområde",
        "p2_badge": "480 000 € · TILL SALU",
        "p2_desc": "Belägen i ett lugnt bostadsområde i norra San Vicente del Raspeig, bara 10 minuter från centrala Alicante. Helt färdigställd och inflyttningsklar.",
        "p2_pts": [
            ("102,59 m² boyta", "Öppet vardagsrum och kök förberett för köksö, 3 sovrum och 2 helkaklade badrum."),
            ("Sömlöst inne- och uteliv", "Två privata terrasser (ca 94 m² och 27 m²) med egen grind direkt till poolområdet."),
            ("Privat källarplan på 40,85 m²", "Anslutet via intern trappa och med direkt ingång från garageplatsen."),
            ("Inhägnat bostadsområde", "Gemensam pool, grönområden, pergola, lekplats och all service i närheten."),
        ],

        "p3_kicker": "02 · UTELIV & POOL",
        "p3_title": "121 m² privata terrasser med direkt utgång till poolen",
        "p3_sub": "Ovanligt generösa uteplatser i markplan: dubbla väderstreck, matplats utomhus, loungeyta och egen grind till trädgården.",
        "p3_cards": [
            ("HUVUDTERRASS · ~94 M²", "Utematplats, loungeyta, vattenutkastare, extra eluttag och privat grind till poolen."),
            ("ANDRA TERRASSEN · ~27 M²", "Separat tvättdel samt möjlighet att glasa in terrasserna enligt föreningens stadgar."),
            ("PRIVAT ANLÄGGNING", "Inhägnat område med pool för vuxna och barn, gräsmattor, pergola och lekplats."),
        ],

        "p4_kicker": "03 · PRIVAT KÄLLARE & GARAGE",
        "p4_title": "Ett anslutet våningsplan på 40,85 m² som fördubblar möjligheterna",
        "p4_sub": "Endast två bostäder i hela projektet har detta extra utrymme direkt kopplat till både bostad och garage.",
        "p4_dark_tag": "SÄLLSYNT FLEXIBILITET",
        "p4_dark_t": "Hemmakontor, privat gym, biorum eller gästsvit",
        "p4_dark_pts": [
            "Privat intern trappa som leder direkt upp till bostadens huvudplan.",
            "Förinstallation för AC och skjutdörr redan på plats.",
            "Underjordisk garageplats ingår precis intill: gå rakt in i bostaden.",
            "Hiss i fastigheten ner till garageplanet.",
        ],

        "p5_kicker": "04 · PLANLÖSNING & YTOR",
        "p5_title": "Välbalanserad planlösning i två sammanlänkade plan",
        "p5_tbl_title": "BRUKSAREOR",
        "p5_rows": [
            ("Bostad (markplan)", "102,59 m²"),
            ("Privata terrasser (2)", "121,34 m²"),
            ("Ansluten källare", "40,85 m²"),
            ("Total bruksarea", "223,93 m²"),
            ("Sovrum / Badrum", "3 / 2"),
            ("Underjordiskt garage", "1 plats ingår"),
        ],
        "p5_dist_title": "PLANLÖSNING I KORTHET",
        "p5_dist": [
            "Öppet vardagsrum med kök förberett för köksö",
            "3 ljusa sovrum och 2 badrum med rymliga duschar",
            "Direkt intern trappa ner till källaren på 40,85 m²",
            "Egen grind från terrassen till den gemensamma poolen",
        ],
        "p5_note": "Illustrativ planritning utan skala. Bilder är vägledande.",

        "p6_kicker": "05 · INKLUDERADE TILLVAL",
        "p6_title": "Över 13 800 € i skräddarsydda tillval ingår",
        "p6_sub": "Uppgraderade materialval utöver grundstandarden för högre komfort och hållbarhet.",
        "p6_items": [
            ("01 · Enhetligt golv", "Träliknande granitkeramik i hela bostaden."),
            ("02 · Stora duschar", "Duschutrymmen på 150 och 160 cm istället för badkar."),
            ("03 · Badrumsnischer", "Inbyggda duschnischer i båda badrummen."),
            ("04 · Glasad skjutdörr", "Elegant glasad skjutdörr i vardagsrummet."),
            ("05 · Poolgrind", "Privat utgång direkt från huvudterrassen."),
            ("06 · Utrustad terrass", "Vattenutkastare och extra eluttag utomhus."),
            ("07 · Tvättavdelning", "Separat tvättyta på den andra terrassen."),
            ("08 · Källare & inglasning", "AC-förberedd källare och tillåtelse att glasa in."),
        ],

        "back_pill": "BOKA EN PRIVAT VISNING",
        "back_title": "Vill du se denna bostad?",
        "back_sub": "Begär fullständig dokumentation eller boka en visning på plats eller via videosamtal.",
    },
}


# ==============================================================================
# SLIDE BUILDERS (7 SLIDES, 16:9 1920x1080)
# ==============================================================================
def slide_cover(lang):
    u = UI[lang]
    im = cover_img(img_path("02_terraza_planta_baja_vistas_piscina.jpg"), W, H)

    # Rich Mediterranean Navy left-to-right editorial gradient
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for x in range(W):
        if x < 980:
            a = 232
        elif x < 1450:
            t = (x - 980) / 470
            a = round(232 * (1 - t) + 115 * t)
        else:
            a = 115
        gd.line([(x, 0), (x, H)], fill=(11, 24, 41, a))
    im = Image.alpha_composite(im, grad)

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    # 3 glassmorphic KPI cards
    cards = [
        (100, 725, 415, 895, u["s1_v"], u["s1_l"]),
        (438, 725, 775, 895, u["s2_v"], u["s2_l"]),
        (798, 725, 1145, 895, u["s3_v"], u["s3_l"]),
    ]
    for x0, y0, x1, y1, _, _ in cards:
        od.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=(18, 38, 63, 200), outline=(254, 137, 51, 145), width=2)

    # Right showcase glass frame
    od.rounded_rectangle([1205, 115, 1820, 715], radius=14, fill=(18, 38, 63, 188), outline=(196, 158, 96, 155), width=2)
    im = Image.alpha_composite(im, ov)
    dr = ImageDraw.Draw(im)

    # Top-left accent bar + kicker
    dr.rectangle([100, 145, 148, 149], fill=SC_ORANGE)
    dr.text((166, 134), u["cover_pill"].upper(), font=fnt(15, 750), fill=SC_ORANGE)

    # Two-tone Serif Headline
    dr.text((100, 200), u["cover_t1"], font=serif(86), fill=WHITE)
    dr.text((100, 305), u["cover_t2"], font=serif(86), fill=SC_ORANGE)
    draw_wrapped(dr, 100, 450, u["cover_sub"], fnt(25, 420), SOFT, 1010, lh=1.45)

    for x0, y0, _, _, val, lbl in cards:
        dr.text((x0 + 26, y0 + 34), val, font=serif(35), fill=SC_ORANGE)
        dr.text((x0 + 26, y0 + 96), lbl, font=fnt(18, 450), fill=WHITE)

    # Right 3-photo collage
    pill(dr, 1235, 145, u["feat"], bg=SC_ORANGE, fg=NAVY_D, size=14)
    p1 = cover_img(img_path("03_terraza_planta_baja_comedor_exterior.jpg"), 555, 285, radius=8)
    p2 = cover_img(img_path("04_terraza_cubierta_salida_salon.jpg"), 268, 200, radius=8)
    p3 = cover_img(img_path("01_fachada_residencial.jpg"), 268, 200, radius=8)
    im.paste(p1, (1235, 198), p1)
    im.paste(p2, (1235, 498), p2)
    im.paste(p3, (1522, 498), p3)

    # White partner badge bottom-right
    dr.rounded_rectangle([1205, 738, 1820, 902], radius=14, fill=WHITE)
    remax = Image.open(os.path.join(REC, "remax-inmomas.png")).convert("RGBA")
    remax.thumbnail((250, 114), Image.LANCZOS)
    sc = Image.open(os.path.join(REC, "sc-logo.png")).convert("RGBA")
    sc.thumbnail((235, 114), Image.LANCZOS)
    im.paste(remax, (1245, 820 - remax.height // 2), remax)
    im.paste(sc, (1545, 820 - sc.height // 2), sc)
    return im.convert("RGB")


def slide_overview(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)

    header_kicker(dr, 90, 68, u["p2_kicker"])
    draw_wrapped(dr, 90, 108, u["p2_title"], serif(44), NAVY, 1280, lh=1.18)

    # Left hero image card
    ph = cover_img(img_path("03_terraza_planta_baja_comedor_exterior.jpg"), 840, 705, radius=14)
    im.paste(ph, (90, 245), ph)
    pill(dr, 122, 276, u["p2_badge"], bg=NAVY, fg=WHITE, size=15)

    # Right narrative + 4 editorial cards
    rx, rw = 975, 855
    y_after = draw_wrapped(dr, rx, 245, u["p2_desc"], fnt(23, 450), SLATE, rw, lh=1.45)

    cy = max(y_after + 28, 365)
    ch = 132
    for i, (ttl, body) in enumerate(u["p2_pts"]):
        y = cy + i * (ch + 16)
        dr.rounded_rectangle([rx, y, rx + rw, y + ch], radius=12, fill=WHITE, outline=LINE, width=2)
        dr.rounded_rectangle([rx, y, rx + 8, y + ch], radius=4, fill=SC_ORANGE if i % 2 == 0 else SC_BLUE)
        dr.text((rx + 30, y + 20), ttl, font=fnt(22, 800), fill=NAVY)
        draw_wrapped(dr, rx + 30, y + 56, body, fnt(18, 440), SLATE, rw - 54, lh=1.35)

    footer(dr, im, 2, total, lang)
    return im


def slide_outdoor(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)

    header_kicker(dr, 90, 68, u["p3_kicker"])
    dr.text((90, 108), u["p3_title"], font=serif(44), fill=NAVY)
    draw_wrapped(dr, 90, 174, u["p3_sub"], fnt(21, 440), SLATE, 1340, lh=1.4)

    # Top row: 2 crisp large photos + 1 pool aerial
    p1 = cover_img(img_path("02_terraza_planta_baja_vistas_piscina.jpg"), 690, 440, radius=12)
    p2 = cover_img(img_path("04_terraza_cubierta_salida_salon.jpg"), 510, 440, radius=12)
    p3 = cover_img(img_path("05_zona_piscina_comunitaria.jpg"), 500, 440, radius=12)
    im.paste(p1, (90, 252), p1)
    im.paste(p2, (802, 252), p2)
    im.paste(p3, (1330, 252), p3)

    # Bottom row: 3 editorial feature cards
    cw, ch = 560, 232
    gap = 30
    for i, (tag, body) in enumerate(u["p3_cards"]):
        x = 90 + i * (cw + gap)
        y = 720
        is_dark = (i == 0)
        bg = NAVY if is_dark else WHITE
        bd = SC_ORANGE if is_dark else LINE
        dr.rounded_rectangle([x, y, x + cw, y + ch], radius=12, fill=bg, outline=bd, width=2)
        pill(dr, x + 26, y + 26, tag, bg=SC_ORANGE if is_dark else WARM_CARD, fg=NAVY_D if is_dark else SC_BLUE, size=13)
        draw_wrapped(dr, x + 26, y + 84, body, fnt(20, 450), SOFT if is_dark else SLATE, cw - 52, lh=1.42)

    footer(dr, im, 3, total, lang)
    return im


def slide_basement(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)

    header_kicker(dr, 90, 68, u["p4_kicker"])
    dr.text((90, 108), u["p4_title"], font=serif(44), fill=NAVY)
    draw_wrapped(dr, 90, 174, u["p4_sub"], fnt(21, 440), SLATE, 1340, lh=1.4)

    # Left: architectural facade photos stacked
    p1 = cover_img(img_path("01_fachada_residencial.jpg"), 840, 405, radius=12)
    p2 = cover_img(img_path("06_fachada_calle.jpg"), 840, 265, radius=12)
    im.paste(p1, (90, 255), p1)
    im.paste(p2, (90, 682), p2)

    # Right: deep navy luxury card
    rx, ry, rw, rh = 970, 255, 860, 692
    dr.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=14, fill=NAVY, outline=GOLD, width=2)

    pill(dr, rx + 46, ry + 44, u["p4_dark_tag"], bg=SC_ORANGE, fg=NAVY_D, size=14)
    y_t = draw_wrapped(dr, rx + 46, ry + 104, u["p4_dark_t"], serif(40), WHITE, rw - 92, lh=1.22)
    dr.line([(rx + 46, y_t + 20), (rx + 180, y_t + 20)], fill=SC_ORANGE, width=3)

    py = y_t + 54
    for pt in u["p4_dark_pts"]:
        dr.ellipse([rx + 46, py + 9, rx + 58, py + 21], fill=SC_ORANGE)
        py = draw_wrapped(dr, rx + 76, py, pt, fnt(22, 460), SOFT, rw - 122, lh=1.42) + 24

    footer(dr, im, 4, total, lang)
    return im


def slide_floorplan(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)

    header_kicker(dr, 90, 68, u["p5_kicker"])
    dr.text((90, 108), u["p5_title"], font=serif(44), fill=NAVY)

    # Left: cleanly cropped architectural floorplan (NO Terral Carreters / NO Garaje nº 9 / NO REMAX footer)
    dr.rounded_rectangle([90, 200, 1070, 968], radius=14, fill=WHITE, outline=LINE, width=2)
    plan = contain_crop_img(img_path("07_plano_vivienda.jpg"), (20, 175, 1600, 1660), 940, 728, bg=WHITE)
    im.paste(plan, (110, 220))

    # Right: Surface areas card + Distribution card
    rx, rw = 1100, 730
    dr.rounded_rectangle([rx, 200, rx + rw, 610], radius=14, fill=WHITE, outline=LINE, width=2)
    dr.text((rx + 36, 226), u["p5_tbl_title"], font=fnt(15, 800), fill=SC_BLUE)

    ry = 266
    for i, (k, v) in enumerate(u["p5_rows"]):
        is_total = (i == 3)
        if is_total:
            dr.rounded_rectangle([rx + 24, ry - 4, rx + rw - 24, ry + 44], radius=8, fill=WARM_CARD)
        dr.text((rx + 36, ry + 6), k, font=fnt(20, 750 if is_total else 500), fill=NAVY if is_total else SLATE)
        vw = dr.textlength(v, font=fnt(20, 800))
        dr.text((rx + rw - 36 - vw, ry + 6), v, font=fnt(20, 800), fill=SC_BLUE if is_total else NAVY)
        if i < len(u["p5_rows"]) - 1 and not is_total:
            dr.line([(rx + 36, ry + 46), (rx + rw - 36, ry + 46)], fill=LINE, width=1)
        ry += 54

    # Distribution card below
    dr.rounded_rectangle([rx, 634, rx + rw, 932], radius=14, fill=NAVY, outline=GOLD, width=1)
    dr.text((rx + 36, 662), u["p5_dist_title"], font=fnt(15, 800), fill=SC_ORANGE)
    dy = 704
    for item in u["p5_dist"]:
        dr.ellipse([rx + 36, dy + 8, rx + 46, dy + 18], fill=SC_ORANGE)
        dy = draw_wrapped(dr, rx + 62, dy, item, fnt(19, 460), WHITE, rw - 98, lh=1.32) + 12

    dr.text((rx, 946), u["p5_note"], font=fnt(15, 450), fill=SLATE)
    footer(dr, im, 5, total, lang)
    return im


def slide_upgrades(lang, total):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)

    header_kicker(dr, 90, 68, u["p6_kicker"])
    dr.text((90, 108), u["p6_title"], font=serif(44), fill=NAVY)
    draw_wrapped(dr, 90, 174, u["p6_sub"], fnt(21, 440), SLATE, 1340, lh=1.4)

    # 2 columns x 4 rows of sleek upgrade cards
    cols, cw, ch = 2, 850, 148
    gx, gy = 40, 22
    for i, (ttl, body) in enumerate(u["p6_items"]):
        c, r = i % cols, i // cols
        x = 90 + c * (cw + gx)
        y = 262 + r * (ch + gy)
        dr.rounded_rectangle([x, y, x + cw, y + ch], radius=12, fill=WHITE, outline=LINE, width=2)
        dr.rounded_rectangle([x + 24, y + 24, x + 30, y + ch - 24], radius=3, fill=SC_ORANGE if i % 2 == 0 else SC_BLUE)
        dr.text((x + 52, y + 26), ttl.upper(), font=fnt(16, 800), fill=SC_BLUE)
        draw_wrapped(dr, x + 52, y + 60, body, fnt(21, 500), NAVY, cw - 82, lh=1.38)

    footer(dr, im, 6, total, lang)
    return im


def slide_back(lang, total):
    u = UI[lang]
    im = Image.new("RGBA", (W, H), NAVY)
    bg = cover_img(img_path("04_terraza_cubierta_salida_salon.jpg"), W, H)
    im.paste(bg, (0, 0))
    ov = Image.new("RGBA", (W, H), (11, 24, 41, 218))
    im = Image.alpha_composite(im, ov)
    dr = ImageDraw.Draw(im)

    pw_fn = fnt(16, 750)
    pw_w = round(dr.textlength(u["back_pill"].upper(), font=pw_fn) + 34)
    pill(dr, round((W - pw_w) / 2), 120, u["back_pill"], bg=SC_ORANGE, fg=NAVY_D, size=16)

    tw = dr.textlength(u["back_title"], font=serif(50))
    dr.text(((W - tw) / 2, 192), u["back_title"], font=serif(50), fill=WHITE)

    sw = dr.textlength(u["back_sub"], font=fnt(22, 420))
    dr.text(((W - sw) / 2, 274), u["back_sub"], font=fnt(22, 420), fill=SOFT)

    # Exact K zone compatible with js/marketing-lab.js (430..1490, 574..766 in 1920x1080 = 215..745, 287..383 in 960x540)
    dr.rounded_rectangle([430, 574, 1490, 766], radius=14, fill=WHITE, outline=GOLD, width=2)
    dr.text((480, 620), "RE/MAX Inmomás · The Spain Connection", font=fnt(30, 800), fill=NAVY)
    dr.text((480, 674), VICENTE_REF_URL, font=fnt(20, 650), fill=SC_BLUE)

    # Partner logos below
    dr.rounded_rectangle([680, 820, 1240, 932], radius=14, fill=WHITE)
    remax = Image.open(os.path.join(REC, "remax-inmomas.png")).convert("RGBA")
    remax.thumbnail((220, 84), Image.LANCZOS)
    sc = Image.open(os.path.join(REC, "sc-logo.png")).convert("RGBA")
    sc.thumbnail((200, 84), Image.LANCZOS)
    im.paste(remax, (725, 876 - remax.height // 2), remax)
    im.paste(sc, (985, 876 - sc.height // 2), sc)

    dr.text((90, H - 52), u["footer"], font=fnt(17, 500), fill=SOFT)
    pstr = f"{total:02d} / {total:02d}"
    pw = dr.textlength(pstr, font=fnt(17, 750))
    dr.text((W - 90 - pw, H - 52), pstr, font=fnt(17, 750), fill=WHITE)
    return im.convert("RGB")


def attach_vicente_hyperlink(pdf_path):
    """Adds a clickable PDF URI annotation to Vicente's referral link on the back cover card."""
    reader = PdfReader(pdf_path)
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    # 960x540 pt coordinates: card is x=215..745, top=287..383 -> y_bottom=540-383=157, y_top=540-287=253
    link = Link(rect=(215, 157, 745, 253), url=VICENTE_REF_URL)
    writer.add_annotation(page_number=len(writer.pages) - 1, annotation=link)
    with open(pdf_path, "wb") as f:
        writer.write(f)


def build_pdf(lang):
    total = 7
    pages = [
        slide_cover(lang),
        slide_overview(lang, total),
        slide_outdoor(lang, total),
        slide_basement(lang, total),
        slide_floorplan(lang, total),
        slide_upgrades(lang, total),
        slide_back(lang, total),
    ]
    out_path = os.path.join(PDF_DIR, UI[lang]["file"])
    os.makedirs(PDF_DIR, exist_ok=True)
    pages[0].save(out_path, "PDF", resolution=144.0, save_all=True, append_images=pages[1:])
    attach_vicente_hyperlink(out_path)
    print(f"✅ {out_path} ({len(pages)} págs, {os.path.getsize(out_path)//1024} KB)")


if __name__ == "__main__":
    for code in UI:
        build_pdf(code)
