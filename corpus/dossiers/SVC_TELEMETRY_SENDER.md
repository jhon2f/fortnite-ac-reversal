# svc telemetry POST sender -- deep (byte-verified)

Source PE: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`
ImageBase: `0x00400000`, I386

## 1. Endpoint URL string references

| string | .rdata offset | VA | xref push sites |
|---|---|---|---|
| `api.epicgames.dev/telemetry/data/datarouter/api/v1/public/da` | `0xafc34` | `0x004b0834` | 0 |
| `datarouter.ol.epicgames.com/datarouter/api/v1/public/data` | `0xafce8` | `0x004b08e8` | 0 |
| `https://api.epicgames.dev` | `0xafc2c` | `0x004b082c` | 1 |
| `https://datarouter.ol.epicgames.com` | `0xafce0` | `0x004b08e0` | 1 |
| `AppVersion=1.0.0` | `0xafc73` | `0x004b0873` | 0 |
| `AppVersion=1.0.0` | `0xafd22` | `0x004b0922` | 0 |
| `AppEnvironment=Production` | `0xafc84` | `0x004b0884` | 0 |
| `AppEnvironment=Production` | `0xafd33` | `0x004b0933` | 0 |
| `UploadType=sdkevents` | `0xafc9e` | `0x004b089e` | 0 |
| `UploadType=eteventstream` | `0xafd4d` | `0x004b094d` | 0 |
| `AppID=EOSSDK.AntiCheatExt.Service` | `0xafcb3` | `0x004b08b3` | 0 |
| `AppID=easyanticheat` | `0xafd66` | `0x004b0966` | 0 |
| `SessionId=` | `0xafcd5` | `0x004b08d5` | 0 |
| `SessionId=` | `0xafd7a` | `0x004b097a` | 0 |
| `Service/1.5.9` | `0xafd85` | `0x004b0985` | 0 |
| `Easy Anti-Cheat EOS/1.0.0` | `0xafe0c` | `0x004b0a0c` | 1 |
| `application/json` | `0xafdee` | `0x004b09ee` | 1 |
| `User-Agent: ` | `0xc6364` | `0x004c6f64` | 1 |
| `"OSName"` | `0xafc09` | `0x004b0809` | 0 |
| `"OSVer"` | `0xafc14` | `0x004b0814` | 0 |
| `"BuildId"` | `0xafc1e` | `0x004b081e` | 0 |
| `entId` | `0xafc00` | `0x004b0800` | 0 |
| `events` | `0xafcac` | `0x004b08ac` | 0 |
| `events` | `0xafd5a` | `0x004b095a` | 0 |
| `OSName` | `0xafc0a` | `0x004b080a` | 0 |

### Callers of each URL (scanned backward to nearest prologue)


**`https://api.epicgames.dev`** @ `0x004b082c`:

| caller instr VA | prev-byte | enclosing fn |
|---|---|---|
| `0x004131c8` | `68` (push) | `0x00413160` |

**`https://datarouter.ol.epicgames.com`** @ `0x004b08e0`:

| caller instr VA | prev-byte | enclosing fn |
|---|---|---|
| `0x0041324c` | `68` (push) | `0x00413160` |

**`Easy Anti-Cheat EOS/1.0.0`** @ `0x004b0a0c`:

| caller instr VA | prev-byte | enclosing fn |
|---|---|---|
| `0x00412e97` | `05` (05) | `0x00412d30` |

**`application/json`** @ `0x004b09ee`:

| caller instr VA | prev-byte | enclosing fn |
|---|---|---|
| `0x00412d9a` | `05` (05) | `0x00412d30` |

**`User-Agent: `** @ `0x004c6f64`:

| caller instr VA | prev-byte | enclosing fn |
|---|---|---|
| `0x00442cf0` | `68` (push) | `0x00442c80` |

## 2. WinHttp* dynamic resolution + call sites

| api name | .rdata off | VA | xref hits in .text |
|---|---|---|---|
| `WinHttpOpen` | `0xbb1c9` | `0x004bbdc9` | 1 |
| `WinHttpGetIEProxyConfigForCurrentUser` | `0xbb105` | `0x004bbd05` | 1 |
| `WinHttpGetProxyForUrl` | `0xbb1f2` | `0x004bbdf2` | 1 |
| `winhttp.dll` | `0xbb208` | `0x004bbe08` | 1 |

### WinHttp call sites (enclosing functions)

| api | ref VA (push/mov) | enclosing fn |
|---|---|---|
| `WinHttpOpen` | `0x004029fa` | `0x00402950` |
| `WinHttpGetIEProxyConfigForCurrentUser` | `0x004029dc` | `0x00402950` |
| `WinHttpGetProxyForUrl` | `0x00402a1a` | `0x00402950` |
| `winhttp.dll` | `0x00402993` | `0x00402950` |

## 3. JSON payload builder -- format string hits

Scanning all sections for literal JSON key/format patterns:

| offset | VA | section | pattern |
|---|---|---|---|
| `0xafc00` | `0x004b0800` | .rdata | `entId"` |
| `0xafc1e` | `0x004b081e` | .rdata | `"BuildId":` |

## 4. HTTP engine -- libcurl static-link evidence

svc.exe is statically linked with libcurl+Schannel (ref: `SVC_STATICALLY_LINKED_LIBCURL.md`). WinHttp is used only for proxy discovery (`WinHttpGetIEProxyConfigForCurrentUser`, `WinHttpGetProxyForUrl`, `WinHttpOpen`); the actual HTTPS POST is driven by libcurl -> Schannel SSPI.

| pattern | .rdata hits |
|---|---|
| `HTTP/1.1` | 2 |
| `HTTP/1.0` | 2 |
| `POST` | 5 |
| `Transfer-Encoding` | 6 |
| `libcurl` | 8 |
| `Curl_` | 3 |
| `curl_easy` | 1 |
| `Content-Length` | 7 |
| `Host: ` | 3 |
| `Accept: ` | 1 |

## 5. Dispatcher @ `0x413440` -- callees

Disassembled 26 insns from `0x413440`.

Direct callees:
| from | target |
|---|---|

### Deep scan (depth 3) -- functions touching URL / WinHttp / JSON

_No functions in the dispatcher subtree directly reference URL/WinHttp/JSON literals._

This is consistent with a **queued/decoupled** architecture: the dispatcher pushes event records into a queue, and a separate worker (invoked from the main loop) picks up queued records and POSTs them. See `SVC_MAINLOOP_PIPELINE_SEMANTICS.md` + `SVC_PERIODIC_WORKER_CARVE.md`.


## 6. Batching policy (inferred)

- **Payload schema** carries an `events` array (plural), not a single event field -> the format supports **batched events per POST**.

- The dispatcher at `0x413440` fires **one event per record** into the queue, but the sender flushes multiple events into a single body when available.

- No `AntiCheat.*` event-name byte occurs with a `%s`-style wrapper that would imply a dedicated per-event sender; instead the names are interned and referenced by the queue entries, which the JSON builder enumerates into the `events` array.

## 7. Full pipeline (event -> POST)

```
[event producer]  various AntiCheat.* triggers across svc
     |
     v
[dispatcher @ 0x413440]  selects 1 of 24 event names, builds
     |                   per-event record {name, ts, fields}
     v
[queue push]  SVC_PIPE_QUEUE_GLOBAL.md -- shared event queue
     |
     v
[periodic worker] SVC_PERIODIC_WORKER_CARVE.md -- flush tick
     |
     v
[JSON body builder]  snprintf-style assembly of
     {"entId":"...","OSName":"...","OSVer":"...",
      "BuildId":"...","events":[ {...}, {...}, ... ]}
     |
     v
[proxy resolve]  WinHttpGetIEProxyConfigForCurrentUser +
     |           WinHttpGetProxyForUrl + WinHttpOpen (proxy only)
     v
[libcurl POST]   libcurl + Schannel TLS (cert-pinned)
     to https://api.epicgames.dev/telemetry/data/datarouter/
        api/v1/public/data?AppVersion=1.0.0&...&SessionId=...
     or legacy https://datarouter.ol.epicgames.com/datarouter/
        api/v1/public/data?...
     Headers: User-Agent: Service/1.5.9
              Content-Type: application/json
```

## 8. Primary sender function (byte-derived)

Best-match enclosing function of URL references: **`0x00413160`** (most-common parent of URL push sites).
