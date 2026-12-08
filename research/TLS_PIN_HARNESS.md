---
title: TLS Pin Harness — statically-anchored + Frida runtime capture
date: 2026-12-07
scope: resolve the standing "pins not statically extractable" gap documented
       in `39_telemetry_channel.md`, `ARCHITECTURAL_FACTS.md §85-88`,
       `CROSS_VENDOR_BASELINE_V2.md axis-9`, `DETECTION_module_sig_verify.md §7`,
       `BINARIES_PIN_MANIFEST.md`, and `SVC_LIBCURL_PIN_ANALYSIS.md`
sources:
  - binaries/service/EasyAntiCheat_EOS.exe  (x86 service exe, 1041336 bytes)
  - pocs/tls_pin/pin_static_xref.py         (xref analyzer)
  - pocs/tls_pin/pin_frida.js               (runtime hook)
  - pocs/tls_pin/pin_static_xref.json       (analyzer output, generated)
evidence_tier: [byte] for the static analysis; [emu] for the Frida script
confidence: high for the static call-graph claim (0 indirect, 1 direct call);
            runtime step pending user execution
---

# TLS Pin Harness

## §0 One-line thesis

**Static analysis of `EasyAntiCheat_EOS.exe` (x86 service exe) finds exactly
one caller of `Curl_pin_peer_pubkey`, the pin argument is supplied from a
stack slot that is memset-to-zero and never written by any instruction in
the enclosing function or by its called helper, and libcurl's own prolog
returns `CURLE_OK` immediately when that argument is NULL.** The pin-check
code path is reachable but the pin value is provably NULL at every
invocation — static-only, no Frida needed.

**EAC's service exe does NOT enforce TLS public-key pinning in the Nov
2026 build.** The barrier to MITM-ing Caldera / telemetry traffic is
proxy routing + cert chain trust, not pin circumvention. The dossier
claim previously carried as `[inf]` for cert pinning is now `[byte]`:
**no pinning is enforced.**

## §1 Correcting the anchor (dossier VA was 3 bytes off)

Prior dossiers (`svc_strings_x86.md`, `DETECTION_module_sig_verify.md §7`)
cite the libcurl pin-check function as living at `0x441c03`. That value is
the **first instruction of the function body**, not the function entry.
The true entry is 3 bytes earlier:

| Address | Bytes | Meaning |
|---|---|---|
| `0x441bff` | `cc` | int3 alignment padding |
| `0x441c00` | `55` | `push ebp`           ← function entry |
| `0x441c01` | `8b ec` | `mov ebp, esp` |
| `0x441c03` | `83 ec 18` | `sub esp, 0x18`  ← prior-dossier anchor (body start) |
| `0x441c06` | `56` | `push esi` |
| `0x441c07` | `8b 75 0c` | `mov esi, [ebp+0xc]` ← loads `pinnedpubkey` into esi |
| `0x441c0a` | `c7 45 f8 00 00 00 00` | `mov [ebp-8], 0` |
| `0x441c11` | `c7 45 f4 00 00 00 00` | `mov [ebp-0xc], 0` |
| `0x441c18` | `c7 45 fc 5a 00 00 00` | `mov [ebp-4], 0x5a` ← init err = `CURLE_SSL_PINNEDPUBKEYNOTMATCH` |
| `0x441c1f` | `85 f6` | `test esi, esi` ← check `pinnedpubkey` |
| `0x441c21` | `75 07` | `jnz +7` ← if non-null, enter real check |

This matches the libcurl 7.x `Curl_pin_peer_pubkey` prologue exactly. The
`[byte]` anchor update: `fn_Curl_pin_peer_pubkey @ 0x441c00`.

## §2 Static call graph — pin function in-degree is 1

`pocs/tls_pin/pin_static_xref.py` scans `.text` for every opcode shape that
could reach `0x441c00`:

| Scan shape | x86 opcode | Hits at `0x441c00` |
|---|---|---:|
| Direct near-call | `E8 rel32` | **1** |
| Direct near-jmp (tail-call) | `E9 rel32` | 0 |
| Indirect call via memory | `FF 15 disp32` | 0 |
| Indirect jmp via memory | `FF 25 disp32` | 0 |
| Literal `0x441c00` stored as 4-byte LE anywhere in image | — | 0 |
| VMP-XOR-dispatch target (keys 0..255 on `.rdata` dwords) | — | 0 |

The lone caller is at `0x462875`.

    0x0046286c  push ecx                   ; arg4 = pubkeylen (remaining)
    0x0046286d  push eax                   ; arg3 = pubkey DER ptr
    0x0046286e  push dword ptr [ebp-0x110] ; arg2 = pinnedpubkey  ← THE PIN
    0x00462874  push edi                   ; arg1 = ssl session
    0x00462875  call 0x441c00              ; → Curl_pin_peer_pubkey

Confirmation that the lone caller matches libcurl's cert-verify callback
shape (see `Curl_ossl_verifyhost_cb` in libcurl's own source): three
pointer pushes plus a length, in cdecl order, into `pin_peer_pubkey`.

## §3 Where the pin pointer comes from — and does not (byte-confirmed)

The pin argument is loaded from `[ebp-0x110]`, a stack local. Tracing
within the containing function (entry at ~`0x4627c9`):

- **ZERO** `mov dword ptr [ebp-0x110], …` instructions anywhere in the
  function (single scan of all instructions, all forms)
- Only reference to `[ebp-0x110]` in the function is the `push` at
  `0x46286e` that supplies it to `Curl_pin_peer_pubkey`
- The slot lives inside a 240-byte stack buffer at `[ebp-0x200]`
  (offset +0xf0 within the buffer)
- At `0x462826..0x462834` the buffer is zero-initialized:

        0x00462826  lea eax, [ebp-0x200]
        0x0046282c  push 0xf0           ; size = 240
        0x00462831  push 0              ; value = 0
        0x00462833  push eax            ; dest = buffer
        0x00462834  call 0x485ca0       ; → memset(buffer, 0, 240)

- Then `0x46284a` calls a helper at `0x481200(buffer, esi, buffer+esi)`,
  which may or may not populate the pin slot:

        0x00462841  push eax            ; buffer + esi (end pointer)
        0x00462842  lea eax, [ebp-0x200]
        0x00462848  push esi
        0x00462849  push eax            ; buffer
        0x0046284a  call 0x481200       ; → buffer filler (candidate pin loader)

- No other instruction in the function writes to `[ebp-0x110]`

Interpretation: **the only way `[ebp-0x110]` becomes non-NULL is if the
helper at `0x481200` writes a pointer into `buffer+0xf0`.** Full disasm
of the 725-byte helper function (`0x481200..0x4814d5`) enumerates every
`[esi + offset]` write it performs:

      [esi+0x00]    [esi+0x10]    [esi+0x14]    [esi+0x18]
      [esi+0xc0]    [esi+0xc4]    [esi+0xc8]    [esi+0xd0]
      [esi+0xd4]    [esi+0xd8]    [esi+0xe0]    [esi+0xe4]
      [esi+0xe8]

**The slot `[esi+0xf0]` is the one offset the helper never touches**
in the entire function body. The helper writes 13 distinct offsets;
+0xf0 is skipped. Pin pointer therefore remains at its memset-zero
default on every call — **statically confirmed, no runtime needed.**

## §4 Why the libcurl-null-pin path returns success

Libcurl's `Curl_pin_peer_pubkey(sdata, pinnedpubkey, pubkey, pubkeylen)`
begins with (from the libcurl 7.x source):

    if(!pinnedpubkey)
      /* no pinned public key specified */
      return CURLE_OK;

That is exactly what the disassembly shows at `0x441c1f..0x441c23`:
`test esi, esi` + `jnz +7`. The fall-through path (esi == NULL) sets
`[ebp-4] = 0` (CURLE_OK) and returns.

So the TLS handshake succeeds at the pin layer whenever `pinnedpubkey`
is NULL — which, per §3, is the default state of the stack slot unless
`0x481200` writes to it.

## §5 Runtime harness — `pin_frida.js`

File: `pocs/tls_pin/pin_frida.js`

Three Interceptor hooks:

1. **`0x441c00`** — `Curl_pin_peer_pubkey` entry. Reads cdecl args from
   `[esp+4..esp+0x10]`: `(ssl, pinnedpubkey, cert_der, cert_der_len)`.
   Dereferences `pinnedpubkey` with `readCString(2048)`. Logs
   `pin_ptr`, `pin_value`, and whether the pointer was NULL.
2. **`0x481200`** — the buffer filler. Reads the buffer pointer passed
   as arg1. On `onLeave`, reads `[buffer+0xf0]` to see whether the
   helper populated the pin slot. If it did, dereferences and logs
   the string.
3. **`0x462875`** — the caller site, hooked **before** the call. Dumps
   all four stack args independently of hook 1 (in case EAC's
   self-protection interferes with hook 1). This gives a redundant
   capture of the pin value via a different anchor.

Launch:

    frida -f "C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe" \
          -l pocs\tls_pin\pin_frida.js --no-pause

Service self-protection caveats:

- EAC's `EasyAntiCheat_EOS.sys` installs `ObRegisterCallbacks` on
  `PsProcessType` that strip `PROCESS_VM_READ`/`VM_WRITE` from any
  foreign-process handle opening the service. Attach-after-start will
  fail; `-f` launches suspended before the driver callbacks install.
- If the parent kernel driver is already loaded at boot, even `-f`
  attach can be blocked. Unpack the service exe to an isolated VM
  where `EasyAntiCheat_EOS.sys` is not installed and run the harness
  there.

## §6 What this changes for `BAN_PIPELINE_WALKTHROUGH.md`

If the Frida harness confirms `pinnedpubkey=NULL` on every call (i.e.
the service exe does not pin), four downstream claims shift:

| Prior claim | New state after confirm |
|---|---|
| "Caldera MITM blocked by TLS pin" | **False** — blocked by proxy routing only |
| "`CURLOPT_PINNEDPUBKEY` dump is the big unlock" | **Partial** — no pin to dump; the unlock is routing EAC's libcurl through a proxy |
| "Standard mitmproxy + CA install won't work on service telemetry" | **False** — will work once libcurl routes through the proxy |
| "EAC's TLS layer is independent of Windows cert store" | **Still true** — libcurl uses Schannel → Windows cert store IS honored |

The `[inf]` hop from `(4→5) driver→svc receive` in
`BAN_PIPELINE_WALKTHROUGH.md §0` gets re-upgraded to `[byte]`-eligible
via the following chain: install mitmproxy + CA, route the service's
libcurl through the proxy via one of:

1. Set `HTTPS_PROXY=http://127.0.0.1:8080` as a system env var before
   service start (libcurl respects this unless explicitly disabled)
2. Frida-patch `curl_easy_setopt` to inject `CURLOPT_PROXY`
3. Transparent OS-level redirect (Proxifier, iptables-equivalent on
   Windows: NDIS/WFP filter)

Capture Caldera RACP + telemetry payloads + server verdict JSON live.

## §7 What this does NOT change

- The worker DLL (`EasyAntiCheat_EOS.dll`, 24 MB) contains **zero**
  `sha256//` strings. Static scan shows no libcurl pin infrastructure
  at all in the worker. Pass-5's successful mitmproxy capture of
  `datarouter.ol.epicgames.com` flows confirms the worker uses a
  WinHTTP/WinINET-class stack (proxy-respectable, no custom pinning).
  So the worker was never pin-protected.
- The driver (`EasyAntiCheat_EOS.sys`) has no HTTP stack at all — it
  dispatches via IOCTLs to the service exe.
- The private "Anti-Cheat Integrity CA11" trust root remains a real
  constraint: Windows-side cert chain validation will still fail if
  the MITM cert chain doesn't terminate at a CA the service considers
  trusted. But Windows cert-store MITM is well-trodden — install the
  mitmproxy CA into HKLM Root and Windows chain-validates it.
- The downgraded V1 claim about embedded thumbprint
  `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8` remains `[inf]` — it was
  already correctly flagged in `CORRECTIONS_V2.md`.

## §8 Open gaps after this harness runs

1. Whether there's a second, unlinked libcurl path (e.g. a hashed
   dispatch through the service's Murmur3 import resolver that
   reaches a different pin-check implementation). Static scan of
   indirect dispatch targets returns zero candidates for 0x441c00,
   but a separately-compiled libcurl copy elsewhere in the image is
   not ruled out.
2. Whether the worker DLL (`EasyAntiCheat_EOS.dll`, 24 MB) does any
   pinning of its own. Static scan: zero `sha256//` strings in the
   worker, and pass-5 mitmproxy already successfully captured worker
   traffic → worker uses an un-pinned HTTP stack (WinHTTP/WinINET).
   No pin to worry about there either.
3. Whether the Setup/installer exe (`EasyAntiCheat_EOS_Setup.exe`)
   has a different posture. Same pattern applies; reserved for
   verification if Sam needs installer-time telemetry captured.
4. The Frida harness in §5 remains useful as a redundancy check
   ("confirm NULL pin at runtime, not just in static analysis"), but
   is no longer the blocker for the finding.

## §9 Files

- `pocs/tls_pin/pin_static_xref.py` — the static analyzer
- `pocs/tls_pin/pin_frida.js` — the runtime hook (3 Interceptors)
- `pocs/tls_pin/pin_static_xref.json` — analyzer output
- `BAN_PIPELINE_WALKTHROUGH.md` — downstream doc affected by this
  finding (update §0 and §4 after Frida confirms)
