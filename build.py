import sys, pathlib, hashlib, json
OUT = pathlib.Path(sys.argv[1])
CSSV = hashlib.md5((OUT/"style.css").read_bytes()).hexdigest()[:8]
JSV = hashlib.md5((OUT/"lang.js").read_bytes()).hexdigest()[:8]
UPDATED_FR = "1er décembre 2026"; UPDATED_EN = "December 1, 2026"
# The privacy page has its own date: it follows the app more often than the terms do.
PRIV_UPDATED_FR = "30 novembre 2026"; PRIV_UPDATED_EN = "November 30, 2026"
# The /go page: a share link's click, counted at PostHog (EU, no cookie) before the App Store.
POSTHOG_KEY = "phc_oCD946SSkJ4tAKrkd6mvr7YiN2otQcJM7UCzpSbLipkP"   # project 331963 (EU); empty = clicks are not counted
POSTHOG_HOST = "https://eu.i.posthog.com"
APPLE_PT = "129654780"   # App Store Connect provider token, read on 08/12/2026 from a campaign link generated on Tcho! (same developer account); to be compared with one generated on Sweaty once it is live
APP_STORE = "https://apps.apple.com/app/id6825698984"

def F(fr, en, tag="span"):
    return f'<{tag} data-l="fr">{fr}</{tag}><{tag} data-l="en">{en}</{tag}>'

def head(t_fr, t_en, d_fr, d_en, home=False):
    return f'''<!doctype html>
<html class="l-en" lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t_en}</title>
<meta name="title-fr" content="{t_fr}"><meta name="title-en" content="{t_en}">
<meta name="description" content="{d_en}">
<meta property="og:title" content="{t_en}"><meta property="og:description" content="{d_en}">
<meta property="og:image" content="https://sweatygame.com/img/hero-wide-8.jpg">
<meta name="theme-color" content="#121016">
<meta name="apple-itunes-app" content="app-id=6825698984">
{HOME_SCRIPT if home else ""}<link rel="icon" href="img/favicon.png"><link rel="apple-touch-icon" href="img/icon.png">
<link rel="stylesheet" href="style.css?v={CSSV}">
<script src="lang.js?v={JSV}"></script>
</head>
<body>
'''

def bar():
    return f'''<div class="wrap bar">
  <a class="logo" href="./" aria-label="Sweaty"><img src="img/wordmark.png" alt="Sweaty" width="600" height="184"></a>
  <nav>
    <a class="hide-s" href="support.html">{F("Aide","Support")}</a>
    <a class="hide-s" href="privacy.html">{F("Confidentialité","Privacy")}</a>
    <a class="hide-s" href="terms.html">{F("Conditions","Terms")}</a>
    <span class="langs" role="group" aria-label="Language"><button data-set="fr" lang="fr">FR</button><button data-set="en" lang="en">EN</button></span>
  </nav>
</div>'''

FOOT = f'''<footer><div class="wrap row">
  <span>© <span id="y">2026</span> Sweaty</span>
  <nav>
    <a href="./">{F("Accueil","Home")}</a>
    <a href="support.html">{F("Aide et contact","Support")}</a>
    <a href="privacy.html">{F("Confidentialité","Privacy Policy")}</a>
    <a href="terms.html">{F("Conditions d'utilisation","Terms of Use")}</a>
  </nav>
</div></footer>
</body>
</html>
'''

def store():
    return f'''<span class="store" aria-label="App Store">
  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2h10a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zm0 3v13h10V5H7zm5 14.2a1 1 0 1 0 0 2 1 1 0 0 0 0-2z"/></svg>
  <span><small>{F("Bientôt sur","Coming soon to")}</small><b>{F("l’App Store","the App Store")}</b></span>
</span>'''

HOME_SCRIPT = r'''<script>
(function () {
  // A visit that comes from a bio link (Instagram adds utm_source=ig, TikTok and the others send their referrer)
  // lands on the dare page, /go, which counts the click by its source and opens the App Store. A direct visit stays here.
  var q = new URLSearchParams(location.search);
  var s = (q.get('s') || '').replace(/[^a-z0-9_-]/gi, '').slice(0, 40);
  var utm = (q.get('utm_source') || '').toLowerCase();
  var ref = (document.referrer || '').toLowerCase();
  var known = [['ig', 'instagram'], ['instagram', 'instagram'], ['tiktok', 'tiktok'], ['facebook', 'facebook'], ['fb', 'facebook'], ['t.co', 'x'], ['twitter', 'x'], ['x.com', 'x'], ['youtu', 'youtube'], ['threads', 'threads'], ['snapchat', 'snapchat'], ['linkedin', 'linkedin'], ['reddit', 'reddit'], ['producthunt', 'producthunt']];
  if (!s) { for (var i = 0; i < known.length; i++) { if (utm === known[i][0] || ref.indexOf(known[i][0]) !== -1) { s = known[i][1]; break; } } }
  // Instagram sometimes tags a bio link with only its click id (fbclid, igsh), without utm_source.
  if (!s && (q.has('fbclid') || q.has('igsh') || q.has('igshid'))) { s = 'instagram'; }
  if (s) { location.replace('/go?s=' + encodeURIComponent(s)); }
})();
</script>
'''

# ---------------- index ----------------
index = head("Sweaty · Le jeu de sport entre amis", "Sweaty · The fitness game for friends",
             "Des défis sportifs entre potes, sur un seul téléphone. 2 à 10 joueurs.", "Workout dares with friends, on a single phone. 2 to 10 players.", home=True) + f'''
<header class="hero">
  <picture>
    <source media="(max-width:860px)" srcset="img/hero-phone-8.jpg">
    <img class="bg" src="img/hero-wide-8.jpg" alt="" width="2000" height="1763">
  </picture>
  {bar()}
  <div class="wrap hero-copy">
    <h1 class="display">{F('<span class="nw">Le jeu</span> <span class="nw">de sport</span> <span class="nw">entre <span class="neon">amis.</span></span>','<span class="nw">The fitness</span> <span class="nw">game for</span> <span class="neon nw">friends.</span>')}</h1>
    <p class="lead">{F("Un seul téléphone · 2 à 10 joueurs","One phone · 2–10 players")}</p>
    {store()}
  </div>
</header>

<section class="band ink">
  <div class="wrap">
    <h2 class="display">{F('<span class="nw">Une partie.</span> <span class="neon nw">Un gagnant.</span>','<span class="nw">One game.</span> <span class="neon nw">One winner.</span>')}</h2>
    <p class="sub">{F("Une carte tombe, tu la joues devant tout le monde, le téléphone compte les points. Face-à-face, records, tenues où le premier qui craque a perdu.","A card comes up, you play it in front of everyone, the phone keeps score. Face-offs, records, holds where the first to crack loses.")}</p>
    <div class="gallery" data-l="fr">
      <figure class="tile"><figcaption><b class="display"><span class="neon">Face-à-face.</span><br>Sans pitié.</b></figcaption><div class="phone"><img src="img/cap7-fr-2.jpg" alt="Carte de duel Genou à terre : Léa contre Mia, mains sur les épaules, la première qui fait poser un genou à l’autre gagne" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">Qui craque<br>en <span class="neon">premier&nbsp;?</span></b></figcaption><div class="phone"><img src="img/cap5-fr-3.jpg" alt="Gainage latéral en cours depuis 23 secondes : Hugo a lâché, Léa, Mia et Sam tiennent encore" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">Bats le<br><span class="neon">record.</span></b><span class="cap">Toute la table y passe</span></figcaption><div class="phone"><img src="img/cap3-fr-4.jpg" alt="Record de squats : Hugo en fait 14, meilleur score pour l’instant, à Mia de jouer" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">Le gagnant<br>prend <span class="neon">tout.</span></b><span class="cap">Le podium à partager en story</span></figcaption><div class="phone"><img src="img/cap5-fr-5.jpg" alt="Podium de fin de partie : Sam gagne avec 7 points" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">De tranquille<br>à <span class="neon">brutal.</span></b><span class="cap">Choisis ton niveau</span></figcaption><div class="phone"><img src="img/cap4-fr-6.jpg" alt="Accueil de Sweaty, onglet Classique : les joueurs et le niveau Brutal" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">Plus de<br>230 défis.<br><span class="neon">Zéro excuse.</span></b><span class="cap">Ou compose ta propre séance</span></figcaption><div class="phone"><img src="img/cap6-fr-7.jpg" alt="Accueil de Sweaty, onglet Custom : les exercices à choisir, squats et gainage latéral cochés" width="620" height="1348" loading="lazy"></div></figure></div>
    <div class="gallery" data-l="en">
      <figure class="tile"><figcaption><b class="display"><span class="neon">Face-off.</span><br>No mercy.</b></figcaption><div class="phone"><img src="img/cap7-en-2.jpg" alt="Knee down duel card: Léa vs Mia, hands on shoulders, first to put the other’s knee on the floor wins" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">Who cracks<br><span class="neon">first?</span></b></figcaption><div class="phone"><img src="img/cap5-en-3.jpg" alt="Side plank hold running for 23 seconds: Hugo dropped, Léa, Mia and Sam are still holding" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">Beat the<br><span class="neon">record.</span></b><span class="cap">The whole table takes a turn</span></figcaption><div class="phone"><img src="img/cap3-en-4.jpg" alt="Squat record: Hugo does 14, best so far, Mia is up next" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">Winner<br>takes <span class="neon">all.</span></b><span class="cap">Share the podium to your story</span></figcaption><div class="phone"><img src="img/cap5-en-5.jpg" alt="End-of-game podium: Sam wins with 7 points" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">From easy<br>to <span class="neon">brutal.</span></b><span class="cap">Pick your level</span></figcaption><div class="phone"><img src="img/cap4-en-6.jpg" alt="Sweaty home, Classic tab: the players and the Brutal level" width="620" height="1348" loading="lazy"></div></figure>
      <figure class="tile"><figcaption><b class="display">230+ dares.<br><span class="neon">Zero excuses.</span></b><span class="cap">Or build your own session</span></figcaption><div class="phone"><img src="img/cap6-en-7.jpg" alt="Sweaty home, Custom tab: the exercises to pick, squats and side plank ticked" width="620" height="1348" loading="lazy"></div></figure></div>
    <p class="hint">{F("Fais défiler →","Scroll →")}</p>
  </div>
</section>

<section class="band ink" style="padding-top:8px">
  <div class="wrap">
    <div class="facts">
      <div class="fact"><b>230+</b>{F("défis illustrés, du fou rire au vrai sport","illustrated dares, from silly to seriously sweaty")}</div>
      <div class="fact"><b>2–10</b>{F("joueurs sur un seul téléphone","players on a single phone")}</div>
    </div>
  </div>
</section>

<section class="ink closing">
  <div class="wrap">
    <div class="mascots" aria-hidden="true">
      <img src="img/m2-easy.webp" alt="" loading="lazy"><img src="img/m2-serious.webp" alt="" loading="lazy"><img src="img/m2-brutal.webp" alt="" loading="lazy"><img src="img/m2-custom.webp" alt="" loading="lazy">
    </div>
    <h2 class="display">{F('<span class="nw">Pas de compte.</span> <span class="nw">Pas de matériel.</span> <span class="neon nw">Zéro excuse.</span>','<span class="nw">No account.</span> <span class="nw">No gear.</span> <span class="neon nw">Zero excuses.</span>')}</h2>
    {store()}
  </div>
</section>
''' + FOOT

def doc(t_fr, t_en, h_fr, h_en, body_fr, body_en, dated=True, updated=(UPDATED_FR, UPDATED_EN)):
    sub = F(f"Dernière mise à jour : {updated[0]}", f"Last updated: {updated[1]}", "p") if dated else F("On répond à chaque message.","We answer every message.","p")
    return head(t_fr, t_en, h_fr, h_en) + f'''<header class="doc-head">
  {bar()}
  <div class="wrap"><h1>{F(h_fr,h_en)}</h1>{sub}</div>
</header>
<main class="doc">
<div data-l="fr">{body_fr}</div>
<div data-l="en">{body_en}</div>
</main>
''' + FOOT

GO_SCRIPT = r'''<script>
(function () {
  var KEY = __KEY__, HOST = __HOST__, PT = __PT__, STORE = __STORE__;
  var q = new URLSearchParams(location.search);
  var s = (q.get('s') || '').replace(/[^a-z0-9_-]/gi, '').slice(0, 40) || __DEFAULT__;
  // Apple's campaign token on the store link: installs per source in App Analytics (needs the provider token).
  // Apple reads at most 30 characters of it, so a source longer than 27 is cut here; the cockpit matches on the same cut.
  var url = STORE + '?mt=8' + (PT ? '&pt=' + encodeURIComponent(PT) + '&ct=' + encodeURIComponent(('go-' + s).slice(0, 30)) : '');
  // One hook drawn at random.
  var hooks = document.querySelectorAll('.go-lead .hook');
  hooks[Math.floor(Math.random() * hooks.length)].className += ' on';
  document.getElementById('store').href = url;
  if (KEY) {
    // A beacon survives the redirect that follows; text/plain spares the CORS preflight, which it would not.
    try {
      var body = JSON.stringify({api_key: KEY, event: 'share_link_clicked', distinct_id: 'go-' + Math.random().toString(36).slice(2),
        properties: {source: s, $process_person_profile: false, $current_url: location.href, $lib: 'sweaty-go'}});
      var sent = navigator.sendBeacon && navigator.sendBeacon(HOST + '/i/v0/e/', new Blob([body], {type: 'text/plain'}));
      if (!sent) {
        fetch(HOST + '/i/v0/e/', {method: 'POST', keepalive: true, headers: {'Content-Type': 'text/plain'}, body: body}).catch(function () {});
      }
    } catch (err) {}
  }
  if (q.has('stay')) {
    document.getElementById('wait').hidden = true;
  } else {
    setTimeout(function () { location.replace(url); }, 1400);
  }
})();
</script>
'''

CONTACT_FR = '<div class="note green contact"><p style="margin:0 0 4px">Écris-nous :</p><a class="mail" href="#">contact</a></div>'
CONTACT_EN = '<div class="note green contact"><p style="margin:0 0 4px">Email us:</p><a class="mail" href="#">contact</a></div>'

# ---------------- privacy ----------------
PRIV_FR = f'''
<div class="note"><b>En bref.</b> Sweaty n'a pas de compte et pas de publicité. Les prénoms, les photos et les films des joueurs restent sur ton téléphone tant que tu ne les partages pas toi-même. L'app compte, de façon anonyme, comment elle est utilisée (parties jouées, cartes passées, partages), jamais qui joue. Nous ne vendons aucune donnée.</div>
<h2>Qui sommes-nous</h2>
<p>Sweaty est une application éditée par Matthias Sobrio, développeur indépendant. Il est responsable du traitement des données décrites ici.</p>
<h2>Ce qui reste sur ton téléphone</h2>
<p>Pour faire tourner une partie, l'app enregistre localement, sur ton appareil uniquement :</p>
<ul>
<li>les prénoms des joueurs que tu saisis et leurs photos ;</li>
<li>le gage que tu écris pour le dernier, si tu en choisis un ;</li>
<li>les films des défis et du gage, si tu en tournes : ils sont gardés le temps de la soirée, pour que tu puisses les partager à la fin de chaque partie, puis effacés quand tu relances l'app ; au fil des parties, seuls les plus récents sont conservés ;</li>
<li>tes réglages, ta séance Custom, tes records et l'avancement de tes parties.</li>
</ul>
<p>Ces données ne sont jamais envoyées sur nos serveurs. Nous n'en avons d'ailleurs pas. Elles restent sur l'appareil jusqu'à ce que tu retires un joueur, que tu changes une photo ou que tu supprimes l'app.</p>
<h2>Appareil photo, micro et photothèque</h2>
<p>L'app te demande l'accès à l'appareil photo quand tu prends la photo d'un joueur ou que tu filmes un défi ou le gage, au micro pour que ce film ait du son, et à tes photos quand tu en choisis une pour un joueur. Tout cela est facultatif : tu peux jouer sans photo ni film, et retirer ces autorisations à tout moment dans Réglages.</p>
<h2>Abonnement et achats</h2>
<p>Le paiement est géré par Apple. Nous ne voyons jamais tes coordonnées bancaires ni ton identifiant Apple.</p>
<p>Pour vérifier si ton abonnement est actif, l'app utilise RevenueCat, un prestataire de gestion d'abonnements. RevenueCat reçoit un identifiant aléatoire créé par l'app, sans lien avec ton nom, ainsi que l'historique de tes achats dans Sweaty, ton pays de boutique et des informations techniques comme la version de l'app et du système. Ces données servent uniquement à activer ce que tu as acheté et à restaurer tes achats. La politique de RevenueCat se trouve sur <a href="https://www.revenuecat.com/privacy">revenuecat.com/privacy</a>.</p>
<h2>Statistiques d'utilisation</h2>
<p>Pour savoir ce qui est joué et améliorer le jeu, l'app envoie des événements à PostHog, un outil de mesure hébergé dans l'Union européenne : ouverture et mise en arrière-plan de l'app, table prête (nombre de joueurs), partie lancée, prolongée, quittée ou terminée (niveau, nombre de cartes, nombre de joueurs, durée, gage choisi ou non), chaque carte jouée ou passée (le défi, son type, son issue et sa place dans la partie), défi filmé, résultat partagé (ce qui est partagé et l'app choisie pour l'envoyer), écran d'abonnement affiché et ce qui y est choisi, demande d'avis affichée, app ouverte depuis un de nos liens. Ces événements portent le même identifiant aléatoire que RevenueCat, la version de l'app et du système, la langue et le pays approximatif déduit de l'adresse IP. Ils ne contiennent jamais de prénom, de photo, de film ni le texte du gage, et aucun identifiant publicitaire n'est lu. La politique de PostHog se trouve sur <a href="https://posthog.com/privacy">posthog.com/privacy</a>.</p>
<p>Quand tu ouvres un lien sweatygame.com/go, par exemple depuis Instagram, TikTok ou un partage reçu, cette page enregistre le clic (la source du lien et le pays approximatif), sans cookie, puis t'envoie vers l'App Store.</p>
<h2>Mises à jour de l'app</h2>
<p>Au lancement, l'app demande à Expo, le service qui distribue ses mises à jour, s'il en existe une nouvelle. Cette demande ne contient que des informations techniques (version de l'app, système) et ton adresse IP, comme toute connexion. La politique d'Expo se trouve sur <a href="https://expo.dev/privacy">expo.dev/privacy</a>.</p>
<h2>Partage</h2>
<p>Quand tu appuies sur Partager, l'image de fin de partie ou le film choisi est transmis à l'app que tu choisis, par exemple Instagram ou Messages. Quand le partage passe par la feuille de partage d'iOS, une courte phrase et un lien sweatygame.com/go l'accompagnent : ce lien indique seulement ce qui est partagé (l'image, le film d'un défi ou celui du gage), rien qui te concerne. Pour ouvrir l'éditeur de story d'Instagram, Sweaty lui transmet aussi son identifiant d'application Meta, rien qui te concerne non plus. Rien n'est partagé sans ton geste. L'image et les films peuvent montrer les prénoms, les photos et les visages des joueurs : demande-leur leur accord avant de publier. Ce que devient le contenu ensuite dépend de la politique de l'app qui le reçoit.</p>
<h2>Avis sur l'App Store</h2>
<p>Après certaines parties, l'app peut demander à iOS d'afficher la fenêtre d'avis de l'App Store. C'est Apple qui décide de l'afficher et qui reçoit ta note ; nous ne voyons ni si elle s'affiche ni ce que tu réponds.</p>
<h2>Ce que nous ne faisons pas</h2>
<ul>
<li>Pas de compte ni de connexion.</li>
<li>Pas de publicité et pas de pistage entre apps ou sites.</li>
<li>Pas d'identifiant publicitaire, pas de demande de suivi.</li>
<li>Aucune vente ni location de données.</li>
</ul>
<h2>Enfants</h2>
<p>Sweaty ne s'adresse pas spécifiquement aux enfants de moins de 13 ans et ne collecte sciemment aucune donnée les concernant.</p>
<h2>Tes droits</h2>
<p>Comme nous ne conservons aucune donnée personnelle sur nos serveurs, la plupart de tes données sont entre tes mains : supprimer l'app les efface. Pour les données d'achat gérées par RevenueCat et les statistiques d'utilisation chez PostHog, tu peux nous demander leur accès ou leur suppression en nous écrivant. Tu peux aussi saisir la CNIL (cnil.fr) si tu estimes que tes droits ne sont pas respectés.</p>
<h2>Modifications</h2>
<p>Si cette politique change, nous mettrons à jour cette page et sa date.</p>
<div class="contact"><h2>Contact</h2>
<p>Une question sur tes données ?</p>
{CONTACT_FR}</div>
'''
PRIV_EN = f'''
<div class="note"><b>In short.</b> Sweaty has no accounts and no ads. Player names, photos and videos stay on your phone unless you share them yourself. The app counts, anonymously, how it is used (games played, cards skipped, shares), never who plays. We never sell data.</div>
<h2>Who we are</h2>
<p>Sweaty is published by Matthias Sobrio, an independent developer, who is the data controller for the processing described here.</p>
<h2>What stays on your phone</h2>
<p>To run a game, the app stores the following locally, on your device only:</p>
<ul>
<li>the player names you type in and their photos;</li>
<li>the forfeit you write for last place, if you pick one;</li>
<li>videos of challenges and of the forfeit, if you film any: they are kept for the evening, so you can share them at the end of each game, then erased the next time you launch the app; as games go by, only the most recent ones are kept;</li>
<li>your settings, your Custom session, your records and game progress.</li>
</ul>
<p>This data is never sent to our servers. We don't run any. It stays on the device until you remove a player, change a photo or delete the app.</p>
<h2>Camera, microphone and photo library</h2>
<p>The app asks for camera access when you take a player's photo or film a challenge or the forfeit, for the microphone so that video has sound, and for your photos when you pick one for a player. All of it is optional: you can play without photos or videos, and revoke these permissions at any time in Settings.</p>
<h2>Subscription and purchases</h2>
<p>Payment is handled by Apple. We never see your payment details or your Apple ID.</p>
<p>To check whether your subscription is active, the app uses RevenueCat, a subscription management provider. RevenueCat receives a random identifier created by the app, not linked to your name, along with your Sweaty purchase history, your store country and technical details such as app and OS version. This data is used only to unlock what you bought and to restore purchases. RevenueCat's policy is at <a href="https://www.revenuecat.com/privacy">revenuecat.com/privacy</a>.</p>
<h2>Usage statistics</h2>
<p>To know what gets played and improve the game, the app sends events to PostHog, an analytics service hosted in the European Union: app opened and backgrounded, table ready (number of players), game started, extended, quit or finished (level, number of cards, number of players, duration, whether a forfeit was picked), each card played or skipped (the challenge, its type, its outcome and its place in the game), challenge filmed, result shared (what is shared and the app picked to send it), subscription screen shown and what is picked on it, rating prompt shown, app opened from one of our links. These events carry the same random identifier as RevenueCat, the app and OS version, the language and an approximate country derived from the IP address. They never contain a name, a photo, a video or the text of the forfeit, and no advertising identifier is read. PostHog's policy is at <a href="https://posthog.com/privacy">posthog.com/privacy</a>.</p>
<p>When you open a sweatygame.com/go link, for example from Instagram, TikTok or a share you received, that page records the click (the link's source and an approximate country), without cookies, then sends you to the App Store.</p>
<h2>App updates</h2>
<p>At launch, the app asks Expo, the service that delivers its updates, whether a new one is available. This request contains only technical details (app version, operating system) and your IP address, as any connection does. Expo's policy is at <a href="https://expo.dev/privacy">expo.dev/privacy</a>.</p>
<h2>Sharing</h2>
<p>When you tap Share, the end-of-game image or the video you pick is handed to the app you choose, such as Instagram or Messages. When the share goes through the iOS share sheet, a short line and a sweatygame.com/go link go with it: the link only says what is shared (the image, a challenge video or the forfeit video), nothing about you. To open Instagram's story editor, Sweaty also passes it Sweaty's Meta app identifier, nothing about you either. Nothing is shared without your action. The image and videos can show the players' names, photos and faces: ask them before you post. What happens to the content next is governed by the receiving app's policy.</p>
<h2>App Store ratings</h2>
<p>After some games, the app may ask iOS to show the App Store rating prompt. Apple decides whether it appears and receives your rating; we never see whether it showed or what you answered.</p>
<h2>What we don't do</h2>
<ul>
<li>No accounts or sign-in.</li>
<li>No ads and no tracking across apps or websites.</li>
<li>No advertising identifier, no tracking prompt.</li>
<li>No selling or renting of data.</li>
</ul>
<h2>Children</h2>
<p>Sweaty is not directed at children under 13 and does not knowingly collect any data about them.</p>
<h2>Your rights</h2>
<p>Since we keep no personal data on our servers, most of your data is in your hands: deleting the app erases it. For purchase data held by RevenueCat and usage statistics held by PostHog, you can ask us for access or deletion by email. If you are in the EU, you may also lodge a complaint with your data protection authority.</p>
<h2>Changes</h2>
<p>If this policy changes, we will update this page and its date.</p>
<div class="contact"><h2>Contact</h2>
<p>A question about your data?</p>
{CONTACT_EN}</div>
'''

# ---------------- terms ----------------
TERMS_FR = f'''
<div class="note"><b>Avant de jouer.</b> Sweaty propose des exercices physiques. Joue à ton rythme, dans un espace dégagé, et arrête dès que quelque chose fait mal.</div>
<h2>L'application</h2>
<p>Sweaty est un jeu de sport entre amis : des défis sportifs à plusieurs, sur un seul téléphone. Elle est éditée par Matthias Sobrio. En utilisant l'app, tu acceptes ces conditions ainsi que le <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">contrat de licence standard d'Apple</a> pour les apps achetées sur l'App Store.</p>
<h2>Santé et sécurité</h2>
<ul>
<li>Sweaty est un jeu, pas un programme d'entraînement ni un avis médical.</li>
<li>Consulte un médecin avant de jouer si tu as un problème de santé, une blessure, si tu es enceinte ou si tu n'as pas fait de sport depuis longtemps.</li>
<li>Échauffe-toi, dégage l'espace autour de toi et joue sur un sol stable.</li>
<li>Arrête immédiatement en cas de douleur, de vertige ou d'essoufflement inhabituel.</li>
<li>Personne n'est obligé de faire un défi. Chacun choisit ses limites, et les autres les respectent.</li>
<li>Les mineurs jouent sous la surveillance d'un adulte.</li>
</ul>
<p>Tu joues sous ta propre responsabilité. Dans la limite permise par la loi, l'éditeur ne peut être tenu responsable des blessures ou des dommages liés à la pratique des défis.</p>
<h2>Abonnement Sweaty Pro</h2>
<p>Une partie de l'app est gratuite. L'abonnement Sweaty Pro débloque le niveau Brutal, le mode Custom et la suite des parties avec « On continue ». Il est proposé à la semaine ou à l'année, au prix affiché dans l'app avant l'achat.</p>
<ul>
<li>Le paiement est débité sur ton compte Apple à la confirmation de l'achat.</li>
<li>L'abonnement se renouvelle automatiquement, sauf si tu le résilies au moins 24 heures avant la fin de la période en cours.</li>
<li>Le renouvellement est facturé dans les 24 heures précédant la fin de la période, au même prix.</li>
<li>Quand un essai gratuit est proposé, il ne concerne que l'offre annuelle. Sans résiliation au moins 24 heures avant sa fin, il se transforme en abonnement payant. La partie non utilisée d'un essai est perdue à l'achat d'un abonnement.</li>
<li>Tu gères et résilies ton abonnement dans Réglages, puis ton nom, puis Abonnements.</li>
<li>Les remboursements sont traités par Apple, sur <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</li>
</ul>
<h2>Contenu</h2>
<p>Les textes, illustrations, personnages et le logo de Sweaty sont protégés. Tu peux partager les images de fin de partie générées par l'app, mais pas réutiliser le contenu de l'app à des fins commerciales.</p>
<h2>Évolution de l'app</h2>
<p>Nous pouvons faire évoluer l'app, ses défis et ses offres. Ces conditions peuvent aussi changer : la date en haut de la page indique la dernière version.</p>
<h2>Droit applicable</h2>
<p>Ces conditions sont soumises au droit français, sans préjudice des droits que te donne la loi de ton pays de résidence.</p>
<div class="contact"><h2>Contact</h2>
{CONTACT_FR}</div>
'''
TERMS_EN = f'''
<div class="note"><b>Before you play.</b> Sweaty involves physical exercise. Go at your own pace, in a clear space, and stop as soon as something hurts.</div>
<h2>The app</h2>
<p>Sweaty is a fitness game for friends: group workout challenges played on one phone. It is published by Matthias Sobrio. By using the app, you accept these terms and <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Apple's Standard License Agreement</a> for apps obtained from the App Store.</p>
<h2>Health and safety</h2>
<ul>
<li>Sweaty is a game, not a training program or medical advice.</li>
<li>Check with a doctor before playing if you have a health condition or injury, are pregnant, or haven't exercised in a long time.</li>
<li>Warm up, clear the space around you and play on stable ground.</li>
<li>Stop immediately if you feel pain, dizziness or unusual shortness of breath.</li>
<li>No one has to take on a challenge. Everyone sets their own limits, and the others respect them.</li>
<li>Minors play under adult supervision.</li>
</ul>
<p>You play at your own risk. To the extent permitted by law, the publisher is not liable for injuries or damage arising from the challenges.</p>
<h2>Sweaty Pro subscription</h2>
<p>Part of the app is free. A Sweaty Pro subscription unlocks the Brutal level, Custom mode and carrying on a game with “Keep going”. It is offered weekly or yearly, at the price shown in the app before purchase.</p>
<ul>
<li>Payment is charged to your Apple account when you confirm the purchase.</li>
<li>The subscription renews automatically unless cancelled at least 24 hours before the end of the current period.</li>
<li>Renewal is charged within 24 hours before the end of the period, at the same price.</li>
<li>When a free trial is offered, it applies to the yearly plan only. Unless cancelled at least 24 hours before it ends, it turns into a paid subscription. Any unused part of a trial is forfeited when you buy a subscription.</li>
<li>Manage or cancel your subscription in Settings, then your name, then Subscriptions.</li>
<li>Refunds are handled by Apple at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</li>
</ul>
<h2>Content</h2>
<p>Sweaty's texts, illustrations, characters and logo are protected. You may share the end-of-game images the app creates, but not reuse the app's content commercially.</p>
<h2>Changes to the app</h2>
<p>We may change the app, its challenges and its offers. These terms may change too: the date at the top shows the latest version.</p>
<h2>Governing law</h2>
<p>These terms are governed by French law, without prejudice to the rights granted by the law of your country of residence.</p>
<div class="contact"><h2>Contact</h2>
{CONTACT_EN}</div>
'''

# ---------------- support ----------------
def qa(q, a): return f'<details><summary>{q}</summary><p>{a}</p></details>'
SUP_FR = f'''
{CONTACT_FR}
<p>Un bug, une idée de défi, un souci d'abonnement : décris-nous ce qui se passe, avec ton modèle d'iPhone si c'est un bug.</p>
<h2>Questions fréquentes</h2>
<div class="faq">
{qa("Comment on joue ?","Ajoute les joueurs, choisis un niveau, de Tranquille à Brutal, ou compose ta séance avec Custom, et pose le téléphone là où tout le monde le voit. Une carte tombe : solo, face-à-face, record ou tous ensemble. On joue, le téléphone compte les points, et le podium tombe à la fin.")}
{qa("Combien de joueurs ?","De 2 à 10, sur un seul téléphone. Pas besoin que chacun installe l'app.")}
{qa("Faut-il du matériel ?","Non. Un peu de place suffit. Certains défis utilisent un mur ou une chaise.")}
{qa("Où vont les photos et les films des joueurs ?","Ils restent sur ton téléphone. Rien n'est envoyé sur internet, sauf si tu partages toi-même l'image de fin de partie ou un film. Les films sont gardés le temps de la soirée, puis effacés quand tu relances l'app.")}
{qa("J'ai changé de téléphone, comment récupérer mon abonnement ?","Ouvre l’écran d’abonnement et touche « Restaurer un achat », avec le même identifiant Apple que pour l'achat.")}
{qa("Comment résilier mon abonnement ?","Sur ton iPhone : Réglages, puis ton nom, puis Abonnements, puis Sweaty. Résilie au moins 24 heures avant le renouvellement.")}
{qa("Comment obtenir un remboursement ?","Les paiements passent par Apple. Fais ta demande sur reportaproblem.apple.com.")}
{qa("Comment effacer mes données ?","Retire les joueurs dans l'app, ou supprime l'app : tout ce qu'elle a enregistré disparaît avec elle.")}
</div>
<p style="margin-top:28px">Voir aussi la <a href="privacy.html">politique de confidentialité</a> et les <a href="terms.html">conditions d'utilisation</a>.</p>
'''
SUP_EN = f'''
{CONTACT_EN}
<p>A bug, a challenge idea, a subscription issue: tell us what happened, with your iPhone model if it's a bug.</p>
<h2>FAQ</h2>
<div class="faq">
{qa("How do you play?","Add the players, pick a level, from Easy to Brutal, or build your own session with Custom, and set the phone where everyone can see it. A card comes up: solo, face-off, record or all together. You play, the phone keeps score, and the podium comes at the end.")}
{qa("How many players?","From 2 to 10, on a single phone. Nobody else needs to install the app.")}
{qa("Do I need any equipment?","No. A bit of room is enough. Some challenges use a wall or a chair.")}
{qa("Where do player photos and videos go?","They stay on your phone. Nothing is uploaded, unless you share the end-of-game image or a video yourself. Videos are kept for the evening, then erased the next time you launch the app.")}
{qa("I got a new phone. How do I get my subscription back?","Open the subscription screen and tap “Restore a purchase”, signed in with the Apple ID you bought with.")}
{qa("How do I cancel my subscription?","On your iPhone: Settings, then your name, then Subscriptions, then Sweaty. Cancel at least 24 hours before renewal.")}
{qa("How do I get a refund?","Payments go through Apple. Request one at reportaproblem.apple.com.")}
{qa("How do I delete my data?","Remove the players in the app, or delete the app: everything it stored goes with it.")}
</div>
<p style="margin-top:28px">See also the <a href="privacy.html">Privacy Policy</a> and the <a href="terms.html">Terms of Use</a>.</p>
'''

# ---------------- go (share links) ----------------
# A link of ours (a profile's bio, ?s=<source>) lands here. One ink screen, Amy daring
# the visitor, the dare in Figtree with its neon marker, the store badge; the click is counted and the App Store opens after a
# beat (&stay=1 keeps the page up, to look at it). GitHub Pages serves this file at /go.
def go_page(default_source):
  return head("Sweaty · Bats-nous", "Sweaty · Beat us",
          "Le jeu de sport entre amis. Installe-la et défie-les.", "The fitness game for friends. Get it and take them on.") + f'''<div class="go-page">
  {bar()}
  <main class="go">
    <div class="go-art"><img class="go-duo" id="duo" src="img/go3-amy.webp" alt="" width="851" height="1000"></div>
    <h1 class="display"><span data-l="fr">Bats-<span class="hl">nous.</span></span><span data-l="en">Beat <span class="hl">us.</span></span></h1>
    <p class="go-lead"><span class="hook">{F("Qui craque en premier ?","Who cracks first?")}</span><span class="hook">{F("Prouve-le.","Prove it.")}</span><span class="hook">{F("Le jeu de sport entre amis.","The fitness game for friends.")}</span><span class="hook">{F("Un exo. Maintenant. Qui gagne ?","One move. Right now. Who wins?")}</span><br>{F("Un seul téléphone · 2 à 10 joueurs.","One phone · 2–10 players.")}</p>
    <a id="store" class="store" href="{APP_STORE}" aria-label="App Store">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2h10a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zm0 3v13h10V5H7zm5 14.2a1 1 0 1 0 0 2 1 1 0 0 0 0-2z"/></svg>
      <span><small>{F("Télécharger sur","Download on")}</small><b>{F("l’App Store","the App Store")}</b></span>
    </a>
    <p class="go-wait" id="wait"><span class="go-bar"><i></i></span>{F("L’App Store s’ouvre…","Opening the App Store…")}</p>
  </main>
</div>
''' + GO_SCRIPT.replace('__KEY__', json.dumps(POSTHOG_KEY)).replace('__HOST__', json.dumps(POSTHOG_HOST)).replace('__PT__', json.dumps(APPLE_PT)).replace('__STORE__', json.dumps(APP_STORE)).replace('__DEFAULT__', json.dumps(default_source)) + FOOT

# The same page under a clean address for a profile's bio: sweatygame.com/instagram counts as source "instagram".
go = go_page('direct')

pages = {
 "index.html": index,
 "go.html": go,
 "instagram.html": go_page('instagram'),
 "tiktok.html": go_page('tiktok'),
 "privacy.html": doc("Sweaty · Confidentialité","Sweaty · Privacy Policy","Politique de confidentialité","Privacy Policy",PRIV_FR,PRIV_EN,updated=(PRIV_UPDATED_FR, PRIV_UPDATED_EN)),
 "terms.html": doc("Sweaty · Conditions d'utilisation","Sweaty · Terms of Use","Conditions d'utilisation","Terms of Use",TERMS_FR,TERMS_EN),
 "support.html": doc("Sweaty · Aide et contact","Sweaty · Support","Aide et contact","Support",SUP_FR,SUP_EN,dated=False),
}
pages['index.html']=pages['index.html'].replace('<body>','<body class="home">',1)
for n in ('go.html', 'instagram.html', 'tiktok.html'):
    pages[n]=pages[n].replace('<body>','<body class="home go-body">',1)
for n, html in pages.items():
    (OUT/n).write_text(html, encoding="utf-8")
print("written", list(pages))
