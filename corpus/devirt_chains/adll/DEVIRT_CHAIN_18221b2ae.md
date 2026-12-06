# Devirtualized pseudocode — chain adll_18221b2ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221b2ae` |
| seed | `0x4ad8b37d29320d58` |
| insns_emulated | `548` |
| expected_insns | `457` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 476 |
| raw mem_writes | 859 |
| stmts after lifting | 1335 |
| constant-only writes before fold | 793 |
| constant-only writes after fold  | 793 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 310 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.02 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xf5062aee09c4f068
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2887 - v2848)
    t2 = (v3149 - v2805)
    t3 = (v3416 - v2846)
    t4 = (v3429 - v3456)
    t5 = (v3471 + v3463)
    t6 = (v3456 + v2846)
    t7 = (v3540 ^ v3538)
    t8 = (v3542 * v3538)
    t9 = (v3553 >> 0x3c)
   t10 = (v3562 >> 0x20)
   t11 = (v3564 >> (zext<64>(extract<7:0>(v3555)) & 0x3f))
   t12 = (v3580 ^ v3578)
   t13 = (v3582 * v3578)
   t14 = (v3593 >> 0x3c)
   t15 = (v3602 >> 0x20)
   t16 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t17 = (v3571 ^ v3549)
   t18 = (v3618 * v3538)
   t19 = (v3611 ^ v3589)
   t20 = (v3629 * v3578)
   t21 = (v3642 ^ v3640)
   t22 = (v3644 * v3640)
   t23 = (v3655 >> 0x3c)
   t24 = (v3664 >> 0x20)
   t25 = (v3666 >> (zext<64>(extract<7:0>(v3657)) & 0x3f))
   t26 = (v3673 ^ v3651)
   t27 = (v3680 * v3640)
   t28 = (v3687 ^ v3636)
   t29 = (v3700 ^ v3698)
   t30 = (v3702 * v3698)
   t31 = (v3713 >> 0x3c)
   t32 = (v3722 >> 0x20)
   t33 = (v3724 >> (zext<64>(extract<7:0>(v3715)) & 0x3f))
   t34 = (v3738 ^ v3691)
   t35 = (v3731 ^ v3709)
   t36 = (v3747 * v3698)
   t37 = (v3754 ^ v3636)
   t38 = (v3765 ^ v3758)
   t39 = (v3625 ^ v3636)
   t40 = (v3821 + v3803)
   t41 = (v3767 | v3740)
   t42 = concat(0x0, ((v3843 == 1) ? 0x1 : 0x0))
   t43 = (v2929 ^ v3847)
   t44 = (v3849 * v3847)
   t45 = (v3860 >> 0x3c)
   t46 = (v3869 >> 0x20)
   t47 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
   t48 = (v3878 ^ v3856)
   t49 = (v3898 * v3847)
   t50 = (v3905 ^ v3636)
   t51 = concat(0x0, ((v3931 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3977)
   t53 = (v3823 * v3978)
   t54 = (v4217 - v4204)
   t55 = (v4284 - v3937)
   t56 = zext<?>(v4296)
   t57 = (v4304 * v4286)
   t58 = (v4311 + v3937)
   t59 = (v4385 - v4204)
   t60 = (v4403 + v4395)
   t61 = (v4204 + v2792)
   t62 = (v4429 + v4421)
   t63 = (v4485 * v3978)
   t64 = (v4493 - v4487)
   t65 = (v4477 - v4487)
   t66 = (v4562 - v4564)
   t67 = (v4566 + v4574)
   t68 = (v4584 - v4249)
   t69 = (v4594 * v3978)
   t70 = (v4609 * v3978)
   t71 = (v4615 * v3978)
   t72 = (v3978 * v4576)
   t73 = (v4564 + v4621)
   t74 = -(v4625)
   t75 = (v4633 + v4641)
   t76 = (v4576 - v4621)
   t77 = (v4621 + v3245)
   t78 = (v4710 - v4712)
   t79 = (v4596 + v4712)
   t80 = (v4714 - v4596)
   t81 = (v4732 - v4596)
   t82 = (v4785 * v3363)
   t83 = (v4792 + v3384)
   t84 = (v4378 - v4815)
   t85 = (v4825 + v4817)
   t86 = (v4815 + v2792)
   t87 = (v4843 + v4835)
   t88 = (v4876 + v4617)
   t89 = (v4898 + v4890)
   t90 = (v4611 + v2959)
   t91 = (v4928 + v4443)
   t92 = (v4944 + v4936)
   t93 = (v5098 * v5096)
   t94 = (v5104 >> 0x20)
   t95 = (v5113 >> 0x3c)
   t96 = (v5106 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t97 = (v5122 ^ v5100)
   t98 = (v5129 * v5096)
   t99 = (v5136 ^ v4988)
  t100 = (v5147 * v5140)
  t101 = (v5153 ^ v5149)
  t102 = (v5140 * v5170)
  t103 = (v5176 ^ v5172)
  t104 = (v5195 * v5094)
  t105 = extract<127:64>((zext<?>(v5195) * zext<?>(v5094)))
  t106 = extract<63:0>(bvudiv(concat(v5198, v5197), zext<?>(v4998)))
  t107 = extract<63:0>(bvurem(concat(v5198, v5197), zext<?>(v4998)))
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2055)
  t116 = extract<55:48>(v2055)
  t117 = extract<47:40>(v2055)
  t118 = extract<39:32>(v2055)
  t119 = extract<31:24>(v2055)
  t120 = extract<23:16>(v2055)
  t121 = extract<15:8>(v2055)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2820)
  t186 = extract<55:48>(v2820)
  t187 = extract<47:40>(v2820)
  t188 = extract<39:32>(v2820)
  t189 = extract<31:24>(v2820)
  t190 = extract<23:16>(v2820)
  t191 = extract<15:8>(v2820)
  t192 = extract<63:56>(v2833)
  t193 = extract<55:48>(v2833)
  t194 = extract<47:40>(v2833)
  t195 = extract<39:32>(v2833)
  t196 = extract<31:24>(v2833)
  t197 = extract<23:16>(v2833)
  t198 = extract<15:8>(v2833)
  t199 = extract<63:56>(v2903)
  t200 = extract<55:48>(v2903)
  t201 = extract<47:40>(v2903)
  t202 = extract<39:32>(v2903)
  t203 = extract<31:24>(v2903)
  t204 = extract<23:16>(v2903)
  t205 = extract<15:8>(v2903)
  t206 = extract<63:56>(v2916)
  t207 = extract<55:48>(v2916)
  t208 = extract<47:40>(v2916)
  t209 = extract<39:32>(v2916)
  t210 = extract<31:24>(v2916)
  t211 = extract<23:16>(v2916)
  t212 = extract<15:8>(v2916)
  t213 = extract<63:56>(v2931)
  t214 = extract<55:48>(v2931)
  t215 = extract<47:40>(v2931)
  t216 = extract<39:32>(v2931)
  t217 = extract<31:24>(v2931)
  t218 = extract<23:16>(v2931)
  t219 = extract<15:8>(v2931)
  t220 = extract<63:56>(v2944)
  t221 = extract<55:48>(v2944)
  t222 = extract<47:40>(v2944)
  t223 = extract<39:32>(v2944)
  t224 = extract<31:24>(v2944)
  t225 = extract<23:16>(v2944)
  t226 = extract<15:8>(v2944)
  t227 = extract<63:56>(v2846)
  t228 = extract<55:48>(v2846)
  t229 = extract<47:40>(v2846)
  t230 = extract<39:32>(v2846)
  t231 = extract<31:24>(v2846)
  t232 = extract<23:16>(v2846)
  t233 = extract<15:8>(v2846)
  t234 = extract<63:56>(v3803)
  t235 = extract<55:48>(v3803)
  t236 = extract<47:40>(v3803)
  t237 = extract<39:32>(v3803)
  t238 = extract<31:24>(v3803)
  t239 = extract<23:16>(v3803)
  t240 = extract<15:8>(v3803)
  t241 = (v3909 - v3916)
  t242 = (extract<31:0>(v3933) & extract<31:0>(v3845))
  t243 = (0x53 & v3977)
  t244 = extract<63:56>(v4443)
  t245 = extract<55:48>(v4443)
  t246 = extract<47:40>(v4443)
  t247 = extract<39:32>(v4443)
  t248 = extract<31:24>(v4443)
  t249 = extract<23:16>(v4443)
  t250 = extract<15:8>(v4443)
  t251 = extract<63:56>(v4315)
  t252 = extract<55:48>(v4315)
  t253 = extract<47:40>(v4315)
  t254 = extract<39:32>(v4315)
  t255 = extract<31:24>(v4315)
  t256 = extract<23:16>(v4315)
  t257 = extract<15:8>(v4315)
  t258 = extract<63:56>(v4543)
  t259 = extract<55:48>(v4543)
  t260 = extract<47:40>(v4543)
  t261 = extract<39:32>(v4543)
  t262 = extract<31:24>(v4543)
  t263 = extract<23:16>(v4543)
  t264 = extract<15:8>(v4543)
  t265 = extract<63:56>(v4691)
  t266 = extract<55:48>(v4691)
  t267 = extract<47:40>(v4691)
  t268 = extract<39:32>(v4691)
  t269 = extract<31:24>(v4691)
  t270 = extract<23:16>(v4691)
  t271 = extract<15:8>(v4691)
  t272 = extract<63:56>(v4766)
  t273 = extract<55:48>(v4766)
  t274 = extract<47:40>(v4766)
  t275 = extract<39:32>(v4766)
  t276 = extract<31:24>(v4766)
  t277 = extract<23:16>(v4766)
  t278 = extract<15:8>(v4766)
  t279 = extract<63:56>(v4796)
  t280 = extract<55:48>(v4796)
  t281 = extract<47:40>(v4796)
  t282 = extract<39:32>(v4796)
  t283 = extract<31:24>(v4796)
  t284 = extract<23:16>(v4796)
  t285 = extract<15:8>(v4796)
  t286 = extract<63:56>(v4857)
  t287 = extract<55:48>(v4857)
  t288 = extract<47:40>(v4857)
  t289 = extract<39:32>(v4857)
  t290 = extract<31:24>(v4857)
  t291 = extract<23:16>(v4857)
  t292 = extract<15:8>(v4857)
  t293 = extract<63:56>(v5024)
  t294 = extract<55:48>(v5024)
  t295 = extract<47:40>(v5024)
  t296 = extract<39:32>(v5024)
  t297 = extract<31:24>(v5024)
  t298 = extract<23:16>(v5024)
  t299 = extract<15:8>(v5024)
  t300 = extract<63:56>(v5014)
  t301 = extract<55:48>(v5014)
  t302 = extract<47:40>(v5014)
  t303 = extract<39:32>(v5014)
  t304 = extract<31:24>(v5014)
  t305 = extract<23:16>(v5014)
  t306 = extract<15:8>(v5014)
  t307 = extract<63:56>(v4980)
  t308 = extract<55:48>(v4980)
  t309 = extract<47:40>(v4980)
  t310 = extract<39:32>(v4980)
  t311 = extract<31:24>(v4980)
  t312 = extract<23:16>(v4980)
  t313 = extract<15:8>(v4980)
  t314 = (v5036 & v5155)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822e8780: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182295c6f: mov rbp, rsp
    rbp = v2770;

    // 0x182295c79: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182295c81: mov rdx, qword ptr [r12 + 8]
    rdx = v2056;

    // 0x182295c8f: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182295c9b: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182295ca4: mov r13, qword ptr [r12 + 0x38]
    r13 = v2053;

    // 0x182295ca9: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x182295cae: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x182295ce2: mov rdi, rax
    rdi = v2885;

    // 0x182295ce5: mov r8, rax
    r8 = v2885;

    // 0x182295ce8: sub rdi, rsi
    rdi = t1;

    // 0x182295cef: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182295cf8: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x182295d04: mov r11, qword ptr [r12 + 0x130]
    r11 = v2057;

    // 0x182295d0c: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x182295d1b: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x182295d2a: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x182295d32: mov rax, qword ptr [r12 + 0x190]
    rax = v2652;

    // 0x182295d47: mov r9, rdi
    r9 = v2961;

    // 0x182295d59: mov r10, r9
    r10 = v2998;

    // 0x182295d60: or rsi, r10
    rsi = v2965;

    // 0x182295d8c: or rdi, rsi
    rdi = v3055;

    // 0x182295dac: mov rsi, r8
    rsi = v2889;

    // 0x182295dd4: mov rsi, r8
    rsi = v2889;

    // 0x182295dd7: sub rsi, rdx
    rsi = t2;

    // 0x182295df2: mov rsi, r8
    rsi = v2889;

    // 0x182295e09: add rdi, rdx
    rdi = v3183;

    // 0x182295e71: add rdx, rdi
    rdx = v3317;

    // 0x182295ea6: mov r12, rcx
    r12 = v3384;

    // 0x182295ead: mov rcx, r8
    rcx = v2889;

    // 0x182295eb4: sub rcx, r13
    rcx = t3;

    // 0x182295eb7: mov rsi, r15
    rsi = v2883;

    // 0x182295ecf: sub rcx, rbx
    rcx = t4;

    // 0x182295edc: add rsi, rcx
    rsi = t5;

    // 0x182295ee3: add rbx, r13
    rbx = t6;

    // 0x182295ee6: add rbx, rsi
    rbx = v3485;

    // 0x182295ef6: mov rsi, rax
    rsi = v2959;

    // 0x182295f16: mov r9, r11
    r9 = v2929;

    // 0x182295f19: xor r9, rsi
    r9 = t7;

    // 0x182295f1c: imul r9, rsi
    r9 = t8;

    // 0x182295f20: mov rcx, r9
    rcx = v3549;

    // 0x182295f23: shr rcx, 0x3c
    rcx = t9;

    // 0x182295f27: mov r13, r9
    r13 = v3549;

    // 0x182295f2a: shr r13, 0x20
    r13 = t10;

    // 0x182295f2e: shr r13, cl
    r13 = t11;

    // 0x182295f3b: mov rdi, r11
    rdi = v2929;

    // 0x182295f3e: xor rdi, r10
    rdi = t12;

    // 0x182295f41: imul rdi, r10
    rdi = t13;

    // 0x182295f45: mov rcx, rdi
    rcx = v3589;

    // 0x182295f48: shr rcx, 0x3c
    rcx = t14;

    // 0x182295f4c: mov rax, rdi
    rax = v3589;

    // 0x182295f4f: shr rax, 0x20
    rax = t15;

    // 0x182295f53: shr rax, cl
    rax = t16;

    // 0x182295f56: xor r13, r9
    r13 = t17;

    // 0x182295f59: imul r13, rsi
    r13 = t18;

    // 0x182295f5d: xor rax, rdi
    rax = t19;

    // 0x182295f60: imul rax, r10
    rax = t20;

    // 0x182295f6e: mov r9, r11
    r9 = v2929;

    // 0x182295f71: xor r9, rdi
    r9 = t21;

    // 0x182295f74: imul r9, rdi
    r9 = t22;

    // 0x182295f78: mov rcx, r9
    rcx = v3651;

    // 0x182295f7b: shr rcx, 0x3c
    rcx = t23;

    // 0x182295f7f: mov rsi, r9
    rsi = v3651;

    // 0x182295f82: shr rsi, 0x20
    rsi = t24;

    // 0x182295f86: shr rsi, cl
    rsi = t25;

    // 0x182295f89: xor rsi, r9
    rsi = t26;

    // 0x182295f8c: imul rsi, rdi
    rsi = t27;

    // 0x182295f90: xor rsi, rax
    rsi = t28;

    // 0x182295f9d: mov r9, r11
    r9 = v2929;

    // 0x182295fa0: xor r9, rdi
    r9 = t29;

    // 0x182295fa3: imul r9, rdi
    r9 = t30;

    // 0x182295fa7: mov rcx, r9
    rcx = v3709;

    // 0x182295faa: shr rcx, 0x3c
    rcx = t31;

    // 0x182295fae: mov r10, r9
    r10 = v3709;

    // 0x182295fb1: shr r10, 0x20
    r10 = t32;

    // 0x182295fb5: shr r10, cl
    r10 = t33;

    // 0x182295fc2: xor rcx, rsi
    rcx = t34;

    // 0x182295fc5: xor r10, r9
    r10 = t35;

    // 0x182295fc8: imul r10, rdi
    r10 = t36;

    // 0x182295fcc: xor r10, rax
    r10 = t37;

    // 0x182295fd9: xor rdi, r10
    rdi = t38;

    // 0x182295fdc: mov r10, qword ptr [rbp - 0x18]
    r10 = v3363;

    // 0x182295fe4: add r10, r12
    r10 = v3403;

    // 0x182295fef: xor r13, rax
    r13 = t39;

    // 0x182296000: add r9, r13
    r9 = t40;

    // 0x182296005: or rdi, rcx
    rdi = t41;

    // 0x182296008: sete sil
    rsi = t42;

    // 0x182296016: xor r11, rdi
    r11 = t43;

    // 0x182296019: imul r11, rdi
    r11 = t44;

    // 0x18229601d: mov rcx, r11
    rcx = v3856;

    // 0x182296020: shr rcx, 0x3c
    rcx = t45;

    // 0x182296024: mov r8, r11
    r8 = v3856;

    // 0x182296027: shr r8, 0x20
    r8 = t46;

    // 0x18229602b: shr r8, cl
    r8 = t47;

    // 0x18229603c: xor r8, r11
    r8 = t48;

    // 0x18229603f: imul r8, rdi
    r8 = t49;

    // 0x182296043: xor r8, rax
    r8 = t50;

    // 0x182296055: sete dil
    rdi = t51;

    // 0x182296063: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x182296067: mov r8, r12
    r8 = v3937;

    // 0x182296071: mov rcx, r8
    rcx = v3948;

    // 0x182296078: mov rax, r8
    rax = v3948;

    // 0x182296082: and edi, esi
    rdi = t52;

    // 0x182296095: mov rsi, r12
    rsi = v3937;

    // 0x18229609f: mov rcx, rsi
    rcx = v4007;

    // 0x1822960a6: mov r8, rsi
    r8 = v4007;

    // 0x1822960d1: mov r10, r12
    r10 = v3937;

    // 0x1822960db: mov rcx, r10
    rcx = v4074;

    // 0x1822960e2: mov rsi, r10
    rsi = v4074;

    // 0x182296100: mov r10, r12
    r10 = v3937;

    // 0x18229610a: mov rcx, r10
    rcx = v4132;

    // 0x182296111: mov r11, r10
    r11 = v4132;

    // 0x182296142: imul r9, rdi
    r9 = t53;

    // 0x182296156: sub rdx, r9
    rdx = t54;

    // 0x182296162: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3439;

    // 0x182296166: mov r8, qword ptr [rbp - 0x30]
    r8 = v2846;

    // 0x18229616a: mov rcx, qword ptr [rcx + r8]
    rcx = v3141;

    // 0x18229618e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2833;

    // 0x182296192: sub rcx, r12
    rcx = t55;

    // 0x182296199: and r14d, edi
    r14 = t56;

    // 0x18229619c: or r14d, esi
    r14 = t56;

    // 0x18229619f: imul r14, rcx
    r14 = t57;

    // 0x1822961a3: add r14, r12
    r14 = t58;

    // 0x1822961b7: mov rcx, r12
    rcx = v4332;

    // 0x1822961be: mov r8, r12
    r8 = v4332;

    // 0x1822961cf: mov r10, qword ptr [rbp - 0x28]
    r10 = v3788;

    // 0x1822961e1: mov rax, r8
    rax = v4378;

    // 0x1822961e4: sub rax, r9
    rax = t59;

    // 0x1822961e7: sub rax, rdx
    rax = v4387;

    // 0x1822961f4: add r11, rax
    r11 = t60;

    // 0x1822961f7: add r9, qword ptr [rbp - 0x20]
    r9 = t61;

    // 0x1822961fb: add r9, rdx
    r9 = v4413;

    // 0x182296208: add r10, r9
    r10 = t62;

    // 0x18229620f: add r10, r11
    r10 = v4431;

    // 0x182296212: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x18229621f: mov rax, qword ptr [rbp - 0x70]
    rax = v2903;

    // 0x182296223: sub rax, rbx
    rax = v4475;

    // 0x182296226: mov rdx, rax
    rdx = v4477;

    // 0x182296229: imul rdx, rdi
    rdx = t63;

    // 0x18229622d: mov r11, qword ptr [rbp - 0x78]
    r11 = v2916;

    // 0x182296231: sub r11, rbx
    r11 = v4491;

    // 0x182296234: lea r9, [rdx + rbx]
    r9 = v4487;

    // 0x182296238: sub r11, rdx
    r11 = t64;

    // 0x18229623b: sub rax, rdx
    rax = t65;

    // 0x182296242: add r9, r11
    r9 = v4501;

    // 0x182296245: sub rax, r11
    rax = v4511;

    // 0x18229624c: add rax, r9
    rax = v4523;

    // 0x182296254: mov rax, qword ptr [rbp - 0x88]
    rax = v2931;

    // 0x18229625b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3225;

    // 0x18229625f: sub rax, rdx
    rax = t66;

    // 0x18229626c: add rax, r9
    rax = t67;

    // 0x18229626f: mov r11, qword ptr [rbp - 0x90]
    r11 = v2944;

    // 0x182296276: sub r11, qword ptr [rbp - 0x10]
    r11 = t68;

    // 0x18229627a: mov r9, r11
    r9 = v4586;

    // 0x18229627d: imul r9, rdi
    r9 = t69;

    // 0x182296281: mov r14, r13
    r14 = v4210;

    // 0x182296284: or r14, rdi
    r14 = v3978;

    // 0x182296291: imul rbx, rdi
    rbx = t70;

    // 0x18229629f: imul r15, rdi
    r15 = t71;

    // 0x1822962a3: imul rdi, rax
    rdi = t72;

    // 0x1822962a7: add rdx, rdi
    rdx = t73;

    // 0x1822962aa: sub rcx, rdx
    rcx = t74;

    // 0x1822962b7: add rcx, rdx
    rcx = t75;

    // 0x1822962ba: sub rax, rdi
    rax = t76;

    // 0x1822962bd: add rdi, qword ptr [rbp - 0x80]
    rdi = t77;

    // 0x1822962c5: sub rax, rcx
    rax = v4651;

    // 0x1822962c8: add rdi, rcx
    rdi = v4659;

    // 0x1822962cf: add rdi, rax
    rdi = v4679;

    // 0x1822962da: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2820;

    // 0x1822962e1: mov rax, qword ptr [rbp - 0x10]
    rax = v4249;

    // 0x1822962e5: sub rdx, rax
    rdx = t78;

    // 0x1822962e8: lea rcx, [r9 + rax]
    rcx = t79;

    // 0x1822962ec: sub rdx, r9
    rdx = t80;

    // 0x1822962ef: mov rdi, r11
    rdi = v4586;

    // 0x1822962f2: sub rdi, r9
    rdi = t81;

    // 0x1822962f9: add rcx, rdx
    rcx = v4722;

    // 0x1822962fc: sub rdi, rdx
    rdi = v4734;

    // 0x182296303: add rdi, rcx
    rdi = v4746;

    // 0x18229630e: or r14, rsi
    r14 = v4602;

    // 0x182296311: imul r14, qword ptr [rbp - 0x18]
    r14 = t82;

    // 0x182296316: add r14, qword ptr [rbp - 0x50]
    r14 = t83;

    // 0x182296322: mov rax, qword ptr [rbp - 0x48]
    rax = v3803;

    // 0x182296326: sub r8, rax
    r8 = t84;

    // 0x182296333: add rcx, r8
    rcx = t85;

    // 0x182296336: add rax, qword ptr [rbp - 0x20]
    rax = t86;

    // 0x182296344: add rdx, rax
    rdx = t87;

    // 0x18229634b: add rdx, rcx
    rdx = v4845;

    // 0x182296360: add rcx, r15
    rcx = t88;

    // 0x182296367: sub r15, rcx
    r15 = v4617;

    // 0x182296374: add rdx, r15
    rdx = t89;

    // 0x18229637b: add rbx, qword ptr [rbp - 0x68]
    rbx = t90;

    // 0x18229637f: add rbx, rcx
    rbx = v4912;

    // 0x182296382: add rbx, rdx
    rbx = v4920;

    // 0x182296385: add rbx, r10
    rbx = t91;

    // 0x182296392: add rax, rbx
    rax = t92;

    // 0x18229639c: pop rbp
    rbp = v2057;

    // 0x18221b82f: mov rsp, r12
    rsp = v4451;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v4315;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v4543;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v4691;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v4766;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v4796;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v5034;

    // 0x18005c632: mov rsi, rdx
    rsi = v4988;

    // 0x18005c635: imul rsi, r11
    rsi = t93;

    // 0x18005c639: mov rax, rsi
    rax = v5100;

    // 0x18005c63c: shr rax, 0x20
    rax = t94;

    // 0x18005c640: mov rcx, rsi
    rcx = v5100;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t95;

    // 0x18005c647: shr rax, cl
    rax = t96;

    // 0x18005c64a: xor rax, rsi
    rax = t97;

    // 0x18005c64d: imul rax, r11
    rax = t98;

    // 0x18005c651: xor rax, rdx
    rax = t99;

    // 0x18005c65e: imul rdx, rax
    rdx = t100;

    // 0x18005c66c: xor rcx, rdx
    rcx = t101;

    // 0x18005c67e: imul rax, rdx
    rax = t102;

    // 0x18005c68c: xor rsi, rax
    rsi = t103;

    // 0x18005c68f: mov r11, rcx
    r11 = v5155;

    // 0x18005c697: mov rax, r11
    rax = v5185;

    // 0x18005c69a: mul r10
    rax = t104;
    rdx = t105;

    // 0x18005c69d: div r8
    rax = t106;
    rdx = t107;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t115;
    *(uint8_t*)0x7fff001fee6e = t116;
    *(uint8_t*)0x7fff001fee6d = t117;
    *(uint8_t*)0x7fff001fee6c = t118;
    *(uint8_t*)0x7fff001fee6b = t119;
    *(uint8_t*)0x7fff001fee6a = t120;
    *(uint8_t*)0x7fff001fee69 = t121;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t122;
    *(uint8_t*)0x7fff001fee76 = t123;
    *(uint8_t*)0x7fff001fee75 = t124;
    *(uint8_t*)0x7fff001fee74 = t125;
    *(uint8_t*)0x7fff001fee73 = t126;
    *(uint8_t*)0x7fff001fee72 = t127;
    *(uint8_t*)0x7fff001fee71 = t128;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t129;
    *(uint8_t*)0x7fff001fee7e = t130;
    *(uint8_t*)0x7fff001fee7d = t131;
    *(uint8_t*)0x7fff001fee7c = t132;
    *(uint8_t*)0x7fff001fee7b = t133;
    *(uint8_t*)0x7fff001fee7a = t134;
    *(uint8_t*)0x7fff001fee79 = t135;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t136;
    *(uint8_t*)0x7fff001fee96 = t137;
    *(uint8_t*)0x7fff001fee95 = t138;
    *(uint8_t*)0x7fff001fee94 = t139;
    *(uint8_t*)0x7fff001fee93 = t140;
    *(uint8_t*)0x7fff001fee92 = t141;
    *(uint8_t*)0x7fff001fee91 = t142;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t143;
    *(uint8_t*)0x7fff001feeae = t144;
    *(uint8_t*)0x7fff001feead = t145;
    *(uint8_t*)0x7fff001feeac = t146;
    *(uint8_t*)0x7fff001feeab = t147;
    *(uint8_t*)0x7fff001feeaa = t148;
    *(uint8_t*)0x7fff001feea9 = t149;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t150;
    *(uint8_t*)0x7fff001fef1e = t151;
    *(uint8_t*)0x7fff001fef1d = t152;
    *(uint8_t*)0x7fff001fef1c = t153;
    *(uint8_t*)0x7fff001fef1b = t154;
    *(uint8_t*)0x7fff001fef1a = t155;
    *(uint8_t*)0x7fff001fef19 = t156;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t157;
    *(uint8_t*)0x7fff001fef5e = t158;
    *(uint8_t*)0x7fff001fef5d = t159;
    *(uint8_t*)0x7fff001fef5c = t160;
    *(uint8_t*)0x7fff001fef5b = t161;
    *(uint8_t*)0x7fff001fef5a = t162;
    *(uint8_t*)0x7fff001fef59 = t163;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t164;
    *(uint8_t*)0x7fff001fef76 = t165;
    *(uint8_t*)0x7fff001fef75 = t166;
    *(uint8_t*)0x7fff001fef74 = t167;
    *(uint8_t*)0x7fff001fef73 = t168;
    *(uint8_t*)0x7fff001fef72 = t169;
    *(uint8_t*)0x7fff001fef71 = t170;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t171;
    *(uint8_t*)0x7fff001fefa6 = t172;
    *(uint8_t*)0x7fff001fefa5 = t173;
    *(uint8_t*)0x7fff001fefa4 = t174;
    *(uint8_t*)0x7fff001fefa3 = t175;
    *(uint8_t*)0x7fff001fefa2 = t176;
    *(uint8_t*)0x7fff001fefa1 = t177;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t178;
    *(uint8_t*)0x7fff001fefae = t179;
    *(uint8_t*)0x7fff001fefad = t180;
    *(uint8_t*)0x7fff001fefac = t181;
    *(uint8_t*)0x7fff001fefab = t182;
    *(uint8_t*)0x7fff001fefaa = t183;
    *(uint8_t*)0x7fff001fefa9 = t184;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221b2c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822e8791: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822e87a2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182295c6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182295c7d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xe4;
    *(uint8_t*)0x7fff001fee16 = 0x79;
    *(uint8_t*)0x7fff001fee15 = 0x76;
    *(uint8_t*)0x7fff001fee14 = 0x11;
    *(uint8_t*)0x7fff001fee13 = 0x3c;
    *(uint8_t*)0x7fff001fee12 = 0x75;
    *(uint8_t*)0x7fff001fee11 = 0x8b;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x182295c8b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x182295c94: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t185;
    *(uint8_t*)0x7fff001fed9e = t186;
    *(uint8_t*)0x7fff001fed9d = t187;
    *(uint8_t*)0x7fff001fed9c = t188;
    *(uint8_t*)0x7fff001fed9b = t189;
    *(uint8_t*)0x7fff001fed9a = t190;
    *(uint8_t*)0x7fff001fed99 = t191;
    *(uint64_t*)0x7fff001fed98 = v2820;

    // 0x182295ca0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t192;
    *(uint8_t*)0x7fff001fedd6 = t193;
    *(uint8_t*)0x7fff001fedd5 = t194;
    *(uint8_t*)0x7fff001fedd4 = t195;
    *(uint8_t*)0x7fff001fedd3 = t196;
    *(uint8_t*)0x7fff001fedd2 = t197;
    *(uint8_t*)0x7fff001fedd1 = t198;
    *(uint64_t*)0x7fff001fedd0 = v2833;

    // 0x182295cc0: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe907fe0174093005;

    // 0x182295cc3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x182295cd4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe907fe0174093006;

    // 0x182295cf4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t199;
    *(uint8_t*)0x7fff001fedc6 = t200;
    *(uint8_t*)0x7fff001fedc5 = t201;
    *(uint8_t*)0x7fff001fedc4 = t202;
    *(uint8_t*)0x7fff001fedc3 = t203;
    *(uint8_t*)0x7fff001fedc2 = t204;
    *(uint8_t*)0x7fff001fedc1 = t205;
    *(uint64_t*)0x7fff001fedc0 = v2903;

    // 0x182295d00: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t206;
    *(uint8_t*)0x7fff001fedbe = t207;
    *(uint8_t*)0x7fff001fedbd = t208;
    *(uint8_t*)0x7fff001fedbc = t209;
    *(uint8_t*)0x7fff001fedbb = t210;
    *(uint8_t*)0x7fff001fedba = t211;
    *(uint8_t*)0x7fff001fedb9 = t212;
    *(uint64_t*)0x7fff001fedb8 = v2916;

    // 0x182295d14: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t213;
    *(uint8_t*)0x7fff001fedae = t214;
    *(uint8_t*)0x7fff001fedad = t215;
    *(uint8_t*)0x7fff001fedac = t216;
    *(uint8_t*)0x7fff001fedab = t217;
    *(uint8_t*)0x7fff001fedaa = t218;
    *(uint8_t*)0x7fff001feda9 = t219;
    *(uint64_t*)0x7fff001feda8 = v2931;

    // 0x182295d23: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t220;
    *(uint8_t*)0x7fff001feda6 = t221;
    *(uint8_t*)0x7fff001feda5 = t222;
    *(uint8_t*)0x7fff001feda4 = t223;
    *(uint8_t*)0x7fff001feda3 = t224;
    *(uint8_t*)0x7fff001feda2 = t225;
    *(uint8_t*)0x7fff001feda1 = t226;
    *(uint64_t*)0x7fff001feda0 = v2944;

    // 0x182295d50: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182295d67: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x182295db6: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x36;
    *(uint64_t*)0x18 = v3097;

    // 0x182295dde: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7 = 0xb8;
    *(uint8_t*)0x6 = 0x9a;
    *(uint8_t*)0x5 = 0x18;
    *(uint8_t*)0x4 = 0xec;
    *(uint8_t*)0x3 = 0xa7;
    *(uint8_t*)0x2 = 0xd9;
    *(uint8_t*)0x1 = 0xec;
    *(uint64_t*)0x0 = v3141;

    // 0x182295e19: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xce;
    *(uint8_t*)0x7fff001fedde = 0xc2;
    *(uint8_t*)0x7fff001feddd = 0x63;
    *(uint8_t*)0x7fff001feddc = 0x8b;
    *(uint8_t*)0x7fff001feddb = 0x4e;
    *(uint8_t*)0x7fff001fedda = 0xb7;
    *(uint8_t*)0x7fff001fedd9 = 0x4f;
    *(uint64_t*)0x7fff001fedd8 = v3225;

    // 0x182295e2a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xa;
    *(uint8_t*)0x7fff001fedb2 = 0x54;
    *(uint8_t*)0x7fff001fedb1 = 0x9b;
    *(uint64_t*)0x7fff001fedb0 = v3245;

    // 0x182295e38: mov qword ptr [rdx + rdi], rsi
    *(uint8_t*)0x1821d3657 = 0x0;
    *(uint8_t*)0x1821d3656 = 0x0;
    *(uint8_t*)0x1821d3655 = 0x0;
    *(uint8_t*)0x1821d3654 = 0x0;
    *(uint8_t*)0x1821d3653 = 0xa;
    *(uint8_t*)0x1821d3652 = 0x54;
    *(uint8_t*)0x1821d3651 = 0x9b;
    *(uint64_t*)0x1821d3650 = v3245;

    // 0x182295e6d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xbd;
    *(uint64_t*)0x7fff001fedc8 = v2959;

    // 0x182295e91: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x47;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0x1e;
    *(uint64_t*)0x7fff001fee18 = v3363;

    // 0x182295ea2: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x182295ea9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xb8;
    *(uint8_t*)0x7fff001fede2 = 0x45;
    *(uint8_t*)0x7fff001fede1 = 0xe1;
    *(uint64_t*)0x7fff001fede0 = v3384;

    // 0x182295eb0: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t227;
    *(uint8_t*)0x7fff001fee06 = t228;
    *(uint8_t*)0x7fff001fee05 = t229;
    *(uint8_t*)0x7fff001fee04 = t230;
    *(uint8_t*)0x7fff001fee03 = t231;
    *(uint8_t*)0x7fff001fee02 = t232;
    *(uint8_t*)0x7fff001fee01 = t233;
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x182295ebe: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3439;

    // 0x182295feb: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3788;

    // 0x182295ff2: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t234;
    *(uint8_t*)0x7fff001fedee = t235;
    *(uint8_t*)0x7fff001feded = t236;
    *(uint8_t*)0x7fff001fedec = t237;
    *(uint8_t*)0x7fff001fedeb = t238;
    *(uint8_t*)0x7fff001fedea = t239;
    *(uint8_t*)0x7fff001fede9 = t240;
    *(uint64_t*)0x7fff001fede8 = v3803;

    // 0x182296038: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x1821d365f = 0x0;
    *(uint8_t*)0x1821d365e = 0x0;
    *(uint8_t*)0x1821d365d = 0x0;
    *(uint8_t*)0x1821d365c = 0x0;
    *(uint8_t*)0x1821d365b = 0xb8;
    *(uint8_t*)0x1821d365a = 0x45;
    *(uint8_t*)0x1821d3659 = 0xe1;
    *(uint64_t*)0x1821d3658 = v3780;

    // 0x182296052: cmp r8, rax
    *(bytes<0>*)<sym> = t241;

    // 0x182296082: and edi, esi
    *(bytes<0>*)<sym> = t242;

    // 0x18229616e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xb8;
    *(uint8_t*)0x7fff001fee26 = 0x9a;
    *(uint8_t*)0x7fff001fee25 = 0x18;
    *(uint8_t*)0x7fff001fee24 = 0xec;
    *(uint8_t*)0x7fff001fee23 = 0xa7;
    *(uint8_t*)0x7fff001fee22 = 0xd9;
    *(uint8_t*)0x7fff001fee21 = 0xec;
    *(uint64_t*)0x7fff001fee20 = v4249;

    // 0x182296199: and r14d, edi
    *(bytes<0>*)<sym> = t243;

    // 0x182296216: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t244;
    *(uint8_t*)0x7fff001fee46 = t245;
    *(uint8_t*)0x7fff001fee45 = t246;
    *(uint8_t*)0x7fff001fee44 = t247;
    *(uint8_t*)0x7fff001fee43 = t248;
    *(uint8_t*)0x7fff001fee42 = t249;
    *(uint8_t*)0x7fff001fee41 = t250;
    *(uint64_t*)0x7fff001fee40 = v4443;

    // 0x18229621a: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
    *(uint64_t*)0x7fff001fee70 = v4315;

    // 0x18229624f: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t258;
    *(uint8_t*)0x7fff001feeae = t259;
    *(uint8_t*)0x7fff001feead = t260;
    *(uint8_t*)0x7fff001feeac = t261;
    *(uint8_t*)0x7fff001feeab = t262;
    *(uint8_t*)0x7fff001feeaa = t263;
    *(uint8_t*)0x7fff001feea9 = t264;
    *(uint64_t*)0x7fff001feea8 = v4543;

    // 0x1822962d2: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = t265;
    *(uint8_t*)0x7fff001fefa6 = t266;
    *(uint8_t*)0x7fff001fefa5 = t267;
    *(uint8_t*)0x7fff001fefa4 = t268;
    *(uint8_t*)0x7fff001fefa3 = t269;
    *(uint8_t*)0x7fff001fefa2 = t270;
    *(uint8_t*)0x7fff001fefa1 = t271;
    *(uint64_t*)0x7fff001fefa0 = v4691;

    // 0x182296306: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = t272;
    *(uint8_t*)0x7fff001fefae = t273;
    *(uint8_t*)0x7fff001fefad = t274;
    *(uint8_t*)0x7fff001fefac = t275;
    *(uint8_t*)0x7fff001fefab = t276;
    *(uint8_t*)0x7fff001fefaa = t277;
    *(uint8_t*)0x7fff001fefa9 = t278;
    *(uint64_t*)0x7fff001fefa8 = v4766;

    // 0x18229631a: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t279;
    *(uint8_t*)0x7fff001fefce = t280;
    *(uint8_t*)0x7fff001fefcd = t281;
    *(uint8_t*)0x7fff001fefcc = t282;
    *(uint8_t*)0x7fff001fefcb = t283;
    *(uint8_t*)0x7fff001fefca = t284;
    *(uint8_t*)0x7fff001fefc9 = t285;
    *(uint64_t*)0x7fff001fefc8 = v4796;

    // 0x18229634e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t286;
    *(uint8_t*)0x7fff001fefde = t287;
    *(uint8_t*)0x7fff001fefdd = t288;
    *(uint8_t*)0x7fff001fefdc = t289;
    *(uint8_t*)0x7fff001fefdb = t290;
    *(uint8_t*)0x7fff001fefda = t291;
    *(uint8_t*)0x7fff001fefd9 = t292;
    *(uint64_t*)0x7fff001fefd8 = v4857;

    // 0x18221b832: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x18221b837;

    // 0x18221b83f: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xb8;
    *(uint64_t*)0x7fff001feff8 = 0x18221b844;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t293;
    *(uint8_t*)0x7fff001feff6 = t294;
    *(uint8_t*)0x7fff001feff5 = t295;
    *(uint8_t*)0x7fff001feff4 = t296;
    *(uint8_t*)0x7fff001feff3 = t297;
    *(uint8_t*)0x7fff001feff2 = t298;
    *(uint8_t*)0x7fff001feff1 = t299;
    *(uint64_t*)0x7fff001feff0 = v5024;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t300;
    *(uint8_t*)0x7fff001fefee = t301;
    *(uint8_t*)0x7fff001fefed = t302;
    *(uint8_t*)0x7fff001fefec = t303;
    *(uint8_t*)0x7fff001fefeb = t304;
    *(uint8_t*)0x7fff001fefea = t305;
    *(uint8_t*)0x7fff001fefe9 = t306;
    *(uint64_t*)0x7fff001fefe8 = v5014;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t307;
    *(uint8_t*)0x7fff001fefe6 = t308;
    *(uint8_t*)0x7fff001fefe5 = t309;
    *(uint8_t*)0x7fff001fefe4 = t310;
    *(uint8_t*)0x7fff001fefe3 = t311;
    *(uint8_t*)0x7fff001fefe2 = t312;
    *(uint8_t*)0x7fff001fefe1 = t313;
    *(uint64_t*)0x7fff001fefe0 = v4980;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v5036;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t314;
```
