/* CLOP Patchwork · idioma, menú, ventana de detalle, formulario y movimiento */
(function(){
  "use strict";

  /* ---------- i18n ---------- */
  var EN = {
    "skip":"Skip to the collection",
    "hm-title":"Every scrap,<br>a story.",
    "hm-sub":"Handmade, scrap by scrap.",
    "hm-col":"View collection",
    "hm-born":"How a piece is born",
    "tile-col":"One of a kind or made to order", "tile-pat":"As PDF, from €6", "tile-dtf":"€6 per sheet",
    "fab-text":"Message us",
    "new-tab":"Opens in a new tab",
    "top-note":"Patchwork handmade in Spain",
    "nav-col":"Collection", "nav-home":"Home", "nav-pdf":"PDF patterns", "nav-how":"How it’s made", "nav-about":"About CLOP",
    "pf-a":"Handmade", "pf-a2":"in our workshop", "pf-b":"Scraps with a story", "pf-b2":"new life for fabrics", "pf-c":"One-off pieces", "pf-c2":"and sewn to order", "pf-d":"Safe payment", "pf-d2":"with PayPal or by card",
    "side-cat":"Category", "side-avail":"Availability", "side-sold":"Sold", "side-mine":"Saved",
    "nav-pat":"Patterns",
    "nav-dtf":"Transfers",
    "nav-tal":"The studio",
    "nav-con":"Contact",
    "menu":"Menu",
    "hero-h1":"CLOP. Every scrap, a story. Handmade, scrap by scrap.",
    "pro-h2":"How a CLOP<br>piece is born.",
    "pro-p":"We sew every piece in our studio from scraps we’ve been saving. That’s why no two are alike.",
    "s1-h":"1. We choose",
    "s1-p":"We lay out the scraps and keep the ones that get along with each other.",
    "s2-h":"2. We sew",
    "s2-p":"We join them one by one, without hurrying, until the design looks the way we wanted.",
    "s3-h":"3. We shape",
    "s3-p":"And out comes a bag, a pouch or a quilt to use every day.",
    "col-h2":"Find your<br>next story.",
    "col-p":"Patchwork bags, pouches and sleeves sewn by hand. Some are ready, others we sew for you.",
    "col-ask":"Commission a piece <span aria-hidden=\"true\">↗</span>",
    "col-short":"Collection",
    "cat-all":"All", "cat-bags":"Bags", "cat-acc":"Accessories", "cat-other":"Other", "cat-favs":"Favourites",
    "sort-by":"Sort by:", "sort-new":"Newest", "sort-name":"Name (A to Z)", "sort-avail":"Available first", "filter-by":"Filter",
    "st-all":"All pieces", "st-uni":"One of a kind: only this one exists", "st-ord":"Made to order: we sew it for you", "st-sold":"Sold: you can ask for a similar one",
    "fav-empty":"You haven’t saved any yet. Tap the heart on the pieces you like.",
    "pat-short":"PDF patterns", "pf-1":"In PDF format", "pf-2":"Full-size templates", "pf-3":"Step-by-step guide",
    "pc-all":"All", "pc-cush":"Cushions", "pc-quilt":"Quilts",
    "leg-uni":"One of a kind<span class=\"filter-more\">: only this one exists</span>",
    "leg-ord":"Made to order<span class=\"filter-more\">: we sew it for you</span>",
    "leg-sold":"Sold<span class=\"filter-more\">: you can ask for a similar one</span>",
    "see-details":"See the details",
    "see-piece":"View piece",
    "see-post":"See the original post",
    "chip-uni":"One of a kind",
    "chip-ord":"Made to order",
    "chip-sold":"Sold",
    "col-note":"Fallen for a piece? <a href=\"https://ig.me/m/clop_patchwork\">Let’s talk about your next commission ↗</a>",
    "ig-h2":"Fresh from the studio.",
    "ig-follow":"Follow us on Instagram",
    "pat-h2":"Your story,<br>stitch by stitch.",
    "pat-p":"Our designs, explained step by step so you can sew them at home. Every pattern will come with full-size templates, a materials list and photos of each step.",
    "pat-count":"4 patterns on the way",
    "pn-1":"Pouch «Ocas»",
    "pn-2":"Cushion «Molinillo»",
    "pn-3":"Bag «Cabaña»",
    "pn-4":"Quilt «Estrella del Norte»",
    "lvl-beg":"Level: beginner",
    "lvl-int":"Level: intermediate",
    "lvl-adv":"Level: advanced",
    "pi-1":"PDF · 14 pages · full-size templates · an ideal first project",
    "pi-2":"PDF · 10 pages · half-square triangle technique · button closure",
    "pi-3":"PDF · 22 pages · log cabin block · handles and lining assembly",
    "pi-4":"PDF · 36 pages · three quilt sizes · hand-quilting guide",
    "dtf-h2":"Illustrate your<br>next project.",
    "dtf-p":"DTF transfer sheets with watercolour drawings to iron onto fabric. They stay soft, stretch with the cloth and hold up in the wash. For cotton, polyester and blends.",
    "dtf-ask":"Ask on WhatsApp",
    "dtf-unit":"per sheet",
    "dtf-order":"Order",
    "dtf-zoom":"Enlarge",
    "dtf-note":"Each sheet costs €6.00. Add the ones you want and send us the order on WhatsApp in a single message: we’ll confirm availability and shipping. Payment is made through PayPal.",
    "ord-send":"Order on WhatsApp",
    "nav-faq":"FAQ",
    "faq-h2":"Frequently asked<br>questions.",
    "faq-p":"How each thing is bought and paid for.",
    "faq-q1":"How do I buy a piece from the collection?", "faq-a1":"Open the piece you like and press “Ask on Instagram”, or write to us from the contact form. We’ll tell you the price and, if it’s a one-of-a-kind piece, reserve it for you.",
    "faq-q2":"What is the difference between “one of a kind” and “made to order”?", "faq-a2":"A one-of-a-kind piece is already sewn and only that one exists. A made-to-order piece is sewn for you when you ask for it. If a piece is marked as sold, you can ask us for a similar one.",
    "faq-q3":"Can I commission a custom piece?", "faq-a3":"Yes. Tell us the size, fabrics and colours you want on Instagram or through the contact form.",
    "faq-q4":"How do I pay?", "faq-a4":"All payments are made through PayPal, by card or with your PayPal account. We tell you how to pay when we confirm your order.",
    "faq-q5":"When will the patterns be out?", "faq-a5":"We are still finishing them, so they are not on sale yet. Message us on Instagram or through the form and we’ll tell you when they are out.",
    "faq-q6":"How do I order DTF transfer sheets?", "faq-a6":"Press “Add” on the ones you want and send us the order on WhatsApp in a single message. Each sheet costs €6.00. We confirm availability and shipping, and payment is made through PayPal.",
    "faq-q7":"Which fabrics do the transfers work on?", "faq-a7":"They are applied with an iron onto cotton, polyester and blends. They are soft to the touch, very stretchy and highly wash-resistant.",
    "ask-price":"Price on request",
    "det-form":"I’d rather write from here",
    "ways-h2":"Three ways to take a CLOP home.",
    "way1-t":"Handmade pieces", "way1-p":"Patchwork bags, pouches and sleeves, one of a kind or sewn to order.", "way1-h":"Ordered on Instagram · pay with PayPal", "way1-go":"View the collection",
    "way2-t":"PDF patterns", "way2-p":"CLOP designs explained step by step, for you to sew.", "way2-h":"Coming soon", "way2-go":"View the patterns",
    "way3-t":"DTF transfers", "way3-p":"Illustrated sheets to iron onto fabric.", "way3-h":"€6 · ordered on WhatsApp · pay with PayPal", "way3-go":"View the transfers",
    "cta-h":"Picturing another one?", "ord-h2":"Picturing<br>another one?", "cta-p":"Tell us the size, fabrics and colours you have in mind and we’ll sew it for you.", "cta-btn":"Commission a piece", "cta-form":"or write to us from here",
    "soon":"Coming soon", "soon-ask":"Notify me<span class=sr-only> on Instagram</span>","foot-priv":"Privacy and conditions", "buy":"Buy",
    "buy-ig":"or order on Instagram",
    "pat-note":"We are still finishing these patterns, so they are not on sale yet. Message us and we’ll tell you when they are out.",
    "thanks-h":"Thank you for your order!",
    "thanks-p":"We’ll send the PDF to your PayPal email within 24&nbsp;hours. If it doesn’t arrive, write to cloppatchwork@gmail.com.",
    "tal-h2":"From our studio<br>to your hands.",
    "tal-p":"We sew without hurry, with scraps that still have plenty to say.",
    "tal-btn":"Meet our studio",
    "nos-h2":"Our story",
    "nos-lead":"We’re a small Spanish family and we like sewing pieces that never repeat.",
    "nos-p1":"Clop started at home, with inherited fabrics, the family’s old sewing machine and the habit of never throwing away anything that could still look good. Those scraps on the kitchen table are now a textile design studio.",
    "nos-p2":"We design and sew patchwork bags, pouches, quilts and cushions. We also share our patterns, in case you’d rather sew them yourself. Every piece takes many hours and a lot of care.",
    "v1-h":"Craftsmanship",
    "v1-p":"We cut and sew every piece one at a time. There’s no mass production here.",
    "v2-h":"Sustainability",
    "v2-p":"We use reclaimed fabrics, old jeans and scraps that are still good.",
    "v3-h":"Exclusivity",
    "v3-p":"The fabrics in your piece aren’t repeated in any other.",
    "con-h2":"Let’s talk fabrics.",
    "con-p":"Want to reserve a piece or order a custom one? The quickest way is to message us on WhatsApp or Instagram. If you prefer, use this form.",
    "con-dm":"Direct message",
    "con-mail":"Email",
    "form-h3":"Write to us",
    "form-sub":"Tell us which piece you liked or what you’d like us to make.",
    "form-name":"Name",
    "form-mail":"Email",
    "form-msg":"Message",
    "form-send":"Send by email", "form-wa":"Send on WhatsApp",
    "form-note":"Your message reaches our inbox and we only use it to reply to you. <a href='privacidad.html'>Privacy</a>.",
    "foot-1":"© 2026 CLOP Patchwork · Textile design studio · Spain",
    "foot-2":"CLOP · Handmade, scrap by scrap."
  };
  var UI = {
    es:{ orderWa:"Pedir por WhatsApp", order:"Consultar por Instagram", similar:"Consultar una pieza similar", sold:"Vendido",
         add:"Añadir", added:"Añadida", addLong:"Añadir al pedido", removeLong:"Quitar del pedido", onlyThis:"Pedir solo esta por WhatsApp",
         ordYour:"Tu pedido", ordOne:"plantilla", ordMany:"plantillas", ordPiece:"pieza", ordPieces:"piezas", ordAsk:"a consultar", ordAskCap:"A consultar",
         ordRemove:"Quitar", ordClear:"Vaciar el pedido", ordRegion:"Tu pedido", favAdd:"Guardar en favoritas", favDel:"Quitar de favoritas",
         catLabel:"Filtrar la colección por tipo", sortLabel:"Ordenar la colección", patLabel:"Filtrar los patrones por tipo",
         fAll:"Todas", fLabel:"Filtrar la colección por estado", fShown:"Se muestran {n} piezas", nPieces:"{n} piezas", onePiece:"1 pieza", sideLabel:"Filtros de la colección",
         helpUni:"Solo existe esta. Precio a consultar: escríbenos y te la reservamos. El pago se hace por PayPal.", helpOrd:"La cosemos para ti. Precio a consultar; el pago se hace por PayPal.",
         helpSold:"Esta ya tiene dueña, pero podemos coser una parecida. Precio a consultar; el pago se hace por PayPal.",
         helpDtf:"6,00 € por plantilla. Añádela al pedido y envíalo por WhatsApp cuando tengas todas las que quieras. El pago se hace por PayPal.",
         formPiece:"Hola, me interesa la pieza {name}. ",
         close:"Cerrar detalles", closeMenu:"Cerrar menú", next:"Seguir bajando", langBtn:"EN", langLabel:"EN, switch to English",
         home:"CLOP Hand Made, inicio", col:"Colección", tal:"El taller", pat:"Patrones", seeCol:"Ver colección",
         born:"Descubre cómo nace una pieza CLOP", fab:"Escríbenos por Instagram", navMain:"Secciones", navMobile:"Secciones (móvil)", navHero:"Portada", tilesNav:"La tienda",
         title:"CLOP Patchwork · Bolsos y complementos de patchwork hechos a mano en España" },
    en:{ orderWa:"Order on WhatsApp", order:"Ask on Instagram", similar:"Ask about a similar piece", sold:"Sold",
         add:"Add", added:"Added", addLong:"Add to order", removeLong:"Remove from order", onlyThis:"Order just this one on WhatsApp",
         ordYour:"Your order", ordOne:"sheet", ordMany:"sheets", ordPiece:"piece", ordPieces:"pieces", ordAsk:"price on request", ordAskCap:"Price on request",
         ordRemove:"Remove", ordClear:"Empty the order", ordRegion:"Your order", favAdd:"Save to favourites", favDel:"Remove from favourites",
         catLabel:"Filter the collection by type", sortLabel:"Sort the collection", patLabel:"Filter the patterns by type",
         fAll:"All", fLabel:"Filter the collection by status", fShown:"Showing {n} pieces", nPieces:"{n} pieces", onePiece:"1 piece", sideLabel:"Collection filters",
         helpUni:"Only one exists. Price on request: message us and we’ll reserve it for you. Payment is made through PayPal.", helpOrd:"We sew it for you. Price on request; payment is made through PayPal.",
         helpSold:"This one is taken, but we can sew a similar one. Price on request; payment is made through PayPal.",
         helpDtf:"€6.00 per sheet. Add it to your order and send it on WhatsApp once you have all the ones you want. Payment is made through PayPal.",
         formPiece:"Hello, I’m interested in the piece {name}. ",
         close:"Close details", closeMenu:"Close menu", next:"Scroll down", langBtn:"ES", langLabel:"ES, cambiar a español",
         home:"CLOP Hand Made, home", col:"Collection", tal:"The studio", pat:"Patterns", seeCol:"View collection",
         born:"See how a CLOP piece is born", fab:"Message us on Instagram", navMain:"Sections", navMobile:"Sections (mobile)", navHero:"Hero", tilesNav:"The shop",
         title:"CLOP Patchwork · Handmade patchwork bags and accessories from Spain" }
  };
  var current = "es";
  var langBtn = document.getElementById("lang-toggle");

  function swap(el, enValue, lang){
    if (el.getAttribute("data-es") === null) el.setAttribute("data-es", el.innerHTML);
    if (lang === "en" && enValue) el.innerHTML = enValue;
    if (lang === "es") el.innerHTML = el.getAttribute("data-es");
  }
  function labelCards(lang){
    document.querySelectorAll(".product").forEach(function(card){
      var name = card.querySelector("h3").textContent;
      var link = card.querySelector(".text-link");
      /* el nombre accesible empieza por el texto visible («Ver pieza, …») */
      link.setAttribute("aria-label", link.querySelector("[data-i18n]").textContent + ", " + name);
      card.querySelector(".product-photo").setAttribute("data-sold", UI[lang].sold);
    });
  }
  function setAlt(lang){
    document.querySelectorAll("[data-en-alt]").forEach(function(img){
      if (img.getAttribute("data-es-alt") === null) img.setAttribute("data-es-alt", img.alt);
      img.alt = lang === "en" ? img.getAttribute("data-en-alt") : img.getAttribute("data-es-alt");
    });
  }
  function setLang(lang){
    document.querySelectorAll("[data-i18n]").forEach(function(el){ swap(el, EN[el.getAttribute("data-i18n")], lang); });
    document.querySelectorAll("[data-en]").forEach(function(el){ swap(el, el.getAttribute("data-en"), lang); });
    document.querySelectorAll("[data-i18n-label]").forEach(function(el){ el.setAttribute("aria-label", UI[lang][el.getAttribute("data-i18n-label")]); });
    current = lang;
    document.documentElement.lang = lang;
    document.title = UI[lang].title;
    langBtn.textContent = UI[lang].langBtn;
    langBtn.setAttribute("aria-label", UI[lang].langLabel);
    labelCards(lang);
    setAlt(lang);
    try { localStorage.setItem("clop-lang", lang); } catch(e){}
  }
  langBtn.addEventListener("click", function(){ setLang(current === "en" ? "es" : "en"); });
  var saved = null;
  try { saved = localStorage.getItem("clop-lang"); } catch(e){}
  setLang(saved === "en" ? "en" : "es");

  /* ---------- barra superior: el menú real aparece al dejar atrás la portada ---------- */
  var topbar = document.getElementById("topbar");
  var hero = document.querySelector(".hero");
  if ("IntersectionObserver" in window){
    new IntersectionObserver(function(entries){
      topbar.classList.toggle("scrolled", !entries[0].isIntersecting);
    }, { rootMargin:"-40% 0px 0px 0px" }).observe(hero);
  } else {
    topbar.classList.add("scrolled");
  }

  /* ---------- la barra marca la sección que se está viendo ---------- */
  (function(){
    var links = Array.prototype.slice.call(document.querySelectorAll(".topbar-links a"));
    if (!links.length) return;
    var secs = links.map(function(a){ return document.getElementById(a.getAttribute("href").slice(1)); });
    var wide = window.matchMedia("(min-width:1001px)"), queued = false;   /* solo donde se ven los enlaces de la barra */
    function mark(){
      queued = false;
      var best = 0, bestTop = -Infinity, mid = window.innerHeight * .45;   /* la sección más baja cuyo comienzo ya ha pasado por media ventana */
      secs.forEach(function(s, i){ if (!i || !s) return; var top = s.getBoundingClientRect().top; if (top <= mid && top > bestTop){ best = i; bestTop = top; } });
      links.forEach(function(a, i){ if (i === best) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
    }
    function ask(){ if (wide.matches && !queued){ queued = true; requestAnimationFrame(mark); } }
    window.addEventListener("scroll", ask, { passive:true });
    window.addEventListener("resize", ask);
    mark();
  })();

  /* ---------- portada: llena la pantalla con la escena de cerca; al bajar se aleja y se acorta ---------- */
  (function(){
    var hero = document.querySelector(".hero");
    if (!hero || window.matchMedia("(prefers-reduced-motion:reduce)").matches) return;
    var queued = false;
    function set(){
      queued = false;
      var k = parseFloat(getComputedStyle(hero).getPropertyValue("--hk")) || 0;   /* parte del alto que se recoge (0 = sin efecto, p. ej. de 600 a 820 px) */
      if (!k){ hero.style.removeProperty("--hy"); hero.style.removeProperty("--hp"); hero.style.removeProperty("--hs"); return; }
      var top = hero.getBoundingClientRect().top + window.pageYOffset, d = hero.offsetHeight * k;
      var y = Math.max(0, Math.min(d, window.pageYOffset - top));
      hero.style.setProperty("--hy", y.toFixed(1) + "px");
      hero.style.setProperty("--hp", (y / d).toFixed(4));
      hero.style.setProperty("--hs", Math.max(0, Math.min(hero.offsetHeight, window.pageYOffset - top - d)).toFixed(1) + "px");   /* después, la hoja la tapa */
    }
    function ask(){ if (!queued){ queued = true; requestAnimationFrame(set); } }
    window.addEventListener("scroll", ask, { passive:true });
    window.addEventListener("resize", ask);
    set();
  })();

  /* ---------- botón flotante «Escríbenos» (móvil) ---------- */
  var fab = document.querySelector(".fab-dm");
  var pastHero = false, atContact = false, buyZone = {};
  var cardButtons = window.matchMedia("(max-width:599px)");   /* solo ahí llevan cesta las tarjetas de la colección */
  function updateFab(){ fab.classList.toggle("show", pastHero && !atContact && !(buyZone.coleccion && cardButtons.matches) && !buyZone.patrones && !buyZone.transfers); }
  if ("IntersectionObserver" in window){
    new IntersectionObserver(function(e){ pastHero = !e[0].isIntersecting; updateFab(); }).observe(hero);
    new IntersectionObserver(function(e){ atContact = e[0].isIntersecting; updateFab(); }, { rootMargin:"0px 0px -20% 0px" })
      .observe(document.getElementById("contacto"));
    /* en la colección, patrones y transfers los botones de compra quedan a la derecha, justo donde flota este:
       se aparta mientras una de esas secciones ocupa la franja de abajo de la pantalla */
    ["coleccion", "patrones", "transfers"].forEach(function(id){
      new IntersectionObserver(function(e){ buyZone[id] = e[0].isIntersecting; updateFab(); }, { rootMargin:"-76% 0px 0px 0px" })
        .observe(document.getElementById(id));
    });
  }

  /* ---------- menú móvil ---------- */
  var menuBtn = document.getElementById("menu-btn");
  var menu = document.getElementById("mobile-menu");
  var backdrop = document.getElementById("menu-backdrop");
  var inertables = [document.querySelector("main"), document.querySelector(".topbar-row"), document.querySelector("footer")];
  var menuOpen = false, menuTimer;
  function setMenu(open){
    clearTimeout(menuTimer);
    menuOpen = open;
    inertables.forEach(function(el){ el.inert = open; });
    document.body.classList.toggle("menu-open", open);
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    if (open){
      menu.classList.remove("closing"); backdrop.classList.remove("closing");
      menu.hidden = false; backdrop.hidden = false;
      menu.querySelector(".menu-close").focus();
      return;
    }
    if (document.activeElement && menu.contains(document.activeElement)) menuBtn.focus();
    if (menu.hidden) return;
    function gone(){ menu.classList.remove("closing"); backdrop.classList.remove("closing"); menu.hidden = true; backdrop.hidden = true; }
    if (!document.documentElement.classList.contains("motion")) return gone();
    /* sale por donde entró. Mientras se va ya no recibe toques: la página responde desde el primer momento */
    menu.classList.add("closing"); backdrop.classList.add("closing");
    menuTimer = setTimeout(gone, 300);
  }
  menuBtn.addEventListener("click", function(){ setMenu(!menuOpen); });
  backdrop.addEventListener("click", function(){ setMenu(false); });
  menu.querySelector(".menu-close").addEventListener("click", function(){ setMenu(false); });
  document.addEventListener("keydown", function(e){ if (e.key === "Escape" && menuOpen) setMenu(false); });
  menu.addEventListener("click", function(e){ if (e.target.closest("a")) setMenu(false); });

  /* ---------- colección: la leyenda de estados sirve también de filtro ---------- */
  var productsGrid = document.querySelector(".products");
  var orderCard = document.querySelector(".order-card");
  var legend = document.querySelector(".legend");
  var filterLive = document.createElement("span");
  filterLive.className = "sr-only";
  filterLive.setAttribute("aria-live", "polite");
  var filterAll = null, filterHint = null;
  /* Qué se ve de la colección: el estado (la leyenda en escritorio, «Filtrar» en el móvil), el tipo de pieza o
     las favoritas (fichas del móvil) y el orden. Todo sale de las propias tarjetas: data-status, data-cat y
     data-slug los escribe scripts/sync_piezas.py. */
  var view = { status:"all", cat:"all", sort:"new" };
  var tools = document.getElementById("col-tools");
  var side = document.getElementById("col-side"), countEl = document.getElementById("col-count");   /* ordenador: columna de filtros y cuenta de piezas */
  var products = Array.prototype.slice.call(productsGrid.querySelectorAll(".product"));
  var favs = [];
  products.forEach(function(card, i){ card._n = i; });
  function pid(card){ return "p:" + card.getAttribute("data-slug"); }
  function pname(card){ return card.querySelector("h3").textContent; }
  function hintFilter(){
    /* en el móvil las fichas llevan solo el nombre del estado: su explicación se lee debajo al elegirlo */
    if (!filterHint) return;
    var label = view.status !== "all" && legend.querySelector('.filter[data-filter="' + view.status + '"] [data-i18n]');
    filterHint.textContent = label ? label.textContent + "." : "";
  }
  function fitOrderCard(){
    /* la tarjeta «¿Imaginas otra?» ocupa lo que quede libre en la última fila */
    if (!orderCard) return;
    var cols = getComputedStyle(productsGrid).gridTemplateColumns.split(" ").length;
    var shown = productsGrid.querySelectorAll(".product:not([hidden])").length;
    var span = cols - (shown % cols);
    orderCard.style.gridColumn = "span " + span;
    orderCard.classList.toggle("wide", span > 1);
  }
  function shows(card){
    if (view.status !== "all" && card.getAttribute("data-status") !== view.status) return false;
    if (view.cat === "favs") return favs.indexOf(pid(card)) >= 0;
    return view.cat === "all" || card.getAttribute("data-cat") === view.cat;
  }
  function toolLabels(){
    /* los dos botones del móvil son listas nativas con su texto encima: aquí se pone lo elegido */
    if (!tools) return;
    var sort = document.getElementById("col-sort"), st = document.getElementById("col-status");
    tools.querySelector(".tool-sort .tool-value").textContent = sort.options[sort.selectedIndex].textContent;
    tools.querySelector(".tool-filter .tool-value").textContent = view.status === "all" ? "" : " · " + st.options[st.selectedIndex].textContent.split(":")[0];
  }
  function applyView(){
    var shown = 0;
    products.forEach(function(card){
      card.hidden = !shows(card);
      if (!card.hidden){ shown++; card.classList.add("visible"); }
    });
    legend.querySelectorAll(".filter").forEach(function(b){ b.setAttribute("aria-pressed", b.getAttribute("data-filter") === view.status ? "true" : "false"); });
    if (tools){
      tools.querySelectorAll(".chip").forEach(function(c){ c.setAttribute("aria-pressed", c.getAttribute("data-cat") === view.cat ? "true" : "false"); });
      document.getElementById("col-status").value = view.status;
      tools.querySelector(".shop-empty").hidden = !(view.cat === "favs" && !shown);
      toolLabels();
    }
    filterLive.textContent = UI[current].fShown.replace("{n}", shown);
    if (side) side.querySelectorAll(".side-opt").forEach(function(o){ var c = o.getAttribute("data-cat"); o.setAttribute("aria-pressed", (c ? c === view.cat : o.getAttribute("data-filter") === view.status) ? "true" : "false"); });
    showCount(shown);
    hintFilter();
    fitOrderCard();
    geo = null; guideBuilt = false; request();
  }
  function applyFilter(key){ view.status = key; applyView(); }
  var RANK = { unica:0, encargo:1, vendido:2 };
  function sortCards(){
    var list = products.slice();
    if (view.sort === "name") list.sort(function(a, b){ return pname(a).localeCompare(pname(b), current, { sensitivity:"base" }) || a._n - b._n; });
    else if (view.sort === "avail") list.sort(function(a, b){ return (RANK[a.getAttribute("data-status")] - RANK[b.getAttribute("data-status")]) || a._n - b._n; });
    else list.sort(function(a, b){ return a._n - b._n; });
    list.forEach(function(card){ productsGrid.insertBefore(card, orderCard); });
  }
  if (legend && productsGrid){
    var kinds = ["unica", "encargo", "vendido"];
    legend.setAttribute("role", "group");
    legend.setAttribute("data-i18n-label", "fLabel");
    legend.setAttribute("aria-label", UI[current].fLabel);
    Array.prototype.slice.call(legend.children).forEach(function(span, i){
      var btn = document.createElement("button");
      btn.type = "button"; btn.className = "filter"; btn.setAttribute("data-filter", kinds[i]); btn.setAttribute("aria-pressed", "false");
      while (span.firstChild) btn.appendChild(span.firstChild);
      var n = document.createElement("span");
      n.className = "filter-n";
      n.textContent = productsGrid.querySelectorAll('.product[data-status="' + kinds[i] + '"]').length;
      btn.appendChild(n);
      legend.replaceChild(btn, span);
    });
    filterAll = document.createElement("button");
    filterAll.type = "button"; filterAll.className = "filter"; filterAll.setAttribute("data-filter", "all"); filterAll.setAttribute("aria-pressed", "true");
    filterAll.innerHTML = '<span class="filter-all"></span><span class="filter-n">' + productsGrid.querySelectorAll(".product").length + "</span>";
    legend.insertBefore(filterAll, legend.firstChild);
    filterHint = document.createElement("span");
    filterHint.className = "filter-hint";
    legend.appendChild(filterHint);
    legend.parentNode.insertBefore(filterLive, legend.nextSibling);   /* fuera de la leyenda: donde mandan las fichas, la leyenda no se ve y el aviso se perdería */
    legend.classList.add("filters");
    legend.addEventListener("click", function(ev){
      var b = ev.target.closest(".filter");
      if (!b) return;
      var key = b.getAttribute("data-filter");
      applyFilter(b.getAttribute("aria-pressed") === "true" ? "all" : key);
    });
  }

  /* fichas de tipo y favoritas, orden y estado (móvil) */
  if (tools){
    tools.querySelectorAll(".chip").forEach(function(chip){
      var cat = chip.getAttribute("data-cat");
      if (cat === "favs") return;
      chip.querySelector(".chip-n").textContent = "(" + (cat === "all" ? products.length : products.filter(function(c){ return c.getAttribute("data-cat") === cat; }).length) + ")";
    });
    tools.querySelector(".chips").addEventListener("click", function(ev){
      var chip = ev.target.closest(".chip");
      if (!chip) return;
      view.cat = chip.getAttribute("data-cat");
      applyView();
    });
    document.getElementById("col-status").addEventListener("change", function(){ applyFilter(this.value); });
    document.getElementById("col-sort").addEventListener("change", function(){
      view.sort = this.value;
      sortCards(); toolLabels();
      geo = null; guideBuilt = false; request();
    });
    langBtn.addEventListener("click", function(){ if (view.sort === "name") sortCards(); toolLabels(); });
    toolLabels();
  }
  /* ordenador: la columna de filtros maneja lo mismo que las fichas y la lista de estados (un tipo y un estado
     a la vez; pulsar el que está marcado lo quita) */
  var lastShown = 0;
  function showCount(n){ lastShown = n; if (countEl) countEl.textContent = n === 1 ? UI[current].onePiece : UI[current].nPieces.replace("{n}", n); }
  if (side){
    side.querySelectorAll(".side-opt").forEach(function(o){
      var c = o.getAttribute("data-cat"), f = o.getAttribute("data-filter");
      if (c === "favs") return;
      o.querySelector(".side-n").textContent = "(" + products.filter(function(card){ return c ? card.getAttribute("data-cat") === c : card.getAttribute("data-status") === f; }).length + ")";
    });
    side.addEventListener("click", function(ev){
      var o = ev.target.closest(".side-opt");
      if (!o) return;
      var on = o.getAttribute("aria-pressed") === "true", c = o.getAttribute("data-cat");
      if (c) view.cat = on ? "all" : c; else view.status = on ? "all" : o.getAttribute("data-filter");
      applyView();
    });
    langBtn.addEventListener("click", function(){ showCount(lastShown); });
    showCount(products.length);
  }
  /* favoritas: se guardan en este navegador; el corazón de cada tarjeta las marca y la ficha «Favoritas» las reúne */
  function renderFavs(){
    var t = UI[current];
    products.forEach(function(card){
      var btn = card.querySelector(".fav");
      if (!btn) return;
      var on = favs.indexOf(pid(card)) >= 0;
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.setAttribute("aria-label", (on ? t.favDel : t.favAdd) + ": " + pname(card));
    });
    if (tools) tools.querySelector('.chip[data-cat="favs"] .chip-n').textContent = "(" + favs.length + ")";
    if (side) side.querySelector('.side-opt[data-cat="favs"] .side-n').textContent = "(" + favs.length + ")";
  }
  products.forEach(function(card){
    var btn = card.querySelector(".fav");
    if (!btn) return;
    btn.addEventListener("click", function(){
      var id = pid(card), i = favs.indexOf(id);
      if (i >= 0) favs.splice(i, 1); else favs.push(id);
      try { if (favs.length) localStorage.setItem("clop-favoritas", JSON.stringify(favs)); else localStorage.removeItem("clop-favoritas"); } catch(e){}
      renderFavs();
      if (view.cat === "favs") applyView();
    });
  });
  try {
    favs = JSON.parse(localStorage.getItem("clop-favoritas") || "[]").filter(function(id){ return products.some(function(c){ return pid(c) === id; }); });
  } catch(e){ favs = []; }
  renderFavs();
  langBtn.addEventListener("click", renderFavs);

  /* ---------- patrones (móvil): fichas por tipo y lo que incluye cada uno en lista ----------
     La línea «PDF · 14 páginas · plantillas a tamaño real · …» de cada patrón se parte en una lista con iconos.
     Sale del propio texto (el mismo que se traduce), así que no hay nada que mantener dos veces. */
  var patTools = document.getElementById("pat-tools");
  var patterns = Array.prototype.slice.call(document.querySelectorAll(".pattern-grid .pattern"));
  var FEAT_ICONS = ['<path d="M7 3.5h7l4 4v13H7zM14 3.5v4h4M9.5 12h6M9.5 15h6"/>', '<path d="M12 4l8 4.2-8 4.200-8-4.200zM4.500 12l7.500 4 7.500-4M4.500 15.800l7.500 4 7.500-4"/>'.replace(/(\d)00(?=\D)/g, "$1"), '<path d="M5 12.500l4.500 4.500L19 7.500"/>'.replace(/(\d)00(?=\D)/g, "$1")];
  function listFeatures(){
    patterns.forEach(function(card){
      var src = card.querySelector(".pattern-includes");
      if (!src) return;
      var parts = src.textContent.split(" · ").map(function(x){ return x.trim(); }).filter(Boolean);
      if (parts.length > 2) parts.splice(0, 2, parts[0] + " · " + parts[1]);       /* «PDF · 14 páginas» va junto */
      var ul = card.querySelector(".pattern-feats");
      if (!ul){ ul = document.createElement("ul"); ul.className = "pattern-feats"; src.parentNode.insertBefore(ul, src.nextSibling); }
      ul.innerHTML = parts.map(function(text, i){
        return '<li><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">' + FEAT_ICONS[Math.min(i, FEAT_ICONS.length - 1)] + "</svg><span>" +
               text.charAt(0).toUpperCase() + text.slice(1) + "</span></li>";
      }).join("");
      card.classList.add("has-feats");
    });
  }
  listFeatures();
  langBtn.addEventListener("click", listFeatures);
  if (patTools){
    patTools.querySelectorAll(".chip").forEach(function(chip){
      var cat = chip.getAttribute("data-cat");
      var n = cat === "all" ? patterns.length : patterns.filter(function(c){ return c.getAttribute("data-cat") === cat; }).length;
      chip.querySelector(".chip-n").textContent = "(" + n + ")";
      if (!n) chip.hidden = true;
    });
    patTools.addEventListener("click", function(ev){
      var chip = ev.target.closest(".chip");
      if (!chip) return;
      var cat = chip.getAttribute("data-cat");
      patTools.querySelectorAll(".chip").forEach(function(c){ c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
      patterns.forEach(function(card){
        card.hidden = cat !== "all" && card.getAttribute("data-cat") !== cat;
        if (!card.hidden) card.classList.add("visible");
      });
      geo = null; guideBuilt = false; request();
    });
  }

  /* ---------- el pedido: plantillas transfer y piezas de la colección en un solo mensaje de WhatsApp ----------
     Cada plantilla lleva «Añadir» y cada pieza, su cesta; lo elegido se guarda en este navegador y la barra
     de abajo arma un único mensaje con todo. Las plantillas llevan referencia y precio; las piezas van por su
     nombre y sin precio (se consulta). La web no cobra nada: el pedido se cierra por WhatsApp, como hasta
     ahora. Sin JavaScript queda el enlace directo de cada plantilla. En el pedido las piezas son «p:» + su slug. */
  var orderBar = document.getElementById("order-bar");
  var barBag = document.getElementById("bar-bag"), barBagN = document.getElementById("bar-bag-n");
  var orderList = document.getElementById("order-list");
  var orderToggle = document.getElementById("order-toggle");
  var orderSend = document.getElementById("order-send");
  var waNumber = (orderSend.getAttribute("href").match(/wa\.me\/(\d+)/) || [])[1];
  var transferCards = {}, pieceCards = {}, cart = [];
  function isPiece(id){ return id.indexOf("p:") === 0; }
  function money(n, lang){ return lang === "en" ? "€" + n.toFixed(2) : n.toFixed(2).replace(".", ",") + " €"; }
  function cartTotal(){ return cart.reduce(function(sum, id){ return isPiece(id) ? sum : sum + parseFloat(transferCards[id].card.getAttribute("data-price")); }, 0); }
  var STATUS_ES = { unica:"pieza única", encargo:"por encargo", vendido:"vendida: me gustaría una parecida" };
  function orderMessage(){
    /* siempre en español: es lo que lee el taller */
    var pieces = cart.filter(isPiece), sheets = cart.filter(function(id){ return !isPiece(id); });
    var line = function(sku){ return "Ref. " + sku + " (" + transferCards[sku].card.getAttribute("data-name") + ")"; };
    var piece = function(id){
      var card = pieceCards[id].card, h = card.querySelector("h3"), box = document.createElement("div");
      box.innerHTML = h.getAttribute("data-es") || h.innerHTML;       /* el nombre en español aunque la página esté en inglés */
      return box.textContent + " (" + STATUS_ES[card.getAttribute("data-status")] + ")";
    };
    var sheetsText = function(lead){
      if (sheets.length === 1) return lead + " la plantilla Transfer DTF " + line(sheets[0]) + " - " + money(cartTotal(), "es");
      return lead + " estas plantillas Transfer DTF:\n" + sheets.map(function(sku){ return "- " + line(sku); }).join("\n") +
             "\nTotal: " + sheets.length + " plantillas - " + money(cartTotal(), "es");
    };
    if (!pieces.length) return sheetsText("¡Hola! Quiero pedir");
    var msg = pieces.length === 1 ? "¡Hola! Me interesa esta pieza de la colección: " + piece(pieces[0])
                                  : "¡Hola! Me interesan estas piezas de la colección:\n" + pieces.map(function(id){ return "- " + piece(id); }).join("\n");
    return sheets.length ? msg + "\n\n" + sheetsText("Y quiero pedir") : msg;
  }
  function renderCart(){
    var t = UI[current];
    Object.keys(transferCards).forEach(function(sku){
      var on = cart.indexOf(sku) >= 0, btn = transferCards[sku].btn;
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.innerHTML = (on ? '<span aria-hidden="true">✓</span> ' + t.added : '<span aria-hidden="true">+</span> ' + t.add) +
                      '<span class="sr-only"> ' + transferCards[sku].card.querySelector("h4").textContent + "</span>";
    });
    Object.keys(pieceCards).forEach(function(id){
      var on = cart.indexOf(id) >= 0, e = pieceCards[id];
      e.btn.setAttribute("aria-pressed", on ? "true" : "false");
      e.btn.setAttribute("aria-label", (on ? t.removeLong : t.addLong) + ": " + pname(e.card));
    });
    orderBar.hidden = !cart.length;
    document.body.classList.toggle("has-order", !!cart.length);
    if (barBagN){ barBagN.textContent = cart.length; barBagN.setAttribute("data-n", cart.length); }
    if (!cart.length){ orderList.hidden = true; orderToggle.setAttribute("aria-expanded", "false"); return; }
    var pieces = cart.filter(isPiece).length, sheets = cart.length - pieces, parts = [];
    if (pieces) parts.push(pieces + " " + (pieces === 1 ? t.ordPiece : t.ordPieces));
    if (sheets) parts.push(sheets + " " + (sheets === 1 ? t.ordOne : t.ordMany));
    document.getElementById("order-count").innerHTML = '<span class="order-your">' + t.ordYour + " · </span>" + parts.join(", ");
    document.getElementById("order-total").textContent = sheets ? money(cartTotal(), current) + (pieces ? " + " + t.ordAsk : "") : t.ordAskCap;
    orderSend.href = "https://wa.me/" + waNumber + "?text=" + encodeURIComponent(orderMessage());
    orderList.innerHTML = cart.map(function(id){
      var row = isPiece(id)
        ? "<span><b>" + pname(pieceCards[id].card) + "</b> " + pieceCards[id].card.querySelector(".status [data-i18n]").textContent + "</span>"
        : "<span><b>Ref. " + id + "</b> " + transferCards[id].card.querySelector("h4").textContent + "</span>";
      var what = isPiece(id) ? pname(pieceCards[id].card) : id;
      return "<li>" + row + '<button type="button" class="order-remove" data-sku="' + id + '">' + t.ordRemove + '<span class="sr-only"> ' + what + "</span></button></li>";
    }).join("") + '<li class="order-clear-row"><button type="button" class="order-clear">' + t.ordClear + "</button></li>";
    try { localStorage.setItem("clop-pedido", JSON.stringify(cart)); } catch(e){}
  }
  function toggleCart(sku){
    var i = cart.indexOf(sku);
    if (i >= 0) cart.splice(i, 1); else cart.push(sku);
    if (!cart.length){ try { localStorage.removeItem("clop-pedido"); } catch(e){} }
    renderCart();
  }
  document.querySelectorAll(".transfer[data-available]").forEach(function(card){
    var link = card.querySelector("a.pill"), sku = card.getAttribute("data-sku");
    if (!link || !sku) return;
    var btn = document.createElement("button");
    btn.type = "button"; btn.className = "pill pill-sm pill-line add-btn";
    link.hidden = true;
    link.parentNode.appendChild(btn);
    transferCards[sku] = { card:card, btn:btn, link:link };
    btn.addEventListener("click", function(){ toggleCart(sku); });
  });
  products.forEach(function(card){
    var btn = card.querySelector(".bag");
    if (!btn) return;
    pieceCards[pid(card)] = { card:card, btn:btn };
    btn.addEventListener("click", function(){ toggleCart(pid(card)); });
  });
  try {
    JSON.parse(localStorage.getItem("clop-pedido") || "[]").forEach(function(id){ if ((transferCards[id] || pieceCards[id]) && cart.indexOf(id) < 0) cart.push(id); });
  } catch(e){}
  /* la cesta de la barra (ordenador): abre la lista del pedido; sin nada elegido, lleva a la colección */
  if (barBag) barBag.addEventListener("click", function(){
    if (!cart.length){ document.getElementById("coleccion").scrollIntoView(); return; }
    orderList.hidden = false; orderToggle.setAttribute("aria-expanded", "true"); orderToggle.focus();
  });
  orderToggle.addEventListener("click", function(){
    orderList.hidden = !orderList.hidden;
    orderToggle.setAttribute("aria-expanded", orderList.hidden ? "false" : "true");
  });
  orderList.addEventListener("click", function(ev){
    var rm = ev.target.closest(".order-remove");
    if (rm) toggleCart(rm.getAttribute("data-sku"));
    else if (ev.target.closest(".order-clear")){ cart = []; try { localStorage.removeItem("clop-pedido"); } catch(e){} renderCart(); orderToggle.focus(); }
  });
  function relabelShop(){
    if (filterAll) filterAll.querySelector(".filter-all").textContent = UI[current].fAll;
    hintFilter();
    renderCart();
  }
  relabelShop();
  fitOrderCard();
  langBtn.addEventListener("click", relabelShop);
  addEventListener("resize", fitOrderCard);

  /* ---------- ventana de detalle de pieza ---------- */
  var dialog = document.getElementById("product-dialog");
  var opener = null, dialogSku = null, dialogName = "";
  var dOrder = document.getElementById("detail-order"), dAdd = document.getElementById("detail-add");
  var dForm = document.getElementById("detail-form"), dHelp = document.getElementById("detail-help");
  var dImg = document.getElementById("detail-image");
  var closeTimer;
  function showDialog(){
    clearTimeout(closeTimer); dialog.classList.remove("closing");
    if (dialog.open) dialog.close();
    if (typeof dialog.showModal === "function") dialog.showModal(); else dialog.setAttribute("open", "");
    document.documentElement.classList.add("modal-open");
    dialog.querySelector(".detail-layout").scrollTop = 0;
    dialog.querySelector(".detail-copy").scrollTop = 0;
  }
  function showPhoto(img){
    /* Primero la miniatura de la tarjeta, que ya está cargada: la ventana se abre con la foto puesta y a su
       tamaño (nunca se ve la de la pieza anterior ni un hueco). La foto grande la sustituye en cuanto llega. */
    var thumb = img.currentSrc || img.src, full = img.getAttribute("data-full") || "";
    dImg.alt = img.alt;
    dImg.style.aspectRatio = img.naturalWidth ? img.naturalWidth + " / " + img.naturalHeight : "";
    dImg.src = thumb;
    dImg.setAttribute("data-want", full);
    if (!full) return;
    var big = new Image();
    big.onload = function(){ if (dImg.getAttribute("data-want") === full) dImg.src = full; };
    big.src = full;
  }
  function openPiece(card, from){
    opener = from; dialogSku = pid(card);
    var status = card.querySelector(".status");
    var post = card.getAttribute("data-post");
    var kind = card.getAttribute("data-status");
    showPhoto(card.querySelector(".product-photo img"));
    document.getElementById("detail-status").innerHTML = status.innerHTML;
    dialogName = card.querySelector("h3").textContent;
    document.getElementById("detail-name").textContent = dialogName;
    document.getElementById("detail-description").textContent = card.querySelector(".product-desc").textContent;
    dHelp.textContent = UI[current][kind === "vendido" ? "helpSold" : kind === "encargo" ? "helpOrd" : "helpUni"];
    dAdd.className = "pill pill-line"; dAdd.hidden = false;
    labelDialogAdd();
    dOrder.className = "pill";
    dOrder.href = "https://ig.me/m/clop_patchwork";
    dOrder.hidden = false;
    dOrder.innerHTML = UI[current][kind === "vendido" ? "similar" : "order"] + ' <span aria-hidden="true">↗</span>';
    dForm.hidden = false;
    var link = document.getElementById("detail-post");
    link.hidden = !post;
    if (post) link.href = post;
    showDialog();
  }
  document.querySelectorAll(".product").forEach(function(card){
    card.querySelectorAll(".product-photo, .product-title button").forEach(function(b){
      b.addEventListener("click", function(ev){ openPiece(card, ev.detail === 0 ? b : null); });
    });
    /* la tarjeta entera abre la pieza (en el móvil se toca el nombre igual que la foto), salvo si se está seleccionando texto */
    card.addEventListener("click", function(ev){
      if (ev.target.closest("button, a") || String(getSelection())) return;
      openPiece(card, null);
    });
  });
  /* las plantillas transfer usan la misma ventana: hoja en grande y botón de añadir al pedido */
  function labelDialogAdd(){
    if (!dialogSku) return;
    var on = cart.indexOf(dialogSku) >= 0;
    dAdd.setAttribute("aria-pressed", on ? "true" : "false");
    dAdd.textContent = UI[current][on ? "removeLong" : "addLong"];
  }
  function openTransfer(card, from){
    opener = from;
    var entry = transferCards[card.getAttribute("data-sku")];
    showPhoto(card.querySelector(".transfer-art img"));
    document.getElementById("detail-status").textContent = card.querySelector(".status").textContent;
    dialogName = card.querySelector("h4").textContent;
    document.getElementById("detail-name").textContent = dialogName;
    document.getElementById("detail-description").textContent = card.querySelector(".transfer-desc").textContent;
    dialogSku = entry ? card.getAttribute("data-sku") : null;
    dHelp.textContent = entry ? UI[current].helpDtf : "";
    dAdd.className = "pill"; dAdd.hidden = !entry;
    labelDialogAdd();
    dOrder.hidden = !entry;
    if (entry){ dOrder.className = "text-link"; dOrder.href = entry.link.href; dOrder.innerHTML = UI[current].onlyThis + ' <span aria-hidden="true">↗</span>'; }
    dForm.hidden = true;
    document.getElementById("detail-post").hidden = true;
    showDialog();
  }
  document.querySelectorAll("button.transfer-art").forEach(function(b){
    var card = b.closest(".transfer");
    b.addEventListener("click", function(ev){ openTransfer(card, ev.detail === 0 ? b : null); });
    card.addEventListener("click", function(ev){
      if (ev.target.closest("button, a") || String(getSelection())) return;
      openTransfer(card, null);
    });
  });
  dAdd.addEventListener("click", function(){ if (dialogSku){ toggleCart(dialogSku); labelDialogAdd(); } });
  /* quien no usa Instagram escribe por el formulario, con la pieza ya anotada */
  dForm.addEventListener("click", function(){
    var msg = document.getElementById("f-msg");
    if (!msg.value.trim()) msg.value = UI[current].formPiece.replace("{name}", dialogName);
    opener = null;
    clearTimeout(closeTimer); dialog.classList.remove("closing");
    dialog.close();
    document.getElementById("contact-form").scrollIntoView({ block:"center" });
    msg.focus({ preventScroll:true });
    try { msg.setSelectionRange(msg.value.length, msg.value.length); } catch(e){}
  });
  function closeDialog(){
    /* se va por donde vino (hacia abajo en el móvil) en vez de desaparecer de golpe */
    if (!dialog.open || dialog.classList.contains("closing")) return;
    if (!document.documentElement.classList.contains("motion")) return dialog.close();
    dialog.classList.add("closing");
    closeTimer = setTimeout(function(){ dialog.classList.remove("closing"); dialog.close(); }, 240);
  }
  dialog.querySelector(".close").addEventListener("click", closeDialog);
  dialog.addEventListener("cancel", function(ev){ ev.preventDefault(); closeDialog(); });   /* tecla Escape */
  dialog.addEventListener("click", function(ev){
    if (ev.target !== dialog) return;
    var r = dialog.getBoundingClientRect();
    if (ev.clientX < r.left || ev.clientX > r.right || ev.clientY < r.top || ev.clientY > r.bottom) closeDialog();
  });
  dialog.addEventListener("close", function(){
    document.documentElement.classList.remove("modal-open");
    /* abierto con el teclado: el foco vuelve a quien lo abrió. Con el dedo o el ratón se suelta, para que
       no quede un anillo de foco sobre la tarjeta ni se mueva la página */
    if (opener) opener.focus({ preventScroll:true });
    else if (document.activeElement && document.activeElement.closest(".product, .transfer")) document.activeElement.blur();
  });

  /* ---------- formulario de contacto → Web3Forms (llega al buzón del taller) ---------- */
  var form = document.getElementById("contact-form");
  var formNote = document.getElementById("form-note");
  var FORM_MSG = {
    es:{ sending:"Enviando…", ok:"Mensaje enviado. Te responderemos muy pronto.",
         err:"No se pudo enviar. Inténtalo de nuevo o escríbenos por Instagram: @clop_patchwork." },
    en:{ sending:"Sending…", ok:"Message sent. We’ll get back to you very soon.",
         err:"It couldn’t be sent. Try again or message us on Instagram: @clop_patchwork." }
  };
  /* el mismo mensaje, por WhatsApp: abre el chat del taller con el texto ya escrito (no hace falta el correo) */
  document.getElementById("form-wa").addEventListener("click", function(){
    var msg = document.getElementById("f-msg"), name = document.getElementById("f-name").value.trim();
    if (!msg.value.trim()) { msg.reportValidity(); msg.focus(); return; }
    var hello = current === "en" ? (name ? "Hi! I'm " + name + ". " : "Hi! ") : (name ? "¡Hola! Soy " + name + ". " : "¡Hola! ");
    window.open("https://wa.me/34686422232?text=" + encodeURIComponent(hello + msg.value.trim()), "_blank", "noopener");
  });
  form.addEventListener("submit", function(e){
    e.preventDefault();
    var t = FORM_MSG[current];
    var submit = form.querySelector('button[type="submit"]');
    submit.disabled = true;
    formNote.textContent = t.sending;
    /* FormData mantiene la petición «simple» (sin preflight, que su API rechaza) */
    var fd = new FormData();
    fd.append("access_key", "9c4bfaa4-4465-4d94-9705-827054ba3276");
    fd.append("subject", "Nuevo mensaje desde cloppatchwork.com");
    fd.append("from_name", "Web de CLOP");
    fd.append("name", document.getElementById("f-name").value.trim());
    fd.append("email", document.getElementById("f-mail").value.trim());
    fd.append("message", document.getElementById("f-msg").value.trim());
    if (form.querySelector(".botcheck").checked) fd.append("botcheck", "on");
    fetch("https://api.web3forms.com/submit", { method:"POST", headers:{ "Accept":"application/json" }, body:fd })
      .then(function(r){ if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(function(data){
        if (String(data.success) !== "true") throw new Error("not delivered");
        form.reset();
        formNote.textContent = t.ok;
      })
      .catch(function(){ formNote.textContent = t.err; })
      .finally(function(){ submit.disabled = false; });
  });

  /* ---------- PayPal para los patrones en PDF ----------
     Cada botón «Comprar» abre la página de pago de PayPal con el patrón y el
     precio ya puestos (enlace estándar «Comprar ahora» a la cuenta del taller).
     La web nunca toca dinero ni tarjetas. Al terminar, PayPal devuelve a
     ?pago=ok y aquí se muestra el agradecimiento. */
  function payLang(lang){
    document.querySelectorAll("a.pay").forEach(function(a){
      a.href = a.href.replace(/([?&]lc=)[A-Z]{2}/, "$1" + (lang === "en" ? "GB" : "ES"));
    });
  }
  payLang(current);
  langBtn.addEventListener("click", function(){ payLang(current); });
  if (/[?&]pago=ok(&|$)/.test(location.search)){
    var thanks = document.getElementById("pay-thanks");
    thanks.hidden = false;
    document.getElementById("patrones").scrollIntoView();
    try { history.replaceState(null, "", location.pathname + "#patrones"); } catch(e){}
  }

  /* ---------- enlaces externos en pestaña nueva ---------- */
  document.querySelectorAll('a[href^="http"]').forEach(function(a){
    a.target = "_blank"; a.rel = "noopener";
    a.setAttribute("aria-describedby", "new-tab-note");
  });

  /* ---------- movimiento ---------- */
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  var heroArt = document.querySelector(".hero-art");
  var process = document.querySelector(".process");
  var steps = Array.prototype.slice.call(document.querySelectorAll(".step"));
  var needle = document.querySelector(".hero-needle");
  var desktopSteps = window.matchMedia("(min-width: 821px)");
  var introStart = performance.now();
  var pointerX = 0, pointerY = 0, scheduled = false;

  /* ---------- el hilo del concepto se cose a sí mismo ----------
     hilo.png es el hilo pintado, separado del fondo. hilo-orden.png dice en qué
     momento pasa la aguja por cada píxel (canal R) y a qué tramo pertenece
     (canal G: 1 = carrete → bolso, que es el que sigue la aguja). */
  var threadImg = document.querySelector(".hero-thread-img");
  var threadCanvas = document.querySelector(".hero-thread-canvas");
  var stitch = null, stitchDone = false;
  function finishThread(){ stitchDone = true; threadImg.classList.add("done"); threadCanvas.style.visibility = "hidden"; }
  function loadImage(src){
    return new Promise(function(ok, fail){ var im = new Image(); im.onload = function(){ ok(im); }; im.onerror = fail; im.src = src; });
  }
  function pixels(im){
    var c = document.createElement("canvas"); c.width = im.naturalWidth; c.height = im.naturalHeight;
    var x = c.getContext("2d"); x.drawImage(im, 0, 0);
    return x.getImageData(0, 0, c.width, c.height);
  }
  var stageShown = document.querySelector(".hero-stage").getClientRects().length > 0;
  if (!reduced.matches && threadCanvas.getContext && stageShown){
    Promise.all([loadImage(threadImg.getAttribute("data-src") || threadImg.getAttribute("src")), loadImage("img/arte/hilo-orden.png")]).then(function(ims){
      var src = pixels(ims[0]), ord = pixels(ims[1]).data, w = src.width;
      var buckets = []; for (var b = 0; b < 256; b++) buckets.push([]);
      var sx = new Float64Array(256), sy = new Float64Array(256), sn = new Float64Array(256);
      var x0 = w, y0 = src.height, x1 = 0, y1 = 0;
      for (var i = 0; i < ord.length; i += 4){
        var v = ord[i]; if (!v) continue;
        var p = i >> 2, px = p % w, py = (p - px) / w;
        buckets[v].push(i);
        if (ord[i + 1] === 1){ sx[v] += px; sy[v] += py; sn[v]++; }
        if (px < x0) x0 = px; if (px > x1) x1 = px; if (py < y0) y0 = py; if (py > y1) y1 = py;
      }
      var path = [], last = null;
      for (var k = 0; k < 256; k++){ if (sn[k]) last = { x:sx[k] / sn[k], y:sy[k] / sn[k] }; path.push(last); }
      for (var j = 0; j < 256 && !path[j]; j++);
      for (var q = 0; q < j; q++) path[q] = path[j];
      var ctx = threadCanvas.getContext("2d");
      stitch = { ctx:ctx, src:src.data, out:ctx.createImageData(w, src.height), buckets:buckets, path:path, level:0,
                 box:[x0, y0, x1 - x0 + 1, y1 - y0 + 1] };
      introStart = performance.now();
      request();
    }).catch(finishThread);
  } else {
    finishThread();
  }
  function drawThread(travel){
    if (!stitch || stitchDone) return;
    var target = Math.round(travel * 255), s = stitch;
    if (target <= s.level) return;
    for (var v = s.level + 1; v <= target; v++){
      var list = s.buckets[v];
      for (var n = 0; n < list.length; n++){
        var i = list[n];
        s.out.data[i] = s.src[i]; s.out.data[i + 1] = s.src[i + 1]; s.out.data[i + 2] = s.src[i + 2]; s.out.data[i + 3] = s.src[i + 3];
      }
    }
    s.level = target;
    s.ctx.putImageData(s.out, 0, 0, s.box[0], s.box[1], s.box[2], s.box[3]);
    if (target >= 255) finishThread();
  }
  function clamp(x){ return Math.min(1, Math.max(0, x)); }
  function ease(t){ return t * t * (3 - 2 * t); }

  var strip = document.querySelector(".m-strip");
  /* Posiciones de maquetación que usa cada fotograma. Se miden una vez, y otra cuando la página cambia de tamaño
     (rebuildGuide): leerlas en cada fotograma, mezcladas con los cambios de estilo, obligaba al navegador a
     rehacer la maquetación varias veces por fotograma, y en el móvil el movimiento iba a tirones. Se suman los
     offsetTop en vez de usar getBoundingClientRect: no les afectan las transformaciones de las animaciones. */
  var geo = null, heroTf = "", needleOn = false;
  function docTop(el){ var y = 0; while (el){ y += el.offsetTop; el = el.offsetParent; } return y; }
  function measure(){
    geo = { strip:strip ? strip.offsetHeight : 0, heroTop:docTop(hero), heroH:hero.offsetHeight || 1, pageTop:docTop(pageEl),
            small:pageEl.clientWidth <= 820, procTop:docTop(process), procH:process.offsetHeight || 1,
            steps:steps.map(function(s){ return { top:docTop(s), h:s.offsetHeight || 1, a:-1 }; }),
            photos:Array.prototype.map.call(storyPhotos, function(img){ return { top:docTop(img), h:img.offsetHeight, shift:null }; }) };
  }
  function setStep(s, g, a, axis, from){
    a = Math.round(a * 1000) / 1000;
    if (a === g.a) return;
    g.a = a;
    s.style.opacity = a;
    s.style.transform = a === 1 ? "none" : axis + ((1 - a) * from) + "px)";
  }
  function frame(){
    scheduled = false;
    /* primero todo lo que se lee de la página; después solo se escribe */
    var y = window.scrollY, vh = window.innerHeight;
    if (!geo) measure();
    var tipY = vh * .7 + y - geo.pageTop;   /* altura de la aguja en coordenadas de .page: algo por debajo del centro de la ventana */
    if (!guideBuilt) buildGuide(tipY);
    /* la barra no tiene fondo mientras se está arriba del todo, encima de la pared de la portada; lo recupera al bajar */
    var heroBox = topbar._hero || (topbar._hero = document.querySelector(".hero"));   /* donde la portada es una sola escena, la barra va sin fondo hasta que el titular llega a ella */
    topbar.classList.toggle("solid", y > (heroBox && window.matchMedia("(max-width:599px),(min-width:821px)").matches ? Math.max(geo.strip + 6, (topbar._copy || (topbar._copy = heroBox.querySelector(".hm-title"))).getBoundingClientRect().top + y - topbar.offsetHeight - 8) : geo.strip + 6));
    if (reduced.matches){
      heroArt.style.transform = "none"; heroTf = "";
      if (!stitchDone) finishThread();
      steps.forEach(function(s, i){ s.style.opacity = 1; s.style.transform = "none"; geo.steps[i].a = -1; });
      drawGuide(tipY);   /* sin movimiento: el hilo aparece ya cosido */
      return;
    }
    var intro = clamp((performance.now() - introStart - 1250) / 2100);  /* la aguja arranca en cuanto el bolso se asienta */
    var hp = clamp((y - geo.heroTop) / geo.heroH);
    var tf = "translate(" + (pointerX * (1 - hp) * 3) + "px," + (pointerY * (1 - hp) * 2 - hp * 5) + "px) scale(" + (1.008 + hp * .025) + ")";
    if (tf !== heroTf){ heroArt.style.transform = tf; heroTf = tf; }
    var travel = stitch ? clamp(1 - (1 - intro) * (1 - intro) + hp * .35) : 0;   /* rápido al principio, se frena al llegar */
    drawThread(travel);
    var active = !!stitch && !stitchDone && geo.heroTop + geo.heroH - y > 0;
    var tip = active && stitch.path[Math.round(travel * 255)];
    if (tip){
      needle.setAttribute("transform", "translate(" + tip.x + " " + tip.y + ") rotate(" + (-12 + Math.sin(travel * 6) * 20) + ")");
      needle.style.opacity = Math.sin(travel * Math.PI) * .9;
      needleOn = true;
    } else if (needleOn){ needle.style.opacity = 0; needleOn = false; }
    var threadMoving = drawGuide(tipY);
    geo.photos.forEach(function(g, i){
      if (g.top - y > vh * 1.5 || g.top + g.h - y < -vh * .5) return;   /* lejos de la ventana: no se toca */
      var shift = (((g.top + g.h / 2 - y - vh / 2) / vh) * (i ? -26 : 18)).toFixed(1) + "px";
      if (shift !== g.shift){ storyPhotos[i].style.setProperty("--shift", shift); g.shift = shift; }
    });
    if (desktopSteps.matches){
      var p = clamp((vh * .86 - (geo.procTop - y)) / (Math.min(geo.procH, vh) * .85));
      steps.forEach(function(s, i){ setStep(s, geo.steps[i], ease(clamp((p - i * .18) / .4)), "translateY(", 22); });
    } else {
      /* movil: cada paso entra desde la izquierda al llegar a la vista; la linea de puntadas se cose entre ellos */
      steps.forEach(function(s, i){
        var g = geo.steps[i];
        setStep(s, g, ease(clamp((vh * .92 - (g.top - y)) / (g.h * .9))), "translateX(", -28);
      });
    }
    if ((((active || !stitch) && !stitchDone) || threadMoving) && !document.hidden) request();
  }
  function request(){ if (!scheduled){ scheduled = true; requestAnimationFrame(frame); } }
  function enable(){ document.documentElement.classList.toggle("motion", !reduced.matches); request(); }

  /* índices para las cascadas (piezas de los bloques, miniaturas, valores) */
  document.querySelectorAll(".pattern-art svg").forEach(function(svg){
    Array.prototype.forEach.call(svg.children, function(el, i){
      el.style.setProperty("--i", i);
      el.style.setProperty("--pr", (i % 2 ? 8 : -8) + "deg");
      el.style.setProperty("--py", (i % 2 ? 14 : -14) + "px");
    });
  });
  document.querySelectorAll(".ig-tile, .values li").forEach(function(el){
    el.style.setProperty("--i", Array.prototype.indexOf.call(el.parentNode.children, el));
  });

  var revealTargets = document.querySelectorAll(".reveal, .workshop-band");
  if ("IntersectionObserver" in window){
    var io = new IntersectionObserver(function(entries){
      /* lo que entra a la vez aparece en orden de lectura, con 90 ms entre uno y otro */
      var batch = entries.filter(function(e){ return e.isIntersecting; }).map(function(e){ return e.target; });
      batch.sort(function(a, b){
        var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
        return (ra.top - rb.top) || (ra.left - rb.left);
      });
      batch.forEach(function(el, i){
        el.style.setProperty("--d", Math.min(i, 5) * 0.09 + "s");
        el.classList.add("visible");
        io.unobserve(el);
      });
    }, { threshold:.12, rootMargin:"0px 0px -6% 0px" });
    revealTargets.forEach(function(el){ io.observe(el); });
  } else {
    revealTargets.forEach(function(el){ el.classList.add("visible"); });
  }

  var storyPhotos = document.querySelectorAll(".story-photos img");

  /* ---------- el hilo que cose los productos ----------
     No baja por el margen de la página. Cada rejilla de productos (colección, patrones,
     transfers) tiene su propio hilo, continuo y ondulado: baja por los huecos entre las
     fotos, de vez en cuando se mete por debajo del borde de una (una puntada), cruza por
     detrás de las fotos para cambiar de hueco y hace un rizo entre fila y fila. Avanza con
     el scroll, con algo de inercia para que se sienta como hilo y no como una barra.
     En escritorio queda además el tramo corto que une el hilo pintado de la portada con
     el de «Así nace una pieza». */
  var SVG = "http://www.w3.org/2000/svg";
  var pageEl = document.querySelector(".page");
  var guide = document.createElementNS(SVG, "svg");
  guide.setAttribute("class", "guide-thread");
  guide.setAttribute("aria-hidden", "true");
  pageEl.appendChild(guide);
  var threads = [], guideBuilt = false, guideLast = 0;
  var GRIDS = [[".products", ".product-photo", ".product"], [".pattern-grid", ".pattern-art", ".pattern"], [".transfer-grid", ".transfer-art", ".transfer"]];
  var NEEDLE = '<path d="M-15 8L15-8"/><path d="M-11 6L13-7"/>';

  function pageRect(el){
    /* posición de maquetación respecto a .page (offsetTop en cadena): ignora las transformaciones de las animaciones de entrada */
    var x = 0, y = 0, n = el;
    while (n && n !== pageEl){ x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; }
    return { left:x, top:y, width:el.offsetWidth, height:el.offsetHeight, right:x + el.offsetWidth, bottom:y + el.offsetHeight };
  }
  function smooth(pts){
    /* Catmull-Rom -> curvas cúbicas. Devuelve el hilo de tres maneras: el trazado entero (d, que sirve para
       saber si algo ha cambiado), sus curvas una a una (cmd, con el índice del último punto de cada una) y
       troceado en tramos rectos de unos 5 px: x, y y longitud acumulada (l). Con esa tabla se sabe cuánto hilo
       hay cosido a cada altura y por dónde va la aguja sin preguntárselo al SVG. Antes se usaba
       getPointAtLength, que recorre el trazado entero en cada consulta: hacerlo cada 6 px de un hilo de varios
       metros paraba la página más de un segundo en un móvil, y eso cada vez que se rehacía el hilo. */
    var d = "M" + pts[0][0].toFixed(1) + " " + pts[0][1].toFixed(1);
    var px = pts[0][0], py = pts[0][1], xs = [px], ys = [py], ls = [0], run = 0, cmd = [], end = [];
    for (var i = 0; i < pts.length - 1; i++){
      var p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
      var c1x = p1[0] + (p2[0] - p0[0]) / 6, c1y = p1[1] + (p2[1] - p0[1]) / 6;
      var c2x = p2[0] - (p3[0] - p1[0]) / 6, c2y = p2[1] - (p3[1] - p1[1]) / 6;
      var one = "C" + c1x.toFixed(1) + " " + c1y.toFixed(1) + " " + c2x.toFixed(1) + " " + c2y.toFixed(1) + " " + p2[0].toFixed(1) + " " + p2[1].toFixed(1);
      d += one;
      var rough = Math.hypot(c1x - p1[0], c1y - p1[1]) + Math.hypot(c2x - c1x, c2y - c1y) + Math.hypot(p2[0] - c2x, p2[1] - c2y);
      var n = Math.max(2, Math.min(32, Math.ceil(rough / 5)));
      for (var k = 1; k <= n; k++){
        var u = k / n, v = 1 - u, a = v * v * v, b = 3 * v * v * u, c = 3 * v * u * u, e = u * u * u;
        var x = a * p1[0] + b * c1x + c * c2x + e * p2[0], yy = a * p1[1] + b * c1y + c * c2y + e * p2[1];
        run += Math.hypot(x - px, yy - py);
        xs.push(px = x); ys.push(py = yy); ls.push(run);
      }
      cmd.push(one); end.push(xs.length - 1);
    }
    return { d:d, pts:pts, cmd:cmd, end:end, x:xs, y:ys, l:ls };
  }
  var PIECE = 420;   /* px de hilo por trozo */
  function addThread(line){
    /* El hilo se pinta en trozos cortos, uno detrás de otro. Al coser solo cambia el trozo por el que va la
       aguja, así el navegador repinta un recuadro pequeño en vez de la rejilla entera en cada fotograma. */
    var n = line.l.length, len = line.l[n - 1], parts = [], from = 0, at = 0;
    for (var i = 0; i < line.cmd.length; i++){
      var to = line.end[i];
      if (line.l[to] - line.l[at] < PIECE && i < line.cmd.length - 1) continue;
      var path = document.createElementNS(SVG, "path"), plen = line.l[to] - line.l[at];
      path.setAttribute("d", "M" + line.pts[from][0].toFixed(1) + " " + line.pts[from][1].toFixed(1) + line.cmd.slice(from, i + 1).join(""));
      path.setAttribute("pathLength", plen.toFixed(2));   /* las rayas se miden con esta longitud, la misma de la tabla */
      path.style.strokeDasharray = plen.toFixed(2) + " " + plen.toFixed(2);
      path.style.strokeDashoffset = plen.toFixed(2);
      path.style.visibility = "hidden";
      guide.appendChild(path);
      parts.push({ path:path, l0:line.l[at], l1:line.l[to], len:plen, st:0, off:null });
      from = i + 1; at = to;
    }
    var pin = document.createElementNS(SVG, "g");
    pin.setAttribute("class", "guide-needle");
    pin.innerHTML = NEEDLE;
    guide.appendChild(pin);
    /* El trazado sube y baja (ondas, rizos, cruces por detrás de las fotos). Para atarlo al scroll se
       guarda, tramo a tramo, la altura máxima alcanzada hasta ahí: esa tabla sí es creciente. */
    var reach = new Float32Array(n), top = -1e9;
    for (var j = 0; j < n; j++){ if (line.y[j] > top) top = line.y[j]; reach[j] = top; }
    var t = { parts:parts, cur:0, pin:pin, len:len, x:line.x, y:line.y, l:line.l, reach:reach, y0:reach[0], y1:reach[n - 1], L:0, drawn:-1, pinOn:false };
    threads.push(t);
    return t;
  }
  function setPiece(p, st, done){   /* 0: sin coser, 1: a medias (done px cosidos), 2: cosido entero */
    if (st === 1){
      var off = (p.len - done).toFixed(1);
      if (p.st !== 1){ p.path.style.visibility = "visible"; p.st = 1; p.off = null; }
      if (off !== p.off){ p.path.style.strokeDashoffset = off; p.off = off; }
    } else if (p.st !== st){
      p.path.style.visibility = st ? "visible" : "hidden";
      if (st){ p.path.style.strokeDashoffset = "0"; p.off = "0"; }
      p.st = st;
    }
  }
  function sew(t){   /* deja cada trozo como le toca para la longitud cosida t.L; solo escribe en los que cambian */
    var parts = t.parts, L = t.L, i = t.cur;
    while (i < parts.length - 1 && L >= parts[i].l1) i++;
    while (i > 0 && L < parts[i].l0) i--;
    for (var k = Math.min(i, t.cur); k <= Math.max(i, t.cur); k++) if (k !== i) setPiece(parts[k], k < i ? 2 : 0);
    t.cur = i;
    var p = parts[i], done = L - p.l0;
    if (done >= p.len - .05) setPiece(p, 2);
    else if (i === 0 && L < .5) setPiece(p, 0);   /* sin hilo cosido no debe quedar ni el punto del extremo redondeado */
    else setPiece(p, 1, Math.max(0, done));
  }
  function lengthAt(t, y){   /* cuánto hilo hay cosido cuando la aguja va por la altura y */
    if (y <= t.y0) return 0;
    if (y >= t.y1) return t.len;
    var lo = 0, hi = t.reach.length - 1;
    while (hi - lo > 1){ var mid = (lo + hi) >> 1; if (t.reach[mid] <= y) lo = mid; else hi = mid; }
    var span = t.reach[hi] - t.reach[lo];
    return Math.min(t.len, t.l[lo] + (span > 0 ? (y - t.reach[lo]) / span : 1) * (t.l[hi] - t.l[lo]));
  }
  function pointAt(t, L){    /* punto del hilo a esa longitud */
    var l = t.l, lo = 0, hi = l.length - 1;
    while (hi - lo > 1){ var mid = (lo + hi) >> 1; if (l[mid] <= L) lo = mid; else hi = mid; }
    var span = l[hi] - l[lo], f = span > 0 ? Math.min(1, Math.max(0, (L - l[lo]) / span)) : 0;
    return { x:t.x[lo] + (t.x[hi] - t.x[lo]) * f, y:t.y[lo] + (t.y[hi] - t.y[lo]) * f };
  }
  function weave(grid, def, seed){
    /* puntos del hilo de una rejilla; null si no hay huecos por los que bajar (una sola columna o fila deslizante) */
    var cs = getComputedStyle(grid);
    if (cs.overflowX === "auto" || cs.overflowX === "scroll" || cs.getPropertyValue("--thread").trim() === "0") return null;   /* la rejilla puede pedir ir sin hilo */
    var rows = [];
    grid.querySelectorAll(def[1]).forEach(function(ph){
      if (!ph.offsetWidth || !ph.offsetHeight) return;
      var b = pageRect(ph), card = ph.closest(def[2]), row = null;
      b.cardBottom = card ? pageRect(card).bottom : b.bottom;
      for (var i = 0; i < rows.length; i++) if (Math.abs(rows[i].top - b.top) < 12) row = rows[i];
      if (!row){ row = { top:b.top, items:[] }; rows.push(row); }
      row.items.push(b);
    });
    if (!rows.length) return null;
    rows.sort(function(a, b){ return a.top - b.top; });
    var widest = rows[0];
    rows.forEach(function(row){
      row.items.sort(function(a, b){ return a.left - b.left; });
      row.photoBottom = Math.max.apply(null, row.items.map(function(b){ return b.bottom; }));
      row.bottom = Math.max.apply(null, row.items.map(function(b){ return b.cardBottom; }));
      if (row.items.length > widest.items.length) widest = row;
    });
    var cols = widest.items, G = cols.length - 1;
    if (G < 1) return null;
    var gw = cols[1].left - cols[0].right;
    if (gw < 8) return null;
    var gx = [];
    for (var j = 0; j < G; j++) gx.push((cols[j].right + cols[j + 1].left) / 2);
    var amp = Math.max(1.5, gw / 2 - 5);                     /* onda visible: no toca las fotos */
    var ampText = Math.max(1, Math.min(7, gw / 2 - 12));     /* junto a los textos apenas se mece: no se acerca a las letras */
    var deep = gw / 2 + Math.min(13, Math.max(7, gw * .3));  /* puntada: se mete por debajo del borde de la foto */
    var half = Math.max(18, Math.min(42, gw));               /* distancia vertical entre cresta y cresta */
    var s = seed, side = 1;
    function rnd(){ var x = Math.sin(s++ * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
    var pts = [];
    function wave(x, yA, yB, a, tuckLeft, tuckRight, pitch){
      /* crestas alternas entre yA e yB; si hay foto a un lado, una de las crestas se cuela por debajo */
      var n = Math.max(2, Math.round((yB - yA) / (pitch || half))), st = (yB - yA) / n, tucks = {};
      function pick(frac, want){
        var best = -1;
        for (var i = 1; i < n; i++){
          var sd = (i % 2 ? -side : side);
          if (sd === want && !tucks[i] && (best < 0 || Math.abs(i / n - frac) < Math.abs(best / n - frac))) best = i;
        }
        if (best > 0) tucks[best] = 1;
      }
      if (n >= 3){
        if (tuckLeft) pick(tuckRight ? .34 : .5, -1);
        if (tuckRight) pick(tuckLeft ? .7 : .5, 1);
      }
      for (var i = 1; i < n; i++){
        side = -side;
        var reachX = tucks[i] ? deep : a * (.72 + .5 * rnd());
        pts.push([x + side * reachX, yA + i * st + (rnd() - .5) * st * .28]);
      }
    }
    function curl(x, cy, r, dir){   /* rizo: el hilo baja, da una vuelta y sigue */
      pts.push([x - dir * .1 * r, cy - 1.7 * r], [x, cy - .1 * r], [x + dir * .95 * r, cy + r], [x + dir * 1.95 * r, cy],
               [x + dir * .95 * r, cy - r], [x - dir * .25 * r, cy + .35 * r], [x - dir * .1 * r, cy + 1.8 * r]);
    }
    var entry = 0;
    pts.push([gx[0] - Math.min(16, amp + 6), rows[0].top - 16], [gx[0] + amp * .5, rows[0].top - 4]);
    rows.forEach(function(row, r){
      var k = row.items.length, T = row.top, B = row.photoBottom, next = rows[r + 1];
      /* por qué huecos pasa en esta fila: de un lado al otro, solo donde hay fotos que coser */
      var seq = [];
      if (G === 1) seq = [0];
      else if (entry <= (G - 1) / 2){ for (var a = entry; a <= Math.min(G - 1, k - 1); a++) seq.push(a); }
      else {
        var from = Math.min(entry, k - 1);
        if (from < entry){            /* la fila es más corta: el hilo se acerca por el pasillo de arriba */
          var y = T - Math.min(22, (T - rows[r - 1].bottom) / 2), x0 = gx[entry], x1 = gx[from], hops = Math.max(2, Math.round(Math.abs(x0 - x1) / 90));
          for (var h = 1; h < hops; h++) pts.push([x0 + (x1 - x0) * h / hops, y + (h % 2 ? 6 : -6)]);
          pts.push([x1 + amp * .4, T - 5]);
        }
        for (var c = from; c >= 0; c--) seq.push(c);
      }
      if (!seq.length) return;
      var m = seq.length;
      seq.forEach(function(g, i){
        var yA = i === 0 ? T - 2 : T + (B - T) * i / m + 8, yB = i === m - 1 ? B : T + (B - T) * (i + 1) / m - 8;
        var leftPhoto = g <= k - 1, rightPhoto = g + 1 <= k - 1;
        /* con un solo hueco no hay cruces: ahí las puntadas se cuelan bajo las fotos de los lados */
        wave(gx[g], yA, yB, amp, m === 1 && leftPhoto, m === 1 && rightPhoto);
        if (i < m - 1){   /* cruza por detrás de la foto hasta el hueco siguiente */
          var dir = seq[i + 1] > g ? 1 : -1, yc = T + (B - T) * (i + 1) / m, xa = gx[g], xb = gx[seq[i + 1]];
          pts.push([xa + dir * (gw / 2 + 16), yc - 3], [(xa + xb) / 2, yc + 7], [xb - dir * (gw / 2 + 16), yc + 3]);
          side = dir;       /* sale por ese lado: la siguiente cresta va al contrario */
        }
      });
      entry = seq[m - 1];
      var x = gx[entry];
      if (next){
        /* baja junto a los textos casi recto y hace un rizo en el pasillo antes de la fila siguiente */
        if (row.bottom - B > half * 1.5) wave(x, B + 6, row.bottom, ampText, false, false, half * 2.2);
        var gap = next.top - row.bottom, rr = Math.min(11, gap * .2);
        if (rr >= 5.5) curl(x, row.bottom + gap * .5, rr, r % 2 ? -1 : 1);
        else pts.push([x + side * ampText * .6, row.bottom + gap * .5]);
      } else {
        /* última fila: el hilo se remata justo bajo las fotos, sin bajar entre los textos */
        var rk = Math.min(7, gw / 2 - 9);
        if (rk >= 4){ curl(x, B + 17, rk, r % 2 ? -1 : 1); pts.push([x + (r % 2 ? 3 : -3), B + 17 + rk * 2.6]); }
        else pts.push([x - side * ampText, B + 10]);
      }
    });
    return pts;
  }
  var guideSig = "";
  function buildGuide(tipY){
    /* primero se lee toda la geometría; el SVG se toca al final, y solo si algo ha cambiado.
       El alto es el de la caja de .page (offsetHeight), no scrollHeight: en scrollHeight cuenta el propio SVG,
       así que al acortarse la página (un filtro) seguía midiendo lo de antes y quedaba un hueco bajo el pie. */
    var W = pageEl.clientWidth, H = pageEl.offsetHeight, lines = [];
    if (W > 820 && document.querySelector(".hero-stage").getClientRects().length){   /* solo donde la portada es el arte por capas */
      /* Dónde el hilo pintado toca los bordes (fracciones medidas sobre el arte): sale por debajo del
         bolso a .677 del ancho; en la banda asoma bajo los retales (.227,.385) y acaba en los destellos,
         a .22 de la altura de la banda por la derecha. */
      var stage = pageRect(document.querySelector(".hero-stage"));
      var band = pageRect(document.querySelector(".process-art"));
      var bx = function(f){ return band.left + band.width * f; }, by = function(f){ return band.top + band.height * f; };
      var ex = stage.left + stage.width * .677;
      lines.push(smooth([[ex, stage.bottom - 2], [ex, by(.03)], [ex, by(.40)], [bx(.34), by(.40)], [bx(.227), by(.385)],
                         [bx(.34), by(.40)], [bx(.90), by(.40)], [bx(.985), by(.30)], [bx(1), by(.22)]]));
    }
    GRIDS.forEach(function(def, gi){
      document.querySelectorAll(def[0]).forEach(function(grid, i){
        var pts = weave(grid, def, 11 + gi * 37 + i * 101);
        if (pts && pts.length > 3) lines.push(smooth(pts));
      });
    });
    guideBuilt = true;
    /* Se pide rehacer el hilo cada vez que algo puede haber movido la página (una imagen que carga, la barra
       del navegador que se esconde al bajar, un filtro). Casi siempre no se ha movido nada: se deja como está. */
    var sig = W + "x" + H + lines.map(function(l){ return l.d; }).join("");
    if (sig === guideSig) return;
    guideSig = sig;
    while (guide.firstChild) guide.removeChild(guide.firstChild);
    var kept = threads;
    threads = [];
    guide.setAttribute("width", W); guide.setAttribute("height", H);
    guide.setAttribute("viewBox", "0 0 " + W + " " + H);
    lines.forEach(addThread);
    /* al rehacerlo (cambio de tamaño, filtro, imagen que carga) el hilo ya cosido sigue cosido */
    threads.forEach(function(t, i){ if (kept[i] && kept[i].L > 0) t.L = lengthAt(t, tipY); });
  }
  function drawGuide(tipY){
    var now = performance.now(), dt = Math.min(64, now - (guideLast || now)), moving = false;
    guideLast = now;
    var still = reduced.matches, k = 1 - Math.exp(-dt / 110);
    threads.forEach(function(t){
      var target = still ? t.len : lengthAt(t, tipY);
      if (still || Math.abs(target - t.L) < .6) t.L = target;
      else { t.L += (target - t.L) * (k || .14); moving = true; }
      if (Math.abs(t.L - t.drawn) < .3) return;
      t.drawn = t.L;
      sew(t);
      if (still || t.L < 12 || t.L > t.len - 3){
        if (t.pinOn){ t.pin.style.opacity = 0; t.pinOn = false; }
        return;
      }
      var a = pointAt(t, t.L), b = pointAt(t, Math.min(t.len, t.L + 6));
      var ang = Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI;
      t.pin.setAttribute("transform", "translate(" + a.x.toFixed(1) + " " + a.y.toFixed(1) + ") rotate(" + (ang + 160).toFixed(1) + ")" + (geo.small ? " scale(.7)" : ""));
      if (!t.pinOn){ t.pin.style.opacity = 1; t.pinOn = true; }
    });
    if (!moving) guideLast = 0;
    return moving;
  }
  var guideTimer;
  function rebuildGuide(){ clearTimeout(guideTimer); guideTimer = setTimeout(function(){ geo = null; guideBuilt = false; request(); }, 140); }
  addEventListener("resize", rebuildGuide);
  addEventListener("load", rebuildGuide);
  /* cualquier cosa que cambie el alto de la página: imágenes perezosas, una pregunta que se abre, las fuentes */
  if ("ResizeObserver" in window) new ResizeObserver(rebuildGuide).observe(pageEl);
  else document.querySelectorAll("img[loading=lazy]").forEach(function(img){ img.addEventListener("load", rebuildGuide); });
  /* si se abre o cierra el agradecimiento de PayPal o cambia el idioma, también */
  langBtn.addEventListener("click", rebuildGuide);

  /* onda al pulsar botones y puntos táctiles */
  document.addEventListener("pointerdown", function(ev){
    if (reduced.matches) return;
    var host = ev.target.closest(".pill, .lang-toggle, .hit");
    if (!host) return;
    var r = host.getBoundingClientRect(), size = Math.max(r.width, r.height) * 2;
    var dot = document.createElement("span");
    dot.className = "ripple";
    dot.style.cssText = "width:" + size + "px;height:" + size + "px;left:" + (ev.clientX - r.left - size / 2) + "px;top:" + (ev.clientY - r.top - size / 2) + "px";
    host.appendChild(dot);
    dot.addEventListener("animationend", function(){ dot.remove(); });
  });

  hero.addEventListener("pointermove", function(ev){
    if (ev.pointerType !== "mouse" || reduced.matches) return;
    var box = hero.getBoundingClientRect();
    pointerX = (ev.clientX - box.left) / box.width - .5;
    pointerY = (ev.clientY - box.top) / box.height - .5;
    request();
  });
  hero.addEventListener("pointerleave", function(){ pointerX = 0; pointerY = 0; request(); });
  document.addEventListener("visibilitychange", request);
  addEventListener("scroll", request, { passive:true });
  addEventListener("resize", request);
  if (reduced.addEventListener) reduced.addEventListener("change", enable);
  enable();
})();
