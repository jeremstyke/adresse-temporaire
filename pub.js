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
  rpc("tm_ad_active").then(function(ads){
    var par = {}; (ads || []).forEach(function(a){ (par[a.slot] = par[a.slot] || []).push(a); });
    Object.keys(par).forEach(function(slot){
      var liste = par[slot];
      Array.prototype.forEach.call(document.querySelectorAll('[data-pub="' + slot + '"]'), function(el, n){
        var vide = el.innerHTML, tour = liste.concat([null]);
        var i = (Math.floor(Math.random() * liste.length) + n) % liste.length;
        function montre(){ var a = tour[i]; if (!a) { el.innerHTML = vide; return; } el.innerHTML = '<span class="pubk">Annonce</span>'; el.appendChild(lien(a)); vue(a.id); }
        montre();
        setInterval(function(){ if (document.hidden) return; i = (i + 1) % tour.length; montre(); }, 8000);
      });
    });
  }).catch(function(){});
})();
