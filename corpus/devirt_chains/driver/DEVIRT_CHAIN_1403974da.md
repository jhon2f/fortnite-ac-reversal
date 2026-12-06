# Devirtualized pseudocode — chain driver_1403974da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403974da` |
| seed | `0xf9c5fbd0989a301f` |
| insns_emulated | `10000` |
| expected_insns | `1636` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8fb6f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1504 |
| raw mem_writes | 18009 |
| stmts after lifting | 19513 |
| constant-only writes before fold | 18843 |
| constant-only writes after fold  | 18843 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 18144 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8fb71
```

## CSE common sub-expressions

```
    t1 = (v2946 + v2938)
    t2 = (v2938 + v2049)
    t3 = (v9751 * v9753)
    t4 = (v9785 * v9753)
    t5 = (v9753 * v9765)
    t6 = (v9787 + v2818)
    t7 = (v9773 + v9839)
    t8 = (v9811 - v9839)
    t9 = (v9803 - v9839)
   t10 = (v10989 + v10979)
   t11 = (v11175 + v10979)
   t12 = extract<63:56>(v2048)
   t13 = extract<55:48>(v2048)
   t14 = extract<47:40>(v2048)
   t15 = extract<39:32>(v2048)
   t16 = extract<31:24>(v2048)
   t17 = extract<23:16>(v2048)
   t18 = extract<15:8>(v2048)
   t19 = extract<63:56>(v2050)
   t20 = extract<55:48>(v2050)
   t21 = extract<47:40>(v2050)
   t22 = extract<39:32>(v2050)
   t23 = extract<31:24>(v2050)
   t24 = extract<23:16>(v2050)
   t25 = extract<15:8>(v2050)
   t26 = extract<63:56>(v2054)
   t27 = extract<55:48>(v2054)
   t28 = extract<47:40>(v2054)
   t29 = extract<39:32>(v2054)
   t30 = extract<31:24>(v2054)
   t31 = extract<23:16>(v2054)
   t32 = extract<15:8>(v2054)
   t33 = extract<63:56>(v2058)
   t34 = extract<55:48>(v2058)
   t35 = extract<47:40>(v2058)
   t36 = extract<39:32>(v2058)
   t37 = extract<31:24>(v2058)
   t38 = extract<23:16>(v2058)
   t39 = extract<15:8>(v2058)
   t40 = extract<63:56>(v2056)
   t41 = extract<55:48>(v2056)
   t42 = extract<47:40>(v2056)
   t43 = extract<39:32>(v2056)
   t44 = extract<31:24>(v2056)
   t45 = extract<23:16>(v2056)
   t46 = extract<15:8>(v2056)
   t47 = extract<63:56>(v2051)
   t48 = extract<55:48>(v2051)
   t49 = extract<47:40>(v2051)
   t50 = extract<39:32>(v2051)
   t51 = extract<31:24>(v2051)
   t52 = extract<23:16>(v2051)
   t53 = extract<15:8>(v2051)
   t54 = extract<63:56>(v2053)
   t55 = extract<55:48>(v2053)
   t56 = extract<47:40>(v2053)
   t57 = extract<39:32>(v2053)
   t58 = extract<31:24>(v2053)
   t59 = extract<23:16>(v2053)
   t60 = extract<15:8>(v2053)
   t61 = extract<63:56>(v2055)
   t62 = extract<55:48>(v2055)
   t63 = extract<47:40>(v2055)
   t64 = extract<39:32>(v2055)
   t65 = extract<31:24>(v2055)
   t66 = extract<23:16>(v2055)
   t67 = extract<15:8>(v2055)
   t68 = extract<63:56>(v2057)
   t69 = extract<55:48>(v2057)
   t70 = extract<47:40>(v2057)
   t71 = extract<39:32>(v2057)
   t72 = extract<31:24>(v2057)
   t73 = extract<23:16>(v2057)
   t74 = extract<15:8>(v2057)
   t75 = extract<63:56>(v2403)
   t76 = extract<55:48>(v2403)
   t77 = extract<47:40>(v2403)
   t78 = extract<39:32>(v2403)
   t79 = extract<31:24>(v2403)
   t80 = extract<23:16>(v2403)
   t81 = extract<15:8>(v2403)
   t82 = extract<63:56>(v2059)
   t83 = extract<55:48>(v2059)
   t84 = extract<47:40>(v2059)
   t85 = extract<39:32>(v2059)
   t86 = extract<31:24>(v2059)
   t87 = extract<23:16>(v2059)
   t88 = extract<15:8>(v2059)
   t89 = extract<63:56>(v2049)
   t90 = extract<55:48>(v2049)
   t91 = extract<47:40>(v2049)
   t92 = extract<39:32>(v2049)
   t93 = extract<31:24>(v2049)
   t94 = extract<23:16>(v2049)
   t95 = extract<15:8>(v2049)
   t96 = extract<63:56>(v2805)
   t97 = extract<55:48>(v2805)
   t98 = extract<47:40>(v2805)
   t99 = extract<39:32>(v2805)
  t100 = extract<31:24>(v2805)
  t101 = extract<23:16>(v2805)
  t102 = extract<15:8>(v2805)
  t103 = extract<63:56>(v2831)
  t104 = extract<55:48>(v2831)
  t105 = extract<47:40>(v2831)
  t106 = extract<39:32>(v2831)
  t107 = extract<31:24>(v2831)
  t108 = extract<23:16>(v2831)
  t109 = extract<15:8>(v2831)
  t110 = extract<63:56>(v2948)
  t111 = extract<55:48>(v2948)
  t112 = extract<47:40>(v2948)
  t113 = extract<39:32>(v2948)
  t114 = extract<31:24>(v2948)
  t115 = extract<23:16>(v2948)
  t116 = extract<15:8>(v2948)
  t117 = extract<63:56>(v2967)
  t118 = extract<55:48>(v2967)
  t119 = extract<47:40>(v2967)
  t120 = extract<39:32>(v2967)
  t121 = extract<31:24>(v2967)
  t122 = extract<23:16>(v2967)
  t123 = extract<15:8>(v2967)
  t124 = extract<63:56>(v2999)
  t125 = extract<55:48>(v2999)
  t126 = extract<47:40>(v2999)
  t127 = extract<39:32>(v2999)
  t128 = extract<31:24>(v2999)
  t129 = extract<23:16>(v2999)
  t130 = extract<15:8>(v2999)
  t131 = extract<63:56>(v9843)
  t132 = extract<55:48>(v9843)
  t133 = extract<47:40>(v9843)
  t134 = extract<39:32>(v9843)
  t135 = extract<31:24>(v9843)
  t136 = extract<23:16>(v9843)
  t137 = extract<15:8>(v9843)
  t138 = extract<63:56>(v9862)
  t139 = extract<55:48>(v9862)
  t140 = extract<47:40>(v9862)
  t141 = extract<39:32>(v9862)
  t142 = extract<31:24>(v9862)
  t143 = extract<23:16>(v9862)
  t144 = extract<15:8>(v9862)
  t145 = extract<63:56>(v10929)
  t146 = extract<55:48>(v10929)
  t147 = extract<47:40>(v10929)
  t148 = extract<39:32>(v10929)
  t149 = extract<31:24>(v10929)
  t150 = extract<23:16>(v10929)
  t151 = extract<15:8>(v10929)
  t152 = extract<63:56>(v10993)
  t153 = extract<55:48>(v10993)
  t154 = extract<47:40>(v10993)
  t155 = extract<39:32>(v10993)
  t156 = extract<31:24>(v10993)
  t157 = extract<23:16>(v10993)
  t158 = extract<15:8>(v10993)
  t159 = extract<63:56>(v11070)
  t160 = extract<55:48>(v11070)
  t161 = extract<47:40>(v11070)
  t162 = extract<39:32>(v11070)
  t163 = extract<31:24>(v11070)
  t164 = extract<23:16>(v11070)
  t165 = extract<15:8>(v11070)
  t166 = extract<63:56>(v11101)
  t167 = extract<55:48>(v11101)
  t168 = extract<47:40>(v11101)
  t169 = extract<39:32>(v11101)
  t170 = extract<31:24>(v11101)
  t171 = extract<23:16>(v11101)
  t172 = extract<15:8>(v11101)
  t173 = extract<63:56>(v11179)
  t174 = extract<55:48>(v11179)
  t175 = extract<47:40>(v11179)
  t176 = extract<39:32>(v11179)
  t177 = extract<31:24>(v11179)
  t178 = extract<23:16>(v11179)
  t179 = extract<15:8>(v11179)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f79aa7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140afb9e6: mov rbp, rsp
    rbp = v2770;

    // 0x140afb9f0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140afb9fb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140afba13: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140afba1f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140afba27: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140afba4e: mov rsi, rdx
    rsi = v2874;

    // 0x140afba58: mov rcx, rdx
    rcx = v2878;

    // 0x140afba5b: mov r8, rdx
    r8 = v2878;

    // 0x140afba6e: imul rdx, rsi
    rdx = v2894;

    // 0x140afba72: mov rdi, rsi
    rdi = v2876;

    // 0x140afba99: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140afba9e: add rcx, rax
    rcx = t1;

    // 0x140afbaa8: add rax, qword ptr [r12 + 0x170]
    rax = t2;

    // 0x140afbab7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140afbac6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140afbad5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140afbaff: mov rcx, r8
    rcx = v2882;

    // 0x140afbb12: imul rdx, rsi
    rdx = v3061;

    // 0x140afbb33: mov rcx, r8
    rcx = v2882;

    // 0x140afbb36: mov rbx, r8
    rbx = v2882;

    // 0x140afbb49: imul rdx, rdi
    rdx = v3108;

    // 0x140afbb6a: mov rcx, r8
    rcx = v2882;

    // 0x140afbb7d: mov r8, rdi
    r8 = v2906;

    // 0x140afbb80: imul r9, rdi
    r9 = v3153;

    // 0x140afbb94: mov rcx, rbx
    rcx = v3096;

    // 0x140afbba7: imul rdi, r8
    rdi = v3196;

    // 0x140afbbbb: mov rcx, rbx
    rcx = v3096;

    // 0x140afbbce: imul r11, r8
    r11 = v3237;

    // 0x140afbbe9: mov rcx, rbx
    rcx = v3277;

    // 0x140afbc0d: mov r15, r14
    r15 = v2844;

    // 0x140afbc46: mov rax, rbx
    rax = v3277;

    // 0x140afbc59: imul rcx, r8
    rcx = v3409;

    // 0x140afbc7c: mov rax, rbx
    rax = v3277;

    // 0x140afbc8f: imul rcx, r8
    rcx = v3491;

    // 0x140afbca9: mov rbx, rdx
    rbx = v3130;

    // 0x140afbcb6: mov r15, r14
    r15 = v3532;

    // 0x140afbcc3: mov rax, qword ptr [rbp - 0x10]
    rax = v3297;

    // 0x140afbcc7: imul rax, r8
    rax = v3585;

    // 0x140afbcf1: mov rdx, rsi
    rdx = v3083;

    // 0x140afbdf2: mov rax, qword ptr [rbp - 8]
    rax = v3328;

    // 0x140afbdf6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3587;

    // 0x140afbdfa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3358;

    // 0x140afbe24: mov rax, qword ptr [rbp - 0xd0]
    rax = v3130;

    // 0x140afbe30: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3083;

    // 0x140afbe3a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3532;

    // 0x140afbe4c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3758;

    // 0x140afbefc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2846;

    // 0x140afbf03: mov rax, qword ptr [rbp - 0x20]
    rax = v3277;

    // 0x140afbf17: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4418;

    // 0x140afbf45: mov rax, qword ptr [rbp - 8]
    rax = v3328;

    // 0x140afbf56: mov rax, qword ptr [rbp - 0x58]
    rax = v3828;

    // 0x140afbf60: mov r8, rax
    r8 = v4504;

    // 0x140afc029: mov rax, qword ptr [rbp - 0x58]
    rax = v3828;

    // 0x140afc034: mov rax, qword ptr [rbp - 0x48]
    rax = v4498;

    // 0x140afc0f0: mov rax, qword ptr [rbp - 0x20]
    rax = v3277;

    // 0x140afc104: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5186;

    // 0x140afc114: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3843;

    // 0x140afc11d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3027;

    // 0x140afc126: mov rdi, rdx
    rdi = v5225;

    // 0x140afc133: mov r15, rsi
    r15 = v5229;

    // 0x140afc1eb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3027;

    // 0x140afc29a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2846;

    // 0x140afc2a1: mov rax, qword ptr [rbp - 0x20]
    rax = v3277;

    // 0x140afc2b5: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5885;

    // 0x140afc2ba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3326;

    // 0x140afc2f3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3858;

    // 0x140afc300: mov r9, rax
    r9 = v5962;

    // 0x140afc311: mov r10, rsi
    r10 = v5968;

    // 0x140afc3c8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3858;

    // 0x140afc3d6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5962;

    // 0x140afc451: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3440;

    // 0x140afc47f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2846;

    // 0x140afc4a3: imul r8, qword ptr [rbp - 0x18]
    r8 = v6617;

    // 0x140afc50a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3511;

    // 0x140afc517: mov rax, qword ptr [rbp - 0x20]
    rax = v3277;

    // 0x140afc51e: sub rax, rcx
    rax = v6743;

    // 0x140afc521: mov rdx, rax
    rdx = v6751;

    // 0x140afc535: add r8, rcx
    r8 = v6771;

    // 0x140afc53c: add r8, rax
    r8 = v6779;

    // 0x140afc548: mov r9, qword ptr [rbp - 0x60]
    r9 = v3012;

    // 0x140afc54c: mov r10, r9
    r10 = v6812;

    // 0x140afc571: mov r12, r11
    r12 = v6857;

    // 0x140afc583: add r12, rax
    r12 = v6870;

    // 0x140afc58d: mov rdx, rsi
    rdx = v6893;

    // 0x140afc594: add rdx, r12
    rdx = v6885;

    // 0x140afc5d3: mov rcx, rdx
    rcx = v6906;

    // 0x140afc638: mov r10, qword ptr [rbp - 0x60]
    r10 = v3012;

    // 0x140afc662: mov rsi, rdi
    rsi = v6923;

    // 0x140afc67e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4438;

    // 0x140afc6e9: mov r8, rax
    r8 = v7434;

    // 0x140afc6f0: mov r13, qword ptr [rbp - 0x60]
    r13 = v3012;

    // 0x140afc6f4: mov rcx, r13
    rcx = v7454;

    // 0x140afc705: mov rax, rcx
    rax = v7458;

    // 0x140afc70b: mov rsi, rax
    rsi = v7469;

    // 0x140afc720: mov r12, qword ptr [rbp - 0x10]
    r12 = v6839;

    // 0x140afc72b: imul r11, qword ptr [rbp - 0x18]
    r11 = v7500;

    // 0x140afc74a: add rax, rsi
    rax = v7474;

    // 0x140afc759: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5206;

    // 0x140afc793: mov rsi, rax
    rsi = v7522;

    // 0x140afc79e: mov r9, rax
    r9 = v7522;

    // 0x140afc7d2: mov r14, rax
    r14 = v7522;

    // 0x140afc84e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6646;

    // 0x140afc859: add rax, rcx
    rax = v7937;

    // 0x140afc866: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3843;

    // 0x140afc86d: mov rdi, rsi
    rdi = v7961;

    // 0x140afc870: xor rdi, rdx
    rdi = v7959;

    // 0x140afc877: mov rcx, rdi
    rcx = v7972;

    // 0x140afc87e: mov r10, rdi
    r10 = v7972;

    // 0x140afc892: mov r9, rsi
    r9 = v7961;

    // 0x140afc895: mov r11, rsi
    r11 = v7961;

    // 0x140afc898: xor r9, r8
    r9 = v8001;

    // 0x140afc89f: mov rcx, r9
    rcx = v8014;

    // 0x140afc8a6: mov rsi, r9
    rsi = v8014;

    // 0x140afc8c8: mov r8, r11
    r8 = v8005;

    // 0x140afc8cb: xor r8, rdi
    r8 = v8065;

    // 0x140afc8d2: mov rcx, r8
    rcx = v8076;

    // 0x140afc8d9: mov rdx, r8
    rdx = v8076;

    // 0x140afc8f7: mov r8, r11
    r8 = v8005;

    // 0x140afc8fa: xor r8, rdi
    r8 = v8123;

    // 0x140afc901: mov rcx, r8
    rcx = v8134;

    // 0x140afc908: mov r9, r8
    r9 = v8134;

    // 0x140afc960: mov r9, r11
    r9 = v8005;

    // 0x140afc963: xor r9, r8
    r9 = v8243;

    // 0x140afc96a: mov rcx, r9
    rcx = v8254;

    // 0x140afc971: mov r10, r9
    r10 = v8254;

    // 0x140afc998: mov r10, rsi
    r10 = v8318;

    // 0x140afc9a5: mov r9, r13
    r9 = v7454;

    // 0x140afc9a8: xor r9, rsi
    r9 = v8322;

    // 0x140afc9af: mov rcx, r9
    rcx = v8333;

    // 0x140afc9b6: mov r8, r9
    r8 = v8333;

    // 0x140afc9ca: mov r11, qword ptr [rbp - 0x78]
    r11 = v5907;

    // 0x140afc9d8: mov r11, r10
    r11 = v8375;

    // 0x140afc9f0: mov r9, r13
    r9 = v7454;

    // 0x140afc9f3: xor r9, rdi
    r9 = v8406;

    // 0x140afc9fa: mov rcx, r9
    rcx = v8417;

    // 0x140afca01: mov rsi, r9
    rsi = v8417;

    // 0x140afca1f: mov r9, r13
    r9 = v7454;

    // 0x140afca22: xor r9, rdi
    r9 = v8464;

    // 0x140afca29: mov rcx, r9
    rcx = v8475;

    // 0x140afca30: mov r10, r9
    r10 = v8475;

    // 0x140afca62: mov r9, qword ptr [rbp - 0x18]
    r9 = v3161;

    // 0x140afca69: mov r11, qword ptr [rbp - 0x30]
    r11 = v2846;

    // 0x140afca7a: sub rdi, rdx
    rdi = v8557;

    // 0x140afca85: imul rdi, r10
    rdi = v8559;

    // 0x140afca9c: mov r9, r13
    r9 = v7454;

    // 0x140afca9f: xor r9, r8
    r9 = v8600;

    // 0x140afcaa6: mov rcx, r9
    rcx = v8611;

    // 0x140afcaad: mov r10, r9
    r10 = v8611;

    // 0x140afcad5: mov r10, r8
    r10 = v8675;

    // 0x140afcae2: mov r9, r13
    r9 = v7454;

    // 0x140afcae5: xor r9, r8
    r9 = v8679;

    // 0x140afcaec: mov rcx, r9
    rcx = v8690;

    // 0x140afcaf3: mov r15, r9
    r15 = v8690;

    // 0x140afcb15: add rdi, rdx
    rdi = v8580;

    // 0x140afcb18: mov rcx, r15
    rcx = v8750;

    // 0x140afcb2f: add r12, rdi
    r12 = v8768;

    // 0x140afcb3c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2818;

    // 0x140afcb43: mov rdi, r10
    rdi = v8810;

    // 0x140afcb4d: mov rcx, rdi
    rcx = v8821;

    // 0x140afcb54: mov rdx, rdi
    rdx = v8821;

    // 0x140afcb6b: mov r9, r10
    r9 = v8810;

    // 0x140afcb75: mov rcx, r9
    rcx = v8868;

    // 0x140afcb7c: mov rdi, r9
    rdi = v8868;

    // 0x140afcb9e: mov r8, r10
    r8 = v8810;

    // 0x140afcba1: mov r15, r10
    r15 = v8810;

    // 0x140afcbab: mov rcx, r8
    rcx = v8932;

    // 0x140afcbb2: mov r9, r8
    r9 = v8932;

    // 0x140afcbe3: mov r10, r11
    r10 = v8548;

    // 0x140afcbe6: mov r11, r14
    r11 = v7945;

    // 0x140afcc16: mov r8, r15
    r8 = v8923;

    // 0x140afcc20: mov rcx, r8
    rcx = v9057;

    // 0x140afcc27: mov r9, r8
    r9 = v9057;

    // 0x140afcc3b: mov r14, qword ptr [rbp - 0x38]
    r14 = v6791;

    // 0x140afcc6b: mov r11, rcx
    r11 = v9142;

    // 0x140afcc7c: mov rdi, r15
    rdi = v8923;

    // 0x140afcc86: mov rcx, rdi
    rcx = v9173;

    // 0x140afcc8d: mov rsi, rdi
    rsi = v9173;

    // 0x140afcca4: sub rsi, rbx
    rsi = v9220;

    // 0x140afccb1: mov r8, r13
    r8 = v7454;

    // 0x140afccb4: xor r8, rdi
    r8 = v9236;

    // 0x140afccbb: mov rcx, r8
    rcx = v9247;

    // 0x140afccc2: mov rdx, r8
    rdx = v9247;

    // 0x140afccc9: shr rdx, cl
    rdx = v9262;

    // 0x140afccea: mov r8, r13
    r8 = v7454;

    // 0x140afcced: xor r8, rdi
    r8 = v9297;

    // 0x140afccf4: mov rcx, r8
    rcx = v9308;

    // 0x140afccfb: mov rsi, r8
    rsi = v9308;

    // 0x140afcd19: mov r8, r13
    r8 = v7454;

    // 0x140afcd1c: xor r8, rdi
    r8 = v9355;

    // 0x140afcd23: mov rcx, r8
    rcx = v9366;

    // 0x140afcd2a: mov r9, r8
    r9 = v9366;

    // 0x140afcd5c: mov rdi, r10
    rdi = v8999;

    // 0x140afcd5f: mov r11, qword ptr [rbp - 0x88]
    r11 = v6715;

    // 0x140afcd75: add rdi, r12
    rdi = v8800;

    // 0x140afcd9a: mov r10, r13
    r10 = v7454;

    // 0x140afcd9d: xor r10, rsi
    r10 = v9492;

    // 0x140afcda4: mov rcx, r10
    rcx = v9503;

    // 0x140afcdab: mov r14, r10
    r14 = v9503;

    // 0x140afcdd5: mov r11, rsi
    r11 = v9574;

    // 0x140afcde2: mov r14, r13
    r14 = v7454;

    // 0x140afcde5: xor r14, r10
    r14 = v9578;

    // 0x140afcdec: mov rcx, r14
    rcx = v9589;

    // 0x140afcdf3: mov rsi, r14
    rsi = v9589;

    // 0x140afce12: mov rcx, rsi
    rcx = v9649;

    // 0x140afce18: sub rcx, rbx
    rcx = v9658;

    // 0x140afce1b: sub rcx, rax
    rcx = v9666;

    // 0x140afce1e: sub rcx, r8
    rcx = v9674;

    // 0x140afce35: add rdi, r8
    rdi = v9700;

    // 0x140afce49: add rcx, rax
    rcx = v9718;

    // 0x140afce5e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x140afce65: imul rcx, r15
    rcx = t3;

    // 0x140afce69: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8375;

    // 0x140afce7b: mov r8, rdx
    r8 = v9761;

    // 0x140afce82: add r8, rcx
    r8 = v9755;

    // 0x140afce8d: imul r13, r15
    r13 = t4;

    // 0x140afce91: imul r15, rdi
    r15 = t5;

    // 0x140afce95: add r13, qword ptr [rbp - 0xa8]
    r13 = t6;

    // 0x140afce9c: add r13, rdx
    r13 = v9795;

    // 0x140afce9f: add r15, rdx
    r15 = v9791;

    // 0x140afcea2: mov rax, qword ptr [rbp - 0x18]
    rax = v9020;

    // 0x140afceaa: mov rax, r13
    rax = v9803;

    // 0x140afcead: imul rax, qword ptr [rbp - 8]
    rax = v9837;

    // 0x140afceb2: add r8, rax
    r8 = t7;

    // 0x140afcebc: sub r15, rax
    r15 = t8;

    // 0x140afcec6: sub r13, rax
    r13 = t9;

    // 0x140afcec9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3828;

    // 0x140afcecd: mov rax, rcx
    rax = v9889;

    // 0x140afced0: mov r12, qword ptr [rbp - 0x50]
    r12 = v3027;

    // 0x140afced4: add rax, r12
    rax = v9893;

    // 0x140afced9: mov r10, rcx
    r10 = v9889;

    // 0x140afcedc: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3083;

    // 0x140afcee6: add rdx, rdx
    rdx = v9909;

    // 0x140afcee9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3130;

    // 0x140afcef0: mov rcx, r9
    rcx = v9924;

    // 0x140afcef3: add rcx, r11
    rcx = v9907;

    // 0x140afcf08: mov r14, r9
    r14 = v9924;

    // 0x140afcf18: mov r9, qword ptr [rbp - 0x98]
    r9 = v3858;

    // 0x140afcf22: add r10, r10
    r10 = v9995;

    // 0x140afcf2e: mov r10, r9
    r10 = v9993;

    // 0x140afcf42: add rcx, rcx
    rcx = v10038;

    // 0x140afcf49: mov r9, qword ptr [rbp - 0x90]
    r9 = v3843;

    // 0x140afcf53: add r9, r10
    r9 = v10028;

    // 0x140afcf56: add r9, r8
    r9 = v9954;

    // 0x140afcf59: sub r9, rdx
    r9 = v10118;

    // 0x140afcf5c: mov r8, qword ptr [rbp - 0x40]
    r8 = v5962;

    // 0x140afcf63: add rdx, r9
    rdx = v10136;

    // 0x140afcf66: add rax, rax
    rax = v10103;

    // 0x140afcf75: sub rdx, rdi
    rdx = v10138;

    // 0x140afcf78: sub rdx, rcx
    rdx = v10185;

    // 0x140afcf7b: sub rdx, rax
    rdx = v10193;

    // 0x140afcf7e: add r9, r9
    r9 = v10178;

    // 0x140afcf81: sub rdx, r9
    rdx = v10201;

    // 0x140afcf86: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4498;

    // 0x140afcfc3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3012;

    // 0x140afcfca: or rcx, rax
    rcx = v10299;

    // 0x140afcfe2: lea rcx, [rax + rbx]
    rcx = v10337;

    // 0x140afcfea: mov r14, qword ptr [rbp - 0x10]
    r14 = v8375;

    // 0x140afcff2: sub rax, rcx
    rax = v10337;

    // 0x140afcff5: mov r8, rcx
    r8 = v10356;

    // 0x140afcff8: mov r9, qword ptr [rbp - 0x20]
    r9 = v7434;

    // 0x140afd015: mov r10, qword ptr [rbp - 0x28]
    r10 = v7893;

    // 0x140afd01c: add rbx, rax
    rbx = v10360;

    // 0x140afd01f: mov rdi, qword ptr [rbp - 8]
    rdi = v8567;

    // 0x140afd023: imul rcx, rdi
    rcx = v10372;

    // 0x140afd027: add r8, rcx
    r8 = v10412;

    // 0x140afd034: mov r8, r10
    r8 = v10443;

    // 0x140afd04b: mov rcx, r14
    rcx = v10354;

    // 0x140afd04e: mov rax, r14
    rax = v10354;

    // 0x140afd055: mov r14, qword ptr [rbp - 0x80]
    r14 = v8750;

    // 0x140afd059: sub r14, rax
    r14 = v10479;

    // 0x140afd069: mov r12, qword ptr [rbp - 0x78]
    r12 = v8721;

    // 0x140afd071: sub r10, rax
    r10 = v10463;

    // 0x140afd074: add rax, rdx
    rax = v10501;

    // 0x140afd07b: sub r10, rdx
    r10 = v10505;

    // 0x140afd0a0: mov r11, qword ptr [rbp - 0x70]
    r11 = v9446;

    // 0x140afd0a4: mov r14, r11
    r14 = v10564;

    // 0x140afd0a7: or r14, rdi
    r14 = v10410;

    // 0x140afd0b4: add rdx, rsi
    rdx = v10575;

    // 0x140afd0b7: imul rdx, rdi
    rdx = v10577;

    // 0x140afd0bb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9620;

    // 0x140afd0bf: or r14, rdi
    r14 = v10568;

    // 0x140afd0c2: mov rcx, r9
    rcx = v10435;

    // 0x140afd0cd: mov r9, r8
    r9 = v10451;

    // 0x140afd0d0: sub r9, rcx
    r9 = v10615;

    // 0x140afd0d3: mov r8, qword ptr [rbp - 0x38]
    r8 = v9819;

    // 0x140afd0df: mov rax, rbx
    rax = v10453;

    // 0x140afd0e2: sub rax, rcx
    rax = v10642;

    // 0x140afd0e5: sub rax, r9
    rax = v10644;

    // 0x140afd0f0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10341;

    // 0x140afd0f8: sub rbx, rcx
    rbx = v10677;

    // 0x140afd0fb: sub rbx, r9
    rbx = v10685;

    // 0x140afd0fe: sub rbx, rax
    rbx = v10693;

    // 0x140afd101: mov rcx, rdi
    rcx = v10589;

    // 0x140afd116: sub rdi, qword ptr [rbp - 0x50]
    rdi = v10726;

    // 0x140afd11e: mov rax, r11
    rax = v10564;

    // 0x140afd121: sub r10, rdi
    r10 = v10532;

    // 0x140afd14c: mov rbx, r12
    rbx = v10499;

    // 0x140afd14f: sub rsi, r11
    rsi = v10769;

    // 0x140afd163: sub rsi, r11
    rsi = v10798;

    // 0x140afd16d: sub rsi, r9
    rsi = v10820;

    // 0x140afd181: or rcx, rax
    rcx = v10740;

    // 0x140afd184: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9862;

    // 0x140afd18b: mov rax, r15
    rax = v10869;

    // 0x140afd192: mov r12, qword ptr [rbp - 0x88]
    r12 = v9843;

    // 0x140afd199: add r12, rax
    r12 = v10877;

    // 0x140afd19c: sub r13, rax
    r13 = v9881;

    // 0x140afd19f: sub r15, rax
    r15 = v10869;

    // 0x140afd1a2: mov rax, r15
    rax = v10895;

    // 0x140afd1a9: add r12, r13
    r12 = v10879;

    // 0x140afd1ac: sub rax, r13
    rax = v10903;

    // 0x140afd1b3: add rax, r12
    rax = v10909;

    // 0x140afd1b6: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x140afd1bd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9730;

    // 0x140afd1ca: or r14, r8
    r14 = v10591;

    // 0x140afd1cd: or r14, rbx
    r14 = v10963;

    // 0x140afd1e1: mov rax, qword ptr [rbp - 0xe8]
    rax = v2948;

    // 0x140afd1e8: imul rax, r14
    rax = v10987;

    // 0x140afd1ec: add rax, r13
    rax = t10;

    // 0x140afd1f4: mov rax, r14
    rax = v10970;

    // 0x140afd1f7: mov r8, qword ptr [rbp - 0x10]
    r8 = v8375;

    // 0x140afd1fb: or rax, r8
    rax = v11012;

    // 0x140afd208: imul rcx, rax
    rcx = v11023;

    // 0x140afd219: imul r15, qword ptr [rbp - 0xa8]
    r15 = v2818;

    // 0x140afd230: imul rcx, rax
    rcx = v11054;

    // 0x140afd241: imul r15, qword ptr [rbp - 0x110]
    r15 = v2831;

    // 0x140afd258: imul rcx, rax
    rcx = v11085;

    // 0x140afd269: imul rax, qword ptr [rbp - 0xf8]
    rax = v2999;

    // 0x140afd28f: add rax, qword ptr [rbp - 0x20]
    rax = v11122;

    // 0x140afd293: add rax, qword ptr [rbp - 0x28]
    rax = v11130;

    // 0x140afd297: add rax, qword ptr [rbp - 0x60]
    rax = v11138;

    // 0x140afd29b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10711;

    // 0x140afd29f: add rcx, rax
    rcx = v11146;

    // 0x140afd2aa: imul r14, qword ptr [rbp - 0x100]
    r14 = v2967;

    // 0x140afd2b2: add r14, r13
    r14 = t11;

    // 0x140afd2bd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2792;

    // 0x140afd2c4: mov rax, qword ptr [rbp - 0x50]
    rax = v10513;

    // 0x140afd2c8: add rax, rcx
    rax = v11198;

    // 0x140afd2cb: add rax, rdi
    rax = v11202;

    // 0x140afd2ce: mov rdi, rax
    rdi = v11210;

    // 0x140afd2de: add rax, r10
    rax = v11222;

    // 0x140afd2e9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8199;

    // 0x140afd300: add rax, qword ptr [rbp - 0x90]
    rax = v11261;

    // 0x140afd30f: mov rax, r8
    rax = v11014;

    // 0x140afd320: add rax, qword ptr [rbp - 0x108]
    rax = v2986;

    // 0x140afd32a: add rdx, qword ptr [rbp - 8]
    rdx = v11304;

    // 0x140afd32e: add rdx, r11
    rdx = v11312;

    // 0x140afd331: add rdx, r9
    rdx = v11320;

    // 0x140afd334: add rdx, rsi
    rdx = v11328;

    // 0x140afd34f: pop rbp
    rbp = v2057;

    // 0x140460da1: mov rsp, r12
    rsp = v10937;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10929;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10993;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11039;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11070;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11101;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11156;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11179;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140460db1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t12;
    *(uint8_t*)0x7fff001fee4e = t13;
    *(uint8_t*)0x7fff001fee4d = t14;
    *(uint8_t*)0x7fff001fee4c = t15;
    *(uint8_t*)0x7fff001fee4b = t16;
    *(uint8_t*)0x7fff001fee4a = t17;
    *(uint8_t*)0x7fff001fee49 = t18;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t19;
    *(uint8_t*)0x7fff001fee76 = t20;
    *(uint8_t*)0x7fff001fee75 = t21;
    *(uint8_t*)0x7fff001fee74 = t22;
    *(uint8_t*)0x7fff001fee73 = t23;
    *(uint8_t*)0x7fff001fee72 = t24;
    *(uint8_t*)0x7fff001fee71 = t25;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t26;
    *(uint8_t*)0x7fff001fee96 = t27;
    *(uint8_t*)0x7fff001fee95 = t28;
    *(uint8_t*)0x7fff001fee94 = t29;
    *(uint8_t*)0x7fff001fee93 = t30;
    *(uint8_t*)0x7fff001fee92 = t31;
    *(uint8_t*)0x7fff001fee91 = t32;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t33;
    *(uint8_t*)0x7fff001feece = t34;
    *(uint8_t*)0x7fff001feecd = t35;
    *(uint8_t*)0x7fff001feecc = t36;
    *(uint8_t*)0x7fff001feecb = t37;
    *(uint8_t*)0x7fff001feeca = t38;
    *(uint8_t*)0x7fff001feec9 = t39;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t40;
    *(uint8_t*)0x7fff001fee26 = t41;
    *(uint8_t*)0x7fff001fee25 = t42;
    *(uint8_t*)0x7fff001fee24 = t43;
    *(uint8_t*)0x7fff001fee23 = t44;
    *(uint8_t*)0x7fff001fee22 = t45;
    *(uint8_t*)0x7fff001fee21 = t46;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t47;
    *(uint8_t*)0x7fff001fef2e = t48;
    *(uint8_t*)0x7fff001fef2d = t49;
    *(uint8_t*)0x7fff001fef2c = t50;
    *(uint8_t*)0x7fff001fef2b = t51;
    *(uint8_t*)0x7fff001fef2a = t52;
    *(uint8_t*)0x7fff001fef29 = t53;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t54;
    *(uint8_t*)0x7fff001fef3e = t55;
    *(uint8_t*)0x7fff001fef3d = t56;
    *(uint8_t*)0x7fff001fef3c = t57;
    *(uint8_t*)0x7fff001fef3b = t58;
    *(uint8_t*)0x7fff001fef3a = t59;
    *(uint8_t*)0x7fff001fef39 = t60;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t61;
    *(uint8_t*)0x7fff001fef46 = t62;
    *(uint8_t*)0x7fff001fef45 = t63;
    *(uint8_t*)0x7fff001fef44 = t64;
    *(uint8_t*)0x7fff001fef43 = t65;
    *(uint8_t*)0x7fff001fef42 = t66;
    *(uint8_t*)0x7fff001fef41 = t67;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t68;
    *(uint8_t*)0x7fff001fef66 = t69;
    *(uint8_t*)0x7fff001fef65 = t70;
    *(uint8_t*)0x7fff001fef64 = t71;
    *(uint8_t*)0x7fff001fef63 = t72;
    *(uint8_t*)0x7fff001fef62 = t73;
    *(uint8_t*)0x7fff001fef61 = t74;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t75;
    *(uint8_t*)0x7fff001fef96 = t76;
    *(uint8_t*)0x7fff001fef95 = t77;
    *(uint8_t*)0x7fff001fef94 = t78;
    *(uint8_t*)0x7fff001fef93 = t79;
    *(uint8_t*)0x7fff001fef92 = t80;
    *(uint8_t*)0x7fff001fef91 = t81;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t82;
    *(uint8_t*)0x7fff001fef9e = t83;
    *(uint8_t*)0x7fff001fef9d = t84;
    *(uint8_t*)0x7fff001fef9c = t85;
    *(uint8_t*)0x7fff001fef9b = t86;
    *(uint8_t*)0x7fff001fef9a = t87;
    *(uint8_t*)0x7fff001fef99 = t88;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t89;
    *(uint8_t*)0x7fff001fefb6 = t90;
    *(uint8_t*)0x7fff001fefb5 = t91;
    *(uint8_t*)0x7fff001fefb4 = t92;
    *(uint8_t*)0x7fff001fefb3 = t93;
    *(uint8_t*)0x7fff001fefb2 = t94;
    *(uint8_t*)0x7fff001fefb1 = t95;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403974f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f79ab8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f79ac9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140afb9e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t68;
    *(uint8_t*)0x7fff001fee36 = t69;
    *(uint8_t*)0x7fff001fee35 = t70;
    *(uint8_t*)0x7fff001fee34 = t71;
    *(uint8_t*)0x7fff001fee33 = t72;
    *(uint8_t*)0x7fff001fee32 = t73;
    *(uint8_t*)0x7fff001fee31 = t74;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140afb9f4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x14;
    *(uint8_t*)0x7fff001fed86 = 0x8b;
    *(uint8_t*)0x7fff001fed85 = 0x88;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0xd4;
    *(uint8_t*)0x7fff001fed82 = 0xa7;
    *(uint8_t*)0x7fff001fed81 = 0xc7;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140afba00: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t96;
    *(uint8_t*)0x7fff001fed7e = t97;
    *(uint8_t*)0x7fff001fed7d = t98;
    *(uint8_t*)0x7fff001fed7c = t99;
    *(uint8_t*)0x7fff001fed7b = t100;
    *(uint8_t*)0x7fff001fed7a = t101;
    *(uint8_t*)0x7fff001fed79 = t102;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x140afba0c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x140afba18: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t103;
    *(uint8_t*)0x7fff001fed26 = t104;
    *(uint8_t*)0x7fff001fed25 = t105;
    *(uint8_t*)0x7fff001fed24 = t106;
    *(uint8_t*)0x7fff001fed23 = t107;
    *(uint8_t*)0x7fff001fed22 = t108;
    *(uint8_t*)0x7fff001fed21 = t109;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x140afba48: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1ced38116297a5b8;

    // 0x140afba85: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xd3;
    *(uint8_t*)0x7fff001fed46 = 0x36;
    *(uint8_t*)0x7fff001fed45 = 0xd2;
    *(uint8_t*)0x7fff001fed44 = 0xe2;
    *(uint8_t*)0x7fff001fed43 = 0x76;
    *(uint8_t*)0x7fff001fed42 = 0x1a;
    *(uint8_t*)0x7fff001fed41 = 0x43;
    *(uint64_t*)0x7fff001fed40 = v2918;

    // 0x140afbaa1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t110;
    *(uint8_t*)0x7fff001fed4e = t111;
    *(uint8_t*)0x7fff001fed4d = t112;
    *(uint8_t*)0x7fff001fed4c = t113;
    *(uint8_t*)0x7fff001fed4b = t114;
    *(uint8_t*)0x7fff001fed4a = t115;
    *(uint8_t*)0x7fff001fed49 = t116;
    *(uint64_t*)0x7fff001fed48 = v2948;

    // 0x140afbab0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t117;
    *(uint8_t*)0x7fff001fed36 = t118;
    *(uint8_t*)0x7fff001fed35 = t119;
    *(uint8_t*)0x7fff001fed34 = t120;
    *(uint8_t*)0x7fff001fed33 = t121;
    *(uint8_t*)0x7fff001fed32 = t122;
    *(uint8_t*)0x7fff001fed31 = t123;
    *(uint64_t*)0x7fff001fed30 = v2967;

    // 0x140afbabf: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2986;

    // 0x140afbace: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t124;
    *(uint8_t*)0x7fff001fed3e = t125;
    *(uint8_t*)0x7fff001fed3d = t126;
    *(uint8_t*)0x7fff001fed3c = t127;
    *(uint8_t*)0x7fff001fed3b = t128;
    *(uint8_t*)0x7fff001fed3a = t129;
    *(uint8_t*)0x7fff001fed39 = t130;
    *(uint64_t*)0x7fff001fed38 = v2999;

    // 0x140afbadd: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3012;

    // 0x140afbaee: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3027;

    // 0x140afbbd2: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3161;

    // 0x140afbbfc: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3297;

    // 0x140afbc13: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3328;

    // 0x140afbc31: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3358;

    // 0x140afbc42: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3277;

    // 0x140afbc60: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3326;

    // 0x140afbc67: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3440;

    // 0x140afbc75: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x140afbc99: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3511;

    // 0x140afbcac: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3130;

    // 0x140afbcb9: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3532;

    // 0x140afbccb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3587;

    // 0x140afbcdc: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x1418e99d;

    // 0x140afbce7: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140afbcf4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3083;

    // 0x140afbd42: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3758;

    // 0x140afbd57: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbd62: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbd74: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3828;

    // 0x140afbd85: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3843;

    // 0x140afbd9a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3858;

    // 0x140afbdb2: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140afbdcd: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbdd7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3945;

    // 0x140afbdeb: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbdfe: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fed1f = 0x4;
    *(uint8_t*)0x7fff001fed1e = 0xec;
    *(uint8_t*)0x7fff001fed1d = 0x82;
    *(uint8_t*)0x7fff001fed1c = 0x2a;
    *(uint64_t*)0x7fff001fed18 = v3996;

    // 0x140afbe21: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x79f7;

    // 0x140afbe44: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe53: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe62: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe6f: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe90: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe96: test dword ptr [rbp - 0x78], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbeb6: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbec3: cmp word ptr [rbp - 0x48], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbeee: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0xfcfba16c;

    // 0x140afbf23: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4438;

    // 0x140afbf41: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4468;

    // 0x140afbf6d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x42;
    *(uint8_t*)0x7fff001fedee = 0x91;
    *(uint8_t*)0x7fff001feded = 0x46;
    *(uint8_t*)0x7fff001fedec = 0xe2;
    *(uint8_t*)0x7fff001fedeb = 0x87;
    *(uint8_t*)0x7fff001fedea = 0x1e;
    *(uint8_t*)0x7fff001fede9 = 0x9d;
    *(uint64_t*)0x7fff001fede8 = v4498;

    // 0x140afbfca: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbfdf: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbfed: cmp si, r10w
    *(bytes<0>*)<sym> = 0x5f5b;

    // 0x140afc00a: cmp r13w, si
    *(bytes<0>*)<sym> = 0xc5ee;

    // 0x140afc057: cmp word ptr [rbp - 8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc063: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc077: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc084: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc0a2: cmp dx, si
    *(bytes<0>*)<sym> = 0xff98;

    // 0x140afc0ad: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x7f98;

    // 0x140afc0bf: cmp si, di
    *(bytes<0>*)<sym> = 0x7034;

    // 0x140afc0df: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x7f04c252;

    // 0x140afc110: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5206;

    // 0x140afc183: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc19e: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc1af: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0xb37;

    // 0x140afc1c7: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc209: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc214: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc226: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc232: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc255: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc262: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc26e: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x69c5;

    // 0x140afc28a: mov dword ptr [rbp - 0xbc], ebx
    *(uint8_t*)0x7fff001fed77 = 0xf4;
    *(uint8_t*)0x7fff001fed76 = 0xe2;
    *(uint8_t*)0x7fff001fed75 = 0x8b;
    *(uint8_t*)0x7fff001fed74 = 0x37;
    *(uint32_t*)0x7fff001fed74 = 0xf4e28b37;

    // 0x140afc2c4: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5907;

    // 0x140afc303: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xfd;
    *(uint8_t*)0x7fff001fedf6 = 0xe;
    *(uint8_t*)0x7fff001fedf5 = 0xcc;
    *(uint8_t*)0x7fff001fedf4 = 0x4a;
    *(uint8_t*)0x7fff001fedf3 = 0xcc;
    *(uint8_t*)0x7fff001fedf2 = 0x68;
    *(uint8_t*)0x7fff001fedf1 = 0x3b;
    *(uint64_t*)0x7fff001fedf0 = v5962;

    // 0x140afc363: cmp bx, ax
    *(bytes<0>*)<sym> = 0xc41c;

    // 0x140afc36b: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc386: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x763;

    // 0x140afc39f: cmp dx, r11w
    *(bytes<0>*)<sym> = 0xf940;

    // 0x140afc3e1: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0xe730;

    // 0x140afc3ec: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x18d0;

    // 0x140afc3fd: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc409: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc41f: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x5000;

    // 0x140afc42d: cmp di, r11w
    *(bytes<0>*)<sym> = 0xd000;

    // 0x140afc441: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x1a0a;

    // 0x140afc472: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0xc16d3c87;

    // 0x140afc4b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf87442b4f6d9a864;

    // 0x140afc4bb: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6646;

    // 0x140afc4f2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xccb62da47475e72c;

    // 0x140afc4f9: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v6715;

    // 0x140afc53f: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6791;

    // 0x140afc566: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6839;

    // 0x140afc57f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6870;

    // 0x140afc5e7: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc5f1: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc618: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc62c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc66c: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v6870;

    // 0x140afc68a: cmp rdi, r12
    *(bytes<0>*)<sym> = v6923;

    // 0x140afc6aa: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc6b8: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc6ec: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7434;

    // 0x140afc7af: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc7b6: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x8ba93;

    // 0x140afc7ef: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc7fe: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc812: cmp esi, edi
    *(bytes<0>*)<sym> = 0x39eb1f;

    // 0x140afc834: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7893;

    // 0x140afc939: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x28;
    *(uint8_t*)0x7fff001fed96 = 0xc;
    *(uint8_t*)0x7fff001fed95 = 0xc;
    *(uint8_t*)0x7fff001fed94 = 0x32;
    *(uint8_t*)0x7fff001fed93 = 0x46;
    *(uint8_t*)0x7fff001fed92 = 0x29;
    *(uint8_t*)0x7fff001fed91 = 0x33;
    *(uint64_t*)0x7fff001fed90 = v8199;

    // 0x140afc991: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb8e3feea08cd7383;

    // 0x140afc9d1: mov dword ptr [rcx + r11], ebx
    *(uint8_t*)0x7fff001fed1b = 0xc1;
    *(uint8_t*)0x7fff001fed1a = 0x6d;
    *(uint8_t*)0x7fff001fed19 = 0x3c;
    *(uint32_t*)0x7fff001fed18 = 0xc16d3c87;

    // 0x140afc9db: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8375;

    // 0x140afca81: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v8567;

    // 0x140afcace: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcb73de9941c39c;

    // 0x140afcb03: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8721;

    // 0x140afcb11: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x73;
    *(uint8_t*)0x7fff001fedb6 = 0xc3;
    *(uint8_t*)0x7fff001fedb5 = 0xea;
    *(uint8_t*)0x7fff001fedb4 = 0x2d;
    *(uint8_t*)0x7fff001fedb3 = 0xea;
    *(uint8_t*)0x7fff001fedb2 = 0x95;
    *(uint8_t*)0x7fff001fedb1 = 0xcb;
    *(uint64_t*)0x7fff001fedb0 = v8750;

    // 0x140afcbfd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9020;

    // 0x140afcc3f: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v7951;

    // 0x140afcc5a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x946b4bb59a5e27e7;

    // 0x140afcc6e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9142;

    // 0x140afcd6d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9446;

    // 0x140afcdce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x67c487de4c44aea5;

    // 0x140afce04: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9620;

    // 0x140afce4c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xa5;
    *(uint8_t*)0x7fff001fee06 = 0x31;
    *(uint8_t*)0x7fff001fee05 = 0xe9;
    *(uint8_t*)0x7fff001fee04 = 0x70;
    *(uint8_t*)0x7fff001fee03 = 0x47;
    *(uint8_t*)0x7fff001fee02 = 0x26;
    *(uint8_t*)0x7fff001fee01 = 0x74;
    *(uint64_t*)0x7fff001fee00 = v9730;

    // 0x140afcea6: or qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9819;

    // 0x140afceb5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t131;
    *(uint8_t*)0x7fff001fedae = t132;
    *(uint8_t*)0x7fff001fedad = t133;
    *(uint8_t*)0x7fff001fedac = t134;
    *(uint8_t*)0x7fff001fedab = t135;
    *(uint8_t*)0x7fff001fedaa = t136;
    *(uint8_t*)0x7fff001feda9 = t137;
    *(uint64_t*)0x7fff001feda8 = v9843;

    // 0x140afcebf: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t138;
    *(uint8_t*)0x7fff001fed7e = t139;
    *(uint8_t*)0x7fff001fed7d = t140;
    *(uint8_t*)0x7fff001fed7c = t141;
    *(uint8_t*)0x7fff001fed7b = t142;
    *(uint8_t*)0x7fff001fed7a = t143;
    *(uint8_t*)0x7fff001fed79 = t144;
    *(uint64_t*)0x7fff001fed78 = v9862;

    // 0x140afcfcd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0xaf;
    *(uint8_t*)0x7fff001fed9a = 0xcf;
    *(uint8_t*)0x7fff001fed99 = 0x78;
    *(uint64_t*)0x7fff001fed98 = v10317;

    // 0x140afcfe6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10341;

    // 0x140afd02a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x6f;
    *(uint8_t*)0x7fff001fedde = 0x7e;
    *(uint8_t*)0x7fff001feddd = 0xaa;
    *(uint8_t*)0x7fff001feddc = 0xcc;
    *(uint8_t*)0x7fff001feddb = 0xfd;
    *(uint8_t*)0x7fff001fedda = 0x1b;
    *(uint8_t*)0x7fff001fedd9 = 0x2b;
    *(uint64_t*)0x7fff001fedd8 = v10416;

    // 0x140afd077: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10513;

    // 0x140afd0c9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10600;

    // 0x140afd0db: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10627;

    // 0x140afd0ec: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10660;

    // 0x140afd108: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10711;

    // 0x140afd12c: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10754;

    // 0x140afd148: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10781;

    // 0x140afd1c1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa5;
    *(uint8_t*)0x7fff001fee46 = 0x31;
    *(uint8_t*)0x7fff001fee45 = 0xe9;
    *(uint8_t*)0x7fff001fee44 = 0x70;
    *(uint8_t*)0x7fff001fee43 = 0x47;
    *(uint8_t*)0x7fff001fee42 = 0x26;
    *(uint8_t*)0x7fff001fee41 = 0x74;
    *(uint64_t*)0x7fff001fee40 = v10939;

    // 0x140afd1c5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
    *(uint64_t*)0x7fff001fee48 = v10929;

    // 0x140afd1ef: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t152;
    *(uint8_t*)0x7fff001fee76 = t153;
    *(uint8_t*)0x7fff001fee75 = t154;
    *(uint8_t*)0x7fff001fee74 = t155;
    *(uint8_t*)0x7fff001fee73 = t156;
    *(uint8_t*)0x7fff001fee72 = t157;
    *(uint8_t*)0x7fff001fee71 = t158;
    *(uint64_t*)0x7fff001fee70 = v10993;

    // 0x140afd221: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11039;

    // 0x140afd249: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t159;
    *(uint8_t*)0x7fff001fee96 = t160;
    *(uint8_t*)0x7fff001fee95 = t161;
    *(uint8_t*)0x7fff001fee94 = t162;
    *(uint8_t*)0x7fff001fee93 = t163;
    *(uint8_t*)0x7fff001fee92 = t164;
    *(uint8_t*)0x7fff001fee91 = t165;
    *(uint64_t*)0x7fff001fee90 = v11070;

    // 0x140afd271: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t166;
    *(uint8_t*)0x7fff001fef2e = t167;
    *(uint8_t*)0x7fff001fef2d = t168;
    *(uint8_t*)0x7fff001fef2c = t169;
    *(uint8_t*)0x7fff001fef2b = t170;
    *(uint8_t*)0x7fff001fef2a = t171;
    *(uint8_t*)0x7fff001fef29 = t172;
    *(uint64_t*)0x7fff001fef28 = v11101;

    // 0x140afd2a2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v11156;

    // 0x140afd2b5: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t173;
    *(uint8_t*)0x7fff001fefb6 = t174;
    *(uint8_t*)0x7fff001fefb5 = t175;
    *(uint8_t*)0x7fff001fefb4 = t176;
    *(uint8_t*)0x7fff001fefb3 = t177;
    *(uint8_t*)0x7fff001fefb2 = t178;
    *(uint8_t*)0x7fff001fefb1 = t179;
    *(uint64_t*)0x7fff001fefb0 = v11179;

    // 0x140afd2e1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x91;
    *(uint8_t*)0x7fff001fefde = 0x2d;
    *(uint8_t*)0x7fff001fefdd = 0xe8;
    *(uint8_t*)0x7fff001fefdc = 0xe1;
    *(uint8_t*)0x7fff001fefdb = 0xab;
    *(uint8_t*)0x7fff001fefda = 0x61;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v11230;

    // 0x140afd307: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xab;
    *(uint8_t*)0x7fff001fefe6 = 0x74;
    *(uint8_t*)0x7fff001fefe5 = 0xd6;
    *(uint8_t*)0x7fff001fefe4 = 0x66;
    *(uint8_t*)0x7fff001fefe3 = 0x3d;
    *(uint8_t*)0x7fff001fefe2 = 0xec;
    *(uint8_t*)0x7fff001fefe1 = 0x1e;
    *(uint64_t*)0x7fff001fefe0 = v11269;

    // 0x140460da4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x140460da9;

    // 0x140460db1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x140460db5;

    // 0xb473ee7ac7c8fb6f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xbd;
```
