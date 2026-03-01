document.addEventListener('DOMContentLoaded', function () {
  const container = document.querySelector('.hot-news-grid');
  if (!container) return;
  const prev = document.querySelector('.hot-prev');
  const next = document.querySelector('.hot-next');

  const updateButtons = () => {
    if (!container) return;
    // rounding to avoid float issues
    const maxScroll = container.scrollWidth - container.clientWidth - 1;
    prev.disabled = container.scrollLeft <= 0;
    next.disabled = container.scrollLeft >= maxScroll;
  };

  const scrollByPage = (direction) => {
    if (!container) return;
    // scroll by container width (so two items move into view)
    const scrollAmount = Math.round(container.clientWidth * 0.9);
    const target = container.scrollLeft + (direction === 'next' ? scrollAmount : -scrollAmount);
    container.scrollTo({ left: target, behavior: 'smooth' });
  };

  prev.addEventListener('click', function () { scrollByPage('prev'); });
  next.addEventListener('click', function () { scrollByPage('next'); });

  // enable dragging with mouse/touch for convenience
  let isDown = false; let startX; let scrollLeft;
  container.addEventListener('mousedown', (e) => {
    isDown = true; container.classList.add('active'); startX = e.pageX - container.offsetLeft; scrollLeft = container.scrollLeft;
  });
  container.addEventListener('mouseleave', () => { isDown = false; container.classList.remove('active'); });
  container.addEventListener('mouseup', () => { isDown = false; container.classList.remove('active'); updateButtons(); });
  container.addEventListener('mousemove', (e) => {
    if (!isDown) return; e.preventDefault(); const x = e.pageX - container.offsetLeft; const walk = (x - startX) * 1.2; container.scrollLeft = scrollLeft - walk;
  });

  // touch
  container.addEventListener('touchstart', (e) => { startX = e.touches[0].pageX - container.offsetLeft; scrollLeft = container.scrollLeft; });
  container.addEventListener('touchmove', (e) => { const x = e.touches[0].pageX - container.offsetLeft; const walk = (x - startX) * 1.2; container.scrollLeft = scrollLeft - walk; });
  container.addEventListener('touchend', () => { updateButtons(); });

  container.addEventListener('scroll', updateButtons);
  // initial state
  updateButtons();

  // keyboard accessibility
  prev.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); scrollByPage('prev'); } });
  next.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); scrollByPage('next'); } });
});
