# Devirtualized pseudocode — chain bdll_1803aa97e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aa97e` |
| seed | `0x8733643d96442005` |
| insns_emulated | `10000` |
| expected_insns | `430` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4a48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 428 |
| raw mem_writes | 19766 |
| stmts after lifting | 20194 |
| constant-only writes before fold | 19834 |
| constant-only writes after fold  | 19834 |
| byte-stores coalesced | 68 |
| stmts killed by DCE | 19362 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x4853eac8835ef5f0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4a4a
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2828)
    t2 = (v2830 + v2821)
    t3 = (v2886 + v2838)
    t4 = (v3150 ^ v3102)
    t5 = (v4413 - v4411)
    t6 = (v4427 - v4429)
    t7 = -(v4411)
    t8 = (v4472 - v4423)
    t9 = (v4423 + v4411)
   t10 = (v4496 + v4488)
   t11 = (v4330 - v4429)
   t12 = (v4439 + v4429)
   t13 = (v4532 - v4439)
   t14 = (v4550 + v4542)
   t15 = (v4560 + v4540)
   t16 = (v4583 - v4411)
   t17 = (v4593 + v4411)
   t18 = extract<63:56>(v2059)
   t19 = extract<55:48>(v2059)
   t20 = extract<47:40>(v2059)
   t21 = extract<39:32>(v2059)
   t22 = extract<31:24>(v2059)
   t23 = extract<23:16>(v2059)
   t24 = extract<15:8>(v2059)
   t25 = extract<63:56>(v2050)
   t26 = extract<55:48>(v2050)
   t27 = extract<47:40>(v2050)
   t28 = extract<39:32>(v2050)
   t29 = extract<31:24>(v2050)
   t30 = extract<23:16>(v2050)
   t31 = extract<15:8>(v2050)
   t32 = extract<63:56>(v2056)
   t33 = extract<55:48>(v2056)
   t34 = extract<47:40>(v2056)
   t35 = extract<39:32>(v2056)
   t36 = extract<31:24>(v2056)
   t37 = extract<23:16>(v2056)
   t38 = extract<15:8>(v2056)
   t39 = extract<63:56>(v2048)
   t40 = extract<55:48>(v2048)
   t41 = extract<47:40>(v2048)
   t42 = extract<39:32>(v2048)
   t43 = extract<31:24>(v2048)
   t44 = extract<23:16>(v2048)
   t45 = extract<15:8>(v2048)
   t46 = extract<63:56>(v2049)
   t47 = extract<55:48>(v2049)
   t48 = extract<47:40>(v2049)
   t49 = extract<39:32>(v2049)
   t50 = extract<31:24>(v2049)
   t51 = extract<23:16>(v2049)
   t52 = extract<15:8>(v2049)
   t53 = extract<63:56>(v2055)
   t54 = extract<55:48>(v2055)
   t55 = extract<47:40>(v2055)
   t56 = extract<39:32>(v2055)
   t57 = extract<31:24>(v2055)
   t58 = extract<23:16>(v2055)
   t59 = extract<15:8>(v2055)
   t60 = extract<63:56>(v2054)
   t61 = extract<55:48>(v2054)
   t62 = extract<47:40>(v2054)
   t63 = extract<39:32>(v2054)
   t64 = extract<31:24>(v2054)
   t65 = extract<23:16>(v2054)
   t66 = extract<15:8>(v2054)
   t67 = extract<63:56>(v2051)
   t68 = extract<55:48>(v2051)
   t69 = extract<47:40>(v2051)
   t70 = extract<39:32>(v2051)
   t71 = extract<31:24>(v2051)
   t72 = extract<23:16>(v2051)
   t73 = extract<15:8>(v2051)
   t74 = extract<63:56>(v2247)
   t75 = extract<55:48>(v2247)
   t76 = extract<47:40>(v2247)
   t77 = extract<39:32>(v2247)
   t78 = extract<31:24>(v2247)
   t79 = extract<23:16>(v2247)
   t80 = extract<15:8>(v2247)
   t81 = extract<63:56>(v2058)
   t82 = extract<55:48>(v2058)
   t83 = extract<47:40>(v2058)
   t84 = extract<39:32>(v2058)
   t85 = extract<31:24>(v2058)
   t86 = extract<23:16>(v2058)
   t87 = extract<15:8>(v2058)
   t88 = extract<63:56>(v2053)
   t89 = extract<55:48>(v2053)
   t90 = extract<47:40>(v2053)
   t91 = extract<39:32>(v2053)
   t92 = extract<31:24>(v2053)
   t93 = extract<23:16>(v2053)
   t94 = extract<15:8>(v2053)
   t95 = extract<63:56>(v2057)
   t96 = extract<55:48>(v2057)
   t97 = extract<47:40>(v2057)
   t98 = extract<39:32>(v2057)
   t99 = extract<31:24>(v2057)
  t100 = extract<23:16>(v2057)
  t101 = extract<15:8>(v2057)
  t102 = extract<63:56>(v3102)
  t103 = extract<55:48>(v3102)
  t104 = extract<47:40>(v3102)
  t105 = extract<39:32>(v3102)
  t106 = extract<31:24>(v3102)
  t107 = extract<23:16>(v3102)
  t108 = extract<15:8>(v3102)
  t109 = extract<63:56>(v3152)
  t110 = extract<55:48>(v3152)
  t111 = extract<47:40>(v3152)
  t112 = extract<39:32>(v3152)
  t113 = extract<31:24>(v3152)
  t114 = extract<23:16>(v3152)
  t115 = extract<15:8>(v3152)
  t116 = extract<63:56>(v3183)
  t117 = extract<55:48>(v3183)
  t118 = extract<47:40>(v3183)
  t119 = extract<39:32>(v3183)
  t120 = extract<31:24>(v3183)
  t121 = extract<23:16>(v3183)
  t122 = extract<15:8>(v3183)
  t123 = extract<63:56>(v3196)
  t124 = extract<55:48>(v3196)
  t125 = extract<47:40>(v3196)
  t126 = extract<39:32>(v3196)
  t127 = extract<31:24>(v3196)
  t128 = extract<23:16>(v3196)
  t129 = extract<15:8>(v3196)
  t130 = extract<63:56>(v3209)
  t131 = extract<55:48>(v3209)
  t132 = extract<47:40>(v3209)
  t133 = extract<39:32>(v3209)
  t134 = extract<31:24>(v3209)
  t135 = extract<23:16>(v3209)
  t136 = extract<15:8>(v3209)
  t137 = extract<63:56>(v4500)
  t138 = extract<55:48>(v4500)
  t139 = extract<47:40>(v4500)
  t140 = extract<39:32>(v4500)
  t141 = extract<31:24>(v4500)
  t142 = extract<23:16>(v4500)
  t143 = extract<15:8>(v4500)
  t144 = extract<63:56>(v4564)
  t145 = extract<55:48>(v4564)
  t146 = extract<47:40>(v4564)
  t147 = extract<39:32>(v4564)
  t148 = extract<31:24>(v4564)
  t149 = extract<23:16>(v4564)
  t150 = extract<15:8>(v4564)
  t151 = extract<63:56>(v4597)
  t152 = extract<55:48>(v4597)
  t153 = extract<47:40>(v4597)
  t154 = extract<39:32>(v4597)
  t155 = extract<31:24>(v4597)
  t156 = extract<23:16>(v4597)
  t157 = extract<15:8>(v4597)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811a3204: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181232e30: mov rbp, rsp
    rbp = v2770;

    // 0x181232e3a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181232e42: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x181232e4a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x181232e64: mov r11, rdx
    r11 = v2815;

    // 0x181232e78: sub rax, r13
    rax = t1;

    // 0x181232e7b: add rax, rcx
    rax = t2;

    // 0x181232e88: mov r8, r9
    r8 = v2794;

    // 0x181232e8b: xor r8, rdx
    r8 = v2846;

    // 0x181232e92: mov rcx, r8
    rcx = v2857;

    // 0x181232e99: mov rdi, r8
    rdi = v2857;

    // 0x181232ead: add rsi, rax
    rsi = t3;

    // 0x181232ec1: mov r8, r9
    r8 = v2794;

    // 0x181232ec4: xor r8, rax
    r8 = v2907;

    // 0x181232ecb: mov rcx, r8
    rcx = v2918;

    // 0x181232ed2: mov rdx, r8
    rdx = v2918;

    // 0x181232efa: mov r14, r9
    r14 = v2794;

    // 0x181232efd: xor r9, r8
    r9 = v2967;

    // 0x181232f04: mov rcx, r9
    rcx = v2978;

    // 0x181232f0b: mov r10, r9
    r10 = v2978;

    // 0x181232f39: mov r9, r14
    r9 = v2969;

    // 0x181232f3c: xor r9, r8
    r9 = v3042;

    // 0x181232f43: mov rcx, r9
    rcx = v3053;

    // 0x181232f4a: mov r10, r9
    r10 = v3053;

    // 0x181232f51: mov r15, qword ptr [r12]
    r15 = v2710;

    // 0x181232f5f: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x181232f6f: imul rsi, r11
    rsi = v2888;

    // 0x181232f87: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x181232f8c: xor r8, r9
    r8 = t4;

    // 0x181232f93: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x181232f9c: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x181232fa5: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x181232fb1: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x181232fc5: mov rsi, r12
    rsi = v3233;

    // 0x181232fcb: imul rsi, r11
    rsi = v3237;

    // 0x181232fe6: mov r8, r14
    r8 = v2969;

    // 0x181232fe9: xor r8, rdi
    r8 = v3276;

    // 0x181232ff0: mov rcx, r8
    rcx = v3287;

    // 0x181232ff7: mov r10, r8
    r10 = v3287;

    // 0x181233030: mov r11, rbx
    r11 = v2796;

    // 0x181233056: mov r8, r14
    r8 = v2969;

    // 0x181233059: xor r8, rsi
    r8 = v3399;

    // 0x181233060: mov rcx, r8
    rcx = v3410;

    // 0x181233067: mov rdi, r8
    rdi = v3410;

    // 0x181233082: mov r10, r14
    r10 = v2969;

    // 0x181233085: xor r10, r8
    r10 = v3450;

    // 0x18123308c: mov rcx, r10
    rcx = v3461;

    // 0x181233093: mov rsi, r10
    rsi = v3461;

    // 0x1812330b1: mov r10, r14
    r10 = v2969;

    // 0x1812330b4: xor r10, r8
    r10 = v3508;

    // 0x1812330bb: mov rcx, r10
    rcx = v3519;

    // 0x1812330c2: mov rbx, r10
    rbx = v3519;

    // 0x18123310b: sub r9, rax
    r9 = v3617;

    // 0x181233115: imul r9, r10
    r9 = v3627;

    // 0x18123312d: mov r10, r14
    r10 = v2969;

    // 0x181233130: xor r10, rdi
    r10 = v3648;

    // 0x181233137: mov rcx, r10
    rcx = v3670;

    // 0x18123313e: mov r13, r10
    r13 = v3670;

    // 0x18123317f: mov r10, r14
    r10 = v2969;

    // 0x181233182: xor r10, rdx
    r10 = v3758;

    // 0x181233189: mov rcx, r10
    rcx = v3769;

    // 0x181233190: mov rdi, r10
    rdi = v3769;

    // 0x181233197: shr rdi, cl
    rdi = v3784;

    // 0x1812331a4: add r9, rax
    r9 = v3635;

    // 0x1812331b4: mov rsi, r12
    rsi = v3233;

    // 0x1812331b7: xor rsi, rax
    rsi = v3832;

    // 0x1812331be: mov rcx, rsi
    rcx = v3843;

    // 0x1812331c5: mov rdx, rsi
    rdx = v3843;

    // 0x1812331ed: mov rdi, r12
    rdi = v3233;

    // 0x1812331f0: xor rdi, rsi
    rdi = v3893;

    // 0x1812331f7: mov rcx, rdi
    rcx = v3904;

    // 0x1812331fe: mov rax, rdi
    rax = v3904;

    // 0x18123321c: mov rdi, r12
    rdi = v3233;

    // 0x18123321f: xor rdi, rsi
    rdi = v3951;

    // 0x181233226: mov rcx, rdi
    rcx = v3962;

    // 0x18123322d: mov r13, rdi
    r13 = v3962;

    // 0x181233262: mov r11, qword ptr [rbp - 0x30]
    r11 = v2817;

    // 0x181233269: lea r8, [r9 + rbx]
    r8 = v3816;

    // 0x18123327e: imul rdi, r13
    rdi = v4046;

    // 0x181233292: mov r14, r12
    r14 = v3233;

    // 0x181233295: xor r14, rsi
    r14 = v4069;

    // 0x18123329c: mov rcx, r14
    rcx = v4080;

    // 0x1812332a3: mov r10, r14
    r10 = v4080;

    // 0x1812332ce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3245;

    // 0x1812332ee: mov r14, r12
    r14 = v3233;

    // 0x1812332f1: xor r14, rsi
    r14 = v4179;

    // 0x1812332f8: mov rcx, r14
    rcx = v4190;

    // 0x1812332ff: mov rax, r14
    rax = v4190;

    // 0x181233323: sub rax, rbx
    rax = v4247;

    // 0x18123334e: add r10, rdx
    r10 = v4299;

    // 0x181233351: or r15, qword ptr [rbp - 0x38]
    r15 = v3604;

    // 0x18123335f: mov rax, qword ptr [rbp - 0x20]
    rax = v3366;

    // 0x18123336d: mov rax, qword ptr [rbp - 0x28]
    rax = v3740;

    // 0x181233371: or r15, rax
    r15 = v4319;

    // 0x18123337a: or rdx, rax
    rdx = v4348;

    // 0x181233395: add rdi, r9
    rdi = v4379;

    // 0x181233398: imul rdi, r13
    rdi = v4381;

    // 0x1812333ac: mov r9, qword ptr [rbp - 0x60]
    r9 = v3152;

    // 0x1812333b0: mov rax, qword ptr [rbp - 0x48]
    rax = v3183;

    // 0x1812333b4: sub rax, r9
    rax = t5;

    // 0x1812333b7: imul rax, r15
    rax = v4415;

    // 0x1812333bb: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3196;

    // 0x1812333bf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3209;

    // 0x1812333c3: sub rbx, rcx
    rbx = t6;

    // 0x1812333c6: imul rbx, r15
    rbx = v4431;

    // 0x1812333cd: or r15, r11
    r15 = v4443;

    // 0x1812333d8: or r11, r13
    r11 = v4054;

    // 0x1812333db: sub r12, r9
    r12 = t7;

    // 0x1812333de: sub r12, rax
    r12 = t8;

    // 0x1812333e1: add rax, r9
    rax = t9;

    // 0x1812333e4: imul r12, r11
    r12 = v4480;

    // 0x1812333e8: add r12, rax
    r12 = t10;

    // 0x1812333eb: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x1812333f7: sub rsi, rcx
    rsi = t11;

    // 0x1812333fa: lea r12, [rbx + rcx]
    r12 = t12;

    // 0x1812333fe: sub rsi, rbx
    rsi = t13;

    // 0x18123340b: add rbx, rsi
    rbx = t14;

    // 0x18123340e: imul rbx, r11
    rbx = v4552;

    // 0x181233412: add rbx, r12
    rbx = t15;

    // 0x18123341c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3102;

    // 0x181233420: sub rsi, r9
    rsi = t16;

    // 0x181233423: imul r15, rsi
    r15 = v4585;

    // 0x181233427: add r15, r9
    r15 = t17;

    // 0x181233431: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2969;

    // 0x181233435: mov rax, qword ptr [rbp - 0x10]
    rax = v4155;

    // 0x181233439: sub rax, rsi
    rax = v4618;

    // 0x181233440: add rax, rsi
    rax = v4616;

    // 0x181233458: add rsi, r14
    rsi = v4653;

    // 0x181233462: mov r12, r13
    r12 = v4508;

    // 0x181233473: add rax, qword ptr [rbp - 0x78]
    rax = v3170;

    // 0x18123347a: add rdi, r8
    rdi = v4696;

    // 0x181233494: pop rbp
    rbp = v2057;

    // 0x1803f1f99: mov rsp, r12
    rsp = v4680;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4500;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4564;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v4597;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v4632;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f1fa9: call qword ptr [rax + 0x60]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t18;
    *(uint8_t*)0x7fff001fee4e = t19;
    *(uint8_t*)0x7fff001fee4d = t20;
    *(uint8_t*)0x7fff001fee4c = t21;
    *(uint8_t*)0x7fff001fee4b = t22;
    *(uint8_t*)0x7fff001fee4a = t23;
    *(uint8_t*)0x7fff001fee49 = t24;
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
    *(uint8_t*)0x7fff001fee7f = t25;
    *(uint8_t*)0x7fff001fee7e = t26;
    *(uint8_t*)0x7fff001fee7d = t27;
    *(uint8_t*)0x7fff001fee7c = t28;
    *(uint8_t*)0x7fff001fee7b = t29;
    *(uint8_t*)0x7fff001fee7a = t30;
    *(uint8_t*)0x7fff001fee79 = t31;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t32;
    *(uint8_t*)0x7fff001fee26 = t33;
    *(uint8_t*)0x7fff001fee25 = t34;
    *(uint8_t*)0x7fff001fee24 = t35;
    *(uint8_t*)0x7fff001fee23 = t36;
    *(uint8_t*)0x7fff001fee22 = t37;
    *(uint8_t*)0x7fff001fee21 = t38;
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
    *(uint8_t*)0x7fff001feebf = t39;
    *(uint8_t*)0x7fff001feebe = t40;
    *(uint8_t*)0x7fff001feebd = t41;
    *(uint8_t*)0x7fff001feebc = t42;
    *(uint8_t*)0x7fff001feebb = t43;
    *(uint8_t*)0x7fff001feeba = t44;
    *(uint8_t*)0x7fff001feeb9 = t45;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t46;
    *(uint8_t*)0x7fff001feec6 = t47;
    *(uint8_t*)0x7fff001feec5 = t48;
    *(uint8_t*)0x7fff001feec4 = t49;
    *(uint8_t*)0x7fff001feec3 = t50;
    *(uint8_t*)0x7fff001feec2 = t51;
    *(uint8_t*)0x7fff001feec1 = t52;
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
    *(uint8_t*)0x7fff001feee7 = t53;
    *(uint8_t*)0x7fff001feee6 = t54;
    *(uint8_t*)0x7fff001feee5 = t55;
    *(uint8_t*)0x7fff001feee4 = t56;
    *(uint8_t*)0x7fff001feee3 = t57;
    *(uint8_t*)0x7fff001feee2 = t58;
    *(uint8_t*)0x7fff001feee1 = t59;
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
    *(uint8_t*)0x7fff001feeff = t60;
    *(uint8_t*)0x7fff001feefe = t61;
    *(uint8_t*)0x7fff001feefd = t62;
    *(uint8_t*)0x7fff001feefc = t63;
    *(uint8_t*)0x7fff001feefb = t64;
    *(uint8_t*)0x7fff001feefa = t65;
    *(uint8_t*)0x7fff001feef9 = t66;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t67;
    *(uint8_t*)0x7fff001fef0e = t68;
    *(uint8_t*)0x7fff001fef0d = t69;
    *(uint8_t*)0x7fff001fef0c = t70;
    *(uint8_t*)0x7fff001fef0b = t71;
    *(uint8_t*)0x7fff001fef0a = t72;
    *(uint8_t*)0x7fff001fef09 = t73;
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
    *(uint8_t*)0x7fff001fef37 = t74;
    *(uint8_t*)0x7fff001fef36 = t75;
    *(uint8_t*)0x7fff001fef35 = t76;
    *(uint8_t*)0x7fff001fef34 = t77;
    *(uint8_t*)0x7fff001fef33 = t78;
    *(uint8_t*)0x7fff001fef32 = t79;
    *(uint8_t*)0x7fff001fef31 = t80;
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
    *(uint8_t*)0x7fff001fef67 = t81;
    *(uint8_t*)0x7fff001fef66 = t82;
    *(uint8_t*)0x7fff001fef65 = t83;
    *(uint8_t*)0x7fff001fef64 = t84;
    *(uint8_t*)0x7fff001fef63 = t85;
    *(uint8_t*)0x7fff001fef62 = t86;
    *(uint8_t*)0x7fff001fef61 = t87;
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
    *(uint8_t*)0x7fff001fef7f = t88;
    *(uint8_t*)0x7fff001fef7e = t89;
    *(uint8_t*)0x7fff001fef7d = t90;
    *(uint8_t*)0x7fff001fef7c = t91;
    *(uint8_t*)0x7fff001fef7b = t92;
    *(uint8_t*)0x7fff001fef7a = t93;
    *(uint8_t*)0x7fff001fef79 = t94;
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
    *(uint8_t*)0x7fff001fefbf = t95;
    *(uint8_t*)0x7fff001fefbe = t96;
    *(uint8_t*)0x7fff001fefbd = t97;
    *(uint8_t*)0x7fff001fefbc = t98;
    *(uint8_t*)0x7fff001fefbb = t99;
    *(uint8_t*)0x7fff001fefba = t100;
    *(uint8_t*)0x7fff001fefb9 = t101;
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

    // 0x1803aa995: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811a3215: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811a3226: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181232e2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t95;
    *(uint8_t*)0x7fff001fee36 = t96;
    *(uint8_t*)0x7fff001fee35 = t97;
    *(uint8_t*)0x7fff001fee34 = t98;
    *(uint8_t*)0x7fff001fee33 = t99;
    *(uint8_t*)0x7fff001fee32 = t100;
    *(uint8_t*)0x7fff001fee31 = t101;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181232e5e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbdab70aaffd7f84;

    // 0x181232f55: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x37;
    *(uint8_t*)0x7fff001fee1e = 0xd0;
    *(uint8_t*)0x7fff001fee1d = 0x5f;
    *(uint8_t*)0x7fff001fee1c = 0x4a;
    *(uint8_t*)0x7fff001fee1b = 0x6a;
    *(uint8_t*)0x7fff001fee1a = 0xac;
    *(uint8_t*)0x7fff001fee19 = 0xc2;
    *(uint64_t*)0x7fff001fee18 = v3075;

    // 0x181232f67: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t102;
    *(uint8_t*)0x7fff001fedc6 = t103;
    *(uint8_t*)0x7fff001fedc5 = t104;
    *(uint8_t*)0x7fff001fedc4 = t105;
    *(uint8_t*)0x7fff001fedc3 = t106;
    *(uint8_t*)0x7fff001fedc2 = t107;
    *(uint8_t*)0x7fff001fedc1 = t108;
    *(uint64_t*)0x7fff001fedc0 = v3102;

    // 0x181232f6b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2817;

    // 0x181232f8f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t109;
    *(uint8_t*)0x7fff001fedd6 = t110;
    *(uint8_t*)0x7fff001fedd5 = t111;
    *(uint8_t*)0x7fff001fedd4 = t112;
    *(uint8_t*)0x7fff001fedd3 = t113;
    *(uint8_t*)0x7fff001fedd2 = t114;
    *(uint8_t*)0x7fff001fedd1 = t115;
    *(uint64_t*)0x7fff001fedd0 = v3152;

    // 0x181232f98: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v3170;

    // 0x181232fa1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t116;
    *(uint8_t*)0x7fff001fedee = t117;
    *(uint8_t*)0x7fff001feded = t118;
    *(uint8_t*)0x7fff001fedec = t119;
    *(uint8_t*)0x7fff001fedeb = t120;
    *(uint8_t*)0x7fff001fedea = t121;
    *(uint8_t*)0x7fff001fede9 = t122;
    *(uint64_t*)0x7fff001fede8 = v3183;

    // 0x181232fad: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t123;
    *(uint8_t*)0x7fff001fedde = t124;
    *(uint8_t*)0x7fff001feddd = t125;
    *(uint8_t*)0x7fff001feddc = t126;
    *(uint8_t*)0x7fff001feddb = t127;
    *(uint8_t*)0x7fff001fedda = t128;
    *(uint8_t*)0x7fff001fedd9 = t129;
    *(uint64_t*)0x7fff001fedd8 = v3196;

    // 0x181232fb9: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t130;
    *(uint8_t*)0x7fff001fede6 = t131;
    *(uint8_t*)0x7fff001fede5 = t132;
    *(uint8_t*)0x7fff001fede4 = t133;
    *(uint8_t*)0x7fff001fede3 = t134;
    *(uint8_t*)0x7fff001fede2 = t135;
    *(uint8_t*)0x7fff001fede1 = t136;
    *(uint64_t*)0x7fff001fede0 = v3209;

    // 0x181232fbd: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x181232fcf: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3245;

    // 0x181233018: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x71a0a2480ac03313;

    // 0x181233033: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x69d2871053fb925b;

    // 0x181233036: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181233046: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x69d2871053fb925c;

    // 0x1812330f3: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0xc4;
    *(uint8_t*)0x7fff001fee16 = 0xb1;
    *(uint8_t*)0x7fff001fee15 = 0x3d;
    *(uint8_t*)0x7fff001fee14 = 0xbb;
    *(uint8_t*)0x7fff001fee13 = 0x7b;
    *(uint8_t*)0x7fff001fee12 = 0x36;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint64_t*)0x7fff001fee10 = v3366;

    // 0x1812330fd: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3604;

    // 0x181233129: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2969;

    // 0x18123315e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc3cea63d2f6cb021;

    // 0x181233171: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3740;

    // 0x1812332c7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf8c66bfeff11aa17;

    // 0x1812332d6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4155;

    // 0x1812333ef: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = 0xce;
    *(uint8_t*)0x7fff001fee46 = 0xf9;
    *(uint8_t*)0x7fff001fee45 = 0x11;
    *(uint8_t*)0x7fff001fee44 = 0x65;
    *(uint8_t*)0x7fff001fee43 = 0x73;
    *(uint8_t*)0x7fff001fee42 = 0xa4;
    *(uint8_t*)0x7fff001fee41 = 0xbd;
    *(uint64_t*)0x7fff001fee40 = v4311;

    // 0x1812333f3: mov qword ptr [r13 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t137;
    *(uint8_t*)0x7fff001feebe = t138;
    *(uint8_t*)0x7fff001feebd = t139;
    *(uint8_t*)0x7fff001feebc = t140;
    *(uint8_t*)0x7fff001feebb = t141;
    *(uint8_t*)0x7fff001feeba = t142;
    *(uint8_t*)0x7fff001feeb9 = t143;
    *(uint64_t*)0x7fff001feeb8 = v4500;

    // 0x181233415: mov qword ptr [r13 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t144;
    *(uint8_t*)0x7fff001feec6 = t145;
    *(uint8_t*)0x7fff001feec5 = t146;
    *(uint8_t*)0x7fff001feec4 = t147;
    *(uint8_t*)0x7fff001feec3 = t148;
    *(uint8_t*)0x7fff001feec2 = t149;
    *(uint8_t*)0x7fff001feec1 = t150;
    *(uint64_t*)0x7fff001feec0 = v4564;

    // 0x18123342a: mov qword ptr [r13 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t151;
    *(uint8_t*)0x7fff001fef66 = t152;
    *(uint8_t*)0x7fff001fef65 = t153;
    *(uint8_t*)0x7fff001fef64 = t154;
    *(uint8_t*)0x7fff001fef63 = t155;
    *(uint8_t*)0x7fff001fef62 = t156;
    *(uint8_t*)0x7fff001fef61 = t157;
    *(uint64_t*)0x7fff001fef60 = v4597;

    // 0x181233443: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v4632;

    // 0x18123345b: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xb0;
    *(uint8_t*)0x7fff001fefdd = 0x95;
    *(uint8_t*)0x7fff001fefdc = 0xbd;
    *(uint8_t*)0x7fff001fefdb = 0x4b;
    *(uint8_t*)0x7fff001fefda = 0x6e;
    *(uint8_t*)0x7fff001fefd9 = 0x35;
    *(uint64_t*)0x7fff001fefd8 = v4661;

    // 0x1803f1f9c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1fa1;

    // 0x1803f1fa9: call qword ptr [rax + 0x60]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1fac;

    // 0x4a48: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
