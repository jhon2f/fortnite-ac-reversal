# Devirtualized pseudocode — chain driver_14049e5de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049e5de` |
| seed | `0x17dcb68df0eb208d` |
| insns_emulated | `4000` |
| expected_insns | `10569` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142560923` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3628 |
| raw mem_writes | 2544 |
| stmts after lifting | 6172 |
| constant-only writes before fold | 4509 |
| constant-only writes after fold  | 4509 |
| byte-stores coalesced | 268 |
| stmts killed by DCE | 3254 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x9
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fead0
   rip = 0x14256092d
```

## CSE common sub-expressions

```
    t1 = (v3115 & v3111)
    t2 = (0x14 + v2805)
    t3 = (v3124 & v3111)
    t4 = (v3133 >> 0x24)
    t5 = zext<?>(v3150)
    t6 = zext<?>(v3153)
    t7 = (v3154 << 0x24)
    t8 = (v3171 ^ v3169)
    t9 = (v3175 * v3169)
   t10 = (v3186 >> 0x3c)
   t11 = (v3195 >> 0x20)
   t12 = (v3197 >> (zext<64>(extract<7:0>(v3188)) & 0x3f))
   t13 = (v3162 | v3126)
   t14 = (v3204 ^ v3182)
   t15 = (v3218 * v3169)
   t16 = (v3231 ^ v3229)
   t17 = (v3235 * v3229)
   t18 = (v3246 >> 0x3c)
   t19 = (v3255 >> 0x20)
   t20 = (v3257 >> (zext<64>(extract<7:0>(v3248)) & 0x3f))
   t21 = (v3264 ^ v3242)
   t22 = (v3271 * v3229)
   t23 = (v3225 ^ v3278)
   t24 = (v3291 ^ v3282)
   t25 = (v3302 ^ v3300)
   t26 = (v3306 * v3300)
   t27 = (v3317 >> 0x3c)
   t28 = (v3326 >> 0x20)
   t29 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t30 = (v3335 ^ v3313)
   t31 = (v3342 * v3300)
   t32 = (v3349 ^ v3289)
   t33 = (v3373 ^ v3353)
   t34 = (v3382 - v3211)
   t35 = (v3211 - v3109)
   t36 = (v3375 | v3293)
   t37 = concat(0x0, ((v3412 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3416)
   t39 = (v3428 ^ v3426)
   t40 = (v3441 * v3426)
   t41 = (v3452 >> 0x3c)
   t42 = (v3461 >> 0x20)
   t43 = (v3463 >> (zext<64>(extract<7:0>(v3454)) & 0x3f))
   t44 = (v3470 ^ v3448)
   t45 = (v3477 * v3426)
   t46 = (v3484 ^ v3360)
   t47 = concat(0x0, ((v3503 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3518)
   t49 = (v3384 * v3519)
   t50 = (v3526 + v3392)
   t51 = (v3610 * v3519)
   t52 = (v3628 + v3636)
   t53 = (0x4 + v3304)
   t54 = (v3652 & v3654)
   t55 = zext<?>(v3671)
   t56 = (v3672 << 0x24)
   t57 = (v3682 | v3656)
   t58 = (v3577 - v3689)
   t59 = (v3689 - v3564)
   t60 = (v7501 * v7494)
   t61 = (v7503 + v3719)
   t62 = (v7550 * v7494)
   t63 = (v7572 + v7558)
   t64 = (v12680 * v12649)
   t65 = (v12672 + v12682)
   t66 = (v12717 * v12649)
   t67 = (v12735 + v12743)
   t68 = (v12937 ^ v12933)
   t69 = (v12939 * v12933)
   t70 = (v12950 >> 0x3c)
   t71 = (v12959 >> 0x20)
   t72 = (v12961 >> (zext<64>(extract<7:0>(v12952)) & 0x3f))
   t73 = (v12977 ^ v12975)
   t74 = (v12979 * v12975)
   t75 = (v12990 >> 0x3c)
   t76 = (v12999 >> 0x20)
   t77 = (v13001 >> (zext<64>(extract<7:0>(v12992)) & 0x3f))
   t78 = (v13017 ^ v13015)
   t79 = (v13019 * v13015)
   t80 = (v13030 >> 0x3c)
   t81 = (v13039 >> 0x20)
   t82 = (v13041 >> (zext<64>(extract<7:0>(v13032)) & 0x3f))
   t83 = (v12935 ^ v13055)
   t84 = (v13057 * v13055)
   t85 = (v13068 >> 0x3c)
   t86 = (v13077 >> 0x20)
   t87 = (v13079 >> (zext<64>(extract<7:0>(v13070)) & 0x3f))
   t88 = (v13105 * v12656)
   t89 = (v13117 + v13189)
   t90 = (v13197 + 0xffffffffffffffc0)
   t91 = (v12968 ^ v12946)
   t92 = (v13272 * v13279)
   t93 = (v13008 ^ v12986)
   t94 = (v13285 * v13292)
   t95 = (v13281 ^ v13294)
   t96 = (v13305 + v13298)
   t97 = (v13048 ^ v13026)
   t98 = (v13315 * v13322)
   t99 = (v13324 ^ v13294)
  t100 = (v13335 ^ v13328)
  t101 = (v13086 ^ v13064)
  t102 = (v13344 * v13351)
  t103 = (v13353 ^ v13294)
  t104 = (v13364 ^ v13357)
  t105 = (v13366 | v13337)
  t106 = concat(0x0, ((v13446 == 1) ? 0x1 : 0x0))
  t107 = (v13452 ^ v13450)
  t108 = (v13454 * v13450)
  t109 = (v13465 >> 0x3c)
  t110 = (v13474 >> 0x20)
  t111 = (v13476 >> (zext<64>(extract<7:0>(v13467)) & 0x3f))
  t112 = (v13483 ^ v13461)
  t113 = (v13490 * v13450)
  t114 = (v13497 ^ v13294)
  t115 = concat(0x0, ((v13523 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v13611)
  t117 = (v13612 * v13307)
  t118 = (v13680 - v13623)
  t119 = (v15220 + v15222)
  t120 = (v15222 + v13690)
  t121 = (v15207 - v15243)
  t122 = (v15270 + v15262)
  t123 = (v15495 - v15476)
  t124 = (v15510 + v15502)
  t125 = (v15512 + v15520)
  t126 = (v15760 ^ v15756)
  t127 = (v15762 * v15756)
  t128 = (v15784 >> 0x3c)
  t129 = (v15769 >> 0x20)
  t130 = (v15793 >> (zext<64>(extract<7:0>(v15786)) & 0x3f))
  t131 = (v15848 ^ v15846)
  t132 = (v15850 * v15846)
  t133 = (v15861 >> 0x3c)
  t134 = (v15870 >> 0x20)
  t135 = (v15872 >> (zext<64>(extract<7:0>(v15863)) & 0x3f))
  t136 = (v15886 ^ v15899)
  t137 = (v15901 * v15899)
  t138 = (v15908 >> 0x3c)
  t139 = (v15912 >> 0x20)
  t140 = (v15932 >> (zext<64>(extract<7:0>(v15925)) & 0x3f))
  t141 = (v15988 - v15990)
  t142 = (v16008 + v16000)
  t143 = (v16056 - v16048)
  t144 = (v15800 ^ v15769)
  t145 = (v16066 * v16073)
  t146 = (v16075 ^ v3289)
  t147 = (v16097 - v15990)
  t148 = (v16157 + v16149)
  t149 = (v16167 + v15224)
  t150 = (v16201 + v16224)
  t151 = (v16226 + v16234)
  t152 = (v16279 - v16281)
  t153 = (v16336 + v16281)
  t154 = (v16381 - v16374)
  t155 = (v16391 + v16383)
  t156 = (v16403 + v16411)
  t157 = (v15879 ^ v15857)
  t158 = (v16530 * v16537)
  t159 = (v15939 ^ v15908)
  t160 = (v16543 * v16550)
  t161 = (v16552 ^ v16539)
  t162 = (v16563 ^ v16556)
  t163 = (v16572 + v16565)
  t164 = (v16608 & v16610)
  t165 = (v16454 + v16574)
  t166 = (v16619 & v16610)
  t167 = (v16574 >> 0x24)
  t168 = zext<?>(v16656)
  t169 = (v16657 << 0x24)
  t170 = (v16665 | v16627)
  t171 = (v16679 * v16672)
  t172 = (v16681 + v16604)
  t173 = (v16685 + v16508)
  t174 = (v17028 - v17020)
  t175 = (v17038 + v17020)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2807)
  t261 = extract<55:48>(v2807)
  t262 = extract<47:40>(v2807)
  t263 = extract<39:32>(v2807)
  t264 = extract<31:24>(v2807)
  t265 = extract<23:16>(v2807)
  t266 = extract<15:8>(v2807)
  t267 = extract<63:56>(v2970)
  t268 = extract<55:48>(v2970)
  t269 = extract<47:40>(v2970)
  t270 = extract<39:32>(v2970)
  t271 = extract<31:24>(v2970)
  t272 = extract<23:16>(v2970)
  t273 = extract<15:8>(v2970)
  t274 = extract<63:56>(v3022)
  t275 = extract<55:48>(v3022)
  t276 = extract<47:40>(v3022)
  t277 = extract<39:32>(v3022)
  t278 = extract<31:24>(v3022)
  t279 = extract<23:16>(v3022)
  t280 = extract<15:8>(v3022)
  t281 = (v3126 - v3117)
  t282 = extract<31:0>(v3135)
  t283 = (v3150 + zext<?>(v3144))
  t284 = extract<63:56>(v3289)
  t285 = extract<55:48>(v3289)
  t286 = extract<47:40>(v3289)
  t287 = extract<39:32>(v3289)
  t288 = extract<31:24>(v3289)
  t289 = extract<23:16>(v3289)
  t290 = extract<15:8>(v3289)
  t291 = extract<31:0>(v3414)
  t292 = ((v3412 == 1) ? 0x1 : 0x0)
  t293 = extract<63:56>(v3304)
  t294 = extract<55:48>(v3304)
  t295 = extract<47:40>(v3304)
  t296 = extract<39:32>(v3304)
  t297 = extract<31:24>(v3304)
  t298 = extract<23:16>(v3304)
  t299 = extract<15:8>(v3304)
  t300 = (v3488 - v3495)
  t301 = ((v3503 == 1) ? 0x1 : 0x0)
  t302 = extract<31:0>(v3507)
  t303 = (v3416 & extract<31:0>(v3507))
  t304 = extract<63:56>(v3519)
  t305 = extract<55:48>(v3519)
  t306 = extract<47:40>(v3519)
  t307 = extract<39:32>(v3519)
  t308 = extract<31:24>(v3518)
  t309 = extract<23:16>(v3518)
  t310 = extract<15:8>(v3518)
  t311 = (v3656 - v3117)
  t312 = (extract<31:0>(v3135) + zext<?>(v3665))
  t313 = extract<63:56>(v3700)
  t314 = extract<55:48>(v3700)
  t315 = extract<47:40>(v3700)
  t316 = extract<39:32>(v3700)
  t317 = extract<31:24>(v3700)
  t318 = extract<23:16>(v3700)
  t319 = extract<15:8>(v3700)
  t320 = extract<63:56>(v3719)
  t321 = extract<55:48>(v3719)
  t322 = extract<47:40>(v3719)
  t323 = extract<39:32>(v3719)
  t324 = extract<31:24>(v3719)
  t325 = extract<23:16>(v3719)
  t326 = extract<15:8>(v3719)
  t327 = extract<63:56>(v8518)
  t328 = extract<55:48>(v8518)
  t329 = extract<47:40>(v8518)
  t330 = extract<39:32>(v8518)
  t331 = (v13501 - v13508)
  t332 = (extract<31:0>(v13525) & extract<31:0>(v13448))
  t333 = extract<63:56>(v13619)
  t334 = extract<55:48>(v13619)
  t335 = extract<47:40>(v13619)
  t336 = extract<39:32>(v13619)
  t337 = extract<31:24>(v13619)
  t338 = extract<23:16>(v13619)
  t339 = extract<15:8>(v13619)
  t340 = extract<63:56>(v13690)
  t341 = extract<55:48>(v13690)
  t342 = extract<47:40>(v13690)
  t343 = extract<39:32>(v13690)
  t344 = extract<31:24>(v13690)
  t345 = extract<23:16>(v13690)
  t346 = extract<15:8>(v13690)
  t347 = extract<63:56>(v15224)
  t348 = extract<55:48>(v15224)
  t349 = extract<47:40>(v15224)
  t350 = extract<39:32>(v15224)
  t351 = extract<31:24>(v15224)
  t352 = extract<23:16>(v15224)
  t353 = extract<15:8>(v15224)
  t354 = extract<63:56>(v15243)
  t355 = extract<55:48>(v15243)
  t356 = extract<47:40>(v15243)
  t357 = extract<39:32>(v15243)
  t358 = extract<31:24>(v15243)
  t359 = extract<23:16>(v15243)
  t360 = extract<15:8>(v15243)
  t361 = extract<63:56>(v15272)
  t362 = extract<55:48>(v15272)
  t363 = extract<47:40>(v15272)
  t364 = extract<39:32>(v15272)
  t365 = extract<31:24>(v15272)
  t366 = extract<23:16>(v15272)
  t367 = extract<15:8>(v15272)
  t368 = extract<63:56>(v15476)
  t369 = extract<55:48>(v15476)
  t370 = extract<47:40>(v15476)
  t371 = extract<39:32>(v15476)
  t372 = extract<31:24>(v15476)
  t373 = extract<23:16>(v15476)
  t374 = extract<15:8>(v15476)
  t375 = extract<63:56>(v15769)
  t376 = extract<55:48>(v15769)
  t377 = extract<47:40>(v15769)
  t378 = extract<39:32>(v15769)
  t379 = extract<31:24>(v15769)
  t380 = extract<23:16>(v15769)
  t381 = extract<15:8>(v15769)
  t382 = extract<63:56>(v15758)
  t383 = extract<55:48>(v15758)
  t384 = extract<47:40>(v15758)
  t385 = extract<39:32>(v15758)
  t386 = extract<31:24>(v15758)
  t387 = extract<23:16>(v15758)
  t388 = extract<15:8>(v15758)
  t389 = extract<63:56>(v15908)
  t390 = extract<55:48>(v15908)
  t391 = extract<47:40>(v15908)
  t392 = extract<39:32>(v15908)
  t393 = extract<31:24>(v15908)
  t394 = extract<23:16>(v15908)
  t395 = extract<15:8>(v15908)
  t396 = extract<63:56>(v16079)
  t397 = extract<55:48>(v16079)
  t398 = extract<47:40>(v16079)
  t399 = extract<39:32>(v16079)
  t400 = extract<31:24>(v16079)
  t401 = extract<23:16>(v16079)
  t402 = extract<15:8>(v16079)
  t403 = extract<63:56>(v16244)
  t404 = extract<55:48>(v16244)
  t405 = extract<47:40>(v16244)
  t406 = extract<39:32>(v16244)
  t407 = extract<31:24>(v16244)
  t408 = extract<23:16>(v16244)
  t409 = extract<15:8>(v16244)
  t410 = extract<63:56>(v16353)
  t411 = extract<55:48>(v16353)
  t412 = extract<47:40>(v16353)
  t413 = extract<39:32>(v16353)
  t414 = extract<31:24>(v16353)
  t415 = extract<23:16>(v16353)
  t416 = extract<15:8>(v16353)
  t417 = extract<63:56>(v16415)
  t418 = extract<55:48>(v16415)
  t419 = extract<47:40>(v16415)
  t420 = extract<39:32>(v16415)
  t421 = extract<31:24>(v16415)
  t422 = extract<23:16>(v16415)
  t423 = extract<15:8>(v16415)
  t424 = (v16627 - v16612)
  t425 = ((extract<31:0>(v16641) + 0x7ff) + zext<?>(v16650))
  t426 = extract<63:56>(v17042)
  t427 = extract<55:48>(v17042)
  t428 = extract<47:40>(v17042)
  t429 = extract<39:32>(v17042)
  t430 = extract<31:24>(v17042)
  t431 = extract<23:16>(v17042)
  t432 = extract<15:8>(v17042)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14179bb10: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14255c8d7: mov rbp, rsp
    rbp = v2770;

    // 0x14255c8da: sub rsp, 0x360
    rsp = 0x7fff001fead0;

    // 0x14255c8e1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14255c8ec: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14255c8f1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14255c8fd: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14255c90c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14255c91b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14255c992: mov rcx, rax
    rcx = v2916;

    // 0x14255c99c: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14255c9ab: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14255c9d8: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14255c9f8: mov rdx, rsi
    rdx = v2833;

    // 0x14255ca1a: mov r11, r9
    r11 = v2924;

    // 0x14255ca27: mov rcx, r8
    rcx = v2805;

    // 0x14255ca2a: mov r13, r8
    r13 = v2805;

    // 0x14255ca2d: and r13, rdx
    r13 = t1;

    // 0x14255ca30: lea rsi, [r8 + 0x14]
    rsi = t2;

    // 0x14255ca34: and rsi, rdx
    rsi = t3;

    // 0x14255ca37: mov rax, r8
    rax = v2805;

    // 0x14255ca3a: shr rax, 0x24
    rax = t4;

    // 0x14255ca41: mov edx, eax
    rdx = t5;

    // 0x14255ca43: adc edx, 0
    rdx = t6;

    // 0x14255ca46: shl rdx, 0x24
    rdx = t7;

    // 0x14255ca54: mov r9, rcx
    r9 = v3113;

    // 0x14255ca57: mov rbx, rcx
    rbx = v3113;

    // 0x14255ca5a: xor r9, r8
    r9 = t8;

    // 0x14255ca5d: imul r9, r8
    r9 = t9;

    // 0x14255ca61: mov rcx, r9
    rcx = v3182;

    // 0x14255ca64: shr rcx, 0x3c
    rcx = t10;

    // 0x14255ca68: mov rdi, r9
    rdi = v3182;

    // 0x14255ca6b: shr rdi, 0x20
    rdi = t11;

    // 0x14255ca6f: shr rdi, cl
    rdi = t12;

    // 0x14255ca72: or rdx, rsi
    rdx = t13;

    // 0x14255ca75: xor rdi, r9
    rdi = t14;

    // 0x14255ca78: imul rdi, r8
    rdi = t15;

    // 0x14255ca86: mov r8, rbx
    r8 = v3173;

    // 0x14255ca89: mov r14, rbx
    r14 = v3173;

    // 0x14255ca8c: xor r8, rsi
    r8 = t16;

    // 0x14255ca8f: imul r8, rsi
    r8 = t17;

    // 0x14255ca93: mov rcx, r8
    rcx = v3242;

    // 0x14255ca96: shr rcx, 0x3c
    rcx = t18;

    // 0x14255ca9a: mov r9, r8
    r9 = v3242;

    // 0x14255ca9d: shr r9, 0x20
    r9 = t19;

    // 0x14255caa1: shr r9, cl
    r9 = t20;

    // 0x14255caa4: xor r9, r8
    r9 = t21;

    // 0x14255caa7: imul r9, rsi
    r9 = t22;

    // 0x14255caab: xor rdi, r9
    rdi = t23;

    // 0x14255caae: mov rbx, r9
    rbx = v3278;

    // 0x14255cabb: xor r8, rdi
    r8 = t24;

    // 0x14255cac8: mov rdi, r14
    rdi = v3233;

    // 0x14255cacb: mov r15, r14
    r15 = v3233;

    // 0x14255cace: xor rdi, rsi
    rdi = t25;

    // 0x14255cad1: imul rdi, rsi
    rdi = t26;

    // 0x14255cad5: mov rcx, rdi
    rcx = v3313;

    // 0x14255cad8: shr rcx, 0x3c
    rcx = t27;

    // 0x14255cadc: mov r9, rdi
    r9 = v3313;

    // 0x14255cadf: shr r9, 0x20
    r9 = t28;

    // 0x14255cae3: shr r9, cl
    r9 = t29;

    // 0x14255cae6: xor r9, rdi
    r9 = t30;

    // 0x14255cae9: imul r9, rsi
    r9 = t31;

    // 0x14255caed: xor r9, rbx
    r9 = t32;

    // 0x14255caf0: mov r14, rbx
    r14 = v3289;

    // 0x14255cb04: xor rcx, r9
    rcx = t33;

    // 0x14255cb0e: sub rsi, rdx
    rsi = t34;

    // 0x14255cb11: sub rdx, r11
    rdx = t35;

    // 0x14255cb16: or rcx, r8
    rcx = t36;

    // 0x14255cb19: sete dil
    rdi = t37;

    // 0x14255cb1d: mov ebx, edi
    rbx = t38;

    // 0x14255cb2f: mov r8, r15
    r8 = v3304;

    // 0x14255cb36: xor r8, rdi
    r8 = t39;

    // 0x14255cb39: imul r8, rdi
    r8 = t40;

    // 0x14255cb3d: mov rcx, r8
    rcx = v3448;

    // 0x14255cb40: shr rcx, 0x3c
    rcx = t41;

    // 0x14255cb44: mov r9, r8
    r9 = v3448;

    // 0x14255cb47: shr r9, 0x20
    r9 = t42;

    // 0x14255cb4b: shr r9, cl
    r9 = t43;

    // 0x14255cb4e: xor r9, r8
    r9 = t44;

    // 0x14255cb51: imul r9, rdi
    r9 = t45;

    // 0x14255cb55: xor r9, r14
    r9 = t46;

    // 0x14255cb6a: sete cl
    rcx = t47;

    // 0x14255cb73: mov edi, ebx
    rdi = t38;

    // 0x14255cb75: and edi, ecx
    rdi = t48;

    // 0x14255cb77: imul rsi, rdi
    rsi = t49;

    // 0x14255cb82: add rsi, rdx
    rsi = t50;

    // 0x14255cb90: mov r8, r11
    r8 = v3109;

    // 0x14255cbae: mov rdx, r11
    rdx = v3577;

    // 0x14255cbe0: imul rsi, rdi
    rsi = t51;

    // 0x14255cbe4: add rdx, rsi
    rdx = t52;

    // 0x14255cbeb: lea rcx, [r15 + 4]
    rcx = t53;

    // 0x14255cbf9: and rcx, rsi
    rcx = t54;

    // 0x14255cbff: adc eax, 0
    rax = t55;

    // 0x14255cc08: shl rax, 0x24
    rax = t56;

    // 0x14255cc0c: or rax, rcx
    rax = t57;

    // 0x14255cc19: sub r11, rax
    r11 = t58;

    // 0x14255cc20: sub rax, r8
    rax = t59;

    // 0x14255cc80: mov rcx, r12
    rcx = v3749;

    // 0x14255cc87: mov rdx, r13
    rdx = v3771;

    // 0x14255cc9b: mov rsi, rcx
    rsi = v3943;

    // 0x14255ccb6: mov rax, r12
    rax = v3749;

    // 0x14255ccbd: mov rcx, r13
    rcx = v3771;

    // 0x14255ccef: mov rcx, r12
    rcx = v3749;

    // 0x14255ccf6: mov rax, r13
    rax = v3771;

    // 0x14255cd1d: mov rcx, r12
    rcx = v3749;

    // 0x14255cd24: mov rsi, r13
    rsi = v3771;

    // 0x14255cd5f: mov rax, r11
    rax = v4277;

    // 0x14255cd6b: mov rcx, r10
    rcx = v4288;

    // 0x14255cd7b: mov rsi, rdx
    rsi = v4309;

    // 0x14255cd90: mov rax, r13
    rax = v3771;

    // 0x14255cda1: mov rax, r12
    rax = v3749;

    // 0x14255cdb4: mov rax, r11
    rax = v4277;

    // 0x14255cdbb: mov rdx, r13
    rdx = v3771;

    // 0x14255cdc6: mov r8, r10
    r8 = v4288;

    // 0x14255cdcd: mov rdx, r12
    rdx = v3749;

    // 0x14255ce16: mov rax, rcx
    rax = v4568;

    // 0x14255ce21: or r9, rax
    r9 = v4583;

    // 0x14255ce83: or r9, rax
    r9 = v4730;

    // 0x14255ce9b: mov r8, rax
    r8 = v4781;

    // 0x14255ce9e: mov rdi, rax
    rdi = v4781;

    // 0x14255ceb9: or r9, r8
    r9 = v4798;

    // 0x14255cf2d: or r9, rax
    r9 = v4982;

    // 0x14255cf30: mov rcx, r11
    rcx = v4277;

    // 0x14255cf37: mov rdi, r10
    rdi = v4288;

    // 0x14255cf47: mov rcx, rax
    rcx = v5033;

    // 0x14255cf62: or r9, rcx
    r9 = v5048;

    // 0x14255cf70: mov rcx, r11
    rcx = v4277;

    // 0x14255cf77: mov rdx, r10
    rdx = v4288;

    // 0x14255cfad: or r9, rax
    r9 = v5175;

    // 0x14255cfb9: mov rax, rcx
    rax = v5208;

    // 0x14255cfbc: mov rdx, rcx
    rdx = v5208;

    // 0x14255cfd4: or r9, rax
    r9 = v5225;

    // 0x14255d015: or r9, rax
    r9 = v5331;

    // 0x14255d022: mov rdx, r9
    rdx = v5347;

    // 0x14255d02c: xor rdx, rax
    rdx = v5354;

    // 0x14255d033: mov rcx, rdx
    rcx = v5376;

    // 0x14255d03a: mov rsi, rdx
    rsi = v5376;

    // 0x14255d04b: mov rdi, rsi
    rdi = v5412;

    // 0x14255d058: xor r9, rax
    r9 = v5418;

    // 0x14255d05f: mov rcx, r9
    rcx = v5427;

    // 0x14255d066: mov rsi, r9
    rsi = v5427;

    // 0x14255d06d: shr rsi, cl
    rsi = v5442;

    // 0x14255d07a: mov r9, rdi
    r9 = v5416;

    // 0x14255d0b1: mov rdi, r12
    rdi = v3749;

    // 0x14255d0b8: mov rdx, r13
    rdx = v3771;

    // 0x14255d17d: mov rcx, r10
    rcx = v4288;

    // 0x14255d184: mov rsi, r11
    rsi = v4277;

    // 0x14255d1b6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4351;

    // 0x14255d1bf: mov r8, qword ptr [rbp - 0x158]
    r8 = v4378;

    // 0x14255d1e3: mov rcx, r8
    rcx = v6023;

    // 0x14255d1eb: mov rdi, rcx
    rdi = v6088;

    // 0x14255d1f8: mov rax, qword ptr [rbp - 0x80]
    rax = v4422;

    // 0x14255d234: mov rcx, rsi
    rcx = v6202;

    // 0x14255d242: or rdx, rcx
    rdx = v6217;

    // 0x14255d289: or rdx, rax
    rdx = v6323;

    // 0x14255d28c: mov rcx, r13
    rcx = v3771;

    // 0x14255d293: mov rax, r12
    rax = v3749;

    // 0x14255d2a1: mov rcx, rsi
    rcx = v6374;

    // 0x14255d2a4: mov rdi, rsi
    rdi = v6374;

    // 0x14255d2bf: or rdx, rcx
    rdx = v6391;

    // 0x14255d304: or rdx, rax
    rdx = v6516;

    // 0x14255d307: mov rcx, r11
    rcx = v4277;

    // 0x14255d30e: mov rax, r10
    rax = v4288;

    // 0x14255d31c: mov rcx, rsi
    rcx = v6567;

    // 0x14255d31f: mov r8, rsi
    r8 = v6567;

    // 0x14255d337: or rdx, rcx
    rdx = v6584;

    // 0x14255d342: mov rcx, r11
    rcx = v4277;

    // 0x14255d349: mov rsi, r10
    rsi = v4288;

    // 0x14255d382: or rdx, rax
    rdx = v6713;

    // 0x14255d385: mov rcx, r10
    rcx = v4288;

    // 0x14255d38c: mov rax, r11
    rax = v4277;

    // 0x14255d398: mov rcx, rsi
    rcx = v6762;

    // 0x14255d3b3: or rdx, rcx
    rdx = v6777;

    // 0x14255d3e8: mov rcx, rdx
    rcx = v6793;

    // 0x14255d3f8: or rcx, rax
    rcx = v6895;

    // 0x14255d405: mov rdx, rcx
    rdx = v6913;

    // 0x14255d408: mov r8, rcx
    r8 = v6913;

    // 0x14255d40b: xor rdx, rax
    rdx = v6920;

    // 0x14255d412: mov rcx, rdx
    rcx = v6933;

    // 0x14255d419: mov r10, rdx
    r10 = v6933;

    // 0x14255d42d: mov rdi, r8
    rdi = v6924;

    // 0x14255d430: mov r11, r8
    r11 = v6924;

    // 0x14255d433: xor rdi, rsi
    rdi = v6962;

    // 0x14255d43a: mov rcx, rdi
    rcx = v6975;

    // 0x14255d441: mov r8, rdi
    r8 = v6975;

    // 0x14255d47b: mov rdx, r11
    rdx = v6966;

    // 0x14255d47e: mov rdi, r11
    rdi = v6966;

    // 0x14255d485: xor rdx, rax
    rdx = v7049;

    // 0x14255d48c: mov rcx, rdx
    rcx = v7073;

    // 0x14255d493: mov rsi, rdx
    rsi = v7073;

    // 0x14255d4a7: mov r12, r10
    r12 = v7011;

    // 0x14255d4d4: mov r11, qword ptr [rbp - 0x90]
    r11 = v5347;

    // 0x14255d4db: mov rdx, r11
    rdx = v7165;

    // 0x14255d4de: xor rdx, rax
    rdx = v7163;

    // 0x14255d4e5: mov rcx, rdx
    rcx = v7176;

    // 0x14255d4ec: mov rsi, rdx
    rsi = v7176;

    // 0x14255d4fd: mov r10, r9
    r10 = v5474;

    // 0x14255d51c: mov r8, rcx
    r8 = v7253;

    // 0x14255d530: xor rdi, rax
    rdi = v7268;

    // 0x14255d537: mov rcx, rdi
    rcx = v7277;

    // 0x14255d53e: mov rsi, rdi
    rsi = v7277;

    // 0x14255d564: mov r9, rcx
    r9 = v7341;

    // 0x14255d578: mov rdx, r11
    rdx = v7165;

    // 0x14255d57b: xor rdx, rax
    rdx = v7356;

    // 0x14255d582: mov rcx, rdx
    rcx = v7367;

    // 0x14255d589: mov rsi, rdx
    rsi = v7367;

    // 0x14255d5b9: or rbx, qword ptr [rbp - 0x108]
    rbx = v3519;

    // 0x14255d5cb: or rbx, rax
    rbx = v7451;

    // 0x14255d5ce: mov rax, r9
    rax = v7343;

    // 0x14255d5d1: or rax, r8
    rax = v7255;

    // 0x14255d5d4: or rax, rcx
    rax = v7431;

    // 0x14255d5d7: or rax, rbx
    rax = v7471;

    // 0x14255d5da: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3700;

    // 0x14255d5de: imul rcx, rax
    rcx = t60;

    // 0x14255d5e2: add rcx, qword ptr [rbp - 0x58]
    rcx = t61;

    // 0x14255d5e6: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2895;

    // 0x14255d5f8: movdqu xmm0, xmmword ptr [rcx + r9]
    zmm0 = 0xf31315c096bd6c4c;

    // 0x14255d608: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2846;

    // 0x14255d60f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3581;

    // 0x14255d616: mov rdx, r10
    rdx = v7536;

    // 0x14255d629: imul rsi, rax
    rsi = t62;

    // 0x14255d63e: add rax, rsi
    rax = t63;

    // 0x14255d645: movdqu xmm1, xmmword ptr [rax + r9]
    zmm1 = 0xf31315c096bd6c4c;

    // 0x14255d65f: mov rax, r10
    rax = v7536;

    // 0x14255d688: mov r9, qword ptr [rbp - 0x40]
    r9 = v4309;

    // 0x14255d6b1: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x14255d6b6: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x14255d6c0: mov rcx, r8
    rcx = v7720;

    // 0x14255d6cc: mov rax, r15
    rax = v7731;

    // 0x14255d6dc: mov rdi, rsi
    rdi = v7752;

    // 0x14255d6f8: mov rcx, r8
    rcx = v7720;

    // 0x14255d6ff: mov rsi, r15
    rsi = v7731;

    // 0x14255d72b: mov rcx, r9
    rcx = v7785;

    // 0x14255d737: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4568;

    // 0x14255d747: mov rax, qword ptr [rbp - 0x290]
    rax = v4717;

    // 0x14255d75a: mov rax, qword ptr [rbp - 0xe0]
    rax = v4781;

    // 0x14255d765: or rcx, rax
    rcx = v7975;

    // 0x14255d768: mov rax, qword ptr [rbp - 0x2a0]
    rax = v4969;

    // 0x14255d780: or rcx, rax
    rcx = v7991;

    // 0x14255d783: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5033;

    // 0x14255d79b: or rcx, rdx
    rcx = v8016;

    // 0x14255d79e: mov rax, qword ptr [rbp - 0x2b8]
    rax = v5162;

    // 0x14255d7b6: or rcx, rax
    rcx = v8041;

    // 0x14255d7b9: mov rax, qword ptr [rbp - 0x68]
    rax = v5208;

    // 0x14255d7ce: or rcx, rax
    rcx = v8066;

    // 0x14255d7d1: mov rax, qword ptr [rbp - 0x298]
    rax = v5318;

    // 0x14255d7df: or rcx, rax
    rcx = v8091;

    // 0x14255d7e2: mov r13, rcx
    r13 = v8105;

    // 0x14255d7e5: mov rdx, r8
    rdx = v7720;

    // 0x14255d7f1: mov rsi, rax
    rsi = v8123;

    // 0x14255d7f4: mov r10, rax
    r10 = v8123;

    // 0x14255d7ff: mov rax, r15
    rax = v7731;

    // 0x14255d80b: mov rcx, r9
    rcx = v8156;

    // 0x14255d81e: mov rdi, rsi
    rdi = v8190;

    // 0x14255d821: mov r11, rsi
    r11 = v8190;

    // 0x14255d83c: or r13, rdi
    r13 = v8196;

    // 0x14255d83f: mov rsi, r10
    rsi = v8127;

    // 0x14255d84a: mov rdi, r8
    rdi = v7720;

    // 0x14255d851: mov r10, r9
    r10 = v8156;

    // 0x14255d858: mov rsi, r15
    rsi = v7731;

    // 0x14255d89e: or r13, rcx
    r13 = v8341;

    // 0x14255d8ab: mov rbx, r13
    rbx = v8368;

    // 0x14255d8b2: xor rbx, r11
    rbx = v8375;

    // 0x14255d8b9: mov rcx, rbx
    rcx = v8397;

    // 0x14255d8c0: mov r10, rbx
    r10 = v8397;

    // 0x14255d8d4: xor r13, r14
    r13 = v8426;

    // 0x14255d8db: mov rcx, r13
    rcx = v8435;

    // 0x14255d8e2: mov r12, r13
    r12 = v8435;

    // 0x14255d919: or rcx, qword ptr [rbp - 0x108]
    rcx = v3519;

    // 0x14255d94c: mov rdx, r9
    rdx = v8156;

    // 0x14255d94f: mov rax, r9
    rax = v8156;

    // 0x14255d956: mov r9, qword ptr [rbp - 0x58]
    r9 = v8123;

    // 0x14255d95a: mov rcx, r9
    rcx = v8640;

    // 0x14255d980: mov rax, rdx
    rax = v8629;

    // 0x14255d983: mov r12, rdx
    r12 = v8629;

    // 0x14255d98a: mov rdx, r9
    rdx = v8640;

    // 0x14255d98d: mov r13, r9
    r13 = v8640;

    // 0x14255d9c1: mov rax, r12
    rax = v8707;

    // 0x14255d9c8: mov rdx, r9
    rdx = v8640;

    // 0x14255d9e6: mov rdi, r15
    rdi = v7731;

    // 0x14255d9ed: mov rsi, r8
    rsi = v7720;

    // 0x14255d9f9: mov rax, r15
    rax = v7731;

    // 0x14255da00: mov r10, r12
    r10 = v8707;

    // 0x14255da07: mov rcx, r8
    rcx = v7720;

    // 0x14255da0e: mov r11, r9
    r11 = v8640;

    // 0x14255da72: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3943;

    // 0x14255da7d: or rdx, r10
    rdx = v9082;

    // 0x14255da80: mov r10, qword ptr [rbp - 0x2c0]
    r10 = v4058;

    // 0x14255da98: or rdx, r10
    rdx = v9098;

    // 0x14255daa2: mov rdi, r9
    rdi = v9129;

    // 0x14255daba: or rdx, rdi
    rdx = v9144;

    // 0x14255dafe: or rdx, rax
    rdx = v9260;

    // 0x14255db01: mov rax, rsi
    rax = v9237;

    // 0x14255db04: mov r9, rsi
    r9 = v9237;

    // 0x14255db1f: or rdx, rax
    rdx = v9298;

    // 0x14255db70: or rdx, rax
    rdx = v9431;

    // 0x14255db73: mov rax, r13
    rax = v8718;

    // 0x14255db7a: mov r10, r12
    r10 = v8707;

    // 0x14255db84: mov rcx, r12
    rcx = v8707;

    // 0x14255db90: mov rax, rsi
    rax = v9493;

    // 0x14255db93: mov r11, rsi
    r11 = v9493;

    // 0x14255dbae: or rdx, rax
    rdx = v9510;

    // 0x14255dbb1: mov r12, r8
    r12 = v7720;

    // 0x14255dbb8: mov rax, r15
    rax = v7731;

    // 0x14255dbc4: mov r9, r8
    r9 = v7720;

    // 0x14255dbcb: mov rdi, r13
    rdi = v8718;

    // 0x14255dbd2: mov rsi, r15
    rsi = v7731;

    // 0x14255dc12: or rdx, rcx
    rdx = v9666;

    // 0x14255dc1f: mov r11, rdx
    r11 = v9682;

    // 0x14255dc29: xor r11, r10
    r11 = v9689;

    // 0x14255dc30: mov rcx, r11
    rcx = v9711;

    // 0x14255dc37: mov rdi, r11
    rdi = v9711;

    // 0x14255dc4b: xor rdx, rbx
    rdx = v9740;

    // 0x14255dc52: mov rcx, rdx
    rcx = v9749;

    // 0x14255dc59: mov r14, rdx
    r14 = v9749;

    // 0x14255dcf9: mov r9, rax
    r9 = v10030;

    // 0x14255dd41: mov rax, qword ptr [rbp - 0xc8]
    rax = v6374;

    // 0x14255dd56: mov rax, qword ptr [rbp - 0x158]
    rax = v6503;

    // 0x14255dd6b: mov r10, r13
    r10 = v8718;

    // 0x14255dd74: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v8707;

    // 0x14255dd8a: mov r12, rsi
    r12 = v10250;

    // 0x14255de06: mov rax, qword ptr [rbp - 0x70]
    rax = v6567;

    // 0x14255de0e: or r14, rax
    r14 = v10464;

    // 0x14255de11: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6700;

    // 0x14255de29: or r14, rcx
    r14 = v10480;

    // 0x14255de3f: mov rdi, rax
    rdi = v10529;

    // 0x14255de5a: or r14, rdi
    r14 = v10544;

    // 0x14255de9e: or r14, rcx
    r14 = v10662;

    // 0x14255dea1: mov rax, qword ptr [rbp - 0xd0]
    rax = v6762;

    // 0x14255deb9: or r14, rax
    r14 = v10687;

    // 0x14255debc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6882;

    // 0x14255ded4: or r14, rcx
    r14 = v10712;

    // 0x14255ded7: mov r10, qword ptr [rbp - 0x58]
    r10 = v8123;

    // 0x14255defa: mov rdi, rax
    rdi = v10787;

    // 0x14255df15: or r14, rdi
    r14 = v10791;

    // 0x14255df1b: mov rdx, r10
    rdx = v10735;

    // 0x14255df24: mov r15, r13
    r15 = v10229;

    // 0x14255df68: or r14, rax
    r14 = v10918;

    // 0x14255df75: mov r10, r14
    r10 = v10945;

    // 0x14255df78: xor r10, r8
    r10 = v10952;

    // 0x14255df7f: mov rcx, r10
    rcx = v10963;

    // 0x14255df86: mov rdi, r10
    rdi = v10963;

    // 0x14255df9a: mov r12, r14
    r12 = v10945;

    // 0x14255df9d: xor r12, r11
    r12 = v10992;

    // 0x14255dfa4: mov rcx, r12
    rcx = v11003;

    // 0x14255dfab: mov r13, r12
    r13 = v11003;

    // 0x14255dfe9: mov r10, r14
    r10 = v10945;

    // 0x14255dfec: xor r10, r8
    r10 = v11091;

    // 0x14255dff3: mov rcx, r10
    rcx = v11102;

    // 0x14255dffa: mov r11, r10
    r11 = v11102;

    // 0x14255e031: xor r14, r8
    r14 = v11179;

    // 0x14255e038: mov rcx, r14
    rcx = v11188;

    // 0x14255e03f: mov r12, r14
    r12 = v11188;

    // 0x14255e113: mov rax, r8
    rax = v11346;

    // 0x14255e11a: or rbx, rax
    rbx = v11537;

    // 0x14255e12b: mov r10, rdx
    r10 = v10827;

    // 0x14255e16f: or rbx, rax
    rbx = v11663;

    // 0x14255e172: mov rax, qword ptr [rbp - 0xb8]
    rax = v6033;

    // 0x14255e18a: or rbx, rax
    rbx = v11688;

    // 0x14255e18d: mov rax, qword ptr [rbp - 0x160]
    rax = v6152;

    // 0x14255e1a5: or rbx, rax
    rbx = v11713;

    // 0x14255e1a8: mov rax, qword ptr [rbp - 0x138]
    rax = v6202;

    // 0x14255e1c0: or rbx, rax
    rbx = v11738;

    // 0x14255e1c3: mov rax, qword ptr [rbp - 0x150]
    rax = v6310;

    // 0x14255e1db: or rbx, rax
    rbx = v11763;

    // 0x14255e1f1: mov rcx, rdi
    rcx = v11814;

    // 0x14255e1f4: mov rdx, rdi
    rdx = v11814;

    // 0x14255e20f: or rbx, rcx
    rbx = v11831;

    // 0x14255e21a: mov rdi, r10
    rdi = v11579;

    // 0x14255e233: mov rcx, rdi
    rcx = v11878;

    // 0x14255e259: or rbx, rax
    rbx = v11960;

    // 0x14255e266: mov rsi, rbx
    rsi = v11976;

    // 0x14255e269: xor rsi, rax
    rsi = v11983;

    // 0x14255e270: mov rcx, rsi
    rcx = v11994;

    // 0x14255e277: mov r9, rsi
    r9 = v11994;

    // 0x14255e28b: mov r14, rbx
    r14 = v11976;

    // 0x14255e28e: xor r14, rdi
    r14 = v12023;

    // 0x14255e295: mov rcx, r14
    rcx = v12034;

    // 0x14255e29c: mov r15, r14
    r15 = v12034;

    // 0x14255e2d5: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v9682;

    // 0x14255e2dc: mov rdi, r11
    rdi = v12113;

    // 0x14255e2df: xor rdi, rax
    rdi = v12111;

    // 0x14255e2e6: mov rcx, rdi
    rcx = v12124;

    // 0x14255e2ed: mov r14, rdi
    r14 = v12124;

    // 0x14255e2f4: shr r14, cl
    r14 = v12139;

    // 0x14255e2fe: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v9796;

    // 0x14255e326: mov r13, qword ptr [rbp - 0x40]
    r13 = v8368;

    // 0x14255e32a: mov rdi, r13
    rdi = v12194;

    // 0x14255e32d: xor rdi, rax
    rdi = v12192;

    // 0x14255e334: mov rcx, rdi
    rcx = v12205;

    // 0x14255e33b: mov r14, rdi
    r14 = v12205;

    // 0x14255e34c: mov rsi, qword ptr [rbp - 0x200]
    rsi = v8482;

    // 0x14255e372: mov r14, rbx
    r14 = v11976;

    // 0x14255e375: xor r14, rdi
    r14 = v12273;

    // 0x14255e37c: mov rcx, r14
    rcx = v12284;

    // 0x14255e383: mov r12, r14
    r12 = v12284;

    // 0x14255e38a: shr r12, cl
    r12 = v12299;

    // 0x14255e3b5: xor rbx, rdi
    rbx = v12350;

    // 0x14255e3bc: mov rcx, rbx
    rcx = v12359;

    // 0x14255e3c3: mov r14, rbx
    r14 = v12359;

    // 0x14255e3f5: mov r14, r13
    r14 = v12194;

    // 0x14255e3f8: xor r14, rdi
    r14 = v12425;

    // 0x14255e3ff: mov rcx, r14
    rcx = v12436;

    // 0x14255e406: mov rbx, r14
    rbx = v12436;

    // 0x14255e437: xor r11, rbx
    r11 = v12502;

    // 0x14255e43e: mov rcx, r11
    rcx = v12511;

    // 0x14255e445: mov r14, r11
    r14 = v12511;

    // 0x14255e46b: or rdi, rax
    rdi = v12271;

    // 0x14255e46e: or rdi, qword ptr [rbp - 0x208]
    rdi = v8518;

    // 0x14255e475: or rdi, qword ptr [rbp - 0x1d8]
    rdi = v12584;

    // 0x14255e47c: mov rax, qword ptr [rbp - 0x170]
    rax = v11252;

    // 0x14255e483: or rax, qword ptr [rbp - 0x1d0]
    rax = v11166;

    // 0x14255e48a: or rax, rdi
    rax = v12591;

    // 0x14255e48d: or r15, r10
    r15 = v12109;

    // 0x14255e490: or r15, r9
    r15 = v12423;

    // 0x14255e493: or r15, rax
    r15 = v12607;

    // 0x14255e496: or r8, qword ptr [rbp - 0x1f8]
    r8 = v9835;

    // 0x14255e49d: or r8, rdx
    r8 = v12575;

    // 0x14255e4a0: or r8, r15
    r8 = v12628;

    // 0x14255e4a3: mov rbx, r8
    rbx = v12649;

    // 0x14255e4a6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3057;

    // 0x14255e4aa: mov rax, qword ptr [rbp - 0x240]
    rax = v7596;

    // 0x14255e4c1: mov rax, qword ptr [rbp - 0x130]
    rax = v7626;

    // 0x14255e4c8: imul rax, r8
    rax = t64;

    // 0x14255e4cc: add r15, rax
    r15 = t65;

    // 0x14255e4d9: mov r10, qword ptr [rbp - 0x60]
    r10 = v2846;

    // 0x14255e4e0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3581;

    // 0x14255e507: imul rcx, r8
    rcx = t66;

    // 0x14255e50b: add rdi, rcx
    rdi = t67;

    // 0x14255e50e: mov rax, qword ptr [rbp - 0xa8]
    rax = v2895;

    // 0x14255e539: mov rdx, rcx
    rdx = v12767;

    // 0x14255e53c: mov r8, rcx
    r8 = v12767;

    // 0x14255e554: mov rsi, rdx
    rsi = v12821;

    // 0x14255e55e: mov rsi, r8
    rsi = v12784;

    // 0x14255e5ad: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2807;

    // 0x14255e5b4: mov r10, rsi
    r10 = v12935;

    // 0x14255e5b7: xor r10, rcx
    r10 = t68;

    // 0x14255e5ba: imul r10, rcx
    r10 = t69;

    // 0x14255e5be: mov rcx, r10
    rcx = v12946;

    // 0x14255e5c1: shr rcx, 0x3c
    rcx = t70;

    // 0x14255e5c5: mov r11, r10
    r11 = v12946;

    // 0x14255e5c8: shr r11, 0x20
    r11 = t71;

    // 0x14255e5cc: shr r11, cl
    r11 = t72;

    // 0x14255e5d9: mov r8, rsi
    r8 = v12935;

    // 0x14255e5dc: xor r8, rcx
    r8 = t73;

    // 0x14255e5df: imul r8, rcx
    r8 = t74;

    // 0x14255e5e3: mov rcx, r8
    rcx = v12986;

    // 0x14255e5e6: shr rcx, 0x3c
    rcx = t75;

    // 0x14255e5ea: mov r14, r8
    r14 = v12986;

    // 0x14255e5ed: shr r14, 0x20
    r14 = t76;

    // 0x14255e5f1: shr r14, cl
    r14 = t77;

    // 0x14255e5fe: mov r12, rsi
    r12 = v12935;

    // 0x14255e601: xor r12, rcx
    r12 = t78;

    // 0x14255e604: imul r12, rcx
    r12 = t79;

    // 0x14255e608: mov rcx, r12
    rcx = v13026;

    // 0x14255e60b: shr rcx, 0x3c
    rcx = t80;

    // 0x14255e60f: mov r13, r12
    r13 = v13026;

    // 0x14255e612: shr r13, 0x20
    r13 = t81;

    // 0x14255e616: shr r13, cl
    r13 = t82;

    // 0x14255e623: xor rsi, rax
    rsi = t83;

    // 0x14255e626: imul rsi, rax
    rsi = t84;

    // 0x14255e62a: mov rcx, rsi
    rcx = v13064;

    // 0x14255e62d: shr rcx, 0x3c
    rcx = t85;

    // 0x14255e631: mov rax, rsi
    rax = v13064;

    // 0x14255e634: shr rax, 0x20
    rax = t86;

    // 0x14255e638: shr rax, cl
    rax = t87;

    // 0x14255e63b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2820;

    // 0x14255e650: imul rcx, rbx
    rcx = t88;

    // 0x14255e654: mov rbx, rcx
    rbx = v13113;

    // 0x14255e65e: mov r15, qword ptr [r15 + rcx]
    r15 = v2916;

    // 0x14255e666: mov rdi, qword ptr [rdi + rcx]
    rdi = v2916;

    // 0x14255e67b: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v13158;

    // 0x14255e690: add rbx, rdx
    rbx = t89;

    // 0x14255e693: add rbx, -0x40
    rbx = t90;

    // 0x14255e6a1: mov r15, qword ptr [rbp - 0x60]
    r15 = v2846;

    // 0x14255e6bf: mov r9, rdx
    r9 = v13217;

    // 0x14255e6d6: xor r11, r10
    r11 = t91;

    // 0x14255e6e3: imul r11, rcx
    r11 = t92;

    // 0x14255e6e7: xor r14, r8
    r14 = t93;

    // 0x14255e6f4: imul r14, rcx
    r14 = t94;

    // 0x14255e6f8: xor r11, r14
    r11 = t95;

    // 0x14255e705: add r8, r11
    r8 = t96;

    // 0x14255e708: xor r13, r12
    r13 = t97;

    // 0x14255e715: imul r13, rcx
    r13 = t98;

    // 0x14255e719: xor r13, r14
    r13 = t99;

    // 0x14255e726: xor rcx, r13
    rcx = t100;

    // 0x14255e729: xor rax, rsi
    rax = t101;

    // 0x14255e736: imul rax, rdx
    rax = t102;

    // 0x14255e73a: xor rax, r14
    rax = t103;

    // 0x14255e747: xor rdx, rax
    rdx = t104;

    // 0x14255e74a: mov rax, qword ptr [rbp - 0xa8]
    rax = v2895;

    // 0x14255e774: add rdi, rax
    rdi = v13396;

    // 0x14255e780: or rdx, rcx
    rdx = t105;

    // 0x14255e783: sete sil
    rsi = t106;

    // 0x14255e791: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2807;

    // 0x14255e798: xor rdx, rax
    rdx = t107;

    // 0x14255e79b: imul rdx, rax
    rdx = t108;

    // 0x14255e79f: mov rcx, rdx
    rcx = v13461;

    // 0x14255e7a2: shr rcx, 0x3c
    rcx = t109;

    // 0x14255e7a6: mov r9, rdx
    r9 = v13461;

    // 0x14255e7a9: shr r9, 0x20
    r9 = t110;

    // 0x14255e7ad: shr r9, cl
    r9 = t111;

    // 0x14255e7b0: xor r9, rdx
    r9 = t112;

    // 0x14255e7b3: imul r9, rax
    r9 = t113;

    // 0x14255e7b7: xor r9, r14
    r9 = t114;

    // 0x14255e7c9: sete dil
    rdi = t115;

    // 0x14255e7d7: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2983;

    // 0x14255e7de: mov r9, rbx
    r9 = v13529;

    // 0x14255e7e1: xor r9, rdx
    r9 = v13527;

    // 0x14255e7e8: mov rcx, r9
    rcx = v13540;

    // 0x14255e7ef: mov rax, r9
    rax = v13540;

    // 0x14255e803: mov r11, rbx
    r11 = v13529;

    // 0x14255e806: mov r14, rbx
    r14 = v13529;

    // 0x14255e809: xor r11, r10
    r11 = v13569;

    // 0x14255e810: mov rcx, r11
    rcx = v13582;

    // 0x14255e817: mov rbx, r11
    rbx = v13582;

    // 0x14255e821: and edi, esi
    rdi = t116;

    // 0x14255e823: imul rdi, r8
    rdi = t117;

    // 0x14255e827: mov rsi, rdi
    rsi = v13619;

    // 0x14255e83f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v12920;

    // 0x14255e859: sub rcx, rsi
    rcx = t118;

    // 0x14255e85c: imul rcx, rdx
    rcx = v13682;

    // 0x14255e86a: mov r8, rbx
    r8 = v13654;

    // 0x14255e891: mov rdx, r14
    rdx = v13573;

    // 0x14255e894: xor rdx, rax
    rdx = v13742;

    // 0x14255e89b: mov rcx, rdx
    rcx = v13753;

    // 0x14255e8a2: mov rsi, rdx
    rsi = v13753;

    // 0x14255e8b6: mov r9, r8
    r9 = v13712;

    // 0x14255e8d2: mov r8, rcx
    r8 = v13830;

    // 0x14255e8e6: mov rdx, r14
    rdx = v13573;

    // 0x14255e8e9: xor rdx, rax
    rdx = v13845;

    // 0x14255e8f0: mov rcx, rdx
    rcx = v13856;

    // 0x14255e8f7: mov rsi, rdx
    rsi = v13856;

    // 0x14255e939: xor r14, rax
    r14 = v13951;

    // 0x14255e947: mov rcx, r14
    rcx = v13960;

    // 0x14255e95c: mov r8, qword ptr [rbp - 0x30]
    r8 = v9129;

    // 0x14255e96b: mov rax, qword ptr [rbp - 0xe8]
    rax = v9247;

    // 0x14255e980: mov rax, qword ptr [rbp - 0x1b0]
    rax = v9237;

    // 0x14255e98b: or r8, rax
    r8 = v14053;

    // 0x14255e98e: mov rax, qword ptr [rbp - 0xe0]
    rax = v9418;

    // 0x14255e9a6: or r8, rax
    r8 = v14069;

    // 0x14255e9a9: mov rax, qword ptr [rbp - 0x198]
    rax = v9493;

    // 0x14255e9c1: or r8, rax
    r8 = v14094;

    // 0x14255e9c4: mov rax, qword ptr [rbp - 0xd8]
    rax = v9653;

    // 0x14255e9dc: or r8, rax
    r8 = v14119;

    // 0x14255e9df: mov rax, qword ptr [rbp - 0x48]
    rax = v7752;

    // 0x14255e9f4: or r8, rax
    r8 = v14144;

    // 0x14255e9f7: mov rax, qword ptr [rbp - 0xf0]
    rax = v7885;

    // 0x14255ea0f: or r8, rax
    r8 = v14169;

    // 0x14255ea1f: add r8, qword ptr [rbp - 0xf8]
    r8 = v8196;

    // 0x14255ea33: add r8, qword ptr [rbp - 0x1c0]
    r8 = v8341;

    // 0x14255ea44: mov rdi, r8
    rdi = v14218;

    // 0x14255ea47: mov rdx, r8
    rdx = v14218;

    // 0x14255ea4a: xor rdi, rax
    rdi = v14226;

    // 0x14255ea58: mov rcx, rdi
    rcx = v14239;

    // 0x14255ea70: xor r8, rax
    r8 = v14277;

    // 0x14255ea7e: mov rcx, r8
    rcx = v14286;

    // 0x14255ea93: mov r8, qword ptr [rbp - 0x28]
    r8 = v11346;

    // 0x14255eaaa: mov rax, qword ptr [rbp - 0x128]
    rax = v11650;

    // 0x14255eab7: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v11814;

    // 0x14255ead4: mov rax, qword ptr [rbp - 0x68]
    rax = v11947;

    // 0x14255eb03: mov rax, qword ptr [rbp - 0x190]
    rax = v10030;

    // 0x14255eb0e: or r8, rax
    r8 = v14477;

    // 0x14255eb14: mov rax, qword ptr [rbp - 0x78]
    rax = v10132;

    // 0x14255eb1c: or r8, rax
    r8 = v14500;

    // 0x14255eb1f: mov rax, qword ptr [rbp - 0x188]
    rax = v10250;

    // 0x14255eb2d: or r8, rax
    r8 = v14516;

    // 0x14255eb33: mov rax, qword ptr [rbp - 0xc8]
    rax = v10424;

    // 0x14255eb3e: or r8, rax
    r8 = v14546;

    // 0x14255eb41: mov rax, qword ptr [rbp - 0x180]
    rax = v10529;

    // 0x14255eb4f: or r8, rax
    r8 = v14562;

    // 0x14255eb55: mov rax, qword ptr [rbp - 0x70]
    rax = v10649;

    // 0x14255eb5d: or r8, rax
    r8 = v14592;

    // 0x14255eb63: add r8, qword ptr [rbp - 0x178]
    r8 = v10791;

    // 0x14255eb6d: add r8, qword ptr [rbp - 0x2e8]
    r8 = v10918;

    // 0x14255eb7e: mov rsi, r8
    rsi = v14628;

    // 0x14255eb81: mov r14, r8
    r14 = v14628;

    // 0x14255eb84: xor rsi, rax
    rsi = v14636;

    // 0x14255eb92: mov rcx, rsi
    rcx = v14649;

    // 0x14255eb9d: shr rsi, cl
    rsi = v14673;

    // 0x14255ebb1: mov rsi, r8
    rsi = v14628;

    // 0x14255ebb4: xor rsi, rax
    rsi = v14698;

    // 0x14255ebc2: mov rcx, rsi
    rcx = v14709;

    // 0x14255ebe1: mov r9, qword ptr [rbp - 0x90]
    r9 = v5347;

    // 0x14255ebe8: xor r9, rcx
    r9 = v14758;

    // 0x14255ebf6: mov rcx, r9
    rcx = v14769;

    // 0x14255ec0e: mov rax, qword ptr [rbp - 0x80]
    rax = v6966;

    // 0x14255ec12: xor rax, rcx
    rax = v14807;

    // 0x14255ec1d: mov rcx, rax
    rcx = v14818;

    // 0x14255ec28: shr rax, cl
    rax = v14842;

    // 0x14255ec3c: mov r15, rdx
    r15 = v14230;

    // 0x14255ec3f: xor r15, rax
    r15 = v14867;

    // 0x14255ec4d: mov rcx, r15
    rcx = v14878;

    // 0x14255ec65: mov r11, rdx
    r11 = v14230;

    // 0x14255ec68: xor r11, rax
    r11 = v14916;

    // 0x14255ec76: mov rcx, r11
    rcx = v14927;

    // 0x14255ec8e: mov rsi, r8
    rsi = v14628;

    // 0x14255ec91: xor rsi, rax
    rsi = v14965;

    // 0x14255ec9f: mov rcx, rsi
    rcx = v14976;

    // 0x14255ecb7: mov r13, r8
    r13 = v14628;

    // 0x14255ecba: xor r13, rax
    r13 = v15014;

    // 0x14255ecc1: mov rcx, r13
    rcx = v15025;

    // 0x14255ecc8: mov r12, r13
    r12 = v15025;

    // 0x14255ecdc: xor r14, rax
    r14 = v15054;

    // 0x14255ece7: mov rcx, r14
    rcx = v15063;

    // 0x14255ecfd: mov rax, qword ptr [rbp - 0xa8]
    rax = v2895;

    // 0x14255ed18: xor rdx, rcx
    rdx = v15136;

    // 0x14255ed1f: mov rcx, rdx
    rcx = v15145;

    // 0x14255ed2a: mov r10, rdx
    r10 = v15145;

    // 0x14255ed34: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13991;

    // 0x14255ed57: mov rdx, rcx
    rdx = v15200;

    // 0x14255ed61: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v2792;

    // 0x14255ed68: mov rax, qword ptr [rbp - 0x20]
    rax = v13619;

    // 0x14255ed6c: add rcx, rax
    rcx = t119;

    // 0x14255ed76: add rax, qword ptr [rbp - 0xa0]
    rax = t120;

    // 0x14255ed81: sub rdx, rax
    rdx = t121;

    // 0x14255ed8e: add rax, rdx
    rax = t122;

    // 0x14255edaa: mov rax, rdi
    rax = v15300;

    // 0x14255edad: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v14317;

    // 0x14255edc9: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v14680;

    // 0x14255ede5: mov rdx, rcx
    rdx = v15332;

    // 0x14255ede8: mov rdi, qword ptr [rbp - 0x190]
    rdi = v14740;

    // 0x14255ee19: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v14849;

    // 0x14255ee56: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15101;

    // 0x14255ee64: mov r8, qword ptr [rbp - 0x48]
    r8 = v15272;

    // 0x14255ee70: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15243;

    // 0x14255ee74: add rdx, r8
    rdx = v15474;

    // 0x14255ee7e: sub rax, rdx
    rax = t123;

    // 0x14255ee8b: add rdx, rax
    rdx = t124;

    // 0x14255ee91: add rdx, rcx
    rdx = t125;

    // 0x14255ee94: mov rax, rdx
    rax = v15524;

    // 0x14255ef06: or r9, rcx
    r9 = v15556;

    // 0x14255ef4c: or rsi, rcx
    rsi = v15650;

    // 0x14255ef4f: or rsi, r9
    rsi = v15621;

    // 0x14255ef52: or rsi, rdx
    rsi = v15585;

    // 0x14255ef7f: or rcx, rsi
    rcx = v15700;

    // 0x14255ef90: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3304;

    // 0x14255ef94: mov r13, rdx
    r13 = v15758;

    // 0x14255ef97: xor r13, rcx
    r13 = t126;

    // 0x14255ef9a: imul r13, rcx
    r13 = t127;

    // 0x14255efa2: mov rcx, r13
    rcx = v15769;

    // 0x14255efa5: shr rcx, 0x3c
    rcx = t128;

    // 0x14255efa9: shr r13, 0x20
    r13 = t129;

    // 0x14255efad: shr r13, cl
    r13 = t130;

    // 0x14255efb0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2846;

    // 0x14255efbc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13121;

    // 0x14255efd1: mov r10, rdx
    r10 = v15758;

    // 0x14255efd4: xor r10, rcx
    r10 = t131;

    // 0x14255efd7: imul r10, rcx
    r10 = t132;

    // 0x14255efdb: mov rcx, r10
    rcx = v15857;

    // 0x14255efde: shr rcx, 0x3c
    rcx = t133;

    // 0x14255efe2: mov r8, r10
    r8 = v15857;

    // 0x14255efe5: shr r8, 0x20
    r8 = t134;

    // 0x14255efe9: shr r8, cl
    r8 = t135;

    // 0x14255efec: mov rcx, rdx
    rcx = v15758;

    // 0x14255f000: xor rcx, rdx
    rcx = t136;

    // 0x14255f003: imul rcx, rdx
    rcx = t137;

    // 0x14255f007: mov r11, rcx
    r11 = v15908;

    // 0x14255f00e: shr rcx, 0x3c
    rcx = t138;

    // 0x14255f012: shr r11, 0x20
    r11 = t139;

    // 0x14255f016: shr r11, cl
    r11 = t140;

    // 0x14255f019: mov rcx, qword ptr [rbp - 0x288]
    rcx = v7150;

    // 0x14255f026: mov rdx, qword ptr [rbp - 0x230]
    rdx = v7458;

    // 0x14255f02f: mov rcx, qword ptr [rbp - 0x278]
    rcx = v7341;

    // 0x14255f049: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v15399;

    // 0x14255f050: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15476;

    // 0x14255f054: sub rbx, rdx
    rbx = t141;

    // 0x14255f057: sub rbx, rax
    rbx = v15992;

    // 0x14255f064: add r14, rbx
    r14 = t142;

    // 0x14255f067: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2895;

    // 0x14255f06e: mov rdi, r15
    rdi = v15754;

    // 0x14255f07c: lea rbx, [rdx + rax]
    rbx = v15990;

    // 0x14255f080: mov rcx, rax
    rcx = v15736;

    // 0x14255f083: add rbx, r14
    rbx = v16044;

    // 0x14255f090: sub r15, rbx
    r15 = t143;

    // 0x14255f093: xor r13, qword ptr [rbp - 0x30]
    r13 = t144;

    // 0x14255f0a1: imul r13, rax
    r13 = t145;

    // 0x14255f0a5: xor r13, qword ptr [rbp - 0x238]
    r13 = t146;

    // 0x14255f0b3: mov rax, r13
    rax = v16079;

    // 0x14255f0b6: sub rax, rdx
    rax = t147;

    // 0x14255f0bc: mov r13, r12
    r13 = v16018;

    // 0x14255f0c3: mov r12, r9
    r12 = v16107;

    // 0x14255f0cd: sub rax, rcx
    rax = v16099;

    // 0x14255f0d0: sub rax, r14
    rax = v16133;

    // 0x14255f0d3: sub rax, r15
    rax = v16141;

    // 0x14255f0e0: add rdx, rax
    rdx = t148;

    // 0x14255f0e3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v13690;

    // 0x14255f0ea: add rbx, qword ptr [rbp - 0xf8]
    rbx = t149;

    // 0x14255f0f1: add rbx, qword ptr [rbp - 0x48]
    rbx = v16169;

    // 0x14255f0f5: add rbx, rcx
    rbx = v16177;

    // 0x14255f0f8: add rbx, r14
    rbx = v16185;

    // 0x14255f0fb: add rbx, r15
    rbx = v16193;

    // 0x14255f0fe: mov rax, qword ptr [rbp - 0x108]
    rax = v3519;

    // 0x14255f10c: mov r14, rax
    r14 = v16211;

    // 0x14255f119: add rbx, rax
    rbx = t150;

    // 0x14255f123: add rbx, rax
    rbx = t151;

    // 0x14255f126: add rbx, rdx
    rbx = v16236;

    // 0x14255f133: mov rax, qword ptr [rbp - 0x168]
    rax = v2865;

    // 0x14255f13a: or rax, rsi
    rax = v16270;

    // 0x14255f13d: mov r9, qword ptr [rbp - 0x90]
    r9 = v15758;

    // 0x14255f144: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15828;

    // 0x14255f148: sub r9, rcx
    r9 = t152;

    // 0x14255f14b: or rdi, r12
    rdi = v16120;

    // 0x14255f14e: or rax, r14
    rax = v16272;

    // 0x14255f158: or rax, rdi
    rax = v16298;

    // 0x14255f15b: mov r15, rdi
    r15 = v16291;

    // 0x14255f162: imul r9, rax
    r9 = v16283;

    // 0x14255f166: mov rdx, rax
    rdx = v16316;

    // 0x14255f170: add r9, rcx
    r9 = t153;

    // 0x14255f188: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2807;

    // 0x14255f18f: sub rsi, rax
    rsi = t154;

    // 0x14255f19c: add rcx, rsi
    rcx = t155;

    // 0x14255f1ac: imul rcx, rdx
    rcx = v16393;

    // 0x14255f1b0: add rsi, rcx
    rsi = t156;

    // 0x14255f1b7: mov rax, qword ptr [rbp - 0x58]
    rax = v15439;

    // 0x14255f1bb: or rax, qword ptr [rbp - 0x110]
    rax = v13662;

    // 0x14255f1c9: mov r9, qword ptr [rbp - 0x88]
    r9 = v2820;

    // 0x14255f1d0: imul rax, r9
    rax = v16454;

    // 0x14255f211: add rax, rdi
    rax = v16472;

    // 0x14255f214: sub rcx, rdi
    rcx = v16462;

    // 0x14255f228: xor r8, r10
    r8 = t157;

    // 0x14255f235: imul r8, rsi
    r8 = t158;

    // 0x14255f239: xor r11, qword ptr [rbp - 0x50]
    r11 = t159;

    // 0x14255f247: imul r11, rsi
    r11 = t160;

    // 0x14255f24b: xor r11, r8
    r11 = t161;

    // 0x14255f258: xor rsi, r11
    rsi = t162;

    // 0x14255f265: add r8, rsi
    r8 = t163;

    // 0x14255f26f: add rax, rdi
    rax = v16500;

    // 0x14255f272: mov r10, r9
    r10 = v16454;

    // 0x14255f279: mov rsi, r8
    rsi = v16574;

    // 0x14255f286: and rsi, r11
    rsi = t164;

    // 0x14255f289: add r9, r8
    r9 = t165;

    // 0x14255f28c: and r9, r11
    r9 = t166;

    // 0x14255f293: shr r8, 0x24
    r8 = t167;

    // 0x14255f29a: adc r8d, r10d
    r8 = t168;

    // 0x14255f29d: shl r8, 0x24
    r8 = t169;

    // 0x14255f2a1: or r8, r9
    r8 = t170;

    // 0x14255f2ae: imul rsi, r8
    rsi = t171;

    // 0x14255f2b2: add rsi, rdx
    rsi = t172;

    // 0x14255f2b5: add rsi, rcx
    rsi = t173;

    // 0x14255f2b8: sub rsi, rdi
    rsi = v16693;

    // 0x14255f2bf: add rsi, rax
    rsi = v16594;

    // 0x14255f2c9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13121;

    // 0x14255f2cd: mov rax, rdx
    rax = v16732;

    // 0x14255f2e1: mov r8, rdx
    r8 = v16732;

    // 0x14255f2f1: mov rax, r8
    rax = v16756;

    // 0x14255f300: mov rax, qword ptr [rbp - 0x128]
    rax = v11650;

    // 0x14255f31b: mov rax, r8
    rax = v16843;

    // 0x14255f31e: xor rax, rdi
    rax = v16845;

    // 0x14255f325: mov rcx, rax
    rcx = v16856;

    // 0x14255f32c: mov r9, rax
    r9 = v16856;

    // 0x14255f340: mov rbx, r8
    rbx = v16843;

    // 0x14255f343: xor rbx, r11
    rbx = v16885;

    // 0x14255f34a: mov rcx, rbx
    rcx = v16896;

    // 0x14255f351: mov r10, rbx
    r10 = v16896;

    // 0x14255f365: mov r15, r8
    r15 = v16843;

    // 0x14255f368: xor r15, r14
    r15 = v16925;

    // 0x14255f36f: mov rcx, r15
    rcx = v16936;

    // 0x14255f376: mov r12, r15
    r12 = v16936;

    // 0x14255f38a: xor r8, r13
    r8 = v16965;

    // 0x14255f391: mov rcx, r8
    rcx = v16974;

    // 0x14255f398: mov rsi, r8
    rsi = v16974;

    // 0x14255f3b1: mov rcx, qword ptr [rbp - 0x248]
    rcx = v2970;

    // 0x14255f3b8: sub rcx, rdx
    rcx = t174;

    // 0x14255f3bb: imul rcx, qword ptr [rbp - 0x168]
    rcx = v17030;

    // 0x14255f3c3: add rcx, rdx
    rcx = t175;

    // 0x14255f402: or rcx, rax
    rcx = v17092;

    // 0x14255f41c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2983;

    // 0x14255f43e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v16436;

    // 0x14255f445: imul rsi, rdx
    rsi = v17172;

    // 0x14255f44d: or rax, rcx
    rax = v17126;

    // 0x14255f457: mov rax, qword ptr [rbp - 0xc8]
    rax = v10424;

    // 0x14255f471: mov rdi, rdx
    rdi = v17236;

    // 0x14255f474: xor rdi, rsi
    rdi = v17238;

    // 0x14255f47b: mov rcx, rdi
    rcx = v17249;

    // 0x14255f482: mov rax, rdi
    rax = v17249;

    // 0x14255f496: mov r9, rdx
    r9 = v17236;

    // 0x14255f499: xor r9, r8
    r9 = v17278;

    // 0x14255f4a0: mov rcx, r9
    rcx = v17289;

    // 0x14255f4a7: mov r10, r9
    r10 = v17289;

    // 0x14255f4bb: mov rbx, rdx
    rbx = v17236;

    // 0x14255f4be: xor rbx, r11
    rbx = v17318;

    // 0x14255f4c5: mov rcx, rbx
    rcx = v17329;

    // 0x14255f4cc: mov r14, rbx
    r14 = v17329;

    // 0x14255f4e0: xor rdx, r15
    rdx = v17358;

    // 0x14255f4e7: mov rcx, rdx
    rcx = v17367;

    // 0x14255f4ee: mov r12, rdx
    r12 = v17367;

    // 0x14255f52d: or rsi, rcx
    rsi = v17427;

    // 0x14255f54a: or rax, rsi
    rax = v17461;

    // 0x14255f558: mov rax, qword ptr [rbp - 0x2f0]
    rax = v10905;

    // 0x14255f575: mov rsi, rdx
    rsi = v17539;

    // 0x14255f578: xor rsi, rax
    rsi = v17541;

    // 0x14255f57f: mov rcx, rsi
    rcx = v17552;

    // 0x14255f586: mov rdi, rsi
    rdi = v17552;

    // 0x14255f59a: mov r10, rdx
    r10 = v17539;

    // 0x14255f59d: xor r10, r9
    r10 = v17581;

    // 0x14255f5a4: mov rcx, r10
    rcx = v17592;

    // 0x14255f5ab: mov r8, r10
    r8 = v17592;

    // 0x14255f5bf: mov rbx, rdx
    rbx = v17539;

    // 0x14255f5c2: xor rbx, r11
    rbx = v17621;

    // 0x14255f5c9: mov rcx, rbx
    rcx = v17632;

    // 0x14255f5d0: mov r14, rbx
    r14 = v17632;

    // 0x14255f5e4: xor rdx, r15
    rdx = v17661;

    // 0x14255f5eb: mov rcx, rdx
    rcx = v17670;

    // 0x14255f5f2: mov r12, rdx
    r12 = v17670;

    // 0x14255f631: or rcx, rax
    rcx = v17730;

    // 0x14255f65c: or rax, rcx
    rax = v17764;

    // 0x14255f662: mov rsi, rdx
    rsi = v17822;

    // 0x14255f66c: mov rax, qword ptr [rbp - 0x68]
    rax = v11947;

    // 0x14255f687: mov r9, r8
    r9 = v17854;

    // 0x14255f68a: xor r9, rax
    r9 = v17856;

    // 0x14255f691: mov rcx, r9
    rcx = v17867;

    // 0x14255f698: mov r10, r9
    r10 = v17867;

    // 0x14255f6ac: mov rbx, r8
    rbx = v17854;

    // 0x14255f6af: xor rbx, rcx
    rbx = v17896;

    // 0x14255f6b6: mov rcx, rbx
    rcx = v17907;

    // 0x14255f6bd: mov r11, rbx
    r11 = v17907;

    // 0x14255f6d1: mov r15, r8
    r15 = v17854;

    // 0x14255f6d4: xor r15, r14
    r15 = v17936;

    // 0x14255f6db: mov rcx, r15
    rcx = v17947;

    // 0x14255f6e2: mov rdx, r15
    rdx = v17947;

    // 0x14255f6f6: xor r8, r12
    r8 = v17976;

    // 0x14255f6fd: mov rcx, r8
    rcx = v17985;

    // 0x14255f704: mov r13, r8
    r13 = v17985;

    // 0x14255f75a: or rcx, rax
    rcx = v18063;

    // 0x14255f776: or rax, rcx
    rax = v18097;

    // 0x14255f79e: mov rsi, r10
    rsi = v18175;

    // 0x14255f7a1: xor rsi, r9
    rsi = v18177;

    // 0x14255f7a8: mov rcx, rsi
    rcx = v18188;

    // 0x14255f7af: mov rax, rsi
    rax = v18188;

    // 0x14255f7c3: mov rbx, r10
    rbx = v18175;

    // 0x14255f7c6: xor rbx, r11
    rbx = v18217;

    // 0x14255f7cd: mov rcx, rbx
    rcx = v18228;

    // 0x14255f7d4: mov r14, rbx
    r14 = v18228;

    // 0x14255f7e8: mov r12, r10
    r12 = v18175;

    // 0x14255f7eb: xor r12, r15
    r12 = v18257;

    // 0x14255f7f2: mov rcx, r12
    rcx = v18268;

    // 0x14255f7f9: mov rdx, r12
    rdx = v18268;

    // 0x14255f80d: xor r10, r13
    r10 = v18297;

    // 0x14255f814: mov rcx, r10
    rcx = v18306;

    // 0x14255f81b: mov r8, r10
    r8 = v18306;

    // 0x14255f865: or rsi, rcx
    rsi = v18376;

    // 0x14255f882: or rax, rsi
    rax = v18410;

    // 0x14255f890: mov rax, qword ptr [rbp - 0xd8]
    rax = v9653;

    // 0x14255f8ab: mov rax, r8
    rax = v18488;

    // 0x14255f8ae: xor rax, rcx
    rax = v18490;

    // 0x14255f8b5: mov rcx, rax
    rcx = v18501;

    // 0x14255f8bc: mov r9, rax
    r9 = v18501;

    // 0x14255f8d0: mov r14, r8
    r14 = v18488;

    // 0x14255f8d3: xor r14, rcx
    r14 = v18530;

    // 0x14255f8da: mov rcx, r14
    rcx = v18541;

    // 0x14255f8e1: mov r10, r14
    r10 = v18541;

    // 0x14255f8f5: mov r12, r8
    r12 = v18488;

    // 0x14255f8f8: xor r12, r15
    r12 = v18570;

    // 0x14255f8ff: mov rcx, r12
    rcx = v18581;

    // 0x14255f906: mov r13, r12
    r13 = v18581;

    // 0x14255f91a: xor r8, rdx
    r8 = v18610;

    // 0x14255f921: mov rcx, r8
    rcx = v18619;

    // 0x14255f928: mov rsi, r8
    rsi = v18619;

    // 0x14255f984: or rcx, rax
    rcx = v18699;

    // 0x14255f9a0: or rax, rcx
    rax = v18733;

    // 0x14255f9c9: mov r8, rdi
    r8 = v18811;

    // 0x14255f9cc: xor r8, rax
    r8 = v18813;

    // 0x14255f9d3: mov rcx, r8
    rcx = v18824;

    // 0x14255f9da: mov r9, r8
    r9 = v18824;

    // 0x14255f9ee: mov r14, rdi
    r14 = v18811;

    // 0x14255f9f1: xor r14, r11
    r14 = v18853;

    // 0x14255f9f8: mov rcx, r14
    rcx = v18864;

    // 0x14255f9ff: mov r10, r14
    r10 = v18864;

    // 0x14255fa13: mov r12, rdi
    r12 = v18811;

    // 0x14255fa16: xor r12, r15
    r12 = v18893;

    // 0x14255fa1d: mov rcx, r12
    rcx = v18904;

    // 0x14255fa24: mov r13, r12
    r13 = v18904;

    // 0x14255fa41: xor rdi, rdx
    rdi = v18949;

    // 0x14255fa48: mov rcx, rdi
    rcx = v18958;

    // 0x14255fa4f: mov rbx, rdi
    rbx = v18958;

    // 0x14255fa8e: or rcx, rax
    rcx = v19018;

    // 0x14255faaa: or rax, rcx
    rax = v19052;

    // 0x14255fab4: mov rax, qword ptr [rbp - 0x308]
    rax = v8328;

    // 0x14255fad1: mov r8, rdi
    r8 = v19130;

    // 0x14255fad4: xor r8, rax
    r8 = v19132;

    // 0x14255fadb: mov rcx, r8
    rcx = v19143;

    // 0x14255fae2: mov r9, r8
    r9 = v19143;

    // 0x14255fae9: shr r9, cl
    r9 = v19158;

    // 0x14255faf6: mov rbx, rdi
    rbx = v19130;

    // 0x14255faf9: xor rbx, r11
    rbx = v19172;

    // 0x14255fb00: mov rcx, rbx
    rcx = v19183;

    // 0x14255fb07: mov r10, rbx
    r10 = v19183;

    // 0x14255fb1b: mov rdx, rdi
    rdx = v19130;

    // 0x14255fb1e: xor rdx, r14
    rdx = v19212;

    // 0x14255fb25: mov rcx, rdx
    rcx = v19223;

    // 0x14255fb2c: mov r15, rdx
    r15 = v19223;

    // 0x14255fb40: xor rdi, r12
    rdi = v19252;

    // 0x14255fb47: mov rcx, rdi
    rcx = v19261;

    // 0x14255fb4e: mov r13, rdi
    r13 = v19261;

    // 0x14255fb8d: or rcx, rax
    rcx = v19321;

    // 0x14255fba7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v19100;

    // 0x14255fbae: or rax, rcx
    rax = v19355;

    // 0x14255fbca: mov rax, qword ptr [rbp - 0xe0]
    rax = v9418;

    // 0x14255fbe4: mov r8, rsi
    r8 = v19460;

    // 0x14255fbe7: xor r8, rdi
    r8 = v19462;

    // 0x14255fbee: mov rcx, r8
    rcx = v19473;

    // 0x14255fbf5: mov rax, r8
    rax = v19473;

    // 0x14255fc09: mov r10, rsi
    r10 = v19460;

    // 0x14255fc0c: xor r10, r9
    r10 = v19502;

    // 0x14255fc13: mov rcx, r10
    rcx = v19513;

    // 0x14255fc1a: mov r11, r10
    r11 = v19513;

    // 0x14255fc2e: mov rdx, rsi
    rdx = v19460;

    // 0x14255fc31: xor rdx, r14
    rdx = v19542;

    // 0x14255fc38: mov rcx, rdx
    rcx = v19553;

    // 0x14255fc3f: mov r15, rdx
    r15 = v19553;

    // 0x14255fc53: xor rsi, r12
    rsi = v19582;

    // 0x14255fc5a: mov rcx, rsi
    rcx = v19591;

    // 0x14255fc61: mov r13, rsi
    r13 = v19591;

    // 0x14255fca0: or rdx, rcx
    rdx = v19651;

    // 0x14255fcbc: or rax, rdx
    rax = v19685;

    // 0x14255fcc2: mov rax, rcx
    rax = v19733;

    // 0x14255fcd3: mov r13, qword ptr [rbp - 0xd0]
    r13 = v11392;

    // 0x14255fcda: mov rsi, r13
    rsi = v19750;

    // 0x14255fcdd: xor rsi, rcx
    rsi = v19748;

    // 0x14255fce4: mov rcx, rsi
    rcx = v19761;

    // 0x14255fceb: mov rdi, rsi
    rdi = v19761;

    // 0x14255fcff: mov r9, r13
    r9 = v19750;

    // 0x14255fd02: xor r9, r8
    r9 = v19790;

    // 0x14255fd09: mov rcx, r9
    rcx = v19801;

    // 0x14255fd10: mov r10, r9
    r10 = v19801;

    // 0x14255fd24: mov r14, r13
    r14 = v19750;

    // 0x14255fd27: xor r14, r11
    r14 = v19830;

    // 0x14255fd2e: mov rcx, r14
    rcx = v19841;

    // 0x14255fd35: mov r15, r14
    r15 = v19841;

    // 0x14255fd49: xor r13, rdx
    r13 = v19870;

    // 0x14255fd50: mov rcx, r13
    rcx = v19879;

    // 0x14255fd57: mov r12, r13
    r12 = v19879;

    // 0x14255fdb0: or rcx, rax
    rcx = v19966;

    // 0x14255fdcc: or rax, rcx
    rax = v20000;

    // 0x14255fddb: mov rax, qword ptr [rbp - 0x78]
    rax = v10132;

    // 0x14255fdf2: mov rsi, rdi
    rsi = v20076;

    // 0x14255fdf5: xor rsi, rax
    rsi = v20078;

    // 0x14255fdfc: mov rcx, rsi
    rcx = v20089;

    // 0x14255fe03: mov r8, rsi
    r8 = v20089;

    // 0x14255fe17: mov r11, rdi
    r11 = v20076;

    // 0x14255fe1a: xor r11, r10
    r11 = v20118;

    // 0x14255fe21: mov rcx, r11
    rcx = v20129;

    // 0x14255fe28: mov r9, r11
    r9 = v20129;

    // 0x14255fe3c: mov rdx, rdi
    rdx = v20076;

    // 0x14255fe3f: xor rdx, rbx
    rdx = v20158;

    // 0x14255fe46: mov rcx, rdx
    rcx = v20169;

    // 0x14255fe4d: mov r14, rdx
    r14 = v20169;

    // 0x14255fe61: xor rdi, r15
    rdi = v20198;

    // 0x14255fe68: mov rcx, rdi
    rcx = v20207;

    // 0x14255fe6f: mov r12, rdi
    r12 = v20207;

    // 0x14255feae: or rcx, rax
    rcx = v20267;

    // 0x14255fed0: or rax, rcx
    rax = v20301;

    // 0x14255feda: mov rax, qword ptr [rbp - 0x70]
    rax = v10649;

    // 0x14255fef1: mov rdx, rax
    rdx = v20384;

    // 0x14255fef4: xor rdx, r10
    rdx = v20386;

    // 0x14255fefb: mov rcx, rdx
    rcx = v20397;

    // 0x14255ff02: mov r9, rdx
    r9 = v20397;

    // 0x14255ff16: mov r11, rax
    r11 = v20384;

    // 0x14255ff19: xor r11, rcx
    r11 = v20426;

    // 0x14255ff20: mov rcx, r11
    rcx = v20437;

    // 0x14255ff27: mov r14, r11
    r14 = v20437;

    // 0x14255ff3b: mov r8, rax
    r8 = v20384;

    // 0x14255ff3e: xor r8, r15
    r8 = v20466;

    // 0x14255ff45: mov rcx, r8
    rcx = v20477;

    // 0x14255ff4c: mov r12, r8
    r12 = v20477;

    // 0x14255ff53: shr r12, cl
    r12 = v20492;

    // 0x14255ff60: xor rax, r13
    rax = v20506;

    // 0x14255ff67: mov rcx, rax
    rcx = v20515;

    // 0x14255ff6e: mov rsi, rax
    rsi = v20515;

    // 0x14255ffbc: or rdx, rcx
    rdx = v20591;

    // 0x14255ffd9: or rax, rdx
    rax = v20625;

    // 0x14255ffe4: mov rax, qword ptr [rbp - 0xf0]
    rax = v7885;

    // 0x142560002: mov r10, r9
    r10 = v20699;

    // 0x142560005: xor r10, rsi
    r10 = v20701;

    // 0x14256000c: mov rcx, r10
    rcx = v20712;

    // 0x142560013: mov rax, r10
    rax = v20712;

    // 0x142560027: mov rbx, r9
    rbx = v20699;

    // 0x14256002a: xor rbx, r11
    rbx = v20741;

    // 0x142560031: mov rcx, rbx
    rcx = v20752;

    // 0x142560038: mov r14, rbx
    r14 = v20752;

    // 0x14256004c: mov r12, r9
    r12 = v20699;

    // 0x14256004f: xor r12, r15
    r12 = v20781;

    // 0x142560056: mov rcx, r12
    rcx = v20792;

    // 0x14256005d: mov rdx, r12
    rdx = v20792;

    // 0x142560071: xor r9, rcx
    r9 = v20821;

    // 0x142560078: mov rcx, r9
    rcx = v20830;

    // 0x14256007f: mov r13, r9
    r13 = v20830;

    // 0x1425600c5: or rsi, rcx
    rsi = v20904;

    // 0x1425600eb: or rax, rsi
    rax = v20938;

    // 0x1425600f1: mov rax, rcx
    rax = v20988;

    // 0x142560105: mov rdx, qword ptr [rbp - 0x218]
    rdx = v9967;

    // 0x14256010c: mov rsi, rdx
    rsi = v21005;

    // 0x14256010f: xor rsi, rcx
    rsi = v21003;

    // 0x142560116: mov rcx, rsi
    rcx = v21016;

    // 0x14256011d: mov rdi, rsi
    rdi = v21016;

    // 0x142560131: mov r9, rdx
    r9 = v21005;

    // 0x142560134: xor r9, rcx
    r9 = v21045;

    // 0x14256013b: mov rcx, r9
    rcx = v21056;

    // 0x142560142: mov r10, r9
    r10 = v21056;

    // 0x142560149: shr r10, cl
    r10 = v21071;

    // 0x142560156: mov r14, rdx
    r14 = v21005;

    // 0x142560159: xor r14, r11
    r14 = v21085;

    // 0x142560160: mov rcx, r14
    rcx = v21096;

    // 0x142560167: mov r15, r14
    r15 = v21096;

    // 0x14256017b: xor rdx, r12
    rdx = v21125;

    // 0x142560182: mov rcx, rdx
    rcx = v21134;

    // 0x142560189: mov r13, rdx
    r13 = v21134;

    // 0x1425601e4: or rcx, rax
    rcx = v21214;

    // 0x142560201: or rax, rcx
    rax = v21248;

    // 0x14256020f: mov rax, qword ptr [rbp - 0xe8]
    rax = v9247;

    // 0x14256022a: mov r11, r9
    r11 = v21326;

    // 0x14256022d: xor r11, r13
    r11 = v21328;

    // 0x142560234: mov rcx, r11
    rcx = v21339;

    // 0x14256023b: mov rax, r11
    rax = v21339;

    // 0x14256024f: mov rdx, r9
    rdx = v21326;

    // 0x142560252: xor rdx, rcx
    rdx = v21368;

    // 0x142560259: mov rcx, rdx
    rcx = v21379;

    // 0x142560260: mov r10, rdx
    r10 = v21379;

    // 0x142560274: mov rsi, r9
    rsi = v21326;

    // 0x142560277: xor rsi, r15
    rsi = v21408;

    // 0x14256027e: mov rcx, rsi
    rcx = v21419;

    // 0x142560285: mov r8, rsi
    r8 = v21419;

    // 0x142560299: xor r9, r14
    r9 = v21448;

    // 0x1425602a0: mov rcx, r9
    rcx = v21457;

    // 0x1425602a7: mov rdi, r9
    rdi = v21457;

    // 0x1425602f7: or rdx, rcx
    rdx = v21533;

    // 0x142560313: or rax, rdx
    rax = v21567;

    // 0x142560327: mov rdi, qword ptr [rbp - 0x310]
    rdi = v8685;

    // 0x14256032e: mov rdx, rdi
    rdx = v21630;

    // 0x142560331: xor rdx, rax
    rdx = v21628;

    // 0x142560338: mov rcx, rdx
    rcx = v21641;

    // 0x14256033f: mov rsi, rdx
    rsi = v21641;

    // 0x142560353: mov rax, rdi
    rax = v21630;

    // 0x142560356: xor rax, rcx
    rax = v21670;

    // 0x14256035d: mov rcx, rax
    rcx = v21681;

    // 0x142560364: mov rbx, rax
    rbx = v21681;

    // 0x142560378: mov r14, rdi
    r14 = v21630;

    // 0x14256037b: xor r14, r9
    r14 = v21710;

    // 0x142560382: mov rcx, r14
    rcx = v21721;

    // 0x142560389: mov r15, r14
    r15 = v21721;

    // 0x14256039d: xor rdi, r11
    rdi = v21750;

    // 0x1425603a4: mov rcx, rdi
    rcx = v21759;

    // 0x1425603ab: mov r13, rdi
    r13 = v21759;

    // 0x1425603b5: mov rcx, qword ptr [rbp - 0x200]
    rcx = v12896;

    // 0x1425603bc: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v13166;

    // 0x1425603c6: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v13375;

    // 0x1425603cd: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v13415;

    // 0x1425603d8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v21615;

    // 0x14256042b: or rdx, rax
    rdx = v21866;

    // 0x142560448: or rax, rdx
    rax = v21900;

    // 0x142560464: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17193;

    // 0x142560468: mov rdx, qword ptr [rbp - 0x138]
    rdx = v13217;

    // 0x142560482: mov rdx, qword ptr [rbp - 0x98]
    rdx = v17172;

    // 0x142560498: sub rdx, rax
    rdx = v22014;

    // 0x14256049b: add rcx, rax
    rcx = v22030;

    // 0x14256049e: mov rax, qword ptr [rbp - 0x20]
    rax = v16291;

    // 0x1425604a2: or rax, qword ptr [rbp - 0x108]
    rax = v16222;

    // 0x1425604b1: add rcx, rdx
    rcx = v22070;

    // 0x1425604c2: mov rax, qword ptr [rbp - 0x2a8]
    rax = v3009;

    // 0x1425604d7: mov r8, rax
    r8 = v22095;

    // 0x1425604dd: mov rsi, rax
    rsi = v22105;

    // 0x1425604e0: add rdx, rcx
    rdx = v22097;

    // 0x1425604e3: mov r13, qword ptr [rbp - 0x2b0]
    r13 = v2996;

    // 0x1425604ee: add r9, rdx
    r9 = v22112;

    // 0x1425604fd: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v13830;

    // 0x142560515: mov rbx, r11
    rbx = v22159;

    // 0x142560526: mov rcx, r11
    rcx = v22168;

    // 0x142560537: mov rax, r11
    rax = v22168;

    // 0x14256053d: add rdx, rcx
    rdx = v22176;

    // 0x142560544: mov rcx, rbx
    rcx = v22197;

    // 0x14256054b: add rcx, rdx
    rcx = v22189;

    // 0x14256054e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2846;

    // 0x142560552: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2895;

    // 0x14256055b: add rax, rsi
    rax = v22110;

    // 0x142560568: mov r12, rcx
    r12 = v22245;

    // 0x142560575: mov rax, r8
    rax = v22103;

    // 0x142560589: mov r9, rax
    r9 = v22265;

    // 0x14256058c: add rdx, rcx
    rdx = v22259;

    // 0x142560593: add rsi, rdx
    rsi = v22272;

    // 0x142560596: mov r13, rsi
    r13 = v22284;

    // 0x1425605b1: mov rax, r11
    rax = v22168;

    // 0x1425605be: add rdx, rcx
    rdx = v22296;

    // 0x1425605c5: add rbx, rdx
    rbx = v22320;

    // 0x1425605cf: add r9, rax
    r9 = v22304;

    // 0x1425605dd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v17509;

    // 0x1425605f5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v17822;

    // 0x142560608: mov rcx, qword ptr [rbp - 0x68]
    rcx = v18145;

    // 0x142560611: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v18458;

    // 0x142560621: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v18781;

    // 0x142560638: and rax, r8
    rax = v22489;

    // 0x14256063e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v19100;

    // 0x142560652: and rax, rsi
    rax = v22522;

    // 0x142560658: mov rcx, qword ptr [rbp - 0x210]
    rcx = v19407;

    // 0x14256066f: and rax, rdx
    rax = v22555;

    // 0x142560675: mov r11, qword ptr [rbp - 0x50]
    r11 = v19733;

    // 0x1425606af: mov rcx, qword ptr [rbp - 0x228]
    rcx = v20988;

    // 0x1425606bf: mov rcx, qword ptr [rbp - 0x218]
    rcx = v21296;

    // 0x1425606cc: and r11, r8
    r11 = v22489;

    // 0x1425606cf: mov rbx, r8
    rbx = v22489;

    // 0x1425606d5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v21615;

    // 0x1425606df: and r11, rsi
    r11 = v22522;

    // 0x1425606ec: and r11, rdx
    r11 = v22555;

    // 0x1425606f2: mov r8, rax
    r8 = v22564;

    // 0x1425606f5: add r8, r9
    r8 = v22793;

    // 0x1425606f8: mov rcx, r11
    rcx = v22786;

    // 0x1425606fb: adc rcx, r13
    rcx = v22803;

    // 0x142560706: mov r15, qword ptr [rbp - 0x98]
    r15 = v22226;

    // 0x14256070d: add r15, r8
    r15 = v22817;

    // 0x142560713: mov rsi, rax
    rsi = v22564;

    // 0x142560724: movabs rdi, 0x9266819b265b47f3
    rdi = 0x9266819b265b47f3;

    // 0x14256073d: mov rsi, r8
    rsi = v22817;

    // 0x142560747: sbb rdx, rcx
    rdx = v22874;

    // 0x142560751: sub r9, r8
    r9 = v22351;

    // 0x14256075b: sbb r13, rcx
    r13 = v22359;

    // 0x142560762: mov rcx, rax
    rcx = v22849;

    // 0x142560765: add rcx, r9
    rcx = v22959;

    // 0x142560768: adc r11, r13
    r11 = v22866;

    // 0x14256076b: mov rax, qword ptr [rbp - 0x80]
    rax = v16022;

    // 0x14256077f: add r15, rcx
    r15 = v22994;

    // 0x142560789: adc r12, r11
    r12 = 0x0;

    // 0x142560790: mov rax, qword ptr [rbp - 0x270]
    rax = v7253;

    // 0x14256079a: mov rcx, qword ptr [rbp - 0x278]
    rcx = v7341;

    // 0x1425607a6: mov rsi, qword ptr [rbp - 0x288]
    rsi = v7150;

    // 0x1425607b4: or sil, cl
    rsi = 0x0;

    // 0x1425607b7: mov rax, qword ptr [rbp - 0x290]
    rax = v4717;

    // 0x1425607d1: mov r9, rax
    r9 = v23105;

    // 0x1425607d4: xor r9, r8
    r9 = v23107;

    // 0x1425607db: mov rcx, r9
    rcx = v23118;

    // 0x1425607e2: mov rdx, r9
    rdx = v23118;

    // 0x1425607f9: mov r11, rax
    r11 = v23105;

    // 0x1425607fc: xor r11, r10
    r11 = v23154;

    // 0x142560803: mov rcx, r11
    rcx = v23165;

    // 0x14256080a: mov r9, r11
    r9 = v23165;

    // 0x14256082c: mov r10, rax
    r10 = v23105;

    // 0x14256082f: xor r10, r8
    r10 = v23216;

    // 0x142560836: mov rcx, r10
    rcx = v23227;

    // 0x14256083d: mov r11, r10
    r11 = v23227;

    // 0x14256086b: or r9, rcx
    r9 = v23258;

    // 0x142560878: xor rax, r8
    rax = v23299;

    // 0x14256087f: mov rcx, rax
    rcx = v23308;

    // 0x142560886: mov r10, rax
    r10 = v23308;

    // 0x1425608ab: and r8d, dword ptr [rbp - 0xa8]
    r8 = 0x0;

    // 0x1425608b2: or rax, r9
    rax = v23292;

    // 0x1425608b5: sete al
    rax = 0x1;

    // 0x1425608b8: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v4969;

    // 0x1425608c5: movzx edx, cl
    rdx = 0x0;

    // 0x1425608d2: mov r11, rdx
    r11 = v23399;

    // 0x1425608d5: xor r11, r10
    r11 = v23401;

    // 0x1425608dc: mov rcx, r11
    rcx = v23412;

    // 0x1425608e3: mov r9, r11
    r9 = v23412;

    // 0x1425608f0: movabs r14, 0xcab3a992ab75ab4f
    r14 = 0xcab3a992ab75ab4f;

    // 0x1425608fa: mov r15, rdx
    r15 = v23399;

    // 0x1425608fd: xor r15, r14
    r15 = v23448;

    // 0x142560900: imul r15, r14
    r15 = 0x9db61d0d92d8a261;

    // 0x142560904: mov rcx, r15
    rcx = v23459;

    // 0x142560907: shr rcx, 0x3c
    rcx = 0x9;

    // 0x14256090b: mov r11, r15
    r11 = v23459;

    // 0x142560915: imul r9, r10
    r9 = 0xafbd598c7a08053d;

    // 0x142560920: xor r11, r9
    r11 = 0xb8ef4bc71e4f9b7c;

    // 0x142560923: movabs r10, 0x149392346c54cbad
    r10 = 0x149392346c54cbad;

    // 0x14049e5e6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x14049e5eb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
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
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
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
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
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

    // 0x14049e5f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14179bb21: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x29;
    *(uint8_t*)0x7fff001fee46 = 0x9e;
    *(uint8_t*)0x7fff001fee45 = 0xbb;
    *(uint8_t*)0x7fff001fee44 = 0xf5;
    *(uint8_t*)0x7fff001fee43 = 0x45;
    *(uint8_t*)0x7fff001fee42 = 0xbb;
    *(uint8_t*)0x7fff001fee41 = 0x39;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14179bb32: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9c;
    *(uint8_t*)0x7fff001fefde = 0x5b;
    *(uint8_t*)0x7fff001fefdd = 0x71;
    *(uint8_t*)0x7fff001fefdc = 0xf1;
    *(uint8_t*)0x7fff001fefdb = 0xd0;
    *(uint8_t*)0x7fff001fefda = 0xcf;
    *(uint8_t*)0x7fff001fefd9 = 0x82;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14255c8d6: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14255c8e5: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x29;
    *(uint8_t*)0x7fff001feb6e = 0x9e;
    *(uint8_t*)0x7fff001feb6d = 0xbb;
    *(uint8_t*)0x7fff001feb6c = 0xf5;
    *(uint8_t*)0x7fff001feb6b = 0x45;
    *(uint8_t*)0x7fff001feb6a = 0xbb;
    *(uint8_t*)0x7fff001feb69 = 0x39;
    *(uint64_t*)0x7fff001feb68 = v2792;

    // 0x14255c8f6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t260;
    *(uint8_t*)0x7fff001fed36 = t261;
    *(uint8_t*)0x7fff001fed35 = t262;
    *(uint8_t*)0x7fff001fed34 = t263;
    *(uint8_t*)0x7fff001fed33 = t264;
    *(uint8_t*)0x7fff001fed32 = t265;
    *(uint8_t*)0x7fff001fed31 = t266;
    *(uint64_t*)0x7fff001fed30 = v2807;

    // 0x14255c905: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2820;

    // 0x14255c914: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x1;
    *(uint8_t*)0x7fff001febe3 = 0x40;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x3d;
    *(uint64_t*)0x7fff001febe0 = v2833;

    // 0x14255c92f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd90e7f2e66b997fd;

    // 0x14255c935: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v2865;

    // 0x14255c949: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd90e7f2e66b997fe;

    // 0x14255c981: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x9c;
    *(uint8_t*)0x7fff001fedd6 = 0x5b;
    *(uint8_t*)0x7fff001fedd5 = 0x71;
    *(uint8_t*)0x7fff001fedd4 = 0xf1;
    *(uint8_t*)0x7fff001fedd3 = 0xd0;
    *(uint8_t*)0x7fff001fedd2 = 0xcf;
    *(uint8_t*)0x7fff001fedd1 = 0x82;
    *(uint64_t*)0x7fff001fedd0 = v2846;

    // 0x14255c9a4: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = t267;
    *(uint8_t*)0x7fff001febee = t268;
    *(uint8_t*)0x7fff001febed = t269;
    *(uint8_t*)0x7fff001febec = t270;
    *(uint8_t*)0x7fff001febeb = t271;
    *(uint8_t*)0x7fff001febea = t272;
    *(uint8_t*)0x7fff001febe9 = t273;
    *(uint64_t*)0x7fff001febe8 = v2970;

    // 0x14255c9b3: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v2983;

    // 0x14255c9c2: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v2996;

    // 0x14255c9d1: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v3009;

    // 0x14255c9e0: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = t274;
    *(uint8_t*)0x7fff001feafe = t275;
    *(uint8_t*)0x7fff001feafd = t276;
    *(uint8_t*)0x7fff001feafc = t277;
    *(uint8_t*)0x7fff001feafb = t278;
    *(uint8_t*)0x7fff001feafa = t279;
    *(uint8_t*)0x7fff001feaf9 = t280;
    *(uint64_t*)0x7fff001feaf8 = v3022;

    // 0x14255c9e7: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fead0 = v2948;

    // 0x14255c9fe: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3057;

    // 0x14255ca16: mov qword ptr [rdx + r9], rax
    *(uint64_t*)0x7fff001fead0 = v2916;

    // 0x14255ca3e: cmp rsi, r13
    *(bytes<0>*)<sym> = t281;

    // 0x14255ca41: mov edx, eax
    *(bytes<0>*)<sym> = t282;

    // 0x14255ca43: adc edx, 0
    *(bytes<0>*)<sym> = t283;

    // 0x14255caf3: mov qword ptr [rbp - 0x238], rbx
    *(uint8_t*)0x7fff001febff = t284;
    *(uint8_t*)0x7fff001febfe = t285;
    *(uint8_t*)0x7fff001febfd = t286;
    *(uint8_t*)0x7fff001febfc = t287;
    *(uint8_t*)0x7fff001febfb = t288;
    *(uint8_t*)0x7fff001febfa = t289;
    *(uint8_t*)0x7fff001febf9 = t290;
    *(uint64_t*)0x7fff001febf8 = v3289;

    // 0x14255cb1d: mov ebx, edi
    *(bytes<0>*)<sym> = t291;

    // 0x14255cb1f: mov dword ptr [rbp - 0x264], edi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = t292;
    *(uint32_t*)0x7fff001febcc = t291;

    // 0x14255cb32: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t293;
    *(uint8_t*)0x7fff001fede6 = t294;
    *(uint8_t*)0x7fff001fede5 = t295;
    *(uint8_t*)0x7fff001fede4 = t296;
    *(uint8_t*)0x7fff001fede3 = t297;
    *(uint8_t*)0x7fff001fede2 = t298;
    *(uint8_t*)0x7fff001fede1 = t299;
    *(uint64_t*)0x7fff001fede0 = v3304;

    // 0x14255cb62: cmp r9, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x14255cb6d: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = t301;
    *(uint32_t*)0x7fff001febd0 = t302;

    // 0x14255cb75: and edi, ecx
    *(bytes<0>*)<sym> = t303;

    // 0x14255cb7b: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t304;
    *(uint8_t*)0x7fff001fed2e = t305;
    *(uint8_t*)0x7fff001fed2d = t306;
    *(uint8_t*)0x7fff001fed2c = t307;
    *(uint8_t*)0x7fff001fed2b = t308;
    *(uint8_t*)0x7fff001fed2a = t309;
    *(uint8_t*)0x7fff001fed29 = t310;
    *(uint64_t*)0x7fff001fed28 = v3519;

    // 0x14255cb85: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2895;

    // 0x14255cbb8: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3581;

    // 0x14255cbfc: cmp rcx, r13
    *(bytes<0>*)<sym> = t311;

    // 0x14255cbff: adc eax, 0
    *(bytes<0>*)<sym> = t312;

    // 0x14255cc1c: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t313;
    *(uint8_t*)0x7fff001fedee = t314;
    *(uint8_t*)0x7fff001feded = t315;
    *(uint8_t*)0x7fff001fedec = t316;
    *(uint8_t*)0x7fff001fedeb = t317;
    *(uint8_t*)0x7fff001fedea = t318;
    *(uint8_t*)0x7fff001fede9 = t319;
    *(uint64_t*)0x7fff001fede8 = v3700;

    // 0x14255cc23: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t320;
    *(uint8_t*)0x7fff001fedde = t321;
    *(uint8_t*)0x7fff001feddd = t322;
    *(uint8_t*)0x7fff001feddc = t323;
    *(uint8_t*)0x7fff001feddb = t324;
    *(uint8_t*)0x7fff001fedda = t325;
    *(uint8_t*)0x7fff001fedd9 = t326;
    *(uint64_t*)0x7fff001fedd8 = v3719;

    // 0x14255cc27: mov qword ptr [rbp - 0x330], r12
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x7f;
    *(uint8_t*)0x7fff001feb04 = 0xff;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x1f;
    *(uint8_t*)0x7fff001feb01 = 0xee;
    *(uint64_t*)0x7fff001feb00 = v2673;

    // 0x14255cc4d: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14255cc66: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cc6c: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cc76: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14255cc9e: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3943;

    // 0x14255ccac: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3967;

    // 0x14255ccc9: mov byte ptr [rbp - 0x16], bl
    *(uint8_t*)0x7fff001fee1a = 0x0;

    // 0x14255cccc: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255ccd0: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255ccda: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v4058;

    // 0x14255cd2f: mov dword ptr [rbp - 0xf8], edi
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14255cd35: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cd3b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cd46: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x14255cd7e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4309;

    // 0x14255cd97: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4351;

    // 0x14255cda8: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v4378;

    // 0x14255cdc2: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4422;

    // 0x14255cdd4: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v4451;

    // 0x14255cde0: mov byte ptr [rbp - 0x13], dl
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x14255cde3: cmp dl, bl
    *(bytes<0>*)<sym> = 0xed;

    // 0x14255cdeb: cmp cl, 1
    *(bytes<0>*)<sym> = 0xc;

    // 0x14255cdf9: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x14255ce19: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4568;

    // 0x14255ce54: mov byte ptr [rbp - 0xd], cl
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x14255ce57: cmp cl, al
    *(bytes<0>*)<sym> = 0xf4;

    // 0x14255ce5d: cmp bl, 1
    *(bytes<0>*)<sym> = 0x13;

    // 0x14255ce6b: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v4717;

    // 0x14255cea1: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4781;

    // 0x14255cec2: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x14255ced1: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14255cee4: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x14255cf01: mov byte ptr [rbp - 0xe], dil
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x14255cf05: cmp dil, dl
    *(bytes<0>*)<sym> = 0xf4;

    // 0x14255cf0a: cmp r15b, 1
    *(bytes<0>*)<sym> = 0x13;

    // 0x14255cf15: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v4969;

    // 0x14255cf4a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5033;

    // 0x14255cf83: cmp al, r15b
    *(bytes<0>*)<sym> = 0xeb;

    // 0x14255cf89: cmp dil, 1
    *(bytes<0>*)<sym> = 0xa;

    // 0x14255cf95: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v5162;

    // 0x14255cfbf: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5208;

    // 0x14255cfe3: mov byte ptr [rbp - 0x12], cl
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x14255cfe6: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cfec: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cffd: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v5318;

    // 0x14255d025: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5347;

    // 0x14255d087: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d08e: mov byte ptr [rbp - 9], r15b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x14255d0a6: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14255d0c3: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d0ca: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d0d4: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5608;

    // 0x14255d102: mov dword ptr [rbp - 0x110], edi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14255d10e: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v5711;

    // 0x14255d127: mov byte ptr [rbp - 0xb], dil
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x14255d12b: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xe3;

    // 0x14255d130: cmp sil, 1
    *(bytes<0>*)<sym> = 0x2;

    // 0x14255d13b: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x14255d164: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14255d18f: mov byte ptr [rbp - 0xc], dil
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x14255d193: cmp dil, bl
    *(bytes<0>*)<sym> = 0xea;

    // 0x14255d199: cmp al, 1
    *(bytes<0>*)<sym> = 0x9;

    // 0x14255d1a4: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14255d1ce: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v6033;

    // 0x14255d1f3: mov byte ptr [rbp - 0x15], cl
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x14255d1f6: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d1fe: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d20d: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6152;

    // 0x14255d237: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v6202;

    // 0x14255d255: mov byte ptr [rbp - 0x11], cl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x14255d258: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d25e: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d271: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6310;

    // 0x14255d2a7: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v6374;

    // 0x14255d2d6: mov byte ptr [rbp - 0x14], cl
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x14255d2d9: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d2df: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d2ec: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6503;

    // 0x14255d322: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6567;

    // 0x14255d356: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x14255d359: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d35f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d36a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6700;

    // 0x14255d39b: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6762;

    // 0x14255d3c7: mov byte ptr [rbp - 0xf], cl
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x14255d3ca: cmp cl, al
    *(bytes<0>*)<sym> = 0xf3;

    // 0x14255d3d0: cmp al, 1
    *(bytes<0>*)<sym> = 0xc;

    // 0x14255d3dd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6882;

    // 0x14255d466: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d481: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v6966;

    // 0x14255d4aa: mov qword ptr [rbp - 0x220], r10
    *(uint64_t*)0x7fff001fec10 = v7011;

    // 0x14255d4bd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d4c3: mov qword ptr [rbp - 0x288], rbx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v7150;

    // 0x14255d500: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = 0x75;
    *(uint8_t*)0x7fff001feb36 = 0xa;
    *(uint8_t*)0x7fff001feb35 = 0x62;
    *(uint8_t*)0x7fff001feb34 = 0xe2;
    *(uint8_t*)0x7fff001feb33 = 0xa;
    *(uint8_t*)0x7fff001feb32 = 0xaa;
    *(uint8_t*)0x7fff001feb31 = 0x4b;
    *(uint64_t*)0x7fff001feb30 = v5474;

    // 0x14255d516: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d51f: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v7253;

    // 0x14255d55e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d567: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v7341;

    // 0x14255d5a9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d5af: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v7431;

    // 0x14255d5c4: mov qword ptr [rbp - 0x230], rax
    *(uint64_t*)0x7fff001fec00 = v7458;

    // 0x14255d658: mov qword ptr [rbp - 0x240], rcx
    *(uint64_t*)0x7fff001febf0 = v7596;

    // 0x14255d672: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x4d;
    *(uint8_t*)0x7fff001fed06 = 0xe;
    *(uint8_t*)0x7fff001fed05 = 0xda;
    *(uint8_t*)0x7fff001fed04 = 0x40;
    *(uint64_t*)0x7fff001fed00 = v7626;

    // 0x14255d693: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v7671;

    // 0x14255d6df: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7752;

    // 0x14255d711: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d716: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d721: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v7885;

    // 0x14255d7f7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8123;

    // 0x14255d828: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v8196;

    // 0x14255d863: mov qword ptr [rbp - 0x210], r11
    *(uint64_t*)0x7fff001fec20 = v8268;

    // 0x14255d86a: cmp r11b, cl
    *(bytes<0>*)<sym> = 0xf3;

    // 0x14255d870: cmp cl, 1
    *(bytes<0>*)<sym> = 0xc;

    // 0x14255d87f: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v8328;

    // 0x14255d88a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec70 = v8341;

    // 0x14255d8ae: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v8368;

    // 0x14255d8fa: mov qword ptr [rbp - 0x200], r12
    *(uint64_t*)0x7fff001fec30 = v8482;

    // 0x14255d90e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d920: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t327;
    *(uint8_t*)0x7fff001fec2e = t328;
    *(uint8_t*)0x7fff001fec2d = t329;
    *(uint8_t*)0x7fff001fec2c = t330;
    *(uint8_t*)0x7fff001fec2b = t308;
    *(uint8_t*)0x7fff001fec2a = t309;
    *(uint8_t*)0x7fff001fec29 = t310;
    *(uint64_t*)0x7fff001fec28 = v8518;

    // 0x14255d935: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d93b: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d976: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v8685;

    // 0x14255d998: mov dword ptr [rbp - 0x1e8], edi
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x14255d99e: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d9a3: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d9ad: mov dword ptr [rbp - 0x254], eax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x14255da18: mov dword ptr [rbp - 0x25c], ebx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x14255da1e: cmp bl, dl
    *(bytes<0>*)<sym> = 0xf3;

    // 0x14255da24: cmp dl, 1
    *(bytes<0>*)<sym> = 0xc;

    // 0x14255da32: mov dword ptr [rbp - 0x258], edx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x14255da5a: mov dword ptr [rbp - 0x1b8], r14d
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14255daa5: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v9129;

    // 0x14255daca: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14255dacd: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dad2: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255dae6: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v9247;

    // 0x14255db07: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec80 = v9237;

    // 0x14255db41: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14255db44: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255db4a: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255db58: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9418;

    // 0x14255db7d: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0xf3;
    *(uint8_t*)0x7fff001fec6e = 0x13;
    *(uint8_t*)0x7fff001fec6d = 0x15;
    *(uint8_t*)0x7fff001fec6c = 0xc0;
    *(uint8_t*)0x7fff001fec6b = 0x96;
    *(uint8_t*)0x7fff001fec6a = 0xbd;
    *(uint8_t*)0x7fff001fec69 = 0x6c;
    *(uint64_t*)0x7fff001fec68 = v8707;

    // 0x14255db96: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v9493;

    // 0x14255dbe3: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14255dbe6: cmp bl, cl
    *(bytes<0>*)<sym> = 0xf5;

    // 0x14255dbec: cmp cl, 1
    *(bytes<0>*)<sym> = 0xa;

    // 0x14255dbfa: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v9653;

    // 0x14255dc22: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001fec40 = v9682;

    // 0x14255dc71: mov qword ptr [rbp - 0x1e0], r14
    *(uint64_t*)0x7fff001fec50 = v9796;

    // 0x14255dc88: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dc8f: mov qword ptr [rbp - 0x1f8], r10
    *(uint64_t*)0x7fff001fec38 = v9835;

    // 0x14255dc9f: mov qword ptr [rbp - 0x1a0], r12
    *(uint64_t*)0x7fff001fec90 = v9857;

    // 0x14255dcb0: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dcb6: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255dcbf: mov qword ptr [rbp - 0x1a8], r9
    *(uint64_t*)0x7fff001fec88 = v9932;

    // 0x14255dcd1: mov qword ptr [rbp - 0x218], rdi
    *(uint64_t*)0x7fff001fec18 = v9967;

    // 0x14255dcfc: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v10030;

    // 0x14255dd1c: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14255dd1f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dd23: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255dd2f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10132;

    // 0x14255dd8d: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v10250;

    // 0x14255ddc8: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14255ddd7: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14255ddda: cmp al, dil
    *(bytes<0>*)<sym> = 0xf4;

    // 0x14255dde1: cmp cl, 1
    *(bytes<0>*)<sym> = 0x13;

    // 0x14255ddef: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v10424;

    // 0x14255de42: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v10529;

    // 0x14255de70: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14255de74: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255de7b: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255de89: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10649;

    // 0x14255df01: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v10791;

    // 0x14255df2d: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v10847;

    // 0x14255df34: cmp al, r8b
    *(bytes<0>*)<sym> = 0xe3;

    // 0x14255df3b: cmp cl, 1
    *(bytes<0>*)<sym> = 0x2;

    // 0x14255df49: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v10905;

    // 0x14255df54: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v10918;

    // 0x14255dfd2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dfd8: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v11078;

    // 0x14255e01a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e020: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v11166;

    // 0x14255e05f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e065: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v11252;

    // 0x14255e07e: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e085: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255e095: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v11346;

    // 0x14255e0b6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11392;

    // 0x14255e13e: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14255e142: cmp r9b, al
    *(bytes<0>*)<sym> = 0xf4;

    // 0x14255e149: cmp cl, 1
    *(bytes<0>*)<sym> = 0x13;

    // 0x14255e157: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v11650;

    // 0x14255e1f7: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v11814;

    // 0x14255e230: cmp cl, sil
    *(bytes<0>*)<sym> = 0xea;

    // 0x14255e239: cmp al, 1
    *(bytes<0>*)<sym> = 0x9;

    // 0x14255e244: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11947;

    // 0x14255e2c4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e315: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e362: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e3a4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e3e4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e426: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e465: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e53f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xaf;
    *(uint8_t*)0x7fff001fecc6 = 0xd5;
    *(uint8_t*)0x7fff001fecc5 = 0x36;
    *(uint8_t*)0x7fff001fecc4 = 0x61;
    *(uint8_t*)0x7fff001fecc3 = 0x25;
    *(uint8_t*)0x7fff001fecc2 = 0x3f;
    *(uint8_t*)0x7fff001fecc1 = 0x30;
    *(uint64_t*)0x7fff001fecc0 = v12767;

    // 0x14255e54c: cmp eax, 0x40
    *(bytes<0>*)<sym> = 0x53f3000;

    // 0x14255e565: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ea9b309;

    // 0x14255e596: cmp r10, rax
    *(bytes<0>*)<sym> = 0x23441ce2abbeee28;

    // 0x14255e59c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v12920;

    // 0x14255e662: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v13121;

    // 0x14255e66a: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0xf3;
    *(uint8_t*)0x7fff001febf6 = 0x13;
    *(uint8_t*)0x7fff001febf5 = 0x15;
    *(uint8_t*)0x7fff001febf4 = 0xc0;
    *(uint8_t*)0x7fff001febf3 = 0x96;
    *(uint8_t*)0x7fff001febf2 = 0xbd;
    *(uint8_t*)0x7fff001febf1 = 0x6c;
    *(uint64_t*)0x7fff001febf0 = v13134;

    // 0x14255e671: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0xaf;
    *(uint8_t*)0x7fff001fec36 = 0xd5;
    *(uint8_t*)0x7fff001fec35 = 0x36;
    *(uint8_t*)0x7fff001fec34 = 0x61;
    *(uint8_t*)0x7fff001fec33 = 0x25;
    *(uint8_t*)0x7fff001fec32 = 0x3f;
    *(uint8_t*)0x7fff001fec31 = 0x30;
    *(uint64_t*)0x7fff001fec30 = v12896;

    // 0x14255e683: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x50;
    *(uint8_t*)0x7fff001fec3e = 0x2b;
    *(uint8_t*)0x7fff001fec3d = 0x49;
    *(uint8_t*)0x7fff001fec3c = 0x9d;
    *(uint8_t*)0x7fff001fec3b = 0xda;
    *(uint8_t*)0x7fff001fec3a = 0xe0;
    *(uint8_t*)0x7fff001fec39 = 0xba;
    *(uint64_t*)0x7fff001fec38 = v13166;

    // 0x14255e6c2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xb9;
    *(uint8_t*)0x7fff001fecfe = 0x22;
    *(uint8_t*)0x7fff001fecfd = 0xe7;
    *(uint8_t*)0x7fff001fecfc = 0x1e;
    *(uint8_t*)0x7fff001fecfb = 0x33;
    *(uint8_t*)0x7fff001fecfa = 0xef;
    *(uint8_t*)0x7fff001fecf9 = 0x26;
    *(uint64_t*)0x7fff001fecf8 = v13217;

    // 0x14255e755: mov qword ptr [rbp - 0x1f0], rbx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13375;

    // 0x14255e76d: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x3a;
    *(uint8_t*)0x7fff001fec2e = 0x65;
    *(uint8_t*)0x7fff001fec2d = 0xce;
    *(uint8_t*)0x7fff001fec2c = 0x9a;
    *(uint8_t*)0x7fff001fec2b = 0xc1;
    *(uint8_t*)0x7fff001fec2a = 0xcd;
    *(uint8_t*)0x7fff001fec29 = 0x53;
    *(uint64_t*)0x7fff001fec28 = v13396;

    // 0x14255e777: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = 0x3a;
    *(uint8_t*)0x7fff001fec56 = 0x65;
    *(uint8_t*)0x7fff001fec55 = 0xce;
    *(uint8_t*)0x7fff001fec54 = 0x9a;
    *(uint8_t*)0x7fff001fec53 = 0xc1;
    *(uint8_t*)0x7fff001fec52 = 0xcd;
    *(uint8_t*)0x7fff001fec51 = 0x53;
    *(uint64_t*)0x7fff001fec50 = v13415;

    // 0x14255e7c6: cmp r9, rax
    *(bytes<0>*)<sym> = t331;

    // 0x14255e821: and edi, esi
    *(bytes<0>*)<sym> = t332;

    // 0x14255e82a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t333;
    *(uint8_t*)0x7fff001fee16 = t334;
    *(uint8_t*)0x7fff001fee15 = t335;
    *(uint8_t*)0x7fff001fee14 = t336;
    *(uint8_t*)0x7fff001fee13 = t337;
    *(uint8_t*)0x7fff001fee12 = t338;
    *(uint8_t*)0x7fff001fee11 = t339;
    *(uint64_t*)0x7fff001fee10 = v13619;

    // 0x14255e848: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13662;

    // 0x14255e860: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t340;
    *(uint8_t*)0x7fff001fed96 = t341;
    *(uint8_t*)0x7fff001fed95 = t342;
    *(uint8_t*)0x7fff001fed94 = t343;
    *(uint8_t*)0x7fff001fed93 = t344;
    *(uint8_t*)0x7fff001fed92 = t345;
    *(uint8_t*)0x7fff001fed91 = t346;
    *(uint64_t*)0x7fff001fed90 = v13690;

    // 0x14255e879: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc578e9e17ed751b;

    // 0x14255e881: mov dword ptr [rbp - 0x1d8], edx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x14255e8b9: mov qword ptr [rbp - 0x2d8], r8
    *(uint8_t*)0x7fff001feb5f = 0xb9;
    *(uint8_t*)0x7fff001feb5e = 0xaa;
    *(uint8_t*)0x7fff001feb5d = 0x89;
    *(uint8_t*)0x7fff001feb5c = 0x15;
    *(uint8_t*)0x7fff001feb5b = 0x55;
    *(uint8_t*)0x7fff001feb5a = 0xe2;
    *(uint8_t*)0x7fff001feb59 = 0x39;
    *(uint64_t*)0x7fff001feb58 = v13712;

    // 0x14255e8cc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4a9f88ab02c5af3b;

    // 0x14255e8d5: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13830;

    // 0x14255e923: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x766e2d2fc849cae7;

    // 0x14255e929: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14255e940: mov qword ptr [rbp - 0x2d0], r14
    *(uint8_t*)0x7fff001feb67 = 0x49;
    *(uint8_t*)0x7fff001feb66 = 0xb0;
    *(uint8_t*)0x7fff001feb65 = 0x3a;
    *(uint8_t*)0x7fff001feb64 = 0xac;
    *(uint8_t*)0x7fff001feb63 = 0xa8;
    *(uint8_t*)0x7fff001feb62 = 0xa5;
    *(uint8_t*)0x7fff001feb61 = 0x7a;
    *(uint64_t*)0x7fff001feb60 = v13960;

    // 0x14255e955: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v13991;

    // 0x14255ea51: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0xdb;
    *(uint8_t*)0x7fff001fec76 = 0xba;
    *(uint8_t*)0x7fff001fec75 = 0xd3;
    *(uint8_t*)0x7fff001fec74 = 0x43;
    *(uint8_t*)0x7fff001fec73 = 0xce;
    *(uint8_t*)0x7fff001fec72 = 0xaf;
    *(uint8_t*)0x7fff001fec71 = 0xc1;
    *(uint64_t*)0x7fff001fec70 = v14239;

    // 0x14255ea77: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x2c;
    *(uint8_t*)0x7fff001fec7e = 0xf1;
    *(uint8_t*)0x7fff001fec7d = 0xe3;
    *(uint8_t*)0x7fff001fec7c = 0xbf;
    *(uint8_t*)0x7fff001fec7b = 0x1f;
    *(uint8_t*)0x7fff001fec7a = 0x10;
    *(uint8_t*)0x7fff001fec79 = 0x1f;
    *(uint64_t*)0x7fff001fec78 = v14286;

    // 0x14255ea8c: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0xb;
    *(uint8_t*)0x7fff001fec82 = 0x3c;
    *(uint8_t*)0x7fff001fec81 = 0x78;
    *(uint64_t*)0x7fff001fec80 = v14317;

    // 0x14255eb8b: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0xf;
    *(uint8_t*)0x7fff001fec8e = 0x1f;
    *(uint8_t*)0x7fff001fec8d = 0x87;
    *(uint8_t*)0x7fff001fec8c = 0xb0;
    *(uint8_t*)0x7fff001fec8b = 0x3e;
    *(uint8_t*)0x7fff001fec8a = 0xad;
    *(uint8_t*)0x7fff001fec89 = 0x51;
    *(uint64_t*)0x7fff001fec88 = v14649;

    // 0x14255eba0: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0xf;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0x87;
    *(uint64_t*)0x7fff001fec90 = v14680;

    // 0x14255ebbb: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x1c;
    *(uint8_t*)0x7fff001fec9e = 0xe9;
    *(uint8_t*)0x7fff001fec9d = 0x44;
    *(uint8_t*)0x7fff001fec9c = 0x49;
    *(uint8_t*)0x7fff001fec9b = 0xa5;
    *(uint8_t*)0x7fff001fec9a = 0xeb;
    *(uint8_t*)0x7fff001fec99 = 0xe9;
    *(uint64_t*)0x7fff001fec98 = v14709;

    // 0x14255ebd0: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0xe;
    *(uint8_t*)0x7fff001feca2 = 0x74;
    *(uint8_t*)0x7fff001feca1 = 0xa2;
    *(uint64_t*)0x7fff001feca0 = v14740;

    // 0x14255ebef: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v14769;

    // 0x14255ec19: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v14818;

    // 0x14255ec2b: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v14849;

    // 0x14255ec46: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0xe1;
    *(uint8_t*)0x7fff001fecae = 0x66;
    *(uint8_t*)0x7fff001fecad = 0x45;
    *(uint8_t*)0x7fff001fecac = 0xca;
    *(uint8_t*)0x7fff001fecab = 0x13;
    *(uint8_t*)0x7fff001fecaa = 0x18;
    *(uint8_t*)0x7fff001feca9 = 0x46;
    *(uint64_t*)0x7fff001feca8 = v14878;

    // 0x14255ec6f: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0xf4;
    *(uint8_t*)0x7fff001fecb6 = 0x84;
    *(uint8_t*)0x7fff001fecb5 = 0x48;
    *(uint8_t*)0x7fff001fecb4 = 0x30;
    *(uint8_t*)0x7fff001fecb3 = 0xf3;
    *(uint8_t*)0x7fff001fecb2 = 0xd8;
    *(uint8_t*)0x7fff001fecb1 = 0xcc;
    *(uint64_t*)0x7fff001fecb0 = v14927;

    // 0x14255ec98: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x3a;
    *(uint8_t*)0x7fff001fecbe = 0xc5;
    *(uint8_t*)0x7fff001fecbd = 0x62;
    *(uint8_t*)0x7fff001fecbc = 0x99;
    *(uint8_t*)0x7fff001fecbb = 0xa1;
    *(uint8_t*)0x7fff001fecba = 0x6f;
    *(uint8_t*)0x7fff001fecb9 = 0xe6;
    *(uint64_t*)0x7fff001fecb8 = v14976;

    // 0x14255ece3: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v15063;

    // 0x14255ecf9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15101;

    // 0x14255ed0a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15123;

    // 0x14255ed22: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v15145;

    // 0x14255ed5a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x5f;
    *(uint8_t*)0x7fff001fed7e = 0x44;
    *(uint8_t*)0x7fff001fed7d = 0xa7;
    *(uint8_t*)0x7fff001fed7c = 0x43;
    *(uint8_t*)0x7fff001fed7b = 0x56;
    *(uint8_t*)0x7fff001fed7a = 0x11;
    *(uint8_t*)0x7fff001fed79 = 0x21;
    *(uint64_t*)0x7fff001fed78 = v15200;

    // 0x14255ed6f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t347;
    *(uint8_t*)0x7fff001fed3e = t348;
    *(uint8_t*)0x7fff001fed3d = t349;
    *(uint8_t*)0x7fff001fed3c = t350;
    *(uint8_t*)0x7fff001fed3b = t351;
    *(uint8_t*)0x7fff001fed3a = t352;
    *(uint8_t*)0x7fff001fed39 = t353;
    *(uint64_t*)0x7fff001fed38 = v15224;

    // 0x14255ed7d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t354;
    *(uint8_t*)0x7fff001fee16 = t355;
    *(uint8_t*)0x7fff001fee15 = t356;
    *(uint8_t*)0x7fff001fee14 = t357;
    *(uint8_t*)0x7fff001fee13 = t358;
    *(uint8_t*)0x7fff001fee12 = t359;
    *(uint8_t*)0x7fff001fee11 = t360;
    *(uint64_t*)0x7fff001fee10 = v15243;

    // 0x14255ed91: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t361;
    *(uint8_t*)0x7fff001fedee = t362;
    *(uint8_t*)0x7fff001feded = t363;
    *(uint8_t*)0x7fff001fedec = t364;
    *(uint8_t*)0x7fff001fedeb = t365;
    *(uint8_t*)0x7fff001fedea = t366;
    *(uint8_t*)0x7fff001fede9 = t367;
    *(uint64_t*)0x7fff001fede8 = v15272;

    // 0x14255ee46: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x62;
    *(uint8_t*)0x7fff001fed76 = 0x89;
    *(uint8_t*)0x7fff001fed75 = 0xd4;
    *(uint8_t*)0x7fff001fed74 = 0xb9;
    *(uint8_t*)0x7fff001fed73 = 0x11;
    *(uint8_t*)0x7fff001fed72 = 0x7c;
    *(uint8_t*)0x7fff001fed71 = 0x1c;
    *(uint64_t*)0x7fff001fed70 = v15399;

    // 0x14255ee60: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v15439;

    // 0x14255ee6c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v15459;

    // 0x14255ee77: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t368;
    *(uint8_t*)0x7fff001fee16 = t369;
    *(uint8_t*)0x7fff001fee15 = t370;
    *(uint8_t*)0x7fff001fee14 = t371;
    *(uint8_t*)0x7fff001fee13 = t372;
    *(uint8_t*)0x7fff001fee12 = t373;
    *(uint8_t*)0x7fff001fee11 = t374;
    *(uint64_t*)0x7fff001fee10 = v15476;

    // 0x14255ef9e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t375;
    *(uint8_t*)0x7fff001fee06 = t376;
    *(uint8_t*)0x7fff001fee05 = t377;
    *(uint8_t*)0x7fff001fee04 = t378;
    *(uint8_t*)0x7fff001fee03 = t379;
    *(uint8_t*)0x7fff001fee02 = t380;
    *(uint8_t*)0x7fff001fee01 = t381;
    *(uint64_t*)0x7fff001fee00 = v15769;

    // 0x14255efc3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v15828;

    // 0x14255efef: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t382;
    *(uint8_t*)0x7fff001feda6 = t383;
    *(uint8_t*)0x7fff001feda5 = t384;
    *(uint8_t*)0x7fff001feda4 = t385;
    *(uint8_t*)0x7fff001feda3 = t386;
    *(uint8_t*)0x7fff001feda2 = t387;
    *(uint8_t*)0x7fff001feda1 = t388;
    *(uint64_t*)0x7fff001feda0 = v15758;

    // 0x14255f00a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t389;
    *(uint8_t*)0x7fff001fede6 = t390;
    *(uint8_t*)0x7fff001fede5 = t391;
    *(uint8_t*)0x7fff001fede4 = t392;
    *(uint8_t*)0x7fff001fede3 = t393;
    *(uint8_t*)0x7fff001fede2 = t394;
    *(uint8_t*)0x7fff001fede1 = t395;
    *(uint64_t*)0x7fff001fede0 = v15908;

    // 0x14255f078: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16022;

    // 0x14255f0ac: mov qword ptr [rbp - 0x238], r13
    *(uint8_t*)0x7fff001febff = t396;
    *(uint8_t*)0x7fff001febfe = t397;
    *(uint8_t*)0x7fff001febfd = t398;
    *(uint8_t*)0x7fff001febfc = t399;
    *(uint8_t*)0x7fff001febfb = t400;
    *(uint8_t*)0x7fff001febfa = t401;
    *(uint8_t*)0x7fff001febf9 = t402;
    *(uint64_t*)0x7fff001febf8 = v16079;

    // 0x14255f0c6: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v16107;

    // 0x14255f129: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t403;
    *(uint8_t*)0x7fff001fed96 = t404;
    *(uint8_t*)0x7fff001fed95 = t405;
    *(uint8_t*)0x7fff001fed94 = t406;
    *(uint8_t*)0x7fff001fed93 = t407;
    *(uint8_t*)0x7fff001fed92 = t408;
    *(uint8_t*)0x7fff001fed91 = t409;
    *(uint64_t*)0x7fff001fed90 = v16244;

    // 0x14255f151: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v16222;

    // 0x14255f15e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v16291;

    // 0x14255f169: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16316;

    // 0x14255f173: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t410;
    *(uint8_t*)0x7fff001feda6 = t411;
    *(uint8_t*)0x7fff001feda5 = t412;
    *(uint8_t*)0x7fff001feda4 = t413;
    *(uint8_t*)0x7fff001feda3 = t414;
    *(uint8_t*)0x7fff001feda2 = t415;
    *(uint8_t*)0x7fff001feda1 = t416;
    *(uint64_t*)0x7fff001feda0 = v16353;

    // 0x14255f1b3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t417;
    *(uint8_t*)0x7fff001fedee = t418;
    *(uint8_t*)0x7fff001feded = t419;
    *(uint8_t*)0x7fff001fedec = t420;
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint64_t*)0x7fff001fede8 = v16415;

    // 0x14255f1c2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16436;

    // 0x14255f297: cmp r9, rsi
    *(bytes<0>*)<sym> = t424;

    // 0x14255f29a: adc r8d, r10d
    *(bytes<0>*)<sym> = t425;

    // 0x14255f2c2: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x44;
    *(uint8_t*)0x7fff001fec16 = 0x45;
    *(uint8_t*)0x7fff001fec15 = 0x3c;
    *(uint8_t*)0x7fff001fec14 = 0x3a;
    *(uint8_t*)0x7fff001fec13 = 0xa9;
    *(uint8_t*)0x7fff001fec12 = 0x13;
    *(uint8_t*)0x7fff001fec11 = 0xb0;
    *(uint64_t*)0x7fff001fec10 = v16713;

    // 0x14255f2e9: cmp rsi, r11
    *(bytes<0>*)<sym> = 0xfffffff096bd6c4c;

    // 0x14255f2f7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16792;

    // 0x14255f2fb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14255f3c6: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t426;
    *(uint8_t*)0x7fff001febee = t427;
    *(uint8_t*)0x7fff001febed = t428;
    *(uint8_t*)0x7fff001febec = t429;
    *(uint8_t*)0x7fff001febeb = t430;
    *(uint8_t*)0x7fff001febea = t431;
    *(uint8_t*)0x7fff001febe9 = t432;
    *(uint64_t*)0x7fff001febe8 = v17042;

    // 0x14255f437: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v17172;

    // 0x14255f449: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v17193;

    // 0x14255f551: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v17509;

    // 0x14255f665: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v17822;

    // 0x14255f718: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x7;

    // 0x14255f77d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18145;

    // 0x14255f889: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18458;

    // 0x14255f9a6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18781;

    // 0x14255fab0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v19100;

    // 0x14255fbb9: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v19407;

    // 0x14255fcc5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v19733;

    // 0x14255fd6b: mov dword ptr [rbp - 0xd0], ebx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint32_t*)0x7fff001fed60 = 0x1ff;

    // 0x14255fdd5: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x14255fed7: mov dword ptr [rbp - 0x78], edi
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x14255ffe0: mov dword ptr [rbp - 0x70], r8d
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1425600f4: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v20988;

    // 0x142560208: mov qword ptr [rbp - 0x218], r12
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v21296;

    // 0x142560319: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v21615;

    // 0x1425603d4: mov qword ptr [r10 + rcx], r8
    *(uint8_t*)0x7fff001fead7 = 0x3a;
    *(uint8_t*)0x7fff001fead6 = 0x65;
    *(uint8_t*)0x7fff001fead5 = 0xce;
    *(uint8_t*)0x7fff001fead4 = 0x9a;
    *(uint8_t*)0x7fff001fead3 = 0xc1;
    *(uint8_t*)0x7fff001fead2 = 0xcd;
    *(uint8_t*)0x7fff001fead1 = 0x53;
    *(uint64_t*)0x7fff001fead0 = v21802;

    // 0x1425604a9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22052;

    // 0x1425604b4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22074;

    // 0x14256055e: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v22226;

    // 0x1425605b7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22304;

    // 0x1425605c8: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22332;

    // 0x142560743: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22883;

    // 0x14256074a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22902;

    // 0x142560754: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22921;

    // 0x14256075e: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22940;

    // 0x142560773: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22979;

    // 0x14256077b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22994;

    // 0x142560782: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v23009;

    // 0x14256078c: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23028;
```
