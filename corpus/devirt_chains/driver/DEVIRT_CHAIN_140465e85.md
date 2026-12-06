# Devirtualized pseudocode — chain driver_140465e85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140465e85` |
| seed | `0x2a32ef6d3d210c8c` |
| insns_emulated | `4000` |
| expected_insns | `1020` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 969 |
| raw mem_writes | 6986 |
| stmts after lifting | 7955 |
| constant-only writes before fold | 7106 |
| constant-only writes after fold  | 7106 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 6503 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x16ce
```

## CSE common sub-expressions

```
    t1 = (v3192 * v2805)
    t2 = (v3209 & v3181)
    t3 = (v3218 + 0x24)
    t4 = (v3220 & v3181)
    t5 = (v3194 >> 0x21)
    t6 = zext<?>(v3249)
    t7 = concat(0x0, (((~(v3267) & ~(v3271)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3283)
    t9 = (v3284 << 0x21)
   t10 = (v3292 | v3228)
   t11 = (v3306 - v3299)
   t12 = concat(extract<63:8>(v2055), 0x0)
   t13 = (v3393 - v3151)
   t14 = (v3395 + v3373)
   t15 = (v3411 - v3151)
   t16 = (v3457 + v3449)
   t17 = (v3564 & v3181)
   t18 = (v3573 + 0x24)
   t19 = (v3581 & v3181)
   t20 = zext<?>(v3605)
   t21 = concat(0x0, (((~(v3635) & ~(v3639)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3651)
   t23 = (v3652 << 0x21)
   t24 = (v3589 - v3618)
   t25 = (v3667 + v3660)
   t26 = zext<?>(v3731)
   t27 = concat(extract<63:8>(v3732), 0x0)
   t28 = zext<?>(v3741)
   t29 = zext<?>(v3746)
   t30 = concat(extract<63:8>(v3742), -(extract<7:0>((v3734 + v3734))))
   t31 = concat(extract<63:8>(v3744), 0x0)
   t32 = concat(extract<63:8>(v3742), (-(extract<7:0>((v3734 + v3734))) & 0x1f))
   t33 = concat(0x0, -(zext<?>(v3833)))
   t34 = (v3948 ^ v3933)
   t35 = (v3950 * v3933)
   t36 = (v3961 >> 0x3c)
   t37 = (v3970 >> 0x20)
   t38 = (v3972 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t39 = (v3979 ^ v3957)
   t40 = (v3995 ^ v3993)
   t41 = (v3997 * v3993)
   t42 = (v4008 >> 0x3c)
   t43 = (v4017 >> 0x20)
   t44 = (v4019 >> (zext<64>(extract<7:0>(v4010)) & 0x3f))
   t45 = (v3986 * v3933)
   t46 = (v4026 ^ v4004)
   t47 = (v4037 * v3993)
   t48 = concat(0x0, (-(zext<?>(v3833)) << 0x5))
   t49 = concat(extract<63:8>(v3742), ((-(extract<7:0>((v3734 + v3734))) & 0x1f) + (-(zext<?>(v3833)) << 0x5)))
   t50 = concat(extract<63:16>(v3742), 0x0)
   t51 = concat(extract<63:8>(v4073), 0x0)
   t52 = (v4033 ^ v4044)
   t53 = (v4096 ^ v4089)
   t54 = concat(0x0, ((v4110 == 0) ? 0x1 : 0x0))
   t55 = (v4127 ^ v4125)
   t56 = (v4129 * v4125)
   t57 = (v4140 >> 0x3c)
   t58 = (v4149 >> 0x20)
   t59 = (v4151 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
   t60 = (v4158 ^ v4136)
   t61 = (v4171 * v4125)
   t62 = (v4178 ^ v4044)
   t63 = (v4200 ^ v4193)
   t64 = concat(0x0, ((v4214 == 0) ? 0x1 : 0x0))
   t65 = (v4209 | v4105)
   t66 = concat(0x0, ((v4241 == 1) ? 0x1 : 0x0))
   t67 = (v3946 ^ v4245)
   t68 = (v4247 * v4245)
   t69 = (v4258 >> 0x3c)
   t70 = (v4267 >> 0x20)
   t71 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t72 = (v4276 ^ v4254)
   t73 = (v4283 * v4245)
   t74 = (v4290 ^ v4044)
   t75 = concat(0x0, ((v4316 == 0) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v4316 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4335)
   t78 = (v4354 * v3925)
   t79 = (v4388 + v4356)
   t80 = (v5723 ^ v5721)
   t81 = (v5725 * v5721)
   t82 = (v5736 >> 0x3c)
   t83 = (v5745 >> 0x20)
   t84 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
   t85 = (v5754 ^ v5732)
   t86 = (v5779 * v5721)
   t87 = (v5786 ^ v4044)
   t88 = (v5827 + v5819)
   t89 = (v6326 - v6328)
   t90 = (v6352 - v6344)
   t91 = (v6464 + v6462)
   t92 = (v6625 - v6344)
   t93 = zext<?>(v6637)
   t94 = (v6638 - v6344)
   t95 = (v6758 - v6765)
   t96 = (v6775 + v6767)
   t97 = (v6797 - v6789)
   t98 = (v6815 - v6789)
   t99 = (v6838 + v6830)
  t100 = (v6850 - v6789)
  t101 = (v6901 + v6893)
  t102 = (v6943 - v6945)
  t103 = (v6955 + v6947)
  t104 = (v6969 * v6945)
  t105 = (v7023 - v7016)
  t106 = (v7033 + v7025)
  t107 = (v7090 - v7077)
  t108 = (v7106 + v7098)
  t109 = (v7077 + v7016)
  t110 = (v7124 + v7116)
  t111 = (v7159 - v6635)
  t112 = (v7174 + v7166)
  t113 = (v7245 ^ v7241)
  t114 = (v7247 * v7241)
  t115 = (v7258 >> 0x3c)
  t116 = (v7267 >> 0x20)
  t117 = (v7269 >> (zext<64>(extract<7:0>(v7260)) & 0x3f))
  t118 = zext<?>(v7283)
  t119 = zext<?>(v7291)
  t120 = (v7243 ^ v7296)
  t121 = (v7298 * v7296)
  t122 = (v7309 >> 0x3c)
  t123 = (v7318 >> 0x20)
  t124 = (v7320 >> (zext<64>(extract<7:0>(v7311)) & 0x3f))
  t125 = zext<?>(v7334)
  t126 = zext<?>(v7342)
  t127 = zext<?>(v7347)
  t128 = concat(extract<63:8>(v7348), (extract<7:0>(v7347) ^ 0xc0))
  t129 = concat(extract<63:8>(v7348), ((extract<7:0>(v7347) ^ 0xc0) + 0xea))
  t130 = concat(extract<63:8>(v7348), (((extract<7:0>(v7347) ^ 0xc0) + 0xea) + 0x8f))
  t131 = zext<?>(v7410)
  t132 = (v7497 | v4216)
  t133 = (v7506 | v7499)
  t134 = (v7508 | v2953)
  t135 = (v7531 * v7529)
  t136 = (v7537 + v7533)
  t137 = (v7539 * v3086)
  t138 = (v7624 * v7626)
  t139 = (v7655 * v7657)
  t140 = (v7718 + v7726)
  t141 = (v7764 * v7726)
  t142 = (v7766 + v7718)
  t143 = extract<63:56>(v2048)
  t144 = extract<55:48>(v2048)
  t145 = extract<47:40>(v2048)
  t146 = extract<39:32>(v2048)
  t147 = extract<31:24>(v2048)
  t148 = extract<23:16>(v2048)
  t149 = extract<15:8>(v2048)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2057)
  t200 = extract<55:48>(v2057)
  t201 = extract<47:40>(v2057)
  t202 = extract<39:32>(v2057)
  t203 = extract<31:24>(v2057)
  t204 = extract<23:16>(v2057)
  t205 = extract<15:8>(v2057)
  t206 = extract<63:56>(v2403)
  t207 = extract<55:48>(v2403)
  t208 = extract<47:40>(v2403)
  t209 = extract<39:32>(v2403)
  t210 = extract<31:24>(v2403)
  t211 = extract<23:16>(v2403)
  t212 = extract<15:8>(v2403)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2049)
  t221 = extract<55:48>(v2049)
  t222 = extract<47:40>(v2049)
  t223 = extract<39:32>(v2049)
  t224 = extract<31:24>(v2049)
  t225 = extract<23:16>(v2049)
  t226 = extract<15:8>(v2049)
  t227 = extract<63:56>(v2805)
  t228 = extract<55:48>(v2805)
  t229 = extract<47:40>(v2805)
  t230 = extract<39:32>(v2805)
  t231 = extract<31:24>(v2805)
  t232 = extract<23:16>(v2805)
  t233 = extract<15:8>(v2805)
  t234 = extract<63:56>(v2923)
  t235 = extract<55:48>(v2923)
  t236 = extract<47:40>(v2923)
  t237 = extract<39:32>(v2923)
  t238 = extract<31:24>(v2923)
  t239 = extract<23:16>(v2923)
  t240 = extract<15:8>(v2923)
  t241 = extract<63:56>(v3008)
  t242 = extract<55:48>(v3008)
  t243 = extract<47:40>(v3008)
  t244 = extract<39:32>(v3008)
  t245 = extract<31:24>(v3008)
  t246 = extract<23:16>(v3008)
  t247 = extract<15:8>(v3008)
  t248 = extract<63:56>(v3021)
  t249 = extract<55:48>(v3021)
  t250 = extract<47:40>(v3021)
  t251 = extract<39:32>(v3021)
  t252 = extract<31:24>(v3021)
  t253 = extract<23:16>(v3021)
  t254 = extract<15:8>(v3021)
  t255 = extract<63:56>(v3047)
  t256 = extract<55:48>(v3047)
  t257 = extract<47:40>(v3047)
  t258 = extract<39:32>(v3047)
  t259 = extract<31:24>(v3047)
  t260 = extract<23:16>(v3047)
  t261 = extract<15:8>(v3047)
  t262 = extract<63:56>(v3073)
  t263 = extract<55:48>(v3073)
  t264 = extract<47:40>(v3073)
  t265 = extract<39:32>(v3073)
  t266 = extract<31:24>(v3073)
  t267 = extract<23:16>(v3073)
  t268 = extract<15:8>(v3073)
  t269 = extract<63:56>(v3086)
  t270 = extract<55:48>(v3086)
  t271 = extract<47:40>(v3086)
  t272 = extract<39:32>(v3086)
  t273 = extract<31:24>(v3086)
  t274 = extract<23:16>(v3086)
  t275 = extract<15:8>(v3086)
  t276 = extract<63:56>(v3112)
  t277 = extract<55:48>(v3112)
  t278 = extract<47:40>(v3112)
  t279 = extract<39:32>(v3112)
  t280 = extract<31:24>(v3112)
  t281 = extract<23:16>(v3112)
  t282 = extract<15:8>(v3112)
  t283 = extract<63:56>(v3138)
  t284 = extract<55:48>(v3138)
  t285 = extract<47:40>(v3138)
  t286 = extract<39:32>(v3138)
  t287 = extract<31:24>(v3138)
  t288 = extract<23:16>(v3138)
  t289 = extract<15:8>(v3138)
  t290 = extract<63:56>(v3153)
  t291 = extract<55:48>(v3153)
  t292 = extract<47:40>(v3153)
  t293 = extract<39:32>(v3153)
  t294 = extract<31:24>(v3153)
  t295 = extract<23:16>(v3153)
  t296 = extract<15:8>(v3153)
  t297 = extract<63:56>(v3194)
  t298 = extract<55:48>(v3194)
  t299 = extract<47:40>(v3194)
  t300 = extract<39:32>(v3194)
  t301 = extract<31:24>(v3194)
  t302 = extract<23:16>(v3194)
  t303 = extract<15:8>(v3194)
  t304 = extract<31:0>(v3242)
  t305 = -(v3211)
  t306 = (v3228 - v3211)
  t307 = ((extract<31:0>(v3273) + v3249) + zext<?>(v3277))
  t308 = extract<63:56>(v3151)
  t309 = extract<55:48>(v3151)
  t310 = extract<47:40>(v3151)
  t311 = extract<39:32>(v3151)
  t312 = extract<31:24>(v3151)
  t313 = extract<23:16>(v3151)
  t314 = extract<15:8>(v3151)
  t315 = -(v3566)
  t316 = (v3589 - v3566)
  t317 = ((extract<31:0>(v3641) + v3605) + zext<?>(v3645))
  t318 = extract<31:0>(v3320)
  t319 = extract<31:0>((v3734 + v3734))
  t320 = -((-(extract<7:0>((v3734 + v3734))) & 0x1f))
  t321 = extract<63:56>(v4044)
  t322 = extract<55:48>(v4044)
  t323 = extract<47:40>(v4044)
  t324 = extract<39:32>(v4044)
  t325 = extract<31:24>(v4044)
  t326 = extract<23:16>(v4044)
  t327 = extract<15:8>(v4044)
  t328 = (v4294 - v4301)
  t329 = (extract<31:0>(v4333) & extract<31:0>(v4243))
  t330 = extract<63:56>(v4336)
  t331 = extract<55:48>(v4336)
  t332 = extract<47:40>(v4336)
  t333 = extract<39:32>(v4336)
  t334 = extract<31:24>(v4335)
  t335 = extract<23:16>(v4335)
  t336 = extract<15:8>(v4335)
  t337 = (extract<31:0>(v6635) * 0xaea42253)
  t338 = extract<63:56>(v6720)
  t339 = extract<55:48>(v6720)
  t340 = extract<47:40>(v6720)
  t341 = extract<39:32>(v6720)
  t342 = extract<31:24>(v6720)
  t343 = extract<23:16>(v6720)
  t344 = extract<15:8>(v6720)
  t345 = extract<63:56>(v6915)
  t346 = extract<55:48>(v6915)
  t347 = extract<47:40>(v6915)
  t348 = extract<39:32>(v6915)
  t349 = extract<31:24>(v6915)
  t350 = extract<23:16>(v6915)
  t351 = extract<15:8>(v6915)
  t352 = extract<63:56>(v6995)
  t353 = extract<55:48>(v6995)
  t354 = extract<47:40>(v6995)
  t355 = extract<39:32>(v6995)
  t356 = extract<31:24>(v6995)
  t357 = extract<23:16>(v6995)
  t358 = extract<15:8>(v6995)
  t359 = extract<63:56>(v7138)
  t360 = extract<55:48>(v7138)
  t361 = extract<47:40>(v7138)
  t362 = extract<39:32>(v7138)
  t363 = extract<31:24>(v7138)
  t364 = extract<23:16>(v7138)
  t365 = extract<15:8>(v7138)
  t366 = extract<63:56>(v7188)
  t367 = extract<55:48>(v7188)
  t368 = extract<47:40>(v7188)
  t369 = extract<39:32>(v7188)
  t370 = extract<31:24>(v7188)
  t371 = extract<23:16>(v7188)
  t372 = extract<15:8>(v7188)
  t373 = (extract<31:0>(v7254) ^ extract<31:0>(v7276))
  t374 = (0x6d8a5b8d * v7283)
  t375 = (extract<31:0>(v7305) ^ extract<31:0>(v7327))
  t376 = (0x65928a77 * v7334)
  t377 = (v7342 ^ v7291)
  t378 = extract<31:0>(v7402)
  t379 = extract<63:56>(v7547)
  t380 = extract<55:48>(v7547)
  t381 = extract<47:40>(v7547)
  t382 = extract<39:32>(v7547)
  t383 = extract<31:24>(v7547)
  t384 = extract<23:16>(v7547)
  t385 = extract<15:8>(v7547)
  t386 = extract<63:56>(v7636)
  t387 = extract<55:48>(v7636)
  t388 = extract<47:40>(v7636)
  t389 = extract<39:32>(v7636)
  t390 = extract<31:24>(v7636)
  t391 = extract<23:16>(v7636)
  t392 = extract<15:8>(v7636)
  t393 = extract<63:56>(v7667)
  t394 = extract<55:48>(v7667)
  t395 = extract<47:40>(v7667)
  t396 = extract<39:32>(v7667)
  t397 = extract<31:24>(v7667)
  t398 = extract<23:16>(v7667)
  t399 = extract<15:8>(v7667)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14282b302: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14180a25b: mov rbp, rsp
    rbp = v2770;

    // 0x14180a265: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14180a270: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14180a279: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14180a281: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14180a29d: mov rcx, rbx
    rcx = v2831;

    // 0x14180a2c6: mov r8, rsi
    r8 = v2878;

    // 0x14180a2e4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14180a30a: mov rcx, rsi
    rcx = v2953;

    // 0x14180a30d: or rcx, r8
    rcx = v2966;

    // 0x14180a310: imul rdx, rcx
    rdx = v2853;

    // 0x14180a323: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14180a32f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14180a33e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14180a34d: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14180a35c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14180a368: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14180a377: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14180a395: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14180a3b0: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14180a3bf: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x14180a3c7: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14180a3f2: mov rsi, r9
    rsi = v3168;

    // 0x14180a402: imul rdx, rdi
    rdx = t1;

    // 0x14180a40a: lea rdi, [r9 + rdx]
    rdi = v3194;

    // 0x14180a40e: and rdi, rax
    rdi = t2;

    // 0x14180a411: lea r8, [r9 + rdx]
    r8 = v3194;

    // 0x14180a415: add r8, 0x24
    r8 = t3;

    // 0x14180a419: and r8, rax
    r8 = t4;

    // 0x14180a420: shr rdx, 0x21
    rdx = t5;

    // 0x14180a424: add r9d, edx
    r9 = t6;

    // 0x14180a42d: seta r10b
    r10 = t7;

    // 0x14180a434: adc r10d, r9d
    r10 = t8;

    // 0x14180a437: shl r10, 0x21
    r10 = t9;

    // 0x14180a43b: or r10, r8
    r10 = t10;

    // 0x14180a43e: mov rsi, rbx
    rsi = v2831;

    // 0x14180a441: sub rsi, r10
    rsi = t11;

    // 0x14180a444: imul rsi, rcx
    rsi = v3308;

    // 0x14180a448: mov r15b, byte ptr [rsi + r10]
    r15 = t12;

    // 0x14180a485: mov r10, r11
    r10 = v2820;

    // 0x14180a48c: mov rdi, r14
    rdi = v2818;

    // 0x14180a48f: sub rdi, r13
    rdi = t13;

    // 0x14180a492: add rdi, rsi
    rdi = t14;

    // 0x14180a495: mov rsi, rbx
    rsi = v2831;

    // 0x14180a498: sub rsi, r13
    rsi = t15;

    // 0x14180a4a2: mov r8, rcx
    r8 = v3369;

    // 0x14180a4ad: sub rdi, r8
    rdi = v3403;

    // 0x14180a4ba: add r9, rdi
    r9 = t16;

    // 0x14180a4bd: sub rsi, r8
    rsi = v3413;

    // 0x14180a4c0: lea rdi, [r8 + r13]
    rdi = v3151;

    // 0x14180a4c4: mov r11, qword ptr [rbp - 8]
    r11 = v2910;

    // 0x14180a4cc: add rdi, r9
    rdi = v3475;

    // 0x14180a4cf: sub rsi, r9
    rsi = v3467;

    // 0x14180a4ec: mov r13, r10
    r13 = v3380;

    // 0x14180a502: mov rdi, r9
    rdi = v3503;

    // 0x14180a508: mov r8, qword ptr [rbp - 0x38]
    r8 = v3194;

    // 0x14180a50c: lea r10, [r9 + r8]
    r10 = v3562;

    // 0x14180a510: and r10, rax
    r10 = t17;

    // 0x14180a513: add r8, r9
    r8 = v3562;

    // 0x14180a516: add r8, 0x24
    r8 = t18;

    // 0x14180a51a: and r8, rax
    r8 = t19;

    // 0x14180a51d: mov rax, r9
    rax = v3503;

    // 0x14180a524: add eax, edx
    rax = t20;

    // 0x14180a52a: add rbx, rsi
    rbx = v2831;

    // 0x14180a532: seta dl
    rdx = t21;

    // 0x14180a538: adc edx, eax
    rdx = t22;

    // 0x14180a53a: shl rdx, 0x21
    rdx = t23;

    // 0x14180a53e: sub r8, rbx
    r8 = t24;

    // 0x14180a541: add r8, rdx
    r8 = t25;

    // 0x14180a548: add rbx, r8
    rbx = v3618;

    // 0x14180a54f: add r8, rsi
    r8 = v3614;

    // 0x14180a568: mov esi, r15d
    rsi = t26;

    // 0x14180a56b: and sil, r11b
    rsi = t27;

    // 0x14180a56e: lea eax, [r15 + r11]
    rax = t28;

    // 0x14180a572: mov edi, eax
    rdi = t28;

    // 0x14180a574: lea edx, [rsi + rsi]
    rdx = t29;

    // 0x14180a577: sub al, dl
    rax = t30;

    // 0x14180a588: and dil, 0x1f
    rdi = t31;

    // 0x14180a58c: shr r15b, 5
    r15 = t12;

    // 0x14180a596: shr sil, 4
    rsi = t27;

    // 0x14180a5a0: and al, 0x1f
    rax = t32;

    // 0x14180a5a5: sbb dl, sil
    rdx = t33;

    // 0x14180a5ea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2818;

    // 0x14180a612: mov r10, qword ptr [rbp - 0x38]
    r10 = v3194;

    // 0x14180a616: mov r12, r10
    r12 = v3946;

    // 0x14180a619: xor r12, rdi
    r12 = t34;

    // 0x14180a61c: imul r12, rdi
    r12 = t35;

    // 0x14180a620: mov rcx, r12
    rcx = v3957;

    // 0x14180a623: shr rcx, 0x3c
    rcx = t36;

    // 0x14180a627: mov r13, r12
    r13 = v3957;

    // 0x14180a62a: shr r13, 0x20
    r13 = t37;

    // 0x14180a62e: shr r13, cl
    r13 = t38;

    // 0x14180a631: xor r13, r12
    r13 = t39;

    // 0x14180a63e: mov r12, r10
    r12 = v3946;

    // 0x14180a641: xor r12, rsi
    r12 = t40;

    // 0x14180a644: imul r12, rsi
    r12 = t41;

    // 0x14180a648: mov rcx, r12
    rcx = v4004;

    // 0x14180a64b: shr rcx, 0x3c
    rcx = t42;

    // 0x14180a64f: mov r15, r12
    r15 = v4004;

    // 0x14180a652: shr r15, 0x20
    r15 = t43;

    // 0x14180a656: shr r15, cl
    r15 = t44;

    // 0x14180a659: imul r13, rdi
    r13 = t45;

    // 0x14180a65d: xor r15, r12
    r15 = t46;

    // 0x14180a660: imul r15, rsi
    r15 = t47;

    // 0x14180a664: shl dl, 5
    rdx = t48;

    // 0x14180a667: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3060;

    // 0x14180a66b: sub al, cl
    rax = t32;

    // 0x14180a66d: add al, dl
    rax = t49;

    // 0x14180a66f: mul byte ptr [rbp - 8]
    rax = t50;

    // 0x14180a672: add al, cl
    rax = t51;

    // 0x14180a679: xor r13, r15
    r13 = t52;

    // 0x14180a688: xor rdx, r13
    rdx = t53;

    // 0x14180a68b: setne cl
    rcx = t54;

    // 0x14180a69f: mov rdi, r10
    rdi = v3946;

    // 0x14180a6a2: xor rdi, rsi
    rdi = t55;

    // 0x14180a6a5: imul rdi, rsi
    rdi = t56;

    // 0x14180a6a9: mov rcx, rdi
    rcx = v4136;

    // 0x14180a6ac: shr rcx, 0x3c
    rcx = t57;

    // 0x14180a6b0: mov r12, rdi
    r12 = v4136;

    // 0x14180a6b3: shr r12, 0x20
    r12 = t58;

    // 0x14180a6b7: shr r12, cl
    r12 = t59;

    // 0x14180a6ba: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3687;

    // 0x14180a6c2: xor r12, rdi
    r12 = t60;

    // 0x14180a6c5: imul r12, rsi
    r12 = t61;

    // 0x14180a6cd: xor r12, r15
    r12 = t62;

    // 0x14180a6dc: xor rcx, r12
    rcx = t63;

    // 0x14180a6df: setne al
    rax = t64;

    // 0x14180a6e8: or rcx, rdx
    rcx = t65;

    // 0x14180a6eb: sete al
    rax = t66;

    // 0x14180a6f8: xor r10, rdx
    r10 = t67;

    // 0x14180a6fb: imul r10, rdx
    r10 = t68;

    // 0x14180a6ff: mov rcx, r10
    rcx = v4254;

    // 0x14180a702: shr rcx, 0x3c
    rcx = t69;

    // 0x14180a706: mov rdi, r10
    rdi = v4254;

    // 0x14180a709: shr rdi, 0x20
    rdi = t70;

    // 0x14180a70d: shr rdi, cl
    rdi = t71;

    // 0x14180a710: xor rdi, r10
    rdi = t72;

    // 0x14180a713: imul rdi, rdx
    rdi = t73;

    // 0x14180a717: xor rdi, r15
    rdi = t74;

    // 0x14180a729: setne dl
    rdx = t75;

    // 0x14180a738: sete cl
    rcx = t76;

    // 0x14180a73b: and ecx, eax
    rcx = t77;

    // 0x14180a741: mov rax, rcx
    rax = v4336;

    // 0x14180a744: imul rax, rbx
    rax = t78;

    // 0x14180a748: add r9, r11
    r9 = v3849;

    // 0x14180a74e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2818;

    // 0x14180a762: add rcx, rax
    rcx = t79;

    // 0x14180a765: mov r11, qword ptr [rbp - 8]
    r11 = v2910;

    // 0x14180a777: mov r13, qword ptr [rbp - 0x80]
    r13 = v3525;

    // 0x14180a781: sub rax, rcx
    rax = v4421;

    // 0x14180a794: add r9, rcx
    r9 = v4447;

    // 0x14180a797: mov r8, qword ptr [rbp - 0x10]
    r8 = v2878;

    // 0x14180a79f: add r9, rdx
    r9 = v4455;

    // 0x14180a7a2: mov r10, r9
    r10 = v4469;

    // 0x14180a7d9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3034;

    // 0x14180a7e0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3503;

    // 0x14180a7e4: sub rcx, rdi
    rcx = v4517;

    // 0x14180a7ef: sub rcx, rax
    rcx = v4521;

    // 0x14180a805: add rax, rdi
    rax = v4519;

    // 0x14180a80c: add rax, rdx
    rax = v4582;

    // 0x14180a80f: sub rsi, rdx
    rsi = v4566;

    // 0x14180a82d: mov r8, rdi
    r8 = v4519;

    // 0x14180a830: xor r8, rdx
    r8 = v4616;

    // 0x14180a837: mov rcx, r8
    rcx = v4627;

    // 0x14180a83e: mov rsi, r8
    rsi = v4627;

    // 0x14180a848: add r15, rax
    r15 = v4586;

    // 0x14180a85c: mov r8, rdi
    r8 = v4519;

    // 0x14180a85f: xor r8, rax
    r8 = v4675;

    // 0x14180a866: mov rcx, r8
    rcx = v4686;

    // 0x14180a86d: mov rdx, r8
    rdx = v4686;

    // 0x14180a898: mov r11, rdi
    r11 = v4519;

    // 0x14180a89b: xor r11, r8
    r11 = v4743;

    // 0x14180a8a2: mov rcx, r11
    rcx = v4754;

    // 0x14180a8a9: mov rsi, r11
    rsi = v4754;

    // 0x14180a8b0: shr rsi, cl
    rsi = v4769;

    // 0x14180a8c7: mov r11, rdi
    r11 = v4519;

    // 0x14180a8ca: xor r11, r8
    r11 = v4801;

    // 0x14180a8d1: mov rcx, r11
    rcx = v4812;

    // 0x14180a8d8: mov rbx, r11
    rbx = v4812;

    // 0x14180a8df: shr rbx, cl
    rbx = v4827;

    // 0x14180a919: mov rax, rdi
    rax = v4519;

    // 0x14180a91c: xor rax, r8
    rax = v4893;

    // 0x14180a923: mov rcx, rax
    rcx = v4904;

    // 0x14180a92a: mov r11, rax
    r11 = v4904;

    // 0x14180a966: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3060;

    // 0x14180a96a: mov r9, rdi
    r9 = v4985;

    // 0x14180a96d: xor r9, rdx
    r9 = v4983;

    // 0x14180a974: mov rcx, r9
    rcx = v4996;

    // 0x14180a97b: mov r8, r9
    r8 = v4996;

    // 0x14180a98f: mov rbx, rdi
    rbx = v4985;

    // 0x14180a992: xor rbx, r11
    rbx = v5025;

    // 0x14180a999: mov rcx, rbx
    rcx = v5036;

    // 0x14180a9a0: mov rsi, rbx
    rsi = v5036;

    // 0x14180a9d2: mov r9, rdi
    r9 = v4985;

    // 0x14180a9d5: xor r9, r8
    r9 = v5103;

    // 0x14180a9dc: mov rcx, r9
    rcx = v5114;

    // 0x14180a9e3: mov r11, r9
    r11 = v5114;

    // 0x14180aa0e: mov r11, rdi
    r11 = v4985;

    // 0x14180aa11: xor r11, r8
    r11 = v5170;

    // 0x14180aa18: mov rcx, r11
    rcx = v5181;

    // 0x14180aa1f: mov rbx, r11
    rbx = v5181;

    // 0x14180aa4a: mov r12, qword ptr [rbp - 0x20]
    r12 = v3369;

    // 0x14180aa5f: sub r8, r14
    r8 = v5270;

    // 0x14180aa6e: mov rbx, rax
    rbx = v5298;

    // 0x14180aa7b: mov r9, rdi
    r9 = v4985;

    // 0x14180aa7e: mov r11, rdi
    r11 = v4985;

    // 0x14180aa81: xor r9, rdx
    r9 = v5302;

    // 0x14180aa88: mov rcx, r9
    rcx = v5315;

    // 0x14180aa8f: mov rax, r9
    rax = v5315;

    // 0x14180aaaa: mov r15, rbx
    r15 = v5357;

    // 0x14180aabf: add r8, r14
    r8 = v5244;

    // 0x14180aac2: sub rax, r8
    rax = v5388;

    // 0x14180aacf: mov r14, qword ptr [rbp - 0x58]
    r14 = v3168;

    // 0x14180aad3: mov rdi, r14
    rdi = v5424;

    // 0x14180aad6: xor rdi, rsi
    rdi = v5422;

    // 0x14180aadd: mov rcx, rdi
    rcx = v5435;

    // 0x14180aae4: mov rdx, rdi
    rdx = v5435;

    // 0x14180ab0c: mov rdi, r14
    rdi = v5424;

    // 0x14180ab0f: xor rdi, rsi
    rdi = v5485;

    // 0x14180ab16: mov rcx, rdi
    rcx = v5496;

    // 0x14180ab1d: mov rax, rdi
    rax = v5496;

    // 0x14180ab24: shr rax, cl
    rax = v5511;

    // 0x14180ab3b: mov r9, r14
    r9 = v5424;

    // 0x14180ab3e: xor r9, rdi
    r9 = v5543;

    // 0x14180ab45: mov rcx, r9
    rcx = v5554;

    // 0x14180ab4c: mov rsi, r9
    rsi = v5554;

    // 0x14180ab77: mov r9, r14
    r9 = v5424;

    // 0x14180ab7a: xor r9, rdx
    r9 = v5610;

    // 0x14180ab81: mov rcx, r9
    rcx = v5621;

    // 0x14180ab88: mov rdi, r9
    rdi = v5621;

    // 0x14180abc7: add rbx, r8
    rbx = v5406;

    // 0x14180abd4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3194;

    // 0x14180abd8: xor rdx, rax
    rdx = t80;

    // 0x14180abdb: imul rdx, rax
    rdx = t81;

    // 0x14180abdf: mov rcx, rdx
    rcx = v5732;

    // 0x14180abe2: shr rcx, 0x3c
    rcx = t82;

    // 0x14180abe6: mov rdi, rdx
    rdi = v5732;

    // 0x14180abe9: shr rdi, 0x20
    rdi = t83;

    // 0x14180abed: shr rdi, cl
    rdi = t84;

    // 0x14180abf0: mov rcx, qword ptr [rbp - 8]
    rcx = v2910;

    // 0x14180abf7: mov r12, qword ptr [rbp - 0x48]
    r12 = v4336;

    // 0x14180abfe: xor rdi, rdx
    rdi = t85;

    // 0x14180ac01: imul rdi, rax
    rdi = t86;

    // 0x14180ac05: xor rdi, qword ptr [rbp - 0x50]
    rdi = t87;

    // 0x14180ac13: sub rdx, rbx
    rdx = v5797;

    // 0x14180ac1a: sub rdi, rbx
    rdi = v5790;

    // 0x14180ac1d: sub rdi, rdx
    rdi = v5811;

    // 0x14180ac2a: add rsi, rdi
    rsi = t88;

    // 0x14180ac49: mov r8, rdi
    r8 = v5841;

    // 0x14180ac4c: xor r8, r9
    r8 = v5845;

    // 0x14180ac53: mov rcx, r8
    rcx = v5856;

    // 0x14180ac5a: mov rax, r8
    rax = v5856;

    // 0x14180ac71: mov r11, rdi
    r11 = v5841;

    // 0x14180ac74: xor r11, r10
    r11 = v5892;

    // 0x14180ac7b: mov rcx, r11
    rcx = v5903;

    // 0x14180ac82: mov r8, r11
    r8 = v5903;

    // 0x14180aca4: mov r10, rdi
    r10 = v5841;

    // 0x14180aca7: xor r10, r9
    r10 = v5954;

    // 0x14180acae: mov rcx, r10
    rcx = v5965;

    // 0x14180acb5: mov r11, r10
    r11 = v5965;

    // 0x14180acf0: mov r9, rdi
    r9 = v5841;

    // 0x14180acf3: xor r9, rax
    r9 = v6037;

    // 0x14180acfa: mov rcx, r9
    rcx = v6048;

    // 0x14180ad01: mov r11, r9
    r11 = v6048;

    // 0x14180ad26: mov r14, qword ptr [rbp - 0x10]
    r14 = v2878;

    // 0x14180ad34: add r13, rbx
    r13 = v5713;

    // 0x14180ad41: sub r9, r13
    r9 = v6129;

    // 0x14180ad61: xor rdi, r10
    rdi = v6172;

    // 0x14180ad68: mov rcx, rdi
    rcx = v6181;

    // 0x14180ad6f: mov r11, rdi
    r11 = v6181;

    // 0x14180ad86: sub r11, rbx
    r11 = v6228;

    // 0x14180ad89: sub r11, rdx
    r11 = v6235;

    // 0x14180ad8c: sub r11, rsi
    r11 = v6243;

    // 0x14180ad8f: sub r11, r9
    r11 = v6251;

    // 0x14180ad9f: add r13, qword ptr [rbp - 0x98]
    r13 = v2792;

    // 0x14180ada6: add r13, r9
    r13 = v6277;

    // 0x14180adba: add r13, rdx
    r13 = v6299;

    // 0x14180adc1: mov r9, qword ptr [rbp - 0x70]
    r9 = v2995;

    // 0x14180adc5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3112;

    // 0x14180adc9: sub r9, rdx
    r9 = t89;

    // 0x14180adcc: mov r10, qword ptr [rbp - 0x28]
    r10 = v5252;

    // 0x14180add4: add r9, rdx
    r9 = v6328;

    // 0x14180add7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x14180addb: sub rsi, r9
    rsi = t90;

    // 0x14180adde: mov r14, r15
    r14 = v5763;

    // 0x14180ade1: mov rdx, r15
    rdx = v5763;

    // 0x14180ade4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5357;

    // 0x14180ade8: or rdx, rdi
    rdx = v6366;

    // 0x14180ae08: add r8, rdx
    r8 = v6392;

    // 0x14180ae13: sub rdx, r8
    rdx = v6388;

    // 0x14180ae20: add rbx, rdx
    rbx = v6425;

    // 0x14180ae2f: sub rsi, rdi
    rsi = v6354;

    // 0x14180ae32: mov r8, rsi
    r8 = v6454;

    // 0x14180ae3f: add rsi, r8
    rsi = t91;

    // 0x14180ae42: sub rdx, rbx
    rdx = v6417;

    // 0x14180ae45: add rcx, rdx
    rcx = v6297;

    // 0x14180ae57: sub rdx, rcx
    rdx = v6474;

    // 0x14180ae64: add rcx, rdx
    rcx = v6521;

    // 0x14180ae67: mov r15, r12
    r15 = v5772;

    // 0x14180ae72: sub rdx, rcx
    rdx = v6513;

    // 0x14180ae7f: add r8, rdx
    r8 = v6556;

    // 0x14180ae82: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6139;

    // 0x14180ae8e: sub rdx, r8
    rdx = v6548;

    // 0x14180ae9b: add r8, rdx
    r8 = v6591;

    // 0x14180aea6: mov r8, rax
    r8 = v6210;

    // 0x14180aea9: or r8, rcx
    r8 = v6566;

    // 0x14180aeac: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3073;

    // 0x14180aeb3: sub rdx, r9
    rdx = t92;

    // 0x14180aeb6: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3047;

    // 0x14180aebd: imul eax, r13d, 0xaea42253
    rax = t93;

    // 0x14180aec4: sub rax, r9
    rax = t94;

    // 0x14180aec7: lea rcx, [r9 + rdi]
    rcx = v6344;

    // 0x14180aecb: sub rdx, rdi
    rdx = v6627;

    // 0x14180aece: sub rax, rdi
    rax = v6642;

    // 0x14180aed5: add rcx, rsi
    rcx = v6650;

    // 0x14180aed8: sub rdx, rsi
    rdx = v6652;

    // 0x14180aedb: sub rax, rsi
    rax = v6660;

    // 0x14180aee2: add rcx, rdx
    rcx = v6672;

    // 0x14180aee5: sub rax, rdx
    rax = v6688;

    // 0x14180aeec: add rax, rcx
    rax = v6700;

    // 0x14180aeef: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2673;

    // 0x14180aef6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6307;

    // 0x14180af0b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3525;

    // 0x14180af12: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3086;

    // 0x14180af19: sub rax, rdx
    rax = t95;

    // 0x14180af26: add rcx, rax
    rcx = t96;

    // 0x14180af2d: add rcx, rdx
    rcx = v6765;

    // 0x14180af30: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2923;

    // 0x14180af37: sub rdx, rcx
    rdx = t97;

    // 0x14180af3a: mov r11, qword ptr [rbp - 8]
    r11 = v6368;

    // 0x14180af4f: sub rax, rcx
    rax = t98;

    // 0x14180af52: sub rax, rdx
    rax = v6822;

    // 0x14180af5f: add rsi, rax
    rsi = t99;

    // 0x14180af6f: sub rax, rcx
    rax = t100;

    // 0x14180af72: add rcx, rdx
    rcx = v6789;

    // 0x14180af75: sub rax, rdx
    rax = v6857;

    // 0x14180af7c: add rcx, rsi
    rcx = v6865;

    // 0x14180af7f: sub rax, rsi
    rax = v6873;

    // 0x14180af8c: add rsi, rax
    rsi = t101;

    // 0x14180af93: add rsi, rcx
    rsi = v6885;

    // 0x14180afa7: mov rax, r10
    rax = v6936;

    // 0x14180afaa: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3008;

    // 0x14180afb1: sub rax, rdx
    rax = t102;

    // 0x14180afbe: add rcx, rax
    rcx = t103;

    // 0x14180afcf: imul rax, rdx
    rax = t104;

    // 0x14180afd3: sub rax, rcx
    rax = v6971;

    // 0x14180afda: add rax, rcx
    rax = v6965;

    // 0x14180afdd: add rax, rdx
    rax = v6945;

    // 0x14180aff1: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3021;

    // 0x14180aff8: sub rcx, r9
    rcx = t105;

    // 0x14180b005: add rax, rcx
    rax = t106;

    // 0x14180b012: or rcx, qword ptr [rbp - 0xd0]
    rcx = v3339;

    // 0x14180b019: or rcx, r12
    rcx = v7056;

    // 0x14180b01c: or rcx, r11
    rcx = v7063;

    // 0x14180b01f: imul rcx, rax
    rcx = v7035;

    // 0x14180b033: sub rax, rcx
    rax = t107;

    // 0x14180b040: add r12, rax
    r12 = t108;

    // 0x14180b043: add rcx, r9
    rcx = t109;

    // 0x14180b050: add rax, rcx
    rax = t110;

    // 0x14180b057: add rax, r12
    rax = v7126;

    // 0x14180b06e: sub rax, r13
    rax = t111;

    // 0x14180b07b: add r12, rax
    r12 = t112;

    // 0x14180b082: add r12, r13
    r12 = v6635;

    // 0x14180b08d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3716;

    // 0x14180b0b8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3194;

    // 0x14180b0bc: mov rax, rsi
    rax = v7243;

    // 0x14180b0bf: xor rax, r12
    rax = t113;

    // 0x14180b0c2: imul rax, r12
    rax = t114;

    // 0x14180b0c6: mov rcx, rax
    rcx = v7254;

    // 0x14180b0c9: shr rcx, 0x3c
    rcx = t115;

    // 0x14180b0cd: mov rdx, rax
    rdx = v7254;

    // 0x14180b0d0: shr rdx, 0x20
    rdx = t116;

    // 0x14180b0d4: shr rdx, cl
    rdx = t117;

    // 0x14180b0d7: xor eax, edx
    rax = t118;

    // 0x14180b0d9: imul r12d, eax
    r12 = t119;

    // 0x14180b0e7: xor rsi, rax
    rsi = t120;

    // 0x14180b0ea: imul rsi, rax
    rsi = t121;

    // 0x14180b0ee: mov rcx, rsi
    rcx = v7305;

    // 0x14180b0f1: shr rcx, 0x3c
    rcx = t122;

    // 0x14180b0f5: mov rdx, rsi
    rdx = v7305;

    // 0x14180b0f8: shr rdx, 0x20
    rdx = t123;

    // 0x14180b0fc: shr rdx, cl
    rdx = t124;

    // 0x14180b0ff: xor esi, edx
    rsi = t125;

    // 0x14180b101: imul eax, esi
    rax = t126;

    // 0x14180b104: xor eax, r12d
    rax = t127;

    // 0x14180b119: xor al, 0xc0
    rax = t128;

    // 0x14180b11b: add al, cl
    rax = t129;

    // 0x14180b11d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3060;

    // 0x14180b121: sub r13, rdi
    r13 = v7237;

    // 0x14180b128: add al, 0x8f
    rax = t130;

    // 0x14180b12a: mov ecx, eax
    rcx = t131;

    // 0x14180b12f: mov rcx, rdi
    rcx = v7388;

    // 0x14180b132: sub r11, rdi
    r11 = v7413;

    // 0x14180b147: sub r11, r13
    r11 = v7422;

    // 0x14180b14a: sub rcx, r13
    rcx = v7434;

    // 0x14180b151: add rax, r11
    rax = v7454;

    // 0x14180b154: sub rcx, r11
    rcx = v7446;

    // 0x14180b15b: add rcx, rax
    rcx = v7458;

    // 0x14180b165: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4318;

    // 0x14180b16c: or rcx, qword ptr [rbp - 0x78]
    rcx = t132;

    // 0x14180b170: mov rax, qword ptr [rbp - 0xb0]
    rax = v4112;

    // 0x14180b177: or rax, rcx
    rax = t133;

    // 0x14180b17a: or rax, qword ptr [rbp - 0x110]
    rax = t134;

    // 0x14180b181: or rax, r8
    rax = v7515;

    // 0x14180b184: mov rcx, rax
    rcx = v7522;

    // 0x14180b191: imul rax, rcx
    rax = t135;

    // 0x14180b19f: add rcx, rax
    rcx = t136;

    // 0x14180b1a2: imul rcx, qword ptr [rbp - 0x88]
    rcx = t137;

    // 0x14180b1bb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3099;

    // 0x14180b1ca: add rax, rcx
    rax = v7564;

    // 0x14180b1de: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3125;

    // 0x14180b1ed: add rax, rcx
    rax = v7595;

    // 0x14180b201: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3138;

    // 0x14180b208: imul rax, rcx
    rax = t138;

    // 0x14180b210: add rax, rcx
    rax = v7626;

    // 0x14180b224: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3151;

    // 0x14180b22b: imul rax, rcx
    rax = t139;

    // 0x14180b233: add rax, rcx
    rax = v7657;

    // 0x14180b252: add rax, rdx
    rax = v7357;

    // 0x14180b262: mov r13, qword ptr [rbp - 0x118]
    r13 = v3153;

    // 0x14180b269: lea rdx, [rcx + r13]
    rdx = t140;

    // 0x14180b275: sub r10, rdx
    r10 = v7734;

    // 0x14180b293: imul rdi, r13
    rdi = t141;

    // 0x14180b297: add rdi, rcx
    rdi = t142;

    // 0x14180b29a: sub rdi, rdx
    rdi = v7770;

    // 0x14180b29d: sub rdi, rsi
    rdi = v7778;

    // 0x14180b2a4: add rdx, rax
    rdx = v7708;

    // 0x14180b2a7: add rdx, rsi
    rdx = v7798;

    // 0x14180b2b7: add rax, rdi
    rax = v7816;

    // 0x14180b2cb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5388;

    // 0x14180b2dd: mov rdx, rcx
    rdx = v7859;

    // 0x14180b2ed: add rcx, rax
    rcx = v7871;

    // 0x14180b306: add rax, qword ptr [rbp - 0x90]
    rax = v3034;

    // 0x14180b30d: add rax, qword ptr [rbp - 0x70]
    rax = v7904;

    // 0x14180b311: add rax, qword ptr [rbp - 0x68]
    rax = v7912;

    // 0x14180b315: add rax, qword ptr [rbp - 0x60]
    rax = v7920;

    // 0x14180b319: add rax, qword ptr [rbp - 0x50]
    rax = v7928;

    // 0x14180b31d: add rax, qword ptr [rbp - 0x40]
    rax = v7936;

    // 0x14180b321: add rax, qword ptr [rbp - 0x48]
    rax = v7944;

    // 0x14180b336: mov r12, rbx
    r12 = v6728;

    // 0x14180b340: pop rbp
    rbp = v2057;

    // 0x1403987dd: mov rsp, r12
    rsp = v7978;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6720;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6915;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6995;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7138;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7188;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7478;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7547;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7574;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7605;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7636;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7667;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7824;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403987ed: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint8_t*)0x7fff001fee77 = t150;
    *(uint8_t*)0x7fff001fee76 = t151;
    *(uint8_t*)0x7fff001fee75 = t152;
    *(uint8_t*)0x7fff001fee74 = t153;
    *(uint8_t*)0x7fff001fee73 = t154;
    *(uint8_t*)0x7fff001fee72 = t155;
    *(uint8_t*)0x7fff001fee71 = t156;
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
    *(uint8_t*)0x7fff001fee97 = t157;
    *(uint8_t*)0x7fff001fee96 = t158;
    *(uint8_t*)0x7fff001fee95 = t159;
    *(uint8_t*)0x7fff001fee94 = t160;
    *(uint8_t*)0x7fff001fee93 = t161;
    *(uint8_t*)0x7fff001fee92 = t162;
    *(uint8_t*)0x7fff001fee91 = t163;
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
    *(uint8_t*)0x7fff001feecf = t164;
    *(uint8_t*)0x7fff001feece = t165;
    *(uint8_t*)0x7fff001feecd = t166;
    *(uint8_t*)0x7fff001feecc = t167;
    *(uint8_t*)0x7fff001feecb = t168;
    *(uint8_t*)0x7fff001feeca = t169;
    *(uint8_t*)0x7fff001feec9 = t170;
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
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001fef2f = t178;
    *(uint8_t*)0x7fff001fef2e = t179;
    *(uint8_t*)0x7fff001fef2d = t180;
    *(uint8_t*)0x7fff001fef2c = t181;
    *(uint8_t*)0x7fff001fef2b = t182;
    *(uint8_t*)0x7fff001fef2a = t183;
    *(uint8_t*)0x7fff001fef29 = t184;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t206;
    *(uint8_t*)0x7fff001fef96 = t207;
    *(uint8_t*)0x7fff001fef95 = t208;
    *(uint8_t*)0x7fff001fef94 = t209;
    *(uint8_t*)0x7fff001fef93 = t210;
    *(uint8_t*)0x7fff001fef92 = t211;
    *(uint8_t*)0x7fff001fef91 = t212;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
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
    *(uint8_t*)0x7fff001fefb7 = t220;
    *(uint8_t*)0x7fff001fefb6 = t221;
    *(uint8_t*)0x7fff001fefb5 = t222;
    *(uint8_t*)0x7fff001fefb4 = t223;
    *(uint8_t*)0x7fff001fefb3 = t224;
    *(uint8_t*)0x7fff001fefb2 = t225;
    *(uint8_t*)0x7fff001fefb1 = t226;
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

    // 0x140465e9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14282b313: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14282b324: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14180a25a: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14180a269: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x7d;
    *(uint8_t*)0x7fff001fed9e = 0x36;
    *(uint8_t*)0x7fff001fed9d = 0x53;
    *(uint8_t*)0x7fff001fed9c = 0x8e;
    *(uint8_t*)0x7fff001fed9b = 0x78;
    *(uint8_t*)0x7fff001fed9a = 0xef;
    *(uint8_t*)0x7fff001fed99 = 0x76;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x14180a275: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t227;
    *(uint8_t*)0x7fff001fedd6 = t228;
    *(uint8_t*)0x7fff001fedd5 = t229;
    *(uint8_t*)0x7fff001fedd4 = t230;
    *(uint8_t*)0x7fff001fedd3 = t231;
    *(uint8_t*)0x7fff001fedd2 = t232;
    *(uint8_t*)0x7fff001fedd1 = t233;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x14180a2bf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x701637c9e90c6bd2;

    // 0x14180a2c9: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x14180a2d9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9efd7b9c14b7e928;

    // 0x14180a2e0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2910;

    // 0x14180a2e9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t234;
    *(uint8_t*)0x7fff001fed5e = t235;
    *(uint8_t*)0x7fff001fed5d = t236;
    *(uint8_t*)0x7fff001fed5c = t237;
    *(uint8_t*)0x7fff001fed5b = t238;
    *(uint8_t*)0x7fff001fed5a = t239;
    *(uint8_t*)0x7fff001fed59 = t240;
    *(uint64_t*)0x7fff001fed58 = v2923;

    // 0x14180a2fc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9efd7b9c14b7e927;

    // 0x14180a303: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2953;

    // 0x14180a31f: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2995;

    // 0x14180a328: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t241;
    *(uint8_t*)0x7fff001fed56 = t242;
    *(uint8_t*)0x7fff001fed55 = t243;
    *(uint8_t*)0x7fff001fed54 = t244;
    *(uint8_t*)0x7fff001fed53 = t245;
    *(uint8_t*)0x7fff001fed52 = t246;
    *(uint8_t*)0x7fff001fed51 = t247;
    *(uint64_t*)0x7fff001fed50 = v3008;

    // 0x14180a337: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t248;
    *(uint8_t*)0x7fff001fed4e = t249;
    *(uint8_t*)0x7fff001fed4d = t250;
    *(uint8_t*)0x7fff001fed4c = t251;
    *(uint8_t*)0x7fff001fed4b = t252;
    *(uint8_t*)0x7fff001fed4a = t253;
    *(uint8_t*)0x7fff001fed49 = t254;
    *(uint64_t*)0x7fff001fed48 = v3021;

    // 0x14180a346: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3034;

    // 0x14180a355: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t255;
    *(uint8_t*)0x7fff001fed6e = t256;
    *(uint8_t*)0x7fff001fed6d = t257;
    *(uint8_t*)0x7fff001fed6c = t258;
    *(uint8_t*)0x7fff001fed6b = t259;
    *(uint8_t*)0x7fff001fed6a = t260;
    *(uint8_t*)0x7fff001fed69 = t261;
    *(uint64_t*)0x7fff001fed68 = v3047;

    // 0x14180a364: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3060;

    // 0x14180a370: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t262;
    *(uint8_t*)0x7fff001fed76 = t263;
    *(uint8_t*)0x7fff001fed75 = t264;
    *(uint8_t*)0x7fff001fed74 = t265;
    *(uint8_t*)0x7fff001fed73 = t266;
    *(uint8_t*)0x7fff001fed72 = t267;
    *(uint8_t*)0x7fff001fed71 = t268;
    *(uint64_t*)0x7fff001fed70 = v3073;

    // 0x14180a37f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t269;
    *(uint8_t*)0x7fff001fedae = t270;
    *(uint8_t*)0x7fff001fedad = t271;
    *(uint8_t*)0x7fff001fedac = t272;
    *(uint8_t*)0x7fff001fedab = t273;
    *(uint8_t*)0x7fff001fedaa = t274;
    *(uint8_t*)0x7fff001feda9 = t275;
    *(uint64_t*)0x7fff001feda8 = v3086;

    // 0x14180a38e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3099;

    // 0x14180a39d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t276;
    *(uint8_t*)0x7fff001fedce = t277;
    *(uint8_t*)0x7fff001fedcd = t278;
    *(uint8_t*)0x7fff001fedcc = t279;
    *(uint8_t*)0x7fff001fedcb = t280;
    *(uint8_t*)0x7fff001fedca = t281;
    *(uint8_t*)0x7fff001fedc9 = t282;
    *(uint64_t*)0x7fff001fedc8 = v3112;

    // 0x14180a3a9: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3125;

    // 0x14180a3b8: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t283;
    *(uint8_t*)0x7fff001fed2e = t284;
    *(uint8_t*)0x7fff001fed2d = t285;
    *(uint8_t*)0x7fff001fed2c = t286;
    *(uint8_t*)0x7fff001fed2b = t287;
    *(uint8_t*)0x7fff001fed2a = t288;
    *(uint8_t*)0x7fff001fed29 = t289;
    *(uint64_t*)0x7fff001fed28 = v3138;

    // 0x14180a3cf: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t290;
    *(uint8_t*)0x7fff001fed1e = t291;
    *(uint8_t*)0x7fff001fed1d = t292;
    *(uint8_t*)0x7fff001fed1c = t293;
    *(uint8_t*)0x7fff001fed1b = t294;
    *(uint8_t*)0x7fff001fed1a = t295;
    *(uint8_t*)0x7fff001fed19 = t296;
    *(uint64_t*)0x7fff001fed18 = v3153;

    // 0x14180a3e4: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3168;

    // 0x14180a406: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t297;
    *(uint8_t*)0x7fff001fedfe = t298;
    *(uint8_t*)0x7fff001fedfd = t299;
    *(uint8_t*)0x7fff001fedfc = t300;
    *(uint8_t*)0x7fff001fedfb = t301;
    *(uint8_t*)0x7fff001fedfa = t302;
    *(uint8_t*)0x7fff001fedf9 = t303;
    *(uint64_t*)0x7fff001fedf8 = v3194;

    // 0x14180a424: add r9d, edx
    *(bytes<0>*)<sym> = t304;

    // 0x14180a42a: cmp rsi, rdi
    *(bytes<0>*)<sym> = t305;

    // 0x14180a431: cmp r8, rdi
    *(bytes<0>*)<sym> = t306;

    // 0x14180a434: adc r10d, r9d
    *(bytes<0>*)<sym> = t307;

    // 0x14180a458: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xf97904c7d3bc52ff;

    // 0x14180a45f: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3339;

    // 0x14180a472: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xf97904c7d3bc5300;

    // 0x14180a488: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x14180a49b: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t308;
    *(uint8_t*)0x7fff001fed46 = t309;
    *(uint8_t*)0x7fff001fed45 = t310;
    *(uint8_t*)0x7fff001fed44 = t311;
    *(uint8_t*)0x7fff001fed43 = t312;
    *(uint8_t*)0x7fff001fed42 = t313;
    *(uint8_t*)0x7fff001fed41 = t314;
    *(uint64_t*)0x7fff001fed40 = v3151;

    // 0x14180a4a5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3369;

    // 0x14180a4db: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3503;

    // 0x14180a524: add eax, edx
    *(bytes<0>*)<sym> = t304;

    // 0x14180a52f: cmp rdi, r10
    *(bytes<0>*)<sym> = t315;

    // 0x14180a535: cmp r8, r10
    *(bytes<0>*)<sym> = t316;

    // 0x14180a538: adc edx, eax
    *(bytes<0>*)<sym> = t317;

    // 0x14180a54b: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3687;

    // 0x14180a561: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3716;

    // 0x14180a568: mov esi, r15d
    *(bytes<0>*)<sym> = t318;

    // 0x14180a56e: lea eax, [r15 + r11]
    *(bytes<0>*)<sym> = t318;

    // 0x14180a574: lea edx, [rsi + rsi]
    *(bytes<0>*)<sym> = t319;

    // 0x14180a59a: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14180a5a2: cmp dil, al
    *(bytes<0>*)<sym> = t320;

    // 0x14180a5c2: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x23;
    *(uint8_t*)0x7fff001fedb6 = 0x48;
    *(uint8_t*)0x7fff001fedb5 = 0xd7;
    *(uint8_t*)0x7fff001fedb4 = 0x6e;
    *(uint8_t*)0x7fff001fedb3 = 0x4e;
    *(uint8_t*)0x7fff001fedb2 = 0x71;
    *(uint8_t*)0x7fff001fedb1 = 0xc2;
    *(uint64_t*)0x7fff001fedb0 = v3525;

    // 0x14180a60b: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x14180a68e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4112;

    // 0x14180a6be: mov byte ptr [r8 + rcx], al
    *(uint8_t*)0x7fff001fed08 = 0x0;

    // 0x14180a6c9: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t321;
    *(uint8_t*)0x7fff001fede6 = t322;
    *(uint8_t*)0x7fff001fede5 = t323;
    *(uint8_t*)0x7fff001fede4 = t324;
    *(uint8_t*)0x7fff001fede3 = t325;
    *(uint8_t*)0x7fff001fede2 = t326;
    *(uint8_t*)0x7fff001fede1 = t327;
    *(uint64_t*)0x7fff001fede0 = v4044;

    // 0x14180a6e2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4216;

    // 0x14180a726: cmp rdi, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x14180a72c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4318;

    // 0x14180a73b: and ecx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x14180a73d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t330;
    *(uint8_t*)0x7fff001fedee = t331;
    *(uint8_t*)0x7fff001feded = t332;
    *(uint8_t*)0x7fff001fedec = t333;
    *(uint8_t*)0x7fff001fedeb = t334;
    *(uint8_t*)0x7fff001fedea = t335;
    *(uint8_t*)0x7fff001fede9 = t336;
    *(uint64_t*)0x7fff001fede8 = v4336;

    // 0x14180a948: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x40f2efc58bf30cad;

    // 0x14180a958: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4965;

    // 0x14180aa51: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5252;

    // 0x14180aaa3: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4656;

    // 0x14180aaad: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5357;

    // 0x14180aabb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x9c;
    *(uint8_t*)0x7fff001fee16 = 0xac;
    *(uint8_t*)0x7fff001fee15 = 0xe5;
    *(uint8_t*)0x7fff001fee14 = 0xef;
    *(uint8_t*)0x7fff001fee13 = 0x3e;
    *(uint8_t*)0x7fff001fee12 = 0xa6;
    *(uint8_t*)0x7fff001fee11 = 0xc3;
    *(uint64_t*)0x7fff001fee10 = v5388;

    // 0x14180ad47: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6139;

    // 0x14180adbd: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0xc8;
    *(uint8_t*)0x7fff001fee26 = 0x35;
    *(uint8_t*)0x7fff001fee25 = 0xd3;
    *(uint8_t*)0x7fff001fee24 = 0x8d;
    *(uint8_t*)0x7fff001fee23 = 0x29;
    *(uint8_t*)0x7fff001fee22 = 0x74;
    *(uint8_t*)0x7fff001fee21 = 0x8a;
    *(uint64_t*)0x7fff001fee20 = v6307;

    // 0x14180adeb: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6368;

    // 0x14180ae0f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6402;

    // 0x14180ae27: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6435;

    // 0x14180ae53: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6498;

    // 0x14180ae6e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6533;

    // 0x14180ae8a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6568;

    // 0x14180aea2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6601;

    // 0x14180aebd: imul eax, r13d, 0xaea42253
    *(bytes<0>*)<sym> = t337;

    // 0x14180aefa: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0x35;
    *(uint8_t*)0x7fff001fee45 = 0xd3;
    *(uint8_t*)0x7fff001fee44 = 0x8d;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0x8a;
    *(uint64_t*)0x7fff001fee40 = v6730;

    // 0x14180aefd: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
    *(uint64_t*)0x7fff001fee48 = v6720;

    // 0x14180af96: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
    *(uint64_t*)0x7fff001fee70 = v6915;

    // 0x14180afe0: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t352;
    *(uint8_t*)0x7fff001fee96 = t353;
    *(uint8_t*)0x7fff001fee95 = t354;
    *(uint8_t*)0x7fff001fee94 = t355;
    *(uint8_t*)0x7fff001fee93 = t356;
    *(uint8_t*)0x7fff001fee92 = t357;
    *(uint8_t*)0x7fff001fee91 = t358;
    *(uint64_t*)0x7fff001fee90 = v6995;

    // 0x14180b05a: mov qword ptr [rbx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
    *(uint64_t*)0x7fff001feec8 = v7138;

    // 0x14180b099: mov qword ptr [rbx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t366;
    *(uint8_t*)0x7fff001fef2e = t367;
    *(uint8_t*)0x7fff001fef2d = t368;
    *(uint8_t*)0x7fff001fef2c = t369;
    *(uint8_t*)0x7fff001fef2b = t370;
    *(uint8_t*)0x7fff001fef2a = t371;
    *(uint8_t*)0x7fff001fef29 = t372;
    *(uint64_t*)0x7fff001fef28 = v7188;

    // 0x14180b0d7: xor eax, edx
    *(bytes<0>*)<sym> = t373;

    // 0x14180b0d9: imul r12d, eax
    *(bytes<0>*)<sym> = t374;

    // 0x14180b0ff: xor esi, edx
    *(bytes<0>*)<sym> = t375;

    // 0x14180b101: imul eax, esi
    *(bytes<0>*)<sym> = t376;

    // 0x14180b104: xor eax, r12d
    *(bytes<0>*)<sym> = t377;

    // 0x14180b12a: mov ecx, eax
    *(bytes<0>*)<sym> = t378;

    // 0x14180b15e: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7478;

    // 0x14180b1aa: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
    *(uint64_t*)0x7fff001fef40 = v7547;

    // 0x14180b1cd: mov qword ptr [rbx + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7574;

    // 0x14180b1f0: mov qword ptr [rbx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7605;

    // 0x14180b213: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v7636;

    // 0x14180b236: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v7667;

    // 0x14180b2ba: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7824;

    // 0x14180b2f0: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x86;
    *(uint8_t*)0x7fff001fefde = 0x52;
    *(uint8_t*)0x7fff001fefdd = 0x76;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint8_t*)0x7fff001fefdb = 0xfc;
    *(uint8_t*)0x7fff001fefda = 0x95;
    *(uint8_t*)0x7fff001fefd9 = 0x17;
    *(uint64_t*)0x7fff001fefd8 = v7879;

    // 0x1403987e0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x1403987e5;

    // 0x1403987ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x1403987f1;

    // 0x16cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
