#!/usr/bin/env python3
"""Génère le site statique hors-ligne. Lancer :  python _site/generer.py
Relancer après tout ajout/retrait de médias (tailles, listes et playlist sont écrites en dur)."""
import html, json, math, os, re, struct, sys
from pathlib import Path
from urllib.parse import quote

RACINE = Path(__file__).resolve().parent.parent
SITE = RACINE / "_site"
PAR_PAGE = 50

IMAGES = {"jpg", "jpeg", "png", "gif", "webp", "avif", "svg", "bmp"}
AUDIO = {"mp3", "ogg", "wav", "flac", "m4a"}
VIDEO = {"mp4", "webm", "mov"}
IGNORES = {"_site", "node_modules", "curseurs"}  # curseurs/ est généré (page dédiée)

# ---------------- Thèmes (id, nom, fond, carte, texte, accent1, accent2, bordure) ----------------
THEMES = [
    ("clair", "Clair (ivoire cire)", "#fbf6ec", "#fffdf8", "#3b2a1e", "#8e3b46", "#4f6b4a", "#8a6a4a"),
    ("sombre", "Sombre (cire brûlée)", "#1e1612", "#2b201a", "#f3e6d6", "#e7a977", "#a8c7a0", "#9a7f6a"),
    ("lavande", "Lavande de Provence", "#f4effa", "#fcfaff", "#2e2440", "#6b3fa0", "#4a5f8a", "#8a74ae"),
    ("nuit-encre", "Nuit d'encre", "#0f1626", "#18223a", "#e6ecf8", "#8fb2ff", "#8ad0c4", "#6a80aa"),
    ("menthe", "Menthe glacée", "#eef9f4", "#fbfffd", "#1d3a30", "#0d6b52", "#2f6680", "#5e9a84"),
    ("foret", "Forêt profonde", "#121d16", "#1b2a20", "#e3efe4", "#a8d48c", "#e0c27a", "#5f8468"),
    ("coucher", "Coucher de soleil", "#fff1e8", "#fffaf6", "#3d2018", "#a8401f", "#7a3a6e", "#b07a60"),
    ("braise", "Braise", "#1a0d0a", "#2a1510", "#f8e3d6", "#ff8a5c", "#ffc35c", "#a85a44"),
    ("lagon", "Lagon", "#eaf7fb", "#fafeff", "#133540", "#00607a", "#2b6b55", "#4f8a9a"),
    ("abysses", "Abysses", "#061a22", "#0c2732", "#dff3f8", "#5fd4d0", "#8ab8ff", "#3f7a8c"),
    ("journal", "Papier journal", "#f1efe9", "#faf9f5", "#222222", "#8a1c1c", "#3a3a3a", "#7a7a70"),
    ("ardoise", "Ardoise", "#222831", "#2d3541", "#e8ecf1", "#9cc4ec", "#c8d68a", "#728296"),
    ("barbe-papa", "Barbe à papa", "#fff0f6", "#fffafc", "#3a1a33", "#a3246e", "#5a3fa8", "#b06a94"),
    ("neon", "Néon rétro", "#160d2a", "#221540", "#f2eaff", "#3ef0ea", "#ff6ec7", "#8060c0"),
    ("sable", "Sable du désert", "#f6ecd6", "#fcf7ec", "#3a2c14", "#7a4f00", "#5a4a1a", "#9a8250"),
    ("chocolat", "Chocolat chaud", "#2a1a12", "#3a261b", "#f5e6d8", "#e9a66b", "#c3d79a", "#a07a60"),
    ("citron", "Citron pressé", "#fffbe0", "#fffef3", "#33300a", "#6a5a00", "#3f6a1a", "#a0902a"),
    ("terminal", "Terminal vert", "#050a05", "#0c160c", "#c8ffc8", "#3cff6a", "#9aff3c", "#2f8a2f"),
    ("givre", "Givre nordique", "#eef4fb", "#fbfdff", "#1c2b40", "#1f5aa8", "#4a5a8a", "#6884ae"),
    ("aurore", "Aurore boréale", "#0b1424", "#13203a", "#e8f0ff", "#6ee8b0", "#c49cff", "#4f6c98"),
    ("cerise", "Cerise", "#fff0f2", "#fffafb", "#3d1018", "#a3162e", "#7a2a5a", "#c07884"),
    ("bourgogne", "Vin de Bourgogne", "#22070f", "#320d18", "#fbe6ec", "#ff9ab4", "#f0c070", "#a85870"),
    ("minuit-dore", "Minuit doré", "#0c0b08", "#1a1812", "#f5eccf", "#e8c060", "#e0b040", "#7a6a3a"),
]
POLICES = [
    ("Segoe Script", '"Segoe Script", "Lucida Handwriting", cursive'),
    ("Georgia", "Georgia, serif"),
    ("Segoe UI", '"Segoe UI", system-ui, sans-serif'),
    ("Cambria", "Cambria, Georgia, serif"),
    ("Palatino Linotype", '"Palatino Linotype", Palatino, serif'),
    ("Trebuchet MS", '"Trebuchet MS", sans-serif'),
    ("Garamond", "Garamond, Georgia, serif"),
    ("Verdana", "Verdana, sans-serif"),
    ("Consolas", "Consolas, monospace"),
]
FAMILLES = {"9072_PNGs": ("PNG", "png"), "9072_SVGs": ("SVG", "svg"), "9072_SVGs_Flat": ("SVG aplati", "flat")}
STYLES = {"bold": "Gras", "duotone": "Bichromie", "fill": "Plein", "light": "Léger", "regular": "Normal", "thin": "Fin"}
MISES = ["inclinee", "masonry", "mosaique", "tuilee", "decalee", "pellicule"]
PADS = {"png": "radial-gradient(circle at 30% 25%, #fffaf0, #f6e9d2)",
        "svg": "radial-gradient(circle at 30% 25%, #fff6f7, #f6dfe3)",
        "flat": "radial-gradient(circle at 30% 25%, #f7fbf4, #e2ecdc)",
        "audio": "linear-gradient(135deg, #f4b6c2, #f2d27a)",
        "curseur": "radial-gradient(circle, #4a0f1c, #1e060c)"}
SOCIAL = [("Pinterest", "https://fr.pinterest.com/pascal509/mes-tableaux-tous-genre/"),
          ("Flickr", "https://www.flickr.com/photos/delfossepascal"),
          ("Tumblr", "https://www.tumblr.com/lestoilesdepascal"),
          ("X", "https://x.com/PascalDelfossee"),
          ("YouTube", "https://www.youtube.com/c/DelfossePascal")]
DISTANT = "https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h"

e = html.escape
def u(chemin):  # lien relatif encodé (espaces, accents, parenthèses)
    return quote(chemin, safe="/.-_~")
def taille(o):
    return f"{o/1024:.1f} Ko".replace(".", ",") if o < 1024 * 1024 else f"{o/1024/1024:.1f} Mo".replace(".", ",")
def nombre(n):
    return f"{n:,}".replace(",", " ")

# ---------------- Scan ----------------
def scanner():
    dossiers = []
    for d, sous, fichiers in os.walk(RACINE):
        rel = Path(d).relative_to(RACINE)
        sous[:] = sorted(s for s in sous if not s.startswith(".") and s not in IGNORES)
        if rel == Path("."):
            continue  # images de référence à la racine : pas une galerie
        medias = sorted(f for f in fichiers if not f.startswith(".") and f.rsplit(".", 1)[-1].lower() in IMAGES | AUDIO | VIDEO)
        if medias:
            dossiers.append((rel.as_posix(), medias))
    return dossiers

# ---------------- Gabarit commun ----------------
INLINE = ("(function(){var h=document.documentElement,t,p;try{t=localStorage.getItem('theme');p=localStorage.getItem('police')}catch(e){}"
          "if(!t)t=(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)?'sombre':'clair';"
          "h.setAttribute('data-theme',t);h.setAttribute('data-police',p||'Segoe Script')})();")
_H = [30, 14, 26, 10, 34, 18, 12, 28, 16, 32, 12, 22, 30, 10, 24, 18, 34, 14, 20, 28]
COULURES = ('<svg class="coulures" viewBox="0 0 1200 36" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0H1200V8'
            + "".join(f"Q{1200 - 60 * n - 30} {_H[n]} {1200 - 60 * (n + 1)} 8" for n in range(20))
            + 'Z" fill="#f4b6c2" opacity=".55"/></svg>')
FLAMME = ('<svg class="flamme" viewBox="0 0 46 64" aria-hidden="true"><defs><radialGradient id="gf" cx="50%" cy="70%" r="60%">'
          '<stop offset="0" stop-color="#fff3b0"/><stop offset=".5" stop-color="#f2b24a"/><stop offset="1" stop-color="#d9532f"/></radialGradient></defs>'
          '<path d="M23 2C30 18 40 26 40 40A17 17 0 0 1 6 40C6 30 14 24 16 14 19 22 22 24 23 2Z" fill="url(#gf)"/>'
          '<rect x="21" y="52" width="4" height="12" rx="2" fill="#3b2a1e"/></svg>')

def page(titre, prof, contenu, classe_html="", desc=""):
    r = "../" * prof
    soc = "\n".join(f'    <li><a href="{h}" target="_blank" rel="noopener">{n}</a></li>' for n, h in SOCIAL)
    musique = '' if classe_html == "page-lecteur" else '  <button type="button" id="btn-musique" class="pilule">♫ Musique</button>\n'
    return f"""<!DOCTYPE html>
<html lang="fr" data-root="{r}" class="{classe_html}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(desc or titre)}">
<script>{INLINE}</script>
<link rel="canonical" href="{DISTANT}/">
<link rel="icon" href="{DISTANT}/Site_Web/favicondepascal.png" type="image/png">
<link rel="icon" href="{DISTANT}/Site_Web/favicondepascal.ico" type="image/x-icon">
<link rel="stylesheet" href="{DISTANT}/Site_Web/style.css">
<link rel="stylesheet" href="{DISTANT}/Site_Web/basedusite.css">
<script src="{DISTANT}/Site_Web/script.js" defer></script>
<script src="{DISTANT}/Site_Web/menu.js" defer></script>
<!-- Nos fichiers APRÈS les externes : ils ont le dernier mot -->
<link rel="stylesheet" href="{r}_site/site.css">
<script src="{r}_site/site.js" defer></script>
</head>
<body>
<nav class="social-menu" aria-label="Réseaux sociaux">
  <ul>
{soc}
  </ul>
</nav>
<header class="toolbar">
{musique}  <button type="button" id="btn-police" class="pilule">Aa Calligraphie</button>
  <a id="btn-accueil" class="pilule" href="{r}index.html">⌂ Accueil</a>
  <button type="button" id="btn-themes" class="pilule" aria-expanded="false" aria-controls="panneau-themes">◐ Thèmes</button>
  <div id="panneau-themes" hidden></div>
</header>
{contenu}
</body>
</html>
"""

def hero(titre, sous=""):
    return f'<div class="hero">{COULURES}{FLAMME}<h1>{e(titre)}</h1>{sous}</div>'

def pagination(n, total):
    if total <= 1:
        return ""
    nom = lambda k: "index.html" if k == 1 else f"page-{k}.html"
    out = ['<nav class="pagination" aria-label="Pagination">']
    out.append(f'<a href="{nom(n-1)}" rel="prev">‹ Précédent</a>' if n > 1 else '<span class="inactif" aria-hidden="true">‹ Précédent</span>')
    for k in range(1, total + 1):
        out.append(f'<span aria-current="page">{k}</span>' if k == n else f'<a href="{nom(k)}">{k}</a>')
    out.append(f'<a href="{nom(n+1)}" rel="next">Suivant ›</a>' if n < total else '<span class="inactif" aria-hidden="true">Suivant ›</span>')
    out.append("</nav>")
    return "".join(out)

# ---------------- Curseurs (.cur et .ani écrits à la main, format Windows) ----------------
def dessiner_curseur(taille_px, phase=0.0, n=0):
    from PIL import Image, ImageDraw, ImageFilter
    S = 4 * 64
    k = S / 64
    cx, cy, R = 40 * k, 22 * k, 14 * k
    base = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    lueur = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    dl, db = ImageDraw.Draw(lueur), ImageDraw.Draw(base)
    pulse = 1 + 0.08 * math.sin(phase * 2 * math.pi)
    tirets = 12
    for i in range(tirets):  # anneau en tirets qui tourne avec la phase
        a0 = (i / tirets + phase / tirets) * 360
        box = [cx - R * pulse, cy - R * pulse, cx + R * pulse, cy + R * pulse]
        dl.arc(box, a0, a0 + 18, fill=(255, 40, 70, 255), width=int(6 * k))
        db.arc(box, a0, a0 + 18, fill=(255, 70, 100, 255), width=int(2.6 * k))
    # points intérieurs
    for (dx, dy, r) in [(0, 0, 2.2), (-4, -3, 1.3), (3, -5, 1.0)]:
        db.ellipse([cx + (dx - r) * k, cy + (dy - r) * k, cx + (dx + r) * k, cy + (dy + r) * k], fill=(255, 60, 90, 255))
    # traînée de braises vers le bas-gauche
    braises = [(34, 36, 2.6, (255, 150, 70)), (31, 41, 2.0, (255, 120, 60)), (27, 45, 2.4, (230, 60, 80)),
               (22, 49, 1.8, (255, 170, 80)), (17, 52, 2.2, (220, 50, 70)), (12, 55, 1.6, (255, 140, 60)), (7, 58, 2.0, (200, 40, 60))]
    for j, (x, y, r, c) in enumerate(braises):
        vis = 0.55 + 0.45 * abs(math.sin((phase + j * 0.17) * math.pi))
        a = int(255 * vis)
        dl.ellipse([(x - r * 1.8) * k, (y - r * 1.8) * k, (x + r * 1.8) * k, (y + r * 1.8) * k], fill=c + (a,))
        db.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=c + (a,))
    # flou sur l'alpha seul : évite le halo gris (couleurs non prémultipliées)
    alpha = lueur.getchannel("A").filter(ImageFilter.GaussianBlur(5 * k))
    lueur = Image.new("RGBA", (S, S), (255, 60, 80, 0))
    lueur.putalpha(alpha)
    img = Image.alpha_composite(lueur, base)
    # contour sombre fin pour rester visible sur fond clair
    return img.resize((taille_px, taille_px), Image.LANCZOS)

def dib(img):
    w, h = img.size
    px = img.load()
    lignes = bytearray()
    for y in range(h - 1, -1, -1):
        for x in range(w):
            r, g, b, a = px[x, y]
            lignes += bytes((b, g, r, a))
    pas_masque = ((w + 31) // 32) * 4
    masque = bytearray()
    for y in range(h - 1, -1, -1):
        ligne = bytearray(pas_masque)
        for x in range(w):
            if px[x, y][3] == 0:
                ligne[x // 8] |= 0x80 >> (x % 8)
        masque += ligne
    entete = struct.pack("<IiiHHIIiiII", 40, w, h * 2, 1, 32, 0, len(lignes) + len(masque), 0, 0, 0, 0)
    return entete + bytes(lignes) + bytes(masque)

def fichier_cur(images_hot):
    n = len(images_hot)
    out = struct.pack("<HHH", 0, 2, n)
    donnees, offset = [], 6 + 16 * n
    for img, (hx, hy) in images_hot:
        d = dib(img)
        w = img.size[0]
        out += struct.pack("<BBBBHHII", w % 256, w % 256, 0, 0, hx, hy, len(d), offset)
        donnees.append(d); offset += len(d)
    return out + b"".join(donnees)

def chunk(cid, data):
    return cid + struct.pack("<I", len(data)) + data + (b"\0" if len(data) % 2 else b"")

def creer_curseurs():
    dossier = RACINE / "curseurs"
    dossier.mkdir(exist_ok=True)
    tailles = [32, 48, 64]
    hot = lambda t: (round(40 * t / 64), round(22 * t / 64))
    statique = fichier_cur([(dessiner_curseur(t, 0.0), hot(t)) for t in tailles])
    (dossier / "cercle-de-braise.cur").write_bytes(statique)
    nb = 12
    frames = [fichier_cur([(dessiner_curseur(t, i / nb), hot(t)) for t in tailles]) for i in range(nb)]
    anih = struct.pack("<IIIIIIIII", 36, nb, nb, 0, 0, 0, 0, 5, 1)  # 5 jiffies = 83 ms/image, AF_ICON
    fram = b"fram" + b"".join(chunk(b"icon", f) for f in frames)
    info = b"INFO" + chunk(b"INAM", "Cercle de braise\0".encode("latin-1")) + chunk(b"IART", b"Site Phosphore\0")
    corps = b"ACON" + chunk(b"LIST", info) + chunk(b"anih", anih) + chunk(b"LIST", fram)
    (dossier / "cercle-de-braise-anime.ani").write_bytes(b"RIFF" + struct.pack("<I", len(corps)) + corps)
    dessiner_curseur(64, 0.0).save(dossier / "cercle-de-braise-64.png")
    dessiner_curseur(128, 0.0).save(dossier / "apercu-cercle-de-braise.png")
    return dossier

# ---------------- Pages ----------------
def base_icone(rel, m):  # "flame-bold.svg" -> "flame"
    b = m.rsplit(".", 1)[0]
    style = rel.split("/")[-1]
    return b[: -len(style) - 1] if b.endswith("-" + style) else b

def vignette_dossier(rel, medias):
    for pref in ("flame", "fire"):
        for m in medias:
            if base_icone(rel, m) == pref:
                return f"{rel}/{m}"
    imgs = [m for m in medias if m.rsplit(".", 1)[-1].lower() in IMAGES]
    return f"{rel}/{imgs[0]}" if imgs else None

def nom_dossier(rel):
    p = rel.split("/")
    if p[0] in FAMILLES and len(p) == 2:
        return f"{FAMILLES[p[0]][0]} · {STYLES.get(p[1], p[1])}", FAMILLES[p[0]][1]
    return rel.replace("_", " ").capitalize(), "png"

def viewbox(chemin):
    try:
        m = re.search(r'viewBox="[\d.]+ [\d.]+ ([\d.]+) ([\d.]+)"', chemin.read_text(encoding="utf-8", errors="ignore")[:400])
        return f"{float(m.group(1)):g} × {float(m.group(2)):g} (vectoriel)" if m else None
    except OSError:
        return None

def pages_images(rel, medias, idx_mise, produits):
    nom, fam = nom_dossier(rel)
    prof = rel.count("/") + 1
    mise = MISES[idx_mise % len(MISES)]
    total = math.ceil(len(medias) / PAR_PAGE)
    poids = sum((RACINE / rel / m).stat().st_size for m in medias)
    for n in range(1, total + 1):
        lot = medias[(n - 1) * PAR_PAGE: n * PAR_PAGE]
        cartes = []
        for m in lot:
            f = RACINE / rel / m
            vb = viewbox(f) if m.lower().endswith(".svg") else None
            base = m.rsplit(".", 1)[0]
            cartes.append(
                f'<figure class="media-carte"><button type="button" class="vignette" aria-label="Agrandir {e(base)}">'
                f'<img src="{u(m)}" alt="Icône {e(base)}" loading="lazy" data-nom="{e(m)}"{f" data-vb={chr(34)}{vb}{chr(34)}" if vb else ""}></button>'
                f'<figcaption><span class="nom">{e(m)}</span><span class="meta">{taille(f.stat().st_size)} · <span class="dim">…</span></span></figcaption></figure>')
        pag = pagination(n, total)
        contenu = (hero(f"Icônes {nom}", f"<p>{nombre(len(medias))} icônes · {taille(poids)} · page {n} / {total}</p>")
                   + f'<main class="famille-{fam}">'
                   + f'<div class="bloc"><p>Dossier <strong>{e(rel)}</strong> : jeu d\'icônes Phosphor, style « {e(nom)} ». '
                     f'Cliquez sur une icône pour l\'agrandir (flèches ← → pour naviguer, Échap pour fermer). '
                     f'Taille de fichier calculée à la génération, dimensions lues par le navigateur.</p></div>'
                   + pag + f'<div class="galerie" data-mise="{mise}"{" tabindex=\"0\"" if mise == "pellicule" else ""}>' + "".join(cartes) + "</div>" + pag
                   + "</main>")
        nomf = "index.html" if n == 1 else f"page-{n}.html"
        (RACINE / rel / nomf).write_text(page(f"{nom} — page {n}/{total}", prof, contenu, desc=f"Icônes {nom}"), encoding="utf-8")
        produits.append((f"{rel}/{nomf}", len(lot)))
    return poids

def lecteur_html(pistes, chemin, titre_niveau="h1"):
    """Lecteur commun : <audio controls> natif (marche même sans script) + liste écrite en dur.
    pistes = [(nom, chemin depuis la racine, taille)] ; chemin = préfixe vers la racine."""
    if not pistes:
        return f'<section class="lecteur" id="lecteur"><{titre_niveau} class="titre-section">♫ Lecteur</{titre_niveau}><p class="titre-piste">Aucune musique dans ce dossier</p></section>'
    items = "".join(f'<li><button type="button" data-src="{chemin}{u(src)}">{e(nom)}</button>'
                    f' <span class="infos-piste">{t} · <span class="duree">…</span></span></li>' for nom, src, t in pistes)
    return (f'<section class="lecteur" id="lecteur"><{titre_niveau} class="titre-section">♫ Lecteur</{titre_niveau}>'
            f'<p class="titre-piste" id="l-titre" aria-live="polite">1. {e(pistes[0][0])}</p>'
            f'<audio id="l-audio" controls preload="metadata" src="{chemin}{u(pistes[0][1])}"></audio>'
            '<div class="commandes">'
            '<button type="button" id="l-prec" aria-label="Piste précédente">⏮ Préc.</button>'
            '<button type="button" id="l-suiv" aria-label="Piste suivante">Suiv. ⏭</button>'
            '<button type="button" id="l-alea" aria-pressed="false">⇄ Aléatoire</button>'
            '<button type="button" id="l-rep" aria-pressed="false">↻ Répéter</button></div>'
            '<p class="l-etat" id="l-etat" role="status"></p>'
            f'<ol class="pistes">{items}</ol></section>')

def page_audio(rel, pistes, produits):
    contenu = (hero("Musiques", f"<p>{len(pistes)} morceaux · écoute ici ou dans une fenêtre à part</p>") + "<main>"
               + '<div class="bloc"><p>Cliquez sur un titre pour l\'écouter ici. Pour que la musique <strong>continue pendant que vous '
                 'visitez le site</strong>, ouvrez plutôt le lecteur dans sa propre fenêtre (autorisez les fenêtres pop-up si le navigateur le demande).</p>'
                 '<p style="text-align:center"><button type="button" class="bouton-plein" data-ouvre-musique>♫ Ouvrir le lecteur dans sa fenêtre</button></p></div>'
               + '<div class="bloc">' + lecteur_html(pistes, "../", "h2") + "</div></main>")
    (RACINE / rel / "index.html").write_text(page("Musiques", rel.count("/") + 1, contenu), encoding="utf-8")
    produits.append((f"{rel}/index.html", len(pistes)))

def page_lecteur(pistes):
    contenu = "<main>" + lecteur_html(pistes, "../") + "</main>"
    (SITE / "musique.html").write_text(page("Lecteur de musique", 1, contenu, classe_html="page-lecteur"), encoding="utf-8")

def page_curseurs(produits):
    d = creer_curseurs()
    tailles = {f.name: taille(f.stat().st_size) for f in d.iterdir()}
    contenu = (hero("Curseur « Cercle de braise »", "<p>Anneau en pointillés rouge cire, cœur lumineux et traînée de braises</p>") + "<main>"
               + '<div class="bloc"><h2>Le curseur</h2><p>Reproduction améliorée du modèle demandé : anneau en tirets rouge avec halo, '
                 'points intérieurs et traînée de braises orangées. La version animée fait tourner l\'anneau, le fait pulser '
                 'et scintiller les braises (12 images, 83 ms chacune). Chaque fichier contient 3 tailles (32, 48 et 64 px) : '
                 'Windows choisit la bonne selon votre réglage de taille de pointeur. Point actif : le centre de l\'anneau.</p>'
                 '<p style="text-align:center"><img class="apercu-curseur" src="apercu-cercle-de-braise.png" alt="Aperçu du curseur Cercle de braise"></p></div>'
               + '<div class="bloc"><h2>Essayez-le</h2><div class="zones">'
                 '<div class="zone-test" style="cursor:url(\'cercle-de-braise-64.png\') 40 22, url(\'cercle-de-braise.cur\'), crosshair">'
                 '<p>Survolez cette zone :<br>curseur <strong>statique</strong> réel</p></div>'
                 '<div class="zone-test zone-animee"><p>Survolez cette zone :<br>aperçu <strong>animé</strong> (anneau tournant + braises)</p></div>'
                 '</div><p>Les navigateurs n\'affichent pas les curseurs animés <kbd>.ani</kbd> : la seconde zone en est une simulation CSS. '
                 'Une fois installé dans Windows, le fichier .ani s\'anime réellement.</p></div>'
               + '<div class="bloc"><h2>Téléchargement</h2><ul>'
                 f'<li><a href="cercle-de-braise-anime.ani" download>cercle-de-braise-anime.ani</a> — curseur animé ({tailles["cercle-de-braise-anime.ani"]})</li>'
                 f'<li><a href="cercle-de-braise.cur" download>cercle-de-braise.cur</a> — curseur fixe ({tailles["cercle-de-braise.cur"]})</li>'
                 f'<li><a href="cercle-de-braise-64.png" download>cercle-de-braise-64.png</a> — image PNG ({tailles["cercle-de-braise-64.png"]})</li>'
                 '</ul><p>Si le téléchargement ne démarre pas : <strong>clic droit sur le lien → « Enregistrer le lien sous… »</strong>. '
                 'Rangez le fichier dans un dossier durable (par ex. <kbd>Documents\\Curseurs</kbd>) : s\'il est déplacé, Windows revient au curseur par défaut.</p></div>'
               + '<div class="bloc"><h2>Installation sous Windows</h2><ol class="etapes">'
                 '<li>Ouvrez <strong>Paramètres</strong> (<kbd>Windows</kbd> + <kbd>I</kbd>).</li>'
                 '<li>Allez dans <strong>Bluetooth et appareils → Souris</strong> (Windows 10 : <strong>Périphériques → Souris</strong>).</li>'
                 '<li>Cliquez sur <strong>Paramètres de souris supplémentaires</strong>.</li>'
                 '<li>Dans la fenêtre « Propriétés de la souris », ouvrez l\'onglet <strong>Pointeurs</strong>.</li>'
                 '<li>Dans la liste « Personnaliser », sélectionnez <strong>Sélection normale</strong>.</li>'
                 '<li>Cliquez sur <strong>Parcourir…</strong> et choisissez <kbd>cercle-de-braise-anime.ani</kbd> (ou le .cur).</li>'
                 '<li>Cliquez sur <strong>Appliquer</strong> puis <strong>OK</strong>.</li></ol>'
                 '<h2>Utilisation</h2><p>Le pointeur normal devient le cercle de braise partout dans Windows. Le point qui clique est le centre de l\'anneau. '
                 'Pour le garder, cliquez sur <strong>Enregistrer sous…</strong> dans l\'onglet Pointeurs et nommez le modèle (ex. « Braise »).</p>'
                 '<h2>Revenir au curseur par défaut</h2><p>Même onglet <strong>Pointeurs</strong> : sélectionnez <strong>Sélection normale</strong>, '
                 'cliquez sur <strong>Par défaut</strong> (« Utiliser la valeur par défaut »), puis <strong>Appliquer</strong>. '
                 'Ou choisissez le modèle « Windows par défaut (modèle du système) » dans la liste « Modèle ».</p></div>'
               + "</main>")
    (d / "index.html").write_text(page("Curseur Cercle de braise", 1, contenu), encoding="utf-8")
    produits.append(("curseurs/index.html", 3))

def accueil(infos, nb_icones, nb_audio, produits):
    film, cases = [], []
    groupe = None
    for i, d in enumerate(infos):
        if d["groupe"] != groupe:
            groupe = d["groupe"]
            cases.append(("</div>" if cases else "") + f'<h2 class="groupe-titre">{e(groupe)}</h2><div class="cases">')
        if d["type"] == "image":
            film.append(f'<a class="carte-film" href="{u(d["lien"])}"><span class="fond-film" style="background:{d["pad"]}">'
                        f'<img src="{u(d["vignette"])}" alt="" loading="lazy"></span><span class="legende">{e(d["nom"])} · {e(d["compte"])}</span></a>')
        forme = ["", "grande", "", "haute", "", ""][i % 6]
        imgs = "".join(f'<img src="{u(s)}" alt="" loading="lazy">' for s in d["apercus"]) or f'<img src="{u(d["vignette"])}" alt="">'
        cases.append(f'<a class="case {forme} famille-{d["fam"]}" href="{u(d["lien"])}"><span class="apercu" style="--pad:{d["pad"]}">{imgs}</span>'
                     f'<span class="texte-case"><strong>{e(d["nom"])}</strong><span>{e(d["compte"])} · {e(d["poids"])}</span></span></a>')
    contenu = (hero("Phosphore — la boutique des icônes", f"<p>{nombre(nb_icones)} icônes coulées comme des bougies, {nb_audio} musiques et un curseur fait main</p>")
               + "<main>"
               + f'<div class="bloc"><p>Ce site parcourt hors-ligne le dossier <strong>{e(RACINE.name)}</strong>. '
                 f'Il contient <strong>{nombre(nb_icones)} icônes Phosphor</strong> réparties en <strong>18 dossiers</strong> : '
                 f'6 styles (Gras, Bichromie, Plein, Léger, Normal, Fin) déclinés en 3 formats (PNG 256 px, SVG, SVG aplati), '
                 f'1 512 icônes chacun, 50 par page. S\'y ajoutent <strong>{nb_audio} musiques</strong> jouables dans un lecteur qui continue pendant la navigation, '
                 f'et une page <strong>curseur</strong> à installer dans Windows. Choisissez une ambiance avec « ◐ Thèmes ».</p></div>'
               + '<h2 class="titre-section">Copeaux de pellicule</h2>'
               + '<div class="pellicule" tabindex="0" aria-label="Dossiers d\'icônes (molette ou flèches pour défiler)">' + "".join(film) + "</div>"
               + "".join(cases) + "</div></main>")
    (RACINE / "index.html").write_text(page("Phosphore — 27 216 icônes, musiques et curseur", 0, contenu), encoding="utf-8")
    produits.insert(0, ("index.html", nb_icones))

def remplacer_bloc(fichier, debut, fin, texte):
    s = fichier.read_text(encoding="utf-8")
    s = re.sub(re.escape(debut) + ".*?" + re.escape(fin), lambda _: debut + "\n" + texte + "\n" + fin, s, flags=re.S)
    fichier.write_text(s, encoding="utf-8")

def ecrire_donnees(dossiers_js, resume):
    js_themes = [dict(id=t[0], nom=t[1], fond=t[2], texte=t[4], accent1=t[5], accent2=t[6], bordure=t[7]) for t in THEMES]
    donnees = ("var THEMES = " + json.dumps(js_themes, ensure_ascii=False) + ";\n"
               + "var POLICES = " + json.dumps([p[0] for p in POLICES], ensure_ascii=False) + ";\n"
               + "var DOSSIERS = " + json.dumps(dossiers_js, ensure_ascii=False) + ";\n"
               + "var SITE = " + json.dumps({"resume": resume}, ensure_ascii=False) + ";")
    remplacer_bloc(SITE / "site.js", "/*DONNEES-DEBUT*/", "/*DONNEES-FIN*/", donnees)
    css = [":root { --police: " + POLICES[0][1] + "; }"]
    for i, t in enumerate(THEMES):
        sel = f'html[data-theme="{t[0]}"]' + (", :root" if i == 0 else "")
        css.append(f"{sel} {{ --fond: {t[2]}; --fond-carte: {t[3]}; --texte: {t[4]}; --accent1: {t[5]}; --accent2: {t[6]}; --bordure: {t[7]}; color-scheme: {'dark' if lum(t[2]) < .2 else 'light'}; }}")
    for nom, fam in POLICES:
        css.append(f'html[data-police="{nom}"] {{ --police: {fam}; }}')
    remplacer_bloc(SITE / "site.css", "/*THEMES-DEBUT*/", "/*THEMES-FIN*/", "\n".join(css))

def socle():
    """Étape 3 du cahier des charges : page vide pour tester barre, thèmes, polices, musique."""
    ecrire_donnees([], "test du socle")
    (SITE / "test-socle.html").write_text(page("Test du socle", 1, "<main><div class='bloc'><p>Page vide de test.</p></div></main>"), encoding="utf-8")
    print("_site/test-socle.html écrit")

def main():
    produits, infos = [], []
    nb_icones = nb_audio = 0
    audios = []
    for idx, (rel, medias) in enumerate(scanner()):
        nom, fam = nom_dossier(rel)
        exts = {m.rsplit(".", 1)[-1].lower() for m in medias}
        if exts <= AUDIO | VIDEO:
            pistes = [(m.rsplit(".", 1)[0], f"{rel}/{m}", taille((RACINE / rel / m).stat().st_size)) for m in medias if m.rsplit(".", 1)[-1].lower() in AUDIO]
            page_audio(rel, pistes, produits)
            nb_audio += len(medias)
            audios += pistes
            poids = sum((RACINE / rel / m).stat().st_size for m in medias)
            infos.append(dict(type="audio", groupe="Musique et curseur", nom="Musiques", fam="png", lien=f"{rel}/index.html", pad=PADS["audio"],
                              vignette="_site/note.svg", apercus=[], compte=f"{len(medias)} morceaux", poids=taille(poids)))
            continue
        poids = pages_images(rel, medias, idx, produits)
        nb_icones += len(medias)
        apercus = [f"{rel}/{m}" for m in medias if base_icone(rel, m) in ("flame", "drop", "flower", "sparkle")]
        infos.append(dict(type="image", groupe=f"Format {FAMILLES.get(rel.split('/')[0], (rel,))[0]}", nom=nom, fam=fam,
                          lien=f"{rel}/index.html", pad=PADS[fam], vignette=vignette_dossier(rel, medias),
                          apercus=apercus, compte=f"{nombre(len(medias))} icônes", poids=taille(poids)))
    page_curseurs(produits)
    infos.append(dict(type="curseur", groupe="Musique et curseur", nom="Curseur Cercle de braise", fam="png", lien="curseurs/index.html",
                      pad=PADS["curseur"], vignette="curseurs/cercle-de-braise-64.png", apercus=["curseurs/cercle-de-braise-64.png"],
                      compte="1 curseur animé", poids=".ani + .cur"))
    infos.sort(key=lambda d: (d["groupe"].startswith("Musique"), d["groupe"]))
    page_lecteur(audios)
    accueil(infos, nb_icones, nb_audio, produits)

    dossiers_js = [dict(nom=d["nom"], lien=u(d["lien"]), vignette=u(d["vignette"]), pad=d["pad"], compte=d["compte"]) for d in infos]
    ecrire_donnees(dossiers_js, f"{nombre(nb_icones)} icônes · {nb_audio} musiques · généré hors-ligne")
    (SITE / "note.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M24 46V14l28-6v32" fill="none" stroke="#2a1520" stroke-width="5" stroke-linejoin="round"/>'
                                   '<circle cx="17" cy="46" r="8" fill="#2a1520"/><circle cx="45" cy="40" r="8" fill="#2a1520"/></svg>', encoding="utf-8")

    with open(SITE / "pages-produites.txt", "w", encoding="utf-8") as f:
        for p, n in produits:
            f.write(f"{p}\t{n}\n")
    print(f"{len(produits)} pages produites, {nb_icones} icônes, {nb_audio} audios")

def lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

if __name__ == "__main__":
    socle() if "--socle" in sys.argv else main()
