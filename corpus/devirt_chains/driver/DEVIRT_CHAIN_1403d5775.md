# Devirtualized pseudocode — chain driver_1403d5775

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d5775` |
| seed | `0xa208f59d59f38f8b` |
| insns_emulated | `3222` |
| expected_insns | `780` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xea12d881785c2439` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 776 |
| raw mem_writes | 5758 |
| stmts after lifting | 1920 |
| constant-only writes before fold | 1008 |
| constant-only writes after fold  | 1008 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 477 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0xea12d881785c11df
   rcx = 0x1bb9798537d24200
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xea12d881785c243b
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2833)
    t2 = (v3313 ^ v3311)
    t3 = (v3315 * v3311)
    t4 = (v3326 >> 0x3c)
    t5 = (v3335 >> 0x20)
    t6 = (v3337 >> (zext<64>(extract<7:0>(v3328)) & 0x3f))
    t7 = (v3344 ^ v3322)
    t8 = (v3360 ^ v3358)
    t9 = (v3362 * v3358)
   t10 = (v3373 >> 0x3c)
   t11 = (v3382 >> 0x20)
   t12 = (v3384 >> (zext<64>(extract<7:0>(v3375)) & 0x3f))
   t13 = (v3351 * v3311)
   t14 = (v3391 ^ v3369)
   t15 = (v3402 * v3358)
   t16 = (v3417 ^ v3415)
   t17 = (v3419 * v3415)
   t18 = (v3430 >> 0x3c)
   t19 = (v3439 >> 0x20)
   t20 = (v3441 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t21 = (v3448 ^ v3426)
   t22 = (v3455 * v3415)
   t23 = (v3462 ^ v3398)
   t24 = (v3473 ^ v3466)
   t25 = (v3484 ^ v3482)
   t26 = (v3486 * v3482)
   t27 = (v3497 >> 0x3c)
   t28 = (v3506 >> 0x20)
   t29 = (v3508 >> (zext<64>(extract<7:0>(v3499)) & 0x3f))
   t30 = (v3515 ^ v3493)
   t31 = (v3522 * v3482)
   t32 = (v3529 ^ v3398)
   t33 = (v3540 ^ v3533)
   t34 = (v3413 ^ v3398)
   t35 = (v3567 + v3549)
   t36 = (v3542 | v3475)
   t37 = concat(0x0, ((v3589 == 1) ? 0x1 : 0x0))
   t38 = (v3595 ^ v3593)
   t39 = (v3597 * v3593)
   t40 = (v3608 >> 0x3c)
   t41 = (v3617 >> 0x20)
   t42 = (v3619 >> (zext<64>(extract<7:0>(v3610)) & 0x3f))
   t43 = (v3626 ^ v3604)
   t44 = (v3633 * v3593)
   t45 = (v3640 ^ v3398)
   t46 = concat(0x0, ((v3659 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3665)
   t48 = (v3569 * v3666)
   t49 = (v3895 - v3871)
   t50 = (v4112 - v4104)
   t51 = (v4122 + v4114)
   t52 = (v4148 ^ v4146)
   t53 = (v4150 * v4146)
   t54 = (v4161 >> 0x3c)
   t55 = (v4170 >> 0x20)
   t56 = (v4172 >> (zext<64>(extract<7:0>(v4163)) & 0x3f))
   t57 = (v4179 ^ v4157)
   t58 = (v4195 ^ v4193)
   t59 = (v4197 * v4193)
   t60 = (v4208 >> 0x3c)
   t61 = (v4217 >> 0x20)
   t62 = (v4219 >> (zext<64>(extract<7:0>(v4210)) & 0x3f))
   t63 = (v4186 * v4146)
   t64 = (v4226 ^ v4204)
   t65 = (v4237 * v4193)
   t66 = (v4233 ^ v4244)
   t67 = (v4257 ^ v4255)
   t68 = (v4259 * v4255)
   t69 = (v4270 >> 0x3c)
   t70 = (v4279 >> 0x20)
   t71 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
   t72 = (v4295 ^ v4248)
   t73 = (v4288 ^ v4266)
   t74 = (v4304 * v4255)
   t75 = (v4311 ^ v4244)
   t76 = (v4322 ^ v4315)
   t77 = (v4324 | v4297)
   t78 = (v4340 ^ v4338)
   t79 = (v4342 * v4338)
   t80 = (v4353 >> 0x3c)
   t81 = (v4362 >> 0x20)
   t82 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t83 = (v4371 ^ v4349)
   t84 = (v4378 * v4338)
   t85 = (v4385 ^ v4244)
   t86 = (v4396 ^ v4389)
   t87 = (v4418 - v4144)
   t88 = (v4422 + 0xd9114)
   t89 = (v4398 | v4331)
   t90 = concat(0x0, ((v4460 == 1) ? 0x1 : 0x0))
   t91 = (v2978 ^ v4486)
   t92 = (v4488 * v4486)
   t93 = (v4499 >> 0x3c)
   t94 = (v4508 >> 0x20)
   t95 = (v4510 >> (zext<64>(extract<7:0>(v4501)) & 0x3f))
   t96 = (v4517 ^ v4495)
   t97 = (v4524 * v4486)
   t98 = (v4531 ^ v4244)
   t99 = (v4535 - v4420)
  t100 = (v4582 + v4574)
  t101 = (v4804 - v4796)
  t102 = (v5016 - v4420)
  t103 = (v5050 + v5042)
  t104 = (v4796 + v2792)
  t105 = zext<?>(v5103)
  t106 = zext<?>(v5106)
  t107 = zext<?>(v5114)
  t108 = (0x1fddd248 + v5101)
  t109 = (v5123 - v5115)
  t110 = (v5137 & v5135)
  t111 = (v5125 & v5135)
  t112 = (v5153 >> 0x23)
  t113 = (v5101 >> 0x22)
  t114 = zext<?>(v5169)
  t115 = (v5127 & v5135)
  t116 = concat(0x0, (((~(v5193) & ~(v5197)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5201)
  t118 = zext<?>(v5217)
  t119 = zext<?>(v5226)
  t120 = zext<?>(v5235)
  t121 = (v5236 << 0x23)
  t122 = (v5244 | v5177)
  t123 = (v5258 - v5251)
  t124 = (v5268 * v3666)
  t125 = (v5251 + v5270)
  t126 = (v5304 * v3012)
  t127 = (v5311 - v5274)
  t128 = (v5260 - v5327)
  t129 = (v5343 - v5274)
  t130 = (v5093 + v5449)
  t131 = (v5451 + 0xfffffffffff26eec)
  t132 = (v5921 - v5867)
  t133 = (v5923 * v5914)
  t134 = (v5931 + v5867)
  t135 = (v5975 - v5967)
  t136 = (v5977 + v5998)
  t137 = (v6008 - v5985)
  t138 = (v6010 + v5998)
  t139 = (v5935 * v6000)
  t140 = (v6052 * v6018)
  t141 = (v6000 - v6054)
  t142 = (v6114 * v6083)
  t143 = (v6128 - v6126)
  t144 = (v6138 + v6130)
  t145 = (v6162 - v6154)
  t146 = (v6176 - v6154)
  t147 = (v6194 + v6186)
  t148 = (v6219 - v6154)
  t149 = (v6245 + v6237)
  t150 = (v6257 * v6259)
  t151 = (v6265 + v6261)
  t152 = (v6287 + v6279)
  t153 = (v6324 + v6316)
  t154 = (v6359 + v6351)
  t155 = (v6375 + v6383)
  t156 = (v6484 + v6476)
  t157 = (v6512 - v6054)
  t158 = (v6054 + v6476)
  t159 = (v6154 + v2792)
  t160 = (v6595 + v6587)
  t161 = (v5874 * v6626)
  t162 = (v6628 + v2995)
  t163 = (v6680 + v6672)
  t164 = (v6682 + v5459)
  t165 = (v6866 * v6864)
  t166 = (v6872 >> 0x20)
  t167 = (v6881 >> 0x3c)
  t168 = (v6874 >> (zext<64>(extract<7:0>(v6883)) & 0x3f))
  t169 = (v6890 ^ v6868)
  t170 = (v6897 * v6864)
  t171 = (v6904 ^ v6860)
  t172 = (v6928 * v6908)
  t173 = (v6934 ^ v6860)
  t174 = (v6936 ^ v6930)
  t175 = (v6908 * v6862)
  t176 = (v6954 - v6950)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2403)
  t241 = extract<55:48>(v2403)
  t242 = extract<47:40>(v2403)
  t243 = extract<39:32>(v2403)
  t244 = extract<31:24>(v2403)
  t245 = extract<23:16>(v2403)
  t246 = extract<15:8>(v2403)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2805)
  t262 = extract<55:48>(v2805)
  t263 = extract<47:40>(v2805)
  t264 = extract<39:32>(v2805)
  t265 = extract<31:24>(v2805)
  t266 = extract<23:16>(v2805)
  t267 = extract<15:8>(v2805)
  t268 = extract<63:56>(v2818)
  t269 = extract<55:48>(v2818)
  t270 = extract<47:40>(v2818)
  t271 = extract<39:32>(v2818)
  t272 = extract<31:24>(v2818)
  t273 = extract<23:16>(v2818)
  t274 = extract<15:8>(v2818)
  t275 = extract<63:56>(v2944)
  t276 = extract<55:48>(v2944)
  t277 = extract<47:40>(v2944)
  t278 = extract<39:32>(v2944)
  t279 = extract<31:24>(v2944)
  t280 = extract<23:16>(v2944)
  t281 = extract<15:8>(v2944)
  t282 = extract<63:56>(v2980)
  t283 = extract<55:48>(v2980)
  t284 = extract<47:40>(v2980)
  t285 = extract<39:32>(v2980)
  t286 = extract<31:24>(v2980)
  t287 = extract<23:16>(v2980)
  t288 = extract<15:8>(v2980)
  t289 = extract<63:56>(v2999)
  t290 = extract<55:48>(v2999)
  t291 = extract<47:40>(v2999)
  t292 = extract<39:32>(v2999)
  t293 = extract<31:24>(v2999)
  t294 = extract<23:16>(v2999)
  t295 = extract<15:8>(v2999)
  t296 = extract<63:56>(v3012)
  t297 = extract<55:48>(v3012)
  t298 = extract<47:40>(v3012)
  t299 = extract<39:32>(v3012)
  t300 = extract<31:24>(v3012)
  t301 = extract<23:16>(v3012)
  t302 = extract<15:8>(v3012)
  t303 = extract<63:56>(v3025)
  t304 = extract<55:48>(v3025)
  t305 = extract<47:40>(v3025)
  t306 = extract<39:32>(v3025)
  t307 = extract<31:24>(v3025)
  t308 = extract<23:16>(v3025)
  t309 = extract<15:8>(v3025)
  t310 = extract<63:56>(v3549)
  t311 = extract<55:48>(v3549)
  t312 = extract<47:40>(v3549)
  t313 = extract<39:32>(v3549)
  t314 = extract<31:24>(v3549)
  t315 = extract<23:16>(v3549)
  t316 = extract<15:8>(v3549)
  t317 = (v3644 - v3651)
  t318 = (extract<31:0>(v3663) & extract<31:0>(v3591))
  t319 = extract<63:56>(v3666)
  t320 = extract<55:48>(v3666)
  t321 = extract<47:40>(v3666)
  t322 = extract<39:32>(v3666)
  t323 = extract<31:24>(v3665)
  t324 = extract<23:16>(v3665)
  t325 = extract<15:8>(v3665)
  t326 = extract<63:56>(v4535)
  t327 = extract<55:48>(v4535)
  t328 = extract<47:40>(v4535)
  t329 = extract<39:32>(v4535)
  t330 = extract<31:24>(v4535)
  t331 = extract<23:16>(v4535)
  t332 = extract<15:8>(v4535)
  t333 = extract<63:56>(v4420)
  t334 = extract<55:48>(v4420)
  t335 = extract<47:40>(v4420)
  t336 = extract<39:32>(v4420)
  t337 = extract<31:24>(v4420)
  t338 = extract<23:16>(v4420)
  t339 = extract<15:8>(v4420)
  t340 = extract<31:0>(v5101)
  t341 = (v5103 & 0x1fddd248)
  t342 = (v5106 + v5106)
  t343 = (extract<31:0>(v5162) & 0xa5c3394)
  t344 = (v5177 - v5146)
  t345 = (extract<31:0>(v5199) | v5169)
  t346 = (v5146 - v5139)
  t347 = (extract<31:0>(v5155) + zext<?>(v5211))
  t348 = (v5217 - v5201)
  t349 = (v5226 + 0x52e19ca)
  t350 = extract<63:56>(v5459)
  t351 = extract<55:48>(v5459)
  t352 = extract<47:40>(v5459)
  t353 = extract<39:32>(v5459)
  t354 = extract<31:24>(v5459)
  t355 = extract<23:16>(v5459)
  t356 = extract<15:8>(v5459)
  t357 = extract<63:56>(v5441)
  t358 = extract<55:48>(v5441)
  t359 = extract<47:40>(v5441)
  t360 = extract<39:32>(v5441)
  t361 = extract<31:24>(v5441)
  t362 = extract<23:16>(v5441)
  t363 = extract<15:8>(v5441)
  t364 = extract<63:56>(v5937)
  t365 = extract<55:48>(v5937)
  t366 = extract<47:40>(v5937)
  t367 = extract<39:32>(v5937)
  t368 = extract<31:24>(v5937)
  t369 = extract<23:16>(v5937)
  t370 = extract<15:8>(v5937)
  t371 = extract<63:56>(v6018)
  t372 = extract<55:48>(v6018)
  t373 = extract<47:40>(v6018)
  t374 = extract<39:32>(v6018)
  t375 = extract<31:24>(v6018)
  t376 = extract<23:16>(v6018)
  t377 = extract<15:8>(v6018)
  t378 = extract<63:56>(v6037)
  t379 = extract<55:48>(v6037)
  t380 = extract<47:40>(v6037)
  t381 = extract<39:32>(v6037)
  t382 = extract<31:24>(v6037)
  t383 = extract<23:16>(v6037)
  t384 = extract<15:8>(v6037)
  t385 = extract<63:56>(v6095)
  t386 = extract<55:48>(v6095)
  t387 = extract<47:40>(v6095)
  t388 = extract<39:32>(v6095)
  t389 = extract<31:24>(v6095)
  t390 = extract<23:16>(v6095)
  t391 = extract<15:8>(v6095)
  t392 = extract<63:56>(v6453)
  t393 = extract<55:48>(v6453)
  t394 = extract<47:40>(v6453)
  t395 = extract<39:32>(v6453)
  t396 = extract<31:24>(v6453)
  t397 = extract<23:16>(v6453)
  t398 = extract<15:8>(v6453)
  t399 = extract<63:56>(v6486)
  t400 = extract<55:48>(v6486)
  t401 = extract<47:40>(v6486)
  t402 = extract<39:32>(v6486)
  t403 = extract<31:24>(v6486)
  t404 = extract<23:16>(v6486)
  t405 = extract<15:8>(v6486)
  t406 = extract<63:56>(v6552)
  t407 = extract<55:48>(v6552)
  t408 = extract<47:40>(v6552)
  t409 = extract<39:32>(v6552)
  t410 = extract<31:24>(v6552)
  t411 = extract<23:16>(v6552)
  t412 = extract<15:8>(v6552)
  t413 = extract<63:56>(v6605)
  t414 = extract<55:48>(v6605)
  t415 = extract<47:40>(v6605)
  t416 = extract<39:32>(v6605)
  t417 = extract<31:24>(v6605)
  t418 = extract<23:16>(v6605)
  t419 = extract<15:8>(v6605)
  t420 = extract<63:56>(v6736)
  t421 = extract<55:48>(v6736)
  t422 = extract<47:40>(v6736)
  t423 = extract<39:32>(v6736)
  t424 = extract<31:24>(v6736)
  t425 = extract<23:16>(v6736)
  t426 = extract<15:8>(v6736)
  t427 = extract<63:56>(v6744)
  t428 = extract<55:48>(v6744)
  t429 = extract<47:40>(v6744)
  t430 = extract<39:32>(v6744)
  t431 = extract<31:24>(v6744)
  t432 = extract<23:16>(v6744)
  t433 = extract<15:8>(v6744)
  t434 = extract<63:56>(v6776)
  t435 = extract<55:48>(v6776)
  t436 = extract<47:40>(v6776)
  t437 = extract<39:32>(v6776)
  t438 = extract<31:24>(v6776)
  t439 = extract<23:16>(v6776)
  t440 = extract<15:8>(v6776)
  t441 = extract<63:56>(v6774)
  t442 = extract<55:48>(v6774)
  t443 = extract<47:40>(v6774)
  t444 = extract<39:32>(v6774)
  t445 = extract<31:24>(v6774)
  t446 = extract<23:16>(v6774)
  t447 = extract<15:8>(v6774)
  t448 = extract<63:56>(v6730)
  t449 = extract<55:48>(v6730)
  t450 = extract<47:40>(v6730)
  t451 = extract<39:32>(v6730)
  t452 = extract<31:24>(v6730)
  t453 = extract<23:16>(v6730)
  t454 = extract<15:8>(v6730)
  t455 = extract<7:0>(v6956)
  t456 = (0x2 * extract<7:0>(v6956))
  t457 = (0x3 * extract<7:0>(v6956))
  t458 = (0x4 * extract<7:0>(v6956))
  t459 = (0x5 * extract<7:0>(v6956))
  t460 = (0x6 * extract<7:0>(v6956))
  t461 = (0x7 * extract<7:0>(v6956))
  t462 = (0x8 * extract<7:0>(v6956))
  t463 = (0x9 * extract<7:0>(v6956))
  t464 = (0xa * extract<7:0>(v6956))
  t465 = (0xb * extract<7:0>(v6956))
  t466 = (0xc * extract<7:0>(v6956))
  t467 = (0xd * extract<7:0>(v6956))
  t468 = (0xe * extract<7:0>(v6956))
  t469 = (0xf * extract<7:0>(v6956))
  t470 = (0x10 * extract<7:0>(v6956))
  t471 = (0x11 * extract<7:0>(v6956))
  t472 = (0x12 * extract<7:0>(v6956))
  t473 = (0x13 * extract<7:0>(v6956))
  t474 = (0x14 * extract<7:0>(v6956))
  t475 = (0x15 * extract<7:0>(v6956))
  t476 = (0x16 * extract<7:0>(v6956))
  t477 = (0x17 * extract<7:0>(v6956))
  t478 = (0x18 * extract<7:0>(v6956))
  t479 = (0x19 * extract<7:0>(v6956))
  t480 = (0x1a * extract<7:0>(v6956))
  t481 = (0x1b * extract<7:0>(v6956))
  t482 = (0x1c * extract<7:0>(v6956))
  t483 = (0x1d * extract<7:0>(v6956))
  t484 = (0x1e * extract<7:0>(v6956))
  t485 = (0x1f * extract<7:0>(v6956))
  t486 = (0x20 * extract<7:0>(v6956))
  t487 = (0x21 * extract<7:0>(v6956))
  t488 = (0x22 * extract<7:0>(v6956))
  t489 = (0x23 * extract<7:0>(v6956))
  t490 = (0x24 * extract<7:0>(v6956))
  t491 = (0x25 * extract<7:0>(v6956))
  t492 = (0x26 * extract<7:0>(v6956))
  t493 = (0x27 * extract<7:0>(v6956))
  t494 = (0x28 * extract<7:0>(v6956))
  t495 = (0x29 * extract<7:0>(v6956))
  t496 = (0x2a * extract<7:0>(v6956))
  t497 = (0x2b * extract<7:0>(v6956))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aa0893: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428422fc: mov rbp, rsp
    rbp = v2770;

    // 0x142842306: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142842311: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14284231a: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x142842326: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142842335: sub rdi, rcx
    rdi = t1;

    // 0x14284234e: mov rsi, rdx
    rsi = v2860;

    // 0x1428423a2: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1428423b2: add r15, rax
    r15 = v2870;

    // 0x1428423b5: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1428423ba: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1428423c6: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1428423ce: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1428423d6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1428423de: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1428423ea: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1428423f6: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142842431: sub rcx, r8
    rcx = v3090;

    // 0x142842444: add r15, r8
    r15 = v3116;

    // 0x14284244f: add r15, r9
    r15 = v3124;

    // 0x142842495: sub rdi, r9
    rdi = v3217;

    // 0x1428424ab: add rcx, r9
    rcx = v3262;

    // 0x1428424bf: add rdi, r8
    rdi = v3280;

    // 0x1428424d0: mov r9, r10
    r9 = v2978;

    // 0x1428424d3: xor r9, rdi
    r9 = t2;

    // 0x1428424d6: imul r9, rdi
    r9 = t3;

    // 0x1428424da: mov rcx, r9
    rcx = v3322;

    // 0x1428424dd: shr rcx, 0x3c
    rcx = t4;

    // 0x1428424e1: mov r8, r9
    r8 = v3322;

    // 0x1428424e4: shr r8, 0x20
    r8 = t5;

    // 0x1428424e8: shr r8, cl
    r8 = t6;

    // 0x1428424eb: xor r8, r9
    r8 = t7;

    // 0x1428424f8: mov r11, r10
    r11 = v2978;

    // 0x1428424fb: xor r11, r9
    r11 = t8;

    // 0x1428424fe: imul r11, r9
    r11 = t9;

    // 0x142842502: mov rcx, r11
    rcx = v3369;

    // 0x142842505: shr rcx, 0x3c
    rcx = t10;

    // 0x142842509: mov rbx, r11
    rbx = v3369;

    // 0x14284250c: shr rbx, 0x20
    rbx = t11;

    // 0x142842510: shr rbx, cl
    rbx = t12;

    // 0x142842513: imul r8, rdi
    r8 = t13;

    // 0x142842517: xor rbx, r11
    rbx = t14;

    // 0x14284251a: imul rbx, r9
    rbx = t15;

    // 0x14284251e: mov r14, rbx
    r14 = v3409;

    // 0x14284252b: mov r9, r10
    r9 = v2978;

    // 0x14284252e: xor r9, rdi
    r9 = t16;

    // 0x142842531: imul r9, rdi
    r9 = t17;

    // 0x142842535: mov rcx, r9
    rcx = v3426;

    // 0x142842538: shr rcx, 0x3c
    rcx = t18;

    // 0x14284253c: mov r11, r9
    r11 = v3426;

    // 0x14284253f: shr r11, 0x20
    r11 = t19;

    // 0x142842543: shr r11, cl
    r11 = t20;

    // 0x142842546: xor r11, r9
    r11 = t21;

    // 0x142842549: imul r11, rdi
    r11 = t22;

    // 0x14284254d: xor r11, r8
    r11 = t23;

    // 0x14284255a: xor r9, r11
    r9 = t24;

    // 0x142842567: mov r11, r10
    r11 = v2978;

    // 0x14284256a: xor r11, rdi
    r11 = t25;

    // 0x14284256d: imul r11, rdi
    r11 = t26;

    // 0x142842571: mov rcx, r11
    rcx = v3493;

    // 0x142842574: shr rcx, 0x3c
    rcx = t27;

    // 0x142842578: mov rbx, r11
    rbx = v3493;

    // 0x14284257b: shr rbx, 0x20
    rbx = t28;

    // 0x14284257f: shr rbx, cl
    rbx = t29;

    // 0x142842582: xor rbx, r11
    rbx = t30;

    // 0x142842585: imul rbx, rdi
    rbx = t31;

    // 0x142842589: xor rbx, r8
    rbx = t32;

    // 0x142842596: xor rcx, rbx
    rcx = t33;

    // 0x142842599: xor r14, r8
    r14 = t34;

    // 0x1428425ad: add rdi, r14
    rdi = t35;

    // 0x1428425b2: or rcx, r9
    rcx = t36;

    // 0x1428425b5: sete bl
    rbx = t37;

    // 0x1428425c2: mov r11, r10
    r11 = v2978;

    // 0x1428425c5: xor r11, r9
    r11 = t38;

    // 0x1428425c8: imul r11, r9
    r11 = t39;

    // 0x1428425cc: mov rcx, r11
    rcx = v3604;

    // 0x1428425cf: shr rcx, 0x3c
    rcx = t40;

    // 0x1428425d3: mov r14, r11
    r14 = v3604;

    // 0x1428425d6: shr r14, 0x20
    r14 = t41;

    // 0x1428425da: shr r14, cl
    r14 = t42;

    // 0x1428425dd: xor r14, r11
    r14 = t43;

    // 0x1428425e0: imul r14, r9
    r14 = t44;

    // 0x1428425e4: xor r14, r8
    r14 = t45;

    // 0x1428425f9: sete sil
    rsi = t46;

    // 0x1428425fd: and esi, ebx
    rsi = t47;

    // 0x14284260d: mov rdx, rax
    rdx = v2997;

    // 0x142842610: mov r11, rax
    r11 = v2997;

    // 0x142842613: xor r11, r9
    r11 = v3684;

    // 0x14284261a: mov rcx, r11
    rcx = v3697;

    // 0x142842621: mov r8, r11
    r8 = v3697;

    // 0x142842638: mov r14, rax
    r14 = v2997;

    // 0x14284263b: xor r14, rbx
    r14 = v3733;

    // 0x142842642: mov rcx, r14
    rcx = v3744;

    // 0x142842649: mov r11, r14
    r11 = v3744;

    // 0x14284266b: mov rbx, rax
    rbx = v2997;

    // 0x14284266e: xor rbx, r9
    rbx = v3795;

    // 0x142842675: mov rcx, rbx
    rcx = v3806;

    // 0x14284267c: mov r14, rbx
    r14 = v3806;

    // 0x1428426aa: imul rdi, rsi
    rdi = t48;

    // 0x1428426ae: mov rax, qword ptr [rbp - 8]
    rax = v2831;

    // 0x1428426c3: sub r11, rdi
    r11 = t49;

    // 0x1428426da: mov r14, rdx
    r14 = v3686;

    // 0x1428426dd: xor r14, r9
    r14 = v3918;

    // 0x1428426e4: mov rcx, r14
    rcx = v3929;

    // 0x1428426ef: mov r12, r14
    r12 = v3929;

    // 0x142842726: mov rbx, rdx
    rbx = v3686;

    // 0x142842729: mov r14, rdx
    r14 = v3686;

    // 0x14284272c: xor rbx, r9
    rbx = v4015;

    // 0x142842733: mov rcx, rbx
    rcx = v4028;

    // 0x14284273a: mov rdx, rbx
    rdx = v4028;

    // 0x14284275b: add r11, rdi
    r11 = v3871;

    // 0x14284275e: mov rcx, rdx
    rcx = v4086;

    // 0x142842761: sub rcx, r11
    rcx = t50;

    // 0x14284276e: add rdx, rcx
    rdx = t51;

    // 0x142842775: add rdx, r11
    rdx = v4104;

    // 0x142842778: mov rax, rdx
    rax = v4136;

    // 0x142842785: mov rsi, r10
    rsi = v2978;

    // 0x142842788: xor rsi, r8
    rsi = t52;

    // 0x14284278b: imul rsi, r8
    rsi = t53;

    // 0x14284278f: mov rcx, rsi
    rcx = v4157;

    // 0x142842792: shr rcx, 0x3c
    rcx = t54;

    // 0x142842796: mov rdi, rsi
    rdi = v4157;

    // 0x142842799: shr rdi, 0x20
    rdi = t55;

    // 0x14284279d: shr rdi, cl
    rdi = t56;

    // 0x1428427a0: xor rdi, rsi
    rdi = t57;

    // 0x1428427ad: mov rbx, r10
    rbx = v2978;

    // 0x1428427b0: xor rbx, r11
    rbx = t58;

    // 0x1428427b3: imul rbx, r11
    rbx = t59;

    // 0x1428427b7: mov rcx, rbx
    rcx = v4204;

    // 0x1428427ba: shr rcx, 0x3c
    rcx = t60;

    // 0x1428427be: mov rsi, rbx
    rsi = v4204;

    // 0x1428427c1: shr rsi, 0x20
    rsi = t61;

    // 0x1428427c5: shr rsi, cl
    rsi = t62;

    // 0x1428427c8: imul rdi, r8
    rdi = t63;

    // 0x1428427cc: xor rsi, rbx
    rsi = t64;

    // 0x1428427cf: imul rsi, r11
    rsi = t65;

    // 0x1428427d3: xor rdi, rsi
    rdi = t66;

    // 0x1428427e0: mov r11, r10
    r11 = v2978;

    // 0x1428427e3: xor r11, r8
    r11 = t67;

    // 0x1428427e6: imul r11, r8
    r11 = t68;

    // 0x1428427ea: mov rcx, r11
    rcx = v4266;

    // 0x1428427ed: shr rcx, 0x3c
    rcx = t69;

    // 0x1428427f1: mov rbx, r11
    rbx = v4266;

    // 0x1428427f4: shr rbx, 0x20
    rbx = t70;

    // 0x1428427f8: shr rbx, cl
    rbx = t71;

    // 0x142842805: xor rcx, rdi
    rcx = t72;

    // 0x142842808: xor rbx, r11
    rbx = t73;

    // 0x14284280b: imul rbx, r8
    rbx = t74;

    // 0x14284280f: xor rbx, rsi
    rbx = t75;

    // 0x14284281c: xor r8, rbx
    r8 = t76;

    // 0x14284281f: or r8, rcx
    r8 = t77;

    // 0x14284282c: mov r11, r10
    r11 = v2978;

    // 0x14284282f: xor r11, rdi
    r11 = t78;

    // 0x142842832: imul r11, rdi
    r11 = t79;

    // 0x142842836: mov rcx, r11
    rcx = v4349;

    // 0x142842839: shr rcx, 0x3c
    rcx = t80;

    // 0x14284283d: mov rbx, r11
    rbx = v4349;

    // 0x142842840: shr rbx, 0x20
    rbx = t81;

    // 0x142842844: shr rbx, cl
    rbx = t82;

    // 0x142842847: xor rbx, r11
    rbx = t83;

    // 0x14284284a: imul rbx, rdi
    rbx = t84;

    // 0x14284284e: xor rbx, rsi
    rbx = t85;

    // 0x14284285b: xor rcx, rbx
    rcx = t86;

    // 0x14284285e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2957;

    // 0x142842864: mov r13, qword ptr [rbp - 8]
    r13 = v2831;

    // 0x142842875: mov rdi, rax
    rdi = v4144;

    // 0x142842878: sub r9, rax
    r9 = t87;

    // 0x14284287b: add r9, 0xd9114
    r9 = t88;

    // 0x142842890: or rcx, r8
    rcx = t89;

    // 0x142842898: sete al
    rax = t90;

    // 0x14284289d: mov r12, rax
    r12 = v4466;

    // 0x1428428ae: xor r10, rdx
    r10 = t91;

    // 0x1428428b1: imul r10, rdx
    r10 = t92;

    // 0x1428428b5: mov rcx, r10
    rcx = v4495;

    // 0x1428428b8: shr rcx, 0x3c
    rcx = t93;

    // 0x1428428bc: mov rax, r10
    rax = v4495;

    // 0x1428428bf: shr rax, 0x20
    rax = t94;

    // 0x1428428c3: shr rax, cl
    rax = t95;

    // 0x1428428c6: xor rax, r10
    rax = t96;

    // 0x1428428c9: imul rax, rdx
    rax = t97;

    // 0x1428428cd: xor rax, rsi
    rax = t98;

    // 0x1428428d7: sub rax, rdi
    rax = t99;

    // 0x1428428da: mov r15, rdi
    r15 = v4420;

    // 0x1428428e4: sub rax, r9
    rax = v4553;

    // 0x1428428f1: add r8, rax
    r8 = t100;

    // 0x1428428fe: mov rdi, r14
    rdi = v4019;

    // 0x142842901: mov rsi, r14
    rsi = v4019;

    // 0x142842904: xor rsi, rdx
    rsi = v4592;

    // 0x14284290b: mov rcx, rsi
    rcx = v4605;

    // 0x142842912: mov rax, rsi
    rax = v4605;

    // 0x142842926: mov rbx, r14
    rbx = v4019;

    // 0x142842929: xor rbx, r11
    rbx = v4634;

    // 0x142842930: mov rcx, rbx
    rcx = v4645;

    // 0x142842937: mov r14, rbx
    r14 = v4645;

    // 0x142842969: mov r11, rdi
    r11 = v4594;

    // 0x14284296c: xor r11, rdx
    r11 = v4712;

    // 0x142842973: mov rcx, r11
    rcx = v4723;

    // 0x14284297a: mov rbx, r11
    rbx = v4723;

    // 0x1428429a2: mov r10, qword ptr [rbp - 0x40]
    r10 = v2866;

    // 0x1428429ad: add rdx, r15
    rdx = v4561;

    // 0x1428429ba: sub r14, rdx
    r14 = t101;

    // 0x1428429dc: mov r11, rdi
    r11 = v4594;

    // 0x1428429df: mov r15, rdi
    r15 = v4594;

    // 0x1428429e2: xor r11, rsi
    r11 = v4840;

    // 0x1428429e9: mov rcx, r11
    rcx = v4853;

    // 0x1428429f0: mov r12, r11
    r12 = v4853;

    // 0x142842a04: mov r13, qword ptr [rbp - 0x48]
    r13 = v3292;

    // 0x142842a08: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3147;

    // 0x142842a45: mov r11, r15
    r11 = v4844;

    // 0x142842a48: xor r11, r10
    r11 = v4947;

    // 0x142842a4f: mov rcx, r11
    rcx = v4958;

    // 0x142842a56: mov rbx, r11
    rbx = v4958;

    // 0x142842a6e: mov rax, rbx
    rax = v4998;

    // 0x142842a71: sub rax, qword ptr [rbp - 0xa0]
    rax = t102;

    // 0x142842a78: sub rax, r9
    rax = v5018;

    // 0x142842a7b: sub rax, r8
    rax = v5026;

    // 0x142842a7e: sub rax, r14
    rax = v5034;

    // 0x142842a8b: add rcx, rax
    rcx = t103;

    // 0x142842a8e: add rdx, qword ptr [rbp - 0x98]
    rdx = t104;

    // 0x142842a95: add rdx, r14
    rdx = v5060;

    // 0x142842a9c: mov r9, rsi
    r9 = v4940;

    // 0x142842aa3: add rdx, rcx
    rdx = v5068;

    // 0x142842aa6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2980;

    // 0x142842aaa: mov ecx, esi
    rcx = t105;

    // 0x142842aac: and ecx, 0x1fddd248
    rcx = t106;

    // 0x142842ab2: add ecx, ecx
    rcx = t107;

    // 0x142842ab4: lea rax, [rsi + 0x1fddd248]
    rax = t108;

    // 0x142842abb: mov rdi, rax
    rdi = v5123;

    // 0x142842abe: sub rax, rcx
    rax = t109;

    // 0x142842acb: mov r8, rsi
    r8 = v5101;

    // 0x142842ace: and r8, r14
    r8 = t110;

    // 0x142842ad1: and rdi, r14
    rdi = t111;

    // 0x142842ad4: mov rcx, rsi
    rcx = v5101;

    // 0x142842ad7: shr rcx, 0x23
    rcx = t112;

    // 0x142842adb: shr rsi, 0x22
    rsi = t113;

    // 0x142842adf: and esi, 0xa5c3394
    rsi = t114;

    // 0x142842ae5: and rax, r14
    rax = t115;

    // 0x142842aed: seta bl
    rbx = t116;

    // 0x142842af0: or ebx, esi
    rbx = t117;

    // 0x142842af5: adc ecx, 0
    rcx = t118;

    // 0x142842af8: sub ecx, ebx
    rcx = t119;

    // 0x142842afa: add ecx, 0x52e19ca
    rcx = t120;

    // 0x142842b00: shl rcx, 0x23
    rcx = t121;

    // 0x142842b04: or rcx, rax
    rcx = t122;

    // 0x142842b07: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2805;

    // 0x142842b0b: sub rsi, rcx
    rsi = t123;

    // 0x142842b0e: mov rax, rsi
    rax = v5260;

    // 0x142842b11: imul rax, qword ptr [rbp - 0x38]
    rax = t124;

    // 0x142842b16: add rcx, rax
    rcx = t125;

    // 0x142842b19: mov r8, qword ptr [rbp - 0x20]
    r8 = v4057;

    // 0x142842b1d: or r8, qword ptr [rbp - 0x28]
    r8 = v3877;

    // 0x142842b32: imul rdi, qword ptr [rbp - 0x30]
    rdi = t126;

    // 0x142842b37: sub rdi, rcx
    rdi = t127;

    // 0x142842b3e: add rax, rdi
    rax = v5270;

    // 0x142842b41: sub rsi, rax
    rsi = t128;

    // 0x142842b44: mov r8, qword ptr [rbp - 0x58]
    r8 = v2999;

    // 0x142842b48: sub r8, rcx
    r8 = t129;

    // 0x142842b4b: lea rax, [rcx + rdi]
    rax = v5274;

    // 0x142842b4f: sub r8, rdi
    r8 = v5345;

    // 0x142842b52: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4466;

    // 0x142842b56: or rdi, qword ptr [rbp - 0x90]
    rdi = v4438;

    // 0x142842b61: mov rcx, rsi
    rcx = v5335;

    // 0x142842b68: add rax, rcx
    rax = v5353;

    // 0x142842b6b: sub r8, rcx
    r8 = v5355;

    // 0x142842b6e: sub rsi, rcx
    rsi = v5335;

    // 0x142842b71: mov r12, qword ptr [rbp - 0x88]
    r12 = v4814;

    // 0x142842b7c: add rax, r8
    rax = v5389;

    // 0x142842b7f: mov rcx, rsi
    rcx = v5405;

    // 0x142842b82: sub rcx, r8
    rcx = v5427;

    // 0x142842b89: add rcx, rax
    rcx = v5419;

    // 0x142842b96: add rdx, rax
    rdx = t130;

    // 0x142842b99: add rdx, -0xd9114
    rdx = t131;

    // 0x142842ba4: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x142842bb4: mov r13, r15
    r13 = v4844;

    // 0x142842bba: mov r8, r15
    r8 = v4844;

    // 0x142842bbd: mov rsi, r15
    rsi = v4844;

    // 0x142842bce: mov rax, r9
    rax = v5531;

    // 0x142842bdc: add rax, r11
    rax = v5544;

    // 0x142842be6: mov rcx, r10
    rcx = v5556;

    // 0x142842bed: add rcx, rax
    rcx = v5548;

    // 0x142842c0d: add rdx, rdx
    rdx = v5595;

    // 0x142842c1a: add rcx, rbx
    rcx = v5610;

    // 0x142842c1d: mov r15, rcx
    r15 = v5612;

    // 0x142842c20: sub rcx, rdx
    rcx = v5612;

    // 0x142842c26: mov rdx, rdi
    rdx = v5586;

    // 0x142842cc0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3666;

    // 0x142842cc4: mov rax, rsi
    rax = v5874;

    // 0x142842cc7: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3877;

    // 0x142842ccb: or rax, rdi
    rax = v5876;

    // 0x142842cce: or rax, r12
    rax = v5880;

    // 0x142842cd1: or rax, qword ptr [rbp - 0x10]
    rax = v5887;

    // 0x142842cd5: mov r8, qword ptr [rbp - 0x40]
    r8 = v4940;

    // 0x142842cd9: mov rcx, r8
    rcx = v5901;

    // 0x142842cdc: mov r9, qword ptr [rbp - 0x20]
    r9 = v4057;

    // 0x142842ce0: or rcx, r9
    rcx = v5905;

    // 0x142842ce3: or rcx, rax
    rcx = v5894;

    // 0x142842ce6: mov rax, qword ptr [rbp - 0x68]
    rax = v2944;

    // 0x142842cea: sub rax, rdx
    rax = t132;

    // 0x142842ced: imul rax, rcx
    rax = t133;

    // 0x142842cf1: mov r10, rcx
    r10 = v5914;

    // 0x142842cf4: add rax, rdx
    rax = t134;

    // 0x142842cf7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x142842d11: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2818;

    // 0x142842d15: sub rcx, rax
    rcx = t135;

    // 0x142842d18: mov r11, rax
    r11 = v5967;

    // 0x142842d29: add rcx, rax
    rcx = t136;

    // 0x142842d2c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3025;

    // 0x142842d30: sub rdx, r11
    rdx = t137;

    // 0x142842d33: add rdx, rax
    rdx = t138;

    // 0x142842d3a: imul r10, rcx
    r10 = t139;

    // 0x142842d42: mov r13, rsi
    r13 = v5874;

    // 0x142842d45: imul r13, rdx
    r13 = t140;

    // 0x142842d49: sub rcx, r13
    rcx = t141;

    // 0x142842d4c: mov r12, qword ptr [rbp - 0x50]
    r12 = v5284;

    // 0x142842d58: mov rax, qword ptr [rbp - 0x30]
    rax = v3012;

    // 0x142842d6e: add rcx, rax
    rcx = v6083;

    // 0x142842d7f: imul r14, rax
    r14 = t142;

    // 0x142842d91: mov rax, qword ptr [rbp - 0xc0]
    rax = v3549;

    // 0x142842d98: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4086;

    // 0x142842d9f: sub rdx, rax
    rdx = t143;

    // 0x142842dac: add rcx, rdx
    rcx = t144;

    // 0x142842daf: mov rdx, r9
    rdx = v5905;

    // 0x142842db6: add rcx, rax
    rcx = v6126;

    // 0x142842dc3: sub r12, rcx
    r12 = t145;

    // 0x142842dce: mov rax, qword ptr [rbp - 0xb0]
    rax = v4535;

    // 0x142842dd5: sub rax, rcx
    rax = t146;

    // 0x142842dd8: sub rax, r12
    rax = v6178;

    // 0x142842de5: add r9, rax
    r9 = t147;

    // 0x142842df1: mov rax, qword ptr [rbp - 0x48]
    rax = v4998;

    // 0x142842df5: sub rax, rcx
    rax = t148;

    // 0x142842df8: sub rax, r12
    rax = v6221;

    // 0x142842dfb: sub rax, r9
    rax = v6229;

    // 0x142842e08: add r9, rax
    r9 = t149;

    // 0x142842e0b: mov r15, r9
    r15 = v6247;

    // 0x142842e0e: mov rax, rsi
    rax = v5874;

    // 0x142842e1b: imul rax, r9
    rax = t150;

    // 0x142842e29: add rbx, rax
    rbx = t151;

    // 0x142842e30: sub rax, rbx
    rax = v6261;

    // 0x142842e3d: add r11, rax
    r11 = t152;

    // 0x142842e4c: sub rax, r11
    rax = v6279;

    // 0x142842e59: add rdx, rax
    rdx = t153;

    // 0x142842e5c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5365;

    // 0x142842e68: sub rax, rdx
    rax = v6316;

    // 0x142842e75: add rdx, rax
    rdx = t154;

    // 0x142842e78: mov r9, qword ptr [rbp - 0x88]
    r9 = v4814;

    // 0x142842e83: sub rax, rdx
    rax = v6351;

    // 0x142842e90: add rax, r15
    rax = t155;

    // 0x142842e9b: mov rax, r8
    rax = v5901;

    // 0x142842e9e: or rax, r9
    rax = v6369;

    // 0x142842ea1: add r14, r10
    r14 = v6116;

    // 0x142842ea8: mov r9, rdi
    r9 = v6334;

    // 0x142842eab: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6095;

    // 0x142842eaf: add rdi, r14
    rdi = v6431;

    // 0x142842eb2: sub r10, r14
    r10 = v6122;

    // 0x142842eb9: add r10, rdi
    r10 = v6433;

    // 0x142842ebc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x142842ed5: mov r10, qword ptr [rbp - 0x68]
    r10 = v6037;

    // 0x142842ed9: add r10, r8
    r10 = t156;

    // 0x142842ee3: or rax, r9
    rax = v6429;

    // 0x142842ee6: mov r10, qword ptr [rbp - 0x78]
    r10 = v6018;

    // 0x142842eea: sub r10, r13
    r10 = t157;

    // 0x142842eed: mov r9, qword ptr [rbp - 0x80]
    r9 = v6068;

    // 0x142842ef1: sub r10, r9
    r10 = v6514;

    // 0x142842ef8: add r13, r8
    r13 = t158;

    // 0x142842efb: add r13, r9
    r13 = v6536;

    // 0x142842efe: add r13, r10
    r13 = v6544;

    // 0x142842f08: add rcx, qword ptr [rbp - 0x98]
    rcx = t159;

    // 0x142842f0f: add rcx, r12
    rcx = v6571;

    // 0x142842f12: add rcx, qword ptr [rbp - 0x30]
    rcx = v6579;

    // 0x142842f20: add rax, rcx
    rax = t160;

    // 0x142842f23: add rax, qword ptr [rbp - 0x28]
    rax = v6597;

    // 0x142842f2e: mov r12, rdi
    r12 = v6461;

    // 0x142842f3b: imul rsi, rax
    rsi = t161;

    // 0x142842f3f: add rsi, qword ptr [rbp - 0xc8]
    rsi = t162;

    // 0x142842f46: add rsi, rbx
    rsi = v6632;

    // 0x142842f49: add rsi, r11
    rsi = v6640;

    // 0x142842f4c: add rsi, qword ptr [rbp - 0x20]
    rsi = v6648;

    // 0x142842f50: add rsi, rdx
    rsi = v6656;

    // 0x142842f53: add rsi, qword ptr [rbp - 0x38]
    rsi = v6664;

    // 0x142842f61: add rax, rsi
    rax = t163;

    // 0x142842f64: add rax, qword ptr [rbp - 0x58]
    rax = t164;

    // 0x142842f6f: pop rbp
    rbp = v2057;

    // 0x1403ae55e: mov rsp, r12
    rsp = v6624;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5441;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5937;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6453;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6486;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6552;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v6780;

    // 0x14001603c: mov rax, rcx
    rax = v6724;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v6724;

    // 0x140016056: imul r10, r9
    r10 = t165;

    // 0x14001605a: mov rbx, r10
    rbx = v6868;

    // 0x14001605d: shr rbx, 0x20
    rbx = t166;

    // 0x140016061: mov rcx, r10
    rcx = v6868;

    // 0x140016064: shr rcx, 0x3c
    rcx = t167;

    // 0x140016068: shr rbx, cl
    rbx = t168;

    // 0x14001606b: xor rbx, r10
    rbx = t169;

    // 0x14001606e: imul rbx, r9
    rbx = t170;

    // 0x140016072: xor rbx, rax
    rbx = t171;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t172;

    // 0x140016099: xor rdi, rax
    rdi = t173;

    // 0x14001609c: xor rdi, rcx
    rdi = t174;

    // 0x14001609f: imul rbx, rdx
    rbx = t175;

    // 0x1400160aa: sub rax, rbx
    rax = t176;

    // 0x1400160ad: mov rcx, rdi
    rcx = v6943;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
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
    *(uint8_t*)0x7fff001fee97 = t191;
    *(uint8_t*)0x7fff001fee96 = t192;
    *(uint8_t*)0x7fff001fee95 = t193;
    *(uint8_t*)0x7fff001fee94 = t194;
    *(uint8_t*)0x7fff001fee93 = t195;
    *(uint8_t*)0x7fff001fee92 = t196;
    *(uint8_t*)0x7fff001fee91 = t197;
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
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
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
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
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
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t226;
    *(uint8_t*)0x7fff001fef46 = t227;
    *(uint8_t*)0x7fff001fef45 = t228;
    *(uint8_t*)0x7fff001fef44 = t229;
    *(uint8_t*)0x7fff001fef43 = t230;
    *(uint8_t*)0x7fff001fef42 = t231;
    *(uint8_t*)0x7fff001fef41 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t247;
    *(uint8_t*)0x7fff001fef9e = t248;
    *(uint8_t*)0x7fff001fef9d = t249;
    *(uint8_t*)0x7fff001fef9c = t250;
    *(uint8_t*)0x7fff001fef9b = t251;
    *(uint8_t*)0x7fff001fef9a = t252;
    *(uint8_t*)0x7fff001fef99 = t253;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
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

    // 0x1403d578c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aa08a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aa08b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428422fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14284230a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0xcf;
    *(uint8_t*)0x7fff001fed9d = 0xd7;
    *(uint8_t*)0x7fff001fed9c = 0x65;
    *(uint8_t*)0x7fff001fed9b = 0x50;
    *(uint8_t*)0x7fff001fed9a = 0x56;
    *(uint8_t*)0x7fff001fed99 = 0x68;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x142842316: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x142842322: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t268;
    *(uint8_t*)0x7fff001fedb6 = t269;
    *(uint8_t*)0x7fff001fedb5 = t270;
    *(uint8_t*)0x7fff001fedb4 = t271;
    *(uint8_t*)0x7fff001fedb3 = t272;
    *(uint8_t*)0x7fff001fedb2 = t273;
    *(uint8_t*)0x7fff001fedb1 = t274;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x142842344: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa1a1da5ae945e632;

    // 0x14284236b: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe8efba733eaad7e4;

    // 0x14284239f: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xe166f8ba1cc379c8;

    // 0x1428423a7: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t275;
    *(uint8_t*)0x7fff001fedce = t276;
    *(uint8_t*)0x7fff001fedcd = t277;
    *(uint8_t*)0x7fff001fedcc = t278;
    *(uint8_t*)0x7fff001fedcb = t279;
    *(uint8_t*)0x7fff001fedca = t280;
    *(uint8_t*)0x7fff001fedc9 = t281;
    *(uint64_t*)0x7fff001fedc8 = v2944;

    // 0x1428423ae: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2957;

    // 0x1428423c2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t282;
    *(uint8_t*)0x7fff001fede6 = t283;
    *(uint8_t*)0x7fff001fede5 = t284;
    *(uint8_t*)0x7fff001fede4 = t285;
    *(uint8_t*)0x7fff001fede3 = t286;
    *(uint8_t*)0x7fff001fede2 = t287;
    *(uint8_t*)0x7fff001fede1 = t288;
    *(uint64_t*)0x7fff001fede0 = v2980;

    // 0x1428423e6: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v2999;

    // 0x1428423f2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t296;
    *(uint8_t*)0x7fff001fee06 = t297;
    *(uint8_t*)0x7fff001fee05 = t298;
    *(uint8_t*)0x7fff001fee04 = t299;
    *(uint8_t*)0x7fff001fee03 = t300;
    *(uint8_t*)0x7fff001fee02 = t301;
    *(uint8_t*)0x7fff001fee01 = t302;
    *(uint64_t*)0x7fff001fee00 = v3012;

    // 0x1428423fe: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t303;
    *(uint8_t*)0x7fff001fedbe = t304;
    *(uint8_t*)0x7fff001fedbd = t305;
    *(uint8_t*)0x7fff001fedbc = t306;
    *(uint8_t*)0x7fff001fedbb = t307;
    *(uint8_t*)0x7fff001fedba = t308;
    *(uint8_t*)0x7fff001fedb9 = t309;
    *(uint64_t*)0x7fff001fedb8 = v3025;

    // 0x14284240c: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2993;

    // 0x142842447: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2866;

    // 0x142842452: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xc2;
    *(uint8_t*)0x7fff001fed8e = 0x14;
    *(uint8_t*)0x7fff001fed8d = 0xa7;
    *(uint8_t*)0x7fff001fed8c = 0x36;
    *(uint8_t*)0x7fff001fed8b = 0x20;
    *(uint8_t*)0x7fff001fed8a = 0x6a;
    *(uint8_t*)0x7fff001fed89 = 0xca;
    *(uint64_t*)0x7fff001fed88 = v3147;

    // 0x142842463: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v2831;

    // 0x14284248e: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2995;

    // 0x1428424c2: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3292;

    // 0x14284259c: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t310;
    *(uint8_t*)0x7fff001fed76 = t311;
    *(uint8_t*)0x7fff001fed75 = t312;
    *(uint8_t*)0x7fff001fed74 = t313;
    *(uint8_t*)0x7fff001fed73 = t314;
    *(uint8_t*)0x7fff001fed72 = t315;
    *(uint8_t*)0x7fff001fed71 = t316;
    *(uint64_t*)0x7fff001fed70 = v3549;

    // 0x1428425f1: cmp r14, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x1428425fd: and esi, ebx
    *(bytes<0>*)<sym> = t318;

    // 0x1428425ff: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t319;
    *(uint8_t*)0x7fff001fedfe = t320;
    *(uint8_t*)0x7fff001fedfd = t321;
    *(uint8_t*)0x7fff001fedfc = t322;
    *(uint8_t*)0x7fff001fedfb = t323;
    *(uint8_t*)0x7fff001fedfa = t324;
    *(uint8_t*)0x7fff001fedf9 = t325;
    *(uint64_t*)0x7fff001fedf8 = v3666;

    // 0x1428426b5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3877;

    // 0x1428426eb: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142842712: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x865775f7550ee6f8;

    // 0x142842746: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4057;

    // 0x142842754: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x58;
    *(uint8_t*)0x7fff001fed7e = 0x29;
    *(uint8_t*)0x7fff001fed7d = 0x2d;
    *(uint8_t*)0x7fff001fed7c = 0x7e;
    *(uint8_t*)0x7fff001fed7b = 0x10;
    *(uint8_t*)0x7fff001fed7a = 0xf0;
    *(uint8_t*)0x7fff001fed79 = 0xb1;
    *(uint64_t*)0x7fff001fed78 = v4086;

    // 0x142842885: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4438;

    // 0x1428428a0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4466;

    // 0x1428428d0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t326;
    *(uint8_t*)0x7fff001fed86 = t327;
    *(uint8_t*)0x7fff001fed85 = t328;
    *(uint8_t*)0x7fff001fed84 = t329;
    *(uint8_t*)0x7fff001fed83 = t330;
    *(uint8_t*)0x7fff001fed82 = t331;
    *(uint8_t*)0x7fff001fed81 = t332;
    *(uint64_t*)0x7fff001fed80 = v4535;

    // 0x1428428dd: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t333;
    *(uint8_t*)0x7fff001fed96 = t334;
    *(uint8_t*)0x7fff001fed95 = t335;
    *(uint8_t*)0x7fff001fed94 = t336;
    *(uint8_t*)0x7fff001fed93 = t337;
    *(uint8_t*)0x7fff001fed92 = t338;
    *(uint8_t*)0x7fff001fed91 = t339;
    *(uint64_t*)0x7fff001fed90 = v4420;

    // 0x1428429c1: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4814;

    // 0x142842a0f: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4884;

    // 0x142842a2a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x35af1a00fdced40a;

    // 0x142842a6a: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xaf;
    *(uint8_t*)0x7fff001fedee = 0x35;
    *(uint8_t*)0x7fff001feded = 0x5a;
    *(uint8_t*)0x7fff001fedec = 0xf1;
    *(uint8_t*)0x7fff001fedeb = 0x69;
    *(uint8_t*)0x7fff001fedea = 0x7a;
    *(uint8_t*)0x7fff001fede9 = 0x8a;
    *(uint64_t*)0x7fff001fede8 = v4998;

    // 0x142842a9f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4940;

    // 0x142842aaa: mov ecx, esi
    *(bytes<0>*)<sym> = t340;

    // 0x142842aac: and ecx, 0x1fddd248
    *(bytes<0>*)<sym> = t341;

    // 0x142842ab2: add ecx, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x142842adf: and esi, 0xa5c3394
    *(bytes<0>*)<sym> = t343;

    // 0x142842aea: cmp rax, rdi
    *(bytes<0>*)<sym> = t344;

    // 0x142842af0: or ebx, esi
    *(bytes<0>*)<sym> = t345;

    // 0x142842af2: cmp rdi, r8
    *(bytes<0>*)<sym> = t346;

    // 0x142842af5: adc ecx, 0
    *(bytes<0>*)<sym> = t347;

    // 0x142842af8: sub ecx, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x142842afa: add ecx, 0x52e19ca
    *(bytes<0>*)<sym> = t349;

    // 0x142842b21: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5284;

    // 0x142842b5d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5365;

    // 0x142842ba0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t350;
    *(uint8_t*)0x7fff001fedde = t351;
    *(uint8_t*)0x7fff001feddd = t352;
    *(uint8_t*)0x7fff001feddc = t353;
    *(uint8_t*)0x7fff001feddb = t354;
    *(uint8_t*)0x7fff001fedda = t355;
    *(uint8_t*)0x7fff001fedd9 = t356;
    *(uint64_t*)0x7fff001fedd8 = v5459;

    // 0x142842ba8: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t350;
    *(uint8_t*)0x7fff001fee46 = t351;
    *(uint8_t*)0x7fff001fee45 = t352;
    *(uint8_t*)0x7fff001fee44 = t353;
    *(uint8_t*)0x7fff001fee43 = t354;
    *(uint8_t*)0x7fff001fee42 = t355;
    *(uint8_t*)0x7fff001fee41 = t356;
    *(uint64_t*)0x7fff001fee40 = v5459;

    // 0x142842bab: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
    *(uint64_t*)0x7fff001fee48 = v5441;

    // 0x142842c4e: cmp r11, rax
    *(bytes<0>*)<sym> = v5544;

    // 0x142842c78: cmp rdi, rax
    *(bytes<0>*)<sym> = v5586;

    // 0x142842c9c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142842cae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142842cfb: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
    *(uint64_t*)0x7fff001fee70 = v5937;

    // 0x142842d1b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x89;
    *(uint8_t*)0x7fff001fee2e = 0x66;
    *(uint8_t*)0x7fff001fee2d = 0x1c;
    *(uint8_t*)0x7fff001fee2c = 0xd7;
    *(uint8_t*)0x7fff001fee2b = 0xd4;
    *(uint8_t*)0x7fff001fee2a = 0x9d;
    *(uint8_t*)0x7fff001fee29 = 0xd;
    *(uint64_t*)0x7fff001fee28 = v5967;

    // 0x142842d36: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t371;
    *(uint8_t*)0x7fff001fedbe = t372;
    *(uint8_t*)0x7fff001fedbd = t373;
    *(uint8_t*)0x7fff001fedbc = t374;
    *(uint8_t*)0x7fff001fedbb = t375;
    *(uint8_t*)0x7fff001fedba = t376;
    *(uint8_t*)0x7fff001fedb9 = t377;
    *(uint64_t*)0x7fff001fedb8 = v6018;

    // 0x142842d3e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t378;
    *(uint8_t*)0x7fff001fedce = t379;
    *(uint8_t*)0x7fff001fedcd = t380;
    *(uint8_t*)0x7fff001fedcc = t381;
    *(uint8_t*)0x7fff001fedcb = t382;
    *(uint8_t*)0x7fff001fedca = t383;
    *(uint8_t*)0x7fff001fedc9 = t384;
    *(uint64_t*)0x7fff001fedc8 = v6037;

    // 0x142842d54: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6068;

    // 0x142842d71: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t385;
    *(uint8_t*)0x7fff001fedd6 = t386;
    *(uint8_t*)0x7fff001fedd5 = t387;
    *(uint8_t*)0x7fff001fedd4 = t388;
    *(uint8_t*)0x7fff001fedd3 = t389;
    *(uint8_t*)0x7fff001fedd2 = t390;
    *(uint8_t*)0x7fff001fedd1 = t391;
    *(uint64_t*)0x7fff001fedd0 = v6095;

    // 0x142842ded: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6204;

    // 0x142842e48: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6301;

    // 0x142842e64: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6336;

    // 0x142842e97: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6393;

    // 0x142842ec0: mov qword ptr [rdi + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v6453;

    // 0x142842edc: mov qword ptr [rdi + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
    *(uint64_t*)0x7fff001fef98 = v6486;

    // 0x142842f01: mov qword ptr [rdi + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v6552;

    // 0x142842f27: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t413;
    *(uint8_t*)0x7fff001fefde = t414;
    *(uint8_t*)0x7fff001fefdd = t415;
    *(uint8_t*)0x7fff001fefdc = t416;
    *(uint8_t*)0x7fff001fefdb = t417;
    *(uint8_t*)0x7fff001fefda = t418;
    *(uint8_t*)0x7fff001fefd9 = t419;
    *(uint64_t*)0x7fff001fefd8 = v6605;

    // 0x1403ae561: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae566;

    // 0x1403ae56e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae572;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t420;
    *(uint8_t*)0x7fff001feff6 = t421;
    *(uint8_t*)0x7fff001feff5 = t422;
    *(uint8_t*)0x7fff001feff4 = t423;
    *(uint8_t*)0x7fff001feff3 = t424;
    *(uint8_t*)0x7fff001feff2 = t425;
    *(uint8_t*)0x7fff001feff1 = t426;
    *(uint64_t*)0x7fff001feff0 = v6736;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t427;
    *(uint8_t*)0x7fff001fefee = t428;
    *(uint8_t*)0x7fff001fefed = t429;
    *(uint8_t*)0x7fff001fefec = t430;
    *(uint8_t*)0x7fff001fefeb = t431;
    *(uint8_t*)0x7fff001fefea = t432;
    *(uint8_t*)0x7fff001fefe9 = t433;
    *(uint64_t*)0x7fff001fefe8 = v6744;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t434;
    *(uint8_t*)0x7fff001fefe6 = t435;
    *(uint8_t*)0x7fff001fefe5 = t436;
    *(uint8_t*)0x7fff001fefe4 = t437;
    *(uint8_t*)0x7fff001fefe3 = t438;
    *(uint8_t*)0x7fff001fefe2 = t439;
    *(uint8_t*)0x7fff001fefe1 = t440;
    *(uint64_t*)0x7fff001fefe0 = v6776;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t441;
    *(uint8_t*)0x7fff001fefde = t442;
    *(uint8_t*)0x7fff001fefdd = t443;
    *(uint8_t*)0x7fff001fefdc = t444;
    *(uint8_t*)0x7fff001fefdb = t445;
    *(uint8_t*)0x7fff001fefda = t446;
    *(uint8_t*)0x7fff001fefd9 = t447;
    *(uint64_t*)0x7fff001fefd8 = v6774;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0b7 = t448;
    *(uint8_t*)0x7fff001ff0b6 = t449;
    *(uint8_t*)0x7fff001ff0b5 = t450;
    *(uint8_t*)0x7fff001ff0b4 = t451;
    *(uint8_t*)0x7fff001ff0b3 = t452;
    *(uint8_t*)0x7fff001ff0b2 = t453;
    *(uint8_t*)0x7fff001ff0b1 = t454;
    *(uint64_t*)0x7fff001ff0b0 = v6730;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xea12d881785c11df: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t455;
    *(uint8_t*)0xea12d881785c11df = t455;

    // 0xea12d881785c11e1: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t456;
    *(uint8_t*)0xea12d881785c11df = t456;

    // 0xea12d881785c11e3: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t457;
    *(uint8_t*)0xea12d881785c11df = t457;

    // 0xea12d881785c11e5: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t458;
    *(uint8_t*)0xea12d881785c11df = t458;

    // 0xea12d881785c11e7: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t459;
    *(uint8_t*)0xea12d881785c11df = t459;

    // 0xea12d881785c11e9: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t460;
    *(uint8_t*)0xea12d881785c11df = t460;

    // 0xea12d881785c11eb: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t461;
    *(uint8_t*)0xea12d881785c11df = t461;

    // 0xea12d881785c11ed: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t462;
    *(uint8_t*)0xea12d881785c11df = t462;

    // 0xea12d881785c11ef: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t463;
    *(uint8_t*)0xea12d881785c11df = t463;

    // 0xea12d881785c11f1: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t464;
    *(uint8_t*)0xea12d881785c11df = t464;

    // 0xea12d881785c11f3: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t465;
    *(uint8_t*)0xea12d881785c11df = t465;

    // 0xea12d881785c11f5: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t466;
    *(uint8_t*)0xea12d881785c11df = t466;

    // 0xea12d881785c11f7: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t467;
    *(uint8_t*)0xea12d881785c11df = t467;

    // 0xea12d881785c11f9: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t468;
    *(uint8_t*)0xea12d881785c11df = t468;

    // 0xea12d881785c11fb: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t469;
    *(uint8_t*)0xea12d881785c11df = t469;

    // 0xea12d881785c11fd: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t470;
    *(uint8_t*)0xea12d881785c11df = t470;

    // 0xea12d881785c11ff: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t471;
    *(uint8_t*)0xea12d881785c11df = t471;

    // 0xea12d881785c1201: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t472;
    *(uint8_t*)0xea12d881785c11df = t472;

    // 0xea12d881785c1203: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t473;
    *(uint8_t*)0xea12d881785c11df = t473;

    // 0xea12d881785c1205: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t474;
    *(uint8_t*)0xea12d881785c11df = t474;

    // 0xea12d881785c1207: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t475;
    *(uint8_t*)0xea12d881785c11df = t475;

    // 0xea12d881785c1209: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t476;
    *(uint8_t*)0xea12d881785c11df = t476;

    // 0xea12d881785c120b: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t477;
    *(uint8_t*)0xea12d881785c11df = t477;

    // 0xea12d881785c120d: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t478;
    *(uint8_t*)0xea12d881785c11df = t478;

    // 0xea12d881785c120f: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t479;
    *(uint8_t*)0xea12d881785c11df = t479;

    // 0xea12d881785c1211: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t480;
    *(uint8_t*)0xea12d881785c11df = t480;

    // 0xea12d881785c1213: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t481;
    *(uint8_t*)0xea12d881785c11df = t481;

    // 0xea12d881785c1215: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t482;
    *(uint8_t*)0xea12d881785c11df = t482;

    // 0xea12d881785c1217: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t483;
    *(uint8_t*)0xea12d881785c11df = t483;

    // 0xea12d881785c1219: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t484;
    *(uint8_t*)0xea12d881785c11df = t484;

    // 0xea12d881785c121b: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t485;
    *(uint8_t*)0xea12d881785c11df = t485;

    // 0xea12d881785c121d: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t486;
    *(uint8_t*)0xea12d881785c11df = t486;

    // 0xea12d881785c121f: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t487;
    *(uint8_t*)0xea12d881785c11df = t487;

    // 0xea12d881785c1221: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t488;
    *(uint8_t*)0xea12d881785c11df = t488;

    // 0xea12d881785c1223: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t489;
    *(uint8_t*)0xea12d881785c11df = t489;

    // 0xea12d881785c1225: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t490;
    *(uint8_t*)0xea12d881785c11df = t490;

    // 0xea12d881785c1227: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t491;
    *(uint8_t*)0xea12d881785c11df = t491;

    // 0xea12d881785c1229: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t492;
    *(uint8_t*)0xea12d881785c11df = t492;

    // 0xea12d881785c122b: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t493;
    *(uint8_t*)0xea12d881785c11df = t493;

    // 0xea12d881785c122d: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t494;
    *(uint8_t*)0xea12d881785c11df = t494;

    // 0xea12d881785c122f: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t495;
    *(uint8_t*)0xea12d881785c11df = t495;

    // 0xea12d881785c1231: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t496;
    *(uint8_t*)0xea12d881785c11df = t496;

    // 0xea12d881785c1233: add byte ptr [rax], al
    *(uint8_t*)0xea12d881785c11df = t497;
    *(uint8_t*)0xea12d881785c11df = t497;
```
