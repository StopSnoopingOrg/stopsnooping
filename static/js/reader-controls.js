// Stop Snooping - Progressive Enhancement Controller (Theme, Tiers, Technical Depth & Sortable Tables)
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

  // ==========================================
  // 3. SORTABLE TABLES ENGINE (Tools page only, whitelisted columns)
  // ==========================================
  const isToolsPage = window.location.pathname.includes('/tools') ||
    document.title.toLowerCase().includes('tools') ||
    document.querySelector('main h1')?.textContent.toLowerCase().includes('tools');

  if (isToolsPage) {
    const tables = document.querySelectorAll('main table');

    function parseTier(str) {
      const match = str.match(/T?(\d)/i);
      return match ? parseInt(match[1], 10) : 0;
    }

    function parseRecommended(str) {
      const clean = str.toLowerCase();
      return (clean.includes('yes') || clean.includes('preferred') || clean.includes('✓')) ? 1 : 0;
    }

    function getCellValue(row, colIndex) {
      const cell = row.children[colIndex];
      return cell ? cell.textContent.trim() : '';
    }

    tables.forEach((table) => {
      const thead = table.querySelector('thead');
      const tbody = table.querySelector('tbody');
      if (!thead || !tbody) return;

      const headerRow = thead.querySelector('tr');
      if (!headerRow) return;

      const headers = Array.from(headerRow.querySelectorAll('th'));
      if (headers.length < 2) return;

      // Identify column indices for Provider, Tier, Recommended
      let providerColIdx = -1;
      let tierColIdx = -1;
      let recColIdx = -1;

      headers.forEach((th, idx) => {
        const txt = th.textContent.trim().toLowerCase();
        if (txt === 'provider' || txt.startsWith('provider')) providerColIdx = idx;
        if (txt === 'tier' || txt.startsWith('tier')) tierColIdx = idx;
        if (txt === 'recommended' || txt.startsWith('recommended')) recColIdx = idx;
      });

      // Whitelisted columns to make sortable
      const sortableColIndices = [providerColIdx, tierColIdx, recColIdx].filter((idx) => idx !== -1);
      if (sortableColIndices.length === 0) return;

      function updateSortIcons(activeColIdx, ascending) {
        sortableColIndices.forEach((colIdx) => {
          const th = headers[colIdx];
          if (!th) return;
          const icon = th.querySelector('.sort-icon');
          if (colIdx === activeColIdx) {
            th.setAttribute('aria-sort', ascending ? 'ascending' : 'descending');
            if (icon) icon.innerHTML = ascending ? '&#x25b4;' : '&#x25be;';
          } else {
            th.setAttribute('aria-sort', 'none');
            if (icon) icon.innerHTML = '&#x25b4;&#x25be;';
          }
        });
      }

      function sortTableRows(colIdx, ascending, isDefaultInit = false) {
        const rows = Array.from(tbody.querySelectorAll('tr'));
        if (rows.length === 0) return;

        rows.sort((a, b) => {
          if (isDefaultInit && tierColIdx !== -1 && recColIdx !== -1) {
            // Default Sort: Tier Descending -> Recommended Descending -> Provider Ascending
            const tierA = parseTier(getCellValue(a, tierColIdx));
            const tierB = parseTier(getCellValue(b, tierColIdx));
            if (tierB !== tierA) return tierB - tierA; // T4 > T3 > T2 > T1

            const recA = parseRecommended(getCellValue(a, recColIdx));
            const recB = parseRecommended(getCellValue(b, recColIdx));
            if (recB !== recA) return recB - recA; // Yes > —

            if (providerColIdx !== -1) {
              const nameA = getCellValue(a, providerColIdx);
              const nameB = getCellValue(b, providerColIdx);
              return nameA.localeCompare(nameB, undefined, { numeric: true, sensitivity: 'base' });
            }
            return 0;
          }

          const valA = getCellValue(a, colIdx);
          const valB = getCellValue(b, colIdx);

          if (colIdx === tierColIdx) {
            const numA = parseTier(valA);
            const numB = parseTier(valB);
            if (numA !== numB) {
              return ascending ? numA - numB : numB - numA;
            }
            // Secondary sort by Recommended (descending)
            if (recColIdx !== -1) {
              const rA = parseRecommended(getCellValue(a, recColIdx));
              const rB = parseRecommended(getCellValue(b, recColIdx));
              if (rB !== rA) return rB - rA;
            }
            // Tertiary sort by Provider (ascending)
            if (providerColIdx !== -1) {
              return getCellValue(a, providerColIdx).localeCompare(getCellValue(b, providerColIdx), undefined, { numeric: true, sensitivity: 'base' });
            }
          } else if (colIdx === recColIdx) {
            const numA = parseRecommended(valA);
            const numB = parseRecommended(valB);
            if (numA !== numB) {
              return ascending ? numA - numB : numB - numA;
            }
            // Secondary sort by Tier (descending)
            if (tierColIdx !== -1) {
              const tA = parseTier(getCellValue(a, tierColIdx));
              const tB = parseTier(getCellValue(b, tierColIdx));
              if (tB !== tA) return tB - tA;
            }
            // Tertiary sort by Provider (ascending)
            if (providerColIdx !== -1) {
              return getCellValue(a, providerColIdx).localeCompare(getCellValue(b, providerColIdx), undefined, { numeric: true, sensitivity: 'base' });
            }
          } else if (colIdx === providerColIdx) {
            const cmp = valA.localeCompare(valB, undefined, { numeric: true, sensitivity: 'base' });
            if (cmp !== 0) {
              return ascending ? cmp : -cmp;
            }
            // Secondary sort by Tier (descending)
            if (tierColIdx !== -1) {
              const tA = parseTier(getCellValue(a, tierColIdx));
              const tB = parseTier(getCellValue(b, tierColIdx));
              if (tB !== tA) return tB - tA;
            }
          }
          return 0;
        });

        // Re-append rows in sorted order
        rows.forEach((row) => tbody.appendChild(row));

        // Update header indicators
        updateSortIcons(colIdx, ascending);
      }

      // Attach click listeners to whitelisted sortable headers only
      sortableColIndices.forEach((colIdx) => {
        const th = headers[colIdx];
        if (!th) return;

        th.classList.add('sortable-header');
        th.setAttribute('aria-sort', 'none');

        let icon = th.querySelector('.sort-icon');
        if (!icon) {
          icon = document.createElement('span');
          icon.className = 'sort-icon';
          icon.setAttribute('aria-hidden', 'true');
          icon.innerHTML = '&#x25b4;&#x25be;';
          th.appendChild(icon);
        }

        th.addEventListener('click', () => {
          const currentSort = th.getAttribute('aria-sort');
          let nextAscending;
          if (currentSort === 'none') {
            nextAscending = (colIdx === providerColIdx);
          } else {
            nextAscending = (currentSort !== 'ascending');
          }
          sortTableRows(colIdx, nextAscending, false);
        });
      });

      // Default sort on load: Tier descending
      if (tierColIdx !== -1 && recColIdx !== -1) {
        sortTableRows(tierColIdx, false, true);
      }
    });
  }
});
