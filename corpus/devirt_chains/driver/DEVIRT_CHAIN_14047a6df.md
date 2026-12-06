# Devirtualized pseudocode — chain driver_14047a6df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047a6df` |
| seed | `0xabca324269c35a25` |
| insns_emulated | `4000` |
| expected_insns | `1147` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1076 |
| raw mem_writes | 6896 |
| stmts after lifting | 7972 |
| constant-only writes before fold | 7201 |
| constant-only writes after fold  | 7201 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 6485 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15d0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v7116)
    t2 = zext<?>(v7119)
    t3 = zext<?>(v7129)
    t4 = zext<?>(v7132)
    t5 = zext<?>(v7140)
    t6 = zext<?>(v7149)
    t7 = zext<?>(v7158)
    t8 = zext<?>(v7166)
    t9 = zext<?>(v7175)
   t10 = zext<?>(v7178)
   t11 = zext<?>(v7187)
   t12 = (v7195 >> 0x19)
   t13 = zext<?>(v7204)
   t14 = zext<?>(v7207)
   t15 = (v7215 >> 0x18)
   t16 = zext<?>(v7224)
   t17 = concat(0x0, (((~(v7241) & ~(v7245)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v7274)
   t19 = zext<?>(v7285)
   t20 = zext<?>(v7294)
   t21 = (v7295 << 0x19)
   t22 = (v7188 | v7305)
   t23 = zext<?>(v7319)
   t24 = zext<?>(v7327)
   t25 = (v7337 >> 0x32)
   t26 = (v7335 >> 0x31)
   t27 = zext<?>(v7353)
   t28 = concat(0x0, (((~(v7372) & ~(v7376)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v7380)
   t30 = zext<?>(v7388)
   t31 = concat(0x0, ((v7409 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v7413)
   t33 = zext<?>(v7421)
   t34 = zext<?>(v7429)
   t35 = concat(extract<63:16>(v7339), (extract<15:0>(v7339) + zext<?>(v7440)))
   t36 = zext<?>(v7454)
   t37 = (v7463 & v7312)
   t38 = zext<?>(v7472)
   t39 = (v7473 << 0x32)
   t40 = (v7465 | v7481)
   t41 = concat(extract<63:8>(v7389), 0x1)
   t42 = (v7601 - v7488)
   t43 = -(v7558)
   t44 = (v7659 - v7488)
   t45 = (v7661 - v7626)
   t46 = (v7614 - v7626)
   t47 = (v7626 + v7488)
   t48 = (v7870 - v7868)
   t49 = (v7872 - v7861)
   t50 = (v7890 + v7888)
   t51 = (v7913 - v7900)
   t52 = (v7929 + v7921)
   t53 = (v7892 - v7900)
   t54 = (v7947 + v7900)
   t55 = (v7983 + v7975)
   t56 = (v7651 + v7488)
   t57 = (v8299 - v8292)
   t58 = (v8309 + v8301)
   t59 = extract<63:56>(v2048)
   t60 = extract<55:48>(v2048)
   t61 = extract<47:40>(v2048)
   t62 = extract<39:32>(v2048)
   t63 = extract<31:24>(v2048)
   t64 = extract<23:16>(v2048)
   t65 = extract<15:8>(v2048)
   t66 = extract<63:56>(v2050)
   t67 = extract<55:48>(v2050)
   t68 = extract<47:40>(v2050)
   t69 = extract<39:32>(v2050)
   t70 = extract<31:24>(v2050)
   t71 = extract<23:16>(v2050)
   t72 = extract<15:8>(v2050)
   t73 = extract<63:56>(v2054)
   t74 = extract<55:48>(v2054)
   t75 = extract<47:40>(v2054)
   t76 = extract<39:32>(v2054)
   t77 = extract<31:24>(v2054)
   t78 = extract<23:16>(v2054)
   t79 = extract<15:8>(v2054)
   t80 = extract<63:56>(v2058)
   t81 = extract<55:48>(v2058)
   t82 = extract<47:40>(v2058)
   t83 = extract<39:32>(v2058)
   t84 = extract<31:24>(v2058)
   t85 = extract<23:16>(v2058)
   t86 = extract<15:8>(v2058)
   t87 = extract<63:56>(v2056)
   t88 = extract<55:48>(v2056)
   t89 = extract<47:40>(v2056)
   t90 = extract<39:32>(v2056)
   t91 = extract<31:24>(v2056)
   t92 = extract<23:16>(v2056)
   t93 = extract<15:8>(v2056)
   t94 = extract<63:56>(v2051)
   t95 = extract<55:48>(v2051)
   t96 = extract<47:40>(v2051)
   t97 = extract<39:32>(v2051)
   t98 = extract<31:24>(v2051)
   t99 = extract<23:16>(v2051)
  t100 = extract<15:8>(v2051)
  t101 = extract<63:56>(v2053)
  t102 = extract<55:48>(v2053)
  t103 = extract<47:40>(v2053)
  t104 = extract<39:32>(v2053)
  t105 = extract<31:24>(v2053)
  t106 = extract<23:16>(v2053)
  t107 = extract<15:8>(v2053)
  t108 = extract<63:56>(v2055)
  t109 = extract<55:48>(v2055)
  t110 = extract<47:40>(v2055)
  t111 = extract<39:32>(v2055)
  t112 = extract<31:24>(v2055)
  t113 = extract<23:16>(v2055)
  t114 = extract<15:8>(v2055)
  t115 = extract<63:56>(v2057)
  t116 = extract<55:48>(v2057)
  t117 = extract<47:40>(v2057)
  t118 = extract<39:32>(v2057)
  t119 = extract<31:24>(v2057)
  t120 = extract<23:16>(v2057)
  t121 = extract<15:8>(v2057)
  t122 = extract<63:56>(v2403)
  t123 = extract<55:48>(v2403)
  t124 = extract<47:40>(v2403)
  t125 = extract<39:32>(v2403)
  t126 = extract<31:24>(v2403)
  t127 = extract<23:16>(v2403)
  t128 = extract<15:8>(v2403)
  t129 = extract<63:56>(v2059)
  t130 = extract<55:48>(v2059)
  t131 = extract<47:40>(v2059)
  t132 = extract<39:32>(v2059)
  t133 = extract<31:24>(v2059)
  t134 = extract<23:16>(v2059)
  t135 = extract<15:8>(v2059)
  t136 = extract<63:56>(v2049)
  t137 = extract<55:48>(v2049)
  t138 = extract<47:40>(v2049)
  t139 = extract<39:32>(v2049)
  t140 = extract<31:24>(v2049)
  t141 = extract<23:16>(v2049)
  t142 = extract<15:8>(v2049)
  t143 = extract<63:56>(v2979)
  t144 = extract<55:48>(v2979)
  t145 = extract<47:40>(v2979)
  t146 = extract<39:32>(v2979)
  t147 = extract<31:24>(v2979)
  t148 = extract<23:16>(v2979)
  t149 = extract<15:8>(v2979)
  t150 = extract<63:56>(v2992)
  t151 = extract<55:48>(v2992)
  t152 = extract<47:40>(v2992)
  t153 = extract<39:32>(v2992)
  t154 = extract<31:24>(v2992)
  t155 = extract<23:16>(v2992)
  t156 = extract<15:8>(v2992)
  t157 = extract<63:56>(v3018)
  t158 = extract<55:48>(v3018)
  t159 = extract<47:40>(v3018)
  t160 = extract<39:32>(v3018)
  t161 = extract<31:24>(v3018)
  t162 = extract<23:16>(v3018)
  t163 = extract<15:8>(v3018)
  t164 = extract<63:56>(v3044)
  t165 = extract<55:48>(v3044)
  t166 = extract<47:40>(v3044)
  t167 = extract<39:32>(v3044)
  t168 = extract<31:24>(v3044)
  t169 = extract<23:16>(v3044)
  t170 = extract<15:8>(v3044)
  t171 = extract<63:56>(v3057)
  t172 = extract<55:48>(v3057)
  t173 = extract<47:40>(v3057)
  t174 = extract<39:32>(v3057)
  t175 = extract<31:24>(v3057)
  t176 = extract<23:16>(v3057)
  t177 = extract<15:8>(v3057)
  t178 = extract<63:56>(v3070)
  t179 = extract<55:48>(v3070)
  t180 = extract<47:40>(v3070)
  t181 = extract<39:32>(v3070)
  t182 = extract<31:24>(v3070)
  t183 = extract<23:16>(v3070)
  t184 = extract<15:8>(v3070)
  t185 = extract<63:56>(v3083)
  t186 = extract<55:48>(v3083)
  t187 = extract<47:40>(v3083)
  t188 = extract<39:32>(v3083)
  t189 = extract<31:24>(v3083)
  t190 = extract<23:16>(v3083)
  t191 = extract<15:8>(v3083)
  t192 = extract<63:56>(v5458)
  t193 = extract<55:48>(v5458)
  t194 = extract<47:40>(v5458)
  t195 = extract<39:32>(v5458)
  t196 = extract<31:24>(v5458)
  t197 = extract<23:16>(v5458)
  t198 = extract<15:8>(v5458)
  t199 = extract<31:0>(v7114)
  t200 = (v7116 & 0x1ffffff)
  t201 = (v7129 & 0x8b0493)
  t202 = (v7132 + v7132)
  t203 = (0x8b0493 + extract<31:0>(v7114))
  t204 = (v7149 & 0x1ffffff)
  t205 = -(v7140)
  t206 = extract<31:0>((v7167 + v7114))
  t207 = (v7175 + 0x8b0493)
  t208 = (v7178 & 0x1ffffff)
  t209 = extract<31:0>(v7197)
  t210 = (v7204 & 0x1ffffff)
  t211 = (extract<31:0>(v7217) & 0xda75f6)
  t212 = (v7187 - v7158)
  t213 = (v7158 - v7119)
  t214 = ((extract<31:0>(v7197) + 0x16d3afb) + zext<?>(v7268))
  t215 = (v7274 - v7224)
  t216 = (v7285 - extract<31:0>(v7247))
  t217 = (v7294 & 0x1ffffff)
  t218 = (v7274 & 0x1ffffff)
  t219 = (extract<31:0>(v7346) & 0x2ed9)
  t220 = (v7319 - v7327)
  t221 = (v7224 | extract<31:0>(v7247))
  t222 = -(v7380)
  t223 = (v7388 & 0x1ffffff)
  t224 = (extract<31:0>(v7411) & extract<31:0>(v7247))
  t225 = (v7413 | extract<31:0>(v7378))
  t226 = (v7421 + v7353)
  t227 = (v7327 - v7207)
  t228 = (extract<31:0>(v7446) - v7429)
  t229 = (v7454 + 0x176c)
  t230 = extract<63:56>(v7488)
  t231 = extract<55:48>(v7488)
  t232 = extract<47:40>(v7488)
  t233 = extract<39:32>(v7488)
  t234 = extract<31:24>(v7488)
  t235 = extract<23:16>(v7488)
  t236 = extract<15:8>(v7488)
  t237 = extract<63:56>(v7630)
  t238 = extract<55:48>(v7630)
  t239 = extract<47:40>(v7630)
  t240 = extract<39:32>(v7630)
  t241 = extract<31:24>(v7630)
  t242 = extract<23:16>(v7630)
  t243 = extract<15:8>(v7630)
  t244 = extract<63:56>(v7721)
  t245 = extract<55:48>(v7721)
  t246 = extract<47:40>(v7721)
  t247 = extract<39:32>(v7721)
  t248 = extract<31:24>(v7721)
  t249 = extract<23:16>(v7721)
  t250 = extract<15:8>(v7721)
  t251 = extract<63:56>(v7997)
  t252 = extract<55:48>(v7997)
  t253 = extract<47:40>(v7997)
  t254 = extract<39:32>(v7997)
  t255 = extract<31:24>(v7997)
  t256 = extract<23:16>(v7997)
  t257 = extract<15:8>(v7997)
  t258 = extract<63:56>(v8271)
  t259 = extract<55:48>(v8271)
  t260 = extract<47:40>(v8271)
  t261 = extract<39:32>(v8271)
  t262 = extract<31:24>(v8271)
  t263 = extract<23:16>(v8271)
  t264 = extract<15:8>(v8271)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419521ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14136e0a7: mov rbp, rsp
    rbp = v2770;

    // 0x14136e0b1: mov r15, r12
    r15 = v2673;

    // 0x14136e0bb: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14136e0c3: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x14136e0d2: mov rbx, qword ptr [r15 + 0x198]
    rbx = v2731;

    // 0x14136e0f1: mov rcx, r14
    rcx = v2838;

    // 0x14136e13e: sub rsi, rdi
    rsi = v2909;

    // 0x14136e148: add rdx, rdi
    rdx = v2925;

    // 0x14136e14b: mov rax, r15
    rax = v2792;

    // 0x14136e14e: mov rdi, qword ptr [r15]
    rdi = v2710;

    // 0x14136e15c: add rdx, rsi
    rdx = v2944;

    // 0x14136e15f: mov rsi, qword ptr [r15 + 8]
    rsi = v2048;

    // 0x14136e16a: mov rsi, qword ptr [r15 + 0x30]
    rsi = v2050;

    // 0x14136e180: mov rsi, qword ptr [r15 + 0x88]
    rsi = v2058;

    // 0x14136e18e: mov r15, qword ptr [r15 + 0xa8]
    r15 = v2315;

    // 0x14136e19c: mov rsi, qword ptr [rax + 0xe8]
    rsi = v2051;

    // 0x14136e1aa: mov rsi, qword ptr [rax + 0x150]
    rsi = v2403;

    // 0x14136e1b8: mov rsi, qword ptr [rax + 0x158]
    rsi = v2059;

    // 0x14136e1c3: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x14136e208: mov rsi, r14
    rsi = v3139;

    // 0x14136e236: add rdi, rsi
    rdi = v3169;

    // 0x14136e249: mov rsi, r14
    rsi = v3139;

    // 0x14136e271: add r8, rsi
    r8 = v3247;

    // 0x14136e284: mov rdx, rcx
    rdx = v2842;

    // 0x14136e297: mov rdx, r11
    rdx = v2805;

    // 0x14136e2ab: add r9, r10
    r9 = v3331;

    // 0x14136e2b2: sub r9, r8
    r9 = v3339;

    // 0x14136e2e8: add r8, rsi
    r8 = v3317;

    // 0x14136e307: mov rdi, r14
    rdi = v3139;

    // 0x14136e32f: add r8, r9
    r8 = v3483;

    // 0x14136e346: mov rdi, r14
    rdi = v3139;

    // 0x14136e36d: add rdi, r9
    rdi = v3553;

    // 0x14136e37d: mov r10, rcx
    r10 = v2842;

    // 0x14136e397: add r9, r11
    r9 = v3602;

    // 0x14136e39e: sub r9, rdi
    r9 = v3614;

    // 0x14136e3e4: add r8, r10
    r8 = v3679;

    // 0x14136e3e7: add rdi, rsi
    rdi = v3317;

    // 0x14136e3ee: mov rsi, rax
    rsi = v3128;

    // 0x14136e402: mov r8, rcx
    r8 = v2842;

    // 0x14136e422: mov r9, rcx
    r9 = v2842;

    // 0x14136e439: add rdx, rdi
    rdx = v3726;

    // 0x14136e440: mov r11, r12
    r11 = v2831;

    // 0x14136e44d: add rdi, r10
    rdi = v3800;

    // 0x14136e47a: add r8, r9
    r8 = v3857;

    // 0x14136e481: sub r8, rdi
    r8 = v3865;

    // 0x14136e495: add rdx, rdi
    rdx = v3895;

    // 0x14136e49c: mov r9, rsi
    r9 = v3711;

    // 0x14136e49f: add rdx, rax
    rdx = v3903;

    // 0x14136e4c1: mov rdx, r14
    rdx = v3139;

    // 0x14136e4e8: add rcx, rdi
    rcx = v3979;

    // 0x14136e4f8: mov rdx, r14
    rdx = v3139;

    // 0x14136e512: add rax, rdi
    rax = v4032;

    // 0x14136e519: sub rax, rcx
    rax = v4040;

    // 0x14136e51c: mov rsi, rcx
    rsi = v4048;

    // 0x14136e540: mov rdx, r14
    rdx = v3139;

    // 0x14136e567: add rcx, rdi
    rcx = v4122;

    // 0x14136e577: mov rdx, r14
    rdx = v3139;

    // 0x14136e591: add rax, rdi
    rax = v4175;

    // 0x14136e598: sub rax, rcx
    rax = v4183;

    // 0x14136e59b: mov r10, rcx
    r10 = v4191;

    // 0x14136e5bc: mov rdx, r14
    rdx = v3139;

    // 0x14136e5e3: add rcx, rdi
    rcx = v4265;

    // 0x14136e5f3: mov rdx, r14
    rdx = v3139;

    // 0x14136e60d: add rax, rdi
    rax = v4318;

    // 0x14136e610: mov rdx, rcx
    rdx = v4277;

    // 0x14136e617: sub rax, rdx
    rax = v4326;

    // 0x14136e61a: mov r12, rdx
    r12 = v4336;

    // 0x14136e63b: mov rax, r14
    rax = v3139;

    // 0x14136e662: add rax, rdi
    rax = v4410;

    // 0x14136e672: mov rdi, r14
    rdi = v3139;

    // 0x14136e68c: add rdx, r8
    rdx = v4459;

    // 0x14136e696: add rsi, rdi
    rsi = v4479;

    // 0x14136e69d: add r10, rdi
    r10 = v4479;

    // 0x14136e6a4: add r12, rdi
    r12 = v4479;

    // 0x14136e6ab: mov rcx, r13
    rcx = v2897;

    // 0x14136e6b9: add rdi, rax
    rdi = v4479;

    // 0x14136e6c3: sub rdx, rax
    rdx = v4471;

    // 0x14136e6d7: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3031;

    // 0x14136e6de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3247;

    // 0x14136e6e5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3169;

    // 0x14136e717: mov rdx, rsi
    rdx = v4607;

    // 0x14136e724: mov rax, rdi
    rax = v4617;

    // 0x14136e740: add rax, rdx
    rax = v4679;

    // 0x14136e754: mov rdx, r14
    rdx = v3139;

    // 0x14136e774: mov rsi, r14
    rsi = v3139;

    // 0x14136e78b: add r8, rax
    r8 = v4750;

    // 0x14136e7a0: add rax, rdi
    rax = v4833;

    // 0x14136e7cd: add rdx, rsi
    rdx = v4890;

    // 0x14136e7d4: sub rdx, rax
    rdx = v4898;

    // 0x14136e7e7: add r8, rax
    r8 = v4928;

    // 0x14136e7ea: mov r14, r9
    r14 = v3915;

    // 0x14136e7f1: add r8, rcx
    r8 = v4936;

    // 0x14136e800: mov r15, qword ptr [rbp - 0x98]
    r15 = v3098;

    // 0x14136e807: mov rdi, r15
    rdi = v4971;

    // 0x14136e80d: mov r9, r15
    r9 = v4971;

    // 0x14136e81e: mov rax, r13
    rax = v4998;

    // 0x14136e82c: mov r8, r10
    r8 = v5011;

    // 0x14136e841: mov r11, r8
    r11 = v5039;

    // 0x14136e851: mov rax, r8
    rax = v5049;

    // 0x14136e85a: mov rsi, r8
    rsi = v5049;

    // 0x14136e860: mov r12, qword ptr [rbp - 0x90]
    r12 = v4064;

    // 0x14136e877: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4607;

    // 0x14136e87e: shr rdx, cl
    rdx = v5120;

    // 0x14136e881: mov rax, qword ptr [rbp - 0x20]
    rax = v4207;

    // 0x14136e895: mov rax, qword ptr [rbp - 0x38]
    rax = v4617;

    // 0x14136e8a4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4352;

    // 0x14136e8be: add rax, rdx
    rax = v5122;

    // 0x14136e8c1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4584;

    // 0x14136e93c: mov rdi, r14
    rdi = v5268;

    // 0x14136e94c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3927;

    // 0x14136e950: mov r15, qword ptr [rbp - 0x70]
    r15 = v4481;

    // 0x14136e95e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3070;

    // 0x14136e962: mov r9, qword ptr [rbp - 0x20]
    r9 = v5131;

    // 0x14136e966: mov r10, qword ptr [rbp - 0x78]
    r10 = v4500;

    // 0x14136e9b3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5196;

    // 0x14136e9b7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4519;

    // 0x14136e9cc: or rdi, rcx
    rdi = v5539;

    // 0x14136e9d9: mov r14, qword ptr [rbp - 0x40]
    r14 = v2820;

    // 0x14136e9ed: mov rax, qword ptr [rbp - 0x58]
    rax = v2805;

    // 0x14136e9f1: sub rax, rdi
    rax = v5630;

    // 0x14136ea0e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2897;

    // 0x14136ea19: sub rdx, rcx
    rdx = v5668;

    // 0x14136ea37: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2807;

    // 0x14136ea3e: mov rsi, r13
    rsi = v5704;

    // 0x14136ea41: xor rsi, rdx
    rsi = v5702;

    // 0x14136ea48: mov rcx, rsi
    rcx = v5715;

    // 0x14136ea4f: mov rdi, rsi
    rdi = v5715;

    // 0x14136ea5e: add r8, rax
    r8 = v5700;

    // 0x14136ea6c: mov r10, rdi
    r10 = v5774;

    // 0x14136ea79: mov rsi, r13
    rsi = v5704;

    // 0x14136ea7c: xor rsi, rdx
    rsi = v5780;

    // 0x14136ea83: mov rcx, rsi
    rcx = v5791;

    // 0x14136ea8a: mov rax, rsi
    rax = v5791;

    // 0x14136ea91: shr rax, cl
    rax = v5806;

    // 0x14136ea9e: mov r8, r13
    r8 = v5704;

    // 0x14136eaa1: xor r8, rdi
    r8 = v5820;

    // 0x14136eaa8: mov rcx, r8
    rcx = v5831;

    // 0x14136eaaf: mov r9, r8
    r9 = v5831;

    // 0x14136ead7: mov r8, rcx
    r8 = v5891;

    // 0x14136eae8: mov rsi, r13
    rsi = v5704;

    // 0x14136eaeb: xor rsi, rdx
    rsi = v5911;

    // 0x14136eaf2: mov rcx, rsi
    rcx = v5922;

    // 0x14136eaf9: mov rdi, rsi
    rdi = v5922;

    // 0x14136eb1a: mov rsi, rcx
    rsi = v5971;

    // 0x14136eb34: mov r15, qword ptr [rbp - 0x30]
    r15 = v3798;

    // 0x14136eb54: add rdx, r15
    rdx = v6009;

    // 0x14136eb5a: mov r9, r12
    r9 = v5676;

    // 0x14136eb6f: sub r15, rdx
    r15 = v6005;

    // 0x14136eb86: add r12, r15
    r12 = v6082;

    // 0x14136eb8c: mov rcx, r8
    rcx = v5898;

    // 0x14136eb9f: mov r8, r13
    r8 = v5704;

    // 0x14136eba2: xor r8, rsi
    r8 = v6111;

    // 0x14136eba9: mov rcx, r8
    rcx = v6122;

    // 0x14136ebb0: mov r10, r8
    r10 = v6122;

    // 0x14136ebba: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4555;

    // 0x14136ebc1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4729;

    // 0x14136ebc5: mov r14, qword ptr [rbp - 0x10]
    r14 = v5244;

    // 0x14136ebfb: mov r14, rcx
    r14 = v6219;

    // 0x14136ec0c: mov rax, r13
    rax = v5704;

    // 0x14136ec0f: xor rax, rdi
    rax = v6239;

    // 0x14136ec16: mov rcx, rax
    rcx = v6250;

    // 0x14136ec1d: mov r10, rax
    r10 = v6250;

    // 0x14136ec34: mov r8, r13
    r8 = v5704;

    // 0x14136ec37: xor r8, rsi
    r8 = v6286;

    // 0x14136ec3e: mov rcx, r8
    rcx = v6297;

    // 0x14136ec45: mov rdx, r8
    rdx = v6297;

    // 0x14136ec5e: mov rax, r9
    rax = v6021;

    // 0x14136ec6b: sub r15, r12
    r15 = v6056;

    // 0x14136ec78: lea r9, [r15 + rcx]
    r9 = v6375;

    // 0x14136ec80: mov rax, qword ptr [rbp - 0x40]
    rax = v2820;

    // 0x14136ec86: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4944;

    // 0x14136ec8d: mov r11, r15
    r11 = v6367;

    // 0x14136ec90: sub r11, r9
    r11 = v6396;

    // 0x14136ec9d: add rsi, r11
    rsi = v6406;

    // 0x14136eccc: mov rax, r13
    rax = v5704;

    // 0x14136eccf: xor rax, r10
    rax = v6459;

    // 0x14136ecd6: mov rcx, rax
    rcx = v6470;

    // 0x14136ecdd: mov r14, rax
    r14 = v6470;

    // 0x14136ed12: mov rax, r13
    rax = v5704;

    // 0x14136ed15: xor rax, rdi
    rax = v6543;

    // 0x14136ed1c: mov rcx, rax
    rcx = v6554;

    // 0x14136ed23: mov r14, rax
    r14 = v6554;

    // 0x14136ed52: mov r8, rax
    r8 = v6622;

    // 0x14136ed5f: xor r13, rax
    r13 = v6631;

    // 0x14136ed66: mov rcx, r13
    rcx = v6640;

    // 0x14136ed6d: mov r10, r13
    r10 = v6640;

    // 0x14136ed88: add r15, r10
    r15 = v6680;

    // 0x14136ed8b: sub r15, r9
    r15 = v6698;

    // 0x14136ed8e: sub r15, rsi
    r15 = v6706;

    // 0x14136eda2: mov r14, r8
    r14 = v6629;

    // 0x14136eda9: sub r11, rsi
    r11 = v6398;

    // 0x14136edac: sub r11, rax
    r11 = v6749;

    // 0x14136edb9: add r11, rcx
    r11 = v6765;

    // 0x14136edbc: add rbx, qword ptr [rbp - 0xd0]
    rbx = v2954;

    // 0x14136edc3: add rbx, qword ptr [rbp - 0xf8]
    rbx = v6775;

    // 0x14136edca: add rbx, r12
    rbx = v6783;

    // 0x14136edcd: add rbx, r9
    rbx = v6791;

    // 0x14136edd0: add rbx, rsi
    rbx = v6799;

    // 0x14136edd3: add rbx, rax
    rbx = v6807;

    // 0x14136ede3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3798;

    // 0x14136ede7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4944;

    // 0x14136edf4: mov r10, rdx
    r10 = v6844;

    // 0x14136edfb: add rax, r11
    rax = v6825;

    // 0x14136ee02: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2979;

    // 0x14136ee09: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3927;

    // 0x14136ee0d: sub r12, rdi
    r12 = v6882;

    // 0x14136ee10: mov rax, r12
    rax = v6886;

    // 0x14136ee17: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3031;

    // 0x14136ee1e: sub rdx, rdi
    rdx = v6900;

    // 0x14136ee2b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2820;

    // 0x14136ee35: sub rcx, rax
    rcx = v6921;

    // 0x14136ee45: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6219;

    // 0x14136ee49: or rcx, qword ptr [rbp - 0x20]
    rcx = v6023;

    // 0x14136ee5c: add rdi, r8
    rdi = v6971;

    // 0x14136ee5f: sub r12, r8
    r12 = v6886;

    // 0x14136ee72: sub r8, rax
    r8 = v6998;

    // 0x14136ee75: sub r8, rsi
    r8 = v7006;

    // 0x14136ee78: mov rax, r12
    rax = v6981;

    // 0x14136ee80: sub r8, rax
    r8 = v7014;

    // 0x14136ee90: add rdi, rax
    rdi = v7024;

    // 0x14136ee93: sub r12, rax
    r12 = v6981;

    // 0x14136ee9b: add rdi, rdx
    rdi = v7062;

    // 0x14136ee9e: sub r12, rdx
    r12 = v7054;

    // 0x14136eea1: or r14, r10
    r14 = v6850;

    // 0x14136eeac: add r12, rdi
    r12 = v7066;

    // 0x14136eeb5: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3018;

    // 0x14136eebc: mov r11d, r13d
    r11 = t1;

    // 0x14136eebf: and r11d, r8d
    r11 = t2;

    // 0x14136eec8: mov eax, r13d
    rax = t3;

    // 0x14136eecb: and eax, r14d
    rax = t4;

    // 0x14136eece: add eax, eax
    rax = t5;

    // 0x14136eed0: add r14d, r13d
    r14 = t6;

    // 0x14136eed3: and r14d, r8d
    r14 = t7;

    // 0x14136eed6: neg eax
    rax = t8;

    // 0x14136eed8: lea edx, [rax + r13]
    rdx = t9;

    // 0x14136eedc: add edx, 0x8b0493
    rdx = t10;

    // 0x14136eee2: and edx, r8d
    rdx = t11;

    // 0x14136eee5: mov rax, r13
    rax = v7114;

    // 0x14136eee8: shr rax, 0x19
    rax = t12;

    // 0x14136eeec: mov esi, eax
    rsi = t13;

    // 0x14136eeee: and esi, r8d
    rsi = t14;

    // 0x14136eef1: mov r9, r13
    r9 = v7114;

    // 0x14136eef4: shr r9, 0x18
    r9 = t15;

    // 0x14136eef8: and r9d, 0xda75f6
    r9 = t16;

    // 0x14136ef05: seta r10b
    r10 = t17;

    // 0x14136ef13: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4950;

    // 0x14136ef1a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5748;

    // 0x14136ef25: adc eax, 0x16d3afb
    rax = t18;

    // 0x14136ef2a: mov r11d, eax
    r11 = t18;

    // 0x14136ef2d: sub r11d, r9d
    r11 = t19;

    // 0x14136ef30: sub r11d, r10d
    r11 = t20;

    // 0x14136ef33: mov r14d, r11d
    r14 = t20;

    // 0x14136ef36: shl r11, 0x19
    r11 = t21;

    // 0x14136ef3a: or rdx, r11
    rdx = t22;

    // 0x14136ef3d: and r14d, r8d
    r14 = t23;

    // 0x14136ef40: and eax, r8d
    rax = t24;

    // 0x14136ef43: mov r11, r13
    r11 = v7114;

    // 0x14136ef46: mov r8, r13
    r8 = v7114;

    // 0x14136ef49: shr r8, 0x32
    r8 = t25;

    // 0x14136ef4d: shr r11, 0x31
    r11 = t26;

    // 0x14136ef51: and r11d, 0x2ed9
    r11 = t27;

    // 0x14136ef58: mov r15, r11
    r15 = v7354;

    // 0x14136ef61: seta r11b
    r11 = t28;

    // 0x14136ef65: or r9d, r10d
    r9 = t29;

    // 0x14136ef68: neg r9d
    r9 = t30;

    // 0x14136ef75: sete r14b
    r14 = t31;

    // 0x14136ef79: and r14d, r10d
    r14 = t32;

    // 0x14136ef7c: or r14d, r11d
    r14 = t33;

    // 0x14136ef7f: add r14d, r15d
    r14 = t34;

    // 0x14136ef84: adc r8w, 0
    r8 = t35;

    // 0x14136ef89: sub r8d, r14d
    r8 = t36;

    // 0x14136ef96: and rcx, rdx
    rcx = t37;

    // 0x14136ef99: add r8d, 0x176c
    r8 = t38;

    // 0x14136efa0: shl r8, 0x32
    r8 = t39;

    // 0x14136efa4: or rcx, r8
    rcx = t40;

    // 0x14136efa7: mov rax, qword ptr [rbp - 0x100]
    rax = v6195;

    // 0x14136efb8: mov r9b, byte ptr [rbp - 1]
    r9 = t41;

    // 0x14136efc3: mov r13, qword ptr [rbp - 0x110]
    r13 = v2673;

    // 0x14136efca: mov rax, qword ptr [rbp - 0x28]
    rax = v6863;

    // 0x14136efd6: mov rax, r13
    rax = v7524;

    // 0x14136efdd: mov r13, qword ptr [rbp - 0x30]
    r13 = v3798;

    // 0x14136efe1: mov r8, r13
    r8 = v7554;

    // 0x14136efe4: mov r15, qword ptr [rbp - 0x128]
    r15 = v3057;

    // 0x14136f011: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6354;

    // 0x14136f01b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2992;

    // 0x14136f029: sub r14, rcx
    r14 = t42;

    // 0x14136f030: mov r10, r14
    r10 = v7614;

    // 0x14136f033: imul r10, r8
    r10 = v7624;

    // 0x14136f037: add rdx, r15
    rdx = v7558;

    // 0x14136f041: mov r9, rsi
    r9 = v7572;

    // 0x14136f044: sub r9, r15
    r9 = t43;

    // 0x14136f047: mov r11, r15
    r11 = v7558;

    // 0x14136f04a: sub r11, rcx
    r11 = t44;

    // 0x14136f04d: sub r11, r10
    r11 = t45;

    // 0x14136f050: sub r14, r10
    r14 = t46;

    // 0x14136f053: add r10, rcx
    r10 = t47;

    // 0x14136f056: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6416;

    // 0x14136f05e: add r10, r11
    r10 = v7685;

    // 0x14136f061: sub r14, r11
    r14 = v7677;

    // 0x14136f064: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7082;

    // 0x14136f06c: add r14, r10
    r14 = v7699;

    // 0x14136f073: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3005;

    // 0x14136f07a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4627;

    // 0x14136f091: mov r11, r8
    r11 = v7622;

    // 0x14136f094: imul r11, r14
    r11 = v7754;

    // 0x14136f09b: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4699;

    // 0x14136f0ac: sub r14, r15
    r14 = v7754;

    // 0x14136f0b9: add r11, r15
    r11 = v7814;

    // 0x14136f0c0: mov rdi, rdx
    rdi = v7715;

    // 0x14136f0c3: add r11, r14
    r11 = v7822;

    // 0x14136f0c6: mov rbx, rax
    rbx = v7550;

    // 0x14136f0d7: mov rax, qword ptr [rbp - 0x40]
    rax = v2820;

    // 0x14136f0de: mov r12, qword ptr [rbp - 0x58]
    r12 = v2805;

    // 0x14136f0e2: mov r11, qword ptr [rbp - 0x130]
    r11 = v3044;

    // 0x14136f0e9: sub r11, r12
    r11 = t48;

    // 0x14136f0ec: sub r11, r10
    r11 = t49;

    // 0x14136f0ef: mov r14, r11
    r14 = v7880;

    // 0x14136f0fc: add r11, r14
    r11 = t50;

    // 0x14136f0ff: imul r8, r11
    r8 = v7892;

    // 0x14136f113: sub r14, r8
    r14 = t51;

    // 0x14136f120: add r15, r14
    r15 = t52;

    // 0x14136f123: sub r11, r8
    r11 = t53;

    // 0x14136f129: add r10, r8
    r10 = t54;

    // 0x14136f130: sub r11, r15
    r11 = v7939;

    // 0x14136f133: add r10, r15
    r10 = v7955;

    // 0x14136f140: add r8, r10
    r8 = t55;

    // 0x14136f147: add r8, r11
    r8 = v7985;

    // 0x14136f151: mov r12, rbx
    r12 = v7844;

    // 0x14136f154: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2807;

    // 0x14136f15b: mov r15, qword ptr [rbp - 0x98]
    r15 = v5602;

    // 0x14136f162: sub r11, r15
    r11 = v8018;

    // 0x14136f165: mov r8, r11
    r8 = v8022;

    // 0x14136f16c: add r15, r8
    r15 = v8032;

    // 0x14136f16f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5122;

    // 0x14136f176: sub r10, r15
    r10 = v8044;

    // 0x14136f179: mov rax, qword ptr [rbp - 0xa0]
    rax = v6949;

    // 0x14136f184: add r8, r10
    r8 = v8056;

    // 0x14136f187: sub r11, r8
    r11 = v8022;

    // 0x14136f18a: mov r14, qword ptr [rbp - 0x38]
    r14 = v5165;

    // 0x14136f18e: sub r14, r15
    r14 = v8076;

    // 0x14136f195: sub r14, r10
    r14 = v8078;

    // 0x14136f198: mov r10, r11
    r10 = v8068;

    // 0x14136f19b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6354;

    // 0x14136f1a3: add r8, r10
    r8 = v8100;

    // 0x14136f1a6: sub r14, r10
    r14 = v8088;

    // 0x14136f1a9: sub r11, r10
    r11 = v8068;

    // 0x14136f1b0: mov rdx, rcx
    rdx = v7693;

    // 0x14136f1b3: add r8, r14
    r8 = v8128;

    // 0x14136f1b6: sub r11, r14
    r11 = v8120;

    // 0x14136f1bd: mov r15, rdi
    r15 = v7834;

    // 0x14136f1c0: add r11, r8
    r11 = v8134;

    // 0x14136f1cb: mov r13, r12
    r13 = v8016;

    // 0x14136f1ce: add r9, qword ptr [rbp - 0xa8]
    r9 = t56;

    // 0x14136f1d9: mov rcx, rax
    rcx = v8054;

    // 0x14136f1dc: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7630;

    // 0x14136f1e3: add r10, r9
    r10 = v8191;

    // 0x14136f1e6: sub rsi, r9
    rsi = v7572;

    // 0x14136f201: mov r9, rdi
    r9 = v7834;

    // 0x14136f204: or r9, rbx
    r9 = v8098;

    // 0x14136f207: mov rdi, rbx
    rdi = v8098;

    // 0x14136f20a: mov r12, qword ptr [rbp - 0x18]
    r12 = v6219;

    // 0x14136f21c: sub r8, rax
    r8 = v8244;

    // 0x14136f223: mov rbx, rdx
    rbx = v8132;

    // 0x14136f226: or r9, rdx
    r9 = v8132;

    // 0x14136f22d: add rsi, r10
    rsi = v8193;

    // 0x14136f245: mov r9, qword ptr [rbp - 0x148]
    r9 = v3083;

    // 0x14136f24c: sub r9, rdx
    r9 = t57;

    // 0x14136f259: add rsi, r9
    rsi = t58;

    // 0x14136f25c: mov r9, rsi
    r9 = v8311;

    // 0x14136f264: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3031;

    // 0x14136f26e: mov r10, qword ptr [rbp - 0x138]
    r10 = v3505;

    // 0x14136f278: sub r10, r9
    r10 = v8337;

    // 0x14136f27b: mov r14, r10
    r14 = v8345;

    // 0x14136f296: sub r11, r9
    r11 = v8369;

    // 0x14136f29d: sub r11, r10
    r11 = v8377;

    // 0x14136f2a0: sub rsi, rcx
    rsi = v8311;

    // 0x14136f2a3: mov r9, rsi
    r9 = v8395;

    // 0x14136f2aa: sub r11, r9
    r11 = v8387;

    // 0x14136f2ba: add rdx, rcx
    rdx = v8292;

    // 0x14136f2bd: sub rsi, r9
    rsi = v8395;

    // 0x14136f2c0: add rdx, r9
    rdx = v8427;

    // 0x14136f2c7: sub rsi, r10
    rsi = v8435;

    // 0x14136f2ca: add rdx, r10
    rdx = v8443;

    // 0x14136f2de: add rcx, rsi
    rcx = v8481;

    // 0x14136f2f2: add rcx, rax
    rcx = v8504;

    // 0x14136f2f5: add rcx, r8
    rcx = v8506;

    // 0x14136f30d: mov r10, rdi
    r10 = v8236;

    // 0x14136f31a: add rcx, rax
    rcx = v8541;

    // 0x14136f33b: mov r14, qword ptr [rbp - 0x30]
    r14 = v3798;

    // 0x14136f35b: add rdx, r14
    rdx = v8587;

    // 0x14136f363: sub r14, rdx
    r14 = v8583;

    // 0x14136f370: add rsi, r14
    rsi = v8609;

    // 0x14136f377: sub r14, rsi
    r14 = v8601;

    // 0x14136f384: lea r8, [r14 + r9]
    r8 = v8631;

    // 0x14136f39a: sub rax, rcx
    rax = v8535;

    // 0x14136f39d: add rax, r11
    rax = v8639;

    // 0x14136f3a5: add r10, qword ptr [rbp - 0xd0]
    r10 = v2954;

    // 0x14136f3ac: add r10, rcx
    r10 = v8665;

    // 0x14136f3bc: add rcx, rax
    rcx = v8683;

    // 0x14136f3c6: sub r14, r8
    r14 = v8623;

    // 0x14136f3d3: add rax, r14
    rax = v8718;

    // 0x14136f3da: sub r14, rax
    r14 = v8710;

    // 0x14136f3dd: add r14, r9
    r14 = v8631;

    // 0x14136f3e4: mov rcx, rdi
    rcx = v8577;

    // 0x14136f3e7: add rcx, qword ptr [rbp - 0x58]
    rcx = v2805;

    // 0x14136f3eb: add rcx, rdx
    rcx = v8754;

    // 0x14136f3ee: add rcx, rsi
    rcx = v8762;

    // 0x14136f3f1: add rcx, r8
    rcx = v8770;

    // 0x14136f3f4: add rcx, rax
    rcx = v8778;

    // 0x14136f3f7: add rcx, r14
    rcx = v8786;

    // 0x14136f40b: mov r12, r13
    r12 = v8175;

    // 0x14136f415: pop rbp
    rbp = v2057;

    // 0x1403a6099: mov rsp, r12
    rsp = v8820;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7104;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7721;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7836;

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
    r9 = v7997;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8156;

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
    rbx = v8271;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8485;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a60a9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t59;
    *(uint8_t*)0x7fff001fee4e = t60;
    *(uint8_t*)0x7fff001fee4d = t61;
    *(uint8_t*)0x7fff001fee4c = t62;
    *(uint8_t*)0x7fff001fee4b = t63;
    *(uint8_t*)0x7fff001fee4a = t64;
    *(uint8_t*)0x7fff001fee49 = t65;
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
    *(uint8_t*)0x7fff001fee77 = t66;
    *(uint8_t*)0x7fff001fee76 = t67;
    *(uint8_t*)0x7fff001fee75 = t68;
    *(uint8_t*)0x7fff001fee74 = t69;
    *(uint8_t*)0x7fff001fee73 = t70;
    *(uint8_t*)0x7fff001fee72 = t71;
    *(uint8_t*)0x7fff001fee71 = t72;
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
    *(uint8_t*)0x7fff001fee97 = t73;
    *(uint8_t*)0x7fff001fee96 = t74;
    *(uint8_t*)0x7fff001fee95 = t75;
    *(uint8_t*)0x7fff001fee94 = t76;
    *(uint8_t*)0x7fff001fee93 = t77;
    *(uint8_t*)0x7fff001fee92 = t78;
    *(uint8_t*)0x7fff001fee91 = t79;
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
    *(uint8_t*)0x7fff001feecf = t80;
    *(uint8_t*)0x7fff001feece = t81;
    *(uint8_t*)0x7fff001feecd = t82;
    *(uint8_t*)0x7fff001feecc = t83;
    *(uint8_t*)0x7fff001feecb = t84;
    *(uint8_t*)0x7fff001feeca = t85;
    *(uint8_t*)0x7fff001feec9 = t86;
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
    *(uint8_t*)0x7fff001fee27 = t87;
    *(uint8_t*)0x7fff001fee26 = t88;
    *(uint8_t*)0x7fff001fee25 = t89;
    *(uint8_t*)0x7fff001fee24 = t90;
    *(uint8_t*)0x7fff001fee23 = t91;
    *(uint8_t*)0x7fff001fee22 = t92;
    *(uint8_t*)0x7fff001fee21 = t93;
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
    *(uint8_t*)0x7fff001fef2f = t94;
    *(uint8_t*)0x7fff001fef2e = t95;
    *(uint8_t*)0x7fff001fef2d = t96;
    *(uint8_t*)0x7fff001fef2c = t97;
    *(uint8_t*)0x7fff001fef2b = t98;
    *(uint8_t*)0x7fff001fef2a = t99;
    *(uint8_t*)0x7fff001fef29 = t100;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t101;
    *(uint8_t*)0x7fff001fef3e = t102;
    *(uint8_t*)0x7fff001fef3d = t103;
    *(uint8_t*)0x7fff001fef3c = t104;
    *(uint8_t*)0x7fff001fef3b = t105;
    *(uint8_t*)0x7fff001fef3a = t106;
    *(uint8_t*)0x7fff001fef39 = t107;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t108;
    *(uint8_t*)0x7fff001fef46 = t109;
    *(uint8_t*)0x7fff001fef45 = t110;
    *(uint8_t*)0x7fff001fef44 = t111;
    *(uint8_t*)0x7fff001fef43 = t112;
    *(uint8_t*)0x7fff001fef42 = t113;
    *(uint8_t*)0x7fff001fef41 = t114;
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
    *(uint8_t*)0x7fff001fef67 = t115;
    *(uint8_t*)0x7fff001fef66 = t116;
    *(uint8_t*)0x7fff001fef65 = t117;
    *(uint8_t*)0x7fff001fef64 = t118;
    *(uint8_t*)0x7fff001fef63 = t119;
    *(uint8_t*)0x7fff001fef62 = t120;
    *(uint8_t*)0x7fff001fef61 = t121;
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
    *(uint8_t*)0x7fff001fef97 = t122;
    *(uint8_t*)0x7fff001fef96 = t123;
    *(uint8_t*)0x7fff001fef95 = t124;
    *(uint8_t*)0x7fff001fef94 = t125;
    *(uint8_t*)0x7fff001fef93 = t126;
    *(uint8_t*)0x7fff001fef92 = t127;
    *(uint8_t*)0x7fff001fef91 = t128;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t129;
    *(uint8_t*)0x7fff001fef9e = t130;
    *(uint8_t*)0x7fff001fef9d = t131;
    *(uint8_t*)0x7fff001fef9c = t132;
    *(uint8_t*)0x7fff001fef9b = t133;
    *(uint8_t*)0x7fff001fef9a = t134;
    *(uint8_t*)0x7fff001fef99 = t135;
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
    *(uint8_t*)0x7fff001fefb7 = t136;
    *(uint8_t*)0x7fff001fefb6 = t137;
    *(uint8_t*)0x7fff001fefb5 = t138;
    *(uint8_t*)0x7fff001fefb4 = t139;
    *(uint8_t*)0x7fff001fefb3 = t140;
    *(uint8_t*)0x7fff001fefb2 = t141;
    *(uint8_t*)0x7fff001fefb1 = t142;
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

    // 0x14047a6f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419521bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419521d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14136e0a6: push rbp
    *(uint8_t*)0x7fff001fee37 = t115;
    *(uint8_t*)0x7fff001fee36 = t116;
    *(uint8_t*)0x7fff001fee35 = t117;
    *(uint8_t*)0x7fff001fee34 = t118;
    *(uint8_t*)0x7fff001fee33 = t119;
    *(uint8_t*)0x7fff001fee32 = t120;
    *(uint8_t*)0x7fff001fee31 = t121;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14136e0b4: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14136e0cb: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2807;

    // 0x14136e116: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xfcc0aaf565179079;

    // 0x14136e119: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14136e12a: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xfcc0aaf56517907a;

    // 0x14136e144: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14136e151: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xa1;
    *(uint8_t*)0x7fff001fed66 = 0xc3;
    *(uint8_t*)0x7fff001fed65 = 0x91;
    *(uint8_t*)0x7fff001fed64 = 0xa5;
    *(uint8_t*)0x7fff001fed63 = 0x8e;
    *(uint8_t*)0x7fff001fed62 = 0x1d;
    *(uint8_t*)0x7fff001fed61 = 0xab;
    *(uint64_t*)0x7fff001fed60 = v2954;

    // 0x14136e163: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t143;
    *(uint8_t*)0x7fff001fed96 = t144;
    *(uint8_t*)0x7fff001fed95 = t145;
    *(uint8_t*)0x7fff001fed94 = t146;
    *(uint8_t*)0x7fff001fed93 = t147;
    *(uint8_t*)0x7fff001fed92 = t148;
    *(uint8_t*)0x7fff001fed91 = t149;
    *(uint64_t*)0x7fff001fed90 = v2979;

    // 0x14136e16e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t150;
    *(uint8_t*)0x7fff001fed86 = t151;
    *(uint8_t*)0x7fff001fed85 = t152;
    *(uint8_t*)0x7fff001fed84 = t153;
    *(uint8_t*)0x7fff001fed83 = t154;
    *(uint8_t*)0x7fff001fed82 = t155;
    *(uint8_t*)0x7fff001fed81 = t156;
    *(uint64_t*)0x7fff001fed80 = v2992;

    // 0x14136e179: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3005;

    // 0x14136e187: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t157;
    *(uint8_t*)0x7fff001fed8e = t158;
    *(uint8_t*)0x7fff001fed8d = t159;
    *(uint8_t*)0x7fff001fed8c = t160;
    *(uint8_t*)0x7fff001fed8b = t161;
    *(uint8_t*)0x7fff001fed8a = t162;
    *(uint8_t*)0x7fff001fed89 = t163;
    *(uint64_t*)0x7fff001fed88 = v3018;

    // 0x14136e195: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v3031;

    // 0x14136e1a3: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t164;
    *(uint8_t*)0x7fff001fed06 = t165;
    *(uint8_t*)0x7fff001fed05 = t166;
    *(uint8_t*)0x7fff001fed04 = t167;
    *(uint8_t*)0x7fff001fed03 = t168;
    *(uint8_t*)0x7fff001fed02 = t169;
    *(uint8_t*)0x7fff001fed01 = t170;
    *(uint64_t*)0x7fff001fed00 = v3044;

    // 0x14136e1b1: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t171;
    *(uint8_t*)0x7fff001fed0e = t172;
    *(uint8_t*)0x7fff001fed0d = t173;
    *(uint8_t*)0x7fff001fed0c = t174;
    *(uint8_t*)0x7fff001fed0b = t175;
    *(uint8_t*)0x7fff001fed0a = t176;
    *(uint8_t*)0x7fff001fed09 = t177;
    *(uint64_t*)0x7fff001fed08 = v3057;

    // 0x14136e1bf: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t178;
    *(uint8_t*)0x7fff001fedee = t179;
    *(uint8_t*)0x7fff001feded = t180;
    *(uint8_t*)0x7fff001fedec = t181;
    *(uint8_t*)0x7fff001fedeb = t182;
    *(uint8_t*)0x7fff001fedea = t183;
    *(uint8_t*)0x7fff001fede9 = t184;
    *(uint64_t*)0x7fff001fede8 = v3070;

    // 0x14136e1ca: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t185;
    *(uint8_t*)0x7fff001fecee = t186;
    *(uint8_t*)0x7fff001feced = t187;
    *(uint8_t*)0x7fff001fecec = t188;
    *(uint8_t*)0x7fff001feceb = t189;
    *(uint8_t*)0x7fff001fecea = t190;
    *(uint8_t*)0x7fff001fece9 = t191;
    *(uint64_t*)0x7fff001fece8 = v3083;

    // 0x14136e1df: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3098;

    // 0x14136e1f2: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe50e48e3951dee5e;

    // 0x14136e228: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3169;

    // 0x14136e269: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3247;

    // 0x14136e2ef: mov dword ptr [r10 + r8], edi
    *(uint32_t*)0x7fff001fed48 = 0x74fbeec;

    // 0x14136e300: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xd2;
    *(uint8_t*)0x7fff001fecf6 = 0xfd;
    *(uint8_t*)0x7fff001fecf5 = 0xa9;
    *(uint8_t*)0x7fff001fecf4 = 0x9b;
    *(uint8_t*)0x7fff001fecf3 = 0x21;
    *(uint8_t*)0x7fff001fecf2 = 0x65;
    *(uint8_t*)0x7fff001fecf1 = 0x97;
    *(uint64_t*)0x7fff001fecf0 = v3441;

    // 0x14136e33f: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x1a;
    *(uint8_t*)0x7fff001fecfe = 0x96;
    *(uint8_t*)0x7fff001fecfd = 0xfa;
    *(uint8_t*)0x7fff001fecfc = 0xcc;
    *(uint8_t*)0x7fff001fecfb = 0x9b;
    *(uint8_t*)0x7fff001fecfa = 0x5;
    *(uint8_t*)0x7fff001fecf9 = 0x21;
    *(uint64_t*)0x7fff001fecf8 = v3505;

    // 0x14136e3f1: mov qword ptr [rdx + rdi], r8
    *(uint64_t*)0x7fff001fed48 = v3691;

    // 0x14136e4b0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3927;

    // 0x14136e52c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4064;

    // 0x14136e5ab: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4207;

    // 0x14136e62a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4352;

    // 0x14136e699: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4481;

    // 0x14136e6a0: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4500;

    // 0x14136e6a7: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4519;

    // 0x14136e6ae: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2897;

    // 0x14136e6bc: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4555;

    // 0x14136e6d3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4584;

    // 0x14136e6fc: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x53;
    *(uint8_t*)0x7fff001fed1e = 0xd1;
    *(uint8_t*)0x7fff001fed1d = 0x56;
    *(uint8_t*)0x7fff001fed1c = 0x85;
    *(uint8_t*)0x7fff001fed1b = 0xae;
    *(uint8_t*)0x7fff001fed1a = 0xb0;
    *(uint8_t*)0x7fff001fed19 = 0xe7;
    *(uint64_t*)0x7fff001fed18 = v4627;

    // 0x14136e710: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xa8;
    *(uint8_t*)0x7fff001fed16 = 0xdc;
    *(uint8_t*)0x7fff001fed15 = 0x3d;
    *(uint8_t*)0x7fff001fed14 = 0x72;
    *(uint8_t*)0x7fff001fed13 = 0x16;
    *(uint8_t*)0x7fff001fed12 = 0xd0;
    *(uint8_t*)0x7fff001fed11 = 0x41;
    *(uint64_t*)0x7fff001fed10 = v4647;

    // 0x14136e71a: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4607;

    // 0x14136e727: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4617;

    // 0x14136e732: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v4699;

    // 0x14136e743: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4729;

    // 0x14136e792: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3798;

    // 0x14136e7f4: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x15;
    *(uint8_t*)0x7fff001fed2e = 0xda;
    *(uint8_t*)0x7fff001fed2d = 0x3d;
    *(uint8_t*)0x7fff001fed2c = 0xeb;
    *(uint8_t*)0x7fff001fed2b = 0x2;
    *(uint8_t*)0x7fff001fed2a = 0xf5;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v4950;

    // 0x14136e83a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5024;

    // 0x14136e86b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x76;
    *(uint8_t*)0x7fff001fedf6 = 0xa5;
    *(uint8_t*)0x7fff001fedf5 = 0x2a;
    *(uint8_t*)0x7fff001fedf4 = 0x60;
    *(uint8_t*)0x7fff001fedf3 = 0x38;
    *(uint8_t*)0x7fff001fedf2 = 0x76;
    *(uint8_t*)0x7fff001fedf1 = 0x63;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x14136e889: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5131;

    // 0x14136e89c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0xc5;
    *(uint64_t*)0x7fff001fedf8 = v5165;

    // 0x14136e8a0: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v4944;

    // 0x14136e8ac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5196;

    // 0x14136e8b0: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x87;
    *(uint8_t*)0x7fff001fed7e = 0xd4;
    *(uint8_t*)0x7fff001fed7d = 0x4a;
    *(uint8_t*)0x7fff001fed7c = 0x95;
    *(uint8_t*)0x7fff001fed7b = 0x7;
    *(uint8_t*)0x7fff001fed7a = 0x70;
    *(uint8_t*)0x7fff001fed79 = 0x31;
    *(uint64_t*)0x7fff001fed78 = v5122;

    // 0x14136e8c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5244;

    // 0x14136e90c: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xfffffe7f9fefff80;

    // 0x14136e945: cmp qword ptr [rbp - 0x60], r11
    *(bytes<0>*)<sym> = 0xfffc7cec80000000;

    // 0x14136e954: mov qword ptr [r12 + r15], rsi
    *(uint64_t*)0x7fff001fed48 = v5427;

    // 0x14136e958: cmp r14, r11
    *(bytes<0>*)<sym> = 0x1422e74000000;

    // 0x14136e96a: mov qword ptr [r9 + r10], rsi
    *(uint8_t*)0x7fff001fed4f = t192;
    *(uint8_t*)0x7fff001fed4e = t193;
    *(uint8_t*)0x7fff001fed4d = t194;
    *(uint8_t*)0x7fff001fed4c = t195;
    *(uint8_t*)0x7fff001fed4b = t196;
    *(uint8_t*)0x7fff001fed4a = t197;
    *(uint8_t*)0x7fff001fed49 = t198;
    *(uint64_t*)0x7fff001fed48 = v5458;

    // 0x14136e991: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfeba0f4970;

    // 0x14136e9ae: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfffffc3fcab75d38;

    // 0x14136e9bb: mov qword ptr [rdx + rsi], rax
    *(uint64_t*)0x7fff001fed48 = v5234;

    // 0x14136e9f4: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5602;

    // 0x14136ea61: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5748;

    // 0x14136eada: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xdf;
    *(uint8_t*)0x7fff001fedce = 0x9b;
    *(uint8_t*)0x7fff001fedcd = 0xc7;
    *(uint8_t*)0x7fff001fedcc = 0x98;
    *(uint8_t*)0x7fff001fedcb = 0xb6;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x34;
    *(uint64_t*)0x7fff001fedc8 = v5891;

    // 0x14136eb1d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x22;
    *(uint8_t*)0x7fff001fedd6 = 0xd0;
    *(uint8_t*)0x7fff001fedd5 = 0x97;
    *(uint8_t*)0x7fff001fedd4 = 0xb1;
    *(uint8_t*)0x7fff001fedd3 = 0xf9;
    *(uint8_t*)0x7fff001fedd2 = 0x2a;
    *(uint8_t*)0x7fff001fedd1 = 0x29;
    *(uint64_t*)0x7fff001fedd0 = v5971;

    // 0x14136eb60: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6023;

    // 0x14136eb68: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6041;

    // 0x14136eb75: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x4c;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xbe;
    *(uint8_t*)0x7fff001feda4 = 0xb9;
    *(uint8_t*)0x7fff001feda3 = 0x33;
    *(uint8_t*)0x7fff001feda2 = 0x2f;
    *(uint8_t*)0x7fff001feda1 = 0x58;
    *(uint64_t*)0x7fff001feda0 = v6064;

    // 0x14136ebc9: mov qword ptr [r14 + rcx], rdi
    *(uint8_t*)0x7fff001fed4f = 0x80;
    *(uint8_t*)0x7fff001fed4e = 0xd4;
    *(uint8_t*)0x7fff001fed4d = 0x8;
    *(uint8_t*)0x7fff001fed4c = 0x10;
    *(uint8_t*)0x7fff001fed4b = 0x6;
    *(uint8_t*)0x7fff001fed4a = 0x50;
    *(uint8_t*)0x7fff001fed49 = 0x1;
    *(uint64_t*)0x7fff001fed48 = v6153;

    // 0x14136ebe7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x28;
    *(uint8_t*)0x7fff001fed36 = 0xac;
    *(uint8_t*)0x7fff001fed35 = 0x91;
    *(uint8_t*)0x7fff001fed34 = 0x4f;
    *(uint8_t*)0x7fff001fed33 = 0x2f;
    *(uint8_t*)0x7fff001fed32 = 0x17;
    *(uint8_t*)0x7fff001fed31 = 0xcb;
    *(uint64_t*)0x7fff001fed30 = v6195;

    // 0x14136ebfe: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6219;

    // 0x14136ec67: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6354;

    // 0x14136eca3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6416;

    // 0x14136ecbb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6344df72e9b94d81;

    // 0x14136ed01: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc109763063497d69;

    // 0x14136ed41: cmp r14, rax
    *(bytes<0>*)<sym> = 0x158e13c9be5b5afe;

    // 0x14136ed81: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xbe;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0x6d;
    *(uint8_t*)0x7fff001fedac = 0x93;
    *(uint8_t*)0x7fff001fedab = 0x12;
    *(uint8_t*)0x7fff001fedaa = 0x73;
    *(uint8_t*)0x7fff001feda9 = 0xe;
    *(uint64_t*)0x7fff001feda8 = v6680;

    // 0x14136eda5: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6629;

    // 0x14136edf7: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6844;

    // 0x14136edfe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe4;
    *(uint8_t*)0x7fff001fee0e = 0x2c;
    *(uint8_t*)0x7fff001fee0d = 0x70;
    *(uint8_t*)0x7fff001fee0c = 0x39;
    *(uint8_t*)0x7fff001fee0b = 0x63;
    *(uint8_t*)0x7fff001fee0a = 0xb1;
    *(uint8_t*)0x7fff001fee09 = 0x88;
    *(uint64_t*)0x7fff001fee08 = v6863;

    // 0x14136ee4d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6949;

    // 0x14136eea4: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7082;

    // 0x14136eebc: mov r11d, r13d
    *(bytes<0>*)<sym> = t199;

    // 0x14136eebf: and r11d, r8d
    *(bytes<0>*)<sym> = t200;

    // 0x14136eec8: mov eax, r13d
    *(bytes<0>*)<sym> = t199;

    // 0x14136eecb: and eax, r14d
    *(bytes<0>*)<sym> = t201;

    // 0x14136eece: add eax, eax
    *(bytes<0>*)<sym> = t202;

    // 0x14136eed0: add r14d, r13d
    *(bytes<0>*)<sym> = t203;

    // 0x14136eed3: and r14d, r8d
    *(bytes<0>*)<sym> = t204;

    // 0x14136eed6: neg eax
    *(bytes<0>*)<sym> = t205;

    // 0x14136eed8: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t206;

    // 0x14136eedc: add edx, 0x8b0493
    *(bytes<0>*)<sym> = t207;

    // 0x14136eee2: and edx, r8d
    *(bytes<0>*)<sym> = t208;

    // 0x14136eeec: mov esi, eax
    *(bytes<0>*)<sym> = t209;

    // 0x14136eeee: and esi, r8d
    *(bytes<0>*)<sym> = t210;

    // 0x14136eef8: and r9d, 0xda75f6
    *(bytes<0>*)<sym> = t211;

    // 0x14136ef02: cmp edx, r14d
    *(bytes<0>*)<sym> = t212;

    // 0x14136ef1e: mov qword ptr [r15 + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7253;

    // 0x14136ef22: cmp r14d, r11d
    *(bytes<0>*)<sym> = t213;

    // 0x14136ef25: adc eax, 0x16d3afb
    *(bytes<0>*)<sym> = t214;

    // 0x14136ef2d: sub r11d, r9d
    *(bytes<0>*)<sym> = t215;

    // 0x14136ef30: sub r11d, r10d
    *(bytes<0>*)<sym> = t216;

    // 0x14136ef3d: and r14d, r8d
    *(bytes<0>*)<sym> = t217;

    // 0x14136ef40: and eax, r8d
    *(bytes<0>*)<sym> = t218;

    // 0x14136ef51: and r11d, 0x2ed9
    *(bytes<0>*)<sym> = t219;

    // 0x14136ef5e: cmp r14d, eax
    *(bytes<0>*)<sym> = t220;

    // 0x14136ef65: or r9d, r10d
    *(bytes<0>*)<sym> = t221;

    // 0x14136ef68: neg r9d
    *(bytes<0>*)<sym> = t222;

    // 0x14136ef6e: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t223;

    // 0x14136ef79: and r14d, r10d
    *(bytes<0>*)<sym> = t224;

    // 0x14136ef7c: or r14d, r11d
    *(bytes<0>*)<sym> = t225;

    // 0x14136ef7f: add r14d, r15d
    *(bytes<0>*)<sym> = t226;

    // 0x14136ef82: cmp eax, esi
    *(bytes<0>*)<sym> = t227;

    // 0x14136ef89: sub r8d, r14d
    *(bytes<0>*)<sym> = t228;

    // 0x14136ef99: add r8d, 0x176c
    *(bytes<0>*)<sym> = t229;

    // 0x14136efce: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0xe4;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0x70;
    *(uint8_t*)0x7fff001fee44 = 0x39;
    *(uint8_t*)0x7fff001fee43 = 0x63;
    *(uint8_t*)0x7fff001fee42 = 0xb1;
    *(uint8_t*)0x7fff001fee41 = 0x88;
    *(uint64_t*)0x7fff001fee40 = v7526;

    // 0x14136efd2: mov qword ptr [r13 + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7104;

    // 0x14136f022: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t230;
    *(uint8_t*)0x7fff001fed8e = t231;
    *(uint8_t*)0x7fff001fed8d = t232;
    *(uint8_t*)0x7fff001fed8c = t233;
    *(uint8_t*)0x7fff001fed8b = t234;
    *(uint8_t*)0x7fff001fed8a = t235;
    *(uint8_t*)0x7fff001fed89 = t236;
    *(uint64_t*)0x7fff001fed88 = v7488;

    // 0x14136f03a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t237;
    *(uint8_t*)0x7fff001fed86 = t238;
    *(uint8_t*)0x7fff001fed85 = t239;
    *(uint8_t*)0x7fff001fed84 = t240;
    *(uint8_t*)0x7fff001fed83 = t241;
    *(uint8_t*)0x7fff001fed82 = t242;
    *(uint8_t*)0x7fff001fed81 = t243;
    *(uint64_t*)0x7fff001fed80 = v7630;

    // 0x14136f06f: mov qword ptr [rax + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
    *(uint64_t*)0x7fff001fee70 = v7721;

    // 0x14136f0c9: mov qword ptr [rax + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7836;

    // 0x14136f14a: mov qword ptr [rbx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v7997;

    // 0x14136f1c3: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8156;

    // 0x14136f230: mov qword ptr [r13 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v8271;

    // 0x14136f2e1: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8485;

    // 0x14136f2f8: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x68;
    *(uint8_t*)0x7fff001fefde = 0xe3;
    *(uint8_t*)0x7fff001fefdd = 0x7e;
    *(uint8_t*)0x7fff001fefdc = 0x5f;
    *(uint8_t*)0x7fff001fefdb = 0xa7;
    *(uint8_t*)0x7fff001fefda = 0xbd;
    *(uint8_t*)0x7fff001fefd9 = 0x99;
    *(uint64_t*)0x7fff001fefd8 = v8514;

    // 0x14136f3bf: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xe9;
    *(uint8_t*)0x7fff001fefe6 = 0xa7;
    *(uint8_t*)0x7fff001fefe5 = 0x8c;
    *(uint8_t*)0x7fff001fefe4 = 0x44;
    *(uint8_t*)0x7fff001fefe3 = 0x96;
    *(uint8_t*)0x7fff001fefe2 = 0xdf;
    *(uint8_t*)0x7fff001fefe1 = 0x93;
    *(uint64_t*)0x7fff001fefe0 = v8691;

    // 0x1403a609c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1403a60a1;

    // 0x1403a60a9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x1403a60ad;

    // 0x15ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
