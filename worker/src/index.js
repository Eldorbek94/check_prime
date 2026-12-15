import page from '../../site/index.html';

// Saytdagi ariza formasini Telegram botga yuboradi.
// Kerakli sozlamalar: BOT_TOKEN (secret), CHAT_ID (arizalar keladigan chat).

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json' } });

const clip = (v, n) => String(v ?? '').trim().slice(0, n);

async function lead(request, env) {
  if (request.method !== 'POST') return json({ ok: false, error: 'method' }, 405);
  if (!env.BOT_TOKEN || !env.CHAT_ID) return json({ ok: false, error: 'not_configured' }, 503);

  let d;
  try { d = await request.json(); } catch { return json({ ok: false, error: 'bad_json' }, 400); }

  // Bot to'ldiradigan yashirin maydon — spam bo'lsa jim qabul qilamiz.
  if (clip(d.website, 200)) return json({ ok: true });

  const name = clip(d.name, 100);
  const phone = clip(d.phone, 40);
  const service = clip(d.service, 120);
  const comment = clip(d.comment, 1500);
  if (!name || phone.replace(/\D/g, '').length < 7) return json({ ok: false, error: 'invalid' }, 400);

  const time = new Date().toLocaleString('uz-UZ', { timeZone: 'Asia/Tashkent' });
  const text = [
    '🆕 Saytdan yangi ariza',
    '',
    `👤 Ism: ${name}`,
    `📞 Telefon: ${phone}`,
    `🛠 Xizmat: ${service || '-'}`,
    comment ? `💬 Izoh: ${comment}` : '',
    '',
    `🕒 ${time}`,
  ].filter((l, i, a) => l !== '' || a[i - 1] !== '').join('\n');

  const r = await fetch(`https://api.telegram.org/bot${env.BOT_TOKEN}/sendMessage`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ chat_id: env.CHAT_ID, text, disable_web_page_preview: true }),
  });
  if (!r.ok) {
    console.log('telegram error', r.status, await r.text());
    return json({ ok: false, error: 'telegram' }, 502);
  }
  return json({ ok: true });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/lead') return lead(request, env);
    if (url.pathname === '/' || url.pathname === '/index.html')
      return new Response(page, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'public, max-age=300' } });
    return new Response('Topilmadi', { status: 404 });
  },
};
