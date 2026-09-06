# Optimizely Connector — Discovery

**Vendor:** Optimizely (https://optimizely.com)  
**API Base URL:** `https://api.optimizely.com/v2`  
**Authentication:** Personal Access Token / OAuth 2.0 Bearer Token

## Архитектура API
- **Ключевые сущности:** проекты (/projects), эксперименты (/experiments), вариации, страницы/события (/events), аудитории (/audiences)
- **Формат обмена данными:** JSON / HTTPS REST.
- **Обработка ошибок:** Стандартные HTTP-коды (400, 401, 403, 404, 429, 500) с типизацией ответа.
- **Тестовая точка проверки подключения:** `GET /v2/projects`.
