# Dumpling Dash

A pixel-art, Flappy Bird-style game. Flap a dumpling between pairs of chopsticks, grab chilli (+3) and scallion (+1) bits, and survive on three hearts while the pace slowly speeds up.

- Built for phones: tap anywhere to flap. On a computer, use Space or the Up arrow; M toggles sound.
- Installable as an app (PWA), and plays fully offline once installed.
- Plain static files with no build step and no dependencies.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The whole game: markup, styles and script |
| `manifest.webmanifest` | App name, colours and icons used when installing |
| `sw.js` | Service worker that caches the game for offline play |
| `icons/` | App icons (regular, maskable, Apple touch, favicon) |
| `fonts/` | Press Start 2P pixel font, bundled for offline use (SIL OFL, see `fonts/OFL.txt`) |
| `scripts/make_icons.py` | Regenerates the icons from the dumpling sprite (needs Pillow) |
| `vercel.json` | Caching headers so app updates reach players |

## Deploy on Vercel

1. In Vercel, choose **Add New → Project** and import this repository.
2. Leave **Framework Preset** as **Other**, with no build command and the output directory left empty (the repo root).
3. Deploy. Every push to `main` redeploys automatically.

## Install on a phone

- **Android (Chrome):** open the site and tap **Install app** on the title screen, or use the browser menu's **Install app**.
- **iPhone (Safari):** tap **Share**, then **Add to Home Screen**.

## Run locally

Service workers need `http://localhost` or HTTPS, not a `file://` path:

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

## Releasing an update

Players' installed apps serve the cached copy first and fetch the new version in the background, so changes appear on the next launch. When you change any cached file, bump `VERSION` in `sw.js` (for example `dd-v2`) so old caches are cleared.
