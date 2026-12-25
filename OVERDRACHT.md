# Overdracht

Elke versie krijgt hier een blok, nieuwste bovenaan. Hetzelfde blok staat in de pull request. Zo weet de ander (en diens Claude) altijd waar het werk staat.

Let op: deze repo is publiek. Geen klantnamen, prijzen, wachtwoorden of prospectmateriaal.

---

## v1.18 (voorstel, nog niet live) – 25 december 2026 – Kai

**Wat is veranderd**
- Het orkest beweegt: iedereen ademt en wiegt licht, de strijkstokken gaan op en neer met de rechterarm. Uit bij "minder beweging" op het apparaat.
- Het orkest speelt het verhaal mee: stil bij de opening, een opmaat en inzet bij de eerste stap (of zodra het geluid aan gaat), en de strijkers vallen stil als het koper wegdraait.
- Violisten en altviolisten houden de hals vast; iedere musicus heeft een iets andere houding.
- Jas van de dirigent: geen naad bij de taille, één kleur rood. De vorm is gelijk.
- Strijkinstrumenten met ronde vorm en taille, bruinere lak; jurken matter; echte bladmuziek op de lessenaars.

**Waarom**
- Alleen de dirigent bewoog, en van dichtbij klopten de handen en de jas niet (Kai).

**Hoe bekijk je het**
- Branch `claude/project-thread-5fkdl3`. Kijk naar de opening en de eerste stap, "When one part is off", Blueprint (de partituur) en Orchestration.

**Wat is nog open**
- Tekenopdrachten en driehoeken zijn vrijwel gelijk aan v1.17; op een echte telefoon en met een videokaart is de snelheid nog niet gemeten.
- De beweging loopt op een vast tempo, niet op de maat van de muziek.

**Volgende stap voor de ander**
- Eerst akkoord van Kai, daarna pull request en review door Maarten.

---

## v1.17 – 7 december 2026 – Maarten

**Wat is veranderd**
- Kaarten: titel en ondertitel in dezelfde maat als de verhaalregels over de film. Het kompas is iets kleiner (52 px, telefoon 36 px).
- Grijs: de eyebrow, de ondertitels en de lopende tekst zijn weer net zo licht als vóór de nieuwe stijl (wit op 72 %).
- Diagram zonder ronde hoeken: de vakken, het kader, het wazige glas erachter en het kompas zijn recht.
- Menu: bij het wisselen tussen Framework en About vervaagt About en glijdt Framework in één vloeiende beweging (0,7 s) naar zijn nieuwe plek.

**Waarom**
- Fijnslijpen van de galerie-stijl na v1.16 (Maarten): rustiger, beter leesbaar, één lijn in de hoeken.

**Hoe bekijk je het**
- Live op https://thecollective.nu/ (ververs hard). Kijk naar een kaart (Blueprint), Our framework en het wisselen naar About en terug; op desktop en telefoon.

**Wat is nog open**
- Op verzoek van Maarten direct op `main` gezet, zonder review vooraf. Kai: kijk het alsnog na.
- De oude regels boven de galerie-laag in `bron/site/styles.css` moeten nog worden opgeruimd.
- Nog niet gedaan uit de stijlopdracht:
  - lijst van drie regels;
  - "Let's talk →" als onderstreepte link;
  - portretten in grijstinten en een footer;
  - het lettertype op het programmabord.
- Tags `v1.13`, `v1.14` en `v1.15` op `main` ontbreken nog.

**Volgende stap voor de ander**
- Kai: bekijk de live site; opmerkingen in een nieuwe branch of een bericht aan Maarten.

---

## v1.16 – 7 december 2026 – Maarten

**Wat is veranderd**
- Nieuwe stijl voor de laag boven de film ("galerie"):
  - letter Instrument Sans (400 en 500, was Inter);
  - koppen in twee tinten (wit en grijs), lopende tekst 12–13 px grijs;
  - logo 10 px met ruime letterafstand, op één lijn met het menu;
  - menu Framework en About licht, ook op mobiel op één regel;
  - rechte hoeken op knoppen en panelen.
- Kaarten: geen glas meer (het kompas blijft). De woorden staan op de film met een zachte donkere waas erachter (op mobiel van onderaf). Geen scheidingslijn boven "How it connects"; de stapbalken zijn 1 px.
- Spelerbalk: geen glas, dunne lijnen van 1 px met 4 px tussenruimte, geen bolletje, dunne iconen. Het eerste en laatste icoon staan op de randen van de kaart erboven.
- Sound on?: Yes en No elk in een klein recht vlak (Yes licht).
- Diagram: precies zoals het was (vakken, wit kader en pijl, maten). Het wazige glas erachter heeft nu dezelfde ronde hoeken als de pijl.
- About en Backstage houden hun wazige glas, zodat alles leesbaar blijft. De balk van Backstage staat op dezelfde hoogte als het menu.
- Bord bij Plan: de rechterpoot stond in de helling en was niet te zien. Het bord staat nu op de hoogte van zijn hoogste voet.
- Opbouw van het diagram: de zin krimpt en vervaagt weer naar het label van zijn vak, zoals het was. Het vervagen erachter glijdt nu (0,3 s) in plaats van te springen.
- Scherpte: pixelRatio hoogstens 2 (telefoons gingen van 1,5 naar 2: scherper, iets zwaarder). Antialias blijft uit.
- Horizon: de naad tussen lucht en grond is zachter, door iets meer nevel.

**Waarom**
- Een rustiger, "museale" uitstraling (Maarten), gekozen na drie proefrondes met screenshots.

**Hoe bekijk je het**
- Branch `maarten/visueel-5`: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/visueel-5/index.html (ververs hard).
- Kijk naar de opening, de opbouw van het diagram, een kaart (Blueprint), Our framework, Backstage en About; op desktop en telefoon.

**Wat is nog open**
- De nieuwe stijl staat als één laag onderaan `bron/site/styles.css` ("The gallery look"). De oude regels erboven die erdoor overschreven worden, moeten nog worden opgeruimd.
- Nog niet gedaan uit de stijlopdracht:
  - lijst van drie regels voor de deelonderdelen;
  - "Let's talk →" als onderstreepte link;
  - portretten in grijstinten en een footer;
  - het lettertype op het programmabord.
- Op mobiel loopt "Run and Change" in de Backstage-tabs van het scherm af (dat was al zo).
- `perf.py`: geen fouten, fps ruim voldoende (desktop 87–110, telefoon 121–140, één meting). `compare.py` is niet zinvol voor een wijziging van de interface; het beeld is vergeleken met de goedgekeurde proef.
- Tags `v1.13`, `v1.14` en `v1.15` op `main` ontbreken nog.

**Volgende stap voor de ander**
- Kai: bekijk de voorbeeldlink en review de pull request. Bij akkoord samenvoegen en `main` taggen als `v1.16`.

---

## v1.15 – 7 december 2026 – Maarten

**Wat is veranderd**
- Overgangen: figuren (musici, publiek, standaards, gras, bord) wisselen met een heel korte fade van 0,03 s. Tijdens die fade wordt eerst hun diepte getekend, zodat je alleen hun voorkant ziet: nooit hun binnenkant, nooit het podium er doorheen, geen ruitpatroon.
- Wat weg moet, gaat zodra de camera begint te bewegen. Wat erbij komt, wordt al neergezet zodra zijn plek buiten beeld is, anders als de camera aankomt.
- Means, de kassa (m3): het orkest blijft gewoon zichtbaar in plaats van half doorzichtig.
- De fade met ruitpatroon uit v1.14 (alpha to coverage) is weg.
- Titels over de film: op desktop iets kleiner (1440 breed: 18 px, was 21). De woorden in de opbouw van het diagram en "Our framework" gaan mee.
- It isn't: het blok staat precies tussen de rand van de kom (duinrand) en de spelers, op elk scherm uitgerekend.

**Waarom**
- Elke langere halve stap gaf een glitch (binnenkant, podium er doorheen of een ruitpatroon). Rustigere, kleinere titels.

**Hoe bekijk je het**
- Branch `maarten/bugfix`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/bugfix/index.html (ververs hard).
- Klik door alle stappen, vooral Plan → Blueprint, de melodielijnen (b3, b4), It isn't en Means; ook op de telefoon.

**Wat is nog open**
- `compare.py` en `perf.py` zijn niet gedraaid.
- Op mobiel raakt "Our framework" de onderrand van het podium.
- Tags `v1.13` en `v1.14` op `main` ontbreken nog.

**Volgende stap voor de ander**
- Kai: bekijk de voorbeeldlink en review de pull request. Bij akkoord samenvoegen en `main` taggen als `v1.15`.

---

## v1.14 – 7 december 2026 – Maarten

**Wat is veranderd**
- Titels over de film: iets kleiner en dichter op elkaar. Alle koppen op de site (beats, kaarten, zijpanelen, Backstage, About, "Our framework") hebben nu één regelafstand (`--leading-head`, 1,2).
- Opening op desktop: de pijl naar beneden verschijnt meteen samen met "Sound on?".
- It isn't: het blok met regels staat iets lager, onder de duinlijn.
- What holds it together: de titel staat vlak boven het diagram, op 40 px (`--fw-gap`). De camera kijkt op desktop iets hoger, zodat de tekst op donkere grond staat.
- Our framework: de titel en de subregel hebben dezelfde grootte en afstand tot het diagram als "What holds it together", op desktop en mobiel.
- Opbouw van het diagram: de zinnen bij Plan, Blueprint, Means en Orchestration, en de naam en subregel bij Run en Change, zijn even groot als de titel erboven. De zin bij Means staat op drie regels.
- Blueprint op mobiel: "The score on every stand" is iets meer ingezoomd.
- Overgangen: musici, publiek en andere figuren glitchen of flitsen niet meer. Een figuur die fadet, wordt nu dicht getekend en bedekt een deel van de beeldpunten (alpha to coverage op de multisample-buffer). Je ziet dus geen binnenkant en het podium schijnt er niet doorheen. Hun schaduw dunt mee uit in plaats van in één keer te verdwijnen. Uitfaden duurt 0,45 s (was 0,18 s).

**Waarom**
- Rustiger en eleganter: één typografie voor alle tekst bij het diagram, en geen knipperend beeld bij de camerabeweging.

**Hoe bekijk je het**
- Branch `maarten/visueel-4`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/visueel-4/index.html (ververs hard).
- Bekijk de opening (pijl), It isn't, de opbouw van het framework, Our framework, en de stap van Plan naar Blueprint (ook op de telefoon).

**Wat is nog open**
- Op telefoons (2 samples in plaats van 4) heeft een figuur halverwege de fade een fijn ruitpatroon; op een echt scherm is dat heel klein. Testen op een echte telefoon.
- `compare.py` en `perf.py` zijn niet gedraaid na de nieuwe fade.
- Op mobiel raakt "Our framework" de onderrand van het podium.
- Backstage, plaatje Run and Change: omlijnde vakjes, hoofdletters en een pil; dat gaat tegen de stijlregels in.
- Tag `v1.13` op `main` ontbreekt nog.

**Volgende stap voor de ander**
- Kai: bekijk de voorbeeldlink en review de pull request. Bij akkoord samenvoegen en `main` taggen als `v1.14`.

---

## v1.13 – 7 december 2026 – Maarten

**Wat is veranderd**
- Modellen: geen lichte flits meer als groepen musici verschijnen of verdwijnen. Een figuur die aan het faden was, verborg soms het podium erachter, waardoor de lucht erdoor scheen. Het land en het podium worden nu eerst getekend. Uitfaden gaat nu kort en in een rechte lijn (0,18 s), ook tijdens een camerabeweging, zonder nabeeld.
- Blueprint "One melody" (b3/b4): alleen de melodiespelers staan in beeld (de rest was al onzichtbaar door dezelfde fout; dat blijft zo).
- It isn't: "Different roles" begint sneller (0,5 s na aankomst in plaats van 1,2 s).
- Titels over de film: de grijze regel eronder heeft nu dezelfde grootte en dikte als de witte titel, en alles is iets kleiner voor meer rust. Wit boven grijs heeft overal dezelfde afstand (ook in de uitlegpanelen, het framework-paneel en Backstage).
- What holds it together: kortere regel ("Three parts and a conductor.").
- Backstage: een probleem klapt open op de plek waar je tikt (antwoord, "Solved in" met de onderdelen, slotlink), in plaats van als blok bovenaan. "Solved in" gaat naar dat onderdeel met hetzelfde probleem open. De lijst staat in de body-kleur. Geen puntjes meer in de tabs.
- Backstage op mobiel: eerst het plaatje, dan de tekst, dan de pills; de tabs staan gelijk met "Backstage".
- About us: kortere teksten ("That's where we help." in plaats van "We fix the music, not the musicians."), zodat de pagina op een telefoon (vanaf 375×667) zonder scrollen past.
- Opening op mobiel: "Sound on?" en de pijl staan op de hoogte van de spelerbalk.

**Waarom**
- Rustiger beeld zonder flitsen, één typografie voor titel en subregel, en een probleemlijst die werkt zonder heen en weer springen.

**Hoe bekijk je het**
- Branch `maarten/visueel-3`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/visueel-3/index.html (ververs hard).
- Bekijk It isn't (de secties die één voor één oplichten), de titels over de film, Backstage (open een probleem, tik op "Solved in"), en op de telefoon About us, Backstage en de opening.

**Wat is nog open**
- About: "in Run and in Change" is uit de tekst gevallen; terugzetten als Kai dat wil.
- Na de merge: tag v1.13.

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.12 – 7 december 2026 – Maarten

**Wat is veranderd**
- Framework-pagina (telefoon): de subtitel "Open a part to see what it does." schuift nu mee met de kop en het diagram als je een onderdeel opent of sluit.
- Opening: "Sound on?" staat op de telefoon lager, onderaan, zodat er meer ruimte is tussen de vraag en het orkest. De pijl naar beneden komt pas na je antwoord (Yes of No), op de plek van de vraag. Scroll je zonder te antwoorden, dan verdwijnt de vraag (hij lag anders over de spelerbalk); de geluidsknop in de balk blijft.
- Backstage, rechterkolom: geen titel meer boven de uitleg van een onderdeel. De tekst vervaagt na een paar regels, met een slotlink "How we work on it with you" eronder (opent het Backstage pass-venster). De namen van de onderdelen (Plan, Blueprint, Means, ...) staan vet en wit. Run and Change is één alinea.
- Backstage: alle lopende tekst in de body-kleur (grijs); een deel stond nog wit.
- Telefoon: bij Means, Run en Change zoomt de camera verder in (muzikanten, kassa, repetitie).

**Waarom**
- Rustiger opening op de telefoon, één kleurgebruik in Backstage, en de diepere uitleg hoort achter de pass.

**Hoe bekijk je het**
- Branch `maarten/visueel-2`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/visueel-2/index.html (ververs hard).
- Op de telefoon: de opening (Sound on?, dan de pijl), Means, Run & Change, en de framework-pagina (open een onderdeel). Op desktop: Backstage, tabs Plan en Run and Change.

**Wat is nog open**
- Tekst van de slotlink ("How we work on it with you") bevestigen.
- Na de merge: tag v1.12.

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.11 – 6 december 2026 – Maarten

**Wat is veranderd**
- Piano: de vleugel stak door de tweede violen heen. De pianist zit nu verder naar achteren, links achter de harp, zodat de vleugel vrij staat. De muzikanten zijn daarvoor opnieuw gebakken (alleen `orchestra.glb` is veranderd).
- It isn't: bij "Different capabilities" lichten de instrumenten op in de highlight-kleur (crème); bij "Different perspectives" blijft dat zo, zodat de kleur niet verspringt. Bij Means gloeien de instrumenten nog in hun eigen kleur.
- Framework-opbouw: de korte zinnen staan iets langer in beeld (2,0 s; stap 2,7 s, Orchestration 4,4 s).
- Telefoon: bij Means, Run en Change staat de camera dichter op het model (de muzikanten, de kassa en de repetitie).

**Waarom**
- Het beeld klopt weer (geen instrument door de musici heen), en de stappen zijn beter te volgen op de telefoon.

**Hoe bekijk je het**
- Branch `maarten/visueel`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/visueel/index.html (ververs hard).
- Bekijk de opening en It isn't (piano links, de instrumenten bij Different capabilities), de framework-opbouw, en op de telefoon Means en Run & Change.

**Wat is nog open**
- Na de merge: tag v1.11.

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.10 – 5 december 2026 – Maarten

**Wat is veranderd**
- Telefoon, framework-pagina: de kop, het diagram en de Backstage-link staan als één blok midden op het scherm. Tik je een onderdeel aan, dan schuift het blok omhoog en komt het paneel er vlak onder, zodat het diagram zichtbaar blijft. De camera kijkt iets lager, zodat het podium boven de kop staat.
- Framework-pagina, desktop: het paneel van een onderdeel staat nu direct naast het diagram (32px ertussen), ook op een breed scherm. Het stond tegen de rechterrand van het scherm.
- Telefoon, story: bij Blueprint, Means, Orchestration en het eerste deel van Run & Change staat de scène nu helemaal boven het paneel, zoals al bij Plan.
- Het kleine diagram in de uitlegpanelen licht alleen het eigen onderdeel op; de rest is grijs (het oplichten van eerdere en verwante onderdelen is weg).
- Framework-opbouw: kortere zinnen, bijv. "Plan, the piece we choose to play." en "Orchestration, keeping everything in time, as a conductor." De stappen zijn daardoor 0,4 s korter. De subtekst van Run en Change is nu grijs, net als de rest van de zinnen (hij was rood).
- Uitlegpanelen en het paneel op de framework-pagina: 4px tussen de titel en "1/4 · …", en tussen het grijze label en de titel.
- About: de koppen van de drie kolommen zijn even groot als onze namen.
- iPhone, balk bovenin: de truc die de kleur uit het beeld las (één pixel) en het randje van 1px zijn weg. De balk is nu altijd donker: nieuwere Safari kan de kleur van het 3D-beeld niet volgen.

**Waarom**
- Op de telefoon blijft het beeld zichtbaar naast de tekst; op desktop horen paneel en diagram bij elkaar.
- Kortere zinnen lezen sneller, en één opgelicht onderdeel per paneel is duidelijker.

**Hoe bekijk je het**
- Branch `maarten/mobiel`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/mobiel/index.html (ververs hard).
- Op de telefoon: loop de story door van Plan tot Run & Change, en open de framework-pagina met een onderdeel. Op desktop: de framework-opbouw, de framework-pagina op een breed scherm, en About.

**Wat is nog open**
- Kai: akkoord met de kortere zinnen in de framework-opbouw?
- Op een echte iPhone controleren: de foto van Kai op About.
- Na de merge: tag v1.10.

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.9 – 5 december 2026 – Maarten

**Wat is veranderd**
- Vertelstructuur: binnen de vijf onderdelen (Plan t/m Run & Change) spreekt alleen het paneel. Het paneel schuift één keer omhoog bij Plan en één keer weg bij "question"; daartussen wisselt alleen de inhoud met een korte crossfade, op het moment dat de camera beweegt (geen overlap meer van Blueprint en Means). Terug en via de tijdlijn werkt het net zo. Bij verminderde beweging wisselt het direct.
- Geen tekst meer bovenin beeld binnen de onderdelen: de caption staat in het paneel, direct onder de titel, even groot maar grijs ("1/4 · The score on every stand"). De titel staat er vanaf de eerste stap. m3: "The box office funds the season".
- Het paneel wordt nooit hoger dan ongeveer 60% van het scherm. Run & Change: de zin "So while tonight's concert plays…" is uit het paneel en staat in gewone taal in Backstage ("While today runs, what comes next is already being built."). Minder ruimte rond de Backstage-knop.
- Framework-opbouw: Plan, Blueprint, Means en Orchestration verschijnen als korte zin met de kernwoorden in wit (bijv. "A plan, which piece we choose to play and leave out."). Die stappen duren daardoor iets langer (2,9 s; Orchestration 4,3 s). De harp verdwijnt nu even snel als de rest.
- Framework-pagina: het diagram is even groot als bij de opbouw, staat dichter onder de kop, de Backstage-link er dicht onder; met een open onderdeel schuift het alleen opzij als dat nodig is (breed scherm: blijft staan). Het rode oplichten van Plan bij het eerste bezoek is weg. Het paneel staat op desktop verticaal in het midden.
- Backstage: rechts staat eerst de uitleg van het onderdeel; de tekst van een methode pas na een klik op een pill.
- About: kleine kolomkoppen, "In plain language everyone understands." in plaats van de 200-slide deck, de link naar het framework weg (staat in het menu). Geen komma meer achter de openingszin.
- iPhone: de balk bovenin kleurt ook mee via een vast randje bovenin (nieuwere Safari negeert theme-color), onderin blijft donker. De teamfoto's zonder CSS-filter (kon in Safari leeg blijven).

**Waarom**
- Meer eenheid in de storyline: grote tekst alleen tussen de bedrijven, één paneel binnen de onderdelen.
- Rustiger framework-pagina en Backstage die eerst uitlegt wat een onderdeel is.

**Hoe bekijk je het**
- Branch `maarten/volgende`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/volgende/index.html (ververs hard).
- Loop de story door van "What holds it together" tot "question", vooruit en terug; open de framework-pagina, een onderdeel en Backstage; kijk ook op de iPhone (balk bovenin, foto van Kai).

**Wat is nog open**
- Op een echte iPhone controleren: de kleur van de balk bovenin en de foto van Kai.
- In Backstage staan in de uitlegteksten van Means, Orchestration, Run en Change nog orkestbeelden; gewone-taalversies voorstellen?
- Na de merge: tag v1.9.

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.8.1 – 4 december 2026 – Maarten

**Wat is veranderd**
- Telefoon: de balk met de tijd bovenin (iPhone) krijgt de kleur van de bovenkant van het beeld, per stap (de lucht, of de donkere kom), in plaats van altijd donkerrood. De site leest bij aankomst één pixel bovenin en geeft die kleur door (`theme-color`).
- Framework-opbouw op de iPhone: als een naam groot in het midden verschijnt, worden de andere delen nu ook daar wazig en gedimd (zoals op desktop). Safari negeerde het CSS-filter op delen van de tekening; nu is het een filter in de tekening zelf plus gewone doorzichtigheid.

**Waarom**
- De lucht loopt zo door tot achter de tijd en de rand van de iPhone; de opbouw van het framework ziet er op de iPhone hetzelfde uit als op desktop.

**Hoe bekijk je het**
- Na de merge op een iPhone in Safari: de balk bovenin kleurt mee met elke stap, en bij "What holds it together" wordt de rest wazig als een naam groot verschijnt.

**Wat is nog open**
- Na de merge: tag v1.8.1.

**Volgende stap voor de ander**
- Kai: kort bekijken en mergen. Merge betekent live.

---

## v1.8 – 4 december 2026 – Maarten

**Wat is veranderd**
- De problemen zijn verhuisd naar Backstage (overal). De framework-pagina toont alleen nog het framework, in het midden, met de Backstage-link eronder; op de telefoon is het framework zo groot als in de eerste verhaalstap. In Backstage staan de problemen per onderdeel ("Problems it helps solve"), en een probleem aantikken zet het als lens bovenaan. De lijst "Problems we see" en het zijpaneel per probleem zijn weg (ook uit de code). De stap in de tijdlijn heet nu "Our framework".
- De Backstage-link onder het framework opent bij het onderdeel dat open staat, anders bij het laatst bekeken onderdeel (op de telefoon ligt het paneel over de link), anders bij Plan.
- Uitlegkaarten in de story: het kleine grijze label blijft, de titel in de maat van de zijpanelen, daarna de lopende tekst.
- Op de telefoon verschijnt het paneel van een onderdeel onder het framework (onder de Backstage-link), zodat het framework zichtbaar blijft; op een kleine telefoon is het minstens 260px hoog en mag het de onderrand van het figuur bedekken. Op desktop staat het paneel rechts naast het framework.
- About terug zoals in v1.6 (grote titel, kleinere kolomkoppen, overal dezelfde maat lopende tekst), nu als één egaal wazig paneel. De zin "Not just the loudest section." is weg uit de eerste kolom.
- Menu: op desktop de opmaak van v1.6 met de naam "Our framework"; op de telefoon rechts uitgelijnd onder elkaar (Our framework boven, About us eronder), met een kleine ruimte ertussen.

**Waarom**
- Eén plek voor de problemen (Backstage) en een rustige framework-pagina.
- Overal dezelfde kaart-opmaak; menu en About waren mooier zoals ze waren.

**Hoe bekijk je het**
- Branch `maarten/verder`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/verder/index.html (ververs hard).
- Open de framework-pagina (Our framework rechtsboven), tik een onderdeel aan en daarna Backstage; bekijk een uitlegkaart in de story en About, ook op de telefoon.

**Wat is nog open**
- Kai: akkoord dat de probleemlijst van de framework-pagina weg is en alleen in Backstage staat?
- Na de merge: tag v1.8.

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.
---

## v1.7 – 4 december 2026 – Maarten

**Wat is veranderd**
- Framework-figuur: vierkant in plaats van rond. Orchestration is het vierkante kader met de pijl rondom; Plan, Blueprint en Means stoppen waar Change stopt; Run en Change steken erboven uit met hun naam en bijschrift erin; overal dezelfde marge; een wazig glasvlak erachter. Het kleine figuur in de uitlegkaarten is hetzelfde vierkant, kleiner, zonder lijnen en zonder kleur (tinten wit).
- Uitlegkaarten: een kaart verschijnt pas als zijn titel er is (de eerste stap toonde een bijna lege kaart). Op de telefoon staat "How it connects" er niet meer in (drie delen).
- Zijpanelen bij het framework: onder het label één witte titel (de vraag). Kruisjes 8px uit de hoek. About en de Backstage-koppen hebben hetzelfde ontwerp: één titelmaat, label grijs, titel wit.
- Backstage: geen verwijzingen meer naar het orkest (label alleen "Blueprint" enz., "works in the framework", Run and Change: "Does today flow, and is tomorrow being built?").
- 3D: het licht is dramatischer (bijna geen vullicht, iets donkerder; de lage zon zet de accenten). De heuvels zijn gladder (geen scherpe glitchpuntjes). Het publiek draagt zwart (opnieuw gebakken; het orkestbestand is gelijk gebleven).
- Opening: "Sound on?" en de pijl komen sneller; het laadpercentage staat dicht onder de tekst. "It isn't" staat iets hoger, "The score on every stand" lager.
- Menu: "Our framework" in plaats van "The Framework"; op de telefoon staan de twee knoppen onder elkaar rechtsboven. "So, how does your organisation sound?" staat op de telefoon lager.
- Kai's foto op About laadt nu meteen (lui laden werkte niet goed op de telefoon).

**Waarom**
- Een rustiger, strakker figuur dat bij de panelen past, en een beeld met meer drama rond het orkest.
- Minder lege of dubbele elementen; overal dezelfde koppen.

**Hoe bekijk je het**
- Branch `maarten/diagram-en-mobiel`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/diagram-en-mobiel/index.html (ververs hard).
- Kijk naar "What holds it together", de problemen-pagina, een uitlegkaart, Backstage, About en de opening, ook op de telefoon.

**Wat is nog open**
- Kai: het figuur is nu vierkant. Jij koos op 20 oktober de ronde variant B2 en hield het open; graag akkoord of terug naar rond.
- Op een kleine telefoon (375×667) scrolt About iets meer dan voorheen.
- Op de telefoon ligt "Sound on?" nog over de Backstage-link in de uitlegkaart.
- Na de merge: tag v1.7.

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.6 – 4 december 2026 – Maarten

**Wat is veranderd**
- Opening: de tijdlijnbalk is er pas na de eerste scroll. Na "Sound on?" verschijnt onderin een pijl naar beneden (zelfde hoogte als "Sound on?"); klikken op de pijl is een stap. De openingstekst is kleiner en staat in het laadscherm en daarna precies in het midden, op dezelfde plek.
- Titels over het beeld (opening, "It isn't.", "What holds it together", bijschriften, de vraag): één maat en de dikte van de kaarttitels. Na de opening staan ze iets lager; "So, how does your organisation sound?" op desktop op 2/5 van het scherm.
- Tijdlijnbalk: linksonder, even breed als de uitlegkaart en er recht onder, in hetzelfde glas en met dezelfde hoeken (8px voor alle panelen). Geen naam meer in de balk (wijs een streepje aan voor de naam). Staat er een kaart, dan blijft de balk staan.
- Typografie naar het voorbeeld van Maarten: in de zijpanelen staan label, titel en vraag als één blok in één maat (wit en grijs). Op About hebben de kolomkoppen die maat. Alle links (Backstage, Let's talk, The framework) zijn tekst met een klein vierkant pijltje, zo groot als de lopende tekst. Het label in de verhaalkaarten is grijs.
- Menu bovenin, "Sound on?" en de pijl: alleen tekst, geen achtergrondvlak.
- Opgeschoond: zo'n 38 regels oude stijl die niet meer gebruikt werden zijn weg; alle tekstmaten komen uit het design systeem. "Problems we see" en "Our framework" hebben nu dezelfde ruimte tot hun subregel.

**Waarom**
- Rustiger begin en een rustiger beeld: minder bediening in beeld, één typografische stem.
- De code blijft schoon, zodat nieuwe onderdelen vanzelf in het systeem passen.

**Hoe bekijk je het**
- Branch `maarten/model-aanpassingen`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/model-aanpassingen/index.html (ververs hard).
- Laad de site (laadscherm, pijl, eerste scroll), loop de story door, open de problemen en About, en kijk op de telefoon.

**Wat is nog open**
- Op de telefoon ligt "Sound on?" nog over de Backstage-link in de uitlegkaart.
- De tijdlijnbalk lijkt iets donkerder dan de kaart doordat onderin een donkere laag over het beeld ligt; die kan weg als we dat willen.
- Na de merge: tag v1.6.

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.5 – 4 december 2026 – Maarten

**Wat is veranderd**
- Nieuwe stijl zonder de typische "AI-look": één lettertype, Inter (gratis, lijkt op Apples SF), in plaats van Garamond met schuine subteksten. Geen kleine HOOFDLETTER-labels meer (alleen het logo "THE COLLECTIVE" linksboven), geen pilvormige knoppen en geen randen of scheidingslijnen. Knoppen, blokjes en panelen hebben een zachte vulling.
- Design systeem: alle afstanden en tekstgroottes komen uit één lijst bovenin `bron/site/styles.css` (ruimte in stappen van 4px, tekstgroottes per rol). Uitleg in CLAUDE.md onder "Design system".
- Framework-figuur: getekend met vlakken in plaats van lijnen. Plan, Blueprint, Means, Run, Change en Orchestration met hun bijschriften in één grootte.
- Problemen-pagina: één knop Backstage onder het framework-figuur. Die opent Backstage bij het deel dat open staat, anders met het open probleem als lens, anders bij Plan. In de zijpanelen staat geen Backstage-knop meer.
- Uitlegkaarten: meer ruimte boven de knop Backstage. Het kompasje kleurt de verwante delen rustiger, zodat de dirigent het felst blijft. De kaart "The complexity" bij "It isn't" is weg (de spelerbalk toont de naam en voortgang al). De streepjes per stap in de andere kaarten blijven.
- About: titel "We help organisations work as one.", de link heet "The framework", "Recognise this?" in plaats van "Sounds familiar?", meer ruimte tussen de onderdelen.
- Kleiner: "Sound on?" in een kleinere letter; The Framework en About us dichter bij elkaar.
- Telefoon: de kaart staat dichter op de spelerbalk; een lange naam duwt de geluidsknop niet meer uit de balk; de kop "Our framework" scrolt even snel mee als het figuur.

**Waarom**
- Een eigen, rustige uitstraling in plaats van standaardpatronen die naar AI ruiken.
- Eén systeem voor maten, zodat alles overal klopt en nieuwe onderdelen vanzelf passen.

**Hoe bekijk je het**
- Branch `maarten/design-aanpassingen`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/design-aanpassingen/index.html (ververs hard).
- Loop de hele story door, open About, de problemen (klik een deel aan en dan Backstage onder het figuur), en kijk ook op de telefoon.

**Wat is nog open**
- Teksten op About zijn voorstellen van Maarten: titel "We help organisations work as one." en "Recognise this?". Kai: akkoord of beter?
- Op de telefoon ligt "Sound on?" nog over de knop Backstage van de uitlegkaart (al gezien in v1.3).
- Restart Soft (het lettertype van de 2D-site) hebben we alleen als trial; dat mag niet op een publieke site. Wil je het toch, dan is een webfontlicentie nodig.
- Na de merge: tag v1.5 (en v1.4 als die er nog niet is).

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.4 – 2 december 2026 – Maarten

**Wat is veranderd**
- Backstage (de pagina achter de knop Backstage bij een probleem of framework-deel) is opnieuw ontworpen. Eén vlak van mat glas, zonder dividers, met één vaste reeks afstanden.
- Bovenbalk: links "Backstage", dan de tabs per deel (een streepje schuift mee naar de gekozen tab), rechts de knop "Backstage pass". Die opent een klein venster met het wachtwoord en "Ask for one" (mail). De pass staat niet meer in de rechterkolom.
- Elke tab opent met het deel: het label, de vraag als titel en een schuine subtekst. Blueprint: "What has to change?" met een eigen subtekst. Die vraag staat ook in het Blueprint-paneel bij de problemen.
- Links het plaatje met de methodes per stap eronder. Bij Plan staat elke kolom onder zijn stap; op lage schermen worden het rijen. Het bovenste deel past op een desktopscherm met de balk in beeld (gemeten tot 1440×790).
- Rechts de gekozen methode: één alinea (nieuw, per methode) die doorloopt in het begin van de pass-tekst en dan vervaagt, met een slotregel. Onderaan "How it connects" en "Problems it helps solve". Een probleem aanklikken zet het als lens bovenaan de pagina, en de delen die het oplossen krijgen een stipje in de tabs.
- Blueprint-plaatje nieuw: domeinen als kolommen, value streams als pijlvormige boxen, capabilities A tot E met bewegende proceslijnen. Wijs een capability aan en hij klapt open met Process, Data en Tech. "Stand out" heet nu "differentiation".
- Scripts: `bron/backstage/encrypt.py` schrijft per tekst een openbare voorproef van 60 woorden. `bron/backstage/teasers.py` voegt die toe aan het bestaande `site/backstage.json` met alleen het wachtwoord.
- De v1.3 van Kai zit erin (samengevoegd, één conflict in de stylesheet opgelost).

**Waarom**
- De Backstage pass is het betaalde deel en hoort als duidelijke knop bovenin, niet tussen de inhoud.
- De rechterkolom krijgt zo ruimte voor uitleg over de methode, hoe het deel samenhangt met de rest, en de problemen.
- Rustiger en duidelijker: ruimte in plaats van lijnen, alles in één scherm.

**Hoe bekijk je het**
- Branch `maarten/werk`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/maarten/werk/index.html (ververs hard).
- Klik 10 (problemen), klik een framework-deel aan en dan Backstage. Probeer de tabs, de Backstage pass, een probleem onderaan, en bij Blueprint de capabilities.

**Wat is nog open**
- Concepten van Maarten, te checken: de uitleg per methode (`ABOUT`), "How it connects" (`CONNECTS`, de zin van Blueprint is van Maarten), de vraag bij Run and Change, en de voorbeeldindeling van het Blueprint-plaatje (`BLUEPRINT_MAP`). Alles in `bron/site/content.js`.
- De vervagende pass-tekst toont nu alleen de openbare uitleg. Met het wachtwoord: `BACKSTAGE_PASSWORD=... python3 bron/backstage/teasers.py && python3 bron/build.py`. Let op: de eerste 60 woorden van elke pass-tekst worden dan openbaar, ook in deze publieke repo. Eerst samen besluiten.
- Gezien in v1.3: op de telefoon ligt het vraagje "Sound on?" over de knop Backstage van de verhaalkaart.
- Na de merge: tag v1.4 (en v1.2, v1.3 als die er nog niet zijn).

**Volgende stap voor de ander**
- Kai: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.3 – 2 december 2026 – Kai

**Wat is veranderd**
- Bediening: de geluidsknop zit nu in de spelerbalk onderin, naast Volgende. Bovenin staat naast "About us" een knop "The Framework", die direct naar de klik met de problemen en het framework gaat.
- Klik 2 ("It isn't"): een rustige kaart linksonder met een balkje per stap, zodat je ziet dat het vanzelf doorloopt. "Different roles" start ruim een seconde eerder. Bij "Different perspectives" klinkt de muziek niet meer vals (het trillende effect is weg, het geluid leunt nu links en dan rechts).
- Verhaalkaarten: geen Lorem ipsum meer. De kaart bouwt zich per stap op met de eigen tekst (kop en kompas, dan de titel, dan de tekst). Elke kaart heeft onderaan "How it connects": één regel over hoe het deel samenhangt met de andere delen, en het kompas licht die delen vermiljoen op. Er is een korte rust voordat de kaart komt, en de scène wordt aan die kant iets donkerder.
- Elke verhaalkaart heeft een knop "Backstage", die naar de problemen-klik gaat met dat deel open.
- Framework (klik 3): Run komt pas als de Orchestration-pijl rond is.
- Problemen (klik 10): onder beide koppen een uitnodigende regel, en bij het eerste bezoek lichten één probleem en één deel kort op.
- About us: namen, foto's en één regel per persoon (Maarten en Kai).
- Programmaborden: "Presented by The Collective".

**Waarom**
- De bediening hoort bij elkaar, en het framework moet vanaf elke plek te vinden zijn.
- Bezoekers klikten bij "It isn't" te vroeg door, omdat ze niet zagen dat het vanzelf liep.
- De kaarten moeten de aandacht trekken en laten zien hoe de delen samen één geheel vormen.

**Hoe bekijk je het**
- Branch `claude/project-thread-xenkus`. Voorbeeld: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/claude/project-thread-xenkus/index.html (ververs hard).
- Let op klik 2, de kaarten bij Blueprint, Means en Run and Change, de knop "The Framework" en About us.

**Wat is nog open**
- Muziek: beide nummers zijn bewerkingen van bestaande hits, van YouTube, zonder licentie. Kai laat ze voorlopig staan. Er is een eigen alternatief gemaakt (per sectie los), dat nog niet in de site zit.
- Een vierkantere framework-figuur: drie schetsen gemaakt, staat even stil.
- About us past op kleine telefoons niet meer helemaal zonder scrollen.
- De teksten bij "How it connects" en de Backstage-teksten zijn nog concepten.
- Na de merge: tag v1.3 (via GitHub Releases), en v1.2 als die er nog niet is.

**Volgende stap voor de ander**
- Maarten: bekijk het voorbeeld, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.2 – 2 december 2026 – Kai

**Wat is veranderd**
- Navigatie: een spelerbalk van mat glas onderin het midden, met vorige, volgende en pauze. Orchestration en de problemen hebben elk een eigen klik.
- Verhaal: de overgangen bij "It isn't" lopen gelijk met de tekst. "The complexity" (klik 2) is rustiger: één ding per zin. Bij elke autoplay komt extra tekst in het blok, met voortgang en stilzetten. De tekstblokken komen als laatste in beeld.
- Een kompas (mini-framework) rechtsboven in de verhaalpanelen, met het huidige deel uitgelicht.
- Framework (klik 3): elk deel komt eerst groot met zijn naam in beeld en vliegt dan naar zijn plek. De rest dimt en vervaagt zolang de naam groot staat. Plan komt sneller. De subs van Run en Change staan klein onder hun banen.
- Problemen (klik 10): een framework-deel aanklikken licht de bijbehorende problemen links op. Elk deel heeft een knop Backstage, die uitklapt tot een schermvullende pagina "The repertoire" met de methodes per deel. De diepere tekst is versleuteld (`site/backstage.json`, script `bron/backstage/encrypt.py`). De leesbare bron staat niet in de repo, en het wachtwoord ook niet.
- Muziek: eerst de vraag of je geluid wilt. Daarna "The Show Goes On" (orkestversie) onder het verhaal, met een scratch en tape stop naar "The Next Episode" bij Change. De loops lopen naadloos. Het geluid volgt het verhaal: filters per moment, de secties klinken mee met het licht, en bij "When one part is off" klinkt de muziek vals. Het programmabord zegt nu "The Show Goes On".
- 3D-model: instrumenten aan mond en kin met echte grepen, ook bij de repetitie. Jurken volgen de benen. Zwarte matte stoelen. Lichtere textures (WebP) en het verre land opnieuw opgebouwd. De dirigent en de repetitie zijn zoals in v1.0.

**Waarom**
- De bezoeker moet de navigatie direct vinden en kunnen stilzetten. Het framework moet als één verhaal opbouwen. De methodes moeten er zijn zonder de kaarten vol te maken. En de muziek moet het verhaal dragen.

**Hoe bekijk je het**
- Branch `claude/project-thread-7uz97j`. Preview: https://raw.githack.com/The-Collective-dot-nu/the-collective-3d/claude/project-thread-7uz97j/index.html (ververs hard).
- Let op klik 2 en 3, klik 10 (Backstage) en het geluid ("Yes" bij de vraag).

**Wat is nog open**
- Deze versie draait een paar regels in CLAUDE.md om (de "Navigation", "Timeline" en "no framework copy in panels" regels): er is nu wel een pauzeknop, er staat iets onderin het midden, en de panelen hebben een kompas. CLAUDE.md is nog niet overal bijgewerkt.
- Muziekrechten: beide nummers zijn bewerkingen van bestaande nummers. Kai heeft ze als royalty-free aangeleverd; check de licentie voordat dit live gaat.
- De Backstage-teksten zijn nog concepten.
- Na de merge: tag v1.2 (via GitHub Releases).

**Volgende stap voor de ander**
- Maarten: bekijk de preview, zeg akkoord of geef opmerkingen, en merge. Merge betekent live.

---

## v1.1 – 20 november 2026 – Kai

**Wat is veranderd**
- Repo verhuisd naar de gedeelde organisatie The-Collective-dot-nu; Kai en Maarten zijn allebei eigenaar.
- Werkafspraken toegevoegd aan CLAUDE.md (sectie "Working together"): eigen branch, pull request, de ander kijkt mee, tag na merge.
- Dit overdrachtsbestand en een pull request-sjabloon toegevoegd.
- Verouderde links naar Maartenleon/the-collective-3d bijgewerkt.

**Waarom**
- Zodat we allebei, ieder met een eigen Claude, op dezelfde versie verder kunnen bouwen zonder elkaars werk te overschrijven.

**Hoe bekijk je het**
- Alleen afspraken en documentatie; aan de website zelf is niets veranderd.

**Wat is nog open**
- Controleren of thecollective.nu na de verhuizing nog goed werkt (Settings > Pages: eigen domein en "Enforce HTTPS").
- Branch protection op main aanzetten (alleen via pull request).
- Na de merge: tag v1.0 op de versie van 28 oktober en v1.1 op deze.
- Bestaande branches `panel-miniatuur`, `tijdlijn-navigator` en `perf`: afmaken of opruimen?

**Volgende stap voor de ander**
- Maarten: lees dit door, zeg akkoord of pas aan, en merge.

---

## v1.0 – 28 oktober 2026 – Maarten (live op thecollective.nu)

Achteraf geschreven op 20 november 2026, op basis van de commits van 24 tot 28 oktober, LEESMIJ.md en CLAUDE.md. Maarten: vul aan of corrigeer waar het niet klopt.

**Wat staat er live**
- De 3D-scrollwebsite: een openluchtconcert in een rode aarden kom. Verhaallijn v3: 11 frames in 4 delen, 9 scrolls (zie `docs/verhaallijn-v3.md`).
- Delen: de opening, "The complexity" (secties lichten een voor een op, met spanning bij het koper), het framework (Plan, Blueprint, Means, Orchestration, Run en Change) met panelen, de vraag aan het publiek, en de problemen naast het framework, plus een About-pagina met Let's talk.
- De tijdlijn linksonder is de enige navigatie, met de knop Next.
- Sinds 26 oktober op het eigen domein thecollective.nu (GitHub Pages vanuit main).

**Wat er in deze versie is veranderd (24-28 oktober)**
- Snelheid: de muzikanten en het publiek worden vooraf gebakken (`site/orchestra.glb`, `site/audience.glb`), schaduwen worden alleen bijgewerkt als er iets verandert, en de site start zodra het orkest er is. Het publiek komt erachteraan.
- Nieuwe openingsshot, een donker laadscherm, en een rustiger landschap met zachte heuvels.
- Probleemkaarten en frameworkonderdelen openen zijpanelen, met tekst uit `bron/site/content.js`.
- Veel telefoonverbeteringen: panelen passen zonder scrollen, de probleemlijst scrolt, en het framework op de telefoon staat lager en gecentreerd.

**Hoe bekijk je het**
- Live: https://thecollective.nu/
- Lokaal: zie LEESMIJ.md ("Snel bekijken"). Bouwen met `python3 bron/build.py`.

**Wat is nog open**
1. Een klantcitaat en één resultaat met een getal in deel 4 (Kai levert aan).
2. Het definitieve e-mailadres (nu soundcheck@thecollective.nu) en waar "Let's talk" heen gaat.
3. De tekst op het programmabord in frame 4.
4. Telefoon: overlappende sectienamen bij Means, en de probleemlijst in frame 10 over het podium.
5. De 8 probleemkaarten bevatten nog conceptteksten; de routes na frame 10 staan in de wacht.
6. Snelheid fase 4 (minder draw calls): volgens de commits al gedaan op 25 oktober, maar in CLAUDE.md staat hij nog als open. Maarten, klopt dat?
7. Branches `panel-miniatuur` en `tijdlijn-navigator` lijken al opgenomen in main, en `perf` is gelijk aan main. Kunnen ze weg?

**Volgende stap voor de ander**
- Kai: de punten 1 tot en met 3 aanleveren of kiezen, daarna verder met de inhoud op een eigen branch.
