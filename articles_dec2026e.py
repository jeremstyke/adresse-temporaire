# Cinquième série (3 déc 2026, Jeremy : « fais-le tout de suite ») : guide de l'extension Chrome, publiée sur le Chrome Web Store le 3 déc 2026.
# Faits de l'extension (version 1.0.2, fiche du store) : adresse prête en un clic sans inscription, bouton Copier, mails affichés en quelques
# secondes, code de vérification repéré et copiable en un clic, pastille sur l'icône à chaque nouveau mail (vérification chaque minute),
# deux domaines (même boîte), nouvelle adresse à volonté, gratuite, sans compte, sans pub dans l'extension, en français et en anglais
# selon la langue du navigateur. Lire un message en entier, télécharger une pièce jointe, répondre, réserver son adresse : sur le site, même boîte.
# Autorisations : storage (adresse et messages déjà vus), alarms (vérification chaque minute). Aucune donnée personnelle collectée.
# Faits du site au 3 déc 2026 : messages gardés 10 jours, compte gratuit = 1 adresse privée, Pro 1 € TTC par an = 100 adresses, 30 jours, transfert, sans pub.

STORE = "https://chromewebstore.google.com/detail/adgoombmenkgkbgmiepihfhfepmkplok?hl=fr"

DEC2026E = [
{
"slug": "mail-jetable-extension-chrome",
"title": "Extension Chrome de mail jetable : une adresse temporaire en un clic",
"desc": "Une extension Chrome gratuite pour avoir une adresse mail jetable en un clic, recevoir vos codes de vérification et les copier sans quitter la page.",
"date": "2026-12-03",
"cat": "Mode d'emploi",
"body": f"""
<p>Quand un site vous demande une adresse e-mail, ouvrir un nouvel onglet, aller sur un site de mail jetable, copier l'adresse, revenir, puis repartir chercher le code : c'est vite pénible. Une extension Chrome fait tout ça depuis la barre du navigateur. Voici comment fonctionne la nôtre, gratuite, et quand elle vous fait vraiment gagner du temps.</p>
<p><a class="btn" href="{STORE}" target="_blank" rel="noopener">Installer l'extension Adresse temporaire</a></p>
<h2>Ce que fait l'extension</h2>
<ul>
<li><strong>Une adresse prête en un clic.</strong> Cliquez sur l'icône : votre adresse temporaire est déjà là, sans inscription ni mot de passe.</li>
<li><strong>Un bouton Copier.</strong> Vous collez l'adresse dans le formulaire du site, sans changer d'onglet.</li>
<li><strong>Les mails arrivent dans l'extension</strong> en quelques secondes, avec l'expéditeur et l'objet.</li>
<li><strong>Le code de vérification est repéré tout seul.</strong> Un clic suffit pour le copier, vous n'avez pas à ouvrir le message.</li>
<li><strong>Une pastille sur l'icône</strong> vous prévient quand un nouveau mail arrive, même si la fenêtre de l'extension est fermée.</li>
<li><strong>Deux domaines au choix</strong>, @adresse-temporaire.fr ou @jetboxmail.com, pour la même boîte. Si un site refuse l'un, essayez l'autre.</li>
<li><strong>Une nouvelle adresse quand vous voulez</strong>, en un clic.</li>
</ul>
<p>L'extension est gratuite, sans compte et sans publicité. Elle s'affiche en français ou en anglais selon la langue de votre navigateur.</p>
<h2>Comment l'installer</h2>
<ol>
<li>Ouvrez la <a href="{STORE}" target="_blank" rel="noopener">fiche de l'extension sur le Chrome Web Store</a>.</li>
<li>Cliquez sur « Ajouter à Chrome », puis confirmez.</li>
<li>Épinglez l'icône : cliquez sur la pièce de puzzle en haut à droite de Chrome, puis sur l'épingle à côté d'Adresse temporaire.</li>
</ol>
<p>Elle fonctionne aussi dans les navigateurs qui acceptent les extensions Chrome, comme Edge, Brave ou Opera : voyez <a href="/blog/extension-mail-jetable-edge-opera-chromium/">comment l'installer sur Edge, Opera et les autres navigateurs Chromium</a>. Sur téléphone, les extensions ne s'installent pas : utilisez directement <a href="/">le site</a>, qui fait la même chose.</p>
<h2>Une inscription en 30 secondes</h2>
<ol>
<li>Sur le formulaire d'inscription, cliquez sur l'icône de l'extension, puis sur Copier.</li>
<li>Collez l'adresse dans le champ e-mail et validez le formulaire.</li>
<li>Quand la pastille apparaît sur l'icône, ouvrez l'extension et copiez le code en un clic.</li>
<li>Collez le code sur le site. C'est fini.</li>
</ol>
<h2>Extension et site : la même boîte</h2>
<p>L'extension sert à aller vite. Pour lire un message en entier, voir les images, télécharger une pièce jointe ou répondre, ouvrez votre boîte sur <a href="/">adresse-temporaire.fr</a> : c'est la même adresse et les mêmes messages, rien à recopier. Les messages y sont gardés 10 jours.</p>
<p>Si vous comptez réutiliser l'adresse (pour un compte que vous gardez, par exemple), réservez-la avec un compte gratuit : elle devient privée et personne d'autre ne peut l'ouvrir. Voyez aussi <a href="/blog/mail-jetable-ou-alias/">mail jetable ou alias</a> pour choisir la bonne solution.</p>
<h2>Et la vie privée ?</h2>
<p>L'extension ne demande que deux autorisations : garder votre adresse et la liste des messages déjà vus dans Chrome, et vérifier une fois par minute s'il y a un nouveau mail. Elle ne lit pas les pages que vous visitez et ne collecte aucune donnée personnelle. Pour tout effacer, il suffit de la désinstaller. Le détail est dans notre <a href="/confidentialite.html">politique de confidentialité</a>.</p>
<h2>À ne pas faire</h2>
<p>Comme toute adresse jetable, elle ne convient pas à votre banque, à votre box internet, aux impôts ou à un compte que vous devrez récupérer dans un an. Pour ça, utilisez votre vraie adresse. Pour tout le reste (essais gratuits, téléchargements, wifi public, jeux concours), l'extension vous évite de donner votre vraie adresse.</p>
"""
},
]
