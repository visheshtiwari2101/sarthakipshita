# Sarthak & Ipshita Wedding Invitation

A full-screen, bilingual wedding invitation built with React, TypeScript and Vite.

## Run

Use Node.js 22.18 or newer.

```sh
npm install
npm run dev
```

## Verify and build

```sh
npm test
npm run build
npm run preview
```

The production output is in `dist/`. Deploy it to a static host at the domain root. For a subdirectory deployment, update the Vite base and absolute asset paths. Set the Open Graph image in `index.html` to its full public HTTPS URL after choosing a domain.

## Design and assets

- `public/wedding-logo.png` and `public/art/ganesha.png` are the supplied originals, unchanged.
- `public/art/` contains botanical artwork, six standalone event compositions, textile and vine ornaments, and responsive decorative images.
- The event compositions are original SVG scenes incorporating the supplied botanical and ceremony artwork. Their source is `scripts/build-scenes.py`.
- `scripts/final-art.py` creates the cover ornaments, venue frame, Katha paper and final Var Nikaasi scene.
- Each event card includes a bilingual interactive experience. The dhol rhythm is synthesized locally with Web Audio and falls back to animated notes if audio is unavailable.
- `scripts/refine-art.py` creates the opening ornaments and replaces the Var Nikaasi scene. Run it after `build-scenes.py`.
- The opening cover locks scrolling until the guest opens the invitation. Brief light rays respond to scrolling and touch and respect reduced-motion preferences.
- `src/main.tsx` contains the invitation and timeline. `src/interactions.tsx` contains music, scratch, countdown and light-ray controls.
- `src/copy.ts` contains bilingual text and event details. `src/logic.ts` contains calendar, countdown and WhatsApp helpers.
- `src/style.css` contains responsive layouts and reduced-motion styles.
- `tests/logic.test.ts` checks the IST schedule, countdown, calendar and WhatsApp formatting.

To rebuild the art from the included source assets, install Python with Pillow and run the scripts in this order.

```sh
python scripts/prepare-art.py
python scripts/crop-botanicals.py
python scripts/optimize-art.py
python scripts/build-ornaments.py
python scripts/build-scenes.py
python scripts/refine-art.py
python scripts/final-art.py
```

## Integrations

- Music uses the existing YouTube track by default. The player prepares silently on page load and requests inline playback after opening the invitation or tapping the music control. If playback is blocked, the music control remains available for another tap. Playback depends on the browser and the video's availability.
- For native Safari and Android playback, place a licensed copy of the same track in `public/audio/wedding.m4a` and set `VITE_WEDDING_AUDIO_URL=/audio/wedding.m4a` in `.env.local` before building. The native player starts on opening the invitation, loops automatically, and uses the same music toggle. AAC in an M4A container or MP3 is recommended. No audio file is included.
- WhatsApp opens a prefilled conversation. The guest must press Send. No RSVP data is stored by the site.
- Calendar downloads cover both days as an all-day event and list the individual IST times in the description. End times were not provided.
- Directions open the supplied Google Maps link. Contact links open the provided phone, WhatsApp and Instagram destinations.

No hosting account or domain has been configured.
