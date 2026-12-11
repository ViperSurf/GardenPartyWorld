# GARDEN PARTY WORLD — GAME DESIGN BIBLE

**A complete implementation plan.** A competent developer given ONLY this document plus the
two asset repositories should be able to rebuild Garden Party World faithfully — every room,
game, system and price that the surviving evidence establishes, and an explicit register of
everything the evidence does *not* establish (Section 19), so nothing is ever fabricated
silently.

**Repositories**

- **Archive repo** (`GardenPartyWorldArchive`, private) — all original assets and all research.
  Cited below as `archive:`. Asset paths in this document are relative to that repo's root
  unless a full path is given.
- **Game repo** (`GardenPartyWorld`, private) — this recreation. The website lives at its
  root, the game under `play/`.

**Evidence citations.** Every factual claim carries its source in brackets, naming the
research document in `archive:docs/`. The load-bearing sources are:
`MASTER_PLAN_AND_FINDINGS_2026-12-02.md` [MASTER], `recreation_room_audit.md` [AUDIT],
`research_youtube_frame_harvest.md` [FRAMES1] (frame-by-frame logs of Bara's 4 supplied
videos), `research_frame_wave2_and_plates.md` [FRAMES2] (50 further videos + clean-plate
verdicts; per-video detail in `archive:04_youtube/wave2/<slug>/scene_log.md`),
`research_fairwood_and_fans.md` [FAIRWOOD], `research_fansites_harvest.md` [FANSITES]
(GGX/Garden Party Helper/Little Wolf/MHTML/FairWood-comments detail in its companion docs),
`research_swf_extraction.md` [SWFEX], `research_kongregate_harvest.md` +
`kongregate_metadata.md` [KONG], `research_client_and_disc.md` [DISC],
`research_remaining_context.md` [CONTEXT], `research_surprisegarden_and_fansites.md`
[SURPRISE], `research_fmhy_sweep.md` [FMHY], `research_wowgarden_and_atrisk.md` [WOW],
`website_recreation_build.md` [WEBSITE], `research_helper_live_full.md`
[research_helper_live_full.md] (full live harvest of Barbere's Garden Party Helper blog,
235 posts, added 2026-12-10/11).

**Conventions.** "FINDS/" = `archive:01_originals_from_user/extracted/GardenPartyWorld
FINDS/GardenPartyWorldAssets/`. Grades for art: **A** clean plate · **B** full room with
avatars/UI on top · **C** partial/low-res · **D** text-only, no image [AUDIT].

---

## 1. Game identity & history

| Fact | Value | Source |
|---|---|---|
| Title | Garden Party / Garden Party World; tagline "Grow Your Own Fun!" | [MASTER §1] |
| Pre-release name | **"Wow! Garden"** (wowgarden.net) — a 2007 community co-design project (Design Contributor / Design Leader roles, character voting via a `ConstructionKit.swf`) | [FMHY], [WOW] |
| Rename | By June 2008 the wowgarden.net pages carry "Garden Party" titles while body copy still says WOW!Garden — the rename happened on the live site in 2008 | [WOW] |
| Developer | **Asylum Entertainment UK Ltd** (London; art-contest postal address: 300 Upper Street, Islington), with **DX** named as co-maker ("Garden Party is made by Asylum Entertainment and DX", 2009-04-04; DX's big clients included EA and Microsoft) | [MASTER §1], [FANSITES §2], [research_helper_live_full.md] |
| Later operator | **OysterWorld Ltd** (formed June 2011 per its Gust profile; site footer "© 2008-2013 Oysterworld Ltd"; address 300 Upper Street, London N1 2TU — the same building as Asylum) | [MASTER §1], [CONTEXT §3] |
| Open beta | **Monday 1 September 2008**. Beta-end timeline pinned by the Helper harvest: breaking-news "beta ending" by 2009-01-06; 50,000 Orbs to all beta testers 2009-05-14; beta hats delivered 2009-06-18; **beta over and paid memberships start 2009-08-03** (see §9.4); beta memberships ended **2009-11-29** (announced for 30 Nov, ended a day early). Beta players received 3 months' free subscription. The beta-hat design contest winner was **BRUNOMORAES** — announced 2009-04-23 per Helper, while [FANSITES §§1,4] dates the award 18 Jun 2009 (the delivery date); both claims recorded, see §19.3 | [FANSITES §§1,4], [research_helper_live_full.md] |
| Release | **13 November 2009** (PC), boxed exclusive at GAME, SRP £4.99 | [MASTER §1], [DISC §2.1] |
| US launch | Press release 4 January 2011 (Newswire); NAPPA honors October 2010 | [MASTER §1] |
| Decline | Last content update ≈ November 2012 (inferred from a July 2014 community post); shutdown was announced as temporary maintenance ("come back in few days") and never returned; the domain later lapsed to a parked page | [FAIRWOOD §1.2], [FANSITES §5], [MASTER §2] |
| Sister front door | surprisegarden.com was **not** a separate game: a frame-masked alias to GPW's "Flower" variant (`?page=flower` / playden `/Flower/`), tied to the Flower Surprise toy line | [SURPRISE] |

**Version timeline.** Two independent version series survive; do not conflate them:
- Xana's blog tracked client **updates 1.70 → 2.50** (Sep 2008–Nov 2009) [CONTEXT §5].
- GGX tracked builds **v264 → v391** (Dec 2008–Aug 2009), including: BusyBeez launch
  (30 Jan 2009), Trophies (11 Feb 2009), Tomato Dungeon reopening (30 May 2009), food/kitchen
  system (**v383**, 18 Jun 2009), Help button replacing the Moderator button (**v391**,
  17 Aug 2009) [FANSITES §1]. Helper pins further client versions: the **"353 update"**
  (Apr 2009), **update 386** on 2009-06-25, and **393 → 394** on 2009-09-22; after beta the
  displayed version number stopped changing with updates (frozen/unreliable)
  [research_helper_live_full.md]. **Date conflict:** Helper also records a tomato-monster
  game enterable again by **2009-05-12**, against the GGX-derived 30 May 2009 reopening
  above — possibly an earlier/different opening; both dates stand (§10.9, §19.3)
  [research_helper_live_full.md].
- The loader file itself was still being versioned years later: `Holder.swf?version=` values
  126–515 are captured 2013–2019 [DISC §1.2].

**Technology stack (original).**
- Client: Flash, **ActionScript 2**, in the browser. Architecture: a 1,260-byte loader
  (`gardenpartyworld.swf`, later renamed `Holder.swf`) → `PreLoader.swf` → **`WowGarden.swf`**
  (the world) + `Frame.swf` (chrome), with `Icons.swf`, `UserInterface.swf`, a `Game/ui/`
  asset path, and runtime version checks against `Game/revisions.xml` and `Game/version.txt`.
  Loader parameters include `foreignuserid`, `referrer`, `&goto=Zap`, `&invite=`,
  `&fsfcode=`, and `CurRoom` (values seen: `Garden`, `House1`, `FLOWER`) [DISC §1.1].
- Server: **SmartFoxServer Pro** (the vendor's official showcase lists the game) [FMHY].
- Backend stack per a developer CV: "ActionScript 2, Java, PHP and SQL" [FMHY].
- Server ports (from the site's own help material): **TCP 3724, 6112, 6113, 9875** [FANSITES §4].
- Client viewport: the mini-game SWFs are authored at **790×510** (BusyBee) and **650×460**
  (Jet Mission) [KONG]; FINDS room screenshots are 1920×1080 captures of the framed client
  [AUDIT].

**Named development credits** (all that evidence supports): **Onur Vural**, programmer at
Asylum, Jun 2008–Sep 2009 [FMHY]; **Matthew & Pearl Nagy**, contracting via Coyote
Developments / Attractive Games, with "Garden Party World (Browser)" in their gameography
[FMHY]; **Victoria** (Asylum), who ran 2008 beta outreach [FAIRWOOD §2.5]. In-era staff
names are in §16.3 — note that fan sources call **Vicky** both "developer" [FANSITES §1] and
"the official owner of GPW" [FAIRWOOD §1.2]; her exact role is **not** established (see §19).

---

## 2. Design pillars & audience

1. **A safe online world for children.** Age guidance conflicts slightly by source:
   Common Sense Media says **age 8+**; Asylum's own promo page says "MMOG… for **5-11 year
   olds**"; wowgarden.net pitched a "chat community for **8–14 year olds**". A rebuild should
   target the 8+ framing and keep every safety system in §12 [MASTER §1], [CONTEXT §2], [FMHY].
2. **Grow Your Own Fun.** The core loop, verbatim from the tutorial: earn **Orbs** in games →
   buy magical **seeds** at Alf's Store → plant and water them in your garden → seeds grow
   into furniture/decorations for treehouse parties, clothes/accessories, or a pet → trade
   with friends [FAIRWOOD §1.5].
3. **Actively moderated, moderator-led activity** — a stated selling point in launch press
   [MASTER §1], implemented through staff moderators, player **Rangers** (§16.3), scheduled
   moderator games (on the half hour) [FANSITES §2], and a strict chat filter (§12).
4. **A living, seasonal world** — a day/night cycle from the player's own clock (§16.1),
   monthly competitions, Gardener of the Month, and full holiday event dressing (§15).
5. **Membership without a hard wall for free players** — free vs V.I.G. tiers gate locations,
   costumes, quests and gifting, but core play (and some V.I.G.-only *items*, e.g. the Tunnel
   bag) remained obtainable by anyone [FAIRWOOD §§1.5,2.2].

---

## 3. Full user flow, screen by screen

### 3.1 The website (front door)
The original site is fully specified by the recreation build: **136 pages** — 28 root pages
(home, news, faqs, parents, rules, contact, terms, privacy, login, membership, leaders,
signup/register, the guide set, shop, invite, friends, links, reviews, support, stuff,
survey, games), the WordPress blog (53 posts + archives, Kubrick theme), and the phpBB forum
(index/memberlist/search, boards: General Chat, Suggestions, Troubleshooting; Jun 2009
stats: 1,608 posts / 559 topics) [WEBSITE], [CONTEXT §4]. Canonical visual era for home and
main sections: the **2010-10-20 crawl** [WEBSITE]. The home page embeds the 1,260-byte
Holder/loader SWF at 790×510; the Games page embeds the two mini-game SWFs [WEBSITE].
Header navigation (from the earliest in-game home capture): **Info / Join / Community /
Shop / Help**, with "JOIN here! LOGIN" [FRAMES1 §1]. The beta-era site used PLAY NOW! /
INVITE / TOUR STUFF / HELP / REVIEWS [FRAMES1 §1].

### 3.2 Register / login
- Registration lived at `/signup3.php` [CONTEXT §2.8]; invite-a-friend flows granted rare
  items [FANSITES §4], and an Invitation card with SEND INVITE + gift appears in the 2012
  trailer [FRAMES2 §2].
- **Login screen** (in-client): `USER NAME` / `PASSWORD` fields, "REMEMBER MY NAME/PASSWORD",
  a **PLAY!** button, and a live **news panel** (e.g. the Springo spring greeting + a
  maintenance notice) [FRAMES1 §1, AUDIT S3]. PSD render: `FINDS/_MainMenu/GPW_LoginScreen.png`.
- Beta-era rule worth preserving: in beta, **free players could not spend Orbs at all**
  [FANSITES §4]. (Post-beta this did not apply.)

### 3.3 Server select — "SELECT A SERVER!"
One true grade-A screen survives: `FINDS/GPW_SelectAServer.png` [AUDIT S5]. Spec:
- A list of servers; the only server *name* rendered in the surviving capture is
  **"Fairlawn"** — other rows are blank grey bars, so the full server list is **not**
  recoverable and must not be invented (§19).
- Legend/columns: **"Amount of Gardeners Online"**, **"Amount of Buddies Online"**, and
  **"SAFE SERVER (Chat disabled)"** [FRAMES1 §1, AUDIT S5].
- A UK/US server split existed by 2009 [FANSITES §1]; the Helper harvest dates its
  introduction to the **2009-08-03 beta-end update bundle**: server select at login
  (United States or UK server), a redesigned sign-in page, gift restrictions (only
  members can receive gifts; non-beta players cannot send), non-member growing limits
  (member items shown faded), a redesigned trophies case, and message-list changes
  [research_helper_live_full.md].
- **SAFE SERVER rule:** on that server, chat is disabled. A rebuild must implement it as a
  server flag that suppresses the chat UI entirely, not merely filters it.

### 3.4 Character select / create
- Returning player: character select — PSD render `FINDS/GPW_SelectLoggedCharacter.png`
  [AUDIT S6].
- New character: gender selection — `FINDS/GPW_GenderSelection.png`; a second menu-generation
  render is `FINDS/_MainMenu/GPW_MainMenuSelectCharacter.png` [AUDIT S7].
- Two title/menu generations survive: `FINDS/_MainMenu/GPW_MainScreen.png` +
  `GPW_MainMenu.png` (later) and `FINDS/GPW_OGMainMenu.png` (earlier) [AUDIT S1–S2].

### 3.5 Loading screens
Green "G" logo with "Loading..."; a tree icon with a percentage (0% seen; 93% and 98% seen
in wave-2 footage); a pumpkin variant at Halloween [FRAMES1 §1], [FRAMES2 §2].

### 3.6 In-world HUD (build once, use everywhere)
Every FINDS plate carries identical frame furniture [AUDIT §4]: a **top HUD bar** with
corner buttons and the room title, an **Orb counter** (seen up to 2,256,721) [FRAMES1 §1],
a **left chat button**, a **bottom toolbar of 6 icons**, player **name tags** and **speech
bubbles**, a **quest bar** along the bottom showing the tracked quest + progress
("Find and talk to Pepe in 16 locations 7/16") [FRAMES1 §4], a **TIPS popup** system
("Colouring in the Painting Game will earn you orbs." — with "Don't show this pop-up again"
and Next) [FRAMES1 §1], toasts ("You bought something") [FRAMES1 §1], and a **SOUND ON/OFF**
toggle visible in several rooms [AUDIT rows 17, 23–24]. The **CARD** window (§5.3) and the
map overlay (§4.2) complete the chrome. Clicking to walk shows a **small translucent
ring at the click destination** (added 2009-04-07) [research_helper_live_full.md]. Cleanest HUD specimens:
`FINDS/GPW_RoomTown.png`, `FINDS/GPW_RoomTreeHouse.png` [AUDIT S13].

---

## 4. The world

Press and the tutorial claim **"eighteen different Garden Party World locations"**
[FAIRWOOD §1.5]; the audit enumerates **31 rooms/areas** once interiors, game rooms and
variants are counted separately [AUDIT §1]. The world is one floating island (see the map,
§4.2) plus a space chain reached by rocket.

### 4.1 Connection map (evidence-based)

Adjacencies attested by in-world signs, the map labels, and footage — **not** by invention:

- **Timber Town** (hub) — signs/exits to Garden, Buzz Market, Disco, Jungle Falls and the
  Friendship Hut [AUDIT §4]; the Launch Pad rocket chain is reached from Town's geography
  in footage (Launch Pad → space → Moonbase) [FRAMES1 §2].
- **Own Garden** ↔ House ↔ **Treehouse** (the treehouse is the upper/kitchen floor of the
  house; access by watering the garden mushroom/fungus — §8) [AUDIT row 6], [FANSITES §§2,4].
- **Buzz Market** contains **Alf's Shop** (interior) [AUDIT rows 10–11].
- **Corridor** ↔ **Boat Drop** and **Rock Heights** (in-world signs "BOAT DROP" and
  "ROCK HEIGHTS" stand in the Corridor) [AUDIT row 14].
- **Jigsaw Cavern junction** (cave-mouth crossroads) ↔ **Jungle Falls** (left) and
  **Rock Heights** (right) [AUDIT row 15].
- **Lazy Lagoon** ↔ **Jungle Falls** (Fishing is sited at "Lazy Lagoon/Jungle Falls"
  [FAIRWOOD §1.5]); the Mole's hole is reached via Lazy Lagoon underground [FRAMES2 §2];
  **Bottom Tree** is the lagoon-side fishing area (underwater panel opens there) [FRAMES2 §2].
- **Launch Pad** → (rocket cutscene) → **Moonbase Alfalfa** → **Alien Planet**; the Alien
  Planet is where the Bee game launches from in the MMO [FRAMES2 §§2–3]; a shuttle from
  **Rock Heights** also goes to space, taking only the first 3 players [FANSITES §4].
- **BeeGame Lobby → Rooms 1–3**, entered from the BusyBeez area (Jungle Falls tree entrance,
  30 Jan 2009) [FANSITES §§1–2], [AUDIT rows 26–28].
- **Cave ↔ Tunnel** share one cavern viewpoint/art (Tunnel is the same room re-dressed)
  [AUDIT rows 12–13]; **Tomato Cave** connects toward the lagoon area in footage
  [FRAMES1 §§2–3].

Where an exit is not directly attested, the rebuild should route through the nearest
attested neighbour and record the choice in §19's approximation register.

### 4.2 The map
`FINDS/GPW_Map.png` — a floating-island map (huts, watermill, greenhouse, a cave
cross-section with gold, the Moonbase planet at top-left) shown as a modal with an X close
button over the current room [AUDIT S8]. In-game labelled variants label **JIGSAW CAVERN**,
**JUNGLE FALLS** and **BUZZ MARKET** [FRAMES1 §§1,4]. `FINDS/GPW_TownandMap.png` is **not**
the map — it is Timber Town at night with a physical map diorama in the plaza [AUDIT].

### 4.3 Room-by-room specification

Plate status key: **CLEAN** = verified clean plate exists in
`archive:12_clean_plates/` (and in the game repo at `play/assets/rooms_clean/`);
**PATCHED** = clean plate with disclosed patches; **PARTIAL** = plate exists but is not
verified clean; **NONE** = no clean plate yet — use the cited source and the audit's §3
recovery plan [AUDIT §3], [FRAMES2 §4].

| # | Room | Purpose & visual | NPCs / interactives / activities | Art asset(s) | Plate |
|---|---|---|---|---|---|
| 1 | **Timber Town (day)** | Social hub: plaza, fountain, houses. All four edges visible in source | Owl NPC at fountain; signs to Garden/Buzz Market/Disco/Jungle Falls/Friendship Hut; seasonal dressing variants (light Christmas lights in the second plate) | `FINDS/GPW_RoomTown.png` (B); `FINDS/GPW_TownEXTRAPHOTO.png` (B) | NONE (occluders on detailed ground; only variant donor is snow/dusk) [FRAMES2 §4] |
| 2 | **Timber Town (night)** | Same plaza at night/Halloween: pumpkins, moon, map diorama in the plaza | Thanksgiving: nightly **fireworks** [FAIRWOOD §1.5] | `FINDS/GPW_TownandMap.png` (B) | NONE |
| 3 | **Own Garden** | The player's garden: planting/watering (§7), named after its owner ("RUSTHEN's Garden", "MONKFISH's Garden") | Owl NPC; water-drop icons over thirsty plants; placed crops/furniture are per-player state | `FINDS/GPW_RoomGarden.png` (B) — **winter/Christmas variant only** (snow, snowman, white tree); no neutral-season FINDS plate exists | `garden_winter.png` CLEAN (winter variant only) |
| 4 | **Other players' gardens** | Visiting: same base plate + the owner's placed items | Watering others' plants seen in footage | Frame composites only (960 px) [AUDIT row 4] | NONE — rebuild = row 3 plate + placeables |
| 5 | **House interior** | The player's house, ground floor; decorate with furniture (§8) | Dense player furniture in source; "HAPPY NEW YEAR 2013" banner + Christmas tree are seasonal layers | `FINDS/GPW_RoomHouse.png` (B) | NONE (furniture-dense) |
| 6 | **Treehouse interior** | Upper/kitchen floor of the house: stove, rug, kitchen machines (§7.4) | Cleanest house plate in FINDS (1 small avatar); labelled "NIGHTSTAR62's House" in source | `FINDS/GPW_RoomTreeHouse.png` (B) | `treehouse.png` CLEAN |
| 7 | **Bottom Tree** | Lagoon-side tree base; waterfall; TIMBER TOWN sign | **Fishing** underwater panel opens here [FRAMES2 §2]; duck in pond in source | `FINDS/GPW_RoomBottomTree.png` (C — cropped, blurry video frame) | NONE (no aligned full-frame source) |
| 8 | **Top Tree Left** | Canopy room, night in source | Puzzle icon (jigsaw piece) in source | `FINDS/GPW_RoomTopTreeLeft.png` (B) | `top_tree_left.png` CLEAN |
| 9 | **Top Tree Right** | **Unknown** — inferred only from "Left" | — | **No image exists in any source** | NONE — **grade D; do not fabricate** (§19) |
| 10 | **Buzz Market** | Player trading square (§9.3): stalls, BUY signs with prices | Owl NPC; player stalls; "You bought something" toast | `FINDS/_Game/GPW_BuzzMarket.png` (B); `FINDS/GPW_RoomMarket.png` (B) | `buzz_market.png` PATCHED |
| 11 | **Alf's Shop (interior)** | The shop: buy seeds/items (§9.2), SELL panel ("SELL ITEM FOR <price>", Furniture category, "BEST OFFER — SELL!") | **Alf** behind the counter (permanent); category tabs **Seeds / Furniture / Costumes / Decorations** + a limited **Special** section; "MERRY CHRISTMAS" banner is seasonal | `FINDS/_Game/GPW_AlfsShop.png` (C — bubble covers ~30%, SELL panel ~25%) | NONE — panel+bubble cover the same regions in **every** source [FRAMES2 §4] |
| 12 | **Cave** | Dark flooded cavern: water, rock platforms, inscribed tombstone | Treasure **chest**; skull totem; Santa appears here at Christmas [FRAMES2 §2] | `FINDS/GPW_RoomCave.png` (B) | `cave.png` PATCHED (tombstone corner is disclosed fill) |
| 13 | **Tunnel** | The Cave viewpoint re-dressed — the Christmas grotto state: Santa NPC, snowman, presents, tree, red grotto curtain; also the co-op chest site (one player stands on the button, the other takes Orbs/sometimes the bag — §5.2) | **Santa** (seasonal) | `FINDS/GPW_RoomTunnel.png` (B) | NONE as Tunnel (no un-dressed donor; build from Cave plate + dressing) |
| 14 | **Corridor** | Enclosed stone passage lit by a single bulb (**black vignette is the room's own lighting — keep it**) | BOAT DROP signs (left + rear stairs), ROCK HEIGHTS sign (right); treasure **chest** opened by a key earned from the rock's quiz (§11); Easter: chest → pet Springo or bunny suit [FANSITES §2] | `FINDS/GPW_Corridor.png` (B) — **note the filename swap in §4.4** | `corridor.png` CLEAN |
| 15 | **Jigsaw Cavern junction** | Night cave-mouth crossroads | JUNGLE FALLS (left), ROCK HEIGHTS (right); the **Frankenstein Jigsaw board** on the right wall is permanent furniture — it is the Jigsaw Cavern entrance | `FINDS/GPW_RoomCorridor.png` (B) — **mislabeled file, see §4.4** | `jigsaw_junction.png` CLEAN |
| 16 | **Jigsaw Cavern (interior)** | The jigsaw game room: JIGSAW sign, puzzle walls (Frankenstein, a red character) | **Jigsaw** game (§10.6); "YOU HAVE PICKED UP A JIGSAW PIECE" / "YOU USED THE PUZZLE PIECE" | Video frames only, 960 px (goodbye @ 1:38.40, 1:50.34; fairwood @ 2:33.62) | NONE — composite + SVG trace per [AUDIT §3] |
| 17 | **Tomato Cave** | Village clearing: thatched huts, gated cave mouth | **Tomato** picking ("You Picked up a Tomato!!"); Tomato Catch / Tomato Dungeon games (§10.9); EXIT sign | `FINDS/GPW_TomatoCave.png` (B) | PARTIAL (`tomato_cave.png` — banner + HELP bubble exist in every aligned source; archive-only) |
| 18 | **Lazy Lagoon** | Lake shore with rocks | **Fishing** (§10.7); **TODAY'S TOP FISHERS** board in-world; the Mole's hole is reached from here (§11); winter snow/icicles are a seasonal layer | `FINDS/GPW_RoomLazyLagoon.png` (B); `FINDS/GPW_LazyLagoonFishing.png` (C, fishing popup) | `lazy_lagoon.png` CLEAN |
| 19 | **Jungle Falls** | Waterfall with JUNGLE FALLS sign and cave entrance | Fishing site; BusyBeez tree entrance (§10.1) | Video frame only (fairwood @ 2:31.12), 960 px | NONE — composite + SVG trace per [AUDIT §3] |
| 20 | **Rock Heights — Painting Room** | The painting/colouring room: one room, **four mural states** (unpainted flower, unpainted spiral, painted animals — lion/giraffe/hippo, painted flowers) | **Painting/Colouring In** game (§10.11); paint pots in-world; TOP PLAYERS board | `FINDS/GPW_RoomPaint.png`, `FINDS/GPW_RoomArt.png`, `FINDS/GPW_RoomRockHeightsPaintedAnimals.png`, `FINDS/GPW_RoomRockHeightsPaintedFlowers.png` (all B, identical room) | NONE as a single plate — the easiest composite in the set [AUDIT §3] |
| 21 | **Disco** | Dance floor with coloured spots | **Disco dancing** game (§10.5); dance NPC with "Let's Dance!" bubble; score disc; TOP PLAYERS panel | `FINDS/GPW_RoomDisco.png` (B) | `disco.png` CLEAN (day variant, built from video frames) |
| 22 | **Launch Pad** | Rocket pad | Rocket launch to space (cutscene); TOP board; a quest bar specimen here reads "Bring me a Cowboy Hat" [AUDIT row 22] | `FINDS/GPW_LaunchPad.png` (C — photo-of-webpage capture, game inset ~75%) + fairwood @ 2:04.56 frame (better geometry) | `launch_pad.png` PATCHED (moderate confidence) |
| 23 | **Moonbase Alfalfa** | Tan/day moonbase on the Alien Planet geography: crashed rocket, HOME holes | **TOP JETTERS** board; HOME sign (return) | `FINDS/GPW_MoonbaseAlfalfa.png` (B) | `moonbase_alfalfa.png` CLEAN |
| 24 | **Alien Planet** | Night green swamp, two moons | HOME sign; blank TOP JETTERS board; an NPC greeter [FRAMES2 §2]; **Busy Bee launches from here** [FRAMES2 §3] | `FINDS/GPW_RoomAlienPlanet.png` (B — closest to A in FINDS) | `alien_planet.png` CLEAN |
| 25 | **Boat Drop** | Waterfall and tree roots — a drop ride/area reached from the Corridor | — | Video frame only (fairwood @ 2:40.36), 960 px | NONE — SVG trace from the single frame; flag as reconstructed [AUDIT §3] |
| 26 | **BeeGame Lobby** | The Bee game's lobby (iris transitions in footage) | Bee tutorial prompt: "WOULD YOU LIKE TO HELP ME BY COLLECTING HONEY? CLICK ON ME TO BEGIN." | Video frames (bros @ 0:51.15–1:15.04) | NONE — composite from frames |
| 27 | **BeeGame Room 1 (in play)** | In-game bee stage: hive, honey pot, Queen Bee | **Busy Bee** game (§10.1); "WELL DONE!" bubble; timer (0:47 seen) | `FINDS/GPW_GameBee.png` (B) + SWF extraction (§10.1) | n/a — play the original SWF |
| 28 | **BeeGame Rooms 1–3 (background art)** | Three tall scrolling room backgrounds, 790×1530 | — | `archive:10_extracted_swf/BusyBee/images/358.jpg`, `363.jpg`, `365.jpg` — **grade A original art** | Original — but **which file is Room 1 vs 2 vs 3 is unverified** (§19) |
| 29 | **Flower variant** | The Flower Surprise layout of the same world (via surprisegarden.com / `?page=flower`) | Bee tutorial in progress in the surviving frames | Frames only (goodbye @ 1:35.43, 1:48.34) + frameset evidence [SURPRISE] | NONE — rebuild as a re-dressing of the standard plates; flag as reconstructed variant |
| 30 | **Friendship Hut (interior)** | **Unknown** — exterior sign only (bottom-right of TownEXTRAPHOTO) | A "FRIENDSHIP CLUB COMPETITION" ran on the forum [CONTEXT §4] | **No image exists** | NONE — **grade D; do not fabricate** |
| 31 | **Play Den** | Named in FairWood's location list; hosted a limited-time Halloween game (§15). **Entrance located:** a Play Den door inside the room where you pick a Busy Bees game, present by 2009-03-09 [research_helper_live_full.md]; the interior itself is still unseen | Halloween game (2013) | **No image exists** (entrance dated, interior unseen) | NONE — **grade D; do not fabricate** |

### 4.4 The two FINDS mislabels (critical — read before using any room art)
1. `FINDS/GPW_RoomCorridor.png` is **not** the Corridor — it is the Jigsaw Cavern junction
   (row 15). The true Corridor is `FINDS/GPW_Corridor.png` (row 14) [AUDIT].
2. `FINDS/GPW_TownandMap.png` is **not** a map screen — it is Timber Town at night (row 2).
   The map UI is `FINDS/GPW_Map.png` [AUDIT].

### 4.5 Seasonal layers are variants, not rooms
Garden (winter), House (New Year + Christmas tree), Tunnel (Christmas), Town (Halloween
night / light-Christmas day), Alf's Shop (Christmas), Lazy Lagoon (winter hints), Rock
Heights Art plate (Halloween touches). Implement seasons as dressing layers over one plate
per room [AUDIT §4].

---

## 5. Avatar system

### 5.1 Base characters
The website's Kids SWF (`GardenPartyWorld_Kids.swf`) holds the homepage character set —
**boy, girl, cgirl and bear** — each with **idle + dance1–dance4** animation sets, in the
symbol package `com.gardenpartyworld.as.home`; the in-world avatar is the same character
system dressed via the CARD (§5.3) [SWFEX]. Extracted art:
`archive:10_extracted_swf/Kids/` (356 shapes, 3,126 sprite PNGs) [SWFEX]. A duck, a white
bunny and an owl appear as ambient/pet sprites in footage [FRAMES1 §1]. Movement includes a
documented **"moon walk" glitch** (a player-taught slide) — a faithful rebuild may include
it as an easter egg, labelled as a glitch, not a feature [FRAMES2 §2].

### 5.2 The 15 avatar packages
BusyBee's code loads avatar art from **15 external package files** — the definitive list of
avatar bodies the client supported. None of the packages survives (§19); their *names* are
the spec for what a rebuild must model [SWFEX], [KONG]:

`avatarPackage`, `bearPackage`, `beePackage`, `bee2Package`, `blacksquirrelPackage`,
`boatPackage`, `devilPackage`, `frankPackage`, `goldenlionPackage`, `invisiblePackage`,
`lionPackage`, `polarbearPackage`, `santaPackage`, `spacePackage`, `squirrelPackage`
(all under `resources/avatars/`, loaded relative to the client) [SWFEX §2].

### 5.3 The CARD (character card)
The character-customisation window, seen live many times [AUDIT S9–S11], [FRAMES2 §2]:
- Tabs: **Costumes**, **Accessories** (with **Hair** and a **colour palette**), **Pets** —
  plus, in later footage, **Furniture / Decorations / Food / Seeds / Special** inventory
  tabs and a **Trophies** tab with progress bars [FRAMES2 §2]. (The CARD and the inventory
  are the same window family — see §6.)
- PSD reference renders: `FINDS/GPW_CharacterCostumes.png`,
  `FINDS/GPW_CharacterAccessories.png`, `FINDS/GPW_CharacterPets.png` [AUDIT S9–S11].

### 5.4 Costume catalogue (every costume evidence names, and how it was obtained)

| Costume | How obtained | Source |
|---|---|---|
| Blobster ("blob") | Halloween Oct 2010: take a key from the **golden rock**, open the chest in the **Corridor**; luck-based; **V.I.G.-only**; "one of the MOST rare costumes"; jumps like the "Eye ball" costume | [FAIRWOOD §1.5] |
| Dragon | Complete Mole's **non-V.I.G.** quests; also swappable/sellable | [FAIRWOOD §1.5] |
| Fish | Complete Mole's **non-V.I.G.** quests; also a Mole-quest reward in the 2013 hat post | [FAIRWOOD §§1.5, 2.2] |
| Cat, Princess, Mermaid, Fairy | **Promo code from buying a GPW toy** (European "flower fun toys"; the toy itself is unidentified — §19) | [FAIRWOOD §1.5], [CONTEXT §6] |
| FSF items (pink bear, unicorn, frog costume, princess dress) | Promo codes on the same European GP toys ("FSF" = Flower Surprise line) | [FAIRWOOD §1.5], [CONTEXT §6] |
| Golden Space Suit | Win the monthly **Jet Mission** competition (FORESTMOSS, Jul 2014) | [FAIRWOOD §1.5] |
| Space suit (yellow and white varieties) | Worn for the members-only **Jet Adventure** (§10.2) | [FRAMES2 §2] |
| Duck | **Functional:** needed to swim | [FAIRWOOD §2.5] |
| Bee | **Functional:** needed to fly/buzz around (the Bee game's avatar) | [FAIRWOOD §2.5], [SWFEX] |
| Spaceship | **Functional:** needed to blast off | [FAIRWOOD §2.5] |
| Turkey | Thanksgiving; also worn in market footage | [FRAMES2 §2] |
| Pilgrim | Thanksgiving | [FRAMES2 §2] |
| Santa | Seasonal (matches `santaPackage`) | [SWFEX] |
| Devil | Seasonal/shop (matches `devilPackage`); a Devil item was valued at ~500k Orbs in the 2009 economy notes | [SWFEX], [FANSITES §1] |
| Frank(enstein) | Halloween (matches `frankPackage`) | [SWFEX] |
| Polar bear | Seasonal (matches `polarbearPackage`); a Polar Bear **Pet** was a winter item (§13) | [SWFEX], [MASTER §5] |
| Cyclops (one-eye), Bunny, Banana, Owl, Lion, Frog (green) | Seen in player collections/footage | [FRAMES2 §2], [FRAMES1 §1] |
| Black Bunny / Gold Bunny; Cool Black Bunny / Cool Golden Bunny | Easter shop, Special section — first pair V.I.G., second pair non-member | [FAIRWOOD §2.2] |
| Petal Dress | Reward for completing **4 full Mole quest pages** | [FAIRWOOD §2.2] |
| Simpsons-family looks | Player-assembled lookalike outfits (a fan contest theme) — not an official costume | [FAIRWOOD §1.5] |

**Headline accessories:** **Game Shades** (gold medal/trophy in **all** games) [FAIRWOOD §1.5];
**Disco Shades** (1st place on the Disco high scores until refresh) [FAIRWOOD §1.5];
**golden halo** (also a 70-hours-play reward — §14), **red shades**, **umbrella hat**
(say "it's raining" — Helper), **Artist Hat** (Painting comp), **Fish Hat** (Fishing comp),
trilby / admiral / cake hats (Mole quests), **Fez** (grown, §11), New Year Hat, beta hat,
Ranger hat (§16.3) [FAIRWOOD §§1.5, 2.2], [FANSITES §§1–2, 4].

### 5.5 Animation states (evidenced)
Idle and four dances per base character (Kids SWF) [SWFEX]; walk; swim (duck); fly (bee /
jetpack / broomstick); dance-floor dancing with a live-recolouring floor [FRAMES2 §2].
Any further states are **not** evidenced (§19).

---

## 6. Inventory system

- **Capacity: 200 items.** Attested twice: Barbere's Jul 2010 farewell notes the 200-item
  inventory cap [FANSITES §2], and the MHTML harvest repeats "inventory cap 200"
  [FANSITES §4]. **Extra Inventory** was a V.I.G. benefit [FAIRWOOD §2.2] — whether it
  raised the cap above 200 is not stated (§19).
- **Categories** (tab sets seen across footage): Costumes / Pets / Furniture / Decorations /
  Food / Trophies [FRAMES2 §2], plus **Seeds** and **Special** tabs [FRAMES2 §2].
- Items are **grown, bought, won, gifted or swapped** — never crafted; seeds and their grown
  results are distinct inventory entries (§7).
- **Item catalogue (named, with evidence):** Chairs Seed, Acorn Seed, Lion Seed, World Hats
  Seed, Fruit/Cookie/Coffee/Tea seeds, bee seed [§7]; Bamboo Table [FRAMES2 §2]; Coffee
  Machine [FRAMES2 §2]; "New Dog" (pet) [FRAMES2 §2]; Music Card 2 [FRAMES2 §2]; Fringe
  (accessory, swap UI) [FRAMES2 §2]; rare fish / rare fish tank [FAIRWOOD §1.5]; the full
  costume list (§5.4); event items (§15). Prices in §9.2.

---

## 7. Plants & growing

### 7.1 The loop (player-taught, on camera)
**Buy seed → plant in your garden → water → ~3 minutes → a random item** from that seed's
yield [FRAMES2 §2 (`gp_how_to_plant_get_items`)]. Thirsty plants show a **water-drop icon**;
watering uses a watering can [FRAMES1 §1]. Gardens are named after their owner and are
visitable (§4.3 row 4).

### 7.2 Seed catalogue

| Seed | Price | Yield / notes | Source |
|---|---|---|---|
| Chairs Seed | **300 Orbs** | Furniture — chairs ("Every home needs some Chairs, what else would you sit on?!") | [FRAMES1 §4] |
| Acorn Seed | **700 Orbs** | — | [FRAMES2 §2] |
| Fruit Seed | 100–250 Orbs (band) | Food/kitchen (§7.4) | [FANSITES §1] |
| Cookie Seed | 100–250 Orbs (band) | Food/kitchen | [FANSITES §1] |
| Coffee Seed | 100–250 Orbs (band) | Food/kitchen | [FANSITES §1] |
| Tea Seed | 100–250 Orbs (band) | Food/kitchen | [FANSITES §1] |
| World Hats Seed | (Alf's shop, Costumes section) | Grows hats — the Fez quest requires growing a **Fez** from it | [FAIRWOOD §2.2] |
| Lion Seed | — | Seen in the swap UI | [FRAMES2 §2] |
| Bee seed | — | Sold by **"Willy"** in Sep 2008 (see §16.2 on Willy/Alf) | [FANSITES §4] |
| Pet seed | — | Grows into a **pet** | [FAIRWOOD §1.5] |
| Unnamed winter seeds | 200 / 300 Orbs | Winter-2009 stock | [FANSITES §2] |
| Floor Seed | **800 Orbs** at Alf's from 2009-07-16 | Grows new floors; before that obtainable only from the space game (growable from 2009-04-04) | [research_helper_live_full.md] |

Exact per-seed prices inside the 100–250 band are **not** individually evidenced (§19).

### 7.3 Rare-seed odds (exact)
From Garden Party Helper: **golden lion 1-in-25, polar bear 1-in-50, black squirrel
1-in-75** [FANSITES §2]. The MHTML harvest independently repeats Golden Lion 1-in-25 /
Polar Bear 1-in-50 [FANSITES §4]. Implement these as the pet-seed rare table.

### 7.4 The kitchen / food system (v383, 18 Jun 2009)
Fruit / Cookie / Coffee / Tea seeds grow food; **4 kitchen machines** process it; food is
**drag-to-eat** [FANSITES §1]. The Treehouse floor is the kitchen (§4.3 row 6). A **Coffee
Machine** is a named furniture item [FRAMES2 §2].

### 7.5 Flower Surprise
The toy tie-in variant (§1, §4.3 row 29). Its tutorial text survives verbatim:
"GREAT, LET'S GET STARTED! FIRST, GO TO A FLOWER AND PICK UP A HONEY DROP." and the bee
prompt "WOULD YOU LIKE TO HELP ME BY COLLECTING HONEY? CLICK ON ME TO BEGIN."
[FRAMES1 §§1–2]. Seeds also grow **bubble flowers and glitter star flowers** [FAIRWOOD §2.5].

---

## 8. Housing

- Every player has a **house** with a ground-floor interior (§4.3 row 5) and a **treehouse**
  upper/kitchen floor (row 6), reached by **watering the mushroom (fungus) in the garden**
  [FANSITES §§2, 4].
- **Decorating:** furniture and decorations grown from seeds or bought are placed in the
  house/treehouse/garden; footage shows a room decorated **from empty** step by step
  [FRAMES2 §2]. Player furniture in the source plates is *dressing, not room art* — the
  empty-room plate must be derived by removing it [AUDIT §3 row 5].
- **Parties:** the treehouse is the party venue ("decorate your tree house and host
  parties" [FAIRWOOD §1.5]); a **Friendship Party** event added a gold-heart disco ball and
  Keira locations [FANSITES §2]. Inviting friends to the treehouse used an **envelope**
  prompt (press 'P' in the v383 kitchen notes) [FANSITES §1].
- A **Treehouse Competition** ran on the forum [CONTEXT §4]; "More house structures and
  bigger gardens" was a recorded player request, **not** a shipped feature [FAIRWOOD §1.5].
- Seasonal house dressing: "HAPPY NEW YEAR 2013" banner, white Christmas tree [FRAMES1 §1].

---

## 9. Economy

### 9.1 Orbs (the currency)
- **Orb cap:** raised **9,999 → 999,999** during 2009 [FANSITES §1]. (Counters above the cap
  appear in late footage — 2,256,721 in [FRAMES1 §1] — so the cap was raised again or removed
  later; the later change is not documented, §19.)
- **Earning:** mini-games (§10); quest rewards (100 Orbs shown for a Mole quest; 200 Orbs
  for top-end quests) [FRAMES2 §2]; Painting ("Gained Orbs for Painting!!") [FRAMES1 §1];
  Disco payout = **Score ÷ 100** (8200 → 82) [FRAMES2 §2]; Mr O'Leafy's pot of gold =
  **250 bonus** [FAIRWOOD §2.2]; competition prizes of **1,000 Orbs** per winner
  [FAIRWOOD §1.5]; pets digging up XP Orbs and Orbs (§13).
- **Anti-cheat note:** era Cheat Engine attempts are documented on video, but **no balance
  change is ever shown** — the server held the truth [FRAMES2 §2]. A rebuild should keep all
  balances server-authoritative (or, single-player, in the save — but never client-trusting
  in multiplayer).

### 9.2 Alf's Shop (the NPC shop)
- Location: Buzz Market interior (§4.3 row 11). Category tabs: **Seeds / Furniture /
  Costumes / Decorations**, plus a limited-time **Special** section (event stock)
  [FRAMES2 §2], [FAIRWOOD §2.2].
- The in-world **SELL** window sells items back: "SELL ITEM FOR <price>", Furniture
  category, and a **"BEST OFFER — SELL!"** flow for a Christmas Tree [FRAMES1 §1],
  [FRAMES2 §2].
- **Hidden items** (from 2009-06-21) are not hidden in the world despite the name: they sit
  in Alf's shop under the old hat/face/wig seeds as **priced seed tiers** — the more you
  pay, the better the chance of a new item (price = rarity odds) [research_helper_live_full.md].
- **Price points evidenced:** seeds (§7.2); **Valentine cards 100 / 250 / 500 Orbs** each
  (buyable to send to friends, Feb 2009); **Floor Seed 800 Orbs** (§7.2);
  **Princess hat 2,000 Orbs** [FANSITES §4], [research_helper_live_full.md];
  **Music Card 2 — 200 Orbs** [FRAMES2 §2]; in-world BUY signs at 65 / 200 / 70,000
  [FRAMES1 §1] and 100 / 200 / 1,500 [FRAMES1 §3]. First **25% sale: January 2010**
  [FANSITES §2].

### 9.3 Buzz Market (player trading)
- Player stalls with BUY signs; observed listing prices **100 / 150 / 500** (and one
  joke/whale sign at **980,000**) [FRAMES2 §2].
- **Swap trading** (live since 13 Nov 2008 [FANSITES §4]): a 1-to-1 swap UI with its own
  quick-chat (§12), a "Trading has been cancelled" notice state [FRAMES2 §2], and named
  goods moving through it (Lion Seed, the Fringe accessory).
- Rules: items could be exchanged **only** for Orbs/items in-game — no real-world trading
  [FAIRWOOD §1.5].

### 9.4 Membership — V.I.G. (Very Important Gardener)
- **Pricing:** **$5.95/month or $49.95/year** (Common Sense Media) [CONTEXT §6]; the
  $49.95/yr figure is corroborated by a contemporary review/giveaway [FAIRWOOD §2.9].
- **Benefits** (RanRan's V.I.G. list): Member Costumes, Member Accessories, **Member Only
  Locations**, **Moley's V.I.G. set of Quests**, Treehouse V.I.G. items, **Gifting**,
  **Extra Inventory** [FAIRWOOD §2.2]. Plus: gems from pet digging (§13), members-only
  games (Jet Adventure, §10.2), and a daily V.I.G. Mole quest (§11).
- **Upsell surface:** the "Members Only" popup — "Why not become a V.I.G. member today?
  All you have to do is click on the button below!" with the V.I.G. Membership badge
  [FRAMES1 §4].
- **Beta-end bundle (2009-08-03):** beta over, paid memberships start, with the server
  select, gift restrictions and non-member growing limits listed in §3.3
  [research_helper_live_full.md].
- **Beta membership expiry — conflicting claims, both recorded:** [FANSITES §1] says beta
  members' subscriptions began expiring 3 Oct 2009, and a Helper post of 2009-10-02 says
  they expire 30 Oct 2009; but Helper's later posts record the announced end as
  **30 Nov 2009**, with memberships actually ending a day early on **29 Nov 2009**
  [research_helper_live_full.md]. The Oct dates may be an earlier announced date later
  extended, or a misreading; see §19.3.

### 9.5 The GAME retail disc bundle
Boxed PC/Mac CD, GAME exclusive, **£4.99**, product code **r342996**, **EAN 5034410024078**,
containing **2 months' full access + 10 bonus character clothing/accessory items**
[DISC §§2.1–2.2], [MASTER §1]. **The disc's file contents are unknown** — no source
describes them and no dump exists (§19). Footage of the installer/autorun exists, with the
filmer's verdict that the bonus flow "nothing exactly worked" by filming time [FRAMES2 §2].

---

## 10. Mini-games

The tutorial promises **"more than 10 games"** [FAIRWOOD §1.5]. Every evidenced game:

### 10.1 Busy Bee (the Bee game) — ORIGINAL SWF HELD
- **What:** fly as a bee, collect nectar/honey drops from flowers, fill the Queen Bee's
  honey pot before time/energy runs out; avoid the eagle. In the MMO it launches from the
  **Alien Planet** [FRAMES2 §3]; its social front-end, **BusyBeez**, opened 30 Jan 2009 at
  the **Jungle Falls tree entrance**, with a **3-room lobby** and a **Game 1/2/3 choice**
  [FANSITES §§1–2], [AUDIT rows 26–28].
- **Rules (from the SWF + Kongregate):** **1:30 time limit** and a **flight/energy meter**;
  click in the sky to fly, find nectar in flowers, fly back down to fill the honey pot;
  energy empty = free-fall [FANSITES §1], [KONG]. Results screen: **Total Metals / Item
  Bonus / Level Complete / Total** [FRAMES2 §2]. Progression rewards: level 2 = **red retro
  shades**, level 3 = **dark cowboy hat** [FANSITES §1]. Queen Bee dialogue: "Fools! I need
  my pint of honey!!", "I'm the QUEEN! I demand more!" [KONG].
- **Assets:** original SWF `archive:03_web_live/kongregate/GardenParty_-_BusyBee.swf`
  (1,452,645 B, MD5 `afb3ad3552b3bf9811f5b0e5c343ab80`, 790×510, Flash 8) — also on
  Newgrounds (portal 480727, 28 Jan 2009) [KONG], [FRAMES2 §3 note]. Full extraction:
  `archive:10_extracted_swf/BusyBee/` — 315 shape SVGs, 41 images (incl. the three room
  backgrounds, §4.3 row 28), 25 scripts, and its 4 sounds (§17). Internal room names:
  `BeeGameRoom1/2/3`; it calls home with `UpdateOrbs` [SWFEX], [KONG].
- **Caveat:** the SWF contains multiplayer/server hooks (`SrvBeegameStatus/Event/Over`,
  `msgBeegame*`) — standalone offline behaviour under Ruffle is **not yet verified** (§19).

### 10.2 Jet Mission / Jet Adventure — ORIGINAL SWF HELD
- **What:** a jetpack cave flight: a space current drags you to a cave entrance; fly back to
  GardenPartyWorld collecting Orbs and rescuing a **pink scurry** [DISC §1.4], [KONG].
- **Controls:** **hold mouse button to power the jet pack and rise, release to fall**;
  "Hold Mouse button to fly!" / "Avoid obstacles, collect orbs." In-world scoring shows an
  **ORBS** counter (22 and 30 seen) [KONG], [FRAMES1 §§1–2]. Full loop on video: launch
  room → "GO!" → flight → TOTAL results [FRAMES2 §2].
- **Jet Adventure** is the members-only in-world variant name; its space suit comes in
  **yellow and white** [FRAMES2 §2]. Launch Pad → rocket → Moonbase is the travel fiction
  around it (§4.3 rows 22–24).
- **Assets:** original SWF `archive:03_web_live/kongregate/JetPackGame_3_.swf`
  (924,075 B, MD5 `7637dad4845e29e467581debe30fdb4d`, 650×460, Flash 8); extraction
  `archive:10_extracted_swf/JetMission/` (77 shapes, 28 images, 29 scripts, **zero embedded
  sounds** — its orb sound was the external `Orb_Gain_01.mp3`, lost) [SWFEX], [KONG].
  First published on Newgrounds (portal 467225, 30 Oct 2008) — the earliest dated GPW
  release anywhere [FRAMES2 §3 note / youtube catalogue].

### 10.3 Conker game
1-v-1 **conker battles with health bars**, played at **Rock Heights** [FRAMES2 §2];
**conker levels max 100** [FANSITES §1]. Quest: "Win 5 Conker Games" (§11). No SWF survives.

### 10.4 Jigsaw
**Jigsaw pieces are hidden all over the world** to collect [FAIRWOOD §1.5]; picking one up
announces "YOU HAVE PICKED UP A JIGSAW PIECE", using it "YOU USED THE PUZZLE PIECE"
[FRAMES1 §1]. Puzzles (Frankenstein, a red character) are assembled in the **Jigsaw Cavern**
(§4.3 row 16). Quest **Puzzle Pro**: 30 pieces → **200 Orbs** [FRAMES2 §2]. Seasonal
puzzles: a **turkey jigsaw** at Thanksgiving [FAIRWOOD §1.5]; a Santa puzzle image survives
in the Helper files [FANSITES §2].

### 10.5 Disco dancing
A **rhythm dance game**: Song Select with **3 difficulty columns**, Max Combo / Score /
TOTAL results, **payout = Score ÷ 100 Orbs** [FRAMES2 §2]. Named songs: **"boogie"** and
**"marigold"** (March 2010) [FANSITES §2]. **Perfect Poise** quest: 10 perfect dance hits →
200 Orbs [FRAMES2 §2]. High scores reset **12 PM UK / 7 PM Eastern** [FANSITES §2];
holding 1st place earns the **Disco Shades** [FAIRWOOD §1.5]. The dance-floor carpet
recolours in real time / per house [FRAMES2 §2].

### 10.6 Fishing
At **Lazy Lagoon / Jungle Falls** [FAIRWOOD §1.5] and as an **underwater panel opening at
Bottom Tree** [FRAMES2 §2]. Catch fish for Orbs; **old boots lose points** [FAIRWOOD §1.5].
In-world **TODAY'S TOP FISHERS** board (scores ~61–68 in specimens) [FRAMES1 §1]; high
scores reset **12 AM UK / 7 AM Eastern** [FANSITES §2]. A player claim that playing 10 games
in a row yields a rare fish on the 10th is **unverified** (§19) [FAIRWOOD §1.2].

### 10.7 Basketball
Named in the tutorial's game list [FAIRWOOD §1.5]; shares the fishing high-score reset
(12 AM UK / 7 AM Eastern) [FANSITES §2]. No further mechanics are evidenced (§19).

### 10.8 Rock Paper Scissors
Played **against the COMPUTER**, with hand icons and both avatars shown [FRAMES1 §2].

### 10.9 Tomato games (a family, kept distinct)
- **Tomato picking** in Tomato Cave: "You picked up a Tomato?!" [FRAMES1 §§2–3].
- **Tomato Catch** (quest): a known glitch let **any** tomato satisfy it [FRAMES2 §2].
- **Tomato Dungeon**: reopened 30 May 2009 as a **monster-tag game replacing Exploding
  Tomatoes** [FANSITES §1]. **Conflict:** Helper records the Tomato Bomb game enterable
  again by **2009-05-12** ("reopening"; being zapped turns you into a big tomato monster,
  a big monster zapping you turns you into a little monster) — possibly an
  earlier/different opening than the 30 May date; both stand (§19.3)
  [research_helper_live_full.md].
- **Hot Tomato**: returned Nov 2008 via Lazy Lagoon [FANSITES §4].
At Halloween, tomatoes become pumpkins [FAIRWOOD §1.2].

### 10.10 Quizzes
A **"QUESTION:" dialog with 3 answer buttons** [FRAMES2 §2]; the **rock in the Corridor**
asks questions and grants the chest key (§11) [FRAMES1 §4]; a **Greenfingers** quiz NPC is
named in the MHTML material [FANSITES §4].

### 10.11 Colouring In / Painting
In the Rock Heights Painting Room (§4.3 row 20): paint-by-numbers canvases and free
colouring walls in **4 mural states**; finishing announces **"Gained Orbs for Painting!!"**
[FRAMES1 §1], [FRAMES2 §2]. Monthly Painting competition prize: **Artist Hat**
[FAIRWOOD §1.5]. The TIPS system teaches it: "Colouring in the Painting Game will earn you
orbs." [FRAMES1 §1].

### 10.12 Seasonal / minor games
- **Halloween broomstick flight** (2013): "HOLD MOUSE BUTTON TO FLY!" [FRAMES2 §2].
- **Jumble Words** — Franky's Halloween word game [FAIRWOOD §1.2].
- **Play Den Halloween game** — limited-time; rewards a rare Halloween pet, ghosts, hats
  [FAIRWOOD §1.2].
- **Space game** — a trophy/competition category name in FairWood ("Space Game"); whether
  it is Jet Adventure under another name is **not established** (§19) [FAIRWOOD §1.5].
- **Moderator games** ran at **:30 past the hour** [FANSITES §2].
- **Gardener's Challenge (Red vs Blue)** — a one-off team event, 1 Aug 2009: final score
  **Red 60 – Blue 50**, captains Dragon and Naughty [FANSITES §1]. (An event format, not a
  standing mini-game.)

---

## 11. Quests

Quest UI: a **quest bar** pinned to the bottom of the screen (tracked quest + progress)
[FRAMES1 §4] and a quest window ("Please select a Quest" in one specimen) [FRAMES2 §2].

### 11.1 Pepe — "Find and talk to Pepe in 16 locations"
The flagship fetch quest: Pepe appears in **16 locations**; the bar tracks n/16 (7/16 →
11/16 → 15/16 within one recorded session) [FRAMES1 §4]. Pepe's identity is in §16.2.

### 11.2 Mole quests (the main quest line)
Given by **Mole (Moley)** from his hole, reached via **Lazy Lagoon** underground
[FRAMES2 §2]. The quest window shows a paged list with **Difficulty** dots and **Completed**
ticks — "Previous 1/4 Next" in the 2013 specimen [FRAMES1 §1]; a tutorial video shows the
list running to **10 pages** [FRAMES2 §2]. (Both figures are evidenced for different eras;
implement a paged list, not a fixed page count.)
- **Page 1 names (2013):** **Sports Fans**, **Bad Dude**, **King Fisher**, **Cuckoo!**, and
  one beginning "Jak…" [FRAMES1 §1].
- **Named elsewhere:** **Puzzle Pro** (30 jigsaw pieces → 200 Orbs), **Perfect Poise**
  (10 perfect dance hits → 200 Orbs), **Tomato Catch**, a **"Where's…?"** quest, a **Conker**
  quest [FRAMES2 §2]; a standard reward dialog grants **100 Orbs** [FRAMES2 §2].
- **Fez! (V.I.G. quest, ≈ page 4):** "Bring me a Fez!" → buy a **World Hats Seed** from Alf
  (Costumes section) → grow a Fez → return it to Mole. Quest locations: Timber Town,
  Jungle Falls, Lazy Lagoon [FAIRWOOD §2.2].
- **Rewards:** non-V.I.G. quests → **Dragon** and **Fish** costumes; normal-member quests →
  **trilby hat, admiral hat, cake hat**; **Moley's V.I.G. Specials** hats; completing
  **4 full quest pages → the Petal Dress Costume** [FAIRWOOD §§1.5, 2.2].
- **Daily V.I.G. quests:** in Feb 2013 the blog announced Mole with "a new VIG quest daily
  for a month" (post signed by staffer Monkfish) [CONTEXT §1].

### 11.3 The Corridor chest
"Want to open this chest! Answer all the questions the rock has and you'll get a key to
unlock it!" — a quiz-gated chest in the Corridor [FRAMES1 §4]. Related chest mechanics: the
**Tunnel co-op chest** (button + partner, §5.4 bag) and the Blobster golden-rock key
(§5.4) [FAIRWOOD §1.5].

### 11.4 Event quests
Halloween **skull quest** (2008 beta) [FRAMES2 §2]; Springo's **unscramble-words** game
(§15); Mr O'Leafy's **rainbow trail** (§15) [FAIRWOOD §2.2].

---

## 12. Social systems

### 12.1 Chat — two modes
- **Safe Chat (menu chat):** a fixed phrase menu — Xana's blog has a post literally titled
  "Safe Chat Menu" [CONTEXT §5]. This is the only chat on the **SAFE SERVER** (§3.3), where
  chat is otherwise disabled.
- **Free chat with a filter:** typing a blocked message returns the refusal text, verbatim:
  **"Whoops! I'm afraid that what you've typed isn't quite correct!…"** [FRAMES2 §2]. An
  updated "Oops Message" design was news-worthy in Mar 2013 [FAIRWOOD §2.2]. The filter
  also gives immediate feedback while typing: a bad word — or a number over 5 digits long —
  **turns the typed text red** in the chat box (documented 2009-04-01)
  [research_helper_live_full.md].
- **Enforcement:** the swear filter **auto-bans 24 hours, permanently on the 3rd offence**
  (Parents page) [FANSITES §4].
- **Whisper (PM) chat** exists as a popup [FRAMES2 §2]; speech appears in **bubbles** over
  avatars [AUDIT S13].

### 12.2 Rules (implement as the code of conduct)
- The official **13-rule Code of Conduct** survives via the MHTML Parents page [FANSITES §4];
  the beta site showed **8 rules** [FRAMES2 §2]; FairWood's 20-rule restatement adds the
  lived detail: no personal info either way, no outside contact (MSN/email), no swearing or
  name-calling, **no forum posting under 13**, respect players/mods, no hacks, no password
  asking, no political/religious talk, no impersonation, no account sharing, no
  multi-accounting, in-game exchange only [FAIRWOOD §1.5].

### 12.3 Friends, mail, gifting, reporting
- **Friends/Buddies:** friend lists exist (the server legend counts "Buddies Online", §3.3);
  a **friend-request popup** with ✓/✗ answers [FRAMES2 §2]; a **FRIENDS list panel**
  [FRAMES2 §2].
- **In-game mail:** compose (**TO / SEND**), read with **REPLY** and **SEND GIFT**
  [FRAMES2 §2]. **Gifting** itself is a V.I.G. benefit (§9.4).
- **Swap quick-chat** (verbatim phrase set for trading): "I want more / That's a good deal /
  I'm thinking / Let's swap! / I've got that already / No Deal" [FRAMES2 §2].
- **Report menu** categories include **bad word / behaviour / safety** [FRAMES2 §2].
- **Daily winner:** the player who sent the most messages that day [FAIRWOOD §1.2].
- **Parties:** treehouse parties (§8); a moderator in a "strange costume" visiting parties
  is recorded fan news [FAIRWOOD §1.2].

---

## 13. Pets

- **Obtaining:** grow a **pet seed** (§7), win them (Play Den Halloween pet), event grants
  (Halloween 2012: a pet **"Ruby Drop" for all** [CONTEXT §3]), the Easter Corridor chest
  (**pet Springo** or a bunny suit [FANSITES §2]), promo codes (§5.4). Winter press names a
  **Polar Bear Pet** [MASTER §5]. Pets **follow their owner's avatar** [FRAMES2 §2] and are
  a CARD tab (§5.3).
- **Pet Month / Pets month:** a blog Pet Month and a May 2010 "Pets month" both ran
  [CONTEXT §1], [FANSITES §2].
- **Levels & digging** (RanRan's full guide [FAIRWOOD §2.2]):
  - Pets **dig** (shovel icon on the pet card) for **XP Orbs, Orbs and trophies**, with
    "a special surprize at level 20".
  - Pets dig only in their **proper area** ("ruby drop digs in dirt").
  - **Feed proper food, or kennel the pet**, to keep it happy; **1–3 kennels** per player
    [FANSITES §2].
  - The **XP bar fills blue → level up**; levelling slows after **level 15**.
  - **Gems are member-only, from level 10+**, realistically found at **level 13–14**.

---

## 14. Trophies & progression

- **Trophies launched 11 February 2009**: **bronze / silver / gold** in **16 categories**
  (listed 2009-02-11): Conkers, rps, fishing, jigsaw, dancing, painting, jet, basketball,
  market, gifts, tomato, shopping, party, fashion, loyalty, bee game
  [research_helper_live_full.md]. Displayed on a
  **shelf under the fish tanks**, **non-tradeable**; the system was reset on 13 Feb 2009
  [FANSITES §1].
- The CARD has a **Trophies tab with progress bars** [FRAMES2 §2].
- **Game Shades = a gold trophy on all games** [FANSITES §1] (see §5.4).
- A **silver painting trophy** is named by a player [FAIRWOOD §1.5]; a **Halo = 70 hours of
  play** reward is recorded in the MHTML facts [FANSITES §4].
- **Gardener of the Month (GOTM):** a standing monthly honour — Dec 2008 winners LEGIX and
  WIGGLER; Xana was GOTM Nov 2008; GOTM fed into Ranger selection [FANSITES §§1–2, 4],
  [CONTEXT §§1, 5].
- **Monthly game competitions** (Painting / Disco / Fishing / Jet Mission and more) award
  unique items + **1,000 Orbs** — July 2014: BLEURUBY (Artist Hat, Winter Disco Floor,
  Fish Hat), FORESTMOSS (Golden Space Suit) [FAIRWOOD §1.5].

---

## 15. Events & seasons

| Event | Content (evidenced) | Source |
|---|---|---|
| **Halloween** | 2008 beta: decorated shops, a **skull quest**, graveyard/maze dressing. **Oct 2009** (fully documented by Helper): **permanent night** regardless of local time, green Orbs icon, pumpkin loading screen, free pumpkin hat in 3 rooms, a **tombstone-click item hunt** in 7 rooms (Jungle Falls, Play Den, Boat Drop, Corridor, Rock Heights, Jigsaw Caverns, Lazy Lagoon — empty tombstones pop up "nothing but worms"), paint-a-witch, Frankenstein jigsaw; costumes **Edward** and **bouncing bob** (members), **Marvin** (non-member, right grave at the right time), secret party prize **"harry"**; Alf's Special-section house items (witch-in-moon background, pumpkin tree-house top, jack-o-lantern background); **Frankie** hosted the moderator competitions and gave out costumes [research_helper_live_full.md]. Oct 2010: the **Blobster** costume quest (§5.4). Oct 2013: **Franky** + **Jumble Words**, a **Play Den** Halloween game, limited shop items, **tomatoes → pumpkins**, a broomstick flight game; 2012 update: new hats, pet Ruby Drop for all, a members costume, a new game | [FRAMES2 §2], [FAIRWOOD §1.2], [CONTEXT §3] |
| **Christmas / winter** | **Santa NPC** and a **Christmas grotto room** (stage + curtains); Tunnel grotto dressing (§4.3 row 13); winter items incl. **panda costumes, Igloo Roof, Polar Bear Pet**; tree hat/reindeer from Space, blue snowflake from Bee game | [FRAMES2 §2], [MASTER §5], [FANSITES §2] |
| **Thanksgiving** | **Turkey NPC replaces Alf's wife**; a turkey named **GOBBLER** (named by player JONQUIL); **turkey jigsaw**; **nightly fireworks** in Timber Town; shop rares; a **banquet table**; **Turkey's Choice** daily winners, 28 Nov–2 Dec 2009 | [FAIRWOOD §§1.2, 1.5], [FANSITES §2], [CONTEXT §1] |
| **Easter / Spring** | **Easter 2009 golden-egg mechanic:** find the Easter Bunny and he lays a small golden egg beside him; first to click it gets it; **limit one egg per user — plant it (it works like a seed) before getting another**; growing it yields a Bunny Costume, bunny ears alone, egg decorations on small stands, or the panda suit [research_helper_live_full.md]. **Springo** the bunny: say hi, play his **unscramble-words** game; free players get striped eggs, dotty eggs, bunny ears; V.I.G. get golden-egg contents. 2010: an **egg hunt in 7 named locations**; the Corridor chest → **pet Springo** or bunny suit; a **magical bunny whose colour matches your hair colour**; Easter shop stock (§5.4) | [FAIRWOOD §2.2], [FANSITES §§2, 4], [FRAMES1 §1] |
| **St Patrick's** | **Mr O'Leafy**: follow the **rainbow** to the next location → a hole in the ground → his **gold stash** → click the pot of gold = **250 bonus**. Free: Clover wallpaper, Green Top Hats, Clover Specs. V.I.G.: Clover Roof, Purple Top Hat, Purple Clover Specs (Mar 2010 also added disco songs, §10.5) | [FAIRWOOD §2.2], [FANSITES §2] |
| **Food Festival** | Ran **Nov 2009** as well as ~Nov 2012: turkey replaces the tree on the loading screen, only Timber Town decorated/themed, a free item for members and non-members by clicking "cranberry" or winning it from the turkey, food seeds growable and sellable back to Alf at a small guaranteed profit but inedible, turkey jigsaw + painting scene [research_helper_live_full.md]. The ~Nov 2012 running (Thanksgiving period) is named in OysterWorld's tweets [CONTEXT §3] |
| **Standing/competitions** | GOTM (§14), monthly competitions (§14), **Beta Hat contest**, **art competition 2010** (postal entries to Asylum; Sep 2009 winners — **conflicting claims:** XSHAZX / 789QH97 per [FANSITES §§1–2], but Helper names **LIZZIEMOORE1 and COOLYRE**, both hand-drawn, announced 2009-10-07 — possibly a separate round/category; both recorded, §19.3 [research_helper_live_full.md]), **Treehouse Competition**, **Friendship Club Competition**, **Secret Code contest** (winning password "MajorBee2", winner Nicole2932), **Friendship Party** | [CONTEXT §§1, 4], [FANSITES §§1–2] |

---

## 16. Day/night, NPCs, staff & Rangers

### 16.1 Day/night cycle
Driven by **the player's own computer clock** wherever the player is: it gets **dark at
10 PM** and **torches light** [FANSITES §1]; Helper confirms the mechanism directly — set
your PC clock to 11 PM, wait a few seconds, and the moon comes out and lights come on
(2009-05-14), and the same trick (clock to ~9 PM) shows Timber Town's night fireworks
early (2009-11-05) [research_helper_live_full.md]. Events can override it: Halloween 2009
was **permanent night** regardless of local time (§15) [research_helper_live_full.md]. Night plates exist for Town, Treehouse and the market (§4.3);
implement as a clock-driven lighting layer, not fixed room art.

### 16.2 NPC roster

| NPC | Role | Source |
|---|---|---|
| **Alf** | Shopkeeper of Alf's Shop (§9.2), behind the counter | [FAIRWOOD §1.5], [AUDIT row 11] |
| **Willy** | The **2008** shopkeeper: wowgarden.net's FAQ buys "Seeds and Pets from Ol' Shop Keeper Willy"; the Sep 2008 bee seed was "sold by Willy". Whether Willy was renamed Alf or replaced is **unresolved** (§19) | [WOW], [FANSITES §4] |
| **Alice Greenfingers** | **Alf's wife** (named May 2010, Pets month); at Thanksgiving she is replaced by the Turkey | [FANSITES §2], [FAIRWOOD §1.5] |
| **Mole / Moley** (also written "Molly" in one log) | Quest-giver (§11.2), in a hole reached via Lazy Lagoon | [FRAMES2 §2], [CONTEXT §1] |
| **Pepe** (formerly **Peppy**) | The 16-locations quest NPC (§11.1). Renamed **Peppy → Pepe between 25 Jun and 17 Aug 2009**. MHTML material separately names **"Peppy the owl"** as the tutorial NPC, and an owl NPC stands in Town/Garden plates — whether the owl *is* Pepe is **not established** (§19) | [FANSITES §§1, 4], [FRAMES1 §4], [AUDIT rows 1, 3] |
| **Springo** | Easter bunny (§15); also obtainable as a **pet** | [FAIRWOOD §2.2], [CONTEXT §1] |
| **Queen Bee** | Busy Bee's taskmaster (§10.1) | [KONG] |
| **Franky / Frankie** | Halloween NPC, runs Jumble Words [FAIRWOOD §1.2]. Spelled **"Frankie"** in 2009, when he hosted the Halloween moderator competitions and gave out costumes — four years before the Oct 2013 Franky; whether one NPC throughout or a reused name is not established | [FAIRWOOD §1.2], [research_helper_live_full.md] |
| **Santa** | Christmas NPC (Tunnel grotto; also seen in the Cave) | [AUDIT row 13], [FRAMES2 §2] |
| **Mr O'Leafy** | St Patrick's NPC (§15) | [FAIRWOOD §2.2] |
| **Turkey (GOBBLER)** | Thanksgiving NPC (§15) | [FANSITES §2] |
| **Greenfingers** | A quiz NPC — relation to Alice Greenfingers **not established** (§19) | [FANSITES §4] |
| **Jonny** | "Help Jonny" — a named character in a Xana post title; role not further evidenced | [CONTEXT §5] |

### 16.3 Staff, moderators & Rangers
- **Staff named in evidence:** Vicky (developer/owner — see §1 caveat), **Samdelion**
  (community manager from May 2009), **Steven**, **Leigh**, **Monkfish** (signed the Feb 2013
  Mole Quests blog post), **GPTEKKIE**, **Pixie2** [FANSITES §1], [CONTEXT §1].
- **Moderators named:** Marsupial, Jonny, Marianne, Liza, Zeltia [FANSITES §1]. (A moderator
  named Jonny and the "Help Jonny" character may or may not be the same — §19.)
- **Rangers:** helpful players **voted in monthly (1–4 top votes)**, rewarded with a
  **special hat**; the full roster is **37 Rangers across 9 generations** (preserved in
  [FANSITES §1]'s companion GGX report). Rangers moderated forum groups alongside
  Developers and Moderators [CONTEXT §4]. **Rangers were renamed Buddies in early
  Nov 2009** — not Jul 2010 as earlier recorded here: a Ranger-hat redesign landed
  2009-10-30, breaking news called for "volunteer guide" nominations on 2009-11-02, and
  Rangers had been renamed "buddies" with a new hat **by 2009-11-10**; a poll found
  **83% disliked** the rename (43% hated the new hat); the first Buddy was **TYLERD**
  (2009-11-17) [research_helper_live_full.md]. The Jul 2010 [FANSITES §2] material
  ("ranger hat or buddy hat or whatever we are calling it today") is the name still being
  argued over months later, consistent with the server select's "Buddies Online"
  [AUDIT S5]. The Rangers→Buddies change was controversial: GGX called a strike
  over suspended/de-rangered players (Naughty, Xana) and a **Ranger Badge promised ~8
  months and never delivered** [FANSITES §1] — social history a faithful community layer
  should know, not necessarily simulate.

---

## 17. Audio

### 17.1 What survives — the complete SFX inventory (12 files, all extracted)
There is **no music embedded in any of the 9 SWFs in hand** [SWFEX §1]. The entire
surviving original audio is:

| File (in `archive:10_extracted_swf/`) | Format | Length | Use |
|---|---|---|---|
| `BusyBee/sounds/SND_BeeBuzz` | MP3 128 kbps | 33.78 s | Looping bee-buzz ambience |
| `BusyBee/sounds/SND_EagleCall` | MP3 24 kbps | 2.47 s | Eagle cry |
| `BusyBee/sounds/SND_Clash` | MP3 96 kbps | 1.00 s | Impact |
| `BusyBee/sounds/SND_HoneyDrop` | MP3 16 kbps | 0.31 s | Honey pickup |
| `Navigation/sounds/navS, nav1–nav5` | MP3 24 kbps | ~2.0–2.1 s each | Six distinct website-nav UI tones |

(Two 44-byte empty WAV placeholders, one in BusyBee and one in Navigation, are not audio.)
The Ambient SWF contains **no audio at all** — it is animated vector scenery; BackgroundHQ
likewise [SWFEX §1].

### 17.2 What is lost
Both games streamed their music: BusyBee loaded
`playden.gardenpartyworld.com/Game/Music/GP_Beegame-New.mp3` and Jet Mission loaded
`gardenpartyworld.com/game/Sounds/Orb_Gain_01.mp3` — **every Wayback capture of either is
a 404** [SWFEX §1], [MASTER §4]. The Disco songs **"boogie"** and **"marigold"** are known
by name only [FANSITES §2]. A **"Music Card 2"** item (200 Orbs) implies selectable music
cards existed [FRAMES2 §2].

### 17.3 Rebuild guidance
Use the 11 real SFX files above at their original trigger points. For music, the **only**
surviving source is the audio tracks of the harvested gameplay videos
(`archive:04_youtube/`) — extract, clean and loop from those, and **label every music track
a recreation** in the credits/manifest, per the project's Phase-4 rule that recreations are
never passed off as originals [MASTER §7]. The in-world **SOUND ON/OFF** toggle must exist
(§3.6).

---

## 18. Technical implementation plan (for this recreation)

### 18.1 Architecture
Mirror the original's shape, with modern parts:
- **Static web client** (the current build is vanilla HTML/CSS/JS under `play/`, served
  with the recreated website from the same repo — website at `/`, game at `/play/`).
- **Room system:** data-driven — one record per room (id, name, plate image, walk polygon,
  exits, NPC placements, seasonal layers) in `play/src/rooms.js`; the engine
  (`play/src/game.js`) renders the plate full-frame at 16:9, moves the avatar by
  click-to-move inside the walk polygon with Y-depth scaling and facing flip, and hot-loads
  exits. This mirrors the original's room-parameterised client (`CurRoom=…`) [DISC §1.1].
- **State/save:** a single save object (orbs, inventory ≤200, quest progress, planted
  seeds with timestamps, character) persisted client-side (current build: localStorage).
  Any future multiplayer must move balances server-authoritative (§9.1) — the original ran
  on SmartFoxServer Pro with Java/PHP/SQL behind it [FMHY]; a faithful online rebuild
  should use a SmartFox-compatible or equivalent room/presence server and the original
  port plan is documented only as history (§1), not a requirement.
- **Original SWFs via Ruffle:** BusyBee and Jet Mission are embedded through **Ruffle**
  (the website's Games page already does this [WEBSITE]). Before shipping them in-world,
  test standalone behaviour: both contain server hooks (§10.1) — if a hook blocks play,
  shim the expected server responses locally; never modify the original SWF bytes.
- **Website:** already rebuilt from the original captures (136 pages, canonical 2010-10-20
  era) [WEBSITE]; the game's Play entry links from it, as the original's did.

### 18.2 Asset pipeline (in priority order — never trace what you can extract)
1. **EXT — extract from SWF originals** (`archive:10_extracted_swf/`): 7,263 files —
   BusyBee (315 shape SVGs, 1,661 sprite PNGs, room backgrounds), Jet Mission, Kids
   (characters/dances), Navigation (menu text + the 6 nav tones), Ambient (animated vector
   scenery), Home, Slide, BackgroundHQ [SWFEX].
2. **CP — clean-plate compositing** for rooms: follow [AUDIT §3] per room and the wave-2
   method (full-resolution crops + numeric colour-signature verification; gradient fills
   only on smooth ground) [FRAMES2 §4]. Finished plates live in
   `archive:12_clean_plates/` with per-room disclosure notes in its `NOTES.md`.
3. **SVG — trace** cleaned plates/flat art to SVG (the logo/button pilot set is in
   `archive:07_recreation_svg/pilot/`).
4. **DESC — description-only** for grade-D material: **do not build it** (§19) unless new
   evidence surfaces.
5. **Font:** the original `GardenParty.ttf` (FINDS; also embedded in the Home SWF) is the
   UI font — use it everywhere the original did [SWFEX], [MASTER §3].

### 18.3 Build order / milestones
1. ✅ Website recreation (136 pages) [WEBSITE].
2. ✅ World scaffold: menu → server select → character pick → 21 rooms wired with exits,
   click-to-move avatar, HUD, orbs, inventory, shop, seed growing, Pepe/Mole quests,
   safe chat, day/night tint.
3. ✅ Clean plates wave 2: 11 rooms wired to verified plates (§4.3).
4. **Next:** remaining plate recoveries in audit order (Painting Room composite first —
   easiest; then Town CP, House, Bottom Tree, Jigsaw Cavern, Jungle Falls, Boat Drop,
   BeeGame Lobby) [AUDIT §3].
5. **Then:** in-world mini-game integration — Ruffle embeds for BusyBee + Jet Mission with
   orb payout hooks (`UpdateOrbs` semantics [KONG]); rebuilds for Disco, Fishing, Jigsaw,
   Conkers, Painting from §10's specs.
6. **Then:** systems depth — pets + digging (§13), trophies (§14), mail/friends (§12),
   housing decoration placement (§8), events calendar (§15).
7. **Throughout:** frame-comparison testing (§18.4).

### 18.4 Testing against evidence
The ground truth is the frame archive: 309 wave-1 frames (`archive:04_youtube/frames/`) +
1,701 wave-2 frames (`archive:04_youtube/wave2/`), each with scene logs. For every room and
screen, compare the build side-by-side with its cited frames/plates: layout, HUD furniture,
signage text, prices, quest text. A screen is "faithful" only when every visible text and
price in it traces to a citation in this Bible. Keep the per-room plate disclosures
(`12_clean_plates/NOTES.md`) attached to any plate you ship.

---

## 19. KNOWN UNKNOWNS — and the current build's approximation register

**Nothing in this section may be filled in by invention.** Each item is either left out of
the rebuild, visibly flagged as reconstructed, or recorded here as an approximation.

### 19.1 Missing originals (searched, not found)
- **`WowGarden.swf`** — the main client — plus `Frame.swf`, `PreLoader.swf`, `Icons.swf`,
  `UserInterface.swf`, everything under `Game/ui/`, and `Game/revisions.xml`: **zero
  Wayback captures**; not in FINDS, Flashpoint, archive.org, or any rip site [DISC §§1–3],
  [MASTER §6]. All client *internals* (movement speeds, physics, exact UI geometry) are
  therefore known only from the outside — screenshots and video.
- **The 15 `resources/avatars/*Package.swf` files** (§5.2): names only [SWFEX §2].
- **All streamed music** (§17.2): both known MP3 URLs are 404 in every capture.
- **The boxed disc's contents** (§9.5): unidentified beyond the bundle description; no dump
  exists. A sealed copy was listed on eBay (item 302472834920, Yagoona NSW, Australia) at
  research time; its pressing identity vs the UK EAN is unconfirmed [DISC §2.3],
  [CONTEXT §6].
- **The GPW toy**: attested only as European "flower fun toys" with promo codes — no
  product name, manufacturer or listing found anywhere [CONTEXT §6].
- **196 website files** that exist in no source held (blog photos, the phpBB theme CSS,
  smilies, 3 wallpapers, 4 minor JS files) [WEBSITE].

### 19.2 Grade-D and unrecovered spaces
- **Top Tree Right**, **Friendship Hut interior**, **Play Den**: no image exists in any
  source (§4.3 rows 9, 30, 31). The rebuild ships **without** them [AUDIT §§1, 3].
- **Alf's Shop interior plate**: uncleanable — the SELL panel + speech bubble cover the
  same pixels in every source [FRAMES2 §4]. The build uses the FINDS screenshot as-is.
- **BeeGame room-art assignment**: which of `358.jpg / 363.jpg / 365.jpg` is Room 1 vs 2
  vs 3 is unverified — match against the bros-video frames before finalising [AUDIT row 28].
- **The Flower variant's** staging layout (playden `/Flower/`) was never captured; only the
  2013 `?page=flower` shell survives [SURPRISE].

### 19.3 Unresolved factual questions (evidence conflicts / single-source claims)
- **Willy vs Alf** (§16.2): rename or replacement — unresolved in the sources [WOW],
  [FANSITES §4].
- **Vicky's exact role** (developer vs owner) and whether **mod Jonny** = **"Help Jonny"**,
  and whether the **owl NPC is Pepe** (§16.2) — not established.
- **Audience age** (5–11 vs 8+ vs 8–14) conflicts by source (§2).
- **Mole quest page count**: 4 pages (2013 window) vs 10 pages (tutorial video) — treated
  as era differences, not resolved [FRAMES1 §1], [FRAMES2 §2].
- **"Space game"** vs Jet Adventure identity (§10.12) — not established.
- **Busy Bee's MMO entry point**: GGX/Helper put BusyBeez at the Jungle Falls tree
  (Jan 2009); wave-2 video places the Bee game's launch at the Alien Planet. Both are
  recorded; they may be different eras or different doors [FANSITES §§1–2], [FRAMES2 §3].
- **Orb cap after 999,999** (§9.1): later footage exceeds it; the change is undocumented.
- **Rare-fish claim** (10 fishing games in a row → rare fish on the 10th): a single
  player's claim, unverified [FAIRWOOD §1.2].
- **The `gpw_cheats` "secret build"**: isometric footage that does not match the shipped
  client — flagged unverified; its chat-filter text is quoted in §12.1 as text evidence
  only [FRAMES2 §2].
- **Play-Asia's disc date** (29 Jan 2010) conflicts with the UK shelf date (13 Nov 2009) —
  flagged, not resolved [DISC §2.2].
- **Beta-hat winner date** (§1): Helper announces BRUNOMORAES as winner on **2009-04-23**;
  [FANSITES §§1,4] dates the award **18 Jun 2009**, which Helper records as the hats'
  delivery date. Announcement vs delivery would reconcile both, but no source says so
  explicitly [research_helper_live_full.md].
- **Beta membership expiry** (§9.4): expiring from **3 Oct 2009** [FANSITES §1] / expire
  **30 Oct 2009** (Helper, 2009-10-02) vs announced end **30 Nov 2009** and actual end
  **29 Nov 2009** (Helper, 2009-11-28/29) [research_helper_live_full.md].
- **September 2009 art-competition winners** (§15): **XSHAZX / 789QH97** [FANSITES §§1–2]
  vs **LIZZIEMOORE1 / COOLYRE** (Helper, announced 2009-10-07) — possibly separate
  rounds/categories [research_helper_live_full.md].
- **Tomato Dungeon / Tomato Bomb reopening** (§§1, 10.9): **30 May 2009** [FANSITES §1]
  vs enterable again by **2009-05-12** [research_helper_live_full.md].

### 19.4 The current build's approximations (honest register)
Where the shipped recreation (`play/`) had to choose without evidence, it chose as follows
— each is a placeholder awaiting evidence, **not** a claim about the original:
- **Room graph:** 21 rooms are wired; exit positions, walk polygons and a few routings
  (e.g. Launch Pad reached from Town) are approximations fitted to the §4.1 map, not
  measured from the client.
- **NPCs** are placed as labelled markers (dots), not original sprites; **Pepe** is placed
  in a subset of rooms, whereas the original quest spans 16 locations (§11.1).
- **Seed grow timers** in the build run 12–30 seconds for playability; the evidenced
  original grow time is **~3 minutes** (§7.1) — restore 3 minutes for a faithful mode.
- **Seed prices** use the evidenced anchors (Chairs 300, Acorn 700) and the 100–250 band;
  individual in-band prices are the build's choice (§7.2).
- **Mini-games** are not yet integrated in-world (the Games button shows a notice pointing
  to the original SWFs); Disco/Fishing/Conker payouts follow §10 where implemented.
- **Starting orbs (250)** and Mole-quest orb rewards as implemented are build choices
  within the evidenced ranges (§9.1).
- **`garden_winter.png`** is shipped in assets but deliberately **not** wired as the
  standard Garden (it is the winter variant); the standard Garden still uses the FINDS
  winter screenshot until a neutral plate exists (§4.3 row 3).
- **Music** in the build, where present, is recreated from video audio per §17.3 and must
  stay labelled as recreation.

---

*End of Bible. Maintenance rule: any new evidence (a disc dump, a new capture, a new video)
updates this document and §19 first — an unknown that gets resolved moves into the body
with its citation; an approximation that gets replaced is struck from the register.*
