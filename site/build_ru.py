# index.html (o'zbekcha) dan ru.html (ruscha) yasaydi.
# Ishga tushirish: python3 site/build_ru.py
# Matn o'zgarsa, shu ro'yxatdagi o'zbekcha qatorni ham yangilang — topilmasa skript xato beradi.
import pathlib

D = pathlib.Path(__file__).parent
s = (D / 'index.html').read_text()

T = [
 # head
 ('<html lang="uz">', '<html lang="ru">'),
 ('</style>', 'h1{font-size:clamp(28px,3.4vw,42px)}\n</style>'),
 ('<title>Veb-sayt yaratish xizmati</title>', '<title>Создание сайтов, ботов и приложений</title>'),
 ('<meta name="claude:search" content="Veb-sayt yaratish xizmati uchun bir sahifali reklama sayti:', '<meta name="claude:search" content="Русская версия. Veb-sayt yaratish xizmati uchun bir sahifali reklama sayti:'),
 ('<a class="lng" href="/ru" hreflang="ru">RU</a>', '<a class="lng" href="/" hreflang="uz">UZ</a>'),
 # nav
 ('<a href="#xizmatlar">Xizmatlar</a>', '<a href="#xizmatlar">Услуги</a>'),
 ('<a href="#narxlar">Narxlar</a>', '<a href="#narxlar">Цены</a>'),
 ('<a href="#mahsulotlar">Mahsulotlar</a>', '<a href="#mahsulotlar">Продукты</a>'),
 ('<a href="#ishlar">Ishlarimiz</a>', '<a href="#ishlar">Портфолио</a>'),
 ('<a href="#raqamlashtirish">Raqamlashtirish</a>', '<a href="#raqamlashtirish">Цифровизация</a>'),
 ('<a href="#aloqa">Aloqa</a>', '<a href="#aloqa">Контакты</a>'),
 ('Buyurtma berish', 'Заказать'),
 # hero
 ('Chegirma davom etmoqda — 50% gacha', 'Скидки до 50% — успейте'),
 ('<h1>Biznesingiz uchun <em>sayt, mobil ilova va AI yordamchi</em> — tez va arzon</h1>', '<h1><em>Сайт, мобильное приложение и AI-помощник</em> для вашего бизнеса — быстро и недорого</h1>'),
 ("Landing page 1 mln so'mdan — 1–3 kunda tayyor, 10 sahifalik korporativ sayt 2 mln so'm. Zavod va korxonalarni raqamlashtirish $500 dan boshlanadi. Telegram botlar 300 ming so'mdan — oylik to'lovsiz ishlaydi.",
  'Лендинг от 1 млн сум — готов за 1–3 дня, корпоративный сайт на 10 страниц — 2 млн сум. Цифровизация заводов и предприятий — от $500. Telegram-боты от 300 тыс. сум — работают без абонентской платы.'),
 ("Narxlarni ko'rish", 'Смотреть цены'),
 ('<a class="btn o" href="#ishlar">Ishlarimiz</a>', '<a class="btn o" href="#ishlar">Наши работы</a>'),
 ('<b>1 mln</b><span>Landing page</span>', '<b>1 млн</b><span>Лендинг</span>'),
 ('<b>2 mln</b><span>10 sahifali sayt</span>', '<b>2 млн</b><span>Сайт на 10 страниц</span>'),
 ('<b>$500</b><span>Raqamlashtirish</span>', '<b>$500</b><span>Цифровизация</span>'),
 ('<b>300 ming</b><span>Telegram bot</span>', '<b>300 тыс.</b><span>Telegram-бот</span>'),
 ('<s>sizning-biznesingiz.uz</s>', '<s>vash-biznes.uz</s>'),
 ('Sizning kompaniyangiz — internetda', 'Ваша компания — в интернете'),
 ('Yordamchi bot', 'Бот-помощник'),
 ('Assalomu alaykum! Sizga qanday yordam bera olaman?', 'Здравствуйте! Чем могу помочь?'),
 ('Narxlar qancha?', 'Сколько стоит?'),
 ("Landing page — 1 000 000 so'm (chegirmada) ✓", 'Лендинг — 1 000 000 сум (со скидкой) ✓'),
 ("<div class=\"ai\">Bot — 300 ming so'mdan</div>", '<div class="ai">Бот — от 300 тыс. сум</div>'),
 # marquee
 ('<span>Landing page</span><span>Korporativ saytlar</span><span>Mobil ilovalar</span>', '<span>Лендинги</span><span>Корпоративные сайты</span><span>Мобильные приложения</span>'),
 ("<span>Telegram botlar — 300 ming so'mdan</span><span>AI yordamchilar</span><span>Raqamlashtirish</span><span>SEO</span><span>Dizayn</span>",
  '<span>Telegram-боты — от 300 тыс. сум</span><span>AI-помощники</span><span>Цифровизация</span><span>SEO</span><span>Дизайн</span>'),
 # services
 ('<h2>Nimalar qilamiz</h2>', '<h2>Что мы делаем</h2>'),
 ("G'oyadan tortib ishga tushirishgacha — dizayn, dasturlash, hosting va qo'llab-quvvatlash bir joyda.", 'От идеи до запуска — дизайн, разработка, хостинг и поддержка в одном месте.'),
 ("['web','Landing page','Bitta sahifali sotuvchi sayt: reklama, aksiya yoki bitta mahsulot uchun.']", "['web','Лендинг','Продающий одностраничный сайт: для рекламы, акции или одного продукта.']"),
 ("['site','Korporativ sayt','10 sahifagacha: kompaniya, xizmatlar, katalog, blog, aloqa.']", "['site','Корпоративный сайт','До 10 страниц: о компании, услуги, каталог, блог, контакты.']"),
 ("['mob','Mobil ilovalar','Android va iOS uchun ilovalar: do\\'kon, yetkazib berish, xizmatlar.']", "['mob','Мобильные приложения','Приложения для Android и iOS: магазин, доставка, услуги.']"),
 ("['bot','Telegram botlar','Buyurtma, to\\'lov, so\\'rovnoma botlari — 300 ming so\\'mdan, ishlashi bepul.']", "['bot','Telegram-боты','Боты для заказов, оплаты и опросов — от 300 тыс. сум, работают бесплатно.']"),
 ("['ai','AI yordamchilar','Mijozlarga 24/7 javob beruvchi aqlli yordamchi sayt va Telegramda.']", "['ai','AI-помощники','Умный помощник на сайте и в Telegram отвечает клиентам 24/7.']"),
 ("['fac','Raqamlashtirish','Zavod va korxonalar uchun ombor, ishlab chiqarish va CRM tizimlari.']", "['fac','Цифровизация','Системы склада, производства и CRM для заводов и предприятий.']"),
 # sale strip + prices
 ('CHEGIRMA: Landing page <b>1 mln</b> · 10 sahifali sayt <b>−50%</b> · Raqamlashtirish <b>$500 dan</b>', 'СКИДКИ: Лендинг <b>1 млн</b> · Сайт на 10 страниц <b>−50%</b> · Цифровизация <b>от $500</b>'),
 ('<h2>Narxlar — hozir chegirmada</h2>', '<h2>Цены — сейчас со скидкой</h2>'),
 ("Narxlar aniq, yashirin to'lovlarsiz. Chegirma muddati cheklangan — hoziroq buyurtma bering.", 'Честные цены без скрытых платежей. Скидка ограничена по времени — закажите сейчас.'),
 ("{t:'Landing page',d:'Bitta sahifali sotuvchi sayt',o:'1 500 000',n:'1 000 000',u:\"so'm\",off:'−33%',sv:\"500 000 so'm tejaysiz\",f:['Zamonaviy dizayn','Mobilga moslashgan','Ariza formasi va Telegramga xabar','Domen va hostingga ulash','1–3 kunda tayyor']}",
  "{t:'Лендинг',d:'Продающий одностраничный сайт',o:'1 500 000',n:'1 000 000',u:'сум',off:'−33%',sv:'Экономия 500 000 сум',f:['Современный дизайн','Адаптация под телефоны','Форма заявки с отправкой в Telegram','Подключение домена и хостинга','Готов за 1–3 дня']}"),
 ("{t:'Katta sayt — 10 sahifa',d:'Kompaniya yoki do\\'kon uchun',o:'4 000 000',n:'2 000 000',u:\"so'm\",off:'−50%',sv:\"2 000 000 so'm tejaysiz\",hl:1,f:['10 tagacha sahifa','Admin panel — o\\'zingiz tahrirlaysiz','Katalog yoki xizmatlar bo\\'limi','SEO — Google va Yandex uchun','Uz / Ru tillarda']}",
  "{t:'Большой сайт — 10 страниц',d:'Для компании или магазина',o:'4 000 000',n:'2 000 000',u:'сум',off:'−50%',sv:'Экономия 2 000 000 сум',hl:1,f:['До 10 страниц','Админ-панель — редактируете сами','Каталог или раздел услуг','SEO для Google и Яндекс','На узбекском и русском']}"),
 ("{t:'Zavod va korxona',d:'To\\'liq raqamlashtirish',o:'$1 500 dan',n:'$500',u:'dan',off:'−66%',sv:'$1 000 tejaysiz',f:['Ombor va ishlab chiqarish hisobi','CRM va sotuv nazorati','Rahbar uchun dashboard','Xodimlar uchun mobil ilova','O\\'qitish va qo\\'llab-quvvatlash']}",
  "{t:'Завод и предприятие',d:'Полная цифровизация',o:'от $1 500',n:'$500',u:'от',off:'−66%',sv:'Экономия $1 000',f:['Учёт склада и производства','CRM и контроль продаж','Дашборд для руководителя','Мобильное приложение для сотрудников','Обучение и поддержка']}"),
 ("<div class=\"old\">${p.o}${p.u===\"so'm\"?\" so'm\":''}</div><div class=\"new\">${p.n} <small>${p.u}</small></div>",
  "<div class=\"old\">${p.o}${p.u==='сум'?' сум':''}</div><div class=\"new\">${p.u==='от'?'<small>от</small> ':''}${p.n}${p.u==='сум'?' <small>сум</small>':''}</div>"),
 ('<b class="big">300 ming<small style="display:block;font:700 15px Manrope,sans-serif;color:#6b5a66">so\'mdan</small></b>', '<b class="big"><small style="display:block;font:700 15px Manrope,sans-serif;color:#6b5a66">от</small>300 тыс.</b>'),
 ('<h3>Telegram botlar</h3>', '<h3>Telegram-боты</h3>'),
 ("Oddiy botlar 300 000 so'mdan, murakkab botlar narxi kelishiladi. Bot tayyor bo'lgach ishlashi bepul — oylik to'lov yo'q. Buyurtma qabul qilish, savollarga javob, AI yordamchi.",
  'Простые боты — от 300 000 сум, стоимость сложных обсуждается. После запуска бот работает бесплатно — без абонентской платы. Приём заказов, ответы на вопросы, AI-помощник.'),
 ('Bot buyurtma qilish', 'Заказать бота'),
 ("Narxlar so'mda, raqamlashtirish — AQSh dollarida. Yakuniy narx loyiha hajmiga qarab kelishiladi.", 'Цены в сумах, цифровизация — в долларах США. Итоговая стоимость зависит от объёма проекта.'),
 # products
 ('<h2>Bizning mahsulotlar</h2>', '<h2>Наши продукты</h2>'),
 ("O'zimiz yaratgan va ishlab turgan loyihalar — kompyuterda ham, telefonda ham.", 'Проекты, которые мы создали и которые уже работают — на компьютере и на телефоне.'),
 ("k:'E\\'lonlar platformasi'", "k:'Платформа объявлений'"),
 ("d:'Telegram kanallardagi e\\'lonlarni bitta saytga yig\\'adi: mashina, telefon, uy, kiyim — hammasini bir joydan qidirish mumkin.',f:['Telegram bot orqali e\\'lon joylash','12 ta kategoriya va qidiruv','AI yordamida e\\'lonlarni avtomatik saralash']",
  "d:'Собирает объявления из Telegram-каналов на одном сайте: авто, телефоны, недвижимость, одежда — всё ищется в одном месте.',f:['Размещение объявлений через Telegram-бота','12 категорий и поиск','Автоматическая сортировка объявлений с помощью AI']"),
 ("k:'SMM panel'", "k:'SMM-панель'"),
 ("d:'Instagram, Telegram, TikTok va YouTube uchun obunachi, layk va ko\\'rishlar — havolani qo\\'ying, buyurtma o\\'zi boshlanadi.',f:['4 ta ijtimoiy tarmoq','Avtomatik buyurtma va hisob','Narx kalkulyatori']",
  "d:'Подписчики, лайки и просмотры для Instagram, Telegram, TikTok и YouTube — вставьте ссылку, и заказ запустится сам.',f:['4 соцсети','Автоматические заказы и баланс','Калькулятор цены']"),
 ("k:'AI ovoz'", "k:'AI-озвучка'"),
 ("d:'Matnni tabiiy o\\'zbekcha ovozga aylantiradi: ayol va erkak ovozi, 7 xil uslub, rus va ingliz tillari ham bor.',f:['Lotin va kirill yozuvi','WAV formatda yuklab olish','Ro\\'yxatdan o\\'tgach 20 so\\'z bepul']",
  "d:'Превращает текст в естественную узбекскую речь: женский и мужской голос, 7 стилей, также русский и английский.',f:['Латиница и кириллица','Скачивание в формате WAV','20 слов бесплатно после регистрации']"),
 ("alt=\"${p.t} — kompyuterdagi bosh sahifa\"", "alt=\"${p.t} — главная страница на компьютере\""),
 ("alt=\"${p.t} — telefondagi ko'rinishi\"", "alt=\"${p.t} — вид на телефоне\""),
 ('Saytni ochish', 'Открыть сайт'),
 # portfolio
 ('<h2>Qilgan ishlarimizdan namunalar</h2>', '<h2>Примеры наших работ</h2>'),
 ('Saytlar, mobil ilovalar, botlar va AI yordamchilar — har xil soha uchun.', 'Сайты, мобильные приложения, боты и AI-помощники для разных сфер.'),
 ('Namuna loyihalar — haqiqiy portfolio rasmlari bilan almashtiriladi.', 'Примеры проектов — будут заменены реальными скриншотами портфолио.'),
 ("{g:'Saytlar',bg:'#e9f2ef',s:web('#0b5d63','Stomatologiya klinikasi'),k:'Landing page',t:'Stomatologiya klinikasi',d:'Onlayn qabulga yozilish, narxlar va shifokorlar.'}",
  "{g:'Сайты',bg:'#e9f2ef',s:web('#0b5d63','Стоматологическая клиника'),k:'Лендинг',t:'Стоматологическая клиника',d:'Онлайн-запись на приём, цены и врачи.'}"),
 ("{g:'Saytlar',bg:'#f6ece6',s:web('#b4532a','Milliy taomlar restorani'),k:'Korporativ sayt',t:'Restoran va yetkazib berish',d:'Menyu, stol band qilish va buyurtma.'}",
  "{g:'Сайты',bg:'#f6ece6',s:web('#b4532a','Ресторан национальной кухни'),k:'Корпоративный сайт',t:'Ресторан и доставка',d:'Меню, бронирование столов и заказы.'}"),
 ("{g:'Saytlar',bg:'#e8edf4',s:web('#26466d','Qurilish kompaniyasi'),k:'10 sahifali sayt',t:'Qurilish kompaniyasi',d:'Loyihalar, kvartiralar katalogi, kalkulyator.'}",
  "{g:'Сайты',bg:'#e8edf4',s:web('#26466d','Строительная компания'),k:'Сайт на 10 страниц',t:'Строительная компания',d:'Проекты, каталог квартир, калькулятор.'}"),
 ("{g:'Mobil ilovalar',bg:'#eef0e6',s:app('#3f6b2a','Fresh Market'),k:'Mobil ilova',t:'Oziq-ovqat do\\'koni ilovasi',d:'Katalog, savat, to\\'lov va kuryer kuzatuvi.'}",
  "{g:'Приложения',bg:'#eef0e6',s:app('#3f6b2a','Fresh Market'),k:'Мобильное приложение',t:'Приложение продуктового магазина',d:'Каталог, корзина, оплата и отслеживание курьера.'}"),
 ("{g:'Mobil ilovalar',bg:'#f1e9f0',s:app('#7a2f5c','Beauty Salon'),k:'Mobil ilova',t:'Go\\'zallik saloni',d:'Ustaga yozilish, eslatmalar, bonuslar.'}",
  "{g:'Приложения',bg:'#f1e9f0',s:app('#7a2f5c','Beauty Salon'),k:'Мобильное приложение',t:'Салон красоты',d:'Запись к мастеру, напоминания, бонусы.'}"),
 ("{g:'Botlar',bg:'#e6f1f1',s:bot('Menyuni tanlang 🍕','Pitsa, 2 ta','Buyurtma qabul qilindi! 30 daqiqada yetkaziladi.'),k:'Telegram bot · 300 ming so\\'mdan',t:'Buyurtma qabul qiluvchi bot',d:'Kafe uchun: menyu, savat va kuryerga xabar.'}",
  "{g:'Боты',bg:'#e6f1f1',s:bot('Выберите из меню 🍕','Пицца, 2 шт.','Заказ принят! Доставим за 30 минут.'),k:'Telegram-бот · от 300 тыс. сум',t:'Бот для приёма заказов',d:'Для кафе: меню, корзина и уведомление курьеру.'}"),
 ("{g:'AI yordamchilar',bg:'#ecebf3',s:bot('Salom! Men AI yordamchiman.','Kredit shartlari qanday?','Yillik 22%, muddat 36 oygacha. Ariza qoldirasizmi?'),k:'AI yordamchi',t:'Mijozlar uchun AI operator',d:'Sayt va Telegramda 24/7 savollarga javob beradi.'}",
  "{g:'AI-помощники',bg:'#ecebf3',s:bot('Здравствуйте! Я AI-помощник.','Какие условия кредита?','22% годовых, срок до 36 месяцев. Оставите заявку?'),k:'AI-помощник',t:'AI-оператор для клиентов',d:'Отвечает на вопросы на сайте и в Telegram 24/7.'}"),
 ("{g:'Raqamlashtirish',bg:'#e3ecec',s:dash,k:'Raqamlashtirish',t:'Tekstil fabrikasi tizimi',d:'Ombor, smenalar va ishlab chiqarish nazorati.'}",
  "{g:'Цифровизация',bg:'#e3ecec',s:dash,k:'Цифровизация',t:'Система для текстильной фабрики',d:'Склад, смены и контроль производства.'}"),
 ("{g:'Botlar',bg:'#f3efe4',s:bot('Ish vaqti: 9:00–18:00','Navbatga yozilmoqchiman','Ertaga 10:30 bo\\'sh. Tasdiqlaysizmi?'),k:'Telegram bot · 300 ming so\\'mdan',t:'Navbat va yozilish boti',d:'Klinika va salonlar uchun avtomatik yozilish.'}",
  "{g:'Боты',bg:'#f3efe4',s:bot('Часы работы: 9:00–18:00','Хочу записаться','Завтра в 10:30 свободно. Подтверждаете?'),k:'Telegram-бот · от 300 тыс. сум',t:'Бот для записи и очереди',d:'Автоматическая запись для клиник и салонов.'}"),
 ('<div class="kp">Ishlab chiqarish<b>98%</b></div><div class="kp">Ombor<b>3 215</b></div><div class="kp">Buyurtma<b>86</b></div>', '<div class="kp">Производство<b>98%</b></div><div class="kp">Склад<b>3 215</b></div><div class="kp">Заказы<b>86</b></div>'),
 ("const cats=['Barchasi',", "const cats=['Все',"),
 ("let cur='Barchasi';", "let cur='Все';"),
 ("cur==='Barchasi'||", "cur==='Все'||"),
 # digitalization
 ('<h2>Zavod va korxonalarni raqamlashtirish</h2>', '<h2>Цифровизация заводов и предприятий</h2>'),
 ("Qog'oz va Excel o'rniga — yagona tizim. Ombor, ishlab chiqarish, sotuv va xodimlar nazorati bitta ekranda.", 'Вместо бумаги и Excel — единая система. Склад, производство, продажи и контроль сотрудников на одном экране.'),
 ('<li>Ombor va xomashyo hisobi real vaqtda</li>', '<li>Учёт склада и сырья в реальном времени</li>'),
 ('<li>Ishlab chiqarish rejasi va smenalar nazorati</li>', '<li>План производства и контроль смен</li>'),
 ('<li>Sotuv, mijozlar bazasi (CRM) va hisobotlar</li>', '<li>Продажи, база клиентов (CRM) и отчёты</li>'),
 ('<li>Rahbar uchun dashboard va Telegram bildirishnomalar</li>', '<li>Дашборд для руководителя и уведомления в Telegram</li>'),
 ('<li>Xodimlar uchun mobil ilova</li>', '<li>Мобильное приложение для сотрудников</li>'),
 ('<div class="pr"><s>$1 500 dan</s><b>$500 dan</b><span>Chegirmada</span></div>', '<div class="pr"><s>от $1 500</s><b>от $500</b><span>Со скидкой</span></div>'),
 ('Hoziroq raqamlashtiring', 'Оцифровать сейчас'),
 ('<div class="kp">Ishlab chiqarildi<b>12 480</b></div>', '<div class="kp">Произведено<b>12 480</b></div>'),
 ('<div class="kp">Omborda<b>3 215</b></div>', '<div class="kp">На складе<b>3 215</b></div>'),
 ('<div class="kp">Buyurtmalar<b>86</b></div>', '<div class="kp">Заказы<b>86</b></div>'),
 # steps
 ('<h2>Qanday ishlaymiz</h2>', '<h2>Как мы работаем</h2>'),
 ("To'rt oddiy qadam — va biznesingiz internetda.", 'Четыре простых шага — и ваш бизнес в интернете.'),
 ("['Ariza','Siz yozasiz — biz 15 daqiqada bog\\'lanamiz.']", "['Заявка','Вы пишете — мы связываемся за 15 минут.']"),
 ("['Kelishuv','Vazifa, muddat va narxni aniq kelishamiz.']", "['Договор','Чётко согласуем задачу, сроки и цену.']"),
 ("['Ishlab chiqish','Dizayn va dasturlash — har bosqichni ko\\'rsatamiz.']", "['Разработка','Дизайн и программирование — показываем каждый этап.']"),
 ("['Ishga tushirish','Sayt yoki ilova ishga tushadi, qo\\'llab-quvvatlaymiz.']", "['Запуск','Сайт или приложение запускается, мы его поддерживаем.']"),
 # contact
 ('<h2>Loyihangizni boshlaymiz</h2>', '<h2>Начнём ваш проект</h2>'),
 ("Qo'ng'iroq qiling yoki yozing — 15 daqiqada javob beramiz va bepul maslahat beramiz.", 'Позвоните или напишите — ответим за 15 минут и бесплатно проконсультируем.'),
 ('<span>Telefon</span>', '<span>Телефон</span>'),
 ('<span>Telegram bot</span>', '<span>Telegram-бот</span>'),
 ('<label>Ismingiz<', '<label>Ваше имя<'),
 ('<label>Telefon raqamingiz<', '<label>Номер телефона<'),
 ('<label>Xizmat\n', '<label>Услуга\n'),
 ("<option>Landing page — 1 000 000 so'm</option>", '<option>Лендинг — 1 000 000 сум</option>'),
 ("<option>10 sahifalik sayt — 2 000 000 so'm</option>", '<option>Сайт на 10 страниц — 2 000 000 сум</option>'),
 ('<option>Korxonani raqamlashtirish — $500 dan</option>', '<option>Цифровизация предприятия — от $500</option>'),
 ('<option>Mobil ilova</option>', '<option>Мобильное приложение</option>'),
 ("<option>Telegram bot — 300 000 so'mdan</option>", '<option>Telegram-бот — от 300 000 сум</option>'),
 ('<option>AI yordamchi</option>', '<option>AI-помощник</option>'),
 ('<label>Izoh<textarea id="c" placeholder="Loyihangiz haqida qisqacha">', '<label>Комментарий<textarea id="c" placeholder="Коротко о вашем проекте">'),
 ('Ariza yuborish', 'Отправить заявку'),
 ("<b>Rahmat! Arizangiz qabul qilindi.</b> Tez orada siz bilan bog'lanamiz.", '<b>Спасибо! Заявка принята.</b> Мы скоро с вами свяжемся.'),
 ('<b>Ariza yuborilmadi.</b> Uni nusxalab Telegram orqali yuboring:', '<b>Заявка не отправилась.</b> Скопируйте её и отправьте в Telegram:'),
 ('>Nusxalash<', '>Копировать<'),
 ("'Yuborilmoqda...'", "'Отправляем...'"),
 ("'Nusxalandi'", "'Скопировано'"),
 ("'Qo\\'lda nusxalang'", "'Скопируйте вручную'"),
 ("txt.textContent=`Ism: ${d.name}\\nTelefon: ${d.phone}\\nXizmat: ${d.service}${d.comment?'\\nIzoh: '+d.comment:''}`;",
  "txt.textContent=`Имя: ${d.name}\\nТелефон: ${d.phone}\\nУслуга: ${d.service}${d.comment?'\\nКомментарий: '+d.comment:''}`;"),
 ("comment:v('c'),website:v('hp')}", "comment:v('c'),website:v('hp'),lang:'ru'}"),
 # footer
 ('© 2026 WebStudio — veb-saytlar, mobil ilovalar, botlar va AI yordamchilar', '© 2026 WebStudio — сайты, мобильные приложения, боты и AI-помощники'),
 ("<span>Toshkent, O'zbekiston</span>", '<span>Ташкент, Узбекистан</span>'),
]

for a, b in T:
    if a not in s:
        raise SystemExit('Topilmadi: ' + a[:90])
    s = s.replace(a, b)

# Chiqib qolgan o'zbekcha so'zlarni tekshirish (faqat ko'rinadigan matn uchun taxminiy).
for w in ["so'm", 'Barchasi', 'Buyurtma', 'chegirma', 'Chegirma', 'Xizmat', 'Narx', 'bepul', ' uchun ']:
    if w in s.split('<body>')[1]:
        print('Diqqat, tarjima qilinmagan bo\'lishi mumkin:', w)

(D / 'ru.html').write_text(s)
print('ru.html tayyor')
