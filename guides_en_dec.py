# English guides written on Dec 2, 2026 (Jeremy: "publish an English guide every day on jetboxmail.com, and do 10 now").
# Facts checked on Dec 2, 2026: Outlook.com allows up to 10 aliases per account and 10 new aliases a year (Microsoft support
# answers); Firefox Relay gives 5 free email masks, Relay Premium gives unlimited masks and replies (Mozilla support);
# Gmail ignores dots and supports plus addressing (Google help); Hide My Email is part of iCloud+ (Apple).
# Product facts: see the header of guides_en.py (10 days, Pro $1 for 1 year, alias, write and reply, 2 domains).

GUIDES_EN_DEC = [
{
"slug": "temp-mail-gmail",
"title": "Temp Mail Gmail: Plus Addresses, Dots and Real Alternatives",
"desc": "Can Gmail give you a temp mail address? How plus addressing and dots work, why they still lead to your real inbox, and when a true temporary email is better.",
"date": "2026-12-02",
"cat": "How to",
"body": """
<p>Gmail has no real <strong>temp mail</strong> feature, but it has two tricks that people use as one: adding a plus sign to your address, and playing with dots. Both are handy for sorting mail. Neither hides your real address, and that is the part most people miss.</p>
<h2>How Gmail plus addressing works</h2>
<p>If your address is <code>jane.doe@gmail.com</code>, mail sent to <code>jane.doe+shop@gmail.com</code> still lands in your inbox. You can put almost any word after the plus sign, so you can give each site its own variation and create a filter that sends those messages to a label or straight to the trash.</p>
<p>It works well for one thing: seeing which site sold or leaked your address. If spam starts arriving at <code>+shop</code>, you know who is responsible.</p>
<h2>What the dot trick does</h2>
<p>Gmail ignores dots in the part before the @. <code>janedoe@gmail.com</code>, <code>jane.doe@gmail.com</code> and <code>j.a.n.e.doe@gmail.com</code> all reach the same inbox. Some people use this to sign up twice on the same site. It is not a privacy tool: anyone can remove the dots and find your real address.</p>
<h2>Why these are not temporary email addresses</h2>
<ul>
<li><strong>Your real address is visible.</strong> Removing the <code>+shop</code> part takes one second, and many marketing tools do it automatically.</li>
<li><strong>The mail still reaches your inbox.</strong> Filters help, but the spam still exists in your account.</li>
<li><strong>Some sites refuse the plus sign.</strong> Others strip it when they save your address.</li>
<li><strong>A leak still exposes your main account.</strong> If the site is breached, the leaked address points straight at your Gmail.</li>
</ul>
<h2>Gmail tricks or temp mail: which one to use</h2>
<table>
<thead><tr><th>Situation</th><th>Gmail plus address</th><th>Temp mail</th></tr></thead>
<tbody>
<tr><td>Account you will keep (bank, work, shopping with warranty)</td><td>Good choice</td><td>Not a good idea</td></tr>
<tr><td>One-time download, free trial, quick sign-up</td><td>Works, but mail reaches you</td><td>Best choice</td></tr>
<tr><td>Site you do not trust at all</td><td>Exposes your real address</td><td>Best choice</td></tr>
<tr><td>Finding out who sold your address</td><td>Best choice</td><td>Not needed</td></tr>
</tbody>
</table>
<h2>How to get a real temporary address in seconds</h2>
<p>On <a href="/">Jetbox Mail</a>, an address is ready when the page opens. Copy it, paste it where the site asks for an email, and the code or link appears in the inbox below, usually within a few seconds. Messages are kept 10 days. If a site refuses the domain, switch to the second one, it is the same inbox.</p>
<p>Want to keep an address without anyone else reading it? A free account makes it private. For a step by step version, see <a href="/guides/how-to-make-a-temporary-email/">how to make a temporary email</a>.</p>
<h2>Frequently asked questions</h2>
<h3>Can I create a temporary Gmail account?</h3>
<p>You can create a second Gmail account, but it is not temporary: Google usually asks for a phone number, and the account stays until you delete it. For a quick sign-up, a temp mail address is faster and keeps your phone number out of it.</p>
<h3>Is plus addressing safe?</h3>
<p>It is safe to use, but it does not hide anything. Think of it as a label, not a mask.</p>
<h3>Does Gmail block mail from temporary addresses?</h3>
<p>No. Gmail receives mail from them like any other address. Some websites block temp mail domains, which is why having two domains to choose from helps.</p>
""",
},
{
"slug": "10-minute-mail",
"title": "10 Minute Mail: What It Means and Better Options",
"desc": "What is 10 minute mail, why ten minutes is often too short, and how to get a disposable email that stays long enough for codes, links and short trials.",
"date": "2026-12-02",
"cat": "The basics",
"body": """
<p><strong>10 minute mail</strong> is a disposable email address that deletes itself ten minutes after you create it. It is the most extreme version of temp mail: perfect for one verification code, frustrating for almost anything else.</p>
<h2>Why ten minutes became a standard</h2>
<p>The idea is simple: if the inbox disappears quickly, nobody can use it to reach you later, and the service does not have to store anything for long. For a code that arrives in thirty seconds, ten minutes is plenty.</p>
<h2>Where ten minutes falls short</h2>
<ul>
<li><strong>Slow emails.</strong> Some sites send their confirmation after several minutes, especially during busy hours.</li>
<li><strong>Second emails.</strong> Many sign-ups send a code first and a welcome link later. If the inbox is gone, you lose the link.</li>
<li><strong>Password resets.</strong> If you need to log in again the next day, a ten minute address cannot help you.</li>
<li><strong>Free trials.</strong> A trial often sends its "your trial ends soon" message days later. That is the one you actually want to read.</li>
</ul>
<h2>Durations compared</h2>
<table>
<thead><tr><th>Option</th><th>How long messages stay</th><th>Good for</th></tr></thead>
<tbody>
<tr><td>10 minute mail</td><td>About 10 minutes</td><td>One code, right now</td></tr>
<tr><td>Jetbox Mail, no account</td><td>10 days</td><td>Codes, links, downloads, short trials</td></tr>
<tr><td>Jetbox Mail, free account</td><td>10 days, private inbox</td><td>An address you want to keep for yourself</td></tr>
<tr><td>Jetbox Mail Pro ($1 for 1 year)</td><td>30 days</td><td>Many addresses, longer trials, forwarding</td></tr>
</tbody>
</table>
<h2>How to use a longer-lasting temp address</h2>
<ol>
<li>Open <a href="/">jetboxmail.com</a>: an address is ready.</li>
<li>Copy it and paste it into the form.</li>
<li>Read the code or click the link in the inbox below.</li>
<li>Close the tab. You can come back to the same address later by typing its name.</li>
</ol>
<p>Keep in mind that without an account the inbox is public: anyone who types the same name can read it. Keep the random name the site gives you, and never use a public inbox for an account you care about. Our guide <a href="/guides/is-temp-mail-safe/">is temp mail safe</a> explains the risks in plain words.</p>
<h2>Frequently asked questions</h2>
<h3>Can I extend a 10 minute mail?</h3>
<p>Some services let you add time by clicking a button. On Jetbox Mail there is nothing to extend: messages stay 10 days by default.</p>
<h3>Is a shorter inbox more private?</h3>
<p>A little, because there is less time for someone to stumble on it. A private inbox with a free account protects you much better than a short timer.</p>
<h3>Do sites accept 10 minute mail addresses?</h3>
<p>Many do, some do not. The most famous domains end up on block lists. Switching domain usually solves it.</p>
""",
},
{
"slug": "temporary-email-for-verification",
"title": "Temporary Email for Verification: Get Codes Without Your Inbox",
"desc": "Use a temporary email for verification codes and confirmation links. How it works, why a code sometimes does not arrive, and what to do about it.",
"date": "2026-12-02",
"cat": "How to",
"body": """
<p>A <strong>temporary email for verification</strong> lets you receive a sign-up code or confirmation link without giving a site your real address. It takes a few seconds, and it keeps the newsletters and "special offers" that follow out of your inbox.</p>
<h2>How it works, step by step</h2>
<ol>
<li>Open <a href="/">Jetbox Mail</a>. A random address is already on screen.</li>
<li>Tap <strong>Copy</strong> and paste the address in the sign-up form.</li>
<li>Ask the site to send the code. It appears in the inbox below, usually within seconds.</li>
<li>Copy the code or tap the link, and finish your sign-up.</li>
</ol>
<p>Keep the tab open while you wait: the inbox refreshes on its own. You can also turn on alerts to get a notification the moment the email lands.</p>
<h2>The code did not arrive: the usual causes</h2>
<table>
<thead><tr><th>What you see</th><th>Likely cause</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>"Invalid email" in the form</td><td>The site blocks known temp mail domains</td><td>Switch to the other domain, same inbox</td></tr>
<tr><td>Nothing after 2 minutes</td><td>The site is slow or queues its emails</td><td>Wait a little, then ask for a new code</td></tr>
<tr><td>Still nothing</td><td>A typo when pasting, or the site silently refuses the domain</td><td>Check the address, try the other domain</td></tr>
<tr><td>The code is refused</td><td>It expired or a newer one was sent</td><td>Use the most recent email in the list</td></tr>
</tbody>
</table>
<h2>When not to use a temporary email</h2>
<p>Verification is the perfect use case, but think about what comes after. If the account matters to you (banking, work, a purchase with a warranty, anything you will need to recover later), use an address you own. A public temp inbox can be read by anyone who types the same name, and that includes a password reset email.</p>
<p>A middle ground: create a free account and reserve your address. It becomes private, and only you can read its messages.</p>
<h2>Frequently asked questions</h2>
<h3>How long do I have to use the code?</h3>
<p>That depends on the site, often 10 to 30 minutes. The email itself stays in your Jetbox Mail inbox for 10 days.</p>
<h3>Can I receive SMS codes with a temporary email?</h3>
<p>No. A temp mail address only receives email. Phone codes need a phone number.</p>
<h3>Is it allowed?</h3>
<p>Using a disposable address to protect your privacy is legal. What is forbidden is using it for fraud, harassment or anything illegal. For more, read <a href="/guides/what-is-temp-mail/">what is temp mail</a>.</p>
""",
},
{
"slug": "temporary-email-to-send-and-receive",
"title": "Temporary Email to Send and Receive: What Is Possible",
"desc": "Can you send from a temporary email? What Jetbox Mail lets you do (write to another address on the site, reply to an email you received) and its limits.",
"date": "2026-12-02",
"cat": "The basics",
"body": """
<p>Most temp mail services only receive. On Jetbox Mail you can do a little more: <strong>write to another Jetbox Mail address</strong> and <strong>reply to an email you received</strong>. Sending brand new emails to any address on the internet is not possible, and there is a good reason for that.</p>
<h2>What you can send</h2>
<ul>
<li><strong>Inbox to inbox.</strong> Tap <strong>Write</strong> above your inbox and send a message to any address ending in @jetboxmail.com or @adresse-temporaire.fr. It lands instantly in that inbox. Useful for testing, or for passing a note between two devices.</li>
<li><strong>A reply to a message you received.</strong> Open the email and tap <strong>Reply</strong>. If the sender is another Jetbox Mail address, the reply goes straight to their inbox. If it is an outside address, the reply is sent by email, in plain text, from your temporary address.</li>
</ul>
<h2>The limits, and why they exist</h2>
<table>
<thead><tr><th>Action</th><th>Possible?</th><th>Limit</th></tr></thead>
<tbody>
<tr><td>Receive from anyone</td><td>Yes</td><td>Messages kept 10 days</td></tr>
<tr><td>Write to a Jetbox Mail address</td><td>Yes</td><td>30 messages an hour</td></tr>
<tr><td>Reply to an outside sender</td><td>Yes</td><td>Plain text, 5 replies a day</td></tr>
<tr><td>Write a new email to any outside address</td><td>No</td><td>Not offered</td></tr>
</tbody>
</table>
<p>Free, anonymous sending is exactly what spammers look for. If it were open, the domains would end up on every block list within days, and you could no longer use them to sign up anywhere. The small limits keep the addresses trusted, which is what you need when you paste one into a form.</p>
<h2>When you really need to send</h2>
<p>If you need a real conversation, with attachments and a history, use an address you own. A free webmail account takes a few minutes to create. Another option is an alias service that forwards to your real inbox and lets you reply through it. Our comparison <a href="/guides/firefox-relay-vs-temp-mail/">Firefox Relay vs temp mail</a> explains the difference.</p>
<h2>Frequently asked questions</h2>
<h3>Will the person see my real address when I reply?</h3>
<p>No. The reply comes from your temporary address, never from your personal inbox.</p>
<h3>Can I attach a file to a reply?</h3>
<p>No, replies are plain text only. You can still receive attachments up to 10 MB.</p>
<h3>Why only 5 replies a day?</h3>
<p>Each outside reply is a real email sent through our servers. The limit keeps the service free and keeps it from being used for spam.</p>
""",
},
{
"slug": "temp-mail-forward",
"title": "Temp Mail Forward: Send Disposable Emails to Your Inbox",
"desc": "How temp mail forwarding works: send messages from a disposable address to your real inbox, or just get an alert. Options, limits and privacy tips.",
"date": "2026-12-02",
"cat": "How to",
"body": """
<p><strong>Temp mail forwarding</strong> means that emails sent to a disposable address are copied to your real inbox, so you do not have to check the temp mail page. It is convenient, but it changes the deal a little: your real inbox is involved again, so it is worth setting up carefully.</p>
<h2>Forwarding or alerts: two ways to stay informed</h2>
<ul>
<li><strong>Full forwarding.</strong> Each message, with its attachments, is sent to your real address. The sender never sees your real address, and you can reply directly to the original sender.</li>
<li><strong>Alert only.</strong> You get a short email that says a new message arrived, with a link to read it on the site. Nothing else reaches your inbox.</li>
<li><strong>Free alerts.</strong> Without paying anything, you can get a browser notification, or a message on Telegram for each new email.</li>
</ul>
<h2>How to set it up on Jetbox Mail</h2>
<ol>
<li>Create a free account and reserve your address: it becomes private.</li>
<li>Go Pro ($1 for 1 year, one-time payment, no renewal).</li>
<li>In <strong>My account</strong>, choose for each address: forward everything, alert only, or nothing.</li>
</ol>
<p>Forwarding is limited to 30 messages a day per account. Beyond that, messages stay readable on the site, they are just not copied to your inbox.</p>
<h2>Options compared</h2>
<table>
<thead><tr><th>Option</th><th>Cost</th><th>What reaches you</th></tr></thead>
<tbody>
<tr><td>Browser alert</td><td>Free</td><td>A notification</td></tr>
<tr><td>Telegram alert</td><td>Free</td><td>The message text in Telegram</td></tr>
<tr><td>Email alert</td><td>Pro</td><td>A short notice with a link</td></tr>
<tr><td>Full forwarding</td><td>Pro</td><td>The whole message and attachments</td></tr>
</tbody>
</table>
<h2>A privacy tip</h2>
<p>Forwarding is perfect for addresses you use with sites you trust a little, like a store you shop at twice a year. For sites you do not trust at all, keep alert only: if the site sells your address, the spam stays on the temp side and never reaches your inbox. If spam starts on one address, delete it and create another.</p>
<p>New to private addresses? Read <a href="/guides/temporary-email-with-password/">temporary email with password</a> first.</p>
<h2>Frequently asked questions</h2>
<h3>Can I forward a public temp inbox?</h3>
<p>No. Forwarding only works for reserved, private addresses, so that nobody can forward an inbox that is not theirs.</p>
<h3>Does the sender see my real email?</h3>
<p>No. They only know the temporary address.</p>
<h3>Can I stop forwarding later?</h3>
<p>Yes, at any time, address by address, from your account.</p>
""",
},
{
"slug": "custom-temporary-email",
"title": "Custom Temporary Email: Choose Your Own Address",
"desc": "Create a custom temporary email with the name you want. How to pick a good name, why easy names are risky, and how to keep the address private.",
"date": "2026-12-02",
"cat": "How to",
"body": """
<p>A <strong>custom temporary email</strong> is a disposable address where you choose the name, like <code>myshop2026@jetboxmail.com</code>, instead of a random string. It is easier to remember and to type on another device. It also comes with one risk you should know about.</p>
<h2>How to choose your address</h2>
<ol>
<li>Open <a href="/">Jetbox Mail</a>.</li>
<li>Tap the address field at the top and type the name you want.</li>
<li>Press Enter or tap <strong>Open inbox</strong>. The inbox for that name opens right away.</li>
<li>Pick the domain: @jetboxmail.com or @adresse-temporaire.fr. It is the same inbox.</li>
</ol>
<p>Names can use letters, numbers, dots, dashes and underscores, from 3 to 40 characters.</p>
<h2>The risk of easy names</h2>
<p>Without an account, an inbox is public: anyone who types the same name reads the same messages. Simple names like <code>test</code>, <code>john</code> or <code>hello</code> are typed by many people every day, and their inboxes are full of other people's codes. If you use one, someone else may read yours.</p>
<table>
<thead><tr><th>Name</th><th>Risk</th></tr></thead>
<tbody>
<tr><td><code>test</code>, <code>admin1</code>, <code>john</code></td><td>Very high, shared by many people</td></tr>
<tr><td><code>shopping-may</code></td><td>Medium, guessable</td></tr>
<tr><td><code>k7r2-shop-mq</code></td><td>Low, hard to guess</td></tr>
<tr><td>Any name, reserved with a free account</td><td>None, only you can read it</td></tr>
</tbody>
</table>
<h2>Make it private</h2>
<p>If you want to keep a custom address, reserve it with a free account. From then on, only you can open the inbox, even if someone types the exact name. A free account reserves one address; Pro ($1 for 1 year) lets you reserve up to 100.</p>
<p>Want to hide the name itself? Each inbox also has an anonymous alias that starts with <code>alt.</code>. Mail sent to the alias lands in the same inbox, but the alias does not reveal the inbox name.</p>
<h2>Frequently asked questions</h2>
<h3>Is my custom name taken?</h3>
<p>Public names are never "taken": anyone can open them. Only a reserved name is blocked for others.</p>
<h3>Can I use my real name?</h3>
<p>You can, but it defeats part of the purpose. A neutral name keeps your identity out of it.</p>
<h3>How do I go back to a random address?</h3>
<p>Tap <strong>New</strong> and a fresh random address appears. More tips in <a href="/guides/how-to-make-a-temporary-email/">how to make a temporary email</a>.</p>
""",
},
{
"slug": "free-temporary-email",
"title": "Free Temporary Email: What Is Really Free",
"desc": "Is a free temporary email really free? What you get at no cost, what some services charge for, and how free temp mail sites pay for themselves.",
"date": "2026-12-02",
"cat": "The basics",
"body": """
<p>A <strong>free temporary email</strong> should cost you nothing and ask for nothing: no sign-up, no card, no phone number. On Jetbox Mail, everything you need to receive a code or a link is free. Here is what that includes, what is paid, and how a free service keeps running.</p>
<h2>What is free on Jetbox Mail</h2>
<ul>
<li>An address ready when the page opens, random or with the name you choose.</li>
<li>Messages kept 10 days, with images and attachments up to 10 MB.</li>
<li>Two domains, same inbox, in case a site refuses one.</li>
<li>An anonymous alias for each inbox.</li>
<li>Writing to another address on the site, and replying to an email you received.</li>
<li>Browser and Telegram alerts.</li>
<li>A free account that makes one address private.</li>
</ul>
<h2>What Pro adds</h2>
<p>Pro costs $1 for a whole year, paid once, with no renewal. It adds up to 100 private addresses, messages kept 30 days, forwarding to your real inbox, and no ads. You do not need it to use the site.</p>
<h2>What other services charge for</h2>
<table>
<thead><tr><th>Feature</th><th>Often paid elsewhere</th><th>On Jetbox Mail</th></tr></thead>
<tbody>
<tr><td>Choosing your own name</td><td>Sometimes</td><td>Free</td></tr>
<tr><td>Keeping messages several days</td><td>Often</td><td>Free, 10 days</td></tr>
<tr><td>Private inbox</td><td>Usually</td><td>Free, 1 address</td></tr>
<tr><td>Many private addresses</td><td>Monthly subscription</td><td>Pro, $1 for 1 year</td></tr>
</tbody>
</table>
<h2>How a free temp mail site pays its bills</h2>
<p>Servers, domains and email delivery cost money. Most free services rely on ads, and some sell premium plans. Jetbox Mail shows a few banners and offers a cheap Pro plan. What a trustworthy service should never do is sell the content of your inbox or ask for personal details it does not need. If a "free" temp mail asks for your phone number, look elsewhere.</p>
<p>For safety tips, read <a href="/guides/is-temp-mail-safe/">is temp mail safe</a>.</p>
<h2>Frequently asked questions</h2>
<h3>Do I need an account?</h3>
<p>No. An account is only useful to make an address private.</p>
<h3>Is there a limit on how many addresses I can use?</h3>
<p>No. You can open as many public addresses as you like. Private, reserved addresses are limited to 1 for free and 100 with Pro.</p>
<h3>Will Pro renew automatically?</h3>
<p>No. It is a one-time payment for one year.</p>
""",
},
{
"slug": "temp-mail-outlook",
"title": "Outlook Temp Mail: Aliases, Limits and Alternatives",
"desc": "Can Outlook give you a temporary email? How Outlook.com aliases work, their limits (10 per account, 10 new per year), and when temp mail is the better pick.",
"date": "2026-12-02",
"cat": "How to",
"body": """
<p>Outlook.com does not offer <strong>temp mail</strong>, but it lets you add aliases: extra addresses that deliver to the same inbox. They are useful for sorting mail, much less for staying anonymous, and Microsoft limits how many you can create.</p>
<h2>How Outlook aliases work</h2>
<p>From your Microsoft account settings, you can add a new @outlook.com address to your account. Mail sent to it arrives in your usual inbox, and you can even send from it. You can also choose which alias is your main sign-in address.</p>
<h2>The limits to know</h2>
<ul>
<li>A personal Microsoft account can have up to 10 aliases in total.</li>
<li>You can create no more than 10 new aliases per year, and deleting one does not give that slot back for the year.</li>
<li>Microsoft also limits how often you can add aliases, so you may have to wait a few days between two new ones.</li>
<li>A deleted @outlook.com alias is generally gone for good: you cannot get it back later.</li>
</ul>
<p>In other words, aliases are a long-term tool. Burning one for a one-time download is a waste.</p>
<h2>Outlook alias or temp mail?</h2>
<table>
<thead><tr><th>Need</th><th>Outlook alias</th><th>Temp mail</th></tr></thead>
<tbody>
<tr><td>Separate address for a newsletter you like</td><td>Good choice</td><td>Too short-lived</td></tr>
<tr><td>Quick sign-up, never used again</td><td>Wastes a limited alias</td><td>Best choice</td></tr>
<tr><td>Site you do not trust</td><td>Linked to your account</td><td>Best choice</td></tr>
<tr><td>Sending emails</td><td>Yes</td><td>Replies only</td></tr>
</tbody>
</table>
<h2>A simple routine</h2>
<p>Keep your Outlook address and one or two aliases for the services you actually use. For everything else, open <a href="/">Jetbox Mail</a>, copy the address, and let the spam stay away from your Microsoft account. If you want one disposable address you can come back to, reserve it with a free account so the inbox stays private.</p>
<p>Gmail user? Read <a href="/guides/temp-mail-gmail/">temp mail Gmail</a>.</p>
<h2>Frequently asked questions</h2>
<h3>Can I create a second Outlook account instead?</h3>
<p>Yes, but it is a real account, often tied to a phone number. A temp address is faster for a quick sign-up.</p>
<h3>Do Outlook aliases hide my main address?</h3>
<p>Only partly: the alias is a different address, but it belongs to your account. If you send from your main address by mistake, it is revealed.</p>
<h3>Does Outlook accept mail from temp addresses?</h3>
<p>Yes, like any other email.</p>
""",
},
{
"slug": "apple-hide-my-email-vs-temp-mail",
"title": "Apple Hide My Email vs Temp Mail: Which to Use",
"desc": "Apple Hide My Email and temp mail both hide your address. How they differ, who each one is for, and how to use both for better privacy.",
"date": "2026-12-02",
"cat": "Comparisons",
"body": """
<p><strong>Apple Hide My Email</strong> and <strong>temp mail</strong> both keep your real address away from websites, but they work in opposite ways. Hide My Email creates addresses that forward to your real inbox and last as long as you want. Temp mail gives you a separate, short-lived inbox. Most people benefit from using both.</p>
<h2>How Hide My Email works</h2>
<p>Hide My Email is part of iCloud+, Apple's paid storage plan. It generates random addresses that forward to your personal inbox. You can create them from Settings on an iPhone, in Safari when a form asks for an email, and they also appear when you use Sign in with Apple. You can deactivate an address at any time to stop receiving its mail.</p>
<h2>How temp mail works</h2>
<p>A temp mail site gives you an inbox on its own domain, with no account and no link to your identity. You read the messages on the site. On Jetbox Mail they stay 10 days, and you can make an address private with a free account.</p>
<h2>Side by side</h2>
<table>
<thead><tr><th></th><th>Hide My Email</th><th>Jetbox Mail</th></tr></thead>
<tbody>
<tr><td>Price</td><td>Included in iCloud+ (paid)</td><td>Free, Pro $1 for 1 year</td></tr>
<tr><td>Needs an Apple account</td><td>Yes</td><td>No account needed</td></tr>
<tr><td>Where mail goes</td><td>Your real inbox</td><td>A separate inbox</td></tr>
<tr><td>Lasts</td><td>Until you deactivate it</td><td>Messages kept 10 days</td></tr>
<tr><td>Works on any device</td><td>Best inside Apple devices</td><td>Any browser</td></tr>
<tr><td>Best for</td><td>Accounts you keep</td><td>One-time sign-ups and codes</td></tr>
</tbody>
</table>
<h2>Which one to pick</h2>
<ul>
<li><strong>Use Hide My Email</strong> for services you will keep using: a store, an app, a newsletter. You get the mail, the site never gets your address, and you can cut it off later.</li>
<li><strong>Use temp mail</strong> for everything you do once: downloading a file, reading an article behind a sign-up wall, testing an app. Nothing from those sites ever reaches your inbox.</li>
</ul>
<p>Not on iPhone? Firefox Relay works in a similar way to Hide My Email: see <a href="/guides/firefox-relay-vs-temp-mail/">Firefox Relay vs temp mail</a>.</p>
<h2>Frequently asked questions</h2>
<h3>Is Hide My Email free?</h3>
<p>It comes with iCloud+, which is a paid plan. Sign in with Apple can also hide your email for apps that support it.</p>
<h3>Can I use temp mail on an iPhone?</h3>
<p>Yes. Open the site in Safari, and add it to your home screen to use it like an app.</p>
<h3>Which is more private?</h3>
<p>Temp mail has no link to your identity at all. Hide My Email is linked to your Apple account, but Apple does not share your real address with the site.</p>
""",
},
{
"slug": "firefox-relay-vs-temp-mail",
"title": "Firefox Relay vs Temp Mail: Masks or Throwaway Inbox",
"desc": "Firefox Relay vs temp mail: how email masks differ from a disposable inbox, free limits (5 masks), Relay Premium, and when each one is the right tool.",
"date": "2026-12-02",
"cat": "Comparisons",
"body": """
<p><strong>Firefox Relay</strong> creates email masks: addresses that forward mail to your real inbox while hiding it from the sender. <strong>Temp mail</strong> gives you a separate inbox you read on a website. Both protect your address, but they suit different situations.</p>
<h2>How Firefox Relay works</h2>
<p>You sign in with a Mozilla account, then generate a mask, an address that forwards to your real email. The free plan gives you 5 email masks. Relay Premium removes that limit, lets you reply from your masks without revealing your address, and adds options like blocking promotional emails. If a mask starts getting spam, you can block or delete it.</p>
<h2>How temp mail works</h2>
<p>No account, no forwarding. You open the site, copy the address, and read the messages there. On Jetbox Mail they stay 10 days. You can reserve an address with a free account to make it private, and reply to emails you received, in plain text.</p>
<h2>Side by side</h2>
<table>
<thead><tr><th></th><th>Firefox Relay</th><th>Jetbox Mail</th></tr></thead>
<tbody>
<tr><td>Account needed</td><td>Yes, Mozilla account</td><td>No</td></tr>
<tr><td>Free addresses</td><td>5 masks</td><td>Unlimited public inboxes, 1 private</td></tr>
<tr><td>Where mail goes</td><td>Your real inbox</td><td>A separate inbox</td></tr>
<tr><td>Replies</td><td>Premium</td><td>Free, plain text, 5 a day</td></tr>
<tr><td>Paid plan</td><td>Relay Premium (subscription)</td><td>Pro, $1 for 1 year</td></tr>
<tr><td>Best for</td><td>Accounts you keep</td><td>One-time sign-ups and codes</td></tr>
</tbody>
</table>
<h2>Which one to use</h2>
<p>Five free masks go fast if you use them for every download and trial. A good split: keep your Relay masks for the services you really use, where you want the mail in your inbox, and use temp mail for everything you do once. That way your masks last, and one-time sites never touch your inbox at all.</p>
<p>On an iPhone, Apple offers a similar tool: see <a href="/guides/apple-hide-my-email-vs-temp-mail/">Apple Hide My Email vs temp mail</a>.</p>
<h2>Frequently asked questions</h2>
<h3>Is Firefox Relay only for Firefox?</h3>
<p>No. It has a website and extensions, and the masks work anywhere you can type an email address.</p>
<h3>Do sites block Relay masks?</h3>
<p>Some sites block known forwarding and disposable domains. With temp mail, switching to the second domain usually solves it.</p>
<h3>Which is more private?</h3>
<p>Temp mail has no account and no link to you. Relay is tied to your Mozilla account but never shows your real address to the sender.</p>
""",
},
]
