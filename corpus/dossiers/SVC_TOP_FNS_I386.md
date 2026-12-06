# svc.exe (I386 32-bit) — top 5 uncovered functions, deep disasm

---

## `0x48e551` (7248B)

```asm
0x48e551  81ecf80c0000    sub esp, 0xcf8
0x48e557  a140234d00      mov eax, dword ptr [0x4d2340]
0x48e55c  33c5            xor eax, ebp
0x48e55e  8945fc          mov dword ptr [ebp - 4], eax
0x48e561  8b4d0c          mov ecx, dword ptr [ebp + 0xc]
0x48e564  53              push ebx
0x48e565  56              push esi
0x48e566  8b7508          mov esi, dword ptr [ebp + 8]
0x48e569  80790400        cmp byte ptr [ecx + 4], 0
0x48e56d  57              push edi
0x48e56e  6a19            push 0x19
0x48e570  58              pop eax
0x48e571  6a36            push 0x36
0x48e573  5a              pop edx
0x48e574  0f45c2          cmovne eax, edx
0x48e577  898da8f6ffff    mov dword ptr [ebp - 0x958], ecx
0x48e57d  8b16            mov edx, dword ptr [esi]
0x48e57f  8d7e08          lea edi, [esi + 8]
0x48e582  8b4e04          mov ecx, dword ptr [esi + 4]
0x48e585  8985acf6ffff    mov dword ptr [ebp - 0x954], eax
0x48e58b  33c0            xor eax, eax
0x48e58d  85d2            test edx, edx
0x48e58f  89b5b0f6ffff    mov dword ptr [ebp - 0x950], esi
0x48e595  0f48d0          cmovs edx, eax
0x48e598  3bd1            cmp edx, ecx
0x48e59a  8bc2            mov eax, edx
0x48e59c  0f43c1          cmovae eax, ecx
0x48e59f  33db            xor ebx, ebx
0x48e5a1  2bd0            sub edx, eax
0x48e5a3  899de4f6ffff    mov dword ptr [ebp - 0x91c], ebx
0x48e5a9  03f8            add edi, eax
0x48e5ab  8995c0f6ffff    mov dword ptr [ebp - 0x940], edx
0x48e5b1  8d4608          lea eax, [esi + 8]
0x48e5b4  89bdd4f6ffff    mov dword ptr [ebp - 0x92c], edi
0x48e5ba  03c1            add eax, ecx
0x48e5bc  83c608          add esi, 8
0x48e5bf  33c9            xor ecx, ecx
0x48e5c1  8985ccf6ffff    mov dword ptr [ebp - 0x934], eax
0x48e5c7  2bc7            sub eax, edi
0x48e5c9  898de8f6ffff    mov dword ptr [ebp - 0x918], ecx
0x48e5cf  33d2            xor edx, edx
0x48e5d1  8985b8f6ffff    mov dword ptr [ebp - 0x948], eax
0x48e5d7  898d2cfeffff    mov dword ptr [ebp - 0x1d4], ecx
0x48e5dd  89b5e0f6ffff    mov dword ptr [ebp - 0x920], esi
0x48e5e3  3bf7            cmp esi, edi
0x48e5e5  0f84dc060000    je 0x48ecc7
0x48e5eb  83fa09          cmp edx, 9
0x48e5ee  0f850a010000    jne 0x48e6fe
0x48e5f4  85c9            test ecx, ecx
0x48e5f6  0f848c000000    je 0x48e688
0x48e5fc  33f6            xor esi, esi
0x48e5fe  bb00ca9a3b      mov ebx, 0x3b9aca00
0x48e603  33ff            xor edi, edi
0x48e605  8b84bd30feffff  mov eax, dword ptr [ebp + edi*4 - 0x1d0]
0x48e60c  f7e3            mul ebx
0x48e60e  03c6            add eax, esi
0x48e610  8984bd30feffff  mov dword ptr [ebp + edi*4 - 0x1d0], eax
0x48e617  83d200          adc edx, 0
0x48e61a  47              inc edi
0x48e61b  8bf2            mov esi, edx
0x48e61d  3bf9            cmp edi, ecx
0x48e61f  75e4            jne 0x48e605
0x48e621  8b9de4f6ffff    mov ebx, dword ptr [ebp - 0x91c]
0x48e627  85f6            test esi, esi
0x48e629  744b            je 0x48e676
0x48e62b  8b852cfeffff    mov eax, dword ptr [ebp - 0x1d4]
0x48e631  83f873          cmp eax, 0x73
0x48e634  7316            jae 0x48e64c
0x48e636  89b48530feffff  mov dword ptr [ebp + eax*4 - 0x1d0], esi
0x48e63d  8b8d2cfeffff    mov ecx, dword ptr [ebp - 0x1d4]
0x48e643  41              inc ecx
0x48e644  898d2cfeffff    mov dword ptr [ebp - 0x1d4], ecx
0x48e64a  eb30            jmp 0x48e67c
0x48e64c  33c0            xor eax, eax
0x48e64e  50              push eax
0x48e64f  8985ecf6ffff    mov dword ptr [ebp - 0x914], eax
0x48e655  89852cfeffff    mov dword ptr [ebp - 0x1d4], eax
0x48e65b  8d85f0f6ffff    lea eax, [ebp - 0x910]
0x48e661  50              push eax
0x48e662  8d8530feffff    lea eax, [ebp - 0x1d0]
```

---

## `0x4ae6e1` (5897B)

```asm
0x4ae6e1  55              push ebp
0x4ae6e2  8bec            mov ebp, esp
0x4ae6e4  51              push ecx
0x4ae6e5  833d644f4d0001  cmp dword ptr [0x4d4f64], 1
0x4ae6ec  8b4d08          mov ecx, dword ptr [ebp + 8]
0x4ae6ef  7c5c            jl 0x4ae74d
0x4ae6f1  81f9b40200c0    cmp ecx, 0xc00002b4
0x4ae6f7  7408            je 0x4ae701
0x4ae6f9  81f9b50200c0    cmp ecx, 0xc00002b5
0x4ae6ff  754c            jne 0x4ae74d
0x4ae701  0fae5dfc        stmxcsr dword ptr [ebp - 4]
0x4ae705  8b45fc          mov eax, dword ptr [ebp - 4]
0x4ae708  83f03f          xor eax, 0x3f
0x4ae70b  a881            test al, 0x81
0x4ae70d  7442            je 0x4ae751
0x4ae70f  a904020000      test eax, 0x204
0x4ae714  7507            jne 0x4ae71d
0x4ae716  b88e0000c0      mov eax, 0xc000008e
0x4ae71b  c9              leave 
0x4ae71c  c3              ret 
0x4ae71d  a902010000      test eax, 0x102
0x4ae722  742d            je 0x4ae751
0x4ae724  a908040000      test eax, 0x408
0x4ae729  7507            jne 0x4ae732
0x4ae72b  b8910000c0      mov eax, 0xc0000091
0x4ae730  c9              leave 
0x4ae731  c3              ret 
0x4ae732  a910080000      test eax, 0x810
0x4ae737  7507            jne 0x4ae740
0x4ae739  b8930000c0      mov eax, 0xc0000093
0x4ae73e  c9              leave 
0x4ae73f  c3              ret 
0x4ae740  a920100000      test eax, 0x1020
0x4ae745  b88f0000c0      mov eax, 0xc000008f
0x4ae74a  0f44c8          cmove ecx, eax
0x4ae74d  8bc1            mov eax, ecx
0x4ae74f  c9              leave 
0x4ae750  c3              ret 
0x4ae751  b8900000c0      mov eax, 0xc0000090
0x4ae756  c9              leave 
0x4ae757  c3              ret 
0x4ae758  90              nop 
0x4ae759  90              nop 
0x4ae75a  8b542408        mov edx, dword ptr [esp + 8]
0x4ae75e  8d420c          lea eax, [edx + 0xc]
0x4ae761  8b4af4          mov ecx, dword ptr [edx - 0xc]
0x4ae764  33c8            xor ecx, eax
0x4ae766  e806e0f9ff      call 0x44c771
0x4ae76b  b8ccf44c00      mov eax, 0x4cf4cc
0x4ae770  e96b55fdff      jmp 0x483ce0
0x4ae775  8b4df0          mov ecx, dword ptr [ebp - 0x10]
0x4ae778  e9f4e7f9ff      jmp 0x44cf71
0x4ae77d  8b4df0          mov ecx, dword ptr [ebp - 0x10]
0x4ae780  83c118          add ecx, 0x18
0x4ae783  e9cce7f9ff      jmp 0x44cf54
0x4ae788  cc              int3 
0x4ae789  cc              int3 
0x4ae78a  cc              int3 
0x4ae78b  cc              int3 
0x4ae78c  cc              int3 
0x4ae78d  90              nop 
0x4ae78e  90              nop 
0x4ae78f  8b542408        mov edx, dword ptr [esp + 8]
0x4ae793  8d420c          lea eax, [edx + 0xc]
0x4ae796  8b4aec          mov ecx, dword ptr [edx - 0x14]
0x4ae799  33c8            xor ecx, eax
0x4ae79b  e8d1dff9ff      call 0x44c771
0x4ae7a0  b82cf54c00      mov eax, 0x4cf52c
0x4ae7a5  e93655fdff      jmp 0x483ce0
0x4ae7aa  8d4df0          lea ecx, [ebp - 0x10]
0x4ae7ad  e95de4f9ff      jmp 0x44cc0f
0x4ae7b2  cc              int3 
0x4ae7b3  cc              int3 
0x4ae7b4  cc              int3 
0x4ae7b5  cc              int3 
0x4ae7b6  cc              int3 
0x4ae7b7  90              nop 
0x4ae7b8  90              nop 
0x4ae7b9  8b542408        mov edx, dword ptr [esp + 8]
0x4ae7bd  8d420c          lea eax, [edx + 0xc]
```

---

## `0x484356` (5066B)

```asm
0x484356  56              push esi
0x484357  57              push edi
0x484358  83e800          sub eax, 0
0x48435b  0f8426130000    je 0x485687
0x484361  83e801          sub eax, 1
0x484364  0f84f7120000    je 0x485661
0x48436a  83e801          sub eax, 1
0x48436d  0f84be120000    je 0x485631
0x484373  83e801          sub eax, 1
0x484376  0f846f120000    je 0x4855eb
0x48437c  83e801          sub eax, 1
0x48437f  0f84f7110000    je 0x48557c
0x484385  8b550c          mov edx, dword ptr [ebp + 0xc]
0x484388  33db            xor ebx, ebx
0x48438a  8b7508          mov esi, dword ptr [ebp + 8]
0x48438d  83cfff          or edi, 0xffffffff
0x484390  43              inc ebx
0x484391  83f920          cmp ecx, 0x20
0x484394  0f82f0030000    jb 0x48478a
0x48439a  8b06            mov eax, dword ptr [esi]
0x48439c  3b02            cmp eax, dword ptr [edx]
0x48439e  7472            je 0x484412
0x4843a0  0fb6c8          movzx ecx, al
0x4843a3  0fb602          movzx eax, byte ptr [edx]
0x4843a6  2bc8            sub ecx, eax
0x4843a8  7409            je 0x4843b3
0x4843aa  85c9            test ecx, ecx
0x4843ac  8bc7            mov eax, edi
0x4843ae  0f4fc3          cmovg eax, ebx
0x4843b1  8bc8            mov ecx, eax
0x4843b3  85c9            test ecx, ecx
0x4843b5  0f8529120000    jne 0x4855e4
0x4843bb  0fb64e01        movzx ecx, byte ptr [esi + 1]
0x4843bf  0fb64201        movzx eax, byte ptr [edx + 1]
0x4843c3  2bc8            sub ecx, eax
0x4843c5  7409            je 0x4843d0
0x4843c7  85c9            test ecx, ecx
0x4843c9  8bc7            mov eax, edi
0x4843cb  0f4fc3          cmovg eax, ebx
0x4843ce  8bc8            mov ecx, eax
0x4843d0  85c9            test ecx, ecx
0x4843d2  0f850c120000    jne 0x4855e4
0x4843d8  0fb64202        movzx eax, byte ptr [edx + 2]
0x4843dc  0fb64e02        movzx ecx, byte ptr [esi + 2]
0x4843e0  2bc8            sub ecx, eax
0x4843e2  7409            je 0x4843ed
0x4843e4  85c9            test ecx, ecx
0x4843e6  8bc7            mov eax, edi
0x4843e8  0f4fc3          cmovg eax, ebx
0x4843eb  8bc8            mov ecx, eax
0x4843ed  85c9            test ecx, ecx
0x4843ef  0f85ef110000    jne 0x4855e4
0x4843f5  0fb64e03        movzx ecx, byte ptr [esi + 3]
0x4843f9  0fb64203        movzx eax, byte ptr [edx + 3]
0x4843fd  2bc8            sub ecx, eax
0x4843ff  7409            je 0x48440a
0x484401  85c9            test ecx, ecx
0x484403  8bc7            mov eax, edi
0x484405  0f4fc3          cmovg eax, ebx
0x484408  8bc8            mov ecx, eax
0x48440a  85c9            test ecx, ecx
0x48440c  0f85d2110000    jne 0x4855e4
0x484412  8b4604          mov eax, dword ptr [esi + 4]
0x484415  3b4204          cmp eax, dword ptr [edx + 4]
0x484418  7474            je 0x48448e
0x48441a  0fb64204        movzx eax, byte ptr [edx + 4]
0x48441e  0fb64e04        movzx ecx, byte ptr [esi + 4]
0x484422  2bc8            sub ecx, eax
0x484424  7409            je 0x48442f
0x484426  85c9            test ecx, ecx
0x484428  8bc7            mov eax, edi
0x48442a  0f4fc3          cmovg eax, ebx
0x48442d  8bc8            mov ecx, eax
0x48442f  85c9            test ecx, ecx
0x484431  0f85ad110000    jne 0x4855e4
0x484437  0fb64205        movzx eax, byte ptr [edx + 5]
0x48443b  0fb64e05        movzx ecx, byte ptr [esi + 5]
0x48443f  2bc8            sub ecx, eax
0x484441  7409            je 0x48444c
0x484443  85c9            test ecx, ecx
```

---

## `0x4aa768` (3656B)

```asm
0x4aa768  0000            add byte ptr [eax], al
0x4aa76a  0085ff0f84f6    add byte ptr [ebp - 0x97bf001], al
0x4aa770  0000            add byte ptr [eax], al
0x4aa772  0033            add byte ptr [ebx], dh
0x4aa774  c9              leave 
0x4aa775  8b840d90faffff  mov eax, dword ptr [ebp + ecx - 0x570]
0x4aa77c  3b840d30feffff  cmp eax, dword ptr [ebp + ecx - 0x1d0]
0x4aa783  0f85dd000000    jne 0x4aa866
0x4aa789  83c104          add ecx, 4
0x4aa78c  83f908          cmp ecx, 8
0x4aa78f  75e4            jne 0x4aa775
0x4aa791  33c9            xor ecx, ecx
0x4aa793  0fbdc7          bsr eax, edi
0x4aa796  898d94f8ffff    mov dword ptr [ebp - 0x76c], ecx
0x4aa79c  7403            je 0x4aa7a1
0x4aa79e  40              inc eax
0x4aa79f  eb02            jmp 0x4aa7a3
0x4aa7a1  8bc1            mov eax, ecx
0x4aa7a3  2bf0            sub esi, eax
0x4aa7a5  83fe02          cmp esi, 2
0x4aa7a8  1bf6            sbb esi, esi
0x4aa7aa  f7de            neg esi
0x4aa7ac  03f2            add esi, edx
0x4aa7ae  83fe73          cmp esi, 0x73
0x4aa7b1  762a            jbe 0x4aa7dd
0x4aa7b3  51              push ecx
0x4aa7b4  8d8590faffff    lea eax, [ebp - 0x570]
0x4aa7ba  898d8cfaffff    mov dword ptr [ebp - 0x574], ecx
0x4aa7c0  50              push eax
0x4aa7c1  8d8530feffff    lea eax, [ebp - 0x1d0]
0x4aa7c7  898d2cfeffff    mov dword ptr [ebp - 0x1d4], ecx
0x4aa7cd  68cc010000      push 0x1cc
0x4aa7d2  50              push eax
0x4aa7d3  e83031feff      call 0x48d908
0x4aa7d8  83c410          add esp, 0x10
0x4aa7db  eb4f            jmp 0x4aa82c
0x4aa7dd  8d4eff          lea ecx, [esi - 1]
0x4aa7e0  83f9ff          cmp ecx, -1
0x4aa7e3  7441            je 0x4aa826
0x4aa7e5  8d59ff          lea ebx, [ecx - 1]
0x4aa7e8  8bf9            mov edi, ecx
0x4aa7ea  3bca            cmp ecx, edx
0x4aa7ec  7309            jae 0x4aa7f7
0x4aa7ee  8b84bd30feffff  mov eax, dword ptr [ebp + edi*4 - 0x1d0]
0x4aa7f5  eb02            jmp 0x4aa7f9
0x4aa7f7  33c0            xor eax, eax
0x4aa7f9  3bda            cmp ebx, edx
0x4aa7fb  7309            jae 0x4aa806
0x4aa7fd  8b94bd2cfeffff  mov edx, dword ptr [ebp + edi*4 - 0x1d4]
0x4aa804  eb02            jmp 0x4aa808
0x4aa806  33d2            xor edx, edx
0x4aa808  c1ea1e          shr edx, 0x1e
0x4aa80b  c1e002          shl eax, 2
0x4aa80e  0bd0            or edx, eax
0x4aa810  49              dec ecx
0x4aa811  4b              dec ebx
0x4aa812  8994bd30feffff  mov dword ptr [ebp + edi*4 - 0x1d0], edx
0x4aa819  83f9ff          cmp ecx, -1
0x4aa81c  7408            je 0x4aa826
0x4aa81e  8b952cfeffff    mov edx, dword ptr [ebp - 0x1d4]
0x4aa824  ebc2            jmp 0x4aa7e8
0x4aa826  89b52cfeffff    mov dword ptr [ebp - 0x1d4], esi
0x4aa82c  bb35040000      mov ebx, 0x435
0x4aa831  8d8590faffff    lea eax, [ebp - 0x570]
0x4aa837  2b9db8f8ffff    sub ebx, dword ptr [ebp - 0x748]
0x4aa83d  8bfb            mov edi, ebx
0x4aa83f  c1ef05          shr edi, 5
0x4aa842  8bf7            mov esi, edi
0x4aa844  c1e602          shl esi, 2
0x4aa847  56              push esi
0x4aa848  6a00            push 0
0x4aa84a  50              push eax
0x4aa84b  e850b4fdff      call 0x485ca0
0x4aa850  83e31f          and ebx, 0x1f
0x4aa853  33c0            xor eax, eax
0x4aa855  40              inc eax
0x4aa856  8bcb            mov ecx, ebx
0x4aa858  d3e0            shl eax, cl
0x4aa85a  89843590faffff  mov dword ptr [ebp + esi - 0x570], eax
0x4aa861  e9e0000000      jmp 0x4aa946
```

---

## `0x455ed9` (3571B)
- Strings: `A:Content-Type` `A:multipart/form-data` `A:Transfer-Encoding` `A:chunked` 

```asm
0x455ed9  56              push esi
0x455eda  57              push edi
0x455edb  e860890200      call 0x47e840
0x455ee0  83c414          add esp, 0x14
0x455ee3  85c0            test eax, eax
0x455ee5  0f85f5feffff    jne 0x455de0
0x455eeb  8b45dc          mov eax, dword ptr [ebp - 0x24]
0x455eee  8930            mov dword ptr [eax], esi
0x455ef0  85f6            test esi, esi
0x455ef2  0f84a3000000    je 0x455f9b
0x455ef8  68d4184c00      push 0x4c18d4
0x455efd  53              push ebx
0x455efe  e8dd470000      call 0x45a6e0
0x455f03  8bf0            mov esi, eax
0x455f05  83c408          add esp, 8
0x455f08  8b45dc          mov eax, dword ptr [ebp - 0x24]
0x455f0b  8b08            mov ecx, dword ptr [eax]
0x455f0d  83494802        or dword ptr [ecx + 0x48], 2
0x455f11  85f6            test esi, esi
0x455f13  7415            je 0x455f2a
0x455f15  83c60d          add esi, 0xd
0x455f18  803e20          cmp byte ptr [esi], 0x20
0x455f1b  7509            jne 0x455f26
0x455f1d  0f1f00          nop dword ptr [eax]
0x455f20  46              inc esi
0x455f21  803e20          cmp byte ptr [esi], 0x20
0x455f24  74fa            je 0x455f20
0x455f26  8b00            mov eax, dword ptr [eax]
0x455f28  eb0d            jmp 0x455f37
0x455f2a  8b00            mov eax, dword ptr [eax]
0x455f2c  83780c04        cmp dword ptr [eax + 0xc], 4
0x455f30  7505            jne 0x455f37
0x455f32  be8c284c00      mov esi, 0x4c288c
0x455f37  6a00            push 0
0x455f39  ffb788060000    push dword ptr [edi + 0x688]
0x455f3f  50              push eax
0x455f40  e8cb8cfeff      call 0x43ec10
0x455f45  8b45dc          mov eax, dword ptr [ebp - 0x24]
0x455f48  6a01            push 1
0x455f4a  6a00            push 0
0x455f4c  56              push esi
0x455f4d  ff30            push dword ptr [eax]
0x455f4f  e80c8ffeff      call 0x43ee60
0x455f54  8bf0            mov esi, eax
0x455f56  8b45dc          mov eax, dword ptr [ebp - 0x24]
0x455f59  6a00            push 0
0x455f5b  6a00            push 0
0x455f5d  ff30            push dword ptr [eax]
0x455f5f  e8ac8cfeff      call 0x43ec10
0x455f64  83c428          add esp, 0x28
0x455f67  85f6            test esi, esi
0x455f69  0f859b130000    jne 0x45730a
0x455f6f  8b45dc          mov eax, dword ptr [ebp - 0x24]
0x455f72  ff30            push dword ptr [eax]
0x455f74  e82793feff      call 0x43f2a0
0x455f79  8bf0            mov esi, eax
0x455f7b  83c404          add esp, 4
0x455f7e  85f6            test esi, esi
0x455f80  0f8584130000    jne 0x45730a
0x455f86  8b75dc          mov esi, dword ptr [ebp - 0x24]
0x455f89  ff36            push dword ptr [esi]
0x455f8b  e85092feff      call 0x43f1e0
0x455f90  83c404          add esp, 4
0x455f93  894608          mov dword ptr [esi + 8], eax
0x455f96  89560c          mov dword ptr [esi + 0xc], edx
0x455f99  eb02            jmp 0x455f9d
0x455f9b  8bf0            mov esi, eax
0x455f9d  68ec154c00      push 0x4c15ec
0x455fa2  53              push ebx
0x455fa3  e838470000      call 0x45a6e0
0x455fa8  83c408          add esp, 8
0x455fab  85c0            test eax, eax
0x455fad  741e            je 0x455fcd
0x455faf  6800254c00      push 0x4c2500
0x455fb4  68f8384c00      push 0x4c38f8
0x455fb9  50              push eax
0x455fba  e8d1160000      call 0x457690
0x455fbf  83c40c          add esp, 0xc
0x455fc2  88878e050000    mov byte ptr [edi + 0x58e], al
0x455fc8  e9ae000000      jmp 0x45607b
```

---

