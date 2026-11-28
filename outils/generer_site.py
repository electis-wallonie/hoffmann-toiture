#!/usr/bin/env python3
"""Génère la page d'accueil et les 4 pages de services du site Hoffmann Toiture.
Modifier les textes ici, puis lancer : python3 outils/generer_site.py
Les fichiers sont écrits dans site-web/."""
import os, urllib.parse
OUT = os.path.join(os.path.dirname(__file__), '..', 'site-web')
TEL = '06 72 44 92 46'; TEL_LINK = 'tel:0672449246'
WA_NUM = '33672449246'
RED = '#D62828'; GREEN = '#128C4A'

def ic(paths, size=20, color='currentColor', w=2, fill='none'):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'
PHONE = '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>'
CHECK = '<path d="M20 6 9 17l-5-5"/>'
SHIELD = '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'
CAM = '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>'
CLOCK = '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'
TRUCK = '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.62L18.3 9.38A1 1 0 0 0 17.52 9H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>'
PIN = '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>'
STAR = '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>'
ARROW = '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>'
stars = lambda s=14: '<span class="stars">' + ic(STAR, s, '#F5B301', 2, '#F5B301') * 5 + '</span>'
HOUSE = f'<svg width="36" height="36" viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="6" fill="#26313D"/><path d="M7 17 17 8l10 9" fill="none" stroke="{RED}" stroke-width="3" stroke-linejoin="round"/><path d="M11 15v10h12V15" fill="none" stroke="#fff" stroke-width="3"/></svg>'
wa = lambda msg: 'https://wa.me/' + WA_NUM + '?text=' + urllib.parse.quote(msg)

SERVICES = [
    ('fuite-toiture.html', 'images/reparation-fuite.jpg', 'Fuite et réparation', 'Tuiles cassées, infiltration, plafond taché : on vient voir rapidement.'),
    ('renovation-toiture.html', 'images/renovation-tuiles.jpg', 'Rénovation de toiture', 'Réfection complète, remplacement des tuiles et des ardoises.'),
    ('gouttieres-zinguerie.html', 'images/zinguerie-noue.jpg', 'Gouttières et zinguerie', 'Gouttières, chéneaux, noues, cheminées : pose et réparation.'),
    ('ravalement-facade.html', 'images/facade-renovee.jpg', 'Façade et ravalement', 'Nettoyage, ravalement et peinture de façade à la nacelle.'),
]
JOBS = ['Fuite / infiltration', 'Rénovation de toiture', 'Gouttières / zinguerie', 'Façade / ravalement', 'Démoussage / nettoyage', 'Autre']
GALLERY = [('ravalement-pierre.jpg', 'Ravalement de façade en pierre'), ('refection-toiture.jpg', 'Réfection de toiture'),
           ('zinguerie-pignon.jpg', 'Zinguerie sur pignon'), ('facade-jaune.jpg', 'Façade remise à neuf'),
           ('ravalement-echafaudage.jpg', 'Ravalement sous échafaudage'), ('faitage-ardoises.jpg', 'Faîtage et ardoises'),
           ('toiture-tuiles.jpg', 'Rénovation en tuiles'), ('lucarne-zinc.jpg', 'Lucarne habillée en zinc')]
REVIEWS = [('J’ai appelé pour une réparation de gouttière sur une maison, j’ai été dépanné dans la journée.', 'Fabio R.'),
           ('Couvreur sérieux qui est intervenu rapidement pour un diagnostic avec photos et vidéos à l’appui. Remise en état du faîtage.', 'Florian M.')]
CITIES = ['Aulnay-sous-Bois', 'Sevran', 'Villepinte', 'Tremblay-en-France', 'Le Blanc-Mesnil', 'Livry-Gargan', 'Bondy', 'Drancy',
          'Bobigny', 'Gonesse', 'Chelles', 'Montreuil', 'Noisy-le-Grand', 'Paris']

def head(title, desc, page):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Oswald:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>
<body data-page="{page}">
<div class="topbar">{stars(12)}5/5 sur Google · Assurance décennale<span class="long"> · Basés à Aulnay-sous-Bois</span></div>
<header class="header"><div class="wrap">
<a class="logo" href="index.html" aria-label="Hoffmann Toiture, accueil">{HOUSE}<span><b>Hoffmann</b><small>Toiture · Aulnay-sous-Bois</small></span></a>
<nav class="nav" aria-label="Services">''' + ''.join(f'<a href="{s[0]}">{n}</a>' for s, n in zip(SERVICES, ['Fuites', 'Rénovation', 'Gouttières', 'Façade'])) + '''<a href="index.html#realisations">Réalisations</a></nav>
<div class="header-cta">''' + f'<a class="btn btn-red" href="{TEL_LINK}">{ic(PHONE, 17, "#fff")}<span>Appeler</span></a><a class="btn btn-green wa" href="{wa("Bonjour, je souhaite un devis.")}" target="_blank" rel="noopener">{ic(CAM, 17, "#fff")}WhatsApp</a>' + '''</div>
</div></header>
'''

def form(selected, page):
    opts = ''.join(f'<option{" selected" if j == selected else ""}>{j}</option>' for j in JOBS)
    return f'''<form class="card-form" data-devis novalidate>
<div class="form-body" style="display:flex;flex-direction:column;gap:11px">
<div class="title"><b>Devis gratuit</b><span>30 secondes</span></div>
<div class="who"><img src="images/peter.jpg" alt="Peter Hoffmann" width="44" height="44"><div><b>C’est Peter qui vous rappelle</b><br><span>Gérant de Hoffmann Toiture</span></div></div>
<label class="field">Vos travaux<select name="travaux" data-check required>{opts}</select></label>
<div class="grid2"><label class="field">Prénom<input name="prenom" autocomplete="given-name" placeholder="Prénom" data-check required></label>
<label class="field">Code postal<input name="code_postal" inputmode="numeric" autocomplete="postal-code" placeholder="93600" pattern="[0-9]{{5}}" maxlength="5" data-check required></label></div>
<label class="field">Téléphone<input name="telephone" type="tel" autocomplete="tel" placeholder="06 12 34 56 78" pattern="[0-9 +.()\\-]{{10,20}}" data-check required></label>
<div class="hp" aria-hidden="true"><label>Ne pas remplir<input name="site_web" tabindex="-1" autocomplete="off"></label></div>
<div class="form-error" role="alert" hidden></div>
<button class="btn btn-red btn-lg" type="submit">Recevoir mon devis gratuit</button>
<div class="form-note">{ic(SHIELD, 14, "#4B5563")}Sans engagement · rappel dans la journée</div>
<p class="form-legal">En envoyant ce formulaire, vous acceptez d’être recontacté au sujet de votre projet. Vos données ne sont ni revendues ni transmises à des tiers. <a href="confidentialite.html">Confidentialité</a></p>
</div>
<div class="form-done" hidden><div class="ok">{ic(CHECK, 30, GREEN, 3)}</div><b>C’est envoyé&#160;!</b><p>On vous rappelle dans la journée pour caler la visite. Pour une urgence, appelez directement le <a href="{TEL_LINK}"><b>{TEL}</b></a>.</p></div>
</form>'''

def services_block(title='Quel est votre besoin&#160;?', kicker='Nos services'):
    cards = ''.join(f'<a class="svc" href="{h}"><img src="{img}" alt="" loading="lazy"><span><b>{t}</b><em>{d}</em><i>Voir et demander un devis {ic(ARROW, 14, RED, 2.5)}</i></span></a>' for h, img, t, d in SERVICES)
    return f'<section class="section bg-light"><div class="wrap"><div class="kicker">{kicker}</div><h2 class="h2">{title}</h2><div class="svc-list">{cards}</div></div></section>'

def trust():
    items = [(SHIELD, 'Assurance décennale', 'Attestations jointes au devis'), (TRUCK, 'Camion nacelle', 'Sans abîmer vos tuiles ni votre jardin'), (PIN, '30 km autour d’Aulnay', 'Basés place de l’Hôtel de Ville')]
    return '<div class="wrap"><div class="trust">' + ''.join(f'<div><span class="ic">{ic(p, 22, RED)}</span><span>{t}<small>{s}</small></span></div>' for p, t, s in items) + '</div></div>'

def pair(av, ap, cap):
    return f'''<figure class="ba"><div class="pair"><div><img src="images/{av}" alt="Avant : {cap}" loading="lazy"><span class="tag">AVANT</span></div><div><img src="images/{ap}" alt="Après : {cap}" loading="lazy"><span class="tag after">APRÈS</span></div></div><figcaption>{cap}</figcaption></figure>'''

def reviews_block():
    rv = ''.join(f'<div class="review">{stars(14)}<p>« {t} »</p><small>{n} · avis Google</small></div>' for t, n in REVIEWS)
    return f'''<section class="section bg-light"><div class="wrap split"><div style="display:flex;flex-direction:column;gap:10px"><div class="kicker">Avis clients</div><div class="rating"><b>5/5</b><div>{stars(18)}<span>Note sur Google</span></div></div></div><div class="reviews">{rv}</div></div></section>'''

def whatsapp_block(title, img, msg):
    return f'''<section class="section bg-wa"><div class="wrap split"><div style="display:flex;flex-direction:column;gap:14px"><div class="kicker wa">Le plus simple</div><h2 class="h2">{title}</h2>
<p class="muted" style="margin:0;font-size:16px;line-height:1.55">Toit, plafond, gouttière ou façade : envoyez une photo sur WhatsApp. Notre équipe regarde, vous donne un premier avis et cale la visite.</p>
<a class="btn btn-green btn-lg" href="{wa(msg)}" target="_blank" rel="noopener">{ic(CAM, 19, "#fff")}Envoyer ma photo sur WhatsApp</a></div>
<div class="chat" aria-hidden="true"><div class="me"><img src="{img}" alt=""><p>{msg}</p></div><div class="them">Bonjour, merci pour la photo. On passe voir quand pour vous&#160;?</div><small>Exemple de conversation</small></div></div></section>'''

def cities_block():
    return '<section class="section"><div class="wrap"><div class="kicker">Zone d’intervention</div><h2 class="h2">Aulnay-sous-Bois et 30 km autour</h2><div class="cities">' + ''.join(f'<span>{c}</span>' for c in CITIES) + '</div></div></section>'

def cta(title, sub):
    return f'''<section class="section cta-red"><div class="wrap"><div style="display:flex;flex-direction:column;gap:8px"><h2 class="h2" style="color:#fff">{title}</h2><p>{sub}</p></div>
<div class="btn-row"><a class="btn btn-white btn-lg" href="#devis">Demander mon devis {ic(ARROW, 18, RED, 2.5)}</a><a class="btn btn-dark btn-lg" href="{TEL_LINK}">{ic(PHONE, 18, "#fff")}{TEL}</a></div></div></section>'''

def foot(wa_msg):
    return f'''<footer class="footer"><div class="wrap"><b>HOFFMANN TOITURE</b><div>7 place de l’Hôtel de Ville, 93600 Aulnay-sous-Bois</div><div><a href="{TEL_LINK}">{TEL}</a> · <a href="mailto:piterhoffemann@gmail.com">piterhoffemann@gmail.com</a></div>
<div class="links"><a href="index.html">Accueil</a>''' + ''.join(f'<a href="{h}">{t}</a>' for h, _, t, _ in SERVICES) + f'''<a href="confidentialite.html">Confidentialité</a><button type="button" data-cookie-settings>Gérer les cookies</button></div></div></footer>
<div class="sticky"><a class="sq" style="background:{RED}" href="{TEL_LINK}" aria-label="Appeler">{ic(PHONE, 20, "#fff")}</a><a class="sq" style="background:{GREEN}" href="{wa(wa_msg)}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic(CAM, 20, "#fff")}</a><a class="btn btn-dark main" href="#devis">Devis gratuit {ic(ARROW, 17, "#fff", 2.5)}</a></div>
<div class="cookie-banner" id="cookie-banner" role="dialog" aria-label="Cookies" hidden><p>Nous utilisons des cookies de mesure Google Ads et Facebook (pixel Meta) pour savoir combien de demandes de devis viennent de nos publicités. Ils ne sont déposés que si vous les acceptez.</p><div class="cookie-actions"><button type="button" data-cookie-refuse>Refuser</button><button type="button" data-cookie-accept>Accepter</button></div></div>
<script src="js/site.js"></script>
</body>
</html>
'''

def hero(img, badge, h1a, h1b, sub, job, page, wa_msg, white_badge=False):
    return f'''<section class="hero"><img class="hero-bg" src="{img}" alt="" fetchpriority="high"><div class="wrap">
<div class="hero-text"><span class="badge{' white' if white_badge else ''}">{badge}</span>
<h1>{h1a}<br><span class="hl">{h1b}</span></h1><p>{sub}</p>
<div class="btn-row"><a class="btn btn-red" href="{TEL_LINK}">{ic(PHONE, 18, "#fff")}Appeler</a><a class="btn btn-green" href="{wa(wa_msg)}" target="_blank" rel="noopener">{ic(CAM, 18, "#fff")}WhatsApp</a></div></div>
<div class="hero-form" id="devis">{form(job, page)}</div>
</div></section>'''

# ---------- Pages de services
PAGES = [
    dict(file='fuite-toiture.html', page='Fuite', title='Fuite de toiture à Aulnay-sous-Bois – Réparation rapide | Hoffmann Toiture',
         desc='Fuite de toiture, tuiles cassées, infiltration ? Hoffmann Toiture intervient à Aulnay-sous-Bois et dans un rayon de 30 km. Rappel dans la journée, devis gratuit.',
         img='images/toiture-pendant.jpg', badge=ic(CLOCK, 14, '#fff') + 'Rappel dans la journée', h1a='Fuite de toiture&#160;?', h1b='On vient voir.',
         sub='Tuiles cassées, infiltration, plafond taché : l’équipe Hoffmann Toiture vous rappelle et cale la visite.', job=JOBS[0],
         wa_msg='Bonjour, j’ai une fuite au plafond depuis la pluie, vous pouvez passer ?', wa_img='images/toiture-pendant.jpg', wa_title='Envoyez une photo de votre toit',
         ba=('cheminee-avant.jpg', 'cheminee-apres.jpg', 'Abergement de cheminée refait en zinc')),
    dict(file='renovation-toiture.html', page='Rénovation', title='Rénovation de toiture à Aulnay-sous-Bois – Devis gratuit | Hoffmann Toiture',
         desc='Rénovation et réfection de toiture à Aulnay-sous-Bois et dans un rayon de 30 km : tuiles, ardoises, zinguerie. Devis détaillé et gratuit, assurance décennale.',
         img='images/toiture-apres.jpg', badge=ic(CLOCK, 14, '#fff') + 'Devis gratuit sur place', h1a='Rénovation de toiture', h1b='Devis gratuit.',
         sub='Réfection complète, remplacement des tuiles, zinguerie : un devis détaillé, poste par poste.', job=JOBS[1],
         wa_msg='Bonjour, ma toiture est ancienne, je voudrais un devis pour la refaire.', wa_img='images/toiture-echelle.jpg', wa_title='Envoyez une photo de votre toit',
         ba=('cheminee-avant.jpg', 'cheminee-apres.jpg', 'Abergement de cheminée refait en zinc')),
    dict(file='gouttieres-zinguerie.html', page='Gouttières', title='Gouttières et zinguerie à Aulnay-sous-Bois – Devis gratuit | Hoffmann Toiture',
         desc='Pose, remplacement et réparation de gouttières, chéneaux, noues et cheminées en zinc à Aulnay-sous-Bois et dans un rayon de 30 km. Devis gratuit.',
         img='images/zinguerie-noue.jpg', badge=ic(CLOCK, 14, '#fff') + 'Devis gratuit sur place', h1a='Gouttières et zinguerie', h1b='Devis gratuit.',
         sub='Gouttières qui fuient ou débordent, chéneaux, noues, cheminées : pose, remplacement et réparation.', job=JOBS[2],
         wa_msg='Bonjour, ma gouttière déborde quand il pleut, vous pouvez regarder ?', wa_img='images/zinguerie-noue.jpg', wa_title='Envoyez une photo de votre gouttière',
         ba=('cheminee-avant.jpg', 'cheminee-apres.jpg', 'Abergement de cheminée refait en zinc')),
    dict(file='ravalement-facade.html', page='Façade', title='Ravalement de façade à Aulnay-sous-Bois – Devis gratuit | Hoffmann Toiture',
         desc='Nettoyage, ravalement et peinture de façade à Aulnay-sous-Bois et dans un rayon de 30 km, avec notre camion nacelle. Devis gratuit.',
         img='images/ravalement-apres.jpg', badge=ic(CLOCK, 14, '#fff') + 'Devis gratuit sur place', h1a='Ravalement de façade', h1b='Devis gratuit.',
         sub='Nettoyage, ravalement et peinture de façade, avec notre nacelle pour travailler en hauteur en sécurité.', job=JOBS[3],
         wa_msg='Bonjour, ma façade est abîmée, vous pouvez me faire un devis ?', wa_img='images/facade-avant.jpg', wa_title='Envoyez une photo de votre façade',
         ba=('facade-pierre-avant.jpg', 'facade-pierre-apres.jpg', 'Nettoyage d’une façade en pierre')),
]
for p in PAGES:
    html = head(p['title'], p['desc'], p['page'])
    html += hero(p['img'], p['badge'], p['h1a'], p['h1b'], p['sub'], p['job'], p['page'], p['wa_msg'])
    html += services_block('Une seule entreprise pour votre toit et votre façade', 'Tout ce qu’on fait')
    html += whatsapp_block(p['wa_title'], p['wa_img'], p['wa_msg'])
    html += f'<section class="section"><div class="wrap"><div class="kicker">Nos chantiers</div><h2 class="h2">Avant / après</h2><div class="ba-list">{pair(*p["ba"])}{pair("facade-pierre-avant.jpg","facade-pierre-apres.jpg","Nettoyage d’une façade en pierre") if p["ba"][0]!="facade-pierre-avant.jpg" else pair("cheminee-avant.jpg","cheminee-apres.jpg","Abergement de cheminée refait en zinc")}</div></div></section>'
    html += trust() + reviews_block()
    html += cta('Un devis gratuit, sans engagement', 'On vient voir et on vous explique tout, poste par poste.')
    html += cities_block() + foot(p['wa_msg'])
    open(os.path.join(OUT, p['file']), 'w').write(html)

# ---------- Accueil
WA_HOME = 'Bonjour, je souhaite un devis.'
html = head('Hoffmann Toiture – Couvreur à Aulnay-sous-Bois (93) | Toiture, zinguerie, façade',
            'Hoffmann Toiture, entreprise de couverture à Aulnay-sous-Bois (93) : réparation de fuites, rénovation de toiture, gouttières et zinguerie, ravalement de façade. Intervention dans un rayon de 30 km. Devis gratuit.', 'Accueil')
html += hero('images/toiture-echelle.jpg', stars(12) + '5/5 sur Google', 'Votre couvreur à Aulnay-sous-Bois', 'Devis gratuit.',
             'Toiture, zinguerie et façade : une entreprise familiale équipée de son propre camion nacelle, qui intervient dans un rayon de 30 km.',
             JOBS[0], 'Accueil', WA_HOME, white_badge=True)
html += services_block() + trust()
gal = ''.join(f'<figure{" class=\"more\"" if i >= 6 else ""}><img src="images/{f}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for i, (f, c) in enumerate(GALLERY))
html += f'<section class="section bg-light" id="realisations"><div class="wrap"><div class="kicker">Nos réalisations</div><h2 class="h2">Nos chantiers en photos</h2><div class="gallery">{gal}</div><div class="ba-list" style="margin-top:10px">{pair("cheminee-avant.jpg","cheminee-apres.jpg","Abergement de cheminée refait en zinc")}{pair("facade-pierre-avant.jpg","facade-pierre-apres.jpg","Nettoyage d’une façade en pierre")}</div></div></section>'
html += reviews_block()
html += whatsapp_block('Envoyez une photo de votre toit', 'images/toiture-pendant.jpg', 'Bonjour, j’ai un problème sur ma toiture, vous pouvez regarder ?')
html += cta('Une fuite ne s’arrange jamais toute seule', 'Plus on intervient tôt, plus la réparation est simple.')
html += cities_block() + foot(WA_HOME)
open(os.path.join(OUT, 'index.html'), 'w').write(html)
print('ok')
