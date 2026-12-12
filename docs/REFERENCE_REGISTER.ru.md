<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Реестр изученных источников и концепций

**Дата анализа:** 2026-12-12 · **Статус:** исходная запись  

![ЯЗЫК](../assets/language-label-ru.png)![РУССКИЙ — текущий язык](../assets/language-ru-active.png)![LANGUAGE](../assets/language-label-en.png)[![ENGLISH (US) — сменить язык](../assets/language-en-inactive.png)](REFERENCE_REGISTER.en-US.md)

**Язык страницы:** Русский (основной)

**Тип страницы:** Реестр источников и концепций · **Навигация:** [Главная](../README.md) · [Документация](README.ru.md)

Этот реестр фиксирует, какие публичные материалы были изучены при формировании Lanternpath и какие идеи были выделены на концептуальном уровне. Запись в реестре не означает разрешения копировать исходные файлы или охраняемое выражение.

## 1. Debian Personal Setup Guide

**Источник:** [Deatrid/Debian-Personal-Setup-Guide](https://github.com/Deatrid/Debian-Personal-Setup-Guide), ветвь `main`, просмотрена 2026-12-12.

Изучены:

- [README.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/main/README.md) — назначение, структура и точка входа;
- [PROJECT_PRINCIPLES.ru.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/main/PROJECT_PRINCIPLES.ru.md) — Clean Room, источники, язык, авторство и лицензирование;
- [QUALITY_ASSURANCE.ru.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/main/QUALITY_ASSURANCE.ru.md) — проверка технических утверждений, команд, последовательности и локализаций;
- [SPDX_POLICY.ru.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/main/SPDX_POLICY.ru.md) и [PROVENANCE.toml](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/main/PROVENANCE.toml) — классификация, атрибуция и контроль целостности;
- [CI_TRUST_MODEL.ru.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/main/CI_TRUST_MODEL.ru.md) — ограничения полномочий CI.

**Дополнительно проверено:** действующие GitHub rulesets ветви `main` и архивных ветвей. Основная ветвь требует Pull Request и строгий status check; принудительное перемещение и удаление ветви запрещены, обход правил не настроен.

**Концептуально применяем:** дисциплину источников, проверку команд и утверждений, явное различение фактов и непроверенного, отдельные языковые редакции, строгую маркировку и пофайловую прослеживаемость. Для Lanternpath не создаём постоянную ветвь архивов заранее: модель выпусков будет определена отдельно, вероятнее всего через version tags и release artifacts.

**Не переносим:** страницы гайда в начальный коммит, скрипты, конфигурации, тесты, реестры и Git-историю. Позднее содержимое будет поступать отдельным контролируемым снимком с upstream SHA и сохранением исходной атрибуции и лицензии.

## 2. Moonwell

**Источник:** [Deatrid/Moonwell](https://github.com/Deatrid/Moonwell), ветвь `main`, просмотрена 2026-12-12.

Изучены:

- [PROJECT_PRINCIPLES.md](https://github.com/Deatrid/Moonwell/blob/main/docs/PROJECT_PRINCIPLES.md) — независимая разработка, этапность и критерии интерфейса;
- [INTERFACE_CONCEPTS.md](https://github.com/Deatrid/Moonwell/blob/main/docs/INTERFACE_CONCEPTS.md) — задача, иерархия и состояния концептов;
- [PROJECT_STRUCTURE.md](https://github.com/Deatrid/Moonwell/blob/main/docs/PROJECT_STRUCTURE.md) — структура без преждевременных пустых каталогов и технологических обязательств;
- [SPDX_POLICY.md](https://github.com/Deatrid/Moonwell/blob/main/docs/SPDX_POLICY.md), [QUALITY_ASSURANCE.md](https://github.com/Deatrid/Moonwell/blob/main/docs/QUALITY_ASSURANCE.md), [VALIDATION_POLICY.md](https://github.com/Deatrid/Moonwell/blob/main/docs/VALIDATION_POLICY.md) и [ASSET_PROVENANCE.md](https://github.com/Deatrid/Moonwell/blob/main/docs/ASSET_PROVENANCE.md) — маркировка, тестирование и происхождение ресурсов;
- [CI workflow](https://github.com/Deatrid/Moonwell/blob/main/.github/workflows/project-validation.yml) — минимальные права и проверки без публикации.

**Дополнительно проверено:** активный ruleset ветви `main` требует Pull Request, обязательный status check, разрешение review conversations, сброс устаревших approvals и запрещает non-fast-forward и удаление ветви; обход правил не настроен.

**Концептуально применяем:** функциональность прежде декора, понятную иерархию, предсказуемые состояния, адаптивность, доступность, соразмерность сложности, разделение спецификации и реализации, отсутствие фиктивной инфраструктуры.

**Не переносим:** HTML/CSS/JavaScript, компоненты, демонстрации, иконки, SVG-иллюстрации, палитры, композиции, звуковые концепции и точную визуальную систему Moonwell. Визуальная идентичность Lanternpath проектируется самостоятельно.

## 3. Официальные технические источники

- [SPDX: GPL-3.0-only](https://spdx.org/licenses/GPL-3.0-only.html) — точный идентификатор лицензии и отличие от варианта `or-later`.
- [GNU GPL version 3](https://www.gnu.org/licenses/gpl-3.0.txt) — официальный текст лицензии.
- [GitHub Actions: Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) — минимизация риска сторонних actions и закрепление по полному commit SHA.
- [actions/checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) — версия checkout-действия, commit SHA которой закреплён в CI.

## 4. Методологическая оговорка

Концепции извлечены как самостоятельные требования Lanternpath и описаны собственными словами. Реализации и художественные решения исходных проектов не используются как исходники для адаптации. Clean Room в этом проекте является дисциплиной разработки, а не юридическим заключением.
