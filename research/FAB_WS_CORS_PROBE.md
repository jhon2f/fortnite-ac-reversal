# FAB.com WebSocket + CORS Probe

- task_id: `4_fab_ws_cors`
- requests_sent: **200** (budget 200)
- hosts: fab.com, www.fab.com, media.fab.com, private-media.fab.com, static.fab.com

## Findings

_No live WS endpoints or CORS misconfigs detected._

## Phase A — WS/streaming path discovery

| Host | Path | Method | Status | Content-Type | Length | CF-Cache | Title |
|------|------|--------|--------|--------------|--------|----------|-------|
| fab.com | `/ws` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/websocket` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/socket.io/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/socket.io/?EIO=4&transport=polling` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/api/ws` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/live` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/stream` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/streaming` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/events` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/sse` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/push` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/realtime` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/subscriptions` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/mqtt` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/hls/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/dash/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/manifest.m3u8` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/manifest.mpd` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/videos/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/media/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/assets/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/uploads/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/_next/data/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/graphql` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/api/graphql` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| fab.com | `/gql` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/ws` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/websocket` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/socket.io/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/socket.io/?EIO=4&transport=polling` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/api/ws` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/live` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/stream` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/streaming` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/events` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/sse` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/push` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/realtime` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/subscriptions` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/mqtt` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/hls/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/dash/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/manifest.m3u8` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/manifest.mpd` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/videos/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/media/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/assets/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/uploads/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/_next/data/` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/graphql` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/api/graphql` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| www.fab.com | `/gql` | GET | 404 | text/html; charset=utf-8 | 4096 | BYPASS | Page not found - Fab |
| media.fab.com | `/ws` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/websocket` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/socket.io/` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/socket.io/?EIO=4&transport=polling` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/api/ws` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/live` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/stream` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/streaming` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/events` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/sse` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/push` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/realtime` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/subscriptions` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/mqtt` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/hls/` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/dash/` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/manifest.m3u8` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/manifest.mpd` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/videos/` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/media/` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/assets/` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/uploads/` | GET | 403 | application/xml | 243 | BYPASS |  |
| media.fab.com | `/_next/data/` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/graphql` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/api/graphql` | GET | 403 | application/xml | 263 | BYPASS |  |
| media.fab.com | `/gql` | GET | 403 | application/xml | 263 | BYPASS |  |
| private-media.fab.com | `/ws` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/websocket` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/socket.io/` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/socket.io/?EIO=4&transport=polling` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/api/ws` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/live` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/stream` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/streaming` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/events` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/sse` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/push` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/realtime` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/subscriptions` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/mqtt` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/hls/` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/dash/` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/manifest.m3u8` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/manifest.mpd` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/videos/` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/media/` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/assets/` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/uploads/` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/_next/data/` | GET | 403 | application/xml | 263 | DYNAMIC |  |
| private-media.fab.com | `/graphql` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/api/graphql` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| private-media.fab.com | `/gql` | GET | 403 | application/xml | 243 | DYNAMIC |  |
| static.fab.com | `/ws` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/websocket` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/socket.io/` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/socket.io/?EIO=4&transport=polling` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/api/ws` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/live` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/stream` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/streaming` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/events` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/sse` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/push` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/realtime` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/subscriptions` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/mqtt` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/hls/` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/dash/` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/manifest.m3u8` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/manifest.mpd` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/videos/` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/media/` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/assets/` | GET | 403 | application/xml | 243 | BYPASS |  |
| static.fab.com | `/uploads/` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/_next/data/` | GET | 403 | application/xml | 263 | BYPASS |  |
| static.fab.com | `/graphql` | GET | 403 | application/xml | 263 | BYPASS |  |

## Phase B — CORS reflection probe

| Host | Path | Origin sent | Status | ACAO | ACAC | Vary |
|------|------|-------------|--------|------|------|------|
| fab.com | `/` | `https://evil.example` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/` | `https://example.com` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/` | `https://www.epicgames.com` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/` | `https://localhost` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/` | `null` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/v1/` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/v1/` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/v1/` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/v1/` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/v1/` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/catalog` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/catalog` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/catalog` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/catalog` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/catalog` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/products` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/products` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/products` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/products` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/products` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/user` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/user` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/user` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/user` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/user` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/search` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/search` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/search` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/search` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| fab.com | `/api/search` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/` | `https://evil.example` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/` | `https://example.com` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/` | `https://www.epicgames.com` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/` | `https://localhost` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/` | `null` | 200 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/v1/` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/v1/` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/v1/` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/v1/` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/v1/` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/catalog` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/catalog` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/catalog` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/catalog` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/catalog` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/products` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/products` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/products` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/products` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/products` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/user` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/user` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/user` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/user` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/user` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/search` | `https://evil.example` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/search` | `https://example.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/search` | `https://www.epicgames.com` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/search` | `https://localhost` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |
| www.fab.com | `/api/search` | `null` | 404 | `` |  | Cookie, Accept-Language, accept-encoding |

## Phase C — Preflight OPTIONS probe

| Host | Path | Origin | Status | ACAO | ACAC | ACAM | ACAH |
|------|------|--------|--------|------|------|------|------|
| fab.com | `/api/` | `https://evil.example` | 301 | `` |  |  |  |
| www.fab.com | `/api/` | `https://evil.example` | 404 | `` |  |  |  |