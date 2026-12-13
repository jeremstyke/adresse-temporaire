# Generates the static site: / (FR) and /en/ (EN), legal pages, sitemap.
import os, json

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://adresse-temporaire.fr"
API = "https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/tmail"
DOMAIN = "adresse-temporaire.fr"

T = {
 "fr": {
  "lang": "fr", "path": "/", "other": "/en/", "other_label": "English",
  "title": "Mail jetable gratuit : adresse mail temporaire en 1 clic",
  "desc": "Mail jetable gratuit, sans inscription : votre adresse mail jetable est prête en un clic. Recevez codes et liens de validation, puis tout s'efface.",
  "h1": "Votre mail jetable, prêt tout de suite.",
  "lead": "Gardez votre vraie boîte loin des spams. Utilisez cette adresse pour vous inscrire, recevez ici le code, le lien de validation, les images et les pièces jointes, puis oubliez-la.",
  "your": "Votre adresse temporaire",
  "copy": "Copier", "copied": "Copiée", "new": "Nouvelle adresse", "choose": "Choisir mon adresse",
  "choose_ph": "nom-de-votre-choix", "choose_ok": "Utiliser", "choose_bad": "3 à 40 caractères : lettres, chiffres, point, tiret.",
  "app_t": "Installez l'appli sur votre téléphone ou votre ordinateur", "app_p": "Gratuite, sans store : votre adresse jetable en un geste depuis l'écran d'accueil, avec une alerte à chaque e-mail reçu.", "app_b": "Installer l'appli", "fav_t": "Gardez le site sous la main", "fav_b": "⭐ Ajouter aux favoris", "fav_pc": "Appuyez sur Ctrl + D (⌘ + D sur Mac) pour ajouter le site à vos favoris.", "fav_ios": "Touchez le bouton Partager de Safari, puis « Ajouter aux favoris ».", "fav_and": "Ouvrez le menu ⋮ de votre navigateur, puis touchez l'étoile ☆.", "app_ios": "Sur iPhone : touchez le bouton Partager de Safari, puis « Sur l'écran d'accueil ».", "app_other": "Ouvrez le menu de votre navigateur, puis « Installer l'application » ou « Ajouter à l'écran d'accueil ».",
  "ban_t": "Installez l'appli sur votre téléphone", "ban_pc": "Installez l'appli sur votre ordinateur", "app_mac": "Sur Mac avec Safari : menu Fichier, puis « Ajouter au Dock ».", "ban_p": "Gratuit, sans store", "ban_b": "Installer", "ban_x": "Fermer",
  "push_off": "🔔 Être alerté à chaque e-mail", "push_on": "🔔 Alertes activées (désactiver)", "push_no": "Alertes refusées. Autorisez les notifications pour ce site dans les réglages du navigateur.", "push_ios": "Sur iPhone : touchez Partager puis « Sur l'écran d'accueil », ouvrez l'appli et activez les alertes.", "push_ok": "C'est noté : une notification arrivera à chaque nouvel e-mail, même site fermé.",
  "inbox": "Boîte de réception", "live": "Actualisation auto", "waiting": "En attente de messages...", "waiting_sub": "Les nouveaux messages arrivent ici automatiquement.",
  "back": "Retour à la boîte", "delete": "Supprimer", "from": "De", "imgs": "Afficher les images",
  "imgs_note": "Images masquées pour protéger votre vie privée.",
  "kept": "Les messages sont effacés automatiquement au bout de 10 jours.",
  "err": "Connexion impossible pour le moment. Nouvel essai dans quelques secondes.",
  "how_h": "Comment ça marche",
  "how": [["Copiez l'adresse", "Une adresse est créée pour vous dès l'ouverture de la page. Aucune inscription, aucun mot de passe."],
          ["Utilisez-la", "Collez-la dans le formulaire d'inscription, de téléchargement ou de jeu-concours qui vous demande un e-mail."],
          ["Lisez le message", "Le code ou le lien de validation s'affiche ici en quelques secondes. Une heure plus tard, tout est effacé."]],
  "why_h": "Pourquoi utiliser une adresse mail jetable ?",
  "why": "Chaque fois que vous donnez votre vraie adresse, vous prenez le risque de recevoir des pubs pendant des années, ou de la voir fuiter lors d'un piratage. Une adresse jetable vous protège : vous testez un service, téléchargez un livre blanc ou accédez à un Wi-Fi sans rien laisser derrière vous. Ce générateur d'e-mail jetable crée une nouvelle adresse à chaque clic, gratuitement et sans inscription, sur un domaine français.",
  "faq_h": "Questions fréquentes",
  "faq": [["C'est vraiment gratuit ?", "Oui. Sans compte, c'est gratuit et sans inscription. Le compte gratuit ajoute une adresse réservée et privée. Le Premium, à 2,99 € par mois, en permet jusqu'à 100, garde les messages 30 jours et transfère vos messages vers votre vraie boîte."],
          ["Peut-on recevoir des images et des pièces jointes ?", "Oui, gratuitement et sans compte. Les images s'affichent dans le message et les pièces jointes (PDF, photos, documents) se téléchargent d'un clic, jusqu'à 10 Mo par message. Elles sont effacées avec le message. Les fichiers exécutables (.exe, .bat...) sont refusés pour votre sécurité."],
          ["Combien de temps les messages restent-ils ?", "10 jours, avec ou sans compte, et 30 jours en Pro. Les pièces jointes sont gardées 24 heures (30 jours en Pro). Ensuite, ils sont supprimés définitivement."],
          ["Puis-je recevoir mes e-mails sur Telegram ?", "Oui. Le bot @JetboxMailBot vous donne une adresse jetable dans Telegram et affiche les messages reçus. Si vous avez un compte sur le site, ouvrez « Mon compte » puis « Recevoir mes e-mails sur Telegram » : chaque message reçu sur vos adresses réservées vous arrive aussi dans Telegram, gratuitement."],
          ["Y a-t-il une extension Chrome ?", "Oui. L'extension gratuite Adresse temporaire, sur le Chrome Web Store, vous donne une adresse jetable en un clic depuis la barre de Chrome, affiche les mails reçus et copie le code de vérification en un clic. Elle marche aussi dans Edge, Brave et Opera, mais pas sur téléphone : là, utilisez simplement le site."],
          ["Puis-je envoyer des e-mails ?", "Non. L'adresse sert uniquement à recevoir, ce qui évite qu'elle soit utilisée pour envoyer du spam."],
          ["Quelqu'un d'autre peut-il lire mes messages ?", "Sans compte, toute personne qui connaît exactement l'adresse peut voir sa boîte : préférez une adresse générée au hasard. Avec un compte, vos adresses réservées sont privées : vous seul pouvez lire leurs messages. Dans tous les cas, ne l'utilisez pas pour des informations sensibles (banque, santé, administration)."],
          ["Quelle différence entre e-mail jetable et adresse mail temporaire ?", "Aucune : on parle de mail jetable, d'e-mail jetable, d'adresse mail jetable ou d'adresse mail temporaire pour le même service, une boîte que l'on utilise le temps d'une inscription puis que l'on abandonne."],
          ["Je retrouve mon adresse si je reviens ?", "Oui, elle est gardée dans votre navigateur. Vous pouvez aussi en créer une nouvelle à tout moment."],
          ["Pourquoi certains sites refusent l'adresse ?", "Certains services bloquent les adresses jetables. Dans ce cas, utilisez votre adresse habituelle."]],
  "rules": "Usage interdit pour toute fraude, harcèlement ou activité illégale.",
  "freres": 'Nos autres outils gratuits : <a href="https://pdfdemarches.fr/?src=adresse-temporaire">PDF Démarches</a>, pour vos papiers, votre CV et vos lettres, et <a href="https://hoplien.fr/?src=adresse-temporaire">Hoplien</a>, raccourcisseur de liens.',
  "legal": "Mentions légales et confidentialité", "legal_href": "/mentions-legales.html",
  "report": "Signaler un abus",
  "ago": ["à l'instant", "il y a {} min", "il y a {} h"],
  "nosubj": "(sans objet)",
 },
 "en": {
  "lang": "en", "path": "/en/", "other": "/", "other_label": "Français",
  "title": "Free temporary email address, disposable inbox | Adresse-Temporaire.fr",
  "desc": "Get a free temporary email address in one click, no sign-up. Receive verification codes and links, then everything is erased after one hour.",
  "h1": "A disposable email address, ready right now.",
  "lead": "Keep your real inbox away from spam. Use this address to sign up, receive the code, confirmation link, images and attachments here, and forget about it.",
  "your": "Your temporary address",
  "copy": "Copy", "copied": "Copied", "new": "New address", "choose": "Pick my address",
  "choose_ph": "name-of-your-choice", "choose_ok": "Use", "choose_bad": "3 to 40 characters: letters, numbers, dot, dash.",
  "app_t": "Get the app on your phone or computer", "app_p": "Free, no app store: your disposable address one tap away on your home screen, with an alert for every email.", "app_b": "Install the app", "fav_t": "Keep the site at hand", "fav_b": "⭐ Add to bookmarks", "fav_pc": "Press Ctrl + D (⌘ + D on Mac) to bookmark this site.", "fav_ios": "Tap the Share button in Safari, then Add Bookmark.", "fav_and": "Open your browser menu ⋮, then tap the star ☆.", "app_ios": "On iPhone: tap the Share button in Safari, then Add to Home Screen.", "app_other": "Open your browser menu, then Install app or Add to Home Screen.",
  "ban_t": "Install the app on your phone", "ban_pc": "Install the app on your computer", "app_mac": "On a Mac with Safari: File menu, then Add to Dock.", "ban_p": "Free, no app store", "ban_b": "Install", "ban_x": "Close",
  "push_off": "🔔 Alert me for every email", "push_on": "🔔 Alerts on (turn off)", "push_no": "Alerts blocked. Allow notifications for this site in your browser settings.", "push_ios": "On iPhone: tap Share, then Add to Home Screen, open the app and turn alerts on.", "push_ok": "Done: you will get a notification for every new email, even with the site closed.",
  "inbox": "Inbox", "live": "Auto refresh", "waiting": "Waiting for messages...", "waiting_sub": "New messages show up here automatically.",
  "back": "Back to inbox", "delete": "Delete", "from": "From", "imgs": "Show images",
  "imgs_note": "Images hidden to protect your privacy.",
  "kept": "Messages are erased automatically after one hour.",
  "err": "Can't connect right now. Retrying in a few seconds.",
  "how_h": "How it works",
  "how": [["Copy the address", "An address is created for you as soon as the page opens. No sign-up, no password."],
          ["Use it", "Paste it into any sign-up, download or giveaway form that asks for an email."],
          ["Read the message", "The code or confirmation link shows up here within seconds. One hour later, everything is erased."]],
  "why_h": "Why use a temporary email address?",
  "why": "Every time you give out your real address, you risk years of marketing emails, or seeing it leak in a data breach. A disposable address protects you: try a service, download a white paper or get on a Wi-Fi network without leaving anything behind.",
  "faq_h": "Frequently asked questions",
  "faq": [["Is it really free?", "Yes, completely, with no sign-up."],
          ["How long are messages kept?", "One hour after they arrive, then they are permanently deleted. Nothing is kept."],
          ["Can I send emails?", "No. The address can only receive, so it can't be used to send spam."],
          ["Can I receive images and attachments?", "Yes, for free and without an account. Images show inside the message and attachments (PDF, photos, documents) download in one tap, up to 10 MB per message. They are erased with the message. Executable files (.exe, .bat...) are refused for your safety."],
          ["Can someone else read my messages?", "Anyone who knows the exact address can see its inbox. Don't use it for anything sensitive (banking, health, government) and prefer a randomly generated address."],
          ["Will I get my address back if I come back?", "Yes, it's kept in your browser. You can also create a new one at any time."],
          ["Is there a Chrome extension?", "Yes. The free Jetbox Mail extension, on the Chrome Web Store, gives you a disposable address in one click from the Chrome toolbar, shows incoming emails and copies verification codes in one click. It also works in Edge, Brave and Opera, but not on phones: there, just use the website."],
          ["Why do some sites reject the address?", "Some services block disposable addresses. In that case, use your usual address."]],
  "rules": "Use for fraud, harassment or any illegal activity is forbidden.",
  "freres": '',
  "legal": "Legal notice and privacy", "legal_href": "/en/legal.html",
  "report": "Report abuse",
  "ago": ["just now", "{} min ago", "{} h ago"],
  "nosubj": "(no subject)",
 },
}

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;700&family=Public+Sans:wght@400;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">'

CSS = """
:root{--ink:#16213b;--ink2:#4a5672;--paper:#f6f7fa;--card:#fff;--line:#dde2ec;--red:#c8323a;--blue:#2852b8;--blue-d:#1d3f92;--ok:#1d7a4b}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.6 "Public Sans",system-ui,sans-serif}
a{color:var(--blue)}a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.air{height:8px;background:repeating-linear-gradient(-45deg,var(--red) 0 14px,#fff 14px 22px,var(--blue) 22px 36px,#fff 36px 44px)}
.wrap{max-width:860px;margin:0 auto;padding:0 20px}
/* 2 déc 2026 (Jeremy : trop de vide sur grand écran) : sur ordinateur, l'accueil passe sur 2 colonnes, l'outil à droite */
@media(min-width:1100px){.wrap:has(>main.home){max-width:1160px}
main.home{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.3fr);column-gap:48px;align-items:start}main.home #addr{font-size:22px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
main.home>*{grid-column:1/-1}
main.home>h1{grid-column:1;grid-row:1;font-size:clamp(36px,3.3vw,50px)}main.home>.lead{grid-column:1;grid-row:2}
main.home>section.c:nth-of-type(1){grid-row:7}main.home>.atpub:has(.atw){grid-row:8;margin:8px auto 0}
main.home>.env{grid-column:2;grid-row:1/span 4;margin-top:8px;align-self:start}
main.home>.atpub:has(.atpub300){grid-column:2;grid-row:5/span 2;margin:6px auto 0;align-self:start}
main.home>aside.tgx{grid-column:1;margin:0 0 12px}main.home>aside.app{grid-row:3;margin-top:22px}main.home>aside.fav{grid-row:4}main.home>aside.tgx:not(.app):not(.fav){grid-row:5;align-self:start}
main.home>section.c{max-width:860px;width:100%;margin-left:auto;margin-right:auto}}
header.top{display:flex;align-items:center;justify-content:space-between;padding:18px 0}
.brand{font:700 18px "Familjen Grotesk",sans-serif;color:var(--ink);text-decoration:none;letter-spacing:-.01em}
.brand span{color:var(--red)}
.lng{font-size:14px;color:var(--ink2)}
h1{font:700 clamp(30px,5.4vw,46px)/1.08 "Familjen Grotesk",sans-serif;letter-spacing:-.025em;margin:18px 0 12px;max-width:16ch}
.lead{color:var(--ink2);max-width:60ch;margin:0 0 26px;font-size:17px}
.env{background:var(--card);border:1px solid var(--line);border-radius:6px;position:relative;box-shadow:0 1px 0 var(--line)}
.env:before{content:"";position:absolute;inset:0 0 auto 0;height:5px;border-radius:6px 6px 0 0;background:repeating-linear-gradient(-45deg,var(--red) 0 10px,#fff 10px 15px,var(--blue) 15px 25px,#fff 25px 30px)}
.addr{padding:24px 22px 18px}
.addr label{display:block;font-size:14px;color:var(--ink2);margin-bottom:8px}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:stretch}
#addr{flex:1 1 320px;min-width:0;font:500 clamp(16px,3.4vw,22px) "JetBrains Mono",monospace;color:var(--ink);background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:12px 14px;overflow-wrap:anywhere}
.btn{cursor:pointer;font:600 15px "Public Sans",sans-serif;border-radius:4px;padding:12px 18px;border:1px solid var(--blue);background:var(--blue);color:#fff}
.btn:hover{background:var(--blue-d)}
.btn.ghost{background:#fff;color:var(--blue)}.btn.ghost:hover{background:#eef2fb}
.btn.done{background:var(--ok);border-color:var(--ok)}
.tools{display:flex;gap:16px;flex-wrap:wrap;margin-top:12px;font-size:14px}
.doms{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:10px;font-size:13px;color:var(--ink2)}.doms button{font:inherit;font-size:13px;padding:3px 9px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--ink);cursor:pointer}.doms button[aria-pressed=true]{background:#2852b8;border-color:#2852b8;color:#fff}.doms small{flex-basis:100%;color:var(--ink2)}
.link{background:none;border:0;padding:0;color:var(--blue);font:inherit;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
#pick{display:none;margin-top:12px;gap:8px;flex-wrap:wrap;align-items:center}
#pick.on{display:flex}
#pick input{font:500 15px "JetBrains Mono",monospace;padding:9px 10px;border:1px solid var(--line);border-radius:4px;width:220px}
#pick .dom{font:500 15px "JetBrains Mono",monospace;color:var(--ink2)}
#pickerr{color:var(--red);font-size:14px;width:100%}
.box{border-top:1px solid var(--line)}
.boxh{display:flex;justify-content:space-between;align-items:center;padding:14px 22px;font-weight:600}
.live{font-size:13px;color:var(--ink2);font-weight:400;display:flex;align-items:center;gap:7px}
.live i{width:8px;height:8px;border-radius:50%;background:var(--ok);display:inline-block}
@media (prefers-reduced-motion:no-preference){.live i{animation:p 2s ease-in-out infinite}@keyframes p{50%{opacity:.25}}}
ul.msgs{list-style:none;margin:0;padding:0}
ul.msgs li{border-top:1px solid var(--line)}
ul.msgs button{all:unset;box-sizing:border-box;display:grid;grid-template-columns:1fr auto;gap:2px 14px;width:100%;padding:14px 22px;cursor:pointer}
ul.msgs button:hover{background:#f3f5fa}ul.msgs button:focus-visible{outline:3px solid var(--blue);outline-offset:-3px}
.f{font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.t{font-size:13px;color:var(--ink2);white-space:nowrap}
.s{grid-column:1/-1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.p{grid-column:1/-1;font-size:14px;color:var(--ink2);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.new .f:before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--red);margin-right:8px;vertical-align:middle}
.empty{padding:34px 22px 38px;text-align:center;color:var(--ink2)}
.empty b{display:block;color:var(--ink);font-weight:600;margin-bottom:4px}
#view{display:none;border-top:1px solid var(--line);padding:16px 22px 22px}
#view.on{display:block}
.vh{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:12px}
#vsubj{font:700 22px/1.25 "Familjen Grotesk",sans-serif;margin:6px 0 4px}
#vfrom{font-size:14px;color:var(--ink2);overflow-wrap:anywhere}
.imgbar{font-size:13px;color:var(--ink2);margin:10px 0;display:flex;gap:10px;flex-wrap:wrap;align-items:center}
#vframe{width:100%;min-height:420px;border:1px solid var(--line);border-radius:4px;background:#fff}
#vtext{white-space:pre-wrap;overflow-wrap:anywhere;font-size:15px;background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:14px}
.note{font-size:13px;color:var(--ink2);padding:0 22px 16px}
#err{display:none;color:var(--red);font-size:14px;padding:0 22px 12px}
section.c{margin:56px 0}
section.c h2{font:700 26px/1.2 "Familjen Grotesk",sans-serif;letter-spacing:-.015em;margin:0 0 18px}
ol.steps{list-style:none;counter-reset:s;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:22px}
ol.steps li{counter-increment:s}
ol.steps li:before{content:counter(s);display:inline-grid;place-items:center;width:30px;height:30px;border:2px solid var(--blue);color:var(--blue);border-radius:50%;font:700 15px "Familjen Grotesk";margin-bottom:8px}
ol.steps b{display:block;margin-bottom:4px}
ol.steps p,section.c>p{margin:0;color:var(--ink2);max-width:66ch}
details{border-top:1px solid var(--line);padding:14px 0}
details:last-child{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:12px}summary::-webkit-details-marker{display:none}summary:after{content:"+";font:400 24px/1 "Public Sans",sans-serif;color:var(--blue)}details[open] summary:after{transform:rotate(45deg)}summary:after{transition:transform .15s}
details p{margin:8px 0 0;color:var(--ink2);max-width:66ch}
footer{margin-top:60px;padding:26px 0 40px;border-top:1px solid var(--line);font-size:14px;color:var(--ink2)}
footer a{color:var(--ink2)}
@media (max-width:520px){.row .btn{flex:1}}
.nav{display:flex;align-items:center;gap:16px}.brand,.acct{white-space:nowrap}@media (max-width:420px){.brand{font-size:15px}.nav{gap:10px}.acct{padding:7px 9px;font-size:13px}.nav>a{font-size:13px}}.nav>a{color:var(--ink);font-weight:600;font-size:14px;text-decoration:none}.nav>a:hover{color:var(--blue)}
.acct{cursor:pointer;font:600 14px "Public Sans",sans-serif;border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:4px;padding:8px 12px}
.acct:hover{border-color:var(--blue);color:var(--blue)}
.acct.on{border-color:var(--blue);color:var(--blue)}
.keep{margin:12px 0 0;font-size:14px;color:var(--ink2)}
.keep b{color:var(--ok)}
dialog{border:1px solid var(--line);border-radius:6px;padding:0;max-width:460px;width:calc(100% - 32px);color:var(--ink);box-shadow:0 20px 60px rgba(22,33,59,.25)}
dialog::backdrop{background:rgba(22,33,59,.45)}
.dh{display:flex;justify-content:space-between;align-items:center;padding:16px 20px;border-bottom:1px solid var(--line)}
.dh h2{font:700 20px "Familjen Grotesk",sans-serif;margin:0}
.x{all:unset;cursor:pointer;font-size:24px;line-height:1;padding:4px 8px;color:var(--ink2)}
.x:focus-visible{outline:3px solid var(--blue)}
.db{padding:18px 20px 22px}
.db p{margin:0 0 12px;color:var(--ink2);font-size:15px}
.db label{display:block;font-size:14px;margin:0 0 6px;color:var(--ink2)}
.db input{width:100%;font:16px "Public Sans",sans-serif;padding:11px 12px;border:1px solid var(--line);border-radius:4px;margin-bottom:12px}
.db input.code{font:500 24px "JetBrains Mono",monospace;letter-spacing:8px;text-align:center}
.db .btn{width:100%}
.derr{color:var(--red);font-size:14px;min-height:20px;margin:6px 0 0}
.plan{display:flex;justify-content:space-between;align-items:center;gap:10px;background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:12px 14px;margin:0 0 16px}
.plan b{font:700 16px "Familjen Grotesk",sans-serif}
.tag{font-size:12px;font-weight:600;padding:3px 8px;border-radius:20px;background:#e8ecf6;color:var(--blue)}
.tag.p{background:var(--red);color:#fff}
ul.my{list-style:none;padding:0;margin:0 0 14px}
ul.my li{display:flex;align-items:center;gap:8px;border-top:1px solid var(--line);padding:9px 0}
ul.my li:last-child{border-bottom:1px solid var(--line)}
ul.my .a{flex:1;min-width:0;font:500 14px "JetBrains Mono",monospace;overflow-wrap:anywhere}
ul.my .cur{color:var(--blue)}
.sm{font-size:13px}
.row2{display:flex;gap:8px;margin-bottom:12px}.row2 input{margin:0;flex:1;min-width:0;font-family:"JetBrains Mono",monospace;font-size:15px}.row2 .btn{width:auto}
.prem{display:block;text-align:center;text-decoration:none;margin:4px 0 12px;background:var(--red);border-color:var(--red)}
.prem:hover{background:#a8272e}
.out{margin-top:6px}
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px}
.plans>div{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:20px 22px}
.plans h3{font:700 19px "Familjen Grotesk",sans-serif;margin:0 0 4px}
.plans .pr{font:700 26px "Familjen Grotesk",sans-serif;margin:0 0 10px}
.plans .pr small{font:400 14px "Public Sans",sans-serif;color:var(--ink2)}
.plans ul{margin:0 0 14px;padding-left:18px;color:var(--ink2)}
ul.gl{margin:0 0 10px;padding-left:20px}ul.gl li{margin:6px 0}
.atts{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 0}.atts button{font:600 13px "Public Sans",sans-serif;background:var(--card);border:1px solid var(--line);border-radius:4px;padding:6px 10px;cursor:pointer;color:var(--ink)}.atts button:hover{border-color:var(--blue)} .atts img.attimg{display:block;max-width:100%;width:auto;max-height:420px;object-fit:contain;border:1px solid var(--line);border-radius:6px;background:var(--card);cursor:pointer}
.vpn{border:1px solid var(--line);border-radius:6px;padding:12px 14px;margin:24px 0;background:none;font-size:14px}.vpn b{display:block;font:600 15px "Familjen Grotesk",sans-serif;margin:2px 0 4px}.vpn p{margin:0 0 6px;color:var(--ink2);font-size:14px;line-height:1.5}.vpn .btn{display:inline;background:none;border:0;padding:0;color:var(--ink2);text-decoration:underline;font-size:14px;font-weight:400;box-shadow:none}.vpn small{display:block;margin-top:10px;font-size:12px;color:var(--ink2)}.vpn .sp{font-size:12px;color:var(--ink2)}
.my select{font:13px "Public Sans",sans-serif;border:1px solid var(--line);border-radius:4px;padding:3px 4px;background:var(--card);color:var(--ink);max-width:150px}
.vpnb{display:block;background:none;color:var(--ink2);border:1px solid var(--line);border-radius:6px;padding:12px 14px;margin:24px 0;font-size:14px;line-height:1.5}.vpnb b{display:block;font:600 15px/1.3 "Familjen Grotesk",sans-serif;margin:2px 0 4px;color:var(--ink)}.vpnb p{margin:0 0 6px;color:var(--ink2);font-size:14px;line-height:1.5}.vpnb .sp{font-size:11px;color:var(--ink2)}.vpnb small{display:block;font-size:11px;color:var(--ink2);margin-top:4px}.top .nav{margin-left:14px}@media(max-width:420px){.top .brand{font-size:14px}.top .nav{margin-left:8px;gap:8px}.top .nav a,.top .acct{font-size:13px}.top .acct{padding:6px 8px}}.vpnb .vb{display:inline;background:none;border:0;padding:0;color:var(--ink2);text-decoration:underline;font-size:14px;font-weight:400;box-shadow:none}.vpnb .vb:hover{background:none;color:var(--ink)}
.tgb{margin:6px 0 14px}.tgb .btn{width:100%}
.iban{position:fixed;left:10px;right:10px;bottom:10px;z-index:50;display:flex;align-items:center;gap:12px;background:#fff;color:#16213b;border:1px solid var(--line);border-radius:14px;box-shadow:0 8px 28px rgba(22,33,59,.22);padding:10px 10px 10px 12px;max-width:520px;margin:0 auto}.iban[hidden]{display:none}.iban img{border-radius:10px;flex:none}.iban div{flex:1;min-width:0;line-height:1.25}.iban b{display:block;font-size:15px}.iban span{font-size:13px;color:#4a5672}.iban .btn{flex:none;background:#2852b8;border-color:#2852b8;color:#fff;padding:9px 14px;font-size:14px}.iban .x{flex:none;background:none;border:0;font-size:24px;line-height:1;color:#4a5672;cursor:pointer;padding:4px 6px}
.tgx.app{border-left-color:#2852b8}.tgx.app .btn{background:#2852b8;border-color:#2852b8;color:#fff}.tgx.app .sm:empty{display:none}
.tgx{display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap;background:var(--card);border:1px solid var(--line);border-left:4px solid #2aabee;border-radius:6px;padding:18px 22px;margin:0 0 28px}.tgx p{margin:4px 0 0;color:var(--ink2);max-width:560px}.tgx .btn{background:#2aabee;border-color:#2aabee;color:#fff;text-decoration:none}
/* 2 déc 2026 (Jeremy) : blocs « Installer l'appli » et « Bot Telegram » plus discrets */
.tgx{padding:10px 14px;gap:10px;margin:0 0 16px;font-size:14px}.tgx b{font-size:14px}.tgx p{font-size:13px;line-height:1.4;margin-top:2px}.tgx .btn{padding:7px 12px;font-size:13px;min-height:0}@media(max-width:600px){.tgx{flex-wrap:nowrap}.tgx p{display:none}.tgx b{font-size:13px;line-height:1.3}.tgx .btn{white-space:nowrap}.tgx p.sm{display:block}.tgx p.sm:empty{display:none}}
.tgx.fav{border-left-color:#e0a800}.tgx.fav .btn{background:#fff;border:1px solid var(--line);color:var(--ink)}
.plans .hi{border-color:var(--red);box-shadow:inset 0 4px 0 var(--red)}
footer .freres{margin-top:6px}
footer .fl{display:flex;gap:18px;flex-wrap:wrap;margin-top:6px}
"""

BCSS = """
.bh{padding:26px 0 8px}
.bh h1{max-width:20ch}
.kick{font-size:14px;color:var(--ink2);margin:0}
.posts{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin:26px 0 10px}.posts.home{margin-top:8px}.more{margin:18px 0 0}.more .btn{display:inline-block;text-decoration:none}
.post{position:relative;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:22px 22px 20px;display:flex;flex-direction:column;align-items:flex-start}
.post:before{content:"";position:absolute;inset:0 0 auto 0;height:5px;border-radius:6px 6px 0 0;background:repeating-linear-gradient(-45deg,var(--red) 0 10px,#fff 10px 15px,var(--blue) 15px 25px,#fff 25px 30px)}
.post h2,.post .pt{font:700 20px/1.25 "Familjen Grotesk",sans-serif;margin:12px 0 8px;padding-right:8px;letter-spacing:-.01em}
.post h2 a,.post .pt a{color:var(--ink);text-decoration:none}.post h2 a:after,.post .pt a:after{content:"";position:absolute;inset:0}
.post:hover h2 a,.post:hover .pt a{color:var(--blue)}
.post p{margin:0 0 14px;color:var(--ink2);font-size:15px;flex:1;width:100%}
.post .cat{margin-right:70px}
.meta{font-size:13px;color:var(--ink2)}
.cat{display:inline-block;font-size:12px;font-weight:600;color:var(--blue);background:#e8ecf6;border-radius:20px;padding:3px 9px}
.stamp{position:absolute;top:16px;right:16px;width:60px;height:60px;border:2px dashed var(--red);border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--red);transform:rotate(-8deg);line-height:1.05}
.stamp b{font:700 20px "Familjen Grotesk",sans-serif}.stamp i{font-style:normal;font-size:10px;font-weight:600;letter-spacing:.04em}
article.art{max-width:68ch}
.crumb{font-size:13px;color:var(--ink2);margin:20px 0 0}.crumb a{color:var(--ink2)}
article.art h1{max-width:22ch;margin-top:14px}
article.art .lead{margin-bottom:10px}
article.art h2{font:700 24px/1.25 "Familjen Grotesk",sans-serif;margin:36px 0 10px;letter-spacing:-.01em}
article.art h3{font:700 18px/1.3 "Familjen Grotesk",sans-serif;margin:22px 0 6px}
article.art p,article.art li{font-size:17px;line-height:1.7}
article.art ul{padding-left:22px}
article.art li{margin:6px 0}
article.art code{font:500 15px "JetBrains Mono",monospace;background:#eef1f7;padding:1px 6px;border-radius:3px;overflow-wrap:anywhere}
article.art table{width:100%;border-collapse:collapse;margin:16px 0;font-size:15px}
article.art th,article.art td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}
article.art th{background:#eef1f7}
.cta{position:relative;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:24px 22px 22px;margin:40px 0}
.cta:before{content:"";position:absolute;inset:0 0 auto 0;height:5px;border-radius:6px 6px 0 0;background:repeating-linear-gradient(-45deg,var(--red) 0 10px,#fff 10px 15px,var(--blue) 15px 25px,#fff 25px 30px)}
.cta b{font:700 20px "Familjen Grotesk",sans-serif;display:block;margin-bottom:4px}
.cta p{margin:0 0 14px!important;color:var(--ink2)}
.cta .btn{display:inline-block;text-decoration:none}
.rel h2{font:700 20px "Familjen Grotesk",sans-serif!important;margin:10px 0!important}
.rel ul{padding-left:20px}
"""


# 2 déc 2026 (Jeremy) : bannières Adsterra, codes tels quels. 468x60 réduite sur petit écran.
def _pub(k, w_, h_):
    return (f'<div class="atpub" style="text-align:center;margin:18px auto;overflow:hidden"><p style="margin:0 0 4px;font-size:12px;color:#6b7280">Publicité</p>'
            + ('<div class="atw">' if w_ == 468 else '') + f'<div class="atpub{w_}" style="display:block;width:{w_}px;height:{h_}px"><script type="text/javascript">atOptions = {{\'key\' : \'{k}\',\'format\' : \'iframe\',\'height\' : {h_},\'width\' : {w_},\'params\' : {{}}}};</script>'
            f'<script data-cfasync="false" src="https://bauval.org/22/{k}"></script></div>' + ('</div>' if w_ == 468 else '') + '</div>')
AD300 = _pub("794a2490a97f6888822d76f2185d0bb4", 300, 250)
AD468 = _pub("f179e49331aae78f4993c6444630cc0b", 468, 60)
ADCSS = '<style>.atpub300,.atw{margin:0 auto}.atw{width:468px;height:60px;max-width:100%;overflow:hidden;position:relative}@media(max-width:520px){.atw{width:328px;height:42px}.atw .atpub468{position:absolute;left:0;top:0;transform:scale(.7);transform-origin:0 0}}</style>'
# 2 déc 2026 (Jeremy) : plus aucune pub sur le site. Les codes restent au-dessus pour pouvoir les remettre.
AD300 = AD468 = ADCSS = ""
# 2 déc 2026 (Jeremy) : vente directe des 2 emplacements (468x60 à 5 €, 300x250 à 9 €, paiement unique pour 30 jours, Gumroad).
# Emplacement libre = encart « Votre bannière ici » vers /annoncer.html ; bannière payée et validée = affichée par /pub.js.
AD468 = '<div class="pub pub468" data-pub="468"><span class="pubk">Emplacement à louer</span><a class="pubv" href="/annoncer.html?src=pub468"><b>Votre bannière ici</b><span>468x60, 5 € TTC pour 30 jours</span></a></div>'
AD300 = '<div class="pub pub300" data-pub="300"><span class="pubk">Emplacement à louer</span><a class="pubv" href="/annoncer.html?src=pub300"><b>Votre bannière ici</b><span>300x250, 9 € TTC pour 30 jours</span><span class="pubs">Visible par les visiteurs du site</span></a></div>'
ADCSS = '<style>.pub{margin:18px auto;text-align:center;max-width:100%}.pubk{display:block;font-size:11px;color:#8a93a8;margin:0 0 4px;letter-spacing:.02em}.pub img{max-width:100%;height:auto;display:block;margin:0 auto;border-radius:6px}.pubv{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;margin:0 auto;border:1px solid #dde2ec;border-radius:10px;color:#2852b8;text-decoration:none;background:linear-gradient(135deg,#f9fafc,#eef2fa);font-size:13px;line-height:1.3}.pubv b{font-size:15px;color:#16213b}.pubs{color:#6b7280;font-size:12px}.pub468 .pubv{width:468px;max-width:100%;height:60px}.pub300 .pubv{width:300px;max-width:100%;height:250px}.pubv:hover{border-color:#2852b8}.pubv:hover b{color:#2852b8}</style><script defer src="/pub.js"></script>'

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def head(t, title, desc, canon, alt_fr, alt_en, extra=""):
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="google-site-verification" content="zOVKFpJBh1jvzMQHPHjjrzCtxGgENVeCLLiVSmmgdzg">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">{('<link rel="alternate" hreflang="fr" href="' + alt_fr + '"><link rel="alternate" hreflang="en" href="' + alt_en + '"><link rel="alternate" hreflang="x-default" href="' + alt_fr + '">') if alt_fr and alt_en and alt_fr != alt_en else ''}
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:type" content="website"><meta property="og:image" content="https://adresse-temporaire.fr/og.png"><meta property="og:locale" content="{"fr_FR" if t["lang"] == "fr" else "en_US"}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#16213b">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="{"Adresse temp" if t["lang"] == "fr" else "Jetbox Mail"}"><script>if("serviceWorker"in navigator)addEventListener("load",function(){{navigator.serviceWorker.register("/sw.js").catch(function(){{}})}})</script>
{FONTS}<style>{CSS}{BCSS}</style>{extra}</head><body><div class="air"></div>"""

def topbar(t, other_href):
    return f"""<div class="wrap"><header class="top"><a class="brand" href="/">adresse<span>-</span>temporaire.fr</a><nav class="nav"><a href="/blog/">Guides</a><a class="lng" href="{other_href}" hreflang="{"en" if t["lang"] == "fr" else "fr"}" lang="{"en" if t["lang"] == "fr" else "fr"}">{"EN" if t["lang"] == "fr" else "FR"}</a><button class="acct" id="acct" type="button">Mon compte</button></nav></header>"""

def foot(t):
    return f"""<footer><div>{esc(t['rules'])}</div><div class="freres">{t['freres']}</div><div class="fl"><a href="/blog/">Guides du mail jetable</a><a href="{t['legal_href']}">{esc(t['legal'])}</a><a href="mailto:contact@{DOMAIN}">{esc(t['report'])}</a><span>&copy; 2026 adresse-temporaire.fr</span></div></footer></div>"""


DIALOG = """<dialog id="dlg" aria-labelledby="dlgt"><div class="dh"><h2 id="dlgt">Mon compte</h2><button class="x" id="dlgx" type="button" aria-label="Fermer">&times;</button></div>
<div class="db" id="s1"><p>Recevez un code par e-mail pour vous connecter. Pas de mot de passe.</p><form id="f1"><label for="em">Votre adresse e-mail</label><input id="em" type="email" autocomplete="email" required placeholder="vous@exemple.fr"><button class="btn" type="submit" id="b1">Recevoir mon code</button><p class="derr" id="e1" role="alert"></p></form></div>
<div class="db" id="s2" hidden><p id="s2t"></p><form id="f2"><label for="cd">Code à 6 chiffres</label><input id="cd" class="code" inputmode="numeric" autocomplete="one-time-code" maxlength="6" required><button class="btn" type="submit" id="b2">Me connecter</button><p class="derr" id="e2" role="alert"></p></form><button class="link sm" id="back1" type="button">Changer d'adresse e-mail</button></div>
<div class="db" id="s3" hidden><div class="plan"><div><b id="pn"></b><div class="sm" id="pd"></div></div><span class="tag" id="ptag"></span></div>
<p class="sm" id="gerer-p" hidden><a id="gerer" href="#" target="_blank" rel="noopener">Gérer mon abonnement Premium</a> (carte bancaire, arrêt)</p>
<label>Mes adresses réservées</label><ul class="my" id="my"></ul><p class="sm" id="mye"></p><p class="sm" id="fwdn"></p>
<div class="tgb"><button class="btn ghost" id="tgl" type="button">Recevoir mes e-mails sur Telegram</button><p class="sm" id="tgs"></p></div>
<form id="f3"><div class="row2"><input id="ra" maxlength="40" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="nom-de-votre-choix" aria-label="Adresse à réserver"><button class="btn ghost" type="submit">Réserver</button></div></form>
<p class="derr" id="e3" role="alert"></p>
<a class="btn prem" id="gopro" href="#" target="_blank" rel="noopener">Passer Premium, 2,99 € par mois</a><p class="sm" id="gonote" style="margin:6px 0 0;color:#4a5672">Paiement sécurisé par Gumroad, débité en dollars (l'équivalent de 2,99 €, au taux du jour).</p>
<p class="sm" id="me-em"></p><button class="link sm out" id="logout" type="button">Me déconnecter</button><button class="link sm out" id="delacct" type="button" style="color:#b3261e">Supprimer mon compte</button></div>
</dialog>"""

JS = r"""
(function(){
var L=__T__,API="__API__",DOMS=["adresse-temporaire.fr","jetboxmail.com"],DOM="__DOM__",GUM="https://jeremstyke.gumroad.com/l/anvfvt",K="at_addr",KT="at_tok",seen={},cur=null,showImgs=false,tm=null,fails=0,acct=null;
var $=function(i){return document.getElementById(i)||{}};
var RX=/^[a-z0-9][a-z0-9._-]{2,39}$/;
function rnd(){var c="abcdefghijkmnpqrstuvwxyz23456789",s="";var a=new Uint32Array(10);crypto.getRandomValues(a);for(var i=0;i<10;i++)s+=c[a[i]%c.length];return s}
function lg(k){try{return localStorage.getItem(k)}catch(e){return null}}
function ls(k,v){try{if(v==null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){}}
var tok=lg(KT);
function H(x){var h=x||{};if(tok)h.Authorization="Bearer "+tok;return h}
function api(p,o){o=o||{};o.headers=H(o.headers);o.cache="no-store";return fetch(API+p,o).then(function(r){return r.json().then(function(j){j._s=r.status;return j})})}
function post(p,b){return api(p,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(b||{})})}
if(location.hostname==="adresse-temporaire.fr"&&location.pathname==="/"&&/[?&]a=/.test(location.search)&&lg("at_lang")!=="fr"&&!/^fr/i.test(navigator.language||"")){location.replace("/en/"+location.search);return}
Array.prototype.forEach.call(document.querySelectorAll("a.lng"),function(x){x.onclick=function(){ls("at_lang",x.getAttribute("hreflang"))}});
var me=lg(K);var qa=(location.search.match(/[?&]a=([a-z0-9._-]{3,40})/)||[])[1];if(qa&&RX.test(qa)){me=qa;ls(K,me)}if(!me||!RX.test(me)){me=rnd();ls(K,me);ping()}var qd=(location.search.match(/[?&]d=([a-z.-]+)/)||[])[1];if(qd&&DOMS.indexOf(qd)>=0)ls("at_dom",qd);
function ping(){try{fetch(API+"/new",{method:"POST"})}catch(e){}}
function full(){return me+"@"+DOM}
function mine(a){return !!(acct&&acct.addrs.indexOf(a)>=0)}
function setAddr(v){me=v;ls(K,v);seen={};cur=null;$("addr").textContent=full();closeView();last=[];render([]);keep();load();if(lg("at_push")==="1")pushSub(false)}
(function(){var d=lg("at_dom");if(d&&DOMS.indexOf(d)>=0)DOM=d})();
function doms(){var pd=$("pickdom");if(pd)pd.textContent="@"+DOM;Array.prototype.forEach.call(document.querySelectorAll("#doms button"),function(b){b.setAttribute("aria-pressed",b.getAttribute("data-d")===DOM?"true":"false");b.onclick=function(){DOM=b.getAttribute("data-d");ls("at_dom",DOM);$("addr").textContent=full();doms();if(acct)fill()}})}doms();
$("addr").textContent=full();
$("copy").onclick=function(){var b=this;var done=function(){b.textContent=L.copied;b.classList.add("done");setTimeout(function(){b.textContent=L.copy;b.classList.remove("done")},1600)};
 if(navigator.clipboard)navigator.clipboard.writeText(full()).then(done,function(){sel();done()});else{sel();done()}};
function sel(){var r=document.createRange();r.selectNodeContents($("addr"));var s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand("copy")}catch(e){}}
$("new").onclick=function(){setAddr(rnd());ping()};
$("choose").onclick=function(){$("pick").classList.toggle("on");$("pickin").focus()};
$("pickform").onsubmit=function(e){e.preventDefault();var v=$("pickin").value.trim().toLowerCase();
 if(!RX.test(v)){$("pickerr").textContent=L.choose_bad;return}
 $("pickerr").textContent="";$("pick").classList.remove("on");setAddr(v);ping()};
function ago(t){var d=(Date.now()-new Date(t).getTime())/60000;if(d<1)return L.ago[0];if(d<60)return L.ago[1].replace("{}",Math.floor(d));if(d<2880)return L.ago[2].replace("{}",Math.floor(d/60));return "il y a "+Math.floor(d/1440)+" j"}
function txt(s){return document.createTextNode(s||"")}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.appendChild(txt(x));return e}
function render(ms){var ul=$("list");ul.innerHTML="";$("empty").style.display=ms.length?"none":"block";
 ms.forEach(function(m){var li=document.createElement("li");var b=document.createElement("button");b.type="button";if(!seen[m.id])li.className="new";
  b.appendChild(el("span","f",m.from));b.appendChild(el("span","t",ago(m.at)));b.appendChild(el("span","s",m.subject||L.nosubj));b.appendChild(el("span","p",m.preview));
  b.onclick=function(){open(m.id)};li.appendChild(b);ul.appendChild(li)})}
var last=[];
function keep(){var k=$("keep");k.innerHTML="";
 if(mine(me)){k.appendChild(el("b",null,"Adresse privée"));k.appendChild(txt(" : réservée à votre compte, messages gardés "+(acct.premium?"30 jours":"10 jours")+"."));$("knote").textContent="Seul votre compte peut lire cette boîte.";return}
 $("knote").textContent=L.kept;
 var b=el("button","link",acct?"Réserver cette adresse":"Garder cette adresse et la rendre privée");b.type="button";
 b.onclick=function(){if(!acct){openDlg();return}reserve(me)};
 k.appendChild(b);if(!acct)k.appendChild(txt(" (compte gratuit)"))}
function load(){var a=me;api("/box?a="+encodeURIComponent(a)).then(function(j){if(a!==me)return;fails=0;$("err").style.display="none";
  if(j._s===403){$("err").textContent="Cette adresse est réservée par un autre compte. Choisissez-en une autre.";$("err").style.display="block";last=[];render([]);return}
  $("err").textContent=L.err;last=j.msgs||[];render(last)}).catch(function(){fails++;if(fails>1){$("err").textContent=L.err;$("err").style.display="block"}})}
function loop(){clearTimeout(tm);tm=setTimeout(function(){if(!document.hidden)load();loop()},5000)}
document.addEventListener("visibilitychange",function(){if(!document.hidden)load()});
function closeView(){$("view").classList.remove("on");$("listwrap").style.display="block"}
$("back").onclick=function(){closeView();render(last)};
$("del").onclick=function(){if(!cur)return;var id=cur.id;api("/del?a="+encodeURIComponent(me)+"&id="+id,{method:"POST"}).then(function(){last=last.filter(function(m){return m.id!==id});closeView();render(last)})};
$("imgs").onclick=function(){showImgs=true;paint()};
function paint(){var m=cur;if(!m)return;var fr=$("vframe"),tx=$("vtext");
 if(m.html){tx.style.display="none";fr.style.display="block";$("imgbar").style.display=showImgs?"none":"flex";
  var csp=showImgs?"default-src 'none'; img-src data: https: http:; style-src 'unsafe-inline' https:; font-src https: data:":"default-src 'none'; img-src data:; style-src 'unsafe-inline'";
  fr.srcdoc='<!DOCTYPE html><html><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="'+csp+'"><base target="_blank"><style>body{font:15px/1.5 system-ui,sans-serif;margin:12px;color:#16213b;overflow-wrap:anywhere}img{max-width:100%;height:auto}</style></head><body>'+m.html+'</body></html>';
  fr.onload=function(){try{fr.style.height=Math.max(420,fr.contentDocument.documentElement.scrollHeight+20)+"px"}catch(e){}}}
 else{fr.style.display="none";$("imgbar").style.display="none";tx.style.display="block";tx.textContent=m.text||""}}
function kb(n){return n>1048576?(n/1048576).toFixed(1)+" Mo":Math.max(1,Math.round(n/1024))+" Ko"}
function atts(list){var d=$("vatts");d.innerHTML="";list.forEach(function(x){var b=el("button",null,"\u{1F4CE} "+x.name+" ("+kb(x.size)+")");b.type="button";
 if(/^image\//i.test(x.ctype||"")&&x.size<8000000){var im=document.createElement("img");im.alt=x.name||"";im.className="attimg";im.title=x.name||"";fetch(API+"/att?a="+encodeURIComponent(me)+"&id="+x.id,{headers:H(),cache:"no-store"}).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(bl){im.src=URL.createObjectURL(new Blob([bl],{type:x.ctype}))}).catch(function(){im.remove()});im.onclick=function(){b.click()};d.appendChild(im)}
 b.onclick=function(){fetch(API+"/att?a="+encodeURIComponent(me)+"&id="+x.id,{headers:H(),cache:"no-store"}).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(bl){var u=URL.createObjectURL(bl),a=document.createElement("a");a.href=u;a.download=x.name||"piece-jointe";document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},4000)}).catch(function(){alert("Téléchargement impossible.")})};d.appendChild(b)})}
function open(id){api("/msg?a="+encodeURIComponent(me)+"&id="+id).then(function(m){if(!m||!m.id)return;seen[id]=1;cur=m;showImgs=true;
 $("vsubj").textContent=m.subject||L.nosubj;$("vfrom").textContent=L.from+" : "+(m.from||"")+", "+ago(m.at);atts(m.atts||[]);
 $("listwrap").style.display="none";$("view").classList.add("on");paint();$("vsubj").focus()})}

/* ---- compte ---- */
var dlg=$("dlg"),email="";
function step(n){["s1","s2","s3"].forEach(function(i,k){$(i).hidden=(k!==n-1)})}
function openDlg(){if(acct){fill();step(3)}else step(1);if(dlg.showModal)dlg.showModal();else dlg.setAttribute("open","");setTimeout(function(){var f=acct?$("ra"):$("em");f&&f.focus()},50)}
function closeDlg(){if(dlg.close)dlg.close();else dlg.removeAttribute("open")}
$("acct").onclick=openDlg;$("dlgx").onclick=closeDlg;
dlg.addEventListener("click",function(e){if(e.target===dlg)closeDlg()});
Array.prototype.forEach.call(document.querySelectorAll("[data-acct]"),function(b){b.onclick=openDlg});
var ERR={email:"Adresse e-mail invalide.",rate:"Trop de tentatives. Réessayez dans un moment.",send:"Le code n'a pas pu être envoyé. Réessayez.",expired:"Code expiré. Demandez-en un nouveau.",code:"Code incorrect.",limit:"Limite atteinte pour votre offre.",taken:"Cette adresse est déjà réservée par quelqu'un d'autre.",addr:"3 à 40 caractères : lettres, chiffres, point, tiret."};
$("f1").onsubmit=function(e){e.preventDefault();email=$("em").value.trim().toLowerCase();$("e1").textContent="";$("b1").disabled=true;
 post("/auth/start",{email:email}).then(function(j){$("b1").disabled=false;if(j.ok){$("s2t").textContent="Code envoyé à "+email+". Pensez à regarder dans les spams.";$("cd").value="";step(2);$("cd").focus()}else $("e1").textContent=ERR[j.error]||"Erreur, réessayez."}).catch(function(){$("b1").disabled=false;$("e1").textContent="Connexion impossible."})};
$("back1").onclick=function(){step(1);$("em").focus()};
$("f2").onsubmit=function(e){e.preventDefault();$("e2").textContent="";$("b2").disabled=true;
 post("/auth/verify",{email:email,code:$("cd").value.trim()}).then(function(j){$("b2").disabled=false;if(j.token){tok=j.token;ls(KT,tok);setAcct(j.me);fill();step(3)}else $("e2").textContent=ERR[j.error]||"Erreur, réessayez."}).catch(function(){$("b2").disabled=false;$("e2").textContent="Connexion impossible."})};
var acct0=false; // 22 nov 2026 (Jeremy): a signed-in visitor with a reserved address lands on it, not on a random one
function setAcct(a){if(a&&!acct&&lg("at_push")==="1")setTimeout(function(){pushSub(false)},0);acct=a;$("acct").textContent=a?(a.premium?"Mon compte Premium":"Mon compte"):"Mon compte";$("acct").classList.toggle("on",!!a);var first=!!a&&!acct0;acct0=!!a;if(first&&!qa&&a.addrs&&a.addrs.length&&!mine(me)){setAddr(a.addrs[0]);return}keep()}
function fill(){if(!acct)return;$("pn").textContent=acct.premium?"Premium":"Compte gratuit";
 $("pd").textContent=acct.addrs.length+" / "+acct.max+" adresse"+(acct.max>1?"s":"")+" réservée"+(acct.max>1?"s":"")+", messages gardés "+(acct.premium?"30 jours":"10 jours")+(acct.premium&&acct.premium_until?", jusqu'au "+new Date(acct.premium_until).toLocaleDateString("fr-FR"):"");
 $("ptag").textContent=acct.premium?"Premium":"Gratuit";$("ptag").className="tag"+(acct.premium?" p":"");
 var ul=$("my");ul.innerHTML="";$("mye").textContent=acct.addrs.length?"":"Aucune adresse réservée pour l'instant.";
 acct.addrs.forEach(function(a){var li=document.createElement("li");var s=el("span","a"+(a===me?" cur":""),a+"@"+DOM);s.appendChild(document.createElement("br"));s.appendChild(document.createTextNode(a+"@"+(DOM===DOMS[0]?DOMS[1]:DOMS[0])));
  var o=el("button","link sm",a===me?"Ouverte":"Ouvrir");o.type="button";o.disabled=(a===me);o.onclick=function(){setAddr(a);fill();closeDlg()};
  var r=el("button","link sm","Libérer");r.type="button";r.onclick=function(){if(!confirm("Libérer "+a+"@"+DOM+" ? Ses messages seront supprimés."))return;post("/release",{addr:a}).then(function(j){if(j.email){setAcct(j);fill()}})};
  li.appendChild(s);li.appendChild(o);li.appendChild(r);
  if(acct.premium){var se=document.createElement("select");se.setAttribute("aria-label","Transfert de "+a);[["off","Pas de transfert"],["notif","Alerte par e-mail"],["full","Transfert complet"]].forEach(function(p){var op=document.createElement("option");op.value=p[0];op.textContent=p[1];se.appendChild(op)});se.value=(acct.fwd&&acct.fwd[a])||"off";
   se.onchange=function(){post("/fwd",{addr:a,mode:se.value}).then(function(j){if(j.email){acct=j}})};li.appendChild(se)}
  ul.appendChild(li)});
 $("fwdn").textContent=acct.premium&&acct.addrs.length?"Transfert : les messages reçus sont envoyés à "+acct.email+" (alerte simple ou message complet avec pièces jointes), jusqu'à 30 par jour. Au-delà, les messages restent lisibles ici.":"";
 $("tgs").textContent=acct.tg?"Telegram relié : chaque message reçu sur vos adresses réservées arrive aussi dans Telegram"+(acct.premium?", avec ses pièces jointes.":"."):"Gratuit : une alerte Telegram à chaque message reçu sur vos adresses réservées.";$("tgl").textContent=acct.tg?"Relier un autre compte Telegram":"Recevoir mes e-mails sur Telegram";
 $("f3").style.display=acct.addrs.length<acct.max?"block":"none";
 if(!$("ra").value)$("ra").value=mine(me)?"":me;
 var gp=$("gerer-p");if(gp){gp.hidden=!(acct.premium&&acct.gr_sub);if(acct.gr_sub)$("gerer").href="https://app.gumroad.com/subscriptions/"+encodeURIComponent(acct.gr_sub)+"/manage"}
 var g=$("gopro");g.style.display=acct.premium?"none":"block";if($("gonote"))$("gonote").style.display=acct.premium?"none":"block";g.href=GUM+"?wanted=true&uid="+encodeURIComponent(acct.uid)+"&email="+encodeURIComponent(acct.email);
 $("me-em").textContent="Connecté avec "+acct.email}
function reserve(a){$("e3").textContent="";post("/reserve",{addr:a}).then(function(j){
  if(j.email){setAcct(j);$("ra").value="";if(a!==me)setAddr(a);else keep();fill();return}
  if(j.error==="limit"){openDlg();$("e3").textContent=acct&&acct.premium?ERR.limit:"Le compte gratuit permet 1 adresse. Passez Premium pour en avoir jusqu'à 100.";return}
  if(!dlg.open)openDlg();$("e3").textContent=ERR[j.error]||"Erreur, réessayez."})}
$("f3").onsubmit=function(e){e.preventDefault();var v=$("ra").value.trim().toLowerCase();if(!RX.test(v)){$("e3").textContent=ERR.addr;return}reserve(v)};
$("tgl").onclick=function(){var w=window.open("","_blank");post("/tglink").then(function(j){if(j.url){if(w)w.location=j.url;else location.href=j.url}else if(w)w.close()}).catch(function(){if(w)w.close()})};
$("delacct").onclick=function(){if(!confirm("Supprimer définitivement votre compte ? Vos adresses réservées et tous leurs messages seront effacés. Abonnement Premium : pensez aussi à l'annuler sur Gumroad."))return;post("/account/delete").then(function(j){if(!j.ok)throw 0;tok=null;ls(KT,null);setAcct(null);closeDlg();setAddr(rnd());load();alert("Votre compte a été supprimé.")}).catch(function(){alert("Suppression impossible pour le moment. Écrivez-nous si le problème continue.")})};
$("logout").onclick=function(){post("/logout").finally(function(){tok=null;ls(KT,null);setAcct(null);closeDlg();if(!RX.test(me))setAddr(rnd());load()})};
function refresh(){if(!tok){keep();return Promise.resolve()}return api("/me").then(function(j){if(j.email)setAcct(j);else{tok=null;ls(KT,null);setAcct(null)}}).catch(function(){keep()})}
// alertes à chaque e-mail (notifications du navigateur, même site fermé)
var VK="BCWWlQ7VXaXH1E6Fse0IjuQIZFOlM0URL2X4KAzcY8A1it0NEHDDaIQyhsRbgkS5uOOpXJh7LPjL0GDIXghXVFc",LNG=document.documentElement.lang==="en"?"en":"fr";
var canPush="serviceWorker"in navigator&&"PushManager"in window&&"Notification"in window;
var iosTab=/iP(hone|ad|od)/.test(navigator.userAgent)&&!(navigator.standalone||matchMedia("(display-mode: standalone)").matches);
function u8(x){x=x.replace(/-/g,"+").replace(/_/g,"/");var r=atob(x+"===".slice((x.length+3)%4));return Uint8Array.from(r,function(c){return c.charCodeAt(0)})}
function pushUi(on){var b=$("push");b.hidden=!canPush&&!iosTab;b.textContent=on?L.push_on:L.push_off;b.classList.toggle("on",!!on)}
function pushSub(ask){if(!canPush)return Promise.resolve(false);return navigator.serviceWorker.register("/sw.js").then(function(){return navigator.serviceWorker.ready}).then(function(reg){return reg.pushManager.getSubscription().then(function(x){if(x)return x;if(!ask)return null;return Notification.requestPermission().then(function(p){if(p!=="granted")return null;return reg.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:u8(VK)})})})}).then(function(x){if(!x)return false;return post("/push/sub",{sub:x.toJSON(),addr:RX.test(me)?me:"",lang:LNG}).then(function(j){if(j.error)return false;ls("at_push","1");pushUi(true);return true})}).catch(function(){return false})}
$("push").onclick=function(){var m=$("pushmsg");
 if(!canPush){m.textContent=L.push_ios;return}
 if(lg("at_push")==="1"){navigator.serviceWorker.ready.then(function(reg){return reg.pushManager.getSubscription()}).then(function(x){if(x){post("/push/unsub",{endpoint:x.endpoint});x.unsubscribe()}}).finally(function(){ls("at_push",null);pushUi(false);m.textContent=""});return}
 pushSub(true).then(function(ok){m.textContent=ok?L.push_ok:L.push_no})};
// installer l'appli (PWA)
var standalone=navigator.standalone||matchMedia("(display-mode: standalone)").matches,dip=null;
if(standalone)$("appx").hidden=true;
window.addEventListener("beforeinstallprompt",function(e){e.preventDefault();dip=e});
window.addEventListener("appinstalled",function(){$("appx").hidden=true});
var mob=/Android|iPhone|iPad|iPod/i.test(navigator.userAgent),banOff=+(lg("at_ban")||0)>Date.now();
var mac=/Macintosh/.test(navigator.userAgent)&&/Safari/.test(navigator.userAgent)&&!/Chrome|Chromium|Edg|Firefox/.test(navigator.userAgent);
function showBan(){if(standalone||banOff)return;$("iban").querySelector("b").textContent=mob?L.ban_t:L.ban_pc;$("iban").hidden=false}
if(mob||mac)setTimeout(showBan,2500);
window.addEventListener("beforeinstallprompt",function(){if(!mob)setTimeout(showBan,1500)});
$("ibanx").onclick=function(){$("iban").hidden=true;ls("at_ban",String(Date.now()+14*864e5))};
$("ibanb").onclick=function(){$("iban").hidden=true;if(dip){dip.prompt();dip.userChoice.finally(function(){dip=null});return}$("appx").scrollIntoView({behavior:"smooth",block:"center"});$("appmsg").textContent=/iP(hone|ad|od)/.test(navigator.userAgent)?L.app_ios:mac?L.app_mac:L.app_other};
window.addEventListener("appinstalled",function(){$("iban").hidden=true});
$("favbtn").onclick=function(){var u=navigator.userAgent;$("favmsg").textContent=/iP(hone|ad|od)/.test(u)?L.fav_ios:/Android/.test(u)?L.fav_and:L.fav_pc};
$("appbtn").onclick=function(){if(dip){dip.prompt();dip.userChoice.finally(function(){dip=null});return}$("appmsg").textContent=/iP(hone|ad|od)/.test(navigator.userAgent)?L.app_ios:mac?L.app_mac:L.app_other};
pushUi(lg("at_push")==="1");if(lg("at_push")==="1")pushSub(false);
refresh().then(function(){load();var qm=(location.search.match(/[?&]m=([A-Za-z0-9_-]{1,64})/)||[])[1];if(qm)open(qm);if(/[?&]compte=1/.test(location.search))openDlg();if(tok&&lg("at_push")==="1")pushSub(false)});loop();
window.addEventListener("focus",function(){if(tok)refresh()});
})();
"""

from articles import ARTICLES, CTA
# 2 déc 2026 : guides programmés, publiés un par jour ouvré (date passée, heure de Paris). Le workflow quotidien reconstruit le site.
from articles_dec2026 import DEC2026
from zoneinfo import ZoneInfo as _ZI
import datetime as _dtp
_AUJ = os.environ.get("AT_TODAY") or _dtp.datetime.now(_ZI("Europe/Paris")).date().isoformat()
ARTICLES += [a for a in DEC2026 if a["slug"] not in {x["slug"] for x in ARTICLES}]
ARTICLES[:] = [a for a in ARTICLES if a["date"] <= _AUJ]
import re as _re
MOIS = ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"]
def stamp(d):
    y,m,dd = map(int, d.split("-"))
    return f'<span class="stamp" aria-hidden="true"><b>{dd:02d}</b><i>{["JANV","FÉVR","MARS","AVR","MAI","JUIN","JUIL","AOÛT","SEPT","OCT","NOV","DÉC"][m-1]}</i><i>{y}</i></span>'
def rtime(html):
    n = len(_re.sub(r"<[^>]+>", " ", html).split()); return max(2, round(n/200))
def card(a):
    return f'<div class="post">{stamp(a["date"])}<span class="cat">{esc(a["cat"])}</span><h3 class="pt"><a href="/blog/{a["slug"]}/">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p><span class="meta">{rtime(a["body"])} min de lecture</span></div>'

def index(t):
    other = t["other"]
    canon = SITE + t["path"]
    h = head(t, t["title"], t["desc"], canon, SITE + "/", SITE + "/en/",
             '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "WebApplication", "name": "Adresse-Temporaire.fr", "url": SITE + "/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web", "inLanguage": "fr", "description": t["desc"], "offers": [{"@type": "Offer", "price": "0", "priceCurrency": "EUR", "name": "Gratuit"}, {"@type": "Offer", "price": "2.99", "priceCurrency": "EUR", "name": "Premium"}]}, ensure_ascii=False) + '</script><script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": t["lang"], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}, ensure_ascii=False) + "</script>")
    how = "".join(f"<li><b>{esc(a)}</b><p>{esc(b)}</p></li>" for a, b in t["how"])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in t["faq"])
    HOMECARDS = "".join(card(a) for a in sorted(ARTICLES, key=lambda a: a["date"], reverse=True)[:4])
    jsT = {k: t[k] for k in ["copy", "copied", "choose_bad", "from", "ago", "nosubj", "push_off", "push_on", "push_no", "push_ios", "push_ok", "app_ios", "app_other", "ban_t", "ban_pc", "app_mac", "err", "fav_pc", "fav_ios", "fav_and"]}
    js = JS.replace("__T__", json.dumps(jsT, ensure_ascii=False)).replace("__API__", API).replace("__DOM__", DOMAIN)
    return h + topbar(t, other) + f"""<main class="home">
<h1>{esc(t['h1'])}</h1><p class="lead">{esc(t['lead'])}</p>
{ADCSS}{AD468}
<div class="env">
 <div class="addr"><label for="addr" id="addrl">{esc(t['your'])}</label>
  <div class="row"><output id="addr" aria-labelledby="addrl" aria-live="polite">&nbsp;</output><button class="btn" id="copy" type="button">{esc(t['copy'])}</button></div>
  <div class="tools"><button class="link" id="new" type="button">{esc(t['new'])}</button><button class="link" id="choose" type="button" aria-controls="pick">{esc(t['choose'])}</button><button class="link" id="push" type="button" hidden>{esc(t['push_off'])}</button></div><p class="sm" id="pushmsg" role="status"></p>
  <div class="doms" id="doms" role="group" aria-label="{'Domaine' if t['lang'] == 'fr' else 'Domain'}"><span>{'Domaine :' if t['lang'] == 'fr' else 'Domain:'}</span><button type="button" data-d="adresse-temporaire.fr">@adresse-temporaire.fr</button><button type="button" data-d="jetboxmail.com">@jetboxmail.com</button><small>{'même boîte, au choix si un site refuse l\'une des deux' if t['lang'] == 'fr' else 'same inbox, switch if a site refuses one of them'}</small></div>
  <form id="pickform"><div id="pick"><input id="pickin" autocomplete="off" autocapitalize="none" spellcheck="false" maxlength="40" placeholder="{esc(t['choose_ph'])}" aria-label="{esc(t['choose'])}"><span class="dom" id="pickdom">@{DOMAIN}</span><button class="btn ghost" type="submit">{esc(t['choose_ok'])}</button><span id="pickerr" role="alert"></span></div></form>
  <p class="keep" id="keep"></p>
 </div>
 <div class="box">
  <div id="listwrap"><div class="boxh"><span>{esc(t['inbox'])}</span><span class="live"><i></i>{esc(t['live'])}</span></div>
   <div id="err" role="status"></div>
   <ul class="msgs" id="list" aria-live="polite"></ul>
   <div class="empty" id="empty"><b>{esc(t['waiting'])}</b>{esc(t['waiting_sub'])}</div>
   <p class="note" id="knote">{esc(t['kept'])}</p></div>
  <div id="view"><div class="vh"><button class="btn ghost" id="back" type="button">{esc(t['back'])}</button><button class="btn ghost" id="del" type="button">{esc(t['delete'])}</button></div>
   <h2 id="vsubj" tabindex="-1"></h2><div id="vfrom"></div><div id="vatts" class="atts"></div>
   <div class="imgbar" id="imgbar"><span>{esc(t['imgs_note'])}</span><button class="link" id="imgs" type="button">{esc(t['imgs'])}</button></div>
   <iframe id="vframe" title="Message" sandbox="allow-popups allow-popups-to-escape-sandbox allow-same-origin" referrerpolicy="no-referrer"></iframe><div id="vtext"></div></div>
 </div>
</div>
{AD300}
<aside class="vpnb"><div><span class="sp">Partenaire recommandé</span><b>Votre adresse est cachée. Et votre connexion ?</b><p>Sur un Wi-Fi public, à l'hôtel ou au café, n'importe qui peut espionner ce que vous faites. NordVPN chiffre tout votre trafic et masque votre adresse IP, sur téléphone comme sur ordinateur.</p></div><a class="btn vb" href="https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=155375&amp;source=adresse-temporaire-accueil" target="_blank" rel="sponsored noopener">Protéger ma connexion avec NordVPN</a><small>Lien affilié, sans surcoût pour vous.</small></aside>
<section class="c" id="offres"><h2>Gratuit ou Premium</h2><div class="plans">
 <div><h3>Sans compte</h3><p class="pr">0 €</p><ul><li>Une adresse jetable tout de suite</li><li>Messages gardés 10 jours</li><li>Boîte publique : toute personne qui connaît l'adresse peut la lire</li></ul></div>
 <div><h3>Compte gratuit</h3><p class="pr">0 €</p><ul><li>1 adresse réservée à votre nom (libérée après 30 jours sans aucun message reçu)</li><li>Privée : vous seul lisez ses messages</li><li>Messages gardés 10 jours</li><li>Alerte sur Telegram à chaque message</li></ul><button class="btn ghost" type="button" data-acct>Créer mon compte</button></div>
 <div class="hi"><h3>Premium</h3><p class="pr">2,99 € <small>par mois</small></p><ul><li>Jusqu'à 100 adresses réservées et privées</li><li>Messages transférés vers votre vraie boîte, ou simple alerte par e-mail (30 par jour)</li><li>Messages gardés 30 jours</li><li>Pièces jointes reçues aussi sur Telegram</li><li>Sans engagement</li></ul><button class="btn" type="button" data-acct>Passer Premium</button></div>
</div></section>
<div class="iban" id="iban" hidden role="region" aria-label="{esc(t['ban_t'])}"><img src="/icon-192.png" alt="" width="44" height="44"><div><b>{esc(t['ban_t'])}</b><span>{esc(t['ban_p'])}</span></div><button class="btn" id="ibanb" type="button">{esc(t['ban_b'])}</button><button class="x" id="ibanx" type="button" aria-label="{esc(t['ban_x'])}">&times;</button></div>
<aside class="tgx app" id="appx"><div><b>{esc(t['app_t'])}</b><p>{esc(t['app_p'])}</p><p class="sm" id="appmsg" role="status"></p></div><button class="btn" id="appbtn" type="button">{esc(t['app_b'])}</button></aside>
<aside class="tgx fav"><div><b>{esc(t['fav_t'])}</b><p class="sm" id="favmsg" role="status"></p></div><button class="btn" id="favbtn" type="button">{esc(t['fav_b'])}</button></aside>
<aside class="tgx"><div><b>Aussi sur Telegram</b><p>Le bot Temp Mail Inbox vous donne une adresse jetable et affiche vos codes de confirmation directement dans Telegram. Gratuit, sans inscription. Déjà inscrit ici ? Reliez votre compte depuis « Mon compte ».</p></div><a class="btn" href="https://t.me/JetboxMailBot?start=src_site" target="_blank" rel="noopener">Ouvrir le bot Telegram</a></aside>
<section class="c"><h2>{esc(t['how_h'])}</h2><ol class="steps">{how}</ol></section>
<section class="c"><h2>{esc(t['why_h'])}</h2><p>{esc(t['why'])}</p></section>
<section class="c"><h2>Guides du mail jetable</h2><div class="posts home">{HOMECARDS}</div><p class="more"><a class="btn ghost" href="/blog/">Voir tous les guides</a></p></section>
<section class="c"><h2>{esc(t['faq_h'])}</h2>{faq}</section>
<section class="c"><aside class="vpn"><span class="sp">Partenaire</span><b>Protégez aussi votre connexion</b><p>Le mail jetable protège votre adresse. Sur un Wi-Fi public ou pour masquer votre adresse IP, un VPN chiffre tout votre trafic. Nous recommandons NordVPN.</p><a class="btn ghost" href="https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=155375&amp;source=adresse-temporaire" target="_blank" rel="sponsored noopener">Découvrir NordVPN</a><small>Lien affilié : nous touchons une commission si vous vous abonnez, sans surcoût pour vous.</small></aside></section>
</main>""" + foot(t) + DIALOG + f"<script>{js}</script></body></html>"

LEGAL_FR = f"""<main><h1>Mentions légales et confidentialité</h1>
<section class="c"><h2>Éditeur</h2><p>Le site adresse-temporaire.fr est édité par Jérémy Dacier-Jury, entrepreneur individuel (immatriculation en cours). Contact : <a href="mailto:contact@{DOMAIN}">contact@{DOMAIN}</a>.</p></section>
<section class="c"><h2>Hébergement</h2><p>Pages du site : GitHub Pages, GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. Réception des e-mails : Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis. Stockage temporaire des messages : Supabase, Inc., 970 Toa Payoh North #07-04, Singapour.</p></section>
<section class="c"><h2>Fonctionnement et conservation</h2><p>Les adresses servent uniquement à recevoir des messages. Sans compte, chaque message est conservé 10 jours au maximum. Sur une adresse réservée, il est conservé 10 jours (compte gratuit) ou 30 jours (Premium), puis supprimé définitivement. Avec le compte gratuit, une adresse réservée qui ne reçoit aucun message pendant 30 jours est libérée et peut être reprise par quelqu'un d'autre ; en Premium, vos adresses restent à vous tant que l'abonnement est actif. En Premium, les pièces jointes sont conservées avec le message, et si vous l'activez, chaque message reçu est transféré (ou signalé) à l'adresse e-mail de votre compte, via Resend, dans la limite de 30 transferts par jour. Si vous reliez votre compte à notre bot Telegram (@JetboxMailBot), chaque message reçu sur vos adresses réservées vous est aussi envoyé dans Telegram (Telegram FZ-LLC), qui conserve alors une copie dans votre conversation avec le bot. L'adresse que vous utilisez et votre session sont gardées dans votre navigateur (stockage local).</p></section>
<section class="c"><h2>Comptes</h2><p>Si vous créez un compte, nous conservons votre adresse e-mail, vos adresses réservées et la date de fin de votre Premium, tant que le compte existe. Les codes de connexion sont envoyés par Resend (Resend, Inc., États-Unis). Le paiement du Premium est géré par Gumroad (Gumroad, Inc., États-Unis), qui nous transmet uniquement l'e-mail d'achat et le statut de l'abonnement. Si vous reliez Telegram, nous conservons aussi votre identifiant Telegram et la langue de votre application. Le Premium acheté dans le bot est payé en étoiles Telegram, géré par Telegram. Pour supprimer votre compte, écrivez à <a href="mailto:contact@{DOMAIN}">contact@{DOMAIN}</a>.</p></section>
<section class="c"><h2>Liens affiliés</h2><p>Certains liens du site sont des liens affiliés (NordVPN) : si vous vous abonnez via ces liens, nous touchons une commission, sans surcoût pour vous. Ils sont signalés par la mention « Partenaire » ou « Lien affilié ».</p></section>
<section class="c"><h2>Cookies et statistiques</h2><p>Le site n'utilise pas de cookies. Un compteur anonyme du nombre d'adresses créées et de messages reçus par jour est tenu, sans adresse IP. Une mesure d'audience anonyme compte aussi les pages vues, avec un numéro tiré au hasard gardé sur votre appareil (jamais votre adresse IP ni vos messages).</p></section>
<section class="c"><h2>Usage interdit et signalement</h2><p>Il est interdit d'utiliser ce service pour une fraude, du harcèlement, l'usurpation d'identité ou toute activité illégale. Pour signaler un abus ou un contenu illicite, écrivez à <a href="mailto:contact@{DOMAIN}">contact@{DOMAIN}</a> en indiquant l'adresse concernée. Les contenus signalés sont supprimés sans délai.</p></section>
<section class="c"><h2>Vos droits</h2><p>Conformément au RGPD, vous pouvez demander l'accès ou la suppression de données vous concernant à l'adresse de contact ci-dessus. Si vous avez un compte, vous pouvez aussi le supprimer vous-même à tout moment depuis « Mon compte », bouton « Supprimer mon compte » : votre adresse e-mail, vos adresses réservées et leurs messages sont effacés immédiatement. Les messages étant effacés au bout de 10 jours, il est en général impossible d'en fournir une copie après ce délai.</p></section></main>"""

LEGAL_EN = f"""<main><h1>Legal notice and privacy</h1>
<section class="c"><h2>Publisher</h2><p>adresse-temporaire.fr is published by Jérémy Dacier-Jury, sole trader (registration in progress), France. Contact: <a href="mailto:contact@{DOMAIN}">contact@{DOMAIN}</a>.</p></section>
<section class="c"><h2>Hosting</h2><p>Site pages: GitHub Pages, GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Email reception: Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, USA. Temporary message storage: Supabase, Inc., 970 Toa Payoh North #07-04, Singapore.</p></section>
<section class="c"><h2>How it works and retention</h2><p>Addresses can only receive messages. Without an account, each message is kept for one hour at most. On a reserved address, it is kept for 24 hours (free account) or 30 days (Premium), then permanently deleted. With a free account, a reserved address that receives no message for 30 days is released and can be taken by someone else; with Premium, your addresses stay yours while the subscription is active. With Premium, attachments are kept with the message and, if you turn it on, each message received is forwarded (or announced) to your account email address through Resend, up to 30 forwards per day. If you link your account to our Telegram bot (@JetboxMailBot), each message received on your reserved addresses is also sent to you in Telegram (Telegram FZ-LLC), which then keeps a copy in your chat with the bot. The address you use and your session are stored in your browser (local storage).</p></section>
<section class="c"><h2>Accounts</h2><p>If you create an account, we keep your email address, your reserved addresses and your Premium end date for as long as the account exists. Sign-in codes are sent by Resend (Resend, Inc., USA). Premium payment is handled by Gumroad (Gumroad, Inc., USA), which only sends us the purchase email and the subscription status. If you link Telegram, we also keep your Telegram ID and app language. Premium bought in the bot is paid in Telegram Stars, handled by Telegram. To delete your account, email <a href="mailto:contact@{DOMAIN}">contact@{DOMAIN}</a>.</p></section>
<section class="c"><h2>Affiliate links</h2><p>Some links on the site are affiliate links (NordVPN): if you subscribe through them, we earn a commission at no extra cost to you. They are marked \u201cPartner\u201d or \u201cAffiliate link\u201d.</p></section>
<section class="c"><h2>Cookies and statistics</h2><p>The site uses no cookies. An anonymous daily count of addresses created and messages received is kept, with no IP address. An anonymous audience count also tallies page views, using a random number stored on your device (never your IP address or your messages).</p></section>
<section class="c"><h2>Forbidden use and reporting</h2><p>Using this service for fraud, harassment, impersonation or any illegal activity is forbidden. To report abuse or illegal content, email <a href="mailto:contact@{DOMAIN}">contact@{DOMAIN}</a> with the address concerned. Reported content is removed without delay.</p></section>
<section class="c"><h2>Your rights</h2><p>Under the GDPR, you can request access to or deletion of data about you at the contact address above. If you have an account, you can also delete it yourself at any time from "My account", "Delete my account" button: your email address, reserved addresses and their messages are erased immediately. Since messages are erased automatically, a copy usually cannot be provided once they have expired.</p></section></main>"""

def legal(t, body, path, title):
    canon = SITE + path
    return head(t, title, title, canon, SITE + "/mentions-legales.html", SITE + "/en/legal.html", '<meta name="robots" content="noindex,follow">') + topbar(t, t["other"]) + body + foot(t) + "</body></html>"

# Popunder limité à 1 par visiteur et par 24 h : le script n'est chargé que si le dernier clic avec popunder date de plus de 24 h.
AT_POP = ('<script>(function(){var K="at_pop",J=864e5;try{var t=+localStorage.getItem(K)||0;if(Date.now()-t<J)return}catch(e){}'
          'document.addEventListener("click",function(){try{localStorage.setItem(K,Date.now())}catch(e){}},{once:true,capture:true});'
          'var s=document.createElement("script");s.setAttribute("data-cfasync","false");s.src="https://abscloud.org/1/3793526e43ddff8feb2b6446bebaecf7";document.body.appendChild(s)})();</script>')  # 2 déc 2026 : code Adsterra donné par Jeremy

def w(p, s):
    # 2 déc 2026 (Jeremy) : de la pub sur toutes les pages. Les pages sans bannière (mentions, 404...) reçoivent la 300x250 en bas.
    if p.endswith(".html") and not p.startswith("jet/") and 'http-equiv="refresh"' not in s and "bauval.org" not in s and "</main>" in s:
        i = s.rfind("</main>"); s = s[:i] + ADCSS + AD300 + s[i:]
    # 2 déc 13h09 : popunder retiré à la demande de Jeremy (code gardé, remettre True pour le réactiver)
    if False and p.endswith(".html") and not p.startswith("jet/") and "</body>" in s and 'http-equiv="refresh"' not in s and AT_POP not in s:
        i = s.rfind("</body>"); s = s[:i] + AT_POP + s[i:]
    p = os.path.join(ROOT, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

w("index.html", index(T["fr"]))
w("mentions-legales.html", legal(T["fr"], LEGAL_FR, "/mentions-legales.html", "Mentions légales et confidentialité | Adresse-Temporaire.fr"))
# 2 déc 2026 (Jeremy) : vraie page « Politique de confidentialité » (site, comptes, Pro et extension Chrome)
_C = lambda h, p: f'<section class="c"><h2>{h}</h2>{p}</section>\n'
CONF_FR = '<main><h1>Politique de confidentialité</h1>\n<p class="lead">Mise à jour le 2 décembre 2026. Cette page explique quelles données utilisent le site adresse-temporaire.fr, son compte gratuit, l\'offre Pro et l\'extension Chrome « Adresse temporaire », pourquoi, et combien de temps.</p>\n' + "".join([
 _C("Qui est responsable", '<p>Jérémy Dacier-Jury, éditeur d\'adresse-temporaire.fr. Contact pour toute question sur vos données : <a href="mailto:contact@adresse-temporaire.fr">contact@adresse-temporaire.fr</a>.</p>'),
 _C("En bref", '<ul><li>Pas d\'inscription obligatoire, pas de cookies, pas de pub ciblée.</li><li>Nous ne vendons et ne louons aucune donnée.</li><li>Les messages reçus sont effacés automatiquement : 10 jours sans compte comme avec le compte gratuit, 30 jours avec le Pro.</li><li>Vous pouvez supprimer votre compte vous-même, à tout moment.</li></ul>'),
 _C("Sans compte", '<p>Le site vous attribue une adresse au hasard. Cette adresse et vos réglages sont gardés dans votre navigateur (stockage local), pas sur nos serveurs. Les messages reçus sur l\'adresse sont stockés sur notre serveur pour pouvoir vous les afficher, puis supprimés au bout de 10 jours (les pièces jointes au bout de 24 heures). Toute personne qui connaît une adresse non réservée peut lire sa boîte : ne l\'utilisez pas pour des informations sensibles.</p>'),
 _C("Avec un compte gratuit ou Pro", '<p>Nous conservons votre adresse e-mail (pour vous envoyer un code de connexion), vos adresses réservées, et la date de fin de votre Pro si vous l\'avez pris. Une adresse réservée n\'est lisible que par vous. Si vous activez le transfert (Pro), les messages reçus sont envoyés à l\'e-mail de votre compte. Si vous reliez Telegram, nous gardons votre identifiant Telegram et la langue de votre application pour vous envoyer vos messages dans le bot @JetboxMailBot. Ces données sont gardées tant que le compte existe.</p>'),
 _C("Paiement du Pro", '<p>Le Pro (1 € TTC pour 1 an, paiement unique sans renouvellement) est payé sur Gumroad. Nous ne voyons jamais votre carte bancaire : Gumroad nous transmet seulement l\'e-mail d\'achat et la confirmation du paiement.</p>'),
 _C("L\'extension Chrome", '<p>L\'extension garde sur votre ordinateur (stockage de Chrome) l\'adresse temporaire créée, le domaine choisi et la liste des messages déjà vus. Pour afficher vos messages, elle envoie seulement cette adresse temporaire à notre serveur, une fois par minute. Elle ne lit pas les pages que vous visitez, ne collecte pas votre historique, votre vraie adresse e-mail ni aucune autre donnée personnelle. Quand vous l\'installez ou ouvrez un lien vers le site, la page s\'ouvre avec la mention « extension » pour nos statistiques de visites.</p>'),
 _C("Statistiques de visite", '<p>Le site n\'utilise pas de cookies. Une mesure d\'audience anonyme compte les pages vues avec un numéro tiré au hasard gardé sur votre appareil, sans votre adresse IP ni vos messages. Un compteur du nombre d\'adresses créées et de messages reçus par jour est aussi tenu, sans donnée personnelle.</p>'),
 _C("Nos prestataires", '<ul><li>GitHub Pages (GitHub Inc., États-Unis) : hébergement des pages du site.</li><li>Cloudflare (Cloudflare Inc., États-Unis) : réception des e-mails.</li><li>Supabase (Supabase Inc.) : stockage temporaire des messages et des comptes.</li><li>Resend (Resend Inc., États-Unis) : envoi des codes de connexion et des transferts Pro.</li><li>Gumroad (Gumroad Inc., États-Unis) : paiement du Pro.</li><li>Telegram (Telegram FZ-LLC) : seulement si vous reliez votre compte au bot.</li></ul><p>Certains de ces prestataires sont situés hors de l\'Union européenne ; ils ne reçoivent que ce qui est nécessaire à leur service.</p>'),
 _C("Liens partenaires", '<p>Le site et le mail de bienvenue peuvent contenir un lien partenaire NordVPN, signalé comme tel. Si vous vous abonnez par ce lien, nous touchons une commission, sans surcoût pour vous. Aucune donnée vous concernant n\'est transmise à NordVPN par nous. Les comptes Pro ne voient pas ces encarts.</p>'),
 _C("Vos droits", '<p>Conformément au RGPD, vous pouvez demander l\'accès, la rectification ou la suppression de vos données en écrivant à <a href="mailto:contact@adresse-temporaire.fr">contact@adresse-temporaire.fr</a>. Avec un compte, vous pouvez le supprimer vous-même depuis « Mon compte », bouton « Supprimer mon compte » : tout est effacé immédiatement. Vous pouvez aussi saisir la CNIL (cnil.fr). Pour l\'extension, il suffit de la désinstaller pour effacer les données gardées dans Chrome.</p>'),
 _C("Mentions légales", '<p>Éditeur, hébergement et règles d\'usage : voir les <a href="/mentions-legales.html">mentions légales</a>.</p>'),
]) + '</main>'
w("confidentialite.html", legal(T["fr"], CONF_FR, "/confidentialite.html", "Politique de confidentialité | Adresse-Temporaire.fr").replace('<meta name="robots" content="noindex,follow">', ''))
# 2 déc 2026 (Jeremy) : page de vente des bannières et page de validation (réservée à Jeremy, lien reçu par mail)
_ANN_JS = r"""<script>
(function(){
var SB="https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/rpc/",K="sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe",GUM={"468":"https://jeremstyke.gumroad.com/l/fjaqb","300":"https://jeremstyke.gumroad.com/l/wopzpd"},DIM={"468":[468,60],"300":[300,250]};
function rpc(n,b){return fetch(SB+n,{method:"POST",headers:{apikey:K,Authorization:"Bearer "+K,"Content-Type":"application/json"},body:JSON.stringify(b||{})}).then(function(r){return r.json().then(function(j){if(!r.ok)throw j;return j})})}
var $=function(i){return document.getElementById(i)},img=null;
rpc("tm_ad_slots").then(function(s){["468","300"].forEach(function(k){var d=(s&&s[k])||{pris:0};$("dispo"+k).textContent=d.libre_le?"Complet (3 sur 3) : votre bannière démarrera le "+new Date(d.libre_le).toLocaleDateString("fr-FR")+".":(3-d.pris)+" place"+(3-d.pris>1?"s":"")+" libre"+(3-d.pris>1?"s":"")+" sur 3 : mise en ligne dès la validation."})}).catch(function(){});
function slot(){var r=document.querySelector('input[name=slot]:checked');return r?r.value:"468"}
function check(){var f=$("file").files[0];$("err").textContent="";img=null;$("prev").innerHTML="";if(!f)return;
 if(!/^image\/(png|jpeg|gif|webp)$/.test(f.type)){$("err").textContent="Format accepté : PNG, JPEG, GIF ou WebP.";return}
 if(f.size>250000){$("err").textContent="Image trop lourde : 250 Ko maximum.";return}
 var rd=new FileReader();rd.onload=function(){var im=new Image();im.onload=function(){var d=DIM[slot()],ok=(im.width===d[0]&&im.height===d[1])||(im.width===2*d[0]&&im.height===2*d[1]);
  if(!ok){$("err").textContent="Taille attendue : "+d[0]+"x"+d[1]+" pixels (ou "+2*d[0]+"x"+2*d[1]+"). Votre image fait "+im.width+"x"+im.height+".";return}
  img=rd.result;im.style.maxWidth="100%";$("prev").appendChild(im)};im.src=rd.result};rd.readAsDataURL(f)}
$("file").onchange=check;Array.prototype.forEach.call(document.querySelectorAll("input[name=slot]"),function(r){r.onchange=check});
$("go").onclick=function(){var link=$("link").value.trim();$("err").textContent="";
 if(!/^https?:\/\/\S{3,}$/.test(link)){$("err").textContent="Indiquez l'adresse complète de votre site, en commençant par https://";return}
 if(!img){$("err").textContent="Ajoutez une image aux bonnes dimensions.";return}
 if(!$("ok").checked){$("err").textContent="Merci d'accepter les règles de diffusion.";return}
 var b=this;b.disabled=true;b.textContent="Envoi...";
 rpc("tm_ad_submit",{p_slot:slot(),p_link:link,p_img:img,p_alt:$("alt").value.trim()}).then(function(id){location.href=GUM[slot()]+"?wanted=true&ad="+encodeURIComponent(id)}).catch(function(){b.disabled=false;b.textContent="Continuer vers le paiement";$("err").textContent="Envoi impossible pour le moment. Réessayez dans quelques minutes."})};
})();
</script>"""
_ANN_CSS = '<style>.ann label{display:block;font-weight:600;margin:14px 0 6px}.ann input[type=url],.ann input[type=text]{width:100%;padding:10px;border:1px solid #dde2ec;border-radius:8px;font:inherit}.ann .slots{display:grid;gap:10px}.ann .slots label{font-weight:400;border:1px solid #dde2ec;border-radius:8px;padding:12px;margin:0;cursor:pointer}.ann .slots b{display:block}.ann .slots small{color:#4a5672}#err{color:#c8323a;font-weight:600;min-height:1.2em}#prev{margin:10px 0}.ann .chk{font-weight:400;display:flex;gap:8px;align-items:flex-start}</style>'
ANN_FR = '<main><h1>Annoncer sur adresse-temporaire.fr</h1>\n<p class="lead">Louez un emplacement pour votre bannière pendant 30 jours. Paiement unique sur Gumroad, sans abonnement ni renouvellement. Jusqu\'à 3 annonceurs par emplacement : les bannières tournent toutes les 8 secondes. Prix TTC : sur Gumroad, le prix est affiché hors TVA (4,17 € et 7,50 €) et la TVA est ajoutée au paiement.</p>\n' + "".join([
 _C("Les emplacements", '<ul><li><b>Bannière 468x60 : 5 € TTC pour 30 jours.</b> En haut de la page d\'accueil, au-dessus de l\'outil, et en haut des pages du blog.</li><li><b>Bannière 300x250 : 9 € TTC pour 30 jours.</b> Sur la page d\'accueil et à la fin de chaque guide.</li></ul><p>Le site est un service français de mail jetable, lancé en novembre 2026 : son audience est encore modeste (quelques dizaines de visiteurs par jour) mais en croissance, francophone, et sensible aux sujets vie privée, sécurité et outils en ligne. Les comptes Pro ne voient pas les annonces.</p>'),
 _C("Comment ça marche", '<ol><li>Choisissez l\'emplacement, ajoutez votre image et le lien de votre site ci-dessous.</li><li>Payez sur Gumroad (carte bancaire, PayPal).</li><li>Nous vérifions la bannière, en général sous 24 heures. Les 30 jours commencent à la mise en ligne, et vous recevez un e-mail de confirmation.</li><li>Si la bannière est refusée, vous êtes remboursé.</li></ol>'),
 _C("Règles de diffusion", '<p>Refusés : arnaques, faux sites, contenus adultes, jeux d\'argent, crypto à rendement promis, armes, drogues, contenus illégaux ou trompeurs, liens qui redirigent ou installent quelque chose. La bannière doit être une simple image, sans son ni clignotement agressif, avec un lien vers une page qui correspond à son contenu.</p>'),
 '<section class="c ann"><h2>Votre bannière</h2><div class="slots"><label><input type="radio" name="slot" value="468" checked> <b>468x60, 5 € TTC pour 30 jours</b><small id="dispo468">Vérification de la disponibilité...</small></label><label><input type="radio" name="slot" value="300"> <b>300x250, 9 € TTC pour 30 jours</b><small id="dispo300">Vérification de la disponibilité...</small></label></div>'
 '<label for="file">Image (PNG, JPEG, GIF ou WebP, 250 Ko maximum, aux dimensions exactes ou en double)</label><input type="file" id="file" accept="image/png,image/jpeg,image/gif,image/webp"><div id="prev"></div>'
 '<label for="link">Lien de votre site</label><input type="url" id="link" placeholder="https://www.votresite.fr" autocomplete="url">'
 '<label for="alt">Texte de la bannière (facultatif, pour l\'accessibilité)</label><input type="text" id="alt" maxlength="120" placeholder="Ex. : Mon Logiciel, l\'antivirus français">'
 '<label class="chk"><input type="checkbox" id="ok"> J\'accepte les règles de diffusion et la vérification avant mise en ligne.</label><p id="err" role="alert"></p><button class="btn" id="go" type="button">Continuer vers le paiement</button></section>',
 _C("Questions", '<p>Une question avant de commander ? Écrivez à <a href="mailto:contact@adresse-temporaire.fr">contact@adresse-temporaire.fr</a>.</p>'),
]) + '</main>'
w("annoncer.html", legal(T["fr"], ANN_FR, "/annoncer.html", "Annoncer sur adresse-temporaire.fr : bannières 468x60 et 300x250").replace('<meta name="robots" content="noindex,follow">', '').replace("</head>", _ANN_CSS + "</head>", 1).replace("</body>", _ANN_JS + "</body>", 1))
_VAL_JS = r"""<script>
(function(){
var SB="https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/rpc/",K="sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe",q=new URLSearchParams(location.search),id=q.get("id"),k=q.get("k"),$=function(i){return document.getElementById(i)};
function rpc(n,b){return fetch(SB+n,{method:"POST",headers:{apikey:K,Authorization:"Bearer "+K,"Content-Type":"application/json"},body:JSON.stringify(b||{})}).then(function(r){return r.json()})}
rpc("tm_ad_preview",{p_id:id,p_key:k}).then(function(a){if(!a){$("st").textContent="Bannière introuvable.";return}
 var im=new Image();im.src=a.img;im.style.maxWidth="100%";$("pv").appendChild(im);
 $("inf").textContent="Emplacement "+a.slot+" ; lien : "+a.link+" ; acheteur : "+(a.email||"?")+" ; statut : "+a.status+" ; mois payés : "+a.months;
 $("bt").hidden=a.status==="draft"}).catch(function(){$("st").textContent="Erreur de chargement."});
function go(ok){rpc("tm_ad_approve",{p_id:id,p_key:k,p_ok:ok}).then(function(r){$("st").textContent=r==="live"?"Bannière validée : elle est en ligne (ou démarrera à la fin de la précédente). L'annonceur a reçu un e-mail.":r==="refused"?"Bannière refusée. Pense à rembourser la vente sur Gumroad.":"Réponse : "+r;$("bt").hidden=true})}
$("yes").onclick=function(){go(true)};$("no").onclick=function(){go(false)};
})();
</script>"""
VAL_FR = '<main><h1>Validation d\'une bannière</h1><section class="c"><div id="pv"></div><p id="inf"></p><p id="bt" hidden><button class="btn" id="yes" type="button">Valider et mettre en ligne</button> <button class="btn ghost" id="no" type="button">Refuser</button></p><p id="st" role="status"></p></section></main>'
w("annonce-valider.html", legal(T["fr"], VAL_FR, "/annonce-valider.html", "Validation d'une bannière").replace("</body>", _VAL_JS + "</body>", 1))
# ---------------- VERSION ANGLAISE (/en/) : la page d'accueil et les mentions, sans les guides (en français) ----------------
GUM_EN = "https://jeremstyke.gumroad.com/l/jssxfa"  # offre Premium en anglais, 2,99 dollars par mois
EN_REPL = [
 ('href="/blog/">Guides</a>', 'href="/blog/" hreflang="fr">Guides (FR)</a>'),
 ("Partenaire recommandé", "Recommended partner"),
 ("Votre adresse est cachée. Et votre connexion ?", "Your address is hidden. What about your connection?"),
 ("Sur un Wi-Fi public, à l'hôtel ou au café, n'importe qui peut espionner ce que vous faites. NordVPN chiffre tout votre trafic et masque votre adresse IP, sur téléphone comme sur ordinateur.", "On public Wi-Fi, at a hotel or a café, anyone can snoop on what you do. NordVPN encrypts all your traffic and hides your IP address, on your phone and your computer."),
 ("Protéger ma connexion avec NordVPN", "Protect my connection with NordVPN"),
 ("Lien affilié, sans surcoût pour vous.", "Affiliate link, no extra cost for you."),
 ("source=adresse-temporaire-accueil", "source=adresse-temporaire-en-home"),
 ("source=adresse-temporaire\"", "source=adresse-temporaire-en\""),
 ("<h2>Gratuit ou Premium</h2>", "<h2>Free or Premium</h2>"),
 ('<p class="pr">0 €</p>', '<p class="pr">$0</p>'),
 ('<a class="brand" href="/">', '<a class="brand" href="/en/">'),
 ("<h3>Sans compte</h3>", "<h3>No account</h3>"),
 ("<li>Une adresse jetable tout de suite</li><li>Messages gardés 10 jours</li><li>Boîte publique : toute personne qui connaît l'adresse peut la lire</li>", "<li>A disposable address right away</li><li>Messages erased after 1 hour</li><li>Public inbox: anyone who knows the address can read it</li>"),
 ("<h3>Compte gratuit</h3>", "<h3>Free account</h3>"),
 ("<li>1 adresse réservée à votre nom (libérée après 30 jours sans aucun message reçu)</li><li>Privée : vous seul lisez ses messages</li><li>Messages gardés 10 jours</li><li>Alerte sur Telegram à chaque message</li>", "<li>1 address reserved for you (released after 30 days without any message)</li><li>Private: only you can read its messages</li><li>Messages kept 24 hours</li><li>Telegram alert for every message</li>"),
 ("Créer mon compte", "Create my account"),
 ('2,99 € <small>par mois</small>', '$2.99 <small>per month</small>'),
 ("<li>Jusqu'à 100 adresses réservées et privées</li><li>Messages transférés vers votre vraie boîte, ou simple alerte par e-mail (30 par jour)</li><li>Messages gardés 30 jours</li><li>Pièces jointes reçues aussi sur Telegram</li><li>Sans engagement</li>", "<li>Up to 100 reserved, private addresses</li><li>Messages forwarded to your real inbox, or a simple email alert (30 per day)</li><li>Messages kept 30 days</li><li>Attachments kept (10 MB per message), also delivered on Telegram</li><li>Cancel anytime</li>"),
 ("Passer Premium, 2,99 € par mois", "Go Premium, $2.99 per month"),
 ('<p class="sm" id="gonote" style="margin:6px 0 0;color:#4a5672">Paiement sécurisé par Gumroad, débité en dollars (l\'équivalent de 2,99 €, au taux du jour).</p>', ""),
 ("Passer Premium", "Go Premium"),
 ("<b>Aussi sur Telegram</b><p>Le bot Temp Mail Inbox vous donne une adresse jetable et affiche vos codes de confirmation directement dans Telegram. Gratuit, sans inscription. Déjà inscrit ici ? Reliez votre compte depuis « Mon compte ».</p>", "<b>Also on Telegram</b><p>The Temp Mail Inbox bot gives you a disposable address and shows your verification codes right inside Telegram. Free, no sign-up. Already have an account here? Link it from \u201cMy account\u201d.</p>"),
 ("Ouvrir le bot Telegram", "Open the Telegram bot"),
 ("start=src_site", "start=src_site_en"),
 ("<b>Protégez aussi votre connexion</b><p>Le mail jetable protège votre adresse. Sur un Wi-Fi public ou pour masquer votre adresse IP, un VPN chiffre tout votre trafic. Nous recommandons NordVPN.</p>", "<b>Protect your connection too</b><p>A disposable email protects your address. On public Wi-Fi or to hide your IP address, a VPN encrypts all your traffic. We recommend NordVPN.</p>"),
 ("Découvrir NordVPN", "Discover NordVPN"),
 ("Lien affilié : nous touchons une commission si vous vous abonnez, sans surcoût pour vous.", "Affiliate link: we earn a commission if you subscribe, at no extra cost to you."),
 ('<span class="sp">Partenaire</span>', '<span class="sp">Partner</span>'),
 ("Guides du mail jetable</a>", "Guides (in French)</a>"),
 # fenêtre Mon compte
 ("Mon compte", "My account"),
 ('aria-label="Fermer"', 'aria-label="Close"'),
 ("Recevez un code par e-mail pour vous connecter. Pas de mot de passe.", "Get a code by email to sign in. No password."),
 ("Votre adresse e-mail", "Your email address"), ('placeholder="vous@exemple.fr"', 'placeholder="you@example.com"'),
 ("Recevoir mon code", "Send me my code"), ("Code à 6 chiffres", "6-digit code"), ("Me connecter", "Sign in"),
 ("Changer d'adresse e-mail", "Use another email address"),
 ("Mes adresses réservées", "My reserved addresses"), ('placeholder="nom-de-votre-choix"', 'placeholder="name-of-your-choice"'),
 ('aria-label="Adresse à réserver"', 'aria-label="Address to reserve"'), (">Réserver</button>", ">Reserve</button>"),
 ("Me déconnecter", "Sign out"),
 ("Supprimer mon compte", "Delete my account"),
 ('"Supprimer définitivement votre compte ? Vos adresses réservées et tous leurs messages seront effacés. Abonnement Premium : pensez aussi à l\'annuler sur Gumroad."', '"Delete your account for good? Your reserved addresses and all their messages will be erased. Premium subscription: remember to cancel it on Gumroad too."'),
 ('"Votre compte a été supprimé."', '"Your account has been deleted."'),
 ('"Suppression impossible pour le moment. Écrivez-nous si le problème continue."', '"Deletion failed for now. Write to us if the problem continues."'),
 ("Recevoir mes e-mails sur Telegram", "Get my emails on Telegram"),
 # textes du script
 ('"il y a "+Math.floor(d/1440)+" j"', 'Math.floor(d/1440)+" d ago"'),
 ('"Adresse privée"', '"Private address"'),
 ('" : réservée à votre compte, messages gardés "+(acct.premium?"30 jours":"10 jours")+"."', '": reserved for your account, messages kept "+(acct.premium?"30 days":"24 hours")+"."'),
 ('"Seul votre compte peut lire cette boîte."', '"Only your account can read this inbox."'),
 ('"Réserver cette adresse":"Garder cette adresse et la rendre privée"', '"Reserve this address":"Keep this address and make it private"'),
 ('" (compte gratuit)"', '" (free account)"'),
 ('"Cette adresse est réservée par un autre compte. Choisissez-en une autre."', '"This address is reserved by another account. Pick another one."'),
 ('" Mo":', '" MB":'), ('" Ko"', '" KB"'), ('"piece-jointe"', '"attachment"'),
 ('"Téléchargement impossible."', '"Download failed."'),
 ('{email:"Adresse e-mail invalide.",rate:"Trop de tentatives. Réessayez dans un moment.",send:"Le code n\'a pas pu être envoyé. Réessayez.",expired:"Code expiré. Demandez-en un nouveau.",code:"Code incorrect.",limit:"Limite atteinte pour votre offre.",taken:"Cette adresse est déjà réservée par quelqu\'un d\'autre.",addr:"3 à 40 caractères : lettres, chiffres, point, tiret."}',
  '{email:"Invalid email address.",rate:"Too many attempts. Try again in a moment.",send:"The code could not be sent. Try again.",expired:"Code expired. Ask for a new one.",code:"Wrong code.",limit:"Your plan limit is reached.",taken:"This address is already reserved by someone else.",addr:"3 to 40 characters: letters, numbers, dot, dash."}'),
 ('"Code envoyé à "+email+". Pensez à regarder dans les spams."', '"Code sent to "+email+". Check your spam folder too."'),
 ('"Erreur, réessayez."', '"Error, try again."'), ('"Connexion impossible."', '"Can\'t connect."'),
 ('"My account Premium"', '"My Premium account"'),
 ('"Premium":"Compte gratuit"', '"Premium":"Free account"'),
 ('" adresse"+(acct.max>1?"s":"")+" réservée"+(acct.max>1?"s":"")+", messages gardés "+(acct.premium?"30 jours":"10 jours")+(acct.premium&&acct.premium_until?", jusqu\'au "+new Date(acct.premium_until).toLocaleDateString("fr-FR"):"")',
  '" reserved address"+(acct.max>1?"es":"")+", messages kept "+(acct.premium?"30 days":"24 hours")+(acct.premium&&acct.premium_until?", until "+new Date(acct.premium_until).toLocaleDateString("en-GB"):"")'),
 ('"Premium":"Gratuit"', '"Premium":"Free"'),
 ('>Gérer mon abonnement Premium</a> (carte bancaire, arrêt)', '>Manage my Premium subscription</a> (card, cancel)'),
 ('"Aucune adresse réservée pour l\'instant."', '"No reserved address yet."'),
 ('"Ouverte":"Ouvrir"', '"Open now":"Open"'), ('"Libérer"', '"Release"'),
 ('"Libérer "+a+"@"+DOM+" ? Ses messages seront supprimés."', '"Release "+a+"@"+DOM+"? Its messages will be deleted."'),
 ('"Transfert de "+a', '"Forwarding for "+a'),
 ('[["off","Pas de transfert"],["notif","Alerte par e-mail"],["full","Transfert complet"]]', '[["off","No forwarding"],["notif","Email alert"],["full","Full forwarding"]]'),
 ('"Transfert : les messages reçus sont envoyés à "+acct.email+" (alerte simple ou message complet avec pièces jointes), jusqu\'à 30 par jour. Au-delà, les messages restent lisibles ici."', '"Forwarding: received messages are sent to "+acct.email+" (simple alert or full message with attachments), up to 30 per day. Beyond that, messages stay readable here."'),
 ('"Telegram relié : chaque message reçu sur vos adresses réservées arrive aussi dans Telegram"+(acct.premium?", avec ses pièces jointes.":"."):"Gratuit : une alerte Telegram à chaque message reçu sur vos adresses réservées."', '"Telegram linked: every message received on your reserved addresses also arrives in Telegram"+(acct.premium?", with its attachments.":"."):"Free: a Telegram alert for every message received on your reserved addresses."'),
 ('"Relier un autre compte Telegram":"Get my emails on Telegram"', '"Link another Telegram account":"Get my emails on Telegram"'),
 ('"Connecté avec "', '"Signed in as "'),
 ('"Le compte gratuit permet 1 adresse. Passez Premium pour en avoir jusqu\'à 100."', '"The free account allows 1 address. Go Premium for up to 100."'),
]
def index_en():
    t = T["en"]
    h = index(t)
    i = h.index('<section class="c"><h2>Guides du mail jetable</h2>'); h = h[:i] + h[h.index('</section>', i) + 10:]
    h = h.replace('"name": "Gratuit"', '"name": "Free"')
    for a, b in EN_REPL:
        assert a in h, ("EN manquant", a[:60])
        h = h.replace(a, b)
    h = h.replace('GUM="https://jeremstyke.gumroad.com/l/anvfvt"', 'GUM="' + GUM_EN + '"').replace('"inLanguage": "fr"', '"inLanguage": "en"').replace('"priceCurrency": "EUR", "name": "Premium"', '"priceCurrency": "USD", "name": "Premium"')
    return h
JET = "https://jetboxmail.com"
def jetify(h):
    h = h.replace('<a class="brand" href="/en/">adresse<span>-</span>temporaire.fr</a>', '<a class="brand" href="/">jetbox<span>mail</span>.com</a>')
    h = h.replace(SITE + "/en/legal.html", JET + "/legal.html").replace('href="/en/legal.html"', 'href="/legal.html"')
    h = h.replace('<link rel="canonical" href="' + SITE + '/en/">', '<link rel="canonical" href="' + JET + '/">').replace('<meta property="og:url" content="' + SITE + '/en/">', '<meta property="og:url" content="' + JET + '/">')
    h = h.replace('href="/blog/" hreflang="fr">Guides (FR)</a>', 'href="/guides/">Guides</a>').replace('<a href="/blog/">Guides (in French)</a>', '<a href="/guides/">Disposable email guides</a>')
    h = h.replace('<a class="lng" href="/" hreflang="fr"', '<a class="lng" href="' + SITE + '/" hreflang="fr"')
    h = h.replace('DOM="adresse-temporaire.fr"', 'DOM="jetboxmail.com"').replace("&copy; 2026 adresse-temporaire.fr", "&copy; 2026 jetboxmail.com")
    h = h.replace("Adresse-Temporaire.fr", "Jetbox Mail").replace('"url": "' + SITE + '/"', '"url": "' + JET + '/"')
    h = h.replace("post(\"/auth/start\",{email:email})", "post(\"/auth/start\",{email:email,lang:\"en\"})")
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1)
    return h
EN_HOME = index_en()
w("jet/index.html", jetify(EN_HOME))
w("jet/legal.html", jetify(legal(T["en"], LEGAL_EN, "/en/legal.html", "Legal notice and privacy | Adresse-Temporaire.fr").replace("Mon compte", "My account").replace('href="/blog/">Guides</a>', 'href="/blog/" hreflang="fr">Guides (FR)</a>').replace("Guides du mail jetable</a>", "Guides (in French)</a>").replace('<a class="brand" href="/">', '<a class="brand" href="/en/">')))
w("jet/404.html", jetify(head(T["en"], "Page not found | Jetbox Mail", "Page not found", SITE + "/en/", "", "", "") + topbar(T["en"], "/") + '<main><h1>This page does not exist.</h1><p class="lead"><a href="/">Get a disposable email address</a></p></main>' + foot(T["en"]) + "</body></html>").replace("Mon compte", "My account").replace('<a class="brand" href="/">adresse<span>-</span>temporaire.fr</a>', '<a class="brand" href="/">jetbox<span>mail</span>.com</a>'))
# ---------------- GUIDES ANGLAIS (jetboxmail.com/guides/) ----------------
from guides_en import GUIDES_EN
import datetime as _dt, re
MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]
def edate(d):
    y, m, dd = map(int, d.split("-")); return f"{MONTHS[m-1]} {dd}, {y}"
def jcard(a):
    return f'<div class="post"><span class="cat">{esc(a["cat"])}</span><h3 class="pt"><a href="/guides/{a["slug"]}/">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p><span class="meta">{edate(a["date"])}, {rtime(a["body"])} min read</span></div>'
JCTA = '<div class="cta"><b>Need an address right now?</b><p>Your disposable address is ready on the home page, no sign-up needed.</p><a class="btn" href="/">Get my temporary email</a></div>'
def jpage(title, desc, canon, schema, body, art=False):
    ld = "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in schema)
    h = head(T["en"], title, desc, canon, "", "", ld) + topbar(T["en"], "/") + body + foot(T["en"]) + "</body></html>"
    h = h.replace("Mon compte", "My account").replace('<button class="acct" id="acct" type="button">My account</button>', '<a class="acct" href="/?compte=1" style="text-decoration:none">My account</a>')
    h = h.replace('<a class="brand" href="/">adresse<span>-</span>temporaire.fr</a>', '<a class="brand" href="/">jetbox<span>mail</span>.com</a>').replace('<a href="/blog/">Guides</a>', '<a href="/guides/">Guides</a>')
    h = h.replace('<a class="lng" href="/" hreflang="fr" lang="fr">FR</a>', '<a class="lng" href="' + SITE + '/" hreflang="fr" lang="fr">FR</a>')
    h = h.replace('<a href="/blog/">Guides du mail jetable</a>', '<a href="/guides/">Disposable email guides</a>').replace("&copy; 2026 adresse-temporaire.fr", "&copy; 2026 jetboxmail.com")
    h = h.replace('href="/en/legal.html"', 'href="/legal.html"')
    if art: h = h.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1)  # retiré par le worker sur jetboxmail.com
    return h
garts = sorted(GUIDES_EN, key=lambda a: (a["date"], a["slug"]), reverse=True)
assert len({a["slug"] for a in garts}) == len(garts), "slug en double"
for a in garts:
    assert "\u2014" not in a["body"] + a["title"] + a["desc"] and "\u2013" not in a["body"] + a["title"] + a["desc"], "tiret long dans " + a["slug"]
    assert len(a["title"]) <= 65, "title trop long " + a["slug"]
    for l in re.findall(r'href="/guides/([^"/]+)/"', a["body"]):
        assert any(o["slug"] == l for o in garts), "lien cassé " + a["slug"] + " -> " + l
crumb = lambda extra: {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": JET + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": JET + "/guides/"}] + extra}
w("jet/guides/index.html", jpage("Disposable Email Guides: Temp Mail Tips and Answers", "Guides to temp mail and disposable email addresses: how they work, how to stay safe, how to keep the same address and answers to the questions people ask most.", JET + "/guides/",
  [{"@context": "https://schema.org", "@type": "Blog", "name": "Disposable email guides", "url": JET + "/guides/", "inLanguage": "en", "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f'{JET}/guides/{a["slug"]}/', "datePublished": a["date"]} for a in garts]}, crumb([])],
  f"""<main><div class="bh"><p class="kick">Jetbox Mail guides</p><h1>Disposable email guides</h1><p class="lead">How temp mail works, how to keep your real inbox out of reach, and straight answers to the questions people ask us most.</p></div><div class="posts">{"".join(jcard(a) for a in garts)}</div>{JCTA}</main>"""))
for a in garts:
    url = f'{JET}/guides/{a["slug"]}/'
    rel = "".join(f'<li><a href="/guides/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in [o for o in garts if o["slug"] != a["slug"]][:4])
    body = a["body"].strip(); first, rest = body.split("</p>", 1)
    sch = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"], "datePublished": a["date"], "dateModified": a.get("updated", a["date"]), "inLanguage": "en", "mainEntityOfPage": url, "image": SITE + "/og.png", "author": {"@type": "Organization", "name": "Jetbox Mail", "url": JET + "/"}, "publisher": {"@type": "Organization", "name": "Jetbox Mail", "url": JET + "/"}}, crumb([{"@type": "ListItem", "position": 3, "name": a["title"], "item": url}])]
    w(f'jet/guides/{a["slug"]}/index.html', jpage(a["title"] if len(a["title"]) > 42 else a["title"] + " | Jetbox Mail", a["desc"], url, sch, f"""<main><article class="art">
<p class="crumb"><a href="/">Home</a> / <a href="/guides/">Guides</a> / {esc(a["cat"])}</p>
<h1>{esc(a["title"])}</h1><p class="meta">Published {edate(a["date"])}, {rtime(body)} min read</p>
{first.replace('<p>', '<p class="lead">', 1)}</p><aside class="vpnb"><div><span class="sp">Recommended partner</span><b>Your address is hidden. What about your connection?</b><p>On public Wi-Fi, at a hotel or a café, anyone can snoop on what you do. NordVPN encrypts all your traffic and hides your IP address, on your phone and your computer.</p></div><a class="btn vb" href="https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=155375&amp;source=jetboxmail-guide" target="_blank" rel="sponsored noopener">Protect my connection with NordVPN</a><small>Affiliate link, no extra cost for you.</small></aside>{rest}
{JCTA}
<div class="rel"><h2>Read next</h2><ul>{rel}</ul></div>
</article></main>""", art=True))
# accueil anglais : derniers guides
_jh = open(os.path.join(ROOT, "jet/index.html")).read()
_jh = _jh.replace("</main><footer>", f'<section class="c"><h2>Disposable email guides</h2><div class="posts home">{"".join(jcard(a) for a in garts[:3])}</div><p class="more"><a class="btn ghost" href="/guides/">See all guides</a></p></section></main><footer>', 1)
w("jet/index.html", _jh)
w("jet/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {JET}/sitemap.xml\n")
w("jet/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{JET}/</loc><priority>1.0</priority></url><url><loc>{JET}/guides/</loc><priority>0.8</priority></url>' + "".join(f'<url><loc>{JET}/guides/{a["slug"]}/</loc><lastmod>{a.get("updated", a["date"])}</lastmod><priority>0.7</priority></url>' for a in garts) + f'<url><loc>{JET}/legal.html</loc><priority>0.2</priority></url></urlset>\n')
w("jet/site.webmanifest", json.dumps({"id": "/", "name": "Jetbox Mail", "short_name": "Jetbox Mail", "description": "Free disposable email address. Get verification codes without giving your real email.", "lang": "en", "start_url": "/?source=pwa", "scope": "/", "display": "standalone", "orientation": "portrait", "theme_color": "#16213b", "background_color": "#1d3c94", "categories": ["utilities", "productivity"], "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}, {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, ensure_ascii=False))
import shutil
for f in ["favicon.ico", "favicon.svg", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "icon-maskable-512.png", "sw.js"]:
    shutil.copy(f, "jet/" + f)
# l'ancienne page anglaise renvoie vers jetboxmail.com
REDIR = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0;url={u}"><title>Jetbox Mail</title><script>location.replace("{u}"+location.search)</script></head><body><a href="{u}">jetboxmail.com</a></body></html>'
w("en/index.html", EN_HOME)  # 30 nov 2026 : jetboxmail.com redirige ici, la page anglaise revit sur adresse-temporaire.fr/en/
# lien court vers l'offre partenaire (messages de bienvenue, bot) : adresse-temporaire.fr/vpn et jetboxmail.com/vpn
VPN_AFF = "https://go.nordvpn.net/aff_c?offer_id=15&aff_id=155375&source=adresse-temporaire-bienvenue"
_vpn = '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta http-equiv="refresh" content="0;url=' + VPN_AFF.replace("&", "&amp;") + '"><title>NordVPN</title><script>location.replace("' + VPN_AFF + '")</script></head><body><a href="' + VPN_AFF.replace("&", "&amp;") + '" rel="sponsored">NordVPN</a></body></html>'
w("vpn/index.html", _vpn); w("jet/vpn/index.html", _vpn)
w("en/legal.html", legal(T["en"], LEGAL_EN, "/en/legal.html", "Legal notice and privacy | Adresse-Temporaire.fr").replace("Mon compte", "My account"))
w("CNAME", DOMAIN + "\n")
w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
w(".nojekyll", "")
w("site.webmanifest", json.dumps({"id": "/", "name": "Adresse-Temporaire.fr", "short_name": "Adresse temp", "description": "Adresse mail jetable gratuite. Recevez vos codes sans donner votre vraie adresse.", "lang": "fr", "start_url": "/?source=pwa", "scope": "/", "display": "standalone", "orientation": "portrait", "theme_color": "#16213b", "background_color": "#1d3c94", "categories": ["utilities", "productivity"], "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}, {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, ensure_ascii=False))
# ---------------- BLOG ----------------
import datetime
def fdate(d):
    y,m,dd = map(int, d.split("-")); return f"{dd} {MOIS[m-1]} {y}"
def bhead(title, desc, canon, schema):
    t = T["fr"]
    return head(t, title, desc, canon, canon, canon, ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in schema)).replace('<link rel="canonical"', '<link rel="alternate" type="application/rss+xml" title="Guides du mail jetable" href="/blog/rss.xml"><link rel="canonical"')
def btop():
    return '<div class="wrap"><header class="top"><a class="brand" href="/">adresse<span>-</span>temporaire.fr</a><nav class="nav"><a href="/blog/">Guides</a><a class="acct" href="/?compte=1" style="text-decoration:none">Mon compte</a></nav></header>'
def bfoot():
    return foot(T["fr"]) + "</body></html>"

arts = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
_cl = [card(a) for a in arts]
# 2 déc 2026 (Jeremy) : pub aussi sur la page des guides et entre les guides (après la 6e carte, sur toute la largeur)
if len(_cl) > 6: _cl.insert(6, '<div style="grid-column:1/-1">' + AD300 + '</div>')
cards = "".join(_cl)
bl_schema = [{"@context": "https://schema.org", "@type": "Blog", "name": "Guides du mail jetable", "url": SITE + "/blog/", "inLanguage": "fr", "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f'{SITE}/blog/{a["slug"]}/', "datePublished": a["date"]} for a in arts]},
             {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/blog/"}]}]
w("blog/index.html", bhead("Guides du mail jetable et de l'adresse mail temporaire", "Nos guides pour bien utiliser un mail jetable : créer une adresse mail temporaire, éviter les spams, alias Gmail, sécurité et réponses aux questions fréquentes.", SITE + "/blog/", bl_schema) + btop() + f"""<main><div class="bh"><p class="kick">Le blog d'adresse-temporaire.fr</p><h1>Guides du mail jetable</h1><p class="lead">Comment protéger votre vraie boîte mail, quand utiliser une adresse temporaire, et les réponses aux questions qu'on nous pose le plus.</p></div>
{ADCSS}{AD468}
<div class="posts">{cards}</div>{CTA}</main>""" + bfoot())

for a in arts:
    url = f'{SITE}/blog/{a["slug"]}/'
    others = [o for o in arts if o["slug"] != a["slug"]][:4]
    rel = "".join(f'<li><a href="/blog/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in others)
    sch = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"], "datePublished": a["date"], "dateModified": a["date"], "inLanguage": "fr", "mainEntityOfPage": url, "image": SITE + "/og.png", "author": {"@type": "Organization", "name": "Adresse-Temporaire.fr", "url": SITE + "/"}, "publisher": {"@type": "Organization", "name": "Adresse-Temporaire.fr", "url": SITE + "/"}},
           {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/blog/"}, {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}]
    body = a["body"].strip()
    first, rest = body.split("</p>", 1)
    html = bhead(a["title"] if len(a["title"]) > 42 else a["title"] + " | Adresse-Temporaire.fr", a["desc"], url, sch).replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">') + btop() + f"""<main><article class="art">
<p class="crumb"><a href="/">Accueil</a> / <a href="/blog/">Guides</a> / {esc(a["cat"])}</p>
<h1>{esc(a["title"])}</h1><p class="meta">Publié le {fdate(a["date"])}, {rtime(body)} min de lecture</p>
{ADCSS}{AD468}
{first.replace('<p>', '<p class="lead">', 1)}</p><aside class="vpnb"><div><span class="sp">Partenaire recommandé</span><b>Votre adresse est cachée. Et votre connexion ?</b><p>Sur un Wi-Fi public, à l'hôtel ou au café, n'importe qui peut espionner ce que vous faites. NordVPN chiffre tout votre trafic et masque votre adresse IP, sur téléphone comme sur ordinateur.</p></div><a class="btn vb" href="https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=155375&amp;source=adresse-temporaire-guide" target="_blank" rel="sponsored noopener">Protéger ma connexion avec NordVPN</a><small>Lien affilié, sans surcoût pour vous.</small></aside>{rest}
{AD300}
{CTA}
<aside class="vpn"><span class="sp">Partenaire</span><b>Protégez aussi votre connexion</b><p>Le mail jetable protège votre adresse. Sur un Wi-Fi public ou pour masquer votre adresse IP, un VPN chiffre tout votre trafic. Nous recommandons NordVPN.</p><a class="btn ghost" href="https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=155375&amp;source=adresse-temporaire" target="_blank" rel="sponsored noopener">Découvrir NordVPN</a><small>Lien affilié : nous touchons une commission si vous vous abonnez, sans surcoût pour vous.</small></aside>
<div class="rel"><h2>À lire aussi</h2><ul>{rel}</ul></div>
</article></main>""" + bfoot()
    w(f'blog/{a["slug"]}/index.html', html)

# RSS
items = "".join(f'<item><title>{esc(a["title"])}</title><link>{SITE}/blog/{a["slug"]}/</link><guid>{SITE}/blog/{a["slug"]}/</guid><pubDate>{datetime.datetime.strptime(a["date"],"%Y-%m-%d").strftime("%a, %d %b %Y 08:00:00 +0000")}</pubDate><description>{esc(a["desc"])}</description></item>' for a in arts)
w("blog/rss.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Guides du mail jetable</title><link>{SITE}/blog/</link><description>Guides pour utiliser une adresse mail temporaire</description><language>fr</language>{items}</channel></rss>')

# sitemap complet
today = datetime.date.today().isoformat()
urls = [(SITE + "/", today, "1.0"), (SITE + "/en/", today, "0.8"), (SITE + "/blog/", today, "0.8")] + [(f'{SITE}/blog/{a["slug"]}/', a["date"], "0.7") for a in arts] + [(SITE + "/mentions-legales.html", today, "0.2"), (SITE + "/confidentialite.html", today, "0.3"), (SITE + "/annoncer.html", today, "0.3")]
w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>\n" for u, d, pr in urls) + "</urlset>\n")
w("404.html", head(T["fr"], "Page introuvable | Adresse-Temporaire.fr", "Page introuvable", SITE + "/", "", "", '<meta name="robots" content="noindex">') + btop() + '<main><h1>Cette page n\'existe pas.</h1><p class="lead">Elle a peut-être été déplacée. Votre adresse mail jetable vous attend sur la page d\'accueil.</p><p><a class="btn" style="display:inline-block;text-decoration:none" href="/">Aller à l\'accueil</a></p></main>' + bfoot())
print("blog ok", len(arts))
print("ok")
# vérification Google Search Console de jetboxmail.com sur toutes les pages anglaises
for _d, _s, _fs in os.walk(os.path.join(ROOT, "jet")):
    for _f in _fs:
        if _f.endswith(".html"):
            _p = os.path.join(_d, _f); _h = open(_p).read()
            _h = _h.replace('<meta name="google-site-verification" content="zOVKFpJBh1jvzMQHPHjjrzCtxGgENVeCLLiVSmmgdzg">', '<meta name="google-site-verification" content="YRyT8TIFGofnyG1bvcECIIZoKJFyJ_LC3cA9w4c7yek">')
            open(_p, "w").write(_h)

# 30 nov 2026 (Jeremy) : JetboxMail fermé comme site, jetboxmail.com redirige vers adresse-temporaire.fr/en/
# (le domaine mail @jetboxmail.com continue de fonctionner, même boîte)
# 2 déc 2026 (22h44, Jeremy) : jetboxmail.com ROUVERT en version anglaise minimale (accueil + guides, 1 guide anglais par semaine) : la redirection ci-dessous est désactivée.
if False:
    _JR = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0;url={u}"><title>Adresse-Temporaire.fr</title><script>location.replace("{u}"+location.search)</script></head><body><a href="{u}">adresse-temporaire.fr</a></body></html>'
    for _d, _s, _fs in os.walk(os.path.join(ROOT, "jet")):
        if os.sep + "vpn" in _d: continue
        for _f in _fs:
            if _f.endswith(".html"):
                _u = SITE + "/en/legal.html" if _f == "legal.html" else SITE + "/en/"
                open(os.path.join(_d, _f), "w").write(_JR.replace("{u}", _u))
    w("jet/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"></urlset>\n')

# 30 nov 2026 (Jeremy) : plus d'offre payante (0 vente). Tout reste gratuit, le code Premium reste en place mais n'est plus proposé.
import re as _re2
for _f in ["index.html", "en/index.html"]:
    _p = os.path.join(ROOT, _f); _h = open(_p).read()
    _h = _re2.sub(r'\n <div class="hi"><h3>Premium</h3>.*?</div>\n', "\n", _h, count=1, flags=_re2.S)
    _h = _h.replace("<h2>Gratuit ou Premium</h2>", "<h2>Sans compte ou avec un compte gratuit</h2>").replace("<h2>Free or Premium</h2>", "<h2>With or without a free account</h2>")
    _h = _re2.sub(r', \{"@type": "Offer", "price": "2.99", "priceCurrency": "[A-Z]+", "name": "Premium"\}', "", _h)
    _h = _h.replace(" Le Premium, à 2,99 € par mois, en permet jusqu'à 100, garde les messages 30 jours et transfère vos messages vers votre vraie boîte.", "")
    _h = _h.replace(", 30 jours en Premium.", ".").replace(", 30 days with Premium.", ".")
    _h = _re2.sub(r'<a class="btn prem" id="gopro"[^>]*>[^<]*</a>(<p class="sm" id="gonote"[^>]*>[^<]*</p>)?', '<a id="gopro" href="#" hidden></a>', _h)
    _h = _h.replace('g.style.display=acct.premium?"none":"block";if($("gonote"))$("gonote").style.display=acct.premium?"none":"block";', 'g.style.display="none";')
    _h = _h.replace(" Passez Premium pour en avoir jusqu'à 100.", "").replace(" Go Premium for up to 100.", "")
    assert "2,99" not in _h and "2.99" not in _h, _f
    open(_p, "w").write(_h)

for _f, _a in [("mentions-legales.html", "Le paiement du Premium est géré par Gumroad (Gumroad, Inc., États-Unis), qui nous transmet uniquement l'e-mail d'achat et le statut de l'abonnement. "), ("en/legal.html", "Premium payment is handled by Gumroad (Gumroad, Inc., USA), which only sends us the purchase email and the subscription status. ")]:
    _p = os.path.join(ROOT, _f); _h = open(_p).read(); assert _a in _h, _f; open(_p, "w").write(_h.replace(_a, ""))

# 30 nov 2026 (Jeremy) : pub NordVPN beaucoup plus discrète, plus de grand encart sur l'accueil
for _f in ["index.html", "en/index.html"]:
    _p = os.path.join(ROOT, _f); _h = open(_p).read()
    _h2 = _re2.sub(r'<aside class="vpnb">.*?</aside>', "", _h, count=1, flags=_re2.S)
    assert _h2 != _h, _f
    open(_p, "w").write(_h2)

# 30 nov 2026 (Jeremy) : accueil trop long, trop d'infos compte / pas compte
_PLI = '<style>details.pli>summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:12px}details.pli>summary::-webkit-details-marker{display:none}details.pli>summary h2{margin:0}details.pli>summary::after{content:"+";font-size:24px;line-height:1;color:var(--ink2)}details.pli[open]>summary::after{content:"\2212"}details.pli>summary+*{margin-top:14px}ul.gl{margin:0;padding-left:18px}ul.gl li{margin:6px 0}</style>'
for _f, _titres in [("index.html", ["Comment ça marche", "Pourquoi utiliser une adresse mail jetable ?"]), ("en/index.html", ["How it works", "Why use a temporary email address?"])]:
    _p = os.path.join(ROOT, _f); _h = open(_p).read()
    _h = _re2.sub(r'<section class="c" id="offres">.*?</section>\n?', "", _h, count=1, flags=_re2.S)
    _h = _h.replace(" Déjà inscrit ici ? Reliez votre compte depuis « Mon compte ».", "").replace(" Already have an account here? Link it from “My account”.", "")
    for _t in _titres:
        _m = _re2.search(r'<section class="c"><h2>' + _re2.escape(_t) + r'</h2>(.*?)</section>', _h, _re2.S)
        assert _m, (_f, _t)
        _h = _h.replace(_m.group(0), '<section class="c"><details class="pli"><summary><h2>' + _t + '</h2></summary><div>' + _m.group(1) + '</div></details></section>', 1)
    _m = _re2.search(r'<div class="posts home">(.*?)</div><p class="more">', _h, _re2.S)
    if _m:
        _liens = _re2.findall(r'<h3 class="pt"><a href="([^"]+)">([^<]+)</a></h3>', _m.group(1))
        _h = _h.replace(_m.group(0), '<ul class="gl">' + "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in _liens) + '</ul><p class="more">', 1)
    assert 'id="offres"' not in _h, _f
    _h = _h.replace("</head>", _PLI + "</head>", 1)
    open(_p, "w").write(_h)

# 29 nov 2026 (Jeremy) : mesure d'audience anonyme (t.js) sur toutes les pages, adresse-temporaire.fr et jetboxmail.com
shutil.copy(os.path.join(ROOT, "t.js"), os.path.join(ROOT, "jet", "t.js"))
for _d, _s, _fs in os.walk(ROOT):
    if "/.git" in _d: continue
    for _f in _fs:
        if _f.endswith(".html"):
            _p = os.path.join(_d, _f); _h = open(_p).read()
            if 'http-equiv="refresh"' in _h or 'src="/t.js"' in _h or "</head>" not in _h: continue
            open(_p, "w").write(_h.replace("</head>", '<script defer src="/t.js"></script></head>', 1))

# 2 déc 2026 (Jeremy) : retour d'une offre payante, « Pro » à 1 € pour 1 an, paiement unique sans renouvellement (Gumroad pawfws).
# Page française uniquement ; la page anglaise reste gratuite.
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
_rep = [
    ('GUM="https://jeremstyke.gumroad.com/l/anvfvt"', 'GUM="https://jeremstyke.gumroad.com/l/pawfws"'),
    ('<a id="gopro" href="#" hidden></a>', '<a class="btn prem" id="gopro" href="#" target="_blank" rel="noopener">Passer Pro : 1 € TTC pour 1 an</a><p class="sm" id="gonote" style="margin:6px 0 0;color:#4a5672">Paiement unique par Gumroad, sans abonnement ni renouvellement. Prix TTC : Gumroad affiche le prix hors TVA et ajoute la TVA au paiement. 100 adresses privées, messages gardés 30 jours, transfert vers votre vraie boîte.</p>'),
    ('g.style.display="none";', 'g.style.display=acct.premium?"none":"block";if($("gonote"))$("gonote").style.display=acct.premium?"none":"block";'),
    ('Mon compte Premium', 'Mon compte Pro'),
    ('?"Premium"', '?"Pro"'),
    (' Abonnement Premium : pensez aussi à l\'annuler sur Gumroad.', ''),
    ('"Le compte gratuit permet 1 adresse."', '"Le compte gratuit permet 1 adresse. Passez Pro (1 € TTC pour 1 an) pour en avoir jusqu\'à 100."'),
    ('<aside class="tgx"><div><b>Aussi sur Telegram</b>', '<aside class="tgx pro1"><div><b>Pro : 1 € TTC pour 1 an</b><p>100 adresses privées, messages gardés 30 jours et transférés vers votre vraie boîte. Paiement unique, sans abonnement ni renouvellement.</p></div><button class="btn" type="button" data-acct>Passer Pro</button></aside>\n<aside class="tgx"><div><b>Aussi sur Telegram</b>'),
    ("Le compte gratuit ajoute une adresse réservée et privée.", "Le compte gratuit ajoute une adresse réservée et privée. Le Pro, à 1 € TTC pour 1 an sans renouvellement, en permet jusqu'à 100, garde les messages 30 jours et les transfère vers votre vraie boîte."),
    ('{"@type": "Offer", "price": "0", "priceCurrency": "EUR", "name": "Gratuit"}', '{"@type": "Offer", "price": "0", "priceCurrency": "EUR", "name": "Gratuit"}, {"@type": "Offer", "price": "1", "priceCurrency": "EUR", "name": "Pro 1 an"}'),
]
for _a, _b in _rep:
    _n = _h.count(_a); assert _n >= 1, _a
    _h = _h.replace(_a, _b)
open(_p, "w").write(_h)
_p = os.path.join(ROOT, "mentions-legales.html"); _h = open(_p).read()
_a = "Pour supprimer votre compte"; assert _a in _h
_h = _h.replace(_a, "Le paiement du Pro est géré par Gumroad (Gumroad, Inc., États-Unis), qui nous transmet uniquement l'e-mail d'achat ; c'est un paiement unique, sans abonnement ni renouvellement. " + _a, 1)
open(_p, "w").write(_h)

# 2 déc 2026 (Jeremy) : mail de bienvenue immédiat dans chaque nouvelle boîte (la page française envoie l'adresse à /new)
# et pas de pub pour les comptes Pro : les encarts partenaires (NordVPN, futures pubs .pub) sont masqués quand le compte est Pro.
_PRO_HEAD = '<script>try{if(localStorage.getItem("at_pro")==="1")document.documentElement.classList.add("pro")}catch(e){}</script><style>html.pro aside.vpn,html.pro aside.vpnb,html.pro .pub,html.pro aside.pro1{display:none!important}</style>'
for _d, _s, _fs in os.walk(ROOT):
    if "/.git" in _d or os.sep + "jet" in _d: continue
    for _f in _fs:
        if not _f.endswith(".html"): continue
        _p = os.path.join(_d, _f); _h = open(_p).read()
        if 'http-equiv="refresh"' in _h or "</head>" not in _h or 'localStorage.getItem("at_pro")' in _h: continue
        _h = _h.replace("</head>", _PRO_HEAD + "</head>", 1)
        if _f == "index.html" and _d in (ROOT, os.path.join(ROOT, "en")):
            _a = 'function ping(){try{fetch(API+"/new",{method:"POST"})}catch(e){}}'
            assert _a in _h, _p
            if _d == ROOT: _h = _h.replace(_a, 'function ping(){try{fetch(API+"/new?a="+encodeURIComponent(me),{method:"POST"})}catch(e){}}')
            _a = "function setAcct(a){"
            assert _a in _h, _p
            _h = _h.replace(_a, _a + 'try{localStorage.setItem("at_pro",a&&a.premium?"1":"0")}catch(e){}document.documentElement.classList.toggle("pro",!!(a&&a.premium));', 1)
        open(_p, "w").write(_h)

# 2 déc 2026 : lien vers la page de confidentialité dans le pied de page
for _d, _s, _fs in os.walk(ROOT):
    if "/.git" in _d or os.sep + "jet" in _d: continue
    for _f in _fs:
        if _f.endswith(".html"):
            _p = os.path.join(_d, _f); _h = open(_p).read()
            _a = '<a href="/mentions-legales.html">Mentions légales et confidentialité</a>'
            if _a in _h: open(_p, "w").write(_h.replace(_a, '<a href="/mentions-legales.html">Mentions légales</a> <a href="/confidentialite.html">Confidentialité</a>'))

# 2 déc 2026 : pas d'encart publicitaire sur les pages légales, de vente et de validation
import re as _re3
for _f in ["annoncer.html", "annonce-valider.html", "mentions-legales.html", "confidentialite.html"]:
    _p = os.path.join(ROOT, _f); _h = open(_p).read()
    _h = _re3.sub(r'<div class="pub pub(468|300)" data-pub="\1">.*?</a></div>', "", _h)
    open(_p, "w").write(_h)

# 2 déc 2026 (Jeremy) : accueil refait, plus simple et plus beau, inspiré de la simplicité de Yopmail (une colonne centrée,
# un grand champ avec l'adresse, la boîte juste dessous) mais avec le style du site, sans reprendre le look de Yopmail.
_HOME_CSS = """<style>
main.home{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 10px;max-width:720px;margin:0 auto}
.wrap:has(>main.home){max-width:780px}
main.home>*{grid-column:1/-1!important;grid-row:auto!important}
main.home>h1{text-align:center;max-width:none;width:100%;font-size:clamp(30px,5vw,44px);margin:18px auto 8px;letter-spacing:-.5px}
main.home>.lead{text-align:center;max-width:540px;margin:0 auto 18px;font-size:16px;color:#4a5672}
main.home>.env{margin:0;border-radius:14px;box-shadow:0 10px 30px rgba(22,33,59,.08)}
main.home .addr{padding:22px 22px 16px}
main.home .addr .row{gap:10px}
main.home #addr{font-size:clamp(17px,2.6vw,24px);padding:14px 16px;border-radius:10px;text-align:center}
main.home #copy{font-size:17px;padding:0 26px;border-radius:10px}
main.home .tools{justify-content:center;gap:6px 18px;margin-top:12px}
main.home .doms{justify-content:center;text-align:center}main.home .doms small{width:100%;text-align:center}
main.home .keep,main.home #keep{text-align:center}
/* encarts appli, favoris, Pro, Telegram : de simples boutons discrets sur une ligne */
main.home>aside.tgx{grid-column:auto!important;display:block;background:none;border:0;padding:0;margin:14px 0 0!important;text-align:center}
main.home>aside.tgx{display:flex!important;flex-direction:column-reverse;align-items:stretch;gap:6px}main.home>aside.tgx>div>b,main.home>aside.tgx>div>p:not(.sm){display:none}main.home>aside.tgx p.sm{margin:0;font-size:13px;color:#4a5672;text-align:center}main.home>aside.tgx p.sm:empty{display:none}
main.home>aside.tgx .btn{display:flex;align-items:center;justify-content:center;width:100%;min-height:42px;padding:8px 10px;margin:0;font-size:14px;font-weight:600;border-radius:10px;background:#fff;color:#16213b;border:1px solid #dde2ec;box-shadow:none}
main.home>aside.tgx .btn:hover{border-color:#2852b8;color:#2852b8}
main.home>section.c{margin:40px auto 0;width:100%}main.home details.pli{width:100%}
main.home>section.c h2{font-size:24px}
main.home ul.gl{list-style:none;padding:0}
main.home ul.gl li{margin:0;border-bottom:1px solid #dde2ec}
main.home ul.gl li a{display:block;padding:12px 0;text-decoration:none;color:#16213b;font-weight:500}
main.home ul.gl li a:hover{color:#2852b8}
main.home>.pub{margin:14px auto}
@media(max-width:640px){main.home{grid-template-columns:repeat(2,minmax(0,1fr))}main.home .addr{padding:16px 14px 12px}main.home .addr .row{flex-direction:column;align-items:stretch}main.home #addr{flex:none;width:100%;font-size:17px}main.home #copy{min-height:48px;width:100%}main.home>.lead{font-size:15px;padding:0 6px}main.home>section.c h2{font-size:21px}}
</style>"""
for _f in ["index.html", "en/index.html"]:
    _p = os.path.join(ROOT, _f); _h = open(_p).read()
    if "accueil refait" not in _h:
        _h = _h.replace("</head>", "<!-- accueil refait 2 déc -->" + _HOME_CSS + "</head>", 1)
        _h = _h.replace(">Passer Pro</button>", ">Pro à 1 € TTC par an</button>").replace(">Ouvrir le bot Telegram</a>", ">Bot Telegram</a>").replace(">Installer l'appli</button>", ">📲 Installer l'appli</button>")
        # 2 déc 2026 (Jeremy : « pas assez haut ») : 468x60 juste sous le titre, au-dessus de l'outil ; 300x250 juste sous l'outil
        _m = _re3.search(r'<div class="pub pub468" data-pub="468">.*?</a></div>\n?', _h)
        if _m:
            _blk = _m.group(0); _h = _h.replace(_blk, "", 1)
            _j = _h.find('<div class="env">')
            if _j > 0: _h = _h[:_j] + _blk + _h[_j:]
        open(_p, "w").write(_h)

# 2 déc 2026 (Jeremy : « page d'accueil beaucoup trop longue ») : accueil court. On garde l'outil, les emplacements,
# les boutons, 4 guides et la FAQ repliée en un seul bloc ; « Comment ça marche », « Pourquoi » et l'encart VPN du bas disparaissent.
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
if "accueil court" not in _h:
    _h = _h.replace("<!-- accueil refait 2 déc -->", "<!-- accueil refait 2 déc --><!-- accueil court -->", 1)
    _h = _h.replace("Gardez votre vraie boîte loin des spams. Utilisez cette adresse pour vous inscrire, recevez ici le code, le lien de validation, les images et les pièces jointes, puis oubliez-la.", "Copiez l'adresse, collez-la où on vous la demande : les messages arrivent ici.", 1)
    for _t in ["Comment ça marche", "Pourquoi utiliser une adresse mail jetable ?"]:
        _h = _re3.sub(r'<section class="c"><details class="pli"><summary><h2>' + _re3.escape(_t) + r'</h2></summary>.*?</details></section>\n?', "", _h, count=1, flags=_re3.S)
    _h = _re3.sub(r'<section class="c"><aside class="vpn">.*?</aside></section>\n?', "", _h, count=1, flags=_re3.S)
    _m = _re3.search(r'<section class="c"><h2>Questions fréquentes</h2>(.*?)</section>', _h, _re3.S)
    if _m:
        _h = _h.replace(_m.group(0), '<section class="c"><details class="pli"><summary><h2>Questions fréquentes</h2></summary><div>' + _m.group(1) + '</div></details></section>', 1)
    open(_p, "w").write(_h)

# un seul 300x250 sur l'accueil (le second, en bas de page, est retiré)
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
_ms = list(_re3.finditer(r'<div class="pub pub300" data-pub="300">.*?</a></div>\n?', _h))
for _m in reversed(_ms[1:]): _h = _h[:_m.start()] + _h[_m.end():]
open(_p, "w").write(_h)

# 2 déc 2026 (Jeremy : « les mêmes fonctions que Yopmail », « copie un peu la page sans trop ») :
# en haut de l'outil, un grand champ « tapez un nom, ouvrez la boîte » toujours visible ; boutons Actualiser et Tout supprimer.
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
if "facon-yopmail" not in _h:
    _m = _re3.search(r'  <form id="pickform">.*?</form>\n', _h, _re3.S)
    assert _m, "pickform"
    _form = _m.group(0); _h = _h.replace(_form, "", 1)
    _form = _form.replace(">Utiliser</button>", ">Ouvrir la boîte</button>").replace('placeholder="nom-de-votre-choix"', 'placeholder="tapez un nom"')
    _a = '<div class="addr"><label for="addr" id="addrl">'
    assert _a in _h
    _h = _h.replace(_a, '<div class="addr"><!-- facon-yopmail --><p class="ouvre">Ouvrir n\'importe quelle boîte : tapez un nom</p>\n' + _form + '<label for="addr" id="addrl">', 1)
    _h = _h.replace('<span class="live"><i></i>', '<span class="boxa"><button class="link" id="refresh" type="button">Actualiser</button><button class="link" id="delall" type="button">Tout supprimer</button></span><span class="live"><i></i>', 1)
    _a = '$("choose").onclick=function(){'
    assert _a in _h
    _h = _h.replace(_a, '$("refresh").onclick=function(){load()};$("delall").onclick=function(){if(!last.length||!confirm("Supprimer tous les messages de cette boîte ?"))return;var ids=last.map(function(m){return m.id});Promise.all(ids.map(function(id){return api("/del?a="+encodeURIComponent(me)+"&id="+id,{method:"POST"})})).then(function(){last=[];closeView();render([])})};' + _a, 1)
    _h = _h.replace("function setAddr(v){me=v;", 'function setAddr(v){me=v;try{$("pickin").value=v}catch(e){}', 1)
    _k = _h.rfind("</body>"); _h = _h[:_k] + '<script>try{var _pi=document.getElementById("pickin"),_v=localStorage.getItem("at_addr");if(_pi&&_v&&!_pi.value)_pi.value=_v.replace(/"/g,"")}catch(e){}</script>' + _h[_k:]
    _h = _h.replace("</head>", """<style>
main.home .ouvre{margin:0 0 8px;font-weight:600;text-align:center;color:#16213b}
main.home #pick{display:flex!important;flex-wrap:nowrap;margin:0 0 18px;gap:0;border:2px solid #2852b8;border-radius:12px;overflow:hidden;background:#fff}
main.home #pick input{flex:1;min-width:0;width:auto;border:0;border-radius:0;padding:14px 12px;font-size:17px;outline:none}
main.home #pick .dom{padding:0 10px;font-size:14px;align-self:center;white-space:nowrap}
main.home #pick button{border:0;border-radius:0;background:#2852b8;color:#fff;padding:0 18px;font-weight:600;white-space:nowrap;align-self:stretch;margin:0;min-height:48px}
main.home #pickerr{position:absolute}
main.home #choose{display:none}
main.home .boxa{display:flex;gap:14px;font-size:13px;font-weight:500}
main.home .boxh{gap:10px;flex-wrap:wrap}
@media(max-width:640px){main.home #pick{flex-wrap:wrap}main.home #pick input{flex:1 1 100%;border-bottom:1px solid #dde2ec}main.home #pick .dom{padding:10px}main.home #pick button{flex:1;padding:12px}}
</style></head>""", 1)
    open(_p, "w").write(_h)

# 2 déc 2026 (Jeremy, inspiré de la liste « outils » de Yopmail) : une liste d'outils en cartes (icône, titre, phrase, flèche)
# à la place des 4 petits boutons. Chaque carte lance la fonction ou mène à la bonne page.
def _ico(d):
    return '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'
_OUTILS = [
 ("o-alias", "button", _ico('<circle cx="12" cy="12" r="4"/><path d="M16 12v1.5a2.5 2.5 0 0 0 5 0V12a9 9 0 1 0-3.5 7.1"/>'), "Alias anonyme", "Une 2e adresse qui cache le nom de la boîte."),
 ("o-prive", "button", _ico('<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'), "Adresse privée", "Vous seul lisez vos messages. Gratuit."),
 ("o-alerte", "button", _ico('<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>'), "Alertes", "Prévenu dès qu'un e-mail arrive."),
 ("o-tg", "a", _ico('<path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/><path d="M9 13l8-6"/>'), "Telegram", "Vos codes directement dans Telegram."),
 ("o-app", "button", _ico('<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>'), "Appli", "Sur votre téléphone, sans store."),
 ("o-fav", "button", _ico('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/>'), "Favoris", "Retrouvez le site en un clic."),
 ("o-pro", "button", _ico('<path d="M4 8l4 4 4-7 4 7 4-4-2 11H6z"/>'), "Pro à 1 € TTC", "1 an, sans pub, messages gardés 30 jours."),
]
_FLECHE = '<span class="o-fl" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h13M13 6l6 6-6 6"/></svg></span>'
def _carte(i, tag, ico, t, d):
    attrs = {"o-tg": ' href="https://t.me/JetboxMailBot?start=src_outils" target="_blank" rel="noopener"', "o-pub": ' href="/annoncer.html?src=outils"'}.get(i, ' type="button"')
    return f'<{tag} class="outil" id="{i}"{attrs}><span class="o-ic">{ico}</span><span class="o-tx"><b>{t}</b><span id="{i}-d">{d}</span></span>{_FLECHE}</{tag}>'
_SECTION = '<section class="outils" aria-labelledby="outils-t"><h2 id="outils-t">Les outils</h2><div class="o-grid">' + "".join(_carte(*o) for o in _OUTILS) + '</div></section>\n'
_OCSS = """<style>
main.home>aside.tgx{display:none!important}
main.home>.outils{margin:30px 0 0}
main.home>.outils h2{font-size:20px;margin:0 0 12px;padding-left:12px;border-left:4px solid #c8323a}
.o-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.outil{display:flex;align-items:center;gap:12px;text-align:left;width:100%;padding:12px 14px;background:#fff;border:1px solid #dde2ec;border-radius:14px;color:#16213b;text-decoration:none;font:inherit;cursor:pointer;transition:border-color .15s,box-shadow .15s}
.outil:hover,.outil:focus-visible{border-color:#2852b8;box-shadow:0 6px 18px rgba(40,82,184,.10)}
.o-ic{flex:none;display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:#eef2fa;color:#2852b8}
#o-pro .o-ic{background:#fff4e0;color:#b7791f}#o-pub .o-ic{background:#fdecec;color:#c8323a}
.o-tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
.o-tx b{font-size:15px}.o-tx span{font-size:13px;color:#4a5672;line-height:1.4}
.o-fl{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#f3f5fa;color:#2852b8}
@media(max-width:640px){.o-grid{grid-template-columns:1fr}}
html.pro #o-pro,html.pro #o-pub{display:none}
</style>"""
_OJS = r"""<script>
(function(){var $=function(i){return document.getElementById(i)||{}};
function clic(i){var b=$(i);if(b)b.click()}
function dit(i,src){var s=$(src);if(s&&s.textContent)$(i+"-d").textContent=s.textContent}
$("o-new").onclick=function(){clic("new");window.scrollTo({top:$("addr").getBoundingClientRect().top+scrollY-120,behavior:"smooth"})};
$("o-pick").onclick=function(){var p=$("pickin");window.scrollTo({top:p.getBoundingClientRect().top+scrollY-140,behavior:"smooth"});setTimeout(function(){p.focus();p.select()},350)};
$("o-dom").onclick=function(){var b=document.querySelector('#doms button[aria-pressed="false"]');if(b)b.click();window.scrollTo({top:$("addr").getBoundingClientRect().top+scrollY-120,behavior:"smooth"})};
var _acct=function(){var b=document.querySelector("[data-acct]");if(b)b.click();else location.search="?compte=1"};$("o-prive").onclick=_acct;$("o-pro").onclick=_acct;

$("o-alerte").onclick=function(){var b=$("push");if(b&&!b.hidden){b.click();$("o-alerte-d").textContent="Alertes activées ou en cours d'activation : acceptez la demande du navigateur."}else $("o-alerte-d").textContent="Votre navigateur ne permet pas les alertes ici. Sur iPhone, installez d'abord le site comme une appli."};
$("o-app").onclick=function(){clic("appbtn");setTimeout(function(){dit("o-app","appmsg")},50)};
$("o-fav").onclick=function(){clic("favbtn");setTimeout(function(){dit("o-fav","favmsg")},50)};
})();
</script>"""
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
if 'class="outils"' not in _h:
    _j = _h.find('<aside class="tgx'); assert _j > 0
    _h = _h[:_j] + _SECTION + _h[_j:]
    _h = _h.replace("</head>", _OCSS + "</head>", 1)
    _k = _h.rfind("</body>"); _h = _h[:_k] + _OJS + _h[_k:]
    open(_p, "w").write(_h)

# 2 déc 2026 (21h23, Jeremy : « ça j'aime pas trop ») : haut de page en un seul bloc simple.
# Le champ « nom@domaine » EST l'adresse ; en dessous Copier, Nouvelle, alerte ; domaines en petit sélecteur.
_SIMPLE_CSS = """<style>
.addr .ouvre,#addrl,.addr>.row #addr,#doms small,#doms>span{display:none!important}
.addr>.row{display:contents}
#pickform{margin:0 0 12px}
#pick{display:flex!important;justify-content:center;align-items:center;flex-wrap:nowrap;gap:0;padding:0 12px!important;border:2px solid #2852b8;border-radius:14px;background:#fff;overflow:hidden}
#pick #pickin{flex:0 1 auto!important;max-width:65%;min-width:2ch;border:0!important;outline:0;background:transparent;font-family:inherit!important;font-weight:600;font-size:19px!important;padding:16px 0 16px 0!important;text-align:right;color:#16213b;margin:0!important;box-shadow:none!important;border-radius:0!important}
#pick #pickdom{flex:0 1 auto!important;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-family:inherit!important;font-weight:600;font-size:19px!important;color:#7a849b;padding:16px 0!important;border:0!important;background:none!important}
#pick .btn{display:none!important;flex:none!important;margin:0 0 0 8px!important;border-radius:0!important;align-self:stretch;padding:0 16px!important;font-size:16px;background:#2852b8!important;color:#fff!important;border:0!important}
#pick{flex-wrap:nowrap!important;position:relative}#pickform{position:relative}#pickerr{position:absolute!important;left:0;top:100%;padding:4px 2px}#pickerr:empty{display:none!important}
.addr .tools{display:flex!important;gap:8px;justify-content:center;flex-wrap:wrap;margin:0 0 10px}
.addr .tools #copy{order:-1;flex:1 1 100%;margin:0;padding:14px;font-size:17px}
.addr .tools .link{flex:1 1 0;min-width:0;text-decoration:none;border:1px solid #dde2ec;border-radius:10px;padding:10px 8px;background:#f6f8fc;color:#2852b8;font-size:15px}
#doms{display:flex!important;justify-content:center;gap:6px;margin:0 0 6px}
#doms button{font-size:13px!important;padding:6px 10px!important}
#keep{font-size:14px;margin:6px 0 0}
@media(max-width:400px){#pick #pickin,#pick #pickdom{font-size:16px!important}}
</style>"""
_SIMPLE_JS = r"""<script>
(function(){var c=document.getElementById("copy"),t=document.querySelector(".addr .tools"),pk=document.getElementById("push"),a=document.getElementById("addr"),pd=document.getElementById("pickdom"),pi=document.getElementById("pickin"),b=document.querySelector("#pick .btn");
if(c&&t)t.insertBefore(c,t.firstChild);if(pk)pk.textContent="🔔 Alertes";
var n=document.getElementById("new");if(n)n.textContent="Nouvelle";
if(b)b.textContent="Ouvrir";var ms=document.createElement("span");ms.style.cssText="position:absolute;visibility:hidden;white-space:pre";document.body.appendChild(ms);function w(){var cs=getComputedStyle(pi);ms.style.font=cs.font;ms.textContent=pi.value||pi.placeholder;pi.style.width=(ms.offsetWidth+2)+"px";var v=(a.textContent||"").trim(),ed=pi.value&&v.indexOf(pi.value.trim().toLowerCase()+"@")!==0;c.textContent=ed?"Ouvrir la boîte":"Copier"}if(pi){pi.addEventListener("input",w);pi.placeholder="votre nom"}
function sync(){var v=(a.textContent||"").trim(),i=v.indexOf("@");if(i>0){pd.textContent=v.slice(i);if(document.activeElement!==pi)pi.value=v.slice(0,i)}w()}
if(a&&pd){new MutationObserver(sync).observe(a,{childList:true,characterData:true,subtree:true});sync()}
if(c&&pi)c.addEventListener("click",function(e){var v=(a.textContent||"").trim();if(pi.value&&v.indexOf(pi.value.trim().toLowerCase()+"@")!==0){e.stopImmediatePropagation();document.getElementById("pickform").requestSubmit()}},true);
})();
</script>"""
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
if "_SIMPLE_" not in _h and "simple-v2" not in _h:
    _h = _h.replace("Copiez l'adresse, collez-la où on vous la demande : les messages arrivent ici.", "Copiez l'adresse, ou tapez le nom de votre choix. Les messages arrivent ici.")
    _h = _h.replace("</head>", _SIMPLE_CSS.replace("<style>", "<style>/*simple-v2*/", 1) + "</head>", 1)
    _k = _h.rfind("</body>"); _h = _h[:_k] + _SIMPLE_JS + _h[_k:]
    open(_p, "w").write(_h)


# 2 déc 2026 (Jeremy, comme Yopmail) : écrire d'une boîte à l'autre, répondre à un mail reçu, alias anonyme.
_COMP_HTML = '<div id="comp" hidden><div class="vh"><b id="ct">Nouveau message</b><button class="btn ghost" id="cx" type="button">Annuler</button></div><label class="cf">À<input id="cto" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="nom@adresse-temporaire.fr"></label><label class="cf">Objet<input id="csub" maxlength="200"></label><textarea id="ctxt" rows="7" maxlength="5000" placeholder="Votre message"></textarea><p class="cn" id="cnote"></p><button class="btn" id="csend" type="button">Envoyer</button><p class="cm" id="cmsg" role="status"></p></div>'
_COMP_CSS = """<style>
#comp{border-top:1px solid #dde2ec;padding:16px 22px 22px}
#comp .vh b{font-size:18px;align-self:center}
#comp .cf{display:block;font-size:13px;color:#4a5672;margin:0 0 10px}
#comp .cf input,#comp textarea{display:block;width:100%;box-sizing:border-box;margin-top:4px;padding:11px 12px;border:1px solid #dde2ec;border-radius:10px;font:16px/1.4 inherit;font-family:inherit;background:#fff;color:#16213b}
#comp input[readonly]{background:#f3f5fa;color:#4a5672}
#comp textarea{resize:vertical;min-height:140px}
#comp .cn{font-size:13px;color:#4a5672;margin:8px 0 12px}
#comp #csend{width:100%;padding:13px;font-size:16px}
#comp .cm{margin:10px 0 0;font-weight:600;color:#2852b8;text-align:center}
.vh .vhb{display:flex;gap:8px;flex-wrap:wrap}
</style>"""
_COMP_JS = r"""var cmode=null,_cv=closeView;closeView=function(){var c=$("comp");if(c)c.hidden=true;_cv()};
function comp(m){cmode=m;$("listwrap").style.display="none";$("view").classList.remove("on");$("comp").hidden=false;$("cmsg").textContent="";$("ctxt").value="";
if(m){var ext=!/@(adresse-temporaire\.fr|jetboxmail\.com)>?\s*$/i.test(m.from||"");$("ct").textContent="Répondre";$("cto").value=m.from||"";$("cto").readOnly=true;$("csub").value=/^re\s*:/i.test(m.subject||"")?m.subject:"Re: "+(m.subject||"");$("csub").readOnly=true;$("cnote").textContent=ext?"Envoyé depuis "+me+"@adresse-temporaire.fr. Texte seul, 5 réponses par jour au maximum.":"Arrive directement dans sa boîte."}
else{$("ct").textContent="Nouveau message";$("cto").value="";$("cto").readOnly=false;$("csub").value="";$("csub").readOnly=false;$("cnote").textContent="D'une boîte à l'autre : seulement vers une adresse @adresse-temporaire.fr ou @jetboxmail.com."}
setTimeout(function(){(m?$("ctxt"):$("cto")).focus()},60);window.scrollTo({top:$("comp").getBoundingClientRect().top+scrollY-90,behavior:"smooth"})}
function compClose(){cmode=null;closeView();render(last)}
$("write").onclick=function(){comp(null)};
$("reply").onclick=function(){if(cur)comp(cur)};
$("cx").onclick=compClose;
$("csend").onclick=function(){var t=$("ctxt").value,b=this;if(!t.trim()){$("cmsg").textContent="Écrivez un message.";return}
b.disabled=true;var o={method:"POST",headers:{"Content-Type":"application/json"}};
o.body=JSON.stringify(cmode?{id:cmode.id,text:t,d:DOM}:{to:$("cto").value.trim(),subject:$("csub").value,text:t,d:DOM});
api((cmode?"/reply":"/send")+"?a="+encodeURIComponent(me),o).then(function(j){b.disabled=false;
if(j.ok){$("cmsg").textContent="Message envoyé.";setTimeout(function(){compClose();load()},1200)}
else $("cmsg").textContent=({dest:"Adresse refusée : seulement @adresse-temporaire.fr ou @jetboxmail.com.",addr:"Adresse invalide.",limit:"Limite atteinte, réessayez plus tard.",full:"La boîte du destinataire est pleine.",send:"Envoi impossible pour le moment.",empty:"Écrivez un message.",private:"Cette boîte est privée."})[j.error]||"Envoi impossible."})
.catch(function(){b.disabled=false;$("cmsg").textContent="Envoi impossible."})};
if($("o-alias"))$("o-alias").onclick=function(){var d=$("o-alias-d");d.textContent="…";api("/alias?a="+encodeURIComponent(me)).then(function(j){if(!j.alias){d.textContent="Indisponible pour cette boîte.";return}var v=j.alias+"@"+DOM;var ok=function(){d.textContent=v+" : copiée. Les messages arrivent dans cette boîte."};if(navigator.clipboard)navigator.clipboard.writeText(v).then(ok,function(){d.textContent=v});else d.textContent=v})};
"""
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
if 'id="comp"' not in _h:
    _h = _h.replace('<button class="link" id="refresh" type="button">', '<button class="link" id="write" type="button">Écrire</button><button class="link" id="refresh" type="button">', 1)
    _h = _h.replace('<div class="vh"><button class="btn ghost" id="back" type="button">Retour à la boîte</button><button class="btn ghost" id="del" type="button">Supprimer</button></div>',
                    '<div class="vh"><button class="btn ghost" id="back" type="button">Retour à la boîte</button><span class="vhb"><button class="btn" id="reply" type="button">Répondre</button><button class="btn ghost" id="del" type="button">Supprimer</button></span></div>', 1)
    _h = _h.replace('<div id="view">', _COMP_HTML + '<div id="view">', 1)
    _h = _h.replace('$("back").onclick=', _COMP_JS + '$("back").onclick=', 1)
    _h = _h.replace("</head>", _COMP_CSS + "</head>", 1)
    assert 'id="write"' in _h and 'id="reply"' in _h and "comp(null)" in _h
    open(_p, "w").write(_h)

# 2 déc 2026 (21h34, Jeremy) : plus de bannière NordVPN sur le site (accueil et guides). La page /vpn et le lien du mail de bienvenue restent.
import re as _re5
for _dp, _dn, _fn in os.walk(ROOT):
    if "/.git" in _dp or "/node_modules" in _dp: continue
    for _f in _fn:
        if not _f.endswith(".html"): continue
        _pp = os.path.join(_dp, _f); _t = open(_pp, encoding="utf-8").read()
        _t2 = _re5.sub(r'<aside class="vpnb?">.*?</aside>', "", _t, flags=_re5.S)
        if _t2 != _t: open(_pp, "w", encoding="utf-8").write(_t2)

# 2 déc 2026 (Jeremy) : une ligne Yopmail sur l'accueil, et « un site refuse l'adresse ? Signalez-le » (table tm_blocked),
# qui bascule aussitôt sur l'autre domaine. Les signalements disent quels sites bloquent quels domaines (utile pour acheter des domaines).
_BLK_HTML = '<div class="blk"><button class="link" id="blk" type="button">Un site refuse l\'adresse ? Signalez-le</button><form id="blkf" hidden><input id="blks" autocomplete="off" autocapitalize="none" spellcheck="false" maxlength="100" placeholder="Nom du site, ex. exemple.com" aria-label="Site qui refuse l\'adresse"><button class="btn" type="submit">Signaler</button></form><p id="blkm" role="status"></p></div>'
_BLK_CSS = "<style>.blk{text-align:center;margin:4px 0 0}.blk #blk{font-size:14px;color:#4a5672}#blkf{display:flex;gap:8px;margin:8px 0 0}#blkf[hidden]{display:none}#blkf input{flex:1;min-width:0;padding:10px 12px;border:1px solid #dde2ec;border-radius:10px;font-size:16px;font-family:inherit}#blkf .btn{padding:10px 14px;font-size:15px}#blkm{font-size:14px;color:#2852b8;font-weight:600;margin:8px 0 0}#blkm:empty{display:none}.vsyop{font-size:14px;color:#4a5672;margin:6px auto 0;max-width:520px;text-align:center}</style>"
_BLK_JS = r"""<script>
(function(){var b=document.getElementById("blk"),f=document.getElementById("blkf"),m=document.getElementById("blkm"),s=document.getElementById("blks");if(!b||!f)return;
b.onclick=function(){f.hidden=!f.hidden;if(!f.hidden)s.focus()};
f.onsubmit=function(e){e.preventDefault();var on=document.querySelector('#doms button[aria-pressed="true"]')||document.querySelector('#doms button'),d=on?on.getAttribute("data-d"):"adresse-temporaire.fr",K="sb_publishable_7aA-njoU5fU2ialO0ExwQQ_REHjAEIe";
fetch("https://txvrlvcxfnylnrpdrxtt.supabase.co/rest/v1/rpc/tm_block_report",{method:"POST",headers:{apikey:K,Authorization:"Bearer "+K,"Content-Type":"application/json"},body:JSON.stringify({p_site:s.value,p_dom:d})}).then(function(r){return r.json()}).then(function(ok){
if(ok!==true){m.textContent="Indiquez le nom du site, par exemple exemple.com.";return}
var other=document.querySelector('#doms button:not([data-d="'+d+'"])');if(other)other.click();f.hidden=true;s.value="";
m.textContent="Merci ! On passe à @"+(other?other.getAttribute("data-d"):"jetboxmail.com")+" : copiez la nouvelle adresse et réessayez, c'est la même boîte."}).catch(function(){m.textContent="Signalement impossible pour le moment."})}})();
</script>"""
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
if 'id="blk"' not in _h:
    _h = _h.replace('<p class="keep" id="keep"></p>', _BLK_HTML + '<p class="keep" id="keep"></p>', 1)
    _h = _h.replace("Copiez l'adresse, ou tapez le nom de votre choix. Les messages arrivent ici.</p>", "Copiez l'adresse, ou tapez le nom de votre choix. Les messages arrivent ici.</p><p class=\"vsyop\">Comme Yopmail, en mieux : messages gardés 10 jours, alias anonyme, réponse aux mails.</p>", 1)
    _h = _h.replace("</head>", _BLK_CSS + "</head>", 1)
    _k = _h.rfind("</body>"); _h = _h[:_k] + _BLK_JS + _h[_k:]
    assert 'id="blk"' in _h and "vsyop\">" in _h
    open(_p, "w").write(_h)

# 2 déc 2026 (22h44, Jeremy) : jetboxmail.com rouvert en version anglaise minimale. Faits à jour (10 jours, Pro 1 an
# en paiement unique, Gumroad pawfws), pas d'encarts de pub (la page annonceurs est en français), adresse-temporaire.fr/en/
# redirige vers jetboxmail.com pour éviter le doublon.
import re as _re6
_JRX = [
 ("then everything is erased after one hour.", "then everything is erased after 10 days."),
 ("Messages are erased automatically after one hour.", "Messages are erased automatically after 10 days."),
 ("<li>Messages erased after 1 hour</li>", "<li>Messages kept 10 days</li>"),
 ("<li>Messages kept 24 hours</li>", "<li>Messages kept 10 days</li>"),
 ('(acct.premium?"30 days":"24 hours")', '(acct.premium?"30 days":"10 days")'),
 ('{"@type": "Offer", "price": "2.99", "priceCurrency": "USD", "name": "Premium"}', '{"@type": "Offer", "price": "1.00", "priceCurrency": "USD", "name": "Pro, 1 year"}'),
 ("<h2>Free or Premium</h2>", "<h2>Free or Pro</h2>"),
 ('<h3>Premium</h3><p class="pr">$2.99 <small>per month</small></p>', '<h3>Pro</h3><p class="pr">$1 <small>for 1 year</small></p>'),
 ("<li>Cancel anytime</li>", "<li>One-time payment, no renewal</li>"),
 (">Go Premium</button>", ">Go Pro</button>"),
 ("Go Premium, $2.99 per month", "Go Pro, $1 for 1 year"),
 ('"My Premium account"', '"My Pro account"'),
 ('acct.premium?"Premium":"Free account"', 'acct.premium?"Pro":"Free account"'),
 ('acct.premium?"Premium":"Free"', 'acct.premium?"Pro":"Free"'),
 ("Go Premium for up to 100.", "Go Pro for up to 100."),
 (" Premium subscription: remember to cancel it on Gumroad too.", ""),
 ('GUM="https://jeremstyke.gumroad.com/l/jssxfa"', 'GUM="https://jeremstyke.gumroad.com/l/pawfws"'),
 ("Manage my Premium subscription", "Manage my Pro purchase"),
]
for _d, _s, _fs in os.walk(os.path.join(ROOT, "jet")):
    for _f in _fs:
        if not _f.endswith(".html"): continue
        _pp = os.path.join(_d, _f); _t = open(_pp, encoding="utf-8").read(); _o = _t
        for _a, _b in _JRX: _t = _t.replace(_a, _b)
        _t = _re6.sub(r'<div class="pub pub(?:468|300)" data-pub="\d+">.*?</a></div>', "", _t, flags=_re6.S)
        _t = _t.replace('<script defer src="/pub.js"></script>', "")
        if _t != _o: open(_pp, "w", encoding="utf-8").write(_t)
_EN_R = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0;url={u}"><title>Jetbox Mail</title><script>location.replace("{u}"+location.search)</script></head><body><a href="{u}">jetboxmail.com</a></body></html>'
_EN_FINAL = open(os.path.join(ROOT, "en/index.html")).read()  # accueil anglais à jour, repris pour jetboxmail.com plus bas
open("/tmp/en_final.html", "w").write(_EN_FINAL)
open(os.path.join(ROOT, "en/index.html"), "w").write(_EN_R.replace("{u}", "https://jetboxmail.com/"))
open(os.path.join(ROOT, "en/legal.html"), "w").write(_EN_R.replace("{u}", "https://jetboxmail.com/legal.html"))
_p = os.path.join(ROOT, "index.html"); _h = open(_p).read()
_h = _h.replace('hreflang="en" href="https://adresse-temporaire.fr/en/"', 'hreflang="en" href="https://jetboxmail.com/"')
_h = _h.replace('location.replace("/en/"+location.search)', 'location.replace("https://jetboxmail.com/"+location.search)')
_h = _h.replace('href="/en/" hreflang="en" lang="en">EN', 'href="https://jetboxmail.com/?src=adresse-temporaire" hreflang="en" lang="en">EN')
open(_p, "w").write(_h)

# ===================== 2 déc 2026 (22h55, Jeremy : « les 2 sites doivent être pareils, sauf les guides ») =====================
# jetboxmail.com reprend l'accueil français complet, traduit : champ unique, outils en cartes, Écrire et Répondre, alias,
# signalement d'un site qui refuse l'adresse, encarts de pub qui tournent (bannière NordVPN en anglais), Pro à 1 $ pour 1 an.
_e = _EN_FINAL
# accueil court
_e = _e.replace("Keep your real inbox away from spam. Use this address to sign up, receive the code, confirmation link, images and attachments here, and forget about it.", "Copy the address, or type any name you like. Messages arrive here.", 1)
for _t in ["How it works", "Why use a temporary email address?"]:
    _e = _re3.sub(r'<section class="c"><details class="pli"><summary><h2>' + _re3.escape(_t) + r'</h2></summary>.*?</details></section>\n?', "", _e, count=1, flags=_re3.S)
_e = _re3.sub(r'<section class="c"><aside class="vpn">.*?</aside></section>\n?', "", _e, count=1, flags=_re3.S)
_m = _re3.search(r'<section class="c"><h2>Frequently asked questions</h2>(.*?)</section>', _e, _re3.S)
if _m: _e = _e.replace(_m.group(0), '<section class="c"><details class="pli"><summary><h2>Frequently asked questions</h2></summary><div>' + _m.group(1) + '</div></details></section>', 1)
# encarts de pub en anglais, un seul 300x250
AD468_EN = '<div class="pub pub468" data-pub="468"><span class="pubk">Ad space for rent</span><a class="pubv" href="/advertise.html?src=pub468"><b>Your banner here</b><span>468x60, €5 for 30 days</span></a></div>'
AD300_EN = '<div class="pub pub300" data-pub="300"><span class="pubk">Ad space for rent</span><a class="pubv" href="/advertise.html?src=pub300"><b>Your banner here</b><span>300x250, €9 for 30 days</span><span class="pubs">Seen by the site\'s visitors</span></a></div>'
_e = _re3.sub(r'<div class="pub pub468" data-pub="468">.*?</a></div>', lambda m: AD468_EN, _e, flags=_re3.S)
_e = _re3.sub(r'<div class="pub pub300" data-pub="300">.*?</a></div>', lambda m: AD300_EN, _e, flags=_re3.S)
_ms = list(_re3.finditer(re.escape(AD300_EN) + r'\n?', _e))
for _m in reversed(_ms[1:]): _e = _e[:_m.start()] + _e[_m.end():]
if '<div class="pub pub300"' not in _e:
    _k = _e.find('<div class="iban"'); _e = _e[:_k] + AD300_EN + "\n" + _e[_k:]
# « façon Yopmail » : champ toujours visible, Actualiser et Tout supprimer
_m = _re3.search(r'  <form id="pickform">.*?</form>\n', _e, _re3.S)
_form = _m.group(0); _e = _e.replace(_form, "", 1)
_form = _form.replace(">Use</button>", ">Open inbox</button>").replace('placeholder="name-of-your-choice"', 'placeholder="type a name"')
_e = _e.replace('<div class="addr"><label for="addr" id="addrl">', '<div class="addr"><!-- facon-yopmail --><p class="ouvre">Open any inbox: type a name</p>\n' + _form + '<label for="addr" id="addrl">', 1)
_e = _e.replace('<span class="live"><i></i>', '<span class="boxa"><button class="link" id="refresh" type="button">Refresh</button><button class="link" id="delall" type="button">Delete all</button></span><span class="live"><i></i>', 1)
_a = '$("choose").onclick=function(){'
_e = _e.replace(_a, '$("refresh").onclick=function(){load()};$("delall").onclick=function(){if(!last.length||!confirm("Delete all messages in this inbox?"))return;var ids=last.map(function(m){return m.id});Promise.all(ids.map(function(id){return api("/del?a="+encodeURIComponent(me)+"&id="+id,{method:"POST"})})).then(function(){last=[];closeView();render([])})};' + _a, 1)
_e = _e.replace("function setAddr(v){me=v;", 'function setAddr(v){me=v;try{$("pickin").value=v}catch(e){}', 1)
_k = _e.rfind("</body>"); _e = _e[:_k] + '<script>try{var _pi=document.getElementById("pickin"),_v=localStorage.getItem("at_addr");if(_pi&&_v&&!_pi.value)_pi.value=_v.replace(/"/g,"")}catch(e){}</script>' + _e[_k:]
_fy = open(os.path.join(ROOT, "index.html")).read()
_m = _re3.search(r'<style>\nmain\.home \.ouvre\{.*?</style>', _fy, _re3.S)
_e = _e.replace("</head>", _m.group(0) + "</head>", 1)
# outils en cartes
_OUT_EN = {"o-alias": ("Anonymous alias", "A second address that hides your inbox name."), "o-prive": ("Private address", "Only you can read its messages. Free."),
  "o-alerte": ("Alerts", "Get notified as soon as an email arrives."), "o-tg": ("Telegram", "Your codes right inside Telegram."),
  "o-app": ("App", "On your phone, no app store needed."), "o-fav": ("Bookmark", "Find the site again in one click."),
  "o-pro": ("Pro, $1 for 1 year", "No ads, messages kept 30 days, 100 addresses.")}
_SEC_EN = '<section class="outils" aria-labelledby="outils-t"><h2 id="outils-t">Tools</h2><div class="o-grid">' + "".join(_carte(o[0], o[1], o[2], *_OUT_EN[o[0]]) for o in _OUTILS) + '</div></section>\n'
_SEC_EN = _SEC_EN.replace("start=src_outils", "start=src_jet_tools")
_OJS_EN = _OJS.replace("Alertes activées ou en cours d'activation : acceptez la demande du navigateur.", "Alerts are on, or being turned on: accept the browser prompt.").replace("Votre navigateur ne permet pas les alertes ici. Sur iPhone, installez d'abord le site comme une appli.", "Your browser does not allow alerts here. On iPhone, install the site as an app first.")
_OJS_EN = _OJS_EN.replace('$("o-fav").onclick=function(){clic("favbtn");setTimeout(function(){dit("o-fav","favmsg")},50)};', '$("o-fav").onclick=function(){$("o-fav-d").textContent=/Mobi|Android|iPhone/i.test(navigator.userAgent)?"Open your browser menu and tap the star or Add to bookmarks.":"Press Ctrl + D (Cmd + D on Mac) to bookmark this page."};')
_j = _e.find('<aside class="tgx')
_e = _e[:_j] + _SEC_EN + _e[_j:]
_e = _e.replace("</head>", _OCSS + "</head>", 1)
_k = _e.rfind("</body>"); _e = _e[:_k] + _OJS_EN + _e[_k:]
# haut de page en un seul bloc
_SJ_EN = _SIMPLE_JS.replace('"🔔 Alertes"', '"🔔 Alerts"').replace('n.textContent="Nouvelle"', 'n.textContent="New"').replace('b.textContent="Ouvrir"', 'b.textContent="Open"').replace('"Ouvrir la boîte":"Copier"', '"Open inbox":"Copy"').replace('pi.placeholder="votre nom"', 'pi.placeholder="your name"')
_e = _e.replace("</head>", _SIMPLE_CSS.replace("<style>", "<style>/*simple-v2*/", 1) + "</head>", 1)
_k = _e.rfind("</body>"); _e = _e[:_k] + _SJ_EN + _e[_k:]
# Écrire, Répondre, alias
_CH_EN = _COMP_HTML.replace(">Nouveau message<", ">New message<").replace(">Annuler<", ">Cancel<").replace('class="cf">À<', 'class="cf">To<').replace('placeholder="nom@adresse-temporaire.fr"', 'placeholder="name@jetboxmail.com"').replace('class="cf">Objet<', 'class="cf">Subject<').replace('placeholder="Votre message"', 'placeholder="Your message"').replace(">Envoyer<", ">Send<")
_CJ_EN = _COMP_JS
for _a, _b in [('"Répondre"', '"Reply"'), ('"Envoyé depuis "+me+"@adresse-temporaire.fr. Texte seul, 5 réponses par jour au maximum."', '"Sent from "+me+"@adresse-temporaire.fr. Plain text, 5 replies a day at most."'),
               ('"Arrive directement dans sa boîte."', '"Goes straight to their inbox."'), ('"Nouveau message"', '"New message"'),
               ('"D\'une boîte à l\'autre : seulement vers une adresse @adresse-temporaire.fr ou @jetboxmail.com."', '"Inbox to inbox: only to an @jetboxmail.com or @adresse-temporaire.fr address."'),
               ('"Écrivez un message."', '"Write a message."'), ('"Message envoyé."', '"Message sent."'),
               ('"Adresse refusée : seulement @adresse-temporaire.fr ou @jetboxmail.com."', '"Address refused: only @jetboxmail.com or @adresse-temporaire.fr."'), ('"Adresse invalide."', '"Invalid address."'),
               ('"Limite atteinte, réessayez plus tard."', '"Limit reached, try again later."'), ('"La boîte du destinataire est pleine."', '"The recipient\'s inbox is full."'),
               ('"Envoi impossible pour le moment."', '"Sending is not possible right now."'), ('"Cette boîte est privée."', '"This inbox is private."'), ('"Envoi impossible."', '"Could not send."'),
               ('"Indisponible pour cette boîte."', '"Not available for this inbox."'), ('" : copiée. Les messages arrivent dans cette boîte."', '" copied. Its messages arrive in this inbox."')]:
    assert _a in _CJ_EN, _a; _CJ_EN = _CJ_EN.replace(_a, _b)
_e = _e.replace('<button class="link" id="refresh" type="button">', '<button class="link" id="write" type="button">Write</button><button class="link" id="refresh" type="button">', 1)
_vh = _re3.search(r'<div class="vh"><button class="btn ghost" id="back" type="button">([^<]*)</button><button class="btn ghost" id="del" type="button">([^<]*)</button></div>', _e)
_e = _e.replace(_vh.group(0), '<div class="vh"><button class="btn ghost" id="back" type="button">' + _vh.group(1) + '</button><span class="vhb"><button class="btn" id="reply" type="button">Reply</button><button class="btn ghost" id="del" type="button">' + _vh.group(2) + '</button></span></div>', 1)
_e = _e.replace('<div id="view">', _CH_EN + '<div id="view">', 1)
_e = _e.replace('$("back").onclick=', _CJ_EN + '$("back").onclick=', 1)
_e = _e.replace("</head>", _COMP_CSS + "</head>", 1)
# un site refuse l'adresse ? Signalez-le
_BH_EN = _BLK_HTML.replace("Un site refuse l\\'adresse ? Signalez-le", "A site refuses the address? Report it").replace("Un site refuse l'adresse ? Signalez-le", "A site refuses the address? Report it").replace('placeholder="Nom du site, ex. exemple.com"', 'placeholder="Site name, e.g. example.com"').replace('aria-label="Site qui refuse l\'adresse"', 'aria-label="Site that refuses the address"').replace(">Signaler<", ">Report<")
_BJ_EN = _BLK_JS.replace('"Indiquez le nom du site, par exemple exemple.com."', '"Enter the site name, for example example.com."').replace('"Merci ! On passe à @"', '"Thanks! Switching to @"').replace('" : copiez la nouvelle adresse et réessayez, c\'est la même boîte."', '": copy the new address and try again, it is the same inbox."').replace('"Signalement impossible pour le moment."', '"Could not report right now."')
_e = _e.replace('<p class="keep" id="keep"></p>', _BH_EN + '<p class="keep" id="keep"></p>', 1)
_e = _e.replace("</head>", _BLK_CSS + "</head>", 1)  # (contient aussi le style .vsyop)
_k = _e.rfind("</body>"); _e = _e[:_k] + _BJ_EN + _e[_k:]
for _chk in ['id="write"', 'id="reply"', 'id="comp"', 'class="outils"', 'id="blk"', 'id="refresh"', 'class="ouvre"', 'data-pub="468"', 'data-pub="300"']:
    assert _chk in _e, _chk
# mail de bienvenue en anglais dans chaque nouvelle boîte du site anglais
_e = _e.replace('function ping(){try{fetch(API+"/new",{method:"POST"})}catch(e){}}', 'function ping(){try{fetch(API+"/new?lang=en&a="+encodeURIComponent(me),{method:"POST"})}catch(e){}}', 1)
assert 'lang=en&a=' in _e
# version jetboxmail.com
_e = jetify(_e)
for _a, _b in _JRX: _e = _e.replace(_a, _b)
_e = _e.replace('<meta name="google-site-verification" content="zOVKFpJBh1jvzMQHPHjjrzCtxGgENVeCLLiVSmmgdzg">', '<meta name="google-site-verification" content="YRyT8TIFGofnyG1bvcECIIZoKJFyJ_LC3cA9w4c7yek">')
_e = _e.replace('<p class="lead">Copy the address, or type any name you like. Messages arrive here.</p>', '<p class="lead">Copy the address, or type any name you like. Messages arrive here.</p><p class="vsyop">Like Yopmail, but better: messages kept 10 days, anonymous alias, reply to emails.</p>', 1)
_GSEC = f'<section class="c"><h2>Disposable email guides</h2><ul class="gl">{"".join(chr(10) + "<li><a href=" + chr(34) + "/guides/" + a["slug"] + "/" + chr(34) + ">" + a["title"] + "</a></li>" for a in garts[:4])}</ul><p class="more"><a class="btn ghost" href="/guides/">See all guides</a></p></section>'
_fq = '<section class="c"><details class="pli"><summary><h2>Frequently asked questions</h2>'
if _fq in _e: _e = _e.replace(_fq, _GSEC + _fq, 1)
else: _e = _e.replace("</main><footer>", _GSEC + "</main><footer>", 1)
if False: _e = _e.replace("</main><footer>", f'<section class="c"><h2>Disposable email guides</h2><ul class="gl">{"".join(chr(10) + "<li><a href=" + chr(34) + "/guides/" + a["slug"] + "/" + chr(34) + ">" + a["title"] + "</a></li>" for a in garts[:4])}</ul><p class="more"><a class="btn ghost" href="/guides/">See all guides</a></p></section></main><footer>', 1)
open(os.path.join(ROOT, "jet/index.html"), "w").write(_e)
shutil.copy(os.path.join(ROOT, "pub.js"), os.path.join(ROOT, "jet", "pub.js"))

# 2 déc 2026 : page annonceurs en anglais sur jetboxmail.com (mêmes emplacements, mêmes bannières sur les deux sites)
_t = open(os.path.join(ROOT, "annoncer.html")).read()
_t = _t.replace('<html lang="fr">', '<html lang="en">', 1)
_TT = "Advertise on Jetbox Mail: 468x60 and 300x250 banners"
_t = _re3.sub(r'<title>.*?</title>', "<title>" + _TT + "</title>", _t, count=1)
_t = _re3.sub(r'content="Annoncer sur adresse-temporaire\.fr : bannières 468x60 et 300x250"', 'content="' + _TT + '"', _t)
_t = _t.replace("https://adresse-temporaire.fr/annoncer.html", "https://jetboxmail.com/advertise.html").replace('content="fr_FR"', 'content="en_US"')
_jl = open(os.path.join(ROOT, "jet/legal.html")).read()
_t = _re3.sub(r'<header class="top">.*?</header>', lambda m: _re3.search(r'<header class="top">.*?</header>', _jl, _re3.S).group(0), _t, count=1, flags=_re3.S)
_t = _re3.sub(r'<footer>.*?</footer>', lambda m: _re3.search(r'<footer>.*?</footer>', _jl, _re3.S).group(0), _t, count=1, flags=_re3.S)
_MAIN_EN = """<main><h1>Advertise on Jetbox Mail</h1>
<p class="lead">Rent a spot for your banner for 30 days. One-time payment on Gumroad, no subscription and no renewal. Up to 3 advertisers per spot: banners rotate every 8 seconds. Your banner is shown on both sites, jetboxmail.com (English) and adresse-temporaire.fr (French). Prices include VAT for buyers in France: Gumroad shows the price before tax and adds the tax that applies in your country at checkout.</p>
<section class="c"><h2>The ad spots</h2><ul><li><b>468x60 banner: €5 for 30 days.</b> At the top of the home page, above the inbox, and at the top of the guides.</li><li><b>300x250 banner: €9 for 30 days.</b> On the home page and at the end of each guide.</li></ul><p>Jetbox Mail is a free disposable email service launched in November 2026. Its audience is still small (a few dozen visitors a day) but growing, and interested in privacy, security and online tools. Pro accounts do not see ads.</p></section>
<section class="c"><h2>How it works</h2><ol><li>Pick the spot, add your image and the link to your site below.</li><li>Pay on Gumroad (card or PayPal).</li><li>We check the banner, usually within 24 hours. The 30 days start when it goes live, and you get a confirmation email.</li><li>If the banner is refused, you get a refund.</li></ol></section>
<section class="c"><h2>Ad rules</h2><p>Not accepted: scams, fake sites, adult content, gambling, crypto with promised returns, weapons, drugs, illegal or misleading content, links that redirect or install something. The banner must be a simple image, with no sound or aggressive flashing, and link to a page that matches it.</p></section>
<section class="c ann"><h2>Your banner</h2><div class="slots"><label><input type="radio" name="slot" value="468" checked> <b>468x60, €5 for 30 days</b><small id="dispo468">Checking availability...</small></label><label><input type="radio" name="slot" value="300"> <b>300x250, €9 for 30 days</b><small id="dispo300">Checking availability...</small></label></div><label for="file">Image (PNG, JPEG, GIF or WebP, 250 KB max, exact size or double size)</label><input type="file" id="file" accept="image/png,image/jpeg,image/gif,image/webp"><div id="prev"></div><label for="link">Link to your site</label><input type="url" id="link" placeholder="https://www.yoursite.com" autocomplete="url"><label for="alt">Banner text (optional, for accessibility)</label><input type="text" id="alt" maxlength="120" placeholder="E.g. MyApp, the privacy-first password manager"><label class="chk"><input type="checkbox" id="ok"> I accept the ad rules and the review before going live.</label><p id="err" role="alert"></p><button class="btn" id="go" type="button">Continue to payment</button></section><section class="c"><h2>Questions</h2><p>A question before ordering? Write to <a href="mailto:contact@adresse-temporaire.fr">contact@adresse-temporaire.fr</a>.</p></section>
"""
_i = _t.find("<main>"); _j = _t.find("<style>.pub{", _i)
_t = _t[:_i] + _MAIN_EN + _t[_j:]
for _a, _b in [('"Complet (3 sur 3) : votre bannière démarrera le "', '"Full (3 of 3): your banner will start on "'), ('" sur 3 : mise en ligne dès la validation."', '" of 3 taken: goes live as soon as it is approved."'),
               ('"Format accepté : PNG, JPEG, GIF ou WebP."', '"Accepted formats: PNG, JPEG, GIF or WebP."'), ('"Image trop lourde : 250 Ko maximum."', '"Image too large: 250 KB max."'),
               ('"Taille attendue : "', '"Expected size: "'), ('" pixels (ou "', '" pixels (or "'), ('"). Votre image fait "', '"). Your image is "'),
               ('"Indiquez l\'adresse complète de votre site, en commençant par https://"', '"Enter the full address of your site, starting with https://"'),
               ('"Ajoutez une image aux bonnes dimensions."', '"Add an image with the right size."'), ('"Merci d\'accepter les règles de diffusion."', '"Please accept the ad rules."'),
               ('"Continuer vers le paiement"', '"Continue to payment"'), ('"Envoi impossible pour le moment. Réessayez dans quelques minutes."', '"Sending is not possible right now. Try again in a few minutes."')]:
    _t = _t.replace(_a, _b)
_t = _t.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1) if 'name="robots"' not in _t else _t
open(os.path.join(ROOT, "jet/advertise.html"), "w").write(_t)

# 2 déc 2026 (Jeremy : « la langue quand on choisit, c'est joli ») : bouton de langue en pastille avec drapeau, sur les deux sites
_LNG_CSS = '<style>.nav a.lng{display:inline-flex;align-items:center;gap:5px;padding:5px 10px;border:1px solid #dde2ec;border-radius:999px;background:#fff;font-size:13px;font-weight:600;line-height:1.2;text-decoration:none;color:#16213b}.nav a.lng:hover{border-color:#2852b8;color:#2852b8}.nav a.lng{white-space:nowrap;flex:none}@media(max-width:400px){.nav a.lng{padding:4px 8px;font-size:15px}.nav a.lng .lt{display:none}}</style>'
for _d, _s, _fs in os.walk(ROOT):
    if "/.git" in _d: continue
    for _f in _fs:
        if not _f.endswith(".html"): continue
        _pp = os.path.join(_d, _f); _t = open(_pp, encoding="utf-8").read(); _o = _t
        _t = _t.replace('hreflang="en" lang="en">EN</a>', 'hreflang="en" lang="en" title="English version">🇬🇧<span class="lt"> EN</span></a>').replace('hreflang="fr" lang="fr">FR</a>', 'hreflang="fr" lang="fr" title="Version française">🇫🇷<span class="lt"> FR</span></a>')
        _t = _t.replace('<a class="lng" href="/en/"', '<a class="lng" href="https://jetboxmail.com/?src=adresse-temporaire"')
        if _t != _o and "nav a.lng{" not in _t: _t = _t.replace("</head>", _LNG_CSS + "</head>", 1)
        if _t != _o: open(_pp, "w", encoding="utf-8").write(_t)
# 2 déc 2026 (Jeremy) : tout navigateur en français qui ouvre l'accueil de jetboxmail.com (fiche Chrome, Telegram, lien) bascule sur adresse-temporaire.fr,
# comme le site français le fait déjà dans l'autre sens (sauf si la personne a choisi l'anglais elle-même).
_p = os.path.join(ROOT, "jet/index.html"); _h = open(_p).read()
_a = 'Array.prototype.forEach.call(document.querySelectorAll("a.lng")'
if 'location.hostname==="jetboxmail.com"' not in _h:
    assert _a in _h
    _h = _h.replace(_a, 'if(/[?&]src=adresse-temporaire/.test(location.search))ls("at_lang","en");if(location.hostname==="jetboxmail.com"&&location.pathname==="/"&&lg("at_lang")!=="en"&&/^fr/i.test(navigator.language||"")){location.replace("https://adresse-temporaire.fr/"+location.search);return}' + _a, 1)
    open(_p, "w").write(_h)

# 2 déc 2026 : mêmes emplacements de pub sur les guides anglais que sur les guides français (468x60 en haut, 300x250 à la fin)
for _d, _s, _fs in os.walk(os.path.join(ROOT, "jet", "guides")):
    for _f in _fs:
        if _f != "index.html": continue
        _pp = os.path.join(_d, _f); _t = open(_pp).read()
        if 'data-pub=' in _t: continue
        _i = _t.find("</h1>")
        if _i < 0: continue
        _t = _t[:_i + 5] + ADCSS + AD468_EN + _t[_i + 5:]
        if '<div class="rel">' in _t: _t = _t.replace('<div class="rel">', AD300_EN + '<div class="rel">', 1)
        open(_pp, "w").write(_t)

# 2 déc 2026 : retour après l'achat du Pro (Gumroad pawfws, un seul produit pour les deux sites) : la page /pro.html renvoie
# vers le bon site selon la langue du navigateur (français : adresse-temporaire.fr, sinon jetboxmail.com), compte ouvert.
open(os.path.join(ROOT, "pro.html"), "w").write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pro activé</title><script>(function(){var fr=/^fr/i.test(navigator.language||"");location.replace(fr?"https://adresse-temporaire.fr/?pro=1":"https://jetboxmail.com/?pro=1")})()</script></head><body style="font-family:Arial,sans-serif;text-align:center;padding:40px"><p>Pro activé / Pro is active.</p><p><a href="https://adresse-temporaire.fr/">adresse-temporaire.fr</a> &middot; <a href="https://jetboxmail.com/">jetboxmail.com</a></p></body></html>')

# 2 déc 2026 : page légale et confidentialité anglaise à jour (sert d'URL d'assistance et de confidentialité pour l'extension en anglais)
_p = os.path.join(ROOT, "jet/legal.html"); _t = open(_p).read()
_t = _re3.sub(r'(<h2>How it works and retention</h2>).*?(?=<h2>)', lambda m: m.group(1) + """<p>Messages received on an address are kept 10 days, or 30 days for Pro accounts, then permanently deleted. You can write to another address of the site and reply to a message you received (plain text, 5 replies to outside addresses a day): replies to outside addresses are sent through Resend (Resend, Inc., USA). Each inbox also has an anonymous alias. With a free account, one address is reserved and private; a reserved address that receives no message for 30 days is released. With Pro, you can reserve up to 100 addresses, attachments are kept with the message and, if you turn it on, each message received is forwarded (or announced) to your account email address through Resend, up to 30 forwards per day. If you link your account to our Telegram bot (@JetboxMailBot), messages received on your reserved addresses are also sent to you in Telegram (Telegram FZ-LLC). The address you use and your session are stored in your browser (local storage).</p>
<p>The Jetbox Mail Chrome extension stores your temporary address and the list of messages already seen in your browser, and sends only that temporary address to our server to fetch its messages. It collects no personal data.</p>
""", _t, count=1, flags=_re3.S)
_t = _t.replace("your reserved addresses and your Premium end date", "your reserved addresses and your Pro end date").replace("Premium payment is handled by Gumroad (Gumroad, Inc., USA), which only sends us the purchase email and the subscription status.", "Pro ($1 for 1 year, one-time payment, no renewal) is paid on Gumroad (Gumroad, Inc., USA), which only sends us the purchase email.").replace("Premium bought in the bot is paid in Telegram Stars, handled by Telegram. ", "").replace("To delete your account, email", "You can delete your account yourself from My account, or email")
_t = _t.replace("Some links on the site are affiliate links (NordVPN): if you subscribe through them, we earn a commission at no extra cost to you. They are marked “Partner” or “Affiliate link”.", "Some links and banners on the site are affiliate links (NordVPN): if you subscribe through them, we earn a commission at no extra cost to you. Banners sold to advertisers are shown in the ad spaces and marked “Ad”.")
open(_p, "w").write(_t)

# 3 déc 2026 (Jeremy : « la page d'accueil est encore trop longue ») : accueil plus court sur les 2 sites.
# Une seule phrase d'intro (Yopmail dedans), boîte vide plus basse, outils en tuiles compactes 2 par ligne
# (la phrase de chaque outil ne s'affiche qu'après un clic, pour les messages de retour).
_COURT_CSS = """<style>
main.home .vsyop{display:none}
main.home .empty{padding:14px 16px 16px}
main.home>.outils{margin:22px 0 0}
main.home>.outils h2{font-size:18px;margin:0 0 10px}
main.home .o-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
main.home .outil{flex-direction:column;justify-content:center;gap:6px;padding:10px 6px;text-align:center;border-radius:12px}
main.home .o-ic{width:36px;height:36px;border-radius:10px}main.home .o-ic svg{width:22px;height:22px}
main.home .o-tx{align-items:center}main.home .o-tx b{font-size:13px;line-height:1.25}
main.home .o-tx span{display:none!important}
main.home #o-msg{margin:10px 0 0;padding:12px 14px;background:#eef2fa;border:1px solid #c9d5ef;border-radius:12px;font-size:14px;line-height:1.45;color:#16213b;word-break:break-word}main.home #o-msg b{display:block;margin-bottom:2px;color:#2852b8}main.home #o-msg[hidden]{display:none}

main.home .o-fl{display:none}
main.home .gl li a{font-size:15px;line-height:1.35}main.home .gl li{padding:9px 0}main.home .gl li:nth-child(n+4){display:none}
@media(max-width:640px){main.home .o-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
</style>"""
# 3 déc 2026 (Jeremy : « c'est moche ») : le message de retour d'un outil (alias copié, alertes, appli, favoris) ne s'affiche
# plus dans la tuile mais dans un encart propre sous la grille. La tuile Pro prend toute la largeur.
_COURT_JS = '<script>(function(){var g=document.querySelector(".o-grid");if(!g)return;var m=document.createElement("div");m.id="o-msg";m.setAttribute("role","status");m.hidden=true;g.parentNode.insertBefore(m,g.nextSibling);var t;document.querySelectorAll(".outil .o-tx span").forEach(function(s){new MutationObserver(function(){var x=s.textContent.trim();if(!x)return;var b=s.parentNode.querySelector("b");m.innerHTML="";var h=document.createElement("b");h.textContent=b?b.textContent:"";var p=document.createElement("span");p.textContent=x;m.appendChild(h);m.appendChild(p);m.hidden=false;clearTimeout(t);t=setTimeout(function(){m.hidden=true},12000)}).observe(s,{childList:true,characterData:true,subtree:true})})})()</script>'
_COURT = {
 "index.html": ('<p class="lead">Copiez l\'adresse, ou tapez le nom de votre choix. Les messages arrivent ici.</p>',
                '<p class="lead">Copiez l\'adresse ou tapez un nom. Comme Yopmail, en mieux : messages gardés 10 jours.</p>'),
 "jet/index.html": ('<p class="lead">Copy the address, or type any name you like. Messages arrive here.</p>',
                    '<p class="lead">Copy the address or type any name. Like Yopmail, but better: messages kept 10 days.</p>'),
}
for _f, (_a, _b) in _COURT.items():
    _p = os.path.join(ROOT, _f); _h = open(_p).read()
    if "/*court*/" in _h: continue
    assert _a in _h, _f
    _h = _h.replace(_a, _b, 1)
    _h = _h.replace("</head>", _COURT_CSS.replace("<style>", "<style>/*court*/", 1) + "</head>", 1)
    _k = _h.rfind("</body>"); _h = _h[:_k] + _COURT_JS + _h[_k:]
    open(_p, "w").write(_h)

# 3 déc 2026 (Jeremy : « possible sur un seul écran ? fais le mieux ») : sur téléphone, l'essentiel tient
# sur le premier écran : titre court, adresse, Copier + Nouvelle + Alertes sur une ligne, domaines et liens
# en petit, début de la boîte. La bannière 468 passe juste sous la boîte, la 300 après les outils.
_ECRAN_CSS = """<style>/*ecran*/
main.home .addr{text-align:center}
main.home .tools{flex-wrap:nowrap!important;gap:8px!important;margin:10px 0 0!important}
main.home .tools #copy{flex:1.7 1 0!important;min-height:46px;margin:0!important}
main.home .tools #new,main.home .tools #push{flex:1 1 0!important;min-height:46px;margin:0!important;padding:0 6px!important;white-space:nowrap}
main.home .doms{justify-content:center;gap:6px!important;margin:10px 0 0!important}
main.home .doms button{font-size:12.5px!important;padding:5px 10px!important}
main.home .blk,main.home .keep{display:inline-block;margin:6px 8px 0!important;font-size:0}
main.home .blk #blk,main.home .keep button{font-size:13px}
main.home .blk #blkf,main.home .blk #blkm{font-size:14px}
@media(max-width:640px){
main.home>h1{font-size:25px;line-height:1.15;margin:4px 0 6px}
main.home>.lead{font-size:14px;margin:0 auto 12px;line-height:1.4}
main.home .env{margin-top:0}
main.home .addr{padding:14px 12px 10px!important}
main.home .boxh{padding-top:10px!important;padding-bottom:6px!important}
main.home .boxh .live{display:none}
main.home .tools #new,main.home .tools #push{font-size:15px!important}
main.home .boxa{gap:12px!important;font-size:13px!important}main.home .boxa button{white-space:nowrap}main.home .tools #copy{flex:1.35 1 0!important}
}
</style>"""
import re as _re4
for _f in ("index.html", "jet/index.html"):
    _p = os.path.join(ROOT, _f); _h = open(_p).read()
    if "/*ecran*/" in _h: continue
    _m = _re4.search(r'<div class="pub pub468" data-pub="468">.*?</a></div>\n?', _h, _re4.S); assert _m, _f
    _b468 = _m.group(0); _h = _h.replace(_b468, "", 1)
    _m = _re4.search(r'<div class="pub pub300" data-pub="300">.*?</a></div>\n?', _h, _re4.S); assert _m, _f
    _b300 = _m.group(0); _h = _h.replace(_b300, "", 1)
    _j = _h.find('<section class="outils"'); assert _j > 0
    _h = _h[:_j] + _b468 + _h[_j:]          # juste après la boîte (avant les outils)
    _j = _h.find('<section class="c"'); assert _j > 0
    _h = _h[:_j] + _b300 + _h[_j:]          # après les outils, avant les guides
    _h = _h.replace("</head>", _ECRAN_CSS + "</head>", 1)
    open(_p, "w").write(_h)

# 3 déc 2026 (Jeremy) : plus de bannières 468x60 et 300x250 dans les pages. Un seul bandeau collé en bas de l'écran
# (créé par /pub.js), vendu 9 € TTC sur le site français (Gumroad wopzpd) et 10 $ sur jetboxmail.com (Gumroad fjaqb).
import re as _re5, glob as _glob5
_RX_SLOT = _re5.compile(r'<div class="pub pub(?:468|300)" data-pub="(?:468|300)">.*?</a></div>\n?', _re5.S)
for _f in _glob5.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    if "/media/" in _f: continue
    _h = open(_f).read(); _n = _RX_SLOT.sub("", _h)
    if _n != _h: open(_f, "w").write(_n)

def _bandeau_page(_f, en):
    _p = os.path.join(ROOT, _f); _t = open(_p).read()
    if 'value="bas"' in _t: return
    if en:
        _t = _t.replace("Advertise on Jetbox Mail: 468x60 and 300x250 banners", "Advertise on Jetbox Mail: sticky bottom banner")
        _t = _re5.sub(r'<p class="lead">Rent a spot.*?</p>', '<p class="lead">Rent the banner that stays at the bottom of the screen for 30 days: $10, one-time payment on Gumroad, no subscription and no renewal. Up to 3 advertisers: banners rotate every 10 seconds. Your banner is shown on both sites, jetboxmail.com (English) and adresse-temporaire.fr (French). Gumroad adds the tax that applies in your country at checkout.</p>', _t, count=1, flags=_re5.S)
        _t = _re5.sub(r'<section class="c"><h2>The ad spots</h2><ul>.*?</ul>', '<section class="c"><h2>The ad spot</h2><ul><li><b>Sticky bottom banner: $10 for 30 days.</b> It stays at the bottom of the screen on every page (home page and guides), on phones and computers, while visitors wait for their codes. Image 320x50 pixels (or 640x100 for sharp screens), shown up to 468 px wide on computers.</li></ul>', _t, count=1, flags=_re5.S)
        _lab = '<label><input type="radio" name="slot" value="bas" checked> <b>Sticky bottom banner, 320x50, $10 for 30 days</b><small id="dispobas">Checking availability...</small></label>'
        _gum = 'GUM={"bas":"https://jeremstyke.gumroad.com/l/fjaqb"}'
    else:
        _t = _t.replace("Annoncer sur adresse-temporaire.fr : bannières 468x60 et 300x250", "Annoncer sur adresse-temporaire.fr : bandeau en bas de l'écran")
        _t = _re5.sub(r'<p class="lead">Louez un emplacement.*?</p>', '<p class="lead">Louez le bandeau qui reste en bas de l\'écran pendant 30 jours : 9 € TTC, paiement unique sur Gumroad, sans abonnement ni renouvellement. Jusqu\'à 3 annonceurs : les bandeaux tournent toutes les 10 secondes. Votre bandeau s\'affiche sur les 2 sites, adresse-temporaire.fr (français) et jetboxmail.com (anglais). Sur Gumroad, le prix est affiché hors TVA (7,50 €) et la TVA est ajoutée au paiement.</p>', _t, count=1, flags=_re5.S)
        _t = _re5.sub(r'<section class="c"><h2>Les emplacements</h2><ul>.*?</ul>', '<section class="c"><h2>L\'emplacement</h2><ul><li><b>Bandeau en bas de l\'écran : 9 € TTC pour 30 jours.</b> Il reste visible en bas de l\'écran sur toutes les pages (accueil et guides), sur téléphone et sur ordinateur, pendant que les visiteurs attendent leurs codes. Image de 320x50 pixels (ou 640x100 pour les écrans haute définition), affichée jusqu\'à 468 px de large sur ordinateur.</li></ul>', _t, count=1, flags=_re5.S)
        _lab = '<label><input type="radio" name="slot" value="bas" checked> <b>Bandeau en bas de l\'écran, 320x50, 9 € TTC pour 30 jours</b><small id="dispobas">Vérification de la disponibilité...</small></label>'
        _gum = 'GUM={"bas":"https://jeremstyke.gumroad.com/l/wopzpd"}'
    _t = _re5.sub(r'<div class="slots">.*?</div>', '<div class="slots">' + _lab + '</div>', _t, count=1, flags=_re5.S)
    _t = _re5.sub(r'GUM=\{[^}]*\}', _gum, _t, count=1)
    _t = _t.replace('DIM={"468":[468,60],"300":[300,250]}', 'DIM={"bas":[320,50]}')
    _t = _t.replace('["468","300"].forEach', '["bas"].forEach').replace('return r?r.value:"468"', 'return r?r.value:"bas"')
    if en:
        _t = _t.replace('" place"+(3-d.pris>1?"s":"")+" libre"+(3-d.pris>1?"s":"")+" of 3 taken: goes live as soon as it is approved."', '" spot"+(3-d.pris>1?"s":"")+" free out of 3: goes live as soon as it is approved."').replace('toLocaleDateString("fr-FR")', 'toLocaleDateString("en-GB")')
    for _x in ('value="468"', 'value="300"', 'fjaqb","300"', '"468":[468'):
        assert _x not in _t, (_f, _x)
    assert 'value="bas"' in _t and '["bas"]' in _t, _f
    open(_p, "w").write(_t)
_bandeau_page("annoncer.html", False)
_bandeau_page("jet/advertise.html", True)

# 3 déc 2026 (Jeremy, 8h24) : plus de vente de pub en direct pour l'instant. Pages annonceurs en veille :
# elles renvoient vers l'accueil (code gardé plus haut pour les rallumer), produits Gumroad wopzpd et fjaqb dépubliés.
_VEILLE = '<!doctype html><html lang="{l}"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=/"><link rel="canonical" href="{u}"><title>{t}</title></head><body><a href="/">{t}</a></body></html>\n'
open(os.path.join(ROOT, "annoncer.html"), "w").write(_VEILLE.format(l="fr", u="https://adresse-temporaire.fr/", t="adresse-temporaire.fr"))
open(os.path.join(ROOT, "jet/advertise.html"), "w").write(_VEILLE.format(l="en", u="https://jetboxmail.com/", t="jetboxmail.com"))
for _sm in ("sitemap.xml", "jet/sitemap.xml"):
    _p = os.path.join(ROOT, _sm)
    if os.path.exists(_p):
        _s = open(_p).read(); _n = _re5.sub(r'<url><loc>[^<]*(?:annoncer|advertise)\.html</loc>.*?</url>\s*', "", _s, flags=_re5.S)
        if _n != _s: open(_p, "w").write(_n)

# 3 déc 2026 (Jeremy) : bandeau de consentement (CMP InMobi Choice fourni par The Moneytizer, TCF 2.3), obligatoire
# pour leurs pubs. Sur toutes les pages françaises (pas jetboxmail.com), en premier dans le <head>. Code dans cmp.html.
_CMP = open(os.path.join(ROOT, "cmp-snippet.txt")).read().strip()
for _f in _glob5.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    _r = os.path.relpath(_f, ROOT)
    if _r.startswith("media/"): continue  # 3 déc 8h31 (Jeremy) : aussi sur jetboxmail.com
    _h = open(_f).read()
    if "InMobi Choice" in _h or "<head>" not in _h: continue
    _h = _h.replace("<head>", "<head>" + _CMP, 1)
    open(_f, "w").write(_h)

# 3 déc 2026 (Jeremy, 8h33 : « pour les 2 sites supprime la PWA ») : plus d'appli installable. Plus de manifeste,
# plus de bouton ni d'encart « Installez l'appli », plus de tuile Appli. Le service worker (sw.js, écrit à la main)
# ne sert plus qu'aux alertes et vide les anciens caches.
_RX_PWA = [
    (_re5.compile(r'<link rel="manifest"[^>]*>'), ""),
    (_re5.compile(r'<script>if\("serviceWorker"in navigator\)addEventListener\("load",function\(\)\{navigator\.serviceWorker\.register\("/sw\.js"\)\.catch\(function\(\)\{\}\)\}\)</script>'), ""),
    (_re5.compile(r'<aside class="tgx app" id="appx">.*?</aside>', _re5.S), ""),
    (_re5.compile(r'<div class="iban" id="iban".*?id="ibanx"[^>]*>[^<]*</button></div>', _re5.S), ""),
    (_re5.compile(r'<button class="outil" id="o-app".*?</button>', _re5.S), ""),
]
for _f in _glob5.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    if "/media/" in _f: continue
    _h = open(_f).read(); _n = _h
    for _rx, _to in _RX_PWA: _n = _rx.sub(_to, _n)
    _n = _n.replace(" Sur iPhone, installez d'abord le site comme une appli.", "").replace(" On iPhone, install the site as an app first.", "")
    if _n != _h: open(_f, "w").write(_n)
for _m in ("site.webmanifest", "jet/site.webmanifest"):
    if os.path.exists(os.path.join(ROOT, _m)): os.remove(os.path.join(ROOT, _m))
# Sans PWA, l'iPhone ne peut plus recevoir les alertes du site : on propose le bot Telegram à la place.
for _f, _a, _b in (("index.html", "Sur iPhone : touchez Partager puis « Sur l'écran d'accueil », ouvrez l'appli et activez les alertes.", "Sur iPhone, les alertes du site ne sont pas disponibles : recevez vos codes dans Telegram avec le bot @JetboxMailBot."), ("jet/index.html", "On iPhone: tap Share, then Add to Home Screen, open the app and turn alerts on.", "On iPhone, site alerts are not available: get your codes in Telegram with the @JetboxMailBot bot.")):
    _p = os.path.join(ROOT, _f); _h = open(_p).read()
    if _a in _h: open(_p, "w").write(_h.replace(_a, _b))

# 3 déc 2026 (Jeremy) : plus de Pro, tout est gratuit avec un compte gratuit (jusqu'à 100 adresses privées, messages gardés
# 30 jours sur une adresse privée, transfert vers sa vraie boîte). Produit Gumroad pawfws dépublié. Plus tard : offre « sans pub »
# à 1 € (fr) et 1 $ (en), quand les pubs The Moneytizer seront en place (le serveur renvoie déjà noads).
_NOPRO = [
 ('10 jours, avec ou sans compte, et 30 jours en Pro. Les pièces jointes sont gardées 24 heures (30 jours en Pro). Ensuite, ils sont supprimés définitivement.',
  '10 jours sur une adresse publique, 30 jours sur une adresse privée (compte gratuit). Les pièces jointes sont gardées 24 heures sur une adresse publique, et avec le message sur une adresse privée. Ensuite, ils sont supprimés définitivement.'),
 ('"Le compte gratuit permet 1 adresse. Passez Pro (1 € TTC pour 1 an) pour en avoir jusqu\'à 100."',
  'ERR.limit'),
 ('.toggle("pro",!!(a&&a.premium))',
  '.toggle("pro",!!(a&&a.noads))'),
 ('il est conservé 10 jours (compte gratuit) ou 30 jours (Premium), puis supprimé définitivement.',
  'il est conservé 30 jours, puis supprimé définitivement.'),
 ('Avec le compte gratuit, une adresse réservée qui ne reçoit',
  'Une adresse réservée qui ne reçoit'),
 ('Messages received on an address are kept 10 days, or 30 days for Pro accounts, then permanently deleted.',
  'Messages received on a public address are kept 10 days, and 30 days on a reserved address (free account), then permanently deleted.'),
 ('<p>10 jours, avec ou sans compte, et 30 jours avec le Pro. Les pièces jointes sont effacées au bout de 24 heures (30 jours en Pro).</p>',
  '<p>10 jours sur une adresse publique, 30 jours sur une adresse privée réservée avec un compte gratuit. Sur une adresse publique, les pièces jointes sont effacées au bout de 24 heures.</p>'),
 ("<p>Oui : le Pro d'adresse-temporaire.fr garde les messages 30 jours.",
  "<p>Oui : avec un compte gratuit, une adresse privée d'adresse-temporaire.fr garde ses messages 30 jours."),
 ('les messages restent 10 jours sans compte comme avec un compte gratuit qui réserve votre adresse, et 30 jours avec le Pro.',
  'les messages restent 10 jours sans compte, et 30 jours sur une adresse privée réservée avec un compte gratuit.'),
 ("<p>Sans compte, les messages restent 10 jours. Pour aller jusqu'à 30 jours, passez Pro ; pour une adresse privée, réservez-la avec un compte gratuit.</p>",
  "<p>Sans compte, les messages restent 10 jours. Pour aller jusqu'à 30 jours, réservez votre adresse avec un compte gratuit : elle devient privée.</p>"),
 ("Votre adresse est alors réservée et privée, et les messages restent 10 jours. Le Pro garde les messages 30 jours et permet jusqu'à 100 adresses.</p>",
  "Votre adresse est alors réservée et privée, et les messages restent 30 jours. Vous pouvez réserver jusqu'à 100 adresses, gratuitement.</p>"),
 ('<td>10 jours sans compte comme avec un compte gratuit, 30 jours avec le Pro</td>',
  '<td>10 jours sans compte, 30 jours sur une adresse privée (compte gratuit)</td>'),
 ('10 jours ici, contre 8 chez Yopmail, et 30 jours avec le Pro.</li>',
  '10 jours ici, contre 8 chez Yopmail, et 30 jours sur une adresse privée, gratuitement.</li>'),
 ('<td>30 jours (Pro)</td>',
  '<td>30 jours (compte gratuit)</td>'),
 ('<td>Pro, $1 for 1 year</td>',
  '<td>Free, up to 100 addresses</td>'),
 ("avec ou sans compte. Avec le Pro (1 € TTC pour un an, sans renouvellement), ils sont gardés <strong>30 jours</strong> et vous pouvez avoir jusqu'à 100 adresses privées.</p>",
  "sur une adresse publique. Avec un compte gratuit, ils sont gardés <strong>30 jours</strong> sur vos adresses privées, et vous pouvez en avoir jusqu'à 100.</p>"),
 ('<p>Le Pro garde les messages 30 jours. Au-delà',
  '<p>Avec un compte gratuit, une adresse privée garde ses messages 30 jours. Au-delà'),
 ('Le compte gratuit ajoute une adresse réservée et privée.</p>',
  "Le compte, gratuit lui aussi, ajoute jusqu'à 100 adresses réservées et privées.</p>"),
 ('$("o-alerte").onclick=function(){var b=$("push");if(b&&!b.hidden){b.click();$("o-alerte-d").textContent="Alertes activées ou en cours d\'activation : acceptez la demande du navigateur."}else $("o-alerte-d").textContent="Votre navigateur ne permet pas les alertes ici."};',
  '$("o-alerte").onclick=function(){var d=$("o-alerte-d");if(!("PushManager"in window&&"serviceWorker"in navigator&&"Notification"in window)||/iP(hone|ad|od)/.test(navigator.userAgent)){d.textContent="Sur iPhone, les alertes du site ne sont pas disponibles : recevez vos codes dans Telegram avec le bot @JetboxMailBot (tuile Telegram).";return}var b=$("push");if(b&&b.click){b.click();d.textContent="Acceptez la demande du navigateur pour recevoir les alertes.";var m=$("pushmsg");if(m&&m.nodeType)new MutationObserver(function(){if(m.textContent)d.textContent=m.textContent}).observe(m,{childList:true,characterData:true,subtree:true})}else d.textContent="Votre navigateur ne permet pas les alertes ici."};'),
 ('$("o-alerte").onclick=function(){var b=$("push");if(b&&!b.hidden){b.click();$("o-alerte-d").textContent="Alerts are on, or being turned on: accept the browser prompt."}else $("o-alerte-d").textContent="Your browser does not allow alerts here."};',
  '$("o-alerte").onclick=function(){var d=$("o-alerte-d");if(!("PushManager"in window&&"serviceWorker"in navigator&&"Notification"in window)||/iP(hone|ad|od)/.test(navigator.userAgent)){d.textContent="On iPhone, site alerts are not available: get your codes in Telegram with the @JetboxMailBot bot (Telegram tile).";return}var b=$("push");if(b&&b.click){b.click();d.textContent="Accept the browser prompt to get alerts.";var m=$("pushmsg");if(m&&m.nodeType)new MutationObserver(function(){if(m.textContent)d.textContent=m.textContent}).observe(m,{childList:true,characterData:true,subtree:true})}else d.textContent="Your browser does not allow alerts here."};'),
 ('function showBan(){if(standalone||banOff)return;',
  'function showBan(){if(standalone||banOff||!document.getElementById("iban"))return;'),
 ("Le compte gratuit ajoute une adresse réservée et privée. Le Pro, à 1 € TTC pour 1 an sans renouvellement, en permet jusqu'à 100, garde les messages 30 jours et les transfère vers votre vraie boîte.",
  "Le compte, gratuit lui aussi, permet de réserver jusqu'à 100 adresses privées et garde leurs messages 30 jours. Le Pro, à 1 € TTC pour 1 an sans renouvellement, transfère vos messages vers votre vraie boîte mail et retire la pub."),
 ('<b>Pro à 1 € TTC</b><span id="o-pro-d">1 an, sans pub, messages gardés 30 jours.</span>',
  '<b>Pro à 1 € TTC</b><span id="o-pro-d">1 an : transfert vers votre boîte mail, sans pub.</span>'),
 ('<p>100 adresses privées, messages gardés 30 jours et transférés vers votre vraie boîte. Paiement unique',
  '<p>Vos messages transférés vers votre vraie boîte mail, et plus aucune pub. Paiement unique'),
 ('100 adresses privées, messages gardés 30 jours, transfert vers votre vraie boîte.</p>',
  'Transfert vers votre vraie boîte mail et plus aucune pub.</p>'),
 ('messages gardés "+(acct.premium?"30 jours":"10 jours")',
  'messages gardés "+"30 jours"'),
 ('<b>Pro, $1 for 1 year</b><span id="o-pro-d">No ads, messages kept 30 days, 100 addresses.</span>',
  '<b>Pro, $1 for 1 year</b><span id="o-pro-d">Forwarding to your real inbox, no ads.</span>'),
 ('DOM="jetboxmail.com",GUM="https://jeremstyke.gumroad.com/l/pawfws"',
  'DOM="jetboxmail.com",GUM="https://jeremstyke.gumroad.com/l/iwzcsc"'),
 ('<a id="gopro" href="#" hidden></a>',
  '<a class="btn prem" id="gopro" href="#" target="_blank" rel="noopener">Go Pro: $1 for 1 year</a><p class="sm" id="gonote" style="margin:6px 0 0;color:#4a5672">One-time payment on Gumroad, no renewal. Forwarding to your real inbox and no ads.</p>'),
 ('var g=$("gopro");g.style.display="none";',
  'var g=$("gopro");g.style.display=acct.premium?"none":"block";if($("gonote"))$("gonote").style.display=acct.premium?"none":"block";'),
 ('messages kept "+(acct.premium?"30 days":"10 days")',
  'messages kept "+"30 days"'),
 ("est libérée et peut être reprise par quelqu'un d'autre ; en Premium, vos adresses restent à vous tant que l'abonnement est actif. En Premium, les pièces jointes sont conservées avec le message, et si vous l'activez,",
  "est libérée et peut être reprise par quelqu'un d'autre. Sur une adresse réservée, les pièces jointes sont conservées avec le message, et avec le Pro, si vous l'activez,"),
 ('vos adresses réservées et la date de fin de votre Premium, tant que le compte existe.',
  'vos adresses réservées et la date de fin de votre Pro, tant que le compte existe.'),
 (' Le Premium acheté dans le bot est payé en étoiles Telegram, géré par Telegram.',
  ''),
 ('<li>Les messages reçus sont effacés automatiquement : 10 jours sans compte comme avec le compte gratuit, 30 jours avec le Pro.</li>',
  '<li>Les messages reçus sont effacés automatiquement : 10 jours sur une adresse publique, 30 jours sur une adresse privée (compte gratuit).</li>'),
 ('With a free account, one address is reserved and private; a reserved address that receives no message for 30 days is released. With Pro, you can reserve up to 100 addresses, attachments are kept with the message and, if you turn it on,',
  'With a free account, you can reserve up to 100 private addresses; a reserved address that receives no message for 30 days is released. On a reserved address, attachments are kept with the message and, with Pro, if you turn it on,'),
 ('<h2>What Pro adds</h2>\n<p>Pro costs $1 for a whole year, paid once, with no renewal. It adds up to 100 private addresses, messages kept 30 days, forwarding to your real inbox, and no ads. You do not need it to use the site.</p>',
  '<h2>What a free account and Pro add</h2>\n<p>A free account costs nothing either. It adds up to 100 private addresses and messages kept 30 days. Pro costs $1 for a whole year, paid once, with no renewal: it adds forwarding to your real inbox and removes ads. You do not need either to use the site.</p>'),
 ('<li><strong>Free account:</strong> one private, reserved address, messages kept 10 days, plus alerts on Telegram. The address is released after 30 days without any message.</li>\n<li><strong>Pro ($1 for 1 year, one-time payment):</strong> up to 100 private addresses, messages kept 30 days, attachments up to 10 MB, and forwarding to your real inbox or an email alert, up to 30 per day.</li>',
  '<li><strong>Free account:</strong> up to 100 private, reserved addresses, messages kept 30 days, attachments up to 10 MB, plus alerts on Telegram. An address is released after 30 days without any message.</li>\n<li><strong>Pro ($1 for 1 year, one-time payment):</strong> forwarding to your real inbox or an email alert, up to 30 per day, and no ads.</li>'),
 ('<li><strong>Free account:</strong> one private address, messages kept 10 days, and an alert on Telegram for each new message if you want it.</li>\n<li><strong>Pro ($1 for 1 year, one-time payment):</strong> up to 100 private addresses, messages kept 30 days, attachments up to 10 MB, and forwarding to your real inbox if you choose.</li>',
  '<li><strong>Free account:</strong> up to 100 private addresses, messages kept 30 days, attachments up to 10 MB, and an alert on Telegram for each new message if you want it.</li>\n<li><strong>Pro ($1 for 1 year, one-time payment):</strong> forwarding to your real inbox if you choose, and no ads.</li>'),
 ('A free account adds one private address. Pro is optional and only matters if you want many addresses, longer storage or forwarding.</p>',
  'A free account adds private addresses and longer storage. Pro is optional: it adds forwarding to your real inbox and removes ads.</p>'),
 ('<tr><td>Reserved addresses</td><td>0</td><td>1</td><td>Up to 100</td></tr>\n<tr><td>How long messages stay</td><td>10 days</td><td>10 days</td><td>30 days</td></tr>',
  '<tr><td>Reserved addresses</td><td>0</td><td>Up to 100</td><td>Up to 100</td></tr>\n<tr><td>How long messages stay</td><td>10 days</td><td>30 days</td><td>30 days</td></tr>'),
 ('<h3>Do I need Pro to keep my address?</h3>\n<p>No. The free account already gives you one private address. Pro is for people who want several addresses, 30 days of storage, attachments or forwarding.</p>',
  '<h3>Do I need Pro to keep my address?</h3>\n<p>No. The free account already gives you up to 100 private addresses, 30 days of storage and attachments. Pro only adds forwarding to your real inbox and removes ads.</p>'),
 ('<td>Jetbox Mail Pro ($1 for 1 year)</td><td>30 days</td><td>Many addresses, longer trials, forwarding</td>',
  '<td>Jetbox Mail Pro ($1 for 1 year)</td><td>30 days</td><td>Forwarding to your real inbox, no ads</td>'),
 ('<td>Jetbox Mail, free account</td><td>10 days, private inbox</td>',
  '<td>Jetbox Mail, free account</td><td>30 days, private inbox</td>'),
 ('A free account reserves one address; Pro ($1 for 1 year) lets you reserve up to 100.</p>',
  'A free account lets you reserve up to 100 addresses.</p>'),
 ('Private, reserved addresses are limited to 1 for free and 100 with Pro.</p>',
  'Private, reserved addresses are limited to 100 per free account.</p>'),
 ('<p>Messages are kept 10 days, with or without a free account. Pro keeps them 30 days.</p>',
  '<p>Messages are kept 10 days on a public address, and 30 days on a private address reserved with a free account.</p>'),
 ('messages are erased after 10 days (30 days with Pro)',
  'messages are erased after 10 days (30 days on a private address)'),
 (' Pro addresses do not have that limit while your plan is active.</p>',
  '</p>'),
]
_RX_NOPRO = []
_nopro_vus = set()
for _f in _glob5.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    if "/media/" in _f: continue
    _h = open(_f).read(); _n = _h
    for _a, _b in _NOPRO:
        if _a in _n: _n = _n.replace(_a, _b); _nopro_vus.add(_a)
    for _rx in _RX_NOPRO: _n = _rx.sub("", _n)
    if _n != _h: open(_f, "w").write(_n)
_manque = [a[:60] for a, b in _NOPRO if a not in _nopro_vus]
if _manque: print("NOPRO non trouvés :", _manque)
# page de retour Gumroad du Pro : vers l'accueil dans la bonne langue
open(os.path.join(ROOT, "pro.html"), "w").write('<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex"><script>location.replace(/^fr/i.test(navigator.language||"")?"https://adresse-temporaire.fr/?pro=1":"https://jetboxmail.com/?pro=1")</script></head><body><a href="https://adresse-temporaire.fr/?pro=1">adresse-temporaire.fr</a></body></html>\n')

# 3 déc 2026 (Jeremy, 11h29) : compte gratuit = 1 adresse privée (messages 30 jours) ; Pro 1 € / 1 $ = 100 adresses, transfert, sans pub.
_UNE = [
 ("Le compte, gratuit lui aussi, permet de réserver jusqu'à 100 adresses privées et garde leurs messages 30 jours. Le Pro, à 1 € TTC pour 1 an sans renouvellement, transfère vos messages vers votre vraie boîte mail et retire la pub.",
  "Le compte, gratuit lui aussi, réserve une adresse privée et garde ses messages 30 jours. Le Pro, à 1 € TTC pour 1 an sans renouvellement, permet jusqu'à 100 adresses, transfère vos messages vers votre vraie boîte mail et retire la pub."),
 ("sur vos adresses privées, et vous pouvez en avoir jusqu'à 100.", "sur votre adresse privée. Le Pro (1 € TTC pour un an) permet jusqu'à 100 adresses."),
 ("Vous pouvez réserver jusqu'à 100 adresses, gratuitement.", "Le Pro (1 € TTC pour un an) permet jusqu'à 100 adresses."),
 ("Le compte, gratuit lui aussi, ajoute jusqu'à 100 adresses réservées et privées.", "Le compte, gratuit lui aussi, ajoute une adresse réservée et privée (jusqu'à 100 avec le Pro, 1 € TTC pour un an)."),
 ("With a free account, you can reserve up to 100 private addresses;", "With a free account, you can reserve one private address (up to 100 with Pro);"),
 ("It adds up to 100 private addresses and messages kept 30 days. Pro costs $1 for a whole year, paid once, with no renewal: it adds forwarding to your real inbox and removes ads.",
  "It adds one private address and messages kept 30 days. Pro costs $1 for a whole year, paid once, with no renewal: it adds up to 100 addresses, forwarding to your real inbox, and removes ads."),
 ("<td>Free, up to 100 addresses</td>", "<td>1 free, up to 100 with Pro ($1 a year)</td>"),
 ("<strong>Free account:</strong> up to 100 private, reserved addresses,", "<strong>Free account:</strong> one private, reserved address,"),
 ("<strong>Free account:</strong> up to 100 private addresses,", "<strong>Free account:</strong> one private address,"),
 ("The free account already gives you up to 100 private addresses, 30 days of storage and attachments. Pro only adds forwarding to your real inbox and removes ads.",
  "The free account already gives you one private address, 30 days of storage and attachments. Pro adds up to 100 addresses, forwarding to your real inbox, and removes ads."),
 ("A free account lets you reserve up to 100 addresses.", "A free account reserves one address; Pro ($1 for 1 year) lets you reserve up to 100."),
 ('acct&&acct.premium?ERR.limit:ERR.limit', 'acct&&acct.premium?ERR.limit:"Le compte gratuit permet 1 adresse privée. Passez Pro (1 € TTC pour 1 an) pour en avoir jusqu\'à 100."'),
 ('acct&&acct.premium?ERR.limit:"The free account allows 1 address."', 'acct&&acct.premium?ERR.limit:"The free account allows 1 private address. Go Pro ($1 for 1 year) for up to 100."'),
]
_UNE += [
 ("<strong>Pro ($1 for 1 year, one-time payment):</strong> forwarding", "<strong>Pro ($1 for 1 year, one-time payment):</strong> up to 100 private addresses, forwarding"),
 ("no renewal. Forwarding to your real inbox and no ads.", "no renewal. Up to 100 private addresses, forwarding to your real inbox and no ads."),
 ("Transfert vers votre vraie boîte mail et plus aucune pub.", "Jusqu'à 100 adresses privées, transfert vers votre vraie boîte mail et plus aucune pub."),
 ('id="o-pro-d">1 an : transfert vers votre boîte mail, sans pub.', 'id="o-pro-d">100 adresses, transfert vers votre boîte mail, sans pub.'),
 ('id="o-pro-d">Forwarding to your real inbox, no ads.', 'id="o-pro-d">100 addresses, forwarding to your real inbox, no ads.'),
]
import glob as _g1
_vu = set()
for _f in _g1.glob("**/*.html", recursive=True):
    if _f.startswith("media/"): continue
    _h = open(_f, encoding="utf-8").read(); _h0 = _h
    for _a, _b in _UNE:
        if _a in _h: _h = _h.replace(_a, _b); _vu.add(_a)
    if _h != _h0: open(_f, "w", encoding="utf-8").write(_h)
_manq = [a[:50] for a, b in _UNE if a not in _vu]
if _manq: print("UNE non trouvés", _manq)

# 3 déc 2026 (Jeremy, 11h42) : compte gratuit = messages gardés 10 jours ; Pro = 30 jours.
_DIX = [
 ("Sur une adresse réservée, il est conservé 30 jours, puis supprimé définitivement.", "Sur une adresse réservée, il est conservé 10 jours (30 jours avec le Pro), puis supprimé définitivement."),
 ("10 jours sur une adresse publique, 30 jours sur une adresse privée (compte gratuit).", "10 jours sur une adresse publique ou privée (compte gratuit), 30 jours avec le Pro."),
 ("réserve une adresse privée et garde ses messages 30 jours. Le Pro, à 1 € TTC pour 1 an sans renouvellement, permet jusqu'à 100 adresses,", "réserve une adresse privée, que vous seul pouvez ouvrir. Le Pro, à 1 € TTC pour 1 an sans renouvellement, permet jusqu'à 100 adresses, garde les messages 30 jours,"),
 ("10 jours sans compte, 30 jours sur une adresse privée (compte gratuit)", "10 jours, ou 30 jours avec le Pro"),
 ("10 jours ici, contre 8 chez Yopmail, et 30 jours sur une adresse privée, gratuitement.", "10 jours ici, contre 8 chez Yopmail, et 30 jours avec le Pro (1 € par an)."),
 ("Avec un compte gratuit, une adresse privée garde ses messages 30 jours.", "Avec le Pro (1 € TTC pour un an), vos adresses privées gardent leurs messages 30 jours."),
 ("10 jours sur une adresse publique, 30 jours sur une adresse privée réservée avec un compte gratuit.", "10 jours, avec ou sans compte gratuit, et 30 jours avec le Pro."),
 ("Oui : avec un compte gratuit, une adresse privée d'adresse-temporaire.fr garde ses messages 30 jours.", "Oui : avec le Pro (1 € TTC pour un an), une adresse privée d'adresse-temporaire.fr garde ses messages 30 jours."),
 ("Votre adresse est alors réservée et privée, et les messages restent 30 jours.", "Votre adresse est alors réservée et privée, et les messages restent 10 jours (30 avec le Pro)."),
 ("<td>30 jours (compte gratuit)</td>", "<td>30 jours (Pro)</td>"),
 ("Pour aller jusqu'à 30 jours, réservez votre adresse avec un compte gratuit : elle devient privée.", "Pour aller jusqu'à 30 jours, passez au Pro (1 € TTC pour un an)."),
 ("les messages restent 10 jours sans compte, et 30 jours sur une adresse privée réservée avec un compte gratuit.", "les messages restent 10 jours, et 30 jours avec le Pro."),
 ("Avec un compte gratuit, ils sont gardés <strong>30 jours</strong> sur votre adresse privée.", "Avec le Pro, ils sont gardés <strong>30 jours</strong>."),
 ("and 30 days on a reserved address (free account), then permanently deleted.", "10 days on a reserved address (free account) and 30 days with Pro, then permanently deleted."),
 ("It adds one private address and messages kept 30 days. Pro costs $1 for a whole year, paid once, with no renewal: it adds up to 100 addresses,", "It adds one private address that only you can open. Pro costs $1 for a whole year, paid once, with no renewal: it adds up to 100 addresses, messages kept 30 days,"),
 ("one private, reserved address, messages kept 30 days,", "one private, reserved address, messages kept 10 days,"),
 ("one private address, messages kept 30 days,", "one private address, messages kept 10 days,"),
 ("Messages are kept 10 days on a public address, and 30 days on a private address reserved with a free account.", "Messages are kept 10 days, with or without a free account, and 30 days with Pro."),
 ("The free account already gives you one private address, 30 days of storage and attachments. Pro adds up to 100 addresses,", "The free account already gives you one private address, 10 days of storage and attachments. Pro adds up to 100 addresses, 30 days of storage,"),
 ("messages are erased after 10 days (30 days on a private address)", "messages are erased after 10 days (30 days with Pro)"),
 ("<td>30 days, private inbox</td>", "<td>10 days, private inbox</td>"),
 ("<td>Reserved addresses</td><td>0</td><td>Up to 100</td><td>Up to 100</td></tr>", "<td>Reserved addresses</td><td>0</td><td>1</td><td>Up to 100</td></tr>"),
 ("<td>How long messages stay</td><td>10 days</td><td>30 days</td><td>30 days</td>", "<td>How long messages stay</td><td>10 days</td><td>10 days</td><td>30 days</td>"),
 ('", messages gardés "+"30 jours"', '", messages gardés "+(acct.premium?"30 jours":"10 jours")'),
 ('", messages kept "+"30 days"', '", messages kept "+(acct.premium?"30 days":"10 days")'),
 ("Jusqu'à 100 adresses privées, transfert vers votre vraie boîte mail et plus aucune pub.", "Jusqu'à 100 adresses privées, messages gardés 30 jours, transfert vers votre vraie boîte mail et plus aucune pub."),
 ("Up to 100 private addresses, forwarding to your real inbox and no ads.", "Up to 100 private addresses, messages kept 30 days, forwarding to your real inbox and no ads."),
]
_vu = set()
for _f in _g1.glob("**/*.html", recursive=True):
    if _f.startswith("media/"): continue
    _h = open(_f, encoding="utf-8").read(); _h0 = _h
    for _a, _b in _DIX:
        if _a in _h: _h = _h.replace(_a, _b); _vu.add(_a)
    if _h != _h0: open(_f, "w", encoding="utf-8").write(_h)
_manq = [a[:50] for a, b in _DIX if a not in _vu]
if _manq: print("DIX non trouvés", _manq)

# 3 déc 2026 : le lien ?pro=1 (mail de bienvenue, Gumroad, pro.html) ouvre la fenêtre du compte, comme ?compte=1
for _f in ["index.html", "jet/index.html"]:
    _h = open(_f, encoding="utf-8").read()
    if "if(/[?&]compte=1/.test(location.search))openDlg();" not in _h: print("PROLIEN non trouvé", _f)
    _h = _h.replace("if(/[?&]compte=1/.test(location.search))openDlg();", "if(/[?&](compte|pro)=1/.test(location.search))openDlg();")
    open(_f, "w", encoding="utf-8").write(_h)

# 3 déc 2026 : fenêtre « Mon compte » non connectée : dire ce que donnent le gratuit et le Pro
_OFF = [("index.html", '<div class="db" id="s1"><p>Recevez un code par e-mail pour vous connecter. Pas de mot de passe.</p>',
  '<div class="db" id="s1"><p>Recevez un code par e-mail pour vous connecter. Pas de mot de passe.</p><ul class="sm" style="margin:0 0 12px;padding-left:18px;color:#4a5672;line-height:1.5"><li><b>Gratuit</b> : 1 adresse privée, que vous seul pouvez ouvrir.</li><li><b>Pro, 1 € TTC par an</b> : 100 adresses, messages gardés 30 jours, transfert vers votre boîte mail, sans pub.</li></ul>'),
 ("jet/index.html", '<div class="db" id="s1"><p>Get a code by email to sign in. No password.</p>',
  '<div class="db" id="s1"><p>Get a code by email to sign in. No password.</p><ul class="sm" style="margin:0 0 12px;padding-left:18px;color:#4a5672;line-height:1.5"><li><b>Free</b>: 1 private address that only you can open.</li><li><b>Pro, $1 a year</b>: 100 addresses, messages kept 30 days, forwarding to your inbox, no ads.</li></ul>')]
for _f, _a, _b in _OFF:
    _h = open(_f, encoding="utf-8").read()
    if _a not in _h: print("OFFRE non trouvée", _f)
    open(_f, "w", encoding="utf-8").write(_h.replace(_a, _b))

# 3 déc 2026 : « Me déconnecter » et « Supprimer mon compte » collés : sur une ligne à part, bien séparés
for _f, _o, _d in [("index.html", "Me déconnecter", "Supprimer mon compte"), ("jet/index.html", "Sign out", "Delete my account")]:
    _h = open(_f, encoding="utf-8").read()
    _a = f'<button class="link sm out" id="logout" type="button">{_o}</button><button class="link sm out" id="delacct" type="button" style="color:#b3261e">{_d}</button>'
    _b = f'<div style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;margin-top:14px;padding-top:12px;border-top:1px solid #dde3ef"><button class="link sm out" id="logout" type="button" style="margin:0">{_o}</button><button class="link sm out" id="delacct" type="button" style="color:#b3261e;margin:0">{_d}</button></div>'
    if _a not in _h: print("BOUTONS non trouvés", _f)
    open(_f, "w", encoding="utf-8").write(_h.replace(_a, _b))

# 3 déc 2026 (Jeremy, 13h41) : le transfert vers sa boîte mail est visible pour les comptes gratuits, mais verrouillé (Pro)
_FWDLOCK = [
 ("index.html", 'se.onchange=function(){post("/fwd",{addr:a,mode:se.value}).then(function(j){if(j.email){acct=j}})};li.appendChild(se)}',
  'se.onchange=function(){post("/fwd",{addr:a,mode:se.value}).then(function(j){if(j.email){acct=j}})};li.appendChild(se)}else{var lk=document.createElement("button");lk.type="button";lk.className="fwdlock";lk.textContent="\\u{1F512} Transfert vers ma boîte mail";lk.onclick=function(){$("fwdn").textContent="Le transfert vers "+acct.email+" est réservé au Pro : 1 € TTC pour 1 an, sans renouvellement.";var g=document.getElementById("gopro");if(g&&g.scrollIntoView)g.scrollIntoView({behavior:"smooth",block:"center"})};var l2=document.createElement("li");l2.style.cssText="display:block;border:0;padding:0 0 10px;margin:0";l2.appendChild(lk);ul.appendChild(li);li=l2}'),
 ("jet/index.html", 'se.onchange=function(){post("/fwd",{addr:a,mode:se.value}).then(function(j){if(j.email){acct=j}})};li.appendChild(se)}',
  'se.onchange=function(){post("/fwd",{addr:a,mode:se.value}).then(function(j){if(j.email){acct=j}})};li.appendChild(se)}else{var lk=document.createElement("button");lk.type="button";lk.className="fwdlock";lk.textContent="\\u{1F512} Forward to my inbox";lk.onclick=function(){$("fwdn").textContent="Forwarding to "+acct.email+" is a Pro feature: $1 for 1 year, no renewal.";var g=document.getElementById("gopro");if(g&&g.scrollIntoView)g.scrollIntoView({behavior:"smooth",block:"center"})};var l2=document.createElement("li");l2.style.cssText="display:block;border:0;padding:0 0 10px;margin:0";l2.appendChild(lk);ul.appendChild(li);li=l2}'),
]
for _f, _a, _b in _FWDLOCK:
    _h = open(_f, encoding="utf-8").read()
    if _a not in _h: print("FWDLOCK non trouvé", _f)
    _h = _h.replace(_a, _b).replace("</style>", ".fwdlock{display:block;width:100%;margin:0;text-align:left;font:600 13px \"Public Sans\",sans-serif;color:#4a5672;background:var(--card);border:1px dashed var(--line);border-radius:4px;padding:7px 10px;cursor:pointer}</style>", 1)
    open(_f, "w", encoding="utf-8").write(_h)

# 3 déc 2026 : extension Chrome publiée (Jetbox Mail, une seule extension). Sur ordinateur, la tuile Extension remplace Favoris ; lien en pied de page.
_EXT = "https://chromewebstore.google.com/detail/adgoombmenkgkbgmiepihfhfepmkplok"
_EXT_IC = '<span class="o-ic"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.44 7.85c-.05.32.06.65.29.88l1.57 1.57c.47.47.7 1.09.7 1.7s-.23 1.23-.7 1.7l-1.61 1.61a.98.98 0 0 1-.84.28c-.47-.07-.8-.48-.97-.93a2.5 2.5 0 1 0-3.21 3.22c.45.16.85.5.92.96a.98.98 0 0 1-.27.84l-1.61 1.61a2.4 2.4 0 0 1-1.7.7 2.4 2.4 0 0 1-1.71-.7l-1.57-1.57a1.03 1.03 0 0 0-.87-.29c-.5.07-.84.5-1.02.97a2.5 2.5 0 1 1-3.24-3.24c.46-.18.9-.53.97-1.02a1.03 1.03 0 0 0-.29-.87l-1.57-1.57A2.4 2.4 0 0 1 2 12c0-.62.24-1.23.7-1.7l1.53-1.53c.24-.24.58-.35.92-.3.51.07.88.52 1.07 1a2.5 2.5 0 1 0 3.26-3.26c-.48-.2-.93-.56-1.01-1.07-.05-.34.06-.68.3-.92l1.53-1.52A2.4 2.4 0 0 1 12 2c.62 0 1.23.24 1.7.7l1.57 1.57c.23.23.56.34.88.29.49-.07.84-.5 1.02-.97a2.5 2.5 0 1 1 3.24 3.24c-.47.18-.9.53-.97 1.02Z"/></svg></span>'
_FL = '<span class="o-fl" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h13M13 6l6 6-6 6"/></svg></span>'
_EXTCSS = "#o-ext{display:none}@media (min-width:760px) and (hover:hover){#o-ext{display:flex}#o-fav{display:none}}"
for _f, _lg, _t, _d, _ft in [("index.html", "fr", "Extension Chrome", "Votre mail jetable en un clic, sur ordinateur.", "Extension Chrome"),
                             ("jet/index.html", "en", "Chrome extension", "Your temp mail in one click, on desktop.", "Chrome extension")]:
    _h = open(_f, encoding="utf-8").read()
    _tile = f'<a class="outil" id="o-ext" href="{_EXT}?hl={_lg}" target="_blank" rel="noopener">{_EXT_IC}<span class="o-tx"><b>{_t}</b><span>{_d}</span></span>{_FL}</a>'
    _k = '<a class="outil" id="o-tg"'
    if _k not in _h or 'id="o-ext"' in _h: print("EXT tuile ?", _f)
    _h = _h.replace(_k, _tile + _k, 1).replace("</style>", _EXTCSS + "</style>", 1)
    open(_f, "w", encoding="utf-8").write(_h)
import glob as _g2
for _f in _g2.glob("**/*.html", recursive=True):
    if _f.startswith("media/"): continue
    _h = open(_f, encoding="utf-8").read(); _h0 = _h
    if 'id="f-ext"' in _h: continue
    _en = _f.startswith("jet/")
    _a = '<div class="fl"><a href="/blog/">' if not _en else '<div class="fl"><a href="/guides/">'
    if _a not in _h: continue
    _h = _h.replace(_a, f'<div class="fl"><a id="f-ext" href="{_EXT}?hl={"en" if _en else "fr"}" target="_blank" rel="noopener">{"Chrome extension" if _en else "Extension Chrome"}</a>' + _a[len('<div class="fl">'):], 1)
    open(_f, "w", encoding="utf-8").write(_h)

# 3 déc 2026 (Jeremy, 15h36) : si aucun mail n'arrive 2 minutes après avoir copié l'adresse, on demande si le site l'a refusée,
# avec « Essayer l'autre domaine » et « Signaler le site ». Si un mail arrive, ça a marché : on ne demande rien. Une fois par visite.
_NR = {
 "index.html": dict(q="Rien reçu ? Le site a peut-être refusé l'adresse.", dom="Essayer l'autre domaine", sig="Signaler le site", x="Fermer",
                    done="C'est fait : l'adresse est maintenant en @{d}. Copiez-la à nouveau et réessayez sur le site."),
 "jet/index.html": dict(q="Nothing yet? The site may have refused the address.", dom="Try the other domain", sig="Report the site", x="Close",
                        done="Done: the address now ends in @{d}. Copy it again and retry on the site."),
}
for _f, _t in _NR.items():
    _h = open(_f, encoding="utf-8").read()
    _a = '<div class="blk">'
    if _a not in _h or 'id="nrq"' in _h: print("NR ?", _f); continue
    _box = (f'<div id="nrq" class="nrq" hidden role="status"><p>{_t["q"]}</p><div class="nrb"><button class="btn" id="nr-dom" type="button">{_t["dom"]}</button>'
            f'<button class="link" id="nr-sig" type="button">{_t["sig"]}</button><button class="link nrx" id="nr-x" type="button" aria-label="{_t["x"]}">&times;</button></div></div>')
    _js = ('<script>(function(){var L=document.getElementById("list"),Q=document.getElementById("nrq");if(!L||!Q)return;'
           'var t0=0,n0=0,done=false;try{done=sessionStorage.getItem("at_nrq")==="1"}catch(e){}'
           'function cnt(){return L.querySelectorAll("li").length}'
           'function fin(){done=true;try{sessionStorage.setItem("at_nrq","1")}catch(e){}}'
           'document.addEventListener("click",function(e){var c=e.target.closest&&e.target.closest("#copy");if(c&&!done&&!t0){t0=Date.now();n0=cnt()}},true);'
           'new MutationObserver(function(){if(t0&&cnt()>n0){t0=0;Q.hidden=true}}).observe(L,{childList:true,subtree:true});'
           'setInterval(function(){if(done||!t0||document.hidden)return;if(cnt()>n0){t0=0;return}if(Date.now()-t0>120000){Q.hidden=false;fin();if(window.atUne)window.atUne("sans_mail")}},5000);'
           'document.getElementById("nr-x").onclick=function(){Q.hidden=true};'
           'document.getElementById("nr-dom").onclick=function(){var on=document.querySelector(\'#doms button[aria-pressed="true"]\')||document.querySelector("#doms button"),d=on?on.getAttribute("data-d"):"",o=document.querySelector(\'#doms button:not([data-d="\'+d+\'"])\');if(o){o.click();Q.querySelector("p").textContent=' + '"' + _t["done"].split("{d}")[0] + '"+o.getAttribute("data-d")+"' + _t["done"].split("{d}")[1] + '"' + ';this.remove()}};'
           'document.getElementById("nr-sig").onclick=function(){Q.hidden=true;var f=document.getElementById("blkf"),s=document.getElementById("blks");if(f){f.hidden=false;if(s)s.focus()}};'
           '})();</script>')
    _css = ".nrq{margin:10px 0 4px;padding:12px 14px;border:1px solid #f0c36d;background:#fff8e6;border-radius:6px}.nrq p{margin:0 0 8px;font-weight:600}.nrb{display:flex;align-items:center;gap:14px;flex-wrap:wrap}.nrb .btn{padding:8px 12px;font-size:14px}.nrx{margin-left:auto;font-size:20px;text-decoration:none}"
    _h = _h.replace(_a, _box + _a, 1).replace("</style>", _css + "</style>", 1)
    _k = _h.rfind("</body>"); _h = _h[:_k] + _js + _h[_k:]
    open(_f, "w", encoding="utf-8").write(_h)

# 3 déc 2026 (Jeremy) : code AdSense dans le <head> de toutes les pages d'adresse-temporaire.fr, et de jetboxmail.com (15h45)
_ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8638687738606649" crossorigin="anonymous"></script>'
import glob as _g3
_n = 0
for _f in _g3.glob("**/*.html", recursive=True):
    if _f.startswith("media/") or "pub-8638687738606649" in open(_f, encoding="utf-8").read(): continue
    _h = open(_f, encoding="utf-8").read()
    if "<head>" not in _h: continue
    open(_f, "w", encoding="utf-8").write(_h.replace("</head>", _ADS + "</head>", 1)); _n += 1
print("adsense", _n)

# 3 déc 2026 : FAQ, lien vers la fiche de l'extension dans la réponse affichée (pas dans les données structurées)
for _f, _a, _lg in [("index.html", "<p>Oui. L&#x27;extension gratuite Adresse temporaire, sur le Chrome Web Store,", "fr"), ("jet/index.html", "<p>Yes. The free Jetbox Mail extension, on the Chrome Web Store,", "en")]:
    _h = open(_f, encoding="utf-8").read()
    if _a not in _h:
        _a = _a.replace("&#x27;", "'")
    if _a not in _h: print("FAQ EXT lien non trouvé", _f); continue
    _b = _a.replace("Chrome Web Store", f'<a href="{_EXT}?hl={_lg}" target="_blank" rel="noopener">Chrome Web Store</a>')
    open(_f, "w", encoding="utf-8").write(_h.replace(_a, _b, 1))

# 3 déc 2026 (Jeremy, capture de temp-mail.org) : pied de page plus riche sur les 2 sites (liens, appli, langue)
import glob as _g4, re as _re4
_PZ = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 3a2 2 0 0 1 4 0v2h4a1 1 0 0 1 1 1v4h-2a2 2 0 0 0 0 4h2v4a1 1 0 0 1-1 1h-4v-2a2 2 0 0 0-4 0v2H6a1 1 0 0 1-1-1v-4h2a2 2 0 0 0 0-4H5V6a1 1 0 0 1 1-1h4z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
_PL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 4 3 11l6 2 2 6 3-4 5 4z M9 13l9-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>'
# Icônes de marque Simple Icons (licence CC0), 3 déc 2026 : Jeremy préfère des icônes rondes façon temp-mail.org
# 4 déc 2026 (Jeremy) : en bas de page, seulement Telegram et Chrome (plus Edge, Opera ni Brave)
_ICH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M12 0C8.21 0 4.831 1.757 2.632 4.501l3.953 6.848A5.454 5.454 0 0 1 12 6.545h10.691A12 12 0 0 0 12 0zM1.931 5.47A11.943 11.943 0 0 0 0 12c0 6.012 4.42 10.991 10.189 11.864l3.953-6.847a5.45 5.45 0 0 1-6.865-2.29zm13.342 2.166a5.446 5.446 0 0 1 1.45 7.09l.002.001h-.002l-5.344 9.257c.206.01.413.016.621.016 6.627 0 12-5.373 12-12 0-1.54-.29-3.011-.818-4.364zM12 16.364a4.364 4.364 0 1 1 0-8.728 4.364 4.364 0 0 1 0 8.728Z"/></svg>'
_ITG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#26A5E4" d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg>'
_IED = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#0078D7" d="M21.86 17.86q.14 0 .25.12.1.13.1.25t-.11.33l-.32.46-.43.53-.44.5q-.21.25-.38.42l-.22.23q-.58.53-1.34 1.04-.76.51-1.6.91-.86.4-1.74.64t-1.67.24q-.9 0-1.69-.28-.8-.28-1.48-.78-.68-.5-1.22-1.17-.53-.66-.92-1.44-.38-.77-.58-1.6-.2-.83-.2-1.67 0-1 .32-1.96.33-.97.87-1.8.14.95.55 1.77.41.82 1.02 1.5.6.68 1.38 1.21.78.54 1.64.9.86.36 1.77.56.92.2 1.8.2 1.12 0 2.18-.24 1.06-.23 2.06-.72l.2-.1.2-.05zm-15.5-1.27q0 1.1.27 2.15.27 1.06.78 2.03.51.96 1.24 1.77.74.82 1.66 1.4-1.47-.2-2.8-.74-1.33-.55-2.48-1.37-1.15-.83-2.08-1.9-.92-1.07-1.58-2.33T.36 14.94Q0 13.54 0 12.06q0-.81.32-1.49.31-.68.83-1.23.53-.55 1.2-.96.66-.4 1.35-.66.74-.27 1.5-.39.78-.12 1.55-.12.7 0 1.42.1.72.12 1.4.35.68.23 1.32.57.63.35 1.16.83-.35 0-.7.07-.33.07-.65.23v-.02q-.63.28-1.2.74-.57.46-1.05 1.04-.48.58-.87 1.26-.38.67-.65 1.39-.27.71-.42 1.44-.15.72-.15 1.38zM11.96.06q1.7 0 3.33.39 1.63.38 3.07 1.15 1.43.77 2.62 1.93 1.18 1.16 1.98 2.7.49.94.76 1.96.28 1 .28 2.08 0 .89-.23 1.7-.24.8-.69 1.48-.45.68-1.1 1.22-.64.53-1.45.88-.54.24-1.11.36-.58.13-1.16.13-.42 0-.97-.03-.54-.03-1.1-.12-.55-.1-1.05-.28-.5-.19-.84-.5-.12-.09-.23-.24-.1-.16-.1-.33 0-.15.16-.35.16-.2.35-.5.2-.28.36-.68.16-.4.16-.95 0-1.06-.4-1.96-.4-.91-1.06-1.64-.66-.74-1.52-1.28-.86-.55-1.79-.89-.84-.3-1.72-.44-.87-.14-1.76-.14-1.55 0-3.06.45T.94 7.55q.71-1.74 1.81-3.13 1.1-1.38 2.52-2.35Q6.68 1.1 8.37.58q1.7-.52 3.58-.52Z"/></svg>'
_IOP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#FF1B2D" d="M8.051 5.238c-1.328 1.566-2.186 3.883-2.246 6.48v.564c.061 2.598.918 4.912 2.246 6.479 1.721 2.236 4.279 3.654 7.139 3.654 1.756 0 3.4-.537 4.807-1.471C17.879 22.846 15.074 24 12 24c-.192 0-.383-.004-.57-.014C5.064 23.689 0 18.436 0 12 0 5.371 5.373 0 12 0h.045c3.055.012 5.84 1.166 7.953 3.055-1.408-.93-3.051-1.471-4.81-1.471-2.858 0-5.417 1.42-7.14 3.654h.003zM24 12c0 3.556-1.545 6.748-4.002 8.945-3.078 1.5-5.946.451-6.896-.205 3.023-.664 5.307-4.32 5.307-8.74 0-4.422-2.283-8.075-5.307-8.74.949-.654 3.818-1.703 6.896-.205C22.455 5.25 24 8.445 24 12z"/></svg>'
_IBR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#FB542B" d="M15.68 0l2.096 2.38s1.84-.512 2.709.358c.868.87 1.584 1.638 1.584 1.638l-.562 1.381.715 2.047s-2.104 7.98-2.35 8.955c-.486 1.919-.818 2.66-2.198 3.633-1.38.972-3.884 2.66-4.293 2.916-.409.256-.92.692-1.38.692-.46 0-.97-.436-1.38-.692a185.796 185.796 0 01-4.293-2.916c-1.38-.973-1.712-1.714-2.197-3.633-.247-.975-2.351-8.955-2.351-8.955l.715-2.047-.562-1.381s.716-.768 1.585-1.638c.868-.87 2.708-.358 2.708-.358L8.321 0h7.36zm-3.679 14.936c-.14 0-1.038.317-1.758.69-.72.373-1.242.637-1.409.742-.167.104-.065.301.087.409.152.107 2.194 1.69 2.393 1.866.198.175.489.464.687.464.198 0 .49-.29.688-.464.198-.175 2.24-1.759 2.392-1.866.152-.108.254-.305.087-.41-.167-.104-.689-.368-1.41-.741-.72-.373-1.617-.69-1.757-.69zm0-11.278s-.409.001-1.022.206-1.278.46-1.584.46c-.307 0-2.581-.434-2.581-.434S4.119 7.152 4.119 7.849c0 .697.339.881.68 1.243l2.02 2.149c.192.203.59.511.356 1.066-.235.555-.58 1.26-.196 1.977.384.716 1.042 1.194 1.464 1.115.421-.08 1.412-.598 1.776-.834.364-.237 1.518-1.19 1.518-1.554 0-.365-1.193-1.02-1.413-1.168-.22-.15-1.226-.725-1.247-.95-.02-.227-.012-.293.284-.851.297-.559.831-1.304.742-1.8-.089-.495-.95-.753-1.565-.986-.615-.232-1.799-.671-1.947-.74-.148-.068-.11-.133.339-.175.448-.043 1.719-.212 2.292-.052.573.16 1.552.403 1.632.532.079.13.149.134.067.579-.081.445-.5 2.581-.541 2.96-.04.38-.12.63.288.724.409.094 1.097.256 1.333.256s.924-.162 1.333-.256c.408-.093.329-.344.288-.723-.04-.38-.46-2.516-.541-2.961-.082-.445-.012-.45.067-.579.08-.129 1.059-.372 1.632-.532.573-.16 1.845.009 2.292.052.449.042.487.107.339.175-.148.069-1.332.508-1.947.74-.615.233-1.476.49-1.565.986-.09.496.445 1.241.742 1.8.297.558.304.624.284.85-.02.226-1.026.802-1.247.95-.22.15-1.413.804-1.413 1.169 0 .364 1.154 1.317 1.518 1.554.364.236 1.355.755 1.776.834.422.079 1.08-.4 1.464-1.115.384-.716.039-1.422-.195-1.977-.235-.555.163-.863.355-1.066l2.02-2.149c.341-.362.68-.546.68-1.243 0-.697-2.695-3.96-2.695-3.96s-2.274.436-2.58.436c-.307 0-.972-.256-1.585-.461-.613-.205-1.022-.206-1.022-.206z"/></svg>'
_FT = {
 "fr": dict(nav=[("/?pro=1", "Offre Pro"), ("/blog/", "Guides"), ("/#faq", "Questions fréquentes"), (_EXT + "?hl=fr", "Extension Chrome"), ("https://t.me/JetboxMailBot?start=src_footer", "Bot Telegram"), ("mailto:contact@adresse-temporaire.fr", "Contact"), ("/confidentialite.html", "Confidentialité"), ("/mentions-legales.html", "Mentions légales"), ("mailto:contact@adresse-temporaire.fr?subject=Signalement", "Signaler un abus")],
            apps=[("https://t.me/JetboxMailBot?start=src_footer", _ITG, "Bot Telegram"), (_EXT + "?hl=fr", _ICH, "Extension Chrome")],
            brave='<b>Brave</b> utilise Chromium, comme Chrome : l\'extension s\'installe donc directement depuis le Chrome Web Store, comme sur Chrome : cliquez sur « Ajouter à Chrome » puis confirmez. Elle marche avec les protections de Brave activées. <a href="' + _EXT + '?hl=fr" target="_blank" rel="noopener">Ouvrir le Chrome Web Store</a>',
            opera='<b>Opera</b> (et Opera GX) utilise Chromium, comme Chrome : l\'extension s\'installe donc directement depuis le Chrome Web Store : cliquez sur « Ajouter à Chrome » et acceptez si Opera demande d\'autoriser les extensions de Chrome. Elle marche pareil. <a href="' + _EXT + '?hl=fr" target="_blank" rel="noopener">Ouvrir le Chrome Web Store</a>',
            edge='<b>Microsoft Edge</b> utilise Chromium, comme Chrome : l\'extension s\'installe donc depuis le Chrome Web Store et marche pareil : cliquez sur « Autoriser les extensions d\'autres magasins » si Edge le demande, puis sur « Ajouter à Chrome ». <a href="' + _EXT + '?hl=fr" target="_blank" rel="noopener">Ouvrir le Chrome Web Store</a>',
            lang='<span class="lg on">FR</span><a class="lg" href="https://jetboxmail.com/?src=at-footer" hreflang="en" lang="en">EN</a>',
            appt="Partout avec vous", c="&copy; 2026 adresse-temporaire.fr"),
 "en": dict(nav=[("/?pro=1", "Pro plan"), ("/guides/", "Guides"), ("/#faq", "FAQ"), (_EXT + "?hl=en", "Chrome extension"), ("https://t.me/JetboxMailBot?start=src_jet_footer", "Telegram bot"), ("mailto:contact@adresse-temporaire.fr", "Contact"), ("/legal.html", "Legal and privacy"), ("mailto:contact@adresse-temporaire.fr?subject=Abuse", "Report abuse")],
            apps=[("https://t.me/JetboxMailBot?start=src_jet_footer", _ITG, "Telegram bot"), (_EXT + "?hl=en", _ICH, "Chrome extension")],
            brave='<b>Brave</b> runs on Chromium, just like Chrome, so install the extension straight from the Chrome Web Store, just like on Chrome: click « Add to Chrome » and confirm. It works with Brave Shields on. <a href="' + _EXT + '?hl=en" target="_blank" rel="noopener">Open the Chrome Web Store</a>',
            opera='<b>Opera</b> (and Opera GX) runs on Chromium, just like Chrome, so install the extension straight from the Chrome Web Store: click « Add to Chrome » and accept if Opera asks to allow Chrome extensions. It works just the same. <a href="' + _EXT + '?hl=en" target="_blank" rel="noopener">Open the Chrome Web Store</a>',
            edge='<b>Microsoft Edge</b> runs on Chromium, just like Chrome, so install the extension from the Chrome Web Store, it works just the same: click « Allow extensions from other stores » if Edge asks, then « Add to Chrome ». <a href="' + _EXT + '?hl=en" target="_blank" rel="noopener">Open the Chrome Web Store</a>',
            lang='<a class="lg" href="https://adresse-temporaire.fr/?src=jet-footer" hreflang="fr" lang="fr">FR</a><span class="lg on">EN</span>',
            appt="Take it everywhere", c="&copy; 2026 jetboxmail.com"),
}
_FCSS = ("footer .fnav{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 18px;margin:0 0 20px;font-size:14px}"
         "footer .fnav a{color:var(--ink2);text-decoration:none}footer .fnav a:hover{text-decoration:underline}"
         "footer .fapps{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin:0 0 18px}"
         "footer .fapp{display:flex;align-items:center;justify-content:center;width:58px;height:58px;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(20,30,50,.08);transition:transform .15s}"
         "footer .fapp:hover{transform:translateY(-2px)}footer .fapp svg{width:30px;height:30px}"
         "footer .fednote{max-width:420px;margin:-6px auto 18px;padding:10px 14px;border:1px solid var(--line);border-radius:10px;background:#fff;font-size:14px;line-height:1.5;text-align:center}footer .fednote a{color:var(--ink);font-weight:600}"
         "footer .flang{display:flex;justify-content:center;gap:6px;margin:0 0 18px}"
         "footer .lg{padding:4px 12px;border:1px solid var(--line);border-radius:999px;text-decoration:none;color:var(--ink2);font-weight:600;font-size:13px}footer .lg.on{background:var(--ink);color:#fff;border-color:var(--ink)}"
         "footer .fbas{text-align:center}footer .fbas .fl{justify-content:center}")
def _foot(lg, rules, freres):
    t = _FT[lg]
    nav = "".join(f'<a href="{h}"{" target=_blank rel=noopener" if h.startswith("http") else ""}>{x}</a>' for h, x in t["nav"])
    _nk = lambda ic: "edge" if ic is _IED else "opera" if ic is _IOP else "brave" if ic is _IBR else ""
    apps = "".join(f'<a class="fapp"{(" data-n=" + chr(34) + _nk(ic) + chr(34)) if _nk(ic) else ""} href="{h}" target="_blank" rel="noopener" title="{x}" aria-label="{x}">{ic}</a>' for h, ic, x in t["apps"])
    apps += f'</div><p class="fednote" id="fn-edge" hidden>{t["edge"]}</p><p class="fednote" id="fn-opera" hidden>{t["opera"]}</p><p class="fednote" id="fn-brave" hidden>{t["brave"]}</p><script>(function(){{document.querySelectorAll("footer .fapp[data-n]").forEach(function(a){{a.onclick=function(e){{e.preventDefault();var n=document.getElementById("fn-"+a.dataset.n),o=n.hidden;document.querySelectorAll("footer .fednote").forEach(function(x){{x.hidden=true}});n.hidden=!o}}}})}})();</script><div hidden>' 
    return (f'<footer><nav class="fnav" aria-label="Liens du site">{nav}</nav><div class="fapps" aria-label="{t["appt"]}">{apps}</div>'
            f'<div class="flang" aria-label="Langue">{t["lang"]}</div><div class="fbas"><div>{rules}</div>{freres}<div class="fl"><span>{t["c"]}</span></div></div></footer>')
_nf = 0
for _f in _g4.glob("**/*.html", recursive=True):
    if _f.startswith("media/"): continue
    _h = open(_f, encoding="utf-8").read()
    _m = _re4.search(r"<footer><div>(.*?)</div>(<div class=\"freres\">.*?</div>)?<div class=\"fl\">.*?</footer>", _h, _re4.S)
    if not _m or 'class="fnav"' in _h: continue
    _lg = "en" if (_f.startswith("jet/") or _f.startswith("en/")) else "fr"
    _fr = _m.group(2) or ""
    if _fr == '<div class="freres"></div>': _fr = ""
    _h = _h[:_m.start()] + _foot(_lg, _m.group(1), _fr) + _h[_m.end():]
    if "</style>" in _h: _h = _h.replace("</style>", _FCSS + "</style>", 1)
    if _f in ("index.html", "jet/index.html"):
        _h = _re4.sub(r"<h2>(Questions fréquentes|Frequently asked questions|FAQ)</h2>", r'<h2 id="faq">\1</h2>', _h, count=1)
    open(_f, "w", encoding="utf-8").write(_h); _nf += 1
print("pied de page", _nf)

# 3 déc 2026 (Jeremy) : après la copie de l'adresse, sur ordinateur, proposer l'extension adaptée au navigateur (Chrome, Edge, Opera, Brave, Vivaldi)
_XP = {
 "fr": dict(t="Vous êtes sur {b} ? Ajoutez l'extension gratuite : votre adresse en un clic, sans ouvrir le site, et le code de vérification repéré pour vous.",
            btn="Ajouter à {b}", x="Fermer", hl="fr",
            note={"Edge": " Elle s'installe depuis le Chrome Web Store de Google : Edge utilise Chromium, comme Chrome, donc elle marche pareil. Si Edge demande d'autoriser les extensions d'autres magasins, acceptez.",
                  "Opera": " Elle s'installe depuis le Chrome Web Store de Google : Opera utilise Chromium, comme Chrome, donc elle marche pareil. Si Opera demande d'autoriser les extensions de Chrome, acceptez.",
                  "Brave": " Elle s'installe depuis le Chrome Web Store de Google : Brave utilise Chromium, comme Chrome, donc elle marche pareil.",
                  "Vivaldi": " Elle s'installe depuis le Chrome Web Store de Google : Vivaldi utilise Chromium, comme Chrome, donc elle marche pareil."}),
 "en": dict(t="Using {b}? Add the free extension: your address in one click, without opening the site, and the verification code spotted for you.",
            btn="Add to {b}", x="Close", hl="en",
            note={"Edge": " It installs from Google's Chrome Web Store: Edge runs on Chromium, just like Chrome, so it works the same. If Edge asks to allow extensions from other stores, accept.",
                  "Opera": " It installs from Google's Chrome Web Store: Opera runs on Chromium, just like Chrome, so it works the same. If Opera asks to allow Chrome extensions, accept.",
                  "Brave": " It installs from Google's Chrome Web Store: Brave runs on Chromium, just like Chrome, so it works the same.",
                  "Vivaldi": " It installs from Google's Chrome Web Store: Vivaldi runs on Chromium, just like Chrome, so it works the same."}),
}
for _f, _lg in (("index.html", "fr"), ("jet/index.html", "en")):
    _h = open(_f, encoding="utf-8").read()
    if 'id="xprop"' in _h or 'id="nrq"' not in _h: continue
    _t = _XP[_lg]
    _ic = {"Chrome": _ICH, "Edge": _IED, "Opera": _IOP, "Brave": _IBR, "Vivaldi": _ICH}
    _box = '<div id="xprop" class="xprop" hidden role="status"><span class="xpi"></span><p class="xpt"></p><a class="btn xpb" target="_blank" rel="noopener"></a><button type="button" class="xpx" aria-label="' + _t["x"] + '">×</button></div>'
    _js = ('<script>(function(){var B=document.getElementById("xprop"),C=document.getElementById("copy");if(!B||!C)return;'
           'var ua=navigator.userAgent;if(/Mobi|Android|iPhone|iPad/i.test(ua)||!window.matchMedia("(hover:hover)").matches)return;'
           'var n=null;if(/Edg\\//.test(ua))n="Edge";else if(/OPR\\//.test(ua))n="Opera";else if(navigator.brave)n="Brave";else if(/Vivaldi/.test(ua))n="Vivaldi";else if(/Chrome\\//.test(ua)&&navigator.vendor==="Google Inc.")n="Chrome";if(!n)return;'
           'var K="at_xprop",ls=function(v){try{if(v===undefined)return localStorage.getItem(K);localStorage.setItem(K,v)}catch(e){return null}};'
           'var last=+ls()||0;if(Date.now()-last<7*864e5)return;'
           'var IC=' + json.dumps(_ic) + ',NT=' + json.dumps(_t["note"], ensure_ascii=False) + ';'
           'var shown=0;C.addEventListener("click",function(){if(shown)return;shown=1;setTimeout(function(){'
           'B.querySelector(".xpi").innerHTML=IC[n];B.querySelector(".xpt").textContent=' + json.dumps(_t["t"], ensure_ascii=False) + '.replace("{b}",n)+(NT[n]||"");'
           'var a=B.querySelector(".xpb");a.textContent=' + json.dumps(_t["btn"], ensure_ascii=False) + '.replace("{b}",n);a.href=' + json.dumps(_EXT + "?hl=" + _t["hl"]) + ';'
           'a.onclick=function(){ls(String(Date.now()));if(window.atUne)window.atUne("ext_clic");B.hidden=true};'
           'B.hidden=false;ls(String(Date.now()));if(window.atUne)window.atUne("ext_prop")},1200)});'
           'B.querySelector(".xpx").onclick=function(){B.hidden=true}})();</script>')
    _css = (".xprop{display:flex;align-items:center;gap:12px;margin:10px 0 4px;padding:12px 14px;border:1px solid var(--line);border-radius:10px;background:#fff;box-shadow:0 2px 8px rgba(20,30,50,.06);position:relative}"
            ".xprop[hidden]{display:none}.xpi svg{width:30px;height:30px;display:block}.xpt{margin:0;flex:1;font-size:14px;line-height:1.45}"
            ".xpb{white-space:nowrap}.xpx{position:absolute;top:4px;right:6px;border:0;background:none;font-size:18px;line-height:1;cursor:pointer;color:var(--ink2)}")
    _a = '<div id="nrq"'
    _h = _h.replace(_a, _box + _a, 1).replace("</style>", _css + "</style>", 1)
    _k = _h.rfind("</body>"); _h = _h[:_k] + _js + _h[_k:]
    open(_f, "w", encoding="utf-8").write(_h)
print("proposition extension ok")

# 6 déc 2026 (Jeremy) : encart Encarto sous la boîte mail de l'accueil (masqué pour les comptes Pro, classe .pub)
for _f in (os.path.join(ROOT, "index.html"), os.path.join(ROOT, "jet", "index.html")):  # aussi Jetbox Mail (anglais)
  _h = open(_f, encoding="utf-8").read()
  if False and "data-encarto-place" not in _h:  # Encarto fermé (7 déc 2026)
      _j = _h.find('<section class="outils"'); assert _j > 0
      _h = _h[:_j] + '<div class="pub encslot" data-encarto-place></div>\n' + _h[_j:]
      _h = _h.replace("</style>", ".encslot{margin:14px 0 6px}.encslot .encarto{text-align:left}.encslot:empty{display:none}@media(min-width:1100px){main.home>.encslot{grid-column:2;grid-row:5;align-self:start;margin:12px 0 0}}</style>", 1)
      open(_f, "w", encoding="utf-8").write(_h)
print("encart Encarto ok")
