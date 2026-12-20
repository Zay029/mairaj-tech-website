
'use strict';

// ==========================================
// 1. MOBILE NAVIGATION
// ==========================================
const menuButton = document.querySelector('.menu-toggle');
const nav = document.querySelector('.main-nav');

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
// 3. DYNAMIC COPYRIGHT YEAR
// ==========================================
const yearElement = document.getElementById('year');

if (yearElement) {
  yearElement.textContent = new Date().getFullYear();
}

// ==========================================
// 4. HOME, LOGO AND SMOOTH NAVIGATION
// ==========================================
document.querySelectorAll('a[href]').forEach(link => {
  link.addEventListener('click', event => {
    const href = link.getAttribute('href');

    if (!href) return;

    // Home, logo and Back to Top navigation
    const isHomeLink = [
      '#top',
      'index.html#top',
      '/#top'
    ].includes(href);

    if (isHomeLink) {
      event.preventDefault();

      window.scrollTo({
        top: 0,
        left: 0,
        behavior: 'smooth'
      });

      // Close mobile menu
      if (nav) nav.classList.remove('open');

      if (menuButton) {
        menuButton.setAttribute('aria-expanded', 'false');
      }

      // Update URL without reloading
      if (window.location.hash !== '#top') {
        history.replaceState(null, '', '#top');
      }

      return;
    }

    // Smooth scrolling for other page sections
    if (href.startsWith('#') && href.length > 1) {
      const target = document.getElementById(href.slice(1));

      if (target) {
        event.preventDefault();

        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });

        // Close mobile navigation after selection
        if (nav) nav.classList.remove('open');

        if (menuButton) {
          menuButton.setAttribute('aria-expanded', 'false');
        }
      }
    }
  });
});

// ==========================================
// 5. PRELOADER
// ==========================================
(function () {
  const loader = document.getElementById('preloader');

  if (!loader) return;

  const started = performance.now();

  const removeLoader = () => {
    if (!loader.isConnected) return;

    loader.classList.add('is-done');

    setTimeout(() => {
      if (loader.isConnected) loader.remove();
    }, 900);
  };

  const finish = () => {
    const remaining = Math.max(
      0,
      2300 - (performance.now() - started)
    );

    setTimeout(removeLoader, remaining);
  };

  if (document.readyState === 'complete') {
    finish();
  } else {
    window.addEventListener('load', finish, { once: true });
  }

  // Safety timeout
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
