AVATAR = "/assets/vedant-avatar.webp"
WATERFRONT = "/assets/vedant-waterfront.webp"
ETHGLOBAL = "/assets/vedant-ethglobal.webp"

def avatar_link(size, style=""):
    return f'''<a href="{WATERFRONT}" class="profile-photo-link {style}" data-photo-open
    aria-label="Open Vedant’s photo album" aria-haspopup="dialog">
    <span class="profile-photo-frame"><img src="{AVATAR}" width="{size}" height="{size}" alt="Vedant Gharat"></span>
    <span class="profile-photo-badge" aria-hidden="true">2 photos</span>
    </a>'''

def render_album():
    return f'''<dialog class="photo-album" aria-labelledby="photo-album-title">
    <header class="photo-album-head"><h2 id="photo-album-title">Photo album</h2>
    <button type="button" class="pill" data-photo-close autofocus>Close</button></header>
    <figure data-photo-slide>
      <img src="{WATERFRONT}" loading="lazy" width="1100" height="1100" alt="Vedant standing by the Mumbai waterfront">
      <figcaption>Mumbai waterfront</figcaption>
    </figure>
    <figure data-photo-slide hidden>
      <img src="{ETHGLOBAL}" loading="lazy" width="1200" height="800" alt="Vedant holding a laptop showing NIVASA at ETHGlobal Mumbai">
      <figcaption>Demoing NIVASA at ETHGlobal Mumbai</figcaption>
    </figure>
    <div class="photo-album-controls" aria-label="Album controls">
      <button type="button" class="pill" data-photo-step="-1" aria-label="Previous photo">←</button>
      <p data-photo-count aria-live="polite">1 of 2</p>
      <button type="button" class="pill" data-photo-step="1" aria-label="Next photo">→</button>
    </div></dialog>'''
