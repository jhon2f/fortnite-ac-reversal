# EAC Wine-Detection Flow (svc = EasyAntiCheat_EOS.exe)

_Generated: 2026-11-24 23:27:53_

## 1. Target / loader facts

- File: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`
- Machine: `0x14c` (I386)
- ImageBase: `0x400000`

Sections:

- `.text` VA=0x401000..0x4b0000 exec=True
- `.rdata` VA=0x4b0000..0x4d1200 exec=False
- `.data` VA=0x4d2000..0x4d3c00 exec=False
- `.fptable` VA=0x4d6000..0x4d6200 exec=False
- `.tls` VA=0x4d7000..0x4d7200 exec=False
- `.rsrc` VA=0x4d8000..0x4fa200 exec=False
- `.reloc` VA=0x4fb000..0x502200 exec=False

## 2. Probe string

- `"wine_get_version\0"` at VA `0x4c0ea4` in `.rdata`
- `"ntdll\0"` at VA `0x4c11e8` (companion for GetModuleHandleA)

## 3. Literal references in code

Scanned `.text` for the little-endian u32 `0x4c0ea4` (if found). 
Raw hits: **1**

- literal at VA `0x463a78`  prev-byte classifies as `push imm32`  (instruction starts at `0x463a77`)

## 4. Full probe-site carve

### Site #1  - stub at VA `0x463a77`

Containing function contains the push of `wine_get_version` literal `0x463a78`.

Raw bytes (64 B):

```
  0x00463a77:  68 a4 0e 4c 00 68 e8 11 4c 00 ff 15 18 c0 4c 00
  0x00463a87:  50 ff 15 28 c0 4c 00 85 c0 75 18 6a 03 6a 02 6a
  0x00463a97:  03 6a 06 e8 81 6a fe ff 83 c4 10 84 c0 74 04 b1
  0x00463aa7:  01 eb 02 32 c9 8b 83 68 04 00 00 88 48 46 83 bf
```

Linear decode:

```
  0x00463a77   push 0x4c0ea4   ; -> &"wine_get_version"
  0x00463a7c   push 0x4c11e8   ; -> &"ntdll"
  0x00463a81   call [0x4cc018]  ; KERNEL32.dll!GetModuleHandleA
  0x00463a87   push eax   ; hModule
  0x00463a88   call [0x4cc028]  ; KERNEL32.dll!GetProcAddress
  0x00463a8e   test eax, eax
  0x00463a90   jne 0x463aaa
  0x00463a92   push 0x03
  0x00463a94   push 0x02
  0x00463a96   push 0x03
  0x00463a98   push 0x06
  0x00463a9a   call 0x44a520   ; gate check (pushed args [6, 3, 2, 3])
  0x00463a9f   add esp, 0x10
  0x00463aa2   test al, al
  0x00463aa4   jcc(0x74) 0x463aaa
  0x00463aa6   mov r8(0x1), 0x01
  0x00463aa8   jmp 0x463aac
  0x00463aaa   xor r8, r8 (modrm 0xc9)
  0x00463aac   mov eax, [ebx+0x468]
  0x00463ab2   mov [eax+0x46], cl   ; <== wine-gated flag store
```

- `test eax,eax` then `jne 0x463aaa` -> if GetProcAddress returns non-zero (Wine present), control jumps to `0x463aaa` which bypasses the gate-evaluation block and lands on the `xor cl,cl` / wine-flag=0 store.
- Non-Wine path evaluates gate: `call 0x44a520` with args `[6, 3, 2, 3]`.  If the call returns truthy -> `cl=1`; else `cl=0`.
- Flag store: `0x463ab2  mov [eax+0x46], cl   ; <== wine-gated flag store`

## 5. Wine-flag storage and semantics

The Wine-detection outcome is persisted on a **struct field**, 
not a .data global.  Immediately before the flag write, the 
stub does:

```
  mov eax, [ebx+0x468]     ; ebx = per-instance context, 0x468 -> sub-object
  mov [eax+0x46], cl       ; byte flag on the sub-object
```

Both Wine-path and non-Wine-path converge on this single write:

- Wine detected  (GetProcAddress != 0): skip gate -> `xor cl,cl` -> store 0
- Native Windows (GetProcAddress == 0): evaluate the gate call with args `[6, 3, 2, 3]`.  If the gate returns non-zero, store 1; otherwise store 0.

So the flag is effectively **"detection feature X is enabled AND we are not under Wine"**.  Running under Wine silently 
disables feature X without aborting, logging or crashing the 
process; EAC simply ships with that detection bypassed on Wine.

## 6. Readers of the Wine-gated flag

Because the flag lives at `[obj+0x46]` on a dynamically-allocated 
sub-object (not a .data global), readers cannot be enumerated by 
literal-VA xrefs.  Candidate readers must be found by matching the 
full memory expression `cmp byte [X+0x46], 0` where `X` originates 
from `[ebx+0x468]` (same struct type as the writer).  That is a 
type-recovery problem outside the scope of this stage; the writer 
is reported here as a single, consolidated gate.

## 7. Cross-binary Wine / Proton string scan

| binary | needle | ASCII | UTF-16 |
|---|---|---:|---:|
| svc | `wine_get_version` | 1 | 0 |

Notes:

- `wine_get_version` appears in exactly **1** binary (`svc`) as a 
  single probe literal.  The driver / bdll / adll do NOT carry the 
  Wine-API name; Wine detection is a service-side concern.
- The in-process eossdk and launcher DLLs on the Fortnite side do 
  reference `WINE`, `WINEHOMEDIR`, `WINE_HOST_HOME`, and lowercase 
  `wine` strings (see `LINUX_WINE_STRINGS.md`), consistent with 
  EOS/Fortnite doing their own Wine-aware platform probing before 
  handing off to EAC.

## 8. Summary counts

- wine_probe_sites        : **1**
- wine_flag_writers       : **1**
- wine_flag_readers       : **0**  (struct-member; enumerable only with type recovery)
- gated_actions           : **1**  (a single detection-feature enable gate)
- cross_binary_wine_refs  : **1**
