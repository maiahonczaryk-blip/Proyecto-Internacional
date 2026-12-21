"""
Genera los dosieres personalizables de Dalia Properties en 8 idiomas (ES, EN, FR, NL, RU, BG, IT, SV)
en formato 16:9 (960x540 pt) compatibles con el Laboratorio de Marketing (App.marketingLab).
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Videos Spain Connection"))
import motor  # noqa: E402

W, H = 1920, 1080
IMGS = "/tmp/dalia_imgs"
REC = os.path.join(ROOT, "Presentación Spain Connection", "_recursos", "img")
PDF_DIR = os.path.join(ROOT, "pdfs")
DIDOT = "/System/Library/Fonts/Supplemental/Didot.ttc"
GEORGIA = "/System/Library/Fonts/Supplemental/Georgia.ttf"

# Editorial Luxury Palette
NAVY = (24, 26, 30)          # Obsidian Charcoal
NAVY_D = (16, 18, 21)        # Deep Obsidian
BLUE = (146, 114, 62)        # Brushed Bronze / Gold Dark (for pills/labels)
ORANGE = (188, 152, 92)      # Champagne Gold
SLATE = (108, 102, 94)       # Warm Stone / Taupe
LIGHT_BG = (248, 245, 240)   # Warm Ivory / Alabaster
LINE = (224, 218, 208)       # Warm Hairline Border
WHITE = (255, 255, 255)
SOFT = (245, 242, 236, 228)


def fnt(size, w=400):
    return motor.font(size, w)


_serif_cache = {}
def serif(size, lang="es"):
    # Georgia has crisp, high-contrast strokes that stay 100% legible at all sizes (and supports Cyrillic)
    use_bold = size >= 44
    key = (size, use_bold)
    if key not in _serif_cache:
        path = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf" if use_bold else GEORGIA
        _serif_cache[key] = ImageFont.truetype(path, size)
    return _serif_cache[key]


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


def footer(draw, im, page_num, total_pages, lang):
    draw.line([(90, H - 64), (W - 90, H - 64)], fill=LINE, width=2)
    txt = UI[lang]["footer"]
    draw.text((90, H - 46), txt, font=fnt(18, 500), fill=SLATE)
    pstr = f"{page_num:02d} / {total_pages:02d}"
    pw = draw.textlength(pstr, font=fnt(18, 700))
    draw.text((W - 90 - pw, H - 46), pstr, font=fnt(18, 700), fill=NAVY)
    if page_num == 2:
        remax = Image.open(os.path.join(REC, "remax-inmomas.png")).convert("RGBA")
        remax.thumbnail((155, 52), Image.LANCZOS)
        sc = Image.open(os.path.join(REC, "sc-logo.png")).convert("RGBA")
        sc.thumbnail((145, 52), Image.LANCZOS)
        im.paste(remax, (W - 90 - remax.width - sc.width - 26, 62), remax)
        im.paste(sc, (W - 90 - sc.width, 62), sc)
    elif 3 <= page_num < total_pages:
        remax = Image.open(os.path.join(REC, "remax-inmomas.png")).convert("RGBA")
        remax.thumbnail((122, 42), Image.LANCZOS)
        sc = Image.open(os.path.join(REC, "sc-logo.png")).convert("RGBA")
        sc.thumbnail((114, 42), Image.LANCZOS)
        im.paste(remax, (1786 - remax.width - sc.width - 20, 98), remax)
        im.paste(sc, (1786 - sc.width, 98), sc)


UI = {
    "es": {
        "file": "Dossier_Dalia_Properties_ES.pdf",
        "cover_pill": "DALIA PROPERTIES · SELECCIÓN COSTA BLANCA",
        "cover_t1": "Tu hogar junto",
        "cover_t2": "al Mediterráneo",
        "cover_sub": "Siete viviendas únicas en Alicante, El Campello y Altea: pisos reformados en el centro y villas con vistas al mar listas para entrar a vivir.",
        "stat1_v": "7 viviendas", "stat1_l": "disponibles ahora",
        "stat2_v": "449k € - 2,7M €", "stat2_l": "precios verificados",
        "stat3_v": "Costa Blanca", "stat3_l": "Alicante · Campello · Altea",
        "featured_tag": "SELECCIÓN DESTACADA",
        "idx_pill": "01 · CARTERA ACTUAL",
        "idx_title": "Elige tu próximo hogar en la Costa Blanca",
        "idx_cta": "Cada vivienda incluye memoria de calidades, fotos reales y visita presencial o por videollamada.",
        "for_sale": "EN VENTA",
        "highlights": "CUALIDADES DESTACADAS",
        "back_pill": "AGENDA UNA VISITA PRIVADA",
        "back_title": "¿Te gustaría conocer alguna de estas casas?",
        "back_sub": "Escríbeme o llámame para recibir planos, resolver dudas o concertar una visita privada.",
        "footer": "Dalia Properties · Selección Costa Blanca · RE/MAX Inmomás & The Spain Connection"
    },
    "en": {
        "file": "Dossier_Dalia_Properties_EN.pdf",
        "cover_pill": "DALIA PROPERTIES · COSTA BLANCA COLLECTION",
        "cover_t1": "Your home by",
        "cover_t2": "the Mediterranean",
        "cover_sub": "Seven unique properties in Alicante, El Campello and Altea: renovated city residences and sea-view villas ready to move into.",
        "stat1_v": "7 homes", "stat1_l": "available now",
        "stat2_v": "€449k – €2.7M", "stat2_l": "verified prices",
        "stat3_v": "Costa Blanca", "stat3_l": "Alicante · Campello · Altea",
        "featured_tag": "CURATED SELECTION",
        "idx_pill": "01 · LIVE PORTFOLIO",
        "idx_title": "Choose your next home on the Costa Blanca",
        "idx_cta": "Every property includes full specs, real photos and a private in-person or live video tour.",
        "for_sale": "FOR SALE",
        "highlights": "KEY HIGHLIGHTS",
        "back_pill": "BOOK A PRIVATE VIEWING",
        "back_title": "Would you like to visit any of these homes?",
        "back_sub": "Call or message me directly for floor plans, availability or a private in-person or video tour.",
        "footer": "Dalia Properties · Costa Blanca Collection · RE/MAX Inmomás & The Spain Connection"
    },
    "fr": {
        "file": "Dossier_Dalia_Properties_FR.pdf",
        "cover_pill": "DALIA PROPERTIES · SÉLECTION COSTA BLANCA",
        "cover_t1": "Votre maison face",
        "cover_t2": "à la Méditerranée",
        "cover_sub": "Sept biens uniques à Alicante, El Campello et Altea : appartements rénovés en centre-ville et villas vue mer prêtes à vivre.",
        "stat1_v": "7 biens", "stat1_l": "disponibles",
        "stat2_v": "449k € - 2,7M €", "stat2_l": "prix vérifiés",
        "stat3_v": "Costa Blanca", "stat3_l": "Alicante · Campello · Altea",
        "featured_tag": "SÉLECTION EXCLUSIVE",
        "idx_pill": "01 · PORTEFEUILLE ACTUEL",
        "idx_title": "Choisissez votre futur bien sur la Costa Blanca",
        "idx_cta": "Chaque bien inclut descriptif complet, photos réelles et visite privée sur place ou en visioconférence.",
        "for_sale": "À VENDRE",
        "highlights": "ATOUTS MAJEURS",
        "back_pill": "PLANIFIEZ UNE VISITE PRIVÉE",
        "back_title": "Souhaitez-vous découvrir l'une de ces maisons ?",
        "back_sub": "Contactez-moi directement pour recevoir les plans ou organiser une visite privée.",
        "footer": "Dalia Properties · Sélection Costa Blanca · RE/MAX Inmomás & The Spain Connection"
    },
    "nl": {
        "file": "Dossier_Dalia_Properties_NL.pdf",
        "cover_pill": "DALIA PROPERTIES · COSTA BLANCA SELECTIE",
        "cover_t1": "Uw thuis aan",
        "cover_t2": "de Middellandse Zee",
        "cover_sub": "Zeven unieke woningen in Alicante, El Campello en Altea: gerenoveerde stadswoningen en instapklare villa's met zeezicht.",
        "stat1_v": "7 woningen", "stat1_l": "nu beschikbaar",
        "stat2_v": "€449k – €2,7M", "stat2_l": "geverifieerde prijzen",
        "stat3_v": "Costa Blanca", "stat3_l": "Alicante · Campello · Altea",
        "featured_tag": "EXCLUSIEVE SELECTIE",
        "idx_pill": "01 · ACTUEEL AANBOD",
        "idx_title": "Kies uw volgende woning aan de Costa Blanca",
        "idx_cta": "Elke woning wordt aangeboden met echte foto's, specificaties en een privébezichtiging ter plaatse of via video.",
        "for_sale": "TE KOOP",
        "highlights": "BELANGRIJKSTE TROEVEN",
        "back_pill": "PLAN EEN PRIVÉBEZICHTIGING",
        "back_title": "Wilt u een van deze woningen bezichtigen?",
        "back_sub": "Neem direct contact op voor plattegronden, beschikbaarheid of een privébezichtiging.",
        "footer": "Dalia Properties · Costa Blanca Selectie · RE/MAX Inmomás & The Spain Connection"
    },
    "ru": {
        "file": "Dossier_Dalia_Properties_RU.pdf",
        "cover_pill": "DALIA PROPERTIES · КОЛЛЕКЦИЯ КОСТА-БЛАНКА",
        "cover_t1": "Ваш дом на берегу",
        "cover_t2": "Средиземного моря",
        "cover_sub": "Семь уникальных объектов в Аликанте, Эль-Кампельо и Альтее: дизайнерские апартаменты в центре и виллы с видом на море.",
        "stat1_v": "7 объектов", "stat1_l": "в продаже сейчас",
        "stat2_v": "449k € - 2,7M €", "stat2_l": "актуальные цены",
        "stat3_v": "Коста-Бланка", "stat3_l": "Аликанте · Кампельо · Альтеа",
        "featured_tag": "ИЗБРАННОЕ",
        "idx_pill": "01 · АКТУАЛЬНЫЙ КАТАЛОГ",
        "idx_title": "Выберите ваш дом на побережье Коста-Бланка",
        "idx_cta": "Полные характеристики, реальные фото и организация личного просмотра или видеотура.",
        "for_sale": "В ПРОДАЖЕ",
        "highlights": "КЛЮЧЕВЫЕ ПРЕИМУЩЕСТВА",
        "back_pill": "ЗАПИСАТЬСЯ НА ПРОСМОТР",
        "back_title": "Хотите посмотреть один из этих домов?",
        "back_sub": "Свяжитесь со мной напрямую для получения планировок и организации просмотра.",
        "footer": "Dalia Properties · Коста-Бланка · RE/MAX Inmomás & The Spain Connection"
    },
    "bg": {
        "file": "Dossier_Dalia_Properties_BG.pdf",
        "cover_pill": "DALIA PROPERTIES · КОЛЕКЦИЯ КОСТА БЛАНКА",
        "cover_t1": "Вашият дом край",
        "cover_t2": "Средиземно море",
        "cover_sub": "Седем уникални имота в Аликанте, Ел Кампельо и Алтеа: реновирани градски жилища и вили с морска панорама.",
        "stat1_v": "7 имота", "stat1_l": "налични сега",
        "stat2_v": "449k € - 2,7M €", "stat2_l": "актуални цени",
        "stat3_v": "Коста Бланка", "stat3_l": "Аликанте · Кампельо · Алтеа",
        "featured_tag": "ИЗБРАНА СЕЛЕКЦИЯ",
        "idx_pill": "01 · АКТУАЛНО ПОРТФОЛИО",
        "idx_title": "Изберете своя следващ дом на Коста Бланка",
        "idx_cta": "Всеки имот включва реални снимки, характеристики и частен оглед на място или онлайн.",
        "for_sale": "ПРОДАВА СЕ",
        "highlights": "ОСНОВНИ ПРЕДИМСТВА",
        "back_pill": "ЗАПАЗЕТЕ ЧАСТЕН ОГЛЕД",
        "back_title": "Искате ли да разгледате някой от тези имоти?",
        "back_sub": "Свържете се с мен директно за планове, наличност или частен видео оглед.",
        "footer": "Dalia Properties · Коста Бланка · RE/MAX Inmomás & The Spain Connection"
    },
    "it": {
        "file": "Dossier_Dalia_Properties_IT.pdf",
        "cover_pill": "DALIA PROPERTIES · SELEZIONE COSTA BLANCA",
        "cover_t1": "La tua casa sul",
        "cover_t2": "Mar Mediterraneo",
        "cover_sub": "Sette proprietà uniche ad Alicante, El Campello e Altea: residenze ristrutturate in centro e ville fronte mare pronte da vivere.",
        "stat1_v": "7 proprietà", "stat1_l": "disponibili ora",
        "stat2_v": "449k € - 2,7M €", "stat2_l": "prezzi verificati",
        "stat3_v": "Costa Blanca", "stat3_l": "Alicante · Campello · Altea",
        "featured_tag": "SELEZIONE ESCLUSIVA",
        "idx_pill": "01 · PORTAFOGLIO ATTUALE",
        "idx_title": "Scegli la tua prossima casa sulla Costa Blanca",
        "idx_cta": "Ogni immobile include foto reali, scheda tecnica e visita privata dal vivo o in videochiamata.",
        "for_sale": "IN VENDITA",
        "highlights": "PUNTI DI FORZA",
        "back_pill": "PRENOTA UNA VISITA PRIVATA",
        "back_title": "Ti piacerebbe visitare una di queste case?",
        "back_sub": "Contattami direttamente per planimetrie, disponibilità o per fissare una visita privata.",
        "footer": "Dalia Properties · Costa Blanca · RE/MAX Inmomás & The Spain Connection"
    },
    "sv": {
        "file": "Dossier_Dalia_Properties_SV.pdf",
        "cover_pill": "DALIA PROPERTIES · COSTA BLANCA URVAL",
        "cover_t1": "Ditt hem vid",
        "cover_t2": "Medelhavet",
        "cover_sub": "Sju unika bostäder i Alicante, El Campello och Altea: renoverade stadslägenheter och inflyttningsklara villor med havsutsikt.",
        "stat1_v": "7 bostäder", "stat1_l": "tillgängliga nu",
        "stat2_v": "449k € - 2,7M €", "stat2_l": "verifierade priser",
        "stat3_v": "Costa Blanca", "stat3_l": "Alicante · Campello · Altea",
        "featured_tag": "UTVALT SORTIMENT",
        "idx_pill": "01 · AKTUELL PORTFÖLJ",
        "idx_title": "Välj ditt nästa hem på Costa Blanca",
        "idx_cta": "Varje bostad inkluderar riktiga foton, specifikationer och privat visning på plats eller via video.",
        "for_sale": "TILL SALU",
        "highlights": "HÖJDPUNKTER",
        "back_pill": "BOKA EN PRIVAT VISNING",
        "back_title": "Vill du se någon av dessa bostäder?",
        "back_sub": "Kontakta mig direkt för planritningar, tillgänglighet eller en privat visning.",
        "footer": "Dalia Properties · Costa Blanca · RE/MAX Inmomás & The Spain Connection"
    }
}


PROPS = [
    {
        "name": "Casa Italia", "loc": "Alicante · Ensanche Diputación", "price": "449.000 €",
        "photos": ["casa-italia_2.jpg", "casa-italia_1.jpg", "casa-italia_3.png", "casa-italia_2.jpg"],
        "es": {"desc": "Tres dormitorios dobles, terraza y parking en el centro de Alicante. Reforma serena y atemporal.",
               "specs": [("Superficie", "121 m² (99,8 útiles)"), ("Distribución", "3 dorm. · 2 baños"), ("Estado", "Reformado"), ("Parking", "Plaza incluida")],
               "bullets": ["Zona de día abierta (>33 m²) con cocina, salón y comedor.", "Salón prolongado hacia terraza exterior.", "Suite principal con vestidor y baño propio.", "Plaza de garaje incluida en pleno centro."]},
        "en": {"desc": "Three double bedrooms, terrace and parking in central Alicante. Calm, timeless renovation.",
               "specs": [("Built Area", "121 m² (99.8 usable)"), ("Layout", "3 beds · 2 baths"), ("Condition", "Renovated"), ("Parking", "Space included")],
               "bullets": ["Open day area (>33 m²) uniting kitchen, living & dining.", "Living room opening onto an outdoor terrace.", "Primary en-suite bedroom with dressing room.", "Private parking space included in the price."]},
        "fr": {"desc": "Trois chambres doubles, terrasse et parking au centre d'Alicante. Rénovation soignée.",
               "specs": [("Surface", "121 m² (99,8 utiles)"), ("Agencement", "3 ch. · 2 sdb"), ("État", "Rénové"), ("Parking", "Place incluse")],
               "bullets": ["Espace de vie ouvert (>33 m²) cuisine, salon et salle à manger.", "Salon prolongé vers une terrasse extérieure.", "Suite parentale avec dressing et salle de bain.", "Place de parking incluse en plein centre."]},
        "nl": {"desc": "Drie tweepersoonsslaapkamers, terras en parking in hartje Alicante. Tijdloze renovatie.",
               "specs": [("Oppervlakte", "121 m² (99,8 m² netto)"), ("Indeling", "3 slpk. · 2 badk."), ("Staat", "Gerenoveerd"), ("Parking", "Inclusief")],
               "bullets": ["Open leefruimte (>33 m²) met keuken, woon- en eetkamer.", "Woonkamer doorlopend naar het buitenterras.", "Hoofdslaapkamer en-suite met kleedkamer.", "Privéparkeerplaats inbegrepen in de prijs."]},
        "ru": {"desc": "Три спальни, терраса и паркинг в центре Аликанте. Спокойный современный ремонт.",
               "specs": [("Площадь", "121 м² (99,8 жилая)"), ("Планировка", "3 спальни · 2 ванные"), ("Состояние", "После ремонта"), ("Паркинг", "Включён в цену")],
               "bullets": ["Открытая дневная зона (>33 м²): кухня, гостиная и столовая.", "Выход из гостиной на террасу.", "Главная спальня с гардеробной и ванной.", "Парковочное место в центре города включено."]},
        "bg": {"desc": "Три двойни спални, тераса и паркинг в центъра на Аликанте. Спокоен модерен ремонт.",
               "specs": [("Площ", "121 m² (99,8 чиста)"), ("Разпределение", "3 спални · 2 бани"), ("Състояние", "Реновиран"), ("Паркинг", "Включен")],
               "bullets": ["Отворена дневна зона (>33 m²) с кухня и трапезария.", "Всекидневна с излаз към външна тераса.", "Главна спалня със собствена баня и дрешник.", "Паркомясто в центъра, включено в цената."]},
        "it": {"desc": "Tre camere matrimoniali, terrazza e posto auto nel centro di Alicante. Ristrutturazione elegante.",
               "specs": [("Superficie", "121 m² (99,8 utili)"), ("Interni", "3 camere · 2 bagni"), ("Stato", "Ristrutturato"), ("Parking", "Posto auto incluso")],
               "bullets": ["Zona giorno open space (>33 m²) con cucina e living.", "Soggiorno aperto verso la terrazza esterna.", "Suite padronale con cabina armadio e bagno.", "Posto auto privato incluso nel prezzo."]},
        "sv": {"desc": "Tre dubbelrum, terrass och parkering i centrala Alicante. Tidlös totalrenovering.",
               "specs": [("Yta", "121 m² (99,8 boyta)"), ("Planlösning", "3 sovrum · 2 badrum"), ("Skick", "Renoverad"), ("Parkering", "Plats ingår")],
               "bullets": ["Öppen sällskapsyta (>33 m²) med kök, vardagsrum och matplats.", "Vardagsrum som öppnar mot uteterrass.", "Master suite med klädkammare och eget badrum.", "Privat parkeringsplats ingår i priset."]}
    },
    {
        "name": "Casa Atalaya", "loc": "Alicante · Planta 17ª", "price": "650.000 €",
        "photos": ["casa-atalaya_1.jpg", "casa-atalaya_2.jpg", "casa-atalaya_3.jpg", "casa-atalaya_1.jpg"],
        "es": {"desc": "Piso reformado en la planta 17 con vistas panorámicas al Mediterráneo y al Castillo de Santa Bárbara.",
               "specs": [("Superficie", "120 m²"), ("Planta", "17ª con ascensor"), ("Distribución", "2 dorm. + vestidor"), ("Reforma", "Año 2024 · Sureste")],
               "bullets": ["Balcón mirador con vistas abiertas al mar y al Castillo.", "Cocina abierta equipada con electrodomésticos Whirlpool.", "Suelo de madera natural, persianas eléctricas y clima LG.", "Se vende amueblado y decorado, con trastero."]},
        "en": {"desc": "Renovated 17th-floor apartment with panoramic Mediterranean and Santa Bárbara Castle views.",
               "specs": [("Built Area", "120 m²"), ("Floor", "17th · Elevator"), ("Layout", "2 beds + dressing"), ("Renovated", "2024 · South-East")],
               "bullets": ["Panoramic balcony overlooking the sea and Castle.", "Open-plan kitchen equipped with Whirlpool appliances.", "Natural wood floors, electric blinds and LG climate.", "Sold furnished & styled, with storage room."]},
        "fr": {"desc": "Appartement rénové au 17e étage avec vue panoramique sur la mer et le château Santa Bárbara.",
               "specs": [("Surface", "120 m²"), ("Étage", "17e · Ascenseur"), ("Agencement", "2 ch. + dressing"), ("Rénovation", "2024 · Sud-Est")],
               "bullets": ["Balcon belvédère face à la mer et au château.", "Cuisine ouverte équipée Whirlpool.", "Parquet naturel, volets électriques et climatisation LG.", "Vendu meublé et décoré, avec débarras."]},
        "nl": {"desc": "Gerenoveerd appartement op de 17e verdieping met panoramisch zee- en kasteelzicht.",
               "specs": [("Oppervlakte", "120 m²"), ("Verdieping", "17e · Lift"), ("Indeling", "2 slpk. + dressing"), ("Renovatie", "2024 · Zuidoost")],
               "bullets": ["Uitkijkbalkon met vrij zicht op zee en het kasteel.", "Open keuken voorzien van Whirlpool-apparatuur.", "Natuurlijke houten vloer, elektrische rolluiken en LG-airco.", "Gemeubileerd verkocht inclusief berging."]},
        "ru": {"desc": "Апартаменты на 17-м этаже с панорамным видом на Средиземное море и замок Санта-Барбара.",
               "specs": [("Площадь", "120 м²"), ("Этаж", "17-й · Лифт"), ("Планировка", "2 спальни + гардероб"), ("Ремонт", "2024 г. · Юго-восток")],
               "bullets": ["Видовой балкон с панорамой моря и замка.", "Открытая кухня с техникой Whirlpool.", "Натуральный паркет, электрожалюзи и климат LG.", "Продаётся с мебелью, декором и кладовой."]},
        "bg": {"desc": "Реновиран апартамент на 17-ия етаж с панорамна гледка към морето и замъка Санта Барбара.",
               "specs": [("Площ", "120 m²"), ("Етаж", "17-и · Асансьор"), ("Разпределение", "2 сп. + дрешник"), ("Ремонт", "2024 г. · Югоизток")],
               "bullets": ["Панорамен балкон към морето и замъка.", "Отворена кухня с уреди Whirlpool.", "Естествен паркет, електрически щори и климатизация LG.", "Продава се обзаведен, със складово помещение."]},
        "it": {"desc": "Appartamento ristrutturato al 17° piano con vista panoramica sul mare e sul Castello.",
               "specs": [("Superficie", "120 m²"), ("Piano", "17° · Ascensore"), ("Interni", "2 cam. + cabina arm."), ("Ristrutturato", "2024 · Sud-Est")],
               "bullets": ["Balcone panoramico sul Mediterraneo e sul Castello.", "Cucina a vista attrezzata con elettrodomestici Whirlpool.", "Pavimento in legno naturale, tapparelle elettriche e clima LG.", "Venduto arredato e decorato, con ripostiglio."]},
        "sv": {"desc": "Renoverad våning på 17:e våningen med panoramautsikt över havet och Santa Bárbara-borgen.",
               "specs": [("Yta", "120 m²"), ("Våning", "17 · Hiss"), ("Planlösning", "2 sovrum + klädk."), ("Renoverad", "2024 · Sydost")],
               "bullets": ["Utsiktsbalkong mot Medelhavet och borgen.", "Öppet kök utrustat med Whirlpool-vitvaror.", "Trägolv, elektriska persienner och LG-klimatanläggning.", "Säljs möblerad och inredd, inklusive förråd."]}
    },
    {
        "name": "Casa Luceros", "loc": "Alicante · Plaza de los Luceros", "price": "849.000 €",
        "photos": ["casa-luceros_1.jpg", "casa-luceros_2.jpg", "casa-luceros_4.jpg", "casa-luceros_5.jpg"],
        "es": {"desc": "Vivienda en una sola planta en Plaza de los Luceros, articulada en torno a la luz y la chimenea.",
               "specs": [("Superficie", "149 m² (129,5 útiles)"), ("Distribución", "Una sola planta"), ("Estado", "Reformado"), ("Exterior", "Balcón")],
               "bullets": ["Salón-comedor amplio con chimenea integrada.", "Suite principal con vestidor y baño privado.", "Cocina panelada con desayunador integrado.", "Vinoteca, lavandería independiente y carpintería a medida."]},
        "en": {"desc": "Single-level home on Plaza de los Luceros, designed around natural light and a fireplace.",
               "specs": [("Built Area", "149 m² (129.5 usable)"), ("Layout", "Single level"), ("Condition", "Renovated"), ("Outdoor", "Balcony")],
               "bullets": ["Generous living-dining area with integrated fireplace.", "Primary en-suite bedroom with dressing room.", "Panelled kitchen with integrated breakfast bar.", "Built-in wine cellar, laundry and bespoke woodwork."]},
        "fr": {"desc": "Appartement de plain-pied sur la Plaza de los Luceros, baigné de lumière avec cheminée.",
               "specs": [("Surface", "149 m² (129,5 utiles)"), ("Agencement", "Un seul niveau"), ("État", "Rénové"), ("Extérieur", "Balcon")],
               "bullets": ["Vaste séjour-salle à manger avec cheminée intégrée.", "Suite parentale avec dressing et salle de bain.", "Cuisine équipée avec coin petit-déjeuner.", "Cave à vin, buanderie et menuiserie sur mesure."]},
        "nl": {"desc": "Gelijkvloerse woning aan Plaza de los Luceros, ontworpen rondom licht en een open haard.",
               "specs": [("Oppervlakte", "149 m² (129,5 netto)"), ("Indeling", "Gelijkvloers"), ("Staat", "Gerenoveerd"), ("Buiten", "Balkon")],
               "bullets": ["Ruime woon-eetkamer met geïntegreerde haard.", "Hoofdslaapkamer en-suite met kleedkamer.", "Inbouwkeuken met geïntegreerde ontbijtbar.", "Wijnkast, aparte wasruimte en maatwerk."]},
        "ru": {"desc": "Просторная резиденция на одном уровне на площади Лусерос с камином и обилием света.",
               "specs": [("Площадь", "149 м² (129,5 жилая)"), ("Планировка", "Один уровень"), ("Состояние", "После ремонта"), ("Дополнительно", "Балкон")],
               "bullets": ["Просторная гостиная-столовая со встроенным камином.", "Главная спальня с гардеробной и ванной.", "Встроенная кухня с барной стойкой для завтраков.", "Винный шкаф, постирочная и столярка на заказ."]},
        "bg": {"desc": "Жилище на едно ниво на площад Лусерос, проектирано около естествена светлина и камина.",
               "specs": [("Площ", "149 m² (129,5 чиста)"), ("Разпределение", "Едно ниво"), ("Състояние", "Реновиран"), ("Външно", "Балкон")],
               "bullets": ["Просторен хол с трапезария и вградена камина.", "Главна спалня със собствен дрешник и баня.", "Вградена кухня с кът за закуска.", "Винарна, отделно мокро помещение и мебели по поръчка."]},
        "it": {"desc": "Residenza su un unico livello in Plaza de los Luceros, luminosa e con camino integrato.",
               "specs": [("Superficie", "149 m² (129,5 utili)"), ("Interni", "Unico livello"), ("Stato", "Ristrutturato"), ("Esterno", "Balcone")],
               "bullets": ["Ampio soggiorno-pranzo con camino integrato.", "Suite padronale con cabina armadio e bagno.", "Cucina attrezzata con bancone colazione.", "Cantinetta vini, lavanderia e falegnameria su misura."]},
        "sv": {"desc": "Bostad i ett plan på Plaza de los Luceros, skapad kring naturligt ljus och eldstad.",
               "specs": [("Yta", "149 m² (129,5 boyta)"), ("Planlösning", "Ett plan"), ("Skick", "Renoverad"), ("Ute", "Balkong")],
               "bullets": ["Generöst vardagsrum och matsal med integrerad eldstad.", "Master suite med klädkammare och privat badrum.", "Kök med integrerad frukostbar.", "Vinkyl, separat tvättstuga och platsbyggt snickeri."]}
    },
    {
        "name": "Casa Lienzo", "loc": "El Campello · Coveta Fumà", "price": "990.000 €",
        "photos": ["casa-lienzo_1.jpg", "casa-lienzo_2.jpg", "casa-lienzo_4.jpg", "casa-lienzo_1.jpg"],
        "es": {"desc": "Villa en segunda línea de Coveta Fumà (~100 m del mar) con gran ventanal al Mediterráneo.",
               "specs": [("Construcción", "338 m²"), ("Parcela", "803 m²"), ("Distribución", "3 dorm. · 3 baños"), ("Ubicación", "2ª línea (~100 m)")],
               "bullets": ["Gran ventanal panorámico con vistas abiertas al mar.", "Solárium en la azotea con vistas a Coveta Fumà y la sierra.", "Dos dormitorios en suite con salida a terraza.", "Sala polivalente para estudio, gimnasio o invitados."]},
        "en": {"desc": "Second-line villa in Coveta Fumà (~100 m from the sea) with a picture window framing the sea.",
               "specs": [("Built Area", "338 m²"), ("Plot", "803 m²"), ("Layout", "3 beds · 3 baths"), ("Location", "2nd line (~100 m)")],
               "bullets": ["Large panoramic window framing open sea views.", "Rooftop solarium overlooking Coveta Fumà and mountains.", "Two en-suite bedrooms opening onto terraces.", "Versatile room for studio, gym or guests."]},
        "fr": {"desc": "Villa en deuxième ligne à Coveta Fumà (~100 m de la mer) avec grande baie vitrée sur la mer.",
               "specs": [("Surface", "338 m²"), ("Terrain", "803 m²"), ("Agencement", "3 ch. · 3 sdb"), ("Situation", "2e ligne (~100 m)")],
               "bullets": ["Grande baie vitrée panoramique sur la Méditerranée.", "Solarium sur le toit avec vue mer et montagne.", "Deux suites ouvrant directement sur terrasse.", "Salle polyvalente : bureau, sport ou invités."]},
        "nl": {"desc": "Villa op de tweede lijn in Coveta Fumà (~100 m van zee) met groot panoramisch raam.",
               "specs": [("Bouwopp.", "338 m²"), ("Perceel", "803 m²"), ("Indeling", "3 slpk. · 3 badk."), ("Ligging", "2e lijn (~100 m)")],
               "bullets": ["Groot panoramisch raam met vrij zeezicht.", "Dakterras met uitzicht op zee en de bergen.", "Twee suites met toegang tot het terras.", "Multifunctionele ruimte voor studio, gym of gasten."]},
        "ru": {"desc": "Вилла на второй линии в Ковета-Фума (~100 м от моря) с огромным панорамным окном.",
               "specs": [("Площадь", "338 м²"), ("Участок", "803 м²"), ("Планировка", "3 спальни · 3 ванные"), ("Расположение", "2-я линия (~100 м)")],
               "bullets": ["Панорамное окно с видом на Средиземное море.", "Солярий на крыше с видом на бухту и горы.", "Две спальни с ванными и выходом на террасу.", "Универсальный зал: кабинет, спортзал или гости."]},
        "bg": {"desc": "Вила на втора линия в Ковета Фума (~100 м от морето) с голям панорамен прозорец.",
               "specs": [("Застроена площ", "338 m²"), ("Парцел", "803 m²"), ("Разпределение", "3 сп. · 3 бани"), ("Локация", "2-ра линия (~100 м)")],
               "bullets": ["Голям панорамен прозорец с гледка към морето.", "Покривна тераса-солариум с морска и планинска гледка.", "Две спални със собствени бани и излаз на тераса.", "Многофункционална зала за офис, фитнес или гости."]},
        "it": {"desc": "Villa in seconda linea a Coveta Fumà (~100 m dal mare) con ampia vetrata sul Mediterraneo.",
               "specs": [("Superficie", "338 m²"), ("Terreno", "803 m²"), ("Interni", "3 cam. · 3 bagni"), ("Posizione", "2ª linea (~100 m)")],
               "bullets": ["Ampia vetrata panoramica sul mare.", "Solarium sul tetto con vista mare e montagne.", "Due suite con uscita diretta sulla terrazza.", "Sala polivalente per studio, palestra o ospiti."]},
        "sv": {"desc": "Villa på andra linjen i Coveta Fumà (~100 m från havet) med stort panoramafönster.",
               "specs": [("Byggyta", "338 m²"), ("Tomt", "803 m²"), ("Planlösning", "3 sovrum · 3 badrum"), ("Läge", "2:a linjen (~100 m)")],
               "bullets": ["Stort panoramafönster med fri havsutsikt.", "Takterrass med utsikt över havet och bergen.", "Två sovrum en-suite med utgång till terrass.", "Flexibelt rum för kontor, gym eller gäster."]}
    },
    {
        "name": "Casa Mirador", "loc": "Alicante · Cabo de las Huertas", "price": "1.290.000 €",
        "photos": ["casa-mirador_1.jpg", "casa-mirador_2.jpg", "casa-mirador_3.jpg", "casa-mirador_1.jpg"],
        "es": {"desc": "Villa reformada en Cabo de las Huertas con acceso privado al mar (~100 m) y vistas panorámicas.",
               "specs": [("Construcción", "250 m²"), ("Parcela", "288 m²"), ("Distribución", "2 suites (posible 3º)"), ("Exterior", "120 m² jardín/terraza")],
               "bullets": ["Urbanización privada con puerta de acceso hacia la playa.", "Jardín y terraza (~120 m²) con opción de piscina infinita.", "Dos suites con bañera exenta y vistas al mar.", "Carpintería STAC Climalit y muros de piedra natural."]},
        "en": {"desc": "Renovated villa in Cabo de las Huertas with private sea access (~100 m) and panoramic views.",
               "specs": [("Built Area", "250 m²"), ("Plot", "288 m²"), ("Layout", "2 suites (3rd possible)"), ("Outdoor", "120 m² garden/terrace")],
               "bullets": ["Private gated community with direct path to the beach.", "Garden & terrace (~120 m²) with infinity pool option.", "Two sea-view suites with freestanding tub.", "STAC Climalit glazing and natural stone walls."]},
        "fr": {"desc": "Villa rénovée à Cabo de las Huertas avec accès privé à la mer (~100 m) et vue panoramique.",
               "specs": [("Surface", "250 m²"), ("Terrain", "288 m²"), ("Agencement", "2 suites (3e poss.)"), ("Extérieur", "120 m² jardin/terrasse")],
               "bullets": ["Résidence privée avec accès direct vers la plage.", "Jardin et terrasse (~120 m²), piscine à débordement possible.", "Deux suites vue mer avec baignoire îlot.", "Menuiserie STAC Climalit et murs en pierre naturelle."]},
        "nl": {"desc": "Gerenoveerde villa in Cabo de las Huertas met privétoegang tot zee (~100 m) en panoramisch zicht.",
               "specs": [("Bouwopp.", "250 m²"), ("Perceel", "288 m²"), ("Indeling", "2 suites (3e mogelijk)"), ("Buiten", "120 m² tuin/terras")],
               "bullets": ["Privéwijk met directe toegangspoort naar het strand.", "Tuin en terras (~120 m²) met optie voor infinity pool.", "Twee suites met vrijstaand bad en zeezicht.", "STAC Climalit-beglazing en natuurstenen muren."]},
        "ru": {"desc": "Вилла в Кабо-де-лас-Уэртас с приватным выходом к морю (~100 м) и панорамным видом.",
               "specs": [("Площадь", "250 м²"), ("Участок", "288 м²"), ("Планировка", "2 сьюта (возм. 3-я)"), ("Территория", "120 м² сад/терраса")],
               "bullets": ["Закрытый комплекс с выходом к пляжу.", "Сад и терраса (~120 м²), возможен инфинити-бассейн.", "Две спальни с видом на море и отдельной ванной.", "Окна STAC Climalit и отделка натуральным камнем."]},
        "bg": {"desc": "Реновирана вила в Кабо де лас Уертас с частен достъп до морето (~100 м) и панорама.",
               "specs": [("Застроена площ", "250 m²"), ("Парцел", "288 m²"), ("Разпределение", "2 суита (възм. 3-ти)"), ("Външно", "120 m² градина/тераса")],
               "bullets": ["Затворен комплекс с частна врата към плажа.", "Градина и тераса (~120 m²) с опция за инфинити басейн.", "Два суита с гледка към морето и свободностояща вана.", "Дограма STAC Climalit и стени от естествен камък."]},
        "it": {"desc": "Villa ristrutturata a Cabo de las Huertas con accesso privato al mare (~100 m) e vista panoramica.",
               "specs": [("Superficie", "250 m²"), ("Terreno", "288 m²"), ("Interni", "2 suite (3ª poss.)"), ("Esterno", "120 m² giardino/terr.")],
               "bullets": ["Complesso privato con accesso diretto alla spiaggia.", "Giardino e terrazza (~120 m²), opzione piscina infinity.", "Due suite vista mare con vasca freestanding.", "Infissi STAC Climalit e pareti in pietra naturale."]},
        "sv": {"desc": "Renoverad villa i Cabo de las Huertas med privat havsaccess (~100 m) och panoramautsikt.",
               "specs": [("Byggyta", "250 m²"), ("Tomt", "288 m²"), ("Planlösning", "2 sviter (3:e möjlig)"), ("Ute", "120 m² trädgård/terr.")],
               "bullets": ["Privat område med direkt grind mot stranden.", "Trädgård och terrass (~120 m²) med möjlighet till infinitypool.", "Två havsutsiktssviter med fristående badkar.", "STAC Climalit-fönster och naturstensväggar."]}
    },
    {
        "name": "Casa Pinada", "loc": "Altea · Galera de las Palmeras", "price": "2.345.000 €",
        "photos": ["casa-pinada_1.jpg", "casa-pinada_2.jpg", "casa-pinada_3.jpg", "casa-pinada_1.jpg"],
        "es": {"desc": "Villa contemporánea entre pinos en Altea, con piscina de 34 m² y azotea frente a la bahía.",
               "specs": [("Construcción", "591 m²"), ("Parcela", "1.396 m²"), ("Distribución", "4 suites · 5 baños"), ("Extras", "Piscina 34 m² · Garaje")],
               "bullets": ["Azotea panorámica frente a la bahía de Altea y Sierra Helada.", "Cocina Miele, suelo radiante en baños y paneles solares.", "Zona de día diáfana con correderas hacia piscina y jardín.", "Garaje doble, trastero y se vende amueblada."]},
        "en": {"desc": "Contemporary villa among pine trees in Altea, with 34 m² pool and rooftop facing the bay.",
               "specs": [("Built Area", "591 m²"), ("Plot", "1,396 m²"), ("Layout", "4 suites · 5 baths"), ("Features", "34 m² pool · Garage")],
               "bullets": ["Rooftop terrace overlooking Altea Bay and Sierra Helada.", "Miele kitchen, bathroom underfloor heating & solar panels.", "Open living area with sliding doors to pool and garden.", "Double garage, storage and sold fully furnished."]},
        "fr": {"desc": "Villa contemporaine parmi les pins à Altea, avec piscine de 34 m² et toit-terrasse face à la baie.",
               "specs": [("Surface", "591 m²"), ("Terrain", "1 396 m²"), ("Agencement", "4 suites · 5 sdb"), ("Atouts", "Piscine 34 m² · Garage")],
               "bullets": ["Toit-terrasse panoramique sur la baie d'Altea et Sierra Helada.", "Cuisine Miele, chauffage au sol sdb et panneaux solaires.", "Pièce de vie ouverte sur la piscine et le jardin.", "Double garage, débarras et vendue meublée."]},
        "nl": {"desc": "Moderne villa tussen de pijnbomen in Altea, met 34 m² zwembad en dakterras aan de baai.",
               "specs": [("Bouwopp.", "591 m²"), ("Perceel", "1.396 m²"), ("Indeling", "4 suites · 5 badk."), ("Extra", "34 m² zwembad · Garage")],
               "bullets": ["Dakterras met zicht op de baai van Altea en Sierra Helada.", "Miele-keuken, vloerverwarming in badkamers en zonnepanelen.", "Open leefruimte met schuifpuien naar zwembad en tuin.", "Dubbele garage, berging en gemeubileerd verkocht."]},
        "ru": {"desc": "Современная вилла среди сосен в Альтее с бассейном 34 м² и террасой на крыше.",
               "specs": [("Площадь", "591 м²"), ("Участок", "1 396 м²"), ("Планировка", "4 сьюта · 5 ванных"), ("Опции", "Бассейн 34 м² · Гараж")],
               "bullets": ["Панорамная крыша с видом на залив Альтеа и Сьерра-Элада.", "Кухня Miele, тёплые полы в ванных и солнечные панели.", "Гостиная с раздвижными окнами к бассейну и саду.", "Двойной гараж, кладовая, продаётся с мебелью."]},
        "bg": {"desc": "Съвременна вила сред борове в Алтеа с басейн 34 m² и покривна тераса към залива.",
               "specs": [("Застроена площ", "591 m²"), ("Парцел", "1 396 m²"), ("Разпределение", "4 суита · 5 бани"), ("Екстри", "Басейн 34 m² · Гараж")],
               "bullets": ["Покривна тераса с гледка към залива на Алтеа и Сиера Елада.", "Кухня Miele, подово отопление в баните и соларни панели.", "Светла дневна с плъзгащи врати към басейна и градината.", "Двоен гараж, склад, продава се обзаведена."]},
        "it": {"desc": "Villa contemporanea tra i pini ad Altea, con piscina di 34 m² e terrazza sul tetto vista baia.",
               "specs": [("Superficie", "591 m²"), ("Terreno", "1.396 m²"), ("Interni", "4 suite · 5 bagni"), ("Plus", "Piscina 34 m² · Garage")],
               "bullets": ["Terrazza panoramica sulla baia di Altea e Sierra Helada.", "Cucina Miele, riscaldamento a pavimento e pannelli solari.", "Zona giorno aperta su piscina e giardino.", "Garage doppio, ripostiglio e venduta arredata."]},
        "sv": {"desc": "Modern villa bland tallarna i Altea, med 34 m² pool och takterrass mot bukten.",
               "specs": [("Byggyta", "591 m²"), ("Tomt", "1 396 m²"), ("Planlösning", "4 sviter · 5 badrum"), ("Fakta", "34 m² pool · Garage")],
               "bullets": ["Takterrass med utsikt över Alteabukten och Sierra Helada.", "Miele-kök, golvvärme i badrum och solpaneler.", "Öppen sällskapsyta med skjutdörrar mot pool och trädgård.", "Dubbelgarage, förråd och säljs möblerad."]}
    },
    {
        "name": "Casa Coveta", "loc": "El Campello · Coveta Fumà (1ª línea)", "price": "2.700.000 €",
        "photos": ["casa-coveta_2.jpg", "casa-coveta_1.jpg", "casa-coveta_3.jpg", "casa-coveta_2.jpg"],
        "es": {"desc": "Villa reformada en primera línea con piscina infinity y acceso privado directo a una cala.",
               "specs": [("Construcción", "335 m²"), ("Parcela", "763 m²"), ("Distribución", "5 suites · 5 baños"), ("Reforma", "2026 · 3 plantas · Sur")],
               "bullets": ["Puerta privada directa a una cala del Mediterráneo.", "Piscina infinity y terrazas al sur con vistas frontales.", "Cinco dormitorios en suite; suite principal con vestidor.", "Garaje para 2-3 coches y sala para gimnasio o cine."]},
        "en": {"desc": "Frontline renovated villa with infinity pool and private direct gate to a Mediterranean cove.",
               "specs": [("Built Area", "335 m²"), ("Plot", "763 m²"), ("Layout", "5 suites · 5 baths"), ("Renovated", "2026 · 3 floors · South")],
               "bullets": ["Private direct gate leading to a Mediterranean cove.", "Infinity pool and south-facing terraces with sea views.", "Five en-suite bedrooms; primary suite with dressing room.", "Garage for 2-3 cars plus gym, cinema or guest room."]},
        "fr": {"desc": "Villa rénovée en première ligne avec piscine à débordement et accès privé à une crique.",
               "specs": [("Surface", "335 m²"), ("Terrain", "763 m²"), ("Agencement", "5 suites · 5 sdb"), ("Rénovation", "2026 · 3 niv. · Sud")],
               "bullets": ["Accès privé direct vers une crique méditerranéenne.", "Piscine à débordement et terrasses plein sud face mer.", "Cinq suites dont suite parentale avec dressing.", "Garage 2-3 voitures et salle sport, cinéma ou invités."]},
        "nl": {"desc": "Eerstelijns gerenoveerde villa met infinity pool en privétoegang tot een baai.",
               "specs": [("Bouwopp.", "335 m²"), ("Perceel", "763 m²"), ("Indeling", "5 suites · 5 badk."), ("Renovatie", "2026 · 3 verd. · Zuid")],
               "bullets": ["Privépoort rechtstreeks naar een Mediterrane baai.", "Infinity pool en zuidgerichte terrassen met zeezicht.", "Vijf slaapkamers en-suite; hoofdslaapkamer met dressing.", "Garage voor 2-3 auto's en multifunctionele ruimte."]},
        "ru": {"desc": "Вилла на первой линии с бассейном инфинити и приватным выходом прямо в бухту.",
               "specs": [("Площадь", "335 м²"), ("Участок", "763 м²"), ("Планировка", "5 сьютов · 5 ванных"), ("Ремонт", "2026 г. · 3 эт. · Юг")],
               "bullets": ["Личная калитка с выходом к средиземноморской бухте.", "Бассейн инфинити и южные террасы с видом на море.", "Пять спален с ванными; главная с гардеробной.", "Гараж на 2-3 авто и зал для кинотеатра или фитнеса."]},
        "bg": {"desc": "Реновирана вила на първа линия с инфинити басейн и частен директен достъп до залив.",
               "specs": [("Застроена площ", "335 m²"), ("Парцел", "763 m²"), ("Разпределение", "5 суита · 5 бани"), ("Ремонт", "2026 г. · 3 ет. · Юг")],
               "bullets": ["Частна врата директно към средиземноморски залив.", "Инфинити басейн и южни тераси с фронтална морска гледка.", "Пет спални със собствени бани и дрешник.", "Гараж за 2-3 коли и зала за фитнес или кино."]},
        "it": {"desc": "Villa ristrutturata in prima linea con piscina infinity e accesso privato a una caletta.",
               "specs": [("Superficie", "335 m²"), ("Terreno", "763 m²"), ("Interni", "5 suite · 5 bagni"), ("Ristrutturata", "2026 · 3 p. · Sud")],
               "bullets": ["Cancello privato diretto verso una cala mediterranea.", "Piscina infinity e terrazze esposte a sud vista mare.", "Cinque suite; suite padronale con cabina armadio.", "Garage per 2-3 auto e sala palestra, cinema o ospiti."]},
        "sv": {"desc": "Totalrenoverad villa i första linjen med infinitypool och privat grind ner till en vik.",
               "specs": [("Byggyta", "335 m²"), ("Tomt", "763 m²"), ("Planlösning", "5 sviter · 5 badrum"), ("Renoverad", "2026 · 3 pl. · Söder")],
               "bullets": ["Privat grind direkt till en medelhavsvik.", "Infinitypool och söderterrasser med fri havsutsikt.", "Fem sovrum en-suite; master suite med klädkammare.", "Garage för 2-3 bilar samt rum för gym eller bio."]}
    }
]


def slide_cover(lang):
    u = UI[lang]
    im = Image.new("RGBA", (W, H), NAVY_D)
    bg = cover_img(os.path.join(IMGS, "casa-coveta_2.jpg"), W, H)
    im.paste(bg, (0, 0))

    # Smooth navy gradient overlay FIRST
    grad_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad_ov)
    for x in range(W):
        p = max(0.0, min(1.0, 1.0 - (x / (W * 0.95))))
        a = round(238 * (p ** 0.72) + 92)
        gd.line([(x, 0), (x, H)], fill=(16, 18, 21, min(246, a)))
    im = Image.alpha_composite(im, grad_ov)

    # Glass cards on a SEPARATE overlay so they don't punch holes in the dark gradient
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    cards = [
        (100, 725, 405, 895, u["stat1_v"], u["stat1_l"]),
        (430, 725, 760, 895, u["stat2_v"], u["stat2_l"]),
        (785, 725, 1140, 895, u["stat3_v"], u["stat3_l"]),
    ]
    for x0, y0, x1, y1, _, _ in cards:
        od.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=(24, 26, 30, 190), outline=(188, 152, 92, 130), width=2)

    od.rounded_rectangle([1205, 115, 1820, 715], radius=12, fill=(24, 26, 30, 180), outline=(188, 152, 92, 140), width=2)
    im = Image.alpha_composite(im, ov)
    dr = ImageDraw.Draw(im)

    # Left typography (Didot Serif + Gold hairline)
    dr.rectangle([100, 145, 148, 148], fill=ORANGE)
    dr.text((166, 134), u["cover_pill"].upper(), font=fnt(16, 700), fill=ORANGE)
    dr.text((100, 200), u["cover_t1"], font=serif(90, lang), fill=WHITE)
    dr.text((100, 305), u["cover_t2"], font=serif(90, lang), fill=ORANGE)
    draw_wrapped(dr, 100, 448, u["cover_sub"], fnt(27, 400), SOFT, 1000, lh=1.45)

    for x0, y0, _, _, val, lbl in cards:
        dr.text((x0 + 26, y0 + 34), val, font=serif(36, lang), fill=ORANGE)
        dr.text((x0 + 26, y0 + 96), lbl, font=fnt(19, 450), fill=WHITE)

    # Right showcase collage (3 real properties)
    pill(dr, 1235, 145, u["featured_tag"], bg=ORANGE, fg=NAVY_D, size=14)
    p1 = cover_img(os.path.join(IMGS, "casa-coveta_1.jpg"), 555, 285, radius=8)
    p2 = cover_img(os.path.join(IMGS, "casa-mirador_1.jpg"), 268, 200, radius=8)
    p3 = cover_img(os.path.join(IMGS, "casa-pinada_1.jpg"), 268, 200, radius=8)
    im.paste(p1, (1235, 198), p1)
    im.paste(p2, (1235, 498), p2)
    im.paste(p3, (1522, 498), p3)

    # Partner strip bottom-right (solid white pill, larger logos)
    dr.rounded_rectangle([1205, 738, 1820, 902], radius=12, fill=WHITE)
    remax = Image.open(os.path.join(REC, "remax-inmomas.png")).convert("RGBA")
    remax.thumbnail((255, 118), Image.LANCZOS)
    sc = Image.open(os.path.join(REC, "sc-logo.png")).convert("RGBA")
    sc.thumbnail((235, 118), Image.LANCZOS)
    im.paste(remax, (1245, 820 - remax.height // 2), remax)
    im.paste(sc, (1545, 820 - sc.height // 2), sc)
    return im.convert("RGB")


def draw_badge(dr, x, y, txt):
    fn = fnt(12, 750)
    tw = dr.textlength(txt, font=fn)
    pw = round(tw + 20)
    dr.rounded_rectangle([x - pw, y, x, y + 26], radius=6, fill=(244, 238, 226), outline=ORANGE, width=1)
    dr.text((x - pw + 10, y + 6), txt, font=fn, fill=BLUE)


def slide_index(lang, total_pages):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)
    dr.rectangle([90, 78, 134, 81], fill=ORANGE)
    dr.text((150, 68), u["idx_pill"].upper(), font=fnt(15, 700), fill=BLUE)
    dr.text((90, 112), u["idx_title"], font=serif(50, lang), fill=NAVY)

    cols, cw, ch = 4, 415, 330
    gx, gy = 30, 28
    for i, p in enumerate(PROPS):
        c, r = i % cols, i // cols
        x = 90 + c * (cw + gx)
        y = 215 + r * (ch + gy)
        dr.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=WHITE, outline=LINE, width=2)
        ph = cover_img(os.path.join(IMGS, p["photos"][0]), cw - 24, 175, radius=6)
        im.paste(ph, (x + 12, y + 12), ph)
        dr.text((x + 18, y + 196), p["name"], font=serif(26, lang), fill=NAVY)
        dr.text((x + 18, y + 234), p["loc"], font=fnt(16, 450), fill=SLATE)
        dr.text((x + 18, y + 272), p["price"], font=fnt(25, 800), fill=BLUE)
        draw_badge(dr, x + cw - 16, y + 276, u["for_sale"])

    x = 90 + 3 * (cw + gx)
    y = 215 + 1 * (ch + gy)
    dr.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=NAVY, outline=ORANGE, width=2)
    dr.text((x + 28, y + 38), "Dalia Properties", font=serif(32, lang), fill=WHITE)
    dr.text((x + 28, y + 84), "× The Spain Connection", font=fnt(20, 700), fill=ORANGE)
    dr.line([(x + 28, y + 122), (x + 110, y + 122)], fill=ORANGE, width=2)
    draw_wrapped(dr, x + 28, y + 144, u["idx_cta"], fnt(19, 450), SOFT, cw - 56, lh=1.45)
    footer(dr, im, 2, total_pages, lang)
    return im


def slide_property(p, idx, lang, total_pages):
    u = UI[lang]
    im = Image.new("RGB", (W, H), LIGHT_BG)
    dr = ImageDraw.Draw(im)
    info = p[lang]

    ph1 = cover_img(os.path.join(IMGS, p["photos"][0]), 860, 530, radius=10)
    im.paste(ph1, (90, 72), ph1)
    for k in range(3):
        pk = cover_img(os.path.join(IMGS, p["photos"][k + 1]), 272, 348, radius=8)
        im.paste(pk, (90 + k * 294, 626), pk)

    rx, rw = 990, 840
    dr.rounded_rectangle([rx, 72, rx + rw, 974], radius=12, fill=WHITE, outline=LINE, width=2)

    px = rx + 44
    py = 110
    pw = pill(dr, px, py, p["loc"], bg=NAVY, fg=WHITE, size=14)
    pill(dr, px + pw + 12, py, u["for_sale"], bg=(244, 238, 226), fg=BLUE, size=14)

    dr.text((px, 160), p["name"], font=serif(58, lang), fill=NAVY)
    dr.text((px, 234), p["price"], font=fnt(40, 800), fill=BLUE)

    y_after = draw_wrapped(dr, px, 304, info["desc"], fnt(22, 420), SLATE, rw - 88, lh=1.45)

    sy = max(y_after + 24, 398)
    bw, bh = 366, 92
    for i, (k, v) in enumerate(info["specs"]):
        bx = px + (i % 2) * (bw + 20)
        by = sy + (i // 2) * (bh + 16)
        dr.rounded_rectangle([bx, by, bx + bw, by + bh], radius=8, fill=LIGHT_BG, outline=LINE, width=1)
        dr.text((bx + 20, by + 14), k.upper(), font=fnt(13, 750), fill=BLUE)
        dr.text((bx + 20, by + 42), v, font=fnt(21, 700), fill=NAVY)

    hy = sy + 228
    dr.line([(px, hy - 14), (rx + rw - 44, hy - 14)], fill=ORANGE, width=2)
    dr.text((px, hy), u["highlights"], font=fnt(15, 750), fill=BLUE)
    hy += 36
    for b in info["bullets"]:
        dr.ellipse([px, hy + 9, px + 9, hy + 18], fill=ORANGE)
        hy = draw_wrapped(dr, px + 22, hy, b, fnt(20, 480), NAVY, rw - 106, lh=1.35) + 10

    footer(dr, im, idx + 3, total_pages, lang)
    return im


def slide_back(lang, total_pages):
    u = UI[lang]
    im = Image.new("RGBA", (W, H), NAVY)
    bg = cover_img(os.path.join(IMGS, "casa-mirador_3.jpg"), W, H)
    im.paste(bg, (0, 0))
    ov = Image.new("RGBA", (W, H), (16, 18, 21, 214))
    im = Image.alpha_composite(im, ov)
    dr = ImageDraw.Draw(im)

    pw_fn = fnt(16, 750)
    pw_w = round(dr.textlength(u["back_pill"].upper(), font=pw_fn) + 34)
    pill(dr, round((W - pw_w) / 2), 120, u["back_pill"], bg=ORANGE, fg=NAVY_D, size=16)

    tw = dr.textlength(u["back_title"], font=serif(50, lang))
    dr.text(((W - tw) / 2, 190), u["back_title"], font=serif(50, lang), fill=WHITE)

    sw = dr.textlength(u["back_sub"], font=fnt(22, 420))
    dr.text(((W - sw) / 2, 272), u["back_sub"], font=fnt(22, 420), fill=SOFT)

    dr.rounded_rectangle([430, 574, 1490, 766], radius=14, fill=WHITE)
    dr.text((480, 620), "RE/MAX Inmomás · The Spain Connection", font=fnt(30, 800), fill=NAVY)
    dr.text((480, 672), "https://thespainconnection.com/referral?ref=LOC-ALCOCEL-3UJ0", font=fnt(20, 600), fill=BLUE)

    # Prominent partner logos below contact card on Slide 10
    dr.rounded_rectangle([680, 820, 1240, 932], radius=14, fill=WHITE)
    remax = Image.open(os.path.join(REC, "remax-inmomas.png")).convert("RGBA")
    remax.thumbnail((220, 84), Image.LANCZOS)
    sc = Image.open(os.path.join(REC, "sc-logo.png")).convert("RGBA")
    sc.thumbnail((200, 84), Image.LANCZOS)
    im.paste(remax, (725, 876 - remax.height // 2), remax)
    im.paste(sc, (985, 876 - sc.height // 2), sc)

    dr.text((90, H - 52), u["footer"], font=fnt(18, 500), fill=SOFT)
    pstr = f"{total_pages:02d} / {total_pages:02d}"
    pw = dr.textlength(pstr, font=fnt(18, 700))
    dr.text((W - 90 - pw, H - 52), pstr, font=fnt(18, 700), fill=WHITE)
    return im.convert("RGB")


def build_pdf(lang):
    total = 2 + len(PROPS) + 1
    pages = [slide_cover(lang), slide_index(lang, total)]
    for i, p in enumerate(PROPS):
        pages.append(slide_property(p, i, lang, total))
    pages.append(slide_back(lang, total))

    out_path = os.path.join(PDF_DIR, UI[lang]["file"])
    os.makedirs(PDF_DIR, exist_ok=True)
    pages[0].save(out_path, "PDF", resolution=144.0, save_all=True, append_images=pages[1:])
    print(f"✅ {out_path} ({len(pages)} págs, {os.path.getsize(out_path)//1024} KB)")


if __name__ == "__main__":
    for code in UI:
        build_pdf(code)
