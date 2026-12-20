# ДЗ 5 · На 10 баллов

## 4. Проверка сервера

Запустил сервер из папки `starter`. Во втором терминале выполнил четыре запроса.

```bash
url=http://127.0.0.1:8000/mcp
headers=(-H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream')
version='MCP-Protocol-Version: 2025-11-25'
curl -si "$url" "${headers[@]}" -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl-hw5","version":"1.0"}}}'
curl -si "$url" "${headers[@]}" -H "$version" -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
curl -si "$url" "${headers[@]}" -H "$version" -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
curl -si "$url" "${headers[@]}" -H "$version" -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"ping","arguments":{}}}'
```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 16:11:40 GMT
server: uvicorn
content-type: application/json
content-length: 275

{"jsonrpc":"2.0","id":1,"result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}
```

```http
HTTP/1.1 202 Accepted
date: Sun, 20 Dec 2026 16:11:40 GMT
server: uvicorn
content-type: application/json
content-length: 0

```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 16:11:40 GMT
server: uvicorn
content-type: application/json
content-length: 334

{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}}]}}
```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 16:11:40 GMT
server: uvicorn
content-type: application/json
content-length: 131

{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"pong","type":"text"}],"isError":false,"structuredContent":{"result":"pong"}}}
```

У `ping` в `inputSchema` поле `properties` пустое, а `required` нет. Поэтому передал `{}`.

## 6. Поиск аудитории

Добавил `lookup_club_room`. Функция ищет точное совпадение по `club_id`.

```text
$ .venv/bin/python -m unittest discover -s tests -v
test_all_clubs (test_lookup.LookupTests.test_all_clubs) ... ok
test_lookup_is_case_sensitive (test_lookup.LookupTests.test_lookup_is_case_sensitive) ... ok
test_unknown_club (test_lookup.LookupTests.test_unknown_club) ... ok
test_ping (test_ping.PingTests.test_ping) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

Перезапустил сервер, повторил первые три запроса и проверил поиск.

```bash
curl -si "$url" "${headers[@]}" -H "$version" -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"orbit"}}}'
curl -si "$url" "${headers[@]}" -H "$version" -d '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"ORBIT"}}}'
```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 16:15:50 GMT
server: uvicorn
content-type: application/json
content-length: 733

{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по его id","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 16:15:50 GMT
server: uvicorn
content-type: application/json
content-length: 135

{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 16:15:50 GMT
server: uvicorn
content-type: application/json
content-length: 175

{"jsonrpc":"2.0","id":4,"result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}
```

## 8. Docker

Собрал и запустил контейнер из папки `starter`.

```bash
docker build -t hw5-club-room .
docker run -d --rm --name hw5-club-room -p 127.0.0.1:8000:8000 hw5-club-room
docker ps --filter name=hw5-club-room
```

```text
CONTAINER ID   IMAGE           COMMAND                  CREATED         STATUS         PORTS                      NAMES
e3c9a00bc64e   hw5-club-room   "python server.py --…"   8 seconds ago   Up 7 seconds   127.0.0.1:8000->8000/tcp   hw5-club-room
```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 17:07:16 GMT
server: uvicorn
content-type: application/json
content-length: 733

{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по его id","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 17:07:16 GMT
server: uvicorn
content-type: application/json
content-length: 135

{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
```

```http
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 17:07:16 GMT
server: uvicorn
content-type: application/json
content-length: 175

{"jsonrpc":"2.0","id":4,"result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}
```

## 10. Диалог с Codex CLI

Подключил сервер `clubs` по адресу `http://127.0.0.1:8000/mcp`.

**Вопрос** — Где встречается клуб с идентификатором orbit? Проверь по клубному расписанию через MCP и ответь кратко.

**Вызов из журнала Codex**

```json
{
  "id": "item_3",
  "type": "mcp_tool_call",
  "server": "clubs",
  "tool": "lookup_club_room",
  "arguments": {
    "club_id": "orbit"
  },
  "result": {"content":[{"type":"text","text":"Б-204"}],"structured_content":{"result":"Б-204"}},
  "error": null,
  "status": "completed"
}
```

**Ответ** — Клуб `orbit` встречается в аудитории **Б-204**.
