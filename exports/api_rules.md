# Правила вызова API для NocoBase

## Общие правила
- Использовать openapi.json из exports/initial_state/ для проверки доступных endpoints, схем и параметров.
- Все запросы выполняются к локальному серверу: http://127.0.0.1:13001
- Аутентификация: Bearer токен из переменной API_TOKEN
- Ответы сохраняются в папке exports/initial_state/ с описательными именами файлов
- **ВАЖНО: Правильный API надо взять из интерфейса (DevTools → Network) чтобы не было проблемы с отображением полей и коллекций в UI**

## Настройка переменной API_TOKEN
Перед выполнением запросов экспортировать токен:
```
export API_TOKEN=$(sed -n 's/^NOCOBASE_API_TOKEN=//p' .env | tr -d '"')
```

## Формат запросов
### POST запросы с данными
1. Создать временный JSON файл с данными (например, temp_data.json) в кодировке UTF-8.
2. Выполнить curl:
```
curl -sS -H "Authorization: Bearer $API_TOKEN" -H "Content-Type: application/json" -d @temp_data.json "http://127.0.0.1:13001/api/endpoint" > exports/initial_state/response.json
```
3. Удалить временный файл после использования.

### GET запросы
```
curl -sS -H "Authorization: Bearer $API_TOKEN" "http://127.0.0.1:13001/api/endpoint" > exports/initial_state/response.json
```

## Примеры успешных запросов
### Создание пользователя
- Файл temp_user.json: {"username":"example","password":"Password123!","nickname":"Пример Пользователь","email":"example@example.com"}
- Команда: curl -sS -H "Authorization: Bearer $API_TOKEN" -H "Content-Type: application/json" -d @temp_user.json "http://127.0.0.1:13001/api/users:create" > exports/initial_state/user_created.json

### Назначение роли пользователю
- Файл temp_role.json: {"roleName":"r_ac5s1rl0o0b"}
- Команда: curl -sS -H "Authorization: Bearer $API_TOKEN" -H "Content-Type: application/json" -d @temp_role.json "http://127.0.0.1:13001/api/users/{id}/roles:create" > exports/initial_state/user_assigned.json

### Получение данных пользователя
- Команда: curl -sS -H "Authorization: Bearer $API_TOKEN" "http://127.0.0.1:13001/api/users:get?filterByTk={id}" > exports/initial_state/user_get.json

## Важные замечания
- Для текстовых полей (nickname, username) использовать правильную кодировку UTF-8 в JSON файлах.
- Проверять статус ответа (200 для успеха).
- Сохранять все ответы для документации и отладки.
- Не создавать новые файлы скриптов без подтверждения.

## Создание коллекций и полей (ВАЖНО!)

### Правильный порядок действий:

1. **Создание коллекции**
```
POST /api/collections:create
Content-Type: application/json; charset=utf-8

{
  "name": "имя_коллекции",
  "title": "Название коллекции",
  "inherit": false
}
```

2. **Создание полей в коллекции** (ВАЖНО: используйте ПРАВИЛЬНЫЙ API из интерфейса)
```
POST /api/collections/{collectionName}/fields:create
Content-Type: application/json; charset=utf-8

{
  "name": "имя_поля",
  "interface": "тип_интерфейса",
  "type": "тип_данных",
  "uiSchema": {
    "type": "тип_в_ui",
    "x-component": "компонент",
    "title": "Название поля"
  },
  "defaultValue": null,
  "primaryKey": false,
  "unique": false,
  "required": false
}
```

### Таблица соответствия типов полей:

| type | interface | x-component | uiSchema.type | Пример |
|------|-----------|-------------|---------------|--------|
| string | input | Input | string | Обычный текст |
| text | textarea | TextArea | string | Многострочный текст |
| integer | number | InputNumber | number | Целое число |
| double | number | InputNumber | number | Дробное число |
| date | date | DatePicker | string | Дата |
| datetime | datetime | DatePicker | string | Дата и время |
| time | time | TimePicker | string | Время |
| boolean | checkbox | Checkbox | boolean | Флаг |
| belongsTo | m2o | Select | string | Связь много-к-одному (foreign key in this table) |
| hasMany | o2m | AssociationField | string | Связь один-к-много (foreign key in target table) |
| hasOne | o2o | AssociationField | string | Связь один-к-одному |
| belongsToMany | m2m | AssociationField | string | Связь много-к-много (through table) |

### Как получить правильный API:

1. Откройте интерфейс: http://localhost:13000/admin
2. Откройте DevTools (F12 → Network tab)
3. Создайте поле вручную через UI
4. Найдите в Network запрос POST к `/api/collections/.../fields:create`
5. Посмотрите Payload и скопируйте структуру

### ОБЯЗАТЕЛЬНЫЕ шаги:

1. После создания полей - **ПЕРЕЗАПУСТИТЬ СЕРВЕР**
   ```
   yarn dev
   ```
   Runtime NocoBase кэширует схему и требует перезагрузки!

2. Проверить в UI что поля отображаются:
   ```
   http://localhost:13000/admin/settings/data-source-manager/main/collections
   ```

## Важные замечания
- Для текстовых полей (nickname, username) использовать правильную кодировку UTF-8 в JSON файлах.
- Проверять статус ответа (200 для успеха).
- Сохранять все ответы для документации и отладки.
- Не создавать новые файлы скриптов без подтверждения.