#!/usr/bin/env python3
"""Contrôle qualité : contraste par thème, liens locaux, pages orphelines.  python _site/verifier.py"""
import re, sys
from pathlib import Path
from urllib.parse import unquote, urljoin
sys.path.insert(0, str(Path(__file__).parent))
from generer import THEMES, RACINE, lum

def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

def melange(fg, bg, alpha):  # couleur fg à opacité alpha sur bg
    c = [round(int(fg[i:i+2], 16) * alpha + int(bg[i:i+2], 16) * (1 - alpha)) for i in (1, 3, 5)]
    return "#" + "".join(f"{x:02x}" for x in c)

def contraste():
    echecs = 0
    print("| Thème | texte/fond | texte/carte | lien/fond | lien/carte | bordure/fond (≥3) | bordure/carte (≥3) |")
    print("|---|---|---|---|---|---|---|")
    for id_, nom, fond, carte, texte, a1, a2, bord in THEMES:
        vals = [(ratio(texte, fond), 4.5), (ratio(texte, carte), 4.5), (ratio(a1, fond), 4.5), (ratio(a1, carte), 4.5),
                (ratio(bord, fond), 3), (ratio(bord, carte), 3)]
        cells = []
        for v, mini in vals:
            ok = v >= mini
            echecs += not ok
            cells.append(f"{v:.2f}{'' if ok else ' ❌'}")
        # repère du thème actif : or OU anneau sombre doit ressortir à ≥3 sur la carte
        if max(ratio("#d4a017", carte), ratio("#2a1a08", carte)) < 3:
            echecs += 1; cells[-1] += " ❌actif"
        print(f"| {nom} | " + " | ".join(cells) + " |")
    fixes = [("Musique (texte/rose)", "#2a1520", "#f4b6c2"), ("Musique (texte/pêche)", "#2a1520", "#f6c79a"), ("Musique (texte/miel)", "#2a1520", "#f2d27a")]
    fixes += [(f"Accueil multicolore ({c})", "#1d1020", c) for c in ("#ffb3c1", "#ffd59e", "#fff3a3", "#b8f2c8", "#a8d8ff", "#d7b8ff")]
    fixes += [("Titre doré / fond sombre", "#e8b86a", "#3d2418"), ("Titre doré / fond sombre 2", "#e8b86a", "#2a1a12"),
              ("Texte en-tête", "#f3e3c8", "#3d2418"), ("Pied : titre doré", "#e8b86a", "#24160f"), ("Pied : lien", "#f6cf8f", "#24160f"),
              ("Pied : texte", "#f3e3c8", "#24160f"), ("Lightbox texte", "#fff3df", melange("#0c0704", "#ffffff", .9)),
              ("Lightbox bouton", "#fff3df", "#2a1a12"), ("Légende pellicule (pire cas)", "#fff3df", melange("#140c08", "#fffaf0", .82)),
              ("Zone curseur", "#ffe3e8", "#4a0f1c"), ("Alerte pop-up", "#fff3df", "#2a1a12"), ("Note musique / dégradé", "#2a1520", "#f2d27a")]
    print("\n| Élément fixe (tous thèmes) | ratio |\n|---|---|")
    for nom, a, b in fixes:
        v = ratio(a, b); ok = v >= 4.5; echecs += not ok
        print(f"| {nom} | {v:.2f}{'' if ok else ' ❌'} |")
    return echecs

def liens():
    pages = [p for p in RACINE.rglob("*.html") if ".claude" not in p.parts]
    manquants, cible = [], set()
    for p in pages:
        s = p.read_text(encoding="utf-8")
        for ref in re.findall(r'(?:href|src)="([^"#]+)"', s):
            if ref.startswith(("http:", "https:", "mailto:")):
                continue
            f = (p.parent / unquote(ref)).resolve()
            if not f.exists():
                manquants.append(f"{p.relative_to(RACINE)} -> {ref}")
            elif f.suffix == ".html":
                cible.add(f)
    # site.js : liens générés (DOSSIERS) relatifs à la racine
    js = (RACINE / "_site" / "site.js").read_text(encoding="utf-8")
    for ref in re.findall(r'"(?:lien|vignette)": "([^"]+)"', js):
        f = (RACINE / unquote(ref)).resolve()
        if not f.exists():
            manquants.append(f"site.js DOSSIERS -> {ref}")
        elif f.suffix == ".html":
            cible.add(f)
    cible.add((RACINE / "_site" / "musique.html").resolve())  # ouverte par window.open
    orphelines = [str(p.relative_to(RACINE)) for p in pages if p.resolve() not in cible and p.resolve() != (RACINE / "index.html").resolve()]
    print(f"\nPages HTML : {len(pages)} · liens/src locaux manquants : {len(manquants)} · pages orphelines : {len(orphelines)}")
    for m in manquants[:30]: print("  MANQUANT", m)
    for o in orphelines[:30]: print("  ORPHELINE", o)
    return len(manquants) + len(orphelines)

if __name__ == "__main__":
    n = contraste()
    if "--contraste" not in sys.argv:
        n += liens()
    print(f"\nÉchecs : {n}")
    sys.exit(1 if n else 0)
