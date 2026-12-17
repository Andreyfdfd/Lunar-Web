# Lunar-Web engineering standard

- Preserve the Lunar visual identity; use real product screenshots and verified release links. Never invent release availability, reviews or statistics.
- Keep product repositories independent. No secrets in client code. No tracking by default.
- Prefer semantic HTML, keyboard navigation, responsive layouts, reduced motion and accessible contrast.
- Verify builds, dependencies, links and browser behavior before declaring a release ready.
- Use reviewed dependencies and a lockfile; keep changes reversible.

## Lunar Accessibility Standard

- Primary public websites must be accessible from Russia without VPN; verify actual network access before declaring compliance.
- Provide independent fallback sources for critical resources and application downloads.
- Avoid dependence on a single hosting or download provider; preserve portable deployment and reversible migration.
- Verify DNS, HTTPS, critical assets and downloads, not just the landing page. A custom domain is not proof of accessibility.
- Lunar-Web is the Music Local product site; the ecosystem portal is a separate project. Follow ROADMAP.md.

## Lunar Open Source — обязательный стандарт (решение владельца 2026-12-16)

- MIT утверждена для собственного кода и документации Lunar, на которые владелец вправе выдавать лицензию. Сохраняй корневой LICENSE и существующие авторские уведомления. Не перелицензируй сторонний код, ресурсы или чужие вклады без разрешения.
- При начале следующей задачи проверь LICENSE, README (RU/EN), метаданные пакетов и раздел «О приложении»: укажи MIT для собственного кода, ссылку на LICENSE и отдельные условия сторонних компонентов. Удали устаревшие сообщения об ожидании выбора лицензии.
- Перед публикацией сборок проведи аудит зависимостей, ресурсов и транзитивных лицензий. Соблюдай GPL/LGPL и иные применимые условия, предоставляй соответствующие исходники и уведомления, когда это требуется. MIT собственного кода не означает MIT всей сборки. Не объявляй релиз готовым до выполнения этих обязанностей.
- Lunar Live Validation: резервирование, изолированные тесты, прогресс PowerShell, откат при провале и автоматический запуск приложения после успешных проверок для визуальной приёмки (где применимо).
- Стандарт действует только для MusicLocal, LunarDownloader, LunarConverter, LunarShell, Lunar-Web, LunarBooks и будущих явно утверждённых продуктов Lunar; не распространяй его на независимые проекты.

## Lunar Cat — обязательный стандарт экосистемы (2026-12-17)

- Оригинальный Lunar Cat обязателен во всех приложениях Lunar, существующих и будущих. Использовать утверждённый оригинальный ресурс после проверки происхождения и лицензии, не заменять сгенерированным аналогом. Интегрировать в подходящий контекст без помех основной работе, с учётом доступности и reduced motion. Сохранять утверждённые пасхалки и уникальную иконку продукта. Для сайтов применять в рамках утверждённой визуальной концепции. Реализация при следующем подходящем этапе, не блокировать текущую разработку.
