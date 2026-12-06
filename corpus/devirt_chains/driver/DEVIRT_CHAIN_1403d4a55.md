# Devirtualized pseudocode — chain driver_1403d4a55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d4a55` |
| seed | `0x823bfee505d2aa6c` |
| insns_emulated | `2843` |
| expected_insns | `419` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1274` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 410 |
| raw mem_writes | 5531 |
| stmts after lifting | 1301 |
| constant-only writes before fold | 831 |
| constant-only writes after fold  | 831 |
| byte-stores coalesced | 74 |
| stmts killed by DCE | 346 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.02 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1276
```

## CSE common sub-expressions

```
    t1 = (v2929 & v2914)
    t2 = (v2976 >> 0x16)
    t3 = (v2978 & v2914)
    t4 = (v3115 >> 0x2c)
    t5 = (v3101 & v3156)
    t6 = (v3172 >> 0x22)
    t7 = (v3069 >> 0x21)
    t8 = zext<?>(v3321)
    t9 = (v3103 & v3338)
   t10 = (v3359 << 0x22)
   t11 = (v3407 | v3340)
   t12 = (v3763 - v3349)
   t13 = zext<?>(v4396)
   t14 = (v3765 - v4397)
   t15 = (v4438 - v4430)
   t16 = (v4448 + v4440)
   t17 = -(v4528)
   t18 = (v4651 - v4649)
   t19 = extract<63:56>(v2048)
   t20 = extract<55:48>(v2048)
   t21 = extract<47:40>(v2048)
   t22 = extract<39:32>(v2048)
   t23 = extract<31:24>(v2048)
   t24 = extract<23:16>(v2048)
   t25 = extract<15:8>(v2048)
   t26 = extract<63:56>(v2050)
   t27 = extract<55:48>(v2050)
   t28 = extract<47:40>(v2050)
   t29 = extract<39:32>(v2050)
   t30 = extract<31:24>(v2050)
   t31 = extract<23:16>(v2050)
   t32 = extract<15:8>(v2050)
   t33 = extract<63:56>(v2054)
   t34 = extract<55:48>(v2054)
   t35 = extract<47:40>(v2054)
   t36 = extract<39:32>(v2054)
   t37 = extract<31:24>(v2054)
   t38 = extract<23:16>(v2054)
   t39 = extract<15:8>(v2054)
   t40 = extract<63:56>(v2058)
   t41 = extract<55:48>(v2058)
   t42 = extract<47:40>(v2058)
   t43 = extract<39:32>(v2058)
   t44 = extract<31:24>(v2058)
   t45 = extract<23:16>(v2058)
   t46 = extract<15:8>(v2058)
   t47 = extract<63:56>(v2056)
   t48 = extract<55:48>(v2056)
   t49 = extract<47:40>(v2056)
   t50 = extract<39:32>(v2056)
   t51 = extract<31:24>(v2056)
   t52 = extract<23:16>(v2056)
   t53 = extract<15:8>(v2056)
   t54 = extract<63:56>(v2051)
   t55 = extract<55:48>(v2051)
   t56 = extract<47:40>(v2051)
   t57 = extract<39:32>(v2051)
   t58 = extract<31:24>(v2051)
   t59 = extract<23:16>(v2051)
   t60 = extract<15:8>(v2051)
   t61 = extract<63:56>(v2053)
   t62 = extract<55:48>(v2053)
   t63 = extract<47:40>(v2053)
   t64 = extract<39:32>(v2053)
   t65 = extract<31:24>(v2053)
   t66 = extract<23:16>(v2053)
   t67 = extract<15:8>(v2053)
   t68 = extract<63:56>(v2055)
   t69 = extract<55:48>(v2055)
   t70 = extract<47:40>(v2055)
   t71 = extract<39:32>(v2055)
   t72 = extract<31:24>(v2055)
   t73 = extract<23:16>(v2055)
   t74 = extract<15:8>(v2055)
   t75 = extract<63:56>(v2057)
   t76 = extract<55:48>(v2057)
   t77 = extract<47:40>(v2057)
   t78 = extract<39:32>(v2057)
   t79 = extract<31:24>(v2057)
   t80 = extract<23:16>(v2057)
   t81 = extract<15:8>(v2057)
   t82 = extract<63:56>(v2403)
   t83 = extract<55:48>(v2403)
   t84 = extract<47:40>(v2403)
   t85 = extract<39:32>(v2403)
   t86 = extract<31:24>(v2403)
   t87 = extract<23:16>(v2403)
   t88 = extract<15:8>(v2403)
   t89 = extract<63:56>(v2059)
   t90 = extract<55:48>(v2059)
   t91 = extract<47:40>(v2059)
   t92 = extract<39:32>(v2059)
   t93 = extract<31:24>(v2059)
   t94 = extract<23:16>(v2059)
   t95 = extract<15:8>(v2059)
   t96 = extract<63:56>(v2049)
   t97 = extract<55:48>(v2049)
   t98 = extract<47:40>(v2049)
   t99 = extract<39:32>(v2049)
  t100 = extract<31:24>(v2049)
  t101 = extract<23:16>(v2049)
  t102 = extract<15:8>(v2049)
  t103 = extract<63:56>(v2807)
  t104 = extract<55:48>(v2807)
  t105 = extract<47:40>(v2807)
  t106 = extract<39:32>(v2807)
  t107 = extract<31:24>(v2807)
  t108 = extract<23:16>(v2807)
  t109 = extract<15:8>(v2807)
  t110 = (extract<31:0>(v3174) + zext<?>(v3315))
  t111 = extract<63:56>(v3414)
  t112 = extract<55:48>(v3414)
  t113 = extract<47:40>(v3414)
  t114 = extract<39:32>(v3414)
  t115 = extract<31:24>(v3414)
  t116 = extract<23:16>(v3414)
  t117 = extract<15:8>(v3414)
  t118 = extract<63:56>(v3767)
  t119 = extract<55:48>(v3767)
  t120 = extract<47:40>(v3767)
  t121 = extract<39:32>(v3767)
  t122 = extract<31:24>(v3767)
  t123 = extract<23:16>(v3767)
  t124 = extract<15:8>(v3767)
  t125 = extract<63:56>(v3780)
  t126 = extract<55:48>(v3780)
  t127 = extract<47:40>(v3780)
  t128 = extract<39:32>(v3780)
  t129 = extract<31:24>(v3780)
  t130 = extract<23:16>(v3780)
  t131 = extract<15:8>(v3780)
  t132 = extract<63:56>(v3793)
  t133 = extract<55:48>(v3793)
  t134 = extract<47:40>(v3793)
  t135 = extract<39:32>(v3793)
  t136 = extract<31:24>(v3793)
  t137 = extract<23:16>(v3793)
  t138 = extract<15:8>(v3793)
  t139 = extract<63:56>(v3806)
  t140 = extract<55:48>(v3806)
  t141 = extract<47:40>(v3806)
  t142 = extract<39:32>(v3806)
  t143 = extract<31:24>(v3806)
  t144 = extract<23:16>(v3806)
  t145 = extract<15:8>(v3806)
  t146 = extract<63:56>(v3421)
  t147 = extract<55:48>(v3421)
  t148 = extract<47:40>(v3421)
  t149 = extract<39:32>(v3421)
  t150 = extract<31:24>(v3421)
  t151 = extract<23:16>(v3421)
  t152 = extract<15:8>(v3421)
  t153 = extract<31:0>(v4394)
  t154 = extract<63:56>(v4411)
  t155 = extract<55:48>(v4411)
  t156 = extract<47:40>(v4411)
  t157 = extract<39:32>(v4411)
  t158 = extract<31:24>(v4394)
  t159 = extract<23:16>(v4394)
  t160 = extract<15:8>(v4394)
  t161 = extract<63:56>(v4552)
  t162 = extract<55:48>(v4552)
  t163 = extract<47:40>(v4552)
  t164 = extract<39:32>(v4552)
  t165 = extract<31:24>(v4552)
  t166 = extract<23:16>(v4552)
  t167 = extract<15:8>(v4552)
  t168 = extract<63:56>(v4634)
  t169 = extract<55:48>(v4634)
  t170 = extract<47:40>(v4634)
  t171 = extract<39:32>(v4634)
  t172 = extract<31:24>(v4634)
  t173 = extract<23:16>(v4634)
  t174 = extract<15:8>(v4634)
  t175 = extract<63:56>(v4665)
  t176 = extract<55:48>(v4665)
  t177 = extract<47:40>(v4665)
  t178 = extract<39:32>(v4665)
  t179 = extract<31:24>(v4665)
  t180 = extract<23:16>(v4665)
  t181 = extract<15:8>(v4665)
  t182 = extract<7:0>(v4808)
  t183 = (0x2 * extract<7:0>(v4808))
  t184 = (0x3 * extract<7:0>(v4808))
  t185 = (0x4 * extract<7:0>(v4808))
  t186 = (0x5 * extract<7:0>(v4808))
  t187 = (0x6 * extract<7:0>(v4808))
  t188 = (0x7 * extract<7:0>(v4808))
  t189 = (0x8 * extract<7:0>(v4808))
  t190 = (0x9 * extract<7:0>(v4808))
  t191 = (0xa * extract<7:0>(v4808))
  t192 = (0xb * extract<7:0>(v4808))
  t193 = (0xc * extract<7:0>(v4808))
  t194 = (0xd * extract<7:0>(v4808))
  t195 = (0xe * extract<7:0>(v4808))
  t196 = (0xf * extract<7:0>(v4808))
  t197 = (0x10 * extract<7:0>(v4808))
  t198 = (0x11 * extract<7:0>(v4808))
  t199 = (0x12 * extract<7:0>(v4808))
  t200 = (0x13 * extract<7:0>(v4808))
  t201 = (0x14 * extract<7:0>(v4808))
  t202 = (0x15 * extract<7:0>(v4808))
  t203 = (0x16 * extract<7:0>(v4808))
  t204 = (0x17 * extract<7:0>(v4808))
  t205 = (0x18 * extract<7:0>(v4808))
  t206 = (0x19 * extract<7:0>(v4808))
  t207 = (0x1a * extract<7:0>(v4808))
  t208 = (0x1b * extract<7:0>(v4808))
  t209 = (0x1c * extract<7:0>(v4808))
  t210 = (0x1d * extract<7:0>(v4808))
  t211 = (0x1e * extract<7:0>(v4808))
  t212 = (0x1f * extract<7:0>(v4808))
  t213 = (0x20 * extract<7:0>(v4808))
  t214 = (0x21 * extract<7:0>(v4808))
  t215 = (0x22 * extract<7:0>(v4808))
  t216 = (0x23 * extract<7:0>(v4808))
  t217 = (0x24 * extract<7:0>(v4808))
  t218 = (0x25 * extract<7:0>(v4808))
  t219 = (0x26 * extract<7:0>(v4808))
  t220 = (0x27 * extract<7:0>(v4808))
  t221 = (0x28 * extract<7:0>(v4808))
  t222 = (0x29 * extract<7:0>(v4808))
  t223 = (0x2a * extract<7:0>(v4808))
  t224 = (0x2b * extract<7:0>(v4808))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141af57a4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141faf628: mov rbp, rsp
    rbp = v2770;

    // 0x141faf632: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141faf63e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141faf646: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141faf64e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141faf6af: mov rdi, r8
    rdi = v2807;

    // 0x141faf6b6: mov rdx, r8
    rdx = v2807;

    // 0x141faf6b9: and rdx, rcx
    rdx = t1;

    // 0x141faf6bc: mov rax, rsi
    rax = v2805;

    // 0x141faf6c2: mov r8, rsi
    r8 = v2805;

    // 0x141faf6c5: mov r15, rsi
    r15 = v2805;

    // 0x141faf6d3: mov rsi, rdi
    rsi = v2916;

    // 0x141faf6d6: shr rsi, 0x16
    rsi = t2;

    // 0x141faf6da: and rsi, rcx
    rsi = t3;

    // 0x141faf6e5: mov r13, rdx
    r13 = v2931;

    // 0x141faf6f0: mov rcx, r13
    rcx = v3009;

    // 0x141faf6f7: add rcx, rdx
    rcx = v3005;

    // 0x141faf6fa: mov rdi, rsi
    rdi = v2985;

    // 0x141faf701: mov rbx, rdi
    rbx = v3032;

    // 0x141faf708: add rbx, rcx
    rbx = v3022;

    // 0x141faf71b: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141faf727: mov r12, rbx
    r12 = v3045;

    // 0x141faf72a: lea r10, [rbx + r14]
    r10 = v3069;

    // 0x141faf731: add rbx, rbx
    rbx = v3086;

    // 0x141faf734: mov r11, r10
    r11 = v3084;

    // 0x141faf737: sub r10, rbx
    r10 = v3084;

    // 0x141faf73e: mov r8, qword ptr [rbp - 0x10]
    r8 = v2807;

    // 0x141faf742: shr r8, 0x2c
    r8 = t4;

    // 0x141faf74e: mov rax, qword ptr [rbp - 0x20]
    rax = v2895;

    // 0x141faf752: imul rax, qword ptr [rbp - 0x18]
    rax = v3139;

    // 0x141faf768: and r11, rax
    r11 = t5;

    // 0x141faf76b: mov r8, r14
    r8 = v3069;

    // 0x141faf76e: shr r8, 0x22
    r8 = t6;

    // 0x141faf772: mov rbx, r9
    rbx = v3062;

    // 0x141faf7a6: shr r14, 0x21
    r14 = t7;

    // 0x141faf7b3: adc ebx, r8d
    rbx = t8;

    // 0x141faf7b6: add ebx, ecx
    rbx = t8;

    // 0x141faf7c2: and r10, rax
    r10 = t9;

    // 0x141faf7c5: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x141faf7d1: sbb ebx, r9d
    rbx = t8;

    // 0x141faf7de: mov rdx, r13
    rdx = v3349;

    // 0x141faf7e8: mov rcx, rdx
    rcx = v3378;

    // 0x141faf7ef: mov rdi, rdx
    rdi = v3378;

    // 0x141faf7f9: shl rbx, 0x22
    rbx = t10;

    // 0x141faf7fd: or rbx, r10
    rbx = t11;

    // 0x141faf800: mov r10, rbx
    r10 = v3414;

    // 0x141faf818: mov rsi, r13
    rsi = v3349;

    // 0x141faf822: mov rcx, rsi
    rcx = v3456;

    // 0x141faf829: mov rax, rsi
    rax = v3456;

    // 0x141faf847: mov r9, r13
    r9 = v3349;

    // 0x141faf851: mov rcx, r9
    rcx = v3514;

    // 0x141faf858: mov rsi, r9
    rsi = v3514;

    // 0x141faf883: mov r8, r13
    r8 = v3349;

    // 0x141faf88d: mov rcx, r8
    rcx = v3582;

    // 0x141faf894: mov r9, r8
    r9 = v3582;

    // 0x141faf8b2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2809;

    // 0x141faf8c5: imul rsi, rbx
    rsi = v3642;

    // 0x141faf8fc: mov r8, r13
    r8 = v3349;

    // 0x141faf906: mov rcx, r8
    rcx = v3721;

    // 0x141faf90d: mov r9, r8
    r9 = v3721;

    // 0x141faf917: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141faf91f: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x141faf924: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141faf929: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141faf932: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141faf93e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141faf94a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141faf95a: mov r11, qword ptr [rbp - 0x20]
    r11 = v3141;

    // 0x141faf98a: mov r8, r13
    r8 = v3349;

    // 0x141faf994: mov rcx, r8
    rcx = v3882;

    // 0x141faf99b: mov rax, r8
    rax = v3882;

    // 0x141faf9bd: mov rdi, r13
    rdi = v3349;

    // 0x141faf9c7: mov rcx, rdi
    rcx = v3944;

    // 0x141faf9ce: mov rdx, rdi
    rdx = v3944;

    // 0x141faf9ec: mov rdi, r13
    rdi = v3349;

    // 0x141faf9f6: mov rcx, rdi
    rcx = v4002;

    // 0x141faf9fd: mov r8, rdi
    r8 = v4002;

    // 0x141fafa38: mov rdi, r13
    rdi = v3349;

    // 0x141fafa42: mov rcx, rdi
    rcx = v4085;

    // 0x141fafa49: mov r8, rdi
    r8 = v4085;

    // 0x141fafa74: mov r9, r11
    r9 = v4141;

    // 0x141fafa77: sub r9, r10
    r9 = v4143;

    // 0x141fafa7a: imul r9, rbx
    r9 = v4145;

    // 0x141fafa94: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2809;

    // 0x141fafaa0: sub r14, r13
    r14 = t12;

    // 0x141fafaa9: or rdx, rdi
    rdx = v4173;

    // 0x141fafab0: add r14, r13
    r14 = v3349;

    // 0x141fafab3: mov r8, r13
    r8 = v3349;

    // 0x141fafac7: mov rcx, r8
    rcx = v4247;

    // 0x141faface: mov r13, r8
    r13 = v4247;

    // 0x141fafaec: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3750;

    // 0x141fafaf3: lea r8, [r10 + rcx]
    r8 = v4296;

    // 0x141fafafa: sub r13, r10
    r13 = v4287;

    // 0x141fafb21: add rcx, r10
    rcx = v4352;

    // 0x141fafb2d: mov r14, qword ptr [rbp - 0x48]
    r14 = v3793;

    // 0x141fafb31: mov r9d, r14d
    r9 = t13;

    // 0x141fafb34: sub r15, r9
    r15 = t14;

    // 0x141fafb3b: add r15, r9
    r15 = v4397;

    // 0x141fafb47: mov r10, qword ptr [rbp - 0x50]
    r10 = v3780;

    // 0x141fafb4b: sub r10, rsi
    r10 = t15;

    // 0x141fafb58: add r9, r10
    r9 = t16;

    // 0x141fafb6c: add r10, r9
    r10 = v4460;

    // 0x141fafb81: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2805;

    // 0x141fafb85: mov r9, rbx
    r9 = v4493;

    // 0x141fafb8c: add r9, qword ptr [rbp - 0x58]
    r9 = v3414;

    // 0x141fafba5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3635;

    // 0x141fafba9: imul r9, rbx
    r9 = v4501;

    // 0x141fafbad: add r10, r9
    r10 = v4528;

    // 0x141fafbb0: sub rsi, r9
    rsi = t17;

    // 0x141fafbb7: add rsi, r10
    rsi = v4532;

    // 0x141fafbc9: imul r11, rbx
    r11 = v4571;

    // 0x141fafbef: or rdi, rbx
    rdi = v4526;

    // 0x141fafbfc: imul r10, rdi
    r10 = v4618;

    // 0x141fafc0d: imul rdi, r14
    rdi = v4394;

    // 0x141fafc19: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3767;

    // 0x141fafc1d: mov r10, qword ptr [rbp - 0x60]
    r10 = v3806;

    // 0x141fafc21: sub r10, rdi
    r10 = t18;

    // 0x141fafc28: add r10, rdi
    r10 = v4649;

    // 0x141fafc40: add rdx, r9
    rdx = v4686;

    // 0x141fafc53: add rsi, qword ptr [rbp - 0x10]
    rsi = v3659;

    // 0x141fafc6e: pop rbp
    rbp = v2057;

    // 0x14044e6a2: mov rsp, r12
    rsp = v3347;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4228;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4411;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v4472;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v4552;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4634;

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
    rdx = v4665;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044e6b2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t19;
    *(uint8_t*)0x7fff001fee4e = t20;
    *(uint8_t*)0x7fff001fee4d = t21;
    *(uint8_t*)0x7fff001fee4c = t22;
    *(uint8_t*)0x7fff001fee4b = t23;
    *(uint8_t*)0x7fff001fee4a = t24;
    *(uint8_t*)0x7fff001fee49 = t25;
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
    *(uint8_t*)0x7fff001fee77 = t26;
    *(uint8_t*)0x7fff001fee76 = t27;
    *(uint8_t*)0x7fff001fee75 = t28;
    *(uint8_t*)0x7fff001fee74 = t29;
    *(uint8_t*)0x7fff001fee73 = t30;
    *(uint8_t*)0x7fff001fee72 = t31;
    *(uint8_t*)0x7fff001fee71 = t32;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t33;
    *(uint8_t*)0x7fff001fee96 = t34;
    *(uint8_t*)0x7fff001fee95 = t35;
    *(uint8_t*)0x7fff001fee94 = t36;
    *(uint8_t*)0x7fff001fee93 = t37;
    *(uint8_t*)0x7fff001fee92 = t38;
    *(uint8_t*)0x7fff001fee91 = t39;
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
    *(uint8_t*)0x7fff001feecf = t40;
    *(uint8_t*)0x7fff001feece = t41;
    *(uint8_t*)0x7fff001feecd = t42;
    *(uint8_t*)0x7fff001feecc = t43;
    *(uint8_t*)0x7fff001feecb = t44;
    *(uint8_t*)0x7fff001feeca = t45;
    *(uint8_t*)0x7fff001feec9 = t46;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t47;
    *(uint8_t*)0x7fff001fee26 = t48;
    *(uint8_t*)0x7fff001fee25 = t49;
    *(uint8_t*)0x7fff001fee24 = t50;
    *(uint8_t*)0x7fff001fee23 = t51;
    *(uint8_t*)0x7fff001fee22 = t52;
    *(uint8_t*)0x7fff001fee21 = t53;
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
    *(uint8_t*)0x7fff001fef2f = t54;
    *(uint8_t*)0x7fff001fef2e = t55;
    *(uint8_t*)0x7fff001fef2d = t56;
    *(uint8_t*)0x7fff001fef2c = t57;
    *(uint8_t*)0x7fff001fef2b = t58;
    *(uint8_t*)0x7fff001fef2a = t59;
    *(uint8_t*)0x7fff001fef29 = t60;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t61;
    *(uint8_t*)0x7fff001fef3e = t62;
    *(uint8_t*)0x7fff001fef3d = t63;
    *(uint8_t*)0x7fff001fef3c = t64;
    *(uint8_t*)0x7fff001fef3b = t65;
    *(uint8_t*)0x7fff001fef3a = t66;
    *(uint8_t*)0x7fff001fef39 = t67;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t68;
    *(uint8_t*)0x7fff001fef46 = t69;
    *(uint8_t*)0x7fff001fef45 = t70;
    *(uint8_t*)0x7fff001fef44 = t71;
    *(uint8_t*)0x7fff001fef43 = t72;
    *(uint8_t*)0x7fff001fef42 = t73;
    *(uint8_t*)0x7fff001fef41 = t74;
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
    *(uint8_t*)0x7fff001fef67 = t75;
    *(uint8_t*)0x7fff001fef66 = t76;
    *(uint8_t*)0x7fff001fef65 = t77;
    *(uint8_t*)0x7fff001fef64 = t78;
    *(uint8_t*)0x7fff001fef63 = t79;
    *(uint8_t*)0x7fff001fef62 = t80;
    *(uint8_t*)0x7fff001fef61 = t81;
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
    *(uint8_t*)0x7fff001fef97 = t82;
    *(uint8_t*)0x7fff001fef96 = t83;
    *(uint8_t*)0x7fff001fef95 = t84;
    *(uint8_t*)0x7fff001fef94 = t85;
    *(uint8_t*)0x7fff001fef93 = t86;
    *(uint8_t*)0x7fff001fef92 = t87;
    *(uint8_t*)0x7fff001fef91 = t88;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t89;
    *(uint8_t*)0x7fff001fef9e = t90;
    *(uint8_t*)0x7fff001fef9d = t91;
    *(uint8_t*)0x7fff001fef9c = t92;
    *(uint8_t*)0x7fff001fef9b = t93;
    *(uint8_t*)0x7fff001fef9a = t94;
    *(uint8_t*)0x7fff001fef99 = t95;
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
    *(uint8_t*)0x7fff001fefb7 = t96;
    *(uint8_t*)0x7fff001fefb6 = t97;
    *(uint8_t*)0x7fff001fefb5 = t98;
    *(uint8_t*)0x7fff001fefb4 = t99;
    *(uint8_t*)0x7fff001fefb3 = t100;
    *(uint8_t*)0x7fff001fefb2 = t101;
    *(uint8_t*)0x7fff001fefb1 = t102;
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

    // 0x1403d4a6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141af57b5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141af57c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141faf627: push rbp
    *(uint8_t*)0x7fff001fee37 = t75;
    *(uint8_t*)0x7fff001fee36 = t76;
    *(uint8_t*)0x7fff001fee35 = t77;
    *(uint8_t*)0x7fff001fee34 = t78;
    *(uint8_t*)0x7fff001fee33 = t79;
    *(uint8_t*)0x7fff001fee32 = t80;
    *(uint8_t*)0x7fff001fee31 = t81;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141faf63a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141faf656: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xcd;
    *(uint8_t*)0x7fff001fee0e = 0xc7;
    *(uint8_t*)0x7fff001fee0d = 0x17;
    *(uint8_t*)0x7fff001fee0c = 0xe1;
    *(uint8_t*)0x7fff001fee0b = 0x7d;
    *(uint8_t*)0x7fff001fee0a = 0x61;
    *(uint8_t*)0x7fff001fee09 = 0x3c;
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x141faf664: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2909db2f58e214fb;

    // 0x141faf667: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141faf677: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2909db2f58e214fc;

    // 0x141faf67e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2853;

    // 0x141faf6a6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2895;

    // 0x141faf6b2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t103;
    *(uint8_t*)0x7fff001fee26 = t104;
    *(uint8_t*)0x7fff001fee25 = t105;
    *(uint8_t*)0x7fff001fee24 = t106;
    *(uint8_t*)0x7fff001fee23 = t107;
    *(uint8_t*)0x7fff001fee22 = t108;
    *(uint8_t*)0x7fff001fee21 = t109;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x141faf6c8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x141faf723: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x141faf74a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3124;

    // 0x141faf757: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x2;
    *(uint64_t*)0x7fff001fee10 = v3141;

    // 0x141faf783: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3005;

    // 0x141faf795: cmp r9, rcx
    *(bytes<0>*)<sym> = v3062;

    // 0x141faf7b0: cmp r11, r12
    *(bytes<0>*)<sym> = v3165;

    // 0x141faf7b3: adc ebx, r8d
    *(bytes<0>*)<sym> = t110;

    // 0x141faf7ce: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faf803: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t111;
    *(uint8_t*)0x7fff001fedde = t112;
    *(uint8_t*)0x7fff001feddd = t113;
    *(uint8_t*)0x7fff001feddc = t114;
    *(uint8_t*)0x7fff001feddb = t115;
    *(uint8_t*)0x7fff001fedda = t116;
    *(uint8_t*)0x7fff001fedd9 = t117;
    *(uint64_t*)0x7fff001fedd8 = v3414;

    // 0x141faf8c9: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3635;

    // 0x141faf8d5: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0xcb;
    *(uint8_t*)0x7fff001fee26 = 0xc2;
    *(uint8_t*)0x7fff001fee25 = 0x14;
    *(uint8_t*)0x7fff001fee24 = 0xba;
    *(uint8_t*)0x7fff001fee23 = 0x8c;
    *(uint8_t*)0x7fff001fee22 = 0x2a;
    *(uint8_t*)0x7fff001fee21 = 0xd5;
    *(uint64_t*)0x7fff001fee20 = v3659;

    // 0x141faf91b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x3f;
    *(uint8_t*)0x7fff001fedf6 = 0x28;
    *(uint8_t*)0x7fff001fedf5 = 0xf0;
    *(uint8_t*)0x7fff001fedf4 = 0xb3;
    *(uint8_t*)0x7fff001fedf3 = 0xf0;
    *(uint8_t*)0x7fff001fedf2 = 0x62;
    *(uint8_t*)0x7fff001fedf1 = 0x9a;
    *(uint64_t*)0x7fff001fedf0 = v3750;

    // 0x141faf92e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t118;
    *(uint8_t*)0x7fff001fedce = t119;
    *(uint8_t*)0x7fff001fedcd = t120;
    *(uint8_t*)0x7fff001fedcc = t121;
    *(uint8_t*)0x7fff001fedcb = t122;
    *(uint8_t*)0x7fff001fedca = t123;
    *(uint8_t*)0x7fff001fedc9 = t124;
    *(uint64_t*)0x7fff001fedc8 = v3767;

    // 0x141faf93a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t125;
    *(uint8_t*)0x7fff001fede6 = t126;
    *(uint8_t*)0x7fff001fede5 = t127;
    *(uint8_t*)0x7fff001fede4 = t128;
    *(uint8_t*)0x7fff001fede3 = t129;
    *(uint8_t*)0x7fff001fede2 = t130;
    *(uint8_t*)0x7fff001fede1 = t131;
    *(uint64_t*)0x7fff001fede0 = v3780;

    // 0x141faf946: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t132;
    *(uint8_t*)0x7fff001fedee = t133;
    *(uint8_t*)0x7fff001feded = t134;
    *(uint8_t*)0x7fff001fedec = t135;
    *(uint8_t*)0x7fff001fedeb = t136;
    *(uint8_t*)0x7fff001fedea = t137;
    *(uint8_t*)0x7fff001fede9 = t138;
    *(uint64_t*)0x7fff001fede8 = v3793;

    // 0x141faf952: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t139;
    *(uint8_t*)0x7fff001fedd6 = t140;
    *(uint8_t*)0x7fff001fedd5 = t141;
    *(uint8_t*)0x7fff001fedd4 = t142;
    *(uint8_t*)0x7fff001fedd3 = t143;
    *(uint8_t*)0x7fff001fedd2 = t144;
    *(uint8_t*)0x7fff001fedd1 = t145;
    *(uint64_t*)0x7fff001fedd0 = v3806;

    // 0x141faf95e: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = t146;
    *(uint8_t*)0x7fff001ff00e = t147;
    *(uint8_t*)0x7fff001ff00d = t148;
    *(uint8_t*)0x7fff001ff00c = t149;
    *(uint8_t*)0x7fff001ff00b = t150;
    *(uint8_t*)0x7fff001ff00a = t151;
    *(uint8_t*)0x7fff001ff009 = t152;
    *(uint64_t*)0x7fff001ff008 = v3421;

    // 0x141faf979: cmp r9, rax
    *(bytes<0>*)<sym> = 0x27e434ebefab28ea;

    // 0x141fafb24: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd2;
    *(uint8_t*)0x7fff001fee46 = 0x8e;
    *(uint8_t*)0x7fff001fee45 = 0x4c;
    *(uint8_t*)0x7fff001fee44 = 0xea;
    *(uint8_t*)0x7fff001fee43 = 0xb4;
    *(uint8_t*)0x7fff001fee42 = 0x9d;
    *(uint8_t*)0x7fff001fee41 = 0x95;
    *(uint64_t*)0x7fff001fee40 = v4364;

    // 0x141fafb28: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v4228;

    // 0x141fafb31: mov r9d, r14d
    *(bytes<0>*)<sym> = t153;

    // 0x141fafb3e: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
    *(uint64_t*)0x7fff001fee70 = v4411;

    // 0x141fafb6f: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v4472;

    // 0x141fafbba: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t161;
    *(uint8_t*)0x7fff001fef36 = t162;
    *(uint8_t*)0x7fff001fef35 = t163;
    *(uint8_t*)0x7fff001fef34 = t164;
    *(uint8_t*)0x7fff001fef33 = t165;
    *(uint8_t*)0x7fff001fef32 = t166;
    *(uint8_t*)0x7fff001fef31 = t167;
    *(uint64_t*)0x7fff001fef30 = v4552;

    // 0x141fafc11: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
    *(uint64_t*)0x7fff001fef40 = v4634;

    // 0x141fafc2b: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t175;
    *(uint8_t*)0x7fff001fefb6 = t176;
    *(uint8_t*)0x7fff001fefb5 = t177;
    *(uint8_t*)0x7fff001fefb4 = t178;
    *(uint8_t*)0x7fff001fefb3 = t179;
    *(uint8_t*)0x7fff001fefb2 = t180;
    *(uint8_t*)0x7fff001fefb1 = t181;
    *(uint64_t*)0x7fff001fefb0 = v4665;

    // 0x141fafc43: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x83;
    *(uint8_t*)0x7fff001fefde = 0x7;
    *(uint8_t*)0x7fff001fefdd = 0xfa;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0x67;
    *(uint8_t*)0x7fff001fefda = 0x66;
    *(uint8_t*)0x7fff001fefd9 = 0x2e;
    *(uint64_t*)0x7fff001fefd8 = v4694;

    // 0x141fafc4b: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x99;
    *(uint8_t*)0x7fff001fefe6 = 0x94;
    *(uint8_t*)0x7fff001fefe5 = 0x9d;
    *(uint8_t*)0x7fff001fefe4 = 0x9c;
    *(uint8_t*)0x7fff001fefe3 = 0x4d;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0x7b;
    *(uint64_t*)0x7fff001fefe0 = v4308;

    // 0x14044e6a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14044e6aa;

    // 0x14044e6b2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14044e6b6;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t182;
    *(uint8_t*)0x0 = t182;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t183;
    *(uint8_t*)0x0 = t183;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t184;
    *(uint8_t*)0x0 = t184;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t185;
    *(uint8_t*)0x0 = t185;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t186;
    *(uint8_t*)0x0 = t186;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t187;
    *(uint8_t*)0x0 = t187;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t188;
    *(uint8_t*)0x0 = t188;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t189;
    *(uint8_t*)0x0 = t189;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t190;
    *(uint8_t*)0x0 = t190;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t191;
    *(uint8_t*)0x0 = t191;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t192;
    *(uint8_t*)0x0 = t192;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t193;
    *(uint8_t*)0x0 = t193;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t194;
    *(uint8_t*)0x0 = t194;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t195;
    *(uint8_t*)0x0 = t195;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t196;
    *(uint8_t*)0x0 = t196;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t197;
    *(uint8_t*)0x0 = t197;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t198;
    *(uint8_t*)0x0 = t198;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t199;
    *(uint8_t*)0x0 = t199;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t200;
    *(uint8_t*)0x0 = t200;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t201;
    *(uint8_t*)0x0 = t201;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t202;
    *(uint8_t*)0x0 = t202;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t203;
    *(uint8_t*)0x0 = t203;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t204;
    *(uint8_t*)0x0 = t204;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t205;
    *(uint8_t*)0x0 = t205;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t206;
    *(uint8_t*)0x0 = t206;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t207;
    *(uint8_t*)0x0 = t207;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t208;
    *(uint8_t*)0x0 = t208;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t209;
    *(uint8_t*)0x0 = t209;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t210;
    *(uint8_t*)0x0 = t210;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t211;
    *(uint8_t*)0x0 = t211;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t212;
    *(uint8_t*)0x0 = t212;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t213;
    *(uint8_t*)0x0 = t213;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t214;
    *(uint8_t*)0x0 = t214;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t215;
    *(uint8_t*)0x0 = t215;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t216;
    *(uint8_t*)0x0 = t216;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t217;
    *(uint8_t*)0x0 = t217;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t218;
    *(uint8_t*)0x0 = t218;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t219;
    *(uint8_t*)0x0 = t219;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t222;
    *(uint8_t*)0x0 = t222;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t223;
    *(uint8_t*)0x0 = t223;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t224;
    *(uint8_t*)0x0 = t224;
```
