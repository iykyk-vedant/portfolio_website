// GitHub's public profile calendar. No credentials, caller-supplied URLs, or HTML in the response.
const SOURCE = 'https://github.com/users/iykyk-vedant/contributions';
const DAY = 86400000;
const MAX_BYTES = 512000;

function attr(tag, name) {
  return tag.match(new RegExp('\\b' + name + '="([^"]*)"'))?.[1];
}

export function parseCalendar(html) {
  const counts = new Map();
  for (const m of html.matchAll(/(<tool-tip\b[^>]*>)([^<]*)<\/tool-tip>/gi)) {
    const id = attr(m[1], 'for');
    const label = m[2].trim().match(/^(No|[\d,]+)\s+contributions?\s+on\b/i);
    if (!id?.startsWith('contribution-day-component-') || !label) continue;
    counts.set(id, label[1].toLowerCase() === 'no' ? 0 : Number(label[1].replace(/,/g, '')));
  }
  const days = [];
  for (const [tag] of html.matchAll(/<td\b[^>]*\bdata-date="[^"]+"[^>]*>/gi)) {
    const date = attr(tag, 'data-date');
    const level = attr(tag, 'data-level');
    const count = counts.get(attr(tag, 'id'));
    if (!/^\d{4}-\d{2}-\d{2}$/.test(date ?? '') || !/^[0-4]$/.test(level ?? '') ||
        !Number.isSafeInteger(count) || count < 0) throw new Error('Invalid contribution row');
    days.push({ date, level: Number(level), count });
  }
  days.sort((a, b) => a.date.localeCompare(b.date));
  if (days.length < 360 || days.length > 373 ||
      days.some((day, i) => {
        const current = Date.parse(day.date + 'T00:00:00Z');
        return !Number.isFinite(current) || new Date(current).toISOString().slice(0, 10) !== day.date ||
          (i > 0 && current - Date.parse(days[i - 1].date + 'T00:00:00Z') !== DAY);
      })) throw new Error('Incomplete contribution calendar');
  return days;
}

export default async function handler(req, res) {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  if (req.method !== 'GET') {
    res.statusCode = 405;
    res.setHeader('Allow', 'GET');
    res.end(JSON.stringify({ error: 'Method not allowed' }));
    return;
  }
  try {
    const upstream = await fetch(SOURCE, {
      headers: { Accept: 'text/html', 'Accept-Language': 'en-US', 'User-Agent': 'VedantPortfolio/1.0' },
      redirect: 'error', signal: AbortSignal.timeout(4500)
    });
    if (!upstream.ok || !upstream.headers.get('content-type')?.includes('text/html') || !upstream.body) throw new Error('Source unavailable');
    const reader = upstream.body.getReader();
    const decoder = new TextDecoder();
    let size = 0;
    let html = '';
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      size += value.byteLength;
      if (size > MAX_BYTES) {
        await reader.cancel();
        throw new Error('Unexpected response size');
      }
      html += decoder.decode(value, { stream: true });
    }
    html += decoder.decode();
    const days = parseCalendar(html);
    const total = days.reduce((sum, day) => sum + day.count, 0);
    res.setHeader('Cache-Control', 'public, max-age=0, s-maxage=300, stale-while-revalidate=900');
    res.end(JSON.stringify({ days, total, fetchedAt: new Date().toISOString() }));
  } catch {
    res.statusCode = 503;
    res.setHeader('Cache-Control', 'no-store');
    res.end(JSON.stringify({ error: 'GitHub contribution data is temporarily unavailable' }));
  }
}
