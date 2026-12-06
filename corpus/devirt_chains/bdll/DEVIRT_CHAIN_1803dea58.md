# Devirtualized pseudocode — chain bdll_1803dea58

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dea58` |
| seed | `0xd6e8dcd3233a1e1` |
| insns_emulated | `3441` |
| expected_insns | `742` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc3715465c7c1628d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 769 |
| raw mem_writes | 6267 |
| stmts after lifting | 1982 |
| constant-only writes before fold | 871 |
| constant-only writes after fold  | 871 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 409 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4bfb8f29d3f467da
   rdx = 0xed25421132863a84
   r12 = 0xede12fdd8035404a
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0xc3715465c7c1628f
```

## CSE common sub-expressions

```
    t1 = (v2805 ^ v2926)
    t2 = (v2930 * v2926)
    t3 = (v2941 >> 0x3c)
    t4 = (v2950 >> 0x20)
    t5 = (v2952 >> (zext<64>(extract<7:0>(v2943)) & 0x3f))
    t6 = (v2968 ^ v2966)
    t7 = (v2970 * v2966)
    t8 = (v2981 >> 0x3c)
    t9 = (v2990 >> 0x20)
   t10 = (v2992 >> (zext<64>(extract<7:0>(v2983)) & 0x3f))
   t11 = (v2959 ^ v2937)
   t12 = (v3006 * v2926)
   t13 = (v2999 ^ v2977)
   t14 = (v3017 * v2966)
   t15 = (v3024 ^ v3013)
   t16 = (v3035 ^ v3028)
   t17 = (v3057 ^ v3044)
   t18 = (v3059 * v3044)
   t19 = (v3070 >> 0x3c)
   t20 = (v3079 >> 0x20)
   t21 = (v3081 >> (zext<64>(extract<7:0>(v3072)) & 0x3f))
   t22 = (v3088 ^ v3066)
   t23 = (v3095 * v3044)
   t24 = (v3102 ^ v3013)
   t25 = (v3124 ^ v3117)
   t26 = (v3126 | v3037)
   t27 = concat(0x0, ((v3145 == 1) ? 0x1 : 0x0))
   t28 = (v3151 ^ v3149)
   t29 = (v3153 * v3149)
   t30 = (v3164 >> 0x3c)
   t31 = (v3173 >> 0x20)
   t32 = (v3175 >> (zext<64>(extract<7:0>(v3166)) & 0x3f))
   t33 = (v3182 ^ v3160)
   t34 = (v3189 * v3149)
   t35 = (v3196 ^ v3013)
   t36 = concat(0x0, ((v3215 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3221)
   t38 = (v3235 ^ v3233)
   t39 = (v3237 * v3233)
   t40 = (v3248 >> 0x3c)
   t41 = (v3257 >> 0x20)
   t42 = (v3259 >> (zext<64>(extract<7:0>(v3250)) & 0x3f))
   t43 = (v3286 ^ v3273)
   t44 = (v3288 * v3273)
   t45 = (v3299 >> 0x3c)
   t46 = (v3308 >> 0x20)
   t47 = (v3310 >> (zext<64>(extract<7:0>(v3301)) & 0x3f))
   t48 = (v3266 ^ v3244)
   t49 = (v3324 * v3233)
   t50 = (v3317 ^ v3295)
   t51 = (v3335 * v3273)
   t52 = (v3331 ^ v3342)
   t53 = (v3353 ^ v3346)
   t54 = (v3364 ^ v3362)
   t55 = (v3366 * v3362)
   t56 = (v3377 >> 0x3c)
   t57 = (v3386 >> 0x20)
   t58 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
   t59 = (v3395 ^ v3373)
   t60 = (v3402 * v3362)
   t61 = (v3409 ^ v3342)
   t62 = (v3420 ^ v3413)
   t63 = (v3422 | v3355)
   t64 = concat(extract<63:8>(v3355), ((v3447 == 1) ? 0x1 : 0x0))
   t65 = (v3453 ^ v3451)
   t66 = (v3455 * v3451)
   t67 = (v3466 >> 0x3c)
   t68 = (v3475 >> 0x20)
   t69 = (v3477 >> (zext<64>(extract<7:0>(v3468)) & 0x3f))
   t70 = (v3484 ^ v3462)
   t71 = (v3491 * v3451)
   t72 = concat(extract<63:8>(v3355), (((v3447 == 1) ? 0x1 : 0x0) & 0x1))
   t73 = (v3498 ^ v3342)
   t74 = concat(0x0, ((v3526 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v3533)
   t76 = zext<?>(v3536)
   t77 = (v3584 * v3229)
   t78 = (v3597 + v2234)
   t79 = (v3826 * v3637)
   t80 = (v3856 * v3637)
   t81 = (v3864 * v3862)
   t82 = (v3858 + v3866)
   t83 = (v3717 + v3881)
   t84 = (v4052 ^ v4050)
   t85 = (v4054 * v4050)
   t86 = (v4065 >> 0x3c)
   t87 = (v4074 >> 0x20)
   t88 = (v4076 >> (zext<64>(extract<7:0>(v4067)) & 0x3f))
   t89 = (v4083 ^ v4061)
   t90 = (v4102 * v4050)
   t91 = (v4109 ^ v3013)
   t92 = (v3231 ^ v4131)
   t93 = (v4133 * v4131)
   t94 = (v4144 >> 0x3c)
   t95 = (v4153 >> 0x20)
   t96 = (v4155 >> (zext<64>(extract<7:0>(v4146)) & 0x3f))
   t97 = (v4162 ^ v4140)
   t98 = (v4169 * v4131)
   t99 = (v4176 ^ v3342)
  t100 = (v4200 + v4113)
  t101 = (v4202 * v3229)
  t102 = (v4234 - v4210)
  t103 = (v4244 + v4210)
  t104 = (v4256 - v4248)
  t105 = (v4266 + v4258)
  t106 = (v4268 * v3537)
  t107 = (v4282 ^ v4280)
  t108 = (v4284 * v4280)
  t109 = (v4295 >> 0x3c)
  t110 = (v4304 >> 0x20)
  t111 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
  t112 = (v4276 + v4248)
  t113 = (v4313 ^ v4291)
  t114 = (v4328 * v4280)
  t115 = (v4341 ^ v4339)
  t116 = (v4343 * v4339)
  t117 = (v4354 >> 0x3c)
  t118 = (v4363 >> 0x20)
  t119 = (v4365 >> (zext<64>(extract<7:0>(v4356)) & 0x3f))
  t120 = (v4372 ^ v4350)
  t121 = (v4379 * v4339)
  t122 = (v4386 ^ v4335)
  t123 = (v4397 ^ v4390)
  t124 = (v4408 ^ v4406)
  t125 = (v4410 * v4406)
  t126 = (v4421 >> 0x3c)
  t127 = (v4430 >> 0x20)
  t128 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
  t129 = (v4439 ^ v4417)
  t130 = (v4446 * v4406)
  t131 = (v4453 ^ v4335)
  t132 = (v4466 ^ v4464)
  t133 = (v4468 * v4464)
  t134 = (v4479 >> 0x3c)
  t135 = (v4488 >> 0x20)
  t136 = (v4490 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
  t137 = (v4504 ^ v4457)
  t138 = (v4506 | v4399)
  t139 = (v4497 ^ v4475)
  t140 = (v4520 * v4464)
  t141 = (v4527 ^ v4335)
  t142 = (v4538 ^ v4531)
  t143 = (v4569 - v4320)
  t144 = (v4540 | v4513)
  t145 = concat(0x0, ((v4608 == 1) ? 0x1 : 0x0))
  t146 = (v3635 ^ v4616)
  t147 = (v4618 * v4616)
  t148 = (v4629 >> 0x3c)
  t149 = (v4638 >> 0x20)
  t150 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
  t151 = zext<?>(v4654)
  t152 = (v4647 ^ v4625)
  t153 = (v4662 * v4616)
  t154 = (v4669 ^ v4335)
  t155 = (v4673 - v4320)
  t156 = (v4680 - v4592)
  t157 = (v4749 + v4688)
  t158 = (v4751 * v4655)
  t159 = (v4592 + v4904)
  t160 = (v4919 + v4320)
  t161 = (v4929 - v4921)
  t162 = (v4921 + v5148)
  t163 = (v5141 - v4320)
  t164 = (v5254 - v4592)
  t165 = (v5262 - v4904)
  t166 = (v5270 - v4952)
  t167 = (v5286 + v5278)
  t168 = (v5150 + v4952)
  t169 = (v5304 + v5296)
  t170 = (v5352 * v5359)
  t171 = (v5365 * v5367)
  t172 = (v5369 + v5361)
  t173 = (v5381 * v5383)
  t174 = (v5389 + v5385)
  t175 = (v5385 - v5399)
  t176 = (v5411 + v5403)
  t177 = (v5413 * v5421)
  t178 = (v5403 - v5423)
  t179 = (v5446 + v5438)
  t180 = (v5438 - v5458)
  t181 = (v5481 + v5473)
  t182 = (v5483 * v4655)
  t183 = (v5506 | v5456)
  t184 = (v5359 * v5367)
  t185 = (v5519 * v5508)
  t186 = (v5525 - v5521)
  t187 = (v5527 + v5515)
  t188 = (v5543 - v5521)
  t189 = (v5521 + v5373)
  t190 = (v5535 - v5561)
  t191 = (v5553 + v5561)
  t192 = (v5617 * v5619)
  t193 = (v5619 - v5625)
  t194 = (v5635 * v5627)
  t195 = (v5625 + v5637)
  t196 = (v5621 - v5641)
  t197 = (v5657 | v5383)
  t198 = (v5663 | v5421)
  t199 = (v5693 * v5674)
  t200 = (v5719 - v5715)
  t201 = (v5721 + v5708)
  t202 = -(v5715)
  t203 = (v5739 * v5508)
  t204 = (v5729 - v5747)
  t205 = (v5759 + v5751)
  t206 = (v5700 + v5747)
  t207 = (v5777 - v5769)
  t208 = (v5747 + v5715)
  t209 = (v5779 - v5797)
  t210 = (v5787 + v5797)
  t211 = (v5637 + v5659)
  t212 = (v5627 - v5842)
  t213 = (v5717 - v5641)
  t214 = (v5867 + v5860)
  t215 = (v5883 * v3537)
  t216 = (v5875 - v5659)
  t217 = (v5889 - v5885)
  t218 = (v5905 + v5897)
  t219 = (v5907 * v5508)
  t220 = -(v5641)
  t221 = (v5921 - v5659)
  t222 = (v5929 - v5885)
  t223 = (v5937 - v5915)
  t224 = (v5915 + v5885)
  t225 = (v5659 + v5641)
  t226 = (v5850 - v5953)
  t227 = (v5961 + v5953)
  t228 = (v5969 - v5985)
  t229 = (v5977 + v5985)
  t230 = (v6034 * v6036)
  t231 = (v6042 * v6036)
  t232 = (v6050 * v6048)
  t233 = (v6052 + v6038)
  t234 = (v6044 * v6032)
  t235 = (v5508 | v5795)
  t236 = (v6075 * v6036)
  t237 = (v6083 + v6064)
  t238 = (v6091 * v6068)
  t239 = (v6036 * v6048)
  t240 = (v6103 + v6064)
  t241 = (v6056 + v6099)
  t242 = (v6107 - v6099)
  t243 = concat(extract<63:8>(v6099), 0xa0)
  t244 = concat(extract<63:8>(v6038), 0x0)
  t245 = concat(0x545226aa0c9aa3, ((v4608 == 0) ? 0x1 : 0x0))
  t246 = concat(0x545226aa0c9aa3, (((v4608 == 0) ? 0x1 : 0x0) & 0xa0))
  t247 = (v5473 - v6183)
  t248 = (v6193 + v6185)
  t249 = concat(0x0, (0x1 | (((v4608 == 0) ? 0x1 : 0x0) & 0xa0)))
  t250 = zext<?>(v6227)
  t251 = (v6230 * v6218)
  t252 = (v6260 + v4180)
  t253 = (v6262 * v3537)
  t254 = (v6274 - v6270)
  t255 = (v6284 + v6276)
  t256 = (v6270 + v5170)
  t257 = (v6304 + v6302)
  t258 = (v6337 + v4113)
  t259 = (v6185 - v6205)
  t260 = (v6366 + v6358)
  t261 = (v5399 + v3603)
  t262 = (v6380 + v5423)
  t263 = (v6388 + v5458)
  t264 = (v6396 + v6183)
  t265 = (v6404 + v6205)
  t266 = (v6428 + v6420)
  t267 = (v6430 + v5331)
  t268 = (v6654 << 0x20)
  t269 = (v6658 | v6500)
  t270 = (v6674 * v6672)
  t271 = (v6680 >> 0x20)
  t272 = (v6689 >> 0x3c)
  t273 = (v6682 >> (zext<64>(extract<7:0>(v6691)) & 0x3f))
  t274 = (v6698 ^ v6676)
  t275 = (v6707 * v6672)
  t276 = (v6714 ^ v6665)
  t277 = (v6746 * v6718)
  t278 = (v6752 ^ v6748)
  t279 = extract<63:0>(bvsdiv(0x0, sext<?>(v6754)))
  t280 = extract<63:0>(bvsmod(0x0, sext<?>(v6754)))
  t281 = (v6769 * v6718)
  t282 = (v6775 ^ v6771)
  t283 = (v6784 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
  t284 = (v6766 + v6777)
  t285 = (v6795 * v6718)
  t286 = (v6801 ^ v6797)
  t287 = (v6810 - v6786)
  t288 = (v6786 + v6766)
  t289 = (((v6830 | v6834) == 1) ? v6793 : v6820)
  t290 = (((~(v6851) & ~(v6855)) == 1) ? v6803 : v6847)
  t291 = (v6754 * v6857)
  t292 = (v6863 * v6718)
  t293 = (v6869 ^ v6665)
  t294 = (v6871 ^ v6865)
  t295 = (v6885 * v6718)
  t296 = (v6891 - v6887)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2048)
  t319 = extract<55:48>(v2048)
  t320 = extract<47:40>(v2048)
  t321 = extract<39:32>(v2048)
  t322 = extract<31:24>(v2048)
  t323 = extract<23:16>(v2048)
  t324 = extract<15:8>(v2048)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2054)
  t340 = extract<55:48>(v2054)
  t341 = extract<47:40>(v2054)
  t342 = extract<39:32>(v2054)
  t343 = extract<31:24>(v2054)
  t344 = extract<23:16>(v2054)
  t345 = extract<15:8>(v2054)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2247)
  t354 = extract<55:48>(v2247)
  t355 = extract<47:40>(v2247)
  t356 = extract<39:32>(v2247)
  t357 = extract<31:24>(v2247)
  t358 = extract<23:16>(v2247)
  t359 = extract<15:8>(v2247)
  t360 = extract<63:56>(v2058)
  t361 = extract<55:48>(v2058)
  t362 = extract<47:40>(v2058)
  t363 = extract<39:32>(v2058)
  t364 = extract<31:24>(v2058)
  t365 = extract<23:16>(v2058)
  t366 = extract<15:8>(v2058)
  t367 = extract<63:56>(v2053)
  t368 = extract<55:48>(v2053)
  t369 = extract<47:40>(v2053)
  t370 = extract<39:32>(v2053)
  t371 = extract<31:24>(v2053)
  t372 = extract<23:16>(v2053)
  t373 = extract<15:8>(v2053)
  t374 = extract<63:56>(v2057)
  t375 = extract<55:48>(v2057)
  t376 = extract<47:40>(v2057)
  t377 = extract<39:32>(v2057)
  t378 = extract<31:24>(v2057)
  t379 = extract<23:16>(v2057)
  t380 = extract<15:8>(v2057)
  t381 = extract<63:56>(v2928)
  t382 = extract<55:48>(v2928)
  t383 = extract<47:40>(v2928)
  t384 = extract<39:32>(v2928)
  t385 = extract<31:24>(v2928)
  t386 = extract<23:16>(v2928)
  t387 = extract<15:8>(v2928)
  t388 = extract<63:56>(v3013)
  t389 = extract<55:48>(v3013)
  t390 = extract<47:40>(v3013)
  t391 = extract<39:32>(v3013)
  t392 = extract<31:24>(v3013)
  t393 = extract<23:16>(v3013)
  t394 = extract<15:8>(v3013)
  t395 = (v3200 - v3207)
  t396 = (extract<31:0>(v3219) & extract<31:0>(v3147))
  t397 = (v3511 - v3518)
  t398 = (((v3447 == 1) ? 0x1 : 0x0) & 0x1)
  t399 = zext<?>(v3532)
  t400 = (extract<31:0>(v3530) & v3533)
  t401 = extract<63:56>(v3537)
  t402 = extract<55:48>(v3537)
  t403 = extract<47:40>(v3537)
  t404 = extract<39:32>(v3537)
  t405 = extract<31:24>(v3536)
  t406 = extract<23:16>(v3536)
  t407 = extract<15:8>(v3536)
  t408 = extract<63:56>(v3229)
  t409 = extract<55:48>(v3229)
  t410 = extract<47:40>(v3229)
  t411 = extract<39:32>(v3229)
  t412 = extract<31:24>(v3221)
  t413 = extract<23:16>(v3221)
  t414 = extract<15:8>(v3221)
  t415 = extract<63:56>(v3603)
  t416 = extract<55:48>(v3603)
  t417 = extract<47:40>(v3603)
  t418 = extract<39:32>(v3603)
  t419 = extract<31:24>(v3603)
  t420 = extract<23:16>(v3603)
  t421 = extract<15:8>(v3603)
  t422 = extract<63:56>(v3639)
  t423 = extract<55:48>(v3639)
  t424 = extract<47:40>(v3639)
  t425 = extract<39:32>(v3639)
  t426 = extract<31:24>(v3639)
  t427 = extract<23:16>(v3639)
  t428 = extract<15:8>(v3639)
  t429 = extract<63:56>(v3652)
  t430 = extract<55:48>(v3652)
  t431 = extract<47:40>(v3652)
  t432 = extract<39:32>(v3652)
  t433 = extract<31:24>(v3652)
  t434 = extract<23:16>(v3652)
  t435 = extract<15:8>(v3652)
  t436 = extract<63:56>(v3665)
  t437 = extract<55:48>(v3665)
  t438 = extract<47:40>(v3665)
  t439 = extract<39:32>(v3665)
  t440 = extract<31:24>(v3665)
  t441 = extract<23:16>(v3665)
  t442 = extract<15:8>(v3665)
  t443 = extract<63:56>(v3678)
  t444 = extract<55:48>(v3678)
  t445 = extract<47:40>(v3678)
  t446 = extract<39:32>(v3678)
  t447 = extract<31:24>(v3678)
  t448 = extract<23:16>(v3678)
  t449 = extract<15:8>(v3678)
  t450 = extract<63:56>(v3808)
  t451 = extract<55:48>(v3808)
  t452 = extract<47:40>(v3808)
  t453 = extract<39:32>(v3808)
  t454 = extract<63:56>(v3637)
  t455 = extract<55:48>(v3637)
  t456 = extract<47:40>(v3637)
  t457 = extract<39:32>(v3637)
  t458 = extract<31:24>(v3637)
  t459 = extract<23:16>(v3637)
  t460 = extract<15:8>(v3637)
  t461 = extract<63:56>(v3839)
  t462 = extract<55:48>(v3839)
  t463 = extract<47:40>(v3839)
  t464 = extract<39:32>(v3839)
  t465 = extract<31:24>(v3839)
  t466 = extract<23:16>(v3839)
  t467 = extract<15:8>(v3839)
  t468 = extract<63:56>(v3866)
  t469 = extract<55:48>(v3866)
  t470 = extract<47:40>(v3866)
  t471 = extract<39:32>(v3866)
  t472 = extract<31:24>(v3866)
  t473 = extract<23:16>(v3866)
  t474 = extract<15:8>(v3866)
  t475 = extract<63:56>(v3881)
  t476 = extract<55:48>(v3881)
  t477 = extract<47:40>(v3881)
  t478 = extract<39:32>(v3881)
  t479 = extract<31:24>(v3881)
  t480 = extract<23:16>(v3881)
  t481 = extract<15:8>(v3881)
  t482 = extract<63:56>(v3900)
  t483 = extract<55:48>(v3900)
  t484 = extract<47:40>(v3900)
  t485 = extract<39:32>(v3900)
  t486 = extract<31:24>(v3900)
  t487 = extract<23:16>(v3900)
  t488 = extract<15:8>(v3900)
  t489 = extract<63:56>(v4113)
  t490 = extract<55:48>(v4113)
  t491 = extract<47:40>(v4113)
  t492 = extract<39:32>(v4113)
  t493 = extract<31:24>(v4113)
  t494 = extract<23:16>(v4113)
  t495 = extract<15:8>(v4113)
  t496 = extract<63:56>(v4180)
  t497 = extract<55:48>(v4180)
  t498 = extract<47:40>(v4180)
  t499 = extract<39:32>(v4180)
  t500 = extract<31:24>(v4180)
  t501 = extract<23:16>(v4180)
  t502 = extract<15:8>(v4180)
  t503 = ((v4608 == 0) ? 0x1 : 0x0)
  t504 = (extract<31:0>(v4610) & 0x1)
  t505 = extract<63:56>(v4592)
  t506 = extract<55:48>(v4592)
  t507 = extract<47:40>(v4592)
  t508 = extract<39:32>(v4592)
  t509 = extract<31:24>(v4592)
  t510 = extract<23:16>(v4592)
  t511 = extract<15:8>(v4592)
  t512 = extract<63:56>(v5331)
  t513 = extract<55:48>(v5331)
  t514 = extract<47:40>(v5331)
  t515 = extract<39:32>(v5331)
  t516 = extract<31:24>(v5331)
  t517 = extract<23:16>(v5331)
  t518 = extract<15:8>(v5331)
  t519 = extract<63:56>(v5423)
  t520 = extract<55:48>(v5423)
  t521 = extract<47:40>(v5423)
  t522 = extract<39:32>(v5423)
  t523 = extract<31:24>(v5423)
  t524 = extract<23:16>(v5423)
  t525 = extract<15:8>(v5423)
  t526 = extract<63:56>(v5458)
  t527 = extract<55:48>(v5458)
  t528 = extract<47:40>(v5458)
  t529 = extract<39:32>(v5458)
  t530 = extract<31:24>(v5458)
  t531 = extract<23:16>(v5458)
  t532 = extract<15:8>(v5458)
  t533 = extract<63:56>(v5491)
  t534 = extract<55:48>(v5491)
  t535 = extract<47:40>(v5491)
  t536 = extract<39:32>(v5491)
  t537 = extract<31:24>(v5491)
  t538 = extract<23:16>(v5491)
  t539 = extract<15:8>(v5491)
  t540 = extract<63:56>(v5585)
  t541 = extract<55:48>(v5585)
  t542 = extract<47:40>(v5585)
  t543 = extract<39:32>(v5585)
  t544 = extract<31:24>(v5585)
  t545 = extract<23:16>(v5585)
  t546 = extract<15:8>(v5585)
  t547 = extract<63:56>(v5674)
  t548 = extract<55:48>(v5674)
  t549 = extract<47:40>(v5674)
  t550 = extract<39:32>(v5674)
  t551 = extract<31:24>(v5674)
  t552 = extract<23:16>(v5674)
  t553 = extract<15:8>(v5674)
  t554 = extract<63:56>(v5821)
  t555 = extract<55:48>(v5821)
  t556 = extract<47:40>(v5821)
  t557 = extract<39:32>(v5821)
  t558 = extract<31:24>(v5821)
  t559 = extract<23:16>(v5821)
  t560 = extract<15:8>(v5821)
  t561 = extract<63:56>(v6011)
  t562 = extract<55:48>(v6011)
  t563 = extract<47:40>(v6011)
  t564 = extract<39:32>(v6011)
  t565 = extract<31:24>(v6011)
  t566 = extract<23:16>(v6011)
  t567 = extract<15:8>(v6011)
  t568 = extract<63:56>(v6137)
  t569 = extract<55:48>(v6137)
  t570 = extract<47:40>(v6137)
  t571 = extract<39:32>(v6137)
  t572 = extract<31:24>(v6137)
  t573 = extract<23:16>(v6137)
  t574 = extract<15:8>(v6137)
  t575 = (0x1 | (((v4608 == 0) ? 0x1 : 0x0) & 0xa0))
  t576 = zext<?>(v6226)
  t577 = extract<63:56>(v6241)
  t578 = extract<55:48>(v6241)
  t579 = extract<47:40>(v6241)
  t580 = extract<39:32>(v6241)
  t581 = extract<31:24>(v6241)
  t582 = extract<23:16>(v6241)
  t583 = extract<15:8>(v6241)
  t584 = extract<63:56>(v6318)
  t585 = extract<55:48>(v6318)
  t586 = extract<47:40>(v6318)
  t587 = extract<39:32>(v6318)
  t588 = extract<31:24>(v6318)
  t589 = extract<23:16>(v6318)
  t590 = extract<15:8>(v6318)
  t591 = extract<63:56>(v6339)
  t592 = extract<55:48>(v6339)
  t593 = extract<47:40>(v6339)
  t594 = extract<39:32>(v6339)
  t595 = extract<31:24>(v6339)
  t596 = extract<23:16>(v6339)
  t597 = extract<15:8>(v6339)
  t598 = extract<63:56>(v6494)
  t599 = extract<55:48>(v6494)
  t600 = extract<47:40>(v6494)
  t601 = extract<39:32>(v6494)
  t602 = extract<31:24>(v6494)
  t603 = extract<23:16>(v6494)
  t604 = extract<15:8>(v6494)
  t605 = extract<63:56>(v6498)
  t606 = extract<55:48>(v6498)
  t607 = extract<47:40>(v6498)
  t608 = extract<39:32>(v6498)
  t609 = extract<31:24>(v6498)
  t610 = extract<23:16>(v6498)
  t611 = extract<15:8>(v6498)
  t612 = extract<63:56>(v6518)
  t613 = extract<55:48>(v6518)
  t614 = extract<47:40>(v6518)
  t615 = extract<39:32>(v6518)
  t616 = extract<31:24>(v6518)
  t617 = extract<23:16>(v6518)
  t618 = extract<15:8>(v6518)
  t619 = extract<63:56>(v6508)
  t620 = extract<55:48>(v6508)
  t621 = extract<47:40>(v6508)
  t622 = extract<39:32>(v6508)
  t623 = extract<31:24>(v6508)
  t624 = extract<23:16>(v6508)
  t625 = extract<15:8>(v6508)
  t626 = extract<63:56>(v6514)
  t627 = extract<55:48>(v6514)
  t628 = extract<47:40>(v6514)
  t629 = extract<39:32>(v6514)
  t630 = extract<31:24>(v6514)
  t631 = extract<23:16>(v6514)
  t632 = extract<15:8>(v6514)
  t633 = extract<63:56>(v6472)
  t634 = extract<55:48>(v6472)
  t635 = extract<47:40>(v6472)
  t636 = extract<39:32>(v6472)
  t637 = extract<31:24>(v6472)
  t638 = extract<23:16>(v6472)
  t639 = extract<15:8>(v6472)
  t640 = extract<63:56>(v6528)
  t641 = extract<55:48>(v6528)
  t642 = extract<47:40>(v6528)
  t643 = extract<39:32>(v6528)
  t644 = extract<31:24>(v6528)
  t645 = extract<23:16>(v6528)
  t646 = extract<15:8>(v6528)
  t647 = extract<63:56>(v6506)
  t648 = extract<55:48>(v6506)
  t649 = extract<47:40>(v6506)
  t650 = extract<39:32>(v6506)
  t651 = extract<31:24>(v6506)
  t652 = extract<23:16>(v6506)
  t653 = extract<15:8>(v6506)
  t654 = (v6820 - v6793)
  t655 = extract<63:56>(v6793)
  t656 = extract<55:48>(v6793)
  t657 = extract<47:40>(v6793)
  t658 = extract<39:32>(v6793)
  t659 = extract<31:24>(v6793)
  t660 = extract<23:16>(v6793)
  t661 = extract<15:8>(v6793)
  t662 = (v6766 - v6812)
  t663 = extract<7:0>(v6887)
  t664 = (0x2 * extract<7:0>(v6887))
  t665 = (0x3 * extract<7:0>(v6887))
  t666 = (0x4 * extract<7:0>(v6887))
  t667 = (0x5 * extract<7:0>(v6887))
  t668 = (0x6 * extract<7:0>(v6887))
  t669 = (0x7 * extract<7:0>(v6887))
  t670 = (0x8 * extract<7:0>(v6887))
  t671 = (0x9 * extract<7:0>(v6887))
  t672 = (0xa * extract<7:0>(v6887))
  t673 = (0xb * extract<7:0>(v6887))
  t674 = (0xc * extract<7:0>(v6887))
  t675 = (0xd * extract<7:0>(v6887))
  t676 = (0xe * extract<7:0>(v6887))
  t677 = (0xf * extract<7:0>(v6887))
  t678 = (0x10 * extract<7:0>(v6887))
  t679 = (0x11 * extract<7:0>(v6887))
  t680 = (0x12 * extract<7:0>(v6887))
  t681 = (0x13 * extract<7:0>(v6887))
  t682 = (0x14 * extract<7:0>(v6887))
  t683 = (0x15 * extract<7:0>(v6887))
  t684 = (0x16 * extract<7:0>(v6887))
  t685 = (0x17 * extract<7:0>(v6887))
  t686 = (0x18 * extract<7:0>(v6887))
  t687 = (0x19 * extract<7:0>(v6887))
  t688 = (0x1a * extract<7:0>(v6887))
  t689 = (0x1b * extract<7:0>(v6887))
  t690 = (0x1c * extract<7:0>(v6887))
  t691 = (0x1d * extract<7:0>(v6887))
  t692 = (0x1e * extract<7:0>(v6887))
  t693 = (0x1f * extract<7:0>(v6887))
  t694 = (0x20 * extract<7:0>(v6887))
  t695 = (0x21 * extract<7:0>(v6887))
  t696 = (0x22 * extract<7:0>(v6887))
  t697 = (0x23 * extract<7:0>(v6887))
  t698 = (0x24 * extract<7:0>(v6887))
  t699 = (0x25 * extract<7:0>(v6887))
  t700 = (0x26 * extract<7:0>(v6887))
  t701 = (0x27 * extract<7:0>(v6887))
  t702 = (0x28 * extract<7:0>(v6887))
  t703 = (0x29 * extract<7:0>(v6887))
  t704 = (0x2a * extract<7:0>(v6887))
  t705 = (0x2b * extract<7:0>(v6887))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810a2c42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18134ccb2: mov rbp, rsp
    rbp = v2770;

    // 0x18134ccbc: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18134ccc8: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x18134ccd0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18134ccea: mov rdx, rcx
    rdx = v2826;

    // 0x18134cd18: imul rax, rdx
    rax = v2870;

    // 0x18134cd4d: mov rdx, r11
    rdx = v2805;

    // 0x18134cd50: xor r11, r8
    r11 = t1;

    // 0x18134cd53: imul r11, r8
    r11 = t2;

    // 0x18134cd57: mov rcx, r11
    rcx = v2937;

    // 0x18134cd5a: shr rcx, 0x3c
    rcx = t3;

    // 0x18134cd5e: mov rsi, r11
    rsi = v2937;

    // 0x18134cd61: shr rsi, 0x20
    rsi = t4;

    // 0x18134cd65: shr rsi, cl
    rsi = t5;

    // 0x18134cd72: mov r14, rdx
    r14 = v2928;

    // 0x18134cd75: xor r14, rbx
    r14 = t6;

    // 0x18134cd78: imul r14, rbx
    r14 = t7;

    // 0x18134cd7c: mov rcx, r14
    rcx = v2977;

    // 0x18134cd7f: shr rcx, 0x3c
    rcx = t8;

    // 0x18134cd83: mov r15, r14
    r15 = v2977;

    // 0x18134cd86: shr r15, 0x20
    r15 = t9;

    // 0x18134cd8a: shr r15, cl
    r15 = t10;

    // 0x18134cd8d: xor rsi, r11
    rsi = t11;

    // 0x18134cd90: imul rsi, r8
    rsi = t12;

    // 0x18134cd94: xor r15, r14
    r15 = t13;

    // 0x18134cd97: imul r15, rbx
    r15 = t14;

    // 0x18134cd9b: xor r15, rsi
    r15 = t15;

    // 0x18134cda8: xor r8, r15
    r8 = t16;

    // 0x18134cdb9: mov rbx, rdx
    rbx = v2928;

    // 0x18134cdbc: xor rbx, r11
    rbx = t17;

    // 0x18134cdbf: imul rbx, r11
    rbx = t18;

    // 0x18134cdc3: mov rcx, rbx
    rcx = v3066;

    // 0x18134cdc6: shr rcx, 0x3c
    rcx = t19;

    // 0x18134cdca: mov r14, rbx
    r14 = v3066;

    // 0x18134cdcd: shr r14, 0x20
    r14 = t20;

    // 0x18134cdd1: shr r14, cl
    r14 = t21;

    // 0x18134cdd4: xor r14, rbx
    r14 = t22;

    // 0x18134cdd7: imul r14, r11
    r14 = t23;

    // 0x18134cddf: xor r14, rsi
    r14 = t24;

    // 0x18134cdec: xor rcx, r14
    rcx = t25;

    // 0x18134cdf1: or rcx, r8
    rcx = t26;

    // 0x18134cdf4: sete bl
    rbx = t27;

    // 0x18134ce01: mov r11, rdx
    r11 = v2928;

    // 0x18134ce04: xor r11, r8
    r11 = t28;

    // 0x18134ce07: imul r11, r8
    r11 = t29;

    // 0x18134ce0b: mov rcx, r11
    rcx = v3160;

    // 0x18134ce0e: shr rcx, 0x3c
    rcx = t30;

    // 0x18134ce12: mov r14, r11
    r14 = v3160;

    // 0x18134ce15: shr r14, 0x20
    r14 = t31;

    // 0x18134ce19: shr r14, cl
    r14 = t32;

    // 0x18134ce1c: xor r14, r11
    r14 = t33;

    // 0x18134ce1f: imul r14, r8
    r14 = t34;

    // 0x18134ce23: xor r14, rsi
    r14 = t35;

    // 0x18134ce38: sete cl
    rcx = t36;

    // 0x18134ce3b: and ecx, ebx
    rcx = t37;

    // 0x18134ce3d: mov rsi, rcx
    rsi = v3222;

    // 0x18134ce40: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x18134ce52: mov r14, r13
    r14 = v3231;

    // 0x18134ce55: xor r14, rbx
    r14 = t38;

    // 0x18134ce58: imul r14, rbx
    r14 = t39;

    // 0x18134ce5c: mov rcx, r14
    rcx = v3244;

    // 0x18134ce5f: shr rcx, 0x3c
    rcx = t40;

    // 0x18134ce63: mov r11, r14
    r11 = v3244;

    // 0x18134ce66: shr r11, 0x20
    r11 = t41;

    // 0x18134ce6a: shr r11, cl
    r11 = t42;

    // 0x18134ce7b: mov r12, r13
    r12 = v3231;

    // 0x18134ce7e: xor r12, r15
    r12 = t43;

    // 0x18134ce81: imul r12, r15
    r12 = t44;

    // 0x18134ce85: mov rcx, r12
    rcx = v3295;

    // 0x18134ce88: shr rcx, 0x3c
    rcx = t45;

    // 0x18134ce8c: mov r8, r12
    r8 = v3295;

    // 0x18134ce8f: shr r8, 0x20
    r8 = t46;

    // 0x18134ce93: shr r8, cl
    r8 = t47;

    // 0x18134ce96: xor r11, r14
    r11 = t48;

    // 0x18134ce99: imul r11, rbx
    r11 = t49;

    // 0x18134ce9d: xor r8, r12
    r8 = t50;

    // 0x18134cea0: imul r8, r15
    r8 = t51;

    // 0x18134cea4: xor r11, r8
    r11 = t52;

    // 0x18134ceb1: xor rbx, r11
    rbx = t53;

    // 0x18134cebe: mov r14, r13
    r14 = v3231;

    // 0x18134cec1: xor r14, r11
    r14 = t54;

    // 0x18134cec4: imul r14, r11
    r14 = t55;

    // 0x18134cec8: mov rcx, r14
    rcx = v3373;

    // 0x18134cecb: shr rcx, 0x3c
    rcx = t56;

    // 0x18134cecf: mov r15, r14
    r15 = v3373;

    // 0x18134ced2: shr r15, 0x20
    r15 = t57;

    // 0x18134ced6: shr r15, cl
    r15 = t58;

    // 0x18134ced9: xor r15, r14
    r15 = t59;

    // 0x18134cedc: imul r15, r11
    r15 = t60;

    // 0x18134cee0: xor r15, r8
    r15 = t61;

    // 0x18134ceed: xor rcx, r15
    rcx = t62;

    // 0x18134cef9: or rcx, rbx
    rcx = t63;

    // 0x18134cefc: sete bl
    rbx = t64;

    // 0x18134cf09: mov r14, r13
    r14 = v3231;

    // 0x18134cf0c: xor r14, r11
    r14 = t65;

    // 0x18134cf0f: imul r14, r11
    r14 = t66;

    // 0x18134cf13: mov rcx, r14
    rcx = v3462;

    // 0x18134cf16: shr rcx, 0x3c
    rcx = t67;

    // 0x18134cf1a: mov r15, r14
    r15 = v3462;

    // 0x18134cf1d: shr r15, 0x20
    r15 = t68;

    // 0x18134cf21: shr r15, cl
    r15 = t69;

    // 0x18134cf24: xor r15, r14
    r15 = t70;

    // 0x18134cf27: imul r15, r11
    r15 = t71;

    // 0x18134cf2b: mov r12, qword ptr [rbp - 0x58]
    r12 = v2913;

    // 0x18134cf2f: and bl, r12b
    rbx = t72;

    // 0x18134cf32: xor r15, r8
    r15 = t73;

    // 0x18134cf48: sete r11b
    r11 = t74;

    // 0x18134cf4c: movzx ecx, bl
    rcx = t75;

    // 0x18134cf4f: and r11d, ecx
    r11 = t76;

    // 0x18134cf52: mov r15, r11
    r15 = v3537;

    // 0x18134cf84: imul rdi, rsi
    rdi = t77;

    // 0x18134cf88: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x18134cf8c: add rdi, qword ptr [rcx + 0x50]
    rdi = t78;

    // 0x18134cf97: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x18134cf9e: mov rdi, qword ptr [rcx + 8]
    rdi = v2059;

    // 0x18134cfa2: mov rdx, qword ptr [rcx + 0x38]
    rdx = v2050;

    // 0x18134cfa6: mov rbx, qword ptr [rcx + 0x78]
    rbx = v2048;

    // 0x18134cfae: mov rbx, qword ptr [rcx + 0x80]
    rbx = v2049;

    // 0x18134cfbc: mov rbx, qword ptr [rcx + 0xa0]
    rbx = v2055;

    // 0x18134cfca: mov rbx, qword ptr [rcx + 0xc8]
    rbx = v2051;

    // 0x18134cfe6: mov rbx, qword ptr [rcx + 0x170]
    rbx = v2411;

    // 0x18134cff4: mov rsi, qword ptr [rcx + 0xb8]
    rsi = v2054;

    // 0x18134d006: mov r14, qword ptr [rbp - 0x10]
    r14 = v2826;

    // 0x18134d00a: imul r11, r14
    r11 = v3576;

    // 0x18134d020: mov r11, r9
    r11 = v2807;

    // 0x18134d026: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2792;

    // 0x18134d04d: or r9, r15
    r9 = v3544;

    // 0x18134d057: mov r10, r9
    r10 = v3808;

    // 0x18134d061: imul r10, rdx
    r10 = t79;

    // 0x18134d077: imul r15, rdx
    r15 = t80;

    // 0x18134d085: mov rdx, r10
    rdx = v3839;

    // 0x18134d088: imul rdx, r9
    rdx = t81;

    // 0x18134d093: add r15, rdx
    r15 = t82;

    // 0x18134d09a: add rsi, r15
    rsi = t83;

    // 0x18134d0a4: mov r15, r12
    r15 = v3502;

    // 0x18134d0a7: imul rax, r12
    rax = v3782;

    // 0x18134d0f0: imul r10, r9
    r10 = v3985;

    // 0x18134d101: mov r12, r11
    r12 = v3753;

    // 0x18134d127: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2928;

    // 0x18134d12b: xor rdx, r10
    rdx = t84;

    // 0x18134d12e: imul rdx, r10
    rdx = t85;

    // 0x18134d132: mov rcx, rdx
    rcx = v4061;

    // 0x18134d135: shr rcx, 0x3c
    rcx = t86;

    // 0x18134d139: mov rbx, rdx
    rbx = v4061;

    // 0x18134d13c: shr rbx, 0x20
    rbx = t87;

    // 0x18134d140: shr rbx, cl
    rbx = t88;

    // 0x18134d143: imul r11, r14
    r11 = v4026;

    // 0x18134d14a: xor rbx, rdx
    rbx = t89;

    // 0x18134d14d: imul rbx, r10
    rbx = t90;

    // 0x18134d151: xor rbx, qword ptr [rbp - 0x20]
    rbx = t91;

    // 0x18134d163: xor r13, rdx
    r13 = t92;

    // 0x18134d166: imul r13, rdx
    r13 = t93;

    // 0x18134d16a: mov rcx, r13
    rcx = v4140;

    // 0x18134d16d: shr rcx, 0x3c
    rcx = t94;

    // 0x18134d171: mov rsi, r13
    rsi = v4140;

    // 0x18134d174: shr rsi, 0x20
    rsi = t95;

    // 0x18134d178: shr rsi, cl
    rsi = t96;

    // 0x18134d17b: xor rsi, r13
    rsi = t97;

    // 0x18134d17e: imul rsi, rdx
    rsi = t98;

    // 0x18134d182: xor rsi, r8
    rsi = t99;

    // 0x18134d185: mov r8, rsi
    r8 = v4180;

    // 0x18134d199: add rcx, rbx
    rcx = t100;

    // 0x18134d19c: imul rcx, qword ptr [rbp - 0x70]
    rcx = t101;

    // 0x18134d1a1: mov rdx, r15
    rdx = v3919;

    // 0x18134d1b5: sub rsi, rcx
    rsi = t102;

    // 0x18134d1b8: imul rsi, rdx
    rsi = v4236;

    // 0x18134d1bc: add rsi, rcx
    rsi = t103;

    // 0x18134d1bf: mov rcx, r8
    rcx = v4187;

    // 0x18134d1c2: sub rcx, rsi
    rcx = t104;

    // 0x18134d1cf: add r15, rcx
    r15 = t105;

    // 0x18134d1d2: imul r15, qword ptr [rbp - 0x30]
    r15 = t106;

    // 0x18134d1e1: mov r10, rdi
    r10 = v3635;

    // 0x18134d1e4: xor r10, r8
    r10 = t107;

    // 0x18134d1e7: imul r10, r8
    r10 = t108;

    // 0x18134d1eb: mov rcx, r10
    rcx = v4291;

    // 0x18134d1ee: shr rcx, 0x3c
    rcx = t109;

    // 0x18134d1f2: mov rdx, r10
    rdx = v4291;

    // 0x18134d1f5: shr rdx, 0x20
    rdx = t110;

    // 0x18134d1f9: shr rdx, cl
    rdx = t111;

    // 0x18134d1fc: add r15, rsi
    r15 = t112;

    // 0x18134d1ff: xor rdx, r10
    rdx = t113;

    // 0x18134d202: imul rdx, r8
    rdx = t114;

    // 0x18134d210: mov r8, rdi
    r8 = v3635;

    // 0x18134d213: xor r8, rsi
    r8 = t115;

    // 0x18134d216: imul r8, rsi
    r8 = t116;

    // 0x18134d21a: mov rcx, r8
    rcx = v4350;

    // 0x18134d21d: shr rcx, 0x3c
    rcx = t117;

    // 0x18134d221: mov r10, r8
    r10 = v4350;

    // 0x18134d224: shr r10, 0x20
    r10 = t118;

    // 0x18134d228: shr r10, cl
    r10 = t119;

    // 0x18134d22b: xor r10, r8
    r10 = t120;

    // 0x18134d22e: imul r10, rsi
    r10 = t121;

    // 0x18134d232: xor r10, rdx
    r10 = t122;

    // 0x18134d23f: xor rsi, r10
    rsi = t123;

    // 0x18134d24c: mov rbx, rdi
    rbx = v3635;

    // 0x18134d24f: xor rbx, r10
    rbx = t124;

    // 0x18134d252: imul rbx, r10
    rbx = t125;

    // 0x18134d256: mov rcx, rbx
    rcx = v4417;

    // 0x18134d259: shr rcx, 0x3c
    rcx = t126;

    // 0x18134d25d: mov r8, rbx
    r8 = v4417;

    // 0x18134d260: shr r8, 0x20
    r8 = t127;

    // 0x18134d264: shr r8, cl
    r8 = t128;

    // 0x18134d267: xor r8, rbx
    r8 = t129;

    // 0x18134d26a: imul r8, r10
    r8 = t130;

    // 0x18134d26e: xor r8, rdx
    r8 = t131;

    // 0x18134d27b: mov rbx, rdi
    rbx = v3635;

    // 0x18134d27e: xor rbx, r10
    rbx = t132;

    // 0x18134d281: imul rbx, r10
    rbx = t133;

    // 0x18134d285: mov rcx, rbx
    rcx = v4475;

    // 0x18134d288: shr rcx, 0x3c
    rcx = t134;

    // 0x18134d28c: mov r14, rbx
    r14 = v4475;

    // 0x18134d28f: shr r14, 0x20
    r14 = t135;

    // 0x18134d293: shr r14, cl
    r14 = t136;

    // 0x18134d2a0: xor rcx, r8
    rcx = t137;

    // 0x18134d2a3: or rcx, rsi
    rcx = t138;

    // 0x18134d2a6: xor r14, rbx
    r14 = t139;

    // 0x18134d2a9: imul r14, r10
    r14 = t140;

    // 0x18134d2ad: xor r14, rdx
    r14 = t141;

    // 0x18134d2ba: xor rsi, r14
    rsi = t142;

    // 0x18134d2c0: mov r14, r12
    r14 = v4006;

    // 0x18134d2d7: sub r10, r15
    r10 = t143;

    // 0x18134d2e5: imul r10, r8
    r10 = v4571;

    // 0x18134d2ec: or rsi, rcx
    rsi = t144;

    // 0x18134d2ef: sete r13b
    r13 = t145;

    // 0x18134d301: xor rdi, r8
    rdi = t146;

    // 0x18134d304: imul rdi, r8
    rdi = t147;

    // 0x18134d308: mov rcx, rdi
    rcx = v4625;

    // 0x18134d30b: shr rcx, 0x3c
    rcx = t148;

    // 0x18134d30f: mov rsi, rdi
    rsi = v4625;

    // 0x18134d312: shr rsi, 0x20
    rsi = t149;

    // 0x18134d316: shr rsi, cl
    rsi = t150;

    // 0x18134d319: and r13d, r9d
    r13 = t151;

    // 0x18134d31c: xor rsi, rdi
    rsi = t152;

    // 0x18134d31f: imul rsi, r8
    rsi = t153;

    // 0x18134d323: xor rsi, rdx
    rsi = t154;

    // 0x18134d326: sub rsi, r15
    rsi = t155;

    // 0x18134d329: sub rsi, r10
    rsi = t156;

    // 0x18134d33a: mov r11, qword ptr [rbp - 0x18]
    r11 = v3738;

    // 0x18134d33e: mov rdi, r11
    rdi = v4709;

    // 0x18134d341: xor rdi, rdx
    rdi = v4707;

    // 0x18134d348: mov rcx, rdi
    rcx = v4720;

    // 0x18134d34f: mov r8, rdi
    r8 = v4720;

    // 0x18134d363: add r12, rsi
    r12 = t157;

    // 0x18134d377: mov rsi, r11
    rsi = v4709;

    // 0x18134d37a: xor rsi, rdx
    rsi = v4770;

    // 0x18134d381: mov rcx, rsi
    rcx = v4781;

    // 0x18134d388: mov rdi, rsi
    rdi = v4781;

    // 0x18134d3b3: mov r8, r11
    r8 = v4709;

    // 0x18134d3b6: xor r8, rsi
    r8 = v4837;

    // 0x18134d3bd: mov rcx, r8
    rcx = v4848;

    // 0x18134d3c4: mov r9, r8
    r9 = v4848;

    // 0x18134d3cb: shr r9, cl
    r9 = v4863;

    // 0x18134d3e5: imul r12, r13
    r12 = t158;

    // 0x18134d3ec: mov r14, qword ptr [rbp - 0x10]
    r14 = v2826;

    // 0x18134d3f3: lea rsi, [r10 + r12]
    rsi = t159;

    // 0x18134d3f7: add rsi, r15
    rsi = t160;

    // 0x18134d404: sub r10, rsi
    r10 = t161;

    // 0x18134d40f: imul r10, r8
    r10 = v4931;

    // 0x18134d424: mov r9, r11
    r9 = v4709;

    // 0x18134d427: xor r9, rdx
    r9 = v4965;

    // 0x18134d42e: mov rcx, r9
    rcx = v4976;

    // 0x18134d435: mov rbx, r9
    rbx = v4976;

    // 0x18134d470: mov r14, rdx
    r14 = v5062;

    // 0x18134d481: xor r11, r9
    r11 = v5083;

    // 0x18134d488: mov rcx, r11
    rcx = v5092;

    // 0x18134d48f: mov rax, r11
    rax = v5092;

    // 0x18134d4aa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3622;

    // 0x18134d4ae: add rsi, rcx
    rsi = t162;

    // 0x18134d4be: mov r9, qword ptr [rbp - 0x58]
    r9 = v4216;

    // 0x18134d4c2: imul rdx, r9
    rdx = v5160;

    // 0x18134d4ff: sub rax, r15
    rax = t163;

    // 0x18134d502: sub rax, qword ptr [rbp - 0x38]
    rax = t164;

    // 0x18134d506: sub rax, r12
    rax = t165;

    // 0x18134d509: sub rax, r10
    rax = t166;

    // 0x18134d516: add rcx, rax
    rcx = t167;

    // 0x18134d519: add rsi, r10
    rsi = t168;

    // 0x18134d526: add rbx, rsi
    rbx = t169;

    // 0x18134d529: mov r15, r14
    r15 = v5123;

    // 0x18134d534: add rbx, rcx
    rbx = v5306;

    // 0x18134d54b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3637;

    // 0x18134d552: imul rax, r8
    rax = t170;

    // 0x18134d556: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3839;

    // 0x18134d564: imul rdx, rcx
    rdx = t171;

    // 0x18134d568: add rdx, rax
    rdx = t172;

    // 0x18134d575: mov rax, qword ptr [rbp - 0x70]
    rax = v3229;

    // 0x18134d579: imul r10, rax
    r10 = t173;

    // 0x18134d587: add r11, r10
    r11 = t174;

    // 0x18134d58a: imul r11, r9
    r11 = v5391;

    // 0x18134d58e: sub r10, r11
    r10 = t175;

    // 0x18134d59b: add rdi, r10
    rdi = t176;

    // 0x18134d59e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3537;

    // 0x18134d5a2: imul rdi, rsi
    rdi = t177;

    // 0x18134d5aa: sub r10, rdi
    r10 = t178;

    // 0x18134d5b7: add r14, r10
    r14 = t179;

    // 0x18134d5ba: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4579;

    // 0x18134d5c1: imul r14, rdi
    r14 = v5448;

    // 0x18134d5c9: sub r10, r14
    r10 = t180;

    // 0x18134d5d6: add r12, r10
    r12 = t181;

    // 0x18134d5d9: imul r12, r13
    r12 = t182;

    // 0x18134d5e1: mov r14, r13
    r14 = v4655;

    // 0x18134d5e4: or r14, rdi
    r14 = t183;

    // 0x18134d5e7: imul r8, rcx
    r8 = t184;

    // 0x18134d5eb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3900;

    // 0x18134d5f2: imul rcx, r14
    rcx = t185;

    // 0x18134d5f6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3866;

    // 0x18134d5fd: sub rdi, rcx
    rdi = t186;

    // 0x18134d600: add rdi, r8
    rdi = t187;

    // 0x18134d603: mov r8, qword ptr [rbp - 0x28]
    r8 = v3881;

    // 0x18134d607: sub r8, rcx
    r8 = t188;

    // 0x18134d60a: add rcx, rdx
    rcx = t189;

    // 0x18134d60d: imul r8, qword ptr [rbp - 0x20]
    r8 = v5545;

    // 0x18134d612: sub rdi, r8
    rdi = t190;

    // 0x18134d615: add rcx, r8
    rcx = t191;

    // 0x18134d61c: add rcx, rdi
    rcx = v5573;

    // 0x18134d61f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x18134d634: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3652;

    // 0x18134d63b: imul r15, rdi
    r15 = t192;

    // 0x18134d63f: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3665;

    // 0x18134d646: sub rdi, r13
    rdi = t193;

    // 0x18134d649: mov r8, rax
    r8 = v5383;

    // 0x18134d64c: imul r8, rdi
    r8 = t194;

    // 0x18134d650: add r13, r8
    r13 = t195;

    // 0x18134d653: sub r15, r13
    r15 = t196;

    // 0x18134d656: mov rcx, r9
    rcx = v5168;

    // 0x18134d659: imul r15, r9
    r15 = v5649;

    // 0x18134d65d: or rcx, rax
    rcx = t197;

    // 0x18134d660: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3639;

    // 0x18134d664: mov rax, qword ptr [rbp - 0x10]
    rax = v5049;

    // 0x18134d668: sub rdx, rax
    rdx = v5670;

    // 0x18134d66f: or rcx, rsi
    rcx = t198;

    // 0x18134d672: imul rcx, rdx
    rcx = t199;

    // 0x18134d680: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4006;

    // 0x18134d68a: lea r9, [rax + rcx]
    r9 = v5700;

    // 0x18134d68e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2792;

    // 0x18134d692: mov rdx, rbx
    rdx = v5717;

    // 0x18134d695: sub rdx, r9
    rdx = t200;

    // 0x18134d698: add rdx, rsi
    rdx = t201;

    // 0x18134d69b: mov rax, qword ptr [rbp - 0xe8]
    rax = v3704;

    // 0x18134d6a2: sub rax, r9
    rax = t202;

    // 0x18134d6a5: imul rax, r14
    rax = t203;

    // 0x18134d6a9: sub rdx, rax
    rdx = t204;

    // 0x18134d6b6: add rsi, rdx
    rsi = t205;

    // 0x18134d6b9: add rcx, rax
    rcx = t206;

    // 0x18134d6bc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5674;

    // 0x18134d6c0: sub rdx, rcx
    rdx = t207;

    // 0x18134d6c3: add rax, r9
    rax = t208;

    // 0x18134d6c6: mov r9, qword ptr [rbp - 0x20]
    r9 = v4939;

    // 0x18134d6ca: imul rsi, r9
    rsi = v5761;

    // 0x18134d6ce: sub rdx, rsi
    rdx = t209;

    // 0x18134d6d1: add rax, rsi
    rax = t210;

    // 0x18134d6d9: add rax, rdx
    rax = v5809;

    // 0x18134d6dc: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x18134d6e4: add r8, r15
    r8 = t211;

    // 0x18134d6e7: sub rdi, r8
    rdi = t212;

    // 0x18134d6f7: sub rbx, r13
    rbx = t213;

    // 0x18134d6fa: add rbx, rax
    rbx = t214;

    // 0x18134d6fd: mov rax, rdi
    rax = v5850;

    // 0x18134d700: imul rax, qword ptr [rbp - 0x30]
    rax = t215;

    // 0x18134d705: sub rbx, r15
    rbx = t216;

    // 0x18134d708: sub rbx, rax
    rbx = t217;

    // 0x18134d715: add rcx, rbx
    rcx = t218;

    // 0x18134d718: imul rcx, r14
    rcx = t219;

    // 0x18134d71c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3719;

    // 0x18134d723: sub rsi, r13
    rsi = t220;

    // 0x18134d726: sub rsi, r15
    rsi = t221;

    // 0x18134d729: sub rsi, rax
    rsi = t222;

    // 0x18134d72c: sub rsi, rcx
    rsi = t223;

    // 0x18134d72f: add rcx, rax
    rcx = t224;

    // 0x18134d732: add r15, r13
    r15 = t225;

    // 0x18134d735: sub rdi, rcx
    rdi = t226;

    // 0x18134d738: add r15, rcx
    r15 = t227;

    // 0x18134d73b: imul rsi, r9
    rsi = v5945;

    // 0x18134d73f: sub rdi, rsi
    rdi = t228;

    // 0x18134d742: add r15, rsi
    r15 = t229;

    // 0x18134d745: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5123;

    // 0x18134d74d: add r15, rdi
    r15 = v5997;

    // 0x18134d757: mov r12, rdx
    r12 = v5829;

    // 0x18134d768: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3678;

    // 0x18134d76f: imul rcx, rdi
    rcx = t230;

    // 0x18134d773: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3808;

    // 0x18134d77a: imul r8, rdi
    r8 = t231;

    // 0x18134d788: mov rsi, r8
    rsi = v6044;

    // 0x18134d78b: imul rsi, rdx
    rsi = t232;

    // 0x18134d78f: add rsi, rcx
    rsi = t233;

    // 0x18134d792: imul r8, rax
    r8 = t234;

    // 0x18134d796: or r14, r9
    r14 = t235;

    // 0x18134d79d: imul rax, rdi
    rax = t236;

    // 0x18134d7a1: mov r15, qword ptr [rbp - 0x10]
    r15 = v5049;

    // 0x18134d7a5: add rax, r15
    rax = v6077;

    // 0x18134d7a8: add rax, r8
    rax = t237;

    // 0x18134d7ab: imul rax, r14
    rax = t238;

    // 0x18134d7af: imul rdi, rdx
    rdi = t239;

    // 0x18134d7b3: add rdi, r8
    rdi = t240;

    // 0x18134d7b6: add rsi, rax
    rsi = t241;

    // 0x18134d7b9: sub rdi, rax
    rdi = t242;

    // 0x18134d7c0: mov r8, rbx
    r8 = v6005;

    // 0x18134d7c3: add rdi, rsi
    rdi = v6115;

    // 0x18134d7ce: mov al, byte ptr [rbp - 1]
    rax = t243;

    // 0x18134d7d1: mov cl, byte ptr [rbp - 3]
    rcx = t244;

    // 0x18134d7d4: or al, cl
    rax = t243;

    // 0x18134d7d6: mov dl, byte ptr [rbp - 2]
    rdx = t245;

    // 0x18134d7d9: or dl, cl
    rdx = t245;

    // 0x18134d7db: and dl, al
    rdx = t246;

    // 0x18134d7dd: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5491;

    // 0x18134d7e1: sub r10, rbx
    r10 = t247;

    // 0x18134d7ee: add rax, r10
    rax = t248;

    // 0x18134d7f1: mov rcx, r9
    rcx = v5795;

    // 0x18134d7f4: imul rax, r9
    rax = v6195;

    // 0x18134d7f8: or cl, dl
    rcx = t249;

    // 0x18134d7fa: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3691;

    // 0x18134d801: sub rdx, r15
    rdx = v6216;

    // 0x18134d804: movzx ecx, cl
    rcx = t250;

    // 0x18134d807: or rcx, r8
    rcx = v6228;

    // 0x18134d80a: imul rcx, rdx
    rcx = t251;

    // 0x18134d80e: add rcx, r15
    rcx = v6237;

    // 0x18134d819: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5216;

    // 0x18134d820: add rdx, qword ptr [rbp - 0xd0]
    rdx = t252;

    // 0x18134d827: imul rdx, qword ptr [rbp - 0x30]
    rdx = t253;

    // 0x18134d82c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5235;

    // 0x18134d830: sub rdi, rdx
    rdi = t254;

    // 0x18134d83d: add rcx, rdi
    rcx = t255;

    // 0x18134d840: add rdx, qword ptr [rbp - 0x98]
    rdx = t256;

    // 0x18134d847: mov rdi, rdx
    rdi = v6294;

    // 0x18134d854: add rdx, rdi
    rdx = t257;

    // 0x18134d85b: add rdx, rcx
    rdx = v6306;

    // 0x18134d866: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5187;

    // 0x18134d86d: add rcx, qword ptr [rbp - 0x50]
    rcx = t258;

    // 0x18134d879: sub r10, rax
    r10 = t259;

    // 0x18134d886: add rcx, r10
    rcx = t260;

    // 0x18134d88d: add r11, qword ptr [rbp - 0x110]
    r11 = t261;

    // 0x18134d894: add r11, qword ptr [rbp - 0x48]
    r11 = t262;

    // 0x18134d898: add r11, qword ptr [rbp - 0x38]
    r11 = t263;

    // 0x18134d89c: add r11, rbx
    r11 = t264;

    // 0x18134d89f: add r11, rax
    r11 = t265;

    // 0x18134d8a2: add r11, rcx
    r11 = v6412;

    // 0x18134d8af: add rax, r11
    rax = t266;

    // 0x18134d8b2: add rax, qword ptr [rbp - 0x88]
    rax = t267;

    // 0x18134d8c0: pop rbp
    rbp = v2057;

    // 0x1803a9b57: mov rsp, r12
    rsp = v6030;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5585;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5821;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6011;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6137;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6241;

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

    // 0x180121432: mov r13, r8
    r13 = v6478;

    // 0x180121435: mov r15, rcx
    r15 = v6486;

    // 0x180121438: shl r13, 0x20
    r13 = t268;

    // 0x18012143c: or r13, r9
    r13 = t269;

    // 0x180121449: mov r8, r13
    r8 = v6665;

    // 0x18012144c: imul r8, rax
    r8 = t270;

    // 0x180121450: mov rsi, r8
    rsi = v6676;

    // 0x180121453: shr rsi, 0x20
    rsi = t271;

    // 0x180121457: mov rcx, r8
    rcx = v6676;

    // 0x18012145a: shr rcx, 0x3c
    rcx = t272;

    // 0x18012145e: shr rsi, cl
    rsi = t273;

    // 0x180121461: mov rbp, rdx
    rbp = v6488;

    // 0x180121464: xor rsi, r8
    rsi = t274;

    // 0x180121467: imul rsi, rax
    rsi = t275;

    // 0x18012146b: xor rsi, r13
    rsi = t276;

    // 0x18012146e: mov r14, qword ptr [rdx + 8]
    r14 = 0x0;

    // 0x1801214c7: mov rbx, r14
    rbx = v6725;

    // 0x1801214ca: sub rbx, qword ptr [rbp]
    rbx = v6736;

    // 0x1801214d8: imul rax, rsi
    rax = t277;

    // 0x1801214e6: xor r8, rax
    r8 = t278;

    // 0x1801214e9: mov rax, rbx
    rax = v6738;

    // 0x1801214ee: idiv r8
    rax = t279;
    rdx = t280;

    // 0x1801214fb: imul rdx, rsi
    rdx = t281;

    // 0x180121509: xor rcx, rdx
    rcx = t282;

    // 0x18012150c: mov r12, rax
    r12 = v6766;

    // 0x18012150f: shr r12, cl
    r12 = t283;

    // 0x180121512: lea r9, [rax + rcx]
    r9 = t284;

    // 0x180121520: imul rcx, rsi
    rcx = t285;

    // 0x18012152e: xor rdx, rcx
    rdx = t286;

    // 0x180121531: mov rcx, rdx
    rcx = v6803;

    // 0x180121534: sub rcx, r12
    rcx = t287;

    // 0x180121537: add r12, rax
    r12 = t288;

    // 0x180121542: cmovbe r12, r9
    r12 = t289;

    // 0x180121549: cmova r12, rdx
    r12 = t290;

    // 0x18012154d: imul r8, r12
    r8 = t291;

    // 0x18012155b: imul rax, rsi
    rax = t292;

    // 0x180121569: xor rcx, r13
    rcx = t293;

    // 0x18012156c: xor rcx, rax
    rcx = t294;

    // 0x180121579: imul rax, rsi
    rax = t295;

    // 0x180121584: sub r9, rax
    r9 = t296;

    // 0x180121587: mov rdx, r8
    rdx = v6859;

    // 0x18012158a: call r9
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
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
    *(uint8_t*)0x7fff001fee7f = t304;
    *(uint8_t*)0x7fff001fee7e = t305;
    *(uint8_t*)0x7fff001fee7d = t306;
    *(uint8_t*)0x7fff001fee7c = t307;
    *(uint8_t*)0x7fff001fee7b = t308;
    *(uint8_t*)0x7fff001fee7a = t309;
    *(uint8_t*)0x7fff001fee79 = t310;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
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
    *(uint8_t*)0x7fff001feebf = t318;
    *(uint8_t*)0x7fff001feebe = t319;
    *(uint8_t*)0x7fff001feebd = t320;
    *(uint8_t*)0x7fff001feebc = t321;
    *(uint8_t*)0x7fff001feebb = t322;
    *(uint8_t*)0x7fff001feeba = t323;
    *(uint8_t*)0x7fff001feeb9 = t324;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t325;
    *(uint8_t*)0x7fff001feec6 = t326;
    *(uint8_t*)0x7fff001feec5 = t327;
    *(uint8_t*)0x7fff001feec4 = t328;
    *(uint8_t*)0x7fff001feec3 = t329;
    *(uint8_t*)0x7fff001feec2 = t330;
    *(uint8_t*)0x7fff001feec1 = t331;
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
    *(uint8_t*)0x7fff001feee7 = t332;
    *(uint8_t*)0x7fff001feee6 = t333;
    *(uint8_t*)0x7fff001feee5 = t334;
    *(uint8_t*)0x7fff001feee4 = t335;
    *(uint8_t*)0x7fff001feee3 = t336;
    *(uint8_t*)0x7fff001feee2 = t337;
    *(uint8_t*)0x7fff001feee1 = t338;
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
    *(uint8_t*)0x7fff001feeff = t339;
    *(uint8_t*)0x7fff001feefe = t340;
    *(uint8_t*)0x7fff001feefd = t341;
    *(uint8_t*)0x7fff001feefc = t342;
    *(uint8_t*)0x7fff001feefb = t343;
    *(uint8_t*)0x7fff001feefa = t344;
    *(uint8_t*)0x7fff001feef9 = t345;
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
    *(uint8_t*)0x7fff001fef0f = t346;
    *(uint8_t*)0x7fff001fef0e = t347;
    *(uint8_t*)0x7fff001fef0d = t348;
    *(uint8_t*)0x7fff001fef0c = t349;
    *(uint8_t*)0x7fff001fef0b = t350;
    *(uint8_t*)0x7fff001fef0a = t351;
    *(uint8_t*)0x7fff001fef09 = t352;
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
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef7f = t367;
    *(uint8_t*)0x7fff001fef7e = t368;
    *(uint8_t*)0x7fff001fef7d = t369;
    *(uint8_t*)0x7fff001fef7c = t370;
    *(uint8_t*)0x7fff001fef7b = t371;
    *(uint8_t*)0x7fff001fef7a = t372;
    *(uint8_t*)0x7fff001fef79 = t373;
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
    *(uint8_t*)0x7fff001fefbf = t374;
    *(uint8_t*)0x7fff001fefbe = t375;
    *(uint8_t*)0x7fff001fefbd = t376;
    *(uint8_t*)0x7fff001fefbc = t377;
    *(uint8_t*)0x7fff001fefbb = t378;
    *(uint8_t*)0x7fff001fefba = t379;
    *(uint8_t*)0x7fff001fefb9 = t380;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dea6f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810a2c53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810a2c64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18134ccb1: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18134ccc4: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x18134cce4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe47e03ab27e9f96;

    // 0x18134cced: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2826;

    // 0x18134cd26: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e9dfc66d836b913;

    // 0x18134cd39: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e9dfc66d836b914;

    // 0x18134cd3f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2913;

    // 0x18134cdb5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t381;
    *(uint8_t*)0x7fff001fede6 = t382;
    *(uint8_t*)0x7fff001fede5 = t383;
    *(uint8_t*)0x7fff001fede4 = t384;
    *(uint8_t*)0x7fff001fede3 = t385;
    *(uint8_t*)0x7fff001fede2 = t386;
    *(uint8_t*)0x7fff001fede1 = t387;
    *(uint64_t*)0x7fff001fede0 = v2928;

    // 0x18134cddb: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t388;
    *(uint8_t*)0x7fff001fee16 = t389;
    *(uint8_t*)0x7fff001fee15 = t390;
    *(uint8_t*)0x7fff001fee14 = t391;
    *(uint8_t*)0x7fff001fee13 = t392;
    *(uint8_t*)0x7fff001fee12 = t393;
    *(uint8_t*)0x7fff001fee11 = t394;
    *(uint64_t*)0x7fff001fee10 = v3013;

    // 0x18134ce30: cmp r14, rcx
    *(bytes<0>*)<sym> = t395;

    // 0x18134ce3b: and ecx, ebx
    *(bytes<0>*)<sym> = t396;

    // 0x18134ce77: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x18134cef6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xa0;

    // 0x18134cf3f: cmp r15, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x18134cf4c: movzx ecx, bl
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x18134cf4f: and r11d, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x18134cf55: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t401;
    *(uint8_t*)0x7fff001fee06 = t402;
    *(uint8_t*)0x7fff001fee05 = t403;
    *(uint8_t*)0x7fff001fee04 = t404;
    *(uint8_t*)0x7fff001fee03 = t405;
    *(uint8_t*)0x7fff001fee02 = t406;
    *(uint8_t*)0x7fff001fee01 = t407;
    *(uint64_t*)0x7fff001fee00 = v3537;

    // 0x18134cf80: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t408;
    *(uint8_t*)0x7fff001fedc6 = t409;
    *(uint8_t*)0x7fff001fedc5 = t410;
    *(uint8_t*)0x7fff001fedc4 = t411;
    *(uint8_t*)0x7fff001fedc3 = t412;
    *(uint8_t*)0x7fff001fedc2 = t413;
    *(uint8_t*)0x7fff001fedc1 = t414;
    *(uint64_t*)0x7fff001fedc0 = v3229;

    // 0x18134cf90: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t415;
    *(uint8_t*)0x7fff001fed26 = t416;
    *(uint8_t*)0x7fff001fed25 = t417;
    *(uint8_t*)0x7fff001fed24 = t418;
    *(uint8_t*)0x7fff001fed23 = t419;
    *(uint8_t*)0x7fff001fed22 = t420;
    *(uint8_t*)0x7fff001fed21 = t421;
    *(uint64_t*)0x7fff001fed20 = v3603;

    // 0x18134cf9a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3622;

    // 0x18134cfaa: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t422;
    *(uint8_t*)0x7fff001fedce = t423;
    *(uint8_t*)0x7fff001fedcd = t424;
    *(uint8_t*)0x7fff001fedcc = t425;
    *(uint8_t*)0x7fff001fedcb = t426;
    *(uint8_t*)0x7fff001fedca = t427;
    *(uint8_t*)0x7fff001fedc9 = t428;
    *(uint64_t*)0x7fff001fedc8 = v3639;

    // 0x18134cfb5: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t429;
    *(uint8_t*)0x7fff001fed5e = t430;
    *(uint8_t*)0x7fff001fed5d = t431;
    *(uint8_t*)0x7fff001fed5c = t432;
    *(uint8_t*)0x7fff001fed5b = t433;
    *(uint8_t*)0x7fff001fed5a = t434;
    *(uint8_t*)0x7fff001fed59 = t435;
    *(uint64_t*)0x7fff001fed58 = v3652;

    // 0x18134cfc3: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t436;
    *(uint8_t*)0x7fff001fed56 = t437;
    *(uint8_t*)0x7fff001fed55 = t438;
    *(uint8_t*)0x7fff001fed54 = t439;
    *(uint8_t*)0x7fff001fed53 = t440;
    *(uint8_t*)0x7fff001fed52 = t441;
    *(uint8_t*)0x7fff001fed51 = t442;
    *(uint64_t*)0x7fff001fed50 = v3665;

    // 0x18134cfd1: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t443;
    *(uint8_t*)0x7fff001fed36 = t444;
    *(uint8_t*)0x7fff001fed35 = t445;
    *(uint8_t*)0x7fff001fed34 = t446;
    *(uint8_t*)0x7fff001fed33 = t447;
    *(uint8_t*)0x7fff001fed32 = t448;
    *(uint8_t*)0x7fff001fed31 = t449;
    *(uint64_t*)0x7fff001fed30 = v3678;

    // 0x18134cfdf: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3691;

    // 0x18134cfed: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3704;

    // 0x18134cfff: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3719;

    // 0x18134d012: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3738;

    // 0x18134d050: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t450;
    *(uint8_t*)0x7fff001fed46 = t451;
    *(uint8_t*)0x7fff001fed45 = t452;
    *(uint8_t*)0x7fff001fed44 = t453;
    *(uint8_t*)0x7fff001fed43 = t405;
    *(uint8_t*)0x7fff001fed42 = t406;
    *(uint8_t*)0x7fff001fed41 = t407;
    *(uint64_t*)0x7fff001fed40 = v3808;

    // 0x18134d05a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v3637;

    // 0x18134d065: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t461;
    *(uint8_t*)0x7fff001fedee = t462;
    *(uint8_t*)0x7fff001feded = t463;
    *(uint8_t*)0x7fff001fedec = t464;
    *(uint8_t*)0x7fff001fedeb = t465;
    *(uint8_t*)0x7fff001fedea = t466;
    *(uint8_t*)0x7fff001fede9 = t467;
    *(uint64_t*)0x7fff001fede8 = v3839;

    // 0x18134d08c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t468;
    *(uint8_t*)0x7fff001fed6e = t469;
    *(uint8_t*)0x7fff001fed6d = t470;
    *(uint8_t*)0x7fff001fed6c = t471;
    *(uint8_t*)0x7fff001fed6b = t472;
    *(uint8_t*)0x7fff001fed6a = t473;
    *(uint8_t*)0x7fff001fed69 = t474;
    *(uint64_t*)0x7fff001fed68 = v3866;

    // 0x18134d096: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t475;
    *(uint8_t*)0x7fff001fee0e = t476;
    *(uint8_t*)0x7fff001fee0d = t477;
    *(uint8_t*)0x7fff001fee0c = t478;
    *(uint8_t*)0x7fff001fee0b = t479;
    *(uint8_t*)0x7fff001fee0a = t480;
    *(uint8_t*)0x7fff001fee09 = t481;
    *(uint64_t*)0x7fff001fee08 = v3881;

    // 0x18134d09d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t482;
    *(uint8_t*)0x7fff001fed76 = t483;
    *(uint8_t*)0x7fff001fed75 = t484;
    *(uint8_t*)0x7fff001fed74 = t485;
    *(uint8_t*)0x7fff001fed73 = t486;
    *(uint8_t*)0x7fff001fed72 = t487;
    *(uint8_t*)0x7fff001fed71 = t488;
    *(uint64_t*)0x7fff001fed70 = v3900;

    // 0x18134d0b5: cmp r11, r9
    *(bytes<0>*)<sym> = 0x1480802f860f6487;

    // 0x18134d0b8: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18134d0c9: cmp r11, r10
    *(bytes<0>*)<sym> = 0x1480802f860f6488;

    // 0x18134d155: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t489;
    *(uint8_t*)0x7fff001fede6 = t490;
    *(uint8_t*)0x7fff001fede5 = t491;
    *(uint8_t*)0x7fff001fede4 = t492;
    *(uint8_t*)0x7fff001fede3 = t493;
    *(uint8_t*)0x7fff001fede2 = t494;
    *(uint8_t*)0x7fff001fede1 = t495;
    *(uint64_t*)0x7fff001fede0 = v4113;

    // 0x18134d188: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t496;
    *(uint8_t*)0x7fff001fed66 = t497;
    *(uint8_t*)0x7fff001fed65 = t498;
    *(uint8_t*)0x7fff001fed64 = t499;
    *(uint8_t*)0x7fff001fed63 = t500;
    *(uint8_t*)0x7fff001fed62 = t501;
    *(uint8_t*)0x7fff001fed61 = t502;
    *(uint64_t*)0x7fff001fed60 = v4180;

    // 0x18134d1a7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4216;

    // 0x18134d2c3: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0xdf;
    *(uint8_t*)0x7fff001fed8e = 0x18;
    *(uint8_t*)0x7fff001fed8d = 0x97;
    *(uint8_t*)0x7fff001fed8c = 0x91;
    *(uint8_t*)0x7fff001fed8b = 0x89;
    *(uint8_t*)0x7fff001fed8a = 0x64;
    *(uint8_t*)0x7fff001fed89 = 0xba;
    *(uint64_t*)0x7fff001fed88 = v4006;

    // 0x18134d2de: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4579;

    // 0x18134d2f3: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t503;
    *(uint8_t*)0x7fff001fee2e = t503;

    // 0x18134d319: and r13d, r9d
    *(bytes<0>*)<sym> = t504;

    // 0x18134d32c: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v4592;

    // 0x18134d40b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4939;

    // 0x18134d458: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9699c0419be1dca;

    // 0x18134d469: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5049;

    // 0x18134d473: add qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t475;
    *(uint8_t*)0x7fff001fee0e = t476;
    *(uint8_t*)0x7fff001fee0d = t477;
    *(uint8_t*)0x7fff001fee0c = t478;
    *(uint8_t*)0x7fff001fee0b = t479;
    *(uint8_t*)0x7fff001fee0a = t480;
    *(uint8_t*)0x7fff001fee09 = t481;
    *(uint64_t*)0x7fff001fee08 = v3881;

    // 0x18134d4c6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xe1;
    *(uint8_t*)0x7fff001fed9e = 0x81;
    *(uint8_t*)0x7fff001fed9d = 0xb5;
    *(uint8_t*)0x7fff001fed9c = 0x46;
    *(uint8_t*)0x7fff001fed9b = 0x3b;
    *(uint8_t*)0x7fff001fed9a = 0x95;
    *(uint8_t*)0x7fff001fed99 = 0x84;
    *(uint64_t*)0x7fff001fed98 = v5170;

    // 0x18134d4da: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xd0;
    *(uint8_t*)0x7fff001fed96 = 0xdb;
    *(uint8_t*)0x7fff001fed95 = 0xe0;
    *(uint8_t*)0x7fff001fed94 = 0x73;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0x5a;
    *(uint8_t*)0x7fff001fed91 = 0x5d;
    *(uint64_t*)0x7fff001fed90 = v5187;

    // 0x18134d4f1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xf5;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0x2a;
    *(uint8_t*)0x7fff001feda4 = 0xa1;
    *(uint8_t*)0x7fff001feda3 = 0x20;
    *(uint8_t*)0x7fff001feda2 = 0xc5;
    *(uint8_t*)0x7fff001feda1 = 0x14;
    *(uint64_t*)0x7fff001feda0 = v5216;

    // 0x18134d4fb: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x52;
    *(uint8_t*)0x7fff001fedf6 = 0x6e;
    *(uint8_t*)0x7fff001fedf5 = 0x17;
    *(uint8_t*)0x7fff001fedf4 = 0xd1;
    *(uint8_t*)0x7fff001fedf3 = 0xaa;
    *(uint8_t*)0x7fff001fedf2 = 0x98;
    *(uint8_t*)0x7fff001fedf1 = 0xfa;
    *(uint64_t*)0x7fff001fedf0 = v5235;

    // 0x18134d52c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5123;

    // 0x18134d537: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t512;
    *(uint8_t*)0x7fff001fedae = t513;
    *(uint8_t*)0x7fff001fedad = t514;
    *(uint8_t*)0x7fff001fedac = t515;
    *(uint8_t*)0x7fff001fedab = t516;
    *(uint8_t*)0x7fff001fedaa = t517;
    *(uint8_t*)0x7fff001feda9 = t518;
    *(uint64_t*)0x7fff001feda8 = v5331;

    // 0x18134d5a6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t519;
    *(uint8_t*)0x7fff001fedee = t520;
    *(uint8_t*)0x7fff001feded = t521;
    *(uint8_t*)0x7fff001fedec = t522;
    *(uint8_t*)0x7fff001fedeb = t523;
    *(uint8_t*)0x7fff001fedea = t524;
    *(uint8_t*)0x7fff001fede9 = t525;
    *(uint64_t*)0x7fff001fede8 = v5423;

    // 0x18134d5c5: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t526;
    *(uint8_t*)0x7fff001fedfe = t527;
    *(uint8_t*)0x7fff001fedfd = t528;
    *(uint8_t*)0x7fff001fedfc = t529;
    *(uint8_t*)0x7fff001fedfb = t530;
    *(uint8_t*)0x7fff001fedfa = t531;
    *(uint8_t*)0x7fff001fedf9 = t532;
    *(uint64_t*)0x7fff001fedf8 = v5458;

    // 0x18134d5dd: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t533;
    *(uint8_t*)0x7fff001fedb6 = t534;
    *(uint8_t*)0x7fff001fedb5 = t535;
    *(uint8_t*)0x7fff001fedb4 = t536;
    *(uint8_t*)0x7fff001fedb3 = t537;
    *(uint8_t*)0x7fff001fedb2 = t538;
    *(uint8_t*)0x7fff001fedb1 = t539;
    *(uint64_t*)0x7fff001fedb0 = v5491;

    // 0x18134d623: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t512;
    *(uint8_t*)0x7fff001fee46 = t513;
    *(uint8_t*)0x7fff001fee45 = t514;
    *(uint8_t*)0x7fff001fee44 = t515;
    *(uint8_t*)0x7fff001fee43 = t516;
    *(uint8_t*)0x7fff001fee42 = t517;
    *(uint8_t*)0x7fff001fee41 = t518;
    *(uint64_t*)0x7fff001fee40 = v5331;

    // 0x18134d626: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t540;
    *(uint8_t*)0x7fff001fee7e = t541;
    *(uint8_t*)0x7fff001fee7d = t542;
    *(uint8_t*)0x7fff001fee7c = t543;
    *(uint8_t*)0x7fff001fee7b = t544;
    *(uint8_t*)0x7fff001fee7a = t545;
    *(uint8_t*)0x7fff001fee79 = t546;
    *(uint64_t*)0x7fff001fee78 = v5585;

    // 0x18134d66b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t547;
    *(uint8_t*)0x7fff001fedce = t548;
    *(uint8_t*)0x7fff001fedcd = t549;
    *(uint8_t*)0x7fff001fedcc = t550;
    *(uint8_t*)0x7fff001fedcb = t551;
    *(uint8_t*)0x7fff001fedca = t552;
    *(uint8_t*)0x7fff001fedc9 = t553;
    *(uint64_t*)0x7fff001fedc8 = v5674;

    // 0x18134d6e0: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v5821;

    // 0x18134d750: mov qword ptr [rdx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t561;
    *(uint8_t*)0x7fff001feec6 = t562;
    *(uint8_t*)0x7fff001feec5 = t563;
    *(uint8_t*)0x7fff001feec4 = t564;
    *(uint8_t*)0x7fff001feec3 = t565;
    *(uint8_t*)0x7fff001feec2 = t566;
    *(uint8_t*)0x7fff001feec1 = t567;
    *(uint64_t*)0x7fff001feec0 = v6011;

    // 0x18134d7c6: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t568;
    *(uint8_t*)0x7fff001fef0e = t569;
    *(uint8_t*)0x7fff001fef0d = t570;
    *(uint8_t*)0x7fff001fef0c = t571;
    *(uint8_t*)0x7fff001fef0b = t572;
    *(uint8_t*)0x7fff001fef0a = t573;
    *(uint8_t*)0x7fff001fef09 = t574;
    *(uint64_t*)0x7fff001fef08 = v6137;

    // 0x18134d804: movzx ecx, cl
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x18134d811: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t577;
    *(uint8_t*)0x7fff001fef3e = t578;
    *(uint8_t*)0x7fff001fef3d = t579;
    *(uint8_t*)0x7fff001fef3c = t580;
    *(uint8_t*)0x7fff001fef3b = t581;
    *(uint8_t*)0x7fff001fef3a = t582;
    *(uint8_t*)0x7fff001fef39 = t583;
    *(uint64_t*)0x7fff001fef38 = v6241;

    // 0x18134d85e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t584;
    *(uint8_t*)0x7fff001fefde = t585;
    *(uint8_t*)0x7fff001fefdd = t586;
    *(uint8_t*)0x7fff001fefdc = t587;
    *(uint8_t*)0x7fff001fefdb = t588;
    *(uint8_t*)0x7fff001fefda = t589;
    *(uint8_t*)0x7fff001fefd9 = t590;
    *(uint64_t*)0x7fff001fefd8 = v6318;

    // 0x18134d871: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v6339;

    // 0x1803a9b5a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x1803a9b5f;

    // 0x1803a9b67: call 0x180121422
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x1803a9b6c;

    // 0x180121422: push r15
    *(uint8_t*)0x7fff001feff7 = t598;
    *(uint8_t*)0x7fff001feff6 = t599;
    *(uint8_t*)0x7fff001feff5 = t600;
    *(uint8_t*)0x7fff001feff4 = t601;
    *(uint8_t*)0x7fff001feff3 = t602;
    *(uint8_t*)0x7fff001feff2 = t603;
    *(uint8_t*)0x7fff001feff1 = t604;
    *(uint64_t*)0x7fff001feff0 = v6494;

    // 0x180121424: push r14
    *(uint8_t*)0x7fff001fefef = t605;
    *(uint8_t*)0x7fff001fefee = t606;
    *(uint8_t*)0x7fff001fefed = t607;
    *(uint8_t*)0x7fff001fefec = t608;
    *(uint8_t*)0x7fff001fefeb = t609;
    *(uint8_t*)0x7fff001fefea = t610;
    *(uint8_t*)0x7fff001fefe9 = t611;
    *(uint64_t*)0x7fff001fefe8 = v6498;

    // 0x180121426: push r13
    *(uint8_t*)0x7fff001fefe7 = t612;
    *(uint8_t*)0x7fff001fefe6 = t613;
    *(uint8_t*)0x7fff001fefe5 = t614;
    *(uint8_t*)0x7fff001fefe4 = t615;
    *(uint8_t*)0x7fff001fefe3 = t616;
    *(uint8_t*)0x7fff001fefe2 = t617;
    *(uint8_t*)0x7fff001fefe1 = t618;
    *(uint64_t*)0x7fff001fefe0 = v6518;

    // 0x180121428: push r12
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v6508;

    // 0x18012142a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t626;
    *(uint8_t*)0x7fff001fefd6 = t627;
    *(uint8_t*)0x7fff001fefd5 = t628;
    *(uint8_t*)0x7fff001fefd4 = t629;
    *(uint8_t*)0x7fff001fefd3 = t630;
    *(uint8_t*)0x7fff001fefd2 = t631;
    *(uint8_t*)0x7fff001fefd1 = t632;
    *(uint64_t*)0x7fff001fefd0 = v6514;

    // 0x18012142b: push rdi
    *(uint8_t*)0x7fff001fefcf = t633;
    *(uint8_t*)0x7fff001fefce = t634;
    *(uint8_t*)0x7fff001fefcd = t635;
    *(uint8_t*)0x7fff001fefcc = t636;
    *(uint8_t*)0x7fff001fefcb = t637;
    *(uint8_t*)0x7fff001fefca = t638;
    *(uint8_t*)0x7fff001fefc9 = t639;
    *(uint64_t*)0x7fff001fefc8 = v6472;

    // 0x18012142c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t640;
    *(uint8_t*)0x7fff001fefc6 = t641;
    *(uint8_t*)0x7fff001fefc5 = t642;
    *(uint8_t*)0x7fff001fefc4 = t643;
    *(uint8_t*)0x7fff001fefc3 = t644;
    *(uint8_t*)0x7fff001fefc2 = t645;
    *(uint8_t*)0x7fff001fefc1 = t646;
    *(uint64_t*)0x7fff001fefc0 = v6528;

    // 0x18012142d: push rbx
    *(uint8_t*)0x7fff001fefbf = t647;
    *(uint8_t*)0x7fff001fefbe = t648;
    *(uint8_t*)0x7fff001fefbd = t649;
    *(uint8_t*)0x7fff001fefbc = t650;
    *(uint8_t*)0x7fff001fefbb = t651;
    *(uint8_t*)0x7fff001fefba = t652;
    *(uint8_t*)0x7fff001fefb9 = t653;
    *(uint64_t*)0x7fff001fefb8 = v6506;

    // 0x180121472: cmp r14, qword ptr [rdx + 0x10]
    *(bytes<0>*)<sym> = v6725;

    // 0x1801214ec: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x18012153a: cmp r12, r9
    *(bytes<0>*)<sym> = t654;

    // 0x18012153d: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v6793;

    // 0x180121546: cmp rax, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x18012158a: call r9
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x12;
    *(uint8_t*)0x7fff001fef59 = 0x15;
    *(uint64_t*)0x7fff001fef58 = 0x18012158d;

    // 0xc3715465c7c14e7b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xc3715465c7c14e7d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xc3715465c7c14e7f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xc3715465c7c14e81: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xc3715465c7c14e83: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xc3715465c7c14e85: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xc3715465c7c14e87: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xc3715465c7c14e89: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xc3715465c7c14e8b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xc3715465c7c14e8d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xc3715465c7c14e8f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xc3715465c7c14e91: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xc3715465c7c14e93: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xc3715465c7c14e95: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xc3715465c7c14e97: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xc3715465c7c14e99: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xc3715465c7c14e9b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xc3715465c7c14e9d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xc3715465c7c14e9f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xc3715465c7c14ea1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xc3715465c7c14ea3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xc3715465c7c14ea5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xc3715465c7c14ea7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xc3715465c7c14ea9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xc3715465c7c14eab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xc3715465c7c14ead: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xc3715465c7c14eaf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xc3715465c7c14eb1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xc3715465c7c14eb3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xc3715465c7c14eb5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xc3715465c7c14eb7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xc3715465c7c14eb9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xc3715465c7c14ebb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xc3715465c7c14ebd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xc3715465c7c14ebf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xc3715465c7c14ec1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xc3715465c7c14ec3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xc3715465c7c14ec5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xc3715465c7c14ec7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xc3715465c7c14ec9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xc3715465c7c14ecb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xc3715465c7c14ecd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xc3715465c7c14ecf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;
```
