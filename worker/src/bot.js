// @vebsaytyaratishbot: mijoz yozgan har bir xabar egaga (CHAT_ID) yuboriladi.
// Ega shu xabarga "Reply" qilib yozsa, javob mijozga ketadi.

const SITE = 'https://vebsayt.dev';
const INSTA = 'https://www.instagram.com/veb_raqamlash';

export const botToken = (env) => env.VS_BOT_TOKEN || env.BOT_TOKEN;

export async function tg(token, method, body) {
  const r = await fetch(`https://api.telegram.org/bot${token}/${method}`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify(body),
  });
  const j = await r.json().catch(() => ({}));
  if (!j.ok) console.log('tg', method, r.status, JSON.stringify(j).slice(0, 300));
  return j;
}

async function hookSecret(token) {
  const h = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('vs-hook:' + token));
  return [...new Uint8Array(h)].slice(0, 16).map((b) => b.toString(16).padStart(2, '0')).join('');
}

const WELCOME = `Assalomu alaykum! 👋
Biz veb-saytlar, mobil ilovalar, Telegram botlar va AI yordamchilar yaratamiz.

🔥 Chegirmada:
• Landing page — 1 000 000 so'm (1 500 000 o'rniga), 1–3 kunda tayyor
• 10 sahifalik sayt — 2 000 000 so'm (−50%)
• Zavod/korxonani raqamlashtirish — $500 dan
• Telegram botlar — 300 000 so'mdan (ishlashi bepul, oylik to'lov yo'q)

✍️ Savolingiz yoki buyurtmangizni shu yerga yozing — tez orada javob beramiz.
📞 +998 99 001 45 07
📸 Instagram: @veb_raqamlash`;

const WELCOME_RU = `Здравствуйте! 👋
Мы создаём сайты, мобильные приложения, Telegram-ботов и AI-помощников.

🔥 Со скидкой:
• Лендинг — 1 000 000 сум (вместо 1 500 000), готов за 1–3 дня
• Сайт на 10 страниц — 2 000 000 сум (−50%)
• Цифровизация завода/предприятия — от $500
• Telegram-боты — от 300 000 сум (работают бесплатно, без абонентской платы)

✍️ Напишите ваш вопрос или заказ сюда — скоро ответим.
📞 +998 99 001 45 07
📸 Instagram: @veb_raqamlash`;

const KB_RU = { inline_keyboard: [[{ text: '🌐 Открыть сайт', url: SITE + '/ru' }, { text: '💰 Цены', url: SITE + '/ru#narxlar' }], [{ text: '📸 Instagram', url: INSTA }, { text: "🇺🇿 O'zbekcha", callback_data: 'lang:uz' }]] };


const KB = { inline_keyboard: [[{ text: '🌐 Saytni ochish', url: SITE }, { text: '💰 Narxlar', url: SITE + '/#narxlar' }], [{ text: '📸 Instagram', url: INSTA }, { text: '🇷🇺 На русском', callback_data: 'lang:ru' }]] };

function who(u) {
  const name = [u.first_name, u.last_name].filter(Boolean).join(' ') || 'Nomsiz';
  return `👤 ${name}${u.username ? ' (@' + u.username + ')' : ''}\n🆔 ${u.id}`;
}

export async function setup(request, env) {
  const token = botToken(env);
  if (!token) return new Response('BOT_TOKEN sozlanmagan', { status: 503 });
  const url = new URL(request.url);
  const res = await tg(token, 'setWebhook', {
    url: `${url.origin}/tg`,
    secret_token: await hookSecret(token),
    allowed_updates: ['message', 'callback_query'],
    drop_pending_updates: false,
  });
  await tg(token, 'setMyCommands', { commands: [{ command: 'start', description: 'Boshlash' }] });
  return new Response(res.ok ? 'Bot ulandi ✅' : 'Xato: ' + (res.description || ''), {
    status: res.ok ? 200 : 500,
    headers: { 'content-type': 'text/plain; charset=utf-8' },
  });
}

export async function webhook(request, env, ctx) {
  const token = botToken(env);
  if (!token || request.method !== 'POST') return new Response('no', { status: 404 });
  if (request.headers.get('x-telegram-bot-api-secret-token') !== (await hookSecret(token)))
    return new Response('forbidden', { status: 403 });
  const upd = await request.json().catch(() => null);
  if (upd?.message) ctx.waitUntil(handle(upd.message, env, token).catch((e) => console.log('handle', e)));
  if (upd?.callback_query) ctx.waitUntil(onButton(upd.callback_query, token).catch((e) => console.log('button', e)));
  return new Response('ok');
}

// Tilni almashtirish tugmasi: salomlashuv xabarini o'sha joyida boshqa tilga o'giradi.
async function onButton(q, token) {
  const ru = q.data === 'lang:ru';
  await tg(token, 'answerCallbackQuery', { callback_query_id: q.id });
  if (!q.message || !['lang:ru', 'lang:uz'].includes(q.data)) return;
  return tg(token, 'editMessageText', { chat_id: q.message.chat.id, message_id: q.message.message_id, text: ru ? WELCOME_RU : WELCOME, reply_markup: ru ? KB_RU : KB });
}

async function handle(m, env, token) {
  if (m.chat?.type !== 'private' || !m.from) return;
  const owner = String(env.CHAT_ID);
  const isOwner = String(m.chat.id) === owner;

  if (isOwner) {
    const src = m.reply_to_message;
    const ref = src && (src.text || src.caption || '').match(/🆔 (\d+)/);
    if (!ref) {
      if (m.text === '/start') return tg(token, 'sendMessage', { chat_id: owner, text: 'Siz botning egasisiz ✅\nMijozlar xabarlari shu yerga keladi. Javob berish uchun xabarga "Reply" qilib yozing.' });
      return tg(token, 'sendMessage', { chat_id: owner, text: 'Mijozga javob berish uchun uning xabariga "Reply" qilib yozing.' });
    }
    const r = await tg(token, 'copyMessage', { chat_id: ref[1], from_chat_id: owner, message_id: m.message_id });
    return tg(token, 'sendMessage', { chat_id: owner, text: r.ok ? '✅ Javob yuborildi' : '❌ Yuborilmadi: ' + (r.description || ''), reply_to_message_id: m.message_id });
  }

  if (m.text && m.text.startsWith('/start')) {
    await tg(token, 'sendMessage', { chat_id: m.chat.id, text: WELCOME, reply_markup: KB });
    return tg(token, 'sendMessage', { chat_id: owner, text: `🔔 Botga yangi mijoz kirdi\n\n${who(m.from)}` });
  }

  const head = `💬 Botdan yangi xabar\n\n${who(m.from)}`;
  const contact = m.contact ? `\n📞 ${m.contact.phone_number}` : '';
  if (m.text) {
    await tg(token, 'sendMessage', { chat_id: owner, text: `${head}${contact}\n\n${m.text}`.slice(0, 4096) });
  } else if (m.contact) {
    await tg(token, 'sendMessage', { chat_id: owner, text: head + contact });
  } else {
    const cap = `${head}${m.caption ? '\n\n' + m.caption : ''}`.slice(0, 1024);
    const r = await tg(token, 'copyMessage', { chat_id: owner, from_chat_id: m.chat.id, message_id: m.message_id, caption: cap });
    if (!r.ok) {
      // Stiker, ovozli xabar kabi izohsiz turlar: avval sarlavha, keyin xabarning o'zi.
      await tg(token, 'sendMessage', { chat_id: owner, text: head });
      await tg(token, 'forwardMessage', { chat_id: owner, from_chat_id: m.chat.id, message_id: m.message_id });
    }
  }
  await tg(token, 'sendMessage', { chat_id: m.chat.id, text: '✅ Xabaringiz qabul qilindi! Tez orada javob beramiz.\n✅ Сообщение получено! Скоро ответим.' });
}
