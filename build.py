import hashlib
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
# Changes whenever site.css changes, so browsers and the CDN load the new styles at once.
CSS_VERSION = hashlib.sha256((ROOT / "assets" / "site.css").read_bytes()).hexdigest()[:10]

# Kind and technologies of each project, the same in every language. They drive the project filters.
# Keyed by a link the project has in every language, because project names are translated.
PROJECT_TAGS = {
    "https://play.google.com/store/apps/details?id=com.getworktick.app": ("app", ["kmp", "backend"]),
    "https://play.google.com/store/apps/details?id=com.fedchuk.spendix": ("app", ["kmp"]),
    "https://github.com/fedchuk/passly-server": ("app", ["backend"]),
    "https://play.google.com/store/apps/details?id=com.wordstack.wordstack": ("app", ["kmp"]),
    "https://play.google.com/store/apps/details?id=dev.fedchuk.taffrail": ("app", ["kmp"]),
    "https://play.google.com/store/apps/details?id=dev.fedchuk.plugly": ("app", ["flutter"]),
    "https://play.google.com/store/apps/details?id=com.fedchuk.deberc": ("game", ["kmp"]),
    "https://play.google.com/store/apps/details?id=com.fedchuk.barajaviva": ("game", ["kmp"]),
    "https://play.google.com/store/apps/details?id=com.fedchuk.belotevive": ("game", ["kmp"]),
    "https://play.google.com/store/apps/details?id=dev.fedchuk.route1000": ("game", ["kmp"]),
}


def project_tags(p):
    tags = [PROJECT_TAGS[url] for _, url in p["links"] if url in PROJECT_TAGS]
    if len(tags) != 1:
        raise SystemExit(f"Project {p['name']!r}: add exactly one of its links to PROJECT_TAGS")
    return tags[0]
KINDS = ["app", "game"]
TECHS = ["kmp", "flutter", "backend"]
TECH_NAMES = {"kmp": "KMP", "flutter": "Flutter"}

CONTENT = {
    "en": {
        "path": "",
        "lang_name": "English",
        "lang_short": "EN",
        "locale": "en_US",
        "title": "Android & iOS App Developer · KMP, Flutter | Maksym Fedchuk",
        "description": "Android and iOS app developer in Cannes, France: Kotlin Multiplatform, Flutter and native Kotlin apps, plus backends in Ktor and Spring Boot.",
        "skip": "Skip to content",
        "nav": {"services": "Services", "projects": "Projects", "experience": "Experience", "contact": "Contact"},
        "name": "Maksym Fedchuk",
        "headline": "I build mobile apps and the servers behind them.",
        "lead": "Senior software engineer based in Cannes, France. Android and iOS apps in native Kotlin, Kotlin Multiplatform or Flutter, and the backend your app talks to, from the first screen to the store release and the production server.",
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
        "services_title": "Android, iOS and backend development",
        "services_intro": "Pick one part or hand over the whole product. I work as a freelancer or as part of your team, remotely or on site in Cannes.",
        "services": [
            {
                "id": "android",
                "name": "Android app development",
                "text": "Native apps in Kotlin and Jetpack Compose: offline-first data, background sync, push notifications, in-app purchases and a clean release to Google Play. I also know Android below the app layer: Android Automotive on AOSP, HAL, CarService and SystemUI.",
                "stack": "Kotlin, Jetpack Compose, Coroutines, Room, Koin, MVI",
            },
            {
                "id": "ios",
                "name": "iOS app development",
                "text": "iPhone apps built from the same Kotlin code as Android, with Compose Multiplatform screens or SwiftUI on top of shared logic. Platform features like camera, location and notifications stay native.",
                "stack": "Compose Multiplatform, SwiftUI, Kotlin/Native",
            },
            {
                "id": "kmp",
                "name": "Kotlin Multiplatform (KMP)",
                "text": "One codebase for Android and iOS: shared business logic, networking and database, with expect/actual where a platform needs its own code. I can also move an existing Android app to KMP step by step, without a rewrite.",
                "stack": "KMP, Compose Multiplatform, Ktor client, Room, Koin",
            },
            {
                "id": "flutter",
                "name": "Flutter apps",
                "text": "Cross-platform apps in Flutter when one shared UI for Android and iOS is the fastest way to your release: custom designs, animations, Firebase, payments and store publishing. I help you choose between Flutter and Kotlin Multiplatform before the first line of code.",
                "stack": "Flutter, Dart, Firebase, REST APIs",
            },
            {
                "id": "backend",
                "name": "Backend development with Spring Boot",
                "text": "Server applications and REST APIs in Java and Kotlin on Spring Boot: Spring Data JPA and Hibernate, Spring Security with JWT, PostgreSQL with Flyway migrations, Kafka for events, OpenAPI documentation and tests with Testcontainers. Deployed with Docker and CI/CD to a server you own.",
                "stack": "Java, Kotlin, Spring Boot, Hibernate / JPA, Spring Security, PostgreSQL, Kafka, Docker",
            },
            {
                "id": "ktor",
                "name": "Backend development with Ktor",
                "text": "Lightweight Kotlin servers on Ktor for mobile apps: REST and WebSocket APIs, authentication, push notifications and real-time updates with Server-Sent Events, PostgreSQL with Exposed. One language from the app to the server, so models and logic can be shared through Kotlin Multiplatform.",
                "stack": "Kotlin, Ktor, Exposed, PostgreSQL, Flyway, Docker",
            },
            {
                "id": "saas",
                "name": "SaaS development",
                "text": "Web platforms and SaaS products with mobile apps: multi-tenant architecture, user roles and permissions, subscriptions and payments, an admin panel, analytics and a public API. Built to start small and grow with your customers.",
                "stack": "Spring Boot, Ktor, PostgreSQL, Kafka, Docker, CI/CD",
            },
            {
                "id": "turnkey",
                "name": "Turnkey app development and MVP",
                "text": "Your product end to end from one developer: requirements and architecture, mobile apps, backend and admin panel, store publishing, server setup and support after launch. A good fit for startups that need an MVP fast and for businesses that want a finished product instead of several contractors.",
                "stack": "Android, iOS, KMP or Flutter, Spring Boot or Ktor, PostgreSQL",
            },
        ],
        "cta": "Tell me about your project",
        "cta_subject": "Project inquiry",
        "projects_title": "Projects",
        "projects_intro": "Products I designed and built end to end, from database to app screens.",
        "filters": {
            "kind": "Show",
            "all": "All",
            "app": "Apps",
            "game": "Games",
            "tech": "Technology",
            "backend": "Backend",
            "empty": "Nothing here yet for this combination.",
        },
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
            {
                "name": "Taffrail",
                "status": "On Google Play",
                "live": True,
                "text": "Boat speedometer: big speed over ground in knots, course and speed trend, a high-contrast mode for bright sun, track recording on a map with GPX and FIT export, and an anchor alarm that keeps watching with the screen off. Location never leaves the phone.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Room, Koin, MapLibre, Google Play Billing",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.taffrail")],
            },
            {
                "name": "Debertz",
                "status": "On Google Play",
                "live": True,
                "text": "Debertz (Klaberjass) against bots: 2, 3 or 4 players or two pairs, games to 301, 501 or 1001, three bot levels, optional house rules, per-mode statistics and saved games.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, rules engine and bots in pure Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.deberc")],
            },
            {
                "name": "Baraja Viva",
                "status": "On Google Play",
                "live": True,
                "text": "Five classic games with the Spanish deck against the computer: Chinchón, Brisca, Escoba, Tute and Siete y medio. Argentina or Spain rules for Chinchón, pairs or one on one, three levels, hints, statistics and rules with examples. Works offline, no account.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, rules engine and bots in pure Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.barajaviva")],
            },
            {
                "name": "Belote Vive",
                "status": "On Google Play",
                "live": True,
                "text": "Classic Belote and Coinche against bots, two against two: tierce, cinquante, cent and carrés, belote and rebelote, coinche and surcoinche, three bot levels, games to 500, 1000 or 2000 and statistics for each game. Works offline, no chips and no casino.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, rules engine and bots in pure Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.belotevive")],
            },
            {
                "name": "Route 1000 km",
                "status": "On Google Play",
                "live": True,
                "text": "A road-race card game with electric cars for 2 to 4 players: drive exactly 1000 km with distance cards, slow the bots down with hazards, get going again with remedies, lay down safeties and answer with a coup fourré. Three bot levels, matches to 2500, 5000 or 10000 and statistics. Works offline.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, rules engine and bots in pure Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.route1000")],
            },
            {
                "name": "Plugly",
                "status": "On Google Play",
                "live": True,
                "text": "Map of EV charging stations filtered for your car: pick your model once and only the stations with its connectors and the power you need stay on the map, with live result counts as you filter. Station details with cost and last update, directions in Google Maps or Waze, favorites, place search, recently viewed areas offline. No account and no tracking.",
                "stack": "Flutter, Dart, Riverpod, freezed, drift, flutter_map, Open Charge Map API",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.plugly")],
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
        "faq_title": "FAQ",
        "faq_intro": "Common questions about mobile app development with me.",
        "faq": [
            ("Do you build apps for both Android and iOS?", "Yes. I build native Android apps in Kotlin, and apps for both Android and iOS from one codebase with Kotlin Multiplatform or Flutter. I take care of publishing to Google Play and the App Store."),
            ("Kotlin Multiplatform or Flutter: which should I choose?", "Flutter shares the whole UI and is often the fastest way to a first release with a custom design. Kotlin Multiplatform shares business logic while keeping native performance and platform features, and it fits well if you already have an Android app or a Kotlin backend. I recommend one after looking at your project."),
            ("Can you build the backend for my app too?", "Yes. I build REST APIs and admin panels with Ktor and Spring Boot on PostgreSQL, with authentication, payments and real-time updates, and deploy them with Docker and CI/CD to a server you own."),
            ("Can you take over an existing app?", "Yes. I can update and fix an existing Android app, add new features, or move it to Kotlin Multiplatform step by step to get an iOS version without a full rewrite."),
            ("How do we start?", "Write me a few lines about your idea. I reply within a day, ask the questions that matter and send you an estimate of time and cost."),
            ("Do you build SaaS products and turnkey apps?", "Yes. I can take the whole product: mobile apps, backend, admin panel, store publishing and server setup, or a quick MVP to test your idea. You get one contact person and source code that belongs to you."),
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
        "lang_short": "UA",
        "locale": "uk_UA",
        "title": "Розробка Android та iOS застосунків · KMP, Flutter | Максим Федчук",
        "description": "Розробка застосунків для Android та iOS: Kotlin Multiplatform, Flutter, нативний Kotlin і бекенд на Ktor та Spring Boot. Канни, Франція.",
        "skip": "Перейти до змісту",
        "nav": {"services": "Послуги", "projects": "Проєкти", "experience": "Досвід", "contact": "Контакти"},
        "name": "Максим Федчук",
        "headline": "Створюю мобільні застосунки і сервери для них.",
        "lead": "Senior software engineer у Каннах, Франція. Застосунки для Android та iOS на нативному Kotlin, Kotlin Multiplatform чи Flutter і бекенд, з яким працює ваш застосунок: від першого екрана до релізу в магазині та продакшн-сервера.",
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
        "services_title": "Розробка Android, iOS і бекенду",
        "services_intro": "Візьму окрему частину або весь продукт. Працюю як фрилансер або у вашій команді, віддалено чи на місці в Каннах.",
        "services": [
            {
                "id": "android",
                "name": "Розробка Android-застосунків",
                "text": "Нативні застосунки на Kotlin і Jetpack Compose: робота офлайн, фонова синхронізація, push-сповіщення, покупки в застосунку та акуратний реліз у Google Play. Знаю Android і нижче рівня застосунків: Android Automotive на AOSP, HAL, CarService і SystemUI.",
                "stack": "Kotlin, Jetpack Compose, Coroutines, Room, Koin, MVI",
            },
            {
                "id": "ios",
                "name": "Розробка iOS-застосунків",
                "text": "Застосунки для iPhone на тому ж коді Kotlin, що й Android: екрани на Compose Multiplatform або SwiftUI поверх спільної логіки. Камера, геолокація і сповіщення лишаються нативними.",
                "stack": "Compose Multiplatform, SwiftUI, Kotlin/Native",
            },
            {
                "id": "kmp",
                "name": "Kotlin Multiplatform (KMP)",
                "text": "Одна кодова база для Android та iOS: спільні бізнес-логіка, мережа й база даних, а expect/actual там, де платформі потрібен власний код. Можу поступово перевести наявний Android-застосунок на KMP без переписування з нуля.",
                "stack": "KMP, Compose Multiplatform, Ktor client, Room, Koin",
            },
            {
                "id": "flutter",
                "name": "Застосунки на Flutter",
                "text": "Кросплатформні застосунки на Flutter, коли спільний інтерфейс для Android та iOS — найшвидший шлях до релізу: власний дизайн, анімації, Firebase, платежі й публікація в магазинах. Допоможу обрати між Flutter і Kotlin Multiplatform ще до першого рядка коду.",
                "stack": "Flutter, Dart, Firebase, REST API",
            },
            {
                "id": "backend",
                "name": "Розробка бекенду на Spring Boot",
                "text": "Серверні застосунки й REST API на Java та Kotlin зі Spring Boot: Spring Data JPA і Hibernate, Spring Security з JWT, PostgreSQL з міграціями Flyway, Kafka для подій, документація OpenAPI і тести з Testcontainers. Розгортання через Docker і CI/CD на вашому сервері.",
                "stack": "Java, Kotlin, Spring Boot, Hibernate / JPA, Spring Security, PostgreSQL, Kafka, Docker",
            },
            {
                "id": "ktor",
                "name": "Розробка бекенду на Ktor",
                "text": "Легкі сервери на Kotlin і Ktor для мобільних застосунків: REST і WebSocket API, автентифікація, push-сповіщення та оновлення в реальному часі через Server-Sent Events, PostgreSQL з Exposed. Одна мова від застосунку до сервера, тож моделі й логіку можна ділити через Kotlin Multiplatform.",
                "stack": "Kotlin, Ktor, Exposed, PostgreSQL, Flyway, Docker",
            },
            {
                "id": "saas",
                "name": "Розробка SaaS",
                "text": "Вебплатформи та SaaS-продукти з мобільними застосунками: мультитенантна архітектура, ролі й права користувачів, підписки та платежі, адмінпанель, аналітика й публічне API. Продукт, що стартує з малого й росте разом з вашими клієнтами.",
                "stack": "Spring Boot, Ktor, PostgreSQL, Kafka, Docker, CI/CD",
            },
            {
                "id": "turnkey",
                "name": "Розробка застосунків під ключ і MVP",
                "text": "Ваш продукт від початку до кінця в одного розробника: вимоги й архітектура, мобільні застосунки, бекенд і адмінпанель, публікація в магазинах, налаштування сервера та підтримка після запуску. Підходить стартапам, яким швидко потрібен MVP, і бізнесу, що хоче готовий продукт замість кількох підрядників.",
                "stack": "Android, iOS, KMP або Flutter, Spring Boot або Ktor, PostgreSQL",
            },
        ],
        "cta": "Розкажіть про свій проєкт",
        "cta_subject": "Запит щодо проєкту",
        "projects_title": "Проєкти",
        "projects_intro": "Продукти, які я спроєктував і створив повністю: від бази даних до екранів застосунку.",
        "filters": {
            "kind": "Показати",
            "all": "Усі",
            "app": "Застосунки",
            "game": "Ігри",
            "tech": "Технологія",
            "backend": "Бекенд",
            "empty": "Для такого поєднання поки нічого немає.",
        },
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
            {
                "name": "Taffrail",
                "status": "У Google Play",
                "live": True,
                "text": "Спідометр для човна: велика швидкість над ґрунтом у вузлах, курс і тренд швидкості, контрастний режим для яскравого сонця, запис треків на мапі з експортом GPX і FIT та якірна тривога, що працює з вимкненим екраном. Розташування не залишає телефон.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Room, Koin, MapLibre, Google Play Billing",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.taffrail")],
            },
            {
                "name": "Деберц",
                "status": "У Google Play",
                "live": True,
                "text": "Деберц (клаберяс) проти ботів: 2, 3 чи 4 гравці або дві пари, гра до 301, 501 чи 1001, три рівні ботів, додаткові правила, статистика за режимами та збереження партій.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, рушій правил і боти на чистому Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.deberc")],
            },
            {
                "name": "Baraja Viva",
                "status": "У Google Play",
                "live": True,
                "text": "П’ять класичних ігор з іспанською колодою проти комп’ютера: Чинчон, Бриска, Ескоба, Туте й Сьєте-і-медіо. Правила Аргентини чи Іспанії для чинчону, пари або один на один, три рівні, підказки, статистика й правила з прикладами. Працює офлайн, без акаунта.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, рушій правил і боти на чистому Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.barajaviva")],
            },
            {
                "name": "Belote Vive",
                "status": "У Google Play",
                "live": True,
                "text": "Класичний белот і коанш проти ботів, двоє на двоє: терц, полтинник, сотня й каре, белот і ребелот, коанш і сюркоанш, три рівні ботів, партії до 500, 1000 чи 2000 і статистика для кожної гри. Працює офлайн, без фішок і казино.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, рушій правил і боти на чистому Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.belotevive")],
            },
            {
                "name": "Route 1000 km",
                "status": "У Google Play",
                "live": True,
                "text": "Карткові перегони на електромобілях для 2–4 гравців: проїдьте рівно 1000 км картами пробігу, гальмуйте ботів атаками, повертайтеся в дорогу ремонтом і зарядкою, ставте захисти й відповідайте контратакою. Три рівні ботів, партії до 2500, 5000 чи 10000 і статистика. Працює офлайн.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, рушій правил і боти на чистому Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.route1000")],
            },
            {
                "name": "Plugly",
                "status": "У Google Play",
                "live": True,
                "text": "Мапа зарядних станцій для електромобілів, відфільтрована під ваше авто: оберіть модель один раз, і на мапі лишаться лише станції з її роз’ємами та потрібною потужністю, а кількість результатів видно ще до застосування фільтра. Деталі станції з вартістю й датою оновлення, маршрут у Google Maps чи Waze, обране, пошук місць, нещодавно переглянуті райони офлайн. Без акаунта й без стеження.",
                "stack": "Flutter, Dart, Riverpod, freezed, drift, flutter_map, API Open Charge Map",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.plugly")],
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
        "faq_title": "Часті запитання",
        "faq_intro": "Що зазвичай питають про розробку мобільних застосунків.",
        "faq": [
            ("Ви робите застосунки і для Android, і для iOS?", "Так. Пишу нативні Android-застосунки на Kotlin, а для обох платформ — одну кодову базу на Kotlin Multiplatform або Flutter. Публікацію в Google Play та App Store беру на себе."),
            ("Kotlin Multiplatform чи Flutter: що обрати?", "Flutter робить спільним увесь інтерфейс і часто найшвидше веде до першого релізу з власним дизайном. Kotlin Multiplatform робить спільною бізнес-логіку, зберігаючи нативну швидкодію та можливості платформ, і добре підходить, якщо у вас уже є Android-застосунок чи бекенд на Kotlin. Пораджу після знайомства з проєктом."),
            ("Чи можете ви зробити і бекенд для застосунку?", "Так. Роблю REST API та адмінпанелі на Ktor і Spring Boot з PostgreSQL: автентифікація, платежі, оновлення в реальному часі. Розгортаю через Docker і CI/CD на вашому сервері."),
            ("Чи візьметеся за наявний застосунок?", "Так. Можу оновити й виправити наявний Android-застосунок, додати нові функції або поступово перевести його на Kotlin Multiplatform, щоб отримати версію для iOS без переписування з нуля."),
            ("З чого почати?", "Напишіть кілька рядків про ідею. Я відповім протягом дня, поставлю важливі запитання й надішлю оцінку термінів і вартості."),
            ("Чи робите ви SaaS і застосунки під ключ?", "Так. Можу взяти весь продукт: мобільні застосунки, бекенд, адмінпанель, публікацію в магазинах і налаштування сервера, або швидкий MVP, щоб перевірити ідею. У вас один контакт і вихідний код, що належить вам."),
        ],
        "contact_title": "Поговорімо",
        "contact_intro": "Напишіть кілька рядків про ідею чи вакансію. Відповідаю протягом дня.",
        "channels": [("Telegram", f"https://t.me/{TELEGRAM}", f"@{TELEGRAM}"), ("LinkedIn", f"https://www.linkedin.com/in/{LINKEDIN}", "maksym-fedchuk"), ("GitHub", f"https://github.com/{GITHUB}", GITHUB)],
        "footer_place": "Канни, Франція. Працюю віддалено з усім світом.",
        "footer_edu": "Харківський політехнічний інститут",
    },
    "fr": {
        "path": "fr/",
        "lang_name": "Français",
        "lang_short": "FR",
        "locale": "fr_FR",
        "title": "Développeur d’applications Android et iOS à Cannes | Maksym Fedchuk",
        "description": "Création d’applications mobiles Android et iOS à Cannes, Nice et sur la Côte d’Azur : Kotlin Multiplatform, Flutter, Kotlin natif et backend Ktor ou Spring Boot.",
        "skip": "Aller au contenu",
        "nav": {"services": "Services", "projects": "Projets", "experience": "Expérience", "contact": "Contact"},
        "name": "Maksym Fedchuk",
        "headline": "Je crée des applications mobiles et les serveurs qui les font tourner.",
        "lead": "Ingénieur logiciel senior basé à Cannes. Applications Android et iOS en Kotlin natif, Kotlin Multiplatform ou Flutter, et le backend de votre application, du premier écran à la publication sur les stores et au serveur de production.",
        "primary": "Parler de votre projet",
        "secondary": "Voir les projets",
        "cv": "CV",
        "cv_download": "Télécharger le CV (PDF)",
        "tree_root": "Kotlin partagé : logique, réseau, données",
        "tree_label": "Une seule base de code Kotlin, trois cibles",
        "targets": [
            ("androidMain", "Application Android", "android"),
            ("iosMain", "Application iOS", "ios"),
            ("jvmMain", "API serveur", "backend"),
        ],
        "services_title": "Développement Android, iOS et backend",
        "services_intro": "Une partie du projet ou le produit complet. Je travaille en freelance ou au sein de votre équipe, à distance ou sur place à Cannes et sur la Côte d’Azur.",
        "services": [
            {
                "id": "android",
                "name": "Développement d’applications Android",
                "text": "Applications natives en Kotlin et Jetpack Compose : fonctionnement hors ligne, synchronisation en arrière-plan, notifications push, achats intégrés et publication soignée sur Google Play. Je connais aussi Android en profondeur : Android Automotive sur AOSP, HAL, CarService et SystemUI.",
                "stack": "Kotlin, Jetpack Compose, Coroutines, Room, Koin, MVI",
            },
            {
                "id": "ios",
                "name": "Développement d’applications iOS",
                "text": "Applications iPhone construites à partir du même code Kotlin qu’Android, avec des écrans Compose Multiplatform ou SwiftUI au-dessus de la logique partagée. Caméra, géolocalisation et notifications restent natives.",
                "stack": "Compose Multiplatform, SwiftUI, Kotlin/Native",
            },
            {
                "id": "kmp",
                "name": "Kotlin Multiplatform (KMP)",
                "text": "Une seule base de code pour Android et iOS : logique métier, réseau et base de données partagés, avec expect/actual là où une plateforme a besoin de son propre code. Je peux aussi migrer progressivement une application Android existante vers KMP, sans tout réécrire.",
                "stack": "KMP, Compose Multiplatform, Ktor client, Room, Koin",
            },
            {
                "id": "flutter",
                "name": "Applications Flutter",
                "text": "Applications multiplateformes en Flutter quand une interface commune pour Android et iOS est le chemin le plus rapide vers la sortie : design sur mesure, animations, Firebase, paiements et publication sur les stores. Je vous aide à choisir entre Flutter et Kotlin Multiplatform avant la première ligne de code.",
                "stack": "Flutter, Dart, Firebase, API REST",
            },
            {
                "id": "backend",
                "name": "Développement backend Spring Boot",
                "text": "Applications serveur et API REST en Java et Kotlin avec Spring Boot : Spring Data JPA et Hibernate, Spring Security avec JWT, PostgreSQL avec migrations Flyway, Kafka pour les événements, documentation OpenAPI et tests avec Testcontainers. Déploiement avec Docker et CI/CD sur un serveur qui vous appartient.",
                "stack": "Java, Kotlin, Spring Boot, Hibernate / JPA, Spring Security, PostgreSQL, Kafka, Docker",
            },
            {
                "id": "ktor",
                "name": "Développement backend Ktor",
                "text": "Serveurs Kotlin légers avec Ktor pour vos applications mobiles : API REST et WebSocket, authentification, notifications push et mises à jour en temps réel avec Server-Sent Events, PostgreSQL avec Exposed. Un seul langage de l’application au serveur, pour partager modèles et logique via Kotlin Multiplatform.",
                "stack": "Kotlin, Ktor, Exposed, PostgreSQL, Flyway, Docker",
            },
            {
                "id": "saas",
                "name": "Développement SaaS",
                "text": "Plateformes web et produits SaaS avec applications mobiles : architecture multi-tenant, rôles et droits des utilisateurs, abonnements et paiements, interface d’administration, statistiques et API publique. Un produit qui démarre petit et grandit avec vos clients.",
                "stack": "Spring Boot, Ktor, PostgreSQL, Kafka, Docker, CI/CD",
            },
            {
                "id": "turnkey",
                "name": "Développement d’applications clé en main et MVP",
                "text": "Votre produit de A à Z avec un seul développeur : cahier des charges et architecture, applications mobiles, backend et interface d’administration, publication sur les stores, mise en place du serveur et maintenance après le lancement. Idéal pour les startups qui ont besoin d’un MVP rapidement et pour les entreprises qui veulent un produit fini plutôt que plusieurs prestataires.",
                "stack": "Android, iOS, KMP ou Flutter, Spring Boot ou Ktor, PostgreSQL",
            },
        ],
        "cta": "Parlez-moi de votre projet",
        "cta_subject": "Demande de projet",
        "projects_title": "Projets",
        "projects_intro": "Des produits que j’ai conçus et développés de bout en bout, de la base de données aux écrans de l’application.",
        "filters": {
            "kind": "Afficher",
            "all": "Tout",
            "app": "Applications",
            "game": "Jeux",
            "tech": "Technologie",
            "backend": "Backend",
            "empty": "Rien pour cette combinaison pour l’instant.",
        },
        "projects": [
            {
                "name": "Worktick",
                "status": "Sur Google Play",
                "live": True,
                "text": "Application d’intervention terrain pour petites équipes : interventions, planning, clients, itinéraires et rapports photo, avec un site web et un serveur qui synchronise toute l’équipe.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Ktor, PostgreSQL",
                "links": [("Site web", "https://getworktick.com"), ("Google Play", "https://play.google.com/store/apps/details?id=com.getworktick.app")],
            },
            {
                "name": "Spendix",
                "status": "Sur Google Play",
                "live": True,
                "text": "Application de budget sans compte ni connexion bancaire : saisie rapide des dépenses, achats dans toutes les devises convertis au taux du jour, budgets mensuels et par catégorie, tendances sur six mois, dettes et export CSV. Les données restent sur le téléphone.",
                "stack": "",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.spendix")],
            },
            {
                "name": "Passly",
                "status": "Open source",
                "live": False,
                "text": "Plateforme pour restaurants : gestion de la carte et de la salle, commandes à table en plusieurs services, paiements partagés en plusieurs devises, bons d’achat et écran cuisine mis à jour en temps réel.",
                "stack": "Kotlin, Spring Boot 4, PostgreSQL, Server-Sent Events, Kafka, Docker",
                "links": [("Code source", "https://github.com/fedchuk/passly-server"), ("Documentation API", "https://passly.fedchuk.dev/swagger-ui.html")],
            },
            {
                "name": "Wordstack",
                "status": "Sur Google Play",
                "live": True,
                "text": "Vocabulaire anglais de A1 à C2 : un test de niveau, des leçons de 25 mots avec cartes mémoire et quiz, une file de révision pour les mots oubliés, vos propres listes avec traduction automatique et un traducteur hors ligne. Séries, objectifs et un widget « mot du jour » aident à rester régulier.",
                "stack": "Compose Multiplatform, Room, Koin, MVI",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.wordstack.wordstack")],
            },
            {
                "name": "Taffrail",
                "status": "Sur Google Play",
                "live": True,
                "text": "Speedomètre pour bateau : grande vitesse fond en nœuds, route et tendance de vitesse, mode contrasté pour le plein soleil, enregistrement des traces sur carte avec export GPX et FIT, et alarme de mouillage qui veille écran éteint. La position ne quitte jamais le téléphone.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Room, Koin, MapLibre, Google Play Billing",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.taffrail")],
            },
            {
                "name": "Debertz",
                "status": "Sur Google Play",
                "live": True,
                "text": "Debertz (Klaberjass) contre des bots : 2, 3 ou 4 joueurs ou deux équipes, parties en 301, 501 ou 1001, trois niveaux de bots, règles optionnelles, statistiques par mode et parties sauvegardées.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, moteur de règles et bots en Kotlin pur",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.deberc")],
            },
            {
                "name": "Baraja Viva",
                "status": "Sur Google Play",
                "live": True,
                "text": "Cinq jeux classiques avec le jeu de cartes espagnol contre l’ordinateur : Chinchón, Brisca, Escoba, Tute et Siete y medio. Règles d’Argentine ou d’Espagne pour le Chinchón, en équipe ou en duel, trois niveaux, indices, statistiques et règles illustrées. Hors ligne, sans compte.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, moteur de règles et bots en Kotlin pur",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.barajaviva")],
            },
            {
                "name": "Belote Vive",
                "status": "Sur Google Play",
                "live": True,
                "text": "Belote classique et coinche contre des bots, deux contre deux : tierce, cinquante, cent et carrés, belote et rebelote, coinche et surcoinche, trois niveaux de bots, parties en 500, 1000 ou 2000 et statistiques par jeu. Hors ligne, sans jetons ni casino.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, moteur de règles et bots en Kotlin pur",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.belotevive")],
            },
            {
                "name": "Route 1000 km",
                "status": "Sur Google Play",
                "live": True,
                "text": "Jeu de cartes de course en voiture électrique pour 2 à 4 joueurs : roulez exactement 1000 km avec les cartes de distance, freinez les bots avec des attaques, reprenez la route grâce aux parades, posez vos protections et répondez par un coup fourré. Trois niveaux de bots, parties en 2500, 5000 ou 10000 et statistiques. Hors ligne.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, moteur de règles et bots en Kotlin pur",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.route1000")],
            },
            {
                "name": "Plugly",
                "status": "Sur Google Play",
                "live": True,
                "text": "Carte des bornes de recharge filtrée pour votre voiture : choisissez votre modèle une fois et seules les bornes avec ses prises et la puissance voulue restent sur la carte, avec le nombre de résultats en direct pendant le filtrage. Détails de la borne avec tarif et date de mise à jour, itinéraire avec Google Maps ou Waze, favoris, recherche de lieux, zones récentes hors ligne. Sans compte ni pistage.",
                "stack": "Flutter, Dart, Riverpod, freezed, drift, flutter_map, API Open Charge Map",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.plugly")],
            },
        ],
        "experience_title": "Expérience",
        "experience_intro": "Éditeurs de logiciels, sociétés de services et mes propres applications : téléphones, voitures, dispositifs médicaux et lunettes connectées.",
        "experience": [
            ("2024 — aujourd’hui", "Samsung R&D Institute Ukraine", "Senior Software Engineer. Applications Android et Kotlin Multiplatform, API côté serveur, interface utilisateur pour lunettes connectées avec LVGL."),
            ("2018 — 2023", "GlobalLogic", "Android Automotive sur AOSP : HAL, Car API, SystemUI et données du bus CAN. Puis applications médicales : appareils connectés et un SDK qui calcule les doses d’insuline en temps réel."),
            ("2023", "Diceus", "Application d’assurance développée par une équipe de trois et publiée sur Google Play."),
            ("Avant", "Apex Tech, Digitain, Paladin Engineering", "Applications de marketplace et de livraison pour Alibaba, une application de caisse pour les paris sportifs, une application pour une clinique médicale."),
        ],
        "faq_title": "Questions fréquentes",
        "faq_intro": "Ce que l’on me demande souvent sur le développement d’applications mobiles.",
        "faq": [
            ("Développez-vous des applications pour Android et iOS ?", "Oui. Je développe des applications Android natives en Kotlin, et des applications Android et iOS à partir d’une seule base de code avec Kotlin Multiplatform ou Flutter. Je m’occupe aussi de la publication sur Google Play et l’App Store."),
            ("Kotlin Multiplatform ou Flutter : que choisir ?", "Flutter partage toute l’interface et permet souvent d’atteindre le plus vite une première version avec un design sur mesure. Kotlin Multiplatform partage la logique métier tout en gardant les performances et les fonctions natives, et convient bien si vous avez déjà une application Android ou un backend en Kotlin. Je vous conseille après avoir étudié votre projet."),
            ("Pouvez-vous aussi développer le backend ?", "Oui. Je développe des API REST et des interfaces d’administration avec Ktor et Spring Boot sur PostgreSQL : authentification, paiements, mises à jour en temps réel, déployées avec Docker et CI/CD sur votre serveur."),
            ("Pouvez-vous reprendre une application existante ?", "Oui. Je peux mettre à jour et corriger une application Android existante, ajouter des fonctionnalités ou la migrer progressivement vers Kotlin Multiplatform pour obtenir une version iOS sans tout réécrire."),
            ("Dans quelle langue travaillez-vous ?", "Je travaille en anglais, et aussi en ukrainien et en russe. Vous pouvez m’écrire en français : je comprendrai votre demande et je vous répondrai en anglais."),
            ("Développez-vous des SaaS et des applications clé en main ?", "Oui. Je peux prendre en charge tout le produit : applications mobiles, backend, interface d’administration, publication sur les stores et mise en place du serveur, ou un MVP rapide pour tester votre idée. Vous avez un seul interlocuteur et un code source qui vous appartient."),
        ],
        "contact_title": "Discutons",
        "contact_intro": "Décrivez votre idée ou le poste en quelques lignes. Je réponds sous 24 heures.",
        "channels": [("Telegram", f"https://t.me/{TELEGRAM}", f"@{TELEGRAM}"), ("LinkedIn", f"https://www.linkedin.com/in/{LINKEDIN}", "maksym-fedchuk"), ("GitHub", f"https://github.com/{GITHUB}", GITHUB)],
        "footer_place": "Cannes, France. En télétravail partout dans le monde.",
        "footer_edu": "Institut polytechnique de Kharkiv",
    },
    "de": {
        "path": "de/",
        "lang_name": "Deutsch",
        "lang_short": "DE",
        "locale": "de_DE",
        "title": "Android & iOS App-Entwickler · KMP, Flutter | Maksym Fedchuk",
        "description": "Freiberuflicher App-Entwickler für Android und iOS: Kotlin Multiplatform, Flutter, native Kotlin-Apps und Backends mit Ktor und Spring Boot. Remote für Kunden in DACH.",
        "skip": "Zum Inhalt springen",
        "nav": {"services": "Leistungen", "projects": "Projekte", "experience": "Erfahrung", "contact": "Kontakt"},
        "name": "Maksym Fedchuk",
        "headline": "Ich baue mobile Apps und die Server dahinter.",
        "lead": "Senior Software Engineer mit Sitz in Cannes, Frankreich. Android- und iOS-Apps in nativem Kotlin, Kotlin Multiplatform oder Flutter, dazu das Backend, mit dem Ihre App spricht, vom ersten Screen bis zum Store-Release und zum Produktivserver.",
        "primary": "Projekt besprechen",
        "secondary": "Projekte ansehen",
        "cv": "Lebenslauf",
        "cv_download": "Lebenslauf herunterladen (PDF)",
        "tree_root": "Gemeinsames Kotlin: Logik, Netzwerk, Daten",
        "tree_label": "Eine Kotlin-Codebasis, drei Ziele",
        "targets": [
            ("androidMain", "Android-App", "android"),
            ("iosMain", "iOS-App", "ios"),
            ("jvmMain", "Server-API", "backend"),
        ],
        "services_title": "App-Entwicklung für Android, iOS und Backend",
        "services_intro": "Ein Teil des Projekts oder das ganze Produkt. Ich arbeite freiberuflich oder in Ihrem Team, remote für Kunden in Deutschland, Österreich und der Schweiz.",
        "services": [
            {
                "id": "android",
                "name": "Android-App-Entwicklung",
                "text": "Native Apps mit Kotlin und Jetpack Compose: Offline-Betrieb, Hintergrund-Synchronisation, Push-Benachrichtigungen, In-App-Käufe und ein sauberer Release bei Google Play. Ich kenne Android auch unterhalb der App-Ebene: Android Automotive auf AOSP, HAL, CarService und SystemUI.",
                "stack": "Kotlin, Jetpack Compose, Coroutines, Room, Koin, MVI",
            },
            {
                "id": "ios",
                "name": "iOS-App-Entwicklung",
                "text": "iPhone-Apps aus demselben Kotlin-Code wie Android, mit Screens in Compose Multiplatform oder SwiftUI auf gemeinsamer Logik. Kamera, Standort und Benachrichtigungen bleiben nativ.",
                "stack": "Compose Multiplatform, SwiftUI, Kotlin/Native",
            },
            {
                "id": "kmp",
                "name": "Kotlin Multiplatform (KMP)",
                "text": "Eine Codebasis für Android und iOS: gemeinsame Geschäftslogik, Netzwerk und Datenbank, mit expect/actual dort, wo eine Plattform eigenen Code braucht. Eine bestehende Android-App kann ich Schritt für Schritt auf KMP umstellen, ohne Neuentwicklung.",
                "stack": "KMP, Compose Multiplatform, Ktor client, Room, Koin",
            },
            {
                "id": "flutter",
                "name": "Flutter-Apps",
                "text": "Plattformübergreifende Apps mit Flutter, wenn eine gemeinsame Oberfläche für Android und iOS der schnellste Weg zum Release ist: eigenes Design, Animationen, Firebase, Zahlungen und Veröffentlichung in den Stores. Ich helfe Ihnen schon vor der ersten Codezeile bei der Wahl zwischen Flutter und Kotlin Multiplatform.",
                "stack": "Flutter, Dart, Firebase, REST-APIs",
            },
            {
                "id": "backend",
                "name": "Backend-Entwicklung mit Spring Boot",
                "text": "Serveranwendungen und REST-APIs in Java und Kotlin mit Spring Boot: Spring Data JPA und Hibernate, Spring Security mit JWT, PostgreSQL mit Flyway-Migrationen, Kafka für Events, OpenAPI-Dokumentation und Tests mit Testcontainers. Bereitstellung mit Docker und CI/CD auf einem Server, der Ihnen gehört.",
                "stack": "Java, Kotlin, Spring Boot, Hibernate / JPA, Spring Security, PostgreSQL, Kafka, Docker",
            },
            {
                "id": "ktor",
                "name": "Backend-Entwicklung mit Ktor",
                "text": "Schlanke Kotlin-Server mit Ktor für mobile Apps: REST- und WebSocket-APIs, Authentifizierung, Push-Benachrichtigungen und Echtzeit-Updates per Server-Sent Events, PostgreSQL mit Exposed. Eine Sprache von der App bis zum Server, sodass Modelle und Logik über Kotlin Multiplatform geteilt werden können.",
                "stack": "Kotlin, Ktor, Exposed, PostgreSQL, Flyway, Docker",
            },
            {
                "id": "saas",
                "name": "SaaS-Entwicklung",
                "text": "Webplattformen und SaaS-Produkte mit mobilen Apps: mandantenfähige Architektur, Benutzerrollen und Rechte, Abonnements und Zahlungen, Admin-Oberfläche, Analysen und eine öffentliche API. Ein Produkt, das klein startet und mit Ihren Kunden wächst.",
                "stack": "Spring Boot, Ktor, PostgreSQL, Kafka, Docker, CI/CD",
            },
            {
                "id": "turnkey",
                "name": "App-Entwicklung schlüsselfertig und MVP",
                "text": "Ihr Produkt von Anfang bis Ende aus einer Hand: Anforderungen und Architektur, mobile Apps, Backend und Admin-Oberfläche, Veröffentlichung in den Stores, Server-Einrichtung und Betreuung nach dem Launch. Ideal für Startups, die schnell ein MVP brauchen, und für Unternehmen, die ein fertiges Produkt statt mehrerer Dienstleister wollen.",
                "stack": "Android, iOS, KMP oder Flutter, Spring Boot oder Ktor, PostgreSQL",
            },
        ],
        "cta": "Erzählen Sie mir von Ihrem Projekt",
        "cta_subject": "Projektanfrage",
        "projects_title": "Projekte",
        "projects_intro": "Produkte, die ich von der Datenbank bis zu den App-Screens selbst konzipiert und gebaut habe.",
        "filters": {
            "kind": "Anzeigen",
            "all": "Alle",
            "app": "Apps",
            "game": "Spiele",
            "tech": "Technologie",
            "backend": "Backend",
            "empty": "Für diese Kombination gibt es noch nichts.",
        },
        "projects": [
            {
                "name": "Worktick",
                "status": "Bei Google Play",
                "live": True,
                "text": "Außendienst-App für kleine Teams: Aufträge, Einsatzplanung, Kunden, Routen und Fotoberichte, mit Website und einem Server, der das ganze Team synchron hält.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Ktor, PostgreSQL",
                "links": [("Website", "https://getworktick.com"), ("Google Play", "https://play.google.com/store/apps/details?id=com.getworktick.app")],
            },
            {
                "name": "Spendix",
                "status": "Bei Google Play",
                "live": True,
                "text": "Budget-App ohne Konto und ohne Bankanbindung: schnelle Ausgabenerfassung, Käufe in jeder Währung zum Tageskurs umgerechnet, Monats- und Kategoriebudgets, Trends über sechs Monate, Schulden und CSV-Export. Alle Daten bleiben auf dem Handy.",
                "stack": "",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.spendix")],
            },
            {
                "name": "Passly",
                "status": "Open Source",
                "live": False,
                "text": "Plattform für Restaurants: Speisekarte und Raumplan, Tischbestellungen in mehreren Runden, geteilte Zahlungen in mehreren Währungen, Gutscheine und ein Küchendisplay, das sich in Echtzeit aktualisiert.",
                "stack": "Kotlin, Spring Boot 4, PostgreSQL, Server-Sent Events, Kafka, Docker",
                "links": [("Quellcode", "https://github.com/fedchuk/passly-server"), ("API-Dokumentation", "https://passly.fedchuk.dev/swagger-ui.html")],
            },
            {
                "name": "Wordstack",
                "status": "Bei Google Play",
                "live": True,
                "text": "Englischer Wortschatz von A1 bis C2: ein Einstufungstest, Lektionen mit 25 Wörtern samt Karteikarten und Quiz, eine Wiederholungsliste für vergessene Wörter, eigene Wortlisten mit automatischer Übersetzung und ein Offline-Übersetzer. Serien, Ziele und ein Widget mit dem Wort des Tages helfen dranzubleiben.",
                "stack": "Compose Multiplatform, Room, Koin, MVI",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.wordstack.wordstack")],
            },
            {
                "name": "Taffrail",
                "status": "Bei Google Play",
                "live": True,
                "text": "Tacho fürs Boot: große Fahrt über Grund in Knoten, Kurs und Geschwindigkeitstrend, ein kontrastreicher Modus für grelle Sonne, Track-Aufzeichnung auf der Karte mit Export als GPX und FIT und ein Ankeralarm, der auch bei ausgeschaltetem Bildschirm wacht. Der Standort verlässt nie das Handy.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Room, Koin, MapLibre, Google Play Billing",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.taffrail")],
            },
            {
                "name": "Debertz",
                "status": "Bei Google Play",
                "live": True,
                "text": "Debertz (Klaberjass) gegen Bots: 2, 3 oder 4 Spieler oder zwei Paare, Partien bis 301, 501 oder 1001, drei Bot-Stufen, optionale Hausregeln, Statistik pro Modus und gespeicherte Partien.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Regel-Engine und Bots in reinem Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.deberc")],
            },
            {
                "name": "Baraja Viva",
                "status": "Bei Google Play",
                "live": True,
                "text": "Fünf klassische Spiele mit dem spanischen Blatt gegen den Computer: Chinchón, Brisca, Escoba, Tute und Siete y medio. Chinchón nach Regeln aus Argentinien oder Spanien, im Paar oder eins gegen eins, drei Stufen, Tipps, Statistik und Regeln mit Beispielen. Offline, ohne Konto.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Regel-Engine und Bots in reinem Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.barajaviva")],
            },
            {
                "name": "Belote Vive",
                "status": "Bei Google Play",
                "live": True,
                "text": "Klassische Belote und Coinche gegen Bots, zwei gegen zwei: Tierce, Cinquante, Cent und Carrés, Belote und Rebelote, Coinche und Surcoinche, drei Bot-Stufen, Partien bis 500, 1000 oder 2000 und Statistik pro Spiel. Offline spielbar, ohne Chips und ohne Casino.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Regel-Engine und Bots in reinem Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.belotevive")],
            },
            {
                "name": "Route 1000 km",
                "status": "Bei Google Play",
                "live": True,
                "text": "Kartenrennspiel mit Elektroautos für 2 bis 4 Spieler: Fahre mit Distanzkarten genau 1000 km, bremse die Bots mit Pannen aus, komm mit Abhilfen wieder in Fahrt, lege Schutzkarten aus und kontere mit einem Coup fourré. Drei Bot-Stufen, Partien bis 2500, 5000 oder 10000 und Statistik. Offline spielbar.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Regel-Engine und Bots in reinem Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.route1000")],
            },
            {
                "name": "Plugly",
                "status": "Bei Google Play",
                "live": True,
                "text": "Karte der Ladestationen für Elektroautos, gefiltert für dein Auto: Wähle einmal dein Modell, und auf der Karte bleiben nur Stationen mit passenden Steckern und der gewünschten Leistung, mit Live-Trefferzahl beim Filtern. Stationsdetails mit Preis und letzter Aktualisierung, Navigation mit Google Maps oder Waze, Favoriten, Ortssuche, zuletzt angesehene Gebiete offline. Ohne Konto und ohne Tracking.",
                "stack": "Flutter, Dart, Riverpod, freezed, drift, flutter_map, Open Charge Map API",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.plugly")],
            },
        ],
        "experience_title": "Erfahrung",
        "experience_intro": "Produktfirmen, Outsourcing und eigene Apps: Smartphones, Autos, Medizingeräte und Smart Glasses.",
        "experience": [
            ("2024 — heute", "Samsung R&D Institute Ukraine", "Senior Software Engineer. Android- und Kotlin-Multiplatform-Apps, serverseitige APIs, Benutzeroberfläche für Smart Glasses mit LVGL."),
            ("2018 — 2023", "GlobalLogic", "Android Automotive auf reinem AOSP: HAL, Car API, SystemUI und CAN-Bus-Daten. Danach medizinische Apps: vernetzte Geräte und ein SDK, das Insulindosen in Echtzeit berechnet."),
            ("2023", "Diceus", "Versicherungs-App, gebaut von einem Dreierteam und bei Google Play veröffentlicht."),
            ("Davor", "Apex Tech, Digitain, Paladin Engineering", "Marktplatz- und Kurier-Apps für Alibaba, eine Kassen-App für Sportwetten, eine App für eine medizinische Klinik."),
        ],
        "faq_title": "Häufige Fragen",
        "faq_intro": "Was Kunden zur App-Entwicklung mit mir oft fragen.",
        "faq": [
            ("Entwickeln Sie Apps für Android und iOS?", "Ja. Ich entwickle native Android-Apps in Kotlin und Apps für Android und iOS aus einer Codebasis mit Kotlin Multiplatform oder Flutter. Die Veröffentlichung bei Google Play und im App Store übernehme ich ebenfalls."),
            ("Kotlin Multiplatform oder Flutter: Was soll ich wählen?", "Flutter teilt die gesamte Oberfläche und ist oft der schnellste Weg zum ersten Release mit eigenem Design. Kotlin Multiplatform teilt die Geschäftslogik und behält native Performance und Plattformfunktionen bei, ideal, wenn Sie schon eine Android-App oder ein Kotlin-Backend haben. Ich empfehle eine Lösung, nachdem ich Ihr Projekt kenne."),
            ("Können Sie auch das Backend entwickeln?", "Ja. Ich baue REST-APIs und Admin-Oberflächen mit Ktor und Spring Boot auf PostgreSQL: Authentifizierung, Zahlungen, Echtzeit-Updates, bereitgestellt mit Docker und CI/CD auf Ihrem Server."),
            ("Übernehmen Sie eine bestehende App?", "Ja. Ich aktualisiere und repariere bestehende Android-Apps, ergänze Funktionen oder stelle sie schrittweise auf Kotlin Multiplatform um, damit ohne Neuentwicklung eine iOS-Version entsteht."),
            ("In welcher Sprache arbeiten Sie?", "Ich arbeite auf Englisch, außerdem auf Ukrainisch und Russisch. Sie können mir gern auf Deutsch schreiben: Ich verstehe Ihre Anfrage und antworte auf Englisch."),
            ("Entwickeln Sie SaaS-Produkte und schlüsselfertige Apps?", "Ja. Ich übernehme das ganze Produkt: mobile Apps, Backend, Admin-Oberfläche, Veröffentlichung in den Stores und Server-Einrichtung, oder ein schnelles MVP, um Ihre Idee zu testen. Sie haben einen Ansprechpartner und Quellcode, der Ihnen gehört."),
        ],
        "contact_title": "Lassen Sie uns sprechen",
        "contact_intro": "Schreiben Sie ein paar Zeilen zu Ihrer Idee oder der Stelle. Ich antworte innerhalb eines Tages.",
        "channels": [("Telegram", f"https://t.me/{TELEGRAM}", f"@{TELEGRAM}"), ("LinkedIn", f"https://www.linkedin.com/in/{LINKEDIN}", "maksym-fedchuk"), ("GitHub", f"https://github.com/{GITHUB}", GITHUB)],
        "footer_place": "Cannes, Frankreich. Remote weltweit.",
        "footer_edu": "Polytechnisches Institut Charkiw",
    },
    "ru": {
        "path": "ru/",
        "lang_name": "Русский",
        "lang_short": "RU",
        "locale": "ru_RU",
        "title": "Разработка Android и iOS приложений · KMP, Flutter | Максим Федчук",
        "description": "Разработка мобильных приложений для Android и iOS: Kotlin Multiplatform, Flutter, нативный Kotlin и бэкенд на Ktor и Spring Boot. Канны, Франция, удалённо.",
        "skip": "Перейти к содержанию",
        "nav": {"services": "Услуги", "projects": "Проекты", "experience": "Опыт", "contact": "Контакты"},
        "name": "Максим Федчук",
        "headline": "Создаю мобильные приложения и серверы для них.",
        "lead": "Senior software engineer в Каннах, Франция. Приложения для Android и iOS на нативном Kotlin, Kotlin Multiplatform или Flutter и бэкенд, с которым работает ваше приложение: от первого экрана до релиза в магазине и продакшн-сервера.",
        "primary": "Обсудить проект",
        "secondary": "Посмотреть проекты",
        "cv": "Резюме",
        "cv_download": "Скачать резюме (PDF)",
        "tree_root": "Общий Kotlin: логика, сеть, данные",
        "tree_label": "Одна кодовая база на Kotlin, три платформы",
        "targets": [
            ("androidMain", "Android-приложение", "android"),
            ("iosMain", "iOS-приложение", "ios"),
            ("jvmMain", "Серверное API", "backend"),
        ],
        "services_title": "Разработка Android, iOS и бэкенда",
        "services_intro": "Возьму отдельную часть или весь продукт. Работаю как фрилансер или в вашей команде, удалённо или на месте в Каннах.",
        "services": [
            {
                "id": "android",
                "name": "Разработка Android-приложений",
                "text": "Нативные приложения на Kotlin и Jetpack Compose: работа офлайн, фоновая синхронизация, push-уведомления, покупки в приложении и аккуратный релиз в Google Play. Знаю Android и ниже уровня приложений: Android Automotive на AOSP, HAL, CarService и SystemUI.",
                "stack": "Kotlin, Jetpack Compose, Coroutines, Room, Koin, MVI",
            },
            {
                "id": "ios",
                "name": "Разработка iOS-приложений",
                "text": "Приложения для iPhone на том же коде Kotlin, что и Android: экраны на Compose Multiplatform или SwiftUI поверх общей логики. Камера, геолокация и уведомления остаются нативными.",
                "stack": "Compose Multiplatform, SwiftUI, Kotlin/Native",
            },
            {
                "id": "kmp",
                "name": "Kotlin Multiplatform (KMP)",
                "text": "Одна кодовая база для Android и iOS: общие бизнес-логика, сеть и база данных, а expect/actual там, где платформе нужен свой код. Могу постепенно перевести существующее Android-приложение на KMP без переписывания с нуля.",
                "stack": "KMP, Compose Multiplatform, Ktor client, Room, Koin",
            },
            {
                "id": "flutter",
                "name": "Приложения на Flutter",
                "text": "Кроссплатформенные приложения на Flutter, когда общий интерфейс для Android и iOS — самый быстрый путь к релизу: собственный дизайн, анимации, Firebase, платежи и публикация в магазинах. Помогу выбрать между Flutter и Kotlin Multiplatform ещё до первой строки кода.",
                "stack": "Flutter, Dart, Firebase, REST API",
            },
            {
                "id": "backend",
                "name": "Разработка бэкенда на Spring Boot",
                "text": "Серверные приложения и REST API на Java и Kotlin со Spring Boot: Spring Data JPA и Hibernate, Spring Security с JWT, PostgreSQL с миграциями Flyway, Kafka для событий, документация OpenAPI и тесты с Testcontainers. Развёртывание через Docker и CI/CD на вашем сервере.",
                "stack": "Java, Kotlin, Spring Boot, Hibernate / JPA, Spring Security, PostgreSQL, Kafka, Docker",
            },
            {
                "id": "ktor",
                "name": "Разработка бэкенда на Ktor",
                "text": "Лёгкие серверы на Kotlin и Ktor для мобильных приложений: REST и WebSocket API, аутентификация, push-уведомления и обновления в реальном времени через Server-Sent Events, PostgreSQL с Exposed. Один язык от приложения до сервера, поэтому модели и логику можно делить через Kotlin Multiplatform.",
                "stack": "Kotlin, Ktor, Exposed, PostgreSQL, Flyway, Docker",
            },
            {
                "id": "saas",
                "name": "Разработка SaaS",
                "text": "Веб-платформы и SaaS-продукты с мобильными приложениями: мультитенантная архитектура, роли и права пользователей, подписки и платежи, админ-панель, аналитика и публичное API. Продукт, который стартует с малого и растёт вместе с вашими клиентами.",
                "stack": "Spring Boot, Ktor, PostgreSQL, Kafka, Docker, CI/CD",
            },
            {
                "id": "turnkey",
                "name": "Разработка приложений под ключ и MVP",
                "text": "Ваш продукт от начала до конца у одного разработчика: требования и архитектура, мобильные приложения, бэкенд и админ-панель, публикация в магазинах, настройка сервера и поддержка после запуска. Подходит стартапам, которым быстро нужен MVP, и бизнесу, который хочет готовый продукт вместо нескольких подрядчиков.",
                "stack": "Android, iOS, KMP или Flutter, Spring Boot или Ktor, PostgreSQL",
            },
        ],
        "cta": "Расскажите о своём проекте",
        "cta_subject": "Запрос по проекту",
        "projects_title": "Проекты",
        "projects_intro": "Продукты, которые я спроектировал и сделал целиком, от базы данных до экранов приложения.",
        "filters": {
            "kind": "Показать",
            "all": "Все",
            "app": "Приложения",
            "game": "Игры",
            "tech": "Технология",
            "backend": "Бэкенд",
            "empty": "Для такого сочетания пока ничего нет.",
        },
        "projects": [
            {
                "name": "Worktick",
                "status": "В Google Play",
                "live": True,
                "text": "Приложение для выездных бригад: заявки, расписание, клиенты, маршруты и фотоотчёты, плюс сайт и сервер, который держит всю команду в синхроне.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Ktor, PostgreSQL",
                "links": [("Сайт", "https://getworktick.com"), ("Google Play", "https://play.google.com/store/apps/details?id=com.getworktick.app")],
            },
            {
                "name": "Spendix",
                "status": "В Google Play",
                "live": True,
                "text": "Приложение для бюджета без аккаунта и привязки к банку: быстрый ввод расходов, покупки в любой валюте по курсу дня, бюджеты на месяц и по категориям, тренды за полгода, долги и экспорт в CSV. Все данные остаются на телефоне.",
                "stack": "",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.spendix")],
            },
            {
                "name": "Passly",
                "status": "Open source",
                "live": False,
                "text": "Платформа для ресторанов: меню и схема зала, заказы за столиком в несколько раундов, раздельная оплата в нескольких валютах, ваучеры и кухонный экран, который обновляется в реальном времени.",
                "stack": "Kotlin, Spring Boot 4, PostgreSQL, Server-Sent Events, Kafka, Docker",
                "links": [("Исходный код", "https://github.com/fedchuk/passly-server"), ("Документация API", "https://passly.fedchuk.dev/swagger-ui.html")],
            },
            {
                "name": "Wordstack",
                "status": "В Google Play",
                "live": True,
                "text": "Английская лексика от A1 до C2: тест определяет уровень, уроки по 25 слов с карточками и квизами, очередь повторения для забытых слов, свои списки слов с автопереводом и офлайн-переводчик. Серии, цели и виджет «слово дня» помогают не бросать.",
                "stack": "Compose Multiplatform, Room, Koin, MVI",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.wordstack.wordstack")],
            },
            {
                "name": "Taffrail",
                "status": "В Google Play",
                "live": True,
                "text": "Спидометр для лодки: крупная скорость над грунтом в узлах, курс и тренд скорости, контрастный режим для яркого солнца, запись треков на карте с экспортом GPX и FIT и якорная тревога, которая работает с выключенным экраном. Местоположение не покидает телефон.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, Room, Koin, MapLibre, Google Play Billing",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.taffrail")],
            },
            {
                "name": "Деберц",
                "status": "В Google Play",
                "live": True,
                "text": "Деберц (клабберьяс) против ботов: 2, 3 или 4 игрока или две пары, игра до 301, 501 или 1001, три уровня ботов, дополнительные правила, статистика по режимам и сохранение партий.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, движок правил и боты на чистом Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.deberc")],
            },
            {
                "name": "Baraja Viva",
                "status": "В Google Play",
                "live": True,
                "text": "Пять классических игр с испанской колодой против компьютера: Чинчон, Бриска, Эскоба, Туте и Сьете-и-медио. Правила Аргентины или Испании для чинчона, пары или один на один, три уровня, подсказки, статистика и правила с примерами. Работает офлайн, без аккаунта.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, движок правил и боты на чистом Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.barajaviva")],
            },
            {
                "name": "Belote Vive",
                "status": "В Google Play",
                "live": True,
                "text": "Классический белот и коанш против ботов, двое на двое: терц, полтинник, сотня и каре, белот и ребелот, коанш и сюркоанш, три уровня ботов, партии до 500, 1000 или 2000 и статистика по каждой игре. Работает офлайн, без фишек и казино.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, движок правил и боты на чистом Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.fedchuk.belotevive")],
            },
            {
                "name": "Route 1000 km",
                "status": "В Google Play",
                "live": True,
                "text": "Карточная гонка на электромобилях для 2–4 игроков: проедьте ровно 1000 км картами пробега, тормозите ботов атаками, возвращайтесь в путь ремонтом и зарядкой, ставьте защиты и отвечайте контратакой. Три уровня ботов, партии до 2500, 5000 или 10000 и статистика. Работает офлайн.",
                "stack": "Kotlin Multiplatform, Compose Multiplatform, движок правил и боты на чистом Kotlin",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.route1000")],
            },
            {
                "name": "Plugly",
                "status": "В Google Play",
                "live": True,
                "text": "Карта зарядных станций для электромобилей, отфильтрованная под ваш автомобиль: выберите модель один раз, и на карте останутся только станции с её разъёмами и нужной мощностью, а число результатов видно ещё до применения фильтра. Детали станции со стоимостью и датой обновления, маршрут в Google Maps или Waze, избранное, поиск мест, недавно просмотренные районы офлайн. Без аккаунта и без слежки.",
                "stack": "Flutter, Dart, Riverpod, freezed, drift, flutter_map, API Open Charge Map",
                "links": [("Google Play", "https://play.google.com/store/apps/details?id=dev.fedchuk.plugly")],
            },
        ],
        "experience_title": "Опыт",
        "experience_intro": "Продуктовые компании, аутсорс и собственные приложения: телефоны, автомобили, медицинские устройства и умные очки.",
        "experience": [
            ("2024 — сейчас", "Samsung R&D Institute Ukraine", "Senior Software Engineer. Android- и Kotlin Multiplatform-приложения, серверные API, интерфейс для умных очков на LVGL."),
            ("2018 — 2023", "GlobalLogic", "Android Automotive на чистом AOSP: HAL, Car API, SystemUI и данные CAN-шины. Затем медицинские приложения: подключённые устройства и SDK, который рассчитывает дозы инсулина в реальном времени."),
            ("2023", "Diceus", "Приложение для страховой компании, сделанное командой из трёх человек и выпущенное в Google Play."),
            ("Раньше", "Apex Tech, Digitain, Paladin Engineering", "Маркетплейс и приложение для курьеров для Alibaba, кассовое приложение для ставок на спорт, приложение для медицинской клиники."),
        ],
        "faq_title": "Частые вопросы",
        "faq_intro": "Что обычно спрашивают о разработке мобильных приложений.",
        "faq": [
            ("Вы делаете приложения и для Android, и для iOS?", "Да. Пишу нативные Android-приложения на Kotlin, а для обеих платформ — одну кодовую базу на Kotlin Multiplatform или Flutter. Публикацию в Google Play и App Store беру на себя."),
            ("Kotlin Multiplatform или Flutter: что выбрать?", "Flutter делает общим весь интерфейс и часто быстрее всего приводит к первому релизу с собственным дизайном. Kotlin Multiplatform делает общей бизнес-логику, сохраняя нативную производительность и возможности платформ, и хорошо подходит, если у вас уже есть Android-приложение или бэкенд на Kotlin. Посоветую после знакомства с проектом."),
            ("Можете сделать и бэкенд для приложения?", "Да. Делаю REST API и админ-панели на Ktor и Spring Boot с PostgreSQL: аутентификация, платежи, обновления в реальном времени. Разворачиваю через Docker и CI/CD на вашем сервере."),
            ("Возьмётесь за существующее приложение?", "Да. Могу обновить и исправить существующее Android-приложение, добавить новые функции или постепенно перевести его на Kotlin Multiplatform, чтобы получить версию для iOS без переписывания с нуля."),
            ("С чего начать?", "Напишите несколько строк об идее. Я отвечу в течение дня, задам важные вопросы и пришлю оценку сроков и стоимости."),
            ("Делаете SaaS и приложения под ключ?", "Да. Могу взять весь продукт: мобильные приложения, бэкенд, админ-панель, публикацию в магазинах и настройку сервера, или быстрый MVP, чтобы проверить идею. У вас один контакт и исходный код, который принадлежит вам."),
        ],
        "contact_title": "Давайте обсудим",
        "contact_intro": "Напишите несколько строк об идее или вакансии. Отвечаю в течение дня.",
        "channels": [("Telegram", f"https://t.me/{TELEGRAM}", f"@{TELEGRAM}"), ("LinkedIn", f"https://www.linkedin.com/in/{LINKEDIN}", "maksym-fedchuk"), ("GitHub", f"https://github.com/{GITHUB}", GITHUB)],
        "footer_place": "Канны, Франция. Работаю удалённо по всему миру.",
        "footer_edu": "Харьковский политехнический институт",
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
    lang_items = "".join(
        f'<li><a href="{prefix}{data["path"] or "./"}" hreflang="{code}" lang="{code}"'
        + (' aria-current="true"' if code == lang else "")
        + f'><span class="lang-code">{e(data["lang_short"])}</span>{e(data["lang_name"])}</a></li>'
        for code, data in CONTENT.items()
    )
    switch = (
        f'<details class="lang-menu">'
        f'<summary aria-label="{e(c["lang_name"])}">'
        '<svg class="globe" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
        '<path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9M12 3C9.5 5.6 8.2 8.6 8.2 12s1.3 6.4 3.8 9"/></svg>'
        f'<span>{e(c["lang_short"])}</span>'
        '<svg class="chevron" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
        f'</summary><ul>{lang_items}</ul></details>'
    )
    person = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": c["name"],
        "url": f"{SITE_URL}/{c['path']}",
        "jobTitle": "Senior Software Engineer",
        "address": {"@type": "PostalAddress", "addressLocality": "Cannes", "addressCountry": "FR"},
        "sameAs": [f"https://github.com/{GITHUB}", f"https://www.linkedin.com/in/{LINKEDIN}", f"https://t.me/{TELEGRAM}"],
        "knowsAbout": ["Android app development", "iOS app development", "Kotlin Multiplatform", "Compose Multiplatform", "Flutter", "Kotlin", "Java", "Jetpack Compose", "Ktor", "Spring Boot", "Hibernate", "REST API", "PostgreSQL", "SaaS development", "MVP development"],
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]
        ],
    }
    faq = "\n".join(
        f"""          <li class="row">
            <h3>{e(q)}</h3>
            <div class="row-body">
              <p>{e(a)}</p>
            </div>
          </li>"""
        for q, a in c["faq"]
    )
    og_locale = c["locale"]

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
        kind, techs = project_tags(p)
        return f"""          <li class="row" data-kind="{kind}" data-tech="{' '.join(techs)}">
            <div>
              <h3>{e(p['name'])}</h3>
              <p class="{status_class}">{e(p['status'])}</p>
            </div>
            <div class="row-body">
              <p>{e(p['text'])}</p>{stack_html}{links_html}
            </div>
          </li>"""

    projects = "\n".join(project(p) for p in c["projects"])

    f = c["filters"]

    def chips(group, values, label):
        buttons = [f'<button type="button" data-{group}="" aria-pressed="true">{e(f["all"])}</button>']
        buttons += [f'<button type="button" data-{group}="{v}" aria-pressed="false">{e(label(v))}</button>' for v in values]
        return "".join(buttons)

    filters = f"""          <div class="filters" hidden>
            <div class="chips" role="group" aria-label="{e(f['kind'])}">{chips("kind", KINDS, lambda v: f[v])}</div>
            <div class="chips" role="group" aria-label="{e(f['tech'])}">{chips("tech", TECHS, lambda v: TECH_NAMES.get(v) or f[v])}</div>
          </div>"""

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
    <meta property="og:site_name" content="fedchuk.dev">
    <meta property="og:locale" content="{og_locale}">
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
    <link rel="stylesheet" href="{assets}/site.css?v={CSS_VERSION}">
    <script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
    <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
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
{filters}
          <ul class="rows projects">
{projects}
          </ul>
          <p class="filters-empty" hidden>{e(f['empty'])}</p>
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
      <section class="section" id="faq" aria-labelledby="faq-title">
        <div class="wrap">
          <div class="section-head">
            <h2 id="faq-title">{e(c['faq_title'])}</h2>
            <p>{e(c['faq_intro'])}</p>
          </div>
          <ul class="rows">
{faq}
          </ul>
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
    <script>
      (() => {{
        const filters = document.querySelector(".filters");
        if (!filters) return;
        const rows = [...document.querySelectorAll(".projects .row")];
        const empty = document.querySelector(".filters-empty");
        const state = {{ kind: "", tech: "" }};
        const groupOf = (button) => ("kind" in button.dataset ? "kind" : "tech");
        const apply = () => {{
          let first = true;
          for (const row of rows) {{
            const show = (!state.kind || row.dataset.kind === state.kind)
              && (!state.tech || row.dataset.tech.split(" ").includes(state.tech));
            row.hidden = !show;
            row.classList.toggle("first", show && first);
            if (show) first = false;
          }}
          empty.hidden = !first;
          for (const button of filters.querySelectorAll("button")) {{
            const group = groupOf(button);
            button.setAttribute("aria-pressed", String(button.dataset[group] === state[group]));
          }}
        }};
        filters.addEventListener("click", (event) => {{
          const button = event.target.closest("button");
          if (!button) return;
          const group = groupOf(button);
          state[group] = button.dataset[group];
          apply();
        }});
        filters.hidden = false;
        apply();
      }})();
      (() => {{
        const menu = document.querySelector(".lang-menu");
        if (!menu) return;
        document.addEventListener("click", (event) => {{
          if (!menu.contains(event.target)) menu.open = false;
        }});
        document.addEventListener("keydown", (event) => {{
          if (event.key === "Escape" && menu.open) {{
            menu.open = false;
            menu.querySelector("summary").focus();
          }}
        }});
      }})();
    </script>
  </body>
</html>
"""


def main():
    for lang, content in CONTENT.items():
        target = ROOT / content["path"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(lang, content), encoding="utf-8")
        print(f"wrote {target.relative_to(ROOT)}")
    links = "".join(
        f'\n    <xhtml:link rel="alternate" hreflang="{code}" href="{SITE_URL}/{data["path"]}"/>' for code, data in CONTENT.items()
    ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}/"/>'
    urls = "".join(
        f"\n  <url>\n    <loc>{SITE_URL}/{data['path']}</loc>{links}\n  </url>" for data in CONTENT.values()
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        f"{urls}\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
