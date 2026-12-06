# Devirtualized pseudocode — chain bdll_180401a30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401a30` |
| seed | `0xce65eb3730e60aae` |
| insns_emulated | `3369` |
| expected_insns | `661` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x165bc41be851735b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 689 |
| raw mem_writes | 6095 |
| stmts after lifting | 1664 |
| constant-only writes before fold | 837 |
| constant-only writes after fold  | 837 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 360 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x7509c54cfa20755e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x165bc41be851735d
```

## CSE common sub-expressions

```
    t1 = (v2798 ^ v2796)
    t2 = (v2800 * v2796)
    t3 = (v2811 >> 0x3c)
    t4 = (v2820 >> 0x20)
    t5 = (v2822 >> (zext<64>(extract<7:0>(v2813)) & 0x3f))
    t6 = (v2838 ^ v2836)
    t7 = (v2840 * v2836)
    t8 = (v2851 >> 0x3c)
    t9 = (v2860 >> 0x20)
   t10 = (v2862 >> (zext<64>(extract<7:0>(v2853)) & 0x3f))
   t11 = (v2829 ^ v2807)
   t12 = (v2876 * v2796)
   t13 = (v2869 ^ v2847)
   t14 = (v2887 * v2836)
   t15 = (v2894 ^ v2883)
   t16 = (v2916 + v2898)
   t17 = (v2928 ^ v2926)
   t18 = (v2930 * v2926)
   t19 = (v2941 >> 0x3c)
   t20 = (v2950 >> 0x20)
   t21 = (v2952 >> (zext<64>(extract<7:0>(v2943)) & 0x3f))
   t22 = (v2959 ^ v2937)
   t23 = (v2966 * v2926)
   t24 = (v2973 ^ v2883)
   t25 = (v2984 ^ v2977)
   t26 = (v2995 ^ v2993)
   t27 = (v2997 * v2993)
   t28 = (v3008 >> 0x3c)
   t29 = (v3017 >> 0x20)
   t30 = (v3019 >> (zext<64>(extract<7:0>(v3010)) & 0x3f))
   t31 = (v3026 ^ v3004)
   t32 = (v3033 * v2993)
   t33 = (v3040 ^ v2883)
   t34 = (v3051 ^ v3044)
   t35 = (v3053 | v2986)
   t36 = concat(0x0, ((v3072 == 1) ? 0x1 : 0x0))
   t37 = (v3078 ^ v3076)
   t38 = (v3080 * v3076)
   t39 = (v3091 >> 0x3c)
   t40 = (v3100 >> 0x20)
   t41 = (v3102 >> (zext<64>(extract<7:0>(v3093)) & 0x3f))
   t42 = (v3109 ^ v3087)
   t43 = (v3116 * v3076)
   t44 = (v3123 ^ v2883)
   t45 = concat(0x0, ((v3142 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3148)
   t47 = (v2918 * v3149)
   t48 = (v3252 - v3167)
   t49 = (v3378 + v3167)
   t50 = (v3581 - v3588)
   t51 = (v3604 + v3596)
   t52 = (v3639 ^ v3637)
   t53 = (v3641 * v3637)
   t54 = (v3652 >> 0x3c)
   t55 = (v3661 >> 0x20)
   t56 = (v3663 >> (zext<64>(extract<7:0>(v3654)) & 0x3f))
   t57 = (v3670 ^ v3648)
   t58 = (v3685 * v3637)
   t59 = (v3698 ^ v3696)
   t60 = (v3700 * v3696)
   t61 = (v3711 >> 0x3c)
   t62 = (v3720 >> 0x20)
   t63 = (v3722 >> (zext<64>(extract<7:0>(v3713)) & 0x3f))
   t64 = (v3729 ^ v3707)
   t65 = (v3736 * v3696)
   t66 = (v3743 ^ v3692)
   t67 = (v3754 ^ v3747)
   t68 = (v3765 ^ v3763)
   t69 = (v3767 * v3763)
   t70 = (v3778 >> 0x3c)
   t71 = (v3787 >> 0x20)
   t72 = (v3789 >> (zext<64>(extract<7:0>(v3780)) & 0x3f))
   t73 = (v3796 ^ v3774)
   t74 = (v3803 * v3763)
   t75 = (v3810 ^ v3692)
   t76 = (v3823 ^ v3821)
   t77 = (v3825 * v3821)
   t78 = (v3836 >> 0x3c)
   t79 = (v3845 >> 0x20)
   t80 = (v3847 >> (zext<64>(extract<7:0>(v3838)) & 0x3f))
   t81 = (v3861 ^ v3814)
   t82 = (v3863 | v3756)
   t83 = (v3854 ^ v3832)
   t84 = (v3877 * v3821)
   t85 = (v3906 ^ v3692)
   t86 = (v3917 ^ v3910)
   t87 = (v3926 - v3677)
   t88 = (v3919 | v3870)
   t89 = concat(0x0, ((v3952 == 1) ? 0x1 : 0x0))
   t90 = (v3960 ^ v3958)
   t91 = (v3962 * v3958)
   t92 = (v3973 >> 0x3c)
   t93 = (v3982 >> 0x20)
   t94 = (v3984 >> (zext<64>(extract<7:0>(v3975)) & 0x3f))
   t95 = (v3991 ^ v3969)
   t96 = (v4016 * v3958)
   t97 = (v4023 ^ v3692)
   t98 = (v4045 - v3677)
   t99 = (v4063 + v4055)
  t100 = (v4114 ^ v4112)
  t101 = (v4116 * v4112)
  t102 = (v4127 >> 0x3c)
  t103 = (v4136 >> 0x20)
  t104 = (v4138 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
  t105 = (v4145 ^ v4123)
  t106 = (v4161 ^ v4159)
  t107 = (v4163 * v4159)
  t108 = (v4174 >> 0x3c)
  t109 = (v4183 >> 0x20)
  t110 = (v4185 >> (zext<64>(extract<7:0>(v4176)) & 0x3f))
  t111 = (v4152 * v4112)
  t112 = (v4192 ^ v4170)
  t113 = (v4203 * v4159)
  t114 = (v4210 ^ v4199)
  t115 = (v4223 ^ v4221)
  t116 = (v4225 * v4221)
  t117 = (v4236 >> 0x3c)
  t118 = (v4245 >> 0x20)
  t119 = (v4247 >> (zext<64>(extract<7:0>(v4238)) & 0x3f))
  t120 = (v4261 ^ v4214)
  t121 = (v4254 ^ v4232)
  t122 = (v4270 * v4221)
  t123 = (v4277 ^ v4199)
  t124 = (v4288 ^ v4281)
  t125 = (v4290 | v4263)
  t126 = (v4306 ^ v4304)
  t127 = (v4308 * v4304)
  t128 = (v4319 >> 0x3c)
  t129 = (v4328 >> 0x20)
  t130 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
  t131 = (v4337 ^ v4315)
  t132 = (v4344 * v4304)
  t133 = (v4351 ^ v4199)
  t134 = (v4362 ^ v4355)
  t135 = (v4390 - v4382)
  t136 = (v4364 | v4297)
  t137 = concat(0x0, ((v4431 == 1) ? 0x1 : 0x0))
  t138 = (v2790 ^ v4435)
  t139 = (v4437 * v4435)
  t140 = (v4448 >> 0x3c)
  t141 = (v4457 >> 0x20)
  t142 = (v4459 >> (zext<64>(extract<7:0>(v4450)) & 0x3f))
  t143 = (v4466 ^ v4444)
  t144 = (v4480 * v4435)
  t145 = (v4487 ^ v4199)
  t146 = (v4498 - v3677)
  t147 = (v4532 + v4524)
  t148 = (v4382 + v4542)
  t149 = (v4571 + v4563)
  t150 = (v4619 - v4621)
  t151 = (v4700 + v4621)
  t152 = (v4829 ^ v2058)
  t153 = (v4860 - v4854)
  t154 = (v4941 - v4734)
  t155 = (v4943 + v4934)
  t156 = (v4959 + v4951)
  t157 = (v4973 - v4734)
  t158 = (v4734 + v4969)
  t159 = (v4975 - v4969)
  t160 = (v4648 | v3149)
  t161 = (v5045 * v5047)
  t162 = (v5061 * v5053)
  t163 = (v5067 - v5063)
  t164 = (v5053 - v5063)
  t165 = (v5491 * v5493)
  t166 = (v5493 - v5484)
  t167 = (v5038 * v5499)
  t168 = (v5495 - v5484)
  t169 = (v5507 + v5484)
  t170 = (v5511 - v5507)
  t171 = (v5499 - v5507)
  t172 = concat(extract<63:8>(v5565), 0x1)
  t173 = concat(extract<63:8>(v5565), 0x63)
  t174 = (v5644 - v5646)
  t175 = (v5670 - v5662)
  t176 = (v5680 + v5672)
  t177 = (v5694 - v5662)
  t178 = (v4491 - v5662)
  t179 = (v5740 + v5732)
  t180 = (v5662 + v4542)
  t181 = (v5774 + v5766)
  t182 = (v5809 * v5817)
  t183 = (v5832 + v5819)
  t184 = (v5819 - v5842)
  t185 = (v5856 + v5846)
  t186 = (v5817 * v5870)
  t187 = (v5870 + v5876)
  t188 = (v5906 + v5904)
  t189 = (v5872 + v4706)
  t190 = (v5920 + v5854)
  t191 = (v5960 + v5952)
  t192 = (v5962 + v4598)
  t193 = (v6154 * v6152)
  t194 = (v6160 >> 0x20)
  t195 = (v6169 >> 0x3c)
  t196 = (v6162 >> (zext<64>(extract<7:0>(v6171)) & 0x3f))
  t197 = (v6178 ^ v6156)
  t198 = (v6187 * v6152)
  t199 = (v6194 ^ v6150)
  t200 = (v6205 * v6198)
  t201 = -(v6207)
  t202 = (v6223 * v6198)
  t203 = -(v6225)
  t204 = (v6241 * v6198)
  t205 = -(v6243)
  t206 = (v6259 * v6198)
  t207 = (v6265 ^ v6150)
  t208 = (v6267 ^ v6261)
  t209 = (v6281 * v6198)
  t210 = (v6287 - v6283)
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
  t295 = extract<63:56>(v2898)
  t296 = extract<55:48>(v2898)
  t297 = extract<47:40>(v2898)
  t298 = extract<39:32>(v2898)
  t299 = extract<31:24>(v2898)
  t300 = extract<23:16>(v2898)
  t301 = extract<15:8>(v2898)
  t302 = (v3127 - v3134)
  t303 = (extract<31:0>(v3146) & extract<31:0>(v3074))
  t304 = extract<63:56>(v3149)
  t305 = extract<55:48>(v3149)
  t306 = extract<47:40>(v3149)
  t307 = extract<39:32>(v3149)
  t308 = extract<31:24>(v3148)
  t309 = extract<23:16>(v3148)
  t310 = extract<15:8>(v3148)
  t311 = extract<63:56>(v4027)
  t312 = extract<55:48>(v4027)
  t313 = extract<47:40>(v4027)
  t314 = extract<39:32>(v4027)
  t315 = extract<31:24>(v4027)
  t316 = extract<23:16>(v4027)
  t317 = extract<15:8>(v4027)
  t318 = extract<63:56>(v4598)
  t319 = extract<55:48>(v4598)
  t320 = extract<47:40>(v4598)
  t321 = extract<39:32>(v4598)
  t322 = extract<31:24>(v4598)
  t323 = extract<23:16>(v4598)
  t324 = extract<15:8>(v4598)
  t325 = extract<63:56>(v4721)
  t326 = extract<55:48>(v4721)
  t327 = extract<47:40>(v4721)
  t328 = extract<39:32>(v4721)
  t329 = extract<31:24>(v4721)
  t330 = extract<23:16>(v4721)
  t331 = extract<15:8>(v4721)
  t332 = extract<63:56>(v4736)
  t333 = extract<55:48>(v4736)
  t334 = extract<47:40>(v4736)
  t335 = extract<39:32>(v4736)
  t336 = extract<31:24>(v4736)
  t337 = extract<23:16>(v4736)
  t338 = extract<15:8>(v4736)
  t339 = extract<63:56>(v4749)
  t340 = extract<55:48>(v4749)
  t341 = extract<47:40>(v4749)
  t342 = extract<39:32>(v4749)
  t343 = extract<31:24>(v4749)
  t344 = extract<23:16>(v4749)
  t345 = extract<15:8>(v4749)
  t346 = extract<63:56>(v4606)
  t347 = extract<55:48>(v4606)
  t348 = extract<47:40>(v4606)
  t349 = extract<39:32>(v4606)
  t350 = extract<31:24>(v4606)
  t351 = extract<23:16>(v4606)
  t352 = extract<15:8>(v4606)
  t353 = extract<63:56>(v4773)
  t354 = extract<55:48>(v4773)
  t355 = extract<47:40>(v4773)
  t356 = extract<39:32>(v4773)
  t357 = extract<31:24>(v4773)
  t358 = extract<23:16>(v4773)
  t359 = extract<15:8>(v4773)
  t360 = extract<63:56>(v4913)
  t361 = extract<55:48>(v4913)
  t362 = extract<47:40>(v4913)
  t363 = extract<39:32>(v4913)
  t364 = extract<31:24>(v4913)
  t365 = extract<23:16>(v4913)
  t366 = extract<15:8>(v4913)
  t367 = extract<63:56>(v5003)
  t368 = extract<55:48>(v5003)
  t369 = extract<47:40>(v5003)
  t370 = extract<39:32>(v5003)
  t371 = extract<31:24>(v5003)
  t372 = extract<23:16>(v5003)
  t373 = extract<15:8>(v5003)
  t374 = extract<63:56>(v5389)
  t375 = extract<55:48>(v5389)
  t376 = extract<47:40>(v5389)
  t377 = extract<39:32>(v5389)
  t378 = extract<31:24>(v5389)
  t379 = extract<23:16>(v5389)
  t380 = extract<15:8>(v5389)
  t381 = extract<63:56>(v5402)
  t382 = extract<55:48>(v5402)
  t383 = extract<47:40>(v5402)
  t384 = extract<39:32>(v5402)
  t385 = extract<31:24>(v5402)
  t386 = extract<23:16>(v5402)
  t387 = extract<15:8>(v5402)
  t388 = extract<63:56>(v5123)
  t389 = extract<55:48>(v5123)
  t390 = extract<47:40>(v5123)
  t391 = extract<39:32>(v5123)
  t392 = extract<31:24>(v5123)
  t393 = extract<23:16>(v5123)
  t394 = extract<15:8>(v5123)
  t395 = extract<63:56>(v5565)
  t396 = extract<55:48>(v5565)
  t397 = extract<47:40>(v5565)
  t398 = extract<39:32>(v5565)
  t399 = extract<31:24>(v5565)
  t400 = extract<23:16>(v5565)
  t401 = extract<15:8>(v5565)
  t402 = extract<63:56>(v5788)
  t403 = extract<55:48>(v5788)
  t404 = extract<47:40>(v5788)
  t405 = extract<39:32>(v5788)
  t406 = extract<31:24>(v5788)
  t407 = extract<23:16>(v5788)
  t408 = extract<15:8>(v5788)
  t409 = extract<63:56>(v6026)
  t410 = extract<55:48>(v6026)
  t411 = extract<47:40>(v6026)
  t412 = extract<39:32>(v6026)
  t413 = extract<31:24>(v6026)
  t414 = extract<23:16>(v6026)
  t415 = extract<15:8>(v6026)
  t416 = extract<63:56>(v6030)
  t417 = extract<55:48>(v6030)
  t418 = extract<47:40>(v6030)
  t419 = extract<39:32>(v6030)
  t420 = extract<31:24>(v6030)
  t421 = extract<23:16>(v6030)
  t422 = extract<15:8>(v6030)
  t423 = extract<63:56>(v6046)
  t424 = extract<55:48>(v6046)
  t425 = extract<47:40>(v6046)
  t426 = extract<39:32>(v6046)
  t427 = extract<31:24>(v6046)
  t428 = extract<23:16>(v6046)
  t429 = extract<15:8>(v6046)
  t430 = extract<63:56>(v6004)
  t431 = extract<55:48>(v6004)
  t432 = extract<47:40>(v6004)
  t433 = extract<39:32>(v6004)
  t434 = extract<31:24>(v6004)
  t435 = extract<23:16>(v6004)
  t436 = extract<15:8>(v6004)
  t437 = extract<63:56>(v6038)
  t438 = extract<55:48>(v6038)
  t439 = extract<47:40>(v6038)
  t440 = extract<39:32>(v6038)
  t441 = extract<31:24>(v6038)
  t442 = extract<23:16>(v6038)
  t443 = extract<15:8>(v6038)
  t444 = extract<7:0>(v6283)
  t445 = (0x2 * extract<7:0>(v6283))
  t446 = (0x3 * extract<7:0>(v6283))
  t447 = (0x4 * extract<7:0>(v6283))
  t448 = (0x5 * extract<7:0>(v6283))
  t449 = (0x6 * extract<7:0>(v6283))
  t450 = (0x7 * extract<7:0>(v6283))
  t451 = (0x8 * extract<7:0>(v6283))
  t452 = (0x9 * extract<7:0>(v6283))
  t453 = (0xa * extract<7:0>(v6283))
  t454 = (0xb * extract<7:0>(v6283))
  t455 = (0xc * extract<7:0>(v6283))
  t456 = (0xd * extract<7:0>(v6283))
  t457 = (0xe * extract<7:0>(v6283))
  t458 = (0xf * extract<7:0>(v6283))
  t459 = (0x10 * extract<7:0>(v6283))
  t460 = (0x11 * extract<7:0>(v6283))
  t461 = (0x12 * extract<7:0>(v6283))
  t462 = (0x13 * extract<7:0>(v6283))
  t463 = (0x14 * extract<7:0>(v6283))
  t464 = (0x15 * extract<7:0>(v6283))
  t465 = (0x16 * extract<7:0>(v6283))
  t466 = (0x17 * extract<7:0>(v6283))
  t467 = (0x18 * extract<7:0>(v6283))
  t468 = (0x19 * extract<7:0>(v6283))
  t469 = (0x1a * extract<7:0>(v6283))
  t470 = (0x1b * extract<7:0>(v6283))
  t471 = (0x1c * extract<7:0>(v6283))
  t472 = (0x1d * extract<7:0>(v6283))
  t473 = (0x1e * extract<7:0>(v6283))
  t474 = (0x1f * extract<7:0>(v6283))
  t475 = (0x20 * extract<7:0>(v6283))
  t476 = (0x21 * extract<7:0>(v6283))
  t477 = (0x22 * extract<7:0>(v6283))
  t478 = (0x23 * extract<7:0>(v6283))
  t479 = (0x24 * extract<7:0>(v6283))
  t480 = (0x25 * extract<7:0>(v6283))
  t481 = (0x26 * extract<7:0>(v6283))
  t482 = (0x27 * extract<7:0>(v6283))
  t483 = (0x28 * extract<7:0>(v6283))
  t484 = (0x29 * extract<7:0>(v6283))
  t485 = (0x2a * extract<7:0>(v6283))
  t486 = (0x2b * extract<7:0>(v6283))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181209849: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810bbbf6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810bbbfb: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1810bbc03: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1810bbc15: mov rsi, rax
    rsi = v2790;

    // 0x1810bbc18: xor rsi, rdx
    rsi = t1;

    // 0x1810bbc1b: imul rsi, rdx
    rsi = t2;

    // 0x1810bbc1f: mov rcx, rsi
    rcx = v2807;

    // 0x1810bbc22: shr rcx, 0x3c
    rcx = t3;

    // 0x1810bbc26: mov rdi, rsi
    rdi = v2807;

    // 0x1810bbc29: shr rdi, 0x20
    rdi = t4;

    // 0x1810bbc2d: shr rdi, cl
    rdi = t5;

    // 0x1810bbc3a: mov r9, rax
    r9 = v2790;

    // 0x1810bbc3d: xor r9, r8
    r9 = t6;

    // 0x1810bbc40: imul r9, r8
    r9 = t7;

    // 0x1810bbc44: mov rcx, r9
    rcx = v2847;

    // 0x1810bbc47: shr rcx, 0x3c
    rcx = t8;

    // 0x1810bbc4b: mov r10, r9
    r10 = v2847;

    // 0x1810bbc4e: shr r10, 0x20
    r10 = t9;

    // 0x1810bbc52: shr r10, cl
    r10 = t10;

    // 0x1810bbc55: xor rdi, rsi
    rdi = t11;

    // 0x1810bbc58: imul rdi, rdx
    rdi = t12;

    // 0x1810bbc5c: xor r10, r9
    r10 = t13;

    // 0x1810bbc5f: imul r10, r8
    r10 = t14;

    // 0x1810bbc63: xor r10, rdi
    r10 = t15;

    // 0x1810bbc78: add rdx, r10
    rdx = t16;

    // 0x1810bbc85: mov r8, rax
    r8 = v2790;

    // 0x1810bbc88: xor r8, rsi
    r8 = t17;

    // 0x1810bbc8b: imul r8, rsi
    r8 = t18;

    // 0x1810bbc8f: mov rcx, r8
    rcx = v2937;

    // 0x1810bbc92: shr rcx, 0x3c
    rcx = t19;

    // 0x1810bbc96: mov r9, r8
    r9 = v2937;

    // 0x1810bbc99: shr r9, 0x20
    r9 = t20;

    // 0x1810bbc9d: shr r9, cl
    r9 = t21;

    // 0x1810bbca0: xor r9, r8
    r9 = t22;

    // 0x1810bbca3: imul r9, rsi
    r9 = t23;

    // 0x1810bbca7: xor r9, rdi
    r9 = t24;

    // 0x1810bbcb4: xor r8, r9
    r8 = t25;

    // 0x1810bbcc1: mov r10, rax
    r10 = v2790;

    // 0x1810bbcc4: xor r10, r9
    r10 = t26;

    // 0x1810bbcc7: imul r10, r9
    r10 = t27;

    // 0x1810bbccb: mov rcx, r10
    rcx = v3004;

    // 0x1810bbcce: shr rcx, 0x3c
    rcx = t28;

    // 0x1810bbcd2: mov r11, r10
    r11 = v3004;

    // 0x1810bbcd5: shr r11, 0x20
    r11 = t29;

    // 0x1810bbcd9: shr r11, cl
    r11 = t30;

    // 0x1810bbcdc: xor r11, r10
    r11 = t31;

    // 0x1810bbcdf: imul r11, r9
    r11 = t32;

    // 0x1810bbce3: xor r11, rdi
    r11 = t33;

    // 0x1810bbcf0: xor rcx, r11
    rcx = t34;

    // 0x1810bbcf5: or rcx, r8
    rcx = t35;

    // 0x1810bbcf8: sete bl
    rbx = t36;

    // 0x1810bbd05: mov r9, rax
    r9 = v2790;

    // 0x1810bbd08: xor r9, r8
    r9 = t37;

    // 0x1810bbd0b: imul r9, r8
    r9 = t38;

    // 0x1810bbd0f: mov rcx, r9
    rcx = v3087;

    // 0x1810bbd12: shr rcx, 0x3c
    rcx = t39;

    // 0x1810bbd16: mov r10, r9
    r10 = v3087;

    // 0x1810bbd19: shr r10, 0x20
    r10 = t40;

    // 0x1810bbd1d: shr r10, cl
    r10 = t41;

    // 0x1810bbd20: xor r10, r9
    r10 = t42;

    // 0x1810bbd23: imul r10, r8
    r10 = t43;

    // 0x1810bbd27: xor r10, rdi
    r10 = t44;

    // 0x1810bbd3c: sete cl
    rcx = t45;

    // 0x1810bbd3f: and ecx, ebx
    rcx = t46;

    // 0x1810bbd46: imul rdx, rcx
    rdx = t47;

    // 0x1810bbd61: mov r15, rcx
    r15 = v3192;

    // 0x1810bbd73: mov r10, r13
    r10 = v2792;

    // 0x1810bbd76: xor r10, r9
    r10 = v3212;

    // 0x1810bbd7d: mov rcx, r10
    rcx = v3223;

    // 0x1810bbd84: mov r8, r10
    r8 = v3223;

    // 0x1810bbd98: sub rdi, rdx
    rdi = t48;

    // 0x1810bbdac: mov r11, r13
    r11 = v2792;

    // 0x1810bbdaf: xor r11, r9
    r11 = v3273;

    // 0x1810bbdb6: mov rcx, r11
    rcx = v3284;

    // 0x1810bbdbd: mov r10, r11
    r10 = v3284;

    // 0x1810bbdde: mov r8, r13
    r8 = v2792;

    // 0x1810bbde1: xor r8, rsi
    r8 = v2926;

    // 0x1810bbde8: mov rcx, r8
    rcx = v3349;

    // 0x1810bbdef: mov r11, r8
    r11 = v3349;

    // 0x1810bbdf9: imul rdi, r15
    rdi = v3254;

    // 0x1810bbe25: mov r9, r13
    r9 = v2792;

    // 0x1810bbe30: xor r9, r8
    r9 = v3418;

    // 0x1810bbe37: mov rcx, r9
    rcx = v3440;

    // 0x1810bbe3e: mov r11, r9
    r11 = v3440;

    // 0x1810bbe70: mov r11, rsi
    r11 = v3510;

    // 0x1810bbe82: mov r8, r13
    r8 = v2792;

    // 0x1810bbe85: xor r8, rsi
    r8 = v3530;

    // 0x1810bbe8c: mov rcx, r8
    rcx = v3541;

    // 0x1810bbe93: mov r9, r8
    r9 = v3541;

    // 0x1810bbea7: add rdi, rdx
    rdi = t49;

    // 0x1810bbeaa: sub r9, rdi
    r9 = t50;

    // 0x1810bbeb7: add rdx, r9
    rdx = t51;

    // 0x1810bbeda: mov r8, rax
    r8 = v2790;

    // 0x1810bbedd: xor r8, rsi
    r8 = t52;

    // 0x1810bbee0: imul r8, rsi
    r8 = t53;

    // 0x1810bbee4: mov rcx, r8
    rcx = v3648;

    // 0x1810bbee7: shr rcx, 0x3c
    rcx = t54;

    // 0x1810bbeeb: mov r10, r8
    r10 = v3648;

    // 0x1810bbeee: shr r10, 0x20
    r10 = t55;

    // 0x1810bbef2: shr r10, cl
    r10 = t56;

    // 0x1810bbef5: add rdx, rdi
    rdx = v3588;

    // 0x1810bbef8: xor r10, r8
    r10 = t57;

    // 0x1810bbefb: imul r10, rsi
    r10 = t58;

    // 0x1810bbf09: mov rdi, rax
    rdi = v2790;

    // 0x1810bbf0c: xor rdi, rsi
    rdi = t59;

    // 0x1810bbf0f: imul rdi, rsi
    rdi = t60;

    // 0x1810bbf13: mov rcx, rdi
    rcx = v3707;

    // 0x1810bbf16: shr rcx, 0x3c
    rcx = t61;

    // 0x1810bbf1a: mov r8, rdi
    r8 = v3707;

    // 0x1810bbf1d: shr r8, 0x20
    r8 = t62;

    // 0x1810bbf21: shr r8, cl
    r8 = t63;

    // 0x1810bbf24: xor r8, rdi
    r8 = t64;

    // 0x1810bbf27: imul r8, rsi
    r8 = t65;

    // 0x1810bbf2b: xor r8, r10
    r8 = t66;

    // 0x1810bbf38: xor rsi, r8
    rsi = t67;

    // 0x1810bbf45: mov r9, rax
    r9 = v2790;

    // 0x1810bbf48: xor r9, r8
    r9 = t68;

    // 0x1810bbf4b: imul r9, r8
    r9 = t69;

    // 0x1810bbf4f: mov rcx, r9
    rcx = v3774;

    // 0x1810bbf52: shr rcx, 0x3c
    rcx = t70;

    // 0x1810bbf56: mov rdi, r9
    rdi = v3774;

    // 0x1810bbf59: shr rdi, 0x20
    rdi = t71;

    // 0x1810bbf5d: shr rdi, cl
    rdi = t72;

    // 0x1810bbf60: xor rdi, r9
    rdi = t73;

    // 0x1810bbf63: imul rdi, r8
    rdi = t74;

    // 0x1810bbf67: xor rdi, r10
    rdi = t75;

    // 0x1810bbf74: mov r9, rax
    r9 = v2790;

    // 0x1810bbf77: xor r9, r8
    r9 = t76;

    // 0x1810bbf7a: imul r9, r8
    r9 = t77;

    // 0x1810bbf7e: mov rcx, r9
    rcx = v3832;

    // 0x1810bbf81: shr rcx, 0x3c
    rcx = t78;

    // 0x1810bbf85: mov r11, r9
    r11 = v3832;

    // 0x1810bbf88: shr r11, 0x20
    r11 = t79;

    // 0x1810bbf8c: shr r11, cl
    r11 = t80;

    // 0x1810bbf99: xor rcx, rdi
    rcx = t81;

    // 0x1810bbf9c: or rcx, rsi
    rcx = t82;

    // 0x1810bbf9f: xor r11, r9
    r11 = t83;

    // 0x1810bbfb0: imul r11, r8
    r11 = t84;

    // 0x1810bbfb4: xor r11, r10
    r11 = t85;

    // 0x1810bbfc1: xor rdi, r11
    rdi = t86;

    // 0x1810bbfce: sub rsi, rdx
    rsi = t87;

    // 0x1810bbfd8: or rdi, rcx
    rdi = t88;

    // 0x1810bbfdb: sete r8b
    r8 = t89;

    // 0x1810bbfdf: mov r9, r8
    r9 = v3954;

    // 0x1810bbfec: mov r8, rax
    r8 = v2790;

    // 0x1810bbfef: xor r8, rdi
    r8 = t90;

    // 0x1810bbff2: imul r8, rdi
    r8 = t91;

    // 0x1810bbff6: mov rcx, r8
    rcx = v3969;

    // 0x1810bbff9: shr rcx, 0x3c
    rcx = t92;

    // 0x1810bbffd: mov r11, r8
    r11 = v3969;

    // 0x1810bc000: shr r11, 0x20
    r11 = t93;

    // 0x1810bc004: shr r11, cl
    r11 = t94;

    // 0x1810bc00f: xor r11, r8
    r11 = t95;

    // 0x1810bc012: imul r11, rdi
    r11 = t96;

    // 0x1810bc016: xor r11, r10
    r11 = t97;

    // 0x1810bc021: mov rcx, r11
    rcx = v4027;

    // 0x1810bc024: sub rcx, rdx
    rcx = t98;

    // 0x1810bc027: sub rcx, rsi
    rcx = v4047;

    // 0x1810bc034: add rdi, rcx
    rdi = t99;

    // 0x1810bc045: mov r13, r14
    r13 = v2794;

    // 0x1810bc06e: mov r9, rax
    r9 = v2790;

    // 0x1810bc071: xor r9, r8
    r9 = t100;

    // 0x1810bc074: imul r9, r8
    r9 = t101;

    // 0x1810bc078: mov rcx, r9
    rcx = v4123;

    // 0x1810bc07b: shr rcx, 0x3c
    rcx = t102;

    // 0x1810bc07f: mov r11, r9
    r11 = v4123;

    // 0x1810bc082: shr r11, 0x20
    r11 = t103;

    // 0x1810bc086: shr r11, cl
    r11 = t104;

    // 0x1810bc089: xor r11, r9
    r11 = t105;

    // 0x1810bc096: mov r10, rax
    r10 = v2790;

    // 0x1810bc099: xor r10, r9
    r10 = t106;

    // 0x1810bc09c: imul r10, r9
    r10 = t107;

    // 0x1810bc0a0: mov rcx, r10
    rcx = v4170;

    // 0x1810bc0a3: shr rcx, 0x3c
    rcx = t108;

    // 0x1810bc0a7: mov rbx, r10
    rbx = v4170;

    // 0x1810bc0aa: shr rbx, 0x20
    rbx = t109;

    // 0x1810bc0ae: shr rbx, cl
    rbx = t110;

    // 0x1810bc0b1: imul r11, r8
    r11 = t111;

    // 0x1810bc0b5: xor rbx, r10
    rbx = t112;

    // 0x1810bc0b8: imul rbx, r9
    rbx = t113;

    // 0x1810bc0bc: xor rbx, r11
    rbx = t114;

    // 0x1810bc0c9: mov r9, rax
    r9 = v2790;

    // 0x1810bc0cc: xor r9, r8
    r9 = t115;

    // 0x1810bc0cf: imul r9, r8
    r9 = t116;

    // 0x1810bc0d3: mov rcx, r9
    rcx = v4232;

    // 0x1810bc0d6: shr rcx, 0x3c
    rcx = t117;

    // 0x1810bc0da: mov r14, r9
    r14 = v4232;

    // 0x1810bc0dd: shr r14, 0x20
    r14 = t118;

    // 0x1810bc0e1: shr r14, cl
    r14 = t119;

    // 0x1810bc0ee: xor rcx, rbx
    rcx = t120;

    // 0x1810bc0f1: xor r14, r9
    r14 = t121;

    // 0x1810bc0f4: imul r14, r8
    r14 = t122;

    // 0x1810bc0f8: xor r14, r11
    r14 = t123;

    // 0x1810bc105: xor r10, r14
    r10 = t124;

    // 0x1810bc108: or r10, rcx
    r10 = t125;

    // 0x1810bc115: mov r9, rax
    r9 = v2790;

    // 0x1810bc118: xor r9, r8
    r9 = t126;

    // 0x1810bc11b: imul r9, r8
    r9 = t127;

    // 0x1810bc11f: mov rcx, r9
    rcx = v4315;

    // 0x1810bc122: shr rcx, 0x3c
    rcx = t128;

    // 0x1810bc126: mov rbx, r9
    rbx = v4315;

    // 0x1810bc129: shr rbx, 0x20
    rbx = t129;

    // 0x1810bc12d: shr rbx, cl
    rbx = t130;

    // 0x1810bc130: xor rbx, r9
    rbx = t131;

    // 0x1810bc133: imul rbx, r8
    rbx = t132;

    // 0x1810bc137: xor rbx, r11
    rbx = t133;

    // 0x1810bc144: xor rcx, rbx
    rcx = t134;

    // 0x1810bc151: add r8, rdx
    r8 = v3677;

    // 0x1810bc15e: sub r9, r8
    r9 = t135;

    // 0x1810bc168: mov r14, rbx
    r14 = v4400;

    // 0x1810bc172: or rcx, r10
    rcx = t136;

    // 0x1810bc175: sete bl
    rbx = t137;

    // 0x1810bc182: xor rax, r10
    rax = t138;

    // 0x1810bc185: imul rax, r10
    rax = t139;

    // 0x1810bc189: mov rcx, rax
    rcx = v4444;

    // 0x1810bc18c: shr rcx, 0x3c
    rcx = t140;

    // 0x1810bc190: mov rbp, rax
    rbp = v4444;

    // 0x1810bc193: shr rbp, 0x20
    rbp = t141;

    // 0x1810bc197: shr rbp, cl
    rbp = t142;

    // 0x1810bc19d: xor rbp, rax
    rbp = t143;

    // 0x1810bc1a0: imul rbp, r10
    rbp = t144;

    // 0x1810bc1a4: xor rbp, r11
    rbp = t145;

    // 0x1810bc1a7: mov rax, rbp
    rax = v4491;

    // 0x1810bc1aa: sub rax, rdx
    rax = t146;

    // 0x1810bc1ad: sub rax, rsi
    rax = v4500;

    // 0x1810bc1b0: sub rax, rdi
    rax = v4508;

    // 0x1810bc1b3: sub rax, r9
    rax = v4516;

    // 0x1810bc1c0: add rcx, rax
    rcx = t147;

    // 0x1810bc1c3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810bc1cf: add r8, rax
    r8 = t148;

    // 0x1810bc1d2: add r8, r9
    r8 = v4555;

    // 0x1810bc1df: add rax, r8
    rax = t149;

    // 0x1810bc1e2: mov rsi, r15
    rsi = v4473;

    // 0x1810bc1ee: add rax, rcx
    rax = v4573;

    // 0x1810bc1f1: mov r10, rax
    r10 = v4598;

    // 0x1810bc1fc: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1810bc209: sub rax, r11
    rax = t150;

    // 0x1810bc211: mov rdi, qword ptr [rsp + 0x40]
    rdi = v3192;

    // 0x1810bc216: mov r15, rdi
    r15 = v4642;

    // 0x1810bc219: mov r8, qword ptr [rsp + 0x28]
    r8 = v3893;

    // 0x1810bc21e: or r15, r8
    r15 = v4644;

    // 0x1810bc221: mov r9, qword ptr [rsp + 0x18]
    r9 = v3998;

    // 0x1810bc226: or r9, r14
    r9 = v4406;

    // 0x1810bc229: mov rdx, r15
    rdx = v4648;

    // 0x1810bc22c: or rdx, rsi
    rdx = v4664;

    // 0x1810bc22f: or rdx, r9
    rdx = v4666;

    // 0x1810bc23a: mov rbx, qword ptr [rsp + 0x38]
    rbx = v3510;

    // 0x1810bc23f: or rdx, rbx
    rdx = v4673;

    // 0x1810bc242: imul rdx, rax
    rdx = v4623;

    // 0x1810bc246: mov rsi, r12
    rsi = v2673;

    // 0x1810bc249: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x1810bc253: mov r12, qword ptr [r12 + 0x78]
    r12 = v2048;

    // 0x1810bc258: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x1810bc264: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x1810bc26b: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x1810bc277: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x1810bc286: add rdx, r11
    rdx = t151;

    // 0x1810bc28d: mov rax, rsi
    rax = v4704;

    // 0x1810bc29f: mov r11, r13
    r11 = v4079;

    // 0x1810bc2b7: xor rsi, qword ptr [rax + 0x120]
    rsi = t152;

    // 0x1810bc2be: mov r10, qword ptr [rsp + 0x98]
    r10 = v2792;

    // 0x1810bc2c6: sub rsi, r10
    rsi = v4837;

    // 0x1810bc2c9: imul rsi, rdi
    rsi = v4846;

    // 0x1810bc2cd: mov rax, rdi
    rax = v4642;

    // 0x1810bc2d0: sub r12, r10
    r12 = v4719;

    // 0x1810bc2d3: sub r12, rsi
    r12 = t153;

    // 0x1810bc2d6: add rsi, r10
    rsi = v4854;

    // 0x1810bc2d9: mov rdx, r8
    rdx = v4646;

    // 0x1810bc2dc: mov r13, qword ptr [rsp + 0x20]
    r13 = v4473;

    // 0x1810bc2e1: or rdx, r13
    rdx = v4886;

    // 0x1810bc2e4: or rdx, r9
    rdx = v4657;

    // 0x1810bc2e7: or rdx, rbx
    rdx = v4691;

    // 0x1810bc2ee: add r12, rsi
    r12 = v4876;

    // 0x1810bc303: mov rdi, r14
    rdi = v4706;

    // 0x1810bc306: sub rdi, rcx
    rdi = t154;

    // 0x1810bc309: add rdi, rsi
    rdi = t155;

    // 0x1810bc316: add rsi, rdi
    rsi = t156;

    // 0x1810bc319: imul rsi, rax
    rsi = v4961;

    // 0x1810bc31d: mov rax, qword ptr [rsp + 0x10]
    rax = v4721;

    // 0x1810bc322: sub rax, rcx
    rax = t157;

    // 0x1810bc325: add rcx, rsi
    rcx = t158;

    // 0x1810bc328: sub rax, rsi
    rax = t159;

    // 0x1810bc32f: add rax, rcx
    rax = v4983;

    // 0x1810bc337: mov rcx, rbx
    rcx = v4691;

    // 0x1810bc33a: or rcx, qword ptr [rsp + 0x18]
    rcx = v3998;

    // 0x1810bc33f: or r15, qword ptr [rsp + 0x48]
    r15 = t160;

    // 0x1810bc344: or r15, rcx
    r15 = v5031;

    // 0x1810bc351: mov rsi, qword ptr [rsp + 0x50]
    rsi = v4736;

    // 0x1810bc356: imul rcx, rsi
    rcx = t161;

    // 0x1810bc35a: sub rsi, r10
    rsi = v5047;

    // 0x1810bc35d: mov rax, r15
    rax = v5038;

    // 0x1810bc360: imul rax, rsi
    rax = t162;

    // 0x1810bc364: sub rcx, r10
    rcx = v5049;

    // 0x1810bc367: sub rcx, rax
    rcx = t163;

    // 0x1810bc36a: sub rsi, rax
    rsi = t164;

    // 0x1810bc36d: add rax, r10
    rax = v5063;

    // 0x1810bc376: add rax, rcx
    rax = v5091;

    // 0x1810bc379: sub rsi, rcx
    rsi = v5083;

    // 0x1810bc380: add rsi, rax
    rsi = v5103;

    // 0x1810bc38d: mov r8, qword ptr [rsp + 8]
    r8 = v4621;

    // 0x1810bc399: mov rcx, r8
    rcx = v5142;

    // 0x1810bc3a0: mov rdx, r10
    rdx = v4844;

    // 0x1810bc3cb: mov rax, r10
    rax = v4844;

    // 0x1810bc414: mov rax, qword ptr [rsp + 8]
    rax = v4621;

    // 0x1810bc423: mov r12, qword ptr [rsp + 0x58]
    r12 = v4704;

    // 0x1810bc428: mov r8, qword ptr [rsp + 0x60]
    r8 = v4913;

    // 0x1810bc432: mov r8, qword ptr [rsp + 0x10]
    r8 = v5003;

    // 0x1810bc467: btr rdi, 0x3f
    rdi = v5349;

    // 0x1810bc46c: or rdi, rax
    rdi = v5482;

    // 0x1810bc479: mov rcx, qword ptr [rsp + 0x70]
    rcx = v4749;

    // 0x1810bc47e: imul rax, rcx
    rax = t165;

    // 0x1810bc482: sub rcx, rdi
    rcx = t166;

    // 0x1810bc485: imul r15, rcx
    r15 = t167;

    // 0x1810bc489: sub rax, rdi
    rax = t168;

    // 0x1810bc48c: lea rdx, [r15 + rdi]
    rdx = t169;

    // 0x1810bc490: sub rax, r15
    rax = t170;

    // 0x1810bc493: sub rcx, r15
    rcx = t171;

    // 0x1810bc496: mov rdi, qword ptr [rsp + 0x30]
    rdi = v4400;

    // 0x1810bc49f: add rdx, rax
    rdx = v5519;

    // 0x1810bc4a2: sub rcx, rax
    rcx = v5529;

    // 0x1810bc4a5: mov r9, qword ptr [rsp + 0x20]
    r9 = v4473;

    // 0x1810bc4ae: add rcx, rdx
    rcx = v5543;

    // 0x1810bc4b9: mov rax, qword ptr [rsp + 0x68]
    rax = v4079;

    // 0x1810bc4c0: mov cl, byte ptr [rsp + 7]
    rcx = t172;

    // 0x1810bc4c4: or cl, al
    rcx = t173;

    // 0x1810bc4cc: or rax, r9
    rax = v5599;

    // 0x1810bc4d9: imul rcx, rax
    rcx = v5613;

    // 0x1810bc4ea: imul rax, qword ptr [rsp + 8]
    rax = v4621;

    // 0x1810bc502: mov rcx, qword ptr [rsp + 0xa8]
    rcx = v2898;

    // 0x1810bc50a: sub rax, rcx
    rax = t174;

    // 0x1810bc50d: mov r8, qword ptr [rsp + 0x28]
    r8 = v3893;

    // 0x1810bc516: add rax, rcx
    rax = v5646;

    // 0x1810bc519: mov rdx, qword ptr [rsp + 0xa0]
    rdx = v4027;

    // 0x1810bc521: sub rdx, rax
    rdx = t175;

    // 0x1810bc52e: add rcx, rdx
    rcx = t176;

    // 0x1810bc541: sub rsi, rax
    rsi = t177;

    // 0x1810bc544: sub rsi, rcx
    rsi = v5696;

    // 0x1810bc54b: sub rbp, rax
    rbp = t178;

    // 0x1810bc54e: sub rbp, rcx
    rbp = v5716;

    // 0x1810bc551: sub rbp, rsi
    rbp = v5724;

    // 0x1810bc55e: add rdx, rbp
    rdx = t179;

    // 0x1810bc561: add rax, qword ptr [rsp + 0x88]
    rax = t180;

    // 0x1810bc569: add rax, rcx
    rax = v5750;

    // 0x1810bc56c: add rax, rsi
    rax = v5758;

    // 0x1810bc579: add rcx, rax
    rcx = t181;

    // 0x1810bc580: add rcx, rdx
    rcx = v5776;

    // 0x1810bc59c: mov rdx, qword ptr [rsp + 0x48]
    rdx = v3149;

    // 0x1810bc5a1: imul rsi, rdx
    rsi = t182;

    // 0x1810bc5a5: mov rcx, qword ptr [rsp + 0x38]
    rcx = v3510;

    // 0x1810bc5aa: or rcx, qword ptr [rsp + 0x40]
    rcx = v3192;

    // 0x1810bc5b9: add rax, rsi
    rax = t183;

    // 0x1810bc5bc: imul rcx, rax
    rcx = v5834;

    // 0x1810bc5c0: sub rsi, rcx
    rsi = t184;

    // 0x1810bc5c3: mov rdi, rcx
    rdi = v5842;

    // 0x1810bc5d0: add rax, rsi
    rax = t185;

    // 0x1810bc5e1: imul rdx, rcx
    rdx = t186;

    // 0x1810bc5e5: sub rsi, rax
    rsi = v5846;

    // 0x1810bc5e8: add rcx, rsi
    rcx = t187;

    // 0x1810bc5f4: sub rsi, rcx
    rsi = v5876;

    // 0x1810bc5f7: mov r8, rsi
    r8 = v5896;

    // 0x1810bc604: add rsi, r8
    rsi = t188;

    // 0x1810bc60b: add rdx, qword ptr [rsp + 0x78]
    rdx = t189;

    // 0x1810bc610: add rdx, rdi
    rdx = t190;

    // 0x1810bc613: add rdx, rax
    rdx = v5928;

    // 0x1810bc616: add rdx, rcx
    rdx = v5936;

    // 0x1810bc619: add rdx, rsi
    rdx = v5944;

    // 0x1810bc626: add rax, rdx
    rax = t191;

    // 0x1810bc629: add rax, qword ptr [rsp + 0x90]
    rax = t192;

    // 0x1810bc638: pop rbp
    rbp = v2057;

    // 0x1803ca0b3: mov rsp, r12
    rsp = v5387;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4773;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5389;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5402;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5123;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5565;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5629;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800e62b9: mov rdi, rcx
    rdi = v6018;

    // 0x1800e62c6: mov r8, rcx
    r8 = v6018;

    // 0x1800e62c9: imul r8, rax
    r8 = t193;

    // 0x1800e62cd: mov r14, r8
    r14 = v6156;

    // 0x1800e62d0: shr r14, 0x20
    r14 = t194;

    // 0x1800e62d4: mov rcx, r8
    rcx = v6156;

    // 0x1800e62d7: shr rcx, 0x3c
    rcx = t195;

    // 0x1800e62db: shr r14, cl
    r14 = t196;

    // 0x1800e62de: mov rsi, rdx
    rsi = v6020;

    // 0x1800e62e1: xor r14, r8
    r14 = t197;

    // 0x1800e62e4: imul r14, rax
    r14 = t198;

    // 0x1800e62e8: xor r14, rdi
    r14 = t199;

    // 0x1800e62f5: imul rax, r14
    rax = t200;

    // 0x1800e6300: neg rax
    rax = t201;

    // 0x1800e6303: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e6311: imul rax, r14
    rax = t202;

    // 0x1800e631c: neg rax
    rax = t203;

    // 0x1800e631f: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e632d: imul rax, r14
    rax = t204;

    // 0x1800e6338: neg rax
    rax = t205;

    // 0x1800e633b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e6349: imul rax, r14
    rax = t206;

    // 0x1800e6357: xor r8, rdi
    r8 = t207;

    // 0x1800e635a: xor r8, rax
    r8 = t208;

    // 0x1800e6367: imul rax, r14
    rax = t209;

    // 0x1800e6372: sub r9, rax
    r9 = t210;

    // 0x1800e6375: call r9
    rsp = 0x7fff001fefa8;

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
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180401a47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18120985a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18120986b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810bbbee: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810bbc66: mov qword ptr [rsp + 0xa8], r10
    *(uint8_t*)0x7fff001fee2f = t295;
    *(uint8_t*)0x7fff001fee2e = t296;
    *(uint8_t*)0x7fff001fee2d = t297;
    *(uint8_t*)0x7fff001fee2c = t298;
    *(uint8_t*)0x7fff001fee2b = t299;
    *(uint8_t*)0x7fff001fee2a = t300;
    *(uint8_t*)0x7fff001fee29 = t301;
    *(uint64_t*)0x7fff001fee28 = v2898;

    // 0x1810bbd34: cmp r10, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x1810bbd3f: and ecx, ebx
    *(bytes<0>*)<sym> = t303;

    // 0x1810bbd41: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fedcf = t304;
    *(uint8_t*)0x7fff001fedce = t305;
    *(uint8_t*)0x7fff001fedcd = t306;
    *(uint8_t*)0x7fff001fedcc = t307;
    *(uint8_t*)0x7fff001fedcb = t308;
    *(uint8_t*)0x7fff001fedca = t309;
    *(uint8_t*)0x7fff001fedc9 = t310;
    *(uint64_t*)0x7fff001fedc8 = v3149;

    // 0x1810bbd56: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x247320bfbd98ec50;

    // 0x1810bbd64: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3192;

    // 0x1810bbe28: mov qword ptr [rsp + 0x98], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1810bbe5f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb30d08840823ddd;

    // 0x1810bbe73: mov qword ptr [rsp + 0x38], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3510;

    // 0x1810bbeca: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb1ac4483303d176;

    // 0x1810bbfab: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3893;

    // 0x1810bc00a: mov qword ptr [rsp + 0x18], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3998;

    // 0x1810bc019: mov qword ptr [rsp + 0xa0], r11
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
    *(uint64_t*)0x7fff001fee20 = v4027;

    // 0x1810bc048: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa7848489c847b023;

    // 0x1810bc04b: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed87 = 0x1;

    // 0x1810bc05d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa7848489c847b024;

    // 0x1810bc16b: mov qword ptr [rsp + 0x30], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4400;

    // 0x1810bc1c7: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fee0f = 0x28;
    *(uint8_t*)0x7fff001fee0e = 0x5d;
    *(uint8_t*)0x7fff001fee0d = 0xaf;
    *(uint8_t*)0x7fff001fee0c = 0x9e;
    *(uint8_t*)0x7fff001fee0b = 0x36;
    *(uint8_t*)0x7fff001fee0a = 0x3b;
    *(uint8_t*)0x7fff001fee09 = 0xd3;
    *(uint64_t*)0x7fff001fee08 = v4542;

    // 0x1810bc1e5: mov qword ptr [rsp + 0x20], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4473;

    // 0x1810bc1f4: mov qword ptr [rsp + 0x90], rax
    *(uint8_t*)0x7fff001fee17 = t318;
    *(uint8_t*)0x7fff001fee16 = t319;
    *(uint8_t*)0x7fff001fee15 = t320;
    *(uint8_t*)0x7fff001fee14 = t321;
    *(uint8_t*)0x7fff001fee13 = t322;
    *(uint8_t*)0x7fff001fee12 = t323;
    *(uint8_t*)0x7fff001fee11 = t324;
    *(uint64_t*)0x7fff001fee10 = v4598;

    // 0x1810bc20c: mov qword ptr [rsp + 8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4621;

    // 0x1810bc232: mov qword ptr [rsp + 0x80], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4657;

    // 0x1810bc24e: mov qword ptr [rsp + 0x78], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v4706;

    // 0x1810bc25f: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed97 = t325;
    *(uint8_t*)0x7fff001fed96 = t326;
    *(uint8_t*)0x7fff001fed95 = t327;
    *(uint8_t*)0x7fff001fed94 = t328;
    *(uint8_t*)0x7fff001fed93 = t329;
    *(uint8_t*)0x7fff001fed92 = t330;
    *(uint8_t*)0x7fff001fed91 = t331;
    *(uint64_t*)0x7fff001fed90 = v4721;

    // 0x1810bc272: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fedd7 = t332;
    *(uint8_t*)0x7fff001fedd6 = t333;
    *(uint8_t*)0x7fff001fedd5 = t334;
    *(uint8_t*)0x7fff001fedd4 = t335;
    *(uint8_t*)0x7fff001fedd3 = t336;
    *(uint8_t*)0x7fff001fedd2 = t337;
    *(uint8_t*)0x7fff001fedd1 = t338;
    *(uint64_t*)0x7fff001fedd0 = v4736;

    // 0x1810bc27e: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fedf7 = t339;
    *(uint8_t*)0x7fff001fedf6 = t340;
    *(uint8_t*)0x7fff001fedf5 = t341;
    *(uint8_t*)0x7fff001fedf4 = t342;
    *(uint8_t*)0x7fff001fedf3 = t343;
    *(uint8_t*)0x7fff001fedf2 = t344;
    *(uint8_t*)0x7fff001fedf1 = t345;
    *(uint64_t*)0x7fff001fedf0 = v4749;

    // 0x1810bc283: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = t346;
    *(uint8_t*)0x7fff001fee46 = t347;
    *(uint8_t*)0x7fff001fee45 = t348;
    *(uint8_t*)0x7fff001fee44 = t349;
    *(uint8_t*)0x7fff001fee43 = t350;
    *(uint8_t*)0x7fff001fee42 = t351;
    *(uint8_t*)0x7fff001fee41 = t352;
    *(uint64_t*)0x7fff001fee40 = v4606;

    // 0x1810bc289: mov qword ptr [rsi + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t353;
    *(uint8_t*)0x7fff001fee7e = t354;
    *(uint8_t*)0x7fff001fee7d = t355;
    *(uint8_t*)0x7fff001fee7c = t356;
    *(uint8_t*)0x7fff001fee7b = t357;
    *(uint8_t*)0x7fff001fee7a = t358;
    *(uint8_t*)0x7fff001fee79 = t359;
    *(uint64_t*)0x7fff001fee78 = v4773;

    // 0x1810bc290: mov qword ptr [rsp + 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v4704;

    // 0x1810bc2a2: mov qword ptr [rsp + 0x68], r13
    *(uint8_t*)0x7fff001fedef = 0x8c;
    *(uint8_t*)0x7fff001fedee = 0x40;
    *(uint8_t*)0x7fff001feded = 0x6d;
    *(uint8_t*)0x7fff001fedec = 0x71;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0x4a;
    *(uint8_t*)0x7fff001fede9 = 0x47;
    *(uint64_t*)0x7fff001fede8 = v4079;

    // 0x1810bc2f1: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fede7 = t360;
    *(uint8_t*)0x7fff001fede6 = t361;
    *(uint8_t*)0x7fff001fede5 = t362;
    *(uint8_t*)0x7fff001fede4 = t363;
    *(uint8_t*)0x7fff001fede3 = t364;
    *(uint8_t*)0x7fff001fede2 = t365;
    *(uint8_t*)0x7fff001fede1 = t366;
    *(uint64_t*)0x7fff001fede0 = v4913;

    // 0x1810bc332: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed97 = t367;
    *(uint8_t*)0x7fff001fed96 = t368;
    *(uint8_t*)0x7fff001fed95 = t369;
    *(uint8_t*)0x7fff001fed94 = t370;
    *(uint8_t*)0x7fff001fed93 = t371;
    *(uint8_t*)0x7fff001fed92 = t372;
    *(uint8_t*)0x7fff001fed91 = t373;
    *(uint64_t*)0x7fff001fed90 = v5003;

    // 0x1810bc3b0: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1810bc3db: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bc3e4: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810bc420: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0xffffffe8;

    // 0x1810bc42d: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t374;
    *(uint8_t*)0x7fff001feebe = t375;
    *(uint8_t*)0x7fff001feebd = t376;
    *(uint8_t*)0x7fff001feebc = t377;
    *(uint8_t*)0x7fff001feebb = t378;
    *(uint8_t*)0x7fff001feeba = t379;
    *(uint8_t*)0x7fff001feeb9 = t380;
    *(uint64_t*)0x7fff001feeb8 = v5389;

    // 0x1810bc437: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t381;
    *(uint8_t*)0x7fff001feec6 = t382;
    *(uint8_t*)0x7fff001feec5 = t383;
    *(uint8_t*)0x7fff001feec4 = t384;
    *(uint8_t*)0x7fff001feec3 = t385;
    *(uint8_t*)0x7fff001feec2 = t386;
    *(uint8_t*)0x7fff001feec1 = t387;
    *(uint64_t*)0x7fff001feec0 = v5402;

    // 0x1810bc43f: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t388;
    *(uint8_t*)0x7fff001feefe = t389;
    *(uint8_t*)0x7fff001feefd = t390;
    *(uint8_t*)0x7fff001feefc = t391;
    *(uint8_t*)0x7fff001feefb = t392;
    *(uint8_t*)0x7fff001feefa = t393;
    *(uint8_t*)0x7fff001feef9 = t394;
    *(uint64_t*)0x7fff001feef8 = v5123;

    // 0x1810bc450: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x18;

    // 0x1810bc4b1: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t395;
    *(uint8_t*)0x7fff001fef36 = t396;
    *(uint8_t*)0x7fff001fef35 = t397;
    *(uint8_t*)0x7fff001fef34 = t398;
    *(uint8_t*)0x7fff001fef33 = t399;
    *(uint8_t*)0x7fff001fef32 = t400;
    *(uint8_t*)0x7fff001fef31 = t401;
    *(uint64_t*)0x7fff001fef30 = v5565;

    // 0x1810bc4f0: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5629;

    // 0x1810bc583: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t402;
    *(uint8_t*)0x7fff001fefde = t403;
    *(uint8_t*)0x7fff001fefdd = t404;
    *(uint8_t*)0x7fff001fefdc = t405;
    *(uint8_t*)0x7fff001fefdb = t406;
    *(uint8_t*)0x7fff001fefda = t407;
    *(uint8_t*)0x7fff001fefd9 = t408;
    *(uint64_t*)0x7fff001fefd8 = v5788;

    // 0x1803ca0b6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x1803ca0bb;

    // 0x1803ca0c3: call 0x1800e62ae
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x1803ca0c8;

    // 0x1800e62ae: push r15
    *(uint8_t*)0x7fff001feff7 = t409;
    *(uint8_t*)0x7fff001feff6 = t410;
    *(uint8_t*)0x7fff001feff5 = t411;
    *(uint8_t*)0x7fff001feff4 = t412;
    *(uint8_t*)0x7fff001feff3 = t413;
    *(uint8_t*)0x7fff001feff2 = t414;
    *(uint8_t*)0x7fff001feff1 = t415;
    *(uint64_t*)0x7fff001feff0 = v6026;

    // 0x1800e62b0: push r14
    *(uint8_t*)0x7fff001fefef = t416;
    *(uint8_t*)0x7fff001fefee = t417;
    *(uint8_t*)0x7fff001fefed = t418;
    *(uint8_t*)0x7fff001fefec = t419;
    *(uint8_t*)0x7fff001fefeb = t420;
    *(uint8_t*)0x7fff001fefea = t421;
    *(uint8_t*)0x7fff001fefe9 = t422;
    *(uint64_t*)0x7fff001fefe8 = v6030;

    // 0x1800e62b2: push rsi
    *(uint8_t*)0x7fff001fefe7 = t423;
    *(uint8_t*)0x7fff001fefe6 = t424;
    *(uint8_t*)0x7fff001fefe5 = t425;
    *(uint8_t*)0x7fff001fefe4 = t426;
    *(uint8_t*)0x7fff001fefe3 = t427;
    *(uint8_t*)0x7fff001fefe2 = t428;
    *(uint8_t*)0x7fff001fefe1 = t429;
    *(uint64_t*)0x7fff001fefe0 = v6046;

    // 0x1800e62b3: push rdi
    *(uint8_t*)0x7fff001fefdf = t430;
    *(uint8_t*)0x7fff001fefde = t431;
    *(uint8_t*)0x7fff001fefdd = t432;
    *(uint8_t*)0x7fff001fefdc = t433;
    *(uint8_t*)0x7fff001fefdb = t434;
    *(uint8_t*)0x7fff001fefda = t435;
    *(uint8_t*)0x7fff001fefd9 = t436;
    *(uint64_t*)0x7fff001fefd8 = v6004;

    // 0x1800e62b4: push rbx
    *(uint8_t*)0x7fff001fefd7 = t437;
    *(uint8_t*)0x7fff001fefd6 = t438;
    *(uint8_t*)0x7fff001fefd5 = t439;
    *(uint8_t*)0x7fff001fefd4 = t440;
    *(uint8_t*)0x7fff001fefd3 = t441;
    *(uint8_t*)0x7fff001fefd2 = t442;
    *(uint8_t*)0x7fff001fefd1 = t443;
    *(uint64_t*)0x7fff001fefd0 = v6038;

    // 0x1800e6375: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x63;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e6378;

    // 0x165bc41be8515f07: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t444;
    *(uint8_t*)0x7509c54cfa20755e = t444;

    // 0x165bc41be8515f09: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t445;
    *(uint8_t*)0x7509c54cfa20755e = t445;

    // 0x165bc41be8515f0b: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t446;
    *(uint8_t*)0x7509c54cfa20755e = t446;

    // 0x165bc41be8515f0d: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t447;
    *(uint8_t*)0x7509c54cfa20755e = t447;

    // 0x165bc41be8515f0f: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t448;
    *(uint8_t*)0x7509c54cfa20755e = t448;

    // 0x165bc41be8515f11: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t449;
    *(uint8_t*)0x7509c54cfa20755e = t449;

    // 0x165bc41be8515f13: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t450;
    *(uint8_t*)0x7509c54cfa20755e = t450;

    // 0x165bc41be8515f15: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t451;
    *(uint8_t*)0x7509c54cfa20755e = t451;

    // 0x165bc41be8515f17: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t452;
    *(uint8_t*)0x7509c54cfa20755e = t452;

    // 0x165bc41be8515f19: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t453;
    *(uint8_t*)0x7509c54cfa20755e = t453;

    // 0x165bc41be8515f1b: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t454;
    *(uint8_t*)0x7509c54cfa20755e = t454;

    // 0x165bc41be8515f1d: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t455;
    *(uint8_t*)0x7509c54cfa20755e = t455;

    // 0x165bc41be8515f1f: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t456;
    *(uint8_t*)0x7509c54cfa20755e = t456;

    // 0x165bc41be8515f21: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t457;
    *(uint8_t*)0x7509c54cfa20755e = t457;

    // 0x165bc41be8515f23: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t458;
    *(uint8_t*)0x7509c54cfa20755e = t458;

    // 0x165bc41be8515f25: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t459;
    *(uint8_t*)0x7509c54cfa20755e = t459;

    // 0x165bc41be8515f27: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t460;
    *(uint8_t*)0x7509c54cfa20755e = t460;

    // 0x165bc41be8515f29: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t461;
    *(uint8_t*)0x7509c54cfa20755e = t461;

    // 0x165bc41be8515f2b: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t462;
    *(uint8_t*)0x7509c54cfa20755e = t462;

    // 0x165bc41be8515f2d: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t463;
    *(uint8_t*)0x7509c54cfa20755e = t463;

    // 0x165bc41be8515f2f: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t464;
    *(uint8_t*)0x7509c54cfa20755e = t464;

    // 0x165bc41be8515f31: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t465;
    *(uint8_t*)0x7509c54cfa20755e = t465;

    // 0x165bc41be8515f33: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t466;
    *(uint8_t*)0x7509c54cfa20755e = t466;

    // 0x165bc41be8515f35: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t467;
    *(uint8_t*)0x7509c54cfa20755e = t467;

    // 0x165bc41be8515f37: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t468;
    *(uint8_t*)0x7509c54cfa20755e = t468;

    // 0x165bc41be8515f39: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t469;
    *(uint8_t*)0x7509c54cfa20755e = t469;

    // 0x165bc41be8515f3b: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t470;
    *(uint8_t*)0x7509c54cfa20755e = t470;

    // 0x165bc41be8515f3d: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t471;
    *(uint8_t*)0x7509c54cfa20755e = t471;

    // 0x165bc41be8515f3f: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t472;
    *(uint8_t*)0x7509c54cfa20755e = t472;

    // 0x165bc41be8515f41: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t473;
    *(uint8_t*)0x7509c54cfa20755e = t473;

    // 0x165bc41be8515f43: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t474;
    *(uint8_t*)0x7509c54cfa20755e = t474;

    // 0x165bc41be8515f45: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t475;
    *(uint8_t*)0x7509c54cfa20755e = t475;

    // 0x165bc41be8515f47: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t476;
    *(uint8_t*)0x7509c54cfa20755e = t476;

    // 0x165bc41be8515f49: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t477;
    *(uint8_t*)0x7509c54cfa20755e = t477;

    // 0x165bc41be8515f4b: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t478;
    *(uint8_t*)0x7509c54cfa20755e = t478;

    // 0x165bc41be8515f4d: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t479;
    *(uint8_t*)0x7509c54cfa20755e = t479;

    // 0x165bc41be8515f4f: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t480;
    *(uint8_t*)0x7509c54cfa20755e = t480;

    // 0x165bc41be8515f51: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t481;
    *(uint8_t*)0x7509c54cfa20755e = t481;

    // 0x165bc41be8515f53: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t482;
    *(uint8_t*)0x7509c54cfa20755e = t482;

    // 0x165bc41be8515f55: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t483;
    *(uint8_t*)0x7509c54cfa20755e = t483;

    // 0x165bc41be8515f57: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t484;
    *(uint8_t*)0x7509c54cfa20755e = t484;

    // 0x165bc41be8515f59: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t485;
    *(uint8_t*)0x7509c54cfa20755e = t485;

    // 0x165bc41be8515f5b: add byte ptr [rax], al
    *(uint8_t*)0x7509c54cfa20755e = t486;
    *(uint8_t*)0x7509c54cfa20755e = t486;
```
