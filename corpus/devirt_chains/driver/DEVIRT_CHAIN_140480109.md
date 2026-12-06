# Devirtualized pseudocode — chain driver_140480109

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140480109` |
| seed | `0xfa2e6ff725f4d5f7` |
| insns_emulated | `4000` |
| expected_insns | `586` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df8baf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 562 |
| raw mem_writes | 7646 |
| stmts after lifting | 8208 |
| constant-only writes before fold | 7757 |
| constant-only writes after fold  | 7757 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 7188 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x14032df90
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df8bb1
```

## CSE common sub-expressions

```
    t1 = (v4982 - v4974)
    t2 = (v4992 + v4984)
    t3 = extract<63:56>(v2048)
    t4 = extract<55:48>(v2048)
    t5 = extract<47:40>(v2048)
    t6 = extract<39:32>(v2048)
    t7 = extract<31:24>(v2048)
    t8 = extract<23:16>(v2048)
    t9 = extract<15:8>(v2048)
   t10 = extract<63:56>(v2050)
   t11 = extract<55:48>(v2050)
   t12 = extract<47:40>(v2050)
   t13 = extract<39:32>(v2050)
   t14 = extract<31:24>(v2050)
   t15 = extract<23:16>(v2050)
   t16 = extract<15:8>(v2050)
   t17 = extract<63:56>(v2054)
   t18 = extract<55:48>(v2054)
   t19 = extract<47:40>(v2054)
   t20 = extract<39:32>(v2054)
   t21 = extract<31:24>(v2054)
   t22 = extract<23:16>(v2054)
   t23 = extract<15:8>(v2054)
   t24 = extract<63:56>(v2058)
   t25 = extract<55:48>(v2058)
   t26 = extract<47:40>(v2058)
   t27 = extract<39:32>(v2058)
   t28 = extract<31:24>(v2058)
   t29 = extract<23:16>(v2058)
   t30 = extract<15:8>(v2058)
   t31 = extract<63:56>(v2056)
   t32 = extract<55:48>(v2056)
   t33 = extract<47:40>(v2056)
   t34 = extract<39:32>(v2056)
   t35 = extract<31:24>(v2056)
   t36 = extract<23:16>(v2056)
   t37 = extract<15:8>(v2056)
   t38 = extract<63:56>(v2051)
   t39 = extract<55:48>(v2051)
   t40 = extract<47:40>(v2051)
   t41 = extract<39:32>(v2051)
   t42 = extract<31:24>(v2051)
   t43 = extract<23:16>(v2051)
   t44 = extract<15:8>(v2051)
   t45 = extract<63:56>(v2053)
   t46 = extract<55:48>(v2053)
   t47 = extract<47:40>(v2053)
   t48 = extract<39:32>(v2053)
   t49 = extract<31:24>(v2053)
   t50 = extract<23:16>(v2053)
   t51 = extract<15:8>(v2053)
   t52 = extract<63:56>(v2055)
   t53 = extract<55:48>(v2055)
   t54 = extract<47:40>(v2055)
   t55 = extract<39:32>(v2055)
   t56 = extract<31:24>(v2055)
   t57 = extract<23:16>(v2055)
   t58 = extract<15:8>(v2055)
   t59 = extract<63:56>(v2057)
   t60 = extract<55:48>(v2057)
   t61 = extract<47:40>(v2057)
   t62 = extract<39:32>(v2057)
   t63 = extract<31:24>(v2057)
   t64 = extract<23:16>(v2057)
   t65 = extract<15:8>(v2057)
   t66 = extract<63:56>(v2403)
   t67 = extract<55:48>(v2403)
   t68 = extract<47:40>(v2403)
   t69 = extract<39:32>(v2403)
   t70 = extract<31:24>(v2403)
   t71 = extract<23:16>(v2403)
   t72 = extract<15:8>(v2403)
   t73 = extract<63:56>(v2059)
   t74 = extract<55:48>(v2059)
   t75 = extract<47:40>(v2059)
   t76 = extract<39:32>(v2059)
   t77 = extract<31:24>(v2059)
   t78 = extract<23:16>(v2059)
   t79 = extract<15:8>(v2059)
   t80 = extract<63:56>(v2049)
   t81 = extract<55:48>(v2049)
   t82 = extract<47:40>(v2049)
   t83 = extract<39:32>(v2049)
   t84 = extract<31:24>(v2049)
   t85 = extract<23:16>(v2049)
   t86 = extract<15:8>(v2049)
   t87 = extract<63:56>(v3320)
   t88 = extract<55:48>(v3320)
   t89 = extract<47:40>(v3320)
   t90 = extract<39:32>(v3320)
   t91 = extract<31:24>(v3320)
   t92 = extract<23:16>(v3320)
   t93 = extract<15:8>(v3320)
   t94 = extract<63:56>(v3457)
   t95 = extract<55:48>(v3457)
   t96 = extract<47:40>(v3457)
   t97 = extract<39:32>(v3457)
   t98 = extract<31:24>(v3457)
   t99 = extract<23:16>(v3457)
  t100 = extract<15:8>(v3457)
  t101 = extract<63:56>(v3470)
  t102 = extract<55:48>(v3470)
  t103 = extract<47:40>(v3470)
  t104 = extract<39:32>(v3470)
  t105 = extract<31:24>(v3470)
  t106 = extract<23:16>(v3470)
  t107 = extract<15:8>(v3470)
  t108 = extract<63:56>(v3522)
  t109 = extract<55:48>(v3522)
  t110 = extract<47:40>(v3522)
  t111 = extract<39:32>(v3522)
  t112 = extract<31:24>(v3522)
  t113 = extract<23:16>(v3522)
  t114 = extract<15:8>(v3522)
  t115 = extract<63:56>(v3535)
  t116 = extract<55:48>(v3535)
  t117 = extract<47:40>(v3535)
  t118 = extract<39:32>(v3535)
  t119 = extract<31:24>(v3535)
  t120 = extract<23:16>(v3535)
  t121 = extract<15:8>(v3535)
  t122 = extract<63:56>(v3548)
  t123 = extract<55:48>(v3548)
  t124 = extract<47:40>(v3548)
  t125 = extract<39:32>(v3548)
  t126 = extract<31:24>(v3548)
  t127 = extract<23:16>(v3548)
  t128 = extract<15:8>(v3548)
  t129 = extract<63:56>(v3561)
  t130 = extract<55:48>(v3561)
  t131 = extract<47:40>(v3561)
  t132 = extract<39:32>(v3561)
  t133 = extract<31:24>(v3561)
  t134 = extract<23:16>(v3561)
  t135 = extract<15:8>(v3561)
  t136 = extract<63:56>(v5133)
  t137 = extract<55:48>(v5133)
  t138 = extract<47:40>(v5133)
  t139 = extract<39:32>(v5133)
  t140 = extract<31:24>(v5133)
  t141 = extract<23:16>(v5133)
  t142 = extract<15:8>(v5133)
  t143 = extract<63:56>(v5168)
  t144 = extract<55:48>(v5168)
  t145 = extract<47:40>(v5168)
  t146 = extract<39:32>(v5168)
  t147 = extract<31:24>(v5168)
  t148 = extract<23:16>(v5168)
  t149 = extract<15:8>(v5168)
  t150 = extract<63:56>(v5328)
  t151 = extract<55:48>(v5328)
  t152 = extract<47:40>(v5328)
  t153 = extract<39:32>(v5328)
  t154 = extract<31:24>(v5328)
  t155 = extract<23:16>(v5328)
  t156 = extract<15:8>(v5328)
  t157 = extract<63:56>(v5363)
  t158 = extract<55:48>(v5363)
  t159 = extract<47:40>(v5363)
  t160 = extract<39:32>(v5363)
  t161 = extract<31:24>(v5363)
  t162 = extract<23:16>(v5363)
  t163 = extract<15:8>(v5363)
  t164 = extract<63:56>(v5398)
  t165 = extract<55:48>(v5398)
  t166 = extract<47:40>(v5398)
  t167 = extract<39:32>(v5398)
  t168 = extract<31:24>(v5398)
  t169 = extract<23:16>(v5398)
  t170 = extract<15:8>(v5398)
  t171 = extract<63:56>(v5433)
  t172 = extract<55:48>(v5433)
  t173 = extract<47:40>(v5433)
  t174 = extract<39:32>(v5433)
  t175 = extract<31:24>(v5433)
  t176 = extract<23:16>(v5433)
  t177 = extract<15:8>(v5433)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a581d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14016dca2: mov rbp, rsp
    rbp = v2770;

    // 0x14016dcac: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14016dcb8: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14016dcf0: mov rdi, rdx
    rdi = v2847;

    // 0x14016dcf7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14016dd1c: imul rcx, rdi
    rcx = v2883;

    // 0x14016dd41: mov rsi, rdx
    rsi = v2862;

    // 0x14016dd59: mov rax, rsi
    rax = v2953;

    // 0x14016dd5f: mov r10, rax
    r10 = v2964;

    // 0x14016dd69: add rsi, rdx
    rsi = v2965;

    // 0x14016dd76: mov rax, rcx
    rax = v2946;

    // 0x14016dd7c: mov rdi, rax
    rdi = v2987;

    // 0x14016dd7f: add rdi, r10
    rdi = v2969;

    // 0x14016ddb1: mov r11, r12
    r11 = v2673;

    // 0x14016ddb4: mov r12, rdi
    r12 = v2994;

    // 0x14016ddc1: mov rax, rdi
    rax = v2994;

    // 0x14016ddf3: mov r15, rdi
    r15 = v2994;

    // 0x14016de31: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x14016de38: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x14016de68: mov rax, rcx
    rax = v3369;

    // 0x14016de6b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2913;

    // 0x14016de98: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2847;

    // 0x14016de9c: imul rcx, rdi
    rcx = v3401;

    // 0x14016dea3: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x14016deab: mov rcx, qword ptr [r11 + 0x88]
    rcx = v2058;

    // 0x14016deb9: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x14016dee0: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x14016deee: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x14016defc: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x14016df0a: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x14016df3a: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x14016df41: mov rdx, rax
    rdx = v3600;

    // 0x14016df54: imul rsi, rdi
    rsi = v3620;

    // 0x14016df7a: mov rdx, rax
    rdx = v3600;

    // 0x14016df8d: imul rsi, rdi
    rsi = v3673;

    // 0x14016dfb9: mov rdx, rax
    rdx = v3600;

    // 0x14016dfcc: imul rsi, rdi
    rsi = v3737;

    // 0x14016dff5: mov rdx, rax
    rdx = v3600;

    // 0x14016e008: imul rsi, rdi
    rsi = v3801;

    // 0x14016e031: mov rdx, rax
    rdx = v3600;

    // 0x14016e044: imul rsi, rdi
    rsi = v3865;

    // 0x14016e06d: mov rdx, rax
    rdx = v3600;

    // 0x14016e080: imul rsi, rdi
    rsi = v3929;

    // 0x14016e0a5: mov rcx, rax
    rcx = v3600;

    // 0x14016e0b8: mov rsi, rdi
    rsi = v3443;

    // 0x14016e0bb: imul rdx, rdi
    rdx = v3982;

    // 0x14016e0d6: mov rcx, rax
    rcx = v3600;

    // 0x14016e0e9: imul rdx, rdi
    rdx = v4044;

    // 0x14016e113: imul rcx, rsi
    rcx = v4091;

    // 0x14016e117: mov r12, rsi
    r12 = v3990;

    // 0x14016e127: mov rsi, r14
    rsi = v3959;

    // 0x14016e12a: xor rsi, rdx
    rsi = v4121;

    // 0x14016e131: mov rcx, rsi
    rcx = v4132;

    // 0x14016e138: mov rax, rsi
    rax = v4132;

    // 0x14016e14c: mov r9, r14
    r9 = v3959;

    // 0x14016e14f: xor r9, r8
    r9 = v4161;

    // 0x14016e156: mov rcx, r9
    rcx = v4172;

    // 0x14016e15d: mov rbx, r9
    rbx = v4172;

    // 0x14016e18f: mov r8, r14
    r8 = v3959;

    // 0x14016e192: xor r8, rsi
    r8 = v4240;

    // 0x14016e199: mov rcx, r8
    rcx = v4251;

    // 0x14016e1a0: mov r9, r8
    r9 = v4251;

    // 0x14016e1cb: mov r9, r14
    r9 = v3959;

    // 0x14016e1d2: xor r9, r8
    r9 = v4307;

    // 0x14016e1d9: mov rcx, r9
    rcx = v4329;

    // 0x14016e1e0: mov rbx, r9
    rbx = v4329;

    // 0x14016e213: mov r8, r14
    r8 = v3959;

    // 0x14016e216: xor r8, rsi
    r8 = v4401;

    // 0x14016e21d: mov rcx, r8
    rcx = v4412;

    // 0x14016e224: mov r9, r8
    r9 = v4412;

    // 0x14016e25b: mov r13, qword ptr [rbp - 0x30]
    r13 = v2862;

    // 0x14016e25f: mov r8, r13
    r8 = v4491;

    // 0x14016e262: xor r8, rax
    r8 = v4489;

    // 0x14016e269: mov rcx, r8
    rcx = v4502;

    // 0x14016e270: mov rdx, r8
    rdx = v4502;

    // 0x14016e287: mov rbx, r13
    rbx = v4491;

    // 0x14016e28a: xor rbx, r9
    rbx = v4538;

    // 0x14016e291: mov rcx, rbx
    rcx = v4549;

    // 0x14016e298: mov r8, rbx
    r8 = v4549;

    // 0x14016e29f: shr r8, cl
    r8 = v4564;

    // 0x14016e2ba: mov r9, r13
    r9 = v4491;

    // 0x14016e2bd: xor r9, rax
    r9 = v4600;

    // 0x14016e2c4: mov rcx, r9
    rcx = v4611;

    // 0x14016e2cb: mov rbx, r9
    rbx = v4611;

    // 0x14016e2f9: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x14016e2fd: mov r14, r12
    r14 = v4111;

    // 0x14016e30d: sub rax, rsi
    rax = v4687;

    // 0x14016e316: imul rax, r15
    rax = v4697;

    // 0x14016e32a: mov r9, r13
    r9 = v4491;

    // 0x14016e32d: xor r9, r8
    r9 = v4718;

    // 0x14016e334: mov rcx, r9
    rcx = v4729;

    // 0x14016e33b: mov r12, r9
    r12 = v4729;

    // 0x14016e3a2: xor r13, r10
    r13 = v4836;

    // 0x14016e3a9: mov rcx, r13
    rcx = v4845;

    // 0x14016e3b0: mov rdi, r13
    rdi = v4845;

    // 0x14016e3c4: mov rcx, rdi
    rcx = v4885;

    // 0x14016e3c7: sub rcx, rsi
    rcx = v4892;

    // 0x14016e3e0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3307;

    // 0x14016e3e4: lea r13, [rsi + rcx]
    r13 = v4929;

    // 0x14016e3fc: add rcx, r10
    rcx = v4943;

    // 0x14016e409: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x14016e414: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3320;

    // 0x14016e418: sub rsi, rax
    rsi = t1;

    // 0x14016e425: add r10, rsi
    r10 = t2;

    // 0x14016e442: or rsi, r14
    rsi = v4922;

    // 0x14016e449: add rbx, r10
    rbx = v5004;

    // 0x14016e44c: mov r12, qword ptr [rbp - 0x58]
    r12 = v3080;

    // 0x14016e459: mov rax, qword ptr [rbp - 0x78]
    rax = v3430;

    // 0x14016e45d: mov r10, qword ptr [rbp - 0x48]
    r10 = v3959;

    // 0x14016e461: sub rax, r10
    rax = v5075;

    // 0x14016e464: mov r8, r14
    r8 = v4922;

    // 0x14016e467: or r8, r15
    r8 = v4680;

    // 0x14016e46a: imul rax, r8
    rax = v5079;

    // 0x14016e46e: add rax, r10
    rax = v5096;

    // 0x14016e476: mov rax, qword ptr [rbp - 0x80]
    rax = v3457;

    // 0x14016e47a: sub rax, r9
    rax = v5119;

    // 0x14016e47d: imul rax, r8
    rax = v5121;

    // 0x14016e481: add rax, r9
    rax = v5129;

    // 0x14016e489: mov rax, qword ptr [rbp - 0x88]
    rax = v3470;

    // 0x14016e490: mov r9, qword ptr [rbp - 0x50]
    r9 = v3895;

    // 0x14016e494: sub rax, r9
    rax = v5152;

    // 0x14016e497: imul rax, r8
    rax = v5156;

    // 0x14016e49b: add rax, r9
    rax = v5164;

    // 0x14016e4b0: mov rax, qword ptr [rbp - 0x98]
    rax = v3509;

    // 0x14016e4b7: sub rax, r9
    rax = v5191;

    // 0x14016e4bf: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3496;

    // 0x14016e4c6: sbb r11, r10
    r11 = v5203;

    // 0x14016e4c9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2847;

    // 0x14016e4d2: or rbx, r14
    rbx = v5222;

    // 0x14016e4dd: add rbx, r9
    rbx = v5189;

    // 0x14016e4f3: mov r9, qword ptr [rbp - 0x30]
    r9 = v2862;

    // 0x14016e4f7: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3369;

    // 0x14016e505: add r9, r10
    r9 = v5279;

    // 0x14016e510: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3522;

    // 0x14016e517: mov rax, qword ptr [rbp - 0x40]
    rax = v4802;

    // 0x14016e51b: sub rsi, rax
    rsi = v5312;

    // 0x14016e51e: imul rsi, r8
    rsi = v5316;

    // 0x14016e522: add rsi, rax
    rsi = v5324;

    // 0x14016e52d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3535;

    // 0x14016e534: mov rax, qword ptr [rbp - 0x68]
    rax = v3767;

    // 0x14016e538: sub rsi, rax
    rsi = v5347;

    // 0x14016e53b: imul rsi, r8
    rsi = v5351;

    // 0x14016e53f: add rsi, rax
    rsi = v5359;

    // 0x14016e54a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3548;

    // 0x14016e551: mov rax, qword ptr [rbp - 0x90]
    rax = v3703;

    // 0x14016e558: sub rsi, rax
    rsi = v5382;

    // 0x14016e55b: imul rsi, r8
    rsi = v5386;

    // 0x14016e55f: add rsi, rax
    rsi = v5394;

    // 0x14016e56a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3561;

    // 0x14016e571: mov rax, qword ptr [rbp - 0x60]
    rax = v3831;

    // 0x14016e575: sub rsi, rax
    rsi = v5417;

    // 0x14016e578: imul rsi, r8
    rsi = v5421;

    // 0x14016e57c: add rsi, rax
    rsi = v5429;

    // 0x14016e58b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4821;

    // 0x14016e58f: sub rdi, rsi
    rdi = v5452;

    // 0x14016e5a3: add rax, rsi
    rax = v5460;

    // 0x14016e5da: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3483;

    // 0x14016e5f6: imul rax, r15
    rax = v5564;

    // 0x14016e604: imul r15, rdx
    r15 = v5570;

    // 0x14016e61c: add rax, rdx
    rax = v5590;

    // 0x14016e636: pop rbp
    rbp = v2057;

    // 0x1403a291d: mov rsp, r12
    rsp = v5051;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5043;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5100;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5133;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5168;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5293;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5328;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5363;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5398;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5433;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a292d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t3;
    *(uint8_t*)0x7fff001fee4e = t4;
    *(uint8_t*)0x7fff001fee4d = t5;
    *(uint8_t*)0x7fff001fee4c = t6;
    *(uint8_t*)0x7fff001fee4b = t7;
    *(uint8_t*)0x7fff001fee4a = t8;
    *(uint8_t*)0x7fff001fee49 = t9;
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
    *(uint8_t*)0x7fff001fee77 = t10;
    *(uint8_t*)0x7fff001fee76 = t11;
    *(uint8_t*)0x7fff001fee75 = t12;
    *(uint8_t*)0x7fff001fee74 = t13;
    *(uint8_t*)0x7fff001fee73 = t14;
    *(uint8_t*)0x7fff001fee72 = t15;
    *(uint8_t*)0x7fff001fee71 = t16;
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
    *(uint8_t*)0x7fff001fee97 = t17;
    *(uint8_t*)0x7fff001fee96 = t18;
    *(uint8_t*)0x7fff001fee95 = t19;
    *(uint8_t*)0x7fff001fee94 = t20;
    *(uint8_t*)0x7fff001fee93 = t21;
    *(uint8_t*)0x7fff001fee92 = t22;
    *(uint8_t*)0x7fff001fee91 = t23;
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
    *(uint8_t*)0x7fff001feecf = t24;
    *(uint8_t*)0x7fff001feece = t25;
    *(uint8_t*)0x7fff001feecd = t26;
    *(uint8_t*)0x7fff001feecc = t27;
    *(uint8_t*)0x7fff001feecb = t28;
    *(uint8_t*)0x7fff001feeca = t29;
    *(uint8_t*)0x7fff001feec9 = t30;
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
    *(uint8_t*)0x7fff001fee27 = t31;
    *(uint8_t*)0x7fff001fee26 = t32;
    *(uint8_t*)0x7fff001fee25 = t33;
    *(uint8_t*)0x7fff001fee24 = t34;
    *(uint8_t*)0x7fff001fee23 = t35;
    *(uint8_t*)0x7fff001fee22 = t36;
    *(uint8_t*)0x7fff001fee21 = t37;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t38;
    *(uint8_t*)0x7fff001fef2e = t39;
    *(uint8_t*)0x7fff001fef2d = t40;
    *(uint8_t*)0x7fff001fef2c = t41;
    *(uint8_t*)0x7fff001fef2b = t42;
    *(uint8_t*)0x7fff001fef2a = t43;
    *(uint8_t*)0x7fff001fef29 = t44;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t45;
    *(uint8_t*)0x7fff001fef3e = t46;
    *(uint8_t*)0x7fff001fef3d = t47;
    *(uint8_t*)0x7fff001fef3c = t48;
    *(uint8_t*)0x7fff001fef3b = t49;
    *(uint8_t*)0x7fff001fef3a = t50;
    *(uint8_t*)0x7fff001fef39 = t51;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t52;
    *(uint8_t*)0x7fff001fef46 = t53;
    *(uint8_t*)0x7fff001fef45 = t54;
    *(uint8_t*)0x7fff001fef44 = t55;
    *(uint8_t*)0x7fff001fef43 = t56;
    *(uint8_t*)0x7fff001fef42 = t57;
    *(uint8_t*)0x7fff001fef41 = t58;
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
    *(uint8_t*)0x7fff001fef67 = t59;
    *(uint8_t*)0x7fff001fef66 = t60;
    *(uint8_t*)0x7fff001fef65 = t61;
    *(uint8_t*)0x7fff001fef64 = t62;
    *(uint8_t*)0x7fff001fef63 = t63;
    *(uint8_t*)0x7fff001fef62 = t64;
    *(uint8_t*)0x7fff001fef61 = t65;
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
    *(uint8_t*)0x7fff001fef97 = t66;
    *(uint8_t*)0x7fff001fef96 = t67;
    *(uint8_t*)0x7fff001fef95 = t68;
    *(uint8_t*)0x7fff001fef94 = t69;
    *(uint8_t*)0x7fff001fef93 = t70;
    *(uint8_t*)0x7fff001fef92 = t71;
    *(uint8_t*)0x7fff001fef91 = t72;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t73;
    *(uint8_t*)0x7fff001fef9e = t74;
    *(uint8_t*)0x7fff001fef9d = t75;
    *(uint8_t*)0x7fff001fef9c = t76;
    *(uint8_t*)0x7fff001fef9b = t77;
    *(uint8_t*)0x7fff001fef9a = t78;
    *(uint8_t*)0x7fff001fef99 = t79;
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
    *(uint8_t*)0x7fff001fefb7 = t80;
    *(uint8_t*)0x7fff001fefb6 = t81;
    *(uint8_t*)0x7fff001fefb5 = t82;
    *(uint8_t*)0x7fff001fefb4 = t83;
    *(uint8_t*)0x7fff001fefb3 = t84;
    *(uint8_t*)0x7fff001fefb2 = t85;
    *(uint8_t*)0x7fff001fefb1 = t86;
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

    // 0x140480120: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a582e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a583f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14016dca1: push rbp
    *(uint8_t*)0x7fff001fee37 = t59;
    *(uint8_t*)0x7fff001fee36 = t60;
    *(uint8_t*)0x7fff001fee35 = t61;
    *(uint8_t*)0x7fff001fee34 = t62;
    *(uint8_t*)0x7fff001fee33 = t63;
    *(uint8_t*)0x7fff001fee32 = t64;
    *(uint8_t*)0x7fff001fee31 = t65;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14016dcb4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14016dcd7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x56a43bd6d19507ad;

    // 0x14016dcda: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14016dcea: cmp r9, rax
    *(bytes<0>*)<sym> = 0x56a43bd6d19507ae;

    // 0x14016dcf3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2847;

    // 0x14016dd33: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2913;

    // 0x14016dd44: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2862;

    // 0x14016ddd0: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14016ddd7: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x11df717f;

    // 0x14016de11: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14016de1d: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14016de2e: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x38d5ccfd;

    // 0x14016de34: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x5a;
    *(uint8_t*)0x7fff001fedfe = 0x1;
    *(uint8_t*)0x7fff001fedfd = 0x66;
    *(uint8_t*)0x7fff001fedfc = 0x2b;
    *(uint8_t*)0x7fff001fedfb = 0x97;
    *(uint8_t*)0x7fff001fedfa = 0xb0;
    *(uint8_t*)0x7fff001fedf9 = 0x1;
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x14016de3c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t87;
    *(uint8_t*)0x7fff001fedc6 = t88;
    *(uint8_t*)0x7fff001fedc5 = t89;
    *(uint8_t*)0x7fff001fedc4 = t90;
    *(uint8_t*)0x7fff001fedc3 = t91;
    *(uint8_t*)0x7fff001fedc2 = t92;
    *(uint8_t*)0x7fff001fedc1 = t93;
    *(uint64_t*)0x7fff001fedc0 = v3320;

    // 0x14016de61: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xfe;
    *(uint8_t*)0x7fff001fed7e = 0x35;
    *(uint8_t*)0x7fff001fed7d = 0x73;
    *(uint8_t*)0x7fff001fed7c = 0x3f;
    *(uint8_t*)0x7fff001fed7b = 0x51;
    *(uint8_t*)0x7fff001fed7a = 0xdf;
    *(uint8_t*)0x7fff001fed79 = 0x71;
    *(uint64_t*)0x7fff001fed78 = v3369;

    // 0x14016de8c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v3080;

    // 0x14016de94: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3430;

    // 0x14016dea7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t94;
    *(uint8_t*)0x7fff001fedb6 = t95;
    *(uint8_t*)0x7fff001fedb5 = t96;
    *(uint8_t*)0x7fff001fedb4 = t97;
    *(uint8_t*)0x7fff001fedb3 = t98;
    *(uint8_t*)0x7fff001fedb2 = t99;
    *(uint8_t*)0x7fff001fedb1 = t100;
    *(uint64_t*)0x7fff001fedb0 = v3457;

    // 0x14016deb2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t101;
    *(uint8_t*)0x7fff001fedae = t102;
    *(uint8_t*)0x7fff001fedad = t103;
    *(uint8_t*)0x7fff001fedac = t104;
    *(uint8_t*)0x7fff001fedab = t105;
    *(uint8_t*)0x7fff001fedaa = t106;
    *(uint8_t*)0x7fff001feda9 = t107;
    *(uint64_t*)0x7fff001feda8 = v3470;

    // 0x14016dec0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v3483;

    // 0x14016decb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3496;

    // 0x14016ded9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3509;

    // 0x14016dee7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t108;
    *(uint8_t*)0x7fff001fed8e = t109;
    *(uint8_t*)0x7fff001fed8d = t110;
    *(uint8_t*)0x7fff001fed8c = t111;
    *(uint8_t*)0x7fff001fed8b = t112;
    *(uint8_t*)0x7fff001fed8a = t113;
    *(uint8_t*)0x7fff001fed89 = t114;
    *(uint64_t*)0x7fff001fed88 = v3522;

    // 0x14016def5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t115;
    *(uint8_t*)0x7fff001fed86 = t116;
    *(uint8_t*)0x7fff001fed85 = t117;
    *(uint8_t*)0x7fff001fed84 = t118;
    *(uint8_t*)0x7fff001fed83 = t119;
    *(uint8_t*)0x7fff001fed82 = t120;
    *(uint8_t*)0x7fff001fed81 = t121;
    *(uint64_t*)0x7fff001fed80 = v3535;

    // 0x14016df03: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t122;
    *(uint8_t*)0x7fff001fed76 = t123;
    *(uint8_t*)0x7fff001fed75 = t124;
    *(uint8_t*)0x7fff001fed74 = t125;
    *(uint8_t*)0x7fff001fed73 = t126;
    *(uint8_t*)0x7fff001fed72 = t127;
    *(uint8_t*)0x7fff001fed71 = t128;
    *(uint64_t*)0x7fff001fed70 = v3548;

    // 0x14016df11: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t129;
    *(uint8_t*)0x7fff001fed6e = t130;
    *(uint8_t*)0x7fff001fed6d = t131;
    *(uint8_t*)0x7fff001fed6c = t132;
    *(uint8_t*)0x7fff001fed6b = t133;
    *(uint8_t*)0x7fff001fed6a = t134;
    *(uint8_t*)0x7fff001fed69 = t135;
    *(uint64_t*)0x7fff001fed68 = v3561;

    // 0x14016df22: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v3449;

    // 0x14016dfa5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3703;

    // 0x14016dfe4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3767;

    // 0x14016e020: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3831;

    // 0x14016e05c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3895;

    // 0x14016e0d2: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0xda;
    *(uint8_t*)0x7fff001fee0d = 0x99;
    *(uint8_t*)0x7fff001fee0c = 0xbd;
    *(uint8_t*)0x7fff001fee0b = 0x8;
    *(uint8_t*)0x7fff001fee0a = 0xaa;
    *(uint8_t*)0x7fff001fee09 = 0x62;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x14016e1ce: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3959;

    // 0x14016e244: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbf9cc11554183ff5;

    // 0x14016e35f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc45d2d42df46f44;

    // 0x14016e370: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4802;

    // 0x14016e390: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4821;

    // 0x14016e450: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0xe6;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x36;
    *(uint8_t*)0x7fff001fee43 = 0x9;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x2f;
    *(uint64_t*)0x7fff001fee40 = v4955;

    // 0x14016e454: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0xdf;
    *(uint64_t*)0x7fff001fee48 = v5043;

    // 0x14016e471: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5100;

    // 0x14016e484: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t136;
    *(uint8_t*)0x7fff001fee96 = t137;
    *(uint8_t*)0x7fff001fee95 = t138;
    *(uint8_t*)0x7fff001fee94 = t139;
    *(uint8_t*)0x7fff001fee93 = t140;
    *(uint8_t*)0x7fff001fee92 = t141;
    *(uint8_t*)0x7fff001fee91 = t142;
    *(uint64_t*)0x7fff001fee90 = v5133;

    // 0x14016e49e: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t143;
    *(uint8_t*)0x7fff001feece = t144;
    *(uint8_t*)0x7fff001feecd = t145;
    *(uint8_t*)0x7fff001feecc = t146;
    *(uint8_t*)0x7fff001feecb = t147;
    *(uint8_t*)0x7fff001feeca = t148;
    *(uint8_t*)0x7fff001feec9 = t149;
    *(uint64_t*)0x7fff001feec8 = v5168;

    // 0x14016e4e3: mov qword ptr [r12 + 0xe0], r11
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v5247;

    // 0x14016e4eb: mov qword ptr [r12 + 0xd8], rbx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v5239;

    // 0x14016e508: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0xfe;
    *(uint8_t*)0x7fff001fef36 = 0x35;
    *(uint8_t*)0x7fff001fef35 = 0x73;
    *(uint8_t*)0x7fff001fef34 = 0x3f;
    *(uint8_t*)0x7fff001fef33 = 0x51;
    *(uint8_t*)0x7fff001fef32 = 0xdf;
    *(uint8_t*)0x7fff001fef31 = 0x71;
    *(uint64_t*)0x7fff001fef30 = v5293;

    // 0x14016e525: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t150;
    *(uint8_t*)0x7fff001fef3e = t151;
    *(uint8_t*)0x7fff001fef3d = t152;
    *(uint8_t*)0x7fff001fef3c = t153;
    *(uint8_t*)0x7fff001fef3b = t154;
    *(uint8_t*)0x7fff001fef3a = t155;
    *(uint8_t*)0x7fff001fef39 = t156;
    *(uint64_t*)0x7fff001fef38 = v5328;

    // 0x14016e542: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
    *(uint64_t*)0x7fff001fef60 = v5363;

    // 0x14016e562: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t164;
    *(uint8_t*)0x7fff001fef96 = t165;
    *(uint8_t*)0x7fff001fef95 = t166;
    *(uint8_t*)0x7fff001fef94 = t167;
    *(uint8_t*)0x7fff001fef93 = t168;
    *(uint8_t*)0x7fff001fef92 = t169;
    *(uint8_t*)0x7fff001fef91 = t170;
    *(uint64_t*)0x7fff001fef90 = v5398;

    // 0x14016e57f: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t171;
    *(uint8_t*)0x7fff001fef9e = t172;
    *(uint8_t*)0x7fff001fef9d = t173;
    *(uint8_t*)0x7fff001fef9c = t174;
    *(uint8_t*)0x7fff001fef9b = t175;
    *(uint8_t*)0x7fff001fef9a = t176;
    *(uint8_t*)0x7fff001fef99 = t177;
    *(uint64_t*)0x7fff001fef98 = v5433;

    // 0x14016e5a6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v5484;

    // 0x14016e5c8: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xb5;
    *(uint8_t*)0x7fff001fefe6 = 0xf;
    *(uint8_t*)0x7fff001fefe5 = 0xef;
    *(uint8_t*)0x7fff001fefe4 = 0xdb;
    *(uint8_t*)0x7fff001fefe3 = 0x7c;
    *(uint8_t*)0x7fff001fefe2 = 0xc3;
    *(uint8_t*)0x7fff001fefe1 = 0xc;
    *(uint64_t*)0x7fff001fefe0 = v5514;

    // 0x14016e5e4: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x46;
    *(uint8_t*)0x7fff001fefe9 = 0xaa;
    *(uint64_t*)0x7fff001fefe8 = v5545;

    // 0x1403a2920: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403a2925;

    // 0x1403a292d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1403a2931;

    // 0xfe35733f51df8baf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = 0x67;
```
