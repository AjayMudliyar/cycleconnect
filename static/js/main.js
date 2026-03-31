// ── Custom Cursor ──────────────────────────────────────────
const cursor = document.getElementById('cursor');

document.addEventListener('mousemove', e => {
  cursor.style.left = e.clientX + 'px';
  cursor.style.top  = e.clientY + 'px';
});

document.querySelectorAll('a, button').forEach(el => {
  el.addEventListener('mouseenter', () => cursor.classList.add('expand'));
  el.addEventListener('mouseleave', () => cursor.classList.remove('expand'));
});

// ── Scroll Reveal ───────────────────────────────────────────
const revealObserver = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
    }
  });
}, { threshold: 0.12 });

document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));

// ── Staggered Reveal for Grid Items ────────────────────────
document.querySelectorAll(
  '.rides-grid .ride-card, .profiles .profile-card, .feature-list .feature-item, .steps .step'
).forEach((el, i) => {
  el.style.transitionDelay = (i * 0.08) + 's';
});
