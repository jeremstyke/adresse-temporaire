// 2 déc 2026 : bannières vendues en direct (468x60 et 300x250). Sans bannière payée et validée, l'encart « Votre bannière ici » reste affiché.
(function(){
  var SB = "https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/rpc/", K = "sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe";
  function rpc(n, b){ return fetch(SB + n, {method: "POST", keepalive: true, headers: {apikey: K, Authorization: "Bearer " + K, "Content-Type": "application/json"}, body: JSON.stringify(b || {})}).then(function(r){ return r.json(); }); }
  if (!document.querySelector("[data-pub]")) return;
  try { if (localStorage.getItem("at_pro") === "1") return; } catch(e) {}
  rpc("tm_ad_active").then(function(ads){
    (ads || []).forEach(function(a){
      var els = document.querySelectorAll('[data-pub="' + a.slot + '"]'); if (!els.length) return;
      Array.prototype.forEach.call(els, function(el){
        var l = document.createElement("a"); l.href = a.link; l.target = "_blank"; l.rel = "sponsored noopener";
        var im = new Image(); im.src = a.img; im.alt = a.alt || "Annonce"; im.width = a.slot === "468" ? 468 : 300; im.height = a.slot === "468" ? 60 : 250;
        l.appendChild(im); l.onclick = function(){ rpc("tm_ad_hit", {p_id: a.id, p_kind: "c"}).catch(function(){}); };
        el.innerHTML = '<span class="pubk">Annonce</span>'; el.appendChild(l);
      });
      rpc("tm_ad_hit", {p_id: a.id, p_kind: "v"}).catch(function(){});
    });
  }).catch(function(){});
})();
