# Все правила взаимодействия

## Правила чата
- Писать на русском языке.
- Использовать openapi.json из exports/initial_state/ для взаимодействия с приложением (проверка endpoints, схем, параметров).
- Задавать уточняющие вопросы при необходимости для clarification.

## Правила вызова API для NocoBase
- Использовать openapi.json из exports/initial_state/ для проверки доступных endpoints, схем и параметров.
- Все запросы выполняются к локальному серверу: http://127.0.0.1:13001
- Аутентификация: Bearer токен из переменной API_TOKEN
- Ответы сохраняются в папке exports/initial_state/ с описательными именами файлов

### Настройка переменной API_TOKEN
Перед выполнением запросов экспортировать токен:
```
export API_TOKEN=$(sed -n 's/^NOCOBASE_API_TOKEN=//p' .env | tr -d '"')
```

### Формат запросов
#### POST запросы с данными
1. Создать временный JSON файл с данными (например, temp_data.json) в кодировке UTF-8.
2. Выполнить curl:
```
curl -sS -H "Authorization: Bearer $API_TOKEN" -H "Content-Type: application/json" -d @temp_data.json "http://127.0.0.1:13001/api/endpoint" > exports/initial_state/response.json
```
3. Удалить временный файл после использования.

#### GET запросы
```
curl -sS -H "Authorization: Bearer $API_TOKEN" "http://127.0.0.1:13001/api/endpoint" > exports/initial_state/response.json
```

### Примеры успешных запросов
#### Создание пользователя
- Файл temp_user.json: {"username":"example","password":"Password123!","nickname":"Пример Пользователь","email":"example@example.com"}
- Команда: curl -sS -H "Authorization: Bearer $API_TOKEN" -H "Content-Type: application/json" -d @temp_user.json "http://127.0.0.1:13001/api/users:create" > exports/initial_state/user_created.json

#### Назначение роли пользователю
- Файл temp_role.json: {"roleName":"r_ac5s1rl0o0b"}
- Команда: curl -sS -H "Authorization: Bearer $API_TOKEN" -H "Content-Type: application/json" -d @temp_role.json "http://127.0.0.1:13001/api/users/{id}/roles:create" > exports/initial_state/user_assigned.json

#### Получение данных пользователя
- Команда: curl -sS -H "Authorization: Bearer $API_TOKEN" "http://127.0.0.1:13001/api/users:get?filterByTk={id}" > exports/initial_state/user_get.json

### Важные замечания
- Для текстовых полей (nickname, username) использовать правильную кодировку UTF-8 в JSON файлах.
- Проверять статус ответа (200 для успеха).
- Сохранять все ответы для документации и отладки.
- Не создавать новые файлы скриптов без подтверждения.
- Отправлять все в чат, кроме выполнения API запросов (т.е. результаты и объяснения, но не сами команды curl, если не нужно).

## Общие правила работы
- Использовать только согласованные способы взаимодействия.
- Сохранять файлы только в exports/ или указанные папки.
- Подтверждать создание новых файлов.