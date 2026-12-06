# Devirtualized pseudocode — chain driver_1403fbd0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fbd0b` |
| seed | `0x2143bb161832f87c` |
| insns_emulated | `3704` |
| expected_insns | `1065` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0c9116581c705a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 993 |
| raw mem_writes | 6414 |
| stmts after lifting | 2337 |
| constant-only writes before fold | 1291 |
| constant-only writes after fold  | 1291 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 720 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0xb0c9116581c6f182
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb0c9116581c705a6
```

## CSE common sub-expressions

```
    t1 = (v3115 ^ v3113)
    t2 = (v3117 * v3113)
    t3 = (v3128 >> 0x3c)
    t4 = (v3154 >> 0x20)
    t5 = zext<?>(v3165)
    t6 = (v3158 >> (zext<64>(extract<7:0>(v3130)) & 0x3f))
    t7 = (v3168 ^ v3124)
    t8 = (v3175 * v3113)
    t9 = (v3188 ^ v3186)
   t10 = (v3190 * v3186)
   t11 = (v3201 >> 0x3c)
   t12 = (v3210 >> 0x20)
   t13 = zext<?>(v3221)
   t14 = (v3214 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t15 = (v3224 ^ v3197)
   t16 = (v3231 * v3186)
   t17 = (v3182 ^ v3238)
   t18 = (v3270 ^ v3263)
   t19 = concat(0x0, ((v3284 == 0) ? 0x1 : 0x0))
   t20 = (v3312 ^ v3310)
   t21 = (v3325 * v3310)
   t22 = (v3336 >> 0x3c)
   t23 = (v3345 >> 0x20)
   t24 = zext<?>(v3360)
   t25 = (v3353 >> (zext<64>(extract<7:0>(v3338)) & 0x3f))
   t26 = (v3363 ^ v3332)
   t27 = (v3370 * v3310)
   t28 = (v3377 ^ v3238)
   t29 = (v3399 ^ v3381)
   t30 = concat(0x0, ((v3413 == 0) ? 0x1 : 0x0))
   t31 = (v3430 ^ v3428)
   t32 = (v3432 * v3428)
   t33 = (v3443 >> 0x3c)
   t34 = (v3452 >> 0x20)
   t35 = zext<?>(v3463)
   t36 = (v3456 >> (zext<64>(extract<7:0>(v3445)) & 0x3f))
   t37 = (v3466 ^ v3439)
   t38 = (v3473 * v3428)
   t39 = (v3480 ^ v3238)
   t40 = concat(0x0, ((v3513 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3513 == 0) ? 0x1 : 0x0))
   t42 = (v3556 ^ v3554)
   t43 = (v3558 * v3554)
   t44 = (v3569 >> 0x3c)
   t45 = (v3595 >> 0x1e)
   t46 = zext<?>(v3606)
   t47 = (v3599 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
   t48 = (v3609 ^ v3565)
   t49 = (v3616 * v3554)
   t50 = (v3629 ^ v3627)
   t51 = (v3631 * v3627)
   t52 = (v3642 >> 0x3c)
   t53 = (v3651 >> 0x1e)
   t54 = zext<?>(v3662)
   t55 = (v3655 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t56 = (v3665 ^ v3638)
   t57 = (v3672 * v3627)
   t58 = (v3679 ^ v3623)
   t59 = (v3690 ^ v3683)
   t60 = (v3701 ^ v3699)
   t61 = (v3716 * v3699)
   t62 = (v3727 >> 0x3c)
   t63 = (v3736 >> 0x1e)
   t64 = zext<?>(v3753)
   t65 = (v3746 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t66 = (v3756 ^ v3723)
   t67 = (v3763 * v3699)
   t68 = (v3770 ^ v3623)
   t69 = (v3792 ^ v3785)
   t70 = (v3794 | v3692)
   t71 = concat(extract<63:8>(v3692), ((v3821 == 1) ? 0x1 : 0x0))
   t72 = (v3703 ^ v3825)
   t73 = (v3827 * v3825)
   t74 = (v3838 >> 0x3c)
   t75 = (v3847 >> 0x1e)
   t76 = zext<?>(v3858)
   t77 = (v3851 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t78 = (v3861 ^ v3834)
   t79 = (v3868 * v3825)
   t80 = concat(extract<63:8>(v3692), 0x0)
   t81 = (v3875 ^ v3623)
   t82 = concat(0x0, ((v3901 == 1) ? 0x1 : 0x0))
   t83 = (v4294 | v4287)
   t84 = (v3426 | v4296)
   t85 = (v4375 * v4368)
   t86 = (v4381 + v4377)
   t87 = (v4402 * v4368)
   t88 = (v4408 + v4404)
   t89 = (v4803 * 0x600000000400)
   t90 = (v4838 * v2055)
   t91 = (v6284 | v3279)
   t92 = concat(extract<63:8>(v6286), ((v6291 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (0x1 & ((v6291 == 1) ? 0x1 : 0x0)))
   t94 = zext<?>(v6303)
   t95 = (v6308 ^ v6306)
   t96 = (v6310 * v6306)
   t97 = (v6321 >> 0x3c)
   t98 = concat(extract<63:8>(v6286), 0x20)
   t99 = (v6330 >> 0x20)
  t100 = zext<?>(v6341)
  t101 = (v6334 >> (zext<64>(extract<7:0>(v6323)) & 0x3f))
  t102 = zext<?>(v6353)
  t103 = (v6344 ^ v6317)
  t104 = (v6361 * v6306)
  t105 = (v6368 ^ v3238)
  t106 = (v6398 - v6390)
  t107 = (v6408 + v6400)
  t108 = (v6410 * v6354)
  t109 = (v6426 ^ v6424)
  t110 = (v6428 * v6424)
  t111 = (v6439 >> 0x3c)
  t112 = concat(extract<63:8>(v6435), 0x9e)
  t113 = (v6448 >> 0x1e)
  t114 = zext<?>(v6461)
  t115 = (v6454 >> (zext<64>(extract<7:0>(v6441)) & 0x3f))
  t116 = (v6418 + v6390)
  t117 = (v6464 ^ v6450)
  t118 = (v6479 * v6424)
  t119 = (v6486 ^ v3623)
  t120 = (v6497 - v6471)
  t121 = (v6490 - v6471)
  t122 = concat(extract<63:8>(v6462), 0xc4)
  t123 = (v6573 + v6521)
  t124 = (v6628 - v6471)
  t125 = (v6654 - v6620)
  t126 = (v6678 + v6670)
  t127 = (v6620 + v5506)
  t128 = (v6704 + v6696)
  t129 = (v7015 * v7017)
  t130 = (v7023 * v7019)
  t131 = (v7025 + v7017)
  t132 = (v7037 - v7017)
  t133 = (v7047 * v7019)
  t134 = (v7049 + v7039)
  t135 = (v6422 * v7093)
  t136 = (v7099 * v7095)
  t137 = (v7105 * v7095)
  t138 = zext<?>(v7126)
  t139 = zext<?>(v7134)
  t140 = (v7101 + v7093)
  t141 = zext<?>(v7157)
  t142 = zext<?>(v7160)
  t143 = zext<?>(v7168)
  t144 = (v7183 >> 0x1d)
  t145 = zext<?>(v7192)
  t146 = zext<?>(v7195)
  t147 = zext<?>(v7212)
  t148 = zext<?>(v7215)
  t149 = concat(0x0, (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7267)
  t151 = zext<?>(v7283)
  t152 = zext<?>(v7292)
  t153 = (v7284 << 0x1d)
  t154 = (v7124 >> 0x3a)
  t155 = concat(0x0, extract<7:0>(v7321))
  t156 = concat(extract<63:8>(v7196), 0x0)
  t157 = concat(extract<63:8>(v7423), (((~(v7380) & ~(v7384)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v7440)
  t159 = zext<?>(v7449)
  t160 = concat(0x7fff001fee, ((v7463 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, ((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)))
  t162 = concat(0x0, (((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)) | (((~(v7380) & ~(v7384)) == 1) ? 0x1 : 0x0)))
  t163 = concat(0x0, ((((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)) | (((~(v7380) & ~(v7384)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7321)))
  t164 = concat(0x0, (extract<7:0>(v7321) - ((((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)) | (((~(v7380) & ~(v7384)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7321))))
  t165 = (v7513 & v7307)
  t166 = (v7515 - v5534)
  t167 = (v7522 + v7107)
  t168 = zext<?>(v7539)
  t169 = (v7540 << 0x3a)
  t170 = (v7530 + v7542)
  t171 = (v7604 * v7612)
  t172 = (v7590 + v7614)
  t173 = (v7622 - v7614)
  t174 = -(v7671)
  t175 = (v7719 - v7717)
  t176 = (v7729 + v7721)
  t177 = (v7731 * v7612)
  t178 = (v7777 * v7612)
  t179 = (v7761 * v7789)
  t180 = (v7795 * v7791)
  t181 = (v7797 + v7789)
  t182 = -(v7789)
  t183 = (v7819 * v7791)
  t184 = (v7821 + v7811)
  t185 = (v7860 + v7763)
  t186 = (v7876 - v7868)
  t187 = (v7888 + v7886)
  t188 = (v7767 - v7785)
  t189 = (v7966 + v7958)
  t190 = (v7988 + v7980)
  t191 = (v8010 + v8002)
  t192 = (v8032 + v8024)
  t193 = (v8054 + v7785)
  t194 = (v8102 + v8094)
  t195 = (v8104 + v6720)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<31:0>(v3130)
  t281 = extract<31:0>(v3203)
  t282 = extract<63:56>(v3279)
  t283 = extract<55:48>(v3279)
  t284 = extract<47:40>(v3279)
  t285 = extract<39:32>(v3279)
  t286 = extract<31:24>(v3279)
  t287 = extract<23:16>(v3279)
  t288 = extract<15:8>(v3279)
  t289 = extract<63:56>(v3111)
  t290 = extract<55:48>(v3111)
  t291 = extract<47:40>(v3111)
  t292 = extract<39:32>(v3111)
  t293 = extract<31:24>(v3111)
  t294 = extract<23:16>(v3111)
  t295 = extract<15:8>(v3111)
  t296 = extract<31:0>(v3338)
  t297 = extract<63:56>(v3238)
  t298 = extract<55:48>(v3238)
  t299 = extract<47:40>(v3238)
  t300 = extract<39:32>(v3238)
  t301 = extract<31:24>(v3238)
  t302 = extract<23:16>(v3238)
  t303 = extract<15:8>(v3238)
  t304 = extract<63:56>(v3408)
  t305 = extract<55:48>(v3408)
  t306 = extract<47:40>(v3408)
  t307 = extract<39:32>(v3408)
  t308 = extract<31:24>(v3408)
  t309 = extract<23:16>(v3408)
  t310 = extract<15:8>(v3408)
  t311 = extract<31:0>(v3445)
  t312 = (v3484 - v3491)
  t313 = extract<31:0>(v3571)
  t314 = extract<31:0>(v3644)
  t315 = extract<63:56>(v3541)
  t316 = extract<55:48>(v3541)
  t317 = extract<47:40>(v3541)
  t318 = extract<39:32>(v3541)
  t319 = extract<31:24>(v3541)
  t320 = extract<23:16>(v3541)
  t321 = extract<15:8>(v3541)
  t322 = extract<31:0>(v3729)
  t323 = extract<63:56>(v3623)
  t324 = extract<55:48>(v3623)
  t325 = extract<47:40>(v3623)
  t326 = extract<39:32>(v3623)
  t327 = extract<31:24>(v3623)
  t328 = extract<23:16>(v3623)
  t329 = extract<15:8>(v3623)
  t330 = extract<31:0>(v3840)
  t331 = (v3886 - v3893)
  t332 = extract<63:56>(v4383)
  t333 = extract<55:48>(v4383)
  t334 = extract<47:40>(v4383)
  t335 = extract<39:32>(v4383)
  t336 = extract<31:24>(v4383)
  t337 = extract<23:16>(v4383)
  t338 = extract<15:8>(v4383)
  t339 = extract<63:56>(v4410)
  t340 = extract<55:48>(v4410)
  t341 = extract<47:40>(v4410)
  t342 = extract<39:32>(v4410)
  t343 = extract<31:24>(v4410)
  t344 = extract<23:16>(v4410)
  t345 = extract<15:8>(v4410)
  t346 = extract<63:56>(v4807)
  t347 = extract<55:48>(v4807)
  t348 = extract<47:40>(v4807)
  t349 = extract<39:32>(v4807)
  t350 = extract<31:24>(v4807)
  t351 = extract<23:16>(v4807)
  t352 = extract<15:8>(v4807)
  t353 = extract<63:56>(v4840)
  t354 = extract<55:48>(v4840)
  t355 = extract<47:40>(v4840)
  t356 = extract<39:32>(v4840)
  t357 = extract<31:24>(v4840)
  t358 = extract<23:16>(v4840)
  t359 = extract<15:8>(v4840)
  t360 = extract<63:56>(v5521)
  t361 = extract<55:48>(v5521)
  t362 = extract<47:40>(v5521)
  t363 = extract<39:32>(v5521)
  t364 = extract<31:24>(v5521)
  t365 = extract<23:16>(v5521)
  t366 = extract<15:8>(v5521)
  t367 = extract<63:56>(v5534)
  t368 = extract<55:48>(v5534)
  t369 = extract<47:40>(v5534)
  t370 = extract<39:32>(v5534)
  t371 = extract<31:24>(v5534)
  t372 = extract<23:16>(v5534)
  t373 = extract<15:8>(v5534)
  t374 = extract<63:56>(v5547)
  t375 = extract<55:48>(v5547)
  t376 = extract<47:40>(v5547)
  t377 = extract<39:32>(v5547)
  t378 = extract<31:24>(v5547)
  t379 = extract<23:16>(v5547)
  t380 = extract<15:8>(v5547)
  t381 = extract<63:56>(v5560)
  t382 = extract<55:48>(v5560)
  t383 = extract<47:40>(v5560)
  t384 = extract<39:32>(v5560)
  t385 = extract<31:24>(v5560)
  t386 = extract<23:16>(v5560)
  t387 = extract<15:8>(v5560)
  t388 = extract<63:56>(v5573)
  t389 = extract<55:48>(v5573)
  t390 = extract<47:40>(v5573)
  t391 = extract<39:32>(v5573)
  t392 = extract<31:24>(v5573)
  t393 = extract<23:16>(v5573)
  t394 = extract<15:8>(v5573)
  t395 = (0x1 & ((v6291 == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v6302)
  t397 = extract<31:0>(v6323)
  t398 = (extract<31:0>(v6351) & v6303)
  t399 = extract<63:56>(v6372)
  t400 = extract<55:48>(v6372)
  t401 = extract<47:40>(v6372)
  t402 = extract<39:32>(v6372)
  t403 = extract<31:24>(v6372)
  t404 = extract<23:16>(v6372)
  t405 = extract<15:8>(v6372)
  t406 = extract<31:0>(v6441)
  t407 = extract<63:56>(v6720)
  t408 = extract<55:48>(v6720)
  t409 = extract<47:40>(v6720)
  t410 = extract<39:32>(v6720)
  t411 = extract<31:24>(v6720)
  t412 = extract<23:16>(v6720)
  t413 = extract<15:8>(v6720)
  t414 = extract<63:56>(v6422)
  t415 = extract<55:48>(v6422)
  t416 = extract<47:40>(v6422)
  t417 = extract<39:32>(v6422)
  t418 = extract<31:24>(v6353)
  t419 = extract<23:16>(v6353)
  t420 = extract<15:8>(v6353)
  t421 = extract<63:56>(v7107)
  t422 = extract<55:48>(v7107)
  t423 = extract<47:40>(v7107)
  t424 = extract<39:32>(v7107)
  t425 = extract<31:24>(v7107)
  t426 = extract<23:16>(v7107)
  t427 = extract<15:8>(v7107)
  t428 = extract<31:0>(v7124)
  t429 = (v7157 & 0x1fffffff)
  t430 = (v7134 & 0x1fffffff)
  t431 = extract<31:0>(v7185)
  t432 = (v7192 & 0x1fffffff)
  t433 = -(v7168)
  t434 = (v7212 & 0x1fffffff)
  t435 = -(extract<31:0>(v7255))
  t436 = (0x1fffffff & v7283)
  t437 = (v7292 - v7267)
  t438 = extract<63:56>(v7388)
  t439 = extract<55:48>(v7388)
  t440 = extract<47:40>(v7388)
  t441 = extract<39:32>(v7388)
  t442 = extract<31:24>(v7388)
  t443 = extract<23:16>(v7388)
  t444 = extract<15:8>(v7388)
  t445 = extract<63:56>(v7085)
  t446 = extract<55:48>(v7085)
  t447 = extract<47:40>(v7085)
  t448 = extract<39:32>(v7085)
  t449 = extract<31:24>(v7085)
  t450 = extract<23:16>(v7085)
  t451 = extract<15:8>(v7085)
  t452 = extract<63:56>(v7423)
  t453 = extract<55:48>(v7423)
  t454 = extract<47:40>(v7423)
  t455 = extract<39:32>(v7423)
  t456 = extract<31:24>(v7423)
  t457 = extract<23:16>(v7423)
  t458 = extract<15:8>(v7423)
  t459 = (v7215 + extract<31:0>(v7255))
  t460 = -(v7440)
  t461 = (v7449 & 0x1fffffff)
  t462 = (extract<7:0>(v7321) - ((((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7463 == 1) ? 0x1 : 0x0)) | (((~(v7380) & ~(v7384)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7321)))
  t463 = zext<?>(v7538)
  t464 = extract<63:56>(v7563)
  t465 = extract<55:48>(v7563)
  t466 = extract<47:40>(v7563)
  t467 = extract<39:32>(v7563)
  t468 = extract<31:24>(v7563)
  t469 = extract<23:16>(v7563)
  t470 = extract<15:8>(v7563)
  t471 = extract<63:56>(v7650)
  t472 = extract<55:48>(v7650)
  t473 = extract<47:40>(v7650)
  t474 = extract<39:32>(v7650)
  t475 = extract<31:24>(v7650)
  t476 = extract<23:16>(v7650)
  t477 = extract<15:8>(v7650)
  t478 = extract<63:56>(v7685)
  t479 = extract<55:48>(v7685)
  t480 = extract<47:40>(v7685)
  t481 = extract<39:32>(v7685)
  t482 = extract<31:24>(v7685)
  t483 = extract<23:16>(v7685)
  t484 = extract<15:8>(v7685)
  t485 = extract<63:56>(v7704)
  t486 = extract<55:48>(v7704)
  t487 = extract<47:40>(v7704)
  t488 = extract<39:32>(v7704)
  t489 = extract<31:24>(v7704)
  t490 = extract<23:16>(v7704)
  t491 = extract<15:8>(v7704)
  t492 = extract<63:56>(v7837)
  t493 = extract<55:48>(v7837)
  t494 = extract<47:40>(v7837)
  t495 = extract<39:32>(v7837)
  t496 = extract<31:24>(v7837)
  t497 = extract<23:16>(v7837)
  t498 = extract<15:8>(v7837)
  t499 = extract<63:56>(v7904)
  t500 = extract<55:48>(v7904)
  t501 = extract<47:40>(v7904)
  t502 = extract<39:32>(v7904)
  t503 = extract<31:24>(v7904)
  t504 = extract<23:16>(v7904)
  t505 = extract<15:8>(v7904)
  t506 = extract<7:0>(v8180)
  t507 = (0x2 * extract<7:0>(v8180))
  t508 = (0x3 * extract<7:0>(v8180))
  t509 = (0x4 * extract<7:0>(v8180))
  t510 = (0x5 * extract<7:0>(v8180))
  t511 = (0x6 * extract<7:0>(v8180))
  t512 = (0x7 * extract<7:0>(v8180))
  t513 = (0x8 * extract<7:0>(v8180))
  t514 = (0x9 * extract<7:0>(v8180))
  t515 = (0xa * extract<7:0>(v8180))
  t516 = (0xb * extract<7:0>(v8180))
  t517 = (0xc * extract<7:0>(v8180))
  t518 = (0xd * extract<7:0>(v8180))
  t519 = (0xe * extract<7:0>(v8180))
  t520 = (0xf * extract<7:0>(v8180))
  t521 = (0x10 * extract<7:0>(v8180))
  t522 = (0x11 * extract<7:0>(v8180))
  t523 = (0x12 * extract<7:0>(v8180))
  t524 = (0x13 * extract<7:0>(v8180))
  t525 = (0x14 * extract<7:0>(v8180))
  t526 = (0x15 * extract<7:0>(v8180))
  t527 = (0x16 * extract<7:0>(v8180))
  t528 = (0x17 * extract<7:0>(v8180))
  t529 = (0x18 * extract<7:0>(v8180))
  t530 = (0x19 * extract<7:0>(v8180))
  t531 = (0x1a * extract<7:0>(v8180))
  t532 = (0x1b * extract<7:0>(v8180))
  t533 = (0x1c * extract<7:0>(v8180))
  t534 = (0x1d * extract<7:0>(v8180))
  t535 = (0x1e * extract<7:0>(v8180))
  t536 = (0x1f * extract<7:0>(v8180))
  t537 = (0x20 * extract<7:0>(v8180))
  t538 = (0x21 * extract<7:0>(v8180))
  t539 = (0x22 * extract<7:0>(v8180))
  t540 = (0x23 * extract<7:0>(v8180))
  t541 = (0x24 * extract<7:0>(v8180))
  t542 = (0x25 * extract<7:0>(v8180))
  t543 = (0x26 * extract<7:0>(v8180))
  t544 = (0x27 * extract<7:0>(v8180))
  t545 = (0x28 * extract<7:0>(v8180))
  t546 = (0x29 * extract<7:0>(v8180))
  t547 = (0x2a * extract<7:0>(v8180))
  t548 = (0x2b * extract<7:0>(v8180))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c6dc3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14209e2ce: mov rbp, rsp
    rbp = v2770;

    // 0x14209e2d8: mov r13, r12
    r13 = v2673;

    // 0x14209e2db: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14209e2ea: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14209e304: mov r8, rdx
    r8 = v2826;

    // 0x14209e312: mov rdx, rcx
    rdx = v2794;

    // 0x14209e328: mov rdi, rdx
    rdi = v2845;

    // 0x14209e340: mov rdx, rax
    rdx = v2893;

    // 0x14209e36d: sub rcx, rdx
    rcx = v2949;

    // 0x14209e3de: imul rsi, rax
    rsi = v3078;

    // 0x14209e3e5: mov r10, rsi
    r10 = v3090;

    // 0x14209e3ec: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14209e3fb: mov r8, rax
    r8 = v3111;

    // 0x14209e3fe: xor r8, rdi
    r8 = t1;

    // 0x14209e401: imul r8, rdi
    r8 = t2;

    // 0x14209e405: mov rsi, r8
    rsi = v3124;

    // 0x14209e408: shr rsi, 0x3c
    rsi = t3;

    // 0x14209e415: mov rdx, r8
    rdx = v3124;

    // 0x14209e41a: shr rdx, cl
    rdx = t4;

    // 0x14209e41d: mov ecx, esi
    rcx = t5;

    // 0x14209e41f: shr rdx, cl
    rdx = t6;

    // 0x14209e422: xor rdx, r8
    rdx = t7;

    // 0x14209e425: imul rdx, rdi
    rdx = t8;

    // 0x14209e433: mov r8, rax
    r8 = v3111;

    // 0x14209e436: xor r8, rdi
    r8 = t9;

    // 0x14209e439: imul r8, rdi
    r8 = t10;

    // 0x14209e43d: mov rsi, r8
    rsi = v3197;

    // 0x14209e440: shr rsi, 0x3c
    rsi = t11;

    // 0x14209e444: mov r9, r8
    r9 = v3197;

    // 0x14209e449: shr r9, cl
    r9 = t12;

    // 0x14209e44c: mov ecx, esi
    rcx = t13;

    // 0x14209e44e: shr r9, cl
    r9 = t14;

    // 0x14209e451: xor r9, r8
    r9 = t15;

    // 0x14209e454: imul r9, rdi
    r9 = t16;

    // 0x14209e458: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14209e467: xor rdx, r9
    rdx = t17;

    // 0x14209e476: xor rcx, rdx
    rcx = t18;

    // 0x14209e480: setne sil
    rsi = t19;

    // 0x14209e492: mov rdi, rax
    rdi = v3111;

    // 0x14209e499: xor rdi, rdx
    rdi = t20;

    // 0x14209e49c: imul rdi, rdx
    rdi = t21;

    // 0x14209e4a0: mov rsi, rdi
    rsi = v3332;

    // 0x14209e4a3: shr rsi, 0x3c
    rsi = t22;

    // 0x14209e4a7: mov r8, rdi
    r8 = v3332;

    // 0x14209e4af: shr r8, cl
    r8 = t23;

    // 0x14209e4b2: mov ecx, esi
    rcx = t24;

    // 0x14209e4b4: shr r8, cl
    r8 = t25;

    // 0x14209e4b7: xor r8, rdi
    r8 = t26;

    // 0x14209e4ba: imul r8, rdx
    r8 = t27;

    // 0x14209e4be: xor r8, r9
    r8 = t28;

    // 0x14209e4d5: xor rcx, r8
    rcx = t29;

    // 0x14209e4df: setne r12b
    r12 = t30;

    // 0x14209e4ed: mov rdi, rax
    rdi = v3111;

    // 0x14209e4f0: xor rdi, rdx
    rdi = t31;

    // 0x14209e4f3: imul rdi, rdx
    rdi = t32;

    // 0x14209e4f7: mov rsi, rdi
    rsi = v3439;

    // 0x14209e4fa: shr rsi, 0x3c
    rsi = t33;

    // 0x14209e4fe: mov r8, rdi
    r8 = v3439;

    // 0x14209e503: shr r8, cl
    r8 = t34;

    // 0x14209e506: mov ecx, esi
    rcx = t35;

    // 0x14209e508: shr r8, cl
    r8 = t36;

    // 0x14209e50b: xor r8, rdi
    r8 = t37;

    // 0x14209e50e: imul r8, rdx
    r8 = t38;

    // 0x14209e512: xor r8, r9
    r8 = t39;

    // 0x14209e526: sete al
    rax = t40;

    // 0x14209e530: setne dl
    rdx = t41;

    // 0x14209e537: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x14209e54f: mov rdi, rax
    rdi = v3541;

    // 0x14209e552: xor rdi, rdx
    rdi = t42;

    // 0x14209e555: imul rdi, rdx
    rdi = t43;

    // 0x14209e559: mov rsi, rdi
    rsi = v3565;

    // 0x14209e55c: shr rsi, 0x3c
    rsi = t44;

    // 0x14209e569: mov r14, rdi
    r14 = v3565;

    // 0x14209e56e: shr r14, cl
    r14 = t45;

    // 0x14209e571: mov ecx, esi
    rcx = t46;

    // 0x14209e573: shr r14, cl
    r14 = t47;

    // 0x14209e576: xor r14, rdi
    r14 = t48;

    // 0x14209e579: imul r14, rdx
    r14 = t49;

    // 0x14209e587: mov rdi, rax
    rdi = v3541;

    // 0x14209e58a: xor rdi, rdx
    rdi = t50;

    // 0x14209e58d: imul rdi, rdx
    rdi = t51;

    // 0x14209e591: mov rsi, rdi
    rsi = v3638;

    // 0x14209e594: shr rsi, 0x3c
    rsi = t52;

    // 0x14209e598: mov r8, rdi
    r8 = v3638;

    // 0x14209e59d: shr r8, cl
    r8 = t53;

    // 0x14209e5a0: mov ecx, esi
    rcx = t54;

    // 0x14209e5a2: shr r8, cl
    r8 = t55;

    // 0x14209e5a5: xor r8, rdi
    r8 = t56;

    // 0x14209e5a8: imul r8, rdx
    r8 = t57;

    // 0x14209e5ac: xor r8, r14
    r8 = t58;

    // 0x14209e5b9: xor rdx, r8
    rdx = t59;

    // 0x14209e5c6: mov r8, rax
    r8 = v3541;

    // 0x14209e5c9: mov rdi, rax
    rdi = v3541;

    // 0x14209e5d3: xor r8, r9
    r8 = t60;

    // 0x14209e5d6: imul r8, r9
    r8 = t61;

    // 0x14209e5da: mov rsi, r8
    rsi = v3723;

    // 0x14209e5dd: shr rsi, 0x3c
    rsi = t62;

    // 0x14209e5e1: mov r10, r8
    r10 = v3723;

    // 0x14209e5eb: shr r10, cl
    r10 = t63;

    // 0x14209e5ee: mov ecx, esi
    rcx = t64;

    // 0x14209e5f0: shr r10, cl
    r10 = t65;

    // 0x14209e5f3: xor r10, r8
    r10 = t66;

    // 0x14209e5f6: imul r10, r9
    r10 = t67;

    // 0x14209e601: xor r10, r14
    r10 = t68;

    // 0x14209e60e: xor rcx, r10
    rcx = t69;

    // 0x14209e614: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2826;

    // 0x14209e61f: or rcx, rdx
    rcx = t70;

    // 0x14209e622: sete dl
    rdx = t71;

    // 0x14209e62f: xor rdi, r11
    rdi = t72;

    // 0x14209e632: imul rdi, r11
    rdi = t73;

    // 0x14209e636: mov rsi, rdi
    rsi = v3834;

    // 0x14209e639: shr rsi, 0x3c
    rsi = t74;

    // 0x14209e63d: mov r10, rdi
    r10 = v3834;

    // 0x14209e642: shr r10, cl
    r10 = t75;

    // 0x14209e645: mov ecx, esi
    rcx = t76;

    // 0x14209e647: shr r10, cl
    r10 = t77;

    // 0x14209e64a: xor r10, rdi
    r10 = t78;

    // 0x14209e64d: imul r10, r11
    r10 = t79;

    // 0x14209e651: and dl, bl
    rdx = t80;

    // 0x14209e653: xor r10, r14
    r10 = t81;

    // 0x14209e668: sete al
    rax = t82;

    // 0x14209e677: mov r14, qword ptr [r13 + 0xf0]
    r14 = v2406;

    // 0x14209e688: mov r8, r14
    r8 = v3927;

    // 0x14209e68b: xor r8, rsi
    r8 = v3929;

    // 0x14209e692: mov rdi, r8
    rdi = v3940;

    // 0x14209e6a0: mov rdx, r8
    rdx = v3940;

    // 0x14209e6be: mov r8, r14
    r8 = v3927;

    // 0x14209e6c1: xor r8, rsi
    r8 = v4001;

    // 0x14209e6c8: mov rdi, r8
    rdi = v4012;

    // 0x14209e6cf: mov r9, r8
    r9 = v4012;

    // 0x14209e6fd: mov r8, r14
    r8 = v3927;

    // 0x14209e700: xor r8, r11
    r8 = v4072;

    // 0x14209e707: mov rdi, r8
    rdi = v4083;

    // 0x14209e70e: mov r10, r8
    r10 = v4083;

    // 0x14209e72a: mov r11, r9
    r11 = v4052;

    // 0x14209e744: mov r9, qword ptr [rbp - 0x20]
    r9 = v2927;

    // 0x14209e75c: mov rdi, r14
    rdi = v3927;

    // 0x14209e75f: xor rdi, r8
    rdi = v4182;

    // 0x14209e766: mov rax, rdi
    rax = v4193;

    // 0x14209e76d: mov r10, rdi
    r10 = v4193;

    // 0x14209e7a9: mov rax, qword ptr [rbp - 0x38]
    rax = v3297;

    // 0x14209e7ad: or rax, qword ptr [rbp - 0x40]
    rax = v4285;

    // 0x14209e7b1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3528;

    // 0x14209e7b5: or rdx, rax
    rdx = t83;

    // 0x14209e7b8: or r12, rdx
    r12 = t84;

    // 0x14209e7cd: or rdx, rax
    rdx = v4323;

    // 0x14209e7d0: or rdx, rcx
    rdx = v4267;

    // 0x14209e7d7: or r12, qword ptr [rbp - 0xb0]
    r12 = v4303;

    // 0x14209e7de: or r12, rdx
    r12 = v4361;

    // 0x14209e7eb: imul rax, r12
    rax = t85;

    // 0x14209e7f9: add rcx, rax
    rcx = t86;

    // 0x14209e80a: imul rax, r12
    rax = t87;

    // 0x14209e818: add rcx, rax
    rcx = t88;

    // 0x14209e82c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2845;

    // 0x14209e857: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2893;

    // 0x14209e85b: add rdx, rsi
    rdx = v4475;

    // 0x14209e865: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2826;

    // 0x14209e86d: add rsi, rcx
    rsi = v4475;

    // 0x14209e877: sub rax, rcx
    rax = v4467;

    // 0x14209e898: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3090;

    // 0x14209e8c0: sub rax, r10
    rax = v4590;

    // 0x14209e8d0: add r10, qword ptr [rbp - 0x50]
    r10 = v3244;

    // 0x14209e8d4: mov rdi, r9
    rdi = v4164;

    // 0x14209e8db: add r10, rcx
    r10 = v4620;

    // 0x14209e8e7: mov rbx, r14
    rbx = v3927;

    // 0x14209e8f9: mov r10, r11
    r10 = v4666;

    // 0x14209e90b: add r10, rcx
    r10 = v4679;

    // 0x14209e90e: mov rdx, rbx
    rdx = v4655;

    // 0x14209e926: mov rsi, r15
    rsi = v4729;

    // 0x14209e92d: add rsi, r10
    rsi = v4694;

    // 0x14209e94a: mov r12, rsi
    r12 = v4742;

    // 0x14209e950: add r12, r12
    r12 = v4770;

    // 0x14209e953: add rsi, rax
    rsi = v4766;

    // 0x14209e956: mov r9, rsi
    r9 = v4785;

    // 0x14209e959: sub rsi, r12
    rsi = v4785;

    // 0x14209e95c: mov rax, qword ptr [rbp - 0x38]
    rax = v4383;

    // 0x14209e960: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14209e967: imul rax, qword ptr [rcx + 0x48]
    rax = t89;

    // 0x14209e980: mov rax, qword ptr [rbp - 0x40]
    rax = v4410;

    // 0x14209e984: imul rax, qword ptr [rcx + 0x100]
    rax = t90;

    // 0x14209e9a2: mov rax, rbx
    rax = v4655;

    // 0x14209e9a9: mov rcx, rax
    rcx = v4889;

    // 0x14209e9c5: mov rdi, r8
    rdi = v4759;

    // 0x14209e9c8: mov r13, r8
    r13 = v4759;

    // 0x14209ea0a: add rdx, rcx
    rdx = v4970;

    // 0x14209ea0d: add rdx, r15
    rdx = v4931;

    // 0x14209ea10: add rbx, r11
    rbx = v4938;

    // 0x14209ea13: add rbx, r8
    rbx = v4964;

    // 0x14209ea16: add rbx, rdx
    rbx = v4988;

    // 0x14209ea26: mov rax, r13
    rax = v4922;

    // 0x14209ea69: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4655;

    // 0x14209ea70: mov r9, rcx
    r9 = v5156;

    // 0x14209ea76: mov r14, rcx
    r14 = v5156;

    // 0x14209ea79: mov r13, rcx
    r13 = v5156;

    // 0x14209ea8a: mov r10, rsi
    r10 = v5185;

    // 0x14209ea98: add r10, rcx
    r10 = v5198;

    // 0x14209eaa2: mov r15, r11
    r15 = v5210;

    // 0x14209eaa9: add r15, r10
    r15 = v5202;

    // 0x14209eaca: mov rdi, r15
    rdi = v5223;

    // 0x14209ead0: mov rax, r15
    rax = v5223;

    // 0x14209ead3: add r15, rdx
    r15 = v5258;

    // 0x14209ead6: add rdi, rdi
    rdi = v5262;

    // 0x14209ead9: mov rdx, r15
    rdx = v5271;

    // 0x14209eadc: sub r15, rdi
    r15 = v5271;

    // 0x14209eb0a: add r8, rdi
    r8 = v5337;

    // 0x14209eb11: add rsi, r8
    rsi = v5345;

    // 0x14209eb18: mov rdi, r13
    rdi = v5169;

    // 0x14209eb26: add rdi, r11
    rdi = v5368;

    // 0x14209eb29: add rdi, rsi
    rdi = v5360;

    // 0x14209eb2c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5240;

    // 0x14209eb30: mov r8, rsi
    r8 = v5404;

    // 0x14209eb47: mov rcx, rsi
    rcx = v5404;

    // 0x14209eb68: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x14209eb6f: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x14209eb76: mov r10, qword ptr [rax + 8]
    r10 = v2048;

    // 0x14209eb7a: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x14209eb85: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x14209eb90: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x14209eb9e: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x14209ebac: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x14209ebba: mov rax, qword ptr [rbp - 0x98]
    rax = v2975;

    // 0x14209ebc1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4479;

    // 0x14209ebd3: mov rax, qword ptr [rbp - 0x88]
    rax = v4504;

    // 0x14209ebda: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4855;

    // 0x14209ec04: mov rax, r8
    rax = v5651;

    // 0x14209ec07: mov r8, qword ptr [rbp - 0x58]
    r8 = v5136;

    // 0x14209ec15: imul rax, qword ptr [rbp - 0x68]
    rax = v5673;

    // 0x14209ec24: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2807;

    // 0x14209ec2b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2794;

    // 0x14209ec63: add rax, rsi
    rax = v5772;

    // 0x14209ec66: sub rcx, rsi
    rcx = v5764;

    // 0x14209ec7b: add rdx, rax
    rdx = v5780;

    // 0x14209ec88: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4634;

    // 0x14209ec9a: mov r12, r13
    r12 = v5169;

    // 0x14209ec9d: mov rdx, r13
    rdx = v5169;

    // 0x14209eca0: xor rdx, rax
    rdx = v5833;

    // 0x14209eca7: mov r8, rdx
    r8 = v5846;

    // 0x14209ecb6: mov r15, rdx
    r15 = v5846;

    // 0x14209ecd5: mov rdx, r13
    rdx = v5169;

    // 0x14209ecd8: xor rdx, rax
    rdx = v5905;

    // 0x14209ecdf: mov r8, rdx
    r8 = v5916;

    // 0x14209ece6: mov rsi, rdx
    rsi = v5916;

    // 0x14209ecf7: mov r14, rsi
    r14 = v5949;

    // 0x14209ed04: mov r11, r13
    r11 = v5169;

    // 0x14209ed07: xor r11, rsi
    r11 = v5958;

    // 0x14209ed0e: mov r8, r11
    r8 = v5969;

    // 0x14209ed15: mov rdx, r11
    rdx = v5969;

    // 0x14209ed3b: mov rsi, r13
    rsi = v5169;

    // 0x14209ed3e: xor rsi, rax
    rsi = v6024;

    // 0x14209ed45: mov r8, rsi
    r8 = v6035;

    // 0x14209ed4c: mov r11, rsi
    r11 = v6035;

    // 0x14209eda4: mov r11, r13
    r11 = v5169;

    // 0x14209eda7: xor r11, rsi
    r11 = v6148;

    // 0x14209edae: mov r8, r11
    r8 = v6159;

    // 0x14209edb5: mov r14, r11
    r14 = v6159;

    // 0x14209ede8: mov r15, rcx
    r15 = v6224;

    // 0x14209edef: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x14209edf3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3046;

    // 0x14209ee07: sub rsi, rax
    rsi = v6270;

    // 0x14209ee0a: imul rsi, rcx
    rsi = v6272;

    // 0x14209ee0e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3408;

    // 0x14209ee15: or rcx, qword ptr [rbp - 0xa0]
    rcx = t91;

    // 0x14209ee1c: sete cl
    rcx = t92;

    // 0x14209ee1f: and dl, cl
    rdx = t93;

    // 0x14209ee21: movzx edx, dl
    rdx = t94;

    // 0x14209ee2e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3111;

    // 0x14209ee32: xor r11, r8
    r11 = t95;

    // 0x14209ee35: imul r11, r8
    r11 = t96;

    // 0x14209ee39: mov rdi, r11
    rdi = v6317;

    // 0x14209ee3c: shr rdi, 0x3c
    rdi = t97;

    // 0x14209ee40: mov r14, r11
    r14 = v6317;

    // 0x14209ee43: mov cl, byte ptr [rbp - 3]
    rcx = t98;

    // 0x14209ee46: shr r14, cl
    r14 = t99;

    // 0x14209ee49: mov ecx, edi
    rcx = t100;

    // 0x14209ee4b: shr r14, cl
    r14 = t101;

    // 0x14209ee4e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3515;

    // 0x14209ee55: and edi, edx
    rdi = t102;

    // 0x14209ee57: xor r14, r11
    r14 = t103;

    // 0x14209ee5a: imul r14, r8
    r14 = t104;

    // 0x14209ee5e: xor r14, qword ptr [rbp - 0x130]
    r14 = t105;

    // 0x14209ee69: add rsi, rax
    rsi = v6280;

    // 0x14209ee6c: mov rcx, r14
    rcx = v6372;

    // 0x14209ee6f: sub rcx, rsi
    rcx = t106;

    // 0x14209ee7c: add rax, rcx
    rax = t107;

    // 0x14209ee7f: imul rax, rdi
    rax = t108;

    // 0x14209ee83: mov r14, rdi
    r14 = v6354;

    // 0x14209ee90: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3541;

    // 0x14209ee97: xor rcx, rdi
    rcx = t109;

    // 0x14209ee9a: imul rcx, rdi
    rcx = t110;

    // 0x14209ee9e: mov rdx, rcx
    rdx = v6435;

    // 0x14209eea1: shr rdx, 0x3c
    rdx = t111;

    // 0x14209eea5: mov r8, rcx
    r8 = v6435;

    // 0x14209eea8: mov r11, rcx
    r11 = v6435;

    // 0x14209eeab: mov cl, byte ptr [rbp - 2]
    rcx = t112;

    // 0x14209eeae: shr r8, cl
    r8 = t113;

    // 0x14209eeb1: mov ecx, edx
    rcx = t114;

    // 0x14209eeb3: shr r8, cl
    r8 = t115;

    // 0x14209eeb6: add rax, rsi
    rax = t116;

    // 0x14209eeb9: xor r8, r11
    r8 = t117;

    // 0x14209eebc: imul r8, rdi
    r8 = t118;

    // 0x14209eec0: xor r8, qword ptr [rbp - 0x118]
    r8 = t119;

    // 0x14209eed1: sub rsi, rax
    rsi = t120;

    // 0x14209eed4: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4310;

    // 0x14209eedf: sub r8, rax
    r8 = t121;

    // 0x14209eee2: sub r8, rsi
    r8 = v6513;

    // 0x14209eeef: mov r11, r12
    r11 = v5835;

    // 0x14209eef2: xor r11, rdi
    r11 = v6529;

    // 0x14209eef9: mov rdx, r11
    rdx = v6540;

    // 0x14209ef00: mov r12, r11
    r12 = v6540;

    // 0x14209ef03: mov cl, byte ptr [rbp - 1]
    rcx = t122;

    // 0x14209ef0b: shr r12, cl
    r12 = v6557;

    // 0x14209ef18: add rcx, r8
    rcx = t123;

    // 0x14209ef30: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3909;

    // 0x14209ef3f: add rdx, rax
    rdx = v6471;

    // 0x14209ef42: mov rdi, r12
    rdi = v6594;

    // 0x14209ef45: sub rdi, rax
    rdi = t124;

    // 0x14209ef48: sub rdi, rsi
    rdi = v6630;

    // 0x14209ef4b: sub rdi, rcx
    rdi = v6638;

    // 0x14209ef58: sub rax, rdx
    rax = t125;

    // 0x14209ef5b: mov r8, qword ptr [rbp - 0x60]
    r8 = v4323;

    // 0x14209ef63: sub rdi, rax
    rdi = v6646;

    // 0x14209ef70: add rcx, rdi
    rcx = t126;

    // 0x14209ef73: add rdx, qword ptr [rbp - 0x10]
    rdx = t127;

    // 0x14209ef77: add rdx, rax
    rdx = v6688;

    // 0x14209ef84: add rax, rdx
    rax = t128;

    // 0x14209ef87: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4267;

    // 0x14209ef92: add rax, rcx
    rax = v6706;

    // 0x14209ef9d: add rbx, qword ptr [rbp - 0xf8]
    rbx = v4922;

    // 0x14209efa4: sub r10, rbx
    r10 = v5519;

    // 0x14209efab: add r10, rbx
    r10 = v6746;

    // 0x14209efb2: add r9, qword ptr [rbp - 0x48]
    r9 = v5240;

    // 0x14209efc4: sub r9, r10
    r9 = v6781;

    // 0x14209efcc: sub rax, r10
    rax = v6791;

    // 0x14209efcf: sub rax, r9
    rax = v6807;

    // 0x14209efd6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2807;

    // 0x14209efe2: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5590;

    // 0x14209efe9: mov rdx, r15
    rdx = v6846;

    // 0x14209efef: mov rsi, r11
    rsi = v6612;

    // 0x14209eff2: mov rcx, r11
    rcx = v6612;

    // 0x14209eff5: or rcx, r13
    rcx = v6507;

    // 0x14209eff8: sub rdx, r10
    rdx = v6850;

    // 0x14209effb: sub rdx, r9
    rdx = v6868;

    // 0x14209effe: sub rdx, rax
    rdx = v6876;

    // 0x14209f005: mov rcx, rbx
    rcx = v6827;

    // 0x14209f00e: mov rbx, r15
    rbx = v6846;

    // 0x14209f011: mov r11, r15
    r11 = v6846;

    // 0x14209f017: sub rbx, r10
    rbx = v6917;

    // 0x14209f01e: sub rbx, r9
    rbx = v6924;

    // 0x14209f021: add rcx, rax
    rcx = v6823;

    // 0x14209f024: sub rbx, rax
    rbx = v6934;

    // 0x14209f027: add rcx, rdx
    rcx = v6892;

    // 0x14209f02a: sub rbx, rdx
    rbx = v6950;

    // 0x14209f02d: or rdi, r8
    rdi = v6664;

    // 0x14209f038: add rbx, rcx
    rbx = v6958;

    // 0x14209f042: mov rax, r14
    rax = v6422;

    // 0x14209f045: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5521;

    // 0x14209f04c: imul rax, rdi
    rax = t129;

    // 0x14209f05a: imul rcx, rax
    rcx = t130;

    // 0x14209f05e: add rcx, rdi
    rcx = t131;

    // 0x14209f061: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3111;

    // 0x14209f065: sub rdx, rdi
    rdx = t132;

    // 0x14209f072: imul r10, rax
    r10 = t133;

    // 0x14209f076: add r10, rdx
    r10 = t134;

    // 0x14209f079: mov rax, qword ptr [rbp - 0x30]
    rax = v4343;

    // 0x14209f07d: or rax, rsi
    rax = v6857;

    // 0x14209f088: add r10, rcx
    r10 = v7029;

    // 0x14209f08b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5534;

    // 0x14209f08f: imul r14, rcx
    r14 = t135;

    // 0x14209f09d: imul r12, r14
    r12 = t136;

    // 0x14209f0ab: imul rdx, r14
    rdx = t137;

    // 0x14209f0b6: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5560;

    // 0x14209f0bd: or eax, r15d
    rax = t138;

    // 0x14209f0c0: lea esi, [r11 + r15]
    rsi = t139;

    // 0x14209f0c4: mov edx, esi
    rdx = t139;

    // 0x14209f0c8: add r12, rcx
    r12 = t140;

    // 0x14209f0d0: mov eax, r15d
    rax = t141;

    // 0x14209f0d3: and eax, ecx
    rax = t142;

    // 0x14209f0d5: and edx, ecx
    rdx = t143;

    // 0x14209f0d9: mov r9, r15
    r9 = v7124;

    // 0x14209f0dc: shr r9, 0x1d
    r9 = t144;

    // 0x14209f0e0: mov r8d, r9d
    r8 = t145;

    // 0x14209f0e3: and r8d, ecx
    r8 = t146;

    // 0x14209f0e6: mov r14, r11
    r14 = v6915;

    // 0x14209f0ed: lea edi, [r14 + r9]
    rdi = t147;

    // 0x14209f0f1: or r9d, r14d
    r9 = t148;

    // 0x14209f101: seta al
    rax = t149;

    // 0x14209f104: add edi, r13d
    rdi = t147;

    // 0x14209f107: mov edx, edi
    rdx = t147;

    // 0x14209f109: and edx, ecx
    rdx = t150;

    // 0x14209f10e: sub edi, eax
    rdi = t151;

    // 0x14209f110: and ecx, edi
    rcx = t152;

    // 0x14209f112: shl rdi, 0x1d
    rdi = t153;

    // 0x14209f116: or rsi, rdi
    rsi = v7300;

    // 0x14209f11d: shr r15, 0x3a
    r15 = t154;

    // 0x14209f124: or dil, r15b
    rdi = t155;

    // 0x14209f12a: seta r8b
    r8 = t156;

    // 0x14209f144: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x14209f14b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6720;

    // 0x14209f15a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4807;

    // 0x14209f162: mov rbx, rdx
    rbx = v7386;

    // 0x14209f165: seta cl
    rcx = t157;

    // 0x14209f168: add r9d, eax
    r9 = t158;

    // 0x14209f16b: neg r9d
    r9 = t159;

    // 0x14209f175: sete dl
    rdx = t160;

    // 0x14209f178: add r11b, r15b
    r11 = t155;

    // 0x14209f17b: add r11b, r13b
    r11 = t155;

    // 0x14209f17e: and al, dl
    rax = t161;

    // 0x14209f180: or al, cl
    rax = t162;

    // 0x14209f182: add al, dil
    rax = t163;

    // 0x14209f185: sub r11b, al
    r11 = t164;

    // 0x14209f192: and rax, rsi
    rax = t165;

    // 0x14209f195: sub rax, qword ptr [rbp - 0x50]
    rax = t166;

    // 0x14209f199: add rax, qword ptr [rbp - 0x70]
    rax = t167;

    // 0x14209f19d: movzx ecx, r11b
    rcx = t168;

    // 0x14209f1a1: shl rcx, 0x3a
    rcx = t169;

    // 0x14209f1a5: add rax, rcx
    rax = t170;

    // 0x14209f1a8: mov r15, qword ptr [rbp - 0x30]
    r15 = v7063;

    // 0x14209f1b0: add rax, r12
    rax = v7147;

    // 0x14209f1ba: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5673;

    // 0x14209f1c1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6252;

    // 0x14209f1c5: imul rsi, rdi
    rsi = v7582;

    // 0x14209f1e2: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6422;

    // 0x14209f1e9: imul rax, r8
    rax = t171;

    // 0x14209f1ed: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4655;

    // 0x14209f1f4: mov rcx, rdx
    rcx = v7618;

    // 0x14209f1fa: add rsi, rax
    rsi = t172;

    // 0x14209f1fd: sub rcx, rax
    rcx = t173;

    // 0x14209f204: add rcx, rsi
    rcx = v7630;

    // 0x14209f20e: mov rax, rdx
    rax = v7618;

    // 0x14209f211: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5547;

    // 0x14209f218: sub rax, rcx
    rax = t174;

    // 0x14209f220: add rax, rcx
    rax = v7671;

    // 0x14209f22a: mov rax, qword ptr [rbp - 0x40]
    rax = v4840;

    // 0x14209f235: mov r11, qword ptr [rbp - 0x80]
    r11 = v6104;

    // 0x14209f239: mov rax, qword ptr [rbp - 0x68]
    rax = v6372;

    // 0x14209f23d: sub rax, r11
    rax = t175;

    // 0x14209f24a: add rsi, rax
    rsi = t176;

    // 0x14209f257: mov r14, qword ptr [rbp - 0x78]
    r14 = v6224;

    // 0x14209f269: add rax, rcx
    rax = v7747;

    // 0x14209f26c: imul rax, rdi
    rax = v7749;

    // 0x14209f270: mov rdi, r8
    rdi = v7612;

    // 0x14209f273: imul rsi, r8
    rsi = t177;

    // 0x14209f287: imul rdx, r8
    rdx = t178;

    // 0x14209f28b: mov r9, qword ptr [rbp - 0x110]
    r9 = v5573;

    // 0x14209f292: imul rdi, r9
    rdi = t179;

    // 0x14209f2a0: imul r8, rdi
    r8 = t180;

    // 0x14209f2a4: add r8, r9
    r8 = t181;

    // 0x14209f2a7: mov r10, qword ptr [rbp - 0x98]
    r10 = v5607;

    // 0x14209f2ae: sub r10, r9
    r10 = t182;

    // 0x14209f2bb: imul r9, rdi
    r9 = t183;

    // 0x14209f2bf: add r9, r10
    r9 = t184;

    // 0x14209f2c6: add r9, r8
    r9 = v7801;

    // 0x14209f2d0: mov r8, qword ptr [rbp - 0x10]
    r8 = v5506;

    // 0x14209f2d4: mov rdi, r11
    rdi = v7717;

    // 0x14209f2da: add rdi, rsi
    rdi = t185;

    // 0x14209f2e7: sub rsi, rdi
    rsi = t186;

    // 0x14209f2ea: mov r9, rdi
    r9 = v7868;

    // 0x14209f2f7: add rdi, r9
    rdi = t187;

    // 0x14209f2fa: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4267;

    // 0x14209f305: add rdi, rsi
    rdi = v7890;

    // 0x14209f338: sub rcx, rdx
    rcx = t188;

    // 0x14209f345: add rdi, rcx
    rdi = t189;

    // 0x14209f350: sub rcx, rdi
    rcx = v7958;

    // 0x14209f35d: add r8, rcx
    r8 = t190;

    // 0x14209f368: sub rcx, r8
    rcx = v7980;

    // 0x14209f375: add r9, rcx
    r9 = t191;

    // 0x14209f37d: sub rcx, r9
    rcx = v8002;

    // 0x14209f38a: add r10, rcx
    r10 = t192;

    // 0x14209f391: add rsi, qword ptr [rbp - 0xd8]
    rsi = v2794;

    // 0x14209f39b: add rsi, rdx
    rsi = t193;

    // 0x14209f39e: add rsi, rdi
    rsi = v8062;

    // 0x14209f3a1: add rsi, r8
    rsi = v8070;

    // 0x14209f3a4: add rsi, r9
    rsi = v8078;

    // 0x14209f3a7: add rsi, r10
    rsi = v8086;

    // 0x14209f3b4: add rax, rsi
    rax = t194;

    // 0x14209f3b7: add rax, qword ptr [rbp - 0x18]
    rax = t195;

    // 0x14209f3bb: mov r12, rbx
    r12 = v7436;

    // 0x14209f3c5: pop rbp
    rbp = v2057;

    // 0x1403f8fc5: mov rsp, r12
    rsp = v8120;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6996;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7085;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7423;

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
    r9 = v7563;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7650;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7685;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7704;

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
    rdx = v7837;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f8fd5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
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
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403fbd22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c6dd4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c6de5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14209e2cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14209e2e3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x14209e2fe: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfda18ae2af4a8332;

    // 0x14209e307: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x14209e32b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2845;

    // 0x14209e343: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2893;

    // 0x14209e353: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xef5139b4a89b7cf4;

    // 0x14209e359: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2927;

    // 0x14209e381: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2975;

    // 0x14209e3a1: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa6a5090a6a0946f;

    // 0x14209e3a7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3016;

    // 0x14209e3b7: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa6a5090a6a09470;

    // 0x14209e3bd: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3046;

    // 0x14209e3e8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3090;

    // 0x14209e41d: mov ecx, esi
    *(bytes<0>*)<sym> = t280;

    // 0x14209e44c: mov ecx, esi
    *(bytes<0>*)<sym> = t281;

    // 0x14209e463: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3244;

    // 0x14209e479: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t282;
    *(uint8_t*)0x7fff001fed96 = t283;
    *(uint8_t*)0x7fff001fed95 = t284;
    *(uint8_t*)0x7fff001fed94 = t285;
    *(uint8_t*)0x7fff001fed93 = t286;
    *(uint8_t*)0x7fff001fed92 = t287;
    *(uint8_t*)0x7fff001fed91 = t288;
    *(uint64_t*)0x7fff001fed90 = v3279;

    // 0x14209e484: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3297;

    // 0x14209e495: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t289;
    *(uint8_t*)0x7fff001fedc6 = t290;
    *(uint8_t*)0x7fff001fedc5 = t291;
    *(uint8_t*)0x7fff001fedc4 = t292;
    *(uint8_t*)0x7fff001fedc3 = t293;
    *(uint8_t*)0x7fff001fedc2 = t294;
    *(uint8_t*)0x7fff001fedc1 = t295;
    *(uint64_t*)0x7fff001fedc0 = v3111;

    // 0x14209e4aa: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x20;

    // 0x14209e4b2: mov ecx, esi
    *(bytes<0>*)<sym> = t296;

    // 0x14209e4c1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t297;
    *(uint8_t*)0x7fff001fed06 = t298;
    *(uint8_t*)0x7fff001fed05 = t299;
    *(uint8_t*)0x7fff001fed04 = t300;
    *(uint8_t*)0x7fff001fed03 = t301;
    *(uint8_t*)0x7fff001fed02 = t302;
    *(uint8_t*)0x7fff001fed01 = t303;
    *(uint64_t*)0x7fff001fed00 = v3238;

    // 0x14209e4d8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t304;
    *(uint8_t*)0x7fff001fed0e = t305;
    *(uint8_t*)0x7fff001fed0d = t306;
    *(uint8_t*)0x7fff001fed0c = t307;
    *(uint8_t*)0x7fff001fed0b = t308;
    *(uint8_t*)0x7fff001fed0a = t309;
    *(uint8_t*)0x7fff001fed09 = t310;
    *(uint64_t*)0x7fff001fed08 = v3408;

    // 0x14209e506: mov ecx, esi
    *(bytes<0>*)<sym> = t311;

    // 0x14209e523: cmp r8, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x14209e529: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3515;

    // 0x14209e533: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3528;

    // 0x14209e53e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14209e571: mov ecx, esi
    *(bytes<0>*)<sym> = t313;

    // 0x14209e5a0: mov ecx, esi
    *(bytes<0>*)<sym> = t314;

    // 0x14209e5cc: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t315;
    *(uint8_t*)0x7fff001fed16 = t316;
    *(uint8_t*)0x7fff001fed15 = t317;
    *(uint8_t*)0x7fff001fed14 = t318;
    *(uint8_t*)0x7fff001fed13 = t319;
    *(uint8_t*)0x7fff001fed12 = t320;
    *(uint8_t*)0x7fff001fed11 = t321;
    *(uint64_t*)0x7fff001fed10 = v3541;

    // 0x14209e5e6: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x9e;

    // 0x14209e5ee: mov ecx, esi
    *(bytes<0>*)<sym> = t322;

    // 0x14209e5fa: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t323;
    *(uint8_t*)0x7fff001fed1e = t324;
    *(uint8_t*)0x7fff001fed1d = t325;
    *(uint8_t*)0x7fff001fed1c = t326;
    *(uint8_t*)0x7fff001fed1b = t327;
    *(uint8_t*)0x7fff001fed1a = t328;
    *(uint8_t*)0x7fff001fed19 = t329;
    *(uint64_t*)0x7fff001fed18 = v3623;

    // 0x14209e645: mov ecx, esi
    *(bytes<0>*)<sym> = t330;

    // 0x14209e660: cmp r10, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x14209e670: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3909;

    // 0x14209e715: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xc4;

    // 0x14209e72d: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x53;
    *(uint8_t*)0x7fff001fed2e = 0xa6;
    *(uint8_t*)0x7fff001fed2d = 0x89;
    *(uint8_t*)0x7fff001fed2c = 0xca;
    *(uint8_t*)0x7fff001fed2b = 0xf;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x9a;
    *(uint64_t*)0x7fff001fed28 = v4052;

    // 0x14209e791: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa8cebe039f8f54a2;

    // 0x14209e7a2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4267;

    // 0x14209e7bf: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4310;

    // 0x14209e7c9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4323;

    // 0x14209e7d3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4343;

    // 0x14209e7fc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t332;
    *(uint8_t*)0x7fff001fedfe = t333;
    *(uint8_t*)0x7fff001fedfd = t334;
    *(uint8_t*)0x7fff001fedfc = t335;
    *(uint8_t*)0x7fff001fedfb = t336;
    *(uint8_t*)0x7fff001fedfa = t337;
    *(uint8_t*)0x7fff001fedf9 = t338;
    *(uint64_t*)0x7fff001fedf8 = v4383;

    // 0x14209e81b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t339;
    *(uint8_t*)0x7fff001fedf6 = t340;
    *(uint8_t*)0x7fff001fedf5 = t341;
    *(uint8_t*)0x7fff001fedf4 = t342;
    *(uint8_t*)0x7fff001fedf3 = t343;
    *(uint8_t*)0x7fff001fedf2 = t344;
    *(uint8_t*)0x7fff001fedf1 = t345;
    *(uint64_t*)0x7fff001fedf0 = v4410;

    // 0x14209e85e: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4479;

    // 0x14209e870: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4504;

    // 0x14209e891: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x14209e8de: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4634;

    // 0x14209e907: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4679;

    // 0x14209e911: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4655;

    // 0x14209e96c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t346;
    *(uint8_t*)0x7fff001fedfe = t347;
    *(uint8_t*)0x7fff001fedfd = t348;
    *(uint8_t*)0x7fff001fedfc = t349;
    *(uint8_t*)0x7fff001fedfb = t350;
    *(uint8_t*)0x7fff001fedfa = t351;
    *(uint8_t*)0x7fff001fedf9 = t352;
    *(uint64_t*)0x7fff001fedf8 = v4807;

    // 0x14209e98c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t353;
    *(uint8_t*)0x7fff001fedf6 = t354;
    *(uint8_t*)0x7fff001fedf5 = t355;
    *(uint8_t*)0x7fff001fedf4 = t356;
    *(uint8_t*)0x7fff001fedf3 = t357;
    *(uint8_t*)0x7fff001fedf2 = t358;
    *(uint8_t*)0x7fff001fedf1 = t359;
    *(uint64_t*)0x7fff001fedf0 = v4840;

    // 0x14209e994: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4855;

    // 0x14209e99b: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209e9d9: cmp qword ptr [rbp - 0x10], r10
    *(bytes<0>*)<sym> = v4679;

    // 0x14209ea19: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4922;

    // 0x14209ea20: cmp r13, r10
    *(bytes<0>*)<sym> = v4922;

    // 0x14209ea4c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209ea60: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0x4b;
    *(uint8_t*)0x7fff001feddd = 0x40;
    *(uint8_t*)0x7fff001feddc = 0x64;
    *(uint8_t*)0x7fff001feddb = 0x2f;
    *(uint8_t*)0x7fff001fedda = 0x32;
    *(uint8_t*)0x7fff001fedd9 = 0x5f;
    *(uint64_t*)0x7fff001fedd8 = v5136;

    // 0x14209eabc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5240;

    // 0x14209eaf5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209eb3a: cmp rcx, r10
    *(bytes<0>*)<sym> = v5198;

    // 0x14209eb41: cmp rsi, r10
    *(bytes<0>*)<sym> = v5404;

    // 0x14209eb65: cmp rdx, rax
    *(bytes<0>*)<sym> = v5306;

    // 0x14209eb72: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x70;
    *(uint8_t*)0x7fff001fee26 = 0xde;
    *(uint8_t*)0x7fff001fee25 = 0xe9;
    *(uint8_t*)0x7fff001fee24 = 0x28;
    *(uint8_t*)0x7fff001fee23 = 0x9d;
    *(uint8_t*)0x7fff001fee22 = 0x3b;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v5506;

    // 0x14209eb7e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t360;
    *(uint8_t*)0x7fff001fed4e = t361;
    *(uint8_t*)0x7fff001fed4d = t362;
    *(uint8_t*)0x7fff001fed4c = t363;
    *(uint8_t*)0x7fff001fed4b = t364;
    *(uint8_t*)0x7fff001fed4a = t365;
    *(uint8_t*)0x7fff001fed49 = t366;
    *(uint64_t*)0x7fff001fed48 = v5521;

    // 0x14209eb8c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t367;
    *(uint8_t*)0x7fff001fede6 = t368;
    *(uint8_t*)0x7fff001fede5 = t369;
    *(uint8_t*)0x7fff001fede4 = t370;
    *(uint8_t*)0x7fff001fede3 = t371;
    *(uint8_t*)0x7fff001fede2 = t372;
    *(uint8_t*)0x7fff001fede1 = t373;
    *(uint64_t*)0x7fff001fede0 = v5534;

    // 0x14209eb97: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t374;
    *(uint8_t*)0x7fff001fed36 = t375;
    *(uint8_t*)0x7fff001fed35 = t376;
    *(uint8_t*)0x7fff001fed34 = t377;
    *(uint8_t*)0x7fff001fed33 = t378;
    *(uint8_t*)0x7fff001fed32 = t379;
    *(uint8_t*)0x7fff001fed31 = t380;
    *(uint64_t*)0x7fff001fed30 = v5547;

    // 0x14209eba5: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t381;
    *(uint8_t*)0x7fff001fed46 = t382;
    *(uint8_t*)0x7fff001fed45 = t383;
    *(uint8_t*)0x7fff001fed44 = t384;
    *(uint8_t*)0x7fff001fed43 = t385;
    *(uint8_t*)0x7fff001fed42 = t386;
    *(uint8_t*)0x7fff001fed41 = t387;
    *(uint64_t*)0x7fff001fed40 = v5560;

    // 0x14209ebb3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t388;
    *(uint8_t*)0x7fff001fed26 = t389;
    *(uint8_t*)0x7fff001fed25 = t390;
    *(uint8_t*)0x7fff001fed24 = t391;
    *(uint8_t*)0x7fff001fed23 = t392;
    *(uint8_t*)0x7fff001fed22 = t393;
    *(uint8_t*)0x7fff001fed21 = t394;
    *(uint64_t*)0x7fff001fed20 = v5573;

    // 0x14209ebcc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5590;

    // 0x14209ebe2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5607;

    // 0x14209ebfd: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xb0;
    *(uint8_t*)0x7fff001feda6 = 0xc9;
    *(uint8_t*)0x7fff001feda5 = 0x11;
    *(uint8_t*)0x7fff001feda4 = 0x65;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0xc6;
    *(uint8_t*)0x7fff001feda1 = 0xf1;
    *(uint64_t*)0x7fff001feda0 = v5651;

    // 0x14209ec0e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xc5;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0xd1;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x52;
    *(uint8_t*)0x7fff001fedaa = 0x94;
    *(uint8_t*)0x7fff001feda9 = 0x91;
    *(uint64_t*)0x7fff001feda8 = v5673;

    // 0x14209ec8c: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xb0;
    *(uint8_t*)0x7fff001ff00e = 0xc9;
    *(uint8_t*)0x7fff001ff00d = 0x11;
    *(uint8_t*)0x7fff001ff00c = 0x65;
    *(uint8_t*)0x7fff001ff00b = 0x81;
    *(uint8_t*)0x7fff001ff00a = 0xc6;
    *(uint8_t*)0x7fff001ff009 = 0xf1;
    *(uint64_t*)0x7fff001ff008 = v5810;

    // 0x14209ed81: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x12;
    *(uint8_t*)0x7fff001fedb6 = 0x12;
    *(uint8_t*)0x7fff001fedb5 = 0xf6;
    *(uint8_t*)0x7fff001fedb4 = 0xaa;
    *(uint8_t*)0x7fff001fedb3 = 0x21;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0x56;
    *(uint64_t*)0x7fff001fedb0 = v6104;

    // 0x14209edd7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xead1ae60c4a89003;

    // 0x14209edeb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6224;

    // 0x14209edf9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6252;

    // 0x14209ee21: movzx edx, dl
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x14209ee49: mov ecx, edi
    *(bytes<0>*)<sym> = t397;

    // 0x14209ee55: and edi, edx
    *(bytes<0>*)<sym> = t398;

    // 0x14209ee65: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t399;
    *(uint8_t*)0x7fff001fedce = t400;
    *(uint8_t*)0x7fff001fedcd = t401;
    *(uint8_t*)0x7fff001fedcc = t402;
    *(uint8_t*)0x7fff001fedcb = t403;
    *(uint8_t*)0x7fff001fedca = t404;
    *(uint8_t*)0x7fff001fedc9 = t405;
    *(uint64_t*)0x7fff001fedc8 = v6372;

    // 0x14209eeb1: mov ecx, edx
    *(bytes<0>*)<sym> = t406;

    // 0x14209ef29: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x7b;
    *(uint8_t*)0x7fff001fed96 = 0x68;
    *(uint8_t*)0x7fff001fed95 = 0xe2;
    *(uint8_t*)0x7fff001fed94 = 0xd2;
    *(uint8_t*)0x7fff001fed93 = 0xd6;
    *(uint8_t*)0x7fff001fed92 = 0xb0;
    *(uint8_t*)0x7fff001fed91 = 0xef;
    *(uint64_t*)0x7fff001fed90 = v6594;

    // 0x14209ef95: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t407;
    *(uint8_t*)0x7fff001fee1e = t408;
    *(uint8_t*)0x7fff001fee1d = t409;
    *(uint8_t*)0x7fff001fee1c = t410;
    *(uint8_t*)0x7fff001fee1b = t411;
    *(uint8_t*)0x7fff001fee1a = t412;
    *(uint8_t*)0x7fff001fee19 = t413;
    *(uint64_t*)0x7fff001fee18 = v6720;

    // 0x14209f030: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6974;

    // 0x14209f03b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t414;
    *(uint8_t*)0x7fff001fed7e = t415;
    *(uint8_t*)0x7fff001fed7d = t416;
    *(uint8_t*)0x7fff001fed7c = t417;
    *(uint8_t*)0x7fff001fed7b = t418;
    *(uint8_t*)0x7fff001fed7a = t419;
    *(uint8_t*)0x7fff001fed79 = t420;
    *(uint64_t*)0x7fff001fed78 = v6422;

    // 0x14209f080: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7063;

    // 0x14209f0af: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t421;
    *(uint8_t*)0x7fff001fedc6 = t422;
    *(uint8_t*)0x7fff001fedc5 = t423;
    *(uint8_t*)0x7fff001fedc4 = t424;
    *(uint8_t*)0x7fff001fedc3 = t425;
    *(uint8_t*)0x7fff001fedc2 = t426;
    *(uint8_t*)0x7fff001fedc1 = t427;
    *(uint64_t*)0x7fff001fedc0 = v7107;

    // 0x14209f0bd: or eax, r15d
    *(bytes<0>*)<sym> = t428;

    // 0x14209f0c0: lea esi, [r11 + r15]
    *(bytes<0>*)<sym> = t428;

    // 0x14209f0d0: mov eax, r15d
    *(bytes<0>*)<sym> = t428;

    // 0x14209f0d3: and eax, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x14209f0d5: and edx, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x14209f0e0: mov r8d, r9d
    *(bytes<0>*)<sym> = t431;

    // 0x14209f0e3: and r8d, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x14209f0ed: lea edi, [r14 + r9]
    *(bytes<0>*)<sym> = t431;

    // 0x14209f0f1: or r9d, r14d
    *(bytes<0>*)<sym> = t431;

    // 0x14209f0f7: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f0ff: cmp esi, edx
    *(bytes<0>*)<sym> = t433;

    // 0x14209f109: and edx, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14209f10e: sub edi, eax
    *(bytes<0>*)<sym> = t435;

    // 0x14209f110: and ecx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x14209f127: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f131: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f142: cmp ecx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x14209f14f: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t438;
    *(uint8_t*)0x7fff001fee46 = t439;
    *(uint8_t*)0x7fff001fee45 = t440;
    *(uint8_t*)0x7fff001fee44 = t441;
    *(uint8_t*)0x7fff001fee43 = t442;
    *(uint8_t*)0x7fff001fee42 = t443;
    *(uint8_t*)0x7fff001fee41 = t444;
    *(uint64_t*)0x7fff001fee40 = v7388;

    // 0x14209f152: mov qword ptr [rdx + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6996;

    // 0x14209f156: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v7085;

    // 0x14209f15e: mov qword ptr [rdx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t452;
    *(uint8_t*)0x7fff001fee8e = t453;
    *(uint8_t*)0x7fff001fee8d = t454;
    *(uint8_t*)0x7fff001fee8c = t455;
    *(uint8_t*)0x7fff001fee8b = t456;
    *(uint8_t*)0x7fff001fee8a = t457;
    *(uint8_t*)0x7fff001fee89 = t458;
    *(uint64_t*)0x7fff001fee88 = v7423;

    // 0x14209f168: add r9d, eax
    *(bytes<0>*)<sym> = t459;

    // 0x14209f16b: neg r9d
    *(bytes<0>*)<sym> = t460;

    // 0x14209f16e: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t461;

    // 0x14209f19d: movzx ecx, r11b
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x14209f1b3: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v7563;

    // 0x14209f207: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t471;
    *(uint8_t*)0x7fff001fef36 = t472;
    *(uint8_t*)0x7fff001fef35 = t473;
    *(uint8_t*)0x7fff001fef34 = t474;
    *(uint8_t*)0x7fff001fef33 = t475;
    *(uint8_t*)0x7fff001fef32 = t476;
    *(uint8_t*)0x7fff001fef31 = t477;
    *(uint64_t*)0x7fff001fef30 = v7650;

    // 0x14209f223: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t478;
    *(uint8_t*)0x7fff001fef3e = t479;
    *(uint8_t*)0x7fff001fef3d = t480;
    *(uint8_t*)0x7fff001fef3c = t481;
    *(uint8_t*)0x7fff001fef3b = t482;
    *(uint8_t*)0x7fff001fef3a = t483;
    *(uint8_t*)0x7fff001fef39 = t484;
    *(uint64_t*)0x7fff001fef38 = v7685;

    // 0x14209f22e: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t485;
    *(uint8_t*)0x7fff001fef46 = t486;
    *(uint8_t*)0x7fff001fef45 = t487;
    *(uint8_t*)0x7fff001fef44 = t488;
    *(uint8_t*)0x7fff001fef43 = t489;
    *(uint8_t*)0x7fff001fef42 = t490;
    *(uint8_t*)0x7fff001fef41 = t491;
    *(uint64_t*)0x7fff001fef40 = v7704;

    // 0x14209f2c9: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t492;
    *(uint8_t*)0x7fff001fefb6 = t493;
    *(uint8_t*)0x7fff001fefb5 = t494;
    *(uint8_t*)0x7fff001fefb4 = t495;
    *(uint8_t*)0x7fff001fefb3 = t496;
    *(uint8_t*)0x7fff001fefb2 = t497;
    *(uint8_t*)0x7fff001fefb1 = t498;
    *(uint64_t*)0x7fff001fefb0 = v7837;

    // 0x14209f308: mov qword ptr [rbx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t499;
    *(uint8_t*)0x7fff001fefde = t500;
    *(uint8_t*)0x7fff001fefdd = t501;
    *(uint8_t*)0x7fff001fefdc = t502;
    *(uint8_t*)0x7fff001fefdb = t503;
    *(uint8_t*)0x7fff001fefda = t504;
    *(uint8_t*)0x7fff001fefd9 = t505;
    *(uint64_t*)0x7fff001fefd8 = v7904;

    // 0x14209f323: mov qword ptr [rbx + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x38;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x92;
    *(uint8_t*)0x7fff001fefe4 = 0xd0;
    *(uint8_t*)0x7fff001fefe3 = 0x5b;
    *(uint8_t*)0x7fff001fefe2 = 0x89;
    *(uint8_t*)0x7fff001fefe1 = 0x3e;
    *(uint64_t*)0x7fff001fefe0 = v7933;

    // 0x1403f8fc8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x1403f8fcd;

    // 0x1403f8fd5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x1403f8fd9;

    // 0xb0c9116581c6f182: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t506;
    *(uint8_t*)0xb0c9116581c6f182 = t506;

    // 0xb0c9116581c6f184: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t507;
    *(uint8_t*)0xb0c9116581c6f182 = t507;

    // 0xb0c9116581c6f186: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t508;
    *(uint8_t*)0xb0c9116581c6f182 = t508;

    // 0xb0c9116581c6f188: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t509;
    *(uint8_t*)0xb0c9116581c6f182 = t509;

    // 0xb0c9116581c6f18a: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t510;
    *(uint8_t*)0xb0c9116581c6f182 = t510;

    // 0xb0c9116581c6f18c: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t511;
    *(uint8_t*)0xb0c9116581c6f182 = t511;

    // 0xb0c9116581c6f18e: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t512;
    *(uint8_t*)0xb0c9116581c6f182 = t512;

    // 0xb0c9116581c6f190: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t513;
    *(uint8_t*)0xb0c9116581c6f182 = t513;

    // 0xb0c9116581c6f192: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t514;
    *(uint8_t*)0xb0c9116581c6f182 = t514;

    // 0xb0c9116581c6f194: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t515;
    *(uint8_t*)0xb0c9116581c6f182 = t515;

    // 0xb0c9116581c6f196: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t516;
    *(uint8_t*)0xb0c9116581c6f182 = t516;

    // 0xb0c9116581c6f198: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t517;
    *(uint8_t*)0xb0c9116581c6f182 = t517;

    // 0xb0c9116581c6f19a: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t518;
    *(uint8_t*)0xb0c9116581c6f182 = t518;

    // 0xb0c9116581c6f19c: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t519;
    *(uint8_t*)0xb0c9116581c6f182 = t519;

    // 0xb0c9116581c6f19e: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t520;
    *(uint8_t*)0xb0c9116581c6f182 = t520;

    // 0xb0c9116581c6f1a0: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t521;
    *(uint8_t*)0xb0c9116581c6f182 = t521;

    // 0xb0c9116581c6f1a2: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t522;
    *(uint8_t*)0xb0c9116581c6f182 = t522;

    // 0xb0c9116581c6f1a4: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t523;
    *(uint8_t*)0xb0c9116581c6f182 = t523;

    // 0xb0c9116581c6f1a6: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t524;
    *(uint8_t*)0xb0c9116581c6f182 = t524;

    // 0xb0c9116581c6f1a8: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t525;
    *(uint8_t*)0xb0c9116581c6f182 = t525;

    // 0xb0c9116581c6f1aa: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t526;
    *(uint8_t*)0xb0c9116581c6f182 = t526;

    // 0xb0c9116581c6f1ac: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t527;
    *(uint8_t*)0xb0c9116581c6f182 = t527;

    // 0xb0c9116581c6f1ae: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t528;
    *(uint8_t*)0xb0c9116581c6f182 = t528;

    // 0xb0c9116581c6f1b0: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t529;
    *(uint8_t*)0xb0c9116581c6f182 = t529;

    // 0xb0c9116581c6f1b2: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t530;
    *(uint8_t*)0xb0c9116581c6f182 = t530;

    // 0xb0c9116581c6f1b4: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t531;
    *(uint8_t*)0xb0c9116581c6f182 = t531;

    // 0xb0c9116581c6f1b6: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t532;
    *(uint8_t*)0xb0c9116581c6f182 = t532;

    // 0xb0c9116581c6f1b8: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t533;
    *(uint8_t*)0xb0c9116581c6f182 = t533;

    // 0xb0c9116581c6f1ba: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t534;
    *(uint8_t*)0xb0c9116581c6f182 = t534;

    // 0xb0c9116581c6f1bc: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t535;
    *(uint8_t*)0xb0c9116581c6f182 = t535;

    // 0xb0c9116581c6f1be: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t536;
    *(uint8_t*)0xb0c9116581c6f182 = t536;

    // 0xb0c9116581c6f1c0: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t537;
    *(uint8_t*)0xb0c9116581c6f182 = t537;

    // 0xb0c9116581c6f1c2: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t538;
    *(uint8_t*)0xb0c9116581c6f182 = t538;

    // 0xb0c9116581c6f1c4: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t539;
    *(uint8_t*)0xb0c9116581c6f182 = t539;

    // 0xb0c9116581c6f1c6: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t540;
    *(uint8_t*)0xb0c9116581c6f182 = t540;

    // 0xb0c9116581c6f1c8: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t541;
    *(uint8_t*)0xb0c9116581c6f182 = t541;

    // 0xb0c9116581c6f1ca: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t542;
    *(uint8_t*)0xb0c9116581c6f182 = t542;

    // 0xb0c9116581c6f1cc: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t543;
    *(uint8_t*)0xb0c9116581c6f182 = t543;

    // 0xb0c9116581c6f1ce: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t544;
    *(uint8_t*)0xb0c9116581c6f182 = t544;

    // 0xb0c9116581c6f1d0: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t545;
    *(uint8_t*)0xb0c9116581c6f182 = t545;

    // 0xb0c9116581c6f1d2: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t546;
    *(uint8_t*)0xb0c9116581c6f182 = t546;

    // 0xb0c9116581c6f1d4: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t547;
    *(uint8_t*)0xb0c9116581c6f182 = t547;

    // 0xb0c9116581c6f1d6: add byte ptr [rax], al
    *(uint8_t*)0xb0c9116581c6f182 = t548;
    *(uint8_t*)0xb0c9116581c6f182 = t548;
```
