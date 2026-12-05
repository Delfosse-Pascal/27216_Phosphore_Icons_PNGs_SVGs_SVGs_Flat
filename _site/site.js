/* =========================================================
   site.js — menus, thèmes, polices, lightbox, pellicules,
   lecteur musique, aperçu curseur. Sans dépendance.
   Le bloc DONNÉES est réécrit par _site/generer.py.
   ========================================================= */
"use strict";

/*DONNEES-DEBUT*/
var THEMES = [{"id": "clair", "nom": "Clair (ivoire cire)", "fond": "#fbf6ec", "texte": "#3b2a1e", "accent1": "#8e3b46", "accent2": "#4f6b4a", "bordure": "#8a6a4a"}, {"id": "sombre", "nom": "Sombre (cire brûlée)", "fond": "#1e1612", "texte": "#f3e6d6", "accent1": "#e7a977", "accent2": "#a8c7a0", "bordure": "#9a7f6a"}, {"id": "lavande", "nom": "Lavande de Provence", "fond": "#f4effa", "texte": "#2e2440", "accent1": "#6b3fa0", "accent2": "#4a5f8a", "bordure": "#8a74ae"}, {"id": "nuit-encre", "nom": "Nuit d'encre", "fond": "#0f1626", "texte": "#e6ecf8", "accent1": "#8fb2ff", "accent2": "#8ad0c4", "bordure": "#6a80aa"}, {"id": "menthe", "nom": "Menthe glacée", "fond": "#eef9f4", "texte": "#1d3a30", "accent1": "#0d6b52", "accent2": "#2f6680", "bordure": "#5e9a84"}, {"id": "foret", "nom": "Forêt profonde", "fond": "#121d16", "texte": "#e3efe4", "accent1": "#a8d48c", "accent2": "#e0c27a", "bordure": "#5f8468"}, {"id": "coucher", "nom": "Coucher de soleil", "fond": "#fff1e8", "texte": "#3d2018", "accent1": "#a8401f", "accent2": "#7a3a6e", "bordure": "#b07a60"}, {"id": "braise", "nom": "Braise", "fond": "#1a0d0a", "texte": "#f8e3d6", "accent1": "#ff8a5c", "accent2": "#ffc35c", "bordure": "#a85a44"}, {"id": "lagon", "nom": "Lagon", "fond": "#eaf7fb", "texte": "#133540", "accent1": "#00607a", "accent2": "#2b6b55", "bordure": "#4f8a9a"}, {"id": "abysses", "nom": "Abysses", "fond": "#061a22", "texte": "#dff3f8", "accent1": "#5fd4d0", "accent2": "#8ab8ff", "bordure": "#3f7a8c"}, {"id": "journal", "nom": "Papier journal", "fond": "#f1efe9", "texte": "#222222", "accent1": "#8a1c1c", "accent2": "#3a3a3a", "bordure": "#7a7a70"}, {"id": "ardoise", "nom": "Ardoise", "fond": "#222831", "texte": "#e8ecf1", "accent1": "#9cc4ec", "accent2": "#c8d68a", "bordure": "#728296"}, {"id": "barbe-papa", "nom": "Barbe à papa", "fond": "#fff0f6", "texte": "#3a1a33", "accent1": "#a3246e", "accent2": "#5a3fa8", "bordure": "#b06a94"}, {"id": "neon", "nom": "Néon rétro", "fond": "#160d2a", "texte": "#f2eaff", "accent1": "#3ef0ea", "accent2": "#ff6ec7", "bordure": "#8060c0"}, {"id": "sable", "nom": "Sable du désert", "fond": "#f6ecd6", "texte": "#3a2c14", "accent1": "#7a4f00", "accent2": "#5a4a1a", "bordure": "#9a8250"}, {"id": "chocolat", "nom": "Chocolat chaud", "fond": "#2a1a12", "texte": "#f5e6d8", "accent1": "#e9a66b", "accent2": "#c3d79a", "bordure": "#a07a60"}, {"id": "citron", "nom": "Citron pressé", "fond": "#fffbe0", "texte": "#33300a", "accent1": "#6a5a00", "accent2": "#3f6a1a", "bordure": "#a0902a"}, {"id": "terminal", "nom": "Terminal vert", "fond": "#050a05", "texte": "#c8ffc8", "accent1": "#3cff6a", "accent2": "#9aff3c", "bordure": "#2f8a2f"}, {"id": "givre", "nom": "Givre nordique", "fond": "#eef4fb", "texte": "#1c2b40", "accent1": "#1f5aa8", "accent2": "#4a5a8a", "bordure": "#6884ae"}, {"id": "aurore", "nom": "Aurore boréale", "fond": "#0b1424", "texte": "#e8f0ff", "accent1": "#6ee8b0", "accent2": "#c49cff", "bordure": "#4f6c98"}, {"id": "cerise", "nom": "Cerise", "fond": "#fff0f2", "texte": "#3d1018", "accent1": "#a3162e", "accent2": "#7a2a5a", "bordure": "#c07884"}, {"id": "bourgogne", "nom": "Vin de Bourgogne", "fond": "#22070f", "texte": "#fbe6ec", "accent1": "#ff9ab4", "accent2": "#f0c070", "bordure": "#a85870"}, {"id": "minuit-dore", "nom": "Minuit doré", "fond": "#0c0b08", "texte": "#f5eccf", "accent1": "#e8c060", "accent2": "#e0b040", "bordure": "#7a6a3a"}];
var POLICES = ["Segoe Script", "Georgia", "Segoe UI", "Cambria", "Palatino Linotype", "Trebuchet MS", "Garamond", "Verdana", "Consolas"];
var DOSSIERS = [{"nom": "PNG · Gras", "lien": "9072_PNGs/bold/index.html", "vignette": "9072_PNGs/bold/flame-bold.png", "pad": "radial-gradient(circle at 30% 25%, #fffaf0, #f6e9d2)", "compte": "1 512 icônes"}, {"nom": "PNG · Bichromie", "lien": "9072_PNGs/duotone/index.html", "vignette": "9072_PNGs/duotone/flame-duotone.png", "pad": "radial-gradient(circle at 30% 25%, #fffaf0, #f6e9d2)", "compte": "1 512 icônes"}, {"nom": "PNG · Plein", "lien": "9072_PNGs/fill/index.html", "vignette": "9072_PNGs/fill/flame-fill.png", "pad": "radial-gradient(circle at 30% 25%, #fffaf0, #f6e9d2)", "compte": "1 512 icônes"}, {"nom": "PNG · Léger", "lien": "9072_PNGs/light/index.html", "vignette": "9072_PNGs/light/flame-light.png", "pad": "radial-gradient(circle at 30% 25%, #fffaf0, #f6e9d2)", "compte": "1 512 icônes"}, {"nom": "PNG · Normal", "lien": "9072_PNGs/regular/index.html", "vignette": "9072_PNGs/regular/flame.png", "pad": "radial-gradient(circle at 30% 25%, #fffaf0, #f6e9d2)", "compte": "1 512 icônes"}, {"nom": "PNG · Fin", "lien": "9072_PNGs/thin/index.html", "vignette": "9072_PNGs/thin/flame-thin.png", "pad": "radial-gradient(circle at 30% 25%, #fffaf0, #f6e9d2)", "compte": "1 512 icônes"}, {"nom": "SVG · Gras", "lien": "9072_SVGs/bold/index.html", "vignette": "9072_SVGs/bold/flame-bold.svg", "pad": "radial-gradient(circle at 30% 25%, #fff6f7, #f6dfe3)", "compte": "1 512 icônes"}, {"nom": "SVG · Bichromie", "lien": "9072_SVGs/duotone/index.html", "vignette": "9072_SVGs/duotone/flame-duotone.svg", "pad": "radial-gradient(circle at 30% 25%, #fff6f7, #f6dfe3)", "compte": "1 512 icônes"}, {"nom": "SVG · Plein", "lien": "9072_SVGs/fill/index.html", "vignette": "9072_SVGs/fill/flame-fill.svg", "pad": "radial-gradient(circle at 30% 25%, #fff6f7, #f6dfe3)", "compte": "1 512 icônes"}, {"nom": "SVG · Léger", "lien": "9072_SVGs/light/index.html", "vignette": "9072_SVGs/light/flame-light.svg", "pad": "radial-gradient(circle at 30% 25%, #fff6f7, #f6dfe3)", "compte": "1 512 icônes"}, {"nom": "SVG · Normal", "lien": "9072_SVGs/regular/index.html", "vignette": "9072_SVGs/regular/flame.svg", "pad": "radial-gradient(circle at 30% 25%, #fff6f7, #f6dfe3)", "compte": "1 512 icônes"}, {"nom": "SVG · Fin", "lien": "9072_SVGs/thin/index.html", "vignette": "9072_SVGs/thin/flame-thin.svg", "pad": "radial-gradient(circle at 30% 25%, #fff6f7, #f6dfe3)", "compte": "1 512 icônes"}, {"nom": "SVG aplati · Gras", "lien": "9072_SVGs_Flat/bold/index.html", "vignette": "9072_SVGs_Flat/bold/flame-bold.svg", "pad": "radial-gradient(circle at 30% 25%, #f7fbf4, #e2ecdc)", "compte": "1 512 icônes"}, {"nom": "SVG aplati · Bichromie", "lien": "9072_SVGs_Flat/duotone/index.html", "vignette": "9072_SVGs_Flat/duotone/flame-duotone.svg", "pad": "radial-gradient(circle at 30% 25%, #f7fbf4, #e2ecdc)", "compte": "1 512 icônes"}, {"nom": "SVG aplati · Plein", "lien": "9072_SVGs_Flat/fill/index.html", "vignette": "9072_SVGs_Flat/fill/flame-fill.svg", "pad": "radial-gradient(circle at 30% 25%, #f7fbf4, #e2ecdc)", "compte": "1 512 icônes"}, {"nom": "SVG aplati · Léger", "lien": "9072_SVGs_Flat/light/index.html", "vignette": "9072_SVGs_Flat/light/flame-light.svg", "pad": "radial-gradient(circle at 30% 25%, #f7fbf4, #e2ecdc)", "compte": "1 512 icônes"}, {"nom": "SVG aplati · Normal", "lien": "9072_SVGs_Flat/regular/index.html", "vignette": "9072_SVGs_Flat/regular/flame.svg", "pad": "radial-gradient(circle at 30% 25%, #f7fbf4, #e2ecdc)", "compte": "1 512 icônes"}, {"nom": "SVG aplati · Fin", "lien": "9072_SVGs_Flat/thin/index.html", "vignette": "9072_SVGs_Flat/thin/flame-thin.svg", "pad": "radial-gradient(circle at 30% 25%, #f7fbf4, #e2ecdc)", "compte": "1 512 icônes"}, {"nom": "Musiques", "lien": "musique/index.html", "vignette": "_site/note.svg", "pad": "linear-gradient(135deg, #f4b6c2, #f2d27a)", "compte": "9 morceaux"}, {"nom": "Curseur Cercle de braise", "lien": "curseurs/index.html", "vignette": "curseurs/cercle-de-braise-64.png", "pad": "radial-gradient(circle, #4a0f1c, #1e060c)", "compte": "1 curseur animé"}];
var SITE = {"resume": "27 216 icônes · 9 musiques · généré hors-ligne"};
/*DONNEES-FIN*/

(function () {
  var html = document.documentElement;
  var RACINE = html.getAttribute("data-root") || "";
  var reduit = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function lire(cle) { try { return localStorage.getItem(cle); } catch (e) { return null; } }
  function ecrire(cle, val) { try { localStorage.setItem(cle, val); } catch (e) { /* bloqué en file:// */ } }
  function el(tag, attrs, texte) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    if (texte != null) n.textContent = texte;
    return n;
  }
  function alerte(msg) {
    var a = el("div", { "class": "alerte-popup", role: "alert" }, msg);
    document.body.appendChild(a);
    setTimeout(function () { a.remove(); }, 6000);
  }

  /* ---------- Thèmes ---------- */
  function themeActif() { return html.getAttribute("data-theme") || "clair"; }
  function appliquerTheme(id) {
    html.setAttribute("data-theme", id);
    ecrire("theme", id);
    document.querySelectorAll("button.theme-choix").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-theme-id") === id ? "true" : "false");
    });
  }
  function construirePanneau() {
    var p = document.getElementById("panneau-themes");
    if (!p || p.getAttribute("data-pret")) return;
    p.textContent = "";
    p.setAttribute("data-pret", "1");
    p.setAttribute("role", "dialog");
    p.setAttribute("aria-label", "Choix du thème");
    p.appendChild(el("h2", null, "Choisissez votre ambiance (" + THEMES.length + " thèmes)"));
    var g = el("div", { "class": "grille-themes" });
    THEMES.forEach(function (t) {
      var b = el("button", { type: "button", "class": "theme-choix", "data-theme-id": t.id,
        "aria-pressed": t.id === themeActif() ? "true" : "false" });
      b.style.setProperty("background", t.fond, "important");
      b.style.setProperty("color", t.texte, "important");
      b.style.setProperty("border-color", t.bordure);
      var pa = el("span", { "class": "pastilles", "aria-hidden": "true" });
      [t.fond, t.accent1, t.accent2].forEach(function (c) { var i = el("i"); i.style.background = c; pa.appendChild(i); });
      b.appendChild(pa);
      b.appendChild(el("span", null, t.nom));
      g.appendChild(b);
    });
    p.appendChild(g);
  }
  function panneau(ouvrir) {
    var p = document.getElementById("panneau-themes");
    var b = document.getElementById("btn-themes");
    if (!p || !b) return;
    construirePanneau();
    p.hidden = !ouvrir;
    b.setAttribute("aria-expanded", ouvrir ? "true" : "false");
    if (ouvrir) { var actif = p.querySelector('[aria-pressed="true"]'); if (actif) actif.focus(); }
  }

  /* ---------- Polices ---------- */
  function majLibellePolice() {
    var b = document.getElementById("btn-police");
    if (b) b.textContent = "Aa " + (html.getAttribute("data-police") || POLICES[0]);
  }
  function policeSuivante() {
    var i = POLICES.indexOf(html.getAttribute("data-police"));
    var n = POLICES[(i + 1) % POLICES.length];
    html.setAttribute("data-police", n);
    ecrire("police", n);
    majLibellePolice();
  }

  /* ---------- Musique (fenêtre indépendante, nom fixe = pas de doublon) ---------- */
  function ouvrirMusique() {
    var url = RACINE + "_site/musique.html#jouer";
    // nom propre à ce site : ne pas réutiliser le lecteur ouvert par un autre site local
    var w = window.open("", "lecteurPhosphore", "width=420,height=640");
    if (!w) { alerte("Autorisez les fenêtres pop-up pour ce site afin d'ouvrir le lecteur de musique."); return; }
    var neuve = false;
    try { neuve = w.location.href === "about:blank"; } catch (e) { neuve = false; /* lecteur déjà ouvert (autre origine file://) */ }
    if (neuve) w.location.href = url;
    else w.postMessage("jouer", "*"); // lecteur déjà ouvert : relance si en pause, sans redémarrer
    w.focus();
  }

  /* ---------- Réparation après menu.js distant ---------- */
  function reparerStructure() {
    var nav = document.querySelector("nav.social-menu");
    var bar = document.querySelector("header.toolbar");
    if (!nav || !bar) return;
    var distant = bar.querySelector("nav.menu");
    if (distant) {
      var boite = document.querySelector(".menu-distant") || el("div", { "class": "menu-distant" });
      boite.textContent = "";
      boite.appendChild(distant);
      bar.parentNode.insertBefore(boite, bar.nextSibling);
    }
    if (document.body.firstElementChild !== nav) document.body.insertBefore(nav, document.body.firstChild);
    if (nav.nextElementSibling !== bar) document.body.insertBefore(bar, nav.nextSibling);
    var p = document.getElementById("panneau-themes");
    if (p && p.parentNode !== bar) bar.appendChild(p);
    majLibellePolice();
  }

  /* ---------- Lightbox ---------- */
  var lb = null, lbListe = [], lbIndex = 0, lbRetour = null;
  function lbAfficher(i) {
    lbIndex = (i + lbListe.length) % lbListe.length;
    var img = lbListe[lbIndex];
    var carte = img.closest(".media-carte");
    var dim = carte && carte.querySelector(".dim");
    lb.querySelector("img").src = img.src;
    lb.querySelector("img").alt = img.alt;
    lb.querySelector("figcaption").textContent = (img.getAttribute("data-nom") || img.alt) + (dim ? " — " + dim.textContent : "");
    lb.querySelector(".lb-compteur").textContent = (lbIndex + 1) + " / " + lbListe.length;
  }
  function lbOuvrir(img) {
    lbListe = Array.prototype.slice.call(document.querySelectorAll(".galerie img"));
    lbRetour = document.activeElement;
    if (!lb) {
      lb = el("div", { "class": "lightbox", role: "dialog", "aria-modal": "true", "aria-label": "Visionneuse" });
      lb.appendChild(el("span", { "class": "lb-compteur" }));
      var f = el("figure"); f.appendChild(el("img", { alt: "" })); f.appendChild(el("figcaption")); lb.appendChild(f);
      lb.appendChild(el("button", { type: "button", "class": "lb-fermer", "aria-label": "Fermer" }, "×"));
      lb.appendChild(el("button", { type: "button", "class": "lb-prec", "aria-label": "Image précédente" }, "←"));
      lb.appendChild(el("button", { type: "button", "class": "lb-suiv", "aria-label": "Image suivante" }, "→"));
      document.body.appendChild(lb);
    }
    lb.hidden = false;
    lbAfficher(lbListe.indexOf(img));
    lb.querySelector(".lb-fermer").focus();
  }
  function lbFermer() { if (lb) { lb.hidden = true; if (lbRetour) lbRetour.focus(); } }

  /* ---------- Métadonnées lues côté navigateur ---------- */
  function mmss(s) { s = Math.round(s || 0); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); }
  function metadonnees() {
    document.querySelectorAll(".media-carte img").forEach(function (img) {
      var dim = img.closest(".media-carte").querySelector(".dim");
      if (!dim) return;
      function maj() {
        dim.textContent = img.getAttribute("data-vb") || (img.naturalWidth + " × " + img.naturalHeight + " px");
      }
      if (img.complete && img.naturalWidth) maj(); else img.addEventListener("load", maj);
    });
    document.querySelectorAll(".media-carte audio, .media-carte video").forEach(function (m) {
      var d = m.closest(".media-carte").querySelector(".duree");
      function maj() { if (d) d.textContent = mmss(m.duration); }
      if (m.readyState >= 1) maj(); else m.addEventListener("loadedmetadata", maj);
    });
  }

  /* ---------- Pellicules ---------- */
  function inclinaisons() {
    document.querySelectorAll(".carte-film, .case").forEach(function (c) {
      c.style.setProperty("--tilt", (Math.random() * 4 - 2).toFixed(2) + "deg");
    });
  }
  function moletteHorizontale(p) {
    p.addEventListener("wheel", function (e) {
      if (Math.abs(e.deltaY) <= Math.abs(e.deltaX)) return;
      var max = p.scrollWidth - p.clientWidth;
      if ((e.deltaY < 0 && p.scrollLeft <= 0) || (e.deltaY > 0 && p.scrollLeft >= max - 1)) return;
      e.preventDefault();
      p.scrollLeft += e.deltaY;
    }, { passive: false });
    p.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { p.scrollBy({ left: 270, behavior: reduit ? "auto" : "smooth" }); e.preventDefault(); }
      if (e.key === "ArrowLeft") { p.scrollBy({ left: -270, behavior: reduit ? "auto" : "smooth" }); e.preventDefault(); }
    });
  }
  function carteDossier(d) {
    var a = el("a", { "class": "carte-film", href: RACINE + d.lien, title: d.nom + " — " + d.compte });
    var f = el("span", { "class": "fond-film" });
    f.style.background = d.pad;
    var img = el("img", { src: RACINE + d.vignette, alt: "", loading: "lazy" });
    f.appendChild(img);
    a.appendChild(f);
    a.appendChild(el("span", { "class": "legende" }, d.nom + " · " + d.compte));
    return a;
  }
  function pelliculeAuto() {
    if (html.classList.contains("page-lecteur")) return;
    var pied = el("footer", { "class": "pied" });
    pied.appendChild(el("h2", null, "Copeaux de pellicule"));
    var p = el("div", { "class": "pellicule pellicule-auto", tabindex: "0", "aria-label": "Tous les dossiers (défilement automatique, survolez pour mettre en pause)" });
    DOSSIERS.forEach(function (d) { p.appendChild(carteDossier(d)); });
    // seconde copie pour une boucle continue
    DOSSIERS.forEach(function (d) { var c = carteDossier(d); c.setAttribute("aria-hidden", "true"); c.tabIndex = -1; p.appendChild(c); });
    pied.appendChild(p);
    var ligne = el("p");
    var acc = el("a", { href: RACINE + "index.html" }, "⌂ Retour à l'accueil");
    ligne.appendChild(acc);
    ligne.appendChild(document.createTextNode(" · " + SITE.resume));
    pied.appendChild(ligne);
    document.body.appendChild(pied);
    moletteHorizontale(p);
    if (reduit) return;
    var pause = false, pos = 0;
    ["mouseenter", "focusin", "touchstart"].forEach(function (ev) { p.addEventListener(ev, function () { pause = true; }, { passive: true }); });
    ["mouseleave", "focusout"].forEach(function (ev) { p.addEventListener(ev, function () { pause = false; pos = p.scrollLeft; }); });
    (function pas() {
      if (!pause && !document.hidden) {
        var moitie = p.scrollWidth / 2;
        pos += 0.6;
        if (pos >= moitie) pos -= moitie;
        p.scrollLeft = pos;
      }
      requestAnimationFrame(pas);
    })();
  }

  /* ---------- Lecteur musique (fenêtre indépendante et page Musiques) ---------- */
  function lecteur() {
    var audio = document.getElementById("l-audio");
    if (!audio) return;
    var boutons = Array.prototype.slice.call(document.querySelectorAll("#lecteur .pistes button[data-src]"));
    var titre = document.getElementById("l-titre"), etat = document.getElementById("l-etat");
    var i = 0, aleatoire = false, repetition = false, voile = null;
    function marquer() {
      titre.textContent = (i + 1) + ". " + boutons[i].textContent;
      boutons.forEach(function (b, n) { b.parentNode.classList.toggle("active", n === i); });
    }
    function cacherVoile() { if (voile) { voile.remove(); voile = null; } }
    function montrerVoile() {
      // son interdit sans clic DANS cette fenêtre : un grand bouton, un seul clic
      if (voile || !audio.paused) return;
      voile = el("button", { type: "button", "class": "voile-lancer" }, "▶ Lancer la musique");
      voile.addEventListener("click", function () { cacherVoile(); jouer(); });
      document.body.appendChild(voile);
      voile.focus();
    }
    function jouer() {
      etat.textContent = "";
      var p = audio.play();
      if (p && p.then) p.then(cacherVoile, function (err) { if (err && err.name === "NotAllowedError") montrerVoile(); });
    }
    function charger(k, lancer) {
      i = (k + boutons.length) % boutons.length;
      audio.src = boutons[i].getAttribute("data-src");
      marquer();
      if (lancer) jouer();
    }
    function suivant() {
      if (aleatoire && boutons.length > 1) { var n; do { n = Math.floor(Math.random() * boutons.length); } while (n === i); charger(n, true); }
      else charger(i + 1, true);
    }
    // volume mémorisé sous une clé propre au site, valeur contrôlée (0 à 1)
    var v = parseFloat(lire("phosphore-volume"));
    if (v >= 0 && v <= 1) audio.volume = v;
    audio.addEventListener("volumechange", function () { ecrire("phosphore-volume", String(audio.volume)); });
    audio.addEventListener("ended", function () { if (repetition) { audio.currentTime = 0; jouer(); } else suivant(); });
    audio.addEventListener("error", function () {
      etat.textContent = "Impossible de lire « " + boutons[i].textContent + " » (code " + (audio.error ? audio.error.code : "?") + "). Vérifiez que le fichier est toujours dans le dossier musique.";
    });
    document.querySelector("#lecteur .pistes").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-src]");
      if (b) charger(boutons.indexOf(b), true);
    });
    document.getElementById("l-prec").addEventListener("click", function () { charger(i - 1, !audio.paused); });
    document.getElementById("l-suiv").addEventListener("click", suivant);
    document.getElementById("l-alea").addEventListener("click", function () { aleatoire = !aleatoire; this.setAttribute("aria-pressed", String(aleatoire)); });
    document.getElementById("l-rep").addEventListener("click", function () { repetition = !repetition; this.setAttribute("aria-pressed", String(repetition)); });
    window.addEventListener("message", function (e) { if (e.data === "jouer" && audio.paused) jouer(); });
    // durées lues par le navigateur
    boutons.forEach(function (b) {
      var d = b.parentNode.querySelector(".duree"), a = new Audio();
      a.preload = "metadata";
      a.addEventListener("loadedmetadata", function () { d.textContent = mmss(a.duration); a.removeAttribute("src"); a.load(); }); // libère le fichier
      a.addEventListener("error", function () { d.textContent = "illisible"; });
      a.src = b.getAttribute("data-src");
    });
    marquer();
    if (location.hash === "#jouer") jouer();
  }

  /* ---------- Aperçu animé du curseur ---------- */
  function curseurAnime() {
    document.querySelectorAll(".zone-animee").forEach(function (z) {
      var c = el("span", { "class": "curseur-anime", "aria-hidden": "true" }); c.hidden = true; z.appendChild(c);
      var dernier = 0;
      z.addEventListener("mousemove", function (e) {
        var r = z.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
        c.hidden = false; c.style.left = x + "px"; c.style.top = y + "px";
        if (reduit || e.timeStamp - dernier < 40) return;
        dernier = e.timeStamp;
        var b = el("span", { "class": "braise", "aria-hidden": "true" });
        b.style.left = (x - 8 + Math.random() * 6) + "px"; b.style.top = (y + 10 + Math.random() * 8) + "px";
        if (Math.random() < .4) b.style.background = "#ff3b5c";
        z.appendChild(b);
        setTimeout(function () { b.remove(); }, 950);
      });
      z.addEventListener("mouseleave", function () { c.hidden = true; });
    });
  }

  /* ---------- Démarrage ---------- */
  document.addEventListener("DOMContentLoaded", function () {
    // chaque partie démarre seule : une panne n'empêche plus les autres boutons de marcher
    [reparerStructure, inclinaisons, function () { document.querySelectorAll(".pellicule").forEach(moletteHorizontale); },
     pelliculeAuto, metadonnees, lecteur, curseurAnime].forEach(function (f) {
      try { f(); } catch (err) {
        if (window.console) console.error(err);
        var etat = document.getElementById("l-etat");
        if (etat) etat.textContent = "Erreur : " + err.message;
      }
    });
    // thème et police suivis entre fenêtres (lecteur ouvert à côté)
    window.addEventListener("storage", function (e) {
      if (e.key === "theme" && e.newValue) appliquerTheme(e.newValue);
      if (e.key === "police" && e.newValue) { html.setAttribute("data-police", e.newValue); majLibellePolice(); }
    });

    // Délégation : survit à la réécriture du <header> par menu.js distant
    document.addEventListener("click", function (e) {
      var t = e.target;
      if (t.closest("#btn-musique, [data-ouvre-musique]")) { e.preventDefault(); ouvrirMusique(); return; }
      if (t.closest("#btn-police")) { e.preventDefault(); policeSuivante(); return; }
      if (t.closest("#btn-themes")) { e.preventDefault(); var p = document.getElementById("panneau-themes"); panneau(p.hidden); return; }
      var ch = t.closest("button.theme-choix");
      if (ch) { appliquerTheme(ch.getAttribute("data-theme-id")); panneau(false); document.getElementById("btn-themes").focus(); return; }
      var acc = t.closest("#btn-accueil");
      if (acc && html.classList.contains("page-lecteur")) {
        // depuis le lecteur : ouvrir l'accueil dans la fenêtre principale, la musique continue
        e.preventDefault();
        if (window.opener && !window.opener.closed) { window.opener.location.href = acc.href; window.opener.focus(); }
        else window.open(acc.href, "_blank");
        return;
      }
      var v = t.closest(".galerie button.vignette");
      if (v) { lbOuvrir(v.querySelector("img")); return; }
      if (lb && !lb.hidden) {
        if (t.closest(".lb-fermer") || t === lb) { lbFermer(); return; }
        if (t.closest(".lb-prec")) { lbAfficher(lbIndex - 1); return; }
        if (t.closest(".lb-suiv")) { lbAfficher(lbIndex + 1); return; }
      }
      var pan = document.getElementById("panneau-themes");
      if (pan && !pan.hidden && !t.closest("#panneau-themes")) panneau(false);
    });
    document.addEventListener("keydown", function (e) {
      if (lb && !lb.hidden) {
        if (e.key === "Escape") lbFermer();
        else if (e.key === "ArrowLeft") lbAfficher(lbIndex - 1);
        else if (e.key === "ArrowRight") lbAfficher(lbIndex + 1);
        return;
      }
      var pan = document.getElementById("panneau-themes");
      if (e.key === "Escape" && pan && !pan.hidden) { panneau(false); document.getElementById("btn-themes").focus(); }
    });
  });
  // Seconde passe : si un script distant a modifié le menu après coup
  window.addEventListener("load", reparerStructure);
})();
