import test from 'node:test';
import assert from 'node:assert/strict';
import { parseCalendar } from '../api/github-contributions.mjs';

const DAY = 86400000;
function fixture(omitTooltip = false) {
  return Array.from({ length: 366 }, (_, i) => {
    const date = new Date(Date.UTC(2025, 11, 18) + DAY * i).toISOString().slice(0, 10);
    const id = 'contribution-day-component-0-' + i;
    return '<td data-level="' + (i === 0 ? 2 : 0) + '" id="' + id + '" data-date="' + date + '"></td>' +
      (omitTooltip && i === 1 ? '' : '<tool-tip for="' + id + '">' +
        (i === 0 ? '12 contributions' : 'No contributions') + ' on December 18th.</tool-tip>');
  }).reverse().join('');
}
test('returns real counts, levels and dates sorted ascending', () => {
  const days = parseCalendar(fixture());
  assert.equal(days.length, 366);
  assert.deepEqual(days[0], { date: '2025-12-18', level: 2, count: 12 });
  assert.deepEqual(days[1], { date: '2025-12-19', level: 0, count: 0 });
});
test('rejects incomplete or unrelated markup instead of fabricating activity', () => {
  assert.throws(() => parseCalendar(fixture(true)));
  assert.throws(() => parseCalendar('<h1>Sign in to GitHub</h1>'));
});
