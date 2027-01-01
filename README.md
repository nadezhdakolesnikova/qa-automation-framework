# Python QA Automation Framework (UI & API)

Примеры архитектуры автоматизированных E2E UI и API тестов на асинхронном стеке **Python + Vedro**.

## Стек технологий
* **Фреймворк тестирования:** `Vedro` (BDD-подход `given / when / then`)
* **UI-автоматизация:** `Playwright` (компонентный `Page Object Model`)
* **API-автоматизация:** `httpx` + `tenacity` (асинхронный поллинг и retry-политики)
* **Мокирование сети:** `jj` (перехват и валидация HTTP-запросов)
* **Модели и генерация данных:** `Pydantic`, `Mimesis`
* **Отчётность:** `Allure` (`vedro-allure-reporter`)

## Структура проекта
* `api/` — контроллеры для взаимодействия с REST API
* `common/` — поллеры ожидания асинхронных состояний
* `constants/` — перечисления (Enums), статусы и Allure-метки
* `contexts/` — Vedro-контексты для подготовки предусловий и очистки данных (`teardown`)
* `data/` — фабрики тестовых данных на базе `Mimesis`
* `generated_models/` и `models/` — типизированные Pydantic DTO-модели
* `interfaces/` — Page Object и базовые обёртки веб-элементов
* `mock/` — сетевые моки на базе `jj`
* `scenarios/` — UI и API тестовые сценарии
