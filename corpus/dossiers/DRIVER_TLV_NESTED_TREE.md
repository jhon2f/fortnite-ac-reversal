# Driver TLV COMPOSITE_NESTED Recursion Trace (Stage 50)

PE: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
Image base: `0x140000000`
Master dispatcher (framer): `0x1400055d0`
COMPOSITE_NESTED helper:    `0x140006e10`
Serializer count: 13
Nested-call sites (Stage 46): 2

## 1. Call-pattern reality check

Task spec hypothesis for each outer serializer with a COMPOSITE_NESTED field:

```
    <setup nested buffer>
    mov    edx, <inner_class_id>     ; nested class_id
    call   0x1400055D0               ; master framer
    ...append nested result as value field via 0x140006E10
```

Observed implementation: the outer serializer does **not** invoke the master framer with an inner class_id. The COMPOSITE_NESTED helper `0x140006e10` consumes an *already-formed* nested TLV buffer handed to it in `rcx`.  The outer serializer's own dispatch call writes only the outer class_id into the parent frame header.  The inner class_id therefore lives in the nested buffer that the caller supplies via the outer serializer's 3rd parameter (`r8`).

Evidence - the COMPOSITE_NESTED helper body (`0x140006E10`) reads the nested buffer's first u16 as the field tag, then memcpy's the balance:

```
0x140006E84  movzx  ecx, word ptr [r14]   ; first 2 bytes = u16 BE tag
0x140006E88  lea    r9,  [rsp + 0x20]
0x140006E8D  mov    rdx, rdi               ; buffer cap
0x140006E90  mov    r8,  rbx               ; output cursor
0x140006E93  call   0x1400053F0            ; emit tag via WORD_BE helper
0x140006E9E  add    r14, 2                 ; skip tag -> body of nested TLV
0x140006EA2  lea    r9,  [rsp + 0x20]
0x140006EA7  mov    rcx, r14               ; nested TLV body ptr
0x140006EAA  mov    rdx, rdi
0x140006EAD  mov    r8,  rbx
0x140006EB0  call   0x1400030D0            ; memcpy nested body
```

## 2. Per-serializer nested-call traces

### outer class_id = `0x153`

- serializer entry: `0x140004830`
- COMPOSITE_NESTED call site: `0x1400048b6` -> `0x140006e10`
- buffer source at call: `rcx <- r12`
- r12 aliased to param-3 at `0x14000485c` (`mov r12, r8`)
- r8 (param 3) consumed at `0x14000485c` (`mov r12, r8`)

Preceding setup (last 0x80 bytes before the composite call):

```
0x140004836: push rsi
0x140004837: push rdi
0x140004838: push rbp
0x140004839: push rbx
0x14000483a: sub rsp, 0x20
0x14000483e: mov eax, 0x80005
0x140004843: test rcx, rcx
0x140004846: je 0x1400048d7
0x14000484c: mov rdi, qword ptr [rsp + 0x88]
0x140004854: test rdi, rdi
0x140004857: je 0x1400048d7
0x140004859: mov r15, r9
0x14000485c: mov r12, r8
0x14000485f: mov ebp, edx
0x140004861: mov rsi, rcx
0x140004864: mov r14, qword ptr [rsp + 0x80]
0x14000486c: mov rcx, rdi
0x14000486f: call 0x1400058e0
0x140004874: test eax, eax
0x140004876: jne 0x1400048d7
0x140004878: mov rcx, rsi
0x14000487b: mov edx, 0x153
0x140004880: call 0x1400055d0
0x140004885: test eax, eax
0x140004887: jne 0x1400048d7
0x140004889: lea rbx, [rsi + 0x48]
0x14000488d: mov r8d, dword ptr [rsi + 0x10]
0x140004891: mov rdx, qword ptr [rsi + 8]
0x140004895: mov ecx, ebp
0x140004897: mov r9, rbx
0x14000489a: call 0x1400054a0
0x14000489f: test eax, eax
0x1400048a1: jne 0x1400048d7
0x1400048a3: test r12, r12
0x1400048a6: je 0x1400048bd
0x1400048a8: mov r8d, dword ptr [rsi + 0x10]
0x1400048ac: mov rdx, qword ptr [rsi + 8]
0x1400048b0: mov rcx, r12
0x1400048b3: mov r9, rbx
0x1400048b6: call 0x140006e10
```

- preceding `mov edx, imm32` ahead of the composite call: `edx = 0x153` @ `0x14000487b` (this is the OUTER class_id, formatted into the outer header by the dispatch call earlier in the body; it is **not** the inner class_id)

### outer class_id = `0x131`

- serializer entry: `0x140004300`
- COMPOSITE_NESTED call site: `0x140004383` -> `0x140006e10`
- buffer source at call: `rcx <- r12`
- r12 aliased to param-3 at `0x140004330` (`mov r12, r8`)
- r8 (param 3) consumed at `0x140004330` (`mov r12, r8`)

Preceding setup (last 0x80 bytes before the composite call):

```
0x140004303: push rsi
0x140004304: push r12
0x140004306: push rsi
0x140004307: push rdi
0x140004308: push rbp
0x140004309: push rbx
0x14000430a: sub rsp, 0x20
0x14000430e: mov eax, 0x80005
0x140004313: test rcx, rcx
0x140004316: je 0x140004427
0x14000431c: mov rdi, qword ptr [rsp + 0x88]
0x140004324: test rdi, rdi
0x140004327: je 0x140004427
0x14000432d: mov r15, r9
0x140004330: mov r12, r8
0x140004333: mov ebp, edx
0x140004335: mov rsi, rcx
0x140004338: mov r14, qword ptr [rsp + 0x80]
0x140004340: mov edx, 0x131
0x140004345: call 0x1400055d0
0x14000434a: test eax, eax
0x14000434c: jne 0x140004427
0x140004352: lea rbx, [rsi + 0x48]
0x140004356: mov r8d, dword ptr [rsi + 0x10]
0x14000435a: mov rdx, qword ptr [rsi + 8]
0x14000435e: mov ecx, ebp
0x140004360: mov r9, rbx
0x140004363: call 0x1400054a0
0x140004368: test eax, eax
0x14000436a: jne 0x140004427
0x140004370: test r12, r12
0x140004373: je 0x140004392
0x140004375: mov r8d, dword ptr [rsi + 0x10]
0x140004379: mov rdx, qword ptr [rsi + 8]
0x14000437d: mov rcx, r12
0x140004380: mov r9, rbx
0x140004383: call 0x140006e10
```

- preceding `mov edx, imm32` ahead of the composite call: `edx = 0x131` @ `0x140004340` (this is the OUTER class_id, formatted into the outer header by the dispatch call earlier in the body; it is **not** the inner class_id)

## 3. Dispatcher call-site universe (`call 0x1400055D0`)

Total direct dispatch call sites across all executable sections: **13** (one per serializer).

| call_va | preceding edx set | class_id |
|---|---|---:|
| `0x1400010c4` | `0x1400010bf` | `0x17a` |
| `0x140001f2a` | `0x140001f25` | `0x147` |
| `0x1400020d7` | `0x1400020d2` | `0x158` |
| `0x140004295` | `0x140004290` | `0x165` |
| `0x140004345` | `0x140004340` | `0x131` |
| `0x140004651` | `0x14000464c` | `0x173` |
| `0x140004744` | `0x14000473f` | `0x120` |
| `0x140004880` | `0x14000487b` | `0x153` |
| `0x140004b1f` | `0x140004b1a` | `0x157` |
| `0x140004cc7` | `0x140004cc2` | `0x169` |
| `0x140004d9e` | `0x140004d99` | `0x14e` |
| `0x140004f43` | `0x140004f3e` | `0x176` |
| `0x14000518d` | `0x140005188` | `0x151` |

Distinct class_ids emitted statically through the dispatcher: **13**:

`0x120, 0x131, 0x147, 0x14e, 0x151, 0x153, 0x157, 0x158, 0x165, 0x169, 0x173, 0x176, 0x17a`

## 4. COMPOSITE_NESTED helper call-site universe (`call 0x140006E10`)

Total direct COMPOSITE_NESTED callers across the image: **2** (confirms Stage 46's 2-field count).

- `0x140004383`  (0x131 serializer)
- `0x1400048b6`  (0x153 serializer)

## 5. Outer-serializer caller back-refs

### 0x153 (serializer `0x140004830`)
- direct E8 callers: **1**
  - `0x140004a96`

### 0x131 (serializer `0x140004300`)
- direct E8 callers: **1**
  - `0x140004598`

Both outer serializers are reached through a thin wrapper (0x140004A60 feeds 0x153, 0x140004550 feeds 0x131).  Each wrapper simply shuffles its own 4th parameter (`r9`) into the outer serializer's 3rd parameter (`r8`).  Those wrappers have no direct E8 call-site (they are reached via indirect dispatch / function-pointer tables), so the inner class_id cannot be pinned to an imm32 by static disassembly of the outer serializer alone.  The inner buffer is runtime-supplied.

## 6. Nesting tree

Static inner-class resolution: **runtime-bound** (no literal imm inside the outer body).  The inner class_id is drawn from the universe of the 13 serializer-emitted classes (every TLV message the driver can build).  The candidate inner set per outer field is therefore:

```
outer 0x153 --COMPOSITE--> inner ∈ { 0x120, 0x131, 0x147, 0x14e, 0x151, 0x153, 0x157, 0x158, 0x165, 0x169, 0x173, 0x176, 0x17a }
outer 0x131 --COMPOSITE--> inner ∈ { 0x120, 0x131, 0x147, 0x14e, 0x151, 0x153, 0x157, 0x158, 0x165, 0x169, 0x173, 0x176, 0x17a }
```

Indented tree (outer-first; each inner node is a candidate serializer class):

```
message
├── outer 0x153
│   └── COMPOSITE_NESTED field
│       ├── inner 0x120
│       ├── inner 0x131
│       ├── inner 0x147
│       ├── inner 0x14e
│       ├── inner 0x151
│       ├── inner 0x153  (self-reference / theoretically cyclic)
│       ├── inner 0x157
│       ├── inner 0x158
│       ├── inner 0x165
│       ├── inner 0x169
│       ├── inner 0x173
│       ├── inner 0x176
│       ├── inner 0x17a
│
├── outer 0x131
│   └── COMPOSITE_NESTED field
│       ├── inner 0x120
│       ├── inner 0x131  (self-reference / theoretically cyclic)
│       ├── inner 0x147
│       ├── inner 0x14e
│       ├── inner 0x151
│       ├── inner 0x153
│       ├── inner 0x157
│       ├── inner 0x158
│       ├── inner 0x165
│       ├── inner 0x169
│       ├── inner 0x173
│       ├── inner 0x176
│       ├── inner 0x17a
│
```

Maximum **static** nesting depth observed: **2** (outer TLV frame containing one inner TLV message).  No inner serializer body contains a second dispatch call, so the static chain terminates at depth 2.  Runtime depth can in principle exceed 2 if a caller builds a nested buffer whose own contents were produced by another serializer that itself had COMPOSITE content - but the binary only has 2 such outer sites (0x153 and 0x131), so cycles / depth escalation require a chain through one of these two classes.

## 7. Circular-reference check

A circular nesting would require the inner buffer handed to the outer serializer to itself be the outer class_id's TLV message (i.e., 0x153 contains 0x153, or 0x131 contains 0x131).  Static disassembly cannot pin the inner class_id, but:

- Outer classes with COMPOSITE fields: **2** (0x153, 0x131)
- Outer classes that appear in their own candidate inner set: **2** (reflexive, since all serializer classes are in the universe)

Verdict: no evidence of forced circularity.  The two outer classes 0x153 and 0x131 can *in principle* be used as inner classes of each other (or themselves) at runtime, but no static edge in the disassembly forces this.

## 8. Summary counts

- nested_call_sites:        **2**
- dispatch_call_sites:      **13**
- dispatch_classes_seen:    **13**
- inner_class_id_candidates:**13** (set equals the 13 serializer class_ids)
- nesting_depth_max:        **2**
- recursive_refs:           **0** (no static evidence of forced self-reference)
