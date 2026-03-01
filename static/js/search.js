document.addEventListener('DOMContentLoaded', function () {
  // Search suggestions
  const input = document.getElementById('search-input');
  if (input) {
    const suggestionsBox = document.createElement('div');
    suggestionsBox.className = 'search-suggestions';
    suggestionsBox.style.position = 'absolute';
    suggestionsBox.style.zIndex = 60;
    suggestionsBox.style.background = '#fff';
    suggestionsBox.style.color = '#111';
    suggestionsBox.style.border = '1px solid #ddd';
    suggestionsBox.style.borderRadius = '6px';
    suggestionsBox.style.minWidth = '240px';
    suggestionsBox.style.display = 'none';
    suggestionsBox.style.maxHeight = '300px';
    suggestionsBox.style.overflow = 'auto';

    input.parentElement.style.position = 'relative';
    input.parentElement.appendChild(suggestionsBox);

    let timer = null;
    input.addEventListener('input', function () {
      const q = input.value.trim();
      if (timer) clearTimeout(timer);
      if (!q) { suggestionsBox.style.display = 'none'; return; }
      timer = setTimeout(() => {
        fetch(`/api/suggestions/?q=${encodeURIComponent(q)}`)
          .then(r => r.json())
          .then(data => {
            suggestionsBox.innerHTML = '';
            if (!data.suggestions || data.suggestions.length === 0) {
              suggestionsBox.style.display = 'none';
              return;
            }
            data.suggestions.forEach(s => {
              const item = document.createElement('div');
              item.style.padding = '8px 12px';
              item.style.cursor = 'pointer';
              item.textContent = s.title;
              item.addEventListener('click', function () {
                // set value and submit search
                input.value = s.title;
                const form = input.closest('form');
                if (form) form.submit();
              });
              suggestionsBox.appendChild(item);
            });
            suggestionsBox.style.display = 'block';
          }).catch(() => { suggestionsBox.style.display = 'none'; });
      }, 220);
    });

    document.addEventListener('click', function (e) {
      if (!suggestionsBox.contains(e.target) && e.target !== input) suggestionsBox.style.display = 'none';
    });
  }

  // Categories dropdown
  const catBtn = document.getElementById('categories-btn');
  const catBox = document.getElementById('categories-dropdown');
  if (catBtn && catBox) {
    let open = false;
    const toggle = async () => {
      open = !open;
      if (open) {
        catBox.classList.add('open');
        catBox.setAttribute('aria-hidden', 'false');
        // position dropdown next to the button and expand to the right across third-header
        const third = document.querySelector('.third-header');
        const btnRect = catBtn.getBoundingClientRect();
        const thirdRect = third.getBoundingClientRect();
        // place dropdown vertically aligned with third-header and left at button's right edge
        const left = btnRect.right + 8; // small gap from button
        const maxRight = thirdRect.right - 8; // keep within third-header
        const width = Math.max(200, Math.min(maxRight - left, thirdRect.width - (btnRect.left - thirdRect.left) - 16));
        catBox.style.top = `${thirdRect.top + window.scrollY}px`;
        catBox.style.left = `${left + window.scrollX}px`;
        catBox.style.width = `${width}px`;
        catBox.style.height = `${thirdRect.height}px`;
        // load categories if empty — create inline links that slide out to the right
        if (!catBox.dataset.loaded) {
          try {
            const res = await fetch('/api/categories/');
            const data = await res.json();
            const wrapper = document.createElement('div');
            wrapper.className = 'categories-links';
            data.categories.forEach(c => {
              const a = document.createElement('a');
              a.href = `/category/${c.id}/`;
              a.textContent = c.name;
              wrapper.appendChild(a);
            });
            catBox.appendChild(wrapper);

            // Measure actual needed width after rendering links and set width accordingly
            // add a slight padding allowance
            const needed = wrapper.scrollWidth + 16;
            const maxRight = thirdRect.right - 8;
            let finalLeft = left;
            if (finalLeft + needed > maxRight) {
              finalLeft = Math.max(thirdRect.left + 8, maxRight - needed);
            }
            catBox.style.width = needed + 'px';
            catBox.style.left = `${finalLeft + window.scrollX}px`;

            catBox.dataset.loaded = '1';
          } catch (e) {
            catBox.textContent = 'Unable to load categories';
          }
        }
      } else {
        catBox.classList.remove('open');
        catBox.setAttribute('aria-hidden', 'true');
      }
    };
    catBtn.addEventListener('click', (e) => { e.stopPropagation(); toggle(); });
    document.addEventListener('click', () => { if (open) toggle(); });
    window.addEventListener('resize', () => {
      if (!catBox.classList.contains('open')) return;
      const thirdRect = document.querySelector('.third-header').getBoundingClientRect();
      const btnRect = catBtn.getBoundingClientRect();
      const left = btnRect.right + 8;
      const maxRight = thirdRect.right - 8;
      // If links wrapper exists, measure its width; otherwise fallback to a minimum
      const wrapper = catBox.querySelector('.categories-links');
      let needed;
      if (wrapper) {
        needed = wrapper.scrollWidth + 16;
      } else {
        needed = Math.max(200, Math.min(maxRight - left, thirdRect.width - (btnRect.left - thirdRect.left) - 16));
      }
      let finalLeft = left;
      if (finalLeft + needed > maxRight) {
        finalLeft = Math.max(thirdRect.left + 8, maxRight - needed);
      }
      catBox.style.top = `${thirdRect.top + window.scrollY}px`;
      catBox.style.left = `${finalLeft + window.scrollX}px`;
      catBox.style.width = `${needed}px`;
      catBox.style.height = `${thirdRect.height}px`;
    });
  }
});
