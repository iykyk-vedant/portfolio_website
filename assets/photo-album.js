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
      show(0);
      album.showModal();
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
  album.addEventListener('close', () => opener?.focus());
}
