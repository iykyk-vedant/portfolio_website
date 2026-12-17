(() => {
  const section = document.querySelector('[data-github-activity]');
  if (!section) return;
  const status = section.querySelector('[data-github-status]');
  const chart = section.querySelector('[data-github-chart]');
  const grid = section.querySelector('[data-github-grid]');
  const dateFormat = new Intl.DateTimeFormat('en', { dateStyle: 'medium', timeZone: 'UTC' });
  const dayMs = 86400000;
  async function load() {
    try {
      const response = await fetch('/api/github-contributions', { signal: AbortSignal.timeout(8000) });
      if (!response.ok) throw new Error();
      const { days, total } = await response.json();
      if (!Array.isArray(days) || !Number.isSafeInteger(total) || days.length < 360 || days.length > 373) throw new Error();
      const start = Date.parse(days[0].date + 'T00:00:00Z');
      const firstSunday = start - new Date(start).getUTCDay() * dayMs;
      const fragment = document.createDocumentFragment();
      const month = document.createDocumentFragment();
      let previousMonth = new Date(start).getUTCMonth();
      let columns = 1;
      for (const value of days) {
        const date = Date.parse(value.date + 'T00:00:00Z');
        const col = 1 + Math.floor((date - firstSunday) / (7 * dayMs));
        const weekDay = 1 + new Date(date).getUTCDay();
        if (!Number.isFinite(date) || ![0, 1, 2, 3, 4].includes(value.level) || !Number.isSafeInteger(value.count)) throw new Error();
        const cell = document.createElement('i');
        cell.style.gridColumn = String(col);
        cell.style.gridRow = String(weekDay);
        cell.style.setProperty('--v', String(value.level));
        cell.title = value.count + (value.count === 1 ? ' contribution' : ' contributions') + ' on ' + dateFormat.format(date);
        fragment.append(cell);
        const currentMonth = new Date(date).getUTCMonth();
        if (currentMonth !== previousMonth || date === start) {
          const label = document.createElement('span');
          label.style.gridColumn = String(col);
          label.textContent = new Intl.DateTimeFormat('en', { month: 'short', timeZone: 'UTC' }).format(date);
          month.append(label);
          previousMonth = currentMonth;
        }
        columns = Math.max(columns, col);
      }
      chart.style.setProperty('--weeks', String(columns));
      grid.append(fragment);
      section.querySelector('[data-github-months]').append(month);
      status.textContent = total.toLocaleString('en') + ' contributions in the last year';
      grid.setAttribute('aria-label', 'GitHub contribution calendar from ' + dateFormat.format(start) + ' to ' + dateFormat.format(new Date(days.at(-1).date + 'T00:00:00Z')) + '.');
      chart.hidden = false;
    } catch {
      status.textContent = 'The activity chart is temporarily unavailable.';
    }
  }
  load();
})();
