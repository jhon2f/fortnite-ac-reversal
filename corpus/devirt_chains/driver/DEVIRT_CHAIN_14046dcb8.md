# Devirtualized pseudocode — chain driver_14046dcb8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046dcb8` |
| seed | `0xd4e1bd2c89294411` |
| insns_emulated | `4000` |
| expected_insns | `1154` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x333b49f7a254fee6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1077 |
| raw mem_writes | 6845 |
| stmts after lifting | 7922 |
| constant-only writes before fold | 7157 |
| constant-only writes after fold  | 7157 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6439 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x333b49f7a254e926
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x333b49f7a254fee8
```

## CSE common sub-expressions

```
    t1 = (v6958 - v6950)
    t2 = (v7006 - v6968)
    t3 = (v6968 + v6976)
    t4 = (v7008 - v6976)
    t5 = (v7016 - v6976)
    t6 = (v7191 - v7163)
    t7 = (v7205 - v7163)
    t8 = (v7163 + v7201)
    t9 = (v7207 - v7201)
   t10 = (v7193 - v7201)
   t11 = zext<?>(v7286)
   t12 = zext<?>(v7294)
   t13 = zext<?>(v7299)
   t14 = zext<?>(v7310)
   t15 = zext<?>(v7313)
   t16 = zext<?>(v7321)
   t17 = zext<?>(v7329)
   t18 = (v7346 >> 0x1f)
   t19 = zext<?>(v7355)
   t20 = zext<?>(v7358)
   t21 = zext<?>(v7366)
   t22 = zext<?>(v7369)
   t23 = concat(0x0, (((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, (((~(v7403) & ~(v7407)) == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v7411)
   t26 = zext<?>(v7422)
   t27 = zext<?>(v7430)
   t28 = zext<?>(v7439)
   t29 = zext<?>(v7448)
   t30 = (v7440 << 0x1f)
   t31 = (v7330 | v7456)
   t32 = (v7284 >> 0x3e)
   t33 = concat(0x0, (0x3 | extract<7:0>(v7479)))
   t34 = concat(extract<63:8>(v7359), (((~(v7497) & ~(v7501)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v7505)
   t36 = concat(extract<63:8>(v7506), ((v7519 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0) & ((v7519 == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, (((((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0) & ((v7519 == 1) ? 0x1 : 0x0)) | (((~(v7497) & ~(v7501)) == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v7449), (((~(v7539) & ~(v7543)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v7547)
   t41 = zext<?>(v7556)
   t42 = concat(extract<63:8>(v7557), ((v7570 == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, (0x3 + extract<7:0>(v7479)))
   t44 = concat(0x0, ((0x3 + extract<7:0>(v7479)) + (((((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0) & ((v7519 == 1) ? 0x1 : 0x0)) | (((~(v7497) & ~(v7501)) == 1) ? 0x1 : 0x0))))
   t45 = concat(0x0, ((((~(v7403) & ~(v7407)) == 1) ? 0x1 : 0x0) & ((v7570 == 1) ? 0x1 : 0x0)))
   t46 = concat(0x0, (((((~(v7403) & ~(v7407)) == 1) ? 0x1 : 0x0) & ((v7570 == 1) ? 0x1 : 0x0)) | (((~(v7539) & ~(v7543)) == 1) ? 0x1 : 0x0)))
   t47 = concat(0x0, ((((((~(v7403) & ~(v7407)) == 1) ? 0x1 : 0x0) & ((v7570 == 1) ? 0x1 : 0x0)) | (((~(v7539) & ~(v7543)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7479))))
   t48 = concat(0x0, (((0x3 + extract<7:0>(v7479)) + (((((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0) & ((v7519 == 1) ? 0x1 : 0x0)) | (((~(v7497) & ~(v7501)) == 1) ? 0x1 : 0x0))) - ((((((~(v7403) & ~(v7407)) == 1) ? 0x1 : 0x0) & ((v7570 == 1) ? 0x1 : 0x0)) | (((~(v7539) & ~(v7543)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7479)))))
   t49 = (v7620 & v7463)
   t50 = zext<?>(v7630)
   t51 = (v7631 << 0x3e)
   t52 = (v7622 | v7633)
   t53 = (v7647 - v7640)
   t54 = (v7659 + v7640)
   t55 = (v7671 | v7673)
   t56 = (v6884 + v7673)
   t57 = (v7682 - v7675)
   t58 = (v7694 - v7663)
   t59 = (v7684 & v7710)
   t60 = (v7673 >> 0x22)
   t61 = zext<?>(v7744)
   t62 = zext<?>(v7760)
   t63 = (v7686 & v7710)
   t64 = zext<?>(v7784)
   t65 = (v7785 << 0x22)
   t66 = (v7769 - v7663)
   t67 = (v7800 + v7793)
   t68 = (v7663 + v7706)
   t69 = (v7808 - v7706)
   t70 = (v7832 - v7706)
   t71 = concat(extract<63:8>(v7870), 0x0)
   t72 = concat(extract<63:8>(v8173), 0x1)
   t73 = concat(extract<63:8>(v8173), 0x0)
   t74 = (v8309 - v8295)
   t75 = (v8311 - v8305)
   t76 = (v8305 + v8329)
   t77 = (v8319 - v8329)
   t78 = (v8295 + v8333)
   t79 = -(v8333)
   t80 = extract<63:56>(v2048)
   t81 = extract<55:48>(v2048)
   t82 = extract<47:40>(v2048)
   t83 = extract<39:32>(v2048)
   t84 = extract<31:24>(v2048)
   t85 = extract<23:16>(v2048)
   t86 = extract<15:8>(v2048)
   t87 = extract<63:56>(v2050)
   t88 = extract<55:48>(v2050)
   t89 = extract<47:40>(v2050)
   t90 = extract<39:32>(v2050)
   t91 = extract<31:24>(v2050)
   t92 = extract<23:16>(v2050)
   t93 = extract<15:8>(v2050)
   t94 = extract<63:56>(v2054)
   t95 = extract<55:48>(v2054)
   t96 = extract<47:40>(v2054)
   t97 = extract<39:32>(v2054)
   t98 = extract<31:24>(v2054)
   t99 = extract<23:16>(v2054)
  t100 = extract<15:8>(v2054)
  t101 = extract<63:56>(v2058)
  t102 = extract<55:48>(v2058)
  t103 = extract<47:40>(v2058)
  t104 = extract<39:32>(v2058)
  t105 = extract<31:24>(v2058)
  t106 = extract<23:16>(v2058)
  t107 = extract<15:8>(v2058)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2051)
  t116 = extract<55:48>(v2051)
  t117 = extract<47:40>(v2051)
  t118 = extract<39:32>(v2051)
  t119 = extract<31:24>(v2051)
  t120 = extract<23:16>(v2051)
  t121 = extract<15:8>(v2051)
  t122 = extract<63:56>(v2053)
  t123 = extract<55:48>(v2053)
  t124 = extract<47:40>(v2053)
  t125 = extract<39:32>(v2053)
  t126 = extract<31:24>(v2053)
  t127 = extract<23:16>(v2053)
  t128 = extract<15:8>(v2053)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2057)
  t137 = extract<55:48>(v2057)
  t138 = extract<47:40>(v2057)
  t139 = extract<39:32>(v2057)
  t140 = extract<31:24>(v2057)
  t141 = extract<23:16>(v2057)
  t142 = extract<15:8>(v2057)
  t143 = extract<63:56>(v2403)
  t144 = extract<55:48>(v2403)
  t145 = extract<47:40>(v2403)
  t146 = extract<39:32>(v2403)
  t147 = extract<31:24>(v2403)
  t148 = extract<23:16>(v2403)
  t149 = extract<15:8>(v2403)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2049)
  t158 = extract<55:48>(v2049)
  t159 = extract<47:40>(v2049)
  t160 = extract<39:32>(v2049)
  t161 = extract<31:24>(v2049)
  t162 = extract<23:16>(v2049)
  t163 = extract<15:8>(v2049)
  t164 = extract<63:56>(v2991)
  t165 = extract<55:48>(v2991)
  t166 = extract<47:40>(v2991)
  t167 = extract<39:32>(v2991)
  t168 = extract<31:24>(v2991)
  t169 = extract<23:16>(v2991)
  t170 = extract<15:8>(v2991)
  t171 = extract<63:56>(v3004)
  t172 = extract<55:48>(v3004)
  t173 = extract<47:40>(v3004)
  t174 = extract<39:32>(v3004)
  t175 = extract<31:24>(v3004)
  t176 = extract<23:16>(v3004)
  t177 = extract<15:8>(v3004)
  t178 = extract<63:56>(v3017)
  t179 = extract<55:48>(v3017)
  t180 = extract<47:40>(v3017)
  t181 = extract<39:32>(v3017)
  t182 = extract<31:24>(v3017)
  t183 = extract<23:16>(v3017)
  t184 = extract<15:8>(v3017)
  t185 = extract<63:56>(v3030)
  t186 = extract<55:48>(v3030)
  t187 = extract<47:40>(v3030)
  t188 = extract<39:32>(v3030)
  t189 = extract<31:24>(v3030)
  t190 = extract<23:16>(v3030)
  t191 = extract<15:8>(v3030)
  t192 = extract<63:56>(v3058)
  t193 = extract<55:48>(v3058)
  t194 = extract<47:40>(v3058)
  t195 = extract<39:32>(v3058)
  t196 = extract<31:24>(v3058)
  t197 = extract<23:16>(v3058)
  t198 = extract<15:8>(v3058)
  t199 = extract<63:56>(v3084)
  t200 = extract<55:48>(v3084)
  t201 = extract<47:40>(v3084)
  t202 = extract<39:32>(v3084)
  t203 = extract<31:24>(v3084)
  t204 = extract<23:16>(v3084)
  t205 = extract<15:8>(v3084)
  t206 = extract<63:56>(v3097)
  t207 = extract<55:48>(v3097)
  t208 = extract<47:40>(v3097)
  t209 = extract<39:32>(v3097)
  t210 = extract<31:24>(v3097)
  t211 = extract<23:16>(v3097)
  t212 = extract<15:8>(v3097)
  t213 = extract<63:56>(v3110)
  t214 = extract<55:48>(v3110)
  t215 = extract<47:40>(v3110)
  t216 = extract<39:32>(v3110)
  t217 = extract<31:24>(v3110)
  t218 = extract<23:16>(v3110)
  t219 = extract<15:8>(v3110)
  t220 = extract<63:56>(v3149)
  t221 = extract<55:48>(v3149)
  t222 = extract<47:40>(v3149)
  t223 = extract<39:32>(v3149)
  t224 = extract<31:24>(v3149)
  t225 = extract<23:16>(v3149)
  t226 = extract<15:8>(v3149)
  t227 = extract<63:56>(v4124)
  t228 = extract<55:48>(v4124)
  t229 = extract<47:40>(v4124)
  t230 = extract<39:32>(v4124)
  t231 = extract<31:24>(v4124)
  t232 = extract<23:16>(v4124)
  t233 = extract<15:8>(v4124)
  t234 = extract<63:56>(v7111)
  t235 = extract<55:48>(v7111)
  t236 = extract<47:40>(v7111)
  t237 = extract<39:32>(v7111)
  t238 = extract<31:24>(v7111)
  t239 = extract<23:16>(v7111)
  t240 = extract<15:8>(v7111)
  t241 = extract<63:56>(v7263)
  t242 = extract<55:48>(v7263)
  t243 = extract<47:40>(v7263)
  t244 = extract<39:32>(v7263)
  t245 = extract<31:24>(v7263)
  t246 = extract<23:16>(v7263)
  t247 = extract<15:8>(v7263)
  t248 = (0x3c46aa18 | extract<31:0>(v7284))
  t249 = extract<31:0>((v6884 + v7284))
  t250 = (v7294 - v7286)
  t251 = extract<31:0>(v7284)
  t252 = (v7310 & 0x7fffffff)
  t253 = (v7294 & 0x7fffffff)
  t254 = (v7299 & 0x7fffffff)
  t255 = extract<31:0>(v7348)
  t256 = (v7355 & 0x7fffffff)
  t257 = extract<31:0>((v7339 + v7348))
  t258 = (extract<31:0>(v7348) | 0xd0b7cd62)
  t259 = (v7313 - v7321)
  t260 = (v7329 - v7321)
  t261 = (v7366 + extract<31:0>(v7392))
  t262 = (v7411 & 0x7fffffff)
  t263 = (v7411 - v7369)
  t264 = (v7430 - extract<31:0>(v7409))
  t265 = (0x7fffffff & v7439)
  t266 = (v7358 - v7422)
  t267 = (0xd0b7cd62 + extract<31:0>(v7392))
  t268 = (v7505 & 0x7fffffff)
  t269 = (v7448 - v7422)
  t270 = (v7369 + extract<31:0>(v7409))
  t271 = -(v7547)
  t272 = (v7556 & 0x7fffffff)
  t273 = (((0x3 + extract<7:0>(v7479)) + (((((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0) & ((v7519 == 1) ? 0x1 : 0x0)) | (((~(v7497) & ~(v7501)) == 1) ? 0x1 : 0x0))) - ((((((~(v7403) & ~(v7407)) == 1) ? 0x1 : 0x0) & ((v7570 == 1) ? 0x1 : 0x0)) | (((~(v7539) & ~(v7543)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7479))))
  t274 = zext<?>(v7629)
  t275 = (0x3a16f9ac | extract<31:0>(v7735))
  t276 = (v7721 - v7714)
  t277 = ((0x3a16f9ac + extract<31:0>(v7735)) + zext<?>(v7754))
  t278 = (v7721 - v7769)
  t279 = (v7760 - (v7744 + zext<?>(v7778)))
  t280 = extract<63:56>(v7870)
  t281 = extract<55:48>(v7870)
  t282 = extract<47:40>(v7870)
  t283 = extract<39:32>(v7870)
  t284 = extract<31:24>(v7870)
  t285 = extract<23:16>(v7870)
  t286 = extract<15:8>(v7870)
  t287 = extract<63:56>(v8147)
  t288 = extract<55:48>(v8147)
  t289 = extract<47:40>(v8147)
  t290 = extract<39:32>(v8147)
  t291 = extract<31:24>(v8147)
  t292 = extract<23:16>(v8147)
  t293 = extract<15:8>(v8147)
  t294 = extract<63:56>(v8160)
  t295 = extract<55:48>(v8160)
  t296 = extract<47:40>(v8160)
  t297 = extract<39:32>(v8160)
  t298 = extract<31:24>(v8160)
  t299 = extract<23:16>(v8160)
  t300 = extract<15:8>(v8160)
  t301 = extract<63:56>(v8173)
  t302 = extract<55:48>(v8173)
  t303 = extract<47:40>(v8173)
  t304 = extract<39:32>(v8173)
  t305 = extract<31:24>(v8173)
  t306 = extract<23:16>(v8173)
  t307 = extract<15:8>(v8173)
  t308 = extract<63:56>(v8389)
  t309 = extract<55:48>(v8389)
  t310 = extract<47:40>(v8389)
  t311 = extract<39:32>(v8389)
  t312 = extract<31:24>(v8389)
  t313 = extract<23:16>(v8389)
  t314 = extract<15:8>(v8389)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e1f58: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141be8ccf: mov rbp, rsp
    rbp = v2770;

    // 0x141be8cec: mov rax, r8
    rax = v2792;

    // 0x141be8d13: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141be8d66: mov rdi, r11
    rdi = v2962;

    // 0x141be8d6c: imul rdi, rsi
    rdi = v2966;

    // 0x141be8d70: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141be8d7b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141be8d84: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141be8d8d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141be8d99: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141be8da8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141be8db0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141be8dbf: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141be8dcb: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141be8dda: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141be8de9: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141be8df5: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141be8e22: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141be8e3b: lea r14, [rdi + r10]
    r14 = v3164;

    // 0x141be8e50: or rdi, r14
    rdi = v3175;

    // 0x141be8e53: mov r10, r11
    r10 = v2962;

    // 0x141be8e59: imul r10, rsi
    r10 = v3214;

    // 0x141be8e68: mov r14, r12
    r14 = v3237;

    // 0x141be8e6e: mov r15, r12
    r15 = v3237;

    // 0x141be8e7f: lea r10, [r12 + rdi]
    r10 = v3257;

    // 0x141be8eb6: mov r10, r11
    r10 = v2962;

    // 0x141be8ebc: imul r10, rsi
    r10 = v3329;

    // 0x141be8ed1: mov rdi, r11
    rdi = v2962;

    // 0x141be8ed4: mov rdx, rcx
    rdx = v3043;

    // 0x141be8ede: mov r10, rdi
    r10 = v3376;

    // 0x141be8ef1: imul rcx, rsi
    rcx = v3396;

    // 0x141be8f05: mov rax, qword ptr [rcx + rax]
    rax = v3319;

    // 0x141be8f13: lea r10, [r12 + rcx]
    r10 = v3428;

    // 0x141be8f2d: mov r10, r11
    r10 = v2962;

    // 0x141be8f33: imul r10, rsi
    r10 = v3473;

    // 0x141be8f45: add rax, r12
    rax = v3496;

    // 0x141be8f5c: mov r12, qword ptr [rbp - 0x18]
    r12 = v2792;

    // 0x141be8f68: mov rcx, r11
    rcx = v2962;

    // 0x141be8f6e: imul rcx, rsi
    rcx = v3556;

    // 0x141be8f7d: mov rbx, r11
    rbx = v2962;

    // 0x141be8f83: imul rbx, rsi
    rbx = v3587;

    // 0x141be8f87: mov rdx, rsi
    rdx = v2960;

    // 0x141be8fb7: mov r10, r11
    r10 = v3646;

    // 0x141be8fba: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3045;

    // 0x141be8fce: mov rax, rcx
    rax = v3674;

    // 0x141be8fd4: imul rax, rsi
    rax = v3678;

    // 0x141be8fd8: imul r10, qword ptr [rbp - 0x10]
    r10 = v3666;

    // 0x141be8fea: imul r11, qword ptr [rbp - 0x48]
    r11 = v3721;

    // 0x141be900a: mov r12, rsi
    r12 = v3763;

    // 0x141be9045: add r10, rcx
    r10 = v3831;

    // 0x141be906a: mov rax, rdi
    rax = v3376;

    // 0x141be907d: imul rcx, rdx
    rcx = v3887;

    // 0x141be9081: mov r14, qword ptr [rbp - 0x30]
    r14 = v3043;

    // 0x141be9098: mov rax, rdi
    rax = v3376;

    // 0x141be90ab: imul rcx, rdx
    rcx = v3938;

    // 0x141be9123: mov rcx, rdi
    rcx = v3376;

    // 0x141be9136: imul r8, rdx
    r8 = v4094;

    // 0x141be914a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3097;

    // 0x141be915f: mov rcx, rdi
    rcx = v3376;

    // 0x141be9172: imul rsi, rdx
    rsi = v4158;

    // 0x141be91c5: imul rcx, rdx
    rcx = v4248;

    // 0x141be9211: mov rdx, rsi
    rdx = v4319;

    // 0x141be921e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2924;

    // 0x141be9222: imul rdx, r9
    rdx = v4345;

    // 0x141be922c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2894;

    // 0x141be9230: imul rsi, rdi
    rsi = v4359;

    // 0x141be9257: mov rbx, r15
    rbx = v3656;

    // 0x141be9261: add rdx, rcx
    rdx = v4426;

    // 0x141be926e: mov rax, qword ptr [rax + rdx]
    rax = v4287;

    // 0x141be92a3: imul rdx, r9
    rdx = v4489;

    // 0x141be92a7: mov r15, r9
    r15 = v4353;

    // 0x141be92ca: imul rcx, rdi
    rcx = v4530;

    // 0x141be92f4: mov r8, rdx
    r8 = v4585;

    // 0x141be9302: mov r9, qword ptr [rbp - 0x98]
    r9 = v3071;

    // 0x141be9309: mov rcx, r9
    rcx = v4610;

    // 0x141be931a: mov rax, rcx
    rax = v4614;

    // 0x141be9320: mov rsi, rax
    rsi = v4625;

    // 0x141be9323: add r8, rdi
    r8 = v4593;

    // 0x141be9369: mov r8, qword ptr [rbp - 0x88]
    r8 = v4448;

    // 0x141be9374: imul r9, r15
    r9 = v4714;

    // 0x141be9378: add rax, rsi
    rax = v4630;

    // 0x141be938a: add rsi, rsi
    rsi = v4738;

    // 0x141be9397: lea rcx, [rax + rdi]
    rcx = v4753;

    // 0x141be939b: mov r10, rcx
    r10 = v4755;

    // 0x141be939e: sub rcx, rsi
    rcx = v4755;

    // 0x141be93a7: mov rsi, rax
    rsi = v4720;

    // 0x141be9401: mov r15, qword ptr [rbp - 0x48]
    r15 = v2894;

    // 0x141be9405: imul r11, r15
    r11 = v4925;

    // 0x141be9430: add rax, rcx
    rax = v4975;

    // 0x141be9441: mov rsi, r8
    rsi = v4712;

    // 0x141be944b: mov rcx, rsi
    rcx = v5017;

    // 0x141be9452: mov rdx, rsi
    rdx = v5017;

    // 0x141be9469: mov r10, r8
    r10 = v4712;

    // 0x141be946c: mov r12, r8
    r12 = v4712;

    // 0x141be9476: mov rcx, r10
    rcx = v5066;

    // 0x141be947d: mov rsi, r10
    rsi = v5066;

    // 0x141be949f: mov r10, r8
    r10 = v4712;

    // 0x141be94a9: mov rcx, r10
    rcx = v5128;

    // 0x141be94b0: mov r11, r10
    r11 = v5128;

    // 0x141be94b7: shr r11, cl
    r11 = v5143;

    // 0x141be94e8: mov r10, r8
    r10 = v4712;

    // 0x141be94f2: mov rcx, r10
    rcx = v5205;

    // 0x141be94f9: mov r11, r10
    r11 = v5205;

    // 0x141be952d: mov r10, r8
    r10 = v4712;

    // 0x141be9537: mov rcx, r10
    rcx = v5288;

    // 0x141be953e: mov r11, r10
    r11 = v5288;

    // 0x141be9569: mov r14, rcx
    r14 = v5349;

    // 0x141be957d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2792;

    // 0x141be9581: mov r9, rbx
    r9 = v5371;

    // 0x141be958b: mov rcx, r9
    rcx = v5382;

    // 0x141be9592: mov rdx, r9
    rdx = v5382;

    // 0x141be95a9: mov r11, rbx
    r11 = v5371;

    // 0x141be95ac: mov rdi, rbx
    rdi = v5371;

    // 0x141be95b6: mov rcx, r11
    rcx = v5431;

    // 0x141be95bd: mov r9, r11
    r9 = v5431;

    // 0x141be95df: mov r10, rbx
    r10 = v5371;

    // 0x141be95e9: mov rcx, r10
    rcx = v5493;

    // 0x141be95f0: mov r11, r10
    r11 = v5493;

    // 0x141be9607: mov rbx, rcx
    rbx = v5524;

    // 0x141be9628: mov r11, rcx
    r11 = v5564;

    // 0x141be963c: mov r9, rdi
    r9 = v5422;

    // 0x141be9646: mov rcx, r9
    rcx = v5595;

    // 0x141be964d: mov r10, r9
    r10 = v5595;

    // 0x141be966e: mov r10, rcx
    r10 = v5644;

    // 0x141be967f: mov r9, qword ptr [rbp - 0x10]
    r9 = v2924;

    // 0x141be9694: sub rsi, rax
    rsi = v5690;

    // 0x141be9697: imul rsi, rcx
    rsi = v5692;

    // 0x141be969b: mov rcx, r11
    rcx = v5571;

    // 0x141be96af: mov rbx, rcx
    rbx = v5724;

    // 0x141be96c0: mov r10, rdi
    r10 = v5422;

    // 0x141be96ca: mov rcx, r10
    rcx = v5755;

    // 0x141be96d1: mov r11, r10
    r11 = v5755;

    // 0x141be96ec: add rsi, rax
    rsi = v5700;

    // 0x141be96ef: mov rax, r11
    rax = v5795;

    // 0x141be970c: mov r9, rdi
    r9 = v5422;

    // 0x141be9716: mov rcx, r9
    rcx = v5852;

    // 0x141be971d: mov rax, r9
    rax = v5852;

    // 0x141be972b: add r10, rsi
    r10 = v5813;

    // 0x141be973f: mov rsi, rdi
    rsi = v5422;

    // 0x141be9749: mov rcx, rsi
    rcx = v5915;

    // 0x141be9750: mov r9, rsi
    r9 = v5915;

    // 0x141be9764: mov r11, r13
    r11 = v2875;

    // 0x141be976b: mov r14, r15
    r14 = v4933;

    // 0x141be977e: mov r15, r10
    r15 = v5885;

    // 0x141be9788: imul rdx, rcx
    rdx = v5981;

    // 0x141be978c: mov rbx, rdx
    rbx = v6004;

    // 0x141be97b1: mov rsi, rdi
    rsi = v5422;

    // 0x141be97bb: mov rcx, rsi
    rcx = v6044;

    // 0x141be97c2: mov r9, rsi
    r9 = v6044;

    // 0x141be97f5: mov rsi, rdi
    rsi = v5422;

    // 0x141be97f8: mov r10, rdi
    r10 = v5422;

    // 0x141be9802: mov rcx, rsi
    rcx = v6120;

    // 0x141be9809: mov r9, rsi
    r9 = v6120;

    // 0x141be983c: mov rsi, r10
    rsi = v6111;

    // 0x141be9846: mov rcx, rsi
    rcx = v6194;

    // 0x141be984d: mov r9, rsi
    r9 = v6194;

    // 0x141be9854: shr r9, cl
    r9 = v6209;

    // 0x141be9868: mov rdx, r9
    rdx = v6234;

    // 0x141be9875: mov rsi, rbx
    rsi = v6008;

    // 0x141be9889: mov r10, r12
    r10 = v5057;

    // 0x141be9893: mov rcx, r10
    rcx = v6305;

    // 0x141be989a: mov rax, r10
    rax = v6305;

    // 0x141be98c2: mov r9, r12
    r9 = v5057;

    // 0x141be98cc: mov rcx, r9
    rcx = v6366;

    // 0x141be98d3: mov r10, r9
    r10 = v6366;

    // 0x141be98fc: mov r14, qword ptr [rbp - 0x90]
    r14 = v3765;

    // 0x141be9906: lea r13, [rsi + rbx]
    r13 = v6273;

    // 0x141be994a: mov r10, r12
    r10 = v5057;

    // 0x141be994d: mov r11, r12
    r11 = v5057;

    // 0x141be9957: mov rcx, r10
    rcx = v6528;

    // 0x141be995e: mov r12, r10
    r12 = v6528;

    // 0x141be9996: mov r10, r11
    r10 = v6519;

    // 0x141be99a0: mov rcx, r10
    rcx = v6616;

    // 0x141be99a7: mov r12, r10
    r12 = v6616;

    // 0x141be99bb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4632;

    // 0x141be99bf: mov r8, qword ptr [rbp - 0x58]
    r8 = v4987;

    // 0x141be9a01: mov rcx, r11
    rcx = v6731;

    // 0x141be9a08: mov r14, r11
    r14 = v6731;

    // 0x141be9a1c: mov rax, r14
    rax = v6771;

    // 0x141be9a2a: sub rax, rbx
    rax = v6788;

    // 0x141be9a2d: sub rax, rdx
    rax = v6796;

    // 0x141be9a44: add r13, rdx
    r13 = v6822;

    // 0x141be9a54: mov rdx, rax
    rdx = v6840;

    // 0x141be9a62: mov r12, rax
    r12 = v6852;

    // 0x141be9a65: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2875;

    // 0x141be9a71: mov r11, qword ptr [rbp - 0x100]
    r11 = v3853;

    // 0x141be9a78: mov rax, r11
    rax = v6884;

    // 0x141be9a7e: add rdx, rsi
    rdx = v6848;

    // 0x141be9a85: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3750;

    // 0x141be9a8c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5724;

    // 0x141be9a90: or rdx, qword ptr [rbp - 0x38]
    rdx = v5672;

    // 0x141be9a94: imul rcx, rdx
    rcx = v6916;

    // 0x141be9a98: mov r10, rdx
    r10 = v6926;

    // 0x141be9aa2: mov rax, qword ptr [rbp - 0x110]
    rax = v3030;

    // 0x141be9aa9: sub rax, rcx
    rax = t1;

    // 0x141be9aac: mov r8, rcx
    r8 = v6950;

    // 0x141be9aaf: mov r9, qword ptr [rbp - 0x10]
    r9 = v5991;

    // 0x141be9ab3: imul rax, r9
    rax = v6960;

    // 0x141be9ab7: mov rdx, rax
    rdx = v6972;

    // 0x141be9abc: mov rbx, rdi
    rbx = v6865;

    // 0x141be9ac5: mov rax, r11
    rax = v6884;

    // 0x141be9acb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2991;

    // 0x141be9acf: sub rsi, r8
    rsi = t2;

    // 0x141be9ad5: lea rcx, [r8 + rdx]
    rcx = t3;

    // 0x141be9ad9: sub rsi, rdx
    rsi = t4;

    // 0x141be9adc: sub rax, rdx
    rax = t5;

    // 0x141be9adf: mov rdx, rsi
    rdx = v7026;

    // 0x141be9ae2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6422;

    // 0x141be9aea: add rcx, rdx
    rcx = v7024;

    // 0x141be9aed: sub rax, rdx
    rax = v7034;

    // 0x141be9af0: sub rsi, rdx
    rsi = v7026;

    // 0x141be9af3: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6475;

    // 0x141be9afe: add rcx, rax
    rcx = v7050;

    // 0x141be9b01: sub rsi, rax
    rsi = v7066;

    // 0x141be9b0c: add rsi, rcx
    rsi = v7080;

    // 0x141be9b20: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x141be9b34: imul rax, r10
    rax = v7151;

    // 0x141be9b3b: mov rcx, rdi
    rcx = v7044;

    // 0x141be9b3e: or rcx, r9
    rcx = v6970;

    // 0x141be9b45: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3004;

    // 0x141be9b49: sub rdx, rax
    rdx = t6;

    // 0x141be9b4c: imul rcx, rdx
    rcx = v7193;

    // 0x141be9b50: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3110;

    // 0x141be9b57: sub rsi, rax
    rsi = t7;

    // 0x141be9b5a: add rax, rcx
    rax = t8;

    // 0x141be9b5d: sub rsi, rcx
    rsi = t9;

    // 0x141be9b60: sub rdx, rcx
    rdx = t10;

    // 0x141be9b67: add rax, rsi
    rax = v7215;

    // 0x141be9b6a: sub rdx, rsi
    rdx = v7231;

    // 0x141be9b71: add rdx, rax
    rdx = v7243;

    // 0x141be9b7b: mov r10, qword ptr [rbp - 0x128]
    r10 = v3084;

    // 0x141be9b82: or eax, r10d
    rax = t11;

    // 0x141be9b85: lea r8d, [r11 + r10]
    r8 = t12;

    // 0x141be9b89: mov ecx, r8d
    rcx = t12;

    // 0x141be9b8c: sub r8d, eax
    r8 = t13;

    // 0x141be9b94: mov edi, r10d
    rdi = t14;

    // 0x141be9b97: and edi, esi
    rdi = t15;

    // 0x141be9b99: and ecx, esi
    rcx = t16;

    // 0x141be9b9b: and r8d, esi
    r8 = t17;

    // 0x141be9b9e: mov r12, r11
    r12 = v6884;

    // 0x141be9ba5: mov rax, r10
    rax = v7284;

    // 0x141be9ba8: shr rax, 0x1f
    rax = t18;

    // 0x141be9bac: mov r9d, eax
    r9 = t19;

    // 0x141be9baf: and r9d, esi
    r9 = t20;

    // 0x141be9bb2: lea ebx, [r12 + rax]
    rbx = t21;

    // 0x141be9bb6: or eax, r12d
    rax = t22;

    // 0x141be9bbd: seta dl
    rdx = t23;

    // 0x141be9bc6: seta r13b
    r13 = t24;

    // 0x141be9bca: add ebx, edx
    rbx = t25;

    // 0x141be9bcc: mov edi, ebx
    rdi = t25;

    // 0x141be9bce: and edi, esi
    rdi = t26;

    // 0x141be9bd0: sub ebx, eax
    rbx = t27;

    // 0x141be9bd2: sub ebx, r13d
    rbx = t28;

    // 0x141be9bd5: and esi, ebx
    rsi = t29;

    // 0x141be9bd7: shl rbx, 0x1f
    rbx = t30;

    // 0x141be9bdb: or r8, rbx
    r8 = t31;

    // 0x141be9bde: mov rcx, r11
    rcx = v6884;

    // 0x141be9be5: shr r10, 0x3e
    r10 = t32;

    // 0x141be9beb: or bl, r10b
    rbx = t33;

    // 0x141be9bf1: seta r9b
    r9 = t34;

    // 0x141be9bf5: add r12d, edx
    r12 = t35;

    // 0x141be9bff: sete r12b
    r12 = t36;

    // 0x141be9c03: and dl, r12b
    rdx = t37;

    // 0x141be9c06: or dl, r9b
    rdx = t38;

    // 0x141be9c0b: seta sil
    rsi = t39;

    // 0x141be9c0f: add eax, r13d
    rax = t40;

    // 0x141be9c12: neg eax
    rax = t41;

    // 0x141be9c19: sete al
    rax = t42;

    // 0x141be9c1c: add cl, r10b
    rcx = t43;

    // 0x141be9c1f: add cl, dl
    rcx = t44;

    // 0x141be9c21: and r13b, al
    r13 = t45;

    // 0x141be9c24: or r13b, sil
    r13 = t46;

    // 0x141be9c27: add r13b, bl
    r13 = t47;

    // 0x141be9c2a: sub cl, r13b
    rcx = t48;

    // 0x141be9c37: and rdx, r8
    rdx = t49;

    // 0x141be9c3a: movzx eax, cl
    rax = t50;

    // 0x141be9c3d: shl rax, 0x3e
    rax = t51;

    // 0x141be9c41: or rdx, rax
    rdx = t52;

    // 0x141be9c44: mov rax, qword ptr [rbp - 0x40]
    rax = v4197;

    // 0x141be9c48: sub rax, rdx
    rax = t53;

    // 0x141be9c4b: mov r10, qword ptr [rbp - 0x28]
    r10 = v6926;

    // 0x141be9c4f: imul rax, r10
    rax = v7649;

    // 0x141be9c53: add rax, rdx
    rax = t54;

    // 0x141be9c56: mov rdx, r11
    rdx = v6884;

    // 0x141be9c59: mov r12, qword ptr [rbp - 0x140]
    r12 = v3017;

    // 0x141be9c60: or rdx, r12
    rdx = t55;

    // 0x141be9c63: lea rcx, [r11 + r12]
    rcx = t56;

    // 0x141be9c67: mov rsi, rcx
    rsi = v7682;

    // 0x141be9c6a: sub rcx, rdx
    rcx = t57;

    // 0x141be9c6d: mov r9, qword ptr [rbp - 0x78]
    r9 = v3058;

    // 0x141be9c71: sub r9, rax
    r9 = t58;

    // 0x141be9c74: mov rdx, r9
    rdx = v7696;

    // 0x141be9c77: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7704;

    // 0x141be9c86: mov r8, r11
    r8 = v6884;

    // 0x141be9c8c: and rsi, rdi
    rsi = t59;

    // 0x141be9c93: shr r12, 0x22
    r12 = t60;

    // 0x141be9c9a: or ebx, r12d
    rbx = t61;

    // 0x141be9ca0: adc r11d, r12d
    r11 = t62;

    // 0x141be9ca3: and rcx, rdi
    rcx = t63;

    // 0x141be9ca9: sbb r11d, ebx
    r11 = t64;

    // 0x141be9cac: shl r11, 0x22
    r11 = t65;

    // 0x141be9cb0: sub rcx, rax
    rcx = t66;

    // 0x141be9cb3: add rcx, r11
    rcx = t67;

    // 0x141be9cb6: add rax, rdx
    rax = t68;

    // 0x141be9cb9: sub rcx, rdx
    rcx = t69;

    // 0x141be9cbc: mov rdi, r9
    rdi = v7696;

    // 0x141be9cbf: sub rdi, rdx
    rdi = t70;

    // 0x141be9cc2: mov r13, r15
    r13 = v7074;

    // 0x141be9cc9: add rax, rcx
    rax = v7816;

    // 0x141be9ccc: sub rdi, rcx
    rdi = v7834;

    // 0x141be9ccf: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6863;

    // 0x141be9cd7: add rdi, rax
    rdi = v7848;

    // 0x141be9cde: mov rax, qword ptr [rbp - 0x98]
    rax = v3071;

    // 0x141be9ce5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3767;

    // 0x141be9cec: sub rcx, rax
    rcx = v7891;

    // 0x141be9cef: imul rcx, r10
    rcx = v7893;

    // 0x141be9cf3: add rax, rcx
    rax = v7901;

    // 0x141be9cf6: mov rdx, rcx
    rdx = v7901;

    // 0x141be9cf9: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4874;

    // 0x141be9d03: imul r15, qword ptr [rbp - 0x10]
    r15 = v7917;

    // 0x141be9d0b: mov rcx, rax
    rcx = v7929;

    // 0x141be9d11: mov rax, qword ptr [rbp - 0x20]
    rax = v6422;

    // 0x141be9d15: or rax, r13
    rax = v7842;

    // 0x141be9d18: mov r10, r13
    r10 = v7842;

    // 0x141be9d1b: or rax, rsi
    rax = v7864;

    // 0x141be9d1e: mov r13, rsi
    r13 = v7864;

    // 0x141be9d28: add r15, rcx
    r15 = v7937;

    // 0x141be9d2b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3136;

    // 0x141be9d43: mov r8, qword ptr [rbp - 0x150]
    r8 = v3123;

    // 0x141be9d63: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3765;

    // 0x141be9d6f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6592;

    // 0x141be9d83: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2894;

    // 0x141be9d8f: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5644;

    // 0x141be9da0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2875;

    // 0x141be9daa: mov dil, byte ptr [rbp - 5]
    rdi = t71;

    // 0x141be9db8: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x141be9dbf: mov r11, qword ptr [rbp - 0x60]
    r11 = v6895;

    // 0x141be9dc7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7111;

    // 0x141be9dd0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7263;

    // 0x141be9dd9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7870;

    // 0x141be9ded: setne sil
    rsi = t72;

    // 0x141be9df3: or sil, dil
    rsi = t72;

    // 0x141be9df6: and sil, bl
    rsi = t73;

    // 0x141be9dfd: or rcx, rax
    rcx = v8199;

    // 0x141be9e00: or rcx, rdx
    rcx = v8222;

    // 0x141be9e03: mov rax, rcx
    rax = v8229;

    // 0x141be9e06: mul r9
    rax = v8011;

    // 0x141be9e09: imul r8, rcx
    r8 = v8019;

    // 0x141be9e0d: add rdx, r8
    rdx = v8243;

    // 0x141be9e2e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4197;

    // 0x141be9e32: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4448;

    // 0x141be9e3c: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8297;

    // 0x141be9e41: mov rax, qword ptr [rbp - 0x160]
    rax = v3149;

    // 0x141be9e48: sub rax, rdx
    rax = t74;

    // 0x141be9e4b: sub rax, rcx
    rax = t75;

    // 0x141be9e4e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7173;

    // 0x141be9e52: imul rsi, rax
    rsi = v8319;

    // 0x141be9e56: add rcx, rsi
    rcx = t76;

    // 0x141be9e59: sub rax, rsi
    rax = t77;

    // 0x141be9e5c: add rdx, rcx
    rdx = t78;

    // 0x141be9e5f: neg rcx
    rcx = t79;

    // 0x141be9e66: add rdx, rcx
    rdx = v8349;

    // 0x141be9e69: sub rax, rcx
    rax = v8341;

    // 0x141be9e70: add rax, rdx
    rax = v8369;

    // 0x141be9e7b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5795;

    // 0x141be9e82: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6234;

    // 0x141be9e99: mov r9, qword ptr [rbp - 0x20]
    r9 = v6422;

    // 0x141be9ea1: add rax, rcx
    rax = v8408;

    // 0x141be9ecc: add rdx, rcx
    rdx = v8472;

    // 0x141be9ee1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5349;

    // 0x141be9f04: add rcx, rdx
    rcx = v8517;

    // 0x141be9f07: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8519;

    // 0x141be9f21: sub rdx, rsi
    rdx = v8531;

    // 0x141be9f31: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8563;

    // 0x141be9f4a: sub rdx, r8
    rdx = v8575;

    // 0x141be9f5e: sub rdx, r9
    rdx = v8597;

    // 0x141be9f72: add rax, qword ptr [rbp - 0xa0]
    rax = v3045;

    // 0x141be9f7c: add rax, rsi
    rax = v8649;

    // 0x141be9f82: add rax, r8
    rax = v8665;

    // 0x141be9f85: add rax, r9
    rax = v8673;

    // 0x141be9f88: add rax, r10
    rax = v8681;

    // 0x141be9fa2: pop rbp
    rbp = v2057;

    // 0x1403d0519: mov rsp, r12
    rsp = v8132;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8147;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8160;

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
    r9 = v8173;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7979;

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
    rdx = v8389;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d0529: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t80;
    *(uint8_t*)0x7fff001fee4e = t81;
    *(uint8_t*)0x7fff001fee4d = t82;
    *(uint8_t*)0x7fff001fee4c = t83;
    *(uint8_t*)0x7fff001fee4b = t84;
    *(uint8_t*)0x7fff001fee4a = t85;
    *(uint8_t*)0x7fff001fee49 = t86;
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
    *(uint8_t*)0x7fff001fee77 = t87;
    *(uint8_t*)0x7fff001fee76 = t88;
    *(uint8_t*)0x7fff001fee75 = t89;
    *(uint8_t*)0x7fff001fee74 = t90;
    *(uint8_t*)0x7fff001fee73 = t91;
    *(uint8_t*)0x7fff001fee72 = t92;
    *(uint8_t*)0x7fff001fee71 = t93;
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
    *(uint8_t*)0x7fff001fee97 = t94;
    *(uint8_t*)0x7fff001fee96 = t95;
    *(uint8_t*)0x7fff001fee95 = t96;
    *(uint8_t*)0x7fff001fee94 = t97;
    *(uint8_t*)0x7fff001fee93 = t98;
    *(uint8_t*)0x7fff001fee92 = t99;
    *(uint8_t*)0x7fff001fee91 = t100;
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
    *(uint8_t*)0x7fff001feecf = t101;
    *(uint8_t*)0x7fff001feece = t102;
    *(uint8_t*)0x7fff001feecd = t103;
    *(uint8_t*)0x7fff001feecc = t104;
    *(uint8_t*)0x7fff001feecb = t105;
    *(uint8_t*)0x7fff001feeca = t106;
    *(uint8_t*)0x7fff001feec9 = t107;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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
    *(uint8_t*)0x7fff001fef2f = t115;
    *(uint8_t*)0x7fff001fef2e = t116;
    *(uint8_t*)0x7fff001fef2d = t117;
    *(uint8_t*)0x7fff001fef2c = t118;
    *(uint8_t*)0x7fff001fef2b = t119;
    *(uint8_t*)0x7fff001fef2a = t120;
    *(uint8_t*)0x7fff001fef29 = t121;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t122;
    *(uint8_t*)0x7fff001fef3e = t123;
    *(uint8_t*)0x7fff001fef3d = t124;
    *(uint8_t*)0x7fff001fef3c = t125;
    *(uint8_t*)0x7fff001fef3b = t126;
    *(uint8_t*)0x7fff001fef3a = t127;
    *(uint8_t*)0x7fff001fef39 = t128;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t129;
    *(uint8_t*)0x7fff001fef46 = t130;
    *(uint8_t*)0x7fff001fef45 = t131;
    *(uint8_t*)0x7fff001fef44 = t132;
    *(uint8_t*)0x7fff001fef43 = t133;
    *(uint8_t*)0x7fff001fef42 = t134;
    *(uint8_t*)0x7fff001fef41 = t135;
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
    *(uint8_t*)0x7fff001fef67 = t136;
    *(uint8_t*)0x7fff001fef66 = t137;
    *(uint8_t*)0x7fff001fef65 = t138;
    *(uint8_t*)0x7fff001fef64 = t139;
    *(uint8_t*)0x7fff001fef63 = t140;
    *(uint8_t*)0x7fff001fef62 = t141;
    *(uint8_t*)0x7fff001fef61 = t142;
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
    *(uint8_t*)0x7fff001fef97 = t143;
    *(uint8_t*)0x7fff001fef96 = t144;
    *(uint8_t*)0x7fff001fef95 = t145;
    *(uint8_t*)0x7fff001fef94 = t146;
    *(uint8_t*)0x7fff001fef93 = t147;
    *(uint8_t*)0x7fff001fef92 = t148;
    *(uint8_t*)0x7fff001fef91 = t149;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t150;
    *(uint8_t*)0x7fff001fef9e = t151;
    *(uint8_t*)0x7fff001fef9d = t152;
    *(uint8_t*)0x7fff001fef9c = t153;
    *(uint8_t*)0x7fff001fef9b = t154;
    *(uint8_t*)0x7fff001fef9a = t155;
    *(uint8_t*)0x7fff001fef99 = t156;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t157;
    *(uint8_t*)0x7fff001fefb6 = t158;
    *(uint8_t*)0x7fff001fefb5 = t159;
    *(uint8_t*)0x7fff001fefb4 = t160;
    *(uint8_t*)0x7fff001fefb3 = t161;
    *(uint8_t*)0x7fff001fefb2 = t162;
    *(uint8_t*)0x7fff001fefb1 = t163;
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

    // 0x14046dccf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e1f69: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e1f7a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141be8cce: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141be8cde: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141be8cf2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x141be8d01: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x141be8d27: cmp r13, rax
    *(bytes<0>*)<sym> = 0x16586b1149fb2b92;

    // 0x141be8d2d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2894;

    // 0x141be8d3d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1aceb598430aab58;

    // 0x141be8d43: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x141be8d51: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1aceb598430aab57;

    // 0x141be8d57: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141be8d74: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x29;
    *(uint8_t*)0x7fff001fed8e = 0xc3;
    *(uint8_t*)0x7fff001fed8d = 0xc3;
    *(uint8_t*)0x7fff001fed8c = 0x92;
    *(uint8_t*)0x7fff001fed8b = 0xaf;
    *(uint8_t*)0x7fff001fed8a = 0xcd;
    *(uint8_t*)0x7fff001fed89 = 0x17;
    *(uint64_t*)0x7fff001fed88 = v2978;

    // 0x141be8d80: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t164;
    *(uint8_t*)0x7fff001fedce = t165;
    *(uint8_t*)0x7fff001fedcd = t166;
    *(uint8_t*)0x7fff001fedcc = t167;
    *(uint8_t*)0x7fff001fedcb = t168;
    *(uint8_t*)0x7fff001fedca = t169;
    *(uint8_t*)0x7fff001fedc9 = t170;
    *(uint64_t*)0x7fff001fedc8 = v2991;

    // 0x141be8d89: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t171;
    *(uint8_t*)0x7fff001fedc6 = t172;
    *(uint8_t*)0x7fff001fedc5 = t173;
    *(uint8_t*)0x7fff001fedc4 = t174;
    *(uint8_t*)0x7fff001fedc3 = t175;
    *(uint8_t*)0x7fff001fedc2 = t176;
    *(uint8_t*)0x7fff001fedc1 = t177;
    *(uint64_t*)0x7fff001fedc0 = v3004;

    // 0x141be8d92: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t178;
    *(uint8_t*)0x7fff001fecf6 = t179;
    *(uint8_t*)0x7fff001fecf5 = t180;
    *(uint8_t*)0x7fff001fecf4 = t181;
    *(uint8_t*)0x7fff001fecf3 = t182;
    *(uint8_t*)0x7fff001fecf2 = t183;
    *(uint8_t*)0x7fff001fecf1 = t184;
    *(uint64_t*)0x7fff001fecf0 = v3017;

    // 0x141be8da1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t185;
    *(uint8_t*)0x7fff001fed26 = t186;
    *(uint8_t*)0x7fff001fed25 = t187;
    *(uint8_t*)0x7fff001fed24 = t188;
    *(uint8_t*)0x7fff001fed23 = t189;
    *(uint8_t*)0x7fff001fed22 = t190;
    *(uint8_t*)0x7fff001fed21 = t191;
    *(uint64_t*)0x7fff001fed20 = v3030;

    // 0x141be8db8: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3045;

    // 0x141be8dc7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t192;
    *(uint8_t*)0x7fff001fedbe = t193;
    *(uint8_t*)0x7fff001fedbd = t194;
    *(uint8_t*)0x7fff001fedbc = t195;
    *(uint8_t*)0x7fff001fedbb = t196;
    *(uint8_t*)0x7fff001fedba = t197;
    *(uint8_t*)0x7fff001fedb9 = t198;
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x141be8dd3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3071;

    // 0x141be8de2: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t199;
    *(uint8_t*)0x7fff001fed0e = t200;
    *(uint8_t*)0x7fff001fed0d = t201;
    *(uint8_t*)0x7fff001fed0c = t202;
    *(uint8_t*)0x7fff001fed0b = t203;
    *(uint8_t*)0x7fff001fed0a = t204;
    *(uint8_t*)0x7fff001fed09 = t205;
    *(uint64_t*)0x7fff001fed08 = v3084;

    // 0x141be8df1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t206;
    *(uint8_t*)0x7fff001fee16 = t207;
    *(uint8_t*)0x7fff001fee15 = t208;
    *(uint8_t*)0x7fff001fee14 = t209;
    *(uint8_t*)0x7fff001fee13 = t210;
    *(uint8_t*)0x7fff001fee12 = t211;
    *(uint8_t*)0x7fff001fee11 = t212;
    *(uint64_t*)0x7fff001fee10 = v3097;

    // 0x141be8dfd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t213;
    *(uint8_t*)0x7fff001fed16 = t214;
    *(uint8_t*)0x7fff001fed15 = t215;
    *(uint8_t*)0x7fff001fed14 = t216;
    *(uint8_t*)0x7fff001fed13 = t217;
    *(uint8_t*)0x7fff001fed12 = t218;
    *(uint8_t*)0x7fff001fed11 = t219;
    *(uint64_t*)0x7fff001fed10 = v3110;

    // 0x141be8e0c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3123;

    // 0x141be8e1b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3136;

    // 0x141be8e2a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t220;
    *(uint8_t*)0x7fff001fecd6 = t221;
    *(uint8_t*)0x7fff001fecd5 = t222;
    *(uint8_t*)0x7fff001fecd4 = t223;
    *(uint8_t*)0x7fff001fecd3 = t224;
    *(uint8_t*)0x7fff001fecd2 = t225;
    *(uint8_t*)0x7fff001fecd1 = t226;
    *(uint64_t*)0x7fff001fecd0 = v3149;

    // 0x141be8e46: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be8e5d: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x141be8e86: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be8ec0: mov qword ptr [r10 + rdi], rax
    *(uint64_t*)0x7fff001fecc0 = v3319;

    // 0x141be8ed7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3043;

    // 0x141be8f1a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be8f37: mov qword ptr [r10 + rcx], rax
    *(uint64_t*)0x7fff001fecc0 = v3426;

    // 0x141be8f4b: cmp rax, r14
    *(bytes<0>*)<sym> = v3506;

    // 0x141be8f8a: cmp rax, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x8;

    // 0x141be8fe0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3694;

    // 0x141be8ffb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf7dd5cae39b44d12;

    // 0x141be9002: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3750;

    // 0x141be9011: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0xe8;
    *(uint8_t*)0x7fff001fed2e = 0x5b;
    *(uint8_t*)0x7fff001fed2d = 0xe6;
    *(uint8_t*)0x7fff001fed2c = 0xb1;
    *(uint8_t*)0x7fff001fed2b = 0x3c;
    *(uint8_t*)0x7fff001fed2a = 0x46;
    *(uint8_t*)0x7fff001fed29 = 0xaa;
    *(uint64_t*)0x7fff001fed28 = v3767;

    // 0x141be9056: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xe8;
    *(uint8_t*)0x7fff001fed36 = 0x5b;
    *(uint8_t*)0x7fff001fed35 = 0xe6;
    *(uint8_t*)0x7fff001fed34 = 0xb1;
    *(uint8_t*)0x7fff001fed33 = 0x3c;
    *(uint8_t*)0x7fff001fed32 = 0x46;
    *(uint8_t*)0x7fff001fed31 = 0xaa;
    *(uint64_t*)0x7fff001fed30 = v3853;

    // 0x141be90c2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xb3;
    *(uint8_t*)0x7fff001fed1e = 0x98;
    *(uint8_t*)0x7fff001fed1d = 0xb5;
    *(uint8_t*)0x7fff001fed1c = 0xec;
    *(uint8_t*)0x7fff001fed1b = 0xa1;
    *(uint8_t*)0x7fff001fed1a = 0xda;
    *(uint8_t*)0x7fff001fed19 = 0x9b;
    *(uint64_t*)0x7fff001fed18 = v3968;

    // 0x141be90d8: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x18;
    *(uint8_t*)0x7fff001fed06 = 0x64;
    *(uint8_t*)0x7fff001fed05 = 0x22;
    *(uint8_t*)0x7fff001fed04 = 0xaf;
    *(uint8_t*)0x7fff001fed03 = 0xf3;
    *(uint8_t*)0x7fff001fed02 = 0xde;
    *(uint8_t*)0x7fff001fed01 = 0x58;
    *(uint64_t*)0x7fff001fed00 = v3995;

    // 0x141be90e3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4014;

    // 0x141be90f4: mov qword ptr [rax + r8], r10
    *(uint64_t*)0x7fff001fecc0 = v3853;

    // 0x141be9110: movdqu xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x186422aff3de58a8;

    // 0x141be914e: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecc7 = t227;
    *(uint8_t*)0x7fff001fecc6 = t228;
    *(uint8_t*)0x7fff001fecc5 = t229;
    *(uint8_t*)0x7fff001fecc4 = t230;
    *(uint8_t*)0x7fff001fecc3 = t231;
    *(uint8_t*)0x7fff001fecc2 = t232;
    *(uint8_t*)0x7fff001fecc1 = t233;
    *(uint64_t*)0x7fff001fecc0 = v4124;

    // 0x141be9196: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xd8;
    *(uint8_t*)0x7fff001fedf6 = 0x94;
    *(uint8_t*)0x7fff001fedf5 = 0x19;
    *(uint8_t*)0x7fff001fedf4 = 0xd0;
    *(uint8_t*)0x7fff001fedf3 = 0x4;
    *(uint8_t*)0x7fff001fedf2 = 0x26;
    *(uint8_t*)0x7fff001fedf1 = 0xc9;
    *(uint64_t*)0x7fff001fedf0 = v4197;

    // 0x141be91a4: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fecc0 = v4197;

    // 0x141be91f3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x28;
    *(uint8_t*)0x7fff001fecc6 = 0xab;
    *(uint8_t*)0x7fff001fecc5 = 0xe2;
    *(uint8_t*)0x7fff001fecc4 = 0x50;
    *(uint8_t*)0x7fff001fecc3 = 0xc;
    *(uint8_t*)0x7fff001fecc2 = 0x26;
    *(uint8_t*)0x7fff001fecc1 = 0xa9;
    *(uint64_t*)0x7fff001fecc0 = v4287;

    // 0x141be9272: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x28;
    *(uint8_t*)0x7fff001fedae = 0xab;
    *(uint8_t*)0x7fff001fedad = 0xe2;
    *(uint8_t*)0x7fff001fedac = 0x50;
    *(uint8_t*)0x7fff001fedab = 0xc;
    *(uint8_t*)0x7fff001fedaa = 0x26;
    *(uint8_t*)0x7fff001feda9 = 0xa9;
    *(uint64_t*)0x7fff001feda8 = v4448;

    // 0x141be92fb: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3765;

    // 0x141be9326: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4632;

    // 0x141be93c6: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be93cf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be93e1: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x33;
    *(uint8_t*)0x7fff001fed6e = 0x3b;
    *(uint8_t*)0x7fff001fed6d = 0x49;
    *(uint8_t*)0x7fff001fed6c = 0xf7;
    *(uint8_t*)0x7fff001fed6b = 0xa2;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0xe9;
    *(uint64_t*)0x7fff001fed68 = v4874;

    // 0x141be9433: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x33;
    *(uint8_t*)0x7fff001fedde = 0x3b;
    *(uint8_t*)0x7fff001feddd = 0x49;
    *(uint8_t*)0x7fff001feddc = 0xf7;
    *(uint64_t*)0x7fff001fedd8 = v4987;

    // 0x141be955c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3b5cf1185191d1af;

    // 0x141be956c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5349;

    // 0x141be960a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x45;
    *(uint8_t*)0x7fff001fed4e = 0xc;
    *(uint8_t*)0x7fff001fed4d = 0x37;
    *(uint8_t*)0x7fff001fed4c = 0x8f;
    *(uint8_t*)0x7fff001fed4b = 0x26;
    *(uint8_t*)0x7fff001fed4a = 0xc5;
    *(uint8_t*)0x7fff001fed49 = 0x80;
    *(uint64_t*)0x7fff001fed48 = v5524;

    // 0x141be962b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa;
    *(uint8_t*)0x7fff001fed56 = 0xa;
    *(uint8_t*)0x7fff001fed55 = 0xf3;
    *(uint8_t*)0x7fff001fed54 = 0xb;
    *(uint8_t*)0x7fff001fed53 = 0xb6;
    *(uint8_t*)0x7fff001fed52 = 0x4a;
    *(uint8_t*)0x7fff001fed51 = 0x6b;
    *(uint64_t*)0x7fff001fed50 = v5564;

    // 0x141be9671: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x8;
    *(uint8_t*)0x7fff001fed5e = 0x92;
    *(uint8_t*)0x7fff001fed5d = 0xe8;
    *(uint8_t*)0x7fff001fed5c = 0xbe;
    *(uint8_t*)0x7fff001fed5b = 0xef;
    *(uint8_t*)0x7fff001fed5a = 0x4c;
    *(uint8_t*)0x7fff001fed59 = 0x18;
    *(uint64_t*)0x7fff001fed58 = v5644;

    // 0x141be9686: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5672;

    // 0x141be96b2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5724;

    // 0x141be96e5: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xd7;
    *(uint8_t*)0x7fff001fed46 = 0x9c;
    *(uint8_t*)0x7fff001fed45 = 0xce;
    *(uint8_t*)0x7fff001fed44 = 0xfa;
    *(uint8_t*)0x7fff001fed43 = 0x3c;
    *(uint8_t*)0x7fff001fed42 = 0xcc;
    *(uint8_t*)0x7fff001fed41 = 0xbc;
    *(uint64_t*)0x7fff001fed40 = v5795;

    // 0x141be9767: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x76;
    *(uint8_t*)0x7fff001fedb6 = 0x8d;
    *(uint8_t*)0x7fff001fedb5 = 0x30;
    *(uint8_t*)0x7fff001fedb4 = 0x13;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0x95;
    *(uint8_t*)0x7fff001fedb1 = 0x61;
    *(uint64_t*)0x7fff001fedb0 = v2875;

    // 0x141be9784: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5991;

    // 0x141be979c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfeea93233911527a;

    // 0x141be97a3: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141be97e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x56e9055c816f30b6;

    // 0x141be97e7: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141be9827: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd87dc0a826d0e563;

    // 0x141be982e: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141be9861: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x44;
    *(uint8_t*)0x7fff001fed66 = 0x85;
    *(uint8_t*)0x7fff001fed65 = 0xc3;
    *(uint8_t*)0x7fff001fed64 = 0x46;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0x79;
    *(uint8_t*)0x7fff001fed61 = 0xb5;
    *(uint64_t*)0x7fff001fed60 = v6234;

    // 0x141be986e: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x18;
    *(uint8_t*)0x7fff001fed86 = 0x52;
    *(uint8_t*)0x7fff001fed85 = 0x4c;
    *(uint8_t*)0x7fff001fed84 = 0xf4;
    *(uint8_t*)0x7fff001fed83 = 0x8b;
    *(uint8_t*)0x7fff001fed82 = 0xe2;
    *(uint8_t*)0x7fff001fed81 = 0x11;
    *(uint64_t*)0x7fff001fed80 = v5989;

    // 0x141be9878: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6008;

    // 0x141be98f1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6422;

    // 0x141be991d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6475;

    // 0x141be9935: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6dcb16a089988180;

    // 0x141be993c: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141be997e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7a19bbd46d8aaeda;

    // 0x141be9985: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6592;

    // 0x141be99c3: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x33;
    *(uint8_t*)0x7fff001ff00e = 0x3b;
    *(uint8_t*)0x7fff001ff00d = 0x49;
    *(uint8_t*)0x7fff001ff00c = 0xf7;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xe9;
    *(uint64_t*)0x7fff001ff008 = v6649;

    // 0x141be99e3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xeec0665aa76b630;

    // 0x141be99ed: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141be9a81: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x16;
    *(uint8_t*)0x7fff001fedd6 = 0x39;
    *(uint8_t*)0x7fff001fedd5 = 0xb7;
    *(uint8_t*)0x7fff001fedd4 = 0x7a;
    *(uint8_t*)0x7fff001fedd3 = 0x4;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xd7;
    *(uint64_t*)0x7fff001fedd0 = v6895;

    // 0x141be9a9b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6926;

    // 0x141be9b04: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6863;

    // 0x141be9b0f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t234;
    *(uint8_t*)0x7fff001fedce = t235;
    *(uint8_t*)0x7fff001fedcd = t236;
    *(uint8_t*)0x7fff001fedcc = t237;
    *(uint8_t*)0x7fff001fedcb = t238;
    *(uint8_t*)0x7fff001fedca = t239;
    *(uint8_t*)0x7fff001fedc9 = t240;
    *(uint64_t*)0x7fff001fedc8 = v7111;

    // 0x141be9b41: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7173;

    // 0x141be9b74: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t241;
    *(uint8_t*)0x7fff001fedc6 = t242;
    *(uint8_t*)0x7fff001fedc5 = t243;
    *(uint8_t*)0x7fff001fedc4 = t244;
    *(uint8_t*)0x7fff001fedc3 = t245;
    *(uint8_t*)0x7fff001fedc2 = t246;
    *(uint8_t*)0x7fff001fedc1 = t247;
    *(uint64_t*)0x7fff001fedc0 = v7263;

    // 0x141be9b82: or eax, r10d
    *(bytes<0>*)<sym> = t248;

    // 0x141be9b85: lea r8d, [r11 + r10]
    *(bytes<0>*)<sym> = t249;

    // 0x141be9b8c: sub r8d, eax
    *(bytes<0>*)<sym> = t250;

    // 0x141be9b94: mov edi, r10d
    *(bytes<0>*)<sym> = t251;

    // 0x141be9b97: and edi, esi
    *(bytes<0>*)<sym> = t252;

    // 0x141be9b99: and ecx, esi
    *(bytes<0>*)<sym> = t253;

    // 0x141be9b9b: and r8d, esi
    *(bytes<0>*)<sym> = t254;

    // 0x141be9bac: mov r9d, eax
    *(bytes<0>*)<sym> = t255;

    // 0x141be9baf: and r9d, esi
    *(bytes<0>*)<sym> = t256;

    // 0x141be9bb2: lea ebx, [r12 + rax]
    *(bytes<0>*)<sym> = t257;

    // 0x141be9bb6: or eax, r12d
    *(bytes<0>*)<sym> = t258;

    // 0x141be9bbb: cmp edi, ecx
    *(bytes<0>*)<sym> = t259;

    // 0x141be9bc3: cmp r8d, ecx
    *(bytes<0>*)<sym> = t260;

    // 0x141be9bca: add ebx, edx
    *(bytes<0>*)<sym> = t261;

    // 0x141be9bce: and edi, esi
    *(bytes<0>*)<sym> = t262;

    // 0x141be9bd0: sub ebx, eax
    *(bytes<0>*)<sym> = t263;

    // 0x141be9bd2: sub ebx, r13d
    *(bytes<0>*)<sym> = t264;

    // 0x141be9bd5: and esi, ebx
    *(bytes<0>*)<sym> = t265;

    // 0x141be9bee: cmp r9d, edi
    *(bytes<0>*)<sym> = t266;

    // 0x141be9bf5: add r12d, edx
    *(bytes<0>*)<sym> = t267;

    // 0x141be9bf8: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t268;

    // 0x141be9c09: cmp esi, edi
    *(bytes<0>*)<sym> = t269;

    // 0x141be9c0f: add eax, r13d
    *(bytes<0>*)<sym> = t270;

    // 0x141be9c12: neg eax
    *(bytes<0>*)<sym> = t271;

    // 0x141be9c14: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t272;

    // 0x141be9c3a: movzx eax, cl
    *(bytes<0>*)<sym> = t273;
    *(bytes<0>*)<sym> = t274;

    // 0x141be9c9a: or ebx, r12d
    *(bytes<0>*)<sym> = t275;

    // 0x141be9c9d: cmp rsi, r8
    *(bytes<0>*)<sym> = t276;

    // 0x141be9ca0: adc r11d, r12d
    *(bytes<0>*)<sym> = t277;

    // 0x141be9ca6: cmp rsi, rcx
    *(bytes<0>*)<sym> = t278;

    // 0x141be9ca9: sbb r11d, ebx
    *(bytes<0>*)<sym> = t279;

    // 0x141be9cda: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t280;
    *(uint8_t*)0x7fff001fedbe = t281;
    *(uint8_t*)0x7fff001fedbd = t282;
    *(uint8_t*)0x7fff001fedbc = t283;
    *(uint8_t*)0x7fff001fedbb = t284;
    *(uint8_t*)0x7fff001fedba = t285;
    *(uint8_t*)0x7fff001fedb9 = t286;
    *(uint64_t*)0x7fff001fedb8 = v7870;

    // 0x141be9dc3: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x16;
    *(uint8_t*)0x7fff001fee46 = 0x39;
    *(uint8_t*)0x7fff001fee45 = 0xb7;
    *(uint8_t*)0x7fff001fee44 = 0x7a;
    *(uint8_t*)0x7fff001fee43 = 0x4;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xd7;
    *(uint64_t*)0x7fff001fee40 = v8134;

    // 0x141be9dcb: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
    *(uint64_t*)0x7fff001fee48 = v8147;

    // 0x141be9dd4: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
    *(uint64_t*)0x7fff001fee70 = v8160;

    // 0x141be9ddd: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v8173;

    // 0x141be9de5: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x33;
    *(uint8_t*)0x7fff001fef36 = 0x3b;
    *(uint8_t*)0x7fff001fef35 = 0x49;
    *(uint8_t*)0x7fff001fef34 = 0xf7;
    *(uint8_t*)0x7fff001fef33 = 0xa2;
    *(uint8_t*)0x7fff001fef32 = 0x54;
    *(uint8_t*)0x7fff001fef31 = 0xe9;
    *(uint64_t*)0x7fff001fef30 = v7979;

    // 0x141be9e1e: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8255;

    // 0x141be9e26: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8263;

    // 0x141be9e73: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t308;
    *(uint8_t*)0x7fff001fefb6 = t309;
    *(uint8_t*)0x7fff001fefb5 = t310;
    *(uint8_t*)0x7fff001fefb4 = t311;
    *(uint8_t*)0x7fff001fefb3 = t312;
    *(uint8_t*)0x7fff001fefb2 = t313;
    *(uint8_t*)0x7fff001fefb1 = t314;
    *(uint64_t*)0x7fff001fefb0 = v8389;

    // 0x141be9ecf: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x4;
    *(uint8_t*)0x7fff001fefde = 0x92;
    *(uint8_t*)0x7fff001fefdd = 0x8;
    *(uint8_t*)0x7fff001fefdc = 0xed;
    *(uint8_t*)0x7fff001fefdb = 0xb0;
    *(uint8_t*)0x7fff001fefda = 0x55;
    *(uint8_t*)0x7fff001fefd9 = 0xc4;
    *(uint64_t*)0x7fff001fefd8 = v8484;

    // 0x1403d051c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1403d0521;

    // 0x1403d0529: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1403d052d;

    // 0x333b49f7a254fee6: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = 0x66;
```
