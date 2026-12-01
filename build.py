import html
import json
from pathlib import Path

ROOT = Path(__file__).parent
SITE_URL = "https://fedchuk.dev"
EMAIL = "fedchuk.max@gmail.com"
TELEGRAM = "maksym_f"
GITHUB = "fedchuk"
LINKEDIN = "maksym-fedchuk"
CV_FILE = "Maksym_Fedchuk_CV.pdf"

CONTENT = {
    "en": {
        "path": "",
        "lang_name": "English",
        "title": "Maksym Fedchuk — Android, iOS and backend developer",
        "description": "Senior software engineer in Cannes, France. Android, iOS with Kotlin Multiplatform, and backends in Ktor and Spring Boot.",
        "skip": "Skip to content",
        "nav": {"services": "Services", "projects": "Projects", "experience": "Experience", "contact": "Contact"},
        "name": "Maksym Fedchuk",
        "headline": "I build mobile apps and the servers behind them.",
        "lead": "Senior software engineer based in Cannes, France. Native Android, iOS from shared Kotlin code, and the backend your app talks to, from the first screen to the store release and the production server.",
        "primary": "Discuss a project",
        "secondary": "See projects",
        "cv": "CV",
        "cv_download": "Download CV (PDF)",
        "tree_root": "Shared Kotlin: domain, network, storage",
        "tree_label": "One Kotlin codebase, three targets",
        "targets": [
            ("androidMain", "Android app", "android"),
            ("iosMain", "iOS app", "ios"),
            ("jvmMain", "Server API", "backend"),
        ],
        "services_title": "What I can build for you",
        "services_intro": "Pick one part or hand over the whole product. I work as a freelancer or as part of your team, remotely or on site in Cannes.",
        "services": [
            {
                "id": "android",
                "name": "Android apps",
                "text": "Native apps in Kotlin and Jetpack Compose: offline-first data, background sync, push notifications, in-app purchases and a clean release to Google Play. I also know Android below the app layer: Android Automotive on AOSP, HAL, CarService and SystemUI.",
                "stack": "Kotlin, Jetpack Compose, Coroutines, Room, Koin, MVI",
            },
            {
                "id": "ios",
                "name": "iOS apps",
                "text": "iPhone apps built from the same Kotlin code as Android, with Compose Multiplatform screens or SwiftUI on top of shared logic. Platform features like camera, location and notifications stay native.",
                "stack": "Compose Multiplatform, SwiftUI, Kotlin/Native",
            },
            {
                "id": "kmp",
                "name": "Kotlin Multiplatform",
                "text": "One codebase for Android and iOS: shared business logic, networking and database, with expect/actual where a platform needs its own code. I can also move an existing Android app to KMP step by step, without a rewrite.",
                "stack": "KMP, Compose Multiplatform, Ktor client, Room, Koin",
            },
            {
                "id": "backend",
                "name": "Backend and APIs",
                "text": "REST APIs and admin panels for your apps: authentication, roles, payments, real-time updates, documented in Swagger. Deployed with Docker and CI/CD to a cloud server you own.",
                "stack": "Ktor, Spring Boot, PostgreSQL, Flyway, Kafka, Docker, GitHub Actions",
            },
        ],
        "cta": "Tell me about your project",
        "cta_subject": "Project inquiry",
        "projects_title": "Projects",
        "projects_intro": "Products I designed and built end to end, from database to app screens.",
        "projects": [
            {
                "name": "Worktick",
                "status": "On Google Play",
                "live": True,
                "text": "Field service app for small teams: jobs, schedule, customers, routes and photo reports, with a web site and a server that keeps the team in sync.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Ktor, PostgreSQL",
                "links": [("Website", "https://getworktick.com"), ("Google Play", "https://play.google.com/store/apps/details?id=com.getworktick.app")],
            },
            {
                "name": "Spendix",
                "status": "On Google Play",
                "live": True,
                "text": "Budget app with no account and no bank connection: quick expense entry, purchases in any currency converted at the rate of the day, monthly and per-category budgets, six-month trends, debts and CSV export. All data stays on the phone.",
                "stack": "",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.spendix")],
            },
            {
                "name": "Passly",
                "status": "Open source",
                "live": False,
                "text": "Restaurant platform: menu and floor management, table orders in rounds, split payments in several currencies, vouchers and a kitchen display that updates in real time.",
                "stack": "Kotlin, Spring Boot 4, PostgreSQL, Server-Sent Events, Kafka, Docker",
                "links": [("Source code", "https://github.com/fedchuk/passly-server"), ("API docs", "https://passly.fedchuk.dev/swagger-ui.html")],
            },
            {
                "name": "Wordstack",
                "status": "On Google Play",
                "live": True,
                "text": "English vocabulary from A1 to C2: a placement test sets your level, lessons of 25 words with flashcards and quizzes, a review queue for missed words, your own word lists with automatic translation and an offline translator. Streaks, goals and a word-of-the-day widget help you keep going.",
                "stack": "Compose Multiplatform, Room, Koin, MVI",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.wordstack.wordstack")],
            },
        ],
        "experience_title": "Experience",
        "experience_intro": "Product companies, outsourcing and my own apps: phones, cars, medical devices and smart glasses.",
        "experience": [
            ("2024 — now", "Samsung R&D Institute Ukraine", "Senior Software Engineer. Android and Kotlin Multiplatform apps, server-side APIs, user interface for smart glasses on LVGL."),
            ("2018 — 2023", "GlobalLogic", "Android Automotive on pure AOSP: HAL, Car API, SystemUI and CAN bus data. Then medical apps: connected devices and an SDK that calculates insulin doses in real time."),
            ("2023", "Diceus", "Insurance app built by a team of three and released to Google Play."),
            ("Earlier", "Apex Tech, Digitain, Paladin Engineering", "Marketplace and courier apps for Alibaba, a cashier app for sports betting, a medical clinic app."),
        ],
        "contact_title": "Let’s talk",
        "contact_intro": "Write a few lines about your idea or the role. I reply within a day.",
        "channels": [("Telegram", f"https://t.me/{TELEGRAM}", f"@{TELEGRAM}"), ("LinkedIn", f"https://www.linkedin.com/in/{LINKEDIN}", "maksym-fedchuk"), ("GitHub", f"https://github.com/{GITHUB}", GITHUB)],
        "footer_place": "Cannes, France. Remote worldwide.",
        "footer_edu": "Kharkiv Polytechnic Institute",
    },
    "uk": {
        "path": "uk/",
        "lang_name": "Українська",
        "title": "Максим Федчук — розробник Android, iOS і бекенду",
        "description": "Senior software engineer у Каннах, Франція. Android, iOS на Kotlin Multiplatform і бекенд на Ktor та Spring Boot.",
        "skip": "Перейти до змісту",
        "nav": {"services": "Послуги", "projects": "Проєкти", "experience": "Досвід", "contact": "Контакти"},
        "name": "Максим Федчук",
        "headline": "Створюю мобільні застосунки і сервери для них.",
        "lead": "Senior software engineer у Каннах, Франція. Нативний Android, iOS зі спільного коду на Kotlin і бекенд, з яким працює ваш застосунок: від першого екрана до релізу в магазині та продакшн-сервера.",
        "primary": "Обговорити проєкт",
        "secondary": "Переглянути проєкти",
        "cv": "Резюме",
        "cv_download": "Завантажити резюме (PDF)",
        "tree_root": "Спільний Kotlin: логіка, мережа, дані",
        "tree_label": "Одна кодова база на Kotlin, три платформи",
        "targets": [
            ("androidMain", "Android-застосунок", "android"),
            ("iosMain", "iOS-застосунок", "ios"),
            ("jvmMain", "Серверне API", "backend"),
        ],
        "services_title": "Що я можу для вас зробити",
        "services_intro": "Візьму окрему частину або весь продукт. Працюю як фрилансер або у вашій команді, віддалено чи на місці в Каннах.",
        "services": [
            {
                "id": "android",
                "name": "Android-застосунки",
                "text": "Нативні застосунки на Kotlin і Jetpack Compose: робота офлайн, фонова синхронізація, push-сповіщення, покупки в застосунку та акуратний реліз у Google Play. Знаю Android і нижче рівня застосунків: Android Automotive на AOSP, HAL, CarService і SystemUI.",
                "stack": "Kotlin, Jetpack Compose, Coroutines, Room, Koin, MVI",
            },
            {
                "id": "ios",
                "name": "iOS-застосунки",
                "text": "Застосунки для iPhone на тому ж коді Kotlin, що й Android: екрани на Compose Multiplatform або SwiftUI поверх спільної логіки. Камера, геолокація і сповіщення лишаються нативними.",
                "stack": "Compose Multiplatform, SwiftUI, Kotlin/Native",
            },
            {
                "id": "kmp",
                "name": "Kotlin Multiplatform",
                "text": "Одна кодова база для Android та iOS: спільні бізнес-логіка, мережа й база даних, а expect/actual там, де платформі потрібен власний код. Можу поступово перевести наявний Android-застосунок на KMP без переписування з нуля.",
                "stack": "KMP, Compose Multiplatform, Ktor client, Room, Koin",
            },
            {
                "id": "backend",
                "name": "Бекенд і API",
                "text": "REST API та адмінпанелі для ваших застосунків: автентифікація, ролі, платежі, оновлення в реальному часі, документація у Swagger. Розгортання через Docker і CI/CD на вашому хмарному сервері.",
                "stack": "Ktor, Spring Boot, PostgreSQL, Flyway, Kafka, Docker, GitHub Actions",
            },
        ],
        "cta": "Розкажіть про свій проєкт",
        "cta_subject": "Запит щодо проєкту",
        "projects_title": "Проєкти",
        "projects_intro": "Продукти, які я спроєктував і створив повністю: від бази даних до екранів застосунку.",
        "projects": [
            {
                "name": "Worktick",
                "status": "У Google Play",
                "live": True,
                "text": "Застосунок для виїзних бригад: замовлення, розклад, клієнти, маршрути й фотозвіти, а також сайт і сервер, що синхронізує команду.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Ktor, PostgreSQL",
                "links": [("Сайт", "https://getworktick.com"), ("Google Play", "https://play.google.com/store/apps/details?id=com.getworktick.app")],
            },
            {
                "name": "Spendix",
                "status": "У Google Play",
                "live": True,
                "text": "Бюджет без акаунта й підключення до банку: швидке додавання витрат, покупки в будь-якій валюті за курсом на дату, місячні бюджети й ліміти за категоріями, тренди за пів року, борги та експорт у CSV. Усі дані лишаються на телефоні.",
                "stack": "",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.spendix")],
            },
            {
                "name": "Passly",
                "status": "Відкритий код",
                "live": False,
                "text": "Платформа для ресторанів: меню й зали, замовлення столу раундами, оплата частинами в кількох валютах, ваучери та кухонний екран, що оновлюється в реальному часі.",
                "stack": "Kotlin, Spring Boot 4, PostgreSQL, Server-Sent Events, Kafka, Docker",
                "links": [("Код", "https://github.com/fedchuk/passly-server"), ("Документація API", "https://passly.fedchuk.dev/swagger-ui.html")],
            },
            {
                "name": "Wordstack",
                "status": "У Google Play",
                "live": True,
                "text": "Англійські слова від A1 до C2: тест визначає рівень, уроки по 25 слів із картками й тестами, черга повторення для помилок, власні списки слів з автоматичним перекладом і офлайн-перекладач. Серії днів, цілі та віджет «слово дня» допомагають не кидати.",
                "stack": "Compose Multiplatform, Room, Koin, MVI",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.wordstack.wordstack")],
            },
        ],
        "experience_title": "Досвід",
        "experience_intro": "Продуктові компанії, аутсорс і власні застосунки: телефони, автомобілі, медичні пристрої та смарт-окуляри.",
        "experience": [
            ("2024 — зараз", "Samsung R&D Institute Ukraine", "Senior Software Engineer. Застосунки на Android і Kotlin Multiplatform, серверні API, інтерфейс для смарт-окулярів на LVGL."),
            ("2018 — 2023", "GlobalLogic", "Android Automotive на чистому AOSP: HAL, Car API, SystemUI і дані CAN-шини. Потім медичні застосунки: підключені пристрої та SDK, що розраховує дози інсуліну в реальному часі."),
            ("2023", "Diceus", "Страховий застосунок, створений командою з трьох людей і випущений у Google Play."),
            ("Раніше", "Apex Tech, Digitain, Paladin Engineering", "Маркетплейс і застосунок для кур’єрів для Alibaba, касовий застосунок для ставок на спорт, застосунок медичної клініки."),
        ],
        "contact_title": "Поговорімо",
        "contact_intro": "Напишіть кілька рядків про ідею чи вакансію. Відповідаю протягом дня.",
        "channels": [("Telegram", f"https://t.me/{TELEGRAM}", f"@{TELEGRAM}"), ("LinkedIn", f"https://www.linkedin.com/in/{LINKEDIN}", "maksym-fedchuk"), ("GitHub", f"https://github.com/{GITHUB}", GITHUB)],
        "footer_place": "Канни, Франція. Працюю віддалено з усім світом.",
        "footer_edu": "Харківський політехнічний інститут",
    },
}


def e(text):
    return html.escape(text, quote=True)


def mailto(subject):
    return f"mailto:{EMAIL}?subject={subject.replace(' ', '%20')}"


def render(lang, c):
    prefix = "../" * c["path"].count("/")
    assets = f"{prefix}assets"
    other = [(code, data) for code, data in CONTENT.items() if code != lang]
    alternates = "\n".join(
        f'    <link rel="alternate" hreflang="{code}" href="{SITE_URL}/{data["path"]}">' for code, data in CONTENT.items()
    )
    switch = "".join(
        f'<a class="lang" href="{prefix}{data["path"] or "./"}" hreflang="{code}" lang="{code}">{e(data["lang_name"])}</a>'
        for code, data in other
    )
    person = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": c["name"],
        "url": f"{SITE_URL}/{c['path']}",
        "jobTitle": "Senior Software Engineer",
        "address": {"@type": "PostalAddress", "addressLocality": "Cannes", "addressCountry": "FR"},
        "sameAs": [f"https://github.com/{GITHUB}", f"https://www.linkedin.com/in/{LINKEDIN}", f"https://t.me/{TELEGRAM}"],
    }

    targets = "\n".join(
        f'            <li><a href="#{anchor}"><code>{e(source)}</code><b>{e(label)}</b></a></li>'
        for source, label, anchor in c["targets"]
    )

    services = "\n".join(
        f"""          <li class="row" id="{s['id']}">
            <h3>{e(s['name'])}</h3>
            <div class="row-body">
              <p>{e(s['text'])}</p>
              <p class="stack">{e(s['stack'])}</p>
            </div>
          </li>"""
        for s in c["services"]
    )

    def project(p):
        links = "".join(f'<a href="{e(url)}">{e(label)}</a>' for label, url in p["links"])
        links_html = f'\n              <p class="links">{links}</p>' if links else ""
        status_class = "status live" if p["live"] else "status"
        stack_html = f'\n              <p class="stack">{e(p["stack"])}</p>' if p["stack"] else ""
        return f"""          <li class="row">
            <div>
              <h3>{e(p['name'])}</h3>
              <p class="{status_class}">{e(p['status'])}</p>
            </div>
            <div class="row-body">
              <p>{e(p['text'])}</p>{stack_html}{links_html}
            </div>
          </li>"""

    projects = "\n".join(project(p) for p in c["projects"])

    experience = "\n".join(
        f"""          <li class="row">
            <div>
              <p class="years">{e(years)}</p>
              <h3>{e(place)}</h3>
            </div>
            <div class="row-body">
              <p>{e(text)}</p>
            </div>
          </li>"""
        for years, place, text in c["experience"]
    )

    channels = "\n".join(
        f'          <li><a href="{e(url)}">{e(name)}<span>{e(handle)}</span></a></li>' for name, url, handle in c["channels"]
    )

    nav = c["nav"]
    return f"""<!doctype html>
<html lang="{lang}">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{e(c['title'])}</title>
    <meta name="description" content="{e(c['description'])}">
    <link rel="canonical" href="{SITE_URL}/{c['path']}">
{alternates}
    <link rel="alternate" hreflang="x-default" href="{SITE_URL}/">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{e(c['title'])}">
    <meta property="og:description" content="{e(c['description'])}">
    <meta property="og:url" content="{SITE_URL}/{c['path']}">
    <meta name="theme-color" content="#f2f3f6" media="(prefers-color-scheme: light)">
    <meta name="theme-color" content="#12151c" media="(prefers-color-scheme: dark)">
    <link rel="icon" href="{prefix}favicon.ico" sizes="48x48">
    <link rel="icon" href="{assets}/favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="{assets}/apple-touch-icon.png">
    <link rel="manifest" href="{assets}/site.webmanifest">
    <link rel="preload" href="{assets}/fonts/unbounded-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="{assets}/site.css">
    <script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
  </head>
  <body>
    <a class="skip" href="#main">{e(c['skip'])}</a>
    <header class="site-header">
      <div class="wrap">
        <a class="brand" href="{prefix}{c['path'] or './'}">{e(c['name'])}</a>
        <nav class="nav" aria-label="{e(c['name'])}">
          <a class="page-link" href="#services">{e(nav['services'])}</a>
          <a class="page-link" href="#projects">{e(nav['projects'])}</a>
          <a class="page-link" href="#experience">{e(nav['experience'])}</a>
          <a class="page-link" href="#contact">{e(nav['contact'])}</a>
          <a class="cv-link" href="{assets}/{CV_FILE}" target="_blank" rel="noopener">{e(c['cv'])}</a>
          {switch}
        </nav>
      </div>
    </header>
    <main id="main">
      <section class="hero">
        <div class="wrap">
          <div>
            <h1>{e(c['headline'])}</h1>
            <p class="lead">{e(c['lead'])}</p>
            <p class="actions">
              <a class="button primary" href="{mailto(c['cta_subject'])}">{e(c['primary'])}</a>
              <a class="button" href="#projects">{e(c['secondary'])}</a>
              <a class="button" href="{assets}/{CV_FILE}" target="_blank" rel="noopener">{e(c['cv_download'])}</a>
            </p>
          </div>
          <div class="targets" role="group" aria-label="{e(c['tree_label'])}">
            <p class="root"><strong>commonMain</strong><span>{e(c['tree_root'])}</span></p>
            <ul class="branches">
{targets}
            </ul>
          </div>
        </div>
      </section>
      <section class="section" id="services" aria-labelledby="services-title">
        <div class="wrap">
          <div class="section-head">
            <h2 id="services-title">{e(c['services_title'])}</h2>
            <p>{e(c['services_intro'])}</p>
          </div>
          <ul class="rows">
{services}
          </ul>
          <p class="cta"><a class="button primary" href="{mailto(c['cta_subject'])}">{e(c['cta'])}</a></p>
        </div>
      </section>
      <section class="section" id="projects" aria-labelledby="projects-title">
        <div class="wrap">
          <div class="section-head">
            <h2 id="projects-title">{e(c['projects_title'])}</h2>
            <p>{e(c['projects_intro'])}</p>
          </div>
          <ul class="rows">
{projects}
          </ul>
        </div>
      </section>
      <section class="section" id="experience" aria-labelledby="experience-title">
        <div class="wrap">
          <div class="section-head">
            <h2 id="experience-title">{e(c['experience_title'])}</h2>
            <p>{e(c['experience_intro'])}</p>
          </div>
          <ol class="rows">
{experience}
          </ol>
        </div>
      </section>
      <section class="section contact" id="contact" aria-labelledby="contact-title">
        <div class="wrap">
          <div class="section-head">
            <h2 id="contact-title">{e(c['contact_title'])}</h2>
            <p>{e(c['contact_intro'])}</p>
          </div>
          <a class="email" href="{mailto(c['cta_subject'])}">{e(EMAIL)}</a>
          <ul class="channels">
{channels}
          </ul>
          <p><a class="button" href="{assets}/{CV_FILE}" target="_blank" rel="noopener">{e(c['cv_download'])}</a></p>
        </div>
      </section>
    </main>
    <footer class="site-footer">
      <div class="wrap">
        <p>{e(c['footer_place'])}</p>
        <p>{e(c['footer_edu'])}</p>
      </div>
    </footer>
  </body>
</html>
"""


def main():
    for lang, content in CONTENT.items():
        target = ROOT / content["path"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(lang, content), encoding="utf-8")
        print(f"wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
