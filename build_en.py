#!/usr/bin/env python3
"""Genera en/index.html (versión en inglés) a partir de index.html.
Uso: python3 build_en.py  — vuelve a ejecutarlo cada vez que cambie index.html.
Los textos que no estén en el diccionario se quedan en español y se listan al final."""
import re, html, pathlib

ROOT = pathlib.Path(__file__).parent
T = {
# nav / hero
"Servicios":"Services","Oferta uñas":"Nail offer","Experiencia":"Experience","Reseñas":"Reviews","Reserva":"Book",
"Contacto":"Contact","Pide tu cita":"Book now","💅 Oferta de apertura en uñas · desde 15€ →":"💅 Nail opening offer · from €15 →",
"Hair · Barber · Beauty · Spa — Deusto, Bilbao":"Hair · Barber · Beauty · Spa — Deusto, Bilbao",
"Tu cabello,":"Your hair,","tu":"your","mejor accesorio.":"best accessory.",
"Salón unisex de belleza y bienestar personalizado. Color que cuida, barbería premium y rituales de estética, todo bajo la firma Eclipse.":
 "A unisex beauty and wellbeing salon in Bilbao. Colour that cares, a premium barber and beauty rituals, all under the Eclipse signature.",
"Reservar cita →":"Book an appointment →","Años de oficio":"Years of craft","Lun–Sáb":"Mon–Sat",
"Mujer · Hombre · Niños":"Women · Men · Kids","Color y balayage":"Colour & balayage",
# servicios
"Carta de servicios":"Our services","Todo en":"Everything in","un solo lugar":"one place",
"Uno de los salones más completos de Bilbao. Elige tu servicio y lo dejamos preparado en la reserva.":
 "One of the most complete salons in Bilbao. Pick your service and we'll have it ready in your booking.",
"Ver todas las tarifas →":"See all prices →","Cabello":"Hair","Barbería":"Barber","Estética":"Beauty","Spa y cuerpo · pronto":"Spa & body · soon",
"Color y mechas":"Colour & highlights","Tintes veganos":"Vegan dyes",
"Babylights, balayage, técnica de color en raíz, brillos y matiz. Coloración que nutre mientras tiñe.":
 "Babylights, balayage, root colour, gloss and toner. Colour that nourishes while it dyes.",
"Reservar →":"Book →","Corrección de color":"Colour correction","Decoloración cuidada":"Gentle bleaching",
"Decoloración y tintes que hidratan, nutren y protegen la hebra. Recuperamos el tono que buscas sin castigar el cabello.":
 "Bleach and dyes that hydrate, nourish and protect each strand. We get the shade you want without damaging your hair.",
"Botox capilar":"Hair botox","Tratamiento":"Treatment",
"Reparación, nutrición e hidratación profunda para cabellos secos o sin brillo.":"Deep repair, nourishment and hydration for dry or dull hair.",
"Alisados naturales":"Natural straightening","Antifrizz":"Anti-frizz",
"Alisados y tratamientos antifrizz de base natural, con keratina, para un liso con movimiento y brillo.":
 "Natural straightening and anti-frizz treatments with keratin, for smooth hair with movement and shine.",
"Corte y peinado":"Cut & style","Mujer":"Women",
"Cortes, cambios de look y peinados de evento. Te asesoramos según tu rostro y tu rutina.":
 "Cuts, makeovers and event styling. We advise you based on your face shape and routine.",
"Spa capilar japonés":"Japanese head spa","Muy pronto":"Coming soon",
"Ritual de purificación, masaje y brillo para el cuero cabelludo y la fibra.":"A cleansing, massage and shine ritual for scalp and hair.",
"Corte + lavado":"Cut + wash","Con bebida":"Drink included",
"Corte clásico, moderno o a tijera, degradados limpios y textura natural. Incluye lavado y bebida de cortesía.":
 "Classic, modern or scissor cuts, clean fades and natural texture. Wash and a complimentary drink included.",
"Barba":"Beard","Navaja":"Straight razor",
"Perfilado y arreglo de barba, afeitado a navaja e hidratación profunda.":"Beard shaping and trim, straight-razor shave and deep hydration.",
"Coloración masculina":"Men's colour","Con cita":"By appointment","Color y cobertura de canas para cabello y barba.":"Colour and grey coverage for hair and beard.",
"Niños y bebés":"Kids & babies","Corte para los más pequeños, con calma y paciencia.":"Haircuts for little ones, with calm and patience.",
"Pestañas pelo a pelo":"Classic lash extensions","Extensiones":"Extensions",
"Una mirada más definida y natural, para olvidarte del rímel.":"A defined, natural look, so you can forget about mascara.",
"Cejas":"Brows","Diseño de cejas con henna, tinte y laminado.":"Brow design with henna, tint and lamination.",
"Manicura":"Manicure","Manos":"Hands","Manicura, gel, acrílico y nail art. Tu momento de terapia.":"Manicure, gel, acrylic and nail art. Your moment of therapy.",
"Pedicura":"Pedicure","Pies":"Feet","Pedicura completa con esmaltado normal o semipermanente, para unos pies cuidados y bonitos.":
 "Full pedicure with regular or gel polish, for beautiful, well-cared-for feet.",
"Depilación con cera":"Waxing","Facial y corporal":"Face & body","Especialistas en cera, facial y corporal.":"Waxing specialists, face and body.",
"Faciales":"Facials","Piel":"Skin","Hidratación, antiedad y limpieza profunda.":"Hydrating, anti-ageing and deep-cleansing facials.",
"Maquillaje":"Make-up","Eventos":"Events","Social, novias y eventos.":"Occasion, bridal and event make-up.",
"Masajes":"Massages","Relajantes, terapéuticos y descontracturantes.":"Relaxing, therapeutic and deep-tissue.",
"Maderoterapia":"Wood therapy","Drenaje linfático y modelado corporal.":"Lymphatic drainage and body sculpting.",
# oferta
"Oferta limitada por apertura":"Limited opening offer","Uñas de":"Brand-new","estreno":"nails",
"Celebramos la apertura de nuestro espacio de uñas con precios especiales. Plazas limitadas.":
 "We're celebrating the opening of our nail space with special prices. Limited spots.",
"Reservar oferta →":"Book the offer →","Manicura semipermanente":"Gel manicure",
"Incluye refuerzo, decorado, limpieza y masaje.":"Includes strengthening, nail art, cleaning and massage.",
"Manicura tradicional":"Classic manicure","Manos &amp; pies semipermanente":"Gel hands &amp; feet",
"Limpieza de manos &amp; pies":"Hands &amp; feet care","Sin esmaltar.":"No polish.",
"Manos semipermanente estudiantes":"Student gel manicure","Los jueves. Trae tu carnet de estudiante.":"Thursdays. Bring your student card.",
"Oferta amig@":"Friend offer","Paga un servicio y el de tu acompañante sale a mitad de precio.":"Pay for one service and your friend's is half price.",
# tarifas
"Tarifas":"Prices","Precios":"Clear","claros":"prices",
"Algunos servicios varían según el largo del cabello. En uñas, mira también la":"Some services depend on hair length. For nails, also see the",
"oferta de apertura":"opening offer","Color":"Colour","Lavar + peinar":"Wash + blow-dry","Lavar + peinar, pelo largo":"Wash + blow-dry, long hair",
"Lavar + peinar + mascarilla":"Wash + blow-dry + mask","Peinado":"Styling","Peinado largo":"Styling, long hair","Peinado XL":"Styling XL","Peinado XXXL":"Styling XXXL",
"Corte dama":"Women's cut","Cortar + secado exprés":"Cut + quick dry","Cortar + peinar":"Cut + blow-dry","Corte + hidratación":"Cut + hydration",
"Corte de flequillo":"Fringe trim","Recogido":"Updo","Tinte completo":"Full colour","Tinte completo +":"Full colour +","Tinte + peinado":"Colour + blow-dry",
"Tinte + corte + peinar":"Colour + cut + blow-dry","Suplemento tinte":"Extra colour","Suplemento tinte, pelo largo":"Extra colour, long hair","Matiz":"Toner",
"Frontales":"Face-framing highlights","Mechas, pelo corto":"Highlights, short hair","Mechas, pelo largo":"Highlights, long hair","Mechas parciales":"Partial highlights",
"Decoloración total":"Full bleach","Tratamientos":"Treatments","Moldeado":"Perm","Keratina":"Keratin","Corte":"Cut","Corte y perfilado":"Cut + shape-up",
"Corte + barba":"Cut + beard","Bebé":"Baby","Papá e hijo":"Dad &amp; son","Papá e hijo deluxe":"Dad &amp; son deluxe","Bono 5 cortes":"5-cut pass",
"Uñas":"Nails","Limpieza rusa o manicura":"Russian manicure","Limar + cortar":"File + trim","Manicura semipermanente S":"Gel manicure S",
"Manicura semipermanente M":"Gel manicure M","Manicura semipermanente full deco":"Gel manicure full art","Pedicura semipermanente":"Gel pedicure",
"Softgel full deco":"Softgel full art","Relleno softgel":"Softgel infill","Retirada":"Removal","Reparación de uña":"Nail repair",
"Mentón":"Chin","Entrecejo":"Between brows","Labio superior":"Upper lip","Nariz":"Nose","Orejas":"Ears","Axilas":"Underarms","Medios brazos":"Half arms",
"Ingles":"Bikini line","Pechos":"Chest","Brazos enteros":"Full arms","Medias piernas":"Half legs","Pubis":"Full bikini","Espalda":"Back","Piernas enteras":"Full legs",
"Maquillaje sencillo":"Simple make-up","Maquillaje social":"Occasion make-up",
# valores / experiencia
"Cuidar antes que transformar":"Care before change",
"Tratamientos naturales, tintes veganos y orgánicos. Un cabello sano es la inversión más inteligente.":"Natural treatments, vegan and organic dyes. Healthy hair is the smartest investment.",
"Producto profesional":"Professional products","Usamos marcas profesionales para que el color dure y la fibra se mantenga fuerte.":"We use professional brands so colour lasts and hair stays strong.",
"Atención personalizada":"Personal attention","Te escuchamos antes de empezar. Cada visita se adapta a ti, a tu cabello y a tu tiempo.":"We listen before we start. Every visit adapts to you, your hair and your time.",
"La experiencia":"The experience","Cada visita,":"Every visit,","un":"a","ritual.":"ritual.",
"Entras con ganas de un cambio y sales con tu mejor versión. Profesionales expertos, producto premium y un ambiente pensado para que disfrutes cada minuto.":
 "Come in wanting a change and leave as your best self. Expert professionals, premium products and a space designed for you to enjoy every minute.",
"Ambiente premium":"Premium setting","Espacio íntimo y cuidado":"An intimate, cared-for space","Bebida de cortesía":"Complimentary drink",
"Mientras te atendemos":"While we look after you","Cita prioritaria":"Priority booking","Reserva online en un minuto":"Book online in a minute",
"Puntualidad":"Punctuality","Respetamos tu tiempo":"We respect your time",
# reseñas
"Reseñas en Google":"Google reviews","Lo dicen":"In their","ellos":"words","15 reseñas en Google":"15 reviews on Google",
"Leer reseñas →":"Read reviews →","Deja la tuya":"Leave yours",
"«El trato espectacular y muy buen servicio. Salgo renovada!»":"«Amazing treatment and great service. I leave feeling brand new!» (translated)",
"Marina G. · reseña de 5 estrellas en Google":"Marina G. · 5-star review on Google","Mónica,":"Mónica,",
"la más nombrada: 7 de las 15 reseñas hablan de ella.":"the most mentioned: 7 of the 15 reviews talk about her.",
"El pelo:":"The hair:","cortes, color y buenos consejos para cuidarlo.":"cuts, colour and good advice on caring for it.",
"La atención:":"The service:","un trato cercano y profesional.":"warm and professional.",
"Nota y número de reseñas a 14 de diciembre de 2026. Publicadas por usuarios de Google, que no las verifica.":
 "Rating and review count as of 14 December 2026. Posted by Google users; Google does not verify them.",
# reserva
"Agenda":"Booking","Pide tu":"Book your","cita":"appointment",
"Elige servicio, día y hora. Tu cita queda registrada en nuestra agenda y te la confirmamos por WhatsApp en minutos.":
 "Choose service, day and time. Your appointment goes straight into our diary and we confirm it on WhatsApp within minutes. We speak English.",
"Elige servicio, día y hora.":"Choose service, day and time.","Te confirmamos por WhatsApp.":"We confirm on WhatsApp.","Ven y disfruta la experiencia.":"Come and enjoy the experience.",
"Tu nombre":"Your name","Teléfono (opcional)":"Phone (optional)","Servicios (puedes elegir varios)":"Services (choose as many as you like)",
"Añade un servicio":"Add a service","Alisado / antifrizz":"Straightening / anti-frizz","Barbería: corte + lavado":"Barber: cut + wash","Barbería: barba":"Barber: beard",
"Barbería: coloración":"Barber: colour","Barbería: niños y bebés":"Barber: kids &amp; babies","Extensiones de pestañas":"Lash extensions",
"Manicura semipermanente (oferta)":"Gel manicure (offer)","Manicura tradicional (oferta)":"Classic manicure (offer)",
"Manos &amp; pies semipermanente (oferta)":"Gel hands &amp; feet (offer)","Limpieza manos &amp; pies (oferta)":"Hands &amp; feet care (offer)",
"Manos semipermanente estudiantes (oferta)":"Student gel manicure (offer)","Depilación":"Waxing","Facial":"Facial","Otro / no estoy seguro":"Other / not sure",
"Día":"Day","Hora":"Time","Elige primero el día.":"Choose a day first.","Notas (opcional)":"Notes (optional)","Reservar por WhatsApp":"Book on WhatsApp",
"Se abre WhatsApp con tu cita escrita: solo tienes que pulsar Enviar. En el ordenador se abre WhatsApp Web, sin instalar nada. Usamos tus datos solo para gestionar la cita.":
 "WhatsApp opens with your booking already written: just press Send. On a computer it opens WhatsApp Web, nothing to install. We only use your details to manage your appointment.",
# contacto
"Te":"See","esperamos":"you soon","Dónde":"Where",
"Entrada por Av. Madariaga · 48014 Deusto, Bilbao. Edificio azul, en los bajos, junto al bar KuKu.":
 "Entrance on Av. Madariaga · 48014 Deusto, Bilbao. Blue building, ground floor, next to KuKu bar.",
"Cómo llegar →":"Get directions →","Horario":"Opening hours","Abierto todos los días":"Open every day","Lun – Sáb":"Mon – Sat","Domingo":"Sunday",
"Con cita previa":"By appointment","De lunes a sábado, con o sin cita previa.":"Monday to Saturday, walk-ins welcome.",
"Habla con nosotros":"Talk to us","Móvil · llamada o WhatsApp":"Mobile · call or WhatsApp","Teléfono fijo":"Landline","Pulsa un número para llamar":"Tap a number to call",
}
ATTR = {
"5 de 5 estrellas":"5 out of 5 stars","Categorías":"Categories","Corte de pelo en el salón":"Haircut at the salon",
"Eclipse Luxury Beauty Salon, inicio":"Eclipse Luxury Beauty Salon, home","Escríbenos por WhatsApp":"Message us on WhatsApp",
"Foto anterior":"Previous photo","Foto siguiente":"Next photo","Interior del salón Eclipse":"Inside Eclipse salon",
"Largo de pelo, color actual, alergias…":"Hair length, current colour, allergies…","Lo que más destacan las reseñas":"What reviews mention most",
"Manicura semipermanente en negro y carey":"Black and tortoiseshell gel manicure","Melena castaña con ondas y brillo":"Glossy wavy brown hair",
"Menú":"Menu","Nombre y apellido":"First and last name","Nuestros servicios":"Our services","Perfilado de barba a navaja":"Straight-razor beard shaping","Principal":"Main",
}
JS = [
('"Elige primero el día."','"Choose a day first."'),
('Elige primero el día.','Choose a day first.'),
('Hoy ya no quedan horas. Elige otro día.','No times left today. Please choose another day.'),
('Los domingos atendemos solo con cita previa: espera nuestra confirmación por WhatsApp.','On Sundays we work by appointment only: wait for our WhatsApp confirmation.'),
('Hola Eclipse ✨ Quiero reservar:','Hi Eclipse ✨ I would like to book (English):'),
('} a las ${hour}','} at ${hour}'),
('Abriendo WhatsApp… Pulsa Enviar para confirmar tu cita.','Opening WhatsApp… Press Send to confirm your appointment.'),
('"Añade un servicio"','"Add a service"'),("'Añade un servicio'","'Add a service'"),
('Añadir otro servicio','Add another service'),
('Completa nombre, al menos un servicio, día y hora.','Please fill in your name, at least one service, day and time.'),
('Ese día ya ha pasado. Elige otro.','That day has passed. Please choose another.'),
('Revisa el teléfono: debe tener al menos 9 cifras.','Check the phone number: it needs at least 9 digits.'),
('"Barbería premium"','"Premium barber"'),('"Nuestro salón"','"Our salon"'),('"Manicura y pedicura"','"Manicure & pedicure"'),
('"Color y balayage"','"Colour & balayage"'),('"Corte y peinado"','"Cut & style"'),
('"Foto "+','"Photo "+'),('"es-ES"','"en-GB"'),
]
HEAD_EN = {
"title":"Eclipse Luxury Beauty Salon · Hair salon, barber &amp; beauty in Bilbao (Deusto)",
"desc":"English-friendly unisex salon in Deusto, Bilbao: colour &amp; balayage, haircuts, hair botox, barber, lash extensions, manicure, pedicure, waxing and facials. Book online.",
"ogt":"Eclipse Luxury Beauty Salon · Hair &amp; beauty salon in Bilbao","ogd":"Hair · Barber · Beauty · Spa in Deusto, Bilbao. Book your appointment.",
}

def main():
    s = (ROOT / "index.html").read_text()
    missing = set()
    head, body = s.split("<body", 1)
    # textos visibles
    def tx(m):
        raw = m.group(1); k = raw.strip()
        if not k or k.startswith("{") or not re.search(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]", k): return m.group(0)
        if k in T: return ">" + raw.replace(k, T[k]) + "<"
        m2 = re.fullmatch(r"(\d+) servicios", k)
        if m2: return ">" + raw.replace(k, m2.group(1) + " services") + "<"
        if k.startswith("desde "): return ">" + raw.replace(k, "from " + k[6:]) + "<"
        if re.search(r"[a-záéíóúñ]{3}", k): missing.add(k)
        return m.group(0)
    parts = re.split(r"(<script.*?</script>|<style.*?</style>)", body, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r">([^<]+)<", tx, parts[i])
        parts[i] = re.sub(r'(alt|aria-label|placeholder|title)="([^"]+)"', lambda m: f'{m.group(1)}="{ATTR.get(m.group(2), m.group(2))}"', parts[i])
        # valores de opciones que el JS usa en el mensaje
        parts[i] = re.sub(r'data-s="([^"]+)"', lambda m: f'data-s="{T.get(m.group(1).replace("&","&amp;"), m.group(1)).replace("&amp;","&")}"', parts[i])
    for i in range(1, len(parts), 2):
        for a, b in JS: parts[i] = parts[i].replace(a, b)
    body = "".join(parts)
    # cabecera
    head = head.replace('<html lang="es">', '<html lang="en">')
    head = re.sub(r"<title>.*?</title>", f"<title>{HEAD_EN['title']}</title>", head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{HEAD_EN["desc"]}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{HEAD_EN["ogt"]}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{HEAD_EN["ogd"]}">', head)
    head = head.replace('content="es_ES"', 'content="en_GB"')
    head = head.replace('<link rel="canonical" href="https://eclipsesalon.es/">', '<link rel="canonical" href="https://eclipsesalon.es/en/">')
    head = head.replace('"url":"https://eclipsesalon.es/"', '"url":"https://eclipsesalon.es/en/"')
    out = head + "<body" + body
    out = out.replace('href="/en/" hreflang="en" class="lang">EN<', 'href="/" hreflang="es" class="lang">ES<')
    out = re.sub(r'(src|href)="assets/', r'\1="../assets/', out)
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(out)
    print("en/index.html listo.", "Sin traducir:" if missing else "", *sorted(missing), sep="\n  ")

if __name__ == "__main__":
    main()
