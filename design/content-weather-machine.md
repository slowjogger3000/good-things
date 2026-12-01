# Weather Machine: content found for the open slots

Gathered 1 December 2026 from Eirik's own Værstasjon project. Nothing here is on the site yet. Eirik confirms or edits each item, then it goes in. Anything he does not confirm is removed with its container.

Sources, all in `~/Developer/Værstasjon/`:

- `docs/STORE_LISTING.md`: App Store draft, 30 Nov to 1 Dec. Written by Claude for Eirik to edit.
- `docs/MARKETING.md`: facts checked against the build, 29 Nov.
- `docs/PRIVACY.md` and `web/player/privacy.html`: the privacy policy, live since 30 Nov.
- `web/player/support.html`: the support page, live.
- `docs/STATUS.md`: build log.
- `renders/store/`: App Store screenshots.

Status: **Ready** means it is already published by Eirik or checked against the build. **Draft** means I wrote it from his facts, so he must confirm the wording. **Missing** means nothing found.

## Conflicts to settle first

1. **Announcing.** Settled 1 Dec: Eirik says the site may announce the iPhone app and the 23 December release now.
2. **Mac.** Settled 1 Dec (Claude, asked by Eirik to decide): "iPhone · iPad · Apple TV · web" on home and product page, Mac screenshot slot removed from Press. Was: the site lists "iPhone · Apple TV · web · Mac". `STATUS.md`: Apple silicon Macs are off for now, and the Mac app is private. The store listing says iPhone, iPad and Apple TV. Proposed: "iPhone · iPad · Apple TV · web", and remove the Mac screenshot slot on Press.
3. **Contact.** Settled 1 Dec: eirikmoberg@gmail.com (Eirik), as a mailto link on About, Press, Support and Privacy. Was: support and privacy today say "open an issue at github.com/slowjogger3000/weather-machine". The site has 1 contact address slot for everything. Is that an email, or the GitHub issues link?
4. **Screenshots with a set sky.** Settled 1 Dec (Claude, asked by Eirik to decide): the site uses only screens with the real sky, since CLAUDE.md asks for real screenshots. The data shot qualifies; day and dusk do not. A night shot with the real sky is still needed. Was: The day and dusk iPhone shots use `WM_SKY_TEST`, which sets the sky picture (`STORE_LISTING.md`). The data shot uses the real sky. They are real app screens, but the sky is staged. Fine for the site?

## Links

| Slot | Found | Status |
|---|---|---|
| Listen on the web (`#listen`, home and product page) | https://slowjogger3000.github.io/weather-machine/ | On the site, 1 Dec |
| App Store (`#app-store`) | No URL yet. The app is not live until 23 Dec. App Store Connect shows the Apple ID; the link is `https://apps.apple.com/app/id<Apple ID>` | Missing |
| Version history (`#version-history`) | 1.0, "First release." Proposed: point it at the News page | Draft |
| Eirik Moberg (`#eirik-moberg`, About) | The store listing has the same slot open ("a link to Eirik's work as a musician (to fill in)") | Missing |

## Product page

**Platforms line:** iPhone · iPad · Apple TV · web. On the site, 1 Dec.

**Hero live value** (`[live: Bergen · sun position · chord now playing]`): the site has no feed it can read. The web player computes the music in the browser. Proposed: remove the slot. **Missing.**

**What shapes it** (the 4 facts). On the site, 1 Dec (Claude, asked by Eirik to decide). Sky checked: stars, planets and sky events are in the shared engine in `core/`, and the app fetches NOAA Kp in `Forecast.swift`. Each sentence comes from `MARKETING.md` or the store description; the source is in brackets.

- **Weather:** Live weather from MET Norway sets the mode and the mood. Clear skies sound brighter, and low cloud and fog darker. Wind adds vibrato and shortens the echo, and fog lengthens it. (mode follows the sky; reverb and echo; vibrato and detune)
- **Light:** The key climbs with the sun through the day and comes back down by evening. At night the music drops an octave and slows, and the moon sets the colour of the night. (human time scales; night voice; moon)
- **Sky:** At night the 302 brightest stars can sound as single notes, and Venus, Mars, Jupiter and Saturn as held tones. Eclipses, meteor showers and the aurora get music of their own. (stars and planets; sky events; space weather) Check: these rows are marked Live for the web player. Are they in the apps too?
- **Calendar:** 60 marked days, from Christmas and 17 May to the solstices, change the music, and so do the Sámi eight seasons. When something rare happens, like snow on Christmas Eve, the piece plays a scene kept for it. (calendar; 77 convergences)

**Screenshot, iPhone, night:** no night shot exists. There are day, dusk and data shots at 1320 × 2868, without captions, in `renders/store/raw/`. Use dusk, or take a night shot. **Missing.**

## Support page (on the site, 1 Dec: questions 1, 2 and 4)

Questions, word for word from the live page:

1. **Why does my friend hear something different?** Each town has its own piece. The app uses the nearest town of 50 000 people or more within 30 km; outside that, a square of about 25 km.
2. **Does it need the internet?** To fetch the weather and keep in step with others in your town, yes. Without it, the piece goes on with the last weather it has.
3. **Will the alarm ring if I lock the phone?** Yes. Once an alarm is set the app keeps running quietly. On iOS 26.1 and later a system alarm also rings 5 minutes after, in case the app was closed.
4. **Does it play all night?** Yes, with the screen locked. Use Sleep if you want it to fade out.

On the site: questions 1, 2 and 4. Question 3 is left out because it names the alarm. `STORE_LISTING.md` says the alarm and Sleep are "half hidden on purpose". Eirik decides whether the site names them.

Contact: see conflict 3.

## Privacy page (on the site, 1 Dec, with Shared records as a 4th section)

- **The app:** Weather Machine collects no personal data. This covers the iPhone, iPad and Apple TV apps and the web player.
- **Location:** Your position is read once, on your device, to find the nearest town of 50 000 people or more (or a square of about 25 km). Only that town is used, and your position is never sent anywhere. The web player always plays Bergen.
- **Weather data:** The weather comes from MET Norway (api.met.no). When your device fetches it, MET Norway sees its internet address and the town's coordinates, as any web server does. Space weather comes from NOAA, with the same note.
- **Not in a slot yet, but on the live page:** "Shared records": the hourly weather and the music's checkpoints for your town are kept in a public Apple iCloud database. They hold the town, the hour and the weather values, nothing about you. Proposed: add it as a 4th section, since it is true and the app does it.
- **Last updated:** the date the Good Things page goes live. The live player page says 30 November 2026.

## News

- **Item 1, "Weather Machine [version] is out":** 1.0, "First release". Not true until 23 December 2026. Date it then, or hold the item.
- **Item 2, "Skisse is now called Good Things":** the site says November 2026. No exact day found. Use "November 2026", or Eirik gives the day.
- **Item 3:** nothing found. Remove it.

## Press sheet and press page

- **Price:** 49 kr base price in Norway, about 4.99 USD, one-time. Ready (Eirik, 30 Nov).
- **Release date:** 23 December 2026. Ready (Eirik).
- **Screenshots:**
  - iPhone (dusk, day, data) and Apple TV (dusk, 3840 × 2160) exist in `renders/store/`.
  - Web: only an old small shot in `docs/design/current/`. Take a new one of the live player.
  - Mac: remove (conflict 2).

## Still nothing found

App Store URL, Eirik's own site, a night iPhone screenshot, a web screenshot, a third news item.
