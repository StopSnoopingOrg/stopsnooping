// Stop Snooping - Progressive Enhancement Controller (Theme, Tiers & Technical Depth)
document.addEventListener('DOMContentLoaded', () => {
  // ==========================================
  // 1. THEME TOGGLE ENGINE
  // ==========================================
  const themeToggleBtn = document.getElementById('theme-toggle');
  const themeIcon = document.getElementById('theme-icon');

  function getEffectiveTheme() {
    const savedTheme = localStorage.getItem('stop_snooping_theme');
    if (savedTheme === 'light' || savedTheme === 'dark') {
      return savedTheme;
    }
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }

  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    if (themeIcon) {
      themeIcon.textContent = theme === 'dark' ? '☀️' : '🌙';
    }
  }

  // Initialize theme icon
  applyTheme(getEffectiveTheme());

  if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', () => {
      const currentTheme = document.documentElement.getAttribute('data-theme') || getEffectiveTheme();
      const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
      localStorage.setItem('stop_snooping_theme', newTheme);
      applyTheme(newTheme);
    });
  }

  // Listen to system changes if user hasn't explicitly set a preference
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
    if (!localStorage.getItem('stop_snooping_theme')) {
      applyTheme(e.matches ? 'dark' : 'light');
    }
  });

  // ==========================================
  // 2. TIER FILTER & TECHNICAL CONTROLS
  // ==========================================
  const tierButtons = document.querySelectorAll('.tier-btn');
  const techCheckbox = document.getElementById('tech-checkbox');

  // Read URL Parameters and LocalStorage
  const urlParams = new URLSearchParams(window.location.search);
  const urlTier = urlParams.get('tier');
  const urlTech = urlParams.get('tech');

  const storedTier = localStorage.getItem('stop_snooping_tier');
  const storedTech = localStorage.getItem('stop_snooping_tech');

  // Determine initial Tier (URL > LocalStorage > 'all')
  const initialTier = (urlTier && ['1', '2', '3', '4', 'all'].includes(urlTier))
    ? urlTier
    : (storedTier || 'all');

  // Determine initial Technical state (URL > LocalStorage > false)
  const initialTech = urlTech !== null
    ? (urlTech === '1' || urlTech === 'true')
    : (storedTech === '1');

  // Apply Tier Filter
  function setTierFilter(tier) {
    if (tier === 'all') {
      document.body.removeAttribute('data-tier-filter');
    } else {
      document.body.setAttribute('data-tier-filter', tier);
    }

    tierButtons.forEach((btn) => {
      const btnTier = btn.getAttribute('data-tier');
      if (btnTier === tier) {
        btn.classList.add('active');
      } else {
        btn.classList.remove('active');
      }
    });

    localStorage.setItem('stop_snooping_tier', tier);

    // Sync URL without reload
    const currentUrl = new URL(window.location.href);
    if (tier === 'all') {
      currentUrl.searchParams.delete('tier');
    } else {
      currentUrl.searchParams.set('tier', tier);
    }
    window.history.replaceState({}, '', currentUrl.toString());
  }

  // Apply Technical Depth
  function setTechnicalMode(isTech) {
    if (isTech) {
      document.body.classList.add('show-technical');
    } else {
      document.body.classList.remove('show-technical');
    }

    if (techCheckbox) {
      techCheckbox.checked = isTech;
    }

    localStorage.setItem('stop_snooping_tech', isTech ? '1' : '0');

    // Sync URL
    const currentUrl = new URL(window.location.href);
    if (isTech) {
      currentUrl.searchParams.set('tech', '1');
    } else {
      currentUrl.searchParams.delete('tech');
    }
    window.history.replaceState({}, '', currentUrl.toString());
  }

  // Initialize Article State
  setTierFilter(initialTier);
  setTechnicalMode(initialTech);

  // Attach Event Listeners
  tierButtons.forEach((btn) => {
    btn.addEventListener('click', (e) => {
      const tier = e.currentTarget.getAttribute('data-tier');
      setTierFilter(tier);
    });
  });

  if (techCheckbox) {
    techCheckbox.addEventListener('change', (e) => {
      setTechnicalMode(e.target.checked);
    });
  }
});
