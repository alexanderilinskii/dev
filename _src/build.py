"""Run python3 _src/build.py to refresh both static pages. No dependencies."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
URL = "https://alexanderilinskii.github.io/dev/"
GITHUB = "https://github.com/alexanderilinskii"
PLAYPULSE = "https://playpulse-games.ruralbeech16.chatgpt.site/"
TELEGRAM = "https://t.me/ilinskiii"
LINKEDIN = "https://www.linkedin.com/in/alexander-ilinskii/"

def icon(path, cls=''):
    return f'<svg aria-hidden="true" class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'


arrow = icon('<path d="M5 19 19 5M5 5h14v14"/>','arrow')
up = icon('<path d="M12 21V3M5 10l7-7 7 7"/>')
down = icon('<path d="M12 3v18M5 14l7 7 7-7"/>')
moon = icon('<path d="M20.8 14.2A9.1 9.1 0 0 1 9.8 3.1a9.1 9.1 0 1 0 11 11.1Z"/>','moon')
sun = icon('<circle cx="12" cy="12" r="4"/><path d="M3 12H1m4.64-6.36L4.22 4.22M12 3V1m6.36 4.64 1.42-1.42M21 12h2m-4.64 6.36 1.42 1.42M12 21v2m-6.36-4.64-1.42 1.42"/>','sun')
pixel = '<svg viewBox="0 0 15 15" fill="currentColor" aria-hidden="true">' + ''.join(
    f'<rect width="3" height="3" x="{i%3*6}" y="{i//3*6}" opacity="{a}"/>' for i,a in enumerate([.4,.7,1,.7,1,.4,1,.4,.7]))+'</svg>'

def render(lang, directory):
    en = lang == 'en'
    def t(ru,eng):
        return eng if en else ru
    first,last = t(('Александр','Ильинский'),('Alexander','Ilinskii'))
    name = first+' '+last
    base = '../' if directory else ''
    url = URL+t('ru/','')
    research = 'https://alexanderilinskii.github.io/research/'+t('ru/','')
    summary = t('В Bizapps разрабатываю поиск по документам и рабочим чатам. Ещё я создал Planvane — планировщик, который превращает речь в задачи прямо на телефоне.',
                'At Bizapps I build search across documents and team chats. I also created Planvane, a planner that turns speech into tasks right on your phone.')
    title = name+' — Senior ML Engineer'
    schema = {"@context":"https://schema.org","@type":"Person","name":name,
              "alternateName":t("Alexander Ilinskii","Александр Ильинский"),"url":url,
              "image":URL+"assets/portrait.jpg","jobTitle":"Senior ML Engineer",
              "sameAs":[GITHUB,LINKEDIN,research],
              "knowsAbout":["Machine learning","Information retrieval","On-device AI","Natural language processing"]}
    def link(href, label, cls=''):
        return f'<a class="external {cls}" href="{href}">{label}{arrow}</a>'
    def switch(l,href,label):
        if l == lang:
            return f'<span aria-current="page" lang="{l}">{l.upper()}</span>'
        return f'<a href="{base}{href}" hreflang="{l}" lang="{l}" title="{label}">{l.upper()}</a>'
    social = link(GITHUB,'GitHub')+link(LINKEDIN,'LinkedIn')
    projects = t('Проекты','Work')
    experience = t('Опыт','Experience')
    science = t('Исследования','Research')
    lab = t('Эксперимент','Experiment')
    portrait_label = t('ASCII-портрет','ASCII portrait')
    page = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{summary}">
<meta name="author" content="{name}">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ru" href="{URL}ru/">
<link rel="alternate" hreflang="en" href="{URL}">
<link rel="alternate" hreflang="x-default" href="{URL}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{summary}">
<meta property="og:image" content="{URL}assets/portrait.jpg">
<meta property="og:image:alt" content="{name}">
<meta property="og:type" content="profile">
<meta property="og:locale" content="{t('ru_RU','en_US')}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<link rel="icon" type="image/svg+xml" href="{base}assets/icon.svg">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
<script>try{{if(localStorage.getItem('dev-theme')==='dark')document.documentElement.dataset.theme='dark'}}catch{{}}</script>
<link rel="stylesheet" href="{base}assets/fonts/fonts.css">
<link rel="stylesheet" href="{base}assets/site.css?v=3">
<script defer src="{base}assets/site.js"></script>
</head>
<body id="top">
<a href="#main" class="skip">{t('К содержанию','Skip to content')}</a>
<header class="wrap">
  <a class="logo" href="#top" aria-label="{name}">AI<span></span></a>
  <nav aria-label="{t('Навигация','Main')}">
    <a href="#work">{projects}</a><a href="#lab">{lab}</a><a href="#experience">{experience}</a>{link(research,science)}
  </nav>
  <div class="prefs">
    <div class="langs" role="group" aria-label="{t('Язык','Language')}">{switch('en','','English')}{switch('ru','ru/','Русский')}</div>
    <button id="theme" hidden aria-label="{t('Тёмная тема','Dark theme')}" aria-pressed="false">{moon}{sun}</button>
  </div>
</header>
<main id="main" class="wrap">
  <section class="hero" aria-labelledby="name">
    <div class="identity">
      <div class="role mono"><span class="signal" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>Senior ML Engineer</div>
      <h1 id="name">{first}<br><em>{last}</em></h1>
    </div>
    <div class="intro">
      <p>{summary}</p>
      <div class="links">
        {link(TELEGRAM,t('Написать мне','Get in touch'),'primary')}{social}
      </div>
    </div>
    <figure class="photo">
      <div class="portrait">
        <img src="{base}assets/portrait.jpg" width="1009" height="1058" alt="{name}" fetchpriority="high">
        <canvas aria-hidden="true"></canvas>
      </div>
      <svg class="pixels" viewBox="0 0 100 100" aria-hidden="true">
        <path fill="currentColor" d="M5 10h5v5H5zM15 5h5v5h-5zM0 23h2.5v2.5H0zM95 85h5v5h-5zM82.5 95H85v2.5h-2.5z"/>
        <path fill="var(--hot)" d="M0 0h5v5H0zM10 17.5h2.5V20H10zM95 95h5v5h-5zM87.5 90H90v2.5h-2.5z"/>
      </svg>
      <button id="ascii" hidden aria-label="{portrait_label}" aria-pressed="false" title="{portrait_label}">{pixel}<span>ASCII</span></button>
    </figure>
  </section>
  <section id="work" class="section">
    <div class="section-head">
      <h2>{t('Избранные проекты','Selected work')}</h2>
      <span class="mono index" aria-hidden="true">01 — 04 {down}</span>
    </div>"""

    plan = f"""<div class="art planner" aria-hidden="true">
      <div class="planwrap">
        <div class="message">{t('Давай завтра в 14:30 созвонимся на 45 минут?','Can we talk tomorrow at 2:30 for 45 minutes?')}<span>12:08</span></div>
        <div class="calendar">
          <div class="cal-head"><span>{t('Завтра','Tomorrow')}</span><div class="cal-days">12 <b>13</b> 14</div></div>
          <div class="cal-hour">14:00</div><div class="cal-hour">15:00</div><div class="cal-hour">16:00</div>
          <div class="meeting"><b>{t('Созвон','Team call')}</b><small>14:30 – 15:15</small></div>
        </div>
      </div>
    </div>"""
    search = f"""<div class="art retrieval" aria-hidden="true">
       <svg viewBox="0 0 520 320" fill="none">
         <defs><pattern id="dots" x="0" y="0" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r=".8" fill="#acb7b6" opacity=".4"/></pattern>
         <linearGradient id="edge"><stop stop-color="#7c7062"/><stop offset="1" stop-color="#ff9260"/></linearGradient></defs>
         <rect width="520" height="320" fill="url(#dots)"/>
         {''.join(f'<path d="M47 {y}h30 C170 {y} 145 160 232 160" stroke="url(#edge)" stroke-width="1.5"/><rect x="38" y="{y-5}" width="10" height="10" rx="2" fill="#feb789"/>' for y in range(40,281,40))}
         <path d="M290 160H375" stroke="#ff986a" stroke-width="2"/><circle cx="333" cy="160" r="4" fill="#ff986a"/>
         <circle cx="253" cy="160" r="62" stroke="#fa825144" stroke-dasharray="3 5"/>
         <circle cx="253" cy="160" r="47" fill="#fb6936"/>
         <circle cx="249" cy="156" r="15" stroke="#20211f" stroke-width="4"/><path d="m260 167 14 14" stroke="#20211f" stroke-width="4" stroke-linecap="round"/>
         <g stroke="#232321" stroke-width="2">
           <rect x="398" y="86" width="88" height="116" rx="6" fill="#9b978e"/>
           <rect x="386" y="94" width="88" height="116" rx="6" fill="#cfccc3"/>
           <rect x="374" y="102" width="88" height="116" rx="6" fill="#faf8ee"/>
         </g>
         <path d="M390 124h29M390 147h56M390 159h50M390 171h53M390 183h32" stroke="#a7a39c" stroke-width="4"/>
         <path d="M389 159h53" stroke="#f66b37" stroke-width="6"/>
       </svg>
    </div>"""
    kairos = f"""<div class="art mentoring" aria-hidden="true">
      <div class="timeline">
        <div class="timeline-head">{t('Команда','Team')} 07 <span>{t('Неделя','Week')} 04</span></div>
        <div class="line"><b>{t('В планах','Planned')}</b><span>{t('Собрать прототип','Build a prototype')}</span></div>
        <div class="line"><b>{t('Препятствие','Blocker')}</b><span>{t('Ждём доступ к данным','Waiting for data access')}</span></div>
        <div class="line"><b>{t('Вопрос куратора','Mentor follow-up')}</b><span>{t('Кто может дать доступ?','Who can grant access?')}</span></div>
      </div>
    </div>"""
    # Stage Tour on PS5, 17 Dec 2026. Each segment represents one review.
    def reviews(label, mentions, total):
        segments = '<i class="mention"></i>' * mentions + '<i></i>' * (total - mentions)
        return f"""<div class="reviews"><span>{label}</span><b>{mentions} / {total}</b>
          <div class="segments">{segments}</div></div>"""

    crash_reports = t('Вылеты в Stage Tour на PS5 упомянули 2 из 13 игроков и 1 из 9 критиков.',
                      'For Stage Tour on PS5, 2 of 13 player reviews and 1 of 9 critic reviews mentioned crashes.')
    playpulse = f"""<div class="art pulse" role="img" aria-label="{crash_reports}">
      <div class="report">
        <div class="report-head">
          <svg viewBox="0 0 32 26" fill="currentColor" aria-hidden="true"><path d="M6 0h8L8 26H0zm10 0 16 13L11 26l2-9 7-4-6-5z"/></svg>
          playpulse <span>PS5</span>
        </div>
        <b>Stage Tour</b>
        <div class="report-caption">{t('Отзывы с упоминанием вылетов','Reviews mentioning crashes')}</div>
        {reviews(t('Игроки','Players'),2,13)}
        {reviews(t('Критики','Critics'),1,9)}
      </div>
    </div>"""

    def project(n, title, area, art, description, stack, links, detail):
        return f"""
    <article class="project" id="{title.lower()}">
      {art}
      <div class="about">
        <p class="mono"><span>0{n}</span> / {area}</p>
        <h3>{title}</h3>
        <p>{description}</p>
        <p class="stack">{stack}</p>
        <div class="links">{links}</div>
        <details><summary>{t('Инженерное решение','Engineering notes')}</summary><p>{detail}</p></details>
      </div>
    </article>"""

    page += project(1,'Planvane',t('ИИ на устройстве','On-device AI'),plan,
        t('Сделал планировщик, который превращает сообщения в задачи. Он находит время и длительность встречи, проверяет календарь и предлагает свободное окно. Встреча попадает в календарь только после подтверждения.',
          'I built a planner that turns a message into a task. It picks out the meeting time and duration, checks for conflicts and suggests a free slot. The user decides what goes on the calendar.'),
        'Vosk · Qwen3 0.6B · Android · Web',
        link('https://alexanderilinskii.github.io/planvane/',t('Открыть демо','Try the demo'))+link(GITHUB+'/planvane/releases/latest',t('Скачать','Download'))+link(GITHUB+'/planvane','GitHub'),
        t('На Android Vosk распознаёт русскую и английскую речь, а Qwen3 предлагает короткий заголовок. Обе модели входят в приложение. Даты разбирают локальные правила, поэтому языковая модель не может перенести встречу.',
          'On Android, Vosk transcribes Russian and English speech, and Qwen3 suggests a short title. Both models ship with the app. Local rules handle dates, so a generated title can’t move a meeting.'))
    page += project(2,'KAPP',t('Корпоративный поиск','Enterprise search'),search,
        t('В Bizapps разработал сервисы для поиска по семи источникам, от Jira до Telegram. Девять агентов собирают и проверяют ответ. Качество поиска выросло на <strong>23%</strong> по сравнению с прежней системой.',
          'At Bizapps I built search services across seven sources, from Jira to Telegram. Nine agents gather evidence and check the answer. Retrieval quality improved by <strong>23%</strong> over the previous search system.'),
        'Python · FastAPI · LangGraph · Qdrant',
        f'<a href="#lab">{t("Как я оцениваю модели","How I evaluate models")}{down}</a>',
        t('Запрос и документы кодирую мультиязычной моделью bge-m3. Оркестратор выбирает агента и запускает повторный поиск, если найденных фрагментов недостаточно. По трассировкам в Langfuse проверяю, на каком шаге теряется нужный контекст.',
          'I use bge-m3 to embed queries and documents across languages. The orchestrator selects an agent and retries retrieval when the evidence is weak. Langfuse traces help me see where the pipeline lost relevant context.'))
    page += project(3,'kairos',t('ИИ в образовании','AI in education'),kairos,
        t('Спроектировал Telegram-ассистента для студенческих команд УрФУ. Он помогает куратору понять, где команда застряла между встречами. Студенты пользуются им с октября 2026 года.',
          'I designed a Telegram assistant for student project teams at Ural Federal University. It helps mentors spot what’s blocking a team between meetings. Students have used it since October 2026.'),
        'FastAPI · PostgreSQL · Redis Streams · Terraform',
        link(research,t('Научная страница','Research profile')),
        t('Семь сервисов обмениваются событиями через Redis Streams. Чтобы разобраться в конкретном ответе, сохраняю версии модели, промпта и правил в журнале событий. Перед запросом к модели шлюз маскирует персональные данные и проверяет бюджет.',
          'Seven services exchange events through Redis Streams. I log the model, prompt and policy versions for each response so I can trace a decision. The gateway masks personal data and checks the budget before a model call.'))

    page += project(4,'Playpulse',t('Анализ отзывов об играх','Game review analytics'),playpulse,
        t('Сделал каталог игр с поиском по отзывам на Metacritic. В разборе Stage Tour тестировщик может найти жалобы на вылеты на PS5, сверить цитаты и выгрузить план проверки для Jira.',
          'I built a game catalog that helps QA teams turn Metacritic reviews into test plans. For Stage Tour, testers can find reports of PS5 crashes, check the original quotes and export a CSV for Jira.'),
        'MiniLM · Qwen3 · Node.js · SQLite',
        link(PLAYPULSE+'#catalog',t('Каталог игр','Game catalog'))+link(PLAYPULSE+'#qa/stage-tour/crash/PlayStation%205',t('Разбор для QA','QA example'))+link(GITHUB+'/playpulse','GitHub'),
        t('Я объединил поиск по ключевым словам BM25 и векторный поиск на базе MiniLM. Qwen3 0.6B отдельно отбирает фрагменты из отзывов игроков и рецензий критиков. Сервис повторно использует сводку, только если находит исходную цитату в текстах той же группы для той же платформы.',
          'I combined BM25 keyword search with MiniLM vector search. Qwen3 0.6B selects excerpts from player and critic reviews separately. Before reusing a summary, Playpulse checks that the quote still appears in a review from the same group on the selected platform.'))

    methods = [
        (33,t('Ключевые слова','Keywords'),t('Правила ищут знакомые слова. Если автор формулирует ту же мысль иначе, идея часто попадает не в тот отдел.',
                'Rules match specific words. When the author uses a different phrase, the idea often goes to the wrong department.')),
        (60,t('Языковая модель','Language model'),t('Модель читает описание целиком и выбирает отдел по смыслу. На той же выборке точность выросла на 27 процентных пунктов.',
                'The model reads the entire proposal and picks a department based on its meaning. Accuracy rose by 27 percentage points on the same test set.')),
        (75,t('Модель + примеры','Model + examples'),t('Добавил к инструкции примеры, которые проверили аналитики. Это помогло модели различать похожие категории и дало ещё 15 процентных пунктов.',
                'I added examples reviewed by analysts to the prompt. They helped the model distinguish similar categories and added another 15 percentage points.'))]
    def choice(score,label,_):
        return f'<label><input type="radio" name="method" value="{score}" {"checked" if score==75 else ""}><span>{label}</span></label>'
    def explanation(score,label,text):
        return f'<p data-score="{score}"><b>{label} · {score}%</b> {text}</p>'
    def job(company, role, text):
        return f'<article><h3>{company}</h3><div><h4>{role}</h4><p>{text}</p></div></article>'
    page += f"""
  </section>
  <section id="lab" class="lab">
    <div>
      <p class="mono">{lab} / Bizapps</p>
      <h2>{t('Кому направить идею?','Who should review this idea?')}</h2>
      <p>{t('Для банка идей я проверил три способа выбрать отдел, который рассмотрит предложение сотрудника. Сравните долю верных решений на одной контрольной выборке.',
            'I tested three ways to route employee ideas to the right department. Compare how often each approach picked the correct team on the same evaluation set.')}</p>
      <fieldset hidden>
        <legend class="sr-only">{t('Метод классификации','Routing method')}</legend>
        {''.join(choice(*m) for m in methods)}
      </fieldset>
      <div class="insight" aria-live="polite">{''.join(explanation(*m) for m in methods)}</div>
    </div>
    <div class="score" hidden>
      <div class="matrix" aria-hidden="true"></div>
      <div class="readout"><output aria-live="polite">75%</output><span>{t('точность','accuracy')}</span></div>
    </div>
  </section>
  <section id="experience" class="experience section">
    <h2>{t('Опыт работы','Experience')}</h2>
    <div>
      {job('Bizapps','Senior ML Engineer',t('Веду разработку ML-сервисов для KAPP. До этого построил модель для энергосбыта. Среди адресатов, которых она выбрала для рассылки, доля будущих обращений составила 16% против 4,1% при случайном отборе.',
            'I lead ML engineering for KAPP. Earlier, I built a model for an energy retailer. Among customers it selected for outreach, 16% went on to contact support, compared with 4.1% in a random sample.'))}
      {job(t('AI Lab InFO, УрФУ','AI Lab InFO, UrFU'),'Lead ML Engineer',t('Руководил командой из шести человек. Мы разработали платформу для обработки документов и инструмент для сегментации печени на КТ. Его оценили практикующие рентгенологи.',
            'I led a team of six building a document processing platform and a liver segmentation tool for CT scans. Practicing radiologists evaluated the tool.'))}
      {job(t('УЦСБ','USSC'),'Data Scientist',t('Внедрил модель поиска аномалий в центре мониторинга. Классификатор на CatBoost сократил число ложных срабатываний в очереди аналитиков на 24% при полноте 0,8.',
            'I deployed anomaly detection in a security operations center. A CatBoost classifier reduced false positives in the analyst queue by 24% at 0.8 recall.'))}
    </div>
  </section>
  <section class="contact">
    <h2>{t('Обсудим проект?','Let’s talk.')}</h2>
    <div class="links">{link(TELEGRAM,'Telegram','primary')}{social}</div>
  </section>
</main>
<footer class="wrap"><span>© {name}</span>{link(research,science)}<a href="#top">{t('Наверх','Back to top')}{up}</a></footer>
</body>
</html>
"""
    output = ROOT/directory/'index.html'
    output.parent.mkdir(exist_ok=True)
    output.write_text(page,encoding='utf-8')

if __name__ == '__main__':
    render('en','')
    render('ru','ru')
    render('en','en')  # Keep previously shared English links and bookmarks working.
