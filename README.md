# The Burning Chord — Biblical Proportions V2.0

A portable, static companion site. No framework, package installation, database, API key, cookies, or server required.

## Preview
Open index.html directly, or run `python3 -m http.server 8000` inside this folder and open http://localhost:8000.

## Publish on GitHub Pages
1. Create a new public GitHub repository, e.g. `the-burning-chord` (do not add unrelated private files).
2. Upload the CONTENTS of this folder, including index.html, explore.html, albums/, assets/, songs/, data/, build.py, README.md and .nojekyll, to the main branch root.
3. In Settings → Pages, choose Deploy from a branch, select main and / (root), and save.
4. After deployment, use the published URL shown in Settings → Pages. Each song has a stable URL, e.g. `songs/cana-afterparty.html`. Copy the actual public page URL to create QR codes and add links to YouTube descriptions, Instagram and promotional materials. Do not use a local file URL as a public QR target.
GitHub documentation: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## Maintain the catalogue
Edit data/albums.json (collections), data/songs.json (biblical stories), or data/recordings.json (existing recordings), then run `python3 build.py` locally. Commit the rebuilt HTML and new assets as well as the updated JSON. Python uses only its standard library. Pages are already built; GitHub does not need Python. Keep existing song and album IDs unchanged to preserve shared links. Each song has an album ID, Bible book, character tags, theme and Bible book order. The shared catalogue filters these fields without a network request. Existing recordings have no assigned Scripture until confirmed. Add a new album to albums.json and assign its ID to the relevant songs; the build creates its page automatically. To add a finished illustration, copy it to assets/ and set the song's image filename. To add a panorama, set narrative_image and narrative_alt. Optional data fields: lyrics (final verified words only), spotify (actual release URL), release_youtube (actual release URL). The older Grace Upon Grace YouTube link is specifically labelled as the original.

## Editorial status
The 11 user-listed tracks are included, with Fair Among Women as a recovered working title. Home display order prioritizes existing artworks, not final track order. Dry Bones Dancing is a separate unconfirmed concept in The Sketchbook; it is not assigned to a released album. Seven tracks have scripture-led text artwork until their real illustrations are developed. Jonah and Cana have panoramic illustrated narratives. Other storyboards and creative briefs are retained internally in the JSON, but hidden from the public pages. The complete final song lyrics were not recovered and are deliberately omitted. No new-album streaming URL is assumed. Planned volumes are proposals, not released albums. Worship & Devotion is a collection of existing recordings, not an asserted album title. The Bible book order is canonical, not a historical timeline. The exact supplied Cana panorama is unchanged; other artwork has been encoded as web-optimised WebP. The square Cana art remains on its story card.
The site is a creative illustrated companion, not a Bible translation; quotes are from the public-domain World English Bible Updated (https://ebible.org/engwebp/), and every page links to its source chapters.

## Artist symbol
The supplied Flamebound Lyre artwork is retained unchanged in assets/burning-chord-symbol.webp. It is used in the shared header, artist section, and favicon.

## Version 2.1 — illustrated Vol. I

- All 15 song entries have square artwork, including Grace Upon Grace as a non-narrative bonus reflection.
- All 14 biblical story songs have four-scene panoramic art, four supporting captions, and creative interpretation notes.
- Existing images and stable page URLs retained. Three new song pages: Five Little Stones, Delilah’s Haircut, and Take My Coat, Not My Dreams.
- The homepage highlights four panoramas; the Vol. I collection lists all 14.
- New artwork is web-optimised WebP. Original generated PNGs are retained separately from this website package.
- Tracks retain working titles where not yet finalised; Vol. I is still in development. No streaming or release links were invented.
