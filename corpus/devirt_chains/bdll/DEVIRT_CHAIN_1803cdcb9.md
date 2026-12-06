# Devirtualized pseudocode — chain bdll_1803cdcb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cdcb9` |
| seed | `0xd25fa95b6e0d4aa9` |
| insns_emulated | `1008` |
| expected_insns | `916` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 904 |
| raw mem_writes | 1023 |
| stmts after lifting | 1927 |
| constant-only writes before fold | 1372 |
| constant-only writes after fold  | 1372 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 682 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xd0589e8bae0541ea
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v4605 + v2887)
    t2 = (v6713 - v6715)
    t3 = (v6748 - v4068)
    t4 = (v6774 + v6766)
    t5 = (v7024 - v7026)
    t6 = (v7583 * v7581)
    t7 = (v7589 >> 0x20)
    t8 = (v7598 >> 0x3c)
    t9 = (v7591 >> (zext<64>(extract<7:0>(v7600)) & 0x3f))
   t10 = (v7607 ^ v7585)
   t11 = (v7614 * v7581)
   t12 = (v7621 ^ v7579)
   t13 = (v7632 * v7625)
   t14 = (v7638 ^ v7634)
   t15 = (v7625 * v7655)
   t16 = (v7661 ^ v7657)
   t17 = (v7680 * v7577)
   t18 = extract<127:64>((zext<?>(v7680) * 0x768af46a))
   t19 = extract<63:0>(bvudiv(concat(v7683, v7682), 0x0))
   t20 = extract<63:0>(bvurem(concat(v7683, v7682), 0x0))
   t21 = extract<63:56>(v2059)
   t22 = extract<55:48>(v2059)
   t23 = extract<47:40>(v2059)
   t24 = extract<39:32>(v2059)
   t25 = extract<31:24>(v2059)
   t26 = extract<23:16>(v2059)
   t27 = extract<15:8>(v2059)
   t28 = extract<63:56>(v2050)
   t29 = extract<55:48>(v2050)
   t30 = extract<47:40>(v2050)
   t31 = extract<39:32>(v2050)
   t32 = extract<31:24>(v2050)
   t33 = extract<23:16>(v2050)
   t34 = extract<15:8>(v2050)
   t35 = extract<63:56>(v2056)
   t36 = extract<55:48>(v2056)
   t37 = extract<47:40>(v2056)
   t38 = extract<39:32>(v2056)
   t39 = extract<31:24>(v2056)
   t40 = extract<23:16>(v2056)
   t41 = extract<15:8>(v2056)
   t42 = extract<63:56>(v2048)
   t43 = extract<55:48>(v2048)
   t44 = extract<47:40>(v2048)
   t45 = extract<39:32>(v2048)
   t46 = extract<31:24>(v2048)
   t47 = extract<23:16>(v2048)
   t48 = extract<15:8>(v2048)
   t49 = extract<63:56>(v2049)
   t50 = extract<55:48>(v2049)
   t51 = extract<47:40>(v2049)
   t52 = extract<39:32>(v2049)
   t53 = extract<31:24>(v2049)
   t54 = extract<23:16>(v2049)
   t55 = extract<15:8>(v2049)
   t56 = extract<63:56>(v2055)
   t57 = extract<55:48>(v2055)
   t58 = extract<47:40>(v2055)
   t59 = extract<39:32>(v2055)
   t60 = extract<31:24>(v2055)
   t61 = extract<23:16>(v2055)
   t62 = extract<15:8>(v2055)
   t63 = extract<63:56>(v2054)
   t64 = extract<55:48>(v2054)
   t65 = extract<47:40>(v2054)
   t66 = extract<39:32>(v2054)
   t67 = extract<31:24>(v2054)
   t68 = extract<23:16>(v2054)
   t69 = extract<15:8>(v2054)
   t70 = extract<63:56>(v2051)
   t71 = extract<55:48>(v2051)
   t72 = extract<47:40>(v2051)
   t73 = extract<39:32>(v2051)
   t74 = extract<31:24>(v2051)
   t75 = extract<23:16>(v2051)
   t76 = extract<15:8>(v2051)
   t77 = extract<63:56>(v2247)
   t78 = extract<55:48>(v2247)
   t79 = extract<47:40>(v2247)
   t80 = extract<39:32>(v2247)
   t81 = extract<31:24>(v2247)
   t82 = extract<23:16>(v2247)
   t83 = extract<15:8>(v2247)
   t84 = extract<63:56>(v2058)
   t85 = extract<55:48>(v2058)
   t86 = extract<47:40>(v2058)
   t87 = extract<39:32>(v2058)
   t88 = extract<31:24>(v2058)
   t89 = extract<23:16>(v2058)
   t90 = extract<15:8>(v2058)
   t91 = extract<63:56>(v2053)
   t92 = extract<55:48>(v2053)
   t93 = extract<47:40>(v2053)
   t94 = extract<39:32>(v2053)
   t95 = extract<31:24>(v2053)
   t96 = extract<23:16>(v2053)
   t97 = extract<15:8>(v2053)
   t98 = extract<63:56>(v2057)
   t99 = extract<55:48>(v2057)
  t100 = extract<47:40>(v2057)
  t101 = extract<39:32>(v2057)
  t102 = extract<31:24>(v2057)
  t103 = extract<23:16>(v2057)
  t104 = extract<15:8>(v2057)
  t105 = extract<63:56>(v2803)
  t106 = extract<55:48>(v2803)
  t107 = extract<47:40>(v2803)
  t108 = extract<39:32>(v2803)
  t109 = extract<31:24>(v2803)
  t110 = extract<23:16>(v2803)
  t111 = extract<15:8>(v2803)
  t112 = extract<63:56>(v2818)
  t113 = extract<55:48>(v2818)
  t114 = extract<47:40>(v2818)
  t115 = extract<39:32>(v2818)
  t116 = extract<31:24>(v2818)
  t117 = extract<23:16>(v2818)
  t118 = extract<15:8>(v2818)
  t119 = extract<63:56>(v2831)
  t120 = extract<55:48>(v2831)
  t121 = extract<47:40>(v2831)
  t122 = extract<39:32>(v2831)
  t123 = extract<31:24>(v2831)
  t124 = extract<23:16>(v2831)
  t125 = extract<15:8>(v2831)
  t126 = extract<63:56>(v2846)
  t127 = extract<55:48>(v2846)
  t128 = extract<47:40>(v2846)
  t129 = extract<39:32>(v2846)
  t130 = extract<31:24>(v2846)
  t131 = extract<23:16>(v2846)
  t132 = extract<15:8>(v2846)
  t133 = extract<63:56>(v2861)
  t134 = extract<55:48>(v2861)
  t135 = extract<47:40>(v2861)
  t136 = extract<39:32>(v2861)
  t137 = extract<31:24>(v2861)
  t138 = extract<23:16>(v2861)
  t139 = extract<15:8>(v2861)
  t140 = extract<63:56>(v2887)
  t141 = extract<55:48>(v2887)
  t142 = extract<47:40>(v2887)
  t143 = extract<39:32>(v2887)
  t144 = extract<31:24>(v2887)
  t145 = extract<23:16>(v2887)
  t146 = extract<15:8>(v2887)
  t147 = extract<63:56>(v6729)
  t148 = extract<55:48>(v6729)
  t149 = extract<47:40>(v6729)
  t150 = extract<39:32>(v6729)
  t151 = extract<31:24>(v6729)
  t152 = extract<23:16>(v6729)
  t153 = extract<15:8>(v6729)
  t154 = extract<63:56>(v7505)
  t155 = extract<55:48>(v7505)
  t156 = extract<47:40>(v7505)
  t157 = extract<39:32>(v7505)
  t158 = extract<31:24>(v7505)
  t159 = extract<23:16>(v7505)
  t160 = extract<15:8>(v7505)
  t161 = extract<63:56>(v7463)
  t162 = extract<55:48>(v7463)
  t163 = extract<47:40>(v7463)
  t164 = extract<39:32>(v7463)
  t165 = extract<31:24>(v7463)
  t166 = extract<23:16>(v7463)
  t167 = extract<15:8>(v7463)
  t168 = extract<63:56>(v7497)
  t169 = extract<55:48>(v7497)
  t170 = extract<47:40>(v7497)
  t171 = extract<39:32>(v7497)
  t172 = extract<31:24>(v7497)
  t173 = extract<23:16>(v7497)
  t174 = extract<15:8>(v7497)
  t175 = (v7491 & v7640)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801fb0ad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c9dd63: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c9dd6c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c9dd76: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180c9dd7b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c9dd88: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c9dd98: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180c9dda0: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180c9ddb0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c9ddb8: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180c9ddc8: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180c9ddd5: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180c9dde2: mov rbp, qword ptr [r12 + 0x198]
    rbp = v2731;

    // 0x180c9de01: mov rdi, r10
    rdi = v2902;

    // 0x180c9de04: mov rbx, r10
    rbx = v2902;

    // 0x180c9de1d: or r9, rdi
    r9 = v2919;

    // 0x180c9de20: mov rdx, rbx
    rdx = v2928;

    // 0x180c9de42: or rdi, rax
    rdi = v3010;

    // 0x180c9de6a: mov r11, rbx
    r11 = v2928;

    // 0x180c9de85: or r10, r11
    r10 = v3065;

    // 0x180c9de88: mov r9, rbx
    r9 = v2928;

    // 0x180c9dea7: or rdx, r9
    rdx = v3154;

    // 0x180c9deb1: add rdx, rdi
    rdx = v3026;

    // 0x180c9ded8: mov r11, rax
    r11 = v3226;

    // 0x180c9deec: mov r9, rbx
    r9 = v2928;

    // 0x180c9df02: add rdi, r9
    rdi = v3266;

    // 0x180c9df3c: mov r14, rbx
    r14 = v2928;

    // 0x180c9df57: or rsi, r14
    rsi = v3337;

    // 0x180c9df5a: mov r10, rbx
    r10 = v2928;

    // 0x180c9df81: add r9, rsi
    r9 = v3435;

    // 0x180c9df84: add rdx, rdi
    rdx = v3187;

    // 0x180c9df87: sub r9, rdi
    r9 = v3450;

    // 0x180c9dfb8: add rsi, rdi
    rsi = v3476;

    // 0x180c9dfec: sub rdi, r10
    rdi = v3562;

    // 0x180c9dfff: add rsi, r10
    rsi = v3588;

    // 0x180c9e013: add rdi, r14
    rdi = v3606;

    // 0x180c9e048: mov r9, rdi
    r9 = v3669;

    // 0x180c9e07a: mov r10, rdi
    r10 = v3711;

    // 0x180c9e085: mov rdi, rdx
    rdi = v3643;

    // 0x180c9e093: mov rdx, r9
    rdx = v3677;

    // 0x180c9e09a: sub rdi, rdx
    rdi = v3734;

    // 0x180c9e0b4: sub r9, rsi
    r9 = v3784;

    // 0x180c9e0c4: add rdx, r10
    rdx = v3719;

    // 0x180c9e0c7: add rdx, rsi
    rdx = v3814;

    // 0x180c9e0ce: add rdx, rdi
    rdx = v3822;

    // 0x180c9e102: add rcx, rdx
    rcx = v3855;

    // 0x180c9e136: sub rdx, rsi
    rdx = v3941;

    // 0x180c9e151: add rcx, rsi
    rcx = v3978;

    // 0x180c9e158: mov r10, rax
    r10 = v3324;

    // 0x180c9e15b: add rcx, rdi
    rcx = v3986;

    // 0x180c9e17b: mov rsi, rax
    rsi = v4010;

    // 0x180c9e18b: mov r9, rax
    r9 = v4038;

    // 0x180c9e1a3: mov rax, rsi
    rax = v4034;

    // 0x180c9e1eb: mov rdx, r9
    rdx = v4046;

    // 0x180c9e1f2: sub rsi, rdx
    rsi = v4080;

    // 0x180c9e1f9: sub rdi, rdx
    rdi = v4129;

    // 0x180c9e1fc: sub rdi, rsi
    rdi = v4166;

    // 0x180c9e214: add rdx, r9
    rdx = v4184;

    // 0x180c9e217: add rdx, rsi
    rdx = v4203;

    // 0x180c9e21e: add rdx, rdi
    rdx = v4211;

    // 0x180c9e25d: add rdi, rcx
    rdi = v4246;

    // 0x180c9e291: sub rcx, rdx
    rcx = v4332;

    // 0x180c9e2a4: add rdi, rdx
    rdi = v4358;

    // 0x180c9e2ab: mov rax, r10
    rax = v3998;

    // 0x180c9e2ae: add rdi, rsi
    rdi = v4366;

    // 0x180c9e2df: add rcx, rdx
    rcx = v4390;

    // 0x180c9e323: sub rdx, rsi
    rdx = v4498;

    // 0x180c9e333: add rsi, rcx
    rsi = v4428;

    // 0x180c9e34c: add r9, r10
    r9 = v4534;

    // 0x180c9e37d: add r15, rcx
    r15 = v4567;

    // 0x180c9e3b1: sub rcx, rdx
    rcx = v4653;

    // 0x180c9e3c1: add r15, qword ptr [rsp + 8]
    r15 = t1;

    // 0x180c9e3c6: add r15, rdx
    r15 = v4679;

    // 0x180c9e3cd: add r15, rsi
    r15 = v4687;

    // 0x180c9e3da: mov r10, rbx
    r10 = v2928;

    // 0x180c9e3dd: xor r10, rdx
    r10 = v4707;

    // 0x180c9e3e4: mov rcx, r10
    rcx = v4718;

    // 0x180c9e3eb: mov rsi, r10
    rsi = v4718;

    // 0x180c9e3f2: shr rsi, cl
    rsi = v4733;

    // 0x180c9e407: mov r12, rbx
    r12 = v2928;

    // 0x180c9e40a: mov rax, rbx
    rax = v2928;

    // 0x180c9e40d: xor r12, r14
    r12 = v4754;

    // 0x180c9e414: mov rcx, r12
    rcx = v4778;

    // 0x180c9e41b: mov r10, r12
    r10 = v4778;

    // 0x180c9e43d: xor rbx, r14
    rbx = v4829;

    // 0x180c9e444: mov rcx, rbx
    rcx = v4838;

    // 0x180c9e44b: mov r12, rbx
    r12 = v4838;

    // 0x180c9e483: mov r14, rax
    r14 = v4769;

    // 0x180c9e48b: xor r14, rsi
    r14 = v4904;

    // 0x180c9e492: mov rcx, r14
    rcx = v4926;

    // 0x180c9e499: mov r12, r14
    r12 = v4926;

    // 0x180c9e4cd: mov r14, rax
    r14 = v4769;

    // 0x180c9e4d0: xor r14, rbx
    r14 = v4998;

    // 0x180c9e4d7: mov rcx, r14
    rcx = v5009;

    // 0x180c9e4de: mov r12, r14
    r12 = v5009;

    // 0x180c9e51c: mov r8, qword ptr [rsp + 0x48]
    r8 = v2874;

    // 0x180c9e521: mov r10, r8
    r10 = v5090;

    // 0x180c9e524: xor r10, rdi
    r10 = v5088;

    // 0x180c9e52b: mov rcx, r10
    rcx = v5101;

    // 0x180c9e532: mov r9, r10
    r9 = v5101;

    // 0x180c9e554: mov rdi, r8
    rdi = v5090;

    // 0x180c9e557: xor rdi, rsi
    rdi = v5159;

    // 0x180c9e55e: mov rcx, rdi
    rcx = v5170;

    // 0x180c9e565: mov r10, rdi
    r10 = v5170;

    // 0x180c9e58e: sub rdi, rdx
    rdi = v5234;

    // 0x180c9e5b4: mov r10, r8
    r10 = v5090;

    // 0x180c9e5b7: xor r10, rsi
    r10 = v5274;

    // 0x180c9e5be: mov rcx, r10
    rcx = v5285;

    // 0x180c9e5c5: mov rbx, r10
    rbx = v5285;

    // 0x180c9e605: mov rsi, r8
    rsi = v5090;

    // 0x180c9e608: xor rsi, rax
    rsi = v5376;

    // 0x180c9e60f: mov rcx, rsi
    rcx = v5387;

    // 0x180c9e616: mov r10, rsi
    r10 = v5387;

    // 0x180c9e64d: mov rsi, r8
    rsi = v5090;

    // 0x180c9e650: xor rsi, rax
    rsi = v5462;

    // 0x180c9e657: mov rcx, rsi
    rcx = v5473;

    // 0x180c9e65e: mov r8, rsi
    r8 = v5473;

    // 0x180c9e67a: add rdi, rdx
    rdi = v5210;

    // 0x180c9e67d: mov rax, r8
    rax = v5513;

    // 0x180c9e680: sub rax, rdi
    rax = v5539;

    // 0x180c9e690: mov rax, qword ptr [rsp + 8]
    rax = v2887;

    // 0x180c9e695: mov rcx, qword ptr [rax]
    rcx = v3834;

    // 0x180c9e6b3: mov rsi, rcx
    rsi = v5561;

    // 0x180c9e6b6: mov r8, rcx
    r8 = v5561;

    // 0x180c9e6c0: mov rcx, rsi
    rcx = v5607;

    // 0x180c9e6c7: mov rdx, rsi
    rdx = v5607;

    // 0x180c9e6d1: add r10, rdi
    r10 = v5531;

    // 0x180c9e6e5: mov rdi, r8
    rdi = v5598;

    // 0x180c9e6ef: mov rcx, rdi
    rcx = v5666;

    // 0x180c9e6f6: mov rax, rdi
    rax = v5666;

    // 0x180c9e717: mov rbx, rcx
    rbx = v5715;

    // 0x180c9e729: mov rsi, r8
    rsi = v5598;

    // 0x180c9e72c: mov r9, r8
    r9 = v5598;

    // 0x180c9e736: mov rcx, rsi
    rcx = v5748;

    // 0x180c9e73d: mov rdi, rsi
    rdi = v5748;

    // 0x180c9e76e: mov r8, r11
    r8 = v3228;

    // 0x180c9e77e: sub r11, r10
    r11 = v5839;

    // 0x180c9e790: mov rcx, rbx
    rcx = v5722;

    // 0x180c9e7a3: mov rdi, r9
    rdi = v5739;

    // 0x180c9e7b5: mov rcx, rdi
    rcx = v5899;

    // 0x180c9e7bc: mov rbx, rdi
    rbx = v5899;

    // 0x180c9e7ee: mov r14, rsi
    r14 = v5968;

    // 0x180c9e800: mov rdi, r9
    rdi = v5739;

    // 0x180c9e80a: mov rcx, rdi
    rcx = v5999;

    // 0x180c9e811: mov rdx, rdi
    rdx = v5999;

    // 0x180c9e818: shr rdx, cl
    rdx = v6014;

    // 0x180c9e825: sub rdx, r10
    rdx = v6039;

    // 0x180c9e828: sub rdx, r11
    rdx = v6046;

    // 0x180c9e835: mov r9, qword ptr [rsp + 0x78]
    r9 = v4769;

    // 0x180c9e83a: mov rbx, r9
    rbx = v6064;

    // 0x180c9e83d: xor rbx, rsi
    rbx = v6062;

    // 0x180c9e844: mov rcx, rbx
    rcx = v6075;

    // 0x180c9e84b: mov rdi, rbx
    rdi = v6075;

    // 0x180c9e873: mov rsi, r9
    rsi = v6064;

    // 0x180c9e876: xor rsi, rdx
    rsi = v6125;

    // 0x180c9e87d: mov rcx, rsi
    rcx = v6136;

    // 0x180c9e884: mov rbx, rsi
    rbx = v6136;

    // 0x180c9e8a2: mov r13, r9
    r13 = v6064;

    // 0x180c9e8a5: xor r13, rdx
    r13 = v6183;

    // 0x180c9e8ac: mov rcx, r13
    rcx = v6194;

    // 0x180c9e8b3: mov rsi, r13
    rsi = v6194;

    // 0x180c9e8e5: mov r14, qword ptr [rsp + 0x10]
    r14 = v4378;

    // 0x180c9e8fa: add rdx, r10
    rdx = v5636;

    // 0x180c9e907: sub rsi, rdx
    rsi = v6295;

    // 0x180c9e91e: mov rax, r9
    rax = v6064;

    // 0x180c9e921: xor rax, rbp
    rax = v6318;

    // 0x180c9e928: mov rcx, rax
    rcx = v6329;

    // 0x180c9e92f: mov r13, rax
    r13 = v6329;

    // 0x180c9e97b: xor r9, rbx
    r9 = v6410;

    // 0x180c9e982: mov rcx, r9
    rcx = v6419;

    // 0x180c9e989: mov rbp, r9
    rbp = v6419;

    // 0x180c9e99d: mov rcx, rbp
    rcx = v6459;

    // 0x180c9e9a0: sub rcx, r10
    rcx = v6466;

    // 0x180c9e9a3: sub rcx, r11
    rcx = v6468;

    // 0x180c9e9a6: sub rcx, r8
    rcx = v6476;

    // 0x180c9e9a9: sub rcx, rsi
    rcx = v6484;

    // 0x180c9e9b9: add rdx, qword ptr [rsp + 0x50]
    rdx = v2790;

    // 0x180c9e9be: add rdx, rsi
    rdx = v6510;

    // 0x180c9e9d2: add rcx, rdi
    rcx = v6528;

    // 0x180c9e9d5: mov r9, rcx
    r9 = v6540;

    // 0x180c9e9e2: mov r8, qword ptr [rsp + 0x18]
    r8 = v2803;

    // 0x180c9e9e7: sub r8, rax
    r8 = v6568;

    // 0x180c9ea23: mov rsi, r8
    rsi = v6570;

    // 0x180c9ea2f: add rsi, rax
    rsi = v6395;

    // 0x180c9ea32: mov rdx, qword ptr [rsp + 0x20]
    rdx = v2673;

    // 0x180c9ea3e: mov rax, qword ptr [rsp + 0xf8]
    rax = v2818;

    // 0x180c9ea46: mov rsi, qword ptr [rsp + 0xf0]
    rsi = v2861;

    // 0x180c9ea4e: sub rax, rsi
    rax = t2;

    // 0x180c9ea55: add rax, rsi
    rax = v6715;

    // 0x180c9ea5c: mov rax, qword ptr [rsp + 0x100]
    rax = v2831;

    // 0x180c9ea64: sub rax, qword ptr [rsp + 0x98]
    rax = t3;

    // 0x180c9ea6c: mov r11, qword ptr [rsp + 0xa0]
    r11 = v4038;

    // 0x180c9ea74: mov rcx, qword ptr [rsp + 0x38]
    rcx = v5216;

    // 0x180c9ea7d: sub rax, r11
    rax = v6750;

    // 0x180c9ea8a: add rdi, rax
    rdi = t4;

    // 0x180c9eaa7: add r13, r8
    r13 = v6790;

    // 0x180c9eaae: sub r8, r13
    r8 = v6786;

    // 0x180c9eabb: add r9, r8
    r9 = v6812;

    // 0x180c9eabe: mov rdx, qword ptr [rsp + 8]
    rdx = v5572;

    // 0x180c9eac7: sub r8, r9
    r8 = v6804;

    // 0x180c9ead4: add r10, r8
    r10 = v6836;

    // 0x180c9ead7: mov rax, qword ptr [rsp + 0x88]
    rax = v5849;

    // 0x180c9eae3: sub r8, r10
    r8 = v6828;

    // 0x180c9eaf0: add rbx, r8
    rbx = v6860;

    // 0x180c9eaf3: mov rsi, qword ptr [rsp + 0x68]
    rsi = v5968;

    // 0x180c9eafc: or rsi, rax
    rsi = v6846;

    // 0x180c9eaff: mov rax, r11
    rax = v6762;

    // 0x180c9eb02: mov r12, qword ptr [rsp + 0xc8]
    r12 = v4080;

    // 0x180c9eb0a: sub r12, r11
    r12 = v6885;

    // 0x180c9eb0d: mov rcx, qword ptr [rsp + 0xc0]
    rcx = v4129;

    // 0x180c9eb15: sub rcx, r11
    rcx = v6895;

    // 0x180c9eb18: add rax, qword ptr [rsp + 0xb8]
    rax = v4184;

    // 0x180c9eb24: sub r12, rdx
    r12 = v6887;

    // 0x180c9eb27: sub rcx, rdx
    rcx = v6897;

    // 0x180c9eb2a: sub rdi, rdx
    rdi = v6776;

    // 0x180c9eb2d: add rax, rdx
    rax = v6905;

    // 0x180c9eb34: sub rcx, r12
    rcx = v6925;

    // 0x180c9eb37: sub rdi, r12
    rdi = v6933;

    // 0x180c9eb3a: add rax, r12
    rax = v6941;

    // 0x180c9eb3d: mov r14, qword ptr [rsp + 0x70]
    r14 = v6272;

    // 0x180c9eb46: sub rdi, rcx
    rdi = v6961;

    // 0x180c9eb49: add rax, rcx
    rax = v6969;

    // 0x180c9eb50: add rax, rdi
    rax = v6991;

    // 0x180c9eb53: mov rcx, qword ptr [rsp + 0x20]
    rcx = v2673;

    // 0x180c9eb5f: mov rdi, qword ptr [rsp + 0x108]
    rdi = v2846;

    // 0x180c9eb67: mov rax, qword ptr [rsp + 0x80]
    rax = v5739;

    // 0x180c9eb6f: sub rdi, rax
    rdi = t5;

    // 0x180c9eb78: add rdi, rax
    rdi = v7026;

    // 0x180c9eb82: mov r12, qword ptr [rsp + 0xd8]
    r12 = v3669;

    // 0x180c9eb9a: add rdx, qword ptr [rsp + 0x48]
    rdx = v7065;

    // 0x180c9eb9f: mov rdi, qword ptr [rsp + 8]
    rdi = v5572;

    // 0x180c9eba4: mov rax, qword ptr [rsp + 0xe0]
    rax = v3734;

    // 0x180c9ebac: sub rax, r12
    rax = v7077;

    // 0x180c9ebb6: mov rcx, qword ptr [rsp + 0xb0]
    rcx = v4438;

    // 0x180c9ebc1: sub rcx, rdi
    rcx = v7101;

    // 0x180c9ebdd: sub rax, rdi
    rax = v7131;

    // 0x180c9ebe0: sub rax, r11
    rax = v7139;

    // 0x180c9ebf0: add r12, qword ptr [rsp + 0xe8]
    r12 = v3711;

    // 0x180c9ebf8: sub rdx, rdi
    rdx = v7087;

    // 0x180c9ebfb: add r12, rdi
    r12 = v7165;

    // 0x180c9ebfe: sub rdx, r11
    rdx = v7173;

    // 0x180c9ec01: add r12, r11
    r12 = v7181;

    // 0x180c9ec08: sub rdx, rsi
    rdx = v7189;

    // 0x180c9ec0b: add r12, rsi
    r12 = v7197;

    // 0x180c9ec12: add r12, rdx
    r12 = v7217;

    // 0x180c9ec15: mov r11, qword ptr [rsp + 0x20]
    r11 = v2673;

    // 0x180c9ec21: mov rax, qword ptr [rsp + 0x90]
    rax = v5513;

    // 0x180c9ec4f: add rsi, rdx
    rsi = v7280;

    // 0x180c9ec59: mov r12, r11
    r12 = v7237;

    // 0x180c9ec6c: sub r8, rbx
    r8 = v6852;

    // 0x180c9ec79: add rsi, r8
    rsi = v7327;

    // 0x180c9ec80: sub r8, rsi
    r8 = v7319;

    // 0x180c9ec8d: add rdi, r8
    rdi = v7349;

    // 0x180c9ec94: add rdx, qword ptr [rsp + 0xd0]
    rdx = v2816;

    // 0x180c9ec9c: add rdx, r13
    rdx = v7363;

    // 0x180c9ec9f: add rdx, r9
    rdx = v7371;

    // 0x180c9eca2: add rdx, r10
    rdx = v7379;

    // 0x180c9eca5: add rdx, rbx
    rdx = v7387;

    // 0x180c9eca8: add rdx, rsi
    rdx = v7395;

    // 0x180c9ecab: add rdx, rdi
    rdx = v7403;

    // 0x180c9ecc7: pop rbp
    rbp = v2057;

    // 0x1803b2da3: mov rsp, r12
    rsp = v7311;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6681;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6729;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7003;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7040;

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
    rsi = v2058;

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
    rax = v7229;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7479;

    // 0x18014a178: mov rax, rcx
    rax = v7477;

    // 0x18014a185: mov rsi, rcx
    rsi = v7477;

    // 0x18014a188: imul rsi, r11
    rsi = t6;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7585;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t7;

    // 0x18014a193: mov rcx, rsi
    rcx = v7585;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t8;

    // 0x18014a19a: shr rdx, cl
    rdx = t9;

    // 0x18014a19d: xor rdx, rsi
    rdx = t10;

    // 0x18014a1a0: imul rdx, r11
    rdx = t11;

    // 0x18014a1a4: xor rdx, rax
    rdx = t12;

    // 0x18014a1b1: imul rax, rdx
    rax = t13;

    // 0x18014a1bf: xor rcx, rax
    rcx = t14;

    // 0x18014a1d1: imul rdx, rax
    rdx = t15;

    // 0x18014a1df: xor rsi, rdx
    rsi = t16;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7640;

    // 0x18014a1ea: mov rax, r11
    rax = v7670;

    // 0x18014a1ed: mul r10
    rax = t17;
    rdx = t18;

    // 0x18014a1f0: div r8
    rax = t19;
    rdx = t20;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t21;
    *(uint8_t*)0x7fff001fee4e = t22;
    *(uint8_t*)0x7fff001fee4d = t23;
    *(uint8_t*)0x7fff001fee4c = t24;
    *(uint8_t*)0x7fff001fee4b = t25;
    *(uint8_t*)0x7fff001fee4a = t26;
    *(uint8_t*)0x7fff001fee49 = t27;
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
    *(uint8_t*)0x7fff001fee7f = t28;
    *(uint8_t*)0x7fff001fee7e = t29;
    *(uint8_t*)0x7fff001fee7d = t30;
    *(uint8_t*)0x7fff001fee7c = t31;
    *(uint8_t*)0x7fff001fee7b = t32;
    *(uint8_t*)0x7fff001fee7a = t33;
    *(uint8_t*)0x7fff001fee79 = t34;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t35;
    *(uint8_t*)0x7fff001fee26 = t36;
    *(uint8_t*)0x7fff001fee25 = t37;
    *(uint8_t*)0x7fff001fee24 = t38;
    *(uint8_t*)0x7fff001fee23 = t39;
    *(uint8_t*)0x7fff001fee22 = t40;
    *(uint8_t*)0x7fff001fee21 = t41;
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
    *(uint8_t*)0x7fff001feebf = t42;
    *(uint8_t*)0x7fff001feebe = t43;
    *(uint8_t*)0x7fff001feebd = t44;
    *(uint8_t*)0x7fff001feebc = t45;
    *(uint8_t*)0x7fff001feebb = t46;
    *(uint8_t*)0x7fff001feeba = t47;
    *(uint8_t*)0x7fff001feeb9 = t48;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t49;
    *(uint8_t*)0x7fff001feec6 = t50;
    *(uint8_t*)0x7fff001feec5 = t51;
    *(uint8_t*)0x7fff001feec4 = t52;
    *(uint8_t*)0x7fff001feec3 = t53;
    *(uint8_t*)0x7fff001feec2 = t54;
    *(uint8_t*)0x7fff001feec1 = t55;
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
    *(uint8_t*)0x7fff001feee7 = t56;
    *(uint8_t*)0x7fff001feee6 = t57;
    *(uint8_t*)0x7fff001feee5 = t58;
    *(uint8_t*)0x7fff001feee4 = t59;
    *(uint8_t*)0x7fff001feee3 = t60;
    *(uint8_t*)0x7fff001feee2 = t61;
    *(uint8_t*)0x7fff001feee1 = t62;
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
    *(uint8_t*)0x7fff001feeff = t63;
    *(uint8_t*)0x7fff001feefe = t64;
    *(uint8_t*)0x7fff001feefd = t65;
    *(uint8_t*)0x7fff001feefc = t66;
    *(uint8_t*)0x7fff001feefb = t67;
    *(uint8_t*)0x7fff001feefa = t68;
    *(uint8_t*)0x7fff001feef9 = t69;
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
    *(uint8_t*)0x7fff001fef0f = t70;
    *(uint8_t*)0x7fff001fef0e = t71;
    *(uint8_t*)0x7fff001fef0d = t72;
    *(uint8_t*)0x7fff001fef0c = t73;
    *(uint8_t*)0x7fff001fef0b = t74;
    *(uint8_t*)0x7fff001fef0a = t75;
    *(uint8_t*)0x7fff001fef09 = t76;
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
    *(uint8_t*)0x7fff001fef37 = t77;
    *(uint8_t*)0x7fff001fef36 = t78;
    *(uint8_t*)0x7fff001fef35 = t79;
    *(uint8_t*)0x7fff001fef34 = t80;
    *(uint8_t*)0x7fff001fef33 = t81;
    *(uint8_t*)0x7fff001fef32 = t82;
    *(uint8_t*)0x7fff001fef31 = t83;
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
    *(uint8_t*)0x7fff001fef67 = t84;
    *(uint8_t*)0x7fff001fef66 = t85;
    *(uint8_t*)0x7fff001fef65 = t86;
    *(uint8_t*)0x7fff001fef64 = t87;
    *(uint8_t*)0x7fff001fef63 = t88;
    *(uint8_t*)0x7fff001fef62 = t89;
    *(uint8_t*)0x7fff001fef61 = t90;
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
    *(uint8_t*)0x7fff001fef7f = t91;
    *(uint8_t*)0x7fff001fef7e = t92;
    *(uint8_t*)0x7fff001fef7d = t93;
    *(uint8_t*)0x7fff001fef7c = t94;
    *(uint8_t*)0x7fff001fef7b = t95;
    *(uint8_t*)0x7fff001fef7a = t96;
    *(uint8_t*)0x7fff001fef79 = t97;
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
    *(uint8_t*)0x7fff001fefbf = t98;
    *(uint8_t*)0x7fff001fefbe = t99;
    *(uint8_t*)0x7fff001fefbd = t100;
    *(uint8_t*)0x7fff001fefbc = t101;
    *(uint8_t*)0x7fff001fefbb = t102;
    *(uint8_t*)0x7fff001fefba = t103;
    *(uint8_t*)0x7fff001fefb9 = t104;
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

    // 0x1803cdcd0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801fb0be: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801fb0cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c9dd5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t98;
    *(uint8_t*)0x7fff001fee36 = t99;
    *(uint8_t*)0x7fff001fee35 = t100;
    *(uint8_t*)0x7fff001fee34 = t101;
    *(uint8_t*)0x7fff001fee33 = t102;
    *(uint8_t*)0x7fff001fee32 = t103;
    *(uint8_t*)0x7fff001fee31 = t104;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c9dd67: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fed77 = 0x61;
    *(uint8_t*)0x7fff001fed76 = 0x3e;
    *(uint8_t*)0x7fff001fed75 = 0xfb;
    *(uint8_t*)0x7fff001fed74 = 0xd3;
    *(uint8_t*)0x7fff001fed73 = 0xc1;
    *(uint8_t*)0x7fff001fed72 = 0x12;
    *(uint8_t*)0x7fff001fed71 = 0x53;
    *(uint64_t*)0x7fff001fed70 = v2790;

    // 0x180c9dd71: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed3f = t105;
    *(uint8_t*)0x7fff001fed3e = t106;
    *(uint8_t*)0x7fff001fed3d = t107;
    *(uint8_t*)0x7fff001fed3c = t108;
    *(uint8_t*)0x7fff001fed3b = t109;
    *(uint8_t*)0x7fff001fed3a = t110;
    *(uint8_t*)0x7fff001fed39 = t111;
    *(uint64_t*)0x7fff001fed38 = v2803;

    // 0x180c9dd80: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fee1f = t112;
    *(uint8_t*)0x7fff001fee1e = t113;
    *(uint8_t*)0x7fff001fee1d = t114;
    *(uint8_t*)0x7fff001fee1c = t115;
    *(uint8_t*)0x7fff001fee1b = t116;
    *(uint8_t*)0x7fff001fee1a = t117;
    *(uint8_t*)0x7fff001fee19 = t118;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x180c9dd90: mov qword ptr [rsp + 0x100], rax
    *(uint8_t*)0x7fff001fee27 = t119;
    *(uint8_t*)0x7fff001fee26 = t120;
    *(uint8_t*)0x7fff001fee25 = t121;
    *(uint8_t*)0x7fff001fee24 = t122;
    *(uint8_t*)0x7fff001fee23 = t123;
    *(uint8_t*)0x7fff001fee22 = t124;
    *(uint8_t*)0x7fff001fee21 = t125;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x180c9dda8: mov qword ptr [rsp + 0x108], rax
    *(uint8_t*)0x7fff001fee2f = t126;
    *(uint8_t*)0x7fff001fee2e = t127;
    *(uint8_t*)0x7fff001fee2d = t128;
    *(uint8_t*)0x7fff001fee2c = t129;
    *(uint8_t*)0x7fff001fee2b = t130;
    *(uint8_t*)0x7fff001fee2a = t131;
    *(uint8_t*)0x7fff001fee29 = t132;
    *(uint64_t*)0x7fff001fee28 = v2846;

    // 0x180c9ddc0: mov qword ptr [rsp + 0xf0], rdx
    *(uint8_t*)0x7fff001fee17 = t133;
    *(uint8_t*)0x7fff001fee16 = t134;
    *(uint8_t*)0x7fff001fee15 = t135;
    *(uint8_t*)0x7fff001fee14 = t136;
    *(uint8_t*)0x7fff001fee13 = t137;
    *(uint8_t*)0x7fff001fee12 = t138;
    *(uint8_t*)0x7fff001fee11 = t139;
    *(uint64_t*)0x7fff001fee10 = v2861;

    // 0x180c9ddd0: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2874;

    // 0x180c9dddd: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fed2f = t140;
    *(uint8_t*)0x7fff001fed2e = t141;
    *(uint8_t*)0x7fff001fed2d = t142;
    *(uint8_t*)0x7fff001fed2c = t143;
    *(uint8_t*)0x7fff001fed2b = t144;
    *(uint8_t*)0x7fff001fed2a = t145;
    *(uint8_t*)0x7fff001fed29 = t146;
    *(uint64_t*)0x7fff001fed28 = v2887;

    // 0x180c9de11: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x18;

    // 0x180c9de27: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c9de52: cmp rbp, rdx
    *(bytes<0>*)<sym> = 0xf3cb27858f214fae;

    // 0x180c9de77: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180c9de8f: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c9debe: cmp rbp, rdi
    *(bytes<0>*)<sym> = 0xd12530e6d2901b35;

    // 0x180c9dec1: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed27 = 0x1;

    // 0x180c9ded2: cmp rbp, rdi
    *(bytes<0>*)<sym> = 0xd12530e6d2901b36;

    // 0x180c9def3: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c9df13: cmp rbp, r9
    *(bytes<0>*)<sym> = 0x4332bdb5833fb017;

    // 0x180c9df16: setb byte ptr [rsp + 6]
    *(uint8_t*)0x7fff001fed26 = 0x1;

    // 0x180c9df27: cmp rbp, r9
    *(bytes<0>*)<sym> = 0x4332bdb5833fb018;

    // 0x180c9df49: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180c9df61: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c9e01a: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x8;
    *(uint64_t*)0x18 = v3618;

    // 0x180c9e04b: mov qword ptr [rsp + 0xd8], rdi
    *(uint8_t*)0x7fff001fedff = 0x68;
    *(uint8_t*)0x7fff001fedfe = 0x85;
    *(uint8_t*)0x7fff001fedfd = 0xfe;
    *(uint8_t*)0x7fff001fedfc = 0x75;
    *(uint8_t*)0x7fff001fedfb = 0x99;
    *(uint8_t*)0x7fff001fedfa = 0x88;
    *(uint8_t*)0x7fff001fedf9 = 0xd6;
    *(uint64_t*)0x7fff001fedf8 = v3669;

    // 0x180c9e07d: mov qword ptr [rsp + 0xe8], rdi
    *(uint8_t*)0x7fff001fee0f = 0x3;
    *(uint8_t*)0x7fff001fee0e = 0x15;
    *(uint8_t*)0x7fff001fee0d = 0xb1;
    *(uint8_t*)0x7fff001fee0c = 0x7b;
    *(uint8_t*)0x7fff001fee0b = 0x8e;
    *(uint8_t*)0x7fff001fee0a = 0x79;
    *(uint8_t*)0x7fff001fee09 = 0x9b;
    *(uint64_t*)0x7fff001fee08 = v3711;

    // 0x180c9e08b: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fee07 = 0x6d;
    *(uint8_t*)0x7fff001fee06 = 0x43;
    *(uint8_t*)0x7fff001fee05 = 0x28;
    *(uint8_t*)0x7fff001fee04 = 0xf;
    *(uint8_t*)0x7fff001fee03 = 0xd3;
    *(uint8_t*)0x7fff001fee02 = 0x2f;
    *(uint8_t*)0x7fff001fee01 = 0x8a;
    *(uint64_t*)0x7fff001fee00 = v3734;

    // 0x180c9e0d1: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7 = 0x3;
    *(uint8_t*)0x6 = 0x15;
    *(uint8_t*)0x5 = 0xb1;
    *(uint8_t*)0x4 = 0x7b;
    *(uint8_t*)0x3 = 0x8e;
    *(uint8_t*)0x2 = 0x79;
    *(uint8_t*)0x1 = 0x9b;
    *(uint64_t*)0x0 = v3834;

    // 0x180c9e146: mov qword ptr [rsp + 0xd0], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v2816;

    // 0x180c9e18e: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001fedc7 = 0x9b;
    *(uint8_t*)0x7fff001fedc6 = 0x89;
    *(uint8_t*)0x7fff001fedc5 = 0x89;
    *(uint8_t*)0x7fff001fedc4 = 0xae;
    *(uint8_t*)0x7fff001fedc3 = 0x9;
    *(uint8_t*)0x7fff001fedc2 = 0xe4;
    *(uint8_t*)0x7fff001fedc1 = 0xc2;
    *(uint64_t*)0x7fff001fedc0 = v4038;

    // 0x180c9e1b6: mov qword ptr [rsp + 0xc8], rsi
    *(uint8_t*)0x7fff001fedef = 0x7e;
    *(uint8_t*)0x7fff001fedee = 0xcf;
    *(uint8_t*)0x7fff001feded = 0x2b;
    *(uint8_t*)0x7fff001fedec = 0xca;
    *(uint8_t*)0x7fff001fedeb = 0x26;
    *(uint8_t*)0x7fff001fedea = 0xfe;
    *(uint8_t*)0x7fff001fede9 = 0x9f;
    *(uint64_t*)0x7fff001fede8 = v4080;

    // 0x180c9e1ce: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fedbf = 0x55;
    *(uint8_t*)0x7fff001fedbe = 0x8e;
    *(uint8_t*)0x7fff001fedbd = 0x59;
    *(uint8_t*)0x7fff001fedbc = 0x7;
    *(uint8_t*)0x7fff001fedbb = 0xd8;
    *(uint8_t*)0x7fff001fedba = 0x7a;
    *(uint8_t*)0x7fff001fedb9 = 0xbf;
    *(uint64_t*)0x7fff001fedb8 = v4068;

    // 0x180c9e1e3: mov qword ptr [rsp + 0xc0], rdi
    *(uint8_t*)0x7fff001fede7 = 0xb8;
    *(uint8_t*)0x7fff001fede6 = 0x6a;
    *(uint8_t*)0x7fff001fede5 = 0xd7;
    *(uint8_t*)0x7fff001fede4 = 0x13;
    *(uint8_t*)0x7fff001fede3 = 0xf7;
    *(uint8_t*)0x7fff001fede2 = 0xa0;
    *(uint8_t*)0x7fff001fede1 = 0xcf;
    *(uint64_t*)0x7fff001fede0 = v4129;

    // 0x180c9e20c: mov qword ptr [rsp + 0xb8], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x76;
    *(uint8_t*)0x7fff001fedda = 0x8a;
    *(uint8_t*)0x7fff001fedd9 = 0xf4;
    *(uint64_t*)0x7fff001fedd8 = v4184;

    // 0x180c9e22b: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x180320a0f = 0x0;
    *(uint8_t*)0x180320a0e = 0x0;
    *(uint8_t*)0x180320a0d = 0x0;
    *(uint8_t*)0x180320a0c = 0x0;
    *(uint8_t*)0x180320a0b = 0x76;
    *(uint8_t*)0x180320a0a = 0x8a;
    *(uint8_t*)0x180320a09 = 0xf4;
    *(uint64_t*)0x180320a08 = v4223;

    // 0x180c9e2ef: mov qword ptr [rsp + 0xb0], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x68;
    *(uint8_t*)0x7fff001fedd6 = 0x2b;
    *(uint8_t*)0x7fff001fedd5 = 0x2e;
    *(uint8_t*)0x7fff001fedd4 = 0xc2;
    *(uint8_t*)0x7fff001fedd3 = 0xaf;
    *(uint8_t*)0x7fff001fedd2 = 0xed;
    *(uint8_t*)0x7fff001fedd1 = 0x99;
    *(uint64_t*)0x7fff001fedd0 = v4438;

    // 0x180c9e318: mov qword ptr [rsp + 0xa8], rdx
    *(uint8_t*)0x7fff001fedcf = 0xbb;
    *(uint8_t*)0x7fff001fedce = 0x36;
    *(uint8_t*)0x7fff001fedcd = 0xde;
    *(uint8_t*)0x7fff001fedcc = 0x2f;
    *(uint8_t*)0x7fff001fedcb = 0x93;
    *(uint8_t*)0x7fff001fedca = 0xc3;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4480;

    // 0x180c9e347: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed30 = v4378;

    // 0x180c9e402: mov qword ptr [rsp + 0x20], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x180c9e486: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4769;

    // 0x180c9e4f2: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x180320a17 = 0x0;
    *(uint8_t*)0x180320a16 = 0x0;
    *(uint8_t*)0x180320a15 = 0x0;
    *(uint8_t*)0x180320a14 = 0x0;
    *(uint8_t*)0x180320a13 = 0x3a;
    *(uint8_t*)0x180320a12 = 0x23;
    *(uint8_t*)0x180320a11 = 0x37;
    *(uint64_t*)0x180320a10 = v4557;

    // 0x180c9e50c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x828ceab73aa1a412;

    // 0x180c9e53e: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5130;

    // 0x180c9e57f: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5216;

    // 0x180c9e5a4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9ed908d23a3adce;

    // 0x180c9e5d5: mov dword ptr [rsp + 0x30], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180c9e5ef: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaeb4504724255985;

    // 0x180c9e5f7: mov dword ptr [rsp + 0x2c], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x180c9e636: cmp r10, rax
    *(bytes<0>*)<sym> = 0x442b38d8dfce2f91;

    // 0x180c9e63f: mov dword ptr [rsp + 0x34], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x180c9e672: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fedb7 = 0xd0;
    *(uint8_t*)0x7fff001fedb6 = 0xfe;
    *(uint8_t*)0x7fff001fedb5 = 0x79;
    *(uint8_t*)0x7fff001fedb4 = 0x45;
    *(uint8_t*)0x7fff001fedb3 = 0x27;
    *(uint8_t*)0x7fff001fedb2 = 0xf8;
    *(uint8_t*)0x7fff001fedb1 = 0x7a;
    *(uint64_t*)0x7fff001fedb0 = v5513;

    // 0x180c9e6a0: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5572;

    // 0x180c9e71a: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fed7f = 0x1c;
    *(uint8_t*)0x7fff001fed7e = 0x4f;
    *(uint8_t*)0x7fff001fed7d = 0xa0;
    *(uint8_t*)0x7fff001fed7c = 0x1d;
    *(uint8_t*)0x7fff001fed7b = 0xbb;
    *(uint8_t*)0x7fff001fed7a = 0xa1;
    *(uint8_t*)0x7fff001fed79 = 0x82;
    *(uint64_t*)0x7fff001fed78 = v5715;

    // 0x180c9e75e: mov qword ptr [rsp + 0x60], rdx
    *(uint8_t*)0x7fff001fed87 = 0xee;
    *(uint8_t*)0x7fff001fed86 = 0x55;
    *(uint8_t*)0x7fff001fed85 = 0xcd;
    *(uint8_t*)0x7fff001fed84 = 0xac;
    *(uint8_t*)0x7fff001fed83 = 0xc1;
    *(uint8_t*)0x7fff001fed82 = 0x74;
    *(uint8_t*)0x7fff001fed81 = 0xac;
    *(uint64_t*)0x7fff001fed80 = v5797;

    // 0x180c9e768: mov byte ptr [rsp + 5], cl
    *(uint8_t*)0x7fff001fed25 = 0xc;

    // 0x180c9e784: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5849;

    // 0x180c9e7a6: mov qword ptr [rsp + 0x80], r9
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0x15;
    *(uint8_t*)0x7fff001feda5 = 0xb1;
    *(uint8_t*)0x7fff001feda4 = 0x7b;
    *(uint8_t*)0x7fff001feda3 = 0x8e;
    *(uint8_t*)0x7fff001feda2 = 0x79;
    *(uint8_t*)0x7fff001feda1 = 0x9b;
    *(uint64_t*)0x7fff001feda0 = v5739;

    // 0x180c9e7f1: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5968;

    // 0x180c9e8f1: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6272;

    // 0x180c9e950: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3697c29e7c3a92eb;

    // 0x180c9e9d8: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fed37 = 0x6a;
    *(uint8_t*)0x7fff001fed36 = 0xac;
    *(uint8_t*)0x7fff001fed35 = 0xaf;
    *(uint8_t*)0x7fff001fed34 = 0xf0;
    *(uint8_t*)0x7fff001fed33 = 0x86;
    *(uint8_t*)0x7fff001fed32 = 0xb6;
    *(uint8_t*)0x7fff001fed31 = 0x53;
    *(uint64_t*)0x7fff001fed30 = v6540;

    // 0x180c9ea2a: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6657;

    // 0x180c9ea37: mov qword ptr [rdx], r9
    *(uint8_t*)0x7fff001fee47 = 0x6a;
    *(uint8_t*)0x7fff001fee46 = 0xac;
    *(uint8_t*)0x7fff001fee45 = 0xaf;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0x86;
    *(uint8_t*)0x7fff001fee42 = 0xb6;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v6548;

    // 0x180c9ea3a: mov qword ptr [rdx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6681;

    // 0x180c9ea58: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t147;
    *(uint8_t*)0x7fff001feebe = t148;
    *(uint8_t*)0x7fff001feebd = t149;
    *(uint8_t*)0x7fff001feebc = t150;
    *(uint8_t*)0x7fff001feebb = t151;
    *(uint8_t*)0x7fff001feeba = t152;
    *(uint8_t*)0x7fff001feeb9 = t153;
    *(uint64_t*)0x7fff001feeb8 = v6729;

    // 0x180c9eb58: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x76;
    *(uint8_t*)0x7fff001feec2 = 0x8a;
    *(uint8_t*)0x7fff001feec1 = 0xf4;
    *(uint64_t*)0x7fff001feec0 = v7003;

    // 0x180c9eb7b: mov qword ptr [rcx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x3;
    *(uint8_t*)0x7fff001fef0e = 0x15;
    *(uint8_t*)0x7fff001fef0d = 0xb1;
    *(uint8_t*)0x7fff001fef0c = 0x7b;
    *(uint8_t*)0x7fff001fef0b = 0x8e;
    *(uint8_t*)0x7fff001fef0a = 0x79;
    *(uint8_t*)0x7fff001fef09 = 0x9b;
    *(uint64_t*)0x7fff001fef08 = v7040;

    // 0x180c9ec1a: mov qword ptr [r11 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x3;
    *(uint8_t*)0x7fff001fefb6 = 0x15;
    *(uint8_t*)0x7fff001fefb5 = 0xb1;
    *(uint8_t*)0x7fff001fefb4 = 0x7b;
    *(uint8_t*)0x7fff001fefb3 = 0x8e;
    *(uint8_t*)0x7fff001fefb2 = 0x79;
    *(uint8_t*)0x7fff001fefb1 = 0x9b;
    *(uint64_t*)0x7fff001fefb0 = v7229;

    // 0x180c9ec52: mov qword ptr [r11 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x7f;
    *(uint8_t*)0x7fff001fefde = 0xd3;
    *(uint8_t*)0x7fff001fefdd = 0xce;
    *(uint8_t*)0x7fff001fefdc = 0xb9;
    *(uint8_t*)0x7fff001fefdb = 0x7f;
    *(uint8_t*)0x7fff001fefda = 0x58;
    *(uint8_t*)0x7fff001fefd9 = 0xab;
    *(uint64_t*)0x7fff001fefd8 = v7292;

    // 0x1803b2da6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2dab;

    // 0x1803b2db3: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2db8;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t154;
    *(uint8_t*)0x7fff001feff6 = t155;
    *(uint8_t*)0x7fff001feff5 = t156;
    *(uint8_t*)0x7fff001feff4 = t157;
    *(uint8_t*)0x7fff001feff3 = t158;
    *(uint8_t*)0x7fff001feff2 = t159;
    *(uint8_t*)0x7fff001feff1 = t160;
    *(uint64_t*)0x7fff001feff0 = v7505;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t161;
    *(uint8_t*)0x7fff001fefee = t162;
    *(uint8_t*)0x7fff001fefed = t163;
    *(uint8_t*)0x7fff001fefec = t164;
    *(uint8_t*)0x7fff001fefeb = t165;
    *(uint8_t*)0x7fff001fefea = t166;
    *(uint8_t*)0x7fff001fefe9 = t167;
    *(uint64_t*)0x7fff001fefe8 = v7463;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t168;
    *(uint8_t*)0x7fff001fefe6 = t169;
    *(uint8_t*)0x7fff001fefe5 = t170;
    *(uint8_t*)0x7fff001fefe4 = t171;
    *(uint8_t*)0x7fff001fefe3 = t172;
    *(uint8_t*)0x7fff001fefe2 = t173;
    *(uint8_t*)0x7fff001fefe1 = t174;
    *(uint64_t*)0x7fff001fefe0 = v7497;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7491;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t175;
```
