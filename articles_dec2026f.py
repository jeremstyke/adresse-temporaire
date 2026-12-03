# Sixième série (3 déc 2026, demande de Jeremy) : article Chromium, l'extension s'installe sur Chrome, Edge, Opera, Brave et Vivaldi.
# Faits vérifiés le 3 déc 2026 : Edge (basé sur Chromium) installe les extensions du Chrome Web Store après l'option
# « Autoriser les extensions d'autres magasins » (Microsoft le propose dans un bandeau sur le Chrome Web Store) ; Opera prend
# désormais en charge les extensions Chrome sans module (le module « Install Chrome Extensions » ne sert plus que sur d'anciennes versions) ;
# Brave et Vivaldi installent directement depuis le Chrome Web Store. Firefox et Safari ne sont pas basés sur Chromium : non compatibles.
# Sur téléphone, les navigateurs n'acceptent pas les extensions Chrome : le site fait la même chose.

STORE = "https://chromewebstore.google.com/detail/adgoombmenkgkbgmiepihfhfepmkplok?hl=fr"

DEC2026F = [
{
"slug": "extension-mail-jetable-edge-opera-chromium",
"title": "Extension mail jetable sur Edge, Opera et Brave : elle marche aussi",
"desc": "Notre extension de mail jetable s'installe sur Chrome, Edge, Opera, Brave et Vivaldi, tous basés sur Chromium. La méthode pour chaque navigateur.",
"date": "2026-12-03",
"cat": "Mode d'emploi",
"body": f"""
<p>Notre <a href="/blog/mail-jetable-extension-chrome/">extension de mail jetable</a> est publiée sur le Chrome Web Store, mais elle ne sert pas qu'aux utilisateurs de Chrome. Edge, Opera, Brave et Vivaldi reposent sur le même moteur, Chromium : ils acceptent les mêmes extensions. Voici comment l'installer sur chacun, en une minute.</p>
<p><a class="btn" href="{STORE}" target="_blank" rel="noopener">Ouvrir l'extension sur le Chrome Web Store</a></p>
<h2>Chromium, c'est quoi ?</h2>
<p>Chromium est le projet libre sur lequel Google construit Chrome. D'autres éditeurs l'utilisent aussi comme base pour leur propre navigateur : Microsoft pour Edge, Opera, Brave ou Vivaldi. Ils ajoutent leur design et leurs fonctions, mais le cœur est le même. Résultat : une extension faite pour Chrome fonctionne chez eux sans aucune modification. Pas besoin d'une version spéciale, c'est exactement la même extension.</p>
<h2>Quels navigateurs sont compatibles ?</h2>
<table>
<thead><tr><th>Navigateur</th><th>Compatible</th><th>Ce qu'il faut faire</th></tr></thead>
<tbody>
<tr><td>Google Chrome</td><td>Oui</td><td>« Ajouter à Chrome », c'est tout</td></tr>
<tr><td>Microsoft Edge</td><td>Oui</td><td>Autoriser les extensions d'autres magasins, une seule fois</td></tr>
<tr><td>Opera et Opera GX</td><td>Oui</td><td>Installer depuis le Chrome Web Store, accepter si Opera le demande</td></tr>
<tr><td>Brave</td><td>Oui</td><td>« Ajouter à Chrome », comme sur Chrome</td></tr>
<tr><td>Vivaldi</td><td>Oui</td><td>« Ajouter à Chrome », comme sur Chrome</td></tr>
<tr><td>Firefox</td><td>Non</td><td>Utilisez le site <a href="/">adresse-temporaire.fr</a></td></tr>
<tr><td>Safari</td><td>Non</td><td>Utilisez le site <a href="/">adresse-temporaire.fr</a></td></tr>
</tbody>
</table>
<h2>Installer l'extension sur Microsoft Edge</h2>
<p>Edge utilise Chromium, comme Chrome, depuis plusieurs années : il accepte donc les extensions du Chrome Web Store. Il demande juste votre accord une première fois.</p>
<ol>
<li>Dans Edge, ouvrez la <a href="{STORE}" target="_blank" rel="noopener">fiche de l'extension sur le Chrome Web Store</a>.</li>
<li>Un bandeau s'affiche en haut de la page : cliquez sur « Autoriser les extensions d'autres magasins », puis confirmez.</li>
<li>Cliquez sur « Ajouter à Chrome » (le bouton garde ce nom même dans Edge), puis sur « Ajouter l'extension ».</li>
<li>L'icône apparaît en haut à droite. Pour la garder visible, ouvrez le menu des extensions (la pièce de puzzle) et cliquez sur l'œil à côté d'Adresse temporaire.</li>
</ol>
<p>Si le bandeau n'apparaît pas, l'option se trouve dans le menu à trois points, rubrique Extensions, puis « Gérer les extensions » : activez « Autoriser les extensions d'autres magasins ».</p>
<h2>Installer l'extension sur Opera et Opera GX</h2>
<p>Opera utilise Chromium, comme Chrome : ses versions récentes installent les extensions du Chrome Web Store directement.</p>
<ol>
<li>Dans Opera, ouvrez la <a href="{STORE}" target="_blank" rel="noopener">fiche de l'extension</a>.</li>
<li>Cliquez sur « Ajouter à Chrome ». Si Opera demande d'autoriser les extensions de Chrome, acceptez.</li>
<li>Confirmez l'installation. L'icône s'ajoute dans la barre d'outils, vous pouvez l'épingler depuis le menu des extensions.</li>
</ol>
<p>Sur une ancienne version d'Opera, il fallait d'abord ajouter le module « Install Chrome Extensions » depuis le catalogue d'Opera. Si l'installation ne démarre pas, mettez Opera à jour : c'est le plus simple.</p>
<h2>Installer l'extension sur Brave et Vivaldi</h2>
<p>Brave et Vivaldi utilisent Chromium, comme Chrome : rien de spécial à faire. Ouvrez la <a href="{STORE}" target="_blank" rel="noopener">fiche de l'extension</a>, cliquez sur « Ajouter à Chrome » et confirmez. Brave bloque les traqueurs et les pubs, notre extension n'en contient pas : elle fonctionne normalement avec ses protections activées.</p>
<h2>Ce que fait l'extension, sur tous ces navigateurs</h2>
<ul>
<li><strong>Une adresse jetable en un clic</strong>, sans inscription.</li>
<li><strong>Un bouton Copier</strong> pour la coller dans le formulaire.</li>
<li><strong>Les mails arrivent dans l'extension</strong> en quelques secondes.</li>
<li><strong>Le code de vérification est repéré tout seul</strong> : un clic pour le copier.</li>
<li><strong>Une pastille sur l'icône</strong> quand un nouveau mail arrive.</li>
<li><strong>Deux domaines au choix</strong>, @adresse-temporaire.fr ou @jetboxmail.com, pour la même boîte.</li>
</ul>
<p>Elle est gratuite, sans compte et sans publicité. Pour lire un message en entier, télécharger une pièce jointe ou réserver votre adresse, ouvrez votre boîte sur <a href="/">adresse-temporaire.fr</a> : c'est la même adresse et les mêmes messages.</p>
<h2>Et sur Firefox, Safari ou téléphone ?</h2>
<p>Firefox et Safari ne sont pas basés sur Chromium : les extensions du Chrome Web Store ne s'y installent pas. Sur téléphone, Chrome, Edge ou Safari n'acceptent pas non plus ces extensions. Dans tous ces cas, le site fait exactement la même chose : ouvrez <a href="/">adresse-temporaire.fr</a>, votre adresse est prête, et ajoutez la page à vos favoris ou à l'écran d'accueil pour la retrouver en un geste. Notre guide <a href="/blog/mail-jetable-gratuit-sans-inscription/">mail jetable gratuit sans inscription</a> explique comment l'utiliser au mieux.</p>
<h2>Questions fréquentes</h2>
<h3>Est-ce sans risque d'installer une extension du Chrome Web Store sur Edge ?</h3>
<p>Microsoft prévient simplement qu'il ne vérifie pas lui-même les extensions des autres magasins. Notre extension a été vérifiée par Google avant sa publication, ne demande que deux autorisations (garder votre adresse et vérifier les nouveaux mails chaque minute) et ne lit pas les pages que vous visitez.</p>
<h3>Faut-il installer Chrome pour utiliser l'extension sur Edge ou Opera ?</h3>
<p>Non. Vous passez seulement par la page du Chrome Web Store depuis votre navigateur. Chrome n'a pas besoin d'être installé sur l'ordinateur.</p>
<h3>Pourquoi le bouton dit « Ajouter à Chrome » sur Edge ou Opera ?</h3>
<p>C'est le texte du Chrome Web Store, qui ne change pas selon le navigateur. L'extension s'ajoute bien à votre navigateur, pas à Chrome.</p>
"""
},
]
