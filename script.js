
'use strict';

// ==========================================
// 1. MOBILE NAVIGATION
// ==========================================
const menuButton = document.querySelector('.menu-toggle');
const nav = document.querySelector('.main-nav');

function closeMenu() {
  if (nav) nav.classList.remove('open');

  if (menuButton) {
    menuButton.setAttribute('aria-expanded', 'false');
  }
}

if (menuButton && nav) {
  menuButton.addEventListener('click', () => {
    const opened = nav.classList.toggle('open');
    menuButton.setAttribute('aria-expanded', String(opened));
  });
}

// ==========================================
// 2. THEME TOGGLE
// ==========================================
const themeButton = document.querySelector('.theme-toggle');

if (themeButton) {
  themeButton.addEventListener('click', () => {
    document.body.classList.toggle('light');

    themeButton.textContent =
      document.body.classList.contains('light') ? '☾' : '☼';
  });
}

// ==========================================
// 3. COPYRIGHT YEAR
// ==========================================
const yearElement = document.getElementById('year');

if (yearElement) {
  yearElement.textContent = new Date().getFullYear();
}

// ==========================================
// 4. HOME AND INTERNAL NAVIGATION
// ==========================================
document.addEventListener('click', function (event) {
  const link = event.target.closest('a[href]');

  if (!link) return;

  const href = link.getAttribute('href');

  if (!href || href.startsWith('javascript:')) return;

  let destination;

  try {
    destination = new URL(href, window.location.href);
  } catch {
    return;
  }

  // Handle Home, header logo, footer logo and Back to Top
  const isTopLink =
    destination.hash === '#top' &&
    (
      destination.pathname === window.location.pathname ||
      (
        ['/','/index.html'].includes(destination.pathname) &&
        ['/','/index.html'].includes(window.location.pathname)
      )
    );

  if (isTopLink) {
    event.preventDefault();

    window.scrollTo({
      top: 0,
      left: 0,
      behavior: 'smooth'
    });

    closeMenu();

    if (window.location.hash !== '#top') {
      history.replaceState(null, '', '#top');
    }

    return;
  }

  // Handle other internal section links
  const isSamePage =
    destination.origin === window.location.origin &&
    destination.pathname === window.location.pathname;

  if (isSamePage && destination.hash) {
    const target = document.getElementById(
      decodeURIComponent(destination.hash.substring(1))
    );

    if (target) {
      event.preventDefault();

      target.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
      });

      closeMenu();
    }
  }
});

// ==========================================
// 5. PRELOADER
// ==========================================
(function () {
  const loader = document.getElementById('preloader');

  if (!loader) return;

  const started = performance.now();

  function removeLoader() {
    if (!loader.isConnected) return;

    loader.classList.add('is-done');

    setTimeout(() => {
      if (loader.isConnected) loader.remove();
    }, 900);
  }

  function finish() {
    const remaining = Math.max(
      0,
      2300 - (performance.now() - started)
    );

    setTimeout(removeLoader, remaining);
  }

  if (document.readyState === 'complete') {
    finish();
  } else {
    window.addEventListener('load', finish, { once: true });
  }

  setTimeout(removeLoader, 6000);
})();

// ==========================================
// 6. SOCIAL PROFILE LINKS
// ==========================================
const profiles = window.MAIRAJ_SOCIAL_LINKS || {};

document.querySelectorAll('[data-social]').forEach(link => {
  const url = profiles[link.dataset.social];

  if (url && /^https:\/\//i.test(url)) {
    link.href = url;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.classList.remove('unconfigured');
  } else {
    link.classList.add('unconfigured');
    link.title = 'Official profile link has not been added yet';
  }
});
