const album = document.querySelector('.photo-album');
if (album) {
  const slides = Array.from(album.querySelectorAll('[data-photo-slide]'));
  const count = album.querySelector('[data-photo-count]');
  let index = 0;
  let opener;
  function show(next) {
    index = (next + slides.length) % slides.length;
    slides.forEach((slide, i) => { slide.hidden = i !== index; });
    count.textContent = (index + 1) + ' of ' + slides.length;
  }
  document.querySelectorAll('[data-photo-open]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || typeof album.showModal !== 'function') return;
      event.preventDefault();
      opener = link;
      show(Number(link.closest("[data-profile-slideshow]")?.dataset.activePhoto) || 0);
      album.showModal();
      syncSlideshow();
    });
  });
  album.querySelector('[data-photo-close]').addEventListener('click', () => album.close());
  album.querySelectorAll('[data-photo-step]').forEach(button => {
    button.addEventListener('click', () => show(index + Number(button.dataset.photoStep)));
  });
  album.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      show(index + (event.key === 'ArrowRight' ? 1 : -1));
    }
  });
  album.addEventListener('close', () => {
    opener?.focus();
    syncSlideshow();
  });

  const slideshow = document.querySelector('[data-profile-slideshow]');
  const toggle = slideshow.querySelector('[data-profile-toggle]');
  const icon = toggle.querySelector('[data-profile-icon]');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let isPlaying = !reducedMotion.matches;
  let timer;

  function syncSlideshow() {
    clearTimeout(timer);
    const label = isPlaying ? 'Pause profile slideshow' : 'Play profile slideshow';
    toggle.setAttribute('aria-label', label);
    toggle.title = label;
    icon.textContent = isPlaying ? '❚❚' : '▶';
    if (!isPlaying || document.hidden || album.open) return;
    timer = setTimeout(() => {
      slideshow.dataset.activePhoto = slideshow.dataset.activePhoto === '0' ? '1' : '0';
      syncSlideshow();
    }, 7000);
  }

  toggle.hidden = false;
  toggle.addEventListener('click', () => {
    isPlaying = !isPlaying;
    syncSlideshow();
  });
  reducedMotion.addEventListener('change', event => {
    isPlaying = !event.matches;
    syncSlideshow();
  });
  document.addEventListener('visibilitychange', syncSlideshow);
  syncSlideshow();
}
