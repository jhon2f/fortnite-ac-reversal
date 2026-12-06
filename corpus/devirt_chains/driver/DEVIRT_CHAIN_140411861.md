# Devirtualized pseudocode — chain driver_140411861

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140411861` |
| seed | `0x95eb9d3a2a26cb27` |
| insns_emulated | `4000` |
| expected_insns | `679` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627bce2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 645 |
| raw mem_writes | 7528 |
| stmts after lifting | 8173 |
| constant-only writes before fold | 7472 |
| constant-only writes after fold  | 7472 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 6948 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x140331e30
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627bce4
```

## CSE common sub-expressions

```
    t1 = (v2796 & v2794)
    t2 = (0x14 + v2792)
    t3 = (v2805 & v2794)
    t4 = (v2814 >> 0x28)
    t5 = zext<?>(v2831)
    t6 = (v2832 << 0x28)
    t7 = (v2842 | v2807)
    t8 = (0x10 + v2792)
    t9 = (v2895 >> 0x25)
   t10 = (v2904 & v2893)
   t11 = zext<?>(v2921)
   t12 = (v2922 << 0x25)
   t13 = (v2930 | v2906)
   t14 = (v2937 - v2856)
   t15 = (v3018 ^ v3016)
   t16 = (v3020 * v3016)
   t17 = (v3031 >> 0x3c)
   t18 = (v3040 >> 0x20)
   t19 = (v3042 >> (zext<64>(extract<7:0>(v3033)) & 0x3f))
   t20 = (v3049 ^ v3027)
   t21 = (v3056 * v3016)
   t22 = (v3071 ^ v3069)
   t23 = (v3073 * v3069)
   t24 = (v3084 >> 0x3c)
   t25 = (v3093 >> 0x20)
   t26 = (v3095 >> (zext<64>(extract<7:0>(v3086)) & 0x3f))
   t27 = (v3115 ^ v3080)
   t28 = (v3129 - v2952)
   t29 = (v3131 - v2971)
   t30 = (v3122 * v3069)
   t31 = (v3162 ^ v3067)
   t32 = (v3234 ^ v3227)
   t33 = concat(0x0, ((v3248 == 0) ? 0x1 : 0x0))
   t34 = (v3276 ^ v3274)
   t35 = (v3278 * v3274)
   t36 = (v3289 >> 0x3c)
   t37 = (v3298 >> 0x20)
   t38 = (v3300 >> (zext<64>(extract<7:0>(v3291)) & 0x3f))
   t39 = (v3307 ^ v3285)
   t40 = (v3314 * v3274)
   t41 = (v3321 ^ v3067)
   t42 = (v3343 ^ v3325)
   t43 = concat(0x0, ((v3357 == 0) ? 0x1 : 0x0))
   t44 = (v3385 ^ v3383)
   t45 = (v3387 * v3383)
   t46 = (v3398 >> 0x3c)
   t47 = (v3407 >> 0x20)
   t48 = (v3409 >> (zext<64>(extract<7:0>(v3400)) & 0x3f))
   t49 = (v3416 ^ v3394)
   t50 = (v3423 * v3383)
   t51 = (v3430 ^ v3067)
   t52 = concat(0x0, ((v3463 == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v3463 == 0) ? 0x1 : 0x0))
   t54 = (v3482 ^ v3480)
   t55 = (v3484 * v3480)
   t56 = (v3495 >> 0x3c)
   t57 = (v3504 >> 0x20)
   t58 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
   t59 = (v3522 ^ v3520)
   t60 = (v3524 * v3520)
   t61 = (v3535 >> 0x3c)
   t62 = (v3544 >> 0x20)
   t63 = (v3546 >> (zext<64>(extract<7:0>(v3537)) & 0x3f))
   t64 = (v3513 ^ v3491)
   t65 = (v3560 * v3480)
   t66 = (v3553 ^ v3531)
   t67 = (v3571 * v3520)
   t68 = (v3578 ^ v3567)
   t69 = (v3589 ^ v3582)
   t70 = (v3600 ^ v3598)
   t71 = (v3602 * v3598)
   t72 = (v3613 >> 0x3c)
   t73 = (v3622 >> 0x20)
   t74 = (v3624 >> (zext<64>(extract<7:0>(v3615)) & 0x3f))
   t75 = (v3631 ^ v3609)
   t76 = (v3638 * v3598)
   t77 = (v3645 ^ v3567)
   t78 = (v3667 ^ v3649)
   t79 = (v3678 ^ v3676)
   t80 = (v3680 * v3676)
   t81 = (v3691 >> 0x3c)
   t82 = (v3700 >> 0x20)
   t83 = (v3702 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t84 = (v3669 | v3591)
   t85 = (v3709 ^ v3687)
   t86 = (v3723 * v3676)
   t87 = (v3730 ^ v3567)
   t88 = (v3741 ^ v3734)
   t89 = (v3743 | v3716)
   t90 = concat(0x0, ((v3795 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4001)
   t92 = (v4141 | v3370)
   t93 = (v3478 | v4143)
   t94 = (v4150 | v3765)
   t95 = (v4188 | v4009)
   t96 = (v4195 | v4170)
   t97 = (v4209 * v4202)
   t98 = (v4215 + v4211)
   t99 = (v4225 * v4202)
  t100 = (v4231 + v4227)
  t101 = (v4252 * v4202)
  t102 = (v4258 + v4254)
  t103 = (v4270 * v4202)
  t104 = (v4276 + v4272)
  t105 = (v4288 * v4202)
  t106 = (v4294 + v4290)
  t107 = (v4217 * v2050)
  t108 = (v4563 * v2051)
  t109 = (v4610 * v2049)
  t110 = (v4929 + v4927)
  t111 = (v5109 ^ v5107)
  t112 = (v5111 * v5107)
  t113 = (v5122 >> 0x3c)
  t114 = (v5131 >> 0x20)
  t115 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
  t116 = (v5140 ^ v5118)
  t117 = (v5147 * v5107)
  t118 = (v5154 ^ v3067)
  t119 = (v5165 + v5158)
  t120 = (v5182 | v3243)
  t121 = concat(0x0, ((v5189 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v5195)
  t123 = (v2792 ^ v5203)
  t124 = (v5205 * v5203)
  t125 = (v5216 >> 0x3c)
  t126 = (v5225 >> 0x20)
  t127 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
  t128 = (v5234 ^ v5212)
  t129 = (v5241 * v5203)
  t130 = (v5248 ^ v3567)
  t131 = (v5167 * v5196)
  t132 = (v5263 - v5259)
  t133 = (v5273 + v5259)
  t134 = (v5285 - v5277)
  t135 = (v5295 + v5287)
  t136 = (v5297 * v5305)
  t137 = (v5311 - v5277)
  t138 = (v5313 - v5307)
  t139 = (v5380 - v5277)
  t140 = (v5431 - v5307)
  t141 = (v5439 - v5387)
  t142 = (v5455 + v5447)
  t143 = (v5277 + v4943)
  t144 = (v5465 + v5307)
  t145 = (v5473 + v5387)
  t146 = (v5489 + v5481)
  t147 = (v4945 - v5524)
  t148 = zext<?>(v5549)
  t149 = zext<?>(v5559)
  t150 = (v5560 * v5526)
  t151 = (v5582 * v5536)
  t152 = (v5584 + v5588)
  t153 = (v5588 - v5524)
  t154 = (v5598 + v5573)
  t155 = (v5567 + v5524)
  t156 = (v5606 - v5567)
  t157 = (v5624 + v5616)
  t158 = (v5636 + v5614)
  t159 = (v5252 - v5158)
  t160 = (v5910 + v5902)
  t161 = (v5912 * v5557)
  t162 = (v5158 + v4943)
  t163 = (v5924 + v5920)
  t164 = (v5940 - v5932)
  t165 = (v5950 + v5932)
  t166 = (v5998 * v5766)
  t167 = (v6004 + v6000)
  t168 = (v6000 - v6014)
  t169 = (v6026 + v6018)
  t170 = (v6028 * v5557)
  t171 = (v6018 - v6036)
  t172 = (v6048 + v6040)
  t173 = (v6040 - v6058)
  t174 = (v6070 + v6062)
  t175 = (v5590 + v6014)
  t176 = (v6084 + v6036)
  t177 = (v6092 + v6058)
  t178 = (v6116 + v6108)
  t179 = (v6118 + v5503)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = (v2807 - v2798)
  t265 = (extract<31:0>(v2816) + zext<?>(v2825))
  t266 = (v2906 - 0x10)
  t267 = (extract<31:0>(v2897) + zext<?>(v2915))
  t268 = extract<63:56>(v2856)
  t269 = extract<55:48>(v2856)
  t270 = extract<47:40>(v2856)
  t271 = extract<39:32>(v2856)
  t272 = extract<31:24>(v2856)
  t273 = extract<23:16>(v2856)
  t274 = extract<15:8>(v2856)
  t275 = extract<63:56>(v2965)
  t276 = extract<55:48>(v2965)
  t277 = extract<47:40>(v2965)
  t278 = extract<39:32>(v2965)
  t279 = extract<31:24>(v2965)
  t280 = extract<23:16>(v2965)
  t281 = extract<15:8>(v2965)
  t282 = extract<63:56>(v3147)
  t283 = extract<55:48>(v3147)
  t284 = extract<47:40>(v3147)
  t285 = extract<39:32>(v3147)
  t286 = extract<31:24>(v3147)
  t287 = extract<23:16>(v3147)
  t288 = extract<15:8>(v3147)
  t289 = extract<63:56>(v3243)
  t290 = extract<55:48>(v3243)
  t291 = extract<47:40>(v3243)
  t292 = extract<39:32>(v3243)
  t293 = extract<31:24>(v3243)
  t294 = extract<23:16>(v3243)
  t295 = extract<15:8>(v3243)
  t296 = extract<63:56>(v3067)
  t297 = extract<55:48>(v3067)
  t298 = extract<47:40>(v3067)
  t299 = extract<39:32>(v3067)
  t300 = extract<31:24>(v3067)
  t301 = extract<23:16>(v3067)
  t302 = extract<15:8>(v3067)
  t303 = extract<63:56>(v3352)
  t304 = extract<55:48>(v3352)
  t305 = extract<47:40>(v3352)
  t306 = extract<39:32>(v3352)
  t307 = extract<31:24>(v3352)
  t308 = extract<23:16>(v3352)
  t309 = extract<15:8>(v3352)
  t310 = (v3434 - v3441)
  t311 = extract<63:56>(v3567)
  t312 = extract<55:48>(v3567)
  t313 = extract<47:40>(v3567)
  t314 = extract<39:32>(v3567)
  t315 = extract<31:24>(v3567)
  t316 = extract<23:16>(v3567)
  t317 = extract<15:8>(v3567)
  t318 = (extract<31:0>(v3799) & 0x1)
  t319 = extract<63:56>(v4002)
  t320 = extract<55:48>(v4002)
  t321 = extract<47:40>(v4002)
  t322 = extract<39:32>(v4002)
  t323 = extract<31:24>(v4001)
  t324 = extract<23:16>(v4001)
  t325 = extract<15:8>(v4001)
  t326 = extract<63:56>(v4233)
  t327 = extract<55:48>(v4233)
  t328 = extract<47:40>(v4233)
  t329 = extract<39:32>(v4233)
  t330 = extract<31:24>(v4233)
  t331 = extract<23:16>(v4233)
  t332 = extract<15:8>(v4233)
  t333 = extract<63:56>(v4296)
  t334 = extract<55:48>(v4296)
  t335 = extract<47:40>(v4296)
  t336 = extract<39:32>(v4296)
  t337 = extract<31:24>(v4296)
  t338 = extract<23:16>(v4296)
  t339 = extract<15:8>(v4296)
  t340 = extract<63:56>(v4548)
  t341 = extract<55:48>(v4548)
  t342 = extract<47:40>(v4548)
  t343 = extract<39:32>(v4548)
  t344 = extract<31:24>(v4548)
  t345 = extract<23:16>(v4548)
  t346 = extract<15:8>(v4548)
  t347 = extract<63:56>(v4565)
  t348 = extract<55:48>(v4565)
  t349 = extract<47:40>(v4565)
  t350 = extract<39:32>(v4565)
  t351 = extract<31:24>(v4565)
  t352 = extract<23:16>(v4565)
  t353 = extract<15:8>(v4565)
  t354 = extract<63:56>(v4612)
  t355 = extract<55:48>(v4612)
  t356 = extract<47:40>(v4612)
  t357 = extract<39:32>(v4612)
  t358 = extract<31:24>(v4612)
  t359 = extract<23:16>(v4612)
  t360 = extract<15:8>(v4612)
  t361 = extract<63:56>(v4947)
  t362 = extract<55:48>(v4947)
  t363 = extract<47:40>(v4947)
  t364 = extract<39:32>(v4947)
  t365 = extract<31:24>(v4947)
  t366 = extract<23:16>(v4947)
  t367 = extract<15:8>(v4947)
  t368 = (extract<31:0>(v5193) & extract<31:0>(v5191))
  t369 = extract<63:56>(v5196)
  t370 = extract<55:48>(v5196)
  t371 = extract<47:40>(v5196)
  t372 = extract<39:32>(v5196)
  t373 = extract<31:24>(v5195)
  t374 = extract<23:16>(v5195)
  t375 = extract<15:8>(v5195)
  t376 = (0xc2 & v5195)
  t377 = (v5549 | v4001)
  t378 = extract<63:56>(v5503)
  t379 = extract<55:48>(v5503)
  t380 = extract<47:40>(v5503)
  t381 = extract<39:32>(v5503)
  t382 = extract<31:24>(v5503)
  t383 = extract<23:16>(v5503)
  t384 = extract<15:8>(v5503)
  t385 = extract<63:56>(v5640)
  t386 = extract<55:48>(v5640)
  t387 = extract<47:40>(v5640)
  t388 = extract<39:32>(v5640)
  t389 = extract<31:24>(v5640)
  t390 = extract<23:16>(v5640)
  t391 = extract<15:8>(v5640)
  t392 = extract<63:56>(v5700)
  t393 = extract<55:48>(v5700)
  t394 = extract<47:40>(v5700)
  t395 = extract<39:32>(v5700)
  t396 = extract<31:24>(v5700)
  t397 = extract<23:16>(v5700)
  t398 = extract<15:8>(v5700)
  t399 = extract<63:56>(v5713)
  t400 = extract<55:48>(v5713)
  t401 = extract<47:40>(v5713)
  t402 = extract<39:32>(v5713)
  t403 = extract<31:24>(v5713)
  t404 = extract<23:16>(v5713)
  t405 = extract<15:8>(v5713)
  t406 = extract<63:56>(v5889)
  t407 = extract<55:48>(v5889)
  t408 = extract<47:40>(v5889)
  t409 = extract<39:32>(v5889)
  t410 = extract<31:24>(v5889)
  t411 = extract<23:16>(v5889)
  t412 = extract<15:8>(v5889)
  t413 = extract<63:56>(v5966)
  t414 = extract<55:48>(v5966)
  t415 = extract<47:40>(v5966)
  t416 = extract<39:32>(v5966)
  t417 = extract<31:24>(v5966)
  t418 = extract<23:16>(v5966)
  t419 = extract<15:8>(v5966)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401503ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a6cac0: mov rbp, rsp
    rbp = v2770;

    // 0x142a6caca: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142a6cadc: mov rcx, r13
    rcx = v2792;

    // 0x142a6cadf: and rcx, rax
    rcx = t1;

    // 0x142a6cae2: lea rdx, [r13 + 0x14]
    rdx = t2;

    // 0x142a6cae6: and rdx, rax
    rdx = t3;

    // 0x142a6cae9: mov rax, r13
    rax = v2792;

    // 0x142a6caec: shr rax, 0x28
    rax = t4;

    // 0x142a6caf3: adc eax, 0
    rax = t5;

    // 0x142a6caf6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142a6cafe: shl rax, 0x28
    rax = t6;

    // 0x142a6cb02: or rax, rdx
    rax = t7;

    // 0x142a6cb05: mov rdx, rax
    rdx = v2849;

    // 0x142a6cb2b: mov rdi, rcx
    rdi = v2889;

    // 0x142a6cb2e: lea rax, [r13 + 0x10]
    rax = t8;

    // 0x142a6cb32: mov rsi, r13
    rsi = v2792;

    // 0x142a6cb35: shr rsi, 0x25
    rsi = t9;

    // 0x142a6cb43: and rcx, rax
    rcx = t10;

    // 0x142a6cb4a: adc esi, 0
    rsi = t11;

    // 0x142a6cb4d: shl rsi, 0x25
    rsi = t12;

    // 0x142a6cb51: or rsi, rcx
    rsi = t13;

    // 0x142a6cb54: sub rsi, rdx
    rsi = t14;

    // 0x142a6cb57: mov r8, rdx
    r8 = v2856;

    // 0x142a6cb5e: imul rsi, rdi
    rsi = v2944;

    // 0x142a6cb62: mov rbx, rdi
    rbx = v2891;

    // 0x142a6cb65: mov r9, rsi
    r9 = v2965;

    // 0x142a6cb7e: mov r10, rcx
    r10 = v3001;

    // 0x142a6cb8f: mov rdx, r13
    rdx = v2792;

    // 0x142a6cb92: xor rdx, rax
    rdx = t15;

    // 0x142a6cb95: imul rdx, rax
    rdx = t16;

    // 0x142a6cb99: mov rcx, rdx
    rcx = v3027;

    // 0x142a6cb9c: shr rcx, 0x3c
    rcx = t17;

    // 0x142a6cba0: mov rsi, rdx
    rsi = v3027;

    // 0x142a6cba3: shr rsi, 0x20
    rsi = t18;

    // 0x142a6cba7: shr rsi, cl
    rsi = t19;

    // 0x142a6cbaa: xor rsi, rdx
    rsi = t20;

    // 0x142a6cbad: imul rsi, rax
    rsi = t21;

    // 0x142a6cbb1: mov rdi, rsi
    rdi = v3063;

    // 0x142a6cbbe: mov rdx, r13
    rdx = v2792;

    // 0x142a6cbc1: xor rdx, rax
    rdx = t22;

    // 0x142a6cbc4: imul rdx, rax
    rdx = t23;

    // 0x142a6cbc8: mov rcx, rdx
    rcx = v3080;

    // 0x142a6cbcb: shr rcx, 0x3c
    rcx = t24;

    // 0x142a6cbcf: mov rsi, rdx
    rsi = v3080;

    // 0x142a6cbd2: shr rsi, 0x20
    rsi = t25;

    // 0x142a6cbda: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142a6cbe2: shr rsi, cl
    rsi = t26;

    // 0x142a6cbe5: xor rsi, rdx
    rsi = t27;

    // 0x142a6cbef: sub rcx, r8
    rcx = t28;

    // 0x142a6cbf2: sub rcx, r9
    rcx = t29;

    // 0x142a6cbf5: imul rcx, r10
    rcx = v3139;

    // 0x142a6cbfd: imul rsi, rax
    rsi = t30;

    // 0x142a6cc01: mov rax, r15
    rax = v3113;

    // 0x142a6cc20: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142a6cc2f: xor rsi, rdi
    rsi = t31;

    // 0x142a6cc3e: xor rax, rsi
    rax = t32;

    // 0x142a6cc48: setne cl
    rcx = t33;

    // 0x142a6cc59: mov rsi, r13
    rsi = v2792;

    // 0x142a6cc5c: xor rsi, rax
    rsi = t34;

    // 0x142a6cc5f: imul rsi, rax
    rsi = t35;

    // 0x142a6cc63: mov rcx, rsi
    rcx = v3285;

    // 0x142a6cc66: shr rcx, 0x3c
    rcx = t36;

    // 0x142a6cc6a: mov r8, rsi
    r8 = v3285;

    // 0x142a6cc6d: shr r8, 0x20
    r8 = t37;

    // 0x142a6cc71: shr r8, cl
    r8 = t38;

    // 0x142a6cc74: xor r8, rsi
    r8 = t39;

    // 0x142a6cc77: imul r8, rax
    r8 = t40;

    // 0x142a6cc7b: xor r8, rdi
    r8 = t41;

    // 0x142a6cc91: xor rax, r8
    rax = t42;

    // 0x142a6cc9b: setne cl
    rcx = t43;

    // 0x142a6ccac: mov rsi, r13
    rsi = v2792;

    // 0x142a6ccaf: xor rsi, rax
    rsi = t44;

    // 0x142a6ccb2: imul rsi, rax
    rsi = t45;

    // 0x142a6ccb6: mov rcx, rsi
    rcx = v3394;

    // 0x142a6ccb9: shr rcx, 0x3c
    rcx = t46;

    // 0x142a6ccbd: mov r8, rsi
    r8 = v3394;

    // 0x142a6ccc0: shr r8, 0x20
    r8 = t47;

    // 0x142a6ccc4: shr r8, cl
    r8 = t48;

    // 0x142a6ccc7: xor r8, rsi
    r8 = t49;

    // 0x142a6ccca: imul r8, rax
    r8 = t50;

    // 0x142a6ccce: xor r8, rdi
    r8 = t51;

    // 0x142a6cce2: sete dl
    rdx = t52;

    // 0x142a6cce9: setne al
    rax = t53;

    // 0x142a6ccf6: mov r8, r13
    r8 = v2792;

    // 0x142a6ccf9: xor r8, rsi
    r8 = t54;

    // 0x142a6ccfc: imul r8, rsi
    r8 = t55;

    // 0x142a6cd00: mov rcx, r8
    rcx = v3491;

    // 0x142a6cd03: shr rcx, 0x3c
    rcx = t56;

    // 0x142a6cd07: mov rdx, r8
    rdx = v3491;

    // 0x142a6cd0a: shr rdx, 0x20
    rdx = t57;

    // 0x142a6cd0e: shr rdx, cl
    rdx = t58;

    // 0x142a6cd1b: mov r10, r13
    r10 = v2792;

    // 0x142a6cd1e: xor r10, r9
    r10 = t59;

    // 0x142a6cd21: imul r10, r9
    r10 = t60;

    // 0x142a6cd25: mov rcx, r10
    rcx = v3531;

    // 0x142a6cd28: shr rcx, 0x3c
    rcx = t61;

    // 0x142a6cd2c: mov r11, r10
    r11 = v3531;

    // 0x142a6cd2f: shr r11, 0x20
    r11 = t62;

    // 0x142a6cd33: shr r11, cl
    r11 = t63;

    // 0x142a6cd36: xor rdx, r8
    rdx = t64;

    // 0x142a6cd39: imul rdx, rsi
    rdx = t65;

    // 0x142a6cd3d: xor r11, r10
    r11 = t66;

    // 0x142a6cd40: imul r11, r9
    r11 = t67;

    // 0x142a6cd44: xor r11, rdx
    r11 = t68;

    // 0x142a6cd51: xor rsi, r11
    rsi = t69;

    // 0x142a6cd5e: mov r9, r13
    r9 = v2792;

    // 0x142a6cd61: xor r9, r8
    r9 = t70;

    // 0x142a6cd64: imul r9, r8
    r9 = t71;

    // 0x142a6cd68: mov rcx, r9
    rcx = v3609;

    // 0x142a6cd6b: shr rcx, 0x3c
    rcx = t72;

    // 0x142a6cd6f: mov r10, r9
    r10 = v3609;

    // 0x142a6cd72: shr r10, 0x20
    r10 = t73;

    // 0x142a6cd76: shr r10, cl
    r10 = t74;

    // 0x142a6cd79: xor r10, r9
    r10 = t75;

    // 0x142a6cd7c: imul r10, r8
    r10 = t76;

    // 0x142a6cd80: xor r10, rdx
    r10 = t77;

    // 0x142a6cd94: xor r8, r10
    r8 = t78;

    // 0x142a6cda1: mov r10, r13
    r10 = v2792;

    // 0x142a6cda4: xor r10, r9
    r10 = t79;

    // 0x142a6cda7: imul r10, r9
    r10 = t80;

    // 0x142a6cdab: mov rcx, r10
    rcx = v3687;

    // 0x142a6cdae: shr rcx, 0x3c
    rcx = t81;

    // 0x142a6cdb2: mov r11, r10
    r11 = v3687;

    // 0x142a6cdb5: shr r11, 0x20
    r11 = t82;

    // 0x142a6cdb9: shr r11, cl
    r11 = t83;

    // 0x142a6cdbc: or r8, rsi
    r8 = t84;

    // 0x142a6cdbf: xor r11, r10
    r11 = t85;

    // 0x142a6cdc2: imul r11, r9
    r11 = t86;

    // 0x142a6cdc6: xor r11, rdx
    r11 = t87;

    // 0x142a6cdd3: xor rcx, r11
    rcx = t88;

    // 0x142a6cdd9: mov r11, rbx
    r11 = v2969;

    // 0x142a6cde9: or rcx, r8
    rcx = t89;

    // 0x142a6cdec: sete sil
    rsi = t90;

    // 0x142a6cdf0: mov rbx, rsi
    rbx = v3797;

    // 0x142a6cdfd: mov rdi, r15
    rdi = v3113;

    // 0x142a6ce00: mov r9, r15
    r9 = v3113;

    // 0x142a6ce03: xor r9, r8
    r9 = v3801;

    // 0x142a6ce0a: mov rcx, r9
    rcx = v3814;

    // 0x142a6ce11: mov rsi, r9
    rsi = v3814;

    // 0x142a6ce28: mov r10, r15
    r10 = v3113;

    // 0x142a6ce2b: xor r10, r9
    r10 = v3850;

    // 0x142a6ce32: mov rcx, r10
    rcx = v3861;

    // 0x142a6ce39: mov rdx, r10
    rdx = v3861;

    // 0x142a6ce5b: mov r9, r15
    r9 = v3113;

    // 0x142a6ce5e: xor r9, r8
    r9 = v3912;

    // 0x142a6ce65: mov rcx, r9
    rcx = v3923;

    // 0x142a6ce6c: mov r10, r9
    r10 = v3923;

    // 0x142a6ce8d: mov r12, rdx
    r12 = v3901;

    // 0x142a6cea4: and ebx, r11d
    rbx = t91;

    // 0x142a6cea7: mov rdx, rbx
    rdx = v4002;

    // 0x142a6ceb4: mov r15, qword ptr [rbp - 0x20]
    r15 = v3001;

    // 0x142a6cecc: mov r9, rdi
    r9 = v3803;

    // 0x142a6cecf: xor r9, r8
    r9 = v4042;

    // 0x142a6ced6: mov rcx, r9
    rcx = v4053;

    // 0x142a6cedd: mov r10, r9
    r10 = v4053;

    // 0x142a6cf16: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3261;

    // 0x142a6cf1a: or rcx, qword ptr [rbp - 0x10]
    rcx = t92;

    // 0x142a6cf1e: or rax, rcx
    rax = t93;

    // 0x142a6cf28: or r8, rcx
    r8 = v4157;

    // 0x142a6cf32: or rax, qword ptr [rbp - 0x60]
    rax = t94;

    // 0x142a6cf36: or rax, rdx
    rax = t95;

    // 0x142a6cf39: or rax, r8
    rax = t96;

    // 0x142a6cf46: imul rcx, rax
    rcx = t97;

    // 0x142a6cf54: add r12, rcx
    r12 = t98;

    // 0x142a6cf61: imul rcx, rax
    rcx = t99;

    // 0x142a6cf6f: add rdx, rcx
    rdx = t100;

    // 0x142a6cf80: imul rcx, rax
    rcx = t101;

    // 0x142a6cf8e: add rsi, rcx
    rsi = t102;

    // 0x142a6cf91: mov r11, rsi
    r11 = v4260;

    // 0x142a6cf9e: imul rcx, rax
    rcx = t103;

    // 0x142a6cfac: add rdx, rcx
    rdx = t104;

    // 0x142a6cfaf: mov rbx, rdx
    rbx = v4278;

    // 0x142a6cfbc: imul rcx, rax
    rcx = t105;

    // 0x142a6cfca: add rax, rcx
    rax = t106;

    // 0x142a6cfde: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3188;

    // 0x142a6d002: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2969;

    // 0x142a6d006: imul r10, rsi
    r10 = v4336;

    // 0x142a6d01e: imul rcx, r15
    rcx = v4377;

    // 0x142a6d056: mov r8, rdi
    r8 = v3803;

    // 0x142a6d067: mov rax, rdi
    rax = v4454;

    // 0x142a6d06d: mov r15, rax
    r15 = v4465;

    // 0x142a6d070: imul r14, rsi
    r14 = v4444;

    // 0x142a6d086: mov rdx, r8
    rdx = v4452;

    // 0x142a6d0a4: mov rsi, rax
    rsi = v4529;

    // 0x142a6d0a7: mov r8, rdx
    r8 = v4530;

    // 0x142a6d0ad: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x142a6d0b1: imul r12, qword ptr [rax + 0x30]
    r12 = t107;

    // 0x142a6d0ba: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4233;

    // 0x142a6d0be: imul rdx, qword ptr [rax + 0xe8]
    rdx = t108;

    // 0x142a6d0e2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4296;

    // 0x142a6d0e6: imul rdx, qword ptr [rax + 0x170]
    rdx = t109;

    // 0x142a6d0f2: add rsi, r15
    rsi = v4470;

    // 0x142a6d122: mov rdi, rsi
    rdi = v4627;

    // 0x142a6d12f: mov rcx, rsi
    rcx = v4627;

    // 0x142a6d164: mov rax, rsi
    rax = v4627;

    // 0x142a6d198: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2856;

    // 0x142a6d19c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2965;

    // 0x142a6d1a0: lea rdx, [rsi + rdx]
    rdx = t110;

    // 0x142a6d1a6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2673;

    // 0x142a6d1aa: mov rbx, qword ptr [rsi]
    rbx = v2710;

    // 0x142a6d1ad: mov rdi, qword ptr [rsi + 8]
    rdi = v2048;

    // 0x142a6d1b1: mov r8, qword ptr [rsi + 0x50]
    r8 = v2054;

    // 0x142a6d1b9: mov r11, qword ptr [rsi + 0xc0]
    r11 = v2390;

    // 0x142a6d1c4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3147;

    // 0x142a6d1c8: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3168;

    // 0x142a6d1f8: mov rax, rdx
    rax = v5018;

    // 0x142a6d20b: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5064;

    // 0x142a6d238: mov r8, r13
    r8 = v2792;

    // 0x142a6d23b: xor r8, rax
    r8 = t111;

    // 0x142a6d23e: imul r8, rax
    r8 = t112;

    // 0x142a6d242: mov rcx, r8
    rcx = v5118;

    // 0x142a6d245: shr rcx, 0x3c
    rcx = t113;

    // 0x142a6d249: mov rsi, r8
    rsi = v5118;

    // 0x142a6d24c: shr rsi, 0x20
    rsi = t114;

    // 0x142a6d250: shr rsi, cl
    rsi = t115;

    // 0x142a6d253: xor rsi, r8
    rsi = t116;

    // 0x142a6d256: imul rsi, rax
    rsi = t117;

    // 0x142a6d25a: xor rsi, qword ptr [rbp - 0xb8]
    rsi = t118;

    // 0x142a6d26b: add rax, rsi
    rax = t119;

    // 0x142a6d270: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3352;

    // 0x142a6d277: or rdx, qword ptr [rbp - 0xd0]
    rdx = t120;

    // 0x142a6d27e: sete cl
    rcx = t121;

    // 0x142a6d281: mov r12, qword ptr [rbp - 0x68]
    r12 = v3465;

    // 0x142a6d285: and r12d, ecx
    r12 = t122;

    // 0x142a6d292: xor r13, r8
    r13 = t123;

    // 0x142a6d295: imul r13, r8
    r13 = t124;

    // 0x142a6d299: mov rcx, r13
    rcx = v5212;

    // 0x142a6d29c: shr rcx, 0x3c
    rcx = t125;

    // 0x142a6d2a0: mov r10, r13
    r10 = v5212;

    // 0x142a6d2a3: shr r10, 0x20
    r10 = t126;

    // 0x142a6d2a7: shr r10, cl
    r10 = t127;

    // 0x142a6d2aa: xor r10, r13
    r10 = t128;

    // 0x142a6d2ad: imul r10, r8
    r10 = t129;

    // 0x142a6d2b1: xor r10, qword ptr [rbp - 0xa8]
    r10 = t130;

    // 0x142a6d2b8: imul rax, r12
    rax = t131;

    // 0x142a6d2c6: sub r11, rax
    r11 = t132;

    // 0x142a6d2c9: imul r11, qword ptr [rbp - 0x60]
    r11 = v5265;

    // 0x142a6d2ce: add r11, rax
    r11 = t133;

    // 0x142a6d2d1: mov rax, r10
    rax = v5252;

    // 0x142a6d2d4: sub rax, r11
    rax = t134;

    // 0x142a6d2e1: add r14, rax
    r14 = t135;

    // 0x142a6d2e4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4002;

    // 0x142a6d2eb: imul r14, rdx
    r14 = t136;

    // 0x142a6d2f9: sub r9, r11
    r9 = t137;

    // 0x142a6d2fc: sub r9, r14
    r9 = t138;

    // 0x142a6d309: mov r8, qword ptr [rbp - 0x70]
    r8 = v4452;

    // 0x142a6d30d: xor r8, rax
    r8 = v5329;

    // 0x142a6d314: mov rcx, r8
    rcx = v5340;

    // 0x142a6d31b: mov r13, r8
    r13 = v5340;

    // 0x142a6d333: imul r9, qword ptr [rbp - 0x80]
    r9 = v5321;

    // 0x142a6d353: sub r13, r11
    r13 = t139;

    // 0x142a6d356: sub r13, r14
    r13 = t140;

    // 0x142a6d359: sub r13, r9
    r13 = t141;

    // 0x142a6d366: add rax, r13
    rax = t142;

    // 0x142a6d369: add r11, rbx
    r11 = t143;

    // 0x142a6d36c: add r11, r14
    r11 = t144;

    // 0x142a6d36f: add r11, r9
    r11 = t145;

    // 0x142a6d37c: add r15, r11
    r15 = t146;

    // 0x142a6d384: add r15, rax
    r15 = v5491;

    // 0x142a6d387: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2840;

    // 0x142a6d396: mov r9, qword ptr [rbp - 0x40]
    r9 = v4947;

    // 0x142a6d39a: sub rdi, r9
    rdi = t147;

    // 0x142a6d3a0: mov r11, r12
    r11 = v5196;

    // 0x142a6d3a7: and ecx, r11d
    rcx = t148;

    // 0x142a6d3aa: mov r13, rdx
    r13 = v5305;

    // 0x142a6d3ad: or ecx, r13d
    rcx = t149;

    // 0x142a6d3b0: imul rcx, rdi
    rcx = t150;

    // 0x142a6d3c1: mov r12, r14
    r12 = v5511;

    // 0x142a6d3ce: imul rax, r11
    rax = t151;

    // 0x142a6d3d2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4960;

    // 0x142a6d3d6: add rax, rdi
    rax = t152;

    // 0x142a6d3d9: sub rdi, r9
    rdi = t153;

    // 0x142a6d3dc: add rdi, r8
    rdi = t154;

    // 0x142a6d3df: lea r8, [rcx + r9]
    r8 = t155;

    // 0x142a6d3e3: sub rdi, rcx
    rdi = t156;

    // 0x142a6d3f0: add rcx, rdi
    rcx = t157;

    // 0x142a6d3f3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4170;

    // 0x142a6d3fa: imul rcx, rdx
    rcx = v5626;

    // 0x142a6d3fe: add rcx, r8
    rcx = t158;

    // 0x142a6d401: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x142a6d415: mov r14, qword ptr [rbp - 0x70]
    r14 = v4452;

    // 0x142a6d419: mov rdi, r14
    rdi = v5689;

    // 0x142a6d41f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4548;

    // 0x142a6d427: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4565;

    // 0x142a6d440: sub r8, rdi
    r8 = v5728;

    // 0x142a6d44b: mov r11, r14
    r11 = v5689;

    // 0x142a6d454: mov r9, qword ptr [rbp - 0x68]
    r9 = v5196;

    // 0x142a6d45c: add r8, rdi
    r8 = v5693;

    // 0x142a6d45f: sub r11, r8
    r11 = v5759;

    // 0x142a6d462: mov r12, qword ptr [rbp - 0x60]
    r12 = v3765;

    // 0x142a6d46a: add r11, r8
    r11 = v5772;

    // 0x142a6d46d: sub r14, r11
    r14 = v5689;

    // 0x142a6d47b: sub r11, r14
    r11 = v5816;

    // 0x142a6d47e: add r11, qword ptr [rbp - 0x50]
    r11 = v5018;

    // 0x142a6d482: imul r11, rdx
    r11 = v5832;

    // 0x142a6d486: add r11, rcx
    r11 = v5840;

    // 0x142a6d490: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4580;

    // 0x142a6d49b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4595;

    // 0x142a6d4a6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4612;

    // 0x142a6d4b1: sub r10, rsi
    r10 = t159;

    // 0x142a6d4be: add rcx, r10
    rcx = t160;

    // 0x142a6d4c1: imul rcx, r13
    rcx = t161;

    // 0x142a6d4c5: add rsi, qword ptr [rbp - 0x88]
    rsi = t162;

    // 0x142a6d4cc: add rsi, rcx
    rsi = t163;

    // 0x142a6d4d9: sub rcx, rsi
    rcx = t164;

    // 0x142a6d4e6: add rdx, rsi
    rdx = t165;

    // 0x142a6d4e9: mov r10, qword ptr [rbp - 0x78]
    r10 = v4123;

    // 0x142a6d4f1: add rdx, rcx
    rdx = v5952;

    // 0x142a6d4fb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5412;

    // 0x142a6d510: imul rcx, r9
    rcx = t166;

    // 0x142a6d51e: add rdx, rcx
    rdx = t167;

    // 0x142a6d521: imul rdx, r12
    rdx = v6006;

    // 0x142a6d525: sub rcx, rdx
    rcx = t168;

    // 0x142a6d532: add rsi, rcx
    rsi = t169;

    // 0x142a6d535: imul rsi, r13
    rsi = t170;

    // 0x142a6d539: sub rcx, rsi
    rcx = t171;

    // 0x142a6d546: add rdi, rcx
    rdi = t172;

    // 0x142a6d549: imul rdi, qword ptr [rbp - 0x80]
    rdi = v6050;

    // 0x142a6d54e: sub rcx, rdi
    rcx = t173;

    // 0x142a6d55b: add r8, rcx
    r8 = t174;

    // 0x142a6d562: add rax, rdx
    rax = t175;

    // 0x142a6d565: add rax, rsi
    rax = t176;

    // 0x142a6d568: add rax, rdi
    rax = t177;

    // 0x142a6d56b: add rax, r8
    rax = v6100;

    // 0x142a6d578: add rcx, rax
    rcx = t178;

    // 0x142a6d57b: add rcx, r15
    rcx = t179;

    // 0x142a6d57e: mov r12, rbx
    r12 = v5648;

    // 0x142a6d588: pop rbp
    rbp = v2057;

    // 0x14040e69d: mov rsp, r12
    rsp = v6134;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5640;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5700;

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
    r9 = v5713;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5844;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v5863;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v5876;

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
    rdx = v5889;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040e6ad: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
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
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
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
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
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
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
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

    // 0x140411878: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401503fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015040c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a6cabf: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a6caf0: cmp rdx, rcx
    *(bytes<0>*)<sym> = t264;

    // 0x142a6caf3: adc eax, 0
    *(bytes<0>*)<sym> = t265;

    // 0x142a6cb12: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3d7ef7c7db6bb39b;

    // 0x142a6cb15: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142a6cb25: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3d7ef7c7db6bb39c;

    // 0x142a6cb46: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t266;

    // 0x142a6cb4a: adc esi, 0
    *(bytes<0>*)<sym> = t267;

    // 0x142a6cb5a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t268;
    *(uint8_t*)0x7fff001fedee = t269;
    *(uint8_t*)0x7fff001feded = t270;
    *(uint8_t*)0x7fff001fedec = t271;
    *(uint8_t*)0x7fff001fedeb = t272;
    *(uint8_t*)0x7fff001fedea = t273;
    *(uint8_t*)0x7fff001fede9 = t274;
    *(uint64_t*)0x7fff001fede8 = v2856;

    // 0x142a6cb68: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t275;
    *(uint8_t*)0x7fff001fedf6 = t276;
    *(uint8_t*)0x7fff001fedf5 = t277;
    *(uint8_t*)0x7fff001fedf4 = t278;
    *(uint8_t*)0x7fff001fedf3 = t279;
    *(uint8_t*)0x7fff001fedf2 = t280;
    *(uint8_t*)0x7fff001fedf1 = t281;
    *(uint64_t*)0x7fff001fedf0 = v2965;

    // 0x142a6cb78: cmp r14, rax
    *(bytes<0>*)<sym> = 0x13a0ec96c2bf0cb6;

    // 0x142a6cb81: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3001;

    // 0x142a6cbd6: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x142a6cbf9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t282;
    *(uint8_t*)0x7fff001fede6 = t283;
    *(uint8_t*)0x7fff001fede5 = t284;
    *(uint8_t*)0x7fff001fede4 = t285;
    *(uint8_t*)0x7fff001fede3 = t286;
    *(uint8_t*)0x7fff001fede2 = t287;
    *(uint8_t*)0x7fff001fede1 = t288;
    *(uint64_t*)0x7fff001fede0 = v3147;

    // 0x142a6cc08: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3168;

    // 0x142a6cc1c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3188;

    // 0x142a6cc2b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3208;

    // 0x142a6cc41: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t289;
    *(uint8_t*)0x7fff001fed66 = t290;
    *(uint8_t*)0x7fff001fed65 = t291;
    *(uint8_t*)0x7fff001fed64 = t292;
    *(uint8_t*)0x7fff001fed63 = t293;
    *(uint8_t*)0x7fff001fed62 = t294;
    *(uint8_t*)0x7fff001fed61 = t295;
    *(uint64_t*)0x7fff001fed60 = v3243;

    // 0x142a6cc4b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3261;

    // 0x142a6cc7e: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t296;
    *(uint8_t*)0x7fff001fed7e = t297;
    *(uint8_t*)0x7fff001fed7d = t298;
    *(uint8_t*)0x7fff001fed7c = t299;
    *(uint8_t*)0x7fff001fed7b = t300;
    *(uint8_t*)0x7fff001fed7a = t301;
    *(uint8_t*)0x7fff001fed79 = t302;
    *(uint64_t*)0x7fff001fed78 = v3067;

    // 0x142a6cc94: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t303;
    *(uint8_t*)0x7fff001fed76 = t304;
    *(uint8_t*)0x7fff001fed75 = t305;
    *(uint8_t*)0x7fff001fed74 = t306;
    *(uint8_t*)0x7fff001fed73 = t307;
    *(uint8_t*)0x7fff001fed72 = t308;
    *(uint8_t*)0x7fff001fed71 = t309;
    *(uint64_t*)0x7fff001fed70 = v3352;

    // 0x142a6cc9e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3370;

    // 0x142a6ccdf: cmp r8, rcx
    *(bytes<0>*)<sym> = t310;

    // 0x142a6cce5: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3465;

    // 0x142a6cd83: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t311;
    *(uint8_t*)0x7fff001fed8e = t312;
    *(uint8_t*)0x7fff001fed8d = t313;
    *(uint8_t*)0x7fff001fed8c = t314;
    *(uint8_t*)0x7fff001fed8b = t315;
    *(uint8_t*)0x7fff001fed8a = t316;
    *(uint8_t*)0x7fff001fed89 = t317;
    *(uint64_t*)0x7fff001fed88 = v3567;

    // 0x142a6cddc: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2969;

    // 0x142a6cde3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3765;

    // 0x142a6ce90: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xdc;
    *(uint8_t*)0x7fff001fed9e = 0x35;
    *(uint8_t*)0x7fff001fed9d = 0xec;
    *(uint8_t*)0x7fff001fed9c = 0xd9;
    *(uint8_t*)0x7fff001fed9b = 0x93;
    *(uint8_t*)0x7fff001fed9a = 0xed;
    *(uint8_t*)0x7fff001fed99 = 0x62;
    *(uint64_t*)0x7fff001fed98 = v3901;

    // 0x142a6cea4: and ebx, r11d
    *(bytes<0>*)<sym> = t318;

    // 0x142a6ceaa: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t319;
    *(uint8_t*)0x7fff001feda6 = t320;
    *(uint8_t*)0x7fff001feda5 = t321;
    *(uint8_t*)0x7fff001feda4 = t322;
    *(uint8_t*)0x7fff001feda3 = t323;
    *(uint8_t*)0x7fff001feda2 = t324;
    *(uint8_t*)0x7fff001feda1 = t325;
    *(uint64_t*)0x7fff001feda0 = v4002;

    // 0x142a6cefe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x259397772d46e0ab;

    // 0x142a6cf12: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4123;

    // 0x142a6cf24: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4157;

    // 0x142a6cf2b: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4170;

    // 0x142a6cf72: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
    *(uint64_t*)0x7fff001fee20 = v4233;

    // 0x142a6cfcd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t333;
    *(uint8_t*)0x7fff001fee1e = t334;
    *(uint8_t*)0x7fff001fee1d = t335;
    *(uint8_t*)0x7fff001fee1c = t336;
    *(uint8_t*)0x7fff001fee1b = t337;
    *(uint8_t*)0x7fff001fee1a = t338;
    *(uint8_t*)0x7fff001fee19 = t339;
    *(uint64_t*)0x7fff001fee18 = v4296;

    // 0x142a6d02f: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x64;
    *(uint8_t*)0x7fff001fed96 = 0xbc;
    *(uint8_t*)0x7fff001fed95 = 0xf8;
    *(uint8_t*)0x7fff001fed94 = 0x3e;
    *(uint8_t*)0x7fff001fed93 = 0xf0;
    *(uint8_t*)0x7fff001fed92 = 0x4a;
    *(uint8_t*)0x7fff001fed91 = 0xac;
    *(uint64_t*)0x7fff001fed90 = v2840;

    // 0x142a6d089: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4452;

    // 0x142a6d0b6: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
    *(uint64_t*)0x7fff001fee08 = v4548;

    // 0x142a6d0c6: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v4565;

    // 0x142a6d0d2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4580;

    // 0x142a6d0de: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4595;

    // 0x142a6d0ee: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t354;
    *(uint8_t*)0x7fff001fee1e = t355;
    *(uint8_t*)0x7fff001fee1d = t356;
    *(uint8_t*)0x7fff001fee1c = t357;
    *(uint8_t*)0x7fff001fee1b = t358;
    *(uint8_t*)0x7fff001fee1a = t359;
    *(uint8_t*)0x7fff001fee19 = t360;
    *(uint64_t*)0x7fff001fee18 = v4612;

    // 0x142a6d13e: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a6d144: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x1627a36c;

    // 0x142a6d180: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a6d18b: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a6d195: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xad04684;

    // 0x142a6d1b5: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t361;
    *(uint8_t*)0x7fff001fedf6 = t362;
    *(uint8_t*)0x7fff001fedf5 = t363;
    *(uint8_t*)0x7fff001fedf4 = t364;
    *(uint8_t*)0x7fff001fedf3 = t365;
    *(uint8_t*)0x7fff001fedf2 = t366;
    *(uint8_t*)0x7fff001fedf1 = t367;
    *(uint64_t*)0x7fff001fedf0 = v4947;

    // 0x142a6d1c0: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v4960;

    // 0x142a6d1cf: mov dword ptr [rsi + rdx], r8d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x142a6d1ee: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x51;
    *(uint8_t*)0x7fff001fede6 = 0x5a;
    *(uint8_t*)0x7fff001fede5 = 0x8;
    *(uint8_t*)0x7fff001fede4 = 0xd0;
    *(uint8_t*)0x7fff001fede3 = 0x96;
    *(uint8_t*)0x7fff001fede2 = 0x27;
    *(uint8_t*)0x7fff001fede1 = 0xa3;
    *(uint64_t*)0x7fff001fede0 = v5018;

    // 0x142a6d22a: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v5086;

    // 0x142a6d285: and r12d, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x142a6d342: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0xf6;
    *(uint8_t*)0x7fff001fedae = 0x97;
    *(uint8_t*)0x7fff001fedad = 0xa3;
    *(uint8_t*)0x7fff001fedac = 0x48;
    *(uint8_t*)0x7fff001fedab = 0xfa;
    *(uint8_t*)0x7fff001fedaa = 0xae;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v4943;

    // 0x142a6d34f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x12;
    *(uint8_t*)0x7fff001fee16 = 0x16;
    *(uint8_t*)0x7fff001fee15 = 0x77;
    *(uint8_t*)0x7fff001fee14 = 0xa;
    *(uint8_t*)0x7fff001fee13 = 0x83;
    *(uint8_t*)0x7fff001fee12 = 0xc1;
    *(uint8_t*)0x7fff001fee11 = 0xb6;
    *(uint64_t*)0x7fff001fee10 = v5412;

    // 0x142a6d3a3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t369;
    *(uint8_t*)0x7fff001fedce = t370;
    *(uint8_t*)0x7fff001fedcd = t371;
    *(uint8_t*)0x7fff001fedcc = t372;
    *(uint8_t*)0x7fff001fedcb = t373;
    *(uint8_t*)0x7fff001fedca = t374;
    *(uint8_t*)0x7fff001fedc9 = t375;
    *(uint64_t*)0x7fff001fedc8 = v5196;

    // 0x142a6d3a7: and ecx, r11d
    *(bytes<0>*)<sym> = t376;

    // 0x142a6d3ad: or ecx, r13d
    *(bytes<0>*)<sym> = t377;

    // 0x142a6d405: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v5503;

    // 0x142a6d408: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v5640;

    // 0x142a6d423: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
    *(uint64_t*)0x7fff001fee70 = v5700;

    // 0x142a6d42b: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t399;
    *(uint8_t*)0x7fff001fef2e = t400;
    *(uint8_t*)0x7fff001fef2d = t401;
    *(uint8_t*)0x7fff001fef2c = t402;
    *(uint8_t*)0x7fff001fef2b = t403;
    *(uint8_t*)0x7fff001fef2a = t404;
    *(uint8_t*)0x7fff001fef29 = t405;
    *(uint64_t*)0x7fff001fef28 = v5713;

    // 0x142a6d489: mov qword ptr [rbx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x51;
    *(uint8_t*)0x7fff001fef36 = 0x5a;
    *(uint8_t*)0x7fff001fef35 = 0x8;
    *(uint8_t*)0x7fff001fef34 = 0xd0;
    *(uint8_t*)0x7fff001fef33 = 0x96;
    *(uint8_t*)0x7fff001fef32 = 0x27;
    *(uint8_t*)0x7fff001fef31 = 0xa3;
    *(uint64_t*)0x7fff001fef30 = v5844;

    // 0x142a6d494: mov qword ptr [rbx + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v5863;

    // 0x142a6d49f: mov qword ptr [rbx + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v5876;

    // 0x142a6d4aa: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v5889;

    // 0x142a6d4f4: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t413;
    *(uint8_t*)0x7fff001fefde = t414;
    *(uint8_t*)0x7fff001fefdd = t415;
    *(uint8_t*)0x7fff001fefdc = t416;
    *(uint8_t*)0x7fff001fefdb = t417;
    *(uint8_t*)0x7fff001fefda = t418;
    *(uint8_t*)0x7fff001fefd9 = t419;
    *(uint64_t*)0x7fff001fefd8 = v5966;

    // 0x142a6d4ff: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x12;
    *(uint8_t*)0x7fff001fefe6 = 0x16;
    *(uint8_t*)0x7fff001fefe5 = 0x77;
    *(uint8_t*)0x7fff001fefe4 = 0xa;
    *(uint8_t*)0x7fff001fefe3 = 0x83;
    *(uint8_t*)0x7fff001fefe2 = 0xc1;
    *(uint8_t*)0x7fff001fefe1 = 0xb6;
    *(uint64_t*)0x7fff001fefe0 = v5985;

    // 0x14040e6a0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14040e6a5;

    // 0x14040e6ad: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14040e6b1;

    // 0x515a08d09627bce2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = 0x50;
```
