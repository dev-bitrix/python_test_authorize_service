## Примеры запросов

### Регистрация пользователя
```bash
curl -X POST http://localhost:8000/auth/register   -H 'Content-Type: application/json'   -d '{"email":"ivan@example.com","password":"P@ssw0rd123","full_name":"Ivan Kostyushkin"}'
```

### Авторизация (form-data, OAuth2)
```bash
curl -X POST http://localhost:8000/auth/login   -H 'Content-Type: application/x-www-form-urlencoded'   -d 'username=ivan@example.com&password=P@ssw0rd123'
```

### Авторизация (JSON)
```bash
curl -X POST http://localhost:8000/auth/login-json   -H 'Content-Type: application/json'   -d '{"email":"ivan@example.com","password":"P@ssw0rd123"}'
```

### Обновление токена (refresh)
```bash
curl -X POST 'http://localhost:8000/auth/refresh?refresh_token=REFRESH_TOKEN'
```

### Получение профиля текущего пользователя
```bash
TOKEN=ACCESS_TOKEN
curl -X GET http://localhost:8000/auth/me   -H "Authorization: Bearer $TOKEN"
```
