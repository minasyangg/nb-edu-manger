# Папка exports/initial_state

## Назначение
Хранилище для:
1. **Ответов API** — результаты запросов к `/api/*` endpoints (для документирования и отладки)
2. **Временные JSON файлы** — payload для POST запросов (создание коллекций, полей, пользователей и т.д.)
3. **Документация API** — `openapi.json` (копия из NocoBase)

## Как получить openapi.json

```bash
# Экспортируйте токен
export API_TOKEN=$(sed -n 's/^NOCOBASE_API_TOKEN=//p' .env | tr -d '"')

# Получите OpenAPI документацию
curl -sS \
  -H "Authorization: Bearer $API_TOKEN" \
  "http://127.0.0.1:13001/api/__openapi" \
  > exports/initial_state/openapi.json
```

## Файлы которые могут быть здесь

### Временные файлы (temp_*.json)
- `temp_user.json` — данные для создания пользователя
- `temp_collection.json` — данные для создания коллекции
- `temp_field.json` — данные для создания поля
- и другие временные файлы для запросов

### Файлы ответов (response_*.json или *_response.json)
- `response_collections_create.json` — ответ от создания коллекции
- `response_field_created.json` — ответ от создания поля
- `user_created.json` — ответ от создания пользователя
- и другие ответы от API

### Документация
- `openapi.json` — полная OpenAPI документация NocoBase API
- `collections_list.json` — список всех коллекций
- `fields_list.json` — список всех полей

## Рабочий процесс

1. **Создать временный JSON файл** в UTF-8:
   ```bash
   cat > exports/initial_state/temp_collection.json << 'EOF'
   {
     "name": "my_collection",
     "title": "My Collection"
   }
   EOF
   ```

2. **Выполнить запрос**:
   ```bash
   source exports/scripts/set_api_token.sh
   curl -sS \
     -H "Authorization: Bearer $API_TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @exports/initial_state/temp_collection.json \
     "http://127.0.0.1:13001/api/collections:create" \
     > exports/initial_state/response_collection_created.json
   ```

3. **Проверить ответ**:
   ```bash
   cat exports/initial_state/response_collection_created.json | jq .
   ```

## Примечания
- Все JSON файлы должны быть в кодировке **UTF-8 без BOM**
- Рекомендуется не коммитить временные файлы в git (добавить в `.gitignore`)
- Используйте `exports/scripts/` для автоматизации создания запросов
