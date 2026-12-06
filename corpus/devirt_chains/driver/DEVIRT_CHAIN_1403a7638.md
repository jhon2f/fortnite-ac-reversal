# Devirtualized pseudocode — chain driver_1403a7638

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a7638` |
| seed | `0xbfea52fee46922e5` |
| insns_emulated | `2982` |
| expected_insns | `977` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x68b8593b3d2b6338` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 5049 |
| stmts after lifting | 2246 |
| constant-only writes before fold | 1192 |
| constant-only writes after fold  | 1192 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 560 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.14 |

## Final register state (meta.final_regs)

```
   rax = 0x598286230c4c21a0
   rcx = 0xed06cddff31ffb24
   rdx = 0x68b8593b3d2b5440
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x68b8593b3d2b633a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = (v2797 + 0x38)
    t3 = (v2876 >> 0x25)
    t4 = (v2904 & v2889)
    t5 = zext<?>(v2921)
    t6 = (v2922 << 0x25)
    t7 = (v2906 - v2853)
    t8 = (v2937 + v2930)
    t9 = (v2955 ^ v2953)
   t10 = (v2957 * v2953)
   t11 = (v2968 >> 0x3c)
   t12 = (v2977 >> 0x20)
   t13 = (v2979 >> (zext<64>(extract<7:0>(v2970)) & 0x3f))
   t14 = (v2986 ^ v2964)
   t15 = (v3004 ^ v3002)
   t16 = (v3008 * v3002)
   t17 = (v3019 >> 0x3c)
   t18 = (v3028 >> 0x20)
   t19 = (v3030 >> (zext<64>(extract<7:0>(v3021)) & 0x3f))
   t20 = (v3000 * v2953)
   t21 = (v3037 ^ v3015)
   t22 = (v3048 * v3002)
   t23 = (v3055 ^ v3044)
   t24 = (v3066 ^ v3059)
   t25 = concat(0x0, ((v3080 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3095)
   t27 = (v3107 ^ v3105)
   t28 = (v3120 * v3105)
   t29 = (v3131 >> 0x3c)
   t30 = (v3140 >> 0x20)
   t31 = (v3142 >> (zext<64>(extract<7:0>(v3133)) & 0x3f))
   t32 = (v3149 ^ v3127)
   t33 = (v3156 * v3105)
   t34 = (v3163 ^ v3044)
   t35 = (v3187 ^ v3167)
   t36 = concat(0x0, ((v3201 == 1) ? 0x1 : 0x0))
   t37 = (v3218 ^ v3216)
   t38 = (v3220 * v3216)
   t39 = (v3231 >> 0x3c)
   t40 = (v3240 >> 0x20)
   t41 = (v3242 >> (zext<64>(extract<7:0>(v3233)) & 0x3f))
   t42 = (v3249 ^ v3227)
   t43 = (v3256 * v3216)
   t44 = zext<?>(v3267)
   t45 = concat(extract<63:8>(v3268), (((v3201 == 1) ? 0x1 : 0x0) & ((v3080 == 1) ? 0x1 : 0x0)))
   t46 = (v3263 ^ v3174)
   t47 = (v3284 ^ v3277)
   t48 = concat(0x0, ((v3291 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3316)
   t50 = zext<?>(v3319)
   t51 = (v2945 * v3320)
   t52 = (v3338 + v2863)
   t53 = concat(extract<63:8>(v3096), 0x0)
   t54 = (v4108 ^ v4104)
   t55 = (v4110 * v4104)
   t56 = (v4121 >> 0x3c)
   t57 = (v4130 >> 0x20)
   t58 = (v4132 >> (zext<64>(extract<7:0>(v4123)) & 0x3f))
   t59 = (v4139 ^ v4117)
   t60 = (v4155 ^ v4153)
   t61 = (v4159 * v4153)
   t62 = (v4170 >> 0x3c)
   t63 = (v4179 >> 0x20)
   t64 = (v4181 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
   t65 = (v4146 * v4104)
   t66 = (v4188 ^ v4166)
   t67 = (v4199 * v4153)
   t68 = (v4195 ^ v4206)
   t69 = concat(0x0, ((v4232 == 1) ? 0x1 : 0x0))
   t70 = (v4245 ^ v4243)
   t71 = (v4247 * v4243)
   t72 = (v4258 >> 0x3c)
   t73 = (v4267 >> 0x20)
   t74 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t75 = (v4276 ^ v4254)
   t76 = (v4283 * v4243)
   t77 = (v4290 ^ v4206)
   t78 = concat(0x0, ((v4329 == 1) ? 0x1 : 0x0))
   t79 = (v4346 ^ v4344)
   t80 = (v4348 * v4344)
   t81 = (v4359 >> 0x3c)
   t82 = (v4368 >> 0x20)
   t83 = (v4370 >> (zext<64>(extract<7:0>(v4361)) & 0x3f))
   t84 = (v4377 ^ v4355)
   t85 = (v4384 * v4344)
   t86 = (v4391 ^ v4301)
   t87 = concat(0x0, ((v4410 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4583)
   t89 = zext<?>(v4586)
   t90 = zext<?>(v4631)
   t91 = zext<?>(v4639)
   t92 = (v4809 * v4817)
   t93 = (v4819 + v4823)
   t94 = (v4869 * v4817)
   t95 = (v4877 + v4823)
   t96 = (v4518 >> 0x14)
   t97 = (v4960 * v4817)
   t98 = (v5019 + v4823)
   t99 = (v5089 * v4817)
  t100 = (v5097 + v4823)
  t101 = (v5156 * v4817)
  t102 = (v5183 + v4823)
  t103 = (v5229 * v4817)
  t104 = (v5237 + v4823)
  t105 = (v5257 * v4492)
  t106 = (v5259 + v5175)
  t107 = (v5356 * v5241)
  t108 = (v5374 + v5370)
  t109 = (v5470 ^ v5466)
  t110 = (v5472 * v5466)
  t111 = (v5483 >> 0x3c)
  t112 = (v5492 >> 0x20)
  t113 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
  t114 = (v5501 ^ v5479)
  t115 = (v5520 * v5466)
  t116 = (v5533 ^ v5531)
  t117 = (v5535 * v5531)
  t118 = (v5546 >> 0x3c)
  t119 = (v5555 >> 0x20)
  t120 = (v5557 >> (zext<64>(extract<7:0>(v5548)) & 0x3f))
  t121 = (v5573 ^ v5571)
  t122 = (v5575 * v5571)
  t123 = (v5586 >> 0x3c)
  t124 = (v5595 >> 0x20)
  t125 = (v5597 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
  t126 = (v5564 ^ v5542)
  t127 = (v5611 * v5531)
  t128 = (v5604 ^ v5582)
  t129 = (v5622 * v5571)
  t130 = (v5629 ^ v5527)
  t131 = (v5640 ^ v5633)
  t132 = (v5651 ^ v5649)
  t133 = (v5653 * v5649)
  t134 = (v5664 >> 0x3c)
  t135 = (v5673 >> 0x20)
  t136 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
  t137 = (v5682 ^ v5660)
  t138 = (v5689 * v5649)
  t139 = (v5696 ^ v5527)
  t140 = (v5707 ^ v5700)
  t141 = (v5618 ^ v5527)
  t142 = (v5751 + v5733)
  t143 = (v5709 | v5642)
  t144 = concat(0x0, ((v5773 == 1) ? 0x1 : 0x0))
  t145 = (v5468 ^ v5777)
  t146 = (v5779 * v5777)
  t147 = (v5790 >> 0x3c)
  t148 = (v5799 >> 0x20)
  t149 = (v5801 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
  t150 = (v5808 ^ v5786)
  t151 = (v5815 * v5777)
  t152 = (v5822 ^ v5527)
  t153 = concat(0x0, ((v5841 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5847)
  t155 = (v5753 * v5855)
  t156 = (v5903 - v5877)
  t157 = (v6014 - v6006)
  t158 = (v6024 + v6016)
  t159 = concat(extract<63:8>(v6016), 0x0)
  t160 = zext<?>(v6050)
  t161 = (v6148 - v6159)
  t162 = (v6177 ^ v6175)
  t163 = (v6179 * v6175)
  t164 = (v6190 >> 0x3c)
  t165 = (v6199 >> 0x20)
  t166 = (v6203 >> (zext<64>(extract<7:0>(v6192)) & 0x3f))
  t167 = (v6217 + v6167)
  t168 = (v6210 ^ v6201)
  t169 = (v6227 * v6175)
  t170 = (v6234 ^ v3044)
  t171 = zext<?>(v6254)
  t172 = (v6279 - v6277)
  t173 = (v6238 - v6159)
  t174 = (v6330 + v6322)
  t175 = zext<?>(v6342)
  t176 = (v6352 ^ v6350)
  t177 = (v6354 * v6350)
  t178 = (v6365 >> 0x3c)
  t179 = (v6374 >> 0x20)
  t180 = (v6376 >> (zext<64>(extract<7:0>(v6367)) & 0x3f))
  t181 = (v6383 ^ v6361)
  t182 = (v6397 * v6350)
  t183 = (v6404 ^ v4206)
  t184 = (v6415 - v6159)
  t185 = (v6466 + v6458)
  t186 = (v6277 + v4412)
  t187 = (v6500 + v6492)
  t188 = (v6522 & v6524)
  t189 = (v6526 + v6526)
  t190 = (v6524 + v6541)
  t191 = (v6543 - v6533)
  t192 = (v6545 & v6555)
  t193 = (v6564 >> 0x24)
  t194 = (v6524 >> 0x23)
  t195 = zext<?>(v6580)
  t196 = zext<?>(v6596)
  t197 = (v6547 & v6555)
  t198 = zext<?>(v6620)
  t199 = zext<?>(v6629)
  t200 = (v6630 << 0x24)
  t201 = (v6638 | v6605)
  t202 = (v6652 - v6645)
  t203 = (v6704 - v6645)
  t204 = (v6728 + v6720)
  t205 = (v6803 & v4518)
  t206 = (v6818 | v3196)
  t207 = (v6827 - v6811)
  t208 = (v6820 | v3075)
  t209 = concat(extract<63:8>(v6837), ((v6842 == 0) ? 0x1 : 0x0))
  t210 = concat(extract<63:8>(v6837), (((v6842 == 0) ? 0x1 : 0x0) | 0x1))
  t211 = zext<?>(v6878)
  t212 = (v6881 * v6829)
  t213 = (v6888 + v6811)
  t214 = (v6998 * v7000)
  t215 = (v7012 * v7014)
  t216 = (v7016 + v7002)
  t217 = (v7008 * v6996)
  t218 = (v7032 * v7014)
  t219 = (v7038 + v7028)
  t220 = (v7034 + v7028)
  t221 = (v7240 - v7238)
  t222 = (v7331 - v7333)
  t223 = (v5999 - v7349)
  t224 = (v7365 + v7357)
  t225 = (v7381 - v7349)
  t226 = (v6408 - v7349)
  t227 = (v7429 + v7421)
  t228 = (v7349 + v4412)
  t229 = (v7463 + v7455)
  t230 = (v7496 * v7498)
  t231 = (v7504 * v7498)
  t232 = (v7510 + v7506)
  t233 = (v7532 + v7524)
  t234 = (v7554 + v7546)
  t235 = (v7576 + v7568)
  t236 = (v7598 + v7590)
  t237 = (v7620 + v7612)
  t238 = (v7500 + v4479)
  t239 = (v7690 + v7682)
  t240 = (v7692 + v6514)
  t241 = (v7848 * v7846)
  t242 = (v7854 >> 0x20)
  t243 = (v7863 >> 0x3c)
  t244 = (v7856 >> (zext<64>(extract<7:0>(v7865)) & 0x3f))
  t245 = (v7872 ^ v7850)
  t246 = (v7879 * v7846)
  t247 = (v7886 ^ v7844)
  t248 = concat(extract<63:8>(v7784), vip_ctx_208)
  t249 = (v7901 * v7890)
  t250 = (v7907 ^ v7844)
  t251 = (v7909 ^ v7903)
  t252 = (v7923 * v7890)
  t253 = (v7929 - v7925)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = zext<?>(v2479)
  t339 = extract<63:56>(v2797)
  t340 = extract<55:48>(v2797)
  t341 = extract<47:40>(v2797)
  t342 = extract<39:32>(v2797)
  t343 = extract<31:24>(v2797)
  t344 = extract<23:16>(v2797)
  t345 = extract<15:8>(v2797)
  t346 = (v2906 - 0x38)
  t347 = (extract<31:0>(v2897) + zext<?>(v2915))
  t348 = extract<63:56>(v3075)
  t349 = extract<55:48>(v3075)
  t350 = extract<47:40>(v3075)
  t351 = extract<39:32>(v3075)
  t352 = extract<31:24>(v3075)
  t353 = extract<23:16>(v3075)
  t354 = extract<15:8>(v3075)
  t355 = extract<31:0>(v3093)
  t356 = extract<63:56>(v3006)
  t357 = extract<55:48>(v3006)
  t358 = extract<47:40>(v3006)
  t359 = extract<39:32>(v3006)
  t360 = extract<31:24>(v2794)
  t361 = extract<23:16>(v2794)
  t362 = extract<15:8>(v2794)
  t363 = extract<63:56>(v3044)
  t364 = extract<55:48>(v3044)
  t365 = extract<47:40>(v3044)
  t366 = extract<39:32>(v3044)
  t367 = extract<31:24>(v3044)
  t368 = extract<23:16>(v3044)
  t369 = extract<15:8>(v3044)
  t370 = extract<63:56>(v3196)
  t371 = extract<55:48>(v3196)
  t372 = extract<47:40>(v3196)
  t373 = extract<39:32>(v3196)
  t374 = extract<31:24>(v3196)
  t375 = extract<23:16>(v3196)
  t376 = extract<15:8>(v3196)
  t377 = extract<31:0>(v3214)
  t378 = extract<63:56>(v3286)
  t379 = extract<55:48>(v3286)
  t380 = extract<47:40>(v3286)
  t381 = extract<39:32>(v3286)
  t382 = extract<31:24>(v3286)
  t383 = extract<23:16>(v3286)
  t384 = extract<15:8>(v3286)
  t385 = extract<31:0>(v3306)
  t386 = (((v3201 == 1) ? 0x1 : 0x0) & ((v3080 == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v3315)
  t388 = (v3316 & extract<31:0>(v3306))
  t389 = extract<63:56>(v3320)
  t390 = extract<55:48>(v3320)
  t391 = extract<47:40>(v3320)
  t392 = extract<39:32>(v3320)
  t393 = extract<31:24>(v3319)
  t394 = extract<23:16>(v3319)
  t395 = extract<15:8>(v3319)
  t396 = (v4210 - v4217)
  t397 = ((v4232 == 1) ? 0x1 : 0x0)
  t398 = extract<31:0>(v4234)
  t399 = extract<63:56>(v4206)
  t400 = extract<55:48>(v4206)
  t401 = extract<47:40>(v4206)
  t402 = extract<39:32>(v4206)
  t403 = extract<31:24>(v4206)
  t404 = extract<23:16>(v4206)
  t405 = extract<15:8>(v4206)
  t406 = (v4294 - v4314)
  t407 = (v4395 - v4402)
  t408 = extract<63:56>(v4425)
  t409 = extract<55:48>(v4425)
  t410 = extract<47:40>(v4425)
  t411 = extract<39:32>(v4425)
  t412 = extract<31:24>(v4425)
  t413 = extract<23:16>(v4425)
  t414 = extract<15:8>(v4425)
  t415 = extract<63:56>(v4438)
  t416 = extract<55:48>(v4438)
  t417 = extract<47:40>(v4438)
  t418 = extract<39:32>(v4438)
  t419 = extract<31:24>(v4438)
  t420 = extract<23:16>(v4438)
  t421 = extract<15:8>(v4438)
  t422 = extract<63:56>(v4451)
  t423 = extract<55:48>(v4451)
  t424 = extract<47:40>(v4451)
  t425 = extract<39:32>(v4451)
  t426 = extract<31:24>(v4451)
  t427 = extract<23:16>(v4451)
  t428 = extract<15:8>(v4451)
  t429 = extract<63:56>(v4492)
  t430 = extract<55:48>(v4492)
  t431 = extract<47:40>(v4492)
  t432 = extract<39:32>(v4492)
  t433 = extract<31:24>(v4492)
  t434 = extract<23:16>(v4492)
  t435 = extract<15:8>(v4492)
  t436 = extract<63:56>(v4518)
  t437 = extract<55:48>(v4518)
  t438 = extract<47:40>(v4518)
  t439 = extract<39:32>(v4518)
  t440 = extract<31:24>(v4518)
  t441 = extract<23:16>(v4518)
  t442 = extract<15:8>(v4518)
  t443 = extract<63:56>(v4531)
  t444 = extract<55:48>(v4531)
  t445 = extract<47:40>(v4531)
  t446 = extract<39:32>(v4531)
  t447 = extract<31:24>(v4531)
  t448 = extract<23:16>(v4531)
  t449 = extract<15:8>(v4531)
  t450 = ((v4410 == 1) ? 0x1 : 0x0)
  t451 = extract<31:0>(v4565)
  t452 = (v4583 & extract<31:0>(v4331))
  t453 = (extract<31:0>(v3214) & extract<31:0>(v3306))
  t454 = extract<63:56>(v4837)
  t455 = extract<55:48>(v4837)
  t456 = extract<47:40>(v4837)
  t457 = extract<39:32>(v4837)
  t458 = extract<31:24>(v4837)
  t459 = extract<23:16>(v4837)
  t460 = extract<15:8>(v4837)
  t461 = extract<63:56>(v4910)
  t462 = extract<55:48>(v4910)
  t463 = extract<47:40>(v4910)
  t464 = extract<39:32>(v4910)
  t465 = extract<31:24>(v4910)
  t466 = extract<23:16>(v4910)
  t467 = extract<15:8>(v4910)
  t468 = extract<63:56>(v5263)
  t469 = extract<55:48>(v5263)
  t470 = extract<47:40>(v5263)
  t471 = extract<39:32>(v5263)
  t472 = extract<31:24>(v5263)
  t473 = extract<23:16>(v5263)
  t474 = extract<15:8>(v5263)
  t475 = extract<63:56>(v5733)
  t476 = extract<55:48>(v5733)
  t477 = extract<47:40>(v5733)
  t478 = extract<39:32>(v5733)
  t479 = extract<31:24>(v5733)
  t480 = extract<23:16>(v5733)
  t481 = extract<15:8>(v5733)
  t482 = (v5826 - v5833)
  t483 = (extract<31:0>(v5845) & extract<31:0>(v5775))
  t484 = extract<63:56>(v5848)
  t485 = extract<55:48>(v5848)
  t486 = extract<47:40>(v5848)
  t487 = extract<39:32>(v5848)
  t488 = extract<31:24>(v5847)
  t489 = extract<23:16>(v5847)
  t490 = extract<15:8>(v5847)
  t491 = extract<31:0>(v6043)
  t492 = (extract<31:0>(v6340) & extract<31:0>(v4565))
  t493 = (extract<31:0>(v6573) & 0xfe56cb9)
  t494 = (v6557 - v6541)
  t495 = (extract<31:0>(v6566) + zext<?>(v6590))
  t496 = (v6557 - v6605)
  t497 = (v6596 - (v6580 + zext<?>(v6614)))
  t498 = (v6620 + 0x7f2b65c)
  t499 = extract<63:56>(v6514)
  t500 = extract<55:48>(v6514)
  t501 = extract<47:40>(v6514)
  t502 = extract<39:32>(v6514)
  t503 = extract<31:24>(v6514)
  t504 = extract<23:16>(v6514)
  t505 = extract<15:8>(v6514)
  t506 = extract<63:56>(v6790)
  t507 = extract<55:48>(v6790)
  t508 = extract<47:40>(v6790)
  t509 = extract<39:32>(v6790)
  t510 = extract<31:24>(v6790)
  t511 = extract<23:16>(v6790)
  t512 = extract<15:8>(v6790)
  t513 = (((v6842 == 0) ? 0x1 : 0x0) | 0x1)
  t514 = zext<?>(v6877)
  t515 = extract<63:56>(v6892)
  t516 = extract<55:48>(v6892)
  t517 = extract<47:40>(v6892)
  t518 = extract<39:32>(v6892)
  t519 = extract<31:24>(v6892)
  t520 = extract<23:16>(v6892)
  t521 = extract<15:8>(v6892)
  t522 = extract<63:56>(v7082)
  t523 = extract<55:48>(v7082)
  t524 = extract<47:40>(v7082)
  t525 = extract<39:32>(v7082)
  t526 = extract<31:24>(v7082)
  t527 = extract<23:16>(v7082)
  t528 = extract<15:8>(v7082)
  t529 = extract<63:56>(v7477)
  t530 = extract<55:48>(v7477)
  t531 = extract<47:40>(v7477)
  t532 = extract<39:32>(v7477)
  t533 = extract<31:24>(v7477)
  t534 = extract<23:16>(v7477)
  t535 = extract<15:8>(v7477)
  t536 = extract<63:56>(v7754)
  t537 = extract<55:48>(v7754)
  t538 = extract<47:40>(v7754)
  t539 = extract<39:32>(v7754)
  t540 = extract<31:24>(v7754)
  t541 = extract<23:16>(v7754)
  t542 = extract<15:8>(v7754)
  t543 = extract<63:56>(v7784)
  t544 = extract<55:48>(v7784)
  t545 = extract<47:40>(v7784)
  t546 = extract<39:32>(v7784)
  t547 = extract<31:24>(v7784)
  t548 = extract<23:16>(v7784)
  t549 = extract<15:8>(v7784)
  t550 = extract<7:0>(v7925)
  t551 = (0x2 * extract<7:0>(v7925))
  t552 = (0x3 * extract<7:0>(v7925))
  t553 = (0x4 * extract<7:0>(v7925))
  t554 = (0x5 * extract<7:0>(v7925))
  t555 = (0x6 * extract<7:0>(v7925))
  t556 = (0x7 * extract<7:0>(v7925))
  t557 = (0x8 * extract<7:0>(v7925))
  t558 = (0x9 * extract<7:0>(v7925))
  t559 = (0xa * extract<7:0>(v7925))
  t560 = (0xb * extract<7:0>(v7925))
  t561 = (0xc * extract<7:0>(v7925))
  t562 = (0xd * extract<7:0>(v7925))
  t563 = (0xe * extract<7:0>(v7925))
  t564 = (0xf * extract<7:0>(v7925))
  t565 = (0x10 * extract<7:0>(v7925))
  t566 = (0x11 * extract<7:0>(v7925))
  t567 = (0x12 * extract<7:0>(v7925))
  t568 = (0x13 * extract<7:0>(v7925))
  t569 = (0x14 * extract<7:0>(v7925))
  t570 = (0x15 * extract<7:0>(v7925))
  t571 = (0x16 * extract<7:0>(v7925))
  t572 = (0x17 * extract<7:0>(v7925))
  t573 = (0x18 * extract<7:0>(v7925))
  t574 = (0x19 * extract<7:0>(v7925))
  t575 = (0x1a * extract<7:0>(v7925))
  t576 = (0x1b * extract<7:0>(v7925))
  t577 = (0x1c * extract<7:0>(v7925))
  t578 = (0x1d * extract<7:0>(v7925))
  t579 = (0x1e * extract<7:0>(v7925))
  t580 = (0x1f * extract<7:0>(v7925))
  t581 = (0x20 * extract<7:0>(v7925))
  t582 = (0x21 * extract<7:0>(v7925))
  t583 = (0x22 * extract<7:0>(v7925))
  t584 = (0x23 * extract<7:0>(v7925))
  t585 = (0x24 * extract<7:0>(v7925))
  t586 = (0x25 * extract<7:0>(v7925))
  t587 = (0x26 * extract<7:0>(v7925))
  t588 = (0x27 * extract<7:0>(v7925))
  t589 = (0x28 * extract<7:0>(v7925))
  t590 = (0x29 * extract<7:0>(v7925))
  t591 = (0x2a * extract<7:0>(v7925))
  t592 = (0x2b * extract<7:0>(v7925))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141093225: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14088090d: mov rbp, rsp
    rbp = v2770;

    // 0x140880917: mov r15, r12
    r15 = v2673;

    // 0x14088091a: movzx r8d, byte ptr [r12 + 0xf8]
    r8 = t1;

    // 0x140880923: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14088092b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140880956: mov r14, rdx
    r14 = v2832;

    // 0x14088096e: mov rdi, rdx
    rdi = v2849;

    // 0x140880971: mov rsi, rdx
    rsi = v2849;

    // 0x140880977: mov rbx, rdi
    rbx = v2855;

    // 0x14088097e: mov rdx, rcx
    rdx = v2797;

    // 0x140880985: add rcx, 0x38
    rcx = t2;

    // 0x140880989: shr rdx, 0x25
    rdx = t3;

    // 0x140880997: and rax, rcx
    rax = t4;

    // 0x14088099e: adc edx, 0
    rdx = t5;

    // 0x1408809a1: shl rdx, 0x25
    rdx = t6;

    // 0x1408809a5: sub rax, rsi
    rax = t7;

    // 0x1408809a8: add rax, rdx
    rax = t8;

    // 0x1408809b5: mov rsi, r8
    rsi = v2795;

    // 0x1408809b8: xor rsi, rdx
    rsi = t9;

    // 0x1408809bb: imul rsi, rdx
    rsi = t10;

    // 0x1408809bf: mov rcx, rsi
    rcx = v2964;

    // 0x1408809c2: shr rcx, 0x3c
    rcx = t11;

    // 0x1408809c6: mov rdi, rsi
    rdi = v2964;

    // 0x1408809c9: shr rdi, 0x20
    rdi = t12;

    // 0x1408809cd: shr rdi, cl
    rdi = t13;

    // 0x1408809d0: xor rdi, rsi
    rdi = t14;

    // 0x1408809d3: mov r9, rdi
    r9 = v2993;

    // 0x1408809e0: mov rdi, r8
    rdi = v2795;

    // 0x1408809e3: mov r10, r8
    r10 = v2795;

    // 0x1408809e6: xor rdi, rsi
    rdi = t15;

    // 0x1408809e9: imul rdi, rsi
    rdi = t16;

    // 0x1408809ed: mov rcx, rdi
    rcx = v3015;

    // 0x1408809f0: shr rcx, 0x3c
    rcx = t17;

    // 0x1408809f4: mov r8, rdi
    r8 = v3015;

    // 0x1408809f7: shr r8, 0x20
    r8 = t18;

    // 0x1408809fb: shr r8, cl
    r8 = t19;

    // 0x1408809fe: imul r9, rdx
    r9 = t20;

    // 0x140880a02: xor r8, rdi
    r8 = t21;

    // 0x140880a05: imul r8, rsi
    r8 = t22;

    // 0x140880a09: xor r8, r9
    r8 = t23;

    // 0x140880a18: xor rcx, r8
    rcx = t24;

    // 0x140880a22: sete dl
    rdx = t25;

    // 0x140880a25: mov r12d, edx
    r12 = t26;

    // 0x140880a35: mov rdi, r10
    rdi = v3006;

    // 0x140880a3f: xor rdi, rsi
    rdi = t27;

    // 0x140880a42: imul rdi, rsi
    rdi = t28;

    // 0x140880a46: mov rcx, rdi
    rcx = v3127;

    // 0x140880a49: shr rcx, 0x3c
    rcx = t29;

    // 0x140880a4d: mov r8, rdi
    r8 = v3127;

    // 0x140880a50: shr r8, 0x20
    r8 = t30;

    // 0x140880a54: shr r8, cl
    r8 = t31;

    // 0x140880a57: xor r8, rdi
    r8 = t32;

    // 0x140880a5a: imul r8, rsi
    r8 = t33;

    // 0x140880a5e: xor r8, r9
    r8 = t34;

    // 0x140880a61: mov rdx, r9
    rdx = v3044;

    // 0x140880a77: xor rcx, r8
    rcx = t35;

    // 0x140880a81: sete sil
    rsi = t36;

    // 0x140880a8f: mov r8, r10
    r8 = v3006;

    // 0x140880a92: xor r8, rdi
    r8 = t37;

    // 0x140880a95: imul r8, rdi
    r8 = t38;

    // 0x140880a99: mov rcx, r8
    rcx = v3227;

    // 0x140880a9c: shr rcx, 0x3c
    rcx = t39;

    // 0x140880aa0: mov r9, r8
    r9 = v3227;

    // 0x140880aa3: shr r9, 0x20
    r9 = t40;

    // 0x140880aa7: shr r9, cl
    r9 = t41;

    // 0x140880aaa: xor r9, r8
    r9 = t42;

    // 0x140880aad: imul r9, rdi
    r9 = t43;

    // 0x140880ab1: mov ecx, esi
    rcx = t44;

    // 0x140880ab3: and cl, r12b
    rcx = t45;

    // 0x140880ab6: xor r9, rdx
    r9 = t46;

    // 0x140880ac3: xor rdx, r9
    rdx = t47;

    // 0x140880ad2: sete dl
    rdx = t48;

    // 0x140880ad8: movzx ecx, cl
    rcx = t49;

    // 0x140880adb: and ecx, edx
    rcx = t50;

    // 0x140880ae1: imul rax, rcx
    rax = t51;

    // 0x140880ae5: add rax, rbx
    rax = t52;

    // 0x140880b3c: mov r11, r9
    r11 = v3444;

    // 0x140880b3f: mov r14, r9
    r14 = v3444;

    // 0x140880b42: xor r11, r10
    r11 = v3446;

    // 0x140880b49: mov rcx, r11
    rcx = v3459;

    // 0x140880b50: mov r9, r11
    r9 = v3459;

    // 0x140880b67: mov rbx, r14
    rbx = v3450;

    // 0x140880b6a: xor rbx, r11
    rbx = v3495;

    // 0x140880b71: mov rcx, rbx
    rcx = v3506;

    // 0x140880b78: mov r13, rbx
    r13 = v3506;

    // 0x140880bbe: mov r10, r14
    r10 = v3450;

    // 0x140880bc1: xor r10, r9
    r10 = v3597;

    // 0x140880bc8: mov rcx, r10
    rcx = v3619;

    // 0x140880bcf: mov r11, r10
    r11 = v3619;

    // 0x140880c14: mov r10, r14
    r10 = v3450;

    // 0x140880c17: xor r10, r9
    r10 = v3717;

    // 0x140880c1e: mov rcx, r10
    rcx = v3728;

    // 0x140880c25: mov r11, r10
    r11 = v3728;

    // 0x140880c63: mov r10, rdx
    r10 = v3442;

    // 0x140880c6d: mov rcx, r10
    rcx = v3826;

    // 0x140880c74: mov rdi, r10
    rdi = v3826;

    // 0x140880c88: mov rbx, rdx
    rbx = v3442;

    // 0x140880c92: mov rcx, rbx
    rcx = v3866;

    // 0x140880c99: mov r14, rbx
    r14 = v3866;

    // 0x140880ca0: shr r14, cl
    r14 = v3881;

    // 0x140880cd6: mov r10, rdx
    r10 = v3442;

    // 0x140880ce0: mov rcx, r10
    rcx = v3960;

    // 0x140880ce7: mov r11, r10
    r11 = v3960;

    // 0x140880d24: mov rcx, rdx
    rcx = v4041;

    // 0x140880d2b: mov r11, rdx
    r11 = v4041;

    // 0x140880d4c: sete r12b
    r12 = t53;

    // 0x140880d5e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2797;

    // 0x140880d62: mov r11, rdx
    r11 = v4106;

    // 0x140880d65: xor r11, r10
    r11 = t54;

    // 0x140880d68: imul r11, r10
    r11 = t55;

    // 0x140880d6c: mov rcx, r11
    rcx = v4117;

    // 0x140880d6f: shr rcx, 0x3c
    rcx = t56;

    // 0x140880d73: mov r9, r11
    r9 = v4117;

    // 0x140880d76: shr r9, 0x20
    r9 = t57;

    // 0x140880d7a: shr r9, cl
    r9 = t58;

    // 0x140880d7d: xor r9, r11
    r9 = t59;

    // 0x140880d8a: mov rbx, rdx
    rbx = v4106;

    // 0x140880d8d: mov r14, rdx
    r14 = v4106;

    // 0x140880d90: xor rbx, r11
    rbx = t60;

    // 0x140880d93: imul rbx, r11
    rbx = t61;

    // 0x140880d97: mov rcx, rbx
    rcx = v4166;

    // 0x140880d9a: shr rcx, 0x3c
    rcx = t62;

    // 0x140880d9e: mov rdx, rbx
    rdx = v4166;

    // 0x140880da1: shr rdx, 0x20
    rdx = t63;

    // 0x140880da5: shr rdx, cl
    rdx = t64;

    // 0x140880da8: imul r9, r10
    r9 = t65;

    // 0x140880dac: xor rdx, rbx
    rdx = t66;

    // 0x140880daf: imul rdx, r11
    rdx = t67;

    // 0x140880db3: xor r9, rdx
    r9 = t68;

    // 0x140880dc5: sete dil
    rdi = t69;

    // 0x140880dd6: mov r10, r14
    r10 = v4157;

    // 0x140880dd9: xor r10, r9
    r10 = t70;

    // 0x140880ddc: imul r10, r9
    r10 = t71;

    // 0x140880de0: mov rcx, r10
    rcx = v4254;

    // 0x140880de3: shr rcx, 0x3c
    rcx = t72;

    // 0x140880de7: mov r11, r10
    r11 = v4254;

    // 0x140880dea: shr r11, 0x20
    r11 = t73;

    // 0x140880dee: shr r11, cl
    r11 = t74;

    // 0x140880df1: xor r11, r10
    r11 = t75;

    // 0x140880df4: imul r11, r9
    r11 = t76;

    // 0x140880df8: xor r11, rdx
    r11 = t77;

    // 0x140880dfb: mov rbx, rdx
    rbx = v4206;

    // 0x140880e14: sete dl
    rdx = t78;

    // 0x140880e28: mov r10, r14
    r10 = v4157;

    // 0x140880e2b: xor r10, r9
    r10 = t79;

    // 0x140880e2e: imul r10, r9
    r10 = t80;

    // 0x140880e32: mov rcx, r10
    rcx = v4355;

    // 0x140880e35: shr rcx, 0x3c
    rcx = t81;

    // 0x140880e39: mov r11, r10
    r11 = v4355;

    // 0x140880e3c: shr r11, 0x20
    r11 = t82;

    // 0x140880e40: shr r11, cl
    r11 = t83;

    // 0x140880e43: xor r11, r10
    r11 = t84;

    // 0x140880e46: imul r11, r9
    r11 = t85;

    // 0x140880e4a: xor r11, rbx
    r11 = t86;

    // 0x140880e5a: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x140880e64: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x140880e6f: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x140880e7a: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x140880e85: mov rbx, qword ptr [r15 + 0xa8]
    rbx = v2315;

    // 0x140880e9a: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x140880ea5: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x140880eb0: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v2406;

    // 0x140880ebe: mov r10, qword ptr [r15 + 0x150]
    r10 = v2403;

    // 0x140880ecc: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x140880ef5: sete al
    rax = t87;

    // 0x140880efb: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2832;

    // 0x140880f05: mov ecx, edi
    rcx = t88;

    // 0x140880f07: and ecx, edx
    rcx = t89;

    // 0x140880f0b: and r12b, byte ptr [rbp - 0x20]
    r12 = t53;

    // 0x140880f0f: and r12b, byte ptr [rbp - 0x18]
    r12 = t53;

    // 0x140880f1b: or r8, rcx
    r8 = v4594;

    // 0x140880f1e: and esi, dword ptr [rbp - 0x48]
    rsi = t90;

    // 0x140880f21: mov eax, dword ptr [rbp - 0x30]
    rax = t91;

    // 0x140880f29: mov rax, qword ptr [rbp - 0x90]
    rax = v3802;

    // 0x140880f36: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3584;

    // 0x140880f45: mov r11, qword ptr [rbp - 0x50]
    r11 = v2799;

    // 0x140880f52: or rax, rdx
    rax = v4692;

    // 0x140880f55: or rax, r8
    rax = v4694;

    // 0x140880f58: or rax, rsi
    rax = v4701;

    // 0x140880f65: imul rcx, rax
    rcx = v4715;

    // 0x140880f73: mul rdx
    rax = v4721;

    // 0x140880f76: add rdx, rcx
    rdx = v4717;

    // 0x140880fab: mov rdx, rbx
    rdx = v4464;

    // 0x140880fc8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3320;

    // 0x140880fcc: imul rcx, rdi
    rcx = t92;

    // 0x140880fd0: mov r12, qword ptr [rbp - 0x40]
    r12 = v2855;

    // 0x140880fd4: add rcx, r12
    rcx = t93;

    // 0x140880fdb: mov rax, qword ptr [rbp - 0x58]
    rax = v2797;

    // 0x140881000: imul rsi, rdi
    rsi = t94;

    // 0x140881004: add rsi, r12
    rsi = t95;

    // 0x140881014: shr r10, cl
    r10 = t96;

    // 0x140881022: mov r8, r9
    r8 = v4557;

    // 0x140881060: mov r9, qword ptr [rbp - 0x60]
    r9 = v4479;

    // 0x14088106e: imul rax, rdi
    rax = t97;

    // 0x140881072: add rax, r12
    rax = t98;

    // 0x1408810a6: imul rcx, rdi
    rcx = t99;

    // 0x1408810aa: add rcx, r12
    rcx = t100;

    // 0x1408810f9: imul rcx, rdi
    rcx = t101;

    // 0x1408810fd: add rcx, r12
    rcx = t102;

    // 0x140881125: imul rax, rdi
    rax = t103;

    // 0x140881129: mov r10, rdi
    r10 = v4817;

    // 0x14088112c: add rax, r12
    rax = t104;

    // 0x140881141: imul rsi, qword ptr [rbp - 0x80]
    rsi = t105;

    // 0x140881146: add rsi, qword ptr [rax + r8]
    rsi = t106;

    // 0x14088119c: mov r12, qword ptr [rbp - 0x10]
    r12 = v3429;

    // 0x1408811a4: imul rdx, r10
    rdx = t107;

    // 0x1408811a8: sub rax, rcx
    rax = v5321;

    // 0x1408811ab: add rax, rdx
    rax = t108;

    // 0x1408811ae: add rsi, rcx
    rsi = v5329;

    // 0x1408811b5: add rsi, rax
    rsi = v5390;

    // 0x1408811c2: mov r12, r11
    r12 = v4681;

    // 0x1408811ff: mov r9, qword ptr [rbp - 0x78]
    r9 = v4451;

    // 0x140881203: mov r8, r9
    r8 = v5468;

    // 0x140881206: xor r8, rax
    r8 = t109;

    // 0x140881209: imul r8, rax
    r8 = t110;

    // 0x14088120d: mov rcx, r8
    rcx = v5479;

    // 0x140881210: shr rcx, 0x3c
    rcx = t111;

    // 0x140881214: mov rdi, r8
    rdi = v5479;

    // 0x140881217: shr rdi, 0x20
    rdi = t112;

    // 0x14088121b: shr rdi, cl
    rdi = t113;

    // 0x140881222: add r14, rdx
    r14 = v5458;

    // 0x140881225: xor rdi, r8
    rdi = t114;

    // 0x140881228: imul rdi, rax
    rdi = t115;

    // 0x140881236: mov rdx, r9
    rdx = v5468;

    // 0x140881239: xor rdx, rax
    rdx = t116;

    // 0x14088123c: imul rdx, rax
    rdx = t117;

    // 0x140881240: mov rcx, rdx
    rcx = v5542;

    // 0x140881243: shr rcx, 0x3c
    rcx = t118;

    // 0x140881247: mov r15, rdx
    r15 = v5542;

    // 0x14088124a: shr r15, 0x20
    r15 = t119;

    // 0x14088124e: shr r15, cl
    r15 = t120;

    // 0x14088125b: mov rbx, r9
    rbx = v5468;

    // 0x14088125e: xor rbx, r8
    rbx = t121;

    // 0x140881261: imul rbx, r8
    rbx = t122;

    // 0x140881265: mov rcx, rbx
    rcx = v5582;

    // 0x140881268: shr rcx, 0x3c
    rcx = t123;

    // 0x14088126c: mov r10, rbx
    r10 = v5582;

    // 0x14088126f: shr r10, 0x20
    r10 = t124;

    // 0x140881273: shr r10, cl
    r10 = t125;

    // 0x140881276: xor r15, rdx
    r15 = t126;

    // 0x140881279: imul r15, rax
    r15 = t127;

    // 0x14088127d: xor r10, rbx
    r10 = t128;

    // 0x140881280: imul r10, r8
    r10 = t129;

    // 0x140881284: xor r10, rdi
    r10 = t130;

    // 0x140881291: xor r8, r10
    r8 = t131;

    // 0x14088129e: mov rdx, r9
    rdx = v5468;

    // 0x1408812a1: xor rdx, rax
    rdx = t132;

    // 0x1408812a4: imul rdx, rax
    rdx = t133;

    // 0x1408812a8: mov rcx, rdx
    rcx = v5660;

    // 0x1408812ab: shr rcx, 0x3c
    rcx = t134;

    // 0x1408812af: mov r10, rdx
    r10 = v5660;

    // 0x1408812b2: shr r10, 0x20
    r10 = t135;

    // 0x1408812b6: shr r10, cl
    r10 = t136;

    // 0x1408812b9: xor r10, rdx
    r10 = t137;

    // 0x1408812bc: imul r10, rax
    r10 = t138;

    // 0x1408812c0: xor r10, rdi
    r10 = t139;

    // 0x1408812cd: xor rcx, r10
    rcx = t140;

    // 0x1408812d0: mov rax, qword ptr [rbp - 0x68]
    rax = v4544;

    // 0x1408812dd: xor r15, rdi
    r15 = t141;

    // 0x1408812f1: add rdx, r15
    rdx = t142;

    // 0x1408812f6: or rcx, r8
    rcx = t143;

    // 0x1408812f9: sete al
    rax = t144;

    // 0x140881306: xor r9, r8
    r9 = t145;

    // 0x140881309: imul r9, r8
    r9 = t146;

    // 0x14088130d: mov rcx, r9
    rcx = v5786;

    // 0x140881310: shr rcx, 0x3c
    rcx = t147;

    // 0x140881314: mov rbx, r9
    rbx = v5786;

    // 0x140881317: shr rbx, 0x20
    rbx = t148;

    // 0x14088131b: shr rbx, cl
    rbx = t149;

    // 0x14088131e: xor rbx, r9
    rbx = t150;

    // 0x140881321: imul rbx, r8
    rbx = t151;

    // 0x140881325: xor rbx, rdi
    rbx = t152;

    // 0x14088133a: sete cl
    rcx = t153;

    // 0x14088133d: and ecx, eax
    rcx = t154;

    // 0x14088133f: mov rax, rcx
    rax = v5848;

    // 0x140881349: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3686;

    // 0x140881350: or rcx, qword ptr [rbp - 0x28]
    rcx = v3566;

    // 0x140881354: imul rdx, rax
    rdx = t155;

    // 0x14088135b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3429;

    // 0x14088136f: sub rax, rdx
    rax = t156;

    // 0x140881378: or rcx, qword ptr [rbp - 0x100]
    rcx = v3784;

    // 0x140881383: mov r10, rdi
    r10 = v5931;

    // 0x140881390: mov r8, qword ptr [rbp - 0x118]
    r8 = v3450;

    // 0x140881397: xor r8, rdi
    r8 = v5935;

    // 0x14088139e: mov rcx, r8
    rcx = v5946;

    // 0x1408813a5: mov r11, r8
    r11 = v5946;

    // 0x1408813cb: add rax, rdx
    rax = v5877;

    // 0x1408813ce: mov rcx, r11
    rcx = v5999;

    // 0x1408813d1: sub rcx, rax
    rcx = t157;

    // 0x1408813de: add r8, rcx
    r8 = t158;

    // 0x1408813e1: mov cl, byte ptr [rbp - 0x18]
    rcx = t159;

    // 0x1408813e4: and cl, byte ptr [rbp - 0x20]
    rcx = t159;

    // 0x1408813e7: and cl, byte ptr [rbp - 1]
    rcx = t159;

    // 0x1408813ea: mov edx, ecx
    rdx = t160;

    // 0x1408813ec: mov rcx, rbx
    rcx = v5883;

    // 0x1408813f2: mov r9, r10
    r9 = v6055;

    // 0x1408813fe: mov r10, rdx
    r10 = v6077;

    // 0x14088140f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3442;

    // 0x14088141d: mov rcx, rsi
    rcx = v6108;

    // 0x140881424: mov rdi, rsi
    rdi = v6108;

    // 0x140881440: add r8, rax
    r8 = v6006;

    // 0x140881443: sub rdi, r8
    rdi = t161;

    // 0x140881450: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3006;

    // 0x140881457: xor rsi, rdx
    rsi = t162;

    // 0x14088145a: imul rsi, rdx
    rsi = t163;

    // 0x14088145e: mov rcx, rsi
    rcx = v6186;

    // 0x140881461: shr rcx, 0x3c
    rcx = t164;

    // 0x140881465: mov rax, rsi
    rax = v6186;

    // 0x140881468: mov r9, rsi
    r9 = v6186;

    // 0x14088146b: shr rax, 0x20
    rax = t165;

    // 0x14088146f: shr rax, cl
    rax = t166;

    // 0x14088147c: add rsi, rdi
    rsi = t167;

    // 0x14088147f: xor rax, r9
    rax = t168;

    // 0x140881482: imul rax, rdx
    rax = t169;

    // 0x140881486: xor rax, qword ptr [rbp - 0x158]
    rax = t170;

    // 0x14088148d: mov r15, qword ptr [rbp - 0x38]
    r15 = v3320;

    // 0x140881494: mov edi, dword ptr [rbp - 0x6c]
    rdi = t171;

    // 0x1408814a4: lea r13, [r8 + rsi]
    r13 = v6159;

    // 0x1408814b2: sub rdx, r13
    rdx = t172;

    // 0x1408814c0: sub rax, r8
    rax = t173;

    // 0x1408814c3: sub rax, rsi
    rax = v6306;

    // 0x1408814c6: sub rax, rdx
    rax = v6314;

    // 0x1408814d3: add r9, rax
    r9 = t174;

    // 0x1408814d6: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4331;

    // 0x1408814dd: and r12d, dword ptr [rbp - 0x70]
    r12 = t175;

    // 0x1408814eb: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2797;

    // 0x1408814ef: xor rbx, rax
    rbx = t176;

    // 0x1408814f2: imul rbx, rax
    rbx = t177;

    // 0x1408814f6: mov rcx, rbx
    rcx = v6361;

    // 0x1408814f9: shr rcx, 0x3c
    rcx = t178;

    // 0x1408814fd: mov r10, rbx
    r10 = v6361;

    // 0x140881500: shr r10, 0x20
    r10 = t179;

    // 0x140881504: shr r10, cl
    r10 = t180;

    // 0x14088150a: xor r10, rbx
    r10 = t181;

    // 0x14088150d: imul r10, rax
    r10 = t182;

    // 0x140881511: xor r10, qword ptr [rbp - 0xf8]
    r10 = t183;

    // 0x140881518: mov rax, r10
    rax = v6408;

    // 0x14088151b: sub rax, r8
    rax = t184;

    // 0x14088151e: sub rax, rsi
    rax = v6417;

    // 0x140881521: mov rdi, r15
    rdi = v6247;

    // 0x14088152c: sub rax, rdx
    rax = v6425;

    // 0x14088152f: sub rax, r9
    rax = v6450;

    // 0x14088153c: add rsi, rax
    rsi = t185;

    // 0x14088153f: add r13, qword ptr [rbp - 0x88]
    r13 = t186;

    // 0x140881546: add r13, rdx
    r13 = v6476;

    // 0x140881549: add r13, r9
    r13 = v6484;

    // 0x140881556: add r15, r13
    r15 = t187;

    // 0x14088155d: add r15, rsi
    r15 = v6502;

    // 0x14088156a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4451;

    // 0x14088156e: and rax, rbx
    rax = t188;

    // 0x140881571: add rax, rax
    rax = t189;

    // 0x14088157e: lea rdx, [rbx + rsi]
    rdx = t190;

    // 0x140881582: mov r8, rdx
    r8 = v6543;

    // 0x140881585: sub rdx, rax
    rdx = t191;

    // 0x140881592: and r8, r9
    r8 = t192;

    // 0x140881595: mov rax, rbx
    rax = v6524;

    // 0x140881598: shr rax, 0x24
    rax = t193;

    // 0x14088159c: shr rbx, 0x23
    rbx = t194;

    // 0x1408815a0: and ebx, 0xfe56cb9
    rbx = t195;

    // 0x1408815a9: adc eax, 0
    rax = t196;

    // 0x1408815ac: and rdx, r9
    rdx = t197;

    // 0x1408815b2: sbb eax, ebx
    rax = t198;

    // 0x1408815b4: add eax, 0x7f2b65c
    rax = t199;

    // 0x1408815b9: shl rax, 0x24
    rax = t200;

    // 0x1408815bd: or rax, rdx
    rax = t201;

    // 0x1408815c0: mov r9, qword ptr [rbp - 0x130]
    r9 = v4425;

    // 0x1408815c7: sub r9, rax
    r9 = t202;

    // 0x1408815ca: mov r14, qword ptr [rbp - 0x10]
    r14 = v6077;

    // 0x1408815ce: or r14, qword ptr [rbp - 0x18]
    r14 = v6289;

    // 0x1408815d2: mov rbx, r14
    rbx = v6664;

    // 0x1408815d5: or rbx, qword ptr [rbp - 0x28]
    rbx = v5885;

    // 0x1408815d9: or rbx, qword ptr [rbp - 0x20]
    rbx = v6055;

    // 0x1408815dd: mov rdx, rbx
    rdx = v6680;

    // 0x1408815ee: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2799;

    // 0x1408815f9: sub rsi, rax
    rsi = t203;

    // 0x1408815fc: sub rsi, rdx
    rsi = v6712;

    // 0x140881609: add r8, rsi
    r8 = t204;

    // 0x14088160c: add rax, rdx
    rax = v6645;

    // 0x14088160f: mov rsi, r9
    rsi = v6654;

    // 0x140881612: sub rsi, rdx
    rsi = v6746;

    // 0x140881619: add rax, r8
    rax = v6738;

    // 0x14088161c: sub rsi, r8
    rsi = v6748;

    // 0x14088161f: mov r13, r12
    r13 = v6390;

    // 0x140881626: add rsi, rax
    rsi = v6760;

    // 0x140881629: mov r8, rsi
    r8 = v6782;

    // 0x140881646: and rdx, qword ptr [rbp - 0xf0]
    rdx = t205;

    // 0x14088164d: mov rax, qword ptr [rbp - 0x168]
    rax = v3286;

    // 0x140881654: or rax, qword ptr [rbp - 0x170]
    rax = t206;

    // 0x14088165b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4438;

    // 0x140881662: sub rsi, rdx
    rsi = t207;

    // 0x140881665: or rax, qword ptr [rbp - 0x178]
    rax = t208;

    // 0x14088166c: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2792;

    // 0x14088167c: setne al
    rax = t209;

    // 0x14088167f: or al, byte ptr [rbp - 2]
    rax = t210;

    // 0x140881682: movzx eax, al
    rax = t211;

    // 0x140881685: or rax, r13
    rax = v6879;

    // 0x140881688: imul rax, rsi
    rax = t212;

    // 0x14088168c: add rax, rdx
    rax = t213;

    // 0x140881694: mov rax, qword ptr [rbp - 0x30]
    rax = v4738;

    // 0x140881698: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4466;

    // 0x1408816a2: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4759;

    // 0x1408816ad: add rdx, rdi
    rdx = v6922;

    // 0x1408816b0: add rdx, qword ptr [rbp - 0x68]
    rdx = v5718;

    // 0x1408816c4: mov rax, qword ptr [rbp - 0x98]
    rax = v3704;

    // 0x1408816cb: or rax, qword ptr [rbp - 0x90]
    rax = v3802;

    // 0x1408816d2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3584;

    // 0x1408816d9: or r9, rax
    r9 = v6966;

    // 0x1408816dc: or r9, qword ptr [rbp - 0xb0]
    r9 = v3399;

    // 0x1408816e3: or r9, r14
    r9 = v6982;

    // 0x1408816f4: mov r14, qword ptr [rbp - 0x80]
    r14 = v4492;

    // 0x1408816f8: imul rdx, r14
    rdx = t214;

    // 0x1408816fc: mov rsi, r9
    rsi = v6989;

    // 0x1408816ff: imul rsi, r14
    rsi = v7000;

    // 0x140881703: mov r8, rsi
    r8 = v7008;

    // 0x140881710: imul r8, rcx
    r8 = t215;

    // 0x140881714: add r8, rdx
    r8 = t216;

    // 0x140881717: imul rsi, rax
    rsi = t217;

    // 0x14088171b: mov rax, r14
    rax = v7000;

    // 0x14088171e: imul rax, rcx
    rax = t218;

    // 0x140881722: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5263;

    // 0x140881726: add rcx, rsi
    rcx = t219;

    // 0x140881729: add rax, rsi
    rax = t220;

    // 0x14088172c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6247;

    // 0x140881734: add r8, rcx
    r8 = v7020;

    // 0x140881737: sub rax, rcx
    rax = v7048;

    // 0x14088173e: add rax, r8
    rax = v7062;

    // 0x140881757: mov r14, qword ptr [rbp - 0x148]
    r14 = v4505;

    // 0x140881770: mov rax, r9
    rax = v7111;

    // 0x140881777: add rax, rsi
    rax = v7107;

    // 0x140881782: add rsi, qword ptr [rbp - 0x128]
    rsi = v4910;

    // 0x140881791: add rsi, r9
    rsi = v7137;

    // 0x140881794: add r14, r9
    r14 = v7145;

    // 0x14088179b: add rax, rsi
    rax = v7169;

    // 0x14088179e: sub r14, rsi
    r14 = v7161;

    // 0x1408817a5: add r14, rax
    r14 = v7173;

    // 0x1408817b0: mov rax, qword ptr [rbp - 0x50]
    rax = v2799;

    // 0x1408817be: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5000;

    // 0x1408817c4: mov rax, qword ptr [rbp - 0xa0]
    rax = v3442;

    // 0x1408817cb: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4531;

    // 0x1408817d2: sub rdx, rax
    rdx = t221;

    // 0x1408817dc: add rax, rbx
    rax = v7238;

    // 0x1408817df: sub rsi, rbx
    rsi = v7254;

    // 0x1408817e2: sub rdx, rbx
    rdx = v7242;

    // 0x1408817e9: mov rbx, rdi
    rbx = v7056;

    // 0x1408817ec: add rax, rsi
    rax = v7262;

    // 0x1408817ef: sub rdx, rsi
    rdx = v7278;

    // 0x1408817f6: add rdx, rax
    rdx = v7292;

    // 0x14088180b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5733;

    // 0x140881812: sub rax, rcx
    rax = t222;

    // 0x140881815: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5885;

    // 0x14088181d: add rax, rcx
    rax = v7333;

    // 0x140881820: sub r11, rax
    r11 = t223;

    // 0x14088182d: add rdx, r11
    rdx = t224;

    // 0x140881830: mov r9, qword ptr [rbp - 0x20]
    r9 = v6055;

    // 0x140881842: sub r8, rax
    r8 = t225;

    // 0x140881845: sub r8, rdx
    r8 = v7383;

    // 0x140881848: mov r11, qword ptr [rbp - 0x18]
    r11 = v6289;

    // 0x140881850: sub r10, rax
    r10 = t226;

    // 0x140881853: sub r10, rdx
    r10 = v7405;

    // 0x140881856: sub r10, r8
    r10 = v7413;

    // 0x140881863: add rsi, r10
    rsi = t227;

    // 0x140881866: add rax, qword ptr [rbp - 0x88]
    rax = t228;

    // 0x14088186d: add rax, rdx
    rax = v7439;

    // 0x140881870: add rax, r8
    rax = v7447;

    // 0x14088187d: add rdx, rax
    rdx = t229;

    // 0x140881884: add rdx, rsi
    rdx = v7465;

    // 0x140881899: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5848;

    // 0x1408818a0: imul rax, rcx
    rax = t230;

    // 0x1408818ae: imul rsi, rcx
    rsi = t231;

    // 0x1408818bc: add rdx, rsi
    rdx = t232;

    // 0x1408818c3: sub rsi, rdx
    rsi = v7506;

    // 0x1408818d0: add rdi, rsi
    rdi = t233;

    // 0x1408818d7: sub rsi, rdi
    rsi = v7524;

    // 0x1408818e4: add r8, rsi
    r8 = t234;

    // 0x1408818ec: sub rsi, r8
    rsi = v7546;

    // 0x1408818f9: add r9, rsi
    r9 = t235;

    // 0x140881900: sub rsi, r9
    rsi = v7568;

    // 0x14088190d: add r10, rsi
    r10 = t236;

    // 0x140881914: sub rsi, r10
    rsi = v7590;

    // 0x140881921: add r11, rsi
    r11 = t237;

    // 0x140881928: add rax, qword ptr [rbp - 0x60]
    rax = t238;

    // 0x14088192c: add rax, rdx
    rax = v7634;

    // 0x14088192f: add rax, rdi
    rax = v7642;

    // 0x140881932: add rax, r8
    rax = v7650;

    // 0x140881935: add rax, r9
    rax = v7658;

    // 0x140881938: add rax, r10
    rax = v7666;

    // 0x14088193b: add rax, r11
    rax = v7674;

    // 0x140881948: add rdx, rax
    rdx = t239;

    // 0x14088194b: add rdx, r15
    rdx = t240;

    // 0x140881955: pop rbp
    rbp = v2057;

    // 0x14047e95f: mov rsp, r12
    rsp = v6844;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6790;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6892;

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
    r9 = v7082;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7193;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7312;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7734;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7734;

    // 0x140016112: imul r9, r8
    r9 = t241;

    // 0x140016116: mov r10, r9
    r10 = v7850;

    // 0x140016119: shr r10, 0x20
    r10 = t242;

    // 0x14001611d: mov rcx, r9
    rcx = v7850;

    // 0x140016120: shr rcx, 0x3c
    rcx = t243;

    // 0x140016124: shr r10, cl
    r10 = t244;

    // 0x140016127: xor r10, r9
    r10 = t245;

    // 0x14001612a: imul r10, r8
    r10 = t246;

    // 0x14001612e: xor r10, rax
    r10 = t247;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t248;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t249;

    // 0x140016155: xor rcx, rax
    rcx = t250;

    // 0x140016158: xor rcx, rdx
    rcx = t251;

    // 0x140016165: imul rax, r10
    rax = t252;

    // 0x140016170: sub rdx, rax
    rdx = t253;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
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
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x1403a764f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141093236: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141093247: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14088090c: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14088091a: movzx r8d, byte ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t338;

    // 0x14088093d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x56752253c82994c3;

    // 0x140880940: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140880950: cmp r11, rax
    *(bytes<0>*)<sym> = 0x56752253c82994c4;

    // 0x140880959: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2832;

    // 0x14088097a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2855;

    // 0x140880981: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t339;
    *(uint8_t*)0x7fff001fedde = t340;
    *(uint8_t*)0x7fff001feddd = t341;
    *(uint8_t*)0x7fff001feddc = t342;
    *(uint8_t*)0x7fff001feddb = t343;
    *(uint8_t*)0x7fff001fedda = t344;
    *(uint8_t*)0x7fff001fedd9 = t345;
    *(uint64_t*)0x7fff001fedd8 = v2797;

    // 0x14088099a: cmp rax, 0x38
    *(bytes<0>*)<sym> = t346;

    // 0x14088099e: adc edx, 0
    *(bytes<0>*)<sym> = t347;

    // 0x140880a1b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t348;
    *(uint8_t*)0x7fff001fecbe = t349;
    *(uint8_t*)0x7fff001fecbd = t350;
    *(uint8_t*)0x7fff001fecbc = t351;
    *(uint8_t*)0x7fff001fecbb = t352;
    *(uint8_t*)0x7fff001fecba = t353;
    *(uint8_t*)0x7fff001fecb9 = t354;
    *(uint64_t*)0x7fff001fecb8 = v3075;

    // 0x140880a25: mov r12d, edx
    *(bytes<0>*)<sym> = t355;

    // 0x140880a28: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = t355;

    // 0x140880a38: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t356;
    *(uint8_t*)0x7fff001fecd6 = t357;
    *(uint8_t*)0x7fff001fecd5 = t358;
    *(uint8_t*)0x7fff001fecd4 = t359;
    *(uint8_t*)0x7fff001fecd3 = t360;
    *(uint8_t*)0x7fff001fecd2 = t361;
    *(uint8_t*)0x7fff001fecd1 = t362;
    *(uint64_t*)0x7fff001fecd0 = v3006;

    // 0x140880a64: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t363;
    *(uint8_t*)0x7fff001fecde = t364;
    *(uint8_t*)0x7fff001fecdd = t365;
    *(uint8_t*)0x7fff001fecdc = t366;
    *(uint8_t*)0x7fff001fecdb = t367;
    *(uint8_t*)0x7fff001fecda = t368;
    *(uint8_t*)0x7fff001fecd9 = t369;
    *(uint64_t*)0x7fff001fecd8 = v3044;

    // 0x140880a7a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t370;
    *(uint8_t*)0x7fff001fecc6 = t371;
    *(uint8_t*)0x7fff001fecc5 = t372;
    *(uint8_t*)0x7fff001fecc4 = t373;
    *(uint8_t*)0x7fff001fecc3 = t374;
    *(uint8_t*)0x7fff001fecc2 = t375;
    *(uint8_t*)0x7fff001fecc1 = t376;
    *(uint64_t*)0x7fff001fecc0 = v3196;

    // 0x140880ab1: mov ecx, esi
    *(bytes<0>*)<sym> = t377;

    // 0x140880ac6: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t378;
    *(uint8_t*)0x7fff001fecce = t379;
    *(uint8_t*)0x7fff001feccd = t380;
    *(uint8_t*)0x7fff001feccc = t381;
    *(uint8_t*)0x7fff001feccb = t382;
    *(uint8_t*)0x7fff001fecca = t383;
    *(uint8_t*)0x7fff001fecc9 = t384;
    *(uint64_t*)0x7fff001fecc8 = v3286;

    // 0x140880ad5: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = t385;

    // 0x140880ad8: movzx ecx, cl
    *(bytes<0>*)<sym> = t386;
    *(bytes<0>*)<sym> = t387;

    // 0x140880adb: and ecx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x140880add: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t389;
    *(uint8_t*)0x7fff001fedfe = t390;
    *(uint8_t*)0x7fff001fedfd = t391;
    *(uint8_t*)0x7fff001fedfc = t392;
    *(uint8_t*)0x7fff001fedfb = t393;
    *(uint8_t*)0x7fff001fedfa = t394;
    *(uint8_t*)0x7fff001fedf9 = t395;
    *(uint64_t*)0x7fff001fedf8 = v3320;

    // 0x140880aec: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x2c;
    *(uint8_t*)0x7fff001fede6 = 0xf6;
    *(uint8_t*)0x7fff001fede5 = 0x20;
    *(uint8_t*)0x7fff001fede4 = 0x15;
    *(uint8_t*)0x7fff001fede3 = 0x9d;
    *(uint8_t*)0x7fff001fede2 = 0xfd;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2799;

    // 0x140880b07: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7a5e3edad4df7b1;

    // 0x140880b0d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3399;

    // 0x140880b20: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7a5e3edad4df7b2;

    // 0x140880b26: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3429;

    // 0x140880b9f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3566;

    // 0x140880ba6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3584;

    // 0x140880bb7: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3450;

    // 0x140880be3: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x17;
    *(uint8_t*)0x7fff001fed16 = 0xa4;
    *(uint8_t*)0x7fff001fed15 = 0xe5;
    *(uint8_t*)0x7fff001fed14 = 0xd9;
    *(uint8_t*)0x7fff001fed13 = 0x7;
    *(uint8_t*)0x7fff001fed12 = 0x72;
    *(uint8_t*)0x7fff001fed11 = 0xcc;
    *(uint64_t*)0x7fff001fed10 = v3546;

    // 0x140880bf9: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3686;

    // 0x140880c03: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3704;

    // 0x140880c48: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3784;

    // 0x140880c52: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3802;

    // 0x140880cbe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe0037e29e6f10d10;

    // 0x140880ccf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3442;

    // 0x140880cf8: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x2b;
    *(uint8_t*)0x7fff001fed76 = 0xb6;
    *(uint8_t*)0x7fff001fed75 = 0x3e;
    *(uint8_t*)0x7fff001fed74 = 0x5a;
    *(uint8_t*)0x7fff001fed73 = 0xcb;
    *(uint8_t*)0x7fff001fed72 = 0xa9;
    *(uint8_t*)0x7fff001fed71 = 0x90;
    *(uint64_t*)0x7fff001fed70 = v3902;

    // 0x140880d0c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9bc766a3b98cd5ad;

    // 0x140880d49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7775b17cfd7e97f5;

    // 0x140880d50: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140880dc2: cmp r9, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x140880dc9: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t397;
    *(uint32_t*)0x7fff001fedc4 = t398;

    // 0x140880dfe: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t399;
    *(uint8_t*)0x7fff001fed3e = t400;
    *(uint8_t*)0x7fff001fed3d = t401;
    *(uint8_t*)0x7fff001fed3c = t402;
    *(uint8_t*)0x7fff001fed3b = t403;
    *(uint8_t*)0x7fff001fed3a = t404;
    *(uint8_t*)0x7fff001fed39 = t405;
    *(uint64_t*)0x7fff001fed38 = v4206;

    // 0x140880e11: cmp r11, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x140880e17: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4331;

    // 0x140880e57: cmp r11, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x140880e5d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x9c;
    *(uint8_t*)0x7fff001fedae = 0xc8;
    *(uint8_t*)0x7fff001fedad = 0xc6;
    *(uint8_t*)0x7fff001fedac = 0xe3;
    *(uint8_t*)0x7fff001fedab = 0x26;
    *(uint8_t*)0x7fff001fedaa = 0xaa;
    *(uint8_t*)0x7fff001feda9 = 0xda;
    *(uint64_t*)0x7fff001feda8 = v4412;

    // 0x140880e68: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t408;
    *(uint8_t*)0x7fff001fed06 = t409;
    *(uint8_t*)0x7fff001fed05 = t410;
    *(uint8_t*)0x7fff001fed04 = t411;
    *(uint8_t*)0x7fff001fed03 = t412;
    *(uint8_t*)0x7fff001fed02 = t413;
    *(uint8_t*)0x7fff001fed01 = t414;
    *(uint64_t*)0x7fff001fed00 = v4425;

    // 0x140880e73: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t415;
    *(uint8_t*)0x7fff001fecfe = t416;
    *(uint8_t*)0x7fff001fecfd = t417;
    *(uint8_t*)0x7fff001fecfc = t418;
    *(uint8_t*)0x7fff001fecfb = t419;
    *(uint8_t*)0x7fff001fecfa = t420;
    *(uint8_t*)0x7fff001fecf9 = t421;
    *(uint64_t*)0x7fff001fecf8 = v4438;

    // 0x140880e81: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t422;
    *(uint8_t*)0x7fff001fedbe = t423;
    *(uint8_t*)0x7fff001fedbd = t424;
    *(uint8_t*)0x7fff001fedbc = t425;
    *(uint8_t*)0x7fff001fedbb = t426;
    *(uint8_t*)0x7fff001fedba = t427;
    *(uint8_t*)0x7fff001fedb9 = t428;
    *(uint64_t*)0x7fff001fedb8 = v4451;

    // 0x140880e93: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4466;

    // 0x140880ea1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v4479;

    // 0x140880eac: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t429;
    *(uint8_t*)0x7fff001fedb6 = t430;
    *(uint8_t*)0x7fff001fedb5 = t431;
    *(uint8_t*)0x7fff001fedb4 = t432;
    *(uint8_t*)0x7fff001fedb3 = t433;
    *(uint8_t*)0x7fff001fedb2 = t434;
    *(uint8_t*)0x7fff001fedb1 = t435;
    *(uint64_t*)0x7fff001fedb0 = v4492;

    // 0x140880eb7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4505;

    // 0x140880ec5: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t436;
    *(uint8_t*)0x7fff001fed46 = t437;
    *(uint8_t*)0x7fff001fed45 = t438;
    *(uint8_t*)0x7fff001fed44 = t439;
    *(uint8_t*)0x7fff001fed43 = t440;
    *(uint8_t*)0x7fff001fed42 = t441;
    *(uint8_t*)0x7fff001fed41 = t442;
    *(uint64_t*)0x7fff001fed40 = v4518;

    // 0x140880ed3: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t443;
    *(uint8_t*)0x7fff001fece6 = t444;
    *(uint8_t*)0x7fff001fece5 = t445;
    *(uint8_t*)0x7fff001fece4 = t446;
    *(uint8_t*)0x7fff001fece3 = t447;
    *(uint8_t*)0x7fff001fece2 = t448;
    *(uint8_t*)0x7fff001fece1 = t449;
    *(uint64_t*)0x7fff001fece0 = v4531;

    // 0x140880ee1: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4544;

    // 0x140880ef8: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t450;
    *(uint32_t*)0x7fff001fedc0 = t451;

    // 0x140880f05: mov ecx, edi
    *(bytes<0>*)<sym> = t398;

    // 0x140880f07: and ecx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x140880f1e: and esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t453;

    // 0x140880f21: mov eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t355;

    // 0x140880f86: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4738;

    // 0x140880f97: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4759;

    // 0x140880fdf: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fecb7 = t454;
    *(uint8_t*)0x7fff001fecb6 = t455;
    *(uint8_t*)0x7fff001fecb5 = t456;
    *(uint8_t*)0x7fff001fecb4 = t457;
    *(uint8_t*)0x7fff001fecb3 = t458;
    *(uint8_t*)0x7fff001fecb2 = t459;
    *(uint8_t*)0x7fff001fecb1 = t460;
    *(uint64_t*)0x7fff001fecb0 = v4837;

    // 0x140881017: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t461;
    *(uint8_t*)0x7fff001fed0e = t462;
    *(uint8_t*)0x7fff001fed0d = t463;
    *(uint8_t*)0x7fff001fed0c = t464;
    *(uint8_t*)0x7fff001fed0b = t465;
    *(uint8_t*)0x7fff001fed0a = t466;
    *(uint8_t*)0x7fff001fed09 = t467;
    *(uint64_t*)0x7fff001fed08 = v4910;

    // 0x14088101e: mov qword ptr [rsi + r9], r10
    *(uint8_t*)0x7fff001fecb7 = t461;
    *(uint8_t*)0x7fff001fecb6 = t462;
    *(uint8_t*)0x7fff001fecb5 = t463;
    *(uint8_t*)0x7fff001fecb4 = t464;
    *(uint8_t*)0x7fff001fecb3 = t465;
    *(uint8_t*)0x7fff001fecb2 = t466;
    *(uint8_t*)0x7fff001fecb1 = t467;
    *(uint64_t*)0x7fff001fecb0 = v4910;

    // 0x14088104f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x14088106a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x4c;
    *(uint8_t*)0x7fff001fedee = 0xb8;
    *(uint8_t*)0x7fff001feded = 0x12;
    *(uint8_t*)0x7fff001fedec = 0x1b;
    *(uint8_t*)0x7fff001fedeb = 0x30;
    *(uint8_t*)0x7fff001fedea = 0xee;
    *(uint8_t*)0x7fff001fede9 = 0xd6;
    *(uint64_t*)0x7fff001fede8 = v5000;

    // 0x140881085: mov qword ptr [rax + r8], rsi
    *(uint64_t*)0x7fff001fecb0 = v5048;

    // 0x1408810be: mov dword ptr [rcx + r8], eax
    *(uint32_t*)0x7fff001fecb0 = 0xfcf597eb;

    // 0x140881104: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xcd;
    *(uint8_t*)0x7fff001fecb6 = 0xa7;
    *(uint8_t*)0x7fff001fecb5 = 0xf1;
    *(uint8_t*)0x7fff001fecb4 = 0xe6;
    *(uint8_t*)0x7fff001fecb3 = 0xc;
    *(uint8_t*)0x7fff001fecb2 = 0xc9;
    *(uint8_t*)0x7fff001fecb1 = 0x97;
    *(uint64_t*)0x7fff001fecb0 = v5175;

    // 0x14088114a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v5263;

    // 0x1408812d9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5718;

    // 0x1408812e0: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t475;
    *(uint8_t*)0x7fff001fed6e = t476;
    *(uint8_t*)0x7fff001fed6d = t477;
    *(uint8_t*)0x7fff001fed6c = t478;
    *(uint8_t*)0x7fff001fed6b = t479;
    *(uint8_t*)0x7fff001fed6a = t480;
    *(uint8_t*)0x7fff001fed69 = t481;
    *(uint64_t*)0x7fff001fed68 = v5733;

    // 0x140881332: cmp rbx, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x14088133d: and ecx, eax
    *(bytes<0>*)<sym> = t483;

    // 0x140881342: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t484;
    *(uint8_t*)0x7fff001fed5e = t485;
    *(uint8_t*)0x7fff001fed5d = t486;
    *(uint8_t*)0x7fff001fed5c = t487;
    *(uint8_t*)0x7fff001fed5b = t488;
    *(uint8_t*)0x7fff001fed5a = t489;
    *(uint8_t*)0x7fff001fed59 = t490;
    *(uint64_t*)0x7fff001fed58 = v5848;

    // 0x140881361: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5885;

    // 0x1408813b9: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5512;

    // 0x1408813ea: mov edx, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1408813f5: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6055;

    // 0x140881401: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6077;

    // 0x140881494: mov edi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t398;

    // 0x1408814b8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6289;

    // 0x1408814dd: and r12d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t492;

    // 0x140881524: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6247;

    // 0x1408815a0: and ebx, 0xfe56cb9
    *(bytes<0>*)<sym> = t493;

    // 0x1408815a6: cmp r8, rsi
    *(bytes<0>*)<sym> = t494;

    // 0x1408815a9: adc eax, 0
    *(bytes<0>*)<sym> = t495;

    // 0x1408815af: cmp r8, rdx
    *(bytes<0>*)<sym> = t496;

    // 0x1408815b2: sbb eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1408815b4: add eax, 0x7f2b65c
    *(bytes<0>*)<sym> = t498;

    // 0x140881673: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t499;
    *(uint8_t*)0x7fff001fee46 = t500;
    *(uint8_t*)0x7fff001fee45 = t501;
    *(uint8_t*)0x7fff001fee44 = t502;
    *(uint8_t*)0x7fff001fee43 = t503;
    *(uint8_t*)0x7fff001fee42 = t504;
    *(uint8_t*)0x7fff001fee41 = t505;
    *(uint64_t*)0x7fff001fee40 = v6514;

    // 0x140881677: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t506;
    *(uint8_t*)0x7fff001fee4e = t507;
    *(uint8_t*)0x7fff001fee4d = t508;
    *(uint8_t*)0x7fff001fee4c = t509;
    *(uint8_t*)0x7fff001fee4b = t510;
    *(uint8_t*)0x7fff001fee4a = t511;
    *(uint8_t*)0x7fff001fee49 = t512;
    *(uint64_t*)0x7fff001fee48 = v6790;

    // 0x140881682: movzx eax, al
    *(bytes<0>*)<sym> = t513;
    *(bytes<0>*)<sym> = t514;

    // 0x14088168f: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t515;
    *(uint8_t*)0x7fff001fee76 = t516;
    *(uint8_t*)0x7fff001fee75 = t517;
    *(uint8_t*)0x7fff001fee74 = t518;
    *(uint8_t*)0x7fff001fee73 = t519;
    *(uint8_t*)0x7fff001fee72 = t520;
    *(uint8_t*)0x7fff001fee71 = t521;
    *(uint64_t*)0x7fff001fee70 = v6892;

    // 0x1408816b4: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6934;

    // 0x1408816bc: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v6915;

    // 0x140881741: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t522;
    *(uint8_t*)0x7fff001fef2e = t523;
    *(uint8_t*)0x7fff001fef2d = t524;
    *(uint8_t*)0x7fff001fef2c = t525;
    *(uint8_t*)0x7fff001fef2b = t526;
    *(uint8_t*)0x7fff001fef2a = t527;
    *(uint8_t*)0x7fff001fef29 = t528;
    *(uint64_t*)0x7fff001fef28 = v7082;

    // 0x1408817a8: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7193;

    // 0x1408817f9: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v7312;

    // 0x140881887: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t529;
    *(uint8_t*)0x7fff001fefde = t530;
    *(uint8_t*)0x7fff001fefdd = t531;
    *(uint8_t*)0x7fff001fefdc = t532;
    *(uint8_t*)0x7fff001fefdb = t533;
    *(uint8_t*)0x7fff001fefda = t534;
    *(uint8_t*)0x7fff001fefd9 = t535;
    *(uint64_t*)0x7fff001fefd8 = v7477;

    // 0x14047e962: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x14047e967;

    // 0x14047e96f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x14047e973;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t536;
    *(uint8_t*)0x7fff001feff6 = t537;
    *(uint8_t*)0x7fff001feff5 = t538;
    *(uint8_t*)0x7fff001feff4 = t539;
    *(uint8_t*)0x7fff001feff3 = t540;
    *(uint8_t*)0x7fff001feff2 = t541;
    *(uint8_t*)0x7fff001feff1 = t542;
    *(uint64_t*)0x7fff001feff0 = v7754;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t543;
    *(uint8_t*)0x7fff001fefee = t544;
    *(uint8_t*)0x7fff001fefed = t545;
    *(uint8_t*)0x7fff001fefec = t546;
    *(uint8_t*)0x7fff001fefeb = t547;
    *(uint8_t*)0x7fff001fefea = t548;
    *(uint8_t*)0x7fff001fefe9 = t549;
    *(uint64_t*)0x7fff001fefe8 = v7784;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x68b8593b3d2b5440: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t550;
    *(uint8_t*)0x598286230c4c21a0 = t550;

    // 0x68b8593b3d2b5442: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t551;
    *(uint8_t*)0x598286230c4c21a0 = t551;

    // 0x68b8593b3d2b5444: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t552;
    *(uint8_t*)0x598286230c4c21a0 = t552;

    // 0x68b8593b3d2b5446: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t553;
    *(uint8_t*)0x598286230c4c21a0 = t553;

    // 0x68b8593b3d2b5448: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t554;
    *(uint8_t*)0x598286230c4c21a0 = t554;

    // 0x68b8593b3d2b544a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t555;
    *(uint8_t*)0x598286230c4c21a0 = t555;

    // 0x68b8593b3d2b544c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t556;
    *(uint8_t*)0x598286230c4c21a0 = t556;

    // 0x68b8593b3d2b544e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t557;
    *(uint8_t*)0x598286230c4c21a0 = t557;

    // 0x68b8593b3d2b5450: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t558;
    *(uint8_t*)0x598286230c4c21a0 = t558;

    // 0x68b8593b3d2b5452: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t559;
    *(uint8_t*)0x598286230c4c21a0 = t559;

    // 0x68b8593b3d2b5454: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t560;
    *(uint8_t*)0x598286230c4c21a0 = t560;

    // 0x68b8593b3d2b5456: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t561;
    *(uint8_t*)0x598286230c4c21a0 = t561;

    // 0x68b8593b3d2b5458: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t562;
    *(uint8_t*)0x598286230c4c21a0 = t562;

    // 0x68b8593b3d2b545a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t563;
    *(uint8_t*)0x598286230c4c21a0 = t563;

    // 0x68b8593b3d2b545c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t564;
    *(uint8_t*)0x598286230c4c21a0 = t564;

    // 0x68b8593b3d2b545e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t565;
    *(uint8_t*)0x598286230c4c21a0 = t565;

    // 0x68b8593b3d2b5460: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t566;
    *(uint8_t*)0x598286230c4c21a0 = t566;

    // 0x68b8593b3d2b5462: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t567;
    *(uint8_t*)0x598286230c4c21a0 = t567;

    // 0x68b8593b3d2b5464: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t568;
    *(uint8_t*)0x598286230c4c21a0 = t568;

    // 0x68b8593b3d2b5466: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t569;
    *(uint8_t*)0x598286230c4c21a0 = t569;

    // 0x68b8593b3d2b5468: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t570;
    *(uint8_t*)0x598286230c4c21a0 = t570;

    // 0x68b8593b3d2b546a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t571;
    *(uint8_t*)0x598286230c4c21a0 = t571;

    // 0x68b8593b3d2b546c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t572;
    *(uint8_t*)0x598286230c4c21a0 = t572;

    // 0x68b8593b3d2b546e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t573;
    *(uint8_t*)0x598286230c4c21a0 = t573;

    // 0x68b8593b3d2b5470: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t574;
    *(uint8_t*)0x598286230c4c21a0 = t574;

    // 0x68b8593b3d2b5472: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t575;
    *(uint8_t*)0x598286230c4c21a0 = t575;

    // 0x68b8593b3d2b5474: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t576;
    *(uint8_t*)0x598286230c4c21a0 = t576;

    // 0x68b8593b3d2b5476: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t577;
    *(uint8_t*)0x598286230c4c21a0 = t577;

    // 0x68b8593b3d2b5478: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t578;
    *(uint8_t*)0x598286230c4c21a0 = t578;

    // 0x68b8593b3d2b547a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t579;
    *(uint8_t*)0x598286230c4c21a0 = t579;

    // 0x68b8593b3d2b547c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t580;
    *(uint8_t*)0x598286230c4c21a0 = t580;

    // 0x68b8593b3d2b547e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t581;
    *(uint8_t*)0x598286230c4c21a0 = t581;

    // 0x68b8593b3d2b5480: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t582;
    *(uint8_t*)0x598286230c4c21a0 = t582;

    // 0x68b8593b3d2b5482: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t583;
    *(uint8_t*)0x598286230c4c21a0 = t583;

    // 0x68b8593b3d2b5484: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t584;
    *(uint8_t*)0x598286230c4c21a0 = t584;

    // 0x68b8593b3d2b5486: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t585;
    *(uint8_t*)0x598286230c4c21a0 = t585;

    // 0x68b8593b3d2b5488: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t586;
    *(uint8_t*)0x598286230c4c21a0 = t586;

    // 0x68b8593b3d2b548a: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t587;
    *(uint8_t*)0x598286230c4c21a0 = t587;

    // 0x68b8593b3d2b548c: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t588;
    *(uint8_t*)0x598286230c4c21a0 = t588;

    // 0x68b8593b3d2b548e: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t589;
    *(uint8_t*)0x598286230c4c21a0 = t589;

    // 0x68b8593b3d2b5490: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t590;
    *(uint8_t*)0x598286230c4c21a0 = t590;

    // 0x68b8593b3d2b5492: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t591;
    *(uint8_t*)0x598286230c4c21a0 = t591;

    // 0x68b8593b3d2b5494: add byte ptr [rax], al
    *(uint8_t*)0x598286230c4c21a0 = t592;
    *(uint8_t*)0x598286230c4c21a0 = t592;
```
