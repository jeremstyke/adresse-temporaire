// 17 déc 2026 (Jeremy) : la boîte de réception revient sur jetboxmail.com, dans le style de l'appli iPhone.
(function () {
  var API = "https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/tmail";
  var DOM = "jetboxmail.com";
  var FR = /^fr/i.test(navigator.language || "");
  var L = FR ? {
    kick: "Votre adresse jetable", copy: "Copier l'adresse", copied: "Copiée ✓", nw: "Nouvelle", pick: "Choisir un nom", inbox: "Boîte de réception",
    live: "En direct", off: "Hors ligne", load: "Chargement...", wait: "En attente d'e-mails", waitS: "Utilisez votre adresse sur n'importe quel site. Les codes et les liens arrivent ici en quelques secondes. Les e-mails sont gardés 10 jours.",
    nosubj: "(sans objet)", acc: "Se connecter pour garder mon adresse", accT: "Garder votre adresse", accS: "Avec un compte gratuit, votre adresse devient privée : personne d'autre ne peut lire ses e-mails. Connexion par un code reçu par e-mail, sans mot de passe.", em: "votre@email.com", send: "Recevoir le code", code: "Code à 6 chiffres", verif: "Se connecter", keep: "Rendre cette adresse privée", priv: "Adresse privée 🔒", mine: "Mes adresses", out: "Se déconnecter", delacc: "Supprimer mon compte", delok: "Supprimer votre compte et vos adresses privées ?", sent: "Code envoyé, regardez votre boîte mail (et les spams).", eEmail: "Adresse e-mail invalide.", eCode: "Code incorrect.", eExp: "Code expiré, demandez-en un nouveau.", eRate: "Trop d'essais, réessayez plus tard.", eTaken: "Ce nom est déjà pris par quelqu'un d'autre.", eLimit: "Le compte gratuit garde 1 adresse privée. Libérez l'autre d'abord.", ePriv: "Cette adresse est privée.", free: "Libérer", ann: "Annuler", tap: "Toucher pour copier", back: "Retour", del: "Supprimer", atts: "Pièces jointes", now: "à l'instant", ok: "Valider", ph: "nom-de-votre-choix", bad: "3 à 40 caractères : lettres, chiffres, point, tiret."
  } : {
    kick: "Your temp address", copy: "Copy address", copied: "Copied ✓", nw: "New", pick: "Choose a name", inbox: "Inbox",
    live: "Live", off: "Offline", load: "Loading...", wait: "Waiting for emails", waitS: "Use your address on any site. Codes and links land here within seconds. Emails are kept 10 days.",
    nosubj: "(no subject)", acc: "Sign in to keep my address", accT: "Keep your address", accS: "With a free account, your address becomes private: nobody else can read its emails. Sign in with a code sent by email, no password.", em: "your@email.com", send: "Get the code", code: "6-digit code", verif: "Sign in", keep: "Make this address private", priv: "Private address 🔒", mine: "My addresses", out: "Sign out", delacc: "Delete my account", delok: "Delete your account and your private addresses?", sent: "Code sent, check your inbox (and spam).", eEmail: "Invalid email address.", eCode: "Wrong code.", eExp: "Code expired, ask for a new one.", eRate: "Too many tries, try again later.", eTaken: "This name is already taken by someone else.", eLimit: "The free account keeps 1 private address. Release the other one first.", ePriv: "This address is private.", free: "Release", ann: "Cancel", tap: "Tap to copy", back: "Back", del: "Delete", atts: "Attachments", now: "now", ok: "OK", ph: "name-of-your-choice", bad: "3 to 40 characters: letters, digits, dot, dash."
  };
  // le mail de bienvenue en français du serveur parle d'« Adresse temporaire » : en français on compte juste la boîte, sans bienvenue
  function newUrl(n) { return FR ? API + "/new" : API + "/new?a=" + n + "&lang=en"; }
  var TINTS = ["#2852b8", "#1d7a4b", "#b4472c", "#6b46c1", "#0e7490", "#a16207"];
  var root = document.getElementById("app"); if (!root) return;
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function esc(s) { return String(s || "").replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function rnd() { var c = "abcdefghijkmnpqrstuvwxyz23456789", s = ""; for (var i = 0; i < 10; i++) s += c[Math.floor(Math.random() * c.length)]; return s; }
  function findCode() {
    var t = [].slice.call(arguments).filter(Boolean).join(" \n ");
    var n = t.match(/(?:code|otp|pin|verification|password|passcode|token)[^\w\n]{0,20}(?:is|:)?\s*([A-Z0-9]{4,8})\b/i);
    if (n && /\d/.test(n[1])) return n[1];
    var d = t.match(/(?:^|[^\d#\/.:,-])(\d{4,8})(?!\d)(?![\/.:,-]\d)/);
    if (d && !/^(19|20)\d{2}$/.test(d[1])) return d[1];
    return null;
  }
  function sender(f) { var m = String(f || "").match(/^\s*"?([^"<]+?)"?\s*<([^>]+)>/); return m ? m[1].trim() : String(f || "").trim(); }
  function when(iso) {
    var d = new Date(iso), now = new Date(), s = Math.max(0, (now - d) / 1000);
    if (s < 60) return L.now; if (s < 3600) return Math.floor(s / 60) + " min";
    if (d.toDateString() === now.toDateString()) return d.toLocaleTimeString(FR ? "fr-FR" : "en-US", { hour: "numeric", minute: "2-digit" });
    return d.toLocaleDateString(FR ? "fr-FR" : "en-US", { month: "short", day: "numeric" });
  }
  function tint(t) { var s = 0; for (var i = 0; i < t.length; i++) s += t.charCodeAt(i); return TINTS[s % TINTS.length]; }
  function copyTxt(t, btn, keep) {
    var done = function () { var o = btn.innerHTML; btn.innerHTML = L.copied; setTimeout(function () { btn.innerHTML = keep || o; }, 1500); };
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(done, done); else done();
  }

  var TOK = ls("jb.tok") || "", ME = null;
  function api(path, opt) { opt = opt || {}; opt.headers = opt.headers || {}; if (TOK) opt.headers.Authorization = "Bearer " + TOK; if (opt.json) { opt.method = "POST"; opt.headers["Content-Type"] = "application/json"; opt.body = JSON.stringify(opt.json); delete opt.json; } return fetch(API + path, opt).then(function (r) { return r.json().then(function (j) { j._s = r.status; return j; }); }); }
  var local = (location.search.match(/[?&]a=([a-z0-9._-]{3,40})/i) || [])[1];
  local = (local || ls("jb.cur") || "").toLowerCase();
  var fresh = !local;
  if (!local) local = rnd();
  ls("jb.cur", local);
  var seen = []; try { seen = JSON.parse(ls("jb.seen." + local) || "[]"); } catch (e) {}

  root.innerHTML =
    '<div class="ap-hero"><div class="ap-glow"></div><div class="ap-k">' + L.kick + '</div>' +
    '<button type="button" class="ap-addr" id="addrbox" aria-label="Copy"><span class="ap-l" id="loc"></span><span class="ap-d">@' + DOM + '</span></button>' +
    '<div class="ap-row"><button type="button" class="ap-b ap-sun" id="copy">' + L.copy + '</button><button type="button" class="ap-b ap-gh" id="new">' + L.nw + '</button></div>' +
    '<button type="button" class="ap-lk" id="pickopen">' + L.pick + '</button>' +
    '<form id="pickform" class="ap-pick" hidden><input id="pickin" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="' + L.ph + '"><button class="ap-b ap-sun" type="submit">' + L.ok + '</button><p class="ap-err" id="pickerr"></p></form></div>' +
    '<div class="ap-acc" id="acc"></div>' +
    '<div class="ap-bar"><b>' + L.inbox + '</b><span class="ap-pill"><i id="dot"></i><span id="st">' + L.live + '</span></span></div>' +
    '<ul id="list" class="ap-list"></ul><div id="empty" class="ap-empty"><img src="/logo.svg" alt=""><b id="et">' + L.load + '</b><p id="es"></p></div>' +
    '<div id="view" class="ap-view" hidden><div class="ap-vh"><button type="button" class="ap-back" id="back">‹ ' + L.back + '</button><button type="button" class="ap-del" id="del">' + L.del + '</button></div><div id="vbody"></div></div>';
  var $ = function (id) { return document.getElementById(id); };
  function setAddr() { $("loc").textContent = local; }
  setAddr();
  var full = function () { return local + "@" + DOM; };
  $("copy").onclick = function () { copyTxt(full(), this, L.copy); };
  $("addrbox").onclick = function () { copyTxt(full(), $("copy"), L.copy); };
  function useAddr(n, isNew) {
    local = n; ls("jb.cur", n); seen = []; try { seen = JSON.parse(ls("jb.seen." + n) || "[]"); } catch (e) {}
    setAddr(); accUI(); known = null; $("list").innerHTML = ""; $("et").textContent = L.load; $("es").textContent = ""; $("empty").hidden = false; cnt = -1;
    if (isNew) fetch(newUrl(n), { method: "POST" }).then(refresh, refresh); else refresh();
  }
  $("new").onclick = function () { useAddr(rnd(), true); };
  $("pickopen").onclick = function () { var f = $("pickform"); f.hidden = !f.hidden; if (!f.hidden) $("pickin").focus(); };
  $("pickform").onsubmit = function (e) {
    e.preventDefault();
    var v = $("pickin").value.trim().toLowerCase().replace(/@.*$/, "");
    if (!/^[a-z0-9][a-z0-9._-]{2,39}$/.test(v)) { $("pickerr").textContent = L.bad; return; }
    $("pickerr").textContent = ""; $("pickform").hidden = true; $("pickin").value = ""; useAddr(v, true);
  };

  var cnt = -1, box = [], known = null;
  function render() {
    var ul = $("list");
    $("empty").hidden = box.length > 0;
    if (!box.length) { $("et").textContent = L.wait; $("es").textContent = L.waitS; }
    // on n'ajoute que les nouveaux messages en haut (t.js compte « recu » quand la liste grandit)
    var have = {}; [].forEach.call(ul.children, function (li) { have[li.dataset.id] = li; });
    var keep = {};
    box.slice().reverse().forEach(function (m) {
      keep[m.id] = 1; var li = have[m.id];
      var nm = sender(m.from) || "?", code = findCode(m.subject, m.preview), unread = seen.indexOf(m.id) < 0;
      var h = '<span class="ap-av" style="background:' + tint(nm) + '">' + esc(nm.charAt(0).toUpperCase()) + '</span><span class="ap-m">' +
        '<span class="ap-top"><span class="ap-from' + (unread ? " ap-u" : "") + '">' + esc(nm) + '</span>' + (unread ? '<i class="ap-nd"></i>' : '') + '<span class="ap-t">' + when(m.at) + '</span></span>' +
        '<span class="ap-s' + (unread ? " ap-u" : "") + '">' + esc(m.subject || L.nosubj) + '</span><span class="ap-p">' + esc(m.preview) + '</span>' +
        (code ? '<button type="button" class="ap-code" data-c="' + esc(code) + '"><b>' + esc(code) + '</b><small>' + L.tap + '</small></button>' : '') + '</span>';
      if (!li) { li = document.createElement("li"); li.dataset.id = m.id; li.tabIndex = 0; ul.insertBefore(li, ul.firstChild); }
      if (li.innerHTML !== h) li.innerHTML = h;
    });
    [].forEach.call([].slice.call(ul.children), function (li) { if (!keep[li.dataset.id]) li.remove(); });
  }
  function refresh() {
    var my = local;
    $("dot").className = "busy";
    return api("/box?a=" + my, { cache: "no-store" }).then(function (j) {
      if (j.error === "private") { if (my === local) { box = []; $("list").innerHTML = ""; $("empty").hidden = false; $("et").textContent = L.ePriv; $("es").textContent = ""; $("dot").className = ""; } return; }
      if (my !== local) return;
      $("dot").className = ""; $("st").textContent = L.live;
      box = (j.msgs || []);
      var ids = box.map(function (m) { return m.id; });
      if (known && ids.some(function (i) { return known.indexOf(i) < 0; })) { try { window.atUne && window.atUne("recu"); } catch (e) {} }
      known = ids; render();
    }).catch(function () { $("dot").className = "off"; $("st").textContent = L.off; if (!box.length) $("et").textContent = L.off; });
  }
  if (fresh) fetch(newUrl(local), { method: "POST" }).then(refresh, refresh); else refresh();
  setInterval(function () { if (!document.hidden && $("view").hidden) refresh(); }, 5000);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) refresh(); });

  // ---- 17 déc 2026 (Jeremy) : compte gratuit (code par e-mail), 1 adresse privée
  var accStep = "", accMail = "", accMsg = "";
  function err(j) { return ({ email: L.eEmail, code: L.eCode, expired: L.eExp, rate: L.eRate, taken: L.eTaken, limit: L.eLimit })[j.error] || L.off; }
  function accUI() {
    var b = $("acc"); if (!b) return;
    var isMine = ME && ME.addrs.indexOf(local) > -1;
    var h = "";
    if (!ME) {
      if (!accStep) h = '<button type="button" class="ap-lk" id="a-open">' + L.acc + '</button>';
      else {
        h = '<div class="ap-box"><b>' + L.accT + '</b><p>' + L.accS + '</p>';
        if (accStep === "mail") h += '<form id="a-f1" class="ap-pick"><input id="a-em" type="email" autocomplete="email" placeholder="' + L.em + '" value="' + esc(accMail) + '"><button class="ap-b ap-sun" type="submit">' + L.send + '</button></form>';
        else h += '<form id="a-f2" class="ap-pick"><input id="a-cd" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="' + L.code + '"><button class="ap-b ap-sun" type="submit">' + L.verif + '</button></form>';
        h += '<p class="ap-err" id="a-msg">' + esc(accMsg) + '</p><button type="button" class="ap-lk" id="a-x">' + L.ann + '</button></div>';
      }
    } else {
      h = '<div class="ap-box ap-in"><span class="ap-me">' + esc(ME.email) + '</span>';
      if (isMine) h += '<span class="ap-tag">' + L.priv + '</span>';
      else h += '<button type="button" class="ap-b ap-sun ap-sm" id="a-keep">' + L.keep + '</button>';
      if (ME.addrs.length) h += '<div class="ap-mine"><small>' + L.mine + '</small>' + ME.addrs.map(function (a) { return '<span><button type="button" class="ap-lk" data-go="' + esc(a) + '">' + esc(a) + '@' + DOM + '</button> <button type="button" class="ap-lk ap-rel" data-rel="' + esc(a) + '">' + L.free + '</button></span>'; }).join("") + '</div>';
      h += '<p class="ap-err" id="a-msg">' + esc(accMsg) + '</p><div class="ap-row2"><button type="button" class="ap-lk" id="a-out">' + L.out + '</button><button type="button" class="ap-lk ap-rel" id="a-del">' + L.delacc + '</button></div></div>';
    }
    b.innerHTML = h; accMsg = "";
    var on = function (id, f) { var e = $(id); if (e) e.onclick = f; };
    on("a-open", function () { accStep = "mail"; accUI(); $("a-em").focus(); try { window.atUne && window.atUne("compte_ouvre"); } catch (e) {} });
    on("a-x", function () { accStep = ""; accUI(); });
    var f1 = $("a-f1"); if (f1) f1.onsubmit = function (e) { e.preventDefault(); accMail = $("a-em").value.trim();
      api("/auth/start", { json: { email: accMail, lang: "en" } }).then(function (j) { if (j.ok) { accStep = "code"; accMsg = L.sent; } else accMsg = err(j); accUI(); var c = $("a-cd"); if (c) c.focus(); }); };
    var f2 = $("a-f2"); if (f2) f2.onsubmit = function (e) { e.preventDefault();
      api("/auth/verify", { json: { email: accMail, code: $("a-cd").value.trim() } }).then(function (j) {
        if (j.token) { TOK = j.token; ls("jb.tok", TOK); ME = j.me; accStep = ""; try { window.atUne && window.atUne("compte"); } catch (x) {} refresh(); } else accMsg = err(j); accUI(); }); };
    on("a-keep", function () { api("/reserve", { json: { addr: local } }).then(function (j) { if (j.addrs) { ME = j; try { window.atUne && window.atUne("prive"); } catch (x) {} } else { if (j.me) ME = j.me; accMsg = err(j); } accUI(); }); });
    on("a-out", function () { api("/logout", { method: "POST" }); TOK = ""; ME = null; ls("jb.tok", ""); accUI(); refresh(); });
    on("a-del", function () { if (!confirm(L.delok)) return; api("/account/delete", { method: "POST" }).then(function () { TOK = ""; ME = null; ls("jb.tok", ""); accUI(); refresh(); }); });
    [].forEach.call(b.querySelectorAll("[data-go]"), function (x) { x.onclick = function () { useAddr(x.dataset.go, false); }; });
    [].forEach.call(b.querySelectorAll("[data-rel]"), function (x) { x.onclick = function () { api("/release", { json: { addr: x.dataset.rel } }).then(function (j) { if (j.addrs) ME = j; accUI(); }); }; });
  }
  if (TOK) api("/me").then(function (j) { if (j.addrs) ME = j; else { TOK = ""; ls("jb.tok", ""); } accUI(); }).catch(accUI); else accUI();

  var cur = null;
  $("list").addEventListener("click", function (e) {
    var cb = e.target.closest(".ap-code"); if (cb) { e.stopPropagation(); copyTxt(cb.dataset.c, cb, cb.innerHTML); return; }
    var li = e.target.closest("li"); if (li) openMsg(+li.dataset.id);
  });
  $("list").addEventListener("keydown", function (e) { if (e.key === "Enter") { var li = e.target.closest("li"); if (li) openMsg(+li.dataset.id); } });
  function openMsg(id) {
    cur = id;
    if (seen.indexOf(id) < 0) { seen.push(id); ls("jb.seen." + local, JSON.stringify(seen.slice(-200))); }
    $("vbody").innerHTML = '<p class="ap-vl">' + L.load + '</p>'; $("view").hidden = false; root.classList.add("ap-open");
    api("/msg?a=" + local + "&id=" + id, { cache: "no-store" }).then(function (m) {
      if (cur !== id) return;
      var code = findCode(m.subject, m.text);
      var h = '<h3 class="ap-vs">' + esc(m.subject || L.nosubj) + '</h3><p class="ap-vf">' + esc(m.from) + ' · ' + when(m.at) + '</p>' +
        (code ? '<button type="button" class="ap-code ap-big" data-c="' + esc(code) + '"><b>' + esc(code) + '</b><small>' + L.tap + '</small></button>' : '');
      if (m.atts && m.atts.length) h += '<div class="ap-att"><b>' + L.atts + '</b>' + m.atts.map(function (a) { return '<a href="#" class="ap-dl" data-id="' + a.id + '" data-n="' + esc(a.name) + '">📎 ' + esc(a.name) + '</a>'; }).join("") + '</div>';
      h += '<iframe class="ap-fr" sandbox="allow-popups allow-popups-to-escape-sandbox" referrerpolicy="no-referrer" title="Email"></iframe>';
      $("vbody").innerHTML = h;
      var fr = $("vbody").querySelector("iframe");
      var base = '<base target="_blank"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src https: data:; style-src \'unsafe-inline\' https:; font-src https: data:"><style>body{margin:0;padding:14px;font:15px/1.5 -apple-system,system-ui,Arial,sans-serif;color:#16213b;word-wrap:break-word}img{max-width:100%;height:auto}pre{white-space:pre-wrap}</style>';
      fr.srcdoc = base + (m.html || '<pre>' + esc(m.text) + '</pre>');
      fr.onload = function () { try { fr.style.height = Math.min(4000, fr.contentDocument.body.scrollHeight + 30) + "px"; } catch (e) { fr.style.height = "600px"; } };
      [].forEach.call($("vbody").querySelectorAll(".ap-dl"), function (x) { x.onclick = function (ev) { ev.preventDefault(); fetch(API + "/att?a=" + local + "&id=" + x.dataset.id, { headers: TOK ? { Authorization: "Bearer " + TOK } : {} }).then(function (r) { return r.blob(); }).then(function (b) { var u = URL.createObjectURL(b), l = document.createElement("a"); l.href = u; l.download = x.dataset.n; document.body.appendChild(l); l.click(); l.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 5000); }); }; });
      var cb = $("vbody").querySelector(".ap-code"); if (cb) cb.onclick = function () { copyTxt(cb.dataset.c, cb, cb.innerHTML); };
      render();
    }).catch(function () { $("vbody").innerHTML = '<p class="ap-vl">' + L.off + '</p>'; });
  }
  function closeMsg() { cur = null; $("view").hidden = true; root.classList.remove("ap-open"); refresh(); }
  $("back").onclick = closeMsg;
  $("del").onclick = function () { if (cur == null) return; var id = cur; api("/del?a=" + local + "&id=" + id, { method: "POST" }).then(function () { box = box.filter(function (m) { return m.id !== id; }); closeMsg(); }); try { window.atUne && window.atUne("supprime"); } catch (e) {} };
})();
