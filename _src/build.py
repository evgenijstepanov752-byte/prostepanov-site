import re
#!/usr/bin/env python3
"""Генератор сайта PROSTEPANOV ENGINEERING AI.
Запуск из корня репозитория:  python3 _src/build.py
Цены — data/prices.json. Стили — assets/site.css. Скрипты — assets/site.js. Настройки (Метрика, форма) — assets/config.js.
"""
import json, os, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://evgenijstepanov752-byte.github.io/prostepanov-site/"
D = json.load(open(os.path.join(ROOT, "data/prices.json"), encoding="utf-8"))
SV = {s["key"]: s for s in D["services"]}
PHONE, PHONE_H, EMAIL = "79224695653", "+7 922 469-56-53", "evgeniy_stepanov_1989@bk.ru"
TG = "https://t.me/evgeniy70st"
TG_H = "@evgeniy70st"
BOSS = "Степанов Евгений Владимирович"
VER = datetime.date.today().strftime("%Y%m%d")
e = html.escape

def wa(text): return "https://wa.me/" + PHONE + "?text=" + __import__("urllib.parse").parse.quote(text)
WA_FREE = wa("Здравствуйте! Хочу бесплатную проверку 10 листов. Объект: ")
WA_HELLO = wa("Здравствуйте! Хочу оценку задачи по документации.")

# ---------- icons ----------
def ico(name, s=24):
    P = {
     "calc": "<rect x='4' y='3' width='16' height='18' rx='2'/><path d='M8 7h8M8 11h2M12 11h2M16 11v6M8 15h2M12 15h2M8 19h2M12 19h2'/>",
     "act": "<path d='M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z'/><path d='M14 3v6h6M8 14l2.5 2.5L16 11'/>",
     "draw": "<path d='M3 21h18M5 21V8l7-5 7 5v13'/><path d='M9 21v-6h6v6M3 8h18' stroke-dasharray='2 2'/>",
     "bolt": "<path d='M13 2 4 14h7l-1 8 9-12h-7z'/>",
     "plant": "<path d='M2 21h20M4 21V11l5 3V11l5 3V7l6 3v11'/><path d='M8 21v-3M12 21v-3M16 21v-3'/>",
     "shield": "<path d='M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z'/><path d='m9 12 2 2 4-4'/>",
     "lock": "<rect x='4' y='11' width='16' height='10' rx='2'/><path d='M8 11V7a4 4 0 0 1 8 0v4'/>",
     "redo": "<path d='M20 11a8 8 0 1 0-2.3 5.7'/><path d='M20 4v7h-7'/>",
     "scale": "<path d='M12 3v18M5 21h14M6 7h12M6 7l-3 7a3 3 0 0 0 6 0zM18 7l-3 7a3 3 0 0 0 6 0z'/>",
     "doc": "<path d='M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z'/><path d='M14 3v6h6M8 13h8M8 17h5'/>",
     "user": "<circle cx='12' cy='8' r='4'/><path d='M4 21c1-4 4-6 8-6s7 2 8 6'/>",
     "phone": "<path d='M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2'/>",
     "chat": "<path d='M21 12a8 8 0 0 1-11.6 7.1L4 20l1.1-4.6A8 8 0 1 1 21 12z'/>",
     "send": "<path d='m22 2-7 20-4-9-9-4z'/><path d='M22 2 11 13'/>",
     "mail": "<rect x='3' y='5' width='18' height='14' rx='2'/><path d='m3 7 9 6 9-6'/>",
     "pin": "<path d='M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z'/><circle cx='12' cy='10' r='2.5'/>",
     "home": "<path d='M3 11 12 4l9 7M5 10v10h14V10'/><path d='M10 20v-6h4v6'/>",
     "build": "<rect x='5' y='3' width='14' height='18'/><path d='M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2'/>",
     "oil": "<path d='M12 2 8 22M12 2l4 20M6 14h12M7 9h10M10 22h4'/>",
     "snow": "<path d='M12 2v20M3.5 7l17 10M20.5 7l-17 10M9 4l3 2 3-2M9 20l3-2 3 2'/>",
     "net": "<circle cx='5' cy='12' r='2'/><circle cx='19' cy='5' r='2'/><circle cx='19' cy='19' r='2'/><path d='M7 12h6l4-5.5M13 12l4 5.5'/>",
     "clock": "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>",
     "eye": "<path d='M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z'/><circle cx='12' cy='12' r='3'/>",
     "xls": "<path d='M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z'/><path d='M14 3v6h6M8 12l5 6M13 12l-5 6'/>",
    }[name]
    return f"<svg viewBox='0 0 24 24' width='{s}' height='{s}' fill='none' stroke='currentColor' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'>{P}</svg>"

SERVICES_NAV = [
 ("smety-vor", "Проверка смет и ВОР", "Объёмы по чертежам, сверка со сметой подрядчика", "calc"),
 ("ks2", "Проверка КС-2", "Акты подрядчика до подписания: объёмы, расценки, итоги", "act"),
 ("rd", "Инженерная документация и РД", "Ошибки РД, спецификации, версии, исполнительная", "draw"),
 ("pnr", "Электрика и документация ПНР", "Протоколы, техотчёты и программы ПНР по вашим данным", "bolt"),
 ("industrial", "Промышленные и нефтегазовые объекты", "Документация для промышленности, нефтегаза и Севера", "plant"),
]
MAIN_NAV = [("cases", "Кейсы и примеры"), ("tarify", "Тарифы"), ("about", "О компании"), ("contacts", "Контакты")]

def header(R, cur):
    dd = "".join(f"<a href='{R}{s}/'{' aria-current=page' if cur==s else ''}><span class='ic'>{ico(i,18)}</span><span><b>{t}</b><span>{d}</span></span></a>" for s,t,d,i in SERVICES_NAV)
    nav = "".join(f"<a href='{R}{s}/'{' aria-current=page' if cur==s else ''}>{t}</a>" for s,t in MAIN_NAV)
    mserv = "".join(f"<a class='sub' href='{R}{s}/'>{t}</a>" for s,t,_,_ in SERVICES_NAV)
    mmain = "".join(f"<a href='{R}{s}/'>{t}</a>" for s,t in MAIN_NAV)
    return f"""<a class="skip" href="#main">Перейти к содержанию</a>
<header class="hdr"><div class="wrap">
 <a class="logo" href="{R or './'}" aria-label="PROSTEPANOV ENGINEERING AI — на главную"><span class="mk"><span>PS</span></span><span><b>PROSTEPANOV</b><small>Engineering AI</small></span></a>
 <nav class="nav" aria-label="Основное меню">
  <div class="dd"><button type="button" aria-expanded="false" aria-controls="dd-services">Услуги</button><div class="dd-menu" id="dd-services">{dd}</div></div>
  {nav}
 </nav>
 <a class="hphone" href="tel:+{PHONE}" data-goal="click_phone_header" aria-label="Позвонить: {PHONE_H}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg><span>{PHONE_H}</span></a>
 <a class="btn btn-primary btn-sm cta" href="{R}#free" data-goal="cta_free_header"><span class="cl">Проверить </span>10 листов бесплатно</a>
 <button class="theme-btn" type="button" aria-pressed="false" aria-label="Включить тёмную тему" title="Светлая / тёмная тема"><svg class="sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button>
 <button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Открыть меню"><span></span></button>
</div></header>
<nav class="mnav" id="mnav" aria-label="Мобильное меню">
 <a href="{R or './'}">Главная</a><div class="lbl">Услуги</div>{mserv}<div class="lbl">Компания</div>{mmain}<a href="{R}privacy/">Политика конфиденциальности</a>
 <div class="btns"><a class="btn btn-primary" href="{R}#free" data-goal="cta_free_menu">Проверить 10 листов бесплатно</a><a class="btn btn-wa" href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp</a><a class="btn btn-tg" href="{TG}" target="_blank" rel="noopener">Telegram</a></div>
</nav>"""

def footer(R):
    serv = "".join(f"<li><a href='{R}{s}/'>{t}</a></li>" for s,t,_,_ in SERVICES_NAV)
    comp = "".join(f"<li><a href='{R}{s}/'>{t}</a></li>" for s,t in MAIN_NAV)
    return f"""<footer class="ftr"><div class="wrap">
 <div class="cols">
  <div><a class="logo" href="{R or './'}"><span class="mk"><span>PS</span></span><span><b>PROSTEPANOV</b><small>Engineering AI</small></span></a>
   <p style="margin-top:18px;max-width:320px">Инженерный контроль документации: сметы, ВОР, КС-2, РД и документация ПНР. Кемерово — работаем удалённо по всей России.</p></div>
  <div><h2 class='fh'>Услуги</h2><ul>{serv}</ul></div>
  <div><h2 class='fh'>Компания</h2><ul>{comp}<li><a href="{R}privacy/">Политика конфиденциальности</a></li></ul></div>
  <div><h2 class='fh'>Связь</h2><ul><li><a href="tel:+{PHONE}">{PHONE_H}</a></li><li><a href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp</a> · <a href="{TG}" target="_blank" rel="noopener">Telegram</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Руководитель — {BOSS}</li></ul></div>
 </div>
 <div class="bot"><span>© <span id="year">2026</span> PROSTEPANOV ENGINEERING AI · Кемерово</span><span>Демонстрационные материалы на сайте выполнены на условных объектах и не являются результатами реальных заказов.</span></div>
</div></footer>
<nav class="mbar" aria-label="Быстрая связь"><a class="btn btn-wa" href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp</a><a class="btn btn-primary" href="{R}#free" data-goal="cta_free_mbar">10 листов бесплатно</a></nav>
<div class="cookie" id="cookie" role="dialog" aria-label="Уведомление о cookie"><span>Сайт использует Яндекс Метрику (cookie) для статистики посещений. <a href="{R}privacy/">Подробнее</a></span><button class="btn btn-primary btn-sm" type="button">Понятно</button></div>
<div class="viewer" id="viewer" role="dialog" aria-modal="true" aria-label="Пример отчёта — просмотр" data-pages='["{R}media/report/p1.jpg","{R}media/report/p2.jpg","{R}media/report/p3.jpg"]'>
 <div class="vt"><b>Пример отчёта · демонстрационный объект</b><span class="pg">1 / 3</span><button class="vb vzoom" type="button" aria-label="Увеличить или уменьшить">⤢</button><a class="vb hide-s" href="{R}media/primer-otcheta.pdf" download aria-label="Скачать PDF" data-goal="open_pdf">⇩</a><button class="vb vclose" type="button" aria-label="Закрыть просмотр">✕</button></div>
 <div class="vs"><img src="" alt="" width="1588" height="2246"></div>
 <button class="nav2 prev" type="button" aria-label="Предыдущая страница">‹</button><button class="nav2 next" type="button" aria-label="Следующая страница">›</button>
 <div class="thumbs">{''.join(f"<button type='button' aria-label='Страница {i}'><img src='{R}media/primer-p{i}.jpg' alt='' width='56' height='79' loading='lazy'></button>" for i in (1,2,3))}</div>
</div>"""

def head(R, path, title, desc, ld=None, robots="index,follow"):
    url = BASE + path
    lds = "".join(f"<script type='application/ld+json'>{json.dumps(x, ensure_ascii=False)}</script>" for x in ([ORG] + (ld or [])))
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://mc.yandex.ru https://yastatic.net; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://mc.yandex.ru; font-src 'self'; media-src 'self'; connect-src 'self' https://mc.yandex.ru https://formspree.io https://api.web3forms.com; frame-src https://mc.yandex.ru; base-uri 'self'; form-action 'self' https://formspree.io https://api.web3forms.com">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="PROSTEPANOV ENGINEERING AI">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}media/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#142B46">
<link rel="icon" href="{R}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{R}media/apple-touch-icon.png">
<link rel="preload" href="{R}assets/fonts/Inter-400-800-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
<script src="{R}assets/theme.js?v={VER}"></script>
<link rel="stylesheet" href="{R}assets/site.css?v={VER}">
<script src="{R}assets/config.js?v={VER}" defer></script>
<script src="{R}assets/site.js?v={VER}" defer></script>
{lds}
</head>
<body>"""

ORG = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "PROSTEPANOV ENGINEERING AI", "url": BASE,
       "image": BASE + "media/og.jpg", "telephone": "+" + PHONE, "email": EMAIL,
       "address": {"@type": "PostalAddress", "addressLocality": "Кемерово", "addressCountry": "RU"},
       "areaServed": "RU", "sameAs": [TG], "founder": {"@type": "Person", "name": BOSS},
       "description": "Проверка смет, ВОР, КС-2 и рабочей документации; техническая документация ПНР по данным заказчика."}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": BASE + p} for i,(n,p) in enumerate(items)]}

def page_hero(R, crumbs, eyebrow, h1, lead, btns=True, extra=""):
    cr = "".join(f"<li><a href='{R}{p}'>{n}</a></li>" if p is not None else f"<li aria-current='page'>{n}</li>" for n,p in crumbs)
    b = f"""<div class="btns"><a class="btn btn-primary" href="#contact" data-service="free" data-goal="cta_free">Проверить 10 листов бесплатно</a><a class="btn btn-line" href="{R}media/primer-otcheta.pdf" target="_blank" rel="noopener" data-viewer="0">Посмотреть пример отчёта</a></div>""" if btns else ""
    return f"""<section class="hero page-hero"><div class="wrap"><ol class="crumbs">{cr}</ol><div class="eyebrow">{eyebrow}</div><h1>{h1}</h1><p class="lead">{lead}</p>{b}{extra}</div></section>"""

def price_rows(keys):
    return "".join(f"<tr><td>{e(SV[k]['name'])}<small>{e(SV[k]['desc'])}</small></td><td>{e(SV[k]['term'])}</td><td>{e(SV[k]['price'])}</td></tr>" for k in keys)

def price_table(keys, free=False, cap=None):
    fr = "".join(f"<tr><td>{e(f['name'])}</td><td>{e(f['term'])}</td><td>{e(f['price'])}</td></tr>" for f in D["free"]) if free else ""
    c = f"<caption>{cap}</caption>" if cap else ""
    return f"""<div class="tbl-wrap" tabindex="0" role="region" aria-label="TBLLABEL"><table class="tbl price-tbl">{c}<thead><tr><th>Услуга</th><th>Срок</th><th>Стоимость</th></tr></thead><tbody>{fr}{price_rows(keys)}</tbody></table></div>"""

def terms():
    return "<div class='terms'>" + "".join(f"<span>{e(t)}</span>" for t in D["terms"]) + "</div>"

SERVICE_OPTS = [("free","Бесплатная проверка 10 листов"),("quote","Оценка стоимости"),("vor","Объёмы и ВОР"),("smeta","Проверка сметы / КС-2"),("rd","Ошибки в РД"),("spec","Спецификации"),("versions","Сравнение версий РД"),("isp","Исполнительная"),("pnr","Документация ПНР"),("abon","Сопровождение ПТО")]

def form_block(R, title="Пришлите задачу — назовём цену и срок за 2 часа", sub="Для знакомства проверим 10 листов бесплатно и без обязательств. Достаточно оглавления комплекта или фото нескольких листов.", default="free", sid="contact"):
    chips = "".join(f"<label><input type='radio' name='service' value='{t}' data-key='{k}'{' checked' if k==default else ''}><span>{t}</span></label>" for k,t in SERVICE_OPTS)
    return f"""<section class="dark grid-bg" id="{sid}"><div class="wrap contact">
 <div>
  <div class="eyebrow">Заявка</div>
  <h2>{title}</h2>
  <p class="lead">{sub}</p>
  <div class="cinfo">
   <a href="tel:+{PHONE}"><span class="ic">{ico('phone',20)}</span><span><b>{PHONE_H}</b><span>Звонок</span></span></a>
   <a href="{WA_HELLO}" target="_blank" rel="noopener"><span class="ic">{ico('chat',20)}</span><span><b>WhatsApp</b><span>Быстрее всего — ответим в течение 2 часов в рабочее время</span></span></a>
   <a href="{TG}" target="_blank" rel="noopener"><span class="ic">{ico('send',20)}</span><span><b>Telegram</b><span>{TG_H}</span></span></a>
   <a href="mailto:{EMAIL}"><span class="ic">{ico('mail',20)}</span><span><b>{EMAIL}</b><span>Для документов и вложений</span></span></a>
  </div>
  <p class="small" style="color:#AEBBCB;margin-top:18px">Руководитель — {BOSS}. NDA подписываем до передачи документов.</p>
 </div>
 <form class="form lead-form" novalidate aria-labelledby="{sid}-ft">
  <h3 id="{sid}-ft">Заявка на оценку</h3>
  <p class="small muted" style="margin:0">Поля со звёздочкой обязательны.</p>
  <fieldset class="fld" style="border:0;padding:0;margin:16px 0 0"><legend style="font-weight:700;font-size:14px;margin-bottom:8px;padding:0">Что нужно сделать *</legend><div class="chips">{chips}</div></fieldset>
  <div class="fld"><label for="{sid}-obj">Объект и задача *</label><textarea id="{sid}-obj" name="object" rows="4" maxlength="1500" required aria-describedby="{sid}-obj-e" placeholder="Например: жилой дом, 9 этажей, КЖ и АР — 60 листов; проверить смету подрядчика на 120 позиций"></textarea><div class="err" id="{sid}-obj-e">Опишите объект и задачу (не короче 10 символов).</div></div>
  <div class="row2">
   <div class="fld"><label for="{sid}-dl">Желаемый срок <span class="opt">(необязательно)</span></label><input id="{sid}-dl" name="deadline" maxlength="100" placeholder="до 20 января"></div>
   <div class="fld"><label for="{sid}-nm">Имя, компания <span class="opt">(необязательно)</span></label><input id="{sid}-nm" name="name" maxlength="100" autocomplete="organization"></div>
  </div>
  <div class="fld"><label for="{sid}-ct">Телефон, e-mail или Telegram для ответа *</label><input id="{sid}-ct" name="contact" maxlength="120" required autocomplete="tel" inputmode="text" aria-describedby="{sid}-ct-e" placeholder="+7 900 000-00-00"><div class="err" id="{sid}-ct-e">Укажите, как с вами связаться.</div></div>
  <div class="hp" aria-hidden="true"><label for="{sid}-ws">Не заполняйте это поле</label><input id="{sid}-ws" name="website" tabindex="-1" autocomplete="off"></div>
  <label class="consent"><input type="checkbox" name="consent" required> <span>Согласен с <a class="link" href="{R}privacy/" target="_blank" rel="noopener">политикой конфиденциальности</a> и обработкой указанных данных для ответа на заявку.</span></label>
  <div class="send">
   <button class="btn btn-primary btn-block" type="submit">Отправить заявку в WhatsApp</button>
   <div class="alt"><button class="btn btn-tg btn-sm" type="button" data-send="tg">Telegram</button><button class="btn btn-line btn-sm" type="button" data-send="mail">E-mail</button></div>
  </div>
  <div class="fstatus" role="status" aria-live="polite"></div>
  <p class="fnote">Сайт не хранит ваши данные: заявка открывается в выбранном мессенджере или почте с готовым текстом. Файлы проекта удобнее отправить следующим сообщением или ссылкой на облако.</p>
 </form>
</div></section>"""

def cta_band(R, h="Проверим 10 листов вашего проекта бесплатно", p="Увидите формат и качество работы до заказа. NDA — до передачи документов."):
    return f"""<section class="cta-band"><div class="wrap"><div><h2>{h}</h2><p>{p}</p></div><a class="btn btn-dark" href="#contact" data-service="free" data-goal="cta_free_band">Отправить документы на проверку</a></div></section>"""

def page(R, path, title, desc, cur, body, ld=None, robots="index,follow"):
    _n = [0]
    def _lab(m):
        _n[0] += 1
        cap = re.search(r"<caption>(.*?)</caption>", body[m.end():m.end()+600])
        return m.group(0).replace("TBLLABEL", (re.sub('<[^>]+>','',cap.group(1)) if cap else ("Стоимость услуг" if "price-tbl" in body[m.end():m.end()+200] else "Таблица")) + (f", часть {_n[0]}" if _n[0] > 1 else ""))
    body = re.sub(r"aria-label=['\"]TBLLABEL['\"]", _lab, body)
    return head(R, path, title, desc, ld, robots) + header(R, cur) + "<main id='main'>" + body + "</main>" + footer(R) + "</body></html>"

# ---------- reusable visuals ----------
DEMO_ROWS = [("Арматура фундаментной плиты A500C","т","32,2","36,5","+13,4%","421 400 ₽"),
             ("Разработка грунта в отвал","м³","1 386","1 520","+9,7%","83 080 ₽"),
             ("Утепление фасада минплитой","м²","1 462","1 590","+8,8%","313 600 ₽"),
             ("Кладка наружных стен D500","м³","318,5","342","+7,4%","209 150 ₽")]
def report_panel():
    rows = "".join(f"<tr class='{'hl' if i==0 else ''}'><td>{n}</td><td class='hide-s'>{a} {u}</td><td>{b} {u}</td><td class='dv'>{d}</td></tr>" for i,(n,u,a,b,d,_) in enumerate(DEMO_ROWS))
    return f"""<figure class="panel" style="margin:0" aria-label="Пример реестра расхождений на условном объекте">
 <div class="panel-hd"><span class="dots"><i></i><i></i><i></i></span><b>Реестр расхождений · ВОР vs смета</b><span class="badge">Демо · условный объект</span></div>
 <table class="ptable"><thead><tr><th scope="col">Позиция</th><th scope="col" class="hide-s">По РД</th><th scope="col">В смете</th><th scope="col">Откл.</th></tr></thead><tbody>{rows}</tbody></table>
 <div class="panel-ft"><div><div class="sum">1,6 млн ₽</div></div><span>завышение объёмов<br>8 из 14 позиций &gt; 3%</span><span class="chk"><i>✓</i>Проверено инженером</span></div>
</figure>"""

def bars_block():
    B = [("Бетон фундаментной плиты, м³", 268.6, 281.0), ("Арматура плиты, т", 32.2, 36.5), ("Кладка наружных стен, м³", 318.5, 342.0), ("Утепление фасада, м²", 1462, 1590)]
    f = lambda v: (f"{v:,.1f}".replace(",", " ").replace(".", ",")).replace(",0", "") if v % 1 else f"{v:,.0f}".replace(",", " ")
    out = ""
    for n, a, b in B:
        m = max(a, b)
        out += f"<div class='bar'><div class='t'><span>{n}</span><span>{f(a)} → <b style='color:var(--bad)'>{f(b)}</b></span></div><div class='tr rd'><div style='width:{a/m*100:.1f}%'></div></div><div class='tr sm'><div style='width:100%'></div></div></div>"
    return out

WALL_SVG = """<div class="card drw anim" role="img" aria-label="Пример подсчёта: стена 6000×3000 с дверным проёмом 1500×2100">
 <svg viewBox="0 0 920 540"><g stroke="#8A97A8" stroke-width="2.5"><line class="fade" x1="60" y1="40" x2="860" y2="40"/><line class="fade" x1="44" y1="80" x2="44" y2="480"/></g>
 <text class="fade" x="460" y="28" text-anchor="middle" font-size="26" fill="#5B6778">6000</text><text class="fade" x="-280" y="32" transform="rotate(-90)" text-anchor="middle" font-size="26" fill="#5B6778">3000</text>
 <rect class="w" pathLength="1" x="60" y="80" width="800" height="400" fill="none" stroke="#142B46" stroke-width="5"/>
 <rect class="op" pathLength="1" x="360" y="200" width="200" height="280" fill="rgba(240,120,24,.14)" stroke="#F07818" stroke-width="5"/>
 <text class="fade" x="460" y="350" text-anchor="middle" font-size="28" font-weight="700" fill="#A84E08">проём</text><text class="fade" x="460" y="388" text-anchor="middle" font-size="24" fill="#A84E08">1500×2100</text></svg>
 <div class="calc">Подрядчик: 6,0 × 3,0 = <span class="r">18,00 м²</span><br>По проекту: 18,0 − 1,5 × 2,1 = <span class="g">14,85 м²</span><br>Разница на одной стене: <span class="o">+3,15 м² (+21%)</span></div>
 <p class="small muted" style="margin:12px 2px 0">Условный пример. Так оформлена каждая позиция нашей ведомости: лист проекта, формула, результат.</p>
</div>"""

def drawing_check_svg():
    # Два фрагмента: АР-06 с проёмом и КЖ-07 без проёма + облако замечания
    grid = lambda ox: "".join(f"<line x1='{ox+40+i*120}' y1='40' x2='{ox+40+i*120}' y2='330' stroke='#C9D3E0' stroke-width='1.5' stroke-dasharray='8 6'/><circle cx='{ox+40+i*120}' cy='24' r='15' fill='#fff' stroke='#8A97A8' stroke-width='2'/><text x='{ox+40+i*120}' y='30' text-anchor='middle' font-size='15' fill='#5B6778'>{i+1}</text>" for i in range(3))
    # simpler: place opening at axis 3 (x=ox+280)
    ar = f"<g>{grid(0)}<rect x='20' y='160' width='300' height='26' fill='#E3E8EF' stroke='#142B46' stroke-width='3'/><rect x='250' y='158' width='60' height='30' fill='#fff' stroke='none'/><line x1='250' y1='160' x2='250' y2='186' stroke='#142B46' stroke-width='3'/><line x1='310' y1='160' x2='310' y2='186' stroke='#142B46' stroke-width='3'/><path d='M250 186 A60 60 0 0 0 310 246' fill='none' stroke='#142B46' stroke-width='2'/><line x1='250' y1='186' x2='250' y2='246' stroke='#142B46' stroke-width='2'/><text x='280' y='150' text-anchor='middle' font-size='14' fill='#142B46'>Д-1 1200×2100</text><text x='20' y='370' font-size='17' font-weight='700' fill='#142B46'>АР-06 · план 1 этажа</text></g>"
    kj = f"<g transform='translate(380 0)'>{grid(0)}<rect x='20' y='160' width='300' height='26' fill='#C9D3E0' stroke='#142B46' stroke-width='3'/><path d='M226 128 q12-22 34-12 q14-20 36-6 q24-4 26 18 q22 10 8 30 q10 24-16 28 q-6 24-32 14 q-20 18-38 0 q-26 6-26-18 q-24-8-10-30 q-10-24 18-24z' fill='rgba(194,54,47,.06)' stroke='#C2362F' stroke-width='3'/><circle cx='328' cy='118' r='16' fill='#C2362F'/><text x='328' y='124' text-anchor='middle' font-size='16' font-weight='700' fill='#fff'>1</text><text x='20' y='370' font-size='17' font-weight='700' fill='#142B46'>КЖ-07 · стены 1 этажа</text></g>"
    return f"""<div class="card drw" role="img" aria-label="Пример проверки чертежей: проём есть на листе АР-06 и отсутствует на листе КЖ-07">
 <svg viewBox="0 0 720 390">{ar}{kj}</svg>
 <div class="calc" style="line-height:1.6"><span class="o">Замечание №1 · Критично</span><br>Проём 1200×2100 в стене по оси 3 есть в АР-06, но отсутствует в КЖ-07.<br><span class="muted">Если не исправить: стену забетонируют без проёма → демонтаж и усиление. Что сделать: запросить изменение КЖ-07 у проектировщика.</span></div>
 <p class="small muted" style="margin:12px 2px 0">Условный пример на демонстрационном объекте.</p>
</div>"""

REMARKS = [(1,"КЖ-07 / АР-06","Проём 1200×2100 в стене по оси 3 есть в АР, но отсутствует в КЖ","Критично","s1","Стена будет забетонирована без проёма; демонтаж и усиление","Запросить у проектировщика изменение КЖ-07"),
 (2,"КЖ-04","Сумма по спецификации арматуры (32,2 т) не совпадает с ведомостью расхода стали (33,9 т)","Высокая","s2","Ошибка в закупке и в смете","Уточнить, какой документ верный"),
 (3,"АР-12 / АР-18","Площадь окон по фасадам 228 м², по спецификации 214 м²","Средняя","s3","Ошибка в объёмах утепления и окон","Сверить фасады со спецификацией"),
 (4,"КЖ-10","Отметка низа перекрытия +2,980 противоречит разрезу АР-10 (+3,000)","Критично","s1","Неверная высота стен и опалубки","Подтвердить отметку письмом"),
 (5,"АР-15","Нет узла примыкания кровли к парапету","Средняя","s3","Подрядчик выполнит узел на своё усмотрение","Запросить узел"),
 (6,"АР-05…09","Экспликация помещений не совпадает с планом 3-го этажа (кв. 12)","Низкая","s4","Ошибка в площадях отделки","Исправить экспликацию")]
def remarks_table(n=None):
    rr = REMARKS[:n] if n else REMARKS
    rows = "".join(f"<tr><td class='n'>{a}</td><td style='white-space:nowrap'>{b}</td><td>{c}</td><td><span class='sev {s}'>{d}</span></td><td>{f}</td><td>{g}</td></tr>" for a,b,c,d,s,f,g in rr)
    return f"<div class='tbl-wrap' tabindex='0' role='region' aria-label='TBLLABEL'><table class='tbl'><caption>Реестр замечаний к РД · демонстрационный объект</caption><thead><tr><th class='n'>№</th><th>Лист</th><th>Суть замечания</th><th>Важность</th><th>Если не исправить</th><th>Что сделать</th></tr></thead><tbody>{rows}</tbody></table></div>"

VOR = [(1,"Разработка грунта экскаватором в отвал","м³",1386,"КЖ-02","(24,6+2·1,0)×(18,2+2·1,0)×2,58 = 1386",1520,620),
 (2,"Песчаная подготовка t=100 мм","м³",53.7,"КЖ-02","26,6×20,2×0,10 = 53,7",54,1850),
 (3,"Бетонная подготовка B7,5 t=100 мм","м³",44.8,"КЖ-02","24,6×18,2×0,10 = 44,8",44.8,7400),
 (4,"Фундаментная плита B25 t=600 мм","м³",268.6,"КЖ-03","24,6×18,2×0,60 = 268,6",281,12900),
 (5,"Арматура фундаментной плиты A500C","т",32.2,"КЖ-04","по спецификации КЖ-04, поз. 1–6",36.5,98000),
 (6,"Монолитные стены B25","м³",412.3,"КЖ-06…09","длины стен × высота × толщина − проёмы",428,15600),
 (7,"Монолитные перекрытия B25 t=200 мм","м³",440.1,"КЖ-10…13","5×(24,6×18,2−7,6)×0,20 = 440,1",443,14800),
 (8,"Арматура стен и перекрытий A500C","т",86.4,"КЖ-14…17","по спецификациям листов",86.4,98000),
 (9,"Кладка наружных стен D500 t=300","м³",318.5,"АР-05…09","периметр × высота × 0,3 − окна 214 м²",342,8900),
 (10,"Перегородки ПГП t=80","м²",1874,"АР-05…09","длина по планам × 2,7 − двери",1874,1650),
 (11,"Утепление фасада минплитой t=150","м²",1462,"АР-12…14","площадь фасадов − проёмы",1590,2450),
 (12,"Оконные блоки ПВХ","м²",214,"АР-18","по спецификации заполнения проёмов",214,9800),
 (13,"Кровля из ПВХ-мембраны","м²",447.7,"АР-15","24,6×18,2 = 447,7",470,3100),
 (14,"Стяжка ЦПС t=50 мм","м²",1980,"АР-05…09","площадь по экспликации",2045,980)]
def fnum(v):
    s = f"{v:,.1f}".replace(",", " ").replace(".", ",")
    return s[:-2] if s.endswith(",0") else s
def vor_table(ids=None):
    rows = ""; tot = 0
    for no,name,u,d,src,how,g,p in VOR:
        dv = (g-d)/d; over = max(0,(g-d)*p); tot += over
        if ids and no not in ids: continue
        hl = " class='hl'" if dv > .03 else ""
        rows += f"<tr{hl}><td class='n'>{no}</td><td>{name}<span class='f'>{how}</span></td><td>{u}</td><td class='n'>{fnum(d)}</td><td>{src}</td><td class='n'>{fnum(g)}</td><td class='n{' dv' if dv>.03 else ''}'>{'+' if dv>0 else ''}{fnum(round(dv*100,1))}%</td><td class='n'>{(fnum(round(over))+' ₽') if over else '—'}</td></tr>"
    foot = f"<tfoot><tr><td></td><td colspan='6'>Итого завышение по 14 позициям</td><td class='n'>{fnum(round(tot))} ₽</td></tr></tfoot>" if not ids else ""
    return f"<div class='tbl-wrap' tabindex='0' role='region' aria-label='TBLLABEL'><table class='tbl'><caption>Ведомость объёмов и сверка со сметой подрядчика · демонстрационный объект</caption><thead><tr><th class='n'>№</th><th>Наименование / как посчитано</th><th>Ед.</th><th class='n'>По РД</th><th>Лист</th><th class='n'>В смете</th><th class='n'>Откл.</th><th class='n'>Переплата</th></tr></thead><tbody>{rows}</tbody>{foot}</table></div>"

def docs_block(R):
    return f"""<div class="free">
  <div class="card hot">
   <span class="badge" style="align-self:flex-start;background:rgba(240,120,24,.15);border-color:rgba(240,120,24,.4);color:#F6A35C">Без оплаты</span>
   <h3>Проверим <em>10 листов</em> вашего проекта бесплатно</h3>
   <ul class="list"><li>смета, КС-2, ВОР, РД или документация ПНР</li><li>покажем найденные ошибки и расхождения</li><li>NDA — до передачи документов</li><li>понравится — первый заказ со скидкой 20%</li></ul>
   <div class="btns" style="margin-top:auto"><a class="btn btn-primary" href="#contact" data-service="free" data-goal="cta_free_block">Оставить заявку</a><a class="btn btn-line" href="{WA_FREE}" target="_blank" rel="noopener">WhatsApp</a></div>
  </div>
  <div class="card doc">
   <a class="pv" href="{R}media/primer-otcheta.pdf" target="_blank" rel="noopener" data-viewer="0"><img src="{R}media/primer-otcheta.jpg" alt="Первая страница примера отчёта о проверке сметы и РД" loading="lazy" width="112" height="158"><div><span class="badge n">PDF · 3 страницы</span><h3>Пример отчёта о проверке сметы и РД</h3><p>Итог, ведомость объёмов со ссылками на листы, реестр замечаний. Условный объект.</p></div></a>
   <a class="btn btn-line btn-sm" href="{R}media/primer-otcheta.pdf" target="_blank" rel="noopener" data-viewer="0">Листать пример отчёта</a>
  </div>
  <div class="card doc">
   <a class="pv" href="{R}media/chek-list-ks2.pdf" target="_blank" rel="noopener"><img src="{R}media/chek-list-ks2.jpg" alt="Чек-лист: 20 проверок КС-2 перед подписанием" loading="lazy" width="112" height="158"><div><span class="badge n">PDF · чек-лист</span><h3>20 проверок КС-2 перед подписанием</h3><p>Реквизиты, объёмы, расценки, коэффициенты, итоги. Распечатайте и проверяйте акты сами.</p></div></a>
   <a class="btn btn-line btn-sm" href="{R}media/chek-list-ks2.pdf" target="_blank" rel="noopener" download>Скачать чек-лист</a>
  </div>
 </div>"""

TRUST = [("doc","Работаем по договору","Договор возмездного оказания услуг и Задание на каждый заказ: состав, срок, стоимость и формат результата.","Договор, п. 1.2"),
 ("lock","NDA до передачи документов","Документы используем только для вашего заказа. По запросу удаляем исходные данные после подписания акта.","NDA; Договор, п. 6.4"),
 ("redo","Исправляем свои ошибки бесплатно","Замечания, вызванные нашей ошибкой, устраняем без доплаты в течение 1–3 рабочих дней.","Договор, п. 4.3"),
 ("eye","Каждую позицию проверяет инженер","ИИ выполняет черновую работу. Все результаты до передачи проходят проверку инженером.","Договор, п. 2.4"),
 ("scale","Честные границы ответственности","Результат — информационно-аналитический. Мы не проектировщик и не экспертиза; решения принимает заказчик.","Договор, пп. 1.3, 5.2–5.4"),
 ("shield","ИИ без утечек данных","Облачные и ИИ-сервисы — только с вашего согласия в Задании и без использования данных для обучения моделей.","Договор, п. 6.2")]
def trust_block(R):
    cards = "".join(f"<div class='card'><div class='ic'>{ico(i,22)}</div><h3>{t}</h3><p>{d}</p><span class='src'>{s}</span></div>" for i,t,d,s in TRUST)
    return f"<div class='g3 trust'>{cards}</div>"

FAQ = [("А если ИИ ошибётся?","ИИ делает только черновик. Каждую позицию проверяет инженер, у каждой цифры — лист и формула. Замечания, вызванные нашей ошибкой, устраняем бесплатно — это закреплено в договоре."),
 ("Как с конфиденциальностью?","Подписываем NDA до передачи документов. Файлы используем только для вашего заказа, по запросу удаляем после подписания акта. Использование облачных и ИИ-сервисов согласуется в Задании."),
 ("В каком виде присылать документы?","PDF (лучше векторный), DWG, IFC, сканы, Excel-сметы. Для оценки достаточно оглавления комплекта."),
 ("Сколько стоит и как платить?","Цена — за листы, позиции или акты, см. тарифы. Работаем по договору: предоплата 50%, остальное — после подписания акта. Первый заказ −20%."),
 ("Можно сначала попробовать?","Да. Проверим 10 листов бесплатно — вы увидите формат и качество до заказа."),
 ("Вы выезжаете на объект и проводите испытания ПНР?","Нет. Мы работаем только с документами: вы присылаете данные измерений и испытаний, а мы оформляем протоколы, технический отчёт и программу ПНР, проверяем документы подрядчика. Испытания на объекте выполняет ваша бригада или лаборатория, она же подписывает протоколы."),
 ("Ваш отчёт заменяет экспертизу или технадзор?","Нет. Результат носит информационно-аналитический характер и предназначен для ваших специалистов. Мы не вносим изменения в проектную документацию и не выдаём заключений экспертизы; окончательные решения принимает заказчик."),
 ("Как передать большой объём документов?","Ссылкой на облако (Яндекс Диск, Mail.ru Облако, Google Drive) или архивом в WhatsApp, Telegram или на почту."),
 ("Работаете с объектами в других регионах?","Да. Работаем удалённо по всей России, в том числе с объектами нефтегаза и Крайнего Севера."),
 ("Вы заменяете ПТО?","Нет. Мы снимаем с ПТО рутину в пиковые моменты, чтобы ваши инженеры занимались площадкой.")]
def faq_block(items=FAQ):
    return "<div class='faq'>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items) + "</div>"
def faq_ld(items=FAQ):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}

def tiers_block(R, full=False):
    def items(keys, extra=()):
        li = "".join(f"<li><span>{n}</span><b>{p}</b></li>" for n,p in extra)
        li += "".join(f"<li><span>{SV[k]['name']}</span><b>{SV[k]['price']}</b></li>" for k in keys)
        return f"<ul class='items'>{li}</ul>"
    fr = [(f["name"], f["price"]) for f in D["free"]]
    T = [("START","Первичная диагностика","Проверка документов перед решением: стоит ли подписывать смету или акт и где основные риски.", items(["smeta","versions"], fr), "Результат: краткий реестр расхождений и рекомендация по дальнейшей проверке.", "free", ""),
         ("BUSINESS","Комплексная проверка","Полная проверка смет, ВОР, КС-2 и рабочей документации по объекту или этапу.", items(["vor","smeta","rd","spec","isp","abon"]), "Результат: Excel-ведомость с листами и формулами, реестр замечаний, отчёт в PDF.", "vor", "feat"),
         ("INDUSTRIAL","Промышленные объекты и ПНР","Инженерная документация, электрика и документация ПНР для промышленных и нефтегазовых объектов.", items(["pnr","isp","excel"], [("Проверка протоколов и отчётов подрядчика","по расчёту")]), "Результат: протоколы, технический отчёт, программа ПНР, реестр замечаний к документации подрядчика.", "pnr", "")]
    cards = ""
    for code,h,p,it,res,svc,cls in T:
        tag = "<span class='badge tag'>Чаще всего выбирают</span>" if False else ""
        cards += f"<div class='card tier {cls}'>{tag}<span class='code'>{code}</span><h3>{h}</h3><p>{p}</p>{it}<div class='res'>{res}</div><a class='btn {'btn-primary' if cls else 'btn-dark'}' href='#contact' data-service='{svc}' data-goal='tier_{code.lower()}'>Запросить оценку</a></div>"
    note = "<p class='small muted' style='margin-top:18px'>Цены указаны «от» и взяты из действующего прайса. Итог зависит от сложности объекта, срочности и качества исходных данных — точную сумму и срок называем до начала работ и фиксируем в Задании к договору.</p>"
    return f"<div class='tiers'>{cards}</div>{note}"

def services_cards(R):
    prices = {"smety-vor": SV["vor"]["price"], "ks2": SV["smeta"]["price"], "rd": SV["rd"]["price"], "pnr": SV["pnr"]["price"], "industrial": "по прайсу и расчёту"}
    desc = {"smety-vor":"Считаем объёмы по чертежам и сверяем со сметой подрядчика. У каждой цифры — лист проекта и формула.",
            "ks2":"Проверяем акты подрядчика до подписания: объёмы, нарастающий итог, расценки, коэффициенты, арифметику.",
            "rd":"Находим нестыковки между разделами, собираем спецификации, сравниваем версии, готовим исполнительную.",
            "pnr":"По вашим данным измерений оформляем протоколы, технический отчёт и программу ПНР. Проверяем документы подрядчика.",
            "industrial":"Цеха, котельные, кустовые площадки, УКПГ, ДНС, объекты Крайнего Севера — полный комплект документации."}
    return "<div class='g3'>" + "".join(f"<a class='card svc' href='{R}{s}/'><span class='ic'>{ico(i,28)}</span><h3>{t}</h3><p>{desc[s]}</p><span class='meta'><b>{prices[s]}</b><span class='go'>Подробнее</span></span></a>" for s,t,_,i in SERVICES_NAV) + \
        f"<a class='card svc' href='{R}cases/' style='background:var(--surface2)'><span class='ic'>{ico('eye',28)}</span><h3>Кейсы и примеры работ</h3><p>Пример отчёта, Excel-ведомость, реестр замечаний и проверка чертежей на демонстрационном объекте.</p><span class='meta'><b>PDF · XLSX</b><span class='go'>Смотреть</span></span></a></div>"

OBJS = [("home","Жилые здания","Многоквартирные и малоэтажные дома, реконструкция и капремонт."),
 ("build","Общественные и нежилые","Офисы, торговля, школы, детские сады, больницы, спорт, административные здания."),
 ("plant","Промышленные объекты","Цеха, склады, производственные базы, котельные, ангары, АБК."),
 ("oil","Нефть и газ","Кустовые площадки, УКПГ, ДНС, вахтовые посёлки, инфраструктура месторождений."),
 ("snow","Крайний Север","ЯНАО и северные регионы: свайные фундаменты, мерзлота, термостабилизация, северное исполнение."),
 ("net","Инфраструктура и сети","Наружные сети, дороги и площадки, электро-, тепло-, водоснабжение и канализация.")]
def objs_block(items=OBJS):
    return "<div class='objs'>" + "".join(f"<div>{ico(i,34)}<h3>{t}</h3><p>{d}</p></div>" for i,t,d in items) + "</div>"

def steps_block(dark=True):
    P = [("Присылаете задачу","Оглавление комплекта или фото листов. Через 2 часа — цена, срок и список того, что нужно от вас."),
         ("Договор, NDA, Задание","Фиксируем состав работ, срок, стоимость и формат результата. Предоплата 50%."),
         ("ИИ + инженер","ИИ делает черновой подсчёт и сверку. Инженер проверяет каждую позицию по листам и спецификациям."),
         ("Сдаём результат","Excel с листом и формулой у каждой цифры, реестр замечаний, отчёт. Акт — замечания — исправление.")]
    return f"<div class='steps{'' if dark else ' light-steps'}'>" + "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a,b in P) + "</div>"

def videos(R, which=("kto-my","razbor","pnr")):
    T = {"kto-my":"Кто мы и как работаем","razbor":"Откуда в смете лишние метры","pnr":"Документация ПНР: от данных до техотчёта"}
    return "<div class='vids'>" + "".join(f"<figure><video src='{R}media/{v}.mp4' poster='{R}media/{v}.jpg' controls playsinline preload='none' aria-label='{T[v]}'></video><figcaption>{T[v]}</figcaption></figure>" for v in which) + "</div>"

def sec(content, cls="", id_=""):
    return f"<section{f' class={chr(39)}{cls}{chr(39)}' if cls else ''}{f' id={chr(39)}{id_}{chr(39)}' if id_ else ''}><div class='wrap'>{content}</div></section>"
def shead(eyebrow, h, lead="", right=""):
    return f"<div class='sec-head'><div><div class='eyebrow'>{eyebrow}</div><h2>{h}</h2>{f'<p class=lead>{lead}</p>' if lead else ''}</div>{right}</div>"

# ==================== PAGES ====================
KPI_ICONS = {
 "rub": "<svg viewBox='0 0 48 48' fill='none' stroke='currentColor' stroke-width='2.4' stroke-linecap='round' aria-hidden='true'><rect x='5' y='9' width='38' height='30' rx='4'/><path d='M20 31V17h6a4 4 0 0 1 0 8h-8M17 28h10'/></svg>",
 "list": "<svg viewBox='0 0 48 48' fill='none' stroke='currentColor' stroke-width='2.4' stroke-linecap='round' aria-hidden='true'><rect x='9' y='5' width='30' height='38' rx='3'/><path d='M16 15h16M16 23h16M16 31h10'/></svg>",
 "alert": "<svg viewBox='0 0 48 48' fill='none' stroke='currentColor' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><path d='M24 6 44 40H4z'/><path d='M24 19v10M24 34v1'/></svg>",
 "eng": "<svg viewBox='0 0 48 48' fill='none' stroke='currentColor' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><path d='M10 26a14 14 0 0 1 28 0'/><path d='M7 26h34v4H7z'/><path d='M20 13v-3h8v3'/><path d='m17 38 5 4 9-10'/></svg>",
}
def demo_total():
    return round(sum(max(0,(g-d)*p) for _,_,_,d,_,_,g,p in VOR))

def p_home():
    R = ""
    tot = demo_total()
    hero = f"""<section class="hero2"><div class="bgimg" aria-hidden="true"></div><div class="photo" role="img" aria-label="Иллюстрация: инженер с планшетом на промышленном объекте"></div><div class="wrap">
 <div class="txt">
  <div class="eyebrow">Industrial Intelligence · ИИ + инженер</div>
  <h1>Инженерный контроль.<br>Точность в&nbsp;цифрах. <em>Защита бюджета.</em></h1>
  <p class="lead">Проверяем сметы, объёмы работ, КС-2 и рабочую документацию. Готовим техническую документацию ПНР для строительных и промышленных объектов.</p>
  <div class="btns"><a class="btn btn-primary" href="#diag" data-goal="cta_free_hero">Проверить 10 листов бесплатно</a><a class="btn btn-line" href="media/primer-otcheta.pdf" target="_blank" rel="noopener" data-viewer="0" data-goal="cta_report_hero">Посмотреть пример отчёта</a></div>
  <p class="offer"><b>Первый заказ — скидка 20%</b><span>NDA до передачи документов · цена и срок за 2 часа</span></p>
 </div>

</div></section>"""
    K = [("rub", f"<b data-count='{tot}' data-suf=' ₽'>{fnum(tot)} ₽</b>", "найдено завышение объёмов"),
         ("list", "<b data-count='14'>14</b>", "позиций ВОР сверено со сметой"),
         ("alert", "<b data-count='8'>8</b>", "позиций с отклонением более 3%"),
         ("eng", "<b data-count='100' data-suf='%'>100%</b>", "позиций проверяет инженер")]
    kstrip = "<section class='kstrip' aria-label='Показатели демонстрационного кейса'><div class='wrap'>" + "".join(f"<div class='k'>{KPI_ICONS[i]}<div>{b}<span>{t}</span></div></div>" for i,b,t in K) + \
             "<div class='note'>Первые три показателя — демонстрационный объект, условные данные · <a href='cases/' style='color:#AEBBCB'>как считали</a></div></div></section>"
    D3 = [("smety-vor","01","dir-smeta","Проверка смет и ВОР","Считаем объёмы по чертежам и сверяем со сметой подрядчика. У каждой цифры — лист проекта и формула.",SV["vor"]["price"]),
          ("ks2","02","dir-ks2","Проверка КС-2","Проверяем акты до подписания: объёмы, нарастающий итог, расценки, коэффициенты, арифметика.",SV["smeta"]["price"]),
          ("pnr","03","dir-pnr","Электрика и документация ПНР","По вашим данным оформляем протоколы, технический отчёт и программу ПНР. Проверяем документы подрядчика.",SV["pnr"]["price"])]
    dirs = "<div class='dirs'>" + "".join(f"<a class='dir' href='{h}/'><span class='im'><img src='media/ill/{im}.svg' alt='' width='800' height='500' loading='lazy'></span><span class='bd'><span class='no'>{n}</span><h3>{t}</h3><p>{d}</p><span class='more'><span>Подробнее</span><b>{pr}</b></span></span></a>" for h,n,im,t,d,pr in D3) + "</div>"
    subl = f"<div class='sublinks'><a href='rd/'>{ico('draw',18)}Инженерная документация и РД</a><a href='industrial/'>{ico('oil',18)}Промышленные и нефтегазовые объекты</a><a href='cases/'>{ico('eye',18)}Кейсы и примеры работ</a><a href='tarify/'>{ico('xls',18)}Тарифы</a></div>"
    services = sec(shead("Направления","Три ключевых направления","Весь спектр работ с проектной, рабочей, сметной и исполнительной документацией: КЖ, КМ, КР, АР, ОВ, ВК, ЭОМ, СС, ТХ, НВК, ГП, наружные сети. Исходники — PDF, DWG, IFC, сканы, Excel.", "<a class='btn btn-line' href='tarify/'>Все услуги и цены</a>") + dirs + subl, "", "services")
    WHY = [("draw","Лист и формула у каждой цифры"),("eye","Каждую позицию проверяет инженер"),("lock","NDA до передачи документов"),("redo","Свои ошибки исправляем бесплатно — п. 4.3 договора"),("clock","Цена и срок — за 2 часа")]
    why = f"""<section class="dark grid-bg" id="how"><div class="wrap"><div class="why">
 <div><div class="eyebrow">Почему выбирают нас</div><h2>Почему выбирают PROSTEPANOV ENGINEERING AI</h2><p class="lead" style="color:#C9D3E0">ИИ снимает рутину — инженер отвечает за результат. Вы получаете отчёт, который можно проверить по каждому листу.</p>
  <div class="btns"><a class="btn btn-primary" href="media/primer-otcheta.pdf" target="_blank" rel="noopener" data-viewer="0">Листать пример отчёта</a><a class="btn btn-line" href="media/demo-vor.xlsx" download>Excel-ведомость</a></div></div>
 <div class="feat">{''.join(f"<div>{ico(i,34)}<span>{t}</span></div>" for i,t in WHY)}</div>
 <a class="stack" href="media/primer-otcheta.pdf" target="_blank" rel="noopener" data-viewer="0" aria-label="Открыть пример отчёта для просмотра">{''.join(f"<img src='media/primer-p{i}.jpg' alt='' width='397' height='562' loading='lazy'>" for i in (1,2,3))}<span class="lbl">{ico('eye',18)} Пример отчёта · 3 стр.</span></a>
</div>
<div style="margin-top:64px">{steps_block()}</div>
<div class='flow'><span>ИИ считает</span><i>→</i><span><em>Инженер проверяет</em></span><i>→</i><span>Вы получаете Excel с листом и формулой у каждой цифры</span></div>
</div></section>"""
    opts = "".join(f"<option value='{t}'{' selected' if k=='free' else ''}>{t}</option>" for k,t in SERVICE_OPTS)
    diag = f"""<section class="diag bg-grey" id="diag" style="padding-top:56px"><div class="wrap"><div class="box">
 <div class="ico">{ico('eye',30)}</div>
 <div><h3>Бесплатная диагностика</h3><p>Проверим до 10 листов вашего проекта и покажем найденные ошибки. Без оплаты и обязательств.</p></div>
 <form class="diag-form" novalidate aria-label="Бесплатная диагностика">
  <label class="sr" for="dg-s">Направление</label><select id="dg-s" name="service">{opts}</select>
  <label class="sr" for="dg-c">Телефон или e-mail</label><input id="dg-c" name="contact" type="text" maxlength="120" autocomplete="tel" placeholder="Телефон или e-mail" required>
  <button class="btn btn-primary" type="submit" style="height:52px">Получить диагностику</button>
  <div class="hp" aria-hidden="true"><label for="dg-w">Не заполняйте</label><input id="dg-w" name="website" tabindex="-1" autocomplete="off"></div>
  <div class="meta"><label><input type="checkbox" name="consent"> Согласен с <a href="privacy/" target="_blank" rel="noopener">политикой конфиденциальности</a></label><span>Откроется WhatsApp с готовым сообщением · NDA — до передачи документов</span></div>
  <div class="fstatus" role="status" aria-live="polite"></div>
 </form>
</div></div></section>"""
    O = [("obj-oil","Нефтегазовые объекты","кустовые площадки, УКПГ, ДНС"),("obj-plant","Промышленные предприятия","цеха, котельные, производственные базы"),
         ("obj-power","Энергетика и электросети","ТП, КТП, ВЛ и КЛ, электроснабжение"),("obj-infra","Инфраструктура и сети","мосты, дороги, наружные сети")]
    objs = sec(shead("Сложные объекты","Работаем со сложными объектами","Промышленность, нефтегаз, энергетика и Крайний Север — а также жилые и общественные здания любой этажности.", "<a class='btn btn-line' href='industrial/'>Промышленность и нефтегаз</a>") +
               "<div class='objs2'>" + "".join(f"<a class='ocard' href='industrial/'><img src='media/ill/{im}.svg' alt='' width='800' height='500' loading='lazy'><b>{t}<small>{d}</small></b></a>" for im,t,d in O) +
               f"<div class='cta-card'>{ico('snow',40)}<b>Объект на Крайнем Севере или нестандартная задача?</b><a class='btn btn-primary btn-sm' href='#contact' data-service='quote' data-goal='cta_objects'>Обсудить объект</a></div></div>", "", "objects")
    founder = sec(f"""<div class="founder"><div class="ph"><img src="media/rukovoditel.jpg" alt="{BOSS}" width="900" height="1350" loading="lazy"></div>
 <div><div class="eyebrow">Руководитель</div><h2 style="margin-bottom:22px">Лично отвечаю за договор, сроки и качество</h2>
  <blockquote>Наша задача — чтобы вы подписывали сметы и акты, понимая каждую цифру. Поэтому у каждой позиции — лист проекта и формула, а свои ошибки мы исправляем бесплатно.</blockquote>
  <div class="sig"><b>{BOSS}</b><span>Руководитель PROSTEPANOV ENGINEERING AI · Кемерово, работаем по всей России</span></div>
  <div class="btns" style="margin-top:26px"><a class="btn btn-wa" href="{WA_HELLO}" target="_blank" rel="noopener">Написать в WhatsApp</a><a class="btn btn-line" href="tel:+{PHONE}">{PHONE_H}</a><a class="btn btn-line" href="about/">О компании</a></div></div></div>""", "", "about")
    tiers = sec(shead("Тарифы","Три уровня работы с документацией","Начните с бесплатной диагностики — и переходите к комплексной проверке, когда увидите результат.", f"<a class='btn btn-line' href='tarify/'>Все тарифы</a>") + tiers_block(R), "bg-grey", "tiers")
    case = sec(shead("Доказательная база","Пример: жилой дом, 5 этажей","Демонстрационный кейс на условном объекте: разделы КЖ и АР, 40 листов, смета подрядчика — 14 позиций ВОР. Так выглядит результат нашей работы.", "<a class='btn btn-line' href='cases/'>Все примеры</a>") +
      f"""<div class="case"><div class="card bars"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center"><b>Объёмы: по проекту и в смете подрядчика</b><span class="badge">Демо · условные данные</span></div>{bars_block()}<div class="legend"><span><i style="background:#8A97A8"></i>по рабочей документации</span><span><i style="background:var(--or)"></i>в смете подрядчика</span></div></div>
      <div style="display:grid;gap:16px">{report_panel()}
       <div class="demo-note"><span>Все цифры условные: демонстрационный объект, не реальный заказ. <a class="link" href="media/primer-otcheta.pdf" target="_blank" rel="noopener" data-viewer="0">Отчёт</a> · <a class="link" href="media/demo-vor.xlsx" download>Excel-ведомость</a></span></div></div></div>""", "", "case")
    free = sec(shead("Бесплатно","Попробуйте до заказа","Посмотрите, как выглядит наш результат, и проверьте нас на своём объекте — без оплаты и обязательств.") + docs_block(R), "bg-grey", "free")
    trust = sec(shead("Доверие","Работаем официально — условия закреплены в договоре","Ниже — не обещания, а пункты нашего типового договора и NDA. Проект договора отправим до начала работ.", "<a class='btn btn-line' href='about/#principles'>Порядок работы</a>") + trust_block(R), "", "trust")
    prices = sec(shead("Цены","Открытые цены","Публикуем открыто, чтобы вы могли прикинуть бюджет до разговора. Точную цену называем за 2 часа по оглавлению комплекта.", "<a class='btn btn-line' href='tarify/'>Тарифы подробно</a>") + price_table(["vor","smeta","rd","spec","versions","isp","pnr","excel","abon"], free=True) + terms(), "bg-grey", "prices")
    vid = sec(shead("Видео","Коротко — в видео","По 15–18 секунд: кто мы, как находим лишние объёмы и как готовим документацию ПНР.") + videos(R), "", "video")
    faq = sec(shead("FAQ","Частые вопросы") + faq_block(), "bg-grey", "faq")
    body = hero + kstrip + services + why + diag + objs + founder + case + tiers + free + trust + prices + vid + faq + form_block(R)
    return page(R, "", "PROSTEPANOV ENGINEERING AI — проверка смет, ВОР, КС-2, РД и документация ПНР",
                "Инженерный контроль документации: проверка смет, ВОР, КС-2 и рабочей документации, техническая документация ПНР. ИИ + проверка инженером. Кемерово, работаем по всей России. 10 листов — бесплатно.",
                "home", body, [faq_ld()]).replace('<link rel="preload" href="assets/fonts', '<link rel="preload" as="image" href="media/hero-engineer.webp" media="(min-width: 981px)">\n<link rel="preload" as="image" href="media/hero-engineer.jpg" media="(max-width: 980px)">\n<link rel="preload" href="assets/fonts', 1)

def p_smety():
    R = "../"; s = "smety-vor"
    body = page_hero(R, [("Главная",""),("Проверка смет и ВОР",None)], "Услуга · сметы и ВОР", "Проверка смет и подсчёт объёмов (ВОР)",
       "Считаем объёмы по чертежам и сверяем их со сметой подрядчика. У каждой цифры — лист проекта и формула подсчёта, поэтому любой специалист перепроверит расчёт за минуту.")
    body += sec(f"""<div class="g2" style="align-items:center;gap:48px"><div>{shead('Метод','Как мы считаем объёмы','')}
       <ul class="list"><li>Подсчёт по каждому листу: размеры, привязки, спецификации, ведомости</li><li>Учёт проёмов, ниш, пересечений конструкций и нахлёстов</li><li>Сверка с объёмами подрядчика — отклонения выше 3% подсвечиваются</li><li>Переплата в рублях по расценкам сметы — по каждой позиции</li><li>Допущения и спорные места выписываются отдельно</li></ul>
       <div class="btns" style="margin-top:24px"><a class="btn btn-dark" href="#contact" data-service="vor">Запросить оценку</a><a class="btn btn-line" href="{R}media/demo-vor.xlsx" download>Скачать пример Excel</a></div></div>{WALL_SVG}</div>""")
    body += sec(shead("Пример","Фрагмент ведомости: как выглядит результат","Демонстрационный объект. Полная ведомость на 14 позиций — в Excel и PDF-отчёте.") + vor_table([1,4,5,9,11]) +
       f"<p class='small muted' style='margin-top:12px'>Подсвечены позиции с отклонением более 3%. <a class='link' href='{R}cases/#vor'>Полная ведомость</a></p>", "bg-grey")
    body += sec(shead("Результат","Что вы получаете") + "<div class='g4'>" + "".join(f"<div class='card svc'><span class='ic'>{ico(i,26)}</span><h3>{t}</h3><p>{d}</p></div>" for i,t,d in [
        ("xls","Excel-ведомость","Лист проекта и формула у каждой позиции; всё пересчитывается."),("act","Реестр расхождений","Позиции с отклонениями и сумма переплаты в рублях."),
        ("doc","Отчёт в PDF","Итог, ключевые находки, рекомендации — для руководителя."),("mail","Обоснование для подрядчика","По запросу — проект письма с аргументами по каждой позиции.")]) + "</div>")
    body += sec(shead("Цены","Стоимость") + price_table(["vor","smeta","versions"]) + terms())
    body += cta_band(R) + form_block(R, default="vor")
    return page(R, s+"/", "Проверка смет и подсчёт объёмов (ВОР) — PROSTEPANOV ENGINEERING AI",
        "Подсчёт объёмов работ по чертежам и проверка смет подрядчика: ВОР в Excel с листом и формулой у каждой позиции, реестр расхождений и сумма переплаты. От 1 200 ₽/лист.", s, body,
        [crumbs_ld([("Главная",""),("Проверка смет и ВОР",s+"/")])])

KS2 = [("Реквизиты и основание",["Договор и объект — как в договоре","Отчётный период не пересекается с прошлыми актами","У подписантов есть полномочия","Каждая работа есть в договорной смете или допсоглашении"]),
 ("Объёмы",["Объём не больше, чем по РД и ВОР","Нарастающий итог не выходит за проектный объём","Объёмы подтверждены исполнительными схемами и журналами","На скрытые работы есть АОСР","Нет «авансовых» объёмов","Нет повторов в этом и прошлых актах"]),
 ("Расценки и коэффициенты",["Расценки по смете, без замены на более дорогие","Коэффициенты — только предусмотренные договором","Индексы и цены — за нужный период и регион","Давальческие материалы не в стоимости подрядчика","Нет двойного учёта материалов","Накладные и прибыль — по нормативу"]),
 ("Арифметика и итоги",["Объём × цена = сумма в каждой строке","Итоги по разделам и акту пересчитаны","НДС, удержания, зачёт аванса — по договору","КС-3 совпадает с КС-2"])]
def p_ks2():
    R = "../"; s = "ks2"
    body = page_hero(R, [("Главная",""),("Проверка КС-2",None)], "Услуга · акты КС-2", "Проверка КС-2 до подписания",
       "Проверяем акты выполненных работ подрядчика: объёмы против РД и ВОР, нарастающий итог, расценки, коэффициенты и арифметику. Вы подписываете акт, понимая каждую цифру.")
    n = 0; groups = ""
    for g, items in KS2:
        li = ""
        for it in items:
            n += 1; li += f"<li><span class='num'>{n:02d}</span> {it}</li>"
        groups += f"<div class='card' style='padding:26px'><h3 style='margin-bottom:12px'>{g}</h3><ul class='list' style='list-style:none'>{li}</ul></div>"
    groups = groups.replace("<ul class='list' style='list-style:none'>", "<ul style='list-style:none;padding:0;margin:0;display:grid;gap:10px'>")
    body += sec(shead("Методика","20 проверок, которые мы делаем по каждому акту","Тот же чек-лист можно скачать и использовать в своей работе.", f"<a class='btn btn-line' href='{R}media/chek-list-ks2.pdf' target='_blank' rel='noopener' download>Скачать чек-лист (PDF)</a>") + f"<div class='g2'>{groups}</div>")
    body += sec(shead("Типовые находки","Что чаще всего находим в актах","Типы расхождений, которые проверка выявляет в первую очередь. Конкретные суммы зависят от объекта.") +
       "<div class='g3'>" + "".join(f"<div class='callout'><b>{t}</b><p>{d}</p></div>" for t,d in [
        ("Объём больше проектного","Площади без вычета проёмов, длины с запасом, «круглые» объёмы без расчёта."),("Нарастающий итог превышен","По сумме всех актов объём уже вышел за проект — видно только при сверке с прошлыми КС-2."),
        ("Необоснованные коэффициенты","Зимнее удорожание, стеснённость, индексы не того периода или не предусмотренные договором."),("Повторы позиций","Одна и та же работа в разных разделах акта или в разных отчётных периодах."),
        ("Давальческие материалы","Материал заказчика включён в стоимость подрядчика."),("Нет исполнительной","Скрытые работы без АОСР, объёмы без исполнительных схем.")]) + "</div>", "bg-grey")
    body += sec(f"""<div class="g2" style="gap:48px;align-items:start"><div>{shead('Результат','Что вы получаете','')}<ul class="list check"><li>Реестр расхождений по каждой позиции акта: объём, расценка, сумма</li><li>Сверка нарастающего итога с проектными объёмами</li><li>Сумма к снятию с обоснованием и ссылками на листы РД</li><li>Перечень недостающей исполнительной документации</li><li>Проект мотивированного отказа или письма подрядчику — по запросу</li></ul></div>
      <div>{shead('Цены','Стоимость','')}{price_table(['smeta','vor'])}<p class="small muted" style="margin-top:12px">Срок проверки акта — от 1 рабочего дня, зависит от числа позиций и наличия ВОР.</p></div></div>""")
    body += cta_band(R, "Пришлите акт на проверку", "Первые 10 листов — бесплатно. Проверим до того, как вы подпишете.") + form_block(R, default="smeta")
    return page(R, s+"/", "Проверка КС-2 подрядчика до подписания — PROSTEPANOV ENGINEERING AI",
        "Проверка актов КС-2 и КС-3: объёмы против РД и ВОР, нарастающий итог, расценки, коэффициенты, давальческие материалы, арифметика. Реестр расхождений и сумма к снятию. Чек-лист 20 проверок — бесплатно.", s, body,
        [crumbs_ld([("Главная",""),("Проверка КС-2",s+"/")])])

def p_rd():
    R = "../"; s = "rd"
    body = page_hero(R, [("Главная",""),("Инженерная документация и РД",None)], "Услуга · рабочая документация", "Инженерная документация и рабочая документация",
       "Находим ошибки и нестыковки между разделами РД до выхода на площадку, собираем спецификации под закупку, сравниваем версии и готовим исполнительную документацию.")
    body += sec(shead("Направления","Что входит") + "<div class='g4'>" + "".join(f"<div class='card svc'><span class='ic'>{ico(i,26)}</span><h3>{SV[k]['name']}</h3><p>{SV[k]['desc']}</p><span class='meta'><b>{SV[k]['price']}</b><span class='muted'>{SV[k]['term']}</span></span></div>" for k,i in [("rd","draw"),("spec","doc"),("versions","redo"),("isp","act")]) + "</div>")
    body += sec(f"""<div class="g2" style="gap:48px;align-items:center"><div>{shead('Пример проверки чертежей','Как мы находим нестыковки между разделами','')}
       <p class="muted">Сопоставляем листы разных разделов: планы АР с конструкциями КЖ, отметки на разрезах, спецификации с ведомостями. Каждое расхождение попадает в реестр с важностью, последствиями и предложением.</p>
       <ul class="list"><li>Проёмы, отверстия и закладные: АР ↔ КЖ ↔ ОВ/ВК/ЭОМ</li><li>Отметки, высоты, привязки на планах и разрезах</li><li>Спецификации против ведомостей расхода и чертежей</li><li>Экспликации, площади, узлы и недостающие детали</li></ul></div>{drawing_check_svg()}</div>""", "bg-grey")
    body += sec(shead("Реестр замечаний","Как выглядит реестр замечаний к РД","Готов к отправке проектировщику: лист, суть, важность, последствия, что сделать.") + remarks_table() +
       f"<p class='small muted' style='margin-top:12px'>Демонстрационный объект. Реестр также доступен в <a class='link' href='{R}media/demo-vor.xlsx' download>Excel</a>.</p>")
    body += sec(shead("Цены","Стоимость") + price_table(["rd","spec","versions","isp"]) + terms(), "bg-grey")
    body += cta_band(R) + form_block(R, default="rd")
    return page(R, s+"/", "Проверка рабочей документации, спецификации, исполнительная — PROSTEPANOV ENGINEERING AI",
        "Поиск ошибок и нестыковок в РД между разделами КЖ, АР, ОВ, ВК, ЭОМ, спецификации материалов под закупку, сравнение версий РД, исполнительная документация. Реестр замечаний для проектировщика.", s, body,
        [crumbs_ld([("Главная",""),("Инженерная документация и РД",s+"/")])])

def p_pnr():
    R = "../"; s = "pnr"
    body = page_hero(R, [("Главная",""),("Электрика и документация ПНР",None)], "Услуга · документация ПНР", "Электрика и документация ПНР",
       "По данным ваших измерений и испытаний оформляем протоколы, технический отчёт и программу ПНР по электрике и автоматике. Проверяем протоколы и отчёты подрядчиков.")
    body += sec("""<div class="callout" style="max-width:980px"><b>Важно: мы работаем только с документами</b><p>Испытания и наладку на объекте выполняет ваша бригада или электролаборатория — она же подписывает протоколы как организация, выполнившая измерения. Мы оформляем документацию по предоставленным данным, проверяем её полноту и соответствие проекту и нормам. Достоверность исходных измерений обеспечивает организация, их выполнившая.</p></div>""", "", "").replace("<section>", "<section style='padding:48px 0 0'>", 1)
    body += sec(shead("Состав работ","Что мы готовим") + "<div class='g3'>" + "".join(f"<div class='card svc'><span class='ic'>{ico(i,26)}</span><h3>{t}</h3><p>{d}</p></div>" for i,t,d in [
        ("act","Протоколы испытаний и измерений","По вашим данным: сопротивление изоляции, металлосвязь, петля «фаза — нуль», заземляющие устройства, автоматы и УЗО, автоматика и КИПиА."),
        ("doc","Технические отчёты","Собираем протоколы и материалы в технический отчёт по ПНР для сдачи заказчику и технадзору — по шаблону заказчика."),
        ("draw","Программы ПНР","Программы и методики пусконаладочных работ: электрика, автоматика, АСУ ТП, вентиляция, ИТП, пожарная автоматика."),
        ("eye","Проверка документов подрядчика","Полнота испытаний, соответствие проекту и нормам, ошибки и пропуски — реестр замечаний."),
        ("xls","Исполнительная по ПНР","Акты, ведомости, реестры и комплект документов для приёмки."),
        ("oil","Нефтегаз и Север","Документация ПНР для кустовых площадок, УКПГ, ДНС, вахтовых посёлков и объектов Крайнего Севера.")]) + "</div>")
    body += sec(f"""<div class="g2" style="gap:48px;align-items:start">
      <div>{shead('Исходные данные','Что нужно от вас','')}<ul class="list"><li>Результаты измерений и испытаний (таблицы, черновики протоколов, фото журналов)</li><li>Однолинейные схемы, планы, спецификации оборудования</li><li>Шаблон заказчика для протоколов и отчёта — если есть</li><li>Данные о приборах: тип, заводской номер, дата поверки</li><li>Реквизиты организации, выполнившей измерения</li></ul></div>
      <div>{shead('Результат','Структура технического отчёта','')}<ol style="margin:0;padding-left:22px;line-height:1.9"><li>Общие сведения об объекте и системе</li><li>Нормативная база и программа испытаний</li><li>Перечень применённых приборов</li><li>Протоколы испытаний и измерений</li><li>Выявленные замечания и их устранение</li><li>Заключение и приложения (схемы, акты)</li></ol><p class="small muted" style="margin-top:12px">Типовая структура; состав определяется требованиями заказчика и проекта.</p></div></div>""", "bg-grey")
    body += sec(f"""<div class="g2" style="gap:48px;align-items:center"><div>{shead('Видео','Как мы берём в работу технический отчёт','Получаем данные, разбираем и проверяем, собираем комплект.')}<div>{price_table(['pnr','isp'])}</div><p class="small muted" style="margin-top:12px">Стоимость документации ПНР рассчитывается по объёму: число систем, протоколов и требования к оформлению.</p></div><div>{videos(R, ('pnr',))}</div></div>""")
    body += cta_band(R, "Пришлите данные — оценим объём документации ПНР", "Ответим в течение 2 часов в рабочее время. NDA — до передачи документов.") + form_block(R, default="pnr")
    return page(R, s+"/", "Документация ПНР: протоколы, технический отчёт, программа ПНР — PROSTEPANOV ENGINEERING AI",
        "Оформление документации ПНР по электрике и автоматике по данным заказчика: протоколы испытаний и измерений, технические отчёты, программы ПНР, проверка документов подрядчика. Работаем только с документами.", s, body,
        [crumbs_ld([("Главная",""),("Электрика и документация ПНР",s+"/")])])

def p_ind():
    R = "../"; s = "industrial"
    body = page_hero(R, [("Главная",""),("Промышленные и нефтегазовые объекты",None)], "Объекты · промышленность и нефтегаз", "Промышленные и нефтегазовые объекты",
       "Документация для производственных площадок, объектов нефтегазовых компаний и Крайнего Севера: объёмы, сметы, КС-2, рабочая и исполнительная документация, документация ПНР.")
    body += sec(shead("Объекты","С какими объектами работаем") + objs_block([OBJS[2],OBJS[3],OBJS[4],OBJS[5],("bolt","Энергетика и электроснабжение","ТП, КТП, РУ, ВЛ и КЛ, электроснабжение площадок и цехов."),("clock","Реконструкция и техперевооружение","Сравнение версий, учёт демонтажа и существующих конструкций.")]))
    body += sec(f"""<div class="g2" style="gap:48px;align-items:start"><div>{shead('Специфика','Учитываем особенности отрасли','')}<ul class="list"><li>Северное исполнение, свайные фундаменты, мерзлота и термостабилизация — в объёмах и сметах</li><li>Металлоконструкции (КМ/КМД), технологические трубопроводы, площадки обслуживания</li><li>Наружные сети, кабельные эстакады, электроснабжение площадок</li><li>Большие комплекты РД и частые изменения — сравнение версий</li><li>Требования заказчика к форматам отчётов и исполнительной</li></ul></div>
      <div>{shead('Формат работы','Удалённо и защищённо','')}<ul class="list check"><li>Работаем удалённо — без командировок и вахтовых расходов</li><li>NDA до передачи документов; удаление данных по запросу</li><li>Облачные и ИИ-сервисы — только с вашего согласия в Задании</li><li>Договор и Задание на каждый этап, понятная стоимость</li><li>Пилот: 10 листов бесплатно, чтобы оценить качество</li></ul></div></div>""", "bg-grey")
    body += sec(shead("Услуги","Что делаем для промышленных объектов") + services_cards(R))
    body += cta_band(R, "Обсудим ваш объект", "Пришлите оглавление комплекта — назовём стоимость и срок за 2 часа.") + form_block(R, default="quote")
    return page(R, s+"/", "Документация для промышленных и нефтегазовых объектов — PROSTEPANOV ENGINEERING AI",
        "Проверка смет, ВОР, КС-2, рабочая и исполнительная документация, документация ПНР для промышленных объектов, нефтегазовых месторождений и Крайнего Севера. Удалённо по всей России.", s, body,
        [crumbs_ld([("Главная",""),("Промышленные и нефтегазовые объекты",s+"/")])])

def p_cases():
    R = "../"; s = "cases"
    tabs = [("report","PDF-отчёт"),("vor","Excel-ведомость"),("remarks","Реестр замечаний"),("drawings","Проверка чертежей"),("calc","Расчёт объёмов")]
    tl = "".join(f"<button role='tab' id='t-{k}' aria-controls='p-{k}' aria-selected='{'true' if i==0 else 'false'}' tabindex='{0 if i==0 else -1}' data-hash='{k}'>{t}</button>" for i,(k,t) in enumerate(tabs))
    P = {}
    P["report"] = f"""<div class="g2" style="gap:40px;align-items:start"><div><h2 style="font-size:26px;margin-bottom:12px">Отчёт о проверке сметы и РД</h2><p class="muted">Документ для руководителя: итог проверки, главные находки, рекомендации, полная ведомость объёмов и реестр замечаний. 3 страницы A4.</p>
      <ul class="list"><li>Итог: 1,6 млн ₽ завышения, 8 из 14 позиций с отклонением &gt; 3%</li><li>6 замечаний к РД, 2 критичных</li><li>Рекомендации заказчику по каждому шагу</li></ul>
      <div class="btns" style="margin-top:20px"><a class="btn btn-dark" href="{R}media/primer-otcheta.pdf" target="_blank" rel="noopener" data-viewer="0">Листать отчёт</a><a class="btn btn-line" href="{R}media/primer-otcheta.pdf" download>Скачать</a></div></div>
      <div class="pages3">{''.join(f"<a href='{R}media/primer-otcheta.pdf#page={i}' target='_blank' rel='noopener' data-viewer='{i-1}'><img src='{R}media/primer-p{i}.jpg' alt='Страница {i} примера отчёта' loading='lazy' width='397' height='562'><span>Стр. {i}</span></a>" for i in (1,2,3))}</div></div>"""
    P["vor"] = vor_table() + f"""<div class="btns" style="margin-top:20px"><a class="btn btn-dark" href="{R}media/demo-vor.xlsx" download>Скачать Excel (XLSX)</a></div><p class="small muted" style="margin-top:12px">В файле формулы сохранены: отклонения и переплата пересчитываются автоматически; порог отклонения — 3%, меняется в одной ячейке.</p>"""
    P["remarks"] = remarks_table() + "<p class='small muted' style='margin-top:12px'>Важность: критично — работы встанут или потребуется переделка; высокая — ошибка в закупке и стоимости; средняя и низкая — уточнения без остановки работ.</p>"
    P["drawings"] = f"<div class='g2' style='gap:40px;align-items:center'><div><h3 style='font-size:26px;margin-bottom:12px'>Сопоставление разделов АР и КЖ</h3><p class='muted'>Сравниваем листы разных разделов и отмечаем расхождения на чертеже. Каждое замечание получает номер, важность, последствия и предложение — и попадает в реестр.</p></div>{drawing_check_svg()}</div>"
    P["calc"] = f"""<div class="g2" style="gap:40px;align-items:start">{WALL_SVG}<div><h3 style="font-size:26px;margin-bottom:12px">Формулы подсчёта</h3>
      <div class="tbl-wrap" tabindex="0" role="region" aria-label="TBLLABEL"><table class="tbl"><thead><tr><th>Позиция</th><th>Формула</th><th class="n">Итог</th></tr></thead><tbody>
      <tr><td>Разработка грунта</td><td class="mono small">(24,6+2·1,0)×(18,2+2·1,0)×2,58</td><td class="n">1 386 м³</td></tr>
      <tr><td>Фундаментная плита B25</td><td class="mono small">24,6×18,2×0,60</td><td class="n">268,6 м³</td></tr>
      <tr><td>Перекрытия B25 t=200</td><td class="mono small">5×(24,6×18,2−7,6)×0,20</td><td class="n">440,1 м³</td></tr>
      <tr><td>Кровля ПВХ</td><td class="mono small">24,6×18,2</td><td class="n">447,7 м²</td></tr></tbody></table></div>
      <p class="small muted" style="margin-top:12px">Размеры — из листов КЖ-02, КЖ-03, КЖ-10…13, АР-15 демонстрационного объекта.</p></div></div>"""
    panels = "".join(f"<div role='tabpanel' id='p-{k}' aria-labelledby='t-{k}' tabindex='0'{'' if i==0 else ' hidden'}>{P[k]}</div>" for i,(k,_) in enumerate(tabs))
    body = page_hero(R, [("Главная",""),("Кейсы и примеры",None)], "Доказательная база", "Кейсы и примеры работ",
       "Так выглядит результат нашей работы: отчёт, Excel-ведомость, реестр замечаний, проверка чертежей и расчёт объёмов. Все материалы выполнены на демонстрационном объекте.", True)
    body += sec(f"""<div class="demo-note" style="margin-bottom:28px"><span><b>Демонстрационные материалы.</b> Объект условный (жилой дом, 5 этажей, КЖ — 18 листов, АР — 22 листа), цифры правдоподобные, но вымышленные. Это не результаты реальных заказов: материалы показывают формат и глубину проверки. Реальные кейсы будем публиковать в обезличенном виде с согласия заказчиков.</span></div>
      <div class="tabs" role="tablist" aria-label="Демонстрационные материалы">{tl}</div>{panels}""")
    body += sec(shead("Бесплатно","Проверим так же ваш объект") + docs_block(R), "bg-grey")
    body += form_block(R)
    return page(R, s+"/", "Кейсы и примеры работ: отчёт, ВОР, реестр замечаний — PROSTEPANOV ENGINEERING AI",
        "Демонстрационные материалы на условном объекте: PDF-отчёт о проверке сметы и РД, Excel-ведомость объёмов с формулами, реестр замечаний, проверка чертежей, расчёт объёмов.", s, body,
        [crumbs_ld([("Главная",""),("Кейсы и примеры",s+"/")])])

def p_tarify():
    R = "../"; s = "tarify"
    body = page_hero(R, [("Главная",""),("Тарифы",None)], "Тарифы", "Тарифы и цены",
       "Открытые цены на все услуги. Точную стоимость и срок называем за 2 часа по оглавлению комплекта и фиксируем в Задании к договору.")
    body += sec(shead("Направления","START · BUSINESS · INDUSTRIAL") + tiers_block(R))
    body += sec(shead("Прайс","Полный прайс") + price_table([x["key"] for x in D["services"]], free=True) + terms(), "bg-grey", "price")
    body += sec(f"""<div class="g2" style="gap:48px;align-items:start"><div>{shead('Стоимость','Что влияет на цену','')}<ul class="list"><li>Число листов, позиций сметы или актов</li><li>Сложность объекта и разделов</li><li>Качество исходников: векторный PDF или сканы</li><li>Срочность</li><li>Формат результата: шаблон заказчика или наш</li></ul></div>
      <div>{shead('Оплата','Порядок расчётов','')}<ul class="list"><li>Предоплата 50% — в течение 3 рабочих дней после подписания Задания</li><li>Остальные 50% — в течение 5 рабочих дней после подписания акта</li><li>Изменение объёма по инициативе заказчика — дополнительным Заданием</li><li>Первый заказ — скидка 20%</li></ul><p class="small muted">Условия — по типовому договору (раздел 3).</p></div></div>""")
    body += sec(shead("FAQ","Вопросы о стоимости") + faq_block([FAQ[3], FAQ[4], FAQ[0], FAQ[6]]), "bg-grey")
    body += form_block(R, title="Запросите оценку стоимости", default="quote")
    return page(R, s+"/", "Тарифы и цены: проверка смет, ВОР, КС-2, РД, ПНР — PROSTEPANOV ENGINEERING AI",
        "Открытые цены: ВОР от 1 200 ₽/лист, проверка смет и КС-2 от 120 ₽/позиция, ошибки РД от 700 ₽/лист, документация ПНР по расчёту. Тарифы START, BUSINESS, INDUSTRIAL. Первый заказ −20%.", s, body,
        [crumbs_ld([("Главная",""),("Тарифы",s+"/")]), faq_ld([FAQ[3], FAQ[4], FAQ[0], FAQ[6]])])

def p_about():
    R = "../"; s = "about"
    order = [("Заявка","Описание объекта, оглавление комплекта или фото листов."),("Оценка за 2 часа","Стоимость, срок и перечень исходных данных."),("NDA","Подписываем до передачи документов."),
             ("Договор и Задание","Состав, срок, стоимость, формат результата; согласие или запрет на облачные/ИИ-сервисы."),("Предоплата 50%","Срок считается с даты получения полного комплекта данных и предоплаты."),
             ("Работа и проверка","ИИ — черновик, инженер — проверка каждой позиции. О неполноте исходных данных сообщаем сразу."),("Сдача и акт","Результат и акт — по почте или в мессенджер. 3 рабочих дня на подписание или мотивированный отказ."),
             ("Исправления","Наши ошибки — бесплатно, 1–3 рабочих дня. Изменения исходных данных — отдельным Заданием.")]
    ol = "".join(f"<li><b>{a}.</b> {b}</li>" for a,b in order)
    body = page_hero(R, [("Главная",""),("О компании",None)], "О компании", "PROSTEPANOV ENGINEERING AI",
       "Инженерно-аналитическая команда: проверяем сметы, объёмы, КС-2 и рабочую документацию, готовим документацию ПНР. Используем ИИ для скорости — инженер отвечает за результат.", False)
    body += sec(f"""<div class="g2" style="gap:48px;align-items:start"><div>{shead('Кто мы','Команда с опытом в строительстве более 5 лет','')}
       <p class="muted">Площадка, ПТО, сметы — мы знаем, как это бывает на объекте: рабочая документация приходит за неделю до старта, смета подрядчика — на сотни позиций, а ПТО тонет в «Изм. 1, 2, 3…». Мы забираем эту рутину и возвращаем вам точные цифры с источником.</p>
       <p class="muted">Базируемся в Кемерове, работаем удалённо с объектами по всей России — от жилых домов до месторождений Крайнего Севера.</p></div>
       <div class="card" style="padding:30px"><div style="display:flex;gap:16px;align-items:center;margin-bottom:16px"><img src="{R}media/rukovoditel-sq.jpg" alt="{BOSS}, руководитель PROSTEPANOV ENGINEERING AI" width="72" height="72" style="width:72px;height:72px;border-radius:12px;object-fit:cover;flex:none"><div><b style="font-size:19px">{BOSS}</b><div class="muted small">Руководитель компании</div></div></div>
       <ul class="list"><li>Отвечает за договор, сроки, качество и коммуникацию с заказчиком</li><li>Лично на связи по каждому заказу: {PHONE_H}</li><li>Организует работу инженеров и контроль результата</li></ul></div></div>""")
    body += sec(shead("Компетенции","Реальные направления работы","Только то, что мы делаем сами — без выездных работ и без подмены экспертизы.") +
       "<div class='g3'>" + "".join(f"<div class='callout'><b>{t}</b><p>{d}</p></div>" for t,d in [
        ("Объёмы и ВОР","Подсчёт по чертежам любых разделов с листом и формулой у каждой позиции."),("Сметы и КС-2","Сверка с РД и ВОР, расценки, коэффициенты, нарастающий итог, арифметика."),
        ("Рабочая документация","Нестыковки между разделами, спецификации, сравнение версий."),("Исполнительная","АОСР, реестры, комплекты для приёмки по шаблону заказчика."),
        ("Документация ПНР","Протоколы, техотчёты и программы по данным заказчика; проверка документов подрядчика."),("Автоматизация ПТО","Excel-шаблоны и расчёты под процессы заказчика.")]) + "</div>", "bg-grey")
    body += sec(f"""<div class="split"><nav class="toc" aria-label="Разделы"><a href="#order">Порядок работы по договору</a><a href="#check">Порядок инженерной проверки</a><a href="#errors">Исправление наших ошибок</a><a href="#nda">Конфиденциальность и NDA</a><a href="#limits">Ограничения ответственности</a><a href="{R}privacy/">Политика конфиденциальности</a></nav>
      <div class="prose">
       <h2 id="order" style="margin-top:0">Порядок работы по договору</h2><ol>{ol}</ol>
       <h2 id="check">Порядок инженерной проверки</h2><ul><li>ИИ и программные средства выполняют черновой подсчёт и сверку.</li><li>Инженер проверяет каждую позицию по листам, спецификациям и ведомостям; допущения выписываются отдельно.</li><li>У каждой цифры — ссылка на лист и формула: результат может перепроверить любой специалист заказчика.</li><li>При противоречиях, неполноте или нечитаемости исходных данных уведомляем заказчика; срок продлевается на время устранения (Договор, п. 2.3).</li></ul>
       <h2 id="errors">Исправление наших ошибок</h2><p>Замечания, вызванные ошибкой исполнителя, устраняются бесплатно в течение 1–3 рабочих дней в зависимости от объёма. Замечания, связанные с изменением исходных данных или Задания, устраняются за дополнительную плату по согласованию (Договор, п. 4.3).</p>
       <h2 id="nda">Конфиденциальность и NDA</h2><ul><li>NDA подписываем до передачи документов; обязательства действуют 3 года.</li><li>Документы используем только для оценки и оказания услуг.</li><li>Облачные и ИИ-сервисы — только при согласии в Задании и при условии, что сервисы не используют данные для обучения моделей.</li><li>По запросу удаляем исходные данные после подписания акта.</li><li>Обезличенные результаты в портфолио — только если заказчик не возражает.</li></ul>
       <h2 id="limits">Ограничения ответственности</h2><ul><li>Результат услуг носит информационно-аналитический характер и предназначен для специалистов заказчика.</li><li>Мы не выполняем функции проектировщика, не вносим изменения в проектную документацию, не являемся организацией экспертизы и не заменяем строительный контроль.</li><li>Протоколы ПНР подписывает организация, выполнившая измерения; мы оформляем документацию по предоставленным данным.</li><li>Мы не отвечаем за ошибки, вызванные ошибками или неполнотой исходных данных, о которых не могли знать.</li><li>Окончательные решения о закупках, оплате работ подрядчиков и выполнении работ принимает заказчик.</li><li>Совокупная ответственность по договору ограничена стоимостью соответствующего Задания.</li></ul>
       <p class="small muted">Формулировки соответствуют типовому договору возмездного оказания услуг и соглашению о конфиденциальности. Проекты документов направим по запросу.</p>
      </div></div>""", "", "principles")
    body += sec(shead("Видео","Кто мы и как работаем") + videos(R, ("kto-my","razbor")), "bg-grey")
    body += form_block(R)
    return page(R, s+"/", "О компании PROSTEPANOV ENGINEERING AI — порядок работы, NDA, ответственность",
        "Инженерно-аналитическая команда из Кемерова: проверка смет, ВОР, КС-2, РД и документация ПНР. Порядок работы по договору, NDA, исправление ошибок, ограничения ответственности. Руководитель — Степанов Евгений Владимирович.", s, body,
        [crumbs_ld([("Главная",""),("О компании",s+"/")])])

def p_contacts():
    R = "../"; s = "contacts"
    body = page_hero(R, [("Главная",""),("Контакты",None)], "Контакты", "Контакты",
       "Быстрее всего — WhatsApp: ответим в течение 2 часов в рабочее время. Для больших комплектов — почта или ссылка на облако.", False)
    cards = [("phone","Телефон",PHONE_H,f"tel:+{PHONE}","Звонок"),("chat","WhatsApp",PHONE_H,WA_HELLO,"Сообщения и файлы"),("send","Telegram",TG_H,TG,"Сообщения и файлы"),("mail","E-mail",EMAIL,f"mailto:{EMAIL}","Документы и вложения")]
    body += sec("<h2 class='sr'>Способы связи</h2><div class='g4'>" + "".join(f"<a class='card svc' href='{h}'{' target=_blank rel=noopener' if h.startswith('http') else ''}><span class='ic'>{ico(i,26)}</span><h3>{t}</h3><p style='font-family:var(--mono);font-size:14.5px;color:var(--text);word-break:break-all'>{v}</p><span class='meta'><span class='muted'>{n}</span><span class='go'>Написать</span></span></a>" for i,t,v,h,n in cards) + "</div>" +
       f"""<div class="g3" style="margin-top:20px"><div class="callout"><b>Руководитель</b><p>{BOSS}</p></div><div class="callout"><b>Город</b><p>Кемерово (UTC+7). Работаем удалённо по всей России.</p></div><div class="callout"><b>Реквизиты</b><p>Указываются в договоре; направим по запросу вместе с проектом договора и NDA.</p></div></div>""")
    body += form_block(R, sid="form")
    return page(R, s+"/", "Контакты — PROSTEPANOV ENGINEERING AI",
        f"Телефон {PHONE_H}, WhatsApp, Telegram, e-mail {EMAIL}. Заявка на бесплатную проверку 10 листов и оценку стоимости. Кемерово, работаем по всей России.", s, body,
        [crumbs_ld([("Главная",""),("Контакты",s+"/")])])

def p_privacy():
    R = "../"; s = "privacy"
    body = page_hero(R, [("Главная",""),("Политика конфиденциальности",None)], "Документ", "Политика конфиденциальности и обработки персональных данных", "Редакция от 30 декабря 2026 г.", False)
    body += sec(f"""<div class="prose">
<h2 style="margin-top:0">1. Общие положения</h2><p>Настоящая политика определяет порядок обработки персональных данных посетителей сайта {BASE} (далее — сайт) в соответствии с Федеральным законом № 152-ФЗ «О персональных данных». Оператор — {BOSS}, Кемерово, телефон {PHONE_H}, e-mail {EMAIL} (далее — оператор).</p>
<h2>2. Какие данные мы получаем</h2><ul><li>Данные, которые вы сами указываете при обращении: имя, наименование компании, телефон, e-mail или имя пользователя в мессенджере, описание объекта и задачи, желаемый срок.</li><li>Документы, которые вы передаёте для оценки и оказания услуг.</li><li>Обезличенные технические данные о посещении (если включена Яндекс Метрика): IP-адрес, сведения о браузере и устройстве, cookie, просмотренные страницы.</li></ul>
<h2>3. Как работает форма на сайте</h2><p>Сайт не хранит данные формы на своём сервере. При отправке заявка открывается в выбранном вами сервисе — WhatsApp, Telegram или почтовой программе — с заполненным текстом; отправляете сообщение вы сами. Если оператор подключит сервис приёма заявок, данные формы будут передаваться через него с той же целью; сведения о сервисе будут указаны в этом разделе.</p>
<h2>4. Цели обработки</h2><ul><li>ответ на обращение и оценка стоимости и сроков;</li><li>заключение и исполнение договора;</li><li>анализ посещаемости сайта и улучшение его работы (в обезличенном виде).</li></ul>
<h2>5. Правовые основания</h2><p>Согласие субъекта персональных данных, выраженное при обращении; заключение и исполнение договора, стороной которого является субъект.</p>
<h2>6. Передача третьим лицам</h2><p>Оператор не продаёт и не передаёт персональные данные третьим лицам, кроме случаев, предусмотренных законом. Сообщения передаются через выбранные вами сервисы связи (WhatsApp, Telegram, почтовые сервисы), которые обрабатывают данные по своим правилам. Для статистики посещений может использоваться сервис Яндекс Метрика (ООО «Яндекс»).</p>
<h2>7. Конфиденциальность документов</h2><p>Документы заказчика используются только для оценки и оказания услуг, по запросу удаляются после завершения работ. Подробные условия закрепляются в договоре и соглашении о конфиденциальности (NDA).</p>
<h2>8. Cookie</h2><p>Сайт использует cookie только для работы Яндекс Метрики (если она подключена). Вы можете отключить cookie в настройках браузера — сайт продолжит работать.</p>
<h2>9. Сроки хранения</h2><p>Персональные данные хранятся не дольше, чем этого требуют цели обработки, либо до отзыва согласия, если иное не предусмотрено законом или договором.</p>
<h2>10. Ваши права</h2><p>Вы вправе запросить сведения об обработке ваших данных, потребовать их уточнения, блокирования или удаления, а также отозвать согласие, направив запрос на {EMAIL}. Ответ направляется в срок, установленный законом.</p>
<h2>11. Изменения политики</h2><p>Оператор вправе обновлять политику. Актуальная редакция всегда доступна на этой странице.</p>
</div>""")
    return page(R, s+"/", "Политика конфиденциальности — PROSTEPANOV ENGINEERING AI", "Политика конфиденциальности и обработки персональных данных сайта PROSTEPANOV ENGINEERING AI.", s, body,
        [crumbs_ld([("Главная",""),("Политика конфиденциальности",s+"/")])])

def p_404():
    R = "/prostepanov-site/"
    body = f"<section><div class='wrap nf'><div><b>404</b><h1 style='font-size:34px;margin:16px 0 10px'>Страница не найдена</h1><p class='muted'>Возможно, ссылка устарела. Перейдите на главную или напишите нам.</p><div class='btns' style='justify-content:center;margin-top:20px'><a class='btn btn-dark' href='{R}'>На главную</a><a class='btn btn-wa' href='{WA_HELLO}' target='_blank' rel='noopener'>WhatsApp</a></div></div></div></section>"
    return page(R, "404.html", "Страница не найдена — PROSTEPANOV ENGINEERING AI", "Страница не найдена.", "", body, robots="noindex")

PAGES = [("index.html", p_home), ("smety-vor/index.html", p_smety), ("ks2/index.html", p_ks2), ("rd/index.html", p_rd), ("pnr/index.html", p_pnr),
         ("industrial/index.html", p_ind), ("cases/index.html", p_cases), ("tarify/index.html", p_tarify), ("about/index.html", p_about),
         ("contacts/index.html", p_contacts), ("privacy/index.html", p_privacy), ("404.html", p_404)]

if __name__ == "__main__":
    for path, fn in PAGES:
        full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8").write(fn())
    today = datetime.date.today().isoformat()
    urls = [p.replace("index.html", "") for p, _ in PAGES if p != "404.html"]
    open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod><priority>{'1.0' if u=='' else '0.8'}</priority></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /_src/\n\nSitemap: {BASE}sitemap.xml\n")
    print("built", len(PAGES), "pages")
