document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile Nav Drawer
  const toggleBtn = document.getElementById('mobile-menu-toggle');
  const navLinks = document.getElementById('primary-nav-links');
  if (toggleBtn && navLinks) {
    toggleBtn.addEventListener('click', () => {
      const open = navLinks.classList.toggle('open');
      toggleBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // 2. Live Website-Wide Autocomplete Search
  document.querySelectorAll('[data-live-search]').forEach((input) => {
    const wrap = input.closest('.search-box-wrap');
    const box = wrap ? wrap.querySelector('.search-suggestions') : null;
    if (!box) return;
    let timer = null;

    input.addEventListener('input', () => {
      const q = input.value.trim();
      clearTimeout(timer);
      if (q.length < 2) {
        box.classList.remove('open');
        box.innerHTML = '';
        return;
      }
      timer = setTimeout(async () => {
        try {
          const res = await fetch(`/api/search?q=${encodeURIComponent(q)}`);
          const data = await res.json();
          if (!data.items || data.items.length === 0) {
            box.innerHTML = `<div class="search-sug-item"><span>No instant match for "${escapeHtml(q)}" — press Enter for full search</span></div>`;
          } else {
            box.innerHTML = data.items
              .map(
                (item) =>
                  `<a class="search-sug-item" href="${item.url}">
                    <span>${escapeHtml(item.title)}</span>
                    <span class="search-sug-badge">${escapeHtml(item.type)}</span>
                  </a>`
              )
              .join('');
          }
          box.classList.add('open');
        } catch (err) {
          console.error(err);
        }
      }, 220);
    });

    document.addEventListener('click', (e) => {
      if (wrap && !wrap.contains(e.target)) {
        box.classList.remove('open');
      }
    });
  });

  // 3. Save for Later / Bookmark Toggle
  document.querySelectorAll('[data-bookmark-btn]').forEach((btn) => {
    if (!btn.classList.contains('btn-saved')) {
      btn.dataset.unsavedLabel = btn.textContent.trim();
    }
    btn.addEventListener('click', async () => {
      const itemType = btn.dataset.itemType;
      const itemId = btn.dataset.itemId;
      try {
        const res = await fetch('/api/bookmark', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ item_type: itemType, item_id: itemId }),
        });
        if (res.status === 401) {
          const info = await res.json();
          window.location.href = info.login_url || '/login';
          return;
        }
        const data = await res.json();
        if (data.ok) {
          btn.classList.toggle('btn-saved', data.saved);
          btn.textContent = data.saved ? '★ Saved' : (btn.dataset.unsavedLabel || '☆ Save');
        }
      } catch (err) {
        console.error('Bookmark error:', err);
      }
    });
  });

  // 4. Interactive Client Filter for After 10th / Tabs if present
  document.querySelectorAll('[data-tab-target]').forEach((tabBtn) => {
    tabBtn.addEventListener('click', () => {
      const group = tabBtn.closest('[data-tabs-group]');
      if (!group) return;
      group.querySelectorAll('[data-tab-target]').forEach((b) => b.classList.remove('active'));
      tabBtn.classList.add('active');
      const target = tabBtn.dataset.tabTarget;
      group.querySelectorAll('[data-tab-panel]').forEach((panel) => {
        panel.style.display = panel.dataset.tabPanel === target ? 'block' : 'none';
      });
    });
  });
});

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}
