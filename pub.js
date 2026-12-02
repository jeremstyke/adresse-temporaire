// 2 déc 2026 : bannières vendues en direct (468x60 et 300x250). Jusqu'à 3 bannières par emplacement, qui tournent toutes les 8 secondes.
// Sans bannière payée et validée, l'encart « Votre bannière ici » reste affiché.
// 2 déc 2026 (Jeremy) : même avec des bannières, l'encart « Emplacement à louer » passe dans la rotation.
(function(){
  var SB = "https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/rpc/", K = "sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe";
  function rpc(n, b){ return fetch(SB + n, {method: "POST", keepalive: true, headers: {apikey: K, Authorization: "Bearer " + K, "Content-Type": "application/json"}, body: JSON.stringify(b || {})}).then(function(r){ return r.json(); }); }
  if (window.__pubjs) return; window.__pubjs = 1; // le script peut être inclus deux fois sur une page
  if (!document.querySelector("[data-pub]")) return;
  try { if (localStorage.getItem("at_pro") === "1") return; } catch(e) {}
  var vus = {};
  function vue(id){ if (vus[id]) return; vus[id] = 1; rpc("tm_ad_hit", {p_id: id, p_kind: "v"}).catch(function(){}); }
  function lien(a){
    var l = document.createElement("a"); l.href = a.link; l.target = "_blank"; l.rel = "sponsored noopener";
    var im = new Image(); im.src = a.img; im.alt = a.alt || "Annonce"; im.width = a.slot === "468" ? 468 : 300; im.height = a.slot === "468" ? 60 : 250;
    l.appendChild(im); l.onclick = function(){ rpc("tm_ad_hit", {p_id: a.id, p_kind: "c"}).catch(function(){}); };
    return l;
  }
  // 2 déc 2026 (Jeremy) : notre propre bannière NordVPN (lien partenaire) tourne avec les bannières payées et l'encart « Votre bannière ici »
  // 2 déc 2026 : même script sur jetboxmail.com (page en anglais) : textes anglais, pas de bannière Qui offre à qui
  var EN = document.documentElement.lang === "en";
  var NV = "https://go.nordvpn.net/aff_c?offer_id=15&aff_id=155375&source=" + (EN ? "jetboxmail-banniere" : "adresse-temporaire-banniere");
  var BOU = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5 4 5.6v6.1c0 4.9 3.4 8.6 8 9.8 4.6-1.2 8-4.9 8-9.8V5.6z" fill="currentColor" opacity=".18"/><path d="M12 2.5 4 5.6v6.1c0 4.9 3.4 8.6 8 9.8 4.6-1.2 8-4.9 8-9.8V5.6z" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="m8.5 12 2.4 2.4 4.6-4.8" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var CSS = '.nv{display:flex;align-items:center;margin:0 auto;max-width:100%;box-sizing:border-box;text-decoration:none;color:#fff;border-radius:10px;overflow:hidden;position:relative;background:radial-gradient(120% 140% at 100% 0,#3e6ff0 0,#1d3f9e 45%,#0c1a45 100%);box-shadow:0 6px 18px rgba(12,26,69,.22);font-family:inherit}'
    + '.nv:hover{filter:brightness(1.08)}.nv svg{color:#7fe3b8;flex:none}.nv b{color:#fff}.nv .nvc{flex:none;background:#7fe3b8;color:#0c1a45;font-weight:700;border-radius:999px;white-space:nowrap}'
    + '.nv468{width:468px;height:60px;padding:0 12px;gap:10px;text-align:left}.nv468 svg{width:32px;height:32px}.nv468 .nvt{flex:1;min-width:0;line-height:1.2}.nv468 b{display:block;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nv468 span.nvs{display:block;font-size:12px;color:#c9d6ff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nv468 .nvc{font-size:13px;padding:8px 12px}'
    + '.nv300{width:300px;height:250px;flex-direction:column;justify-content:center;padding:12px 18px;gap:8px;text-align:center}.nv300 svg{width:38px;height:38px}.nv300 b{font-size:19px;line-height:1.2}.nv300 ul{list-style:none;margin:0;padding:0;font-size:13px;color:#dbe4ff;line-height:1.6}.nv300 li:before{content:"\\2713  ";color:#7fe3b8;font-weight:700}.nv300 .nvc{font-size:15px;padding:10px 20px;margin-top:2px}.nv300 small{font-size:10px;color:#9fb2e6}'
    + '@media(max-width:480px){.nv468 span.nvs{display:none}.nv468{padding:0 10px;gap:8px}.nv468 svg{width:26px;height:26px}.nv468 b{font-size:14px;white-space:normal;line-height:1.2}.nv468 .nvc{font-size:12px;padding:7px 10px}}';
  var st = document.createElement("style"); st.textContent = CSS; document.head.appendChild(st);
  function nord(slot){
    var l = document.createElement("a"); l.href = NV + slot; l.target = "_blank"; l.rel = "sponsored noopener";
    if (EN) {
      if (slot === "468") { l.className = "nv nv468"; l.innerHTML = BOU + '<span class="nvt"><b>Public Wi-Fi? Stay protected.</b><span class="nvs">NordVPN encrypts your traffic and hides your IP.</span></span><span class="nvc">Try NordVPN</span>'; }
      else { l.className = "nv nv300"; l.innerHTML = BOU + '<b>Your email is hidden. Your connection?</b><ul><li>All your traffic encrypted</li><li>IP address hidden</li><li>Phone and computer</li></ul><span class="nvc">Protect my connection</span><small>NordVPN, 30-day money-back guarantee</small>'; }
      return l;
    }
    if (slot === "468") { l.className = "nv nv468"; l.innerHTML = BOU + '<span class="nvt"><b>Wi-Fi public&nbsp;? Protégez-vous.</b><span class="nvs">NordVPN chiffre votre trafic et masque votre IP.</span></span><span class="nvc">Essayer NordVPN</span>'; }
    else { l.className = "nv nv300"; l.innerHTML = BOU + '<b>Votre adresse est cachée. Et votre connexion&nbsp;?</b><ul><li>Tout votre trafic chiffré</li><li>Adresse IP masquée</li><li>Téléphone et ordinateur</li></ul><span class="nvc">Protéger ma connexion</span><small>NordVPN, satisfait ou remboursé 30 jours</small>'; }
    return l;
  }
  // 2 déc 2026 (Jeremy) : bannière Qui offre à qui dans la rotation jusqu'au 31 décembre 2026
  var CAD = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="9" width="17" height="11.5" rx="1.6" fill="currentColor" opacity=".18" stroke="currentColor" stroke-width="1.6"/><path d="M2.8 9h18.4v-2.5a1 1 0 0 0-1-1H3.8a1 1 0 0 0-1 1z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M12 5.5v15" stroke="currentColor" stroke-width="1.6"/><path d="M12 5.5C10.5 2.6 7 2.6 7.3 4.6 7.5 5.6 10 5.5 12 5.5zm0 0c1.5-2.9 5-2.9 4.7-.9-.2 1-2.7.9-4.7.9z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>';
  var st2 = document.createElement("style");
  st2.textContent = '.qq{background:radial-gradient(120% 140% at 100% 0,#e0464f 0,#a51d2d 45%,#4a0b16 100%);box-shadow:0 6px 18px rgba(74,11,22,.25)}.qq svg{color:#ffd77a}.qq .nvc{background:#ffd77a;color:#4a0b16}.qq.nv300 li:before{color:#ffd77a}.qq.nv300 ul{color:#ffe3e3}.qq.nv300 small,.qq .nvs{color:#ffc9c9!important}';
  document.head.appendChild(st2);
  function qoaq(slot){
    var l = document.createElement("a"); l.href = "https://qui-offre-a-qui.fr/?src=adresse-temporaire-banniere" + slot; l.target = "_blank"; l.rel = "noopener";
    if (slot === "468") { l.className = "nv nv468 qq"; l.innerHTML = CAD + '<span class="nvt"><b>Père Noël secret : le tirage en ligne</b><span class="nvs">Gratuit, sans compte, chacun reçoit son nom par e-mail.</span></span><span class="nvc">Faire le tirage</span>'; }
    else { l.className = "nv nv300 qq"; l.innerHTML = CAD + '<b>Qui offre à qui cette année&nbsp;?</b><ul><li>Tirage au sort gratuit, sans compte</li><li>Chacun reçoit son nom par e-mail</li><li>Même l\'organisateur ne sait rien</li></ul><span class="nvc">Faire le tirage</span><small>qui-offre-a-qui.fr</small>'; }
    return l;
  }
  var noel = !EN && Date.now() < new Date("2027-01-01T00:00:00+01:00").getTime();
  // 2 déc 2026 (Jeremy) : expliquer à quoi servent les annonces
  var st3 = document.createElement("style"); st3.textContent = "p.pubf{font-size:11px!important;color:#8a93a8!important;text-align:center!important;margin:6px auto 14px!important;max-width:468px;line-height:1.4!important}.pubf a{color:#2852b8;font-weight:600;white-space:nowrap}"; document.head.appendChild(st3);
  // 2 déc 2026 (Jeremy) : une bannière payée passe en priorité et reste affichée (si plusieurs, elles tournent entre elles).
  // Les emplacements non vendus montrent « Votre bannière ici ». S'il n'y a aucune bannière payée sur la page,
  // un seul emplacement tiré au hasard montre nos bannières (NordVPN, Qui offre à qui), les autres restent à louer.
  function tourne(par){
    var els = Array.prototype.slice.call(document.querySelectorAll("[data-pub]"));
    var etats = els.map(function(el){
      if (!el.nextElementSibling || !el.nextElementSibling.classList.contains("pubf")) el.insertAdjacentHTML("afterend", (EN ? '<p class="pubf">Ads keep this site free and help us buy new domains. <a href="/advertise.html?src=pubf' + el.getAttribute("data-pub") + '">Advertise here</a></p>' : '<p class="pubf">Les annonces financent le site et nous aident à acheter de nouveaux domaines. <a href="/annoncer.html?src=pubf' + el.getAttribute("data-pub") + '">Mettre votre pub ici</a></p>'));
      var slot = el.getAttribute("data-pub"), paye = par[slot] || [];
      return { el: el, slot: slot, vide: el.innerHTML, paye: paye, maison: noel ? ["nord", "qoaq"] : ["nord"], i: -1, p: Math.floor(Math.random() * Math.max(1, paye.length)) };
    });
    var payes = etats.some(function(e){ return e.paye.length; });
    function maison(e){
      var t = e.maison, j = Math.floor(Math.random() * t.length);
      if (t.length > 1 && j === e.i) j = (j + 1) % t.length;
      e.i = j; var el = e.el; el.innerHTML = (EN ? '<span class="pubk">Ad</span>' : '<span class="pubk">Annonce</span>');
      el.appendChild(t[j] === "nord" ? nord(e.slot) : qoaq(e.slot));
    }
    function payee(e){
      var a = e.paye[e.p % e.paye.length]; e.p++;
      e.el.innerHTML = (EN ? '<span class="pubk">Ad</span>' : '<span class="pubk">Annonce</span>'); e.el.appendChild(lien(a)); vue(a.id);
    }
    function pas(){
      var libres = etats.filter(function(e){ return !e.paye.length; });
      var k = (!payes && libres.length) ? (libres.length > 1 ? Math.floor(Math.random() * libres.length) : (Math.random() < 0.5 ? 0 : -1)) : -1;
      etats.forEach(function(e){
        if (e.paye.length) { if (e.paye.length > 1 || !e.el.querySelector("img")) payee(e); return; }
        if (libres.indexOf(e) === k) maison(e); else if (e.el.innerHTML !== e.vide) e.el.innerHTML = e.vide;
      });
    }
    pas();
    setInterval(function(){ if (!document.hidden) pas(); }, 8000);
  }
  rpc("tm_ad_active").then(function(ads){
    var par = {}; (ads || []).forEach(function(a){ (par[a.slot] = par[a.slot] || []).push(a); });
    tourne(par);
  }).catch(function(){ tourne({}); });
})();
