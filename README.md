# Vedant Gharat — portfolio preview

A static portfolio with original copy and graphics. It recreates the reference's public page structure and motion; it does not copy the original site code, media, live accounts, or private services. Fictional project and partner entries are labeled as preview placeholders.

## Build and preview

Run `python3 build.py` and then `python3 verify.py`. Start `python3 -m http.server 8080 --directory dist` and open http://localhost:8080.

For Vercel, import this project independently of the old React snapshot. Select **Other**, leave install/build commands empty, and serve **dist** (included in the ZIP). If editing the Python source, regenerate `dist` first. Set `PORTFOLIO_ORIGIN` at build time for the feed and sitemap when using a different hostname.

## Motion and demo interactions

- Home replays the entrance on a fresh visit or reload. Internal navigation uses a shorter mark transition.
- Cards grow from 60% to full size over 1.5s. Catalogue headers use a separate vertical transition.
- The hero role changes every 2s and the featured project's workflow advances every 2.2s without automatically changing projects. Spotlight controls pause its steps and let visitors select another featured project.
- Nonessential animation respects reduced-motion settings.
- The sketchbook and contact demo use browser-local state, not live submissions. Sponsor slots do not initiate payments. The preview disallows search indexing.
