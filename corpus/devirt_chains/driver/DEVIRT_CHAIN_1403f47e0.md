# Devirtualized pseudocode — chain driver_1403f47e0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f47e0` |
| seed | `0xfcb1082170ff4ccc` |
| insns_emulated | `959` |
| expected_insns | `828` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 867 |
| raw mem_writes | 1061 |
| stmts after lifting | 1928 |
| constant-only writes before fold | 1343 |
| constant-only writes after fold  | 1343 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2822 & v2820)
    t2 = (v2807 + v2792)
    t3 = (v2831 & v2820)
    t4 = (v2807 >> 0x24)
    t5 = (v2792 >> 0x24)
    t6 = zext<?>(v2862)
    t7 = (v2863 << 0x24)
    t8 = (v2833 - v2878)
    t9 = (v2880 + v2871)
   t10 = (v3291 - v3240)
   t11 = (v3240 + v2878)
   t12 = (v5725 - v5718)
   t13 = (v5735 + v5727)
   t14 = (v6106 * v6108)
   t15 = (v6114 * v6108)
   t16 = (v6116 + v6131)
   t17 = (v6131 - v6157)
   t18 = (v6133 - v6157)
   t19 = (v6157 + v6110)
   t20 = (v6218 + v6210)
   t21 = extract<63:56>(v2048)
   t22 = extract<55:48>(v2048)
   t23 = extract<47:40>(v2048)
   t24 = extract<39:32>(v2048)
   t25 = extract<31:24>(v2048)
   t26 = extract<23:16>(v2048)
   t27 = extract<15:8>(v2048)
   t28 = extract<63:56>(v2050)
   t29 = extract<55:48>(v2050)
   t30 = extract<47:40>(v2050)
   t31 = extract<39:32>(v2050)
   t32 = extract<31:24>(v2050)
   t33 = extract<23:16>(v2050)
   t34 = extract<15:8>(v2050)
   t35 = extract<63:56>(v2054)
   t36 = extract<55:48>(v2054)
   t37 = extract<47:40>(v2054)
   t38 = extract<39:32>(v2054)
   t39 = extract<31:24>(v2054)
   t40 = extract<23:16>(v2054)
   t41 = extract<15:8>(v2054)
   t42 = extract<63:56>(v2058)
   t43 = extract<55:48>(v2058)
   t44 = extract<47:40>(v2058)
   t45 = extract<39:32>(v2058)
   t46 = extract<31:24>(v2058)
   t47 = extract<23:16>(v2058)
   t48 = extract<15:8>(v2058)
   t49 = extract<63:56>(v2056)
   t50 = extract<55:48>(v2056)
   t51 = extract<47:40>(v2056)
   t52 = extract<39:32>(v2056)
   t53 = extract<31:24>(v2056)
   t54 = extract<23:16>(v2056)
   t55 = extract<15:8>(v2056)
   t56 = extract<63:56>(v2051)
   t57 = extract<55:48>(v2051)
   t58 = extract<47:40>(v2051)
   t59 = extract<39:32>(v2051)
   t60 = extract<31:24>(v2051)
   t61 = extract<23:16>(v2051)
   t62 = extract<15:8>(v2051)
   t63 = extract<63:56>(v2053)
   t64 = extract<55:48>(v2053)
   t65 = extract<47:40>(v2053)
   t66 = extract<39:32>(v2053)
   t67 = extract<31:24>(v2053)
   t68 = extract<23:16>(v2053)
   t69 = extract<15:8>(v2053)
   t70 = extract<63:56>(v2055)
   t71 = extract<55:48>(v2055)
   t72 = extract<47:40>(v2055)
   t73 = extract<39:32>(v2055)
   t74 = extract<31:24>(v2055)
   t75 = extract<23:16>(v2055)
   t76 = extract<15:8>(v2055)
   t77 = extract<63:56>(v2057)
   t78 = extract<55:48>(v2057)
   t79 = extract<47:40>(v2057)
   t80 = extract<39:32>(v2057)
   t81 = extract<31:24>(v2057)
   t82 = extract<23:16>(v2057)
   t83 = extract<15:8>(v2057)
   t84 = extract<63:56>(v2403)
   t85 = extract<55:48>(v2403)
   t86 = extract<47:40>(v2403)
   t87 = extract<39:32>(v2403)
   t88 = extract<31:24>(v2403)
   t89 = extract<23:16>(v2403)
   t90 = extract<15:8>(v2403)
   t91 = extract<63:56>(v2059)
   t92 = extract<55:48>(v2059)
   t93 = extract<47:40>(v2059)
   t94 = extract<39:32>(v2059)
   t95 = extract<31:24>(v2059)
   t96 = extract<23:16>(v2059)
   t97 = extract<15:8>(v2059)
   t98 = extract<63:56>(v2049)
   t99 = extract<55:48>(v2049)
  t100 = extract<47:40>(v2049)
  t101 = extract<39:32>(v2049)
  t102 = extract<31:24>(v2049)
  t103 = extract<23:16>(v2049)
  t104 = extract<15:8>(v2049)
  t105 = extract<63:56>(v2807)
  t106 = extract<55:48>(v2807)
  t107 = extract<47:40>(v2807)
  t108 = extract<39:32>(v2807)
  t109 = extract<31:24>(v2807)
  t110 = extract<23:16>(v2807)
  t111 = extract<15:8>(v2807)
  t112 = (v2833 - v2824)
  t113 = ((extract<31:0>(v2847) + extract<31:0>(v2840)) + zext<?>(v2856))
  t114 = extract<63:56>(v3326)
  t115 = extract<55:48>(v3326)
  t116 = extract<47:40>(v3326)
  t117 = extract<39:32>(v3326)
  t118 = extract<31:24>(v3326)
  t119 = extract<23:16>(v3326)
  t120 = extract<15:8>(v3326)
  t121 = extract<63:56>(v3339)
  t122 = extract<55:48>(v3339)
  t123 = extract<47:40>(v3339)
  t124 = extract<39:32>(v3339)
  t125 = extract<31:24>(v3339)
  t126 = extract<23:16>(v3339)
  t127 = extract<15:8>(v3339)
  t128 = extract<63:56>(v3369)
  t129 = extract<55:48>(v3369)
  t130 = extract<47:40>(v3369)
  t131 = extract<39:32>(v3369)
  t132 = extract<31:24>(v3369)
  t133 = extract<23:16>(v3369)
  t134 = extract<15:8>(v3369)
  t135 = extract<63:56>(v3382)
  t136 = extract<55:48>(v3382)
  t137 = extract<47:40>(v3382)
  t138 = extract<39:32>(v3382)
  t139 = extract<31:24>(v3382)
  t140 = extract<23:16>(v3382)
  t141 = extract<15:8>(v3382)
  t142 = extract<63:56>(v3395)
  t143 = extract<55:48>(v3395)
  t144 = extract<47:40>(v3395)
  t145 = extract<39:32>(v3395)
  t146 = extract<31:24>(v3395)
  t147 = extract<23:16>(v3395)
  t148 = extract<15:8>(v3395)
  t149 = extract<63:56>(v6228)
  t150 = extract<55:48>(v6228)
  t151 = extract<47:40>(v6228)
  t152 = extract<39:32>(v6228)
  t153 = extract<31:24>(v6228)
  t154 = extract<23:16>(v6228)
  t155 = extract<15:8>(v6228)
  t156 = extract<63:56>(v6391)
  t157 = extract<55:48>(v6391)
  t158 = extract<47:40>(v6391)
  t159 = extract<39:32>(v6391)
  t160 = extract<31:24>(v6391)
  t161 = extract<23:16>(v6391)
  t162 = extract<15:8>(v6391)
  t163 = extract<63:56>(v6897)
  t164 = extract<55:48>(v6897)
  t165 = extract<47:40>(v6897)
  t166 = extract<39:32>(v6897)
  t167 = extract<31:24>(v6897)
  t168 = extract<23:16>(v6897)
  t169 = extract<15:8>(v6897)
  t170 = extract<63:56>(v6905)
  t171 = extract<55:48>(v6905)
  t172 = extract<47:40>(v6905)
  t173 = extract<39:32>(v6905)
  t174 = extract<31:24>(v6905)
  t175 = extract<23:16>(v6905)
  t176 = extract<15:8>(v6905)
  t177 = extract<63:56>(v6937)
  t178 = extract<55:48>(v6937)
  t179 = extract<47:40>(v6937)
  t180 = extract<39:32>(v6937)
  t181 = extract<31:24>(v6937)
  t182 = extract<23:16>(v6937)
  t183 = extract<15:8>(v6937)
  t184 = extract<63:56>(v6935)
  t185 = extract<55:48>(v6935)
  t186 = extract<47:40>(v6935)
  t187 = extract<39:32>(v6935)
  t188 = extract<31:24>(v6935)
  t189 = extract<23:16>(v6935)
  t190 = extract<15:8>(v6935)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425747f7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419224d6: mov rbp, rsp
    rbp = v2770;

    // 0x1419224e0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1419224e8: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1419224f7: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141922510: mov rcx, rax
    rcx = v2792;

    // 0x141922513: and rcx, rdi
    rcx = t1;

    // 0x141922516: lea r8, [rdx + rax]
    r8 = t2;

    // 0x14192251a: and r8, rdi
    r8 = t3;

    // 0x14192251d: shr rdx, 0x24
    rdx = t4;

    // 0x141922521: shr rax, 0x24
    rax = t5;

    // 0x141922528: adc eax, edx
    rax = t6;

    // 0x14192252a: shl rax, 0x24
    rax = t7;

    // 0x141922535: sub r8, rdi
    r8 = t8;

    // 0x141922538: add r8, rax
    r8 = t9;

    // 0x141922549: mov rsi, r9
    rsi = v2896;

    // 0x14192254c: xor rsi, rax
    rsi = v2898;

    // 0x141922553: mov rcx, rsi
    rcx = v2909;

    // 0x14192255a: mov rdx, rsi
    rdx = v2909;

    // 0x141922571: mov r10, r9
    r10 = v2896;

    // 0x141922574: xor r10, rsi
    r10 = v2945;

    // 0x14192257b: mov rcx, r10
    rcx = v2956;

    // 0x141922582: mov r11, r10
    r11 = v2956;

    // 0x141922589: shr r11, cl
    r11 = v2971;

    // 0x1419225bd: mov r10, r9
    r10 = v2896;

    // 0x1419225c0: xor r10, rax
    r10 = v3036;

    // 0x1419225c7: mov rcx, r10
    rcx = v3047;

    // 0x1419225ce: mov r11, r10
    r11 = v3047;

    // 0x1419225fd: or rcx, rsi
    rcx = v3016;

    // 0x14192260d: mov r10, r9
    r10 = v2896;

    // 0x141922610: xor r10, rsi
    r10 = v3139;

    // 0x141922617: mov rcx, r10
    rcx = v3150;

    // 0x14192261e: mov r11, r10
    r11 = v3150;

    // 0x141922653: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14192265b: imul r8, rcx
    r8 = v2888;

    // 0x14192265f: mov r14, rcx
    r14 = v3231;

    // 0x141922683: mov rax, rsi
    rax = v3238;

    // 0x141922694: mov r10, rcx
    r10 = v3283;

    // 0x141922697: sub r10, r8
    r10 = t10;

    // 0x14192269a: add r8, rdi
    r8 = t11;

    // 0x1419226a1: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1419226a9: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1419226b2: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1419226c7: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1419226cf: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1419226d7: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v2051;

    // 0x1419226e3: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x1419226f2: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x14192270c: mov r8, r11
    r8 = v3367;

    // 0x14192270f: mov rbx, r11
    rbx = v3367;

    // 0x141922739: imul r11, r14
    r11 = v3463;

    // 0x14192273d: mov r10, rcx
    r10 = v3283;

    // 0x141922772: imul r8, r14
    r8 = v3529;

    // 0x141922776: mov r10, rcx
    r10 = v3283;

    // 0x1419227ae: imul r8, r14
    r8 = v3603;

    // 0x1419227b2: mov r15, r14
    r15 = v3244;

    // 0x1419227f5: mov r8, r9
    r8 = v2896;

    // 0x1419227f8: xor r8, rsi
    r8 = v3697;

    // 0x1419227ff: mov rcx, r8
    rcx = v3708;

    // 0x141922806: mov rdi, r8
    rdi = v3708;

    // 0x141922824: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3352;

    // 0x141922828: mov r10, rbx
    r10 = v3757;

    // 0x141922832: mov rcx, r10
    rcx = v3768;

    // 0x141922839: mov r8, r10
    r8 = v3768;

    // 0x141922861: mov r10, rbx
    r10 = v3757;

    // 0x14192286b: mov rcx, r10
    rcx = v3829;

    // 0x141922872: mov rdi, r10
    rdi = v3829;

    // 0x14192289d: mov r11, rbx
    r11 = v3757;

    // 0x1419228a7: mov rcx, r11
    rcx = v3896;

    // 0x1419228ae: mov r8, r11
    r8 = v3896;

    // 0x1419228cc: mov r11, rbx
    r11 = v3757;

    // 0x1419228d6: mov rcx, r11
    rcx = v3954;

    // 0x1419228dd: mov r14, r11
    r14 = v3954;

    // 0x14192290e: imul rsi, r15
    rsi = v3799;

    // 0x141922946: mov rcx, rbx
    rcx = v4089;

    // 0x14192294d: mov r11, rbx
    r11 = v4089;

    // 0x141922968: add rdx, rsi
    rdx = v4026;

    // 0x14192296b: mov rcx, r11
    rcx = v4129;

    // 0x14192298f: mov r8, r9
    r8 = v2896;

    // 0x141922992: xor r8, rdi
    r8 = v4186;

    // 0x141922999: mov rcx, r8
    rcx = v4197;

    // 0x1419229a0: mov rsi, r8
    rsi = v4197;

    // 0x1419229b4: mov r14, r9
    r14 = v2896;

    // 0x1419229b7: xor r14, r11
    r14 = v4226;

    // 0x1419229be: mov rcx, r14
    rcx = v4237;

    // 0x1419229c5: mov r15, r14
    r15 = v4237;

    // 0x1419229f7: mov r11, r9
    r11 = v2896;

    // 0x1419229fa: xor r11, r8
    r11 = v4304;

    // 0x141922a01: mov rcx, r11
    rcx = v4315;

    // 0x141922a08: mov r14, r11
    r14 = v4315;

    // 0x141922a34: or rcx, rdi
    rcx = v4297;

    // 0x141922a45: mov r11, r9
    r11 = v2896;

    // 0x141922a48: xor r11, r8
    r11 = v4402;

    // 0x141922a4f: mov rcx, r11
    rcx = v4413;

    // 0x141922a56: mov r14, r11
    r14 = v4413;

    // 0x141922a80: mov r10, rdi
    r10 = v4484;

    // 0x141922a8d: mov r8, r9
    r8 = v2896;

    // 0x141922a90: xor r8, rdi
    r8 = v4488;

    // 0x141922a97: mov rcx, r8
    rcx = v4499;

    // 0x141922a9e: mov r11, r8
    r11 = v4499;

    // 0x141922aa5: shr r11, cl
    r11 = v4514;

    // 0x141922ac4: add r12, rdx
    r12 = v4147;

    // 0x141922ac7: mov rax, r11
    rax = v4559;

    // 0x141922ae8: mov r13, qword ptr [rbp - 0x20]
    r13 = v3277;

    // 0x141922b05: mov r8, rcx
    r8 = v4642;

    // 0x141922b12: mov rsi, r9
    rsi = v2896;

    // 0x141922b15: xor rsi, rdx
    rsi = v4646;

    // 0x141922b1c: mov rcx, rsi
    rcx = v4657;

    // 0x141922b23: mov rax, rsi
    rax = v4657;

    // 0x141922b3a: mov r11, r9
    r11 = v2896;

    // 0x141922b3d: xor r11, rdi
    r11 = v4693;

    // 0x141922b44: mov rcx, r11
    rcx = v4704;

    // 0x141922b4b: mov rsi, r11
    rsi = v4704;

    // 0x141922b6d: mov rdi, r9
    rdi = v2896;

    // 0x141922b70: xor rdi, rdx
    rdi = v4755;

    // 0x141922b77: mov rcx, rdi
    rcx = v4766;

    // 0x141922b7e: mov r11, rdi
    r11 = v4766;

    // 0x141922bb6: lea r10, [r12 + r14]
    r10 = v4577;

    // 0x141922bd2: or rsi, rcx
    rsi = v4797;

    // 0x141922be9: mov r15, r9
    r15 = v2896;

    // 0x141922bec: xor r15, r11
    r15 = v4900;

    // 0x141922bf3: mov rcx, r15
    rcx = v4911;

    // 0x141922bfa: mov r13, r15
    r13 = v4911;

    // 0x141922c27: mov rsi, rcx
    rsi = v4992;

    // 0x141922c34: xor r9, r13
    r9 = v4996;

    // 0x141922c3b: mov rcx, r9
    rcx = v5005;

    // 0x141922c42: mov rdi, r9
    rdi = v5005;

    // 0x141922c51: mov r11, rsi
    r11 = v5036;

    // 0x141922c5e: mov r15, rdi
    r15 = v5056;

    // 0x141922c6f: mov r8, qword ptr [rbp - 0x10]
    r8 = v3352;

    // 0x141922c73: mov r13, r8
    r13 = v5078;

    // 0x141922c7d: mov rcx, r13
    rcx = v5089;

    // 0x141922c84: mov rdx, r13
    rdx = v5089;

    // 0x141922c8b: shr rdx, cl
    rdx = v5104;

    // 0x141922c98: mov rax, r8
    rax = v5078;

    // 0x141922ca2: mov rcx, rax
    rcx = v5129;

    // 0x141922ca9: mov rsi, rax
    rsi = v5129;

    // 0x141922cdb: mov rdx, r8
    rdx = v5078;

    // 0x141922ce5: mov rcx, rdx
    rcx = v5207;

    // 0x141922cec: mov rdi, rdx
    rdi = v5207;

    // 0x141922d17: mov rdi, r8
    rdi = v5078;

    // 0x141922d21: mov rcx, rdi
    rcx = v5274;

    // 0x141922d28: mov r13, rdi
    r13 = v5274;

    // 0x141922d4c: mov r9, r15
    r9 = v5063;

    // 0x141922d52: sub r9, r14
    r9 = v5339;

    // 0x141922d55: sub r9, rbx
    r9 = v5347;

    // 0x141922d80: mov rdx, r8
    rdx = v5078;

    // 0x141922d8a: mov rcx, rdx
    rcx = v5415;

    // 0x141922d91: mov r13, rdx
    r13 = v5415;

    // 0x141922d9b: mov r8, qword ptr [rbp - 0x18]
    r8 = v4644;

    // 0x141922daf: sub r13, r14
    r13 = v5471;

    // 0x141922db2: sub r13, rbx
    r13 = v5479;

    // 0x141922db5: sub r13, r9
    r13 = v5487;

    // 0x141922dc9: add r10, rbx
    r10 = v5513;

    // 0x141922dcc: add r10, r9
    r10 = v5521;

    // 0x141922ddc: mov rsi, rcx
    rsi = v5539;

    // 0x141922de7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3277;

    // 0x141922df3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3497;

    // 0x141922dfa: mov rdx, rbx
    rdx = v5583;

    // 0x141922e00: add rsi, rax
    rsi = v5547;

    // 0x141922e07: mov r15, qword ptr [rbp - 0x28]
    r15 = v4863;

    // 0x141922e0b: or r15, qword ptr [rbp - 0x30]
    r15 = v4032;

    // 0x141922e0f: mov rsi, r11
    rsi = v5043;

    // 0x141922e12: or rsi, r8
    rsi = v5446;

    // 0x141922e15: mov rax, r15
    rax = v5615;

    // 0x141922e18: or rax, qword ptr [rbp - 0x50]
    rax = v4371;

    // 0x141922e1c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3023;

    // 0x141922e23: or rax, rcx
    rax = v5640;

    // 0x141922e26: or rax, qword ptr [rbp - 0x58]
    rax = v3214;

    // 0x141922e2a: or rax, rsi
    rax = v5624;

    // 0x141922e2d: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3110;

    // 0x141922e34: mov r9, r11
    r9 = v5663;

    // 0x141922e37: mov r8, qword ptr [rbp - 0x70]
    r8 = v4530;

    // 0x141922e3b: or r9, r8
    r9 = v5667;

    // 0x141922e3e: or r9, rax
    r9 = v5656;

    // 0x141922e41: mov rax, qword ptr [rbp - 0x38]
    rax = v3326;

    // 0x141922e45: sub rax, rdx
    rax = v5683;

    // 0x141922e4c: add rax, rdx
    rax = v5587;

    // 0x141922e60: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3339;

    // 0x141922e67: sub rdi, rax
    rdi = t12;

    // 0x141922e74: add rdx, rdi
    rdx = t13;

    // 0x141922e88: add r14, rdx
    r14 = v5747;

    // 0x141922e8b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3352;

    // 0x141922e8f: mov rax, qword ptr [rbp - 0xb8]
    rax = v3408;

    // 0x141922e96: sub rdx, rax
    rdx = v5767;

    // 0x141922e9d: add rdx, rax
    rdx = v5769;

    // 0x141922ea4: mov rax, rbx
    rax = v5583;

    // 0x141922eb8: mov r13, rbx
    r13 = v5583;

    // 0x141922ec5: and r10, r12
    r10 = v5826;

    // 0x141922ed2: mov rax, r13
    rax = v5824;

    // 0x141922ee3: or rbx, rax
    rbx = v5862;

    // 0x141922ee6: mov rax, qword ptr [rbp - 0x40]
    rax = v3369;

    // 0x141922eea: sub rax, rbx
    rax = v5907;

    // 0x141922ef1: add rax, rbx
    rax = v5900;

    // 0x141922ef8: or rcx, qword ptr [rbp - 0x30]
    rcx = v4032;

    // 0x141922efc: or rcx, qword ptr [rbp - 0x58]
    rcx = v3214;

    // 0x141922f00: or rcx, r11
    rcx = v5663;

    // 0x141922f03: mov r12, rcx
    r12 = v5954;

    // 0x141922f10: mov r13, qword ptr [rbp - 0x20]
    r13 = v3277;

    // 0x141922f21: mov rax, qword ptr [rbp - 0xf0]
    rax = v2794;

    // 0x141922f3c: mov rdx, r8
    rdx = v5667;

    // 0x141922f3f: mov r11, qword ptr [rbp - 0x50]
    r11 = v4371;

    // 0x141922f43: or r8, r11
    r8 = v6002;

    // 0x141922f46: or r12, r8
    r12 = v6004;

    // 0x141922f4d: sub r10, r12
    r10 = v5978;

    // 0x141922f56: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4863;

    // 0x141922f5e: sub rax, r10
    rax = v5992;

    // 0x141922f61: sub rax, r12
    rax = v6052;

    // 0x141922f64: add r12, rdi
    r12 = v5967;

    // 0x141922f67: add r12, r10
    r12 = v6068;

    // 0x141922f7b: add r10, rax
    r10 = v6086;

    // 0x141922f88: mov rax, qword ptr [rbp - 0xd8]
    rax = v3382;

    // 0x141922f8f: imul rbx, rax
    rbx = t14;

    // 0x141922f9d: imul rdi, rax
    rdi = t15;

    // 0x141922fb3: add rdi, r12
    rdi = t16;

    // 0x141922fbc: or rax, r11
    rax = v6143;

    // 0x141922fbf: imul rax, rdi
    rax = v6133;

    // 0x141922fc3: sub r12, rax
    r12 = t17;

    // 0x141922fca: mov r13, rdx
    r13 = v6000;

    // 0x141922fcd: or rsi, rcx
    rsi = v6046;

    // 0x141922fd0: sub rdi, rax
    rdi = t18;

    // 0x141922fd3: sub rdi, r12
    rdi = v6182;

    // 0x141922fda: add rax, rbx
    rax = t19;

    // 0x141922fdd: add rax, r12
    rax = v6202;

    // 0x141922fea: add rsi, rax
    rsi = t20;

    // 0x141922fed: add rsi, rdi
    rsi = v6220;

    // 0x141922ff0: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3244;

    // 0x141922ffd: mov rax, qword ptr [rbp - 0x80]
    rax = v4974;

    // 0x141923001: or rax, qword ptr [rbp - 0x88]
    rax = v4880;

    // 0x141923008: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x14192300f: mov rax, qword ptr [rbp - 0x48]
    rax = v5594;

    // 0x141923017: mov rax, qword ptr [rbp - 0x38]
    rax = v5697;

    // 0x141923025: mov rax, qword ptr [rbp - 0x10]
    rax = v5783;

    // 0x14192302e: mov rax, qword ptr [rbp - 0x40]
    rax = v5921;

    // 0x141923056: mov r14, qword ptr [rbp - 0x18]
    r14 = v5446;

    // 0x141923067: imul rdx, rax
    rdx = v6375;

    // 0x141923078: imul rax, qword ptr [rbp - 0x100]
    rax = v2807;

    // 0x141923088: mov rax, qword ptr [rbp - 0xe8]
    rax = v3395;

    // 0x14192308f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3563;

    // 0x141923096: sub rax, rdx
    rax = v6406;

    // 0x14192309d: add rax, rdx
    rax = v6408;

    // 0x1419230b2: mov r9, qword ptr [rbp - 0x30]
    r9 = v4032;

    // 0x1419230ba: mov rdx, rax
    rdx = v6445;

    // 0x1419230bd: mov r8, qword ptr [rbp - 0x60]
    r8 = v3313;

    // 0x1419230e6: sub rax, rcx
    rax = v6445;

    // 0x1419230e9: add rdx, rax
    rdx = v6473;

    // 0x1419230f0: mov rsi, rax
    rsi = v6485;

    // 0x1419230f3: sub rsi, rdx
    rsi = v6505;

    // 0x141923100: add rdi, rsi
    rdi = v6515;

    // 0x141923103: add rax, qword ptr [rbp - 0x78]
    rax = v5056;

    // 0x141923107: mov r15, qword ptr [rbp - 0x28]
    r15 = v4863;

    // 0x14192310f: sub rax, rdx
    rax = v6525;

    // 0x141923112: sub rax, rdi
    rax = v6539;

    // 0x141923130: add rsi, r8
    rsi = v6451;

    // 0x141923133: add rsi, rcx
    rsi = v6571;

    // 0x141923136: add rsi, rdx
    rsi = v6579;

    // 0x141923139: add rsi, rdi
    rsi = v6587;

    // 0x141923149: mov r10, qword ptr [rbp - 0x68]
    r10 = v5043;

    // 0x141923151: add rcx, rax
    rcx = v6605;

    // 0x141923182: imul rax, rbx
    rax = v6667;

    // 0x141923190: imul rsi, rbx
    rsi = v6673;

    // 0x1419231a6: sub rsi, rdx
    rsi = v6675;

    // 0x1419231ba: sub rsi, rdi
    rsi = v6687;

    // 0x1419231c4: sub rsi, rcx
    rsi = v6709;

    // 0x1419231d8: sub rsi, r8
    rsi = v6729;

    // 0x1419231df: sub rsi, r10
    rsi = v6751;

    // 0x1419231fa: add rax, rdx
    rax = v6785;

    // 0x1419231fd: add rax, rdi
    rax = v6793;

    // 0x141923200: add rax, rcx
    rax = v6801;

    // 0x141923203: add rax, r8
    rax = v6809;

    // 0x141923206: add rax, r10
    rax = v6817;

    // 0x141923209: add rax, r9
    rax = v6825;

    // 0x141923224: pop rbp
    rbp = v2057;

    // 0x14040e889: mov rsp, r12
    rsp = v6261;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6276;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5759;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6300;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v6313;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6098;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6228;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6391;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6422;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6891;

    // 0x14014ff7b: mov rax, rcx
    rax = v6885;

    // 0x14014ff88: mov r10, rsi
    r10 = v7019;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7027;

    // 0x14014ff96: mov rcx, r10
    rcx = v7027;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6941;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v6915;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v7083;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v7146;

    // 0x140097d94: mov rax, rcx
    rax = v7123;

    // 0x140097da1: mov r10, rcx
    r10 = v7123;

    // 0x140097da8: mov rsi, r10
    rsi = v7204;

    // 0x140097daf: mov rcx, r10
    rcx = v7204;

    // 0x140097db6: shr rsi, cl
    rsi = v7210;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v7259;

    // 0x140097e1c: mov rax, r10
    rax = v7296;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t21;
    *(uint8_t*)0x7fff001fee4e = t22;
    *(uint8_t*)0x7fff001fee4d = t23;
    *(uint8_t*)0x7fff001fee4c = t24;
    *(uint8_t*)0x7fff001fee4b = t25;
    *(uint8_t*)0x7fff001fee4a = t26;
    *(uint8_t*)0x7fff001fee49 = t27;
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
    *(uint8_t*)0x7fff001fee77 = t28;
    *(uint8_t*)0x7fff001fee76 = t29;
    *(uint8_t*)0x7fff001fee75 = t30;
    *(uint8_t*)0x7fff001fee74 = t31;
    *(uint8_t*)0x7fff001fee73 = t32;
    *(uint8_t*)0x7fff001fee72 = t33;
    *(uint8_t*)0x7fff001fee71 = t34;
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
    *(uint8_t*)0x7fff001fee97 = t35;
    *(uint8_t*)0x7fff001fee96 = t36;
    *(uint8_t*)0x7fff001fee95 = t37;
    *(uint8_t*)0x7fff001fee94 = t38;
    *(uint8_t*)0x7fff001fee93 = t39;
    *(uint8_t*)0x7fff001fee92 = t40;
    *(uint8_t*)0x7fff001fee91 = t41;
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
    *(uint8_t*)0x7fff001feecf = t42;
    *(uint8_t*)0x7fff001feece = t43;
    *(uint8_t*)0x7fff001feecd = t44;
    *(uint8_t*)0x7fff001feecc = t45;
    *(uint8_t*)0x7fff001feecb = t46;
    *(uint8_t*)0x7fff001feeca = t47;
    *(uint8_t*)0x7fff001feec9 = t48;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t49;
    *(uint8_t*)0x7fff001fee26 = t50;
    *(uint8_t*)0x7fff001fee25 = t51;
    *(uint8_t*)0x7fff001fee24 = t52;
    *(uint8_t*)0x7fff001fee23 = t53;
    *(uint8_t*)0x7fff001fee22 = t54;
    *(uint8_t*)0x7fff001fee21 = t55;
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
    *(uint8_t*)0x7fff001fef2f = t56;
    *(uint8_t*)0x7fff001fef2e = t57;
    *(uint8_t*)0x7fff001fef2d = t58;
    *(uint8_t*)0x7fff001fef2c = t59;
    *(uint8_t*)0x7fff001fef2b = t60;
    *(uint8_t*)0x7fff001fef2a = t61;
    *(uint8_t*)0x7fff001fef29 = t62;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t63;
    *(uint8_t*)0x7fff001fef3e = t64;
    *(uint8_t*)0x7fff001fef3d = t65;
    *(uint8_t*)0x7fff001fef3c = t66;
    *(uint8_t*)0x7fff001fef3b = t67;
    *(uint8_t*)0x7fff001fef3a = t68;
    *(uint8_t*)0x7fff001fef39 = t69;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t70;
    *(uint8_t*)0x7fff001fef46 = t71;
    *(uint8_t*)0x7fff001fef45 = t72;
    *(uint8_t*)0x7fff001fef44 = t73;
    *(uint8_t*)0x7fff001fef43 = t74;
    *(uint8_t*)0x7fff001fef42 = t75;
    *(uint8_t*)0x7fff001fef41 = t76;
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
    *(uint8_t*)0x7fff001fef67 = t77;
    *(uint8_t*)0x7fff001fef66 = t78;
    *(uint8_t*)0x7fff001fef65 = t79;
    *(uint8_t*)0x7fff001fef64 = t80;
    *(uint8_t*)0x7fff001fef63 = t81;
    *(uint8_t*)0x7fff001fef62 = t82;
    *(uint8_t*)0x7fff001fef61 = t83;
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
    *(uint8_t*)0x7fff001fef97 = t84;
    *(uint8_t*)0x7fff001fef96 = t85;
    *(uint8_t*)0x7fff001fef95 = t86;
    *(uint8_t*)0x7fff001fef94 = t87;
    *(uint8_t*)0x7fff001fef93 = t88;
    *(uint8_t*)0x7fff001fef92 = t89;
    *(uint8_t*)0x7fff001fef91 = t90;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t91;
    *(uint8_t*)0x7fff001fef9e = t92;
    *(uint8_t*)0x7fff001fef9d = t93;
    *(uint8_t*)0x7fff001fef9c = t94;
    *(uint8_t*)0x7fff001fef9b = t95;
    *(uint8_t*)0x7fff001fef9a = t96;
    *(uint8_t*)0x7fff001fef99 = t97;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t98;
    *(uint8_t*)0x7fff001fefb6 = t99;
    *(uint8_t*)0x7fff001fefb5 = t100;
    *(uint8_t*)0x7fff001fefb4 = t101;
    *(uint8_t*)0x7fff001fefb3 = t102;
    *(uint8_t*)0x7fff001fefb2 = t103;
    *(uint8_t*)0x7fff001fefb1 = t104;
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

    // 0x1403f47f7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142574808: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142574819: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419224d5: push rbp
    *(uint8_t*)0x7fff001fee37 = t77;
    *(uint8_t*)0x7fff001fee36 = t78;
    *(uint8_t*)0x7fff001fee35 = t79;
    *(uint8_t*)0x7fff001fee34 = t80;
    *(uint8_t*)0x7fff001fee33 = t81;
    *(uint8_t*)0x7fff001fee32 = t82;
    *(uint8_t*)0x7fff001fee31 = t83;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419224f0: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2794;

    // 0x1419224ff: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t105;
    *(uint8_t*)0x7fff001fed36 = t106;
    *(uint8_t*)0x7fff001fed35 = t107;
    *(uint8_t*)0x7fff001fed34 = t108;
    *(uint8_t*)0x7fff001fed33 = t109;
    *(uint8_t*)0x7fff001fed32 = t110;
    *(uint8_t*)0x7fff001fed31 = t111;
    *(uint64_t*)0x7fff001fed30 = v2807;

    // 0x141922525: cmp r8, rcx
    *(bytes<0>*)<sym> = t112;

    // 0x141922528: adc eax, edx
    *(bytes<0>*)<sym> = t113;

    // 0x1419225ac: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3023;

    // 0x1419225f4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3110;

    // 0x14192263e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141922645: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3214;

    // 0x14192266c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xceb4c020da93e1b3;

    // 0x14192266f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141922680: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xceb4c020da93e1b4;

    // 0x1419226a5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x6d;
    *(uint8_t*)0x7fff001fedd6 = 0x83;
    *(uint8_t*)0x7fff001fedd5 = 0x17;
    *(uint8_t*)0x7fff001fedd4 = 0x63;
    *(uint8_t*)0x7fff001fedd3 = 0x59;
    *(uint8_t*)0x7fff001fedd2 = 0xb9;
    *(uint8_t*)0x7fff001fedd1 = 0x73;
    *(uint64_t*)0x7fff001fedd0 = v3313;

    // 0x1419226ae: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t114;
    *(uint8_t*)0x7fff001fedfe = t115;
    *(uint8_t*)0x7fff001fedfd = t116;
    *(uint8_t*)0x7fff001fedfc = t117;
    *(uint8_t*)0x7fff001fedfb = t118;
    *(uint8_t*)0x7fff001fedfa = t119;
    *(uint8_t*)0x7fff001fedf9 = t120;
    *(uint64_t*)0x7fff001fedf8 = v3326;

    // 0x1419226b7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t121;
    *(uint8_t*)0x7fff001fed86 = t122;
    *(uint8_t*)0x7fff001fed85 = t123;
    *(uint8_t*)0x7fff001fed84 = t124;
    *(uint8_t*)0x7fff001fed83 = t125;
    *(uint8_t*)0x7fff001fed82 = t126;
    *(uint8_t*)0x7fff001fed81 = t127;
    *(uint64_t*)0x7fff001fed80 = v3339;

    // 0x1419226c3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3352;

    // 0x1419226df: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t128;
    *(uint8_t*)0x7fff001fedf6 = t129;
    *(uint8_t*)0x7fff001fedf5 = t130;
    *(uint8_t*)0x7fff001fedf4 = t131;
    *(uint8_t*)0x7fff001fedf3 = t132;
    *(uint8_t*)0x7fff001fedf2 = t133;
    *(uint8_t*)0x7fff001fedf1 = t134;
    *(uint64_t*)0x7fff001fedf0 = v3369;

    // 0x1419226eb: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t135;
    *(uint8_t*)0x7fff001fed5e = t136;
    *(uint8_t*)0x7fff001fed5d = t137;
    *(uint8_t*)0x7fff001fed5c = t138;
    *(uint8_t*)0x7fff001fed5b = t139;
    *(uint8_t*)0x7fff001fed5a = t140;
    *(uint8_t*)0x7fff001fed59 = t141;
    *(uint64_t*)0x7fff001fed58 = v3382;

    // 0x1419226fa: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t142;
    *(uint8_t*)0x7fff001fed4e = t143;
    *(uint8_t*)0x7fff001fed4d = t144;
    *(uint8_t*)0x7fff001fed4c = t145;
    *(uint8_t*)0x7fff001fed4b = t146;
    *(uint8_t*)0x7fff001fed4a = t147;
    *(uint8_t*)0x7fff001fed49 = t148;
    *(uint64_t*)0x7fff001fed48 = v3395;

    // 0x141922705: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3408;

    // 0x141922712: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3367;

    // 0x14192274e: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3497;

    // 0x141922787: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3563;

    // 0x1419227b5: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3244;

    // 0x1419227cf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x6c;
    *(uint8_t*)0x7fff001fee16 = 0x30;
    *(uint8_t*)0x7fff001fee15 = 0xcf;
    *(uint8_t*)0x7fff001fee14 = 0x32;
    *(uint8_t*)0x7fff001fee13 = 0x31;
    *(uint8_t*)0x7fff001fee12 = 0x60;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3277;

    // 0x1419227e7: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3674;

    // 0x141922918: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4032;

    // 0x141922961: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xf9;
    *(uint8_t*)0x7fff001fed76 = 0x1b;
    *(uint8_t*)0x7fff001fed75 = 0xdd;
    *(uint8_t*)0x7fff001fed74 = 0xb4;
    *(uint8_t*)0x7fff001fed73 = 0xd8;
    *(uint8_t*)0x7fff001fed72 = 0xac;
    *(uint8_t*)0x7fff001fed71 = 0x27;
    *(uint64_t*)0x7fff001fed70 = v4129;

    // 0x141922971: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141922a2c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4371;

    // 0x141922a79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141922aaf: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4530;

    // 0x141922abd: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xe3;
    *(uint8_t*)0x7fff001feda6 = 0x5e;
    *(uint8_t*)0x7fff001feda5 = 0xb9;
    *(uint8_t*)0x7fff001feda4 = 0x4a;
    *(uint8_t*)0x7fff001feda3 = 0xc2;
    *(uint8_t*)0x7fff001feda2 = 0xd8;
    *(uint8_t*)0x7fff001feda1 = 0xd9;
    *(uint64_t*)0x7fff001feda0 = v4559;

    // 0x141922aec: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb723a1a3340c1363;

    // 0x141922aef: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141922aff: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb723a1a3340c1364;

    // 0x141922baf: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4644;

    // 0x141922bca: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4863;

    // 0x141922bd5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4880;

    // 0x141922c20: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4974;

    // 0x141922c61: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x46;
    *(uint8_t*)0x7fff001fedbe = 0x67;
    *(uint8_t*)0x7fff001fedbd = 0x22;
    *(uint8_t*)0x7fff001fedbc = 0x90;
    *(uint8_t*)0x7fff001fedbb = 0x3c;
    *(uint8_t*)0x7fff001fedba = 0xe5;
    *(uint8_t*)0x7fff001fedb9 = 0x27;
    *(uint64_t*)0x7fff001fedb8 = v5056;

    // 0x141922d69: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5043;

    // 0x141922ddf: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5446;

    // 0x141922e03: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xb9;
    *(uint8_t*)0x7fff001fedee = 0x9e;
    *(uint8_t*)0x7fff001feded = 0x10;
    *(uint8_t*)0x7fff001fedec = 0xa7;
    *(uint8_t*)0x7fff001fedeb = 0xf;
    *(uint8_t*)0x7fff001fedea = 0xb1;
    *(uint8_t*)0x7fff001fede9 = 0xf4;
    *(uint64_t*)0x7fff001fede8 = v5594;

    // 0x141922e4f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5697;

    // 0x141922ea0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5783;

    // 0x141922eca: cmp r10, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x141922ed8: cmp r10, rax
    *(bytes<0>*)<sym> = v5828;

    // 0x141922ef4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5921;

    // 0x141923013: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xb9;
    *(uint8_t*)0x7fff001fee46 = 0x9e;
    *(uint8_t*)0x7fff001fee45 = 0x10;
    *(uint8_t*)0x7fff001fee44 = 0xa7;
    *(uint8_t*)0x7fff001fee43 = 0xf;
    *(uint8_t*)0x7fff001fee42 = 0xb1;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v6263;

    // 0x14192301b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6276;

    // 0x141923020: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = 0x6e;
    *(uint8_t*)0x7fff001fee76 = 0xe;
    *(uint8_t*)0x7fff001fee75 = 0xf6;
    *(uint8_t*)0x7fff001fee74 = 0x51;
    *(uint8_t*)0x7fff001fee73 = 0x5c;
    *(uint8_t*)0x7fff001fee72 = 0x70;
    *(uint8_t*)0x7fff001fee71 = 0x10;
    *(uint64_t*)0x7fff001fee70 = v5759;

    // 0x141923029: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6300;

    // 0x141923032: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6313;

    // 0x14192303a: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v6098;

    // 0x141923042: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t149;
    *(uint8_t*)0x7fff001fef46 = t150;
    *(uint8_t*)0x7fff001fef45 = t151;
    *(uint8_t*)0x7fff001fef44 = t152;
    *(uint8_t*)0x7fff001fef43 = t153;
    *(uint8_t*)0x7fff001fef42 = t154;
    *(uint8_t*)0x7fff001fef41 = t155;
    *(uint64_t*)0x7fff001fef40 = v6228;

    // 0x141923080: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t156;
    *(uint8_t*)0x7fff001fef9e = t157;
    *(uint8_t*)0x7fff001fef9d = t158;
    *(uint8_t*)0x7fff001fef9c = t159;
    *(uint8_t*)0x7fff001fef9b = t160;
    *(uint8_t*)0x7fff001fef9a = t161;
    *(uint8_t*)0x7fff001fef99 = t162;
    *(uint64_t*)0x7fff001fef98 = v6391;

    // 0x1419230a0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6422;

    // 0x141923154: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6619;

    // 0x141923170: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6648;

    // 0x14040e88c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x14040e891;

    // 0x14040e899: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x14040e89d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t163;
    *(uint8_t*)0x7fff001feff6 = t164;
    *(uint8_t*)0x7fff001feff5 = t165;
    *(uint8_t*)0x7fff001feff4 = t166;
    *(uint8_t*)0x7fff001feff3 = t167;
    *(uint8_t*)0x7fff001feff2 = t168;
    *(uint8_t*)0x7fff001feff1 = t169;
    *(uint64_t*)0x7fff001feff0 = v6897;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t170;
    *(uint8_t*)0x7fff001fefee = t171;
    *(uint8_t*)0x7fff001fefed = t172;
    *(uint8_t*)0x7fff001fefec = t173;
    *(uint8_t*)0x7fff001fefeb = t174;
    *(uint8_t*)0x7fff001fefea = t175;
    *(uint8_t*)0x7fff001fefe9 = t176;
    *(uint64_t*)0x7fff001fefe8 = v6905;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t177;
    *(uint8_t*)0x7fff001fefe6 = t178;
    *(uint8_t*)0x7fff001fefe5 = t179;
    *(uint8_t*)0x7fff001fefe4 = t180;
    *(uint8_t*)0x7fff001fefe3 = t181;
    *(uint8_t*)0x7fff001fefe2 = t182;
    *(uint8_t*)0x7fff001fefe1 = t183;
    *(uint64_t*)0x7fff001fefe0 = v6937;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t184;
    *(uint8_t*)0x7fff001fefde = t185;
    *(uint8_t*)0x7fff001fefdd = t186;
    *(uint8_t*)0x7fff001fefdc = t187;
    *(uint8_t*)0x7fff001fefdb = t188;
    *(uint8_t*)0x7fff001fefda = t189;
    *(uint8_t*)0x7fff001fefd9 = t190;
    *(uint64_t*)0x7fff001fefd8 = v6935;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0xe;
    *(uint8_t*)0x7fff001fefa5 = 0xf6;
    *(uint8_t*)0x7fff001fefa4 = 0x51;
    *(uint8_t*)0x7fff001fefa3 = 0x5c;
    *(uint8_t*)0x7fff001fefa2 = 0x70;
    *(uint8_t*)0x7fff001fefa1 = 0x10;
    *(uint64_t*)0x7fff001fefa0 = v7019;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7056;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x16;
    *(uint8_t*)0x7fff001fef96 = 0xe1;
    *(uint8_t*)0x7fff001fef95 = 0x72;
    *(uint8_t*)0x7fff001fef94 = 0x3a;
    *(uint8_t*)0x7fff001fef93 = 0xc;
    *(uint8_t*)0x7fff001fef92 = 0x47;
    *(uint8_t*)0x7fff001fef91 = 0x6b;
    *(uint64_t*)0x7fff001fef90 = v7069;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
