# Devirtualized pseudocode — chain bdll_180390b16

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180390b16` |
| seed | `0x16e63143f42acb8f` |
| insns_emulated | `2880` |
| expected_insns | `686` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4a278b240559e4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 709 |
| raw mem_writes | 5221 |
| stmts after lifting | 1868 |
| constant-only writes before fold | 916 |
| constant-only writes after fold  | 916 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 436 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.72 |

## Final register state (meta.final_regs)

```
   rax = 0xf4a278b240558e1c
   rcx = 0x0
   rdx = 0x7fff001fef90
   r12 = 0x7fff001fef90
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xf4a278b240559e50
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
    t9 = (v2915 + v2849)
   t10 = zext<?>(v2988)
   t11 = zext<?>(v2991)
   t12 = (v2999 >> 0x18)
   t13 = concat(0x0, ((v3019 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3027)
   t15 = (v3036 << 0x18)
   t16 = (v2992 | v3038)
   t17 = (v3052 >> 0x30)
   t18 = concat(0x0, ((v3073 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3077)
   t20 = zext<?>(v3085)
   t21 = (v3086 << 0x30)
   t22 = (v3101 & v3045)
   t23 = (v3103 - v2940)
   t24 = (v3110 + v3094)
   t25 = (v3220 ^ v3218)
   t26 = (v3222 * v3218)
   t27 = (v3233 >> 0x3c)
   t28 = (v3242 >> 0x20)
   t29 = (v3244 >> (zext<64>(extract<7:0>(v3235)) & 0x3f))
   t30 = (v3251 ^ v3229)
   t31 = (v3258 * v3218)
   t32 = (v3271 ^ v3269)
   t33 = (v3273 * v3269)
   t34 = (v3284 >> 0x3c)
   t35 = (v3293 >> 0x20)
   t36 = (v3295 >> (zext<64>(extract<7:0>(v3286)) & 0x3f))
   t37 = (v3302 ^ v3280)
   t38 = (v3309 * v3269)
   t39 = (v3316 ^ v3265)
   t40 = (v3327 ^ v3320)
   t41 = (v3338 ^ v3336)
   t42 = (v3340 * v3336)
   t43 = (v3351 >> 0x3c)
   t44 = (v3360 >> 0x20)
   t45 = (v3362 >> (zext<64>(extract<7:0>(v3353)) & 0x3f))
   t46 = (v3369 ^ v3347)
   t47 = (v3376 * v3336)
   t48 = (v3383 ^ v3265)
   t49 = (v3405 ^ v3387)
   t50 = (v3425 - v3118)
   t51 = (v3427 - v3143)
   t52 = (v3407 | v3329)
   t53 = concat(0x0, ((v3470 == 1) ? 0x1 : 0x0))
   t54 = (v3476 ^ v3474)
   t55 = (v3478 * v3474)
   t56 = (v3489 >> 0x3c)
   t57 = (v3498 >> 0x20)
   t58 = (v3500 >> (zext<64>(extract<7:0>(v3491)) & 0x3f))
   t59 = (v3507 ^ v3485)
   t60 = (v3514 * v3474)
   t61 = (v3521 ^ v3265)
   t62 = concat(0x0, ((v3547 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v3595)
   t64 = (v3854 ^ v3852)
   t65 = (v3856 * v3852)
   t66 = (v3867 >> 0x3c)
   t67 = (v3876 >> 0x20)
   t68 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t69 = (v3885 ^ v3863)
   t70 = (v3912 * v3852)
   t71 = (v3925 ^ v3923)
   t72 = (v3927 * v3923)
   t73 = (v3938 >> 0x3c)
   t74 = (v3947 >> 0x20)
   t75 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t76 = (v3956 ^ v3934)
   t77 = (v3963 * v3923)
   t78 = (v3919 ^ v3970)
   t79 = (v3983 ^ v3981)
   t80 = (v3996 * v3981)
   t81 = (v4007 >> 0x3c)
   t82 = (v4016 >> 0x20)
   t83 = (v4018 >> (zext<64>(extract<7:0>(v4009)) & 0x3f))
   t84 = (v4032 ^ v3974)
   t85 = (v4025 ^ v4003)
   t86 = (v4041 * v3981)
   t87 = (v4048 ^ v3970)
   t88 = (v4059 ^ v4052)
   t89 = (v4061 | v4034)
   t90 = (v4077 ^ v4075)
   t91 = (v4079 * v4075)
   t92 = (v4090 >> 0x3c)
   t93 = (v4099 >> 0x20)
   t94 = (v4101 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t95 = (v4108 ^ v4086)
   t96 = (v4115 * v4075)
   t97 = (v4122 ^ v3970)
   t98 = (v4133 ^ v4126)
   t99 = (v4135 | v4068)
  t100 = concat(0x0, ((v4169 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4175)
  t102 = (v4595 | v4176)
  t103 = (v4636 * v4618)
  t104 = (v4642 + v4638)
  t105 = (v4644 * v2055)
  t106 = (v4669 + v4671)
  t107 = (v4685 * v4681)
  t108 = (v4687 + v2234)
  t109 = (v4848 ^ v4844)
  t110 = (v4850 * v4844)
  t111 = (v4861 >> 0x3c)
  t112 = (v4870 >> 0x20)
  t113 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
  t114 = (v4879 ^ v4857)
  t115 = (v4903 * v4844)
  t116 = (v4910 ^ v3265)
  t117 = (v4921 + v4914)
  t118 = (v4923 * v4683)
  t119 = (v5017 - v5000)
  t120 = (v5027 + v5000)
  t121 = (v5039 - v5031)
  t122 = (v5049 + v5041)
  t123 = (v5073 ^ v5071)
  t124 = (v5075 * v5071)
  t125 = (v5086 >> 0x3c)
  t126 = (v5095 >> 0x20)
  t127 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t128 = (v5104 ^ v5082)
  t129 = (v5111 * v5071)
  t130 = (v5118 ^ v3970)
  t131 = (v5129 - v5063)
  t132 = (v5122 - v5063)
  t133 = (v5143 - v5139)
  t134 = (v5199 + v5151)
  t135 = (v5201 * v4176)
  t136 = (v5139 + v5227)
  t137 = (v5231 + v5063)
  t138 = (v5241 - v5063)
  t139 = (v5243 - v5139)
  t140 = (v5251 - v5227)
  t141 = (v5267 - v5233)
  t142 = (v5289 + v5281)
  t143 = (v5233 + v4710)
  t144 = (v5315 + v5307)
  t145 = zext<?>(v5350)
  t146 = zext<?>(v5353)
  t147 = (v5361 >> 0x16)
  t148 = concat(0x0, ((v5379 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5387)
  t150 = (v5396 << 0x16)
  t151 = (v5354 | v5398)
  t152 = (v5412 >> 0x2c)
  t153 = concat(0x0, ((v5433 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5437)
  t155 = zext<?>(v5445)
  t156 = (v5454 & v5405)
  t157 = (v5446 << 0x2c)
  t158 = (v5456 | v5463)
  t159 = (v5477 * v5470)
  t160 = (v5483 * v5470)
  t161 = (v5485 + v4846)
  t162 = (v5489 * v4618)
  t163 = (v5497 + v5479)
  t164 = (v5542 * v5544)
  t165 = zext<?>(v5552)
  t166 = zext<?>(v5571)
  t167 = (v5579 + v5546)
  t168 = (v5546 - v5589)
  t169 = (v5601 + v5593)
  t170 = (v5623 + v5615)
  t171 = (v5615 - v5633)
  t172 = (v5645 + v5637)
  t173 = (v5647 * v5655)
  t174 = (v5637 - v5657)
  t175 = (v5680 + v5672)
  t176 = (v5690 - v5692)
  t177 = (v5708 | v5572)
  t178 = (v5694 * v5715)
  t179 = (v5722 + v5692)
  t180 = (v5749 * v5715)
  t181 = (v5572 | v5655)
  t182 = (v5793 - v5795)
  t183 = (v5784 * v5797)
  t184 = (v5805 + v5795)
  t185 = (v5791 * v5817)
  t186 = -(v5809)
  t187 = (v5825 - v5809)
  t188 = (v5589 + v4691)
  t189 = (v6065 + v5633)
  t190 = (v6073 + v5657)
  t191 = (v6097 + v6089)
  t192 = (v6099 + v5331)
  t193 = (v6345 * v6343)
  t194 = (v6351 >> 0x20)
  t195 = (v6360 >> 0x3c)
  t196 = (v6353 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t197 = (v6371 ^ v6347)
  t198 = (v6378 * v6343)
  t199 = (v6385 ^ v6327)
  t200 = (v6335 * v6389)
  t201 = (v6422 ^ v6339)
  t202 = zext<?>(v6435)
  t203 = zext<?>(v6440)
  t204 = (v6459 * v6389)
  t205 = (v6327 ^ v6333)
  t206 = (v6465 ^ v6461)
  t207 = (v6331 * v6389)
  t208 = (v6479 ^ v6341)
  t209 = (v6337 * v6389)
  t210 = (v6494 - v6490)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2048)
  t233 = extract<55:48>(v2048)
  t234 = extract<47:40>(v2048)
  t235 = extract<39:32>(v2048)
  t236 = extract<31:24>(v2048)
  t237 = extract<23:16>(v2048)
  t238 = extract<15:8>(v2048)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2054)
  t254 = extract<55:48>(v2054)
  t255 = extract<47:40>(v2054)
  t256 = extract<39:32>(v2054)
  t257 = extract<31:24>(v2054)
  t258 = extract<23:16>(v2054)
  t259 = extract<15:8>(v2054)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2247)
  t268 = extract<55:48>(v2247)
  t269 = extract<47:40>(v2247)
  t270 = extract<39:32>(v2247)
  t271 = extract<31:24>(v2247)
  t272 = extract<23:16>(v2247)
  t273 = extract<15:8>(v2247)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2053)
  t282 = extract<55:48>(v2053)
  t283 = extract<47:40>(v2053)
  t284 = extract<39:32>(v2053)
  t285 = extract<31:24>(v2053)
  t286 = extract<23:16>(v2053)
  t287 = extract<15:8>(v2053)
  t288 = extract<63:56>(v2057)
  t289 = extract<55:48>(v2057)
  t290 = extract<47:40>(v2057)
  t291 = extract<39:32>(v2057)
  t292 = extract<31:24>(v2057)
  t293 = extract<23:16>(v2057)
  t294 = extract<15:8>(v2057)
  t295 = (v2809 - v2800)
  t296 = (extract<31:0>(v2818) + zext<?>(v2827))
  t297 = extract<31:0>((0x28 + v2792))
  t298 = (v2988 & 0xffffff)
  t299 = (v2991 - 0x28)
  t300 = (extract<31:0>(v3003) + extract<31:0>(v3025))
  t301 = (v3027 & 0xffffff)
  t302 = (extract<31:0>(v3075) & extract<31:0>(v3025))
  t303 = (v3077 + extract<31:0>(v3054))
  t304 = extract<63:56>(v2940)
  t305 = extract<55:48>(v2940)
  t306 = extract<47:40>(v2940)
  t307 = extract<39:32>(v2940)
  t308 = extract<31:24>(v2940)
  t309 = extract<23:16>(v2940)
  t310 = extract<15:8>(v2940)
  t311 = extract<63:56>(v3139)
  t312 = extract<55:48>(v3139)
  t313 = extract<47:40>(v3139)
  t314 = extract<39:32>(v3139)
  t315 = extract<31:24>(v3139)
  t316 = extract<23:16>(v3139)
  t317 = extract<15:8>(v3139)
  t318 = extract<63:56>(v3265)
  t319 = extract<55:48>(v3265)
  t320 = extract<47:40>(v3265)
  t321 = extract<39:32>(v3265)
  t322 = extract<31:24>(v3265)
  t323 = extract<23:16>(v3265)
  t324 = extract<15:8>(v3265)
  t325 = (v3525 - v3532)
  t326 = (extract<31:0>(v3551) & extract<31:0>(v3472))
  t327 = extract<63:56>(v3596)
  t328 = extract<55:48>(v3596)
  t329 = extract<47:40>(v3596)
  t330 = extract<39:32>(v3596)
  t331 = extract<31:24>(v3595)
  t332 = extract<23:16>(v3595)
  t333 = extract<15:8>(v3595)
  t334 = extract<63:56>(v3001)
  t335 = extract<55:48>(v3001)
  t336 = extract<47:40>(v3001)
  t337 = extract<39:32>(v3001)
  t338 = extract<31:24>(v3001)
  t339 = extract<23:16>(v3001)
  t340 = extract<15:8>(v3001)
  t341 = (extract<31:0>(v4173) & 0x1)
  t342 = extract<63:56>(v4176)
  t343 = extract<55:48>(v4176)
  t344 = extract<47:40>(v4176)
  t345 = extract<39:32>(v4176)
  t346 = extract<31:24>(v4175)
  t347 = extract<23:16>(v4175)
  t348 = extract<15:8>(v4175)
  t349 = extract<63:56>(v4618)
  t350 = extract<55:48>(v4618)
  t351 = extract<47:40>(v4618)
  t352 = extract<39:32>(v4618)
  t353 = extract<31:24>(v4618)
  t354 = extract<23:16>(v4618)
  t355 = extract<15:8>(v4618)
  t356 = extract<63:56>(v4654)
  t357 = extract<55:48>(v4654)
  t358 = extract<47:40>(v4654)
  t359 = extract<39:32>(v4654)
  t360 = extract<31:24>(v4654)
  t361 = extract<23:16>(v4654)
  t362 = extract<15:8>(v4654)
  t363 = extract<63:56>(v4691)
  t364 = extract<55:48>(v4691)
  t365 = extract<47:40>(v4691)
  t366 = extract<39:32>(v4691)
  t367 = extract<31:24>(v4691)
  t368 = extract<23:16>(v4691)
  t369 = extract<15:8>(v4691)
  t370 = extract<63:56>(v4723)
  t371 = extract<55:48>(v4723)
  t372 = extract<47:40>(v4723)
  t373 = extract<39:32>(v4723)
  t374 = extract<31:24>(v4723)
  t375 = extract<23:16>(v4723)
  t376 = extract<15:8>(v4723)
  t377 = extract<63:56>(v4736)
  t378 = extract<55:48>(v4736)
  t379 = extract<47:40>(v4736)
  t380 = extract<39:32>(v4736)
  t381 = extract<31:24>(v4736)
  t382 = extract<23:16>(v4736)
  t383 = extract<15:8>(v4736)
  t384 = extract<63:56>(v4749)
  t385 = extract<55:48>(v4749)
  t386 = extract<47:40>(v4749)
  t387 = extract<39:32>(v4749)
  t388 = extract<31:24>(v4749)
  t389 = extract<23:16>(v4749)
  t390 = extract<15:8>(v4749)
  t391 = extract<63:56>(v4762)
  t392 = extract<55:48>(v4762)
  t393 = extract<47:40>(v4762)
  t394 = extract<39:32>(v4762)
  t395 = extract<31:24>(v4762)
  t396 = extract<23:16>(v4762)
  t397 = extract<15:8>(v4762)
  t398 = extract<63:56>(v4777)
  t399 = extract<55:48>(v4777)
  t400 = extract<47:40>(v4777)
  t401 = extract<39:32>(v4777)
  t402 = extract<31:24>(v4777)
  t403 = extract<23:16>(v4777)
  t404 = extract<15:8>(v4777)
  t405 = extract<63:56>(v5331)
  t406 = extract<55:48>(v5331)
  t407 = extract<47:40>(v5331)
  t408 = extract<39:32>(v5331)
  t409 = extract<31:24>(v5331)
  t410 = extract<23:16>(v5331)
  t411 = extract<15:8>(v5331)
  t412 = extract<31:0>((0x30 + v4846))
  t413 = (v5350 & 0x3fffff)
  t414 = (v5353 - 0x30)
  t415 = (extract<31:0>(v5363) + extract<31:0>(v5385))
  t416 = (v5387 & 0x3fffff)
  t417 = (extract<31:0>(v5435) & extract<31:0>(v5385))
  t418 = (v5437 + extract<31:0>(v5414))
  t419 = extract<63:56>(v5501)
  t420 = extract<55:48>(v5501)
  t421 = extract<47:40>(v5501)
  t422 = extract<39:32>(v5501)
  t423 = extract<31:24>(v5501)
  t424 = extract<23:16>(v5501)
  t425 = extract<15:8>(v5501)
  t426 = (v3595 | 0x1)
  t427 = (0x2a & v5552)
  t428 = extract<63:56>(v5657)
  t429 = extract<55:48>(v5657)
  t430 = extract<47:40>(v5657)
  t431 = extract<39:32>(v5657)
  t432 = extract<31:24>(v5657)
  t433 = extract<23:16>(v5657)
  t434 = extract<15:8>(v5657)
  t435 = extract<63:56>(v5726)
  t436 = extract<55:48>(v5726)
  t437 = extract<47:40>(v5726)
  t438 = extract<39:32>(v5726)
  t439 = extract<31:24>(v5726)
  t440 = extract<23:16>(v5726)
  t441 = extract<15:8>(v5726)
  t442 = extract<63:56>(v5769)
  t443 = extract<55:48>(v5769)
  t444 = extract<47:40>(v5769)
  t445 = extract<39:32>(v5769)
  t446 = extract<31:24>(v5769)
  t447 = extract<23:16>(v5769)
  t448 = extract<15:8>(v5769)
  t449 = extract<63:56>(v5871)
  t450 = extract<55:48>(v5871)
  t451 = extract<47:40>(v5871)
  t452 = extract<39:32>(v5871)
  t453 = extract<31:24>(v5871)
  t454 = extract<23:16>(v5871)
  t455 = extract<15:8>(v5871)
  t456 = extract<63:56>(v5890)
  t457 = extract<55:48>(v5890)
  t458 = extract<47:40>(v5890)
  t459 = extract<39:32>(v5890)
  t460 = extract<31:24>(v5890)
  t461 = extract<23:16>(v5890)
  t462 = extract<15:8>(v5890)
  t463 = extract<63:56>(v6165)
  t464 = extract<55:48>(v6165)
  t465 = extract<47:40>(v6165)
  t466 = extract<39:32>(v6165)
  t467 = extract<31:24>(v6165)
  t468 = extract<23:16>(v6165)
  t469 = extract<15:8>(v6165)
  t470 = extract<63:56>(v6169)
  t471 = extract<55:48>(v6169)
  t472 = extract<47:40>(v6169)
  t473 = extract<39:32>(v6169)
  t474 = extract<31:24>(v6169)
  t475 = extract<23:16>(v6169)
  t476 = extract<15:8>(v6169)
  t477 = extract<63:56>(v6189)
  t478 = extract<55:48>(v6189)
  t479 = extract<47:40>(v6189)
  t480 = extract<39:32>(v6189)
  t481 = extract<31:24>(v6189)
  t482 = extract<23:16>(v6189)
  t483 = extract<15:8>(v6189)
  t484 = extract<63:56>(v6185)
  t485 = extract<55:48>(v6185)
  t486 = extract<47:40>(v6185)
  t487 = extract<39:32>(v6185)
  t488 = extract<31:24>(v6185)
  t489 = extract<23:16>(v6185)
  t490 = extract<15:8>(v6185)
  t491 = extract<63:56>(v6143)
  t492 = extract<55:48>(v6143)
  t493 = extract<47:40>(v6143)
  t494 = extract<39:32>(v6143)
  t495 = extract<31:24>(v6143)
  t496 = extract<23:16>(v6143)
  t497 = extract<15:8>(v6143)
  t498 = extract<63:56>(v6199)
  t499 = extract<55:48>(v6199)
  t500 = extract<47:40>(v6199)
  t501 = extract<39:32>(v6199)
  t502 = extract<31:24>(v6199)
  t503 = extract<23:16>(v6199)
  t504 = extract<15:8>(v6199)
  t505 = extract<63:56>(v6177)
  t506 = extract<55:48>(v6177)
  t507 = extract<47:40>(v6177)
  t508 = extract<39:32>(v6177)
  t509 = extract<31:24>(v6177)
  t510 = extract<23:16>(v6177)
  t511 = extract<15:8>(v6177)
  t512 = extract<63:56>(v6329)
  t513 = extract<55:48>(v6329)
  t514 = extract<47:40>(v6329)
  t515 = extract<39:32>(v6329)
  t516 = extract<31:24>(v6329)
  t517 = extract<23:16>(v6329)
  t518 = extract<15:8>(v6329)
  t519 = (extract<31:0>(v6389) * 0xffffdf6b)
  t520 = (v6435 ^ 0x4d4b)
  t521 = extract<15:8>(v6440)
  t522 = extract<15:0>(v6440)
  t523 = extract<63:56>(v6483)
  t524 = extract<55:48>(v6483)
  t525 = extract<47:40>(v6483)
  t526 = extract<39:32>(v6483)
  t527 = extract<31:24>(v6483)
  t528 = extract<23:16>(v6483)
  t529 = extract<15:8>(v6483)
  t530 = extract<7:0>(v6496)
  t531 = (0x2 * extract<7:0>(v6496))
  t532 = (0x3 * extract<7:0>(v6496))
  t533 = (0x4 * extract<7:0>(v6496))
  t534 = (0x5 * extract<7:0>(v6496))
  t535 = (0x6 * extract<7:0>(v6496))
  t536 = (0x7 * extract<7:0>(v6496))
  t537 = (0x8 * extract<7:0>(v6496))
  t538 = (0x9 * extract<7:0>(v6496))
  t539 = (0xa * extract<7:0>(v6496))
  t540 = (0xb * extract<7:0>(v6496))
  t541 = (0xc * extract<7:0>(v6496))
  t542 = (0xd * extract<7:0>(v6496))
  t543 = (0xe * extract<7:0>(v6496))
  t544 = (0xf * extract<7:0>(v6496))
  t545 = (0x10 * extract<7:0>(v6496))
  t546 = (0x11 * extract<7:0>(v6496))
  t547 = (0x12 * extract<7:0>(v6496))
  t548 = (0x13 * extract<7:0>(v6496))
  t549 = (0x14 * extract<7:0>(v6496))
  t550 = (0x15 * extract<7:0>(v6496))
  t551 = (0x16 * extract<7:0>(v6496))
  t552 = (0x17 * extract<7:0>(v6496))
  t553 = (0x18 * extract<7:0>(v6496))
  t554 = (0x19 * extract<7:0>(v6496))
  t555 = (0x1a * extract<7:0>(v6496))
  t556 = (0x1b * extract<7:0>(v6496))
  t557 = (0x1c * extract<7:0>(v6496))
  t558 = (0x1d * extract<7:0>(v6496))
  t559 = (0x1e * extract<7:0>(v6496))
  t560 = (0x1f * extract<7:0>(v6496))
  t561 = (0x20 * extract<7:0>(v6496))
  t562 = (0x21 * extract<7:0>(v6496))
  t563 = (0x22 * extract<7:0>(v6496))
  t564 = (0x23 * extract<7:0>(v6496))
  t565 = (0x24 * extract<7:0>(v6496))
  t566 = (0x25 * extract<7:0>(v6496))
  t567 = (0x26 * extract<7:0>(v6496))
  t568 = (0x27 * extract<7:0>(v6496))
  t569 = (0x28 * extract<7:0>(v6496))
  t570 = (0x29 * extract<7:0>(v6496))
  t571 = (0x2a * extract<7:0>(v6496))
  t572 = (0x2b * extract<7:0>(v6496))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812aab18: mov rax, qword ptr [r12]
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

    // 0x1805bb220: imul rcx, rdx
    rcx = v2907;

    // 0x1805bb224: mov r14, rdx
    r14 = v2903;

    // 0x1805bb22e: add rcx, rax
    rcx = t9;

    // 0x1805bb231: mov r10, rcx
    r10 = v2932;

    // 0x1805bb257: mov rbx, rcx
    rbx = v2973;

    // 0x1805bb25e: lea eax, [rsi + 0x28]
    rax = t10;

    // 0x1805bb261: and eax, 0xffffff
    rax = t11;

    // 0x1805bb266: mov rcx, rsi
    rcx = v2792;

    // 0x1805bb269: mov r9, rsi
    r9 = v2792;

    // 0x1805bb26c: shr rcx, 0x18
    rcx = t12;

    // 0x1805bb275: setb dl
    rdx = t13;

    // 0x1805bb278: add ecx, edx
    rcx = t14;

    // 0x1805bb27a: mov rsi, rcx
    rsi = v3028;

    // 0x1805bb27d: shl rsi, 0x18
    rsi = t15;

    // 0x1805bb281: or rax, rsi
    rax = t16;

    // 0x1805bb284: mov rsi, r9
    rsi = v3001;

    // 0x1805bb287: shr rsi, 0x30
    rsi = t17;

    // 0x1805bb294: sete r8b
    r8 = t18;

    // 0x1805bb298: and r8d, edx
    r8 = t19;

    // 0x1805bb29b: add r8d, esi
    r8 = t20;

    // 0x1805bb29e: shl r8, 0x30
    r8 = t21;

    // 0x1805bb2ac: and rcx, rax
    rcx = t22;

    // 0x1805bb2af: sub rcx, r10
    rcx = t23;

    // 0x1805bb2b2: mov r11, r10
    r11 = v2940;

    // 0x1805bb2b9: add rcx, r8
    rcx = t24;

    // 0x1805bb2bc: imul rcx, rbx
    rcx = v3131;

    // 0x1805bb2c0: mov rbx, rcx
    rbx = v3139;

    // 0x1805bb2f2: mov r15, rcx
    r15 = v3203;

    // 0x1805bb303: mov rsi, r9
    rsi = v3001;

    // 0x1805bb306: xor rsi, rdx
    rsi = t25;

    // 0x1805bb309: imul rsi, rdx
    rsi = t26;

    // 0x1805bb30d: mov rcx, rsi
    rcx = v3229;

    // 0x1805bb310: shr rcx, 0x3c
    rcx = t27;

    // 0x1805bb314: mov rax, rsi
    rax = v3229;

    // 0x1805bb317: shr rax, 0x20
    rax = t28;

    // 0x1805bb31b: shr rax, cl
    rax = t29;

    // 0x1805bb31e: xor rax, rsi
    rax = t30;

    // 0x1805bb321: imul rax, rdx
    rax = t31;

    // 0x1805bb32f: mov rsi, r9
    rsi = v3001;

    // 0x1805bb332: xor rsi, rdx
    rsi = t32;

    // 0x1805bb335: imul rsi, rdx
    rsi = t33;

    // 0x1805bb339: mov rcx, rsi
    rcx = v3280;

    // 0x1805bb33c: shr rcx, 0x3c
    rcx = t34;

    // 0x1805bb340: mov r8, rsi
    r8 = v3280;

    // 0x1805bb343: shr r8, 0x20
    r8 = t35;

    // 0x1805bb347: shr r8, cl
    r8 = t36;

    // 0x1805bb34a: xor r8, rsi
    r8 = t37;

    // 0x1805bb34d: imul r8, rdx
    r8 = t38;

    // 0x1805bb351: xor r8, rax
    r8 = t39;

    // 0x1805bb35e: xor rsi, r8
    rsi = t40;

    // 0x1805bb36b: mov r8, r9
    r8 = v3001;

    // 0x1805bb36e: xor r8, rdx
    r8 = t41;

    // 0x1805bb371: imul r8, rdx
    r8 = t42;

    // 0x1805bb375: mov rcx, r8
    rcx = v3347;

    // 0x1805bb378: shr rcx, 0x3c
    rcx = t43;

    // 0x1805bb37c: mov r10, r8
    r10 = v3347;

    // 0x1805bb37f: shr r10, 0x20
    r10 = t44;

    // 0x1805bb383: shr r10, cl
    r10 = t45;

    // 0x1805bb386: xor r10, r8
    r10 = t46;

    // 0x1805bb389: imul r10, rdx
    r10 = t47;

    // 0x1805bb38d: xor r10, rax
    r10 = t48;

    // 0x1805bb39e: xor rcx, r10
    rcx = t49;

    // 0x1805bb3a5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1805bb3ad: sub rdx, r11
    rdx = t50;

    // 0x1805bb3b0: sub rdx, rbx
    rdx = t51;

    // 0x1805bb3bd: or rcx, rsi
    rcx = t52;

    // 0x1805bb3c0: sete dl
    rdx = t53;

    // 0x1805bb3cd: mov r8, r9
    r8 = v3001;

    // 0x1805bb3d0: xor r8, rsi
    r8 = t54;

    // 0x1805bb3d3: imul r8, rsi
    r8 = t55;

    // 0x1805bb3d7: mov rcx, r8
    rcx = v3485;

    // 0x1805bb3da: shr rcx, 0x3c
    rcx = t56;

    // 0x1805bb3de: mov r10, r8
    r10 = v3485;

    // 0x1805bb3e1: shr r10, 0x20
    r10 = t57;

    // 0x1805bb3e5: shr r10, cl
    r10 = t58;

    // 0x1805bb3e8: xor r10, r8
    r10 = t59;

    // 0x1805bb3eb: imul r10, rsi
    r10 = t60;

    // 0x1805bb3ef: xor r10, rax
    r10 = t61;

    // 0x1805bb401: sete al
    rax = t62;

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
    rsi = t63;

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
    rbx = t64;

    // 0x1805bb514: imul rbx, r8
    rbx = t65;

    // 0x1805bb518: mov rcx, rbx
    rcx = v3863;

    // 0x1805bb51b: shr rcx, 0x3c
    rcx = t66;

    // 0x1805bb51f: mov r10, rbx
    r10 = v3863;

    // 0x1805bb522: shr r10, 0x20
    r10 = t67;

    // 0x1805bb526: shr r10, cl
    r10 = t68;

    // 0x1805bb532: xor r10, rbx
    r10 = t69;

    // 0x1805bb535: imul r10, r8
    r10 = t70;

    // 0x1805bb543: mov rbx, r9
    rbx = v3001;

    // 0x1805bb546: xor rbx, r8
    rbx = t71;

    // 0x1805bb549: imul rbx, r8
    rbx = t72;

    // 0x1805bb54d: mov rcx, rbx
    rcx = v3934;

    // 0x1805bb550: shr rcx, 0x3c
    rcx = t73;

    // 0x1805bb554: mov r13, rbx
    r13 = v3934;

    // 0x1805bb557: shr r13, 0x20
    r13 = t74;

    // 0x1805bb55b: shr r13, cl
    r13 = t75;

    // 0x1805bb55e: xor r13, rbx
    r13 = t76;

    // 0x1805bb561: imul r13, r8
    r13 = t77;

    // 0x1805bb565: xor r10, r13
    r10 = t78;

    // 0x1805bb572: mov rbx, r9
    rbx = v3001;

    // 0x1805bb579: xor rbx, r8
    rbx = t79;

    // 0x1805bb57c: imul rbx, r8
    rbx = t80;

    // 0x1805bb580: mov rcx, rbx
    rcx = v4003;

    // 0x1805bb583: shr rcx, 0x3c
    rcx = t81;

    // 0x1805bb587: mov r14, rbx
    r14 = v4003;

    // 0x1805bb58a: shr r14, 0x20
    r14 = t82;

    // 0x1805bb58e: shr r14, cl
    r14 = t83;

    // 0x1805bb59b: xor rcx, r10
    rcx = t84;

    // 0x1805bb59e: xor r14, rbx
    r14 = t85;

    // 0x1805bb5a1: imul r14, r8
    r14 = t86;

    // 0x1805bb5a5: xor r14, r13
    r14 = t87;

    // 0x1805bb5b2: xor r10, r14
    r10 = t88;

    // 0x1805bb5b5: or r10, rcx
    r10 = t89;

    // 0x1805bb5c2: mov rbx, r9
    rbx = v3001;

    // 0x1805bb5c5: xor rbx, r8
    rbx = t90;

    // 0x1805bb5c8: imul rbx, r8
    rbx = t91;

    // 0x1805bb5cc: mov rcx, rbx
    rcx = v4086;

    // 0x1805bb5cf: shr rcx, 0x3c
    rcx = t92;

    // 0x1805bb5d3: mov r14, rbx
    r14 = v4086;

    // 0x1805bb5d6: shr r14, 0x20
    r14 = t93;

    // 0x1805bb5da: shr r14, cl
    r14 = t94;

    // 0x1805bb5dd: xor r14, rbx
    r14 = t95;

    // 0x1805bb5e0: imul r14, r8
    r14 = t96;

    // 0x1805bb5e4: xor r14, r13
    r14 = t97;

    // 0x1805bb5f1: xor rcx, r14
    rcx = t98;

    // 0x1805bb5f4: mov r12, rdi
    r12 = v2794;

    // 0x1805bb5fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2973;

    // 0x1805bb607: or rcx, r10
    rcx = t99;

    // 0x1805bb60f: sete cl
    rcx = t100;

    // 0x1805bb612: and ecx, edx
    rcx = t101;

    // 0x1805bb622: mov r9, rax
    r9 = v3553;

    // 0x1805bb625: mov rdi, rax
    rdi = v3553;

    // 0x1805bb628: xor rdi, r10
    rdi = v4194;

    // 0x1805bb62f: mov rcx, rdi
    rcx = v4207;

    // 0x1805bb636: mov r11, rdi
    r11 = v4207;

    // 0x1805bb64a: mov rdx, rax
    rdx = v3553;

    // 0x1805bb64d: xor rdx, rsi
    rdx = v4236;

    // 0x1805bb654: mov rcx, rdx
    rcx = v4247;

    // 0x1805bb65b: mov rax, rdx
    rax = v4247;

    // 0x1805bb68d: mov rsi, r9
    rsi = v4196;

    // 0x1805bb694: xor rsi, rax
    rsi = v4314;

    // 0x1805bb69b: mov rcx, rsi
    rcx = v4336;

    // 0x1805bb6a2: mov rdi, rsi
    rdi = v4336;

    // 0x1805bb6c6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3203;

    // 0x1805bb6dd: xor r9, r8
    r9 = v4412;

    // 0x1805bb6e4: mov rcx, r9
    rcx = v4421;

    // 0x1805bb6eb: mov rdi, r9
    rdi = v4421;

    // 0x1805bb73e: mov rsi, rcx
    rsi = v4491;

    // 0x1805bb741: or rsi, rax
    rsi = v4540;

    // 0x1805bb74b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2873;

    // 0x1805bb74f: or rcx, rdx
    rcx = v4522;

    // 0x1805bb75a: or rcx, rax
    rcx = v4582;

    // 0x1805bb75d: or rcx, qword ptr [rbp - 0x10]
    rcx = t102;

    // 0x1805bb761: or rcx, rsi
    rcx = v4602;

    // 0x1805bb764: mov r9, qword ptr [rbp - 0x48]
    r9 = v3894;

    // 0x1805bb768: or rcx, r9
    rcx = v4609;

    // 0x1805bb779: imul rax, rcx
    rax = t103;

    // 0x1805bb787: add rcx, rax
    rcx = t104;

    // 0x1805bb78a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x1805bb78e: imul rcx, qword ptr [rsi + 0xa0]
    rcx = t105;

    // 0x1805bb79d: mov rax, qword ptr [rbp - 0x28]
    rax = v2940;

    // 0x1805bb7a1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3139;

    // 0x1805bb7a5: add rax, rcx
    rax = t106;

    // 0x1805bb7b2: mov r8, qword ptr [rbp - 0x58]
    r8 = v3596;

    // 0x1805bb7b6: mov rcx, r8
    rcx = v4683;

    // 0x1805bb7b9: imul rcx, rdx
    rcx = t107;

    // 0x1805bb7bd: add rcx, qword ptr [rsi + 0x50]
    rcx = t108;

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
    rsi = v4846;

    // 0x1805bb85a: xor rsi, rdx
    rsi = t109;

    // 0x1805bb85d: imul rsi, rdx
    rsi = t110;

    // 0x1805bb861: mov rcx, rsi
    rcx = v4857;

    // 0x1805bb864: shr rcx, 0x3c
    rcx = t111;

    // 0x1805bb868: mov rdi, rsi
    rdi = v4857;

    // 0x1805bb86b: shr rdi, 0x20
    rdi = t112;

    // 0x1805bb86f: shr rdi, cl
    rdi = t113;

    // 0x1805bb87f: xor rdi, rsi
    rdi = t114;

    // 0x1805bb882: imul rdi, rdx
    rdi = t115;

    // 0x1805bb886: xor rdi, qword ptr [rbp - 0x38]
    rdi = t116;

    // 0x1805bb894: add rax, rdi
    rax = t117;

    // 0x1805bb897: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2903;

    // 0x1805bb8ab: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4196;

    // 0x1805bb8af: mov rsi, rbx
    rsi = v4942;

    // 0x1805bb8b2: xor rsi, rdx
    rsi = v4940;

    // 0x1805bb8b9: mov rcx, rsi
    rcx = v4953;

    // 0x1805bb8c0: mov r14, rsi
    r14 = v4953;

    // 0x1805bb8d4: imul rax, r8
    rax = t118;

    // 0x1805bb8ea: sub rcx, rax
    rcx = t119;

    // 0x1805bb8ed: imul rcx, rdx
    rcx = v5019;

    // 0x1805bb8f1: add rcx, rax
    rcx = t120;

    // 0x1805bb8f4: mov rax, r14
    rax = v4993;

    // 0x1805bb8f7: sub rax, rcx
    rax = t121;

    // 0x1805bb904: add r15, rax
    r15 = t122;

    // 0x1805bb90b: add r15, rcx
    r15 = v5031;

    // 0x1805bb918: mov rsi, r12
    rsi = v4846;

    // 0x1805bb91b: xor rsi, rdx
    rsi = t123;

    // 0x1805bb91e: imul rsi, rdx
    rsi = t124;

    // 0x1805bb922: mov rcx, rsi
    rcx = v5082;

    // 0x1805bb925: shr rcx, 0x3c
    rcx = t125;

    // 0x1805bb929: mov rax, rsi
    rax = v5082;

    // 0x1805bb92c: shr rax, 0x20
    rax = t126;

    // 0x1805bb930: shr rax, cl
    rax = t127;

    // 0x1805bb933: xor rax, rsi
    rax = t128;

    // 0x1805bb936: imul rax, rdx
    rax = t129;

    // 0x1805bb93a: xor rax, r13
    rax = t130;

    // 0x1805bb947: sub rdx, r15
    rdx = t131;

    // 0x1805bb94a: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5131;

    // 0x1805bb94f: sub rax, r15
    rax = t132;

    // 0x1805bb952: sub rax, rdx
    rax = t133;

    // 0x1805bb95f: mov r9, rbx
    r9 = v4942;

    // 0x1805bb962: xor r9, rdi
    r9 = v5159;

    // 0x1805bb969: mov rcx, r9
    rcx = v5170;

    // 0x1805bb970: mov rbx, r9
    rbx = v5170;

    // 0x1805bb984: add rcx, rax
    rcx = t134;

    // 0x1805bb991: imul rcx, qword ptr [rbp - 0x10]
    rcx = t135;

    // 0x1805bb996: lea rdi, [rdx + rcx]
    rdi = t136;

    // 0x1805bb99a: add rdi, r15
    rdi = t137;

    // 0x1805bb99d: mov rax, rbx
    rax = v5220;

    // 0x1805bb9a0: sub rax, r15
    rax = t138;

    // 0x1805bb9a3: sub rax, rdx
    rax = t139;

    // 0x1805bb9a6: sub rax, rcx
    rax = t140;

    // 0x1805bb9b3: sub rcx, rdi
    rcx = t141;

    // 0x1805bb9bb: sub rax, rcx
    rax = v5259;

    // 0x1805bb9c8: add rdx, rax
    rdx = t142;

    // 0x1805bb9cb: add rdi, qword ptr [rbp - 0x28]
    rdi = t143;

    // 0x1805bb9cf: add rdi, rcx
    rdi = v5299;

    // 0x1805bb9dc: add rax, rdi
    rax = t144;

    // 0x1805bb9df: mov r11, qword ptr [rbp - 0x88]
    r11 = v4491;

    // 0x1805bb9ea: add rax, rdx
    rax = v5317;

    // 0x1805bb9f1: lea ecx, [r12 + 0x30]
    rcx = t145;

    // 0x1805bb9f6: and ecx, 0x3fffff
    rcx = t146;

    // 0x1805bb9fc: mov rdx, r12
    rdx = v4846;

    // 0x1805bb9ff: shr rdx, 0x16
    rdx = t147;

    // 0x1805bba08: setb dil
    rdi = t148;

    // 0x1805bba0c: add edx, edi
    rdx = t149;

    // 0x1805bba0e: mov r8, rdx
    r8 = v5388;

    // 0x1805bba11: shl r8, 0x16
    r8 = t150;

    // 0x1805bba15: or rcx, r8
    rcx = t151;

    // 0x1805bba18: mov r8, r12
    r8 = v4846;

    // 0x1805bba1b: shr r8, 0x2c
    r8 = t152;

    // 0x1805bba28: sete r9b
    r9 = t153;

    // 0x1805bba2c: and r9d, edi
    r9 = t154;

    // 0x1805bba2f: add r9d, r8d
    r9 = t155;

    // 0x1805bba3c: and rdx, rcx
    rdx = t156;

    // 0x1805bba3f: shl r9, 0x2c
    r9 = t157;

    // 0x1805bba43: or rdx, r9
    rdx = t158;

    // 0x1805bba50: imul rcx, rdx
    rcx = t159;

    // 0x1805bba5e: imul rdi, rdx
    rdi = t160;

    // 0x1805bba62: add rdi, r12
    rdi = t161;

    // 0x1805bba65: imul rdi, qword ptr [rbp - 0x18]
    rdi = t162;

    // 0x1805bba6a: add rdi, rcx
    rdi = t163;

    // 0x1805bba6d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x1805bba78: mov rax, qword ptr [rbp - 0x90]
    rax = v4509;

    // 0x1805bba8c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3596;

    // 0x1805bba90: imul rdx, rcx
    rdx = t164;

    // 0x1805bba94: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5004;

    // 0x1805bba98: or ecx, esi
    rcx = t165;

    // 0x1805bba9a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3894;

    // 0x1805bba9e: or ecx, r12d
    rcx = t165;

    // 0x1805bbaa5: and r13d, ecx
    r13 = t166;

    // 0x1805bbab2: add rcx, rdx
    rcx = t167;

    // 0x1805bbab5: imul rcx, rsi
    rcx = v5581;

    // 0x1805bbab9: sub rdx, rcx
    rdx = t168;

    // 0x1805bbac6: add rdi, rdx
    rdi = t169;

    // 0x1805bbacd: sub rdx, rdi
    rdx = v5593;

    // 0x1805bbada: add r9, rdx
    r9 = t170;

    // 0x1805bbadd: imul r9, qword ptr [rbp - 0x68]
    r9 = v5625;

    // 0x1805bbae2: sub rdx, r9
    rdx = t171;

    // 0x1805bbaef: add rax, rdx
    rax = t172;

    // 0x1805bbaf2: mov r8, qword ptr [rbp - 0x10]
    r8 = v4176;

    // 0x1805bbaf6: imul rax, r8
    rax = t173;

    // 0x1805bbafe: sub rdx, rax
    rdx = t174;

    // 0x1805bbb0b: add r15, rdx
    r15 = t175;

    // 0x1805bbb0e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4723;

    // 0x1805bbb15: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4777;

    // 0x1805bbb1c: sub rax, rsi
    rax = t176;

    // 0x1805bbb1f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4555;

    // 0x1805bbb2a: or rdx, r8
    rdx = v5655;

    // 0x1805bbb2d: or rdx, r13
    rdx = t177;

    // 0x1805bbb30: imul rax, rdx
    rax = t178;

    // 0x1805bbb34: add rax, rsi
    rax = t179;

    // 0x1805bbb3b: mov rax, qword ptr [rbp - 0x30]
    rax = v4792;

    // 0x1805bbb3f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4736;

    // 0x1805bbb46: sub rsi, rax
    rsi = v5747;

    // 0x1805bbb49: imul rsi, rdx
    rsi = t180;

    // 0x1805bbb4d: add rsi, rax
    rsi = v5757;

    // 0x1805bbb50: mov rdx, rsi
    rdx = v5761;

    // 0x1805bbb53: mov rsi, rax
    rsi = v5745;

    // 0x1805bbb5a: or r13, r8
    r13 = t181;

    // 0x1805bbb5d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4749;

    // 0x1805bbb64: mov rdx, r8
    rdx = v5791;

    // 0x1805bbb67: mov rax, qword ptr [rbp - 0xb8]
    rax = v4762;

    // 0x1805bbb6e: sub rdx, rax
    rdx = t182;

    // 0x1805bbb71: imul r13, rdx
    r13 = t183;

    // 0x1805bbb75: add r13, rax
    r13 = t184;

    // 0x1805bbb82: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4890;

    // 0x1805bbb8a: imul r8, rax
    r8 = t185;

    // 0x1805bbb8e: sub rdx, r13
    rdx = t186;

    // 0x1805bbb91: mov rax, qword ptr [rbp - 0x70]
    rax = v4540;

    // 0x1805bbb99: sub r8, r13
    r8 = t187;

    // 0x1805bbb9c: sub r8, rdx
    r8 = v5843;

    // 0x1805bbb9f: add rdx, r13
    rdx = v5809;

    // 0x1805bbba6: add rdx, r8
    rdx = v5859;

    // 0x1805bbbb0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4654;

    // 0x1805bbbbe: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3173;

    // 0x1805bbbc5: or rdx, qword ptr [rbp - 0xd8]
    rdx = v5903;

    // 0x1805bbbcc: mov r8, qword ptr [rbp - 0x50]
    r8 = v4196;

    // 0x1805bbbd0: sub r8, rsi
    r8 = v5912;

    // 0x1805bbbd3: or rdx, r11
    rdx = v5905;

    // 0x1805bbbda: add rdx, rsi
    rdx = v5771;

    // 0x1805bbbe4: mov r13, r10
    r13 = v5509;

    // 0x1805bbc02: sub r8, rdx
    r8 = v5968;

    // 0x1805bbc09: sub rbx, rdx
    rbx = v5220;

    // 0x1805bbc0c: sub rbx, r8
    rbx = v5982;

    // 0x1805bbc20: add rdx, qword ptr [rbp - 0x28]
    rdx = v4710;

    // 0x1805bbc24: add rdx, r8
    rdx = v6012;

    // 0x1805bbc34: add rsi, r10
    rsi = v6030;

    // 0x1805bbc3e: add rcx, qword ptr [rbp - 0x40]
    rcx = t188;

    // 0x1805bbc42: add rcx, rdi
    rcx = v6057;

    // 0x1805bbc45: add rcx, r9
    rcx = t189;

    // 0x1805bbc48: add rcx, qword ptr [rbp - 0x18]
    rcx = t190;

    // 0x1805bbc4c: add rcx, r15
    rcx = v6081;

    // 0x1805bbc59: add rdx, rcx
    rdx = t191;

    // 0x1805bbc5c: add rdx, qword ptr [rbp - 0x38]
    rdx = t192;

    // 0x1805bbc60: mov r12, r13
    r12 = v5952;

    // 0x1805bbc6a: pop rbp
    rbp = v2057;

    // 0x18040866c: mov rsp, r12
    rsp = v6115;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5501;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5726;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5769;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5871;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5890;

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
    rax = v5933;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180207b8a: mov r9, r8
    r9 = v6149;

    // 0x180207b8d: mov rsi, rdx
    rsi = v6159;

    // 0x180207b90: mov r15, rcx
    r15 = v6157;

    // 0x180207b9d: movabs r10, 0xbd9906e7def65269
    r10 = 0xbd9906e7def65269;

    // 0x180207bd9: mov r8, rsi
    r8 = v6327;

    // 0x180207bdc: imul r8, rax
    r8 = t193;

    // 0x180207be0: mov rbp, r8
    rbp = v6347;

    // 0x180207be3: shr rbp, 0x20
    rbp = t194;

    // 0x180207be7: mov rcx, r8
    rcx = v6347;

    // 0x180207bea: shr rcx, 0x3c
    rcx = t195;

    // 0x180207bee: movabs rbx, 0x3d9a2c178840a4a
    rbx = 0x3d9a2c178840a4a;

    // 0x180207bf8: shr rbp, cl
    rbp = t196;

    // 0x180207bfb: xor rbp, r8
    rbp = t197;

    // 0x180207bfe: imul rbp, rax
    rbp = t198;

    // 0x180207c02: xor rbp, rsi
    rbp = t199;

    // 0x180207c14: sub r8, rax
    r8 = v6411;

    // 0x180207c81: imul rdi, rbp
    rdi = t200;

    // 0x180207c85: xor rdi, rdx
    rdi = t201;

    // 0x180207c8c: imul ecx, ebp, 0xffffdf6b
    rcx = t202;

    // 0x180207c92: xor ecx, 0x4d4b
    rcx = t203;

    // 0x180207c98: lea r12, [rsp + 0x50]
    r12 = 0x7fff001fef90;

    // 0x180207ca2: mov r8, qword ptr [rax]
    r8 = 0x0;

    // 0x180207ca5: mov rcx, qword ptr [r8 + 8]
    rcx = 0x0;

    // 0x180207cb3: imul rax, rbp
    rax = t204;

    // 0x180207cb7: xor rsi, r10
    rsi = t205;

    // 0x180207cba: xor rsi, rax
    rsi = t206;

    // 0x180207cbd: imul r11, rbp
    r11 = t207;

    // 0x180207cc1: xor r11, r13
    r11 = t208;

    // 0x180207cc4: imul r14, rbp
    r14 = t209;

    // 0x180207ccf: sub rax, r14
    rax = t210;

    // 0x180207cd7: mov rdx, r12
    rdx = v6448;

    // 0x180207cda: mov r13, r9
    r13 = v6325;

    // 0x180207cdd: mov r9, rsi
    r9 = v6472;

    // 0x180207ce0: call rax
    rsp = 0x7fff001fef38;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee7f = t218;
    *(uint8_t*)0x7fff001fee7e = t219;
    *(uint8_t*)0x7fff001fee7d = t220;
    *(uint8_t*)0x7fff001fee7c = t221;
    *(uint8_t*)0x7fff001fee7b = t222;
    *(uint8_t*)0x7fff001fee7a = t223;
    *(uint8_t*)0x7fff001fee79 = t224;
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
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001feebf = t232;
    *(uint8_t*)0x7fff001feebe = t233;
    *(uint8_t*)0x7fff001feebd = t234;
    *(uint8_t*)0x7fff001feebc = t235;
    *(uint8_t*)0x7fff001feebb = t236;
    *(uint8_t*)0x7fff001feeba = t237;
    *(uint8_t*)0x7fff001feeb9 = t238;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t239;
    *(uint8_t*)0x7fff001feec6 = t240;
    *(uint8_t*)0x7fff001feec5 = t241;
    *(uint8_t*)0x7fff001feec4 = t242;
    *(uint8_t*)0x7fff001feec3 = t243;
    *(uint8_t*)0x7fff001feec2 = t244;
    *(uint8_t*)0x7fff001feec1 = t245;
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
    *(uint8_t*)0x7fff001feee7 = t246;
    *(uint8_t*)0x7fff001feee6 = t247;
    *(uint8_t*)0x7fff001feee5 = t248;
    *(uint8_t*)0x7fff001feee4 = t249;
    *(uint8_t*)0x7fff001feee3 = t250;
    *(uint8_t*)0x7fff001feee2 = t251;
    *(uint8_t*)0x7fff001feee1 = t252;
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
    *(uint8_t*)0x7fff001feeff = t253;
    *(uint8_t*)0x7fff001feefe = t254;
    *(uint8_t*)0x7fff001feefd = t255;
    *(uint8_t*)0x7fff001feefc = t256;
    *(uint8_t*)0x7fff001feefb = t257;
    *(uint8_t*)0x7fff001feefa = t258;
    *(uint8_t*)0x7fff001feef9 = t259;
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
    *(uint8_t*)0x7fff001fef0f = t260;
    *(uint8_t*)0x7fff001fef0e = t261;
    *(uint8_t*)0x7fff001fef0d = t262;
    *(uint8_t*)0x7fff001fef0c = t263;
    *(uint8_t*)0x7fff001fef0b = t264;
    *(uint8_t*)0x7fff001fef0a = t265;
    *(uint8_t*)0x7fff001fef09 = t266;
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
    *(uint8_t*)0x7fff001fef37 = t267;
    *(uint8_t*)0x7fff001fef36 = t268;
    *(uint8_t*)0x7fff001fef35 = t269;
    *(uint8_t*)0x7fff001fef34 = t270;
    *(uint8_t*)0x7fff001fef33 = t271;
    *(uint8_t*)0x7fff001fef32 = t272;
    *(uint8_t*)0x7fff001fef31 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef7f = t281;
    *(uint8_t*)0x7fff001fef7e = t282;
    *(uint8_t*)0x7fff001fef7d = t283;
    *(uint8_t*)0x7fff001fef7c = t284;
    *(uint8_t*)0x7fff001fef7b = t285;
    *(uint8_t*)0x7fff001fef7a = t286;
    *(uint8_t*)0x7fff001fef79 = t287;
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
    *(uint8_t*)0x7fff001fefbf = t288;
    *(uint8_t*)0x7fff001fefbe = t289;
    *(uint8_t*)0x7fff001fefbd = t290;
    *(uint8_t*)0x7fff001fefbc = t291;
    *(uint8_t*)0x7fff001fefbb = t292;
    *(uint8_t*)0x7fff001fefba = t293;
    *(uint8_t*)0x7fff001fefb9 = t294;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390b2d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812aab29: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812aab3a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805bb1ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805bb1e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t295;

    // 0x1805bb1e4: adc eax, 0
    *(bytes<0>*)<sym> = t296;

    // 0x1805bb1fa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3a25847b863fd4af;

    // 0x1805bb200: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x1805bb210: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3a25847b863fd4b0;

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
    *(bytes<0>*)<sym> = 0x116a807462b53d9;

    // 0x1805bb241: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1805bb251: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116a807462b53da;

    // 0x1805bb25a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x1805bb25e: lea eax, [rsi + 0x28]
    *(bytes<0>*)<sym> = t297;

    // 0x1805bb261: and eax, 0xffffff
    *(bytes<0>*)<sym> = t298;

    // 0x1805bb272: cmp eax, 0x28
    *(bytes<0>*)<sym> = t299;

    // 0x1805bb278: add ecx, edx
    *(bytes<0>*)<sym> = t300;

    // 0x1805bb28e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t301;

    // 0x1805bb298: and r8d, edx
    *(bytes<0>*)<sym> = t302;

    // 0x1805bb29b: add r8d, esi
    *(bytes<0>*)<sym> = t303;

    // 0x1805bb2b5: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t304;
    *(uint8_t*)0x7fff001fee0e = t305;
    *(uint8_t*)0x7fff001fee0d = t306;
    *(uint8_t*)0x7fff001fee0c = t307;
    *(uint8_t*)0x7fff001fee0b = t308;
    *(uint8_t*)0x7fff001fee0a = t309;
    *(uint8_t*)0x7fff001fee09 = t310;
    *(uint64_t*)0x7fff001fee08 = v2940;

    // 0x1805bb2c3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t311;
    *(uint8_t*)0x7fff001fedf6 = t312;
    *(uint8_t*)0x7fff001fedf5 = t313;
    *(uint8_t*)0x7fff001fedf4 = t314;
    *(uint8_t*)0x7fff001fedf3 = t315;
    *(uint8_t*)0x7fff001fedf2 = t316;
    *(uint8_t*)0x7fff001fedf1 = t317;
    *(uint64_t*)0x7fff001fedf0 = v3139;

    // 0x1805bb2d3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfd00d8c683772e39;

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
    *(bytes<0>*)<sym> = 0xfd00d8c683772e3a;

    // 0x1805bb2f5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3203;

    // 0x1805bb390: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t318;
    *(uint8_t*)0x7fff001fedfe = t319;
    *(uint8_t*)0x7fff001fedfd = t320;
    *(uint8_t*)0x7fff001fedfc = t321;
    *(uint8_t*)0x7fff001fedfb = t322;
    *(uint8_t*)0x7fff001fedfa = t323;
    *(uint8_t*)0x7fff001fedf9 = t324;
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
    *(bytes<0>*)<sym> = t325;

    // 0x1805bb434: and esi, edx
    *(bytes<0>*)<sym> = t326;

    // 0x1805bb436: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t327;
    *(uint8_t*)0x7fff001fedde = t328;
    *(uint8_t*)0x7fff001feddd = t329;
    *(uint8_t*)0x7fff001feddc = t330;
    *(uint8_t*)0x7fff001feddb = t331;
    *(uint8_t*)0x7fff001fedda = t332;
    *(uint8_t*)0x7fff001fedd9 = t333;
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
    *(uint8_t*)0x7fff001fedb7 = t334;
    *(uint8_t*)0x7fff001fedb6 = t335;
    *(uint8_t*)0x7fff001fedb5 = t336;
    *(uint8_t*)0x7fff001fedb4 = t337;
    *(uint8_t*)0x7fff001fedb3 = t338;
    *(uint8_t*)0x7fff001fedb2 = t339;
    *(uint8_t*)0x7fff001fedb1 = t340;
    *(uint64_t*)0x7fff001fedb0 = v3001;

    // 0x1805bb612: and ecx, edx
    *(bytes<0>*)<sym> = t341;

    // 0x1805bb614: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
    *(uint64_t*)0x7fff001fee20 = v4176;

    // 0x1805bb690: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4196;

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
    *(uint64_t*)0x7fff001feda8 = v4491;

    // 0x1805bb725: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4509;

    // 0x1805bb72f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4522;

    // 0x1805bb73a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4540;

    // 0x1805bb744: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4555;

    // 0x1805bb756: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4582;

    // 0x1805bb76b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v4618;

    // 0x1805bb796: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t356;
    *(uint8_t*)0x7fff001fed66 = t357;
    *(uint8_t*)0x7fff001fed65 = t358;
    *(uint8_t*)0x7fff001fed64 = t359;
    *(uint8_t*)0x7fff001fed63 = t360;
    *(uint8_t*)0x7fff001fed62 = t361;
    *(uint8_t*)0x7fff001fed61 = t362;
    *(uint64_t*)0x7fff001fed60 = v4654;

    // 0x1805bb7c1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v4691;

    // 0x1805bb7c8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x11;
    *(uint8_t*)0x7fff001fee0d = 0xd1;
    *(uint8_t*)0x7fff001fee0c = 0xd1;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0xa;
    *(uint8_t*)0x7fff001fee09 = 0x83;
    *(uint64_t*)0x7fff001fee08 = v4710;

    // 0x1805bb7d0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t370;
    *(uint8_t*)0x7fff001fed8e = t371;
    *(uint8_t*)0x7fff001fed8d = t372;
    *(uint8_t*)0x7fff001fed8c = t373;
    *(uint8_t*)0x7fff001fed8b = t374;
    *(uint8_t*)0x7fff001fed8a = t375;
    *(uint8_t*)0x7fff001fed89 = t376;
    *(uint64_t*)0x7fff001fed88 = v4723;

    // 0x1805bb7db: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t377;
    *(uint8_t*)0x7fff001fed86 = t378;
    *(uint8_t*)0x7fff001fed85 = t379;
    *(uint8_t*)0x7fff001fed84 = t380;
    *(uint8_t*)0x7fff001fed83 = t381;
    *(uint8_t*)0x7fff001fed82 = t382;
    *(uint8_t*)0x7fff001fed81 = t383;
    *(uint64_t*)0x7fff001fed80 = v4736;

    // 0x1805bb7e9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t384;
    *(uint8_t*)0x7fff001fed76 = t385;
    *(uint8_t*)0x7fff001fed75 = t386;
    *(uint8_t*)0x7fff001fed74 = t387;
    *(uint8_t*)0x7fff001fed73 = t388;
    *(uint8_t*)0x7fff001fed72 = t389;
    *(uint8_t*)0x7fff001fed71 = t390;
    *(uint64_t*)0x7fff001fed70 = v4749;

    // 0x1805bb7f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t391;
    *(uint8_t*)0x7fff001fed7e = t392;
    *(uint8_t*)0x7fff001fed7d = t393;
    *(uint8_t*)0x7fff001fed7c = t394;
    *(uint8_t*)0x7fff001fed7b = t395;
    *(uint8_t*)0x7fff001fed7a = t396;
    *(uint8_t*)0x7fff001fed79 = t397;
    *(uint64_t*)0x7fff001fed78 = v4762;

    // 0x1805bb80c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t398;
    *(uint8_t*)0x7fff001fed96 = t399;
    *(uint8_t*)0x7fff001fed95 = t400;
    *(uint8_t*)0x7fff001fed94 = t401;
    *(uint8_t*)0x7fff001fed93 = t402;
    *(uint8_t*)0x7fff001fed92 = t403;
    *(uint8_t*)0x7fff001fed91 = t404;
    *(uint64_t*)0x7fff001fed90 = v4777;

    // 0x1805bb81b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4792;

    // 0x1805bb87b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4890;

    // 0x1805bb8dc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5004;

    // 0x1805bb9ed: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t405;
    *(uint8_t*)0x7fff001fedfe = t406;
    *(uint8_t*)0x7fff001fedfd = t407;
    *(uint8_t*)0x7fff001fedfc = t408;
    *(uint8_t*)0x7fff001fedfb = t409;
    *(uint8_t*)0x7fff001fedfa = t410;
    *(uint8_t*)0x7fff001fedf9 = t411;
    *(uint64_t*)0x7fff001fedf8 = v5331;

    // 0x1805bb9f1: lea ecx, [r12 + 0x30]
    *(bytes<0>*)<sym> = t412;

    // 0x1805bb9f6: and ecx, 0x3fffff
    *(bytes<0>*)<sym> = t413;

    // 0x1805bba05: cmp ecx, 0x30
    *(bytes<0>*)<sym> = t414;

    // 0x1805bba0c: add edx, edi
    *(bytes<0>*)<sym> = t415;

    // 0x1805bba22: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t416;

    // 0x1805bba2c: and r9d, edi
    *(bytes<0>*)<sym> = t417;

    // 0x1805bba2f: add r9d, r8d
    *(bytes<0>*)<sym> = t418;

    // 0x1805bba71: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t405;
    *(uint8_t*)0x7fff001fee46 = t406;
    *(uint8_t*)0x7fff001fee45 = t407;
    *(uint8_t*)0x7fff001fee44 = t408;
    *(uint8_t*)0x7fff001fee43 = t409;
    *(uint8_t*)0x7fff001fee42 = t410;
    *(uint8_t*)0x7fff001fee41 = t411;
    *(uint64_t*)0x7fff001fee40 = v5331;

    // 0x1805bba74: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t419;
    *(uint8_t*)0x7fff001fee4e = t420;
    *(uint8_t*)0x7fff001fee4d = t421;
    *(uint8_t*)0x7fff001fee4c = t422;
    *(uint8_t*)0x7fff001fee4b = t423;
    *(uint8_t*)0x7fff001fee4a = t424;
    *(uint8_t*)0x7fff001fee49 = t425;
    *(uint64_t*)0x7fff001fee48 = v5501;

    // 0x1805bba98: or ecx, esi
    *(bytes<0>*)<sym> = t426;

    // 0x1805bbaa5: and r13d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x1805bbafa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t428;
    *(uint8_t*)0x7fff001fee1e = t429;
    *(uint8_t*)0x7fff001fee1d = t430;
    *(uint8_t*)0x7fff001fee1c = t431;
    *(uint8_t*)0x7fff001fee1b = t432;
    *(uint8_t*)0x7fff001fee1a = t433;
    *(uint8_t*)0x7fff001fee19 = t434;
    *(uint64_t*)0x7fff001fee18 = v5657;

    // 0x1805bbb37: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t435;
    *(uint8_t*)0x7fff001fee7e = t436;
    *(uint8_t*)0x7fff001fee7d = t437;
    *(uint8_t*)0x7fff001fee7c = t438;
    *(uint8_t*)0x7fff001fee7b = t439;
    *(uint8_t*)0x7fff001fee7a = t440;
    *(uint8_t*)0x7fff001fee79 = t441;
    *(uint64_t*)0x7fff001fee78 = v5726;

    // 0x1805bbb56: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t442;
    *(uint8_t*)0x7fff001feebe = t443;
    *(uint8_t*)0x7fff001feebd = t444;
    *(uint8_t*)0x7fff001feebc = t445;
    *(uint8_t*)0x7fff001feebb = t446;
    *(uint8_t*)0x7fff001feeba = t447;
    *(uint8_t*)0x7fff001feeb9 = t448;
    *(uint64_t*)0x7fff001feeb8 = v5769;

    // 0x1805bbba9: mov qword ptr [r10 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t449;
    *(uint8_t*)0x7fff001feec6 = t450;
    *(uint8_t*)0x7fff001feec5 = t451;
    *(uint8_t*)0x7fff001feec4 = t452;
    *(uint8_t*)0x7fff001feec3 = t453;
    *(uint8_t*)0x7fff001feec2 = t454;
    *(uint8_t*)0x7fff001feec1 = t455;
    *(uint64_t*)0x7fff001feec0 = v5871;

    // 0x1805bbbb7: mov qword ptr [r10 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t456;
    *(uint8_t*)0x7fff001feee6 = t457;
    *(uint8_t*)0x7fff001feee5 = t458;
    *(uint8_t*)0x7fff001feee4 = t459;
    *(uint8_t*)0x7fff001feee3 = t460;
    *(uint8_t*)0x7fff001feee2 = t461;
    *(uint8_t*)0x7fff001feee1 = t462;
    *(uint64_t*)0x7fff001feee0 = v5890;

    // 0x1805bbbdd: mov qword ptr [r10 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v5933;

    // 0x1805bbc37: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6038;

    // 0x18040866f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x180408674;

    // 0x18040867c: call 0x180207b7a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x180408681;

    // 0x180207b7a: push r15
    *(uint8_t*)0x7fff001feff7 = t463;
    *(uint8_t*)0x7fff001feff6 = t464;
    *(uint8_t*)0x7fff001feff5 = t465;
    *(uint8_t*)0x7fff001feff4 = t466;
    *(uint8_t*)0x7fff001feff3 = t467;
    *(uint8_t*)0x7fff001feff2 = t468;
    *(uint8_t*)0x7fff001feff1 = t469;
    *(uint64_t*)0x7fff001feff0 = v6165;

    // 0x180207b7c: push r14
    *(uint8_t*)0x7fff001fefef = t470;
    *(uint8_t*)0x7fff001fefee = t471;
    *(uint8_t*)0x7fff001fefed = t472;
    *(uint8_t*)0x7fff001fefec = t473;
    *(uint8_t*)0x7fff001fefeb = t474;
    *(uint8_t*)0x7fff001fefea = t475;
    *(uint8_t*)0x7fff001fefe9 = t476;
    *(uint64_t*)0x7fff001fefe8 = v6169;

    // 0x180207b7e: push r13
    *(uint8_t*)0x7fff001fefe7 = t477;
    *(uint8_t*)0x7fff001fefe6 = t478;
    *(uint8_t*)0x7fff001fefe5 = t479;
    *(uint8_t*)0x7fff001fefe4 = t480;
    *(uint8_t*)0x7fff001fefe3 = t481;
    *(uint8_t*)0x7fff001fefe2 = t482;
    *(uint8_t*)0x7fff001fefe1 = t483;
    *(uint64_t*)0x7fff001fefe0 = v6189;

    // 0x180207b80: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6179;

    // 0x180207b82: push rsi
    *(uint8_t*)0x7fff001fefd7 = t484;
    *(uint8_t*)0x7fff001fefd6 = t485;
    *(uint8_t*)0x7fff001fefd5 = t486;
    *(uint8_t*)0x7fff001fefd4 = t487;
    *(uint8_t*)0x7fff001fefd3 = t488;
    *(uint8_t*)0x7fff001fefd2 = t489;
    *(uint8_t*)0x7fff001fefd1 = t490;
    *(uint64_t*)0x7fff001fefd0 = v6185;

    // 0x180207b83: push rdi
    *(uint8_t*)0x7fff001fefcf = t491;
    *(uint8_t*)0x7fff001fefce = t492;
    *(uint8_t*)0x7fff001fefcd = t493;
    *(uint8_t*)0x7fff001fefcc = t494;
    *(uint8_t*)0x7fff001fefcb = t495;
    *(uint8_t*)0x7fff001fefca = t496;
    *(uint8_t*)0x7fff001fefc9 = t497;
    *(uint64_t*)0x7fff001fefc8 = v6143;

    // 0x180207b84: push rbp
    *(uint8_t*)0x7fff001fefc7 = t498;
    *(uint8_t*)0x7fff001fefc6 = t499;
    *(uint8_t*)0x7fff001fefc5 = t500;
    *(uint8_t*)0x7fff001fefc4 = t501;
    *(uint8_t*)0x7fff001fefc3 = t502;
    *(uint8_t*)0x7fff001fefc2 = t503;
    *(uint8_t*)0x7fff001fefc1 = t504;
    *(uint64_t*)0x7fff001fefc0 = v6199;

    // 0x180207b85: push rbx
    *(uint8_t*)0x7fff001fefbf = t505;
    *(uint8_t*)0x7fff001fefbe = t506;
    *(uint8_t*)0x7fff001fefbd = t507;
    *(uint8_t*)0x7fff001fefbc = t508;
    *(uint8_t*)0x7fff001fefbb = t509;
    *(uint8_t*)0x7fff001fefba = t510;
    *(uint8_t*)0x7fff001fefb9 = t511;
    *(uint64_t*)0x7fff001fefb8 = v6177;

    // 0x180207c05: mov qword ptr [rsp + 0x70], r15
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v6329;

    // 0x180207c8c: imul ecx, ebp, 0xffffdf6b
    *(bytes<0>*)<sym> = t519;

    // 0x180207c92: xor ecx, 0x4d4b
    *(bytes<0>*)<sym> = t520;

    // 0x180207c9d: mov word ptr [r12], cx
    *(uint8_t*)0x7fff001fef91 = t521;
    *(uint16_t*)0x7fff001fef90 = t522;

    // 0x180207cd2: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fef67 = t523;
    *(uint8_t*)0x7fff001fef66 = t524;
    *(uint8_t*)0x7fff001fef65 = t525;
    *(uint8_t*)0x7fff001fef64 = t526;
    *(uint8_t*)0x7fff001fef63 = t527;
    *(uint8_t*)0x7fff001fef62 = t528;
    *(uint8_t*)0x7fff001fef61 = t529;
    *(uint64_t*)0x7fff001fef60 = v6483;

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
    *(uint8_t*)0xf4a278b240558e1c = t530;
    *(uint8_t*)0xf4a278b240558e1c = t530;

    // 0xf4a278b240558e1e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t531;
    *(uint8_t*)0xf4a278b240558e1c = t531;

    // 0xf4a278b240558e20: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t532;
    *(uint8_t*)0xf4a278b240558e1c = t532;

    // 0xf4a278b240558e22: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t533;
    *(uint8_t*)0xf4a278b240558e1c = t533;

    // 0xf4a278b240558e24: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t534;
    *(uint8_t*)0xf4a278b240558e1c = t534;

    // 0xf4a278b240558e26: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t535;
    *(uint8_t*)0xf4a278b240558e1c = t535;

    // 0xf4a278b240558e28: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t536;
    *(uint8_t*)0xf4a278b240558e1c = t536;

    // 0xf4a278b240558e2a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t537;
    *(uint8_t*)0xf4a278b240558e1c = t537;

    // 0xf4a278b240558e2c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t538;
    *(uint8_t*)0xf4a278b240558e1c = t538;

    // 0xf4a278b240558e2e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t539;
    *(uint8_t*)0xf4a278b240558e1c = t539;

    // 0xf4a278b240558e30: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t540;
    *(uint8_t*)0xf4a278b240558e1c = t540;

    // 0xf4a278b240558e32: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t541;
    *(uint8_t*)0xf4a278b240558e1c = t541;

    // 0xf4a278b240558e34: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t542;
    *(uint8_t*)0xf4a278b240558e1c = t542;

    // 0xf4a278b240558e36: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t543;
    *(uint8_t*)0xf4a278b240558e1c = t543;

    // 0xf4a278b240558e38: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t544;
    *(uint8_t*)0xf4a278b240558e1c = t544;

    // 0xf4a278b240558e3a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t545;
    *(uint8_t*)0xf4a278b240558e1c = t545;

    // 0xf4a278b240558e3c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t546;
    *(uint8_t*)0xf4a278b240558e1c = t546;

    // 0xf4a278b240558e3e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t547;
    *(uint8_t*)0xf4a278b240558e1c = t547;

    // 0xf4a278b240558e40: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t548;
    *(uint8_t*)0xf4a278b240558e1c = t548;

    // 0xf4a278b240558e42: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t549;
    *(uint8_t*)0xf4a278b240558e1c = t549;

    // 0xf4a278b240558e44: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t550;
    *(uint8_t*)0xf4a278b240558e1c = t550;

    // 0xf4a278b240558e46: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t551;
    *(uint8_t*)0xf4a278b240558e1c = t551;

    // 0xf4a278b240558e48: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t552;
    *(uint8_t*)0xf4a278b240558e1c = t552;

    // 0xf4a278b240558e4a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t553;
    *(uint8_t*)0xf4a278b240558e1c = t553;

    // 0xf4a278b240558e4c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t554;
    *(uint8_t*)0xf4a278b240558e1c = t554;

    // 0xf4a278b240558e4e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t555;
    *(uint8_t*)0xf4a278b240558e1c = t555;

    // 0xf4a278b240558e50: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t556;
    *(uint8_t*)0xf4a278b240558e1c = t556;

    // 0xf4a278b240558e52: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t557;
    *(uint8_t*)0xf4a278b240558e1c = t557;

    // 0xf4a278b240558e54: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t558;
    *(uint8_t*)0xf4a278b240558e1c = t558;

    // 0xf4a278b240558e56: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t559;
    *(uint8_t*)0xf4a278b240558e1c = t559;

    // 0xf4a278b240558e58: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t560;
    *(uint8_t*)0xf4a278b240558e1c = t560;

    // 0xf4a278b240558e5a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t561;
    *(uint8_t*)0xf4a278b240558e1c = t561;

    // 0xf4a278b240558e5c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t562;
    *(uint8_t*)0xf4a278b240558e1c = t562;

    // 0xf4a278b240558e5e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t563;
    *(uint8_t*)0xf4a278b240558e1c = t563;

    // 0xf4a278b240558e60: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t564;
    *(uint8_t*)0xf4a278b240558e1c = t564;

    // 0xf4a278b240558e62: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t565;
    *(uint8_t*)0xf4a278b240558e1c = t565;

    // 0xf4a278b240558e64: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t566;
    *(uint8_t*)0xf4a278b240558e1c = t566;

    // 0xf4a278b240558e66: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t567;
    *(uint8_t*)0xf4a278b240558e1c = t567;

    // 0xf4a278b240558e68: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t568;
    *(uint8_t*)0xf4a278b240558e1c = t568;

    // 0xf4a278b240558e6a: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t569;
    *(uint8_t*)0xf4a278b240558e1c = t569;

    // 0xf4a278b240558e6c: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t570;
    *(uint8_t*)0xf4a278b240558e1c = t570;

    // 0xf4a278b240558e6e: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t571;
    *(uint8_t*)0xf4a278b240558e1c = t571;

    // 0xf4a278b240558e70: add byte ptr [rax], al
    *(uint8_t*)0xf4a278b240558e1c = t572;
    *(uint8_t*)0xf4a278b240558e1c = t572;
```
