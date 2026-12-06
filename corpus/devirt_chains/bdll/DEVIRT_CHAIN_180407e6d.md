# Devirtualized pseudocode — chain bdll_180407e6d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180407e6d` |
| seed | `0xa9358f6d30969de0` |
| insns_emulated | `537` |
| expected_insns | `5883` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803f7891)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f7891` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 442 |
| raw mem_writes | 851 |
| stmts after lifting | 1293 |
| constant-only writes before fold | 991 |
| constant-only writes after fold  | 991 |
| byte-stores coalesced | 76 |
| stmts killed by DCE | 425 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x17fffb669
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803f7891
```

## CSE common sub-expressions

```
    t1 = (v3054 * v2048)
    t2 = zext<?>(v3086)
    t3 = (v3038 - v3084)
    t4 = (v3126 - v3111)
    t5 = (v3136 + v3128)
    t6 = (v3111 + v3084)
    t7 = (v3118 - v3172)
    t8 = (v3187 + v3179)
    t9 = (v3172 + v3084)
   t10 = concat(extract<63:8>(v2054), 0x0)
   t11 = concat(extract<63:8>(v4815), 0x0)
   t12 = (v4901 - v4877)
   t13 = extract<63:56>(v2059)
   t14 = extract<55:48>(v2059)
   t15 = extract<47:40>(v2059)
   t16 = extract<39:32>(v2059)
   t17 = extract<31:24>(v2059)
   t18 = extract<23:16>(v2059)
   t19 = extract<15:8>(v2059)
   t20 = extract<63:56>(v2050)
   t21 = extract<55:48>(v2050)
   t22 = extract<47:40>(v2050)
   t23 = extract<39:32>(v2050)
   t24 = extract<31:24>(v2050)
   t25 = extract<23:16>(v2050)
   t26 = extract<15:8>(v2050)
   t27 = extract<63:56>(v2056)
   t28 = extract<55:48>(v2056)
   t29 = extract<47:40>(v2056)
   t30 = extract<39:32>(v2056)
   t31 = extract<31:24>(v2056)
   t32 = extract<23:16>(v2056)
   t33 = extract<15:8>(v2056)
   t34 = extract<63:56>(v2048)
   t35 = extract<55:48>(v2048)
   t36 = extract<47:40>(v2048)
   t37 = extract<39:32>(v2048)
   t38 = extract<31:24>(v2048)
   t39 = extract<23:16>(v2048)
   t40 = extract<15:8>(v2048)
   t41 = extract<63:56>(v2049)
   t42 = extract<55:48>(v2049)
   t43 = extract<47:40>(v2049)
   t44 = extract<39:32>(v2049)
   t45 = extract<31:24>(v2049)
   t46 = extract<23:16>(v2049)
   t47 = extract<15:8>(v2049)
   t48 = extract<63:56>(v2055)
   t49 = extract<55:48>(v2055)
   t50 = extract<47:40>(v2055)
   t51 = extract<39:32>(v2055)
   t52 = extract<31:24>(v2055)
   t53 = extract<23:16>(v2055)
   t54 = extract<15:8>(v2055)
   t55 = extract<63:56>(v2054)
   t56 = extract<55:48>(v2054)
   t57 = extract<47:40>(v2054)
   t58 = extract<39:32>(v2054)
   t59 = extract<31:24>(v2054)
   t60 = extract<23:16>(v2054)
   t61 = extract<15:8>(v2054)
   t62 = extract<63:56>(v2051)
   t63 = extract<55:48>(v2051)
   t64 = extract<47:40>(v2051)
   t65 = extract<39:32>(v2051)
   t66 = extract<31:24>(v2051)
   t67 = extract<23:16>(v2051)
   t68 = extract<15:8>(v2051)
   t69 = extract<63:56>(v2247)
   t70 = extract<55:48>(v2247)
   t71 = extract<47:40>(v2247)
   t72 = extract<39:32>(v2247)
   t73 = extract<31:24>(v2247)
   t74 = extract<23:16>(v2247)
   t75 = extract<15:8>(v2247)
   t76 = extract<63:56>(v2058)
   t77 = extract<55:48>(v2058)
   t78 = extract<47:40>(v2058)
   t79 = extract<39:32>(v2058)
   t80 = extract<31:24>(v2058)
   t81 = extract<23:16>(v2058)
   t82 = extract<15:8>(v2058)
   t83 = extract<63:56>(v2053)
   t84 = extract<55:48>(v2053)
   t85 = extract<47:40>(v2053)
   t86 = extract<39:32>(v2053)
   t87 = extract<31:24>(v2053)
   t88 = extract<23:16>(v2053)
   t89 = extract<15:8>(v2053)
   t90 = extract<63:56>(v2057)
   t91 = extract<55:48>(v2057)
   t92 = extract<47:40>(v2057)
   t93 = extract<39:32>(v2057)
   t94 = extract<31:24>(v2057)
   t95 = extract<23:16>(v2057)
   t96 = extract<15:8>(v2057)
   t97 = extract<63:56>(v3025)
   t98 = extract<55:48>(v3025)
   t99 = extract<47:40>(v3025)
  t100 = extract<39:32>(v3025)
  t101 = extract<31:24>(v3025)
  t102 = extract<23:16>(v3025)
  t103 = extract<15:8>(v3025)
  t104 = extract<63:56>(v3056)
  t105 = extract<55:48>(v3056)
  t106 = extract<47:40>(v3056)
  t107 = extract<39:32>(v3056)
  t108 = extract<31:24>(v3056)
  t109 = extract<23:16>(v3056)
  t110 = extract<15:8>(v3056)
  t111 = extract<31:0>(v2057)
  t112 = extract<7:0>(v2057)
  t113 = extract<63:56>(v3209)
  t114 = extract<55:48>(v3209)
  t115 = extract<47:40>(v3209)
  t116 = extract<39:32>(v3209)
  t117 = extract<31:24>(v3209)
  t118 = extract<23:16>(v3209)
  t119 = extract<15:8>(v3209)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812ea2e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18003533a: mov rbp, rsp
    rbp = v2770;

    // 0x180035344: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18003534c: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180035358: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180035360: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180035374: mov rdx, rcx
    rdx = v2818;

    // 0x180035377: mov r10, rcx
    r10 = v2818;

    // 0x180035388: mov rsi, rdx
    rsi = v2861;

    // 0x18003538f: or rax, rsi
    rax = v2826;

    // 0x180035392: mov rsi, r10
    rsi = v2835;

    // 0x1800353bc: or rax, rdi
    rax = v2941;

    // 0x1800353bf: mov rsi, r10
    rsi = v2835;

    // 0x1800353db: btr rax, 0x3f
    rax = v2948;

    // 0x1800353e0: or rax, rcx
    rax = v2997;

    // 0x1800353f7: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18003540d: mov rdi, rcx
    rdi = v3038;

    // 0x180035421: imul rdx, qword ptr [r12 + 0x78]
    rdx = t1;

    // 0x18003542e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18003543d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180035445: mov ebx, dword ptr [r12 + 0x178]
    rbx = t2;

    // 0x18003545a: mov rbx, r8
    rbx = v2820;

    // 0x180035464: sub rcx, rdx
    rcx = t3;

    // 0x180035467: mov rdi, rcx
    rdi = v3118;

    // 0x18003546a: sub rdi, rax
    rdi = t4;

    // 0x180035477: add r8, rdi
    r8 = t5;

    // 0x18003547e: add rax, rdx
    rax = t6;

    // 0x180035481: add rax, r8
    rax = v3150;

    // 0x18003549f: sub rcx, rax
    rcx = t7;

    // 0x1800354ac: add rdi, rcx
    rdi = t8;

    // 0x1800354af: add rax, rdx
    rax = t9;

    // 0x1800354b6: add rax, rdi
    rax = v3197;

    // 0x1800354c1: mov rdx, rsi
    rdx = v3168;

    // 0x1800354c8: mov r15, rsi
    r15 = v3168;

    // 0x1800354dc: mov r12, rsi
    r12 = v3168;

    // 0x180035519: seta r14b
    r14 = t10;

    // 0x180035527: mov r8, r10
    r8 = v2835;

    // 0x18003552a: mov r11, r10
    r11 = v2835;

    // 0x18003552d: xor r11, rdi
    r11 = v3402;

    // 0x180035534: mov rcx, r11
    rcx = v3415;

    // 0x18003553b: mov r10, r11
    r10 = v3415;

    // 0x180035545: xor r14b, dl
    r14 = t10;

    // 0x180035559: mov r11, r8
    r11 = v3404;

    // 0x18003555c: xor r11, rdi
    r11 = v3462;

    // 0x180035563: mov rcx, r11
    rcx = v3473;

    // 0x18003556a: mov rsi, r11
    rsi = v3473;

    // 0x180035588: mov r11, r8
    r11 = v3404;

    // 0x18003558b: xor r11, rdi
    r11 = v3520;

    // 0x180035592: mov rcx, r11
    rcx = v3531;

    // 0x180035599: mov r13, r11
    r13 = v3531;

    // 0x1800355d9: mov r14, rdx
    r14 = v3596;

    // 0x1800355e0: mov rax, qword ptr [rbp - 0x28]
    rax = v2820;

    // 0x18003560c: add r11, r10
    r11 = v3653;

    // 0x180035628: mov rdx, r8
    rdx = v3404;

    // 0x18003562b: xor rdx, r13
    rdx = v3676;

    // 0x180035632: mov rcx, rdx
    rcx = v3698;

    // 0x180035639: mov rax, rdx
    rax = v3698;

    // 0x180035668: mov rdi, rdx
    rdi = v3773;

    // 0x180035679: mov rdx, r8
    rdx = v3404;

    // 0x18003567c: xor rdx, rax
    rdx = v3793;

    // 0x180035683: mov rcx, rdx
    rcx = v3804;

    // 0x18003568a: mov r8, rdx
    r8 = v3804;

    // 0x1800356a2: add r10, r8
    r10 = v3844;

    // 0x1800356a5: sub r10, r11
    r10 = v3862;

    // 0x1800356b5: add r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x1800356b9: add r14, r11
    r14 = v3888;

    // 0x1800356cd: add rcx, rax
    rcx = v3906;

    // 0x1800356d4: mov rax, r12
    rax = v3343;

    // 0x1800356db: mov r9, qword ptr [rbp - 0x20]
    r9 = v3317;

    // 0x1800356df: lea rdx, [r9 + rax]
    rdx = v3946;

    // 0x1800356e3: mov rax, r15
    rax = v3368;

    // 0x1800356f7: or rdx, rax
    rdx = v3961;

    // 0x1800356fa: mov r14, qword ptr [rbp - 0x40]
    r14 = v3596;

    // 0x1800356fe: mov rax, r14
    rax = v3975;

    // 0x180035705: btr rdx, 0x3f
    rdx = v3968;

    // 0x18003570a: or rdx, rax
    rdx = v3987;

    // 0x18003571e: mov rax, qword ptr [rbp - 0x10]
    rax = v3304;

    // 0x180035727: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3168;

    // 0x1800357b8: or rdx, rcx
    rdx = v4121;

    // 0x180035848: and r13d, esi
    r13 = 0x0;

    // 0x180035870: add r15d, ecx
    r15 = 0x0;

    // 0x180035889: or rdx, rax
    rdx = v4659;

    // 0x18003588c: and r14b, byte ptr [rbp - 0x34]
    r14 = 0x0;

    // 0x1800358c0: xor bl, cl
    rbx = 0x0;

    // 0x1800358cf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3209;

    // 0x1800358d7: seta cl
    rcx = t11;

    // 0x1800358fd: btr rdx, 0x3f
    rdx = v4688;

    // 0x180035902: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3989;

    // 0x180035909: add rdx, rcx
    rdx = v4867;

    // 0x18003590c: mov r9, qword ptr [rbp - 0x40]
    r9 = v3596;

    // 0x180035914: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3056;

    // 0x18003591b: sub rsi, rdi
    rsi = t12;

    // 0x180035922: sub rsi, rdx
    rsi = v4903;

    // 0x180035925: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3619;

    // 0x180035929: mov r11, qword ptr [rbp - 0x60]
    r11 = v3773;

    // 0x18003592d: or rdi, r11
    rdi = v4923;

    // 0x180035934: add rsi, rcx
    rsi = v4911;

    // 0x180035937: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x18003593e: mov r10, qword ptr [rbp - 0x68]
    r10 = v3918;

    // 0x18003594b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3404;

    // 0x18003594f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3025;

    // 0x180035956: sub rsi, rdx
    rsi = v4972;

    // 0x18003595d: add rsi, rdx
    rsi = v4970;

    // 0x180035972: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3071;

    // 0x180035981: add rcx, rsi
    rcx = v5007;

    // 0x18003599a: sub rcx, rax
    rcx = v5038;

    // 0x1800359a1: add rcx, rax
    rcx = v4817;

    // 0x1800359b3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x1800359ba: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x1800359d9: add rax, rcx
    rax = v5081;

    // 0x1800359ed: add rcx, rdx
    rcx = v5115;

    // 0x180035a29: add rcx, rax
    rcx = v5175;

    // 0x180035a58: mov rdx, rax
    rdx = v5220;

    // 0x180035a65: add rax, rdx
    rax = v5226;

    // 0x180035a6c: add rcx, rsi
    rcx = v5077;

    // 0x180035a6f: add rcx, rax
    rcx = v5240;

    // 0x180035a89: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803f7884: mov rbp, qword ptr [r12 + 0x198]
    rbp = v5127;

    // 0x1803f788c: mov rax, qword ptr [r12 + 0x78]
    rax = v4936;

    // 0x180407e75: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x180407e7a;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t13;
    *(uint8_t*)0x7fff001fee4e = t14;
    *(uint8_t*)0x7fff001fee4d = t15;
    *(uint8_t*)0x7fff001fee4c = t16;
    *(uint8_t*)0x7fff001fee4b = t17;
    *(uint8_t*)0x7fff001fee4a = t18;
    *(uint8_t*)0x7fff001fee49 = t19;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t20;
    *(uint8_t*)0x7fff001fee7e = t21;
    *(uint8_t*)0x7fff001fee7d = t22;
    *(uint8_t*)0x7fff001fee7c = t23;
    *(uint8_t*)0x7fff001fee7b = t24;
    *(uint8_t*)0x7fff001fee7a = t25;
    *(uint8_t*)0x7fff001fee79 = t26;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t27;
    *(uint8_t*)0x7fff001fee26 = t28;
    *(uint8_t*)0x7fff001fee25 = t29;
    *(uint8_t*)0x7fff001fee24 = t30;
    *(uint8_t*)0x7fff001fee23 = t31;
    *(uint8_t*)0x7fff001fee22 = t32;
    *(uint8_t*)0x7fff001fee21 = t33;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t34;
    *(uint8_t*)0x7fff001feebe = t35;
    *(uint8_t*)0x7fff001feebd = t36;
    *(uint8_t*)0x7fff001feebc = t37;
    *(uint8_t*)0x7fff001feebb = t38;
    *(uint8_t*)0x7fff001feeba = t39;
    *(uint8_t*)0x7fff001feeb9 = t40;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t41;
    *(uint8_t*)0x7fff001feec6 = t42;
    *(uint8_t*)0x7fff001feec5 = t43;
    *(uint8_t*)0x7fff001feec4 = t44;
    *(uint8_t*)0x7fff001feec3 = t45;
    *(uint8_t*)0x7fff001feec2 = t46;
    *(uint8_t*)0x7fff001feec1 = t47;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t48;
    *(uint8_t*)0x7fff001feee6 = t49;
    *(uint8_t*)0x7fff001feee5 = t50;
    *(uint8_t*)0x7fff001feee4 = t51;
    *(uint8_t*)0x7fff001feee3 = t52;
    *(uint8_t*)0x7fff001feee2 = t53;
    *(uint8_t*)0x7fff001feee1 = t54;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t55;
    *(uint8_t*)0x7fff001feefe = t56;
    *(uint8_t*)0x7fff001feefd = t57;
    *(uint8_t*)0x7fff001feefc = t58;
    *(uint8_t*)0x7fff001feefb = t59;
    *(uint8_t*)0x7fff001feefa = t60;
    *(uint8_t*)0x7fff001feef9 = t61;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t62;
    *(uint8_t*)0x7fff001fef0e = t63;
    *(uint8_t*)0x7fff001fef0d = t64;
    *(uint8_t*)0x7fff001fef0c = t65;
    *(uint8_t*)0x7fff001fef0b = t66;
    *(uint8_t*)0x7fff001fef0a = t67;
    *(uint8_t*)0x7fff001fef09 = t68;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t69;
    *(uint8_t*)0x7fff001fef36 = t70;
    *(uint8_t*)0x7fff001fef35 = t71;
    *(uint8_t*)0x7fff001fef34 = t72;
    *(uint8_t*)0x7fff001fef33 = t73;
    *(uint8_t*)0x7fff001fef32 = t74;
    *(uint8_t*)0x7fff001fef31 = t75;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t76;
    *(uint8_t*)0x7fff001fef66 = t77;
    *(uint8_t*)0x7fff001fef65 = t78;
    *(uint8_t*)0x7fff001fef64 = t79;
    *(uint8_t*)0x7fff001fef63 = t80;
    *(uint8_t*)0x7fff001fef62 = t81;
    *(uint8_t*)0x7fff001fef61 = t82;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t83;
    *(uint8_t*)0x7fff001fef7e = t84;
    *(uint8_t*)0x7fff001fef7d = t85;
    *(uint8_t*)0x7fff001fef7c = t86;
    *(uint8_t*)0x7fff001fef7b = t87;
    *(uint8_t*)0x7fff001fef7a = t88;
    *(uint8_t*)0x7fff001fef79 = t89;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t90;
    *(uint8_t*)0x7fff001fefbe = t91;
    *(uint8_t*)0x7fff001fefbd = t92;
    *(uint8_t*)0x7fff001fefbc = t93;
    *(uint8_t*)0x7fff001fefbb = t94;
    *(uint8_t*)0x7fff001fefba = t95;
    *(uint8_t*)0x7fff001fefb9 = t96;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180407e84: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812ea2f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812ea30a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180035339: push rbp
    *(uint8_t*)0x7fff001fee37 = t90;
    *(uint8_t*)0x7fff001fee36 = t91;
    *(uint8_t*)0x7fff001fee35 = t92;
    *(uint8_t*)0x7fff001fee34 = t93;
    *(uint8_t*)0x7fff001fee33 = t94;
    *(uint8_t*)0x7fff001fee32 = t95;
    *(uint8_t*)0x7fff001fee31 = t96;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180035348: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x69;
    *(uint8_t*)0x7fff001fedee = 0xa5;
    *(uint8_t*)0x7fff001feded = 0x9c;
    *(uint8_t*)0x7fff001fedec = 0x41;
    *(uint8_t*)0x7fff001fedeb = 0xc8;
    *(uint8_t*)0x7fff001fedea = 0x39;
    *(uint8_t*)0x7fff001fede9 = 0xd3;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180035351: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x180035380: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18003539b: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800353c6: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800353f0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7a53b6ba0006c8ec;

    // 0x1800353ff: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t97;
    *(uint8_t*)0x7fff001fed96 = t98;
    *(uint8_t*)0x7fff001fed95 = t99;
    *(uint8_t*)0x7fff001fed94 = t100;
    *(uint8_t*)0x7fff001fed93 = t101;
    *(uint8_t*)0x7fff001fed92 = t102;
    *(uint8_t*)0x7fff001fed91 = t103;
    *(uint64_t*)0x7fff001fed90 = v3025;

    // 0x180035427: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t104;
    *(uint8_t*)0x7fff001feda6 = t105;
    *(uint8_t*)0x7fff001feda5 = t106;
    *(uint8_t*)0x7fff001feda4 = t107;
    *(uint8_t*)0x7fff001feda3 = t108;
    *(uint8_t*)0x7fff001feda2 = t109;
    *(uint8_t*)0x7fff001feda1 = t110;
    *(uint64_t*)0x7fff001feda0 = v3056;

    // 0x180035436: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3071;

    // 0x180035445: mov ebx, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t111;

    // 0x18003544d: mov dword ptr [rdi + rax], ebx
    *(uint8_t*)0x13 = t94;
    *(uint8_t*)0x12 = t95;
    *(uint8_t*)0x11 = t96;
    *(uint8_t*)0x10 = t112;
    *(uint32_t*)0x10 = v3086;

    // 0x18003545d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1800354b9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t113;
    *(uint8_t*)0x7fff001fedb6 = t114;
    *(uint8_t*)0x7fff001fedb5 = t115;
    *(uint8_t*)0x7fff001fedb4 = t116;
    *(uint8_t*)0x7fff001fedb3 = t117;
    *(uint8_t*)0x7fff001fedb2 = t118;
    *(uint8_t*)0x7fff001fedb1 = t119;
    *(uint64_t*)0x7fff001fedb0 = v3209;

    // 0x1800354bd: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3168;

    // 0x1800354d5: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1800354f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3304;

    // 0x1800354f8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3317;

    // 0x1800354fc: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180035508: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180035517: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800355cb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3596;

    // 0x1800355e7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3619;

    // 0x180035624: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3404;

    // 0x18003565c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xae909a0ec261ec08;

    // 0x18003566b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3773;

    // 0x18003569e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xfe;
    *(uint8_t*)0x7fff001fedbe = 0xe9;
    *(uint8_t*)0x7fff001fedbd = 0x6e;
    *(uint8_t*)0x7fff001fedbc = 0xad;
    *(uint8_t*)0x7fff001fedbb = 0xc8;
    *(uint8_t*)0x7fff001fedba = 0x87;
    *(uint8_t*)0x7fff001fedb9 = 0x7d;
    *(uint64_t*)0x7fff001fedb8 = v3844;

    // 0x1800356d0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x8d;
    *(uint8_t*)0x7fff001fedce = 0xc1;
    *(uint8_t*)0x7fff001fedcd = 0x99;
    *(uint8_t*)0x7fff001fedcc = 0xdc;
    *(uint8_t*)0x7fff001fedcb = 0x95;
    *(uint8_t*)0x7fff001fedca = 0xc0;
    *(uint8_t*)0x7fff001fedc9 = 0xaa;
    *(uint64_t*)0x7fff001fedc8 = v3918;

    // 0x18003570d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3989;

    // 0x180035759: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180035762: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180035784: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18003578a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4234;

    // 0x180035791: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4247;

    // 0x1800357a3: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800357a9: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1800357c2: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1800357d1: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800357da: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1800357ee: mov dword ptr [rbp - 4], esi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1800357f3: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180035800: mov dword ptr [rbp - 0x34], r8d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x180035811: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180035819: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180035823: cmp dword ptr [rbp - 0x50], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180035850: cmp dword ptr [rbp - 0x30], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18003585b: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180035896: cmp dword ptr [rbp - 0x38], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18003589f: cmp edi, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800358a7: cmp dword ptr [rbp - 4], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800358c2: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800358e1: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180035942: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x8d;
    *(uint8_t*)0x7fff001fee46 = 0xc1;
    *(uint8_t*)0x7fff001fee45 = 0x99;
    *(uint8_t*)0x7fff001fee44 = 0xdc;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0xc0;
    *(uint8_t*)0x7fff001fee41 = 0xaa;
    *(uint64_t*)0x7fff001fee40 = v4946;

    // 0x180035946: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v4936;

    // 0x180035960: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v4986;

    // 0x180035984: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v5017;

    // 0x1800359a4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5054;

    // 0x1800359f0: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x3c;
    *(uint8_t*)0x7fff001fefd9 = 0x6e;
    *(uint64_t*)0x7fff001fefd8 = v5127;

    // 0x180035a02: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xb8;
    *(uint8_t*)0x7fff001fefe6 = 0xb4;
    *(uint8_t*)0x7fff001fefe5 = 0x92;
    *(uint8_t*)0x7fff001fefe4 = 0xc1;
    *(uint8_t*)0x7fff001fefe3 = 0xb4;
    *(uint8_t*)0x7fff001fefe2 = 0x30;
    *(uint8_t*)0x7fff001fefe1 = 0x20;
    *(uint64_t*)0x7fff001fefe0 = v5146;

    // 0x180035a2c: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x28;
    *(uint8_t*)0x7fff001fefee = 0xc3;
    *(uint8_t*)0x7fff001fefed = 0xbd;
    *(uint8_t*)0x7fff001fefec = 0x8b;
    *(uint8_t*)0x7fff001fefeb = 0x7a;
    *(uint8_t*)0x7fff001fefea = 0xd3;
    *(uint8_t*)0x7fff001fefe9 = 0xaa;
    *(uint64_t*)0x7fff001fefe8 = v5183;
```
