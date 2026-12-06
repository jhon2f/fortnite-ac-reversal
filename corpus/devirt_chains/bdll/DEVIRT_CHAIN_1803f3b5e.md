# Devirtualized pseudocode — chain bdll_1803f3b5e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f3b5e` |
| seed | `0x1a83b9ac2325f9a6` |
| insns_emulated | `3423` |
| expected_insns | `686` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4a278b24055a28c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 709 |
| raw mem_writes | 6305 |
| stmts after lifting | 1866 |
| constant-only writes before fold | 959 |
| constant-only writes after fold  | 959 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 463 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xf4a278b240558e1c
   rcx = 0x0
   rdx = 0x7fff001fef90
   r12 = 0x7fff001fef90
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xf4a278b24055a28e
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x28 + v2792)
    t3 = (v2807 & v2796)
    t4 = (v2816 >> 0x24)
    t5 = zext<?>(v2833)
    t6 = (v2834 << 0x24)
    t7 = (v2842 | v2809)
    t8 = (v2905 - v2849)
    t9 = zext<?>(v2988)
   t10 = zext<?>(v2991)
   t11 = (v2999 >> 0x18)
   t12 = concat(0x0, ((v3019 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3027)
   t14 = (v3036 << 0x18)
   t15 = (v2992 | v3038)
   t16 = (v3052 >> 0x30)
   t17 = concat(0x0, ((v3073 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3077)
   t19 = zext<?>(v3085)
   t20 = (v3086 << 0x30)
   t21 = (v3101 & v3045)
   t22 = (v3103 - v2940)
   t23 = (v3110 + v3094)
   t24 = (v3220 ^ v3218)
   t25 = (v3222 * v3218)
   t26 = (v3233 >> 0x3c)
   t27 = (v3242 >> 0x20)
   t28 = (v3244 >> (zext<64>(extract<7:0>(v3235)) & 0x3f))
   t29 = (v3251 ^ v3229)
   t30 = (v3258 * v3218)
   t31 = (v3271 ^ v3269)
   t32 = (v3273 * v3269)
   t33 = (v3284 >> 0x3c)
   t34 = (v3293 >> 0x20)
   t35 = (v3295 >> (zext<64>(extract<7:0>(v3286)) & 0x3f))
   t36 = (v3302 ^ v3280)
   t37 = (v3309 * v3269)
   t38 = (v3316 ^ v3265)
   t39 = (v3327 ^ v3320)
   t40 = (v3338 ^ v3336)
   t41 = (v3340 * v3336)
   t42 = (v3351 >> 0x3c)
   t43 = (v3360 >> 0x20)
   t44 = (v3362 >> (zext<64>(extract<7:0>(v3353)) & 0x3f))
   t45 = (v3369 ^ v3347)
   t46 = (v3376 * v3336)
   t47 = (v3383 ^ v3265)
   t48 = (v3405 ^ v3387)
   t49 = (v3425 - v3118)
   t50 = (v3407 | v3329)
   t51 = concat(0x0, ((v3470 == 1) ? 0x1 : 0x0))
   t52 = (v3476 ^ v3474)
   t53 = (v3478 * v3474)
   t54 = (v3489 >> 0x3c)
   t55 = (v3498 >> 0x20)
   t56 = (v3500 >> (zext<64>(extract<7:0>(v3491)) & 0x3f))
   t57 = (v3507 ^ v3485)
   t58 = (v3514 * v3474)
   t59 = (v3521 ^ v3265)
   t60 = concat(0x0, ((v3547 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v3595)
   t62 = (v3854 ^ v3852)
   t63 = (v3856 * v3852)
   t64 = (v3867 >> 0x3c)
   t65 = (v3876 >> 0x20)
   t66 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t67 = (v3885 ^ v3863)
   t68 = (v3912 * v3852)
   t69 = (v3925 ^ v3923)
   t70 = (v3927 * v3923)
   t71 = (v3938 >> 0x3c)
   t72 = (v3947 >> 0x20)
   t73 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t74 = (v3956 ^ v3934)
   t75 = (v3963 * v3923)
   t76 = (v3919 ^ v3970)
   t77 = (v3983 ^ v3981)
   t78 = (v3996 * v3981)
   t79 = (v4007 >> 0x3c)
   t80 = (v4016 >> 0x20)
   t81 = (v4018 >> (zext<64>(extract<7:0>(v4009)) & 0x3f))
   t82 = (v4032 ^ v3974)
   t83 = (v4025 ^ v4003)
   t84 = (v4041 * v3981)
   t85 = (v4048 ^ v3970)
   t86 = (v4059 ^ v4052)
   t87 = (v4061 | v4034)
   t88 = (v4077 ^ v4075)
   t89 = (v4079 * v4075)
   t90 = (v4090 >> 0x3c)
   t91 = (v4099 >> 0x20)
   t92 = (v4101 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t93 = (v4108 ^ v4086)
   t94 = (v4115 * v4075)
   t95 = (v4122 ^ v3970)
   t96 = (v4133 ^ v4126)
   t97 = (v4135 | v4068)
   t98 = concat(0x0, ((v4169 == 1) ? 0x1 : 0x0))
   t99 = (v4684 * v4680)
  t100 = (v4686 + v2234)
  t101 = (v4847 ^ v4843)
  t102 = (v4849 * v4843)
  t103 = (v4860 >> 0x3c)
  t104 = (v4869 >> 0x20)
  t105 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
  t106 = (v4878 ^ v4856)
  t107 = (v4902 * v4843)
  t108 = (v4909 ^ v3265)
  t109 = (v4920 + v4913)
  t110 = (v4922 * v4682)
  t111 = (v5016 - v4999)
  t112 = (v5038 - v5030)
  t113 = (v5048 + v5040)
  t114 = (v5072 ^ v5070)
  t115 = (v5074 * v5070)
  t116 = (v5085 >> 0x3c)
  t117 = (v5094 >> 0x20)
  t118 = (v5096 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
  t119 = (v5103 ^ v5081)
  t120 = (v5110 * v5070)
  t121 = (v5117 ^ v3970)
  t122 = (v5128 - v5062)
  t123 = (v5121 - v5062)
  t124 = (v5198 + v5150)
  t125 = (v5240 - v5062)
  t126 = (v5266 - v5232)
  t127 = (v5288 + v5280)
  t128 = (v5232 + v4709)
  t129 = (v5314 + v5306)
  t130 = zext<?>(v5349)
  t131 = zext<?>(v5352)
  t132 = (v5360 >> 0x16)
  t133 = concat(0x0, ((v5378 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5386)
  t135 = (v5395 << 0x16)
  t136 = (v5353 | v5397)
  t137 = (v5411 >> 0x2c)
  t138 = concat(0x0, ((v5432 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5436)
  t140 = zext<?>(v5444)
  t141 = (v5453 & v5404)
  t142 = (v5445 << 0x2c)
  t143 = (v5455 | v5462)
  t144 = (v5476 * v5469)
  t145 = (v5482 * v5469)
  t146 = (v5484 + v4845)
  t147 = (v5496 + v5478)
  t148 = (v5541 * v5543)
  t149 = zext<?>(v5569)
  t150 = (v5577 + v5545)
  t151 = (v5599 + v5591)
  t152 = (v5621 + v5613)
  t153 = (v5643 + v5635)
  t154 = (v5678 + v5670)
  t155 = (v5688 - v5690)
  t156 = (v5692 * v5713)
  t157 = (v5720 + v5690)
  t158 = (v5747 * v5713)
  t159 = (v5791 - v5793)
  t160 = (v5782 * v5795)
  t161 = (v5803 + v5793)
  t162 = (v5789 * v5815)
  t163 = -(v5807)
  t164 = (v5823 - v5807)
  t165 = (v6095 + v6087)
  t166 = (v6097 + v5330)
  t167 = (v6343 * v6341)
  t168 = (v6349 >> 0x20)
  t169 = (v6358 >> 0x3c)
  t170 = (v6351 >> (zext<64>(extract<7:0>(v6360)) & 0x3f))
  t171 = (v6369 ^ v6345)
  t172 = (v6376 * v6341)
  t173 = (v6383 ^ v6325)
  t174 = (v6333 * v6387)
  t175 = (v6420 ^ v6337)
  t176 = zext<?>(v6433)
  t177 = zext<?>(v6438)
  t178 = (v6457 * v6387)
  t179 = (v6325 ^ v6331)
  t180 = (v6463 ^ v6459)
  t181 = (v6329 * v6387)
  t182 = (v6477 ^ v6339)
  t183 = (v6335 * v6387)
  t184 = (v6492 - v6488)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2247)
  t242 = extract<55:48>(v2247)
  t243 = extract<47:40>(v2247)
  t244 = extract<39:32>(v2247)
  t245 = extract<31:24>(v2247)
  t246 = extract<23:16>(v2247)
  t247 = extract<15:8>(v2247)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = (v2809 - v2800)
  t270 = (extract<31:0>(v2818) + zext<?>(v2827))
  t271 = extract<31:0>((0x28 + v2792))
  t272 = (v2988 & 0xffffff)
  t273 = (v2991 - 0x28)
  t274 = (extract<31:0>(v3003) + extract<31:0>(v3025))
  t275 = (v3027 & 0xffffff)
  t276 = (extract<31:0>(v3075) & extract<31:0>(v3025))
  t277 = (v3077 + extract<31:0>(v3054))
  t278 = extract<63:56>(v2940)
  t279 = extract<55:48>(v2940)
  t280 = extract<47:40>(v2940)
  t281 = extract<39:32>(v2940)
  t282 = extract<31:24>(v2940)
  t283 = extract<23:16>(v2940)
  t284 = extract<15:8>(v2940)
  t285 = extract<63:56>(v3265)
  t286 = extract<55:48>(v3265)
  t287 = extract<47:40>(v3265)
  t288 = extract<39:32>(v3265)
  t289 = extract<31:24>(v3265)
  t290 = extract<23:16>(v3265)
  t291 = extract<15:8>(v3265)
  t292 = (v3525 - v3532)
  t293 = (extract<31:0>(v3551) & extract<31:0>(v3472))
  t294 = extract<63:56>(v3596)
  t295 = extract<55:48>(v3596)
  t296 = extract<47:40>(v3596)
  t297 = extract<39:32>(v3596)
  t298 = extract<31:24>(v3595)
  t299 = extract<23:16>(v3595)
  t300 = extract<15:8>(v3595)
  t301 = extract<63:56>(v3001)
  t302 = extract<55:48>(v3001)
  t303 = extract<47:40>(v3001)
  t304 = extract<39:32>(v3001)
  t305 = extract<31:24>(v3001)
  t306 = extract<23:16>(v3001)
  t307 = extract<15:8>(v3001)
  t308 = extract<63:56>(v4653)
  t309 = extract<55:48>(v4653)
  t310 = extract<47:40>(v4653)
  t311 = extract<39:32>(v4653)
  t312 = extract<31:24>(v4653)
  t313 = extract<23:16>(v4653)
  t314 = extract<15:8>(v4653)
  t315 = extract<63:56>(v4690)
  t316 = extract<55:48>(v4690)
  t317 = extract<47:40>(v4690)
  t318 = extract<39:32>(v4690)
  t319 = extract<31:24>(v4690)
  t320 = extract<23:16>(v4690)
  t321 = extract<15:8>(v4690)
  t322 = extract<63:56>(v4722)
  t323 = extract<55:48>(v4722)
  t324 = extract<47:40>(v4722)
  t325 = extract<39:32>(v4722)
  t326 = extract<31:24>(v4722)
  t327 = extract<23:16>(v4722)
  t328 = extract<15:8>(v4722)
  t329 = extract<63:56>(v4735)
  t330 = extract<55:48>(v4735)
  t331 = extract<47:40>(v4735)
  t332 = extract<39:32>(v4735)
  t333 = extract<31:24>(v4735)
  t334 = extract<23:16>(v4735)
  t335 = extract<15:8>(v4735)
  t336 = extract<63:56>(v4748)
  t337 = extract<55:48>(v4748)
  t338 = extract<47:40>(v4748)
  t339 = extract<39:32>(v4748)
  t340 = extract<31:24>(v4748)
  t341 = extract<23:16>(v4748)
  t342 = extract<15:8>(v4748)
  t343 = extract<63:56>(v4761)
  t344 = extract<55:48>(v4761)
  t345 = extract<47:40>(v4761)
  t346 = extract<39:32>(v4761)
  t347 = extract<31:24>(v4761)
  t348 = extract<23:16>(v4761)
  t349 = extract<15:8>(v4761)
  t350 = extract<63:56>(v4776)
  t351 = extract<55:48>(v4776)
  t352 = extract<47:40>(v4776)
  t353 = extract<39:32>(v4776)
  t354 = extract<31:24>(v4776)
  t355 = extract<23:16>(v4776)
  t356 = extract<15:8>(v4776)
  t357 = extract<63:56>(v5330)
  t358 = extract<55:48>(v5330)
  t359 = extract<47:40>(v5330)
  t360 = extract<39:32>(v5330)
  t361 = extract<31:24>(v5330)
  t362 = extract<23:16>(v5330)
  t363 = extract<15:8>(v5330)
  t364 = extract<31:0>((0x30 + v4845))
  t365 = (v5349 & 0x3fffff)
  t366 = (v5352 - 0x30)
  t367 = (extract<31:0>(v5362) + extract<31:0>(v5384))
  t368 = (v5386 & 0x3fffff)
  t369 = (extract<31:0>(v5434) & extract<31:0>(v5384))
  t370 = (v5436 + extract<31:0>(v5413))
  t371 = extract<63:56>(v5500)
  t372 = extract<55:48>(v5500)
  t373 = extract<47:40>(v5500)
  t374 = extract<39:32>(v5500)
  t375 = extract<31:24>(v5500)
  t376 = extract<23:16>(v5500)
  t377 = extract<15:8>(v5500)
  t378 = (0xed & v3595)
  t379 = extract<63:56>(v5724)
  t380 = extract<55:48>(v5724)
  t381 = extract<47:40>(v5724)
  t382 = extract<39:32>(v5724)
  t383 = extract<31:24>(v5724)
  t384 = extract<23:16>(v5724)
  t385 = extract<15:8>(v5724)
  t386 = extract<63:56>(v5767)
  t387 = extract<55:48>(v5767)
  t388 = extract<47:40>(v5767)
  t389 = extract<39:32>(v5767)
  t390 = extract<31:24>(v5767)
  t391 = extract<23:16>(v5767)
  t392 = extract<15:8>(v5767)
  t393 = extract<63:56>(v5869)
  t394 = extract<55:48>(v5869)
  t395 = extract<47:40>(v5869)
  t396 = extract<39:32>(v5869)
  t397 = extract<31:24>(v5869)
  t398 = extract<23:16>(v5869)
  t399 = extract<15:8>(v5869)
  t400 = extract<63:56>(v5888)
  t401 = extract<55:48>(v5888)
  t402 = extract<47:40>(v5888)
  t403 = extract<39:32>(v5888)
  t404 = extract<31:24>(v5888)
  t405 = extract<23:16>(v5888)
  t406 = extract<15:8>(v5888)
  t407 = extract<63:56>(v6163)
  t408 = extract<55:48>(v6163)
  t409 = extract<47:40>(v6163)
  t410 = extract<39:32>(v6163)
  t411 = extract<31:24>(v6163)
  t412 = extract<23:16>(v6163)
  t413 = extract<15:8>(v6163)
  t414 = extract<63:56>(v6167)
  t415 = extract<55:48>(v6167)
  t416 = extract<47:40>(v6167)
  t417 = extract<39:32>(v6167)
  t418 = extract<31:24>(v6167)
  t419 = extract<23:16>(v6167)
  t420 = extract<15:8>(v6167)
  t421 = extract<63:56>(v6187)
  t422 = extract<55:48>(v6187)
  t423 = extract<47:40>(v6187)
  t424 = extract<39:32>(v6187)
  t425 = extract<31:24>(v6187)
  t426 = extract<23:16>(v6187)
  t427 = extract<15:8>(v6187)
  t428 = extract<63:56>(v6183)
  t429 = extract<55:48>(v6183)
  t430 = extract<47:40>(v6183)
  t431 = extract<39:32>(v6183)
  t432 = extract<31:24>(v6183)
  t433 = extract<23:16>(v6183)
  t434 = extract<15:8>(v6183)
  t435 = extract<63:56>(v6141)
  t436 = extract<55:48>(v6141)
  t437 = extract<47:40>(v6141)
  t438 = extract<39:32>(v6141)
  t439 = extract<31:24>(v6141)
  t440 = extract<23:16>(v6141)
  t441 = extract<15:8>(v6141)
  t442 = extract<63:56>(v6197)
  t443 = extract<55:48>(v6197)
  t444 = extract<47:40>(v6197)
  t445 = extract<39:32>(v6197)
  t446 = extract<31:24>(v6197)
  t447 = extract<23:16>(v6197)
  t448 = extract<15:8>(v6197)
  t449 = extract<63:56>(v6175)
  t450 = extract<55:48>(v6175)
  t451 = extract<47:40>(v6175)
  t452 = extract<39:32>(v6175)
  t453 = extract<31:24>(v6175)
  t454 = extract<23:16>(v6175)
  t455 = extract<15:8>(v6175)
  t456 = extract<63:56>(v6327)
  t457 = extract<55:48>(v6327)
  t458 = extract<47:40>(v6327)
  t459 = extract<39:32>(v6327)
  t460 = extract<31:24>(v6327)
  t461 = extract<23:16>(v6327)
  t462 = extract<15:8>(v6327)
  t463 = (extract<31:0>(v6387) * 0xffffdf6b)
  t464 = (v6433 ^ 0x4d4b)
  t465 = extract<15:8>(v6438)
  t466 = extract<15:0>(v6438)
  t467 = extract<63:56>(v6481)
  t468 = extract<55:48>(v6481)
  t469 = extract<47:40>(v6481)
  t470 = extract<39:32>(v6481)
  t471 = extract<31:24>(v6481)
  t472 = extract<23:16>(v6481)
  t473 = extract<15:8>(v6481)
  t474 = extract<7:0>(v6494)
  t475 = (0x2 * extract<7:0>(v6494))
  t476 = (0x3 * extract<7:0>(v6494))
  t477 = (0x4 * extract<7:0>(v6494))
  t478 = (0x5 * extract<7:0>(v6494))
  t479 = (0x6 * extract<7:0>(v6494))
  t480 = (0x7 * extract<7:0>(v6494))
  t481 = (0x8 * extract<7:0>(v6494))
  t482 = (0x9 * extract<7:0>(v6494))
  t483 = (0xa * extract<7:0>(v6494))
  t484 = (0xb * extract<7:0>(v6494))
  t485 = (0xc * extract<7:0>(v6494))
  t486 = (0xd * extract<7:0>(v6494))
  t487 = (0xe * extract<7:0>(v6494))
  t488 = (0xf * extract<7:0>(v6494))
  t489 = (0x10 * extract<7:0>(v6494))
  t490 = (0x11 * extract<7:0>(v6494))
  t491 = (0x12 * extract<7:0>(v6494))
  t492 = (0x13 * extract<7:0>(v6494))
  t493 = (0x14 * extract<7:0>(v6494))
  t494 = (0x15 * extract<7:0>(v6494))
  t495 = (0x16 * extract<7:0>(v6494))
  t496 = (0x17 * extract<7:0>(v6494))
  t497 = (0x18 * extract<7:0>(v6494))
  t498 = (0x19 * extract<7:0>(v6494))
  t499 = (0x1a * extract<7:0>(v6494))
  t500 = (0x1b * extract<7:0>(v6494))
  t501 = (0x1c * extract<7:0>(v6494))
  t502 = (0x1d * extract<7:0>(v6494))
  t503 = (0x1e * extract<7:0>(v6494))
  t504 = (0x1f * extract<7:0>(v6494))
  t505 = (0x20 * extract<7:0>(v6494))
  t506 = (0x21 * extract<7:0>(v6494))
  t507 = (0x22 * extract<7:0>(v6494))
  t508 = (0x23 * extract<7:0>(v6494))
  t509 = (0x24 * extract<7:0>(v6494))
  t510 = (0x25 * extract<7:0>(v6494))
  t511 = (0x26 * extract<7:0>(v6494))
  t512 = (0x27 * extract<7:0>(v6494))
  t513 = (0x28 * extract<7:0>(v6494))
  t514 = (0x29 * extract<7:0>(v6494))
  t515 = (0x2a * extract<7:0>(v6494))
  t516 = (0x2b * extract<7:0>(v6494))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e8ecd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805bb1ac: mov rbp, rsp
    rbp = v2770;

    // 0x1805bb1b6: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1805bb1bb: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1805bb1cd: mov rcx, rsi
    rcx = v2792;

    // 0x1805bb1d0: and rcx, rax
    rcx = t1;

    // 0x1805bb1d3: lea rdx, [rsi + 0x28]
    rdx = t2;

    // 0x1805bb1d7: and rdx, rax
    rdx = t3;

    // 0x1805bb1da: mov rax, rsi
    rax = v2792;

    // 0x1805bb1dd: shr rax, 0x24
    rax = t4;

    // 0x1805bb1e4: adc eax, 0
    rax = t5;

    // 0x1805bb1e7: shl rax, 0x24
    rax = t6;

    // 0x1805bb1eb: or rax, rdx
    rax = t7;

    // 0x1805bb21d: sub rcx, rax
    rcx = t8;

    // 0x1805bb224: mov r14, rdx
    r14 = v2903;

    // 0x1805bb22e: add rcx, rax
    rcx = v2849;

    // 0x1805bb231: mov r10, rcx
    r10 = v2932;

    // 0x1805bb257: mov rbx, rcx
    rbx = v2973;

    // 0x1805bb25e: lea eax, [rsi + 0x28]
    rax = t9;

    // 0x1805bb261: and eax, 0xffffff
    rax = t10;

    // 0x1805bb266: mov rcx, rsi
    rcx = v2792;

    // 0x1805bb269: mov r9, rsi
    r9 = v2792;

    // 0x1805bb26c: shr rcx, 0x18
    rcx = t11;

    // 0x1805bb275: setb dl
    rdx = t12;

    // 0x1805bb278: add ecx, edx
    rcx = t13;

    // 0x1805bb27a: mov rsi, rcx
    rsi = v3028;

    // 0x1805bb27d: shl rsi, 0x18
    rsi = t14;

    // 0x1805bb281: or rax, rsi
    rax = t15;

    // 0x1805bb284: mov rsi, r9
    rsi = v3001;

    // 0x1805bb287: shr rsi, 0x30
    rsi = t16;

    // 0x1805bb294: sete r8b
    r8 = t17;

    // 0x1805bb298: and r8d, edx
    r8 = t18;

    // 0x1805bb29b: add r8d, esi
    r8 = t19;

    // 0x1805bb29e: shl r8, 0x30
    r8 = t20;

    // 0x1805bb2ac: and rcx, rax
    rcx = t21;

    // 0x1805bb2af: sub rcx, r10
    rcx = t22;

    // 0x1805bb2b2: mov r11, r10
    r11 = v2940;

    // 0x1805bb2b9: add rcx, r8
    rcx = t23;

    // 0x1805bb2c0: mov rbx, rcx
    rbx = v3139;

    // 0x1805bb2f2: mov r15, rcx
    r15 = v3203;

    // 0x1805bb303: mov rsi, r9
    rsi = v3001;

    // 0x1805bb306: xor rsi, rdx
    rsi = t24;

    // 0x1805bb309: imul rsi, rdx
    rsi = t25;

    // 0x1805bb30d: mov rcx, rsi
    rcx = v3229;

    // 0x1805bb310: shr rcx, 0x3c
    rcx = t26;

    // 0x1805bb314: mov rax, rsi
    rax = v3229;

    // 0x1805bb317: shr rax, 0x20
    rax = t27;

    // 0x1805bb31b: shr rax, cl
    rax = t28;

    // 0x1805bb31e: xor rax, rsi
    rax = t29;

    // 0x1805bb321: imul rax, rdx
    rax = t30;

    // 0x1805bb32f: mov rsi, r9
    rsi = v3001;

    // 0x1805bb332: xor rsi, rdx
    rsi = t31;

    // 0x1805bb335: imul rsi, rdx
    rsi = t32;

    // 0x1805bb339: mov rcx, rsi
    rcx = v3280;

    // 0x1805bb33c: shr rcx, 0x3c
    rcx = t33;

    // 0x1805bb340: mov r8, rsi
    r8 = v3280;

    // 0x1805bb343: shr r8, 0x20
    r8 = t34;

    // 0x1805bb347: shr r8, cl
    r8 = t35;

    // 0x1805bb34a: xor r8, rsi
    r8 = t36;

    // 0x1805bb34d: imul r8, rdx
    r8 = t37;

    // 0x1805bb351: xor r8, rax
    r8 = t38;

    // 0x1805bb35e: xor rsi, r8
    rsi = t39;

    // 0x1805bb36b: mov r8, r9
    r8 = v3001;

    // 0x1805bb36e: xor r8, rdx
    r8 = t40;

    // 0x1805bb371: imul r8, rdx
    r8 = t41;

    // 0x1805bb375: mov rcx, r8
    rcx = v3347;

    // 0x1805bb378: shr rcx, 0x3c
    rcx = t42;

    // 0x1805bb37c: mov r10, r8
    r10 = v3347;

    // 0x1805bb37f: shr r10, 0x20
    r10 = t43;

    // 0x1805bb383: shr r10, cl
    r10 = t44;

    // 0x1805bb386: xor r10, r8
    r10 = t45;

    // 0x1805bb389: imul r10, rdx
    r10 = t46;

    // 0x1805bb38d: xor r10, rax
    r10 = t47;

    // 0x1805bb39e: xor rcx, r10
    rcx = t48;

    // 0x1805bb3a5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1805bb3ad: sub rdx, r11
    rdx = t49;

    // 0x1805bb3b0: sub rdx, rbx
    rdx = v3427;

    // 0x1805bb3bd: or rcx, rsi
    rcx = t50;

    // 0x1805bb3c0: sete dl
    rdx = t51;

    // 0x1805bb3cd: mov r8, r9
    r8 = v3001;

    // 0x1805bb3d0: xor r8, rsi
    r8 = t52;

    // 0x1805bb3d3: imul r8, rsi
    r8 = t53;

    // 0x1805bb3d7: mov rcx, r8
    rcx = v3485;

    // 0x1805bb3da: shr rcx, 0x3c
    rcx = t54;

    // 0x1805bb3de: mov r10, r8
    r10 = v3485;

    // 0x1805bb3e1: shr r10, 0x20
    r10 = t55;

    // 0x1805bb3e5: shr r10, cl
    r10 = t56;

    // 0x1805bb3e8: xor r10, r8
    r10 = t57;

    // 0x1805bb3eb: imul r10, rsi
    r10 = t58;

    // 0x1805bb3ef: xor r10, rax
    r10 = t59;

    // 0x1805bb401: sete al
    rax = t60;

    // 0x1805bb404: mov rsi, rax
    rsi = v3549;

    // 0x1805bb407: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1805bb419: mov r10, rax
    r10 = v3553;

    // 0x1805bb41c: xor r10, r8
    r10 = v3555;

    // 0x1805bb423: mov rcx, r10
    rcx = v3566;

    // 0x1805bb42a: mov r15, r10
    r15 = v3566;

    // 0x1805bb434: and esi, edx
    rsi = t61;

    // 0x1805bb44b: mov r10, rax
    r10 = v3553;

    // 0x1805bb44e: xor r10, r8
    r10 = v3625;

    // 0x1805bb455: mov rcx, r10
    rcx = v3636;

    // 0x1805bb45c: mov rdx, r10
    rdx = v3636;

    // 0x1805bb47a: mov r10, rax
    r10 = v3553;

    // 0x1805bb47d: xor r10, r8
    r10 = v3683;

    // 0x1805bb484: mov rcx, r10
    rcx = v3694;

    // 0x1805bb48b: mov rbx, r10
    rbx = v3694;

    // 0x1805bb4c9: mov r10, rax
    r10 = v3553;

    // 0x1805bb4cc: xor r10, r8
    r10 = v3768;

    // 0x1805bb4d3: mov rcx, r10
    rcx = v3779;

    // 0x1805bb4da: mov rbx, r10
    rbx = v3779;

    // 0x1805bb50e: mov rbx, r9
    rbx = v3001;

    // 0x1805bb511: xor rbx, r8
    rbx = t62;

    // 0x1805bb514: imul rbx, r8
    rbx = t63;

    // 0x1805bb518: mov rcx, rbx
    rcx = v3863;

    // 0x1805bb51b: shr rcx, 0x3c
    rcx = t64;

    // 0x1805bb51f: mov r10, rbx
    r10 = v3863;

    // 0x1805bb522: shr r10, 0x20
    r10 = t65;

    // 0x1805bb526: shr r10, cl
    r10 = t66;

    // 0x1805bb532: xor r10, rbx
    r10 = t67;

    // 0x1805bb535: imul r10, r8
    r10 = t68;

    // 0x1805bb543: mov rbx, r9
    rbx = v3001;

    // 0x1805bb546: xor rbx, r8
    rbx = t69;

    // 0x1805bb549: imul rbx, r8
    rbx = t70;

    // 0x1805bb54d: mov rcx, rbx
    rcx = v3934;

    // 0x1805bb550: shr rcx, 0x3c
    rcx = t71;

    // 0x1805bb554: mov r13, rbx
    r13 = v3934;

    // 0x1805bb557: shr r13, 0x20
    r13 = t72;

    // 0x1805bb55b: shr r13, cl
    r13 = t73;

    // 0x1805bb55e: xor r13, rbx
    r13 = t74;

    // 0x1805bb561: imul r13, r8
    r13 = t75;

    // 0x1805bb565: xor r10, r13
    r10 = t76;

    // 0x1805bb572: mov rbx, r9
    rbx = v3001;

    // 0x1805bb579: xor rbx, r8
    rbx = t77;

    // 0x1805bb57c: imul rbx, r8
    rbx = t78;

    // 0x1805bb580: mov rcx, rbx
    rcx = v4003;

    // 0x1805bb583: shr rcx, 0x3c
    rcx = t79;

    // 0x1805bb587: mov r14, rbx
    r14 = v4003;

    // 0x1805bb58a: shr r14, 0x20
    r14 = t80;

    // 0x1805bb58e: shr r14, cl
    r14 = t81;

    // 0x1805bb59b: xor rcx, r10
    rcx = t82;

    // 0x1805bb59e: xor r14, rbx
    r14 = t83;

    // 0x1805bb5a1: imul r14, r8
    r14 = t84;

    // 0x1805bb5a5: xor r14, r13
    r14 = t85;

    // 0x1805bb5b2: xor r10, r14
    r10 = t86;

    // 0x1805bb5b5: or r10, rcx
    r10 = t87;

    // 0x1805bb5c2: mov rbx, r9
    rbx = v3001;

    // 0x1805bb5c5: xor rbx, r8
    rbx = t88;

    // 0x1805bb5c8: imul rbx, r8
    rbx = t89;

    // 0x1805bb5cc: mov rcx, rbx
    rcx = v4086;

    // 0x1805bb5cf: shr rcx, 0x3c
    rcx = t90;

    // 0x1805bb5d3: mov r14, rbx
    r14 = v4086;

    // 0x1805bb5d6: shr r14, 0x20
    r14 = t91;

    // 0x1805bb5da: shr r14, cl
    r14 = t92;

    // 0x1805bb5dd: xor r14, rbx
    r14 = t93;

    // 0x1805bb5e0: imul r14, r8
    r14 = t94;

    // 0x1805bb5e4: xor r14, r13
    r14 = t95;

    // 0x1805bb5f1: xor rcx, r14
    rcx = t96;

    // 0x1805bb5f4: mov r12, rdi
    r12 = v2794;

    // 0x1805bb5fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2973;

    // 0x1805bb607: or rcx, r10
    rcx = t97;

    // 0x1805bb60f: sete cl
    rcx = t98;

    // 0x1805bb622: mov r9, rax
    r9 = v3553;

    // 0x1805bb625: mov rdi, rax
    rdi = v3553;

    // 0x1805bb628: xor rdi, r10
    rdi = v4193;

    // 0x1805bb62f: mov rcx, rdi
    rcx = v4206;

    // 0x1805bb636: mov r11, rdi
    r11 = v4206;

    // 0x1805bb64a: mov rdx, rax
    rdx = v3553;

    // 0x1805bb64d: xor rdx, rsi
    rdx = v4235;

    // 0x1805bb654: mov rcx, rdx
    rcx = v4246;

    // 0x1805bb65b: mov rax, rdx
    rax = v4246;

    // 0x1805bb68d: mov rsi, r9
    rsi = v4195;

    // 0x1805bb694: xor rsi, rax
    rsi = v4313;

    // 0x1805bb69b: mov rcx, rsi
    rcx = v4335;

    // 0x1805bb6a2: mov rdi, rsi
    rdi = v4335;

    // 0x1805bb6c6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3203;

    // 0x1805bb6dd: xor r9, r8
    r9 = v4411;

    // 0x1805bb6e4: mov rcx, r9
    rcx = v4420;

    // 0x1805bb6eb: mov rdi, r9
    rdi = v4420;

    // 0x1805bb73e: mov rsi, rcx
    rsi = v4490;

    // 0x1805bb741: or rsi, rax
    rsi = v4539;

    // 0x1805bb74b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2873;

    // 0x1805bb74f: or rcx, rdx
    rcx = v4572;

    // 0x1805bb75a: or rcx, rax
    rcx = v4574;

    // 0x1805bb75d: or rcx, qword ptr [rbp - 0x10]
    rcx = v4594;

    // 0x1805bb761: or rcx, rsi
    rcx = v4601;

    // 0x1805bb764: mov r9, qword ptr [rbp - 0x48]
    r9 = v3894;

    // 0x1805bb768: or rcx, r9
    rcx = v4608;

    // 0x1805bb779: imul rax, rcx
    rax = v4635;

    // 0x1805bb78a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x1805bb78e: imul rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x1805bb79d: mov rax, qword ptr [rbp - 0x28]
    rax = v2940;

    // 0x1805bb7a1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3139;

    // 0x1805bb7a5: add rax, rcx
    rax = v4668;

    // 0x1805bb7b2: mov r8, qword ptr [rbp - 0x58]
    r8 = v3596;

    // 0x1805bb7b6: mov rcx, r8
    rcx = v4682;

    // 0x1805bb7b9: imul rcx, rdx
    rcx = t99;

    // 0x1805bb7bd: add rcx, qword ptr [rsi + 0x50]
    rcx = t100;

    // 0x1805bb7c5: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1805bb7cc: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x1805bb7d7: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x1805bb7e2: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x1805bb7f0: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v2054;

    // 0x1805bb7fe: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2398;

    // 0x1805bb805: mov rdx, qword ptr [rsi + 0x138]
    rdx = v2053;

    // 0x1805bb813: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3443;

    // 0x1805bb829: mov rbx, r12
    rbx = v4142;

    // 0x1805bb853: mov r12, qword ptr [rbp - 0x80]
    r12 = v3001;

    // 0x1805bb857: mov rsi, r12
    rsi = v4845;

    // 0x1805bb85a: xor rsi, rdx
    rsi = t101;

    // 0x1805bb85d: imul rsi, rdx
    rsi = t102;

    // 0x1805bb861: mov rcx, rsi
    rcx = v4856;

    // 0x1805bb864: shr rcx, 0x3c
    rcx = t103;

    // 0x1805bb868: mov rdi, rsi
    rdi = v4856;

    // 0x1805bb86b: shr rdi, 0x20
    rdi = t104;

    // 0x1805bb86f: shr rdi, cl
    rdi = t105;

    // 0x1805bb87f: xor rdi, rsi
    rdi = t106;

    // 0x1805bb882: imul rdi, rdx
    rdi = t107;

    // 0x1805bb886: xor rdi, qword ptr [rbp - 0x38]
    rdi = t108;

    // 0x1805bb894: add rax, rdi
    rax = t109;

    // 0x1805bb897: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2903;

    // 0x1805bb8ab: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4195;

    // 0x1805bb8af: mov rsi, rbx
    rsi = v4941;

    // 0x1805bb8b2: xor rsi, rdx
    rsi = v4939;

    // 0x1805bb8b9: mov rcx, rsi
    rcx = v4952;

    // 0x1805bb8c0: mov r14, rsi
    r14 = v4952;

    // 0x1805bb8d4: imul rax, r8
    rax = t110;

    // 0x1805bb8ea: sub rcx, rax
    rcx = t111;

    // 0x1805bb8f1: add rcx, rax
    rcx = v4999;

    // 0x1805bb8f4: mov rax, r14
    rax = v4992;

    // 0x1805bb8f7: sub rax, rcx
    rax = t112;

    // 0x1805bb904: add r15, rax
    r15 = t113;

    // 0x1805bb90b: add r15, rcx
    r15 = v5030;

    // 0x1805bb918: mov rsi, r12
    rsi = v4845;

    // 0x1805bb91b: xor rsi, rdx
    rsi = t114;

    // 0x1805bb91e: imul rsi, rdx
    rsi = t115;

    // 0x1805bb922: mov rcx, rsi
    rcx = v5081;

    // 0x1805bb925: shr rcx, 0x3c
    rcx = t116;

    // 0x1805bb929: mov rax, rsi
    rax = v5081;

    // 0x1805bb92c: shr rax, 0x20
    rax = t117;

    // 0x1805bb930: shr rax, cl
    rax = t118;

    // 0x1805bb933: xor rax, rsi
    rax = t119;

    // 0x1805bb936: imul rax, rdx
    rax = t120;

    // 0x1805bb93a: xor rax, r13
    rax = t121;

    // 0x1805bb947: sub rdx, r15
    rdx = t122;

    // 0x1805bb94f: sub rax, r15
    rax = t123;

    // 0x1805bb952: sub rax, rdx
    rax = v5142;

    // 0x1805bb95f: mov r9, rbx
    r9 = v4941;

    // 0x1805bb962: xor r9, rdi
    r9 = v5158;

    // 0x1805bb969: mov rcx, r9
    rcx = v5169;

    // 0x1805bb970: mov rbx, r9
    rbx = v5169;

    // 0x1805bb984: add rcx, rax
    rcx = t124;

    // 0x1805bb99a: add rdi, r15
    rdi = v5062;

    // 0x1805bb99d: mov rax, rbx
    rax = v5219;

    // 0x1805bb9a0: sub rax, r15
    rax = t125;

    // 0x1805bb9a3: sub rax, rdx
    rax = v5242;

    // 0x1805bb9a6: sub rax, rcx
    rax = v5250;

    // 0x1805bb9b3: sub rcx, rdi
    rcx = t126;

    // 0x1805bb9bb: sub rax, rcx
    rax = v5258;

    // 0x1805bb9c8: add rdx, rax
    rdx = t127;

    // 0x1805bb9cb: add rdi, qword ptr [rbp - 0x28]
    rdi = t128;

    // 0x1805bb9cf: add rdi, rcx
    rdi = v5298;

    // 0x1805bb9dc: add rax, rdi
    rax = t129;

    // 0x1805bb9df: mov r11, qword ptr [rbp - 0x88]
    r11 = v4490;

    // 0x1805bb9ea: add rax, rdx
    rax = v5316;

    // 0x1805bb9f1: lea ecx, [r12 + 0x30]
    rcx = t130;

    // 0x1805bb9f6: and ecx, 0x3fffff
    rcx = t131;

    // 0x1805bb9fc: mov rdx, r12
    rdx = v4845;

    // 0x1805bb9ff: shr rdx, 0x16
    rdx = t132;

    // 0x1805bba08: setb dil
    rdi = t133;

    // 0x1805bba0c: add edx, edi
    rdx = t134;

    // 0x1805bba0e: mov r8, rdx
    r8 = v5387;

    // 0x1805bba11: shl r8, 0x16
    r8 = t135;

    // 0x1805bba15: or rcx, r8
    rcx = t136;

    // 0x1805bba18: mov r8, r12
    r8 = v4845;

    // 0x1805bba1b: shr r8, 0x2c
    r8 = t137;

    // 0x1805bba28: sete r9b
    r9 = t138;

    // 0x1805bba2c: and r9d, edi
    r9 = t139;

    // 0x1805bba2f: add r9d, r8d
    r9 = t140;

    // 0x1805bba3c: and rdx, rcx
    rdx = t141;

    // 0x1805bba3f: shl r9, 0x2c
    r9 = t142;

    // 0x1805bba43: or rdx, r9
    rdx = t143;

    // 0x1805bba50: imul rcx, rdx
    rcx = t144;

    // 0x1805bba5e: imul rdi, rdx
    rdi = t145;

    // 0x1805bba62: add rdi, r12
    rdi = t146;

    // 0x1805bba65: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5488;

    // 0x1805bba6a: add rdi, rcx
    rdi = t147;

    // 0x1805bba6d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x1805bba78: mov rax, qword ptr [rbp - 0x90]
    rax = v4508;

    // 0x1805bba8c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3596;

    // 0x1805bba90: imul rdx, rcx
    rdx = t148;

    // 0x1805bba94: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5003;

    // 0x1805bba98: or ecx, esi
    rcx = t61;

    // 0x1805bba9a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3894;

    // 0x1805bba9e: or ecx, r12d
    rcx = t61;

    // 0x1805bbaa5: and r13d, ecx
    r13 = t149;

    // 0x1805bbab2: add rcx, rdx
    rcx = t150;

    // 0x1805bbab9: sub rdx, rcx
    rdx = v5545;

    // 0x1805bbac6: add rdi, rdx
    rdi = t151;

    // 0x1805bbacd: sub rdx, rdi
    rdx = v5591;

    // 0x1805bbada: add r9, rdx
    r9 = t152;

    // 0x1805bbae2: sub rdx, r9
    rdx = v5613;

    // 0x1805bbaef: add rax, rdx
    rax = t153;

    // 0x1805bbaf2: mov r8, qword ptr [rbp - 0x10]
    r8 = v4175;

    // 0x1805bbafe: sub rdx, rax
    rdx = v5635;

    // 0x1805bbb0b: add r15, rdx
    r15 = t154;

    // 0x1805bbb0e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4722;

    // 0x1805bbb15: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4776;

    // 0x1805bbb1c: sub rax, rsi
    rax = t155;

    // 0x1805bbb1f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4554;

    // 0x1805bbb2a: or rdx, r8
    rdx = v5653;

    // 0x1805bbb2d: or rdx, r13
    rdx = v5570;

    // 0x1805bbb30: imul rax, rdx
    rax = t156;

    // 0x1805bbb34: add rax, rsi
    rax = t157;

    // 0x1805bbb3b: mov rax, qword ptr [rbp - 0x30]
    rax = v4791;

    // 0x1805bbb3f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4735;

    // 0x1805bbb46: sub rsi, rax
    rsi = v5745;

    // 0x1805bbb49: imul rsi, rdx
    rsi = t158;

    // 0x1805bbb4d: add rsi, rax
    rsi = v5755;

    // 0x1805bbb50: mov rdx, rsi
    rdx = v5759;

    // 0x1805bbb53: mov rsi, rax
    rsi = v5743;

    // 0x1805bbb5a: or r13, r8
    r13 = v5570;

    // 0x1805bbb5d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4748;

    // 0x1805bbb64: mov rdx, r8
    rdx = v5789;

    // 0x1805bbb67: mov rax, qword ptr [rbp - 0xb8]
    rax = v4761;

    // 0x1805bbb6e: sub rdx, rax
    rdx = t159;

    // 0x1805bbb71: imul r13, rdx
    r13 = t160;

    // 0x1805bbb75: add r13, rax
    r13 = t161;

    // 0x1805bbb82: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4889;

    // 0x1805bbb8a: imul r8, rax
    r8 = t162;

    // 0x1805bbb8e: sub rdx, r13
    rdx = t163;

    // 0x1805bbb91: mov rax, qword ptr [rbp - 0x70]
    rax = v4539;

    // 0x1805bbb99: sub r8, r13
    r8 = t164;

    // 0x1805bbb9c: sub r8, rdx
    r8 = v5841;

    // 0x1805bbb9f: add rdx, r13
    rdx = v5807;

    // 0x1805bbba6: add rdx, r8
    rdx = v5857;

    // 0x1805bbbb0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4653;

    // 0x1805bbbbe: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3173;

    // 0x1805bbbc5: or rdx, qword ptr [rbp - 0xd8]
    rdx = v5901;

    // 0x1805bbbcc: mov r8, qword ptr [rbp - 0x50]
    r8 = v4195;

    // 0x1805bbbd0: sub r8, rsi
    r8 = v5910;

    // 0x1805bbbd3: or rdx, r11
    rdx = v5903;

    // 0x1805bbbda: add rdx, rsi
    rdx = v5769;

    // 0x1805bbbe4: mov r13, r10
    r13 = v5508;

    // 0x1805bbc02: sub r8, rdx
    r8 = v5966;

    // 0x1805bbc09: sub rbx, rdx
    rbx = v5219;

    // 0x1805bbc0c: sub rbx, r8
    rbx = v5980;

    // 0x1805bbc20: add rdx, qword ptr [rbp - 0x28]
    rdx = v4709;

    // 0x1805bbc24: add rdx, r8
    rdx = v6010;

    // 0x1805bbc34: add rsi, r10
    rsi = v6028;

    // 0x1805bbc3e: add rcx, qword ptr [rbp - 0x40]
    rcx = v4690;

    // 0x1805bbc42: add rcx, rdi
    rcx = v6055;

    // 0x1805bbc45: add rcx, r9
    rcx = v6063;

    // 0x1805bbc48: add rcx, qword ptr [rbp - 0x18]
    rcx = v6071;

    // 0x1805bbc4c: add rcx, r15
    rcx = v6079;

    // 0x1805bbc59: add rdx, rcx
    rdx = t165;

    // 0x1805bbc5c: add rdx, qword ptr [rbp - 0x38]
    rdx = t166;

    // 0x1805bbc60: mov r12, r13
    r12 = v5950;

    // 0x1805bbc6a: pop rbp
    rbp = v2057;

    // 0x1803e42c0: mov rsp, r12
    rsp = v6113;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5500;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5724;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5767;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5869;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5888;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5931;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180207b8a: mov r9, r8
    r9 = v6147;

    // 0x180207b8d: mov rsi, rdx
    rsi = v6157;

    // 0x180207b90: mov r15, rcx
    r15 = v6155;

    // 0x180207b9d: movabs r10, 0xbd9906e7def65269
    r10 = 0xbd9906e7def65269;

    // 0x180207bd9: mov r8, rsi
    r8 = v6325;

    // 0x180207bdc: imul r8, rax
    r8 = t167;

    // 0x180207be0: mov rbp, r8
    rbp = v6345;

    // 0x180207be3: shr rbp, 0x20
    rbp = t168;

    // 0x180207be7: mov rcx, r8
    rcx = v6345;

    // 0x180207bea: shr rcx, 0x3c
    rcx = t169;

    // 0x180207bee: movabs rbx, 0x3d9a2c178840a4a
    rbx = 0x3d9a2c178840a4a;

    // 0x180207bf8: shr rbp, cl
    rbp = t170;

    // 0x180207bfb: xor rbp, r8
    rbp = t171;

    // 0x180207bfe: imul rbp, rax
    rbp = t172;

    // 0x180207c02: xor rbp, rsi
    rbp = t173;

    // 0x180207c14: sub r8, rax
    r8 = v6409;

    // 0x180207c81: imul rdi, rbp
    rdi = t174;

    // 0x180207c85: xor rdi, rdx
    rdi = t175;

    // 0x180207c8c: imul ecx, ebp, 0xffffdf6b
    rcx = t176;

    // 0x180207c92: xor ecx, 0x4d4b
    rcx = t177;

    // 0x180207c98: lea r12, [rsp + 0x50]
    r12 = 0x7fff001fef90;

    // 0x180207ca2: mov r8, qword ptr [rax]
    r8 = 0x0;

    // 0x180207ca5: mov rcx, qword ptr [r8 + 8]
    rcx = 0x0;

    // 0x180207cb3: imul rax, rbp
    rax = t178;

    // 0x180207cb7: xor rsi, r10
    rsi = t179;

    // 0x180207cba: xor rsi, rax
    rsi = t180;

    // 0x180207cbd: imul r11, rbp
    r11 = t181;

    // 0x180207cc1: xor r11, r13
    r11 = t182;

    // 0x180207cc4: imul r14, rbp
    r14 = t183;

    // 0x180207ccf: sub rax, r14
    rax = t184;

    // 0x180207cd7: mov rdx, r12
    rdx = v6446;

    // 0x180207cda: mov r13, r9
    r13 = v6323;

    // 0x180207cdd: mov r9, rsi
    r9 = v6470;

    // 0x180207ce0: call rax
    rsp = 0x7fff001fef38;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t206;
    *(uint8_t*)0x7fff001feebe = t207;
    *(uint8_t*)0x7fff001feebd = t208;
    *(uint8_t*)0x7fff001feebc = t209;
    *(uint8_t*)0x7fff001feebb = t210;
    *(uint8_t*)0x7fff001feeba = t211;
    *(uint8_t*)0x7fff001feeb9 = t212;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t213;
    *(uint8_t*)0x7fff001feec6 = t214;
    *(uint8_t*)0x7fff001feec5 = t215;
    *(uint8_t*)0x7fff001feec4 = t216;
    *(uint8_t*)0x7fff001feec3 = t217;
    *(uint8_t*)0x7fff001feec2 = t218;
    *(uint8_t*)0x7fff001feec1 = t219;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t220;
    *(uint8_t*)0x7fff001feee6 = t221;
    *(uint8_t*)0x7fff001feee5 = t222;
    *(uint8_t*)0x7fff001feee4 = t223;
    *(uint8_t*)0x7fff001feee3 = t224;
    *(uint8_t*)0x7fff001feee2 = t225;
    *(uint8_t*)0x7fff001feee1 = t226;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t227;
    *(uint8_t*)0x7fff001feefe = t228;
    *(uint8_t*)0x7fff001feefd = t229;
    *(uint8_t*)0x7fff001feefc = t230;
    *(uint8_t*)0x7fff001feefb = t231;
    *(uint8_t*)0x7fff001feefa = t232;
    *(uint8_t*)0x7fff001feef9 = t233;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t234;
    *(uint8_t*)0x7fff001fef0e = t235;
    *(uint8_t*)0x7fff001fef0d = t236;
    *(uint8_t*)0x7fff001fef0c = t237;
    *(uint8_t*)0x7fff001fef0b = t238;
    *(uint8_t*)0x7fff001fef0a = t239;
    *(uint8_t*)0x7fff001fef09 = t240;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t241;
    *(uint8_t*)0x7fff001fef36 = t242;
    *(uint8_t*)0x7fff001fef35 = t243;
    *(uint8_t*)0x7fff001fef34 = t244;
    *(uint8_t*)0x7fff001fef33 = t245;
    *(uint8_t*)0x7fff001fef32 = t246;
    *(uint8_t*)0x7fff001fef31 = t247;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t255;
    *(uint8_t*)0x7fff001fef7e = t256;
    *(uint8_t*)0x7fff001fef7d = t257;
    *(uint8_t*)0x7fff001fef7c = t258;
    *(uint8_t*)0x7fff001fef7b = t259;
    *(uint8_t*)0x7fff001fef7a = t260;
    *(uint8_t*)0x7fff001fef79 = t261;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t262;
    *(uint8_t*)0x7fff001fefbe = t263;
    *(uint8_t*)0x7fff001fefbd = t264;
    *(uint8_t*)0x7fff001fefbc = t265;
    *(uint8_t*)0x7fff001fefbb = t266;
    *(uint8_t*)0x7fff001fefba = t267;
    *(uint8_t*)0x7fff001fefb9 = t268;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f3b75: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e8ede: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e8eef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805bb1ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805bb1e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x1805bb1e4: adc eax, 0
    *(bytes<0>*)<sym> = t270;

    // 0x1805bb1fa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbd870d1772185c71;

    // 0x1805bb200: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x1805bb210: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbd870d1772185c72;

    // 0x1805bb227: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2903;

    // 0x1805bb23e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x847830a33203db9b;

    // 0x1805bb241: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1805bb251: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x847830a33203db9c;

    // 0x1805bb25a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x1805bb25e: lea eax, [rsi + 0x28]
    *(bytes<0>*)<sym> = t271;

    // 0x1805bb261: and eax, 0xffffff
    *(bytes<0>*)<sym> = t272;

    // 0x1805bb272: cmp eax, 0x28
    *(bytes<0>*)<sym> = t273;

    // 0x1805bb278: add ecx, edx
    *(bytes<0>*)<sym> = t274;

    // 0x1805bb28e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t275;

    // 0x1805bb298: and r8d, edx
    *(bytes<0>*)<sym> = t276;

    // 0x1805bb29b: add r8d, esi
    *(bytes<0>*)<sym> = t277;

    // 0x1805bb2b5: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t278;
    *(uint8_t*)0x7fff001fee0e = t279;
    *(uint8_t*)0x7fff001fee0d = t280;
    *(uint8_t*)0x7fff001fee0c = t281;
    *(uint8_t*)0x7fff001fee0b = t282;
    *(uint8_t*)0x7fff001fee0a = t283;
    *(uint8_t*)0x7fff001fee09 = t284;
    *(uint64_t*)0x7fff001fee08 = v2940;

    // 0x1805bb2c3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3139;

    // 0x1805bb2d3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x806261626f4fb5fb;

    // 0x1805bb2d9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3173;

    // 0x1805bb2ec: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x806261626f4fb5fc;

    // 0x1805bb2f5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3203;

    // 0x1805bb390: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t285;
    *(uint8_t*)0x7fff001fedfe = t286;
    *(uint8_t*)0x7fff001fedfd = t287;
    *(uint8_t*)0x7fff001fedfc = t288;
    *(uint8_t*)0x7fff001fedfb = t289;
    *(uint8_t*)0x7fff001fedfa = t290;
    *(uint8_t*)0x7fff001fedf9 = t291;
    *(uint64_t*)0x7fff001fedf8 = v3265;

    // 0x1805bb3a1: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1805bb3b7: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3443;

    // 0x1805bb3fe: cmp r10, rcx
    *(bytes<0>*)<sym> = t292;

    // 0x1805bb434: and esi, edx
    *(bytes<0>*)<sym> = t293;

    // 0x1805bb436: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t294;
    *(uint8_t*)0x7fff001fedde = t295;
    *(uint8_t*)0x7fff001feddd = t296;
    *(uint8_t*)0x7fff001feddc = t297;
    *(uint8_t*)0x7fff001feddb = t298;
    *(uint8_t*)0x7fff001fedda = t299;
    *(uint8_t*)0x7fff001fedd9 = t300;
    *(uint64_t*)0x7fff001fedd8 = v3596;

    // 0x1805bb4fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c69a83743f57db5;

    // 0x1805bb52e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3894;

    // 0x1805bb575: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t301;
    *(uint8_t*)0x7fff001fedb6 = t302;
    *(uint8_t*)0x7fff001fedb5 = t303;
    *(uint8_t*)0x7fff001fedb4 = t304;
    *(uint8_t*)0x7fff001fedb3 = t305;
    *(uint8_t*)0x7fff001fedb2 = t306;
    *(uint8_t*)0x7fff001fedb1 = t307;
    *(uint64_t*)0x7fff001fedb0 = v3001;

    // 0x1805bb614: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4175;

    // 0x1805bb690: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4195;

    // 0x1805bb70b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1320243b5af0d110;

    // 0x1805bb71b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4490;

    // 0x1805bb725: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4508;

    // 0x1805bb72f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4521;

    // 0x1805bb73a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4539;

    // 0x1805bb744: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4554;

    // 0x1805bb756: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4581;

    // 0x1805bb76b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4617;

    // 0x1805bb796: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t308;
    *(uint8_t*)0x7fff001fed66 = t309;
    *(uint8_t*)0x7fff001fed65 = t310;
    *(uint8_t*)0x7fff001fed64 = t311;
    *(uint8_t*)0x7fff001fed63 = t312;
    *(uint8_t*)0x7fff001fed62 = t313;
    *(uint8_t*)0x7fff001fed61 = t314;
    *(uint64_t*)0x7fff001fed60 = v4653;

    // 0x1805bb7c1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t315;
    *(uint8_t*)0x7fff001fedf6 = t316;
    *(uint8_t*)0x7fff001fedf5 = t317;
    *(uint8_t*)0x7fff001fedf4 = t318;
    *(uint8_t*)0x7fff001fedf3 = t319;
    *(uint8_t*)0x7fff001fedf2 = t320;
    *(uint8_t*)0x7fff001fedf1 = t321;
    *(uint64_t*)0x7fff001fedf0 = v4690;

    // 0x1805bb7c8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x11;
    *(uint8_t*)0x7fff001fee0d = 0xd1;
    *(uint8_t*)0x7fff001fee0c = 0xd1;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0xa;
    *(uint8_t*)0x7fff001fee09 = 0x83;
    *(uint64_t*)0x7fff001fee08 = v4709;

    // 0x1805bb7d0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t322;
    *(uint8_t*)0x7fff001fed8e = t323;
    *(uint8_t*)0x7fff001fed8d = t324;
    *(uint8_t*)0x7fff001fed8c = t325;
    *(uint8_t*)0x7fff001fed8b = t326;
    *(uint8_t*)0x7fff001fed8a = t327;
    *(uint8_t*)0x7fff001fed89 = t328;
    *(uint64_t*)0x7fff001fed88 = v4722;

    // 0x1805bb7db: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t329;
    *(uint8_t*)0x7fff001fed86 = t330;
    *(uint8_t*)0x7fff001fed85 = t331;
    *(uint8_t*)0x7fff001fed84 = t332;
    *(uint8_t*)0x7fff001fed83 = t333;
    *(uint8_t*)0x7fff001fed82 = t334;
    *(uint8_t*)0x7fff001fed81 = t335;
    *(uint64_t*)0x7fff001fed80 = v4735;

    // 0x1805bb7e9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t336;
    *(uint8_t*)0x7fff001fed76 = t337;
    *(uint8_t*)0x7fff001fed75 = t338;
    *(uint8_t*)0x7fff001fed74 = t339;
    *(uint8_t*)0x7fff001fed73 = t340;
    *(uint8_t*)0x7fff001fed72 = t341;
    *(uint8_t*)0x7fff001fed71 = t342;
    *(uint64_t*)0x7fff001fed70 = v4748;

    // 0x1805bb7f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t343;
    *(uint8_t*)0x7fff001fed7e = t344;
    *(uint8_t*)0x7fff001fed7d = t345;
    *(uint8_t*)0x7fff001fed7c = t346;
    *(uint8_t*)0x7fff001fed7b = t347;
    *(uint8_t*)0x7fff001fed7a = t348;
    *(uint8_t*)0x7fff001fed79 = t349;
    *(uint64_t*)0x7fff001fed78 = v4761;

    // 0x1805bb80c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t350;
    *(uint8_t*)0x7fff001fed96 = t351;
    *(uint8_t*)0x7fff001fed95 = t352;
    *(uint8_t*)0x7fff001fed94 = t353;
    *(uint8_t*)0x7fff001fed93 = t354;
    *(uint8_t*)0x7fff001fed92 = t355;
    *(uint8_t*)0x7fff001fed91 = t356;
    *(uint64_t*)0x7fff001fed90 = v4776;

    // 0x1805bb81b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4791;

    // 0x1805bb87b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4889;

    // 0x1805bb8dc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5003;

    // 0x1805bb9ed: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t357;
    *(uint8_t*)0x7fff001fedfe = t358;
    *(uint8_t*)0x7fff001fedfd = t359;
    *(uint8_t*)0x7fff001fedfc = t360;
    *(uint8_t*)0x7fff001fedfb = t361;
    *(uint8_t*)0x7fff001fedfa = t362;
    *(uint8_t*)0x7fff001fedf9 = t363;
    *(uint64_t*)0x7fff001fedf8 = v5330;

    // 0x1805bb9f1: lea ecx, [r12 + 0x30]
    *(bytes<0>*)<sym> = t364;

    // 0x1805bb9f6: and ecx, 0x3fffff
    *(bytes<0>*)<sym> = t365;

    // 0x1805bba05: cmp ecx, 0x30
    *(bytes<0>*)<sym> = t366;

    // 0x1805bba0c: add edx, edi
    *(bytes<0>*)<sym> = t367;

    // 0x1805bba22: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t368;

    // 0x1805bba2c: and r9d, edi
    *(bytes<0>*)<sym> = t369;

    // 0x1805bba2f: add r9d, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x1805bba71: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t357;
    *(uint8_t*)0x7fff001fee46 = t358;
    *(uint8_t*)0x7fff001fee45 = t359;
    *(uint8_t*)0x7fff001fee44 = t360;
    *(uint8_t*)0x7fff001fee43 = t361;
    *(uint8_t*)0x7fff001fee42 = t362;
    *(uint8_t*)0x7fff001fee41 = t363;
    *(uint64_t*)0x7fff001fee40 = v5330;

    // 0x1805bba74: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
    *(uint64_t*)0x7fff001fee48 = v5500;

    // 0x1805bbaa5: and r13d, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x1805bbafa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5655;

    // 0x1805bbb37: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t379;
    *(uint8_t*)0x7fff001fee7e = t380;
    *(uint8_t*)0x7fff001fee7d = t381;
    *(uint8_t*)0x7fff001fee7c = t382;
    *(uint8_t*)0x7fff001fee7b = t383;
    *(uint8_t*)0x7fff001fee7a = t384;
    *(uint8_t*)0x7fff001fee79 = t385;
    *(uint64_t*)0x7fff001fee78 = v5724;

    // 0x1805bbb56: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t386;
    *(uint8_t*)0x7fff001feebe = t387;
    *(uint8_t*)0x7fff001feebd = t388;
    *(uint8_t*)0x7fff001feebc = t389;
    *(uint8_t*)0x7fff001feebb = t390;
    *(uint8_t*)0x7fff001feeba = t391;
    *(uint8_t*)0x7fff001feeb9 = t392;
    *(uint64_t*)0x7fff001feeb8 = v5767;

    // 0x1805bbba9: mov qword ptr [r10 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t393;
    *(uint8_t*)0x7fff001feec6 = t394;
    *(uint8_t*)0x7fff001feec5 = t395;
    *(uint8_t*)0x7fff001feec4 = t396;
    *(uint8_t*)0x7fff001feec3 = t397;
    *(uint8_t*)0x7fff001feec2 = t398;
    *(uint8_t*)0x7fff001feec1 = t399;
    *(uint64_t*)0x7fff001feec0 = v5869;

    // 0x1805bbbb7: mov qword ptr [r10 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t400;
    *(uint8_t*)0x7fff001feee6 = t401;
    *(uint8_t*)0x7fff001feee5 = t402;
    *(uint8_t*)0x7fff001feee4 = t403;
    *(uint8_t*)0x7fff001feee3 = t404;
    *(uint8_t*)0x7fff001feee2 = t405;
    *(uint8_t*)0x7fff001feee1 = t406;
    *(uint64_t*)0x7fff001feee0 = v5888;

    // 0x1805bbbdd: mov qword ptr [r10 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v5931;

    // 0x1805bbc37: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6036;

    // 0x1803e42c3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1803e42c8;

    // 0x1803e42d0: call 0x180207b7a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1803e42d5;

    // 0x180207b7a: push r15
    *(uint8_t*)0x7fff001feff7 = t407;
    *(uint8_t*)0x7fff001feff6 = t408;
    *(uint8_t*)0x7fff001feff5 = t409;
    *(uint8_t*)0x7fff001feff4 = t410;
    *(uint8_t*)0x7fff001feff3 = t411;
    *(uint8_t*)0x7fff001feff2 = t412;
    *(uint8_t*)0x7fff001feff1 = t413;
    *(uint64_t*)0x7fff001feff0 = v6163;

    // 0x180207b7c: push r14
    *(uint8_t*)0x7fff001fefef = t414;
    *(uint8_t*)0x7fff001fefee = t415;
    *(uint8_t*)0x7fff001fefed = t416;
    *(uint8_t*)0x7fff001fefec = t417;
    *(uint8_t*)0x7fff001fefeb = t418;
    *(uint8_t*)0x7fff001fefea = t419;
    *(uint8_t*)0x7fff001fefe9 = t420;
    *(uint64_t*)0x7fff001fefe8 = v6167;

    // 0x180207b7e: push r13
    *(uint8_t*)0x7fff001fefe7 = t421;
    *(uint8_t*)0x7fff001fefe6 = t422;
    *(uint8_t*)0x7fff001fefe5 = t423;
    *(uint8_t*)0x7fff001fefe4 = t424;
    *(uint8_t*)0x7fff001fefe3 = t425;
    *(uint8_t*)0x7fff001fefe2 = t426;
    *(uint8_t*)0x7fff001fefe1 = t427;
    *(uint64_t*)0x7fff001fefe0 = v6187;

    // 0x180207b80: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6177;

    // 0x180207b82: push rsi
    *(uint8_t*)0x7fff001fefd7 = t428;
    *(uint8_t*)0x7fff001fefd6 = t429;
    *(uint8_t*)0x7fff001fefd5 = t430;
    *(uint8_t*)0x7fff001fefd4 = t431;
    *(uint8_t*)0x7fff001fefd3 = t432;
    *(uint8_t*)0x7fff001fefd2 = t433;
    *(uint8_t*)0x7fff001fefd1 = t434;
    *(uint64_t*)0x7fff001fefd0 = v6183;

    // 0x180207b83: push rdi
    *(uint8_t*)0x7fff001fefcf = t435;
    *(uint8_t*)0x7fff001fefce = t436;
    *(uint8_t*)0x7fff001fefcd = t437;
    *(uint8_t*)0x7fff001fefcc = t438;
    *(uint8_t*)0x7fff001fefcb = t439;
    *(uint8_t*)0x7fff001fefca = t440;
    *(uint8_t*)0x7fff001fefc9 = t441;
    *(uint64_t*)0x7fff001fefc8 = v6141;

    // 0x180207b84: push rbp
    *(uint8_t*)0x7fff001fefc7 = t442;
    *(uint8_t*)0x7fff001fefc6 = t443;
    *(uint8_t*)0x7fff001fefc5 = t444;
    *(uint8_t*)0x7fff001fefc4 = t445;
    *(uint8_t*)0x7fff001fefc3 = t446;
    *(uint8_t*)0x7fff001fefc2 = t447;
    *(uint8_t*)0x7fff001fefc1 = t448;
    *(uint64_t*)0x7fff001fefc0 = v6197;

    // 0x180207b85: push rbx
    *(uint8_t*)0x7fff001fefbf = t449;
    *(uint8_t*)0x7fff001fefbe = t450;
    *(uint8_t*)0x7fff001fefbd = t451;
    *(uint8_t*)0x7fff001fefbc = t452;
    *(uint8_t*)0x7fff001fefbb = t453;
    *(uint8_t*)0x7fff001fefba = t454;
    *(uint8_t*)0x7fff001fefb9 = t455;
    *(uint64_t*)0x7fff001fefb8 = v6175;

    // 0x180207c05: mov qword ptr [rsp + 0x70], r15
    *(uint8_t*)0x7fff001fefb7 = t456;
    *(uint8_t*)0x7fff001fefb6 = t457;
    *(uint8_t*)0x7fff001fefb5 = t458;
    *(uint8_t*)0x7fff001fefb4 = t459;
    *(uint8_t*)0x7fff001fefb3 = t460;
    *(uint8_t*)0x7fff001fefb2 = t461;
    *(uint8_t*)0x7fff001fefb1 = t462;
    *(uint64_t*)0x7fff001fefb0 = v6327;

    // 0x180207c8c: imul ecx, ebp, 0xffffdf6b
    *(bytes<0>*)<sym> = t463;

    // 0x180207c92: xor ecx, 0x4d4b
    *(bytes<0>*)<sym> = t464;

    // 0x180207c9d: mov word ptr [r12], cx
    *(uint8_t*)0x7fff001fef91 = t465;
    *(uint16_t*)0x7fff001fef90 = t466;

    // 0x180207cd2: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fef67 = t467;
    *(uint8_t*)0x7fff001fef66 = t468;
    *(uint8_t*)0x7fff001fef65 = t469;
    *(uint8_t*)0x7fff001fef64 = t470;
    *(uint8_t*)0x7fff001fef63 = t471;
    *(uint8_t*)0x7fff001fef62 = t472;
    *(uint8_t*)0x7fff001fef61 = t473;
    *(uint64_t*)0x7fff001fef60 = v6481;

    // 0x180207ce0: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x20;
    *(uint8_t*)0x7fff001fef39 = 0x7c;
    *(uint64_t*)0x7fff001fef38 = 0x180207ce2;

    // 0xf4a278b240558e1c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t474;
    *(uint8_t*)0xf4a278b240558e1c = t474;

    // 0xf4a278b240558e1e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t475;
    *(uint8_t*)0xf4a278b240558e1c = t475;

    // 0xf4a278b240558e20: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t476;
    *(uint8_t*)0xf4a278b240558e1c = t476;

    // 0xf4a278b240558e22: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t477;
    *(uint8_t*)0xf4a278b240558e1c = t477;

    // 0xf4a278b240558e24: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t478;
    *(uint8_t*)0xf4a278b240558e1c = t478;

    // 0xf4a278b240558e26: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t479;
    *(uint8_t*)0xf4a278b240558e1c = t479;

    // 0xf4a278b240558e28: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t480;
    *(uint8_t*)0xf4a278b240558e1c = t480;

    // 0xf4a278b240558e2a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t481;
    *(uint8_t*)0xf4a278b240558e1c = t481;

    // 0xf4a278b240558e2c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t482;
    *(uint8_t*)0xf4a278b240558e1c = t482;

    // 0xf4a278b240558e2e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t483;
    *(uint8_t*)0xf4a278b240558e1c = t483;

    // 0xf4a278b240558e30: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t484;
    *(uint8_t*)0xf4a278b240558e1c = t484;

    // 0xf4a278b240558e32: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t485;
    *(uint8_t*)0xf4a278b240558e1c = t485;

    // 0xf4a278b240558e34: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t486;
    *(uint8_t*)0xf4a278b240558e1c = t486;

    // 0xf4a278b240558e36: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t487;
    *(uint8_t*)0xf4a278b240558e1c = t487;

    // 0xf4a278b240558e38: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t488;
    *(uint8_t*)0xf4a278b240558e1c = t488;

    // 0xf4a278b240558e3a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t489;
    *(uint8_t*)0xf4a278b240558e1c = t489;

    // 0xf4a278b240558e3c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t490;
    *(uint8_t*)0xf4a278b240558e1c = t490;

    // 0xf4a278b240558e3e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t491;
    *(uint8_t*)0xf4a278b240558e1c = t491;

    // 0xf4a278b240558e40: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t492;
    *(uint8_t*)0xf4a278b240558e1c = t492;

    // 0xf4a278b240558e42: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t493;
    *(uint8_t*)0xf4a278b240558e1c = t493;

    // 0xf4a278b240558e44: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t494;
    *(uint8_t*)0xf4a278b240558e1c = t494;

    // 0xf4a278b240558e46: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t495;
    *(uint8_t*)0xf4a278b240558e1c = t495;

    // 0xf4a278b240558e48: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t496;
    *(uint8_t*)0xf4a278b240558e1c = t496;

    // 0xf4a278b240558e4a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t497;
    *(uint8_t*)0xf4a278b240558e1c = t497;

    // 0xf4a278b240558e4c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t498;
    *(uint8_t*)0xf4a278b240558e1c = t498;

    // 0xf4a278b240558e4e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t499;
    *(uint8_t*)0xf4a278b240558e1c = t499;

    // 0xf4a278b240558e50: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t500;
    *(uint8_t*)0xf4a278b240558e1c = t500;

    // 0xf4a278b240558e52: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t501;
    *(uint8_t*)0xf4a278b240558e1c = t501;

    // 0xf4a278b240558e54: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t502;
    *(uint8_t*)0xf4a278b240558e1c = t502;

    // 0xf4a278b240558e56: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t503;
    *(uint8_t*)0xf4a278b240558e1c = t503;

    // 0xf4a278b240558e58: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t504;
    *(uint8_t*)0xf4a278b240558e1c = t504;

    // 0xf4a278b240558e5a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t505;
    *(uint8_t*)0xf4a278b240558e1c = t505;

    // 0xf4a278b240558e5c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t506;
    *(uint8_t*)0xf4a278b240558e1c = t506;

    // 0xf4a278b240558e5e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t507;
    *(uint8_t*)0xf4a278b240558e1c = t507;

    // 0xf4a278b240558e60: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t508;
    *(uint8_t*)0xf4a278b240558e1c = t508;

    // 0xf4a278b240558e62: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t509;
    *(uint8_t*)0xf4a278b240558e1c = t509;

    // 0xf4a278b240558e64: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t510;
    *(uint8_t*)0xf4a278b240558e1c = t510;

    // 0xf4a278b240558e66: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t511;
    *(uint8_t*)0xf4a278b240558e1c = t511;

    // 0xf4a278b240558e68: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t512;
    *(uint8_t*)0xf4a278b240558e1c = t512;

    // 0xf4a278b240558e6a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t513;
    *(uint8_t*)0xf4a278b240558e1c = t513;

    // 0xf4a278b240558e6c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t514;
    *(uint8_t*)0xf4a278b240558e1c = t514;

    // 0xf4a278b240558e6e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t515;
    *(uint8_t*)0xf4a278b240558e1c = t515;

    // 0xf4a278b240558e70: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t516;
    *(uint8_t*)0xf4a278b240558e1c = t516;
```
