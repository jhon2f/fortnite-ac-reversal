# Devirtualized pseudocode — chain bdll_18040a1a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040a1a7` |
| seed | `0xe895896b7cd4c21e` |
| insns_emulated | `772` |
| expected_insns | `678` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 686 |
| raw mem_writes | 969 |
| stmts after lifting | 1655 |
| constant-only writes before fold | 878 |
| constant-only writes after fold  | 878 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 395 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x869d132116382e11
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2957 ^ v2955)
    t2 = (v2959 * v2955)
    t3 = (v2970 >> 0x3c)
    t4 = (v2979 >> 0x20)
    t5 = (v2981 >> (zext<64>(extract<7:0>(v2972)) & 0x3f))
    t6 = (v2997 ^ v2995)
    t7 = (v2999 * v2995)
    t8 = (v3010 >> 0x3c)
    t9 = (v3019 >> 0x20)
   t10 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
   t11 = (v2988 ^ v2966)
   t12 = (v3035 * v2955)
   t13 = (v3028 ^ v3006)
   t14 = (v3046 * v2995)
   t15 = (v3042 ^ v3053)
   t16 = (v3064 + v3057)
   t17 = (v3076 ^ v3074)
   t18 = (v3078 * v3074)
   t19 = (v3089 >> 0x3c)
   t20 = (v3098 >> 0x20)
   t21 = (v3100 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
   t22 = (v3107 ^ v3085)
   t23 = (v3114 * v3074)
   t24 = (v3121 ^ v3053)
   t25 = (v3132 ^ v3125)
   t26 = (v3143 ^ v3141)
   t27 = (v3145 * v3141)
   t28 = (v3156 >> 0x3c)
   t29 = (v3165 >> 0x20)
   t30 = (v3167 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t31 = (v3174 ^ v3152)
   t32 = (v3181 * v3141)
   t33 = (v3188 ^ v3053)
   t34 = (v3199 ^ v3192)
   t35 = (v2897 ^ v2058)
   t36 = (v3201 | v3134)
   t37 = concat(0x0, ((v3296 == 1) ? 0x1 : 0x0))
   t38 = (v2816 ^ v3300)
   t39 = (v3302 * v3300)
   t40 = (v3313 >> 0x3c)
   t41 = (v3322 >> 0x20)
   t42 = (v3324 >> (zext<64>(extract<7:0>(v3315)) & 0x3f))
   t43 = (v3331 ^ v3309)
   t44 = (v3338 * v3300)
   t45 = (v3345 ^ v3053)
   t46 = concat(0x0, ((v3364 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3370)
   t48 = (v3371 * v3066)
   t49 = (v3647 - v3382)
   t50 = (v3662 + 0x4a723)
   t51 = concat(extract<63:8>(v3382), 0x0)
   t52 = (v3678 + v3649)
   t53 = (v3906 - v3898)
   t54 = (v3916 + v3908)
   t55 = (v3971 ^ v3969)
   t56 = (v3975 * v3969)
   t57 = (v3986 >> 0x3c)
   t58 = (v3995 >> 0x20)
   t59 = (v3997 >> (zext<64>(extract<7:0>(v3988)) & 0x3f))
   t60 = (v4004 ^ v3982)
   t61 = (v4019 * v3969)
   t62 = (v4032 ^ v4030)
   t63 = (v4034 * v4030)
   t64 = (v4045 >> 0x3c)
   t65 = (v4054 >> 0x20)
   t66 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t67 = (v4063 ^ v4041)
   t68 = (v4070 * v4030)
   t69 = (v4077 ^ v4026)
   t70 = (v4090 ^ v4088)
   t71 = (v4094 * v4088)
   t72 = (v4105 >> 0x3c)
   t73 = (v4114 >> 0x20)
   t74 = (v4116 >> (zext<64>(extract<7:0>(v4107)) & 0x3f))
   t75 = (v4130 ^ v4081)
   t76 = (v4123 ^ v4101)
   t77 = (v4139 * v4088)
   t78 = (v4146 ^ v4026)
   t79 = (v4157 ^ v4150)
   t80 = (v4159 | v4132)
   t81 = (v4175 ^ v4173)
   t82 = (v4190 * v4173)
   t83 = (v4201 >> 0x3c)
   t84 = (v4210 >> 0x20)
   t85 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t86 = (v4219 ^ v4197)
   t87 = (v4226 * v4173)
   t88 = (v4233 ^ v4026)
   t89 = (v4244 ^ v4237)
   t90 = (v4273 - v4011)
   t91 = (v4246 | v4166)
   t92 = concat(0x0, ((v4312 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4320)
   t94 = (v4341 ^ v4339)
   t95 = (v4343 * v4339)
   t96 = (v4354 >> 0x3c)
   t97 = (v4363 >> 0x20)
   t98 = (v4365 >> (zext<64>(extract<7:0>(v4356)) & 0x3f))
   t99 = (v4372 ^ v4350)
  t100 = (v4379 * v4339)
  t101 = (v4386 ^ v4026)
  t102 = (v4397 - v4011)
  t103 = (v4524 - v4296)
  t104 = (v4591 + v4543)
  t105 = (v4593 * v4321)
  t106 = (v4296 + v4746)
  t107 = (v4761 + v4011)
  t108 = (v4771 - v4763)
  t109 = (v4957 - v4011)
  t110 = (v4964 - v4296)
  t111 = (v4972 - v4746)
  t112 = (v4980 - v4794)
  t113 = (v4996 + v4988)
  t114 = (v4763 + v4410)
  t115 = (v5006 + v4794)
  t116 = (v5022 + v5014)
  t117 = -(v5062)
  t118 = (v5072 + v5062)
  t119 = (v5084 - v5086)
  t120 = concat(extract<63:8>(v5014), 0x52)
  t121 = zext<?>(v5098)
  t122 = concat(extract<63:8>(v5099), 0x52)
  t123 = (v5088 * v5121)
  t124 = (v5132 - v5086)
  t125 = (v5086 + v5128)
  t126 = (v5134 - v5128)
  t127 = (v5158 + v5142)
  t128 = (v5183 * v5121)
  t129 = -(v5191)
  t130 = (v5221 + v5213)
  t131 = (v5237 - v5244)
  t132 = (v5254 + v5246)
  t133 = (v5277 + v5273)
  t134 = (v5289 - v5279)
  t135 = (v5273 + v5303)
  t136 = -(v5299)
  t137 = (v5315 - v5303)
  t138 = (v5303 + v5299)
  t139 = -(v5307)
  t140 = (v5339 * v5119)
  t141 = (v5323 - v5347)
  t142 = (v5331 + v5347)
  t143 = (v5359 + v5367)
  t144 = concat(extract<63:8>(v5119), ((v4312 == 0) ? 0x1 : 0x0))
  t145 = concat(0x0, (0x52 & ((v4312 == 0) ? 0x1 : 0x0)))
  t146 = zext<?>(v5406)
  t147 = (v5407 | v5055)
  t148 = (v5409 * v5397)
  t149 = zext<?>(v5456)
  t150 = (v5457 ^ v5431)
  t151 = -(v5461)
  t152 = concat(extract<63:8>(v5119), 0x0)
  t153 = concat(extract<63:8>(v5468), 0x1)
  t154 = concat(extract<63:8>(v5468), 0x0)
  t155 = (v5301 | v5644)
  t156 = (v5655 | v5055)
  t157 = (v5476 * v5662)
  t158 = (v5669 + v5461)
  t159 = (v5713 * v5662)
  t160 = (v5727 + v5721)
  t161 = (v5819 * v5644)
  t162 = (v5829 + v5837)
  t163 = (v5862 - v5860)
  t164 = (v5864 - v5763)
  t165 = (v5882 + v5880)
  t166 = (v5777 + v5860)
  t167 = (v5900 + v5892)
  t168 = (v5884 * v5644)
  t169 = (v5902 + v5910)
  t170 = (v5943 * v5644)
  t171 = (v5933 - v5951)
  t172 = (v5963 + v5955)
  t173 = (v5993 + v5951)
  t174 = (v6001 + v5973)
  t175 = (v6017 + v6009)
  t176 = (v6019 + v5036)
  t177 = (v6181 * v6179)
  t178 = (v6187 >> 0x20)
  t179 = (v6196 >> 0x3c)
  t180 = (v6189 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
  t181 = (v6205 ^ v6183)
  t182 = (v6212 * v6179)
  t183 = (v6219 ^ v6067)
  t184 = (v6230 * v6223)
  t185 = (v6236 ^ v6232)
  t186 = (v6245 * v6223)
  t187 = (v6251 ^ v6247)
  t188 = (v6260 * v6223)
  t189 = (v6266 ^ v6262)
  t190 = (v6285 * v6177)
  t191 = extract<127:64>((zext<?>(v6285) * zext<?>(v6177)))
  t192 = extract<63:0>(bvudiv(concat(v6288, v6287), zext<?>(v6175)))
  t193 = extract<63:0>(bvurem(concat(v6288, v6287), zext<?>(v6175)))
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2050)
  t202 = extract<55:48>(v2050)
  t203 = extract<47:40>(v2050)
  t204 = extract<39:32>(v2050)
  t205 = extract<31:24>(v2050)
  t206 = extract<23:16>(v2050)
  t207 = extract<15:8>(v2050)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2247)
  t251 = extract<55:48>(v2247)
  t252 = extract<47:40>(v2247)
  t253 = extract<39:32>(v2247)
  t254 = extract<31:24>(v2247)
  t255 = extract<23:16>(v2247)
  t256 = extract<15:8>(v2247)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v3236)
  t279 = extract<55:48>(v3236)
  t280 = extract<47:40>(v3236)
  t281 = extract<39:32>(v3236)
  t282 = extract<31:24>(v3236)
  t283 = extract<23:16>(v3236)
  t284 = extract<15:8>(v3236)
  t285 = (v3349 - v3356)
  t286 = (extract<31:0>(v3368) & extract<31:0>(v3298))
  t287 = extract<63:56>(v3382)
  t288 = extract<55:48>(v3382)
  t289 = extract<47:40>(v3382)
  t290 = extract<39:32>(v3382)
  t291 = extract<31:24>(v3382)
  t292 = extract<23:16>(v3382)
  t293 = extract<15:8>(v3382)
  t294 = extract<63:56>(v4092)
  t295 = extract<55:48>(v4092)
  t296 = extract<47:40>(v4092)
  t297 = extract<39:32>(v4092)
  t298 = extract<31:24>(v4092)
  t299 = extract<23:16>(v4092)
  t300 = extract<15:8>(v4092)
  t301 = ((v4312 == 0) ? 0x1 : 0x0)
  t302 = (0x1 & extract<31:0>(v4314))
  t303 = extract<63:56>(v4321)
  t304 = extract<55:48>(v4321)
  t305 = extract<47:40>(v4321)
  t306 = extract<39:32>(v4321)
  t307 = extract<31:24>(v4320)
  t308 = extract<23:16>(v4320)
  t309 = extract<15:8>(v4320)
  t310 = extract<63:56>(v4390)
  t311 = extract<55:48>(v4390)
  t312 = extract<47:40>(v4390)
  t313 = extract<39:32>(v4390)
  t314 = extract<31:24>(v4390)
  t315 = extract<23:16>(v4390)
  t316 = extract<15:8>(v4390)
  t317 = extract<63:56>(v4423)
  t318 = extract<55:48>(v4423)
  t319 = extract<47:40>(v4423)
  t320 = extract<39:32>(v4423)
  t321 = extract<31:24>(v4423)
  t322 = extract<23:16>(v4423)
  t323 = extract<15:8>(v4423)
  t324 = extract<63:56>(v4438)
  t325 = extract<55:48>(v4438)
  t326 = extract<47:40>(v4438)
  t327 = extract<39:32>(v4438)
  t328 = extract<31:24>(v4438)
  t329 = extract<23:16>(v4438)
  t330 = extract<15:8>(v4438)
  t331 = extract<63:56>(v4451)
  t332 = extract<55:48>(v4451)
  t333 = extract<47:40>(v4451)
  t334 = extract<39:32>(v4451)
  t335 = extract<31:24>(v4451)
  t336 = extract<23:16>(v4451)
  t337 = extract<15:8>(v4451)
  t338 = extract<63:56>(v4464)
  t339 = extract<55:48>(v4464)
  t340 = extract<47:40>(v4464)
  t341 = extract<39:32>(v4464)
  t342 = extract<31:24>(v4464)
  t343 = extract<23:16>(v4464)
  t344 = extract<15:8>(v4464)
  t345 = extract<63:56>(v4477)
  t346 = extract<55:48>(v4477)
  t347 = extract<47:40>(v4477)
  t348 = extract<39:32>(v4477)
  t349 = extract<31:24>(v4477)
  t350 = extract<23:16>(v4477)
  t351 = extract<15:8>(v4477)
  t352 = extract<63:56>(v4011)
  t353 = extract<55:48>(v4011)
  t354 = extract<47:40>(v4011)
  t355 = extract<39:32>(v4011)
  t356 = extract<31:24>(v4011)
  t357 = extract<23:16>(v4011)
  t358 = extract<15:8>(v4011)
  t359 = extract<63:56>(v5036)
  t360 = extract<55:48>(v5036)
  t361 = extract<47:40>(v5036)
  t362 = extract<39:32>(v5036)
  t363 = extract<31:24>(v5036)
  t364 = extract<23:16>(v5036)
  t365 = extract<15:8>(v5036)
  t366 = extract<31:0>(v5096)
  t367 = extract<63:56>(v5162)
  t368 = extract<55:48>(v5162)
  t369 = extract<47:40>(v5162)
  t370 = extract<39:32>(v5162)
  t371 = extract<31:24>(v5162)
  t372 = extract<23:16>(v5162)
  t373 = extract<15:8>(v5162)
  t374 = (0x52 & ((v4312 == 0) ? 0x1 : 0x0))
  t375 = zext<?>(v5405)
  t376 = (extract<31:0>(v5287) * 0x5cef7a2b)
  t377 = extract<63:56>(v5502)
  t378 = extract<55:48>(v5502)
  t379 = extract<47:40>(v5502)
  t380 = extract<39:32>(v5502)
  t381 = extract<31:24>(v5502)
  t382 = extract<23:16>(v5502)
  t383 = extract<15:8>(v5502)
  t384 = extract<63:56>(v5076)
  t385 = extract<55:48>(v5076)
  t386 = extract<47:40>(v5076)
  t387 = extract<39:32>(v5076)
  t388 = extract<31:24>(v5076)
  t389 = extract<23:16>(v5076)
  t390 = extract<15:8>(v5076)
  t391 = extract<63:56>(v5528)
  t392 = extract<55:48>(v5528)
  t393 = extract<47:40>(v5528)
  t394 = extract<39:32>(v5528)
  t395 = extract<31:24>(v5528)
  t396 = extract<23:16>(v5528)
  t397 = extract<15:8>(v5528)
  t398 = extract<63:56>(v5225)
  t399 = extract<55:48>(v5225)
  t400 = extract<47:40>(v5225)
  t401 = extract<39:32>(v5225)
  t402 = extract<31:24>(v5225)
  t403 = extract<23:16>(v5225)
  t404 = extract<15:8>(v5225)
  t405 = extract<63:56>(v5371)
  t406 = extract<55:48>(v5371)
  t407 = extract<47:40>(v5371)
  t408 = extract<39:32>(v5371)
  t409 = extract<31:24>(v5371)
  t410 = extract<23:16>(v5371)
  t411 = extract<15:8>(v5371)
  t412 = extract<63:56>(v5468)
  t413 = extract<55:48>(v5468)
  t414 = extract<47:40>(v5468)
  t415 = extract<39:32>(v5468)
  t416 = extract<31:24>(v5468)
  t417 = extract<23:16>(v5468)
  t418 = extract<15:8>(v5468)
  t419 = extract<63:56>(v5673)
  t420 = extract<55:48>(v5673)
  t421 = extract<47:40>(v5673)
  t422 = extract<39:32>(v5673)
  t423 = extract<31:24>(v5673)
  t424 = extract<23:16>(v5673)
  t425 = extract<15:8>(v5673)
  t426 = extract<63:56>(v5735)
  t427 = extract<55:48>(v5735)
  t428 = extract<47:40>(v5735)
  t429 = extract<39:32>(v5735)
  t430 = extract<31:24>(v5735)
  t431 = extract<23:16>(v5735)
  t432 = extract<15:8>(v5735)
  t433 = extract<63:56>(v5841)
  t434 = extract<55:48>(v5841)
  t435 = extract<47:40>(v5841)
  t436 = extract<39:32>(v5841)
  t437 = extract<31:24>(v5841)
  t438 = extract<23:16>(v5841)
  t439 = extract<15:8>(v5841)
  t440 = extract<63:56>(v5914)
  t441 = extract<55:48>(v5914)
  t442 = extract<47:40>(v5914)
  t443 = extract<39:32>(v5914)
  t444 = extract<31:24>(v5914)
  t445 = extract<23:16>(v5914)
  t446 = extract<15:8>(v5914)
  t447 = extract<63:56>(v6103)
  t448 = extract<55:48>(v6103)
  t449 = extract<47:40>(v6103)
  t450 = extract<39:32>(v6103)
  t451 = extract<31:24>(v6103)
  t452 = extract<23:16>(v6103)
  t453 = extract<15:8>(v6103)
  t454 = extract<63:56>(v6061)
  t455 = extract<55:48>(v6061)
  t456 = extract<47:40>(v6061)
  t457 = extract<39:32>(v6061)
  t458 = extract<31:24>(v6061)
  t459 = extract<23:16>(v6061)
  t460 = extract<15:8>(v6061)
  t461 = extract<63:56>(v6095)
  t462 = extract<55:48>(v6095)
  t463 = extract<47:40>(v6095)
  t464 = extract<39:32>(v6095)
  t465 = extract<31:24>(v6095)
  t466 = extract<23:16>(v6095)
  t467 = extract<15:8>(v6095)
  t468 = (v6253 & v6238)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18127e20d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805e96b8: mov rbp, rsp
    rbp = v2770;

    // 0x1805e96c6: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1805e96d2: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1805e96da: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1805e9707: mov rcx, rsi
    rcx = v2803;

    // 0x1805e9737: mov rbx, rsi
    rbx = v2889;

    // 0x1805e9774: mov r15, rcx
    r15 = v2945;

    // 0x1805e9781: mov r8, rax
    r8 = v2816;

    // 0x1805e9784: xor r8, rsi
    r8 = t1;

    // 0x1805e9787: imul r8, rsi
    r8 = t2;

    // 0x1805e978b: mov rcx, r8
    rcx = v2966;

    // 0x1805e978e: shr rcx, 0x3c
    rcx = t3;

    // 0x1805e9792: mov rdi, r8
    rdi = v2966;

    // 0x1805e9795: shr rdi, 0x20
    rdi = t4;

    // 0x1805e9799: shr rdi, cl
    rdi = t5;

    // 0x1805e97a6: mov r10, rax
    r10 = v2816;

    // 0x1805e97a9: xor r10, r9
    r10 = t6;

    // 0x1805e97ac: imul r10, r9
    r10 = t7;

    // 0x1805e97b0: mov rcx, r10
    rcx = v3006;

    // 0x1805e97b3: shr rcx, 0x3c
    rcx = t8;

    // 0x1805e97b7: mov rdx, r10
    rdx = v3006;

    // 0x1805e97ba: shr rdx, 0x20
    rdx = t9;

    // 0x1805e97be: shr rdx, cl
    rdx = t10;

    // 0x1805e97c1: xor rdi, r8
    rdi = t11;

    // 0x1805e97c4: imul rdi, rsi
    rdi = t12;

    // 0x1805e97c8: xor rdx, r10
    rdx = t13;

    // 0x1805e97cb: imul rdx, r9
    rdx = t14;

    // 0x1805e97cf: xor rdi, rdx
    rdi = t15;

    // 0x1805e97dc: add rsi, rdi
    rsi = t16;

    // 0x1805e97e9: mov r8, rax
    r8 = v2816;

    // 0x1805e97ec: xor r8, rdi
    r8 = t17;

    // 0x1805e97ef: imul r8, rdi
    r8 = t18;

    // 0x1805e97f3: mov rcx, r8
    rcx = v3085;

    // 0x1805e97f6: shr rcx, 0x3c
    rcx = t19;

    // 0x1805e97fa: mov r9, r8
    r9 = v3085;

    // 0x1805e97fd: shr r9, 0x20
    r9 = t20;

    // 0x1805e9801: shr r9, cl
    r9 = t21;

    // 0x1805e9804: xor r9, r8
    r9 = t22;

    // 0x1805e9807: imul r9, rdi
    r9 = t23;

    // 0x1805e980b: xor r9, rdx
    r9 = t24;

    // 0x1805e9818: xor r8, r9
    r8 = t25;

    // 0x1805e9825: mov r9, rax
    r9 = v2816;

    // 0x1805e9828: xor r9, rdi
    r9 = t26;

    // 0x1805e982b: imul r9, rdi
    r9 = t27;

    // 0x1805e982f: mov rcx, r9
    rcx = v3152;

    // 0x1805e9832: shr rcx, 0x3c
    rcx = t28;

    // 0x1805e9836: mov r10, r9
    r10 = v3152;

    // 0x1805e9839: shr r10, 0x20
    r10 = t29;

    // 0x1805e983d: shr r10, cl
    r10 = t30;

    // 0x1805e9840: xor r10, r9
    r10 = t31;

    // 0x1805e9843: imul r10, rdi
    r10 = t32;

    // 0x1805e9847: xor r10, rdx
    r10 = t33;

    // 0x1805e9854: xor rcx, r10
    rcx = t34;

    // 0x1805e985e: imul r14, r12
    r14 = v2870;

    // 0x1805e9866: mov r10, qword ptr [rbp - 0x38]
    r10 = v2673;

    // 0x1805e986a: xor rbx, qword ptr [r10 + 0x120]
    rbx = t35;

    // 0x1805e9875: imul r13, r12
    r13 = v2918;

    // 0x1805e987d: imul r15, r12
    r15 = v2953;

    // 0x1805e9887: or rcx, r8
    rcx = t36;

    // 0x1805e988a: sete dil
    rdi = t37;

    // 0x1805e9898: xor rax, r8
    rax = t38;

    // 0x1805e989b: imul rax, r8
    rax = t39;

    // 0x1805e989f: mov rcx, rax
    rcx = v3309;

    // 0x1805e98a2: shr rcx, 0x3c
    rcx = t40;

    // 0x1805e98a6: mov r9, rax
    r9 = v3309;

    // 0x1805e98a9: shr r9, 0x20
    r9 = t41;

    // 0x1805e98ad: shr r9, cl
    r9 = t42;

    // 0x1805e98b0: xor r9, rax
    r9 = t43;

    // 0x1805e98b3: imul r9, r8
    r9 = t44;

    // 0x1805e98b7: xor r9, rdx
    r9 = t45;

    // 0x1805e98cc: sete al
    rax = t46;

    // 0x1805e98cf: and eax, edi
    rax = t47;

    // 0x1805e98d1: imul rax, rsi
    rax = t48;

    // 0x1805e98d5: mov rbx, rax
    rbx = v3378;

    // 0x1805e98f8: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2411;

    // 0x1805e98ff: mov r12, r10
    r12 = v3234;

    // 0x1805e990f: mov rdi, rcx
    rdi = v3415;

    // 0x1805e9912: mov r9, rcx
    r9 = v3415;

    // 0x1805e9915: xor rdi, rsi
    rdi = v3421;

    // 0x1805e991c: mov rcx, rdi
    rcx = v3434;

    // 0x1805e9923: mov rdx, rdi
    rdx = v3434;

    // 0x1805e993e: mov r8, r9
    r8 = v3425;

    // 0x1805e9941: xor r8, rdi
    r8 = v3474;

    // 0x1805e9948: mov rcx, r8
    rcx = v3485;

    // 0x1805e994f: mov rsi, r8
    rsi = v3485;

    // 0x1805e997a: mov r8, r9
    r8 = v3425;

    // 0x1805e997d: mov r15, r9
    r15 = v3425;

    // 0x1805e9980: xor r8, rdx
    r8 = v3541;

    // 0x1805e9987: mov rcx, r8
    rcx = v3554;

    // 0x1805e998e: mov r9, r8
    r9 = v3554;

    // 0x1805e99af: mov r9, rcx
    r9 = v3603;

    // 0x1805e99b2: mov r14, r11
    r14 = v2818;

    // 0x1805e99d1: mov r10, rbx
    r10 = v3382;

    // 0x1805e99db: sub rdx, rbx
    rdx = t49;

    // 0x1805e99de: add rdx, 0x4a723
    rdx = t50;

    // 0x1805e99e5: imul rdx, rcx
    rdx = v3670;

    // 0x1805e99f3: sete bl
    rbx = t51;

    // 0x1805e9a00: mov r8, r15
    r8 = v3545;

    // 0x1805e9a0a: xor r8, rdi
    r8 = v3702;

    // 0x1805e9a11: mov rcx, r8
    rcx = v3724;

    // 0x1805e9a18: mov r9, r8
    r9 = v3724;

    // 0x1805e9a47: mov r9, rcx
    r9 = v3805;

    // 0x1805e9a54: mov r8, r15
    r8 = v3545;

    // 0x1805e9a57: xor r8, rdi
    r8 = v3809;

    // 0x1805e9a5e: mov rcx, r8
    rcx = v3820;

    // 0x1805e9a65: mov rbx, r8
    rbx = v3820;

    // 0x1805e9a8a: add rdx, r10
    rdx = t52;

    // 0x1805e9a8d: mov rax, rbx
    rax = v3880;

    // 0x1805e9a90: sub rax, rdx
    rax = t53;

    // 0x1805e9a9d: add rcx, rax
    rcx = t54;

    // 0x1805e9aa4: mov r10, rcx
    r10 = v3926;

    // 0x1805e9aca: mov r9, rcx
    r9 = v3963;

    // 0x1805e9acd: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805e9adc: mov rdi, rax
    rdi = v3967;

    // 0x1805e9adf: mov r8, rax
    r8 = v3967;

    // 0x1805e9ae2: xor rdi, rsi
    rdi = t55;

    // 0x1805e9ae5: imul rdi, rsi
    rdi = t56;

    // 0x1805e9ae9: mov rcx, rdi
    rcx = v3982;

    // 0x1805e9aec: shr rcx, 0x3c
    rcx = t57;

    // 0x1805e9af0: mov rax, rdi
    rax = v3982;

    // 0x1805e9af3: shr rax, 0x20
    rax = t58;

    // 0x1805e9af7: shr rax, cl
    rax = t59;

    // 0x1805e9afa: add r10, rdx
    r10 = v3898;

    // 0x1805e9afd: xor rax, rdi
    rax = t60;

    // 0x1805e9b00: imul rax, rsi
    rax = t61;

    // 0x1805e9b0e: mov rdi, r8
    rdi = v3973;

    // 0x1805e9b11: xor rdi, rsi
    rdi = t62;

    // 0x1805e9b14: imul rdi, rsi
    rdi = t63;

    // 0x1805e9b18: mov rcx, rdi
    rcx = v4041;

    // 0x1805e9b1b: shr rcx, 0x3c
    rcx = t64;

    // 0x1805e9b1f: mov rdx, rdi
    rdx = v4041;

    // 0x1805e9b22: shr rdx, 0x20
    rdx = t65;

    // 0x1805e9b26: shr rdx, cl
    rdx = t66;

    // 0x1805e9b29: xor rdx, rdi
    rdx = t67;

    // 0x1805e9b2c: imul rdx, rsi
    rdx = t68;

    // 0x1805e9b30: xor rdx, rax
    rdx = t69;

    // 0x1805e9b3d: mov rdi, r8
    rdi = v3973;

    // 0x1805e9b40: mov rbx, r8
    rbx = v3973;

    // 0x1805e9b43: xor rdi, rsi
    rdi = t70;

    // 0x1805e9b46: imul rdi, rsi
    rdi = t71;

    // 0x1805e9b4a: mov rcx, rdi
    rcx = v4101;

    // 0x1805e9b4d: shr rcx, 0x3c
    rcx = t72;

    // 0x1805e9b51: mov r8, rdi
    r8 = v4101;

    // 0x1805e9b54: shr r8, 0x20
    r8 = t73;

    // 0x1805e9b58: shr r8, cl
    r8 = t74;

    // 0x1805e9b65: xor rcx, rdx
    rcx = t75;

    // 0x1805e9b68: xor r8, rdi
    r8 = t76;

    // 0x1805e9b6b: imul r8, rsi
    r8 = t77;

    // 0x1805e9b6f: xor r8, rax
    r8 = t78;

    // 0x1805e9b7c: xor rdx, r8
    rdx = t79;

    // 0x1805e9b7f: or rdx, rcx
    rdx = t80;

    // 0x1805e9b8c: mov rdi, rbx
    rdi = v4092;

    // 0x1805e9b8f: mov r15, rbx
    r15 = v4092;

    // 0x1805e9b96: xor rdi, rsi
    rdi = t81;

    // 0x1805e9b99: imul rdi, rsi
    rdi = t82;

    // 0x1805e9b9d: mov rcx, rdi
    rcx = v4197;

    // 0x1805e9ba0: shr rcx, 0x3c
    rcx = t83;

    // 0x1805e9ba4: mov r8, rdi
    r8 = v4197;

    // 0x1805e9ba7: shr r8, 0x20
    r8 = t84;

    // 0x1805e9bab: shr r8, cl
    r8 = t85;

    // 0x1805e9bae: xor r8, rdi
    r8 = t86;

    // 0x1805e9bb1: imul r8, rsi
    r8 = t87;

    // 0x1805e9bb5: xor r8, rax
    r8 = t88;

    // 0x1805e9bc2: xor rcx, r8
    rcx = t89;

    // 0x1805e9bd9: sub rbx, r10
    rbx = t90;

    // 0x1805e9be7: imul rbx, rsi
    rbx = v4275;

    // 0x1805e9bed: or rcx, rdx
    rcx = t91;

    // 0x1805e9bf0: sete sil
    rsi = t92;

    // 0x1805e9bf8: and r9d, esi
    r9 = t93;

    // 0x1805e9c09: mov rsi, r15
    rsi = v4177;

    // 0x1805e9c0c: xor rsi, rdx
    rsi = t94;

    // 0x1805e9c0f: imul rsi, rdx
    rsi = t95;

    // 0x1805e9c13: mov rcx, rsi
    rcx = v4350;

    // 0x1805e9c16: shr rcx, 0x3c
    rcx = t96;

    // 0x1805e9c1a: mov rdi, rsi
    rdi = v4350;

    // 0x1805e9c1d: shr rdi, 0x20
    rdi = t97;

    // 0x1805e9c21: shr rdi, cl
    rdi = t98;

    // 0x1805e9c24: xor rdi, rsi
    rdi = t99;

    // 0x1805e9c27: imul rdi, rdx
    rdi = t100;

    // 0x1805e9c2b: xor rdi, rax
    rdi = t101;

    // 0x1805e9c2e: mov rax, rdi
    rax = v4390;

    // 0x1805e9c38: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805e9c40: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1805e9c49: mov r15, qword ptr [r12 + 0x78]
    r15 = v2048;

    // 0x1805e9c4e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1805e9c5d: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1805e9c6c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1805e9c78: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1805e9c9a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3219;

    // 0x1805e9ca6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3254;

    // 0x1805e9cae: sub rax, r10
    rax = t102;

    // 0x1805e9cb5: sub rax, rbx
    rax = t103;

    // 0x1805e9cc2: mov r13, r12
    r13 = v4522;

    // 0x1805e9cc5: xor r13, rsi
    r13 = v4551;

    // 0x1805e9ccc: mov rcx, r13
    rcx = v4562;

    // 0x1805e9cd3: mov rdx, r13
    rdx = v4562;

    // 0x1805e9ce7: add r11, rax
    r11 = t104;

    // 0x1805e9cfb: mov r13, r12
    r13 = v4522;

    // 0x1805e9cfe: xor r13, rsi
    r13 = v4612;

    // 0x1805e9d05: mov rcx, r13
    rcx = v4623;

    // 0x1805e9d0c: mov rax, r13
    rax = v4623;

    // 0x1805e9d37: mov r8, r12
    r8 = v4522;

    // 0x1805e9d3a: xor r8, rdx
    r8 = v4679;

    // 0x1805e9d41: mov rcx, r8
    rcx = v4690;

    // 0x1805e9d48: mov r13, r8
    r13 = v4690;

    // 0x1805e9d69: imul r11, r9
    r11 = t105;

    // 0x1805e9d6d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2837;

    // 0x1805e9d7a: lea r13, [rbx + r11]
    r13 = t106;

    // 0x1805e9d7e: add r13, r10
    r13 = t107;

    // 0x1805e9d8b: sub rdx, r13
    rdx = t108;

    // 0x1805e9d96: imul rdx, r8
    rdx = v4773;

    // 0x1805e9dab: mov r10, r12
    r10 = v4522;

    // 0x1805e9dae: xor r10, rsi
    r10 = v4807;

    // 0x1805e9db5: mov rcx, r10
    rcx = v4818;

    // 0x1805e9dbc: mov r9, r10
    r9 = v4818;

    // 0x1805e9de3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3269;

    // 0x1805e9e04: mov r9, r12
    r9 = v4522;

    // 0x1805e9e07: xor r9, r8
    r9 = v4906;

    // 0x1805e9e0e: mov rcx, r9
    rcx = v4917;

    // 0x1805e9e15: mov r10, r9
    r10 = v4917;

    // 0x1805e9e29: sub r10, qword ptr [rbp - 0x60]
    r10 = t109;

    // 0x1805e9e2d: sub r10, rbx
    r10 = t110;

    // 0x1805e9e30: sub r10, r11
    r10 = t111;

    // 0x1805e9e33: sub r10, rdx
    r10 = t112;

    // 0x1805e9e40: add rax, r10
    rax = t113;

    // 0x1805e9e43: add r13, qword ptr [rbp - 0x40]
    r13 = t114;

    // 0x1805e9e47: add r13, rdx
    r13 = t115;

    // 0x1805e9e54: add rcx, r13
    rcx = t116;

    // 0x1805e9e5b: add rcx, rax
    rcx = v5024;

    // 0x1805e9e62: or r14, qword ptr [rbp - 0x18]
    r14 = v4781;

    // 0x1805e9e66: mov rax, qword ptr [rbp - 0x80]
    rax = v4092;

    // 0x1805e9e6a: sub r12, rax
    r12 = t117;

    // 0x1805e9e6d: imul r12, r14
    r12 = v5064;

    // 0x1805e9e71: add r12, rax
    r12 = t118;

    // 0x1805e9e74: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4423;

    // 0x1805e9e78: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4464;

    // 0x1805e9e7c: sub rcx, rdi
    rcx = t119;

    // 0x1805e9e7f: mov r13b, byte ptr [rbp - 3]
    r13 = t120;

    // 0x1805e9e83: mov eax, r13d
    rax = t121;

    // 0x1805e9e86: or al, byte ptr [rbp - 1]
    rax = t122;

    // 0x1805e9e91: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4321;

    // 0x1805e9e95: or rdx, rbx
    rdx = v5119;

    // 0x1805e9e98: imul rcx, rdx
    rcx = t123;

    // 0x1805e9e9c: mov r8, qword ptr [rbp - 0x28]
    r8 = v3236;

    // 0x1805e9ea0: sub r8, rdi
    r8 = t124;

    // 0x1805e9ea3: add rdi, rcx
    rdi = t125;

    // 0x1805e9ea6: sub r8, rcx
    r8 = t126;

    // 0x1805e9ea9: imul r8, r14
    r8 = v5150;

    // 0x1805e9ead: add r8, rdi
    r8 = t127;

    // 0x1805e9eb4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3545;

    // 0x1805e9ebb: sub r15, r10
    r15 = v4436;

    // 0x1805e9ebe: imul r15, rdx
    r15 = t128;

    // 0x1805e9ec2: mov r9, qword ptr [rbp - 0x20]
    r9 = v4507;

    // 0x1805e9ec6: sub r9, r10
    r9 = v5195;

    // 0x1805e9ec9: sub r9, r15
    r9 = t129;

    // 0x1805e9ecc: add r15, r10
    r15 = v5191;

    // 0x1805e9ecf: imul r9, r14
    r9 = v5205;

    // 0x1805e9ed3: add r9, r15
    r9 = t130;

    // 0x1805e9ee0: mov r15, qword ptr [rbp - 0x68]
    r15 = v2818;

    // 0x1805e9ee7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4438;

    // 0x1805e9eee: sub rdx, rcx
    rdx = t131;

    // 0x1805e9efb: add r8, rdx
    r8 = t132;

    // 0x1805e9efe: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3851;

    // 0x1805e9f02: or rdi, qword ptr [rbp - 0x48]
    rdi = v3629;

    // 0x1805e9f06: imul rdi, r8
    rdi = v5256;

    // 0x1805e9f0a: mov r8, rcx
    r8 = v5244;

    // 0x1805e9f0d: add r8, rdi
    r8 = t133;

    // 0x1805e9f10: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4477;

    // 0x1805e9f17: mov rdx, rcx
    rdx = v5287;

    // 0x1805e9f1a: sub rdx, r8
    rdx = t134;

    // 0x1805e9f1d: mov r11, r8
    r11 = v5279;

    // 0x1805e9f20: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4283;

    // 0x1805e9f27: imul rdx, r8
    rdx = v5291;

    // 0x1805e9f2b: add rdi, rdx
    rdi = t135;

    // 0x1805e9f2e: sub rsi, r11
    rsi = t136;

    // 0x1805e9f31: sub rsi, rdx
    rsi = t137;

    // 0x1805e9f34: add rdx, r11
    rdx = t138;

    // 0x1805e9f37: neg rdi
    rdi = t139;

    // 0x1805e9f3a: imul rdi, rbx
    rdi = t140;

    // 0x1805e9f3e: sub rsi, rdi
    rsi = t141;

    // 0x1805e9f41: add rdx, rdi
    rdx = t142;

    // 0x1805e9f44: imul rsi, r14
    rsi = v5351;

    // 0x1805e9f48: add rdx, rsi
    rdx = t143;

    // 0x1805e9f4b: mov bl, byte ptr [rbp - 2]
    rbx = t144;

    // 0x1805e9f4e: or bl, byte ptr [rbp - 1]
    rbx = t144;

    // 0x1805e9f51: and al, bl
    rax = t145;

    // 0x1805e9f53: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4451;

    // 0x1805e9f5a: sub rsi, r10
    rsi = v5395;

    // 0x1805e9f5d: movzx eax, al
    rax = t146;

    // 0x1805e9f60: or rax, r14
    rax = t147;

    // 0x1805e9f63: imul rax, rsi
    rax = t148;

    // 0x1805e9f90: imul ecx, esi
    rcx = t149;

    // 0x1805e9f93: xor rcx, rdi
    rcx = t150;

    // 0x1805e9f96: add rax, r10
    rax = v5416;

    // 0x1805e9f99: sub r10, rcx
    r10 = t151;

    // 0x1805e9f9c: mov bl, byte ptr [rbp - 4]
    rbx = t152;

    // 0x1805e9f9f: or r13b, bl
    r13 = t120;

    // 0x1805e9fa2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3787;

    // 0x1805e9fb0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5036;

    // 0x1805e9fb4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2673;

    // 0x1805e9fbf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5162;

    // 0x1805e9fd9: mov r12, rdi
    r12 = v5504;

    // 0x1805e9fdc: setne al
    rax = t153;

    // 0x1805e9fe9: mov r11, qword ptr [rbp - 0x48]
    r11 = v3629;

    // 0x1805e9fed: imul rdx, r11
    rdx = v5578;

    // 0x1805e9ffb: imul r11, rsi
    r11 = v5586;

    // 0x1805e9fff: or al, bl
    rax = t153;

    // 0x1805ea001: and al, r13b
    rax = t154;

    // 0x1805ea011: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3851;

    // 0x1805ea019: sub r11, rsi
    r11 = v5588;

    // 0x1805ea029: imul rdi, r8
    rdi = v5632;

    // 0x1805ea02d: mov r13, qword ptr [rbp - 0x30]
    r13 = v4321;

    // 0x1805ea031: or r8, r13
    r8 = t155;

    // 0x1805ea037: or r8, rax
    r8 = v5646;

    // 0x1805ea03a: or r8, r14
    r8 = t156;

    // 0x1805ea03d: imul r10, r8
    r10 = t157;

    // 0x1805ea041: add r10, rcx
    r10 = t158;

    // 0x1805ea059: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4490;

    // 0x1805ea070: imul r9, r8
    r9 = t159;

    // 0x1805ea081: add r8, r9
    r8 = t160;

    // 0x1805ea099: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2803;

    // 0x1805ea0a0: mov r9, qword ptr [rbp - 0x40]
    r9 = v4410;

    // 0x1805ea0a7: mov r8, r9
    r8 = v5767;

    // 0x1805ea0aa: mov r15, r9
    r15 = v5767;

    // 0x1805ea0c8: add r9, rax
    r9 = v5756;

    // 0x1805ea0e5: imul rax, r13
    rax = t161;

    // 0x1805ea0e9: add r8, rax
    r8 = t162;

    // 0x1805ea0f4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3382;

    // 0x1805ea0fb: mov rax, qword ptr [rbp - 0xc0]
    rax = v4390;

    // 0x1805ea102: sub rax, r8
    rax = t163;

    // 0x1805ea105: sub rax, r10
    rax = t164;

    // 0x1805ea108: mov rbx, rax
    rbx = v5872;

    // 0x1805ea115: add rax, rbx
    rax = t165;

    // 0x1805ea118: add r15, r8
    r15 = t166;

    // 0x1805ea125: add r8, r15
    r8 = t167;

    // 0x1805ea128: imul rax, r13
    rax = t168;

    // 0x1805ea12c: add r8, rax
    r8 = t169;

    // 0x1805ea147: imul rax, r13
    rax = t170;

    // 0x1805ea14b: sub r11, rax
    r11 = t171;

    // 0x1805ea158: add r8, r11
    r8 = t172;

    // 0x1805ea15b: imul r8, r14
    r8 = v5965;

    // 0x1805ea162: add rdx, rsi
    rdx = v5977;

    // 0x1805ea168: add rdx, rax
    rdx = t173;

    // 0x1805ea16b: add rdx, r8
    rdx = t174;

    // 0x1805ea178: add rax, rdx
    rax = t175;

    // 0x1805ea17b: add rax, qword ptr [rbp - 0x10]
    rax = t176;

    // 0x1805ea186: pop rbp
    rbp = v2057;

    // 0x1803911cd: mov rsp, r12
    rsp = v5574;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5076;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5528;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5225;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5371;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5468;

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

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v5673;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5735;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6077;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6075;

    // 0x18000fb89: mov rdx, r8
    rdx = v6067;

    // 0x18000fb8c: imul rdx, rax
    rdx = t177;

    // 0x18000fb90: mov r10, rdx
    r10 = v6183;

    // 0x18000fb93: shr r10, 0x20
    r10 = t178;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6183;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t179;

    // 0x18000fb9e: shr r10, cl
    r10 = t180;

    // 0x18000fba1: xor r10, rdx
    r10 = t181;

    // 0x18000fba4: imul r10, rax
    r10 = t182;

    // 0x18000fba8: xor r10, r8
    r10 = t183;

    // 0x18000fbb5: imul rax, r10
    rax = t184;

    // 0x18000fbc3: xor rcx, rax
    rcx = t185;

    // 0x18000fbd0: imul rax, r10
    rax = t186;

    // 0x18000fbde: xor r8, rax
    r8 = t187;

    // 0x18000fbeb: imul rax, r10
    rax = t188;

    // 0x18000fbf9: xor rsi, rax
    rsi = t189;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6238;

    // 0x18000fc04: mov rax, r10
    rax = v6275;

    // 0x18000fc07: mul r9
    rax = t190;
    rdx = t191;

    // 0x18000fc0a: div r11
    rax = t192;
    rdx = t193;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t194;
    *(uint8_t*)0x7fff001fee4e = t195;
    *(uint8_t*)0x7fff001fee4d = t196;
    *(uint8_t*)0x7fff001fee4c = t197;
    *(uint8_t*)0x7fff001fee4b = t198;
    *(uint8_t*)0x7fff001fee4a = t199;
    *(uint8_t*)0x7fff001fee49 = t200;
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
    *(uint8_t*)0x7fff001fee7f = t201;
    *(uint8_t*)0x7fff001fee7e = t202;
    *(uint8_t*)0x7fff001fee7d = t203;
    *(uint8_t*)0x7fff001fee7c = t204;
    *(uint8_t*)0x7fff001fee7b = t205;
    *(uint8_t*)0x7fff001fee7a = t206;
    *(uint8_t*)0x7fff001fee79 = t207;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001feebf = t215;
    *(uint8_t*)0x7fff001feebe = t216;
    *(uint8_t*)0x7fff001feebd = t217;
    *(uint8_t*)0x7fff001feebc = t218;
    *(uint8_t*)0x7fff001feebb = t219;
    *(uint8_t*)0x7fff001feeba = t220;
    *(uint8_t*)0x7fff001feeb9 = t221;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t222;
    *(uint8_t*)0x7fff001feec6 = t223;
    *(uint8_t*)0x7fff001feec5 = t224;
    *(uint8_t*)0x7fff001feec4 = t225;
    *(uint8_t*)0x7fff001feec3 = t226;
    *(uint8_t*)0x7fff001feec2 = t227;
    *(uint8_t*)0x7fff001feec1 = t228;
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
    *(uint8_t*)0x7fff001feee7 = t229;
    *(uint8_t*)0x7fff001feee6 = t230;
    *(uint8_t*)0x7fff001feee5 = t231;
    *(uint8_t*)0x7fff001feee4 = t232;
    *(uint8_t*)0x7fff001feee3 = t233;
    *(uint8_t*)0x7fff001feee2 = t234;
    *(uint8_t*)0x7fff001feee1 = t235;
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
    *(uint8_t*)0x7fff001feeff = t236;
    *(uint8_t*)0x7fff001feefe = t237;
    *(uint8_t*)0x7fff001feefd = t238;
    *(uint8_t*)0x7fff001feefc = t239;
    *(uint8_t*)0x7fff001feefb = t240;
    *(uint8_t*)0x7fff001feefa = t241;
    *(uint8_t*)0x7fff001feef9 = t242;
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
    *(uint8_t*)0x7fff001fef0f = t243;
    *(uint8_t*)0x7fff001fef0e = t244;
    *(uint8_t*)0x7fff001fef0d = t245;
    *(uint8_t*)0x7fff001fef0c = t246;
    *(uint8_t*)0x7fff001fef0b = t247;
    *(uint8_t*)0x7fff001fef0a = t248;
    *(uint8_t*)0x7fff001fef09 = t249;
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
    *(uint8_t*)0x7fff001fef37 = t250;
    *(uint8_t*)0x7fff001fef36 = t251;
    *(uint8_t*)0x7fff001fef35 = t252;
    *(uint8_t*)0x7fff001fef34 = t253;
    *(uint8_t*)0x7fff001fef33 = t254;
    *(uint8_t*)0x7fff001fef32 = t255;
    *(uint8_t*)0x7fff001fef31 = t256;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef7f = t264;
    *(uint8_t*)0x7fff001fef7e = t265;
    *(uint8_t*)0x7fff001fef7d = t266;
    *(uint8_t*)0x7fff001fef7c = t267;
    *(uint8_t*)0x7fff001fef7b = t268;
    *(uint8_t*)0x7fff001fef7a = t269;
    *(uint8_t*)0x7fff001fef79 = t270;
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
    *(uint8_t*)0x7fff001fefbf = t271;
    *(uint8_t*)0x7fff001fefbe = t272;
    *(uint8_t*)0x7fff001fefbd = t273;
    *(uint8_t*)0x7fff001fefbc = t274;
    *(uint8_t*)0x7fff001fefbb = t275;
    *(uint8_t*)0x7fff001fefba = t276;
    *(uint8_t*)0x7fff001fefb9 = t277;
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

    // 0x18040a1be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18127e21e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18127e22f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805e96b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805e96c2: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x1805e96cb: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2803;

    // 0x1805e96ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc93e0528531b2ac;

    // 0x1805e9857: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2837;

    // 0x1805e9862: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3219;

    // 0x1805e9871: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t278;
    *(uint8_t*)0x7fff001fee0e = t279;
    *(uint8_t*)0x7fff001fee0d = t280;
    *(uint8_t*)0x7fff001fee0c = t281;
    *(uint8_t*)0x7fff001fee0b = t282;
    *(uint8_t*)0x7fff001fee0a = t283;
    *(uint8_t*)0x7fff001fee09 = t284;
    *(uint64_t*)0x7fff001fee08 = v3236;

    // 0x1805e9879: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3254;

    // 0x1805e9881: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3269;

    // 0x1805e98c4: cmp r9, rax
    *(bytes<0>*)<sym> = t285;

    // 0x1805e98cf: and eax, edi
    *(bytes<0>*)<sym> = t286;

    // 0x1805e98e2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x94b1b47ec5a10e9d;

    // 0x1805e98e5: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1805e98f5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x94b1b47ec5a10e9e;

    // 0x1805e99bb: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x52;

    // 0x1805e99c3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3629;

    // 0x1805e99d4: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t287;
    *(uint8_t*)0x7fff001fed56 = t288;
    *(uint8_t*)0x7fff001fed55 = t289;
    *(uint8_t*)0x7fff001fed54 = t290;
    *(uint8_t*)0x7fff001fed53 = t291;
    *(uint8_t*)0x7fff001fed52 = t292;
    *(uint8_t*)0x7fff001fed51 = t293;
    *(uint64_t*)0x7fff001fed50 = v3382;

    // 0x1805e99ec: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x9e;
    *(uint8_t*)0x7fff001fed66 = 0x73;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xf7;
    *(uint8_t*)0x7fff001fed63 = 0xef;
    *(uint8_t*)0x7fff001fed62 = 0xef;
    *(uint8_t*)0x7fff001fed61 = 0xdb;
    *(uint64_t*)0x7fff001fed60 = v3682;

    // 0x1805e9a03: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3545;

    // 0x1805e9a3d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x94;
    *(uint8_t*)0x7fff001fed6e = 0x4a;
    *(uint8_t*)0x7fff001fed6d = 0xa4;
    *(uint8_t*)0x7fff001fed6c = 0x69;
    *(uint8_t*)0x7fff001fed6b = 0x33;
    *(uint8_t*)0x7fff001fed6a = 0x66;
    *(uint8_t*)0x7fff001fed69 = 0x59;
    *(uint64_t*)0x7fff001fed68 = v3787;

    // 0x1805e9a75: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3851;

    // 0x1805e9a83: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0xe8;
    *(uint8_t*)0x7fff001fed5e = 0x55;
    *(uint8_t*)0x7fff001fed5d = 0x21;
    *(uint8_t*)0x7fff001fed5c = 0xeb;
    *(uint8_t*)0x7fff001fed5b = 0xdf;
    *(uint8_t*)0x7fff001fed5a = 0xc6;
    *(uint8_t*)0x7fff001fed59 = 0x2c;
    *(uint64_t*)0x7fff001fed58 = v3880;

    // 0x1805e9ab1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4feb2e5202063bb9;

    // 0x1805e9ab4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1805e9ac4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4feb2e5202063bba;

    // 0x1805e9b92: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t294;
    *(uint8_t*)0x7fff001fedb6 = t295;
    *(uint8_t*)0x7fff001fedb5 = t296;
    *(uint8_t*)0x7fff001fedb4 = t297;
    *(uint8_t*)0x7fff001fedb3 = t298;
    *(uint8_t*)0x7fff001fedb2 = t299;
    *(uint8_t*)0x7fff001fedb1 = t300;
    *(uint64_t*)0x7fff001fedb0 = v4092;

    // 0x1805e9bc8: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xcd;
    *(uint8_t*)0x7fff001fedce = 0x82;
    *(uint8_t*)0x7fff001fedcd = 0x1;
    *(uint8_t*)0x7fff001fedcc = 0xb4;
    *(uint8_t*)0x7fff001fedcb = 0xde;
    *(uint8_t*)0x7fff001fedca = 0x44;
    *(uint8_t*)0x7fff001fedc9 = 0xd6;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1805e9be0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4283;

    // 0x1805e9bf4: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t301;
    *(uint8_t*)0x7fff001fee2e = t301;

    // 0x1805e9bf8: and r9d, esi
    *(bytes<0>*)<sym> = t302;

    // 0x1805e9bfb: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t303;
    *(uint8_t*)0x7fff001fee06 = t304;
    *(uint8_t*)0x7fff001fee05 = t305;
    *(uint8_t*)0x7fff001fee04 = t306;
    *(uint8_t*)0x7fff001fee03 = t307;
    *(uint8_t*)0x7fff001fee02 = t308;
    *(uint8_t*)0x7fff001fee01 = t309;
    *(uint64_t*)0x7fff001fee00 = v4321;

    // 0x1805e9c31: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t310;
    *(uint8_t*)0x7fff001fed76 = t311;
    *(uint8_t*)0x7fff001fed75 = t312;
    *(uint8_t*)0x7fff001fed74 = t313;
    *(uint8_t*)0x7fff001fed73 = t314;
    *(uint8_t*)0x7fff001fed72 = t315;
    *(uint8_t*)0x7fff001fed71 = t316;
    *(uint64_t*)0x7fff001fed70 = v4390;

    // 0x1805e9c3c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0x7f;
    *(uint8_t*)0x7fff001fedf5 = 0xba;
    *(uint8_t*)0x7fff001fedf4 = 0x91;
    *(uint8_t*)0x7fff001fedf3 = 0xa7;
    *(uint8_t*)0x7fff001fedf2 = 0xf9;
    *(uint8_t*)0x7fff001fedf1 = 0xff;
    *(uint64_t*)0x7fff001fedf0 = v4410;

    // 0x1805e9c45: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t317;
    *(uint8_t*)0x7fff001fedbe = t318;
    *(uint8_t*)0x7fff001fedbd = t319;
    *(uint8_t*)0x7fff001fedbc = t320;
    *(uint8_t*)0x7fff001fedbb = t321;
    *(uint8_t*)0x7fff001fedba = t322;
    *(uint8_t*)0x7fff001fedb9 = t323;
    *(uint64_t*)0x7fff001fedb8 = v4423;

    // 0x1805e9c56: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
    *(uint64_t*)0x7fff001feda8 = v4438;

    // 0x1805e9c65: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t331;
    *(uint8_t*)0x7fff001fed96 = t332;
    *(uint8_t*)0x7fff001fed95 = t333;
    *(uint8_t*)0x7fff001fed94 = t334;
    *(uint8_t*)0x7fff001fed93 = t335;
    *(uint8_t*)0x7fff001fed92 = t336;
    *(uint8_t*)0x7fff001fed91 = t337;
    *(uint64_t*)0x7fff001fed90 = v4451;

    // 0x1805e9c74: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t338;
    *(uint8_t*)0x7fff001fedc6 = t339;
    *(uint8_t*)0x7fff001fedc5 = t340;
    *(uint8_t*)0x7fff001fedc4 = t341;
    *(uint8_t*)0x7fff001fedc3 = t342;
    *(uint8_t*)0x7fff001fedc2 = t343;
    *(uint8_t*)0x7fff001fedc1 = t344;
    *(uint64_t*)0x7fff001fedc0 = v4464;

    // 0x1805e9c80: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t345;
    *(uint8_t*)0x7fff001feda6 = t346;
    *(uint8_t*)0x7fff001feda5 = t347;
    *(uint8_t*)0x7fff001feda4 = t348;
    *(uint8_t*)0x7fff001feda3 = t349;
    *(uint8_t*)0x7fff001feda2 = t350;
    *(uint8_t*)0x7fff001feda1 = t351;
    *(uint64_t*)0x7fff001feda0 = v4477;

    // 0x1805e9c8f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4490;

    // 0x1805e9ca2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4507;

    // 0x1805e9cb1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t352;
    *(uint8_t*)0x7fff001fedd6 = t353;
    *(uint8_t*)0x7fff001fedd5 = t354;
    *(uint8_t*)0x7fff001fedd4 = t355;
    *(uint8_t*)0x7fff001fedd3 = t356;
    *(uint8_t*)0x7fff001fedd2 = t357;
    *(uint8_t*)0x7fff001fedd1 = t358;
    *(uint64_t*)0x7fff001fedd0 = v4011;

    // 0x1805e9d92: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4781;

    // 0x1805e9de0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa588708331eb137c;

    // 0x1805e9e5e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
    *(uint64_t*)0x7fff001fee20 = v5036;

    // 0x1805e9e83: mov eax, r13d
    *(bytes<0>*)<sym> = t366;

    // 0x1805e9eb0: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v5162;

    // 0x1805e9f5d: movzx eax, al
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x1805e9f90: imul ecx, esi
    *(bytes<0>*)<sym> = t376;

    // 0x1805e9fb8: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t377;
    *(uint8_t*)0x7fff001fee46 = t378;
    *(uint8_t*)0x7fff001fee45 = t379;
    *(uint8_t*)0x7fff001fee44 = t380;
    *(uint8_t*)0x7fff001fee43 = t381;
    *(uint8_t*)0x7fff001fee42 = t382;
    *(uint8_t*)0x7fff001fee41 = t383;
    *(uint64_t*)0x7fff001fee40 = v5502;

    // 0x1805e9fbb: mov qword ptr [rdi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
    *(uint64_t*)0x7fff001fee48 = v5076;

    // 0x1805e9fc3: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t391;
    *(uint8_t*)0x7fff001fee7e = t392;
    *(uint8_t*)0x7fff001fee7d = t393;
    *(uint8_t*)0x7fff001fee7c = t394;
    *(uint8_t*)0x7fff001fee7b = t395;
    *(uint8_t*)0x7fff001fee7a = t396;
    *(uint8_t*)0x7fff001fee79 = t397;
    *(uint64_t*)0x7fff001fee78 = v5528;

    // 0x1805e9fc7: mov qword ptr [rdi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t398;
    *(uint8_t*)0x7fff001feebe = t399;
    *(uint8_t*)0x7fff001feebd = t400;
    *(uint8_t*)0x7fff001feebc = t401;
    *(uint8_t*)0x7fff001feebb = t402;
    *(uint8_t*)0x7fff001feeba = t403;
    *(uint8_t*)0x7fff001feeb9 = t404;
    *(uint64_t*)0x7fff001feeb8 = v5225;

    // 0x1805e9fcb: mov qword ptr [rdi + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t405;
    *(uint8_t*)0x7fff001feec6 = t406;
    *(uint8_t*)0x7fff001feec5 = t407;
    *(uint8_t*)0x7fff001feec4 = t408;
    *(uint8_t*)0x7fff001feec3 = t409;
    *(uint8_t*)0x7fff001feec2 = t410;
    *(uint8_t*)0x7fff001feec1 = t411;
    *(uint64_t*)0x7fff001feec0 = v5371;

    // 0x1805e9fd2: mov qword ptr [rdi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t412;
    *(uint8_t*)0x7fff001feee6 = t413;
    *(uint8_t*)0x7fff001feee5 = t414;
    *(uint8_t*)0x7fff001feee4 = t415;
    *(uint8_t*)0x7fff001feee3 = t416;
    *(uint8_t*)0x7fff001feee2 = t417;
    *(uint8_t*)0x7fff001feee1 = t418;
    *(uint64_t*)0x7fff001feee0 = v5468;

    // 0x1805ea044: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v5673;

    // 0x1805ea084: mov qword ptr [r12 + 0x190], r8
    *(uint8_t*)0x7fff001fefd7 = t426;
    *(uint8_t*)0x7fff001fefd6 = t427;
    *(uint8_t*)0x7fff001fefd5 = t428;
    *(uint8_t*)0x7fff001fefd4 = t429;
    *(uint8_t*)0x7fff001fefd3 = t430;
    *(uint8_t*)0x7fff001fefd2 = t431;
    *(uint8_t*)0x7fff001fefd1 = t432;
    *(uint64_t*)0x7fff001fefd0 = v5735;

    // 0x1805ea0ec: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t433;
    *(uint8_t*)0x7fff001fefde = t434;
    *(uint8_t*)0x7fff001fefdd = t435;
    *(uint8_t*)0x7fff001fefdc = t436;
    *(uint8_t*)0x7fff001fefdb = t437;
    *(uint8_t*)0x7fff001fefda = t438;
    *(uint8_t*)0x7fff001fefd9 = t439;
    *(uint64_t*)0x7fff001fefd8 = v5841;

    // 0x1805ea12f: mov qword ptr [r12 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t440;
    *(uint8_t*)0x7fff001fefe6 = t441;
    *(uint8_t*)0x7fff001fefe5 = t442;
    *(uint8_t*)0x7fff001fefe4 = t443;
    *(uint8_t*)0x7fff001fefe3 = t444;
    *(uint8_t*)0x7fff001fefe2 = t445;
    *(uint8_t*)0x7fff001fefe1 = t446;
    *(uint64_t*)0x7fff001fefe0 = v5914;

    // 0x1803911d0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x1803911d5;

    // 0x1803911dd: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1803911e2;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t447;
    *(uint8_t*)0x7fff001feff6 = t448;
    *(uint8_t*)0x7fff001feff5 = t449;
    *(uint8_t*)0x7fff001feff4 = t450;
    *(uint8_t*)0x7fff001feff3 = t451;
    *(uint8_t*)0x7fff001feff2 = t452;
    *(uint8_t*)0x7fff001feff1 = t453;
    *(uint64_t*)0x7fff001feff0 = v6103;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t454;
    *(uint8_t*)0x7fff001fefee = t455;
    *(uint8_t*)0x7fff001fefed = t456;
    *(uint8_t*)0x7fff001fefec = t457;
    *(uint8_t*)0x7fff001fefeb = t458;
    *(uint8_t*)0x7fff001fefea = t459;
    *(uint8_t*)0x7fff001fefe9 = t460;
    *(uint64_t*)0x7fff001fefe8 = v6061;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t461;
    *(uint8_t*)0x7fff001fefe6 = t462;
    *(uint8_t*)0x7fff001fefe5 = t463;
    *(uint8_t*)0x7fff001fefe4 = t464;
    *(uint8_t*)0x7fff001fefe3 = t465;
    *(uint8_t*)0x7fff001fefe2 = t466;
    *(uint8_t*)0x7fff001fefe1 = t467;
    *(uint64_t*)0x7fff001fefe0 = v6095;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t468;
```
