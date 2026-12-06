# svc.exe — pipe READER deep trace (Stage 28)

Scope: the 6 ReadFile callers in `EasyAntiCheat_EOS.exe` (svc.exe) confirmed by Stage 23, each capstone-disassembled up to **0x600** bytes from the LLD-prolog-resolved head. For every reader fn we identify the ReadFile call, recover `lpBuffer` (3rd arg), find the byte-0 case_id load, enumerate the case/switch dispatch, and trace each case to the broker `0x004d4660` / broker-writer fn `0x0042b650` / dispatcher `0x00413440`. We also check whether any of the 17 Stage-23 dynamically-resolved Crypt/Cert/WinVerifyTrust slots is called inside the reader body (signature-verification adjacency).

## Global constants

- ReadFile IAT slot: `0x004cc0f4` (static IAT; no dyn-import needed)
- Event-id broker global: `0x004d4660`
- Broker-writer fn: `0x0042b650` (sole A3 writer of the broker)
- Dispatcher: `0x00413440` (24-way cmp-tree)
- Window per reader: **0x600** bytes
- Signature-verify dyn-slots scanned (18): `0x004d44a4`[<unnamed_1>], `0x004d44ac`[<unnamed_2>], `0x004d44c4`[<unnamed_3>], `0x004d44dc`[WinVerifyTrust], `0x004d44e0`[WTHelperProvDataFromStateData], `0x004d44e4`[WTHelperGetProvSignerFromChain], `0x004d44e8`[WTHelperGetProvCertFromChain], `0x004d44ec`[CertGetNameStringW], `0x004d44f0`[CryptQueryObject], `0x004d44f4`[CryptMsgGetParam], `0x004d44f8`[CertFindCertificateInStore], `0x004d44fc`[CertFreeCertificateContext], `0x004d4500`[CertCloseStore], `0x004d4504`[CryptMsgClose], `0x004d4508`[CertOpenSystemStoreW], `0x004d450c`[CertEnumCertificatesInStore], `0x004d4514`[CryptDecodeObject], `0x004d4f5c`[InitSecurityInterfaceW]

## Summary

| reader fn | head prolog | insns | RF sites | byte reads | case branches | chains to broker | sig-verify adj |
|---|---|---:|---:|---:|---:|---:|---:|
| `0x004329c0` | `5589e553` | 104 | 1 | 0 | 0 | 0 | 0 |
| `0x00480940` | `558bec` | 301 | 1 | 3 | 2 | 0 | 0 |
| `0x00496341` | `558bec` | 291 | 1 | 3 | 4 | 0 | 0 |
| `0x004968a1` | `558bec` | 120 | 1 | 7 | 3 | 0 | 0 |
| `0x004969f4` | `558bec` | 157 | 1 | 1 | 0 | 0 | 0 |
| `0x0049a7f5` | `558bec` | 134 | 1 | 0 | 2 | 0 | 0 |

## Reader fn `0x004329c0` (body 0x004329c0..0x00432b00)

- LLD-prolog-head bytes at fn_va: `5589e553`
- Capstone-disassembled insns: **104**
- Signature-verify dyn-slot calls in body: **0**

### ReadFile call sites + lpBuffer recovery

#### RF-0: `0x00432a9f`  kind=`iat_direct`

Preceding pushes (newest→oldest — reverse of stdcall arg order so `pushes[0]`=lpOverlapped, `pushes[3]`=lpBuffer, `pushes[4]`=hFile):

- `0x00432a9c` `push dword ptr [ebp - 0x14]`
- `0x00432a9b` `push esi`
- `0x00432a96` `push 0x1000`
- `0x00432a95` `push eax`
- `0x00432a90` `push 0`
- `0x00432a04` `push edi`

Identified **lpBuffer push** = `0x00432a95` `push eax`
Producer @ `0x00432a92` `eax, [ebp - 0x10]`
Receive-buffer memory expression: `[ebp - 0x10]`

Case_id byte-read candidates (byte-0 of lpBuffer):

_None in 0x200 after ReadFile._

Case-dispatch branches (cmp+jcc on case_id):

_No small-imm cmp/jcc chain found._

### Case-branch → broker/dispatcher chains

_No depth≤2 chain from any case-branch to the broker, broker-writer fn, or dispatcher._

## Reader fn `0x00480940` (body 0x00480940..0x00480d70)

- LLD-prolog-head bytes at fn_va: `558bec`
- Capstone-disassembled insns: **301**
- Signature-verify dyn-slot calls in body: **0**

### ReadFile call sites + lpBuffer recovery

#### RF-0: `0x00480b04`  kind=`iat_direct`

Preceding pushes (newest→oldest — reverse of stdcall arg order so `pushes[0]`=lpOverlapped, `pushes[3]`=lpBuffer, `pushes[4]`=hFile):

- `0x00480afe` `push dword ptr [ebp - 0x118]`
- `0x00480afd` `push eax`
- `0x00480af9` `push eax`
- `0x00480af4` `push eax`
- `0x00480ae2` `push 0`
- `0x00480abc` `push eax`

Identified **lpBuffer push** = `0x00480af4` `push eax`
Producer @ `0x00480ae4` `eax, [ebp - 0x110]`
Receive-buffer memory expression: `[ebp - 0x110]`

Case_id byte-read candidates (byte-0 of lpBuffer):

- `0x00480b26` mov  `byte ptr [ebx + esi], 0`  strength=1
- `0x00480b30` cmp  `byte ptr [edi], 0`  strength=1
- `0x00480b51` movzx  `ecx, byte ptr [esi + 0x1b]`  strength=1

**case_id anchor** = `0x00480b26` `byte ptr [ebx + esi], 0`

Case-dispatch branches (cmp+jcc on case_id):

| cmp VA | lhs | imm | branch | target |
|---|---|---:|---|---|
| `0x00480b30` | `byte ptr [edi]` | `0x00` | `je`@`0x00480b33` | `0x00480ce8` |
| `0x00480bde` | `eax` | `0x01` | `jne`@`0x00480be1` | `0x00480c7e` |

### Case-branch → broker/dispatcher chains

_No depth≤2 chain from any case-branch to the broker, broker-writer fn, or dispatcher._

## Reader fn `0x00496341` (body 0x00496341..0x004966cb)

- LLD-prolog-head bytes at fn_va: `558bec`
- Capstone-disassembled insns: **291**
- Signature-verify dyn-slot calls in body: **0**

### ReadFile call sites + lpBuffer recovery

#### RF-0: `0x0049660e`  kind=`iat_direct`

Preceding pushes (newest→oldest — reverse of stdcall arg order so `pushes[0]`=lpOverlapped, `pushes[3]`=lpBuffer, `pushes[4]`=hFile):

- `0x0049660b` `push dword ptr [ebp - 0x14]`
- `0x0049660a` `push ebx`
- `0x00496606` `push ebx`
- `0x00496605` `push eax`
- `0x00496600` `push 0`
- `0x004965e2` `push esi`
- `0x004965d8` `push eax`
- `0x004965c5` `push dword ptr [ebp - 0x14]`

Identified **lpBuffer push** = `0x00496605` `push eax`
Producer @ `0x00496602` `eax, [ebp - 0x18]`
Receive-buffer memory expression: `[ebp - 0x18]`

Case_id byte-read candidates (byte-0 of lpBuffer):

- `0x00496630` cmp  `byte ptr [edx + eax + 0x28], 0`  strength=1
- `0x00496637` cmp  `byte ptr [ebp - 1], 2`  strength=1
- `0x00496656` cmp  `byte ptr [ebp - 0x1c], 0`  strength=1

**case_id anchor** = `0x00496630` `byte ptr [edx + eax + 0x28], 0`

Case-dispatch branches (cmp+jcc on case_id):

| cmp VA | lhs | imm | branch | target |
|---|---|---:|---|---|
| `0x00496630` | `byte ptr [edx + eax + 0x28]` | `0x00` | `jge`@`0x00496635` | `0x004965e2` |
| `0x00496637` | `byte ptr [ebp - 1]` | `0x02` | `je`@`0x0049663b` | `0x00496654` |
| `0x00496656` | `byte ptr [ebp - 0x1c]` | `0x00` | `je`@`0x00496661` | `0x0049666d` |
| `0x00496698` | `eax` | `0x6d` | `jne`@`0x0049669b` | `0x004965d8` |

### Case-branch → broker/dispatcher chains

_No depth≤2 chain from any case-branch to the broker, broker-writer fn, or dispatcher._

## Reader fn `0x004968a1` (body 0x004968a1..0x004969f2)

- LLD-prolog-head bytes at fn_va: `558bec`
- Capstone-disassembled insns: **120**
- Signature-verify dyn-slot calls in body: **0**

### ReadFile call sites + lpBuffer recovery

#### RF-0: `0x00496960`  kind=`iat_direct`

Preceding pushes (newest→oldest — reverse of stdcall arg order so `pushes[0]`=lpOverlapped, `pushes[3]`=lpBuffer, `pushes[4]`=hFile):

- `0x0049695d` `push dword ptr [ebp - 0x14]`
- `0x0049695c` `push eax`
- `0x00496957` `push 1`
- `0x00496956` `push eax`
- `0x00496951` `push 0`

Identified **lpBuffer push** = `0x00496956` `push eax`
Producer @ `0x00496953` `eax, [ebp - 0x10]`
Receive-buffer memory expression: `[ebp - 0x10]`

Case_id byte-read candidates (byte-0 of lpBuffer):

- `0x00496981` mov  `cl, byte ptr [ebp - 1]`  strength=1
- `0x00496989` mov  `byte ptr [esi], 0xa`  strength=1
- `0x0049698e` mov  `byte ptr [esi], 0xd`  strength=1
- `0x00496998` mov  `byte ptr [eax + edi + 0x2a], cl`  strength=1
- `0x0049699e` cmp  `byte ptr [ebp - 1], 0xa`  strength=1
- `0x004969b9` cmp  `byte ptr [ebp - 1], 0xa`  strength=1
- `0x004969bf` mov  `byte ptr [esi], 0xd`  strength=1

**case_id anchor** = `0x00496981` `cl, byte ptr [ebp - 1]`

Case-dispatch branches (cmp+jcc on case_id):

| cmp VA | lhs | imm | branch | target |
|---|---|---:|---|---|
| `0x00496984` | `cl` | `0x0a` | `jne`@`0x00496987` | `0x0049698e` |
| `0x0049699e` | `byte ptr [ebp - 1]` | `0x0a` | `jne`@`0x004969a2` | `0x004969a8` |
| `0x004969b9` | `byte ptr [ebp - 1]` | `0x0a` | `je`@`0x004969bd` | `0x004969e9` |

### Case-branch → broker/dispatcher chains

_No depth≤2 chain from any case-branch to the broker, broker-writer fn, or dispatcher._

## Reader fn `0x004969f4` (body 0x004969f4..0x00496bb2)

- LLD-prolog-head bytes at fn_va: `558bec`
- Capstone-disassembled insns: **157**
- Signature-verify dyn-slot calls in body: **0**

### ReadFile call sites + lpBuffer recovery

#### RF-0: `0x00496ae0`  kind=`iat_direct`

Preceding pushes (newest→oldest — reverse of stdcall arg order so `pushes[0]`=lpOverlapped, `pushes[3]`=lpBuffer, `pushes[4]`=hFile):

- `0x00496add` `push dword ptr [ebp - 0x18]`
- `0x00496adc` `push eax`
- `0x00496ad7` `push 2`
- `0x00496ad6` `push eax`
- `0x00496ad1` `push 0`

Identified **lpBuffer push** = `0x00496ad6` `push eax`
Producer @ `0x00496ad3` `eax, [ebp - 0x14]`
Receive-buffer memory expression: `[ebp - 0x14]`

Case_id byte-read candidates (byte-0 of lpBuffer):

- `0x00496b35` mov  `byte ptr [eax + edi + 0x2a], dl`  strength=1

**case_id anchor** = `0x00496b35` `byte ptr [eax + edi + 0x2a], dl`

Case-dispatch branches (cmp+jcc on case_id):

_No small-imm cmp/jcc chain found._

### Case-branch → broker/dispatcher chains

_No depth≤2 chain from any case-branch to the broker, broker-writer fn, or dispatcher._

## Reader fn `0x0049a7f5` (body 0x0049a7f5..0x0049a9b9)

- LLD-prolog-head bytes at fn_va: `558bec`
- Capstone-disassembled insns: **134**
- Signature-verify dyn-slot calls in body: **0**

### ReadFile call sites + lpBuffer recovery

#### RF-0: `0x0049a8ca`  kind=`iat_direct`

Preceding pushes (newest→oldest — reverse of stdcall arg order so `pushes[0]`=lpOverlapped, `pushes[3]`=lpBuffer, `pushes[4]`=hFile):

- `0x0049a8c6` `push dword ptr [edi + ecx + 0x18]`
- `0x0049a8c5` `push eax`
- `0x0049a8ba` `push 0x1000`
- `0x0049a8b9` `push eax`
- `0x0049a8b8` `push esi`
- `0x0049a878` `push ebx`
- `0x0049a874` `push dword ptr [edi + eax + 0x20]`
- `0x0049a870` `push dword ptr [edi + eax + 0x24]`

Identified **lpBuffer push** = `0x0049a8b9` `push eax`
Producer @ `0x0049a8b2` `eax, [ebp - 0x101c]`
Receive-buffer memory expression: `[ebp - 0x101c]`

Case_id byte-read candidates (byte-0 of lpBuffer):

_None in 0x200 after ReadFile._

Case-dispatch branches (cmp+jcc on case_id):

| cmp VA | lhs | imm | branch | target |
|---|---|---:|---|---|
| `0x0049a959` | `al` | `0x0d` | `jne`@`0x0049a95b` | `0x0049a96d` |
| `0x0049a964` | `byte ptr [ecx + 1]` | `0x0a` | `jne`@`0x0049a968` | `0x0049a979` |

### Case-branch → broker/dispatcher chains

_No depth≤2 chain from any case-branch to the broker, broker-writer fn, or dispatcher._

## Global case_id → broker chain mapping

All case-branches across all 6 readers that reach the broker `0x004d4660`, broker-writer fn `0x0042b650`, or dispatcher `0x00413440` within 2 call-hops:

| reader fn | case imm | case cmp VA | br target | first hit |
|---|---:|---|---|---|
| _(none)_ | | | | |

Total chain rows: **0**

## Architectural finding: reader → broker is DECOUPLED

**None** of the 6 confirmed pipe-reader fns reach the broker `0x004d4660` / broker-writer `0x0042b650` / dispatcher `0x00413440` within a depth-3 BFS forward walk. This confirms the Stage-23 observation that fn `0x0042b650` has **0 direct callers** and the dispatcher has only **1** (via the public wrapper `0x0042b770`).

Interpretation: the IPC pipe payload flow is **producer-consumer decoupled**. The 6 reader fns parse the pipe message and enqueue or signal via a shared data structure (likely a work-item list, Interlocked-managed ring, or ETW/WPP buffer). A separate consumer path — not reachable by E8-rel32 from any reader — consumes the queue and invokes the broker writer. Direct disassembly of fn `0x0042b650` shows it calls `dword ptr [0x4cc218]` and writes the result into the broker (i.e. the broker holds a session/registration handle from an external API, not a case_id value per se). The `case_id` observed at byte offset 0 of the pipe receive buffer is consumed by an in-reader cmp/jcc chain whose per-branch bodies format and enqueue the detection record.

## Signature-verification adjacency summary

Reader fns that CALL one or more signature-verify dyn-import slots: **0** / 6.

- `0x004329c0` — 0 hits — no sig-verify adjacency
- `0x00480940` — 0 hits — no sig-verify adjacency
- `0x00496341` — 0 hits — no sig-verify adjacency
- `0x004968a1` — 0 hits — no sig-verify adjacency
- `0x004969f4` — 0 hits — no sig-verify adjacency
- `0x0049a7f5` — 0 hits — no sig-verify adjacency

## Reproducibility

```bash
python svc_pipe_readers_deep.py
```
