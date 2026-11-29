// 29 nov 2026 (Jeremy) : mesure d'audience anonyme, comme sur ses autres sites (pages vues, sans cookie ni adresse IP).
(function(){
  var SITE = /jetboxmail\.com$/.test(location.hostname) ? 'jet' : 'tm';
  var SB = 'https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/vcs_hits';
  var KEY = 'sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe';
  function ls(k, v){ try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch(e){ return null; } }
  if (/[?&]moi=1/.test(location.search)) ls('aff_moi', '1');
  if (/[?&]moi=0/.test(location.search)) ls('aff_moi', '0');
  if (/bot|crawl|spider|slurp|lighthouse|headless|preview/i.test(navigator.userAgent) || ls('aff_moi') === '1') return;
  var vid = ls('aff_vid'); if (!vid) { vid = Math.random().toString(36).slice(2, 12); ls('aff_vid', vid); }
  var dev = /Mobi|Android|iPhone/i.test(navigator.userAgent) ? 'mobile' : 'desktop';
  var ref = document.referrer ? (document.referrer.indexOf(location.host) > -1 ? 'interne' : document.referrer.split('/')[2] || '') : '';
  var p = location.pathname + (/[?&]src=/.test(location.search) ? '?src=' + (location.search.match(/[?&]src=([^&]*)/) || [])[1] : '');
  try { fetch(SB, {method: 'POST', keepalive: true, headers: {'apikey': KEY, 'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json', 'Prefer': 'return=minimal'}, body: JSON.stringify({site: SITE, kind: 'view', path: p.slice(0, 290), ref: ref.slice(0, 290), dev: dev, vid: vid, target: ''})}); } catch(e){}
})();
