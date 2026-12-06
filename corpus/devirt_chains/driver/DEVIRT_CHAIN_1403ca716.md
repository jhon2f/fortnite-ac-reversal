# Devirtualized pseudocode — chain driver_1403ca716

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ca716` |
| seed | `0xfe4ea06f666fb902` |
| insns_emulated | `3572` |
| expected_insns | `1071` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x130e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 996 |
| raw mem_writes | 6202 |
| stmts after lifting | 2404 |
| constant-only writes before fold | 1262 |
| constant-only writes after fold  | 1262 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 670 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1310
```

## CSE common sub-expressions

```
    t1 = (v2929 * v2914)
    t2 = (v2953 * v2931)
    t3 = extract<127:64>((0x2c72b23746cd1d06 * zext<?>(v2931)))
    t4 = zext<?>(v2974)
    t5 = zext<?>(v2979)
    t6 = zext<?>(v2990)
    t7 = zext<?>(v2993)
    t8 = zext<?>(v3001)
    t9 = zext<?>(v3006)
   t10 = zext<?>(v3025)
   t11 = zext<?>(v3034)
   t12 = (v3064 >> 0x19)
   t13 = zext<?>(v3084)
   t14 = zext<?>(v3098)
   t15 = concat(0x0, (((~(v3117) & ~(v3121)) == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3125)
   t17 = zext<?>(v3134)
   t18 = zext<?>(v3156)
   t19 = concat(0x0, ((v3182 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3190)
   t21 = (v3199 << 0x19)
   t22 = (v3035 | v3201)
   t23 = zext<?>(v3215)
   t24 = (v2969 >> 0x32)
   t25 = zext<?>(v3230)
   t26 = concat(0x0, (((~(v3277) & ~(v3281)) == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, ((v3297 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3301)
   t29 = zext<?>(v3309)
   t30 = concat(0x0, ((v3336 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3340)
   t32 = zext<?>(v3348)
   t33 = zext<?>(v3357)
   t34 = (v3358 << 0x32)
   t35 = (v3208 & v3373)
   t36 = (v3375 - v3382)
   t37 = (v3384 + v3366)
   t38 = concat(extract<63:8>(v3639), 0x0)
   t39 = (v3775 & v3624)
   t40 = (v3810 >> 0x22)
   t41 = zext<?>(v3889)
   t42 = (v3904 >> 0x17)
   t43 = zext<?>(v3931)
   t44 = zext<?>(v3934)
   t45 = zext<?>(v3942)
   t46 = zext<?>(v3950)
   t47 = (v3958 >> 0x18)
   t48 = zext<?>(v3976)
   t49 = zext<?>(v3979)
   t50 = concat(0x0, (((~(v3996) & ~(v4000)) == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4021)
   t52 = zext<?>(v4032)
   t53 = zext<?>(v4056)
   t54 = (v4048 << 0x18)
   t55 = (v3951 | v4064)
   t56 = (v4078 >> 0x30)
   t57 = concat(0x0, (((~(v4119) & ~(v4123)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4127)
   t59 = concat(0x0, ((v4148 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4152)
   t61 = zext<?>(v4160)
   t62 = zext<?>(v4239)
   t63 = zext<?>(v4248)
   t64 = (v4265 & v4071)
   t65 = (v4257 << 0x30)
   t66 = (v4267 | v4274)
   t67 = -(v4524)
   t68 = (v4496 - v4319)
   t69 = (v4516 + v4583)
   t70 = (v4608 + v4583)
   t71 = (v4652 + v4644)
   t72 = (v5139 ^ v5135)
   t73 = (v5141 * v5135)
   t74 = (v5152 >> 0x3c)
   t75 = (v5161 >> 0x20)
   t76 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
   t77 = (v5170 ^ v5148)
   t78 = (v5204 * v5135)
   t79 = (v5217 ^ v5215)
   t80 = (v5219 * v5215)
   t81 = (v5230 >> 0x3c)
   t82 = (v5239 >> 0x20)
   t83 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t84 = (v5137 ^ v5255)
   t85 = (v5259 * v5255)
   t86 = (v5270 >> 0x3c)
   t87 = (v5279 >> 0x20)
   t88 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
   t89 = (v5248 ^ v5226)
   t90 = (v5295 * v5215)
   t91 = (v5288 ^ v5266)
   t92 = (v5306 * v5255)
   t93 = (v5302 ^ v5211)
   t94 = (v5335 + v5317)
   t95 = (v5313 ^ v5211)
   t96 = (v5352 ^ v5345)
   t97 = concat(0x0, ((v5366 == 0) ? 0x1 : 0x0))
   t98 = (v5383 ^ v5381)
   t99 = (v5387 * v5381)
  t100 = (v5398 >> 0x3c)
  t101 = (v5407 >> 0x20)
  t102 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
  t103 = (v5416 ^ v5394)
  t104 = (v5423 * v5381)
  t105 = (v5430 ^ v5211)
  t106 = (v5441 ^ v5434)
  t107 = concat(0x0, ((v5455 == 0) ? 0x1 : 0x0))
  t108 = (v5450 | v5361)
  t109 = concat(0x0, ((v5471 == 1) ? 0x1 : 0x0))
  t110 = (v5477 ^ v5475)
  t111 = (v5479 * v5475)
  t112 = (v5490 >> 0x3c)
  t113 = (v5499 >> 0x20)
  t114 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t115 = (v5508 ^ v5486)
  t116 = (v5530 * v5475)
  t117 = (v5537 ^ v5211)
  t118 = concat(0x0, ((v5563 == 0) ? 0x1 : 0x0))
  t119 = concat(0x0, ((v5563 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5582)
  t121 = (v5337 * v5583)
  t122 = (v5814 - v5788)
  t123 = (v6097 - v6089)
  t124 = (v6107 + v6099)
  t125 = (v6346 - v6163)
  t126 = concat(extract<63:8>(v6089), 0x0)
  t127 = (v6082 - v6500)
  t128 = (v6510 + v6502)
  t129 = -(v6554)
  t130 = (v6575 - v6577)
  t131 = (v6677 - v6163)
  t132 = (v6695 + v6687)
  t133 = (v6752 - v6744)
  t134 = (v6787 - v6779)
  t135 = (v6163 + v6577)
  t136 = (v6829 + v6821)
  t137 = (v6864 | v5368)
  t138 = (v5457 | v6866)
  t139 = (v6882 - v6884)
  t140 = (v6912 * v6886)
  t141 = (v6943 * v6884)
  t142 = (v6945 - v6919)
  t143 = (v6919 + v6884)
  t144 = -(v6963)
  t145 = (v6979 - v6884)
  t146 = (v6999 * v7001)
  t147 = (v6981 + v7003)
  t148 = (v7056 - v7049)
  t149 = (v7066 + v7058)
  t150 = (v7078 + v7126)
  t151 = zext<?>(v7140)
  t152 = zext<?>(v7149)
  t153 = zext<?>(v7176)
  t154 = zext<?>(v7194)
  t155 = zext<?>(v7203)
  t156 = (v7195 << 0x19)
  t157 = (v7177 | v7211)
  t158 = concat(extract<63:16>(v7233), ((extract<15:0>(v3309) + extract<15:0>(v3230)) + zext<?>(v7227)))
  t159 = (v7218 & v7243)
  t160 = zext<?>(v7253)
  t161 = (v7254 << 0x32)
  t162 = (v7245 - v6880)
  t163 = (v7263 + v7256)
  t164 = -(v7001)
  t165 = (v7001 * v7356)
  t166 = concat(extract<63:8>(v7354), 0x1)
  t167 = -(v7552)
  t168 = (v7554 * v5583)
  t169 = (v7566 - v7562)
  t170 = (v7552 + v7562)
  t171 = (v7588 - v7562)
  t172 = -(v7731)
  t173 = (v7003 - v7731)
  t174 = -(v7849)
  t175 = (v7849 * v7869)
  t176 = (v7952 - v7945)
  t177 = (v7962 + v7954)
  t178 = (v7978 + v7972)
  t179 = (v8005 + v6591)
  t180 = (v8029 + v8021)
  t181 = (v8041 + v8039)
  t182 = (v8059 + v8051)
  t183 = (v8175 * v8177)
  t184 = (v8183 + v8179)
  t185 = (v8177 * v8197)
  t186 = (v8197 + v8203)
  t187 = (v8231 + v8223)
  t188 = (v8253 + v8245)
  t189 = (v8275 + v8267)
  t190 = (v8199 + v8136)
  t191 = (v8337 + v8329)
  t192 = (v8339 + v7427)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2914)
  t278 = extract<55:48>(v2914)
  t279 = extract<47:40>(v2914)
  t280 = extract<39:32>(v2914)
  t281 = extract<31:24>(v2914)
  t282 = extract<23:16>(v2914)
  t283 = extract<15:8>(v2914)
  t284 = (extract<31:0>(v2931) * 0xffffffff)
  t285 = (extract<95:64>((0x2c72b23746cd1d06 * zext<?>(v2931))) + v2974)
  t286 = extract<31:0>(v2969)
  t287 = (v2990 & 0x1ffffff)
  t288 = extract<31:0>((v2792 + v2969))
  t289 = (v3001 & 0x1ffffff)
  t290 = extract<31:24>(v3006)
  t291 = extract<23:16>(v3006)
  t292 = extract<15:8>(v3006)
  t293 = extract<7:0>(v3006)
  t294 = (v3001 + 0x488)
  t295 = (v3025 & 0x1ffffff)
  t296 = extract<63:56>(v2969)
  t297 = extract<55:48>(v2969)
  t298 = extract<47:40>(v2969)
  t299 = extract<39:32>(v2969)
  t300 = extract<31:24>(v2969)
  t301 = extract<23:16>(v2969)
  t302 = extract<15:8>(v2969)
  t303 = extract<31:0>(v3077)
  t304 = extract<63:56>(v3077)
  t305 = extract<55:48>(v3077)
  t306 = extract<47:40>(v3077)
  t307 = extract<39:32>(v3077)
  t308 = extract<31:24>(v3077)
  t309 = extract<23:16>(v3077)
  t310 = extract<15:8>(v3077)
  t311 = (v3084 & 0x1ffffff)
  t312 = (v2993 - v3006)
  t313 = (0x300000 + extract<31:0>(v3123))
  t314 = (extract<31:0>(v3077) + v3125)
  t315 = extract<63:56>(v3126)
  t316 = extract<55:48>(v3126)
  t317 = extract<47:40>(v3126)
  t318 = extract<39:32>(v3126)
  t319 = extract<31:24>(v3125)
  t320 = extract<23:16>(v3125)
  t321 = extract<15:8>(v3125)
  t322 = (v3134 & 0x1ffffff)
  t323 = extract<31:24>(v3156)
  t324 = extract<23:16>(v3156)
  t325 = extract<15:8>(v3156)
  t326 = extract<7:0>(v3156)
  t327 = (v3034 - 0x488)
  t328 = (v3134 + extract<31:0>(v3188))
  t329 = (v2979 << 0xe)
  t330 = (extract<31:0>(v3223) | v3215)
  t331 = extract<63:56>(v3247)
  t332 = extract<55:48>(v3247)
  t333 = extract<47:40>(v3247)
  t334 = extract<39:32>(v3247)
  t335 = extract<31:24>(v3230)
  t336 = extract<23:16>(v3230)
  t337 = extract<15:8>(v3230)
  t338 = (v3098 - v3156)
  t339 = (v3125 & 0x1ffffff)
  t340 = (extract<31:0>(v3299) & extract<31:0>(v3123))
  t341 = (v3301 | extract<31:0>(v3283))
  t342 = extract<31:24>(v3309)
  t343 = extract<23:16>(v3309)
  t344 = extract<15:8>(v3309)
  t345 = extract<7:0>(v3309)
  t346 = (v3190 & 0x1ffffff)
  t347 = (extract<31:0>(v3338) & extract<31:0>(v3188))
  t348 = (v3340 + v3230)
  t349 = (v3348 + v3309)
  t350 = extract<63:56>(v3557)
  t351 = extract<55:48>(v3557)
  t352 = extract<47:40>(v3557)
  t353 = extract<39:32>(v3557)
  t354 = extract<31:24>(v3557)
  t355 = extract<23:16>(v3557)
  t356 = extract<15:8>(v3557)
  t357 = extract<63:56>(v3570)
  t358 = extract<55:48>(v3570)
  t359 = extract<47:40>(v3570)
  t360 = extract<39:32>(v3570)
  t361 = extract<31:24>(v3570)
  t362 = extract<23:16>(v3570)
  t363 = extract<15:8>(v3570)
  t364 = extract<63:56>(v3583)
  t365 = extract<55:48>(v3583)
  t366 = extract<47:40>(v3583)
  t367 = extract<39:32>(v3583)
  t368 = extract<31:24>(v3583)
  t369 = extract<23:16>(v3583)
  t370 = extract<15:8>(v3583)
  t371 = extract<63:56>(v3596)
  t372 = extract<55:48>(v3596)
  t373 = extract<47:40>(v3596)
  t374 = extract<39:32>(v3596)
  t375 = extract<31:24>(v3596)
  t376 = extract<23:16>(v3596)
  t377 = extract<15:8>(v3596)
  t378 = extract<63:56>(v3626)
  t379 = extract<55:48>(v3626)
  t380 = extract<47:40>(v3626)
  t381 = extract<39:32>(v3626)
  t382 = extract<31:24>(v3626)
  t383 = extract<23:16>(v3626)
  t384 = extract<15:8>(v3626)
  t385 = extract<63:56>(v3639)
  t386 = extract<55:48>(v3639)
  t387 = extract<47:40>(v3639)
  t388 = extract<39:32>(v3639)
  t389 = extract<31:24>(v3639)
  t390 = extract<23:16>(v3639)
  t391 = extract<15:8>(v3639)
  t392 = extract<63:56>(v3652)
  t393 = extract<55:48>(v3652)
  t394 = extract<47:40>(v3652)
  t395 = extract<39:32>(v3652)
  t396 = extract<31:24>(v3652)
  t397 = extract<23:16>(v3652)
  t398 = extract<15:8>(v3652)
  t399 = extract<63:56>(v3624)
  t400 = extract<55:48>(v3624)
  t401 = extract<47:40>(v3624)
  t402 = extract<39:32>(v3624)
  t403 = extract<31:24>(v3624)
  t404 = extract<23:16>(v3624)
  t405 = extract<15:8>(v3624)
  t406 = extract<31:0>(v3872)
  t407 = extract<31:0>(v3892)
  t408 = (v3931 & 0xffffff)
  t409 = (v3889 & 0xffffff)
  t410 = extract<31:0>(v3960)
  t411 = (extract<31:0>(v3960) & 0xffffff)
  t412 = (v3934 - v3942)
  t413 = (v3976 + extract<31:0>(v4002))
  t414 = (v4021 & 0xffffff)
  t415 = (0xffffff & v4021)
  t416 = (v3979 - v4032)
  t417 = extract<31:0>(v4002)
  t418 = (v4127 & 0xffffff)
  t419 = (extract<31:0>(v4150) & extract<31:0>(v4002))
  t420 = (v4152 | extract<31:0>(v4125))
  t421 = extract<31:0>(v4080)
  t422 = (v4239 + v4160)
  t423 = extract<63:56>(v4526)
  t424 = extract<55:48>(v4526)
  t425 = extract<47:40>(v4526)
  t426 = extract<39:32>(v4526)
  t427 = extract<31:24>(v4526)
  t428 = extract<23:16>(v4526)
  t429 = extract<15:8>(v4526)
  t430 = extract<63:56>(v4545)
  t431 = extract<55:48>(v4545)
  t432 = extract<47:40>(v4545)
  t433 = extract<39:32>(v4545)
  t434 = extract<31:24>(v4545)
  t435 = extract<23:16>(v4545)
  t436 = extract<15:8>(v4545)
  t437 = extract<63:56>(v4319)
  t438 = extract<55:48>(v4319)
  t439 = extract<47:40>(v4319)
  t440 = extract<39:32>(v4319)
  t441 = extract<31:24>(v4319)
  t442 = extract<23:16>(v4319)
  t443 = extract<15:8>(v4319)
  t444 = extract<63:56>(v5317)
  t445 = extract<55:48>(v5317)
  t446 = extract<47:40>(v5317)
  t447 = extract<39:32>(v5317)
  t448 = extract<31:24>(v5317)
  t449 = extract<23:16>(v5317)
  t450 = extract<15:8>(v5317)
  t451 = extract<63:56>(v4668)
  t452 = extract<55:48>(v4668)
  t453 = extract<47:40>(v4668)
  t454 = extract<39:32>(v4668)
  t455 = extract<31:24>(v4668)
  t456 = extract<23:16>(v4668)
  t457 = extract<15:8>(v4668)
  t458 = (v5541 - v5548)
  t459 = (extract<31:0>(v5580) & extract<31:0>(v5473))
  t460 = extract<63:56>(v5583)
  t461 = extract<55:48>(v5583)
  t462 = extract<47:40>(v5583)
  t463 = extract<39:32>(v5583)
  t464 = extract<31:24>(v5582)
  t465 = extract<23:16>(v5582)
  t466 = extract<15:8>(v5582)
  t467 = extract<63:56>(v6535)
  t468 = extract<55:48>(v6535)
  t469 = extract<47:40>(v6535)
  t470 = extract<39:32>(v6535)
  t471 = extract<31:24>(v6535)
  t472 = extract<23:16>(v6535)
  t473 = extract<15:8>(v6535)
  t474 = extract<63:56>(v6556)
  t475 = extract<55:48>(v6556)
  t476 = extract<47:40>(v6556)
  t477 = extract<39:32>(v6556)
  t478 = extract<31:24>(v6556)
  t479 = extract<23:16>(v6556)
  t480 = extract<15:8>(v6556)
  t481 = extract<63:56>(v6591)
  t482 = extract<55:48>(v6591)
  t483 = extract<47:40>(v6591)
  t484 = extract<39:32>(v6591)
  t485 = extract<31:24>(v6591)
  t486 = extract<23:16>(v6591)
  t487 = extract<15:8>(v6591)
  t488 = extract<63:56>(v6845)
  t489 = extract<55:48>(v6845)
  t490 = extract<47:40>(v6845)
  t491 = extract<39:32>(v6845)
  t492 = extract<31:24>(v6845)
  t493 = extract<23:16>(v6845)
  t494 = extract<15:8>(v6845)
  t495 = (extract<31:0>(v7138) + 0x400)
  t496 = (v7140 + 0x8)
  t497 = (v7149 & 0x1ffffff)
  t498 = (v7176 - v3006)
  t499 = ((v3125 + extract<31:0>(v3077)) + zext<?>(v7186))
  t500 = (0x1ffffff & v7194)
  t501 = (v7203 - v3156)
  t502 = ((extract<15:0>(v3309) + extract<15:0>(v3230)) + zext<?>(v7227))
  t503 = zext<?>(v7252)
  t504 = extract<63:56>(v7427)
  t505 = extract<55:48>(v7427)
  t506 = extract<47:40>(v7427)
  t507 = extract<39:32>(v7427)
  t508 = extract<31:24>(v7427)
  t509 = extract<23:16>(v7427)
  t510 = extract<15:8>(v7427)
  t511 = extract<63:56>(v7039)
  t512 = extract<55:48>(v7039)
  t513 = extract<47:40>(v7039)
  t514 = extract<39:32>(v7039)
  t515 = extract<31:24>(v7039)
  t516 = extract<23:16>(v7039)
  t517 = extract<15:8>(v7039)
  t518 = extract<63:56>(v7130)
  t519 = extract<55:48>(v7130)
  t520 = extract<47:40>(v7130)
  t521 = extract<39:32>(v7130)
  t522 = extract<31:24>(v7130)
  t523 = extract<23:16>(v7130)
  t524 = extract<15:8>(v7130)
  t525 = extract<63:56>(v7391)
  t526 = extract<55:48>(v7391)
  t527 = extract<47:40>(v7391)
  t528 = extract<39:32>(v7391)
  t529 = extract<31:24>(v7391)
  t530 = extract<23:16>(v7391)
  t531 = extract<15:8>(v7391)
  t532 = extract<63:56>(v7513)
  t533 = extract<55:48>(v7513)
  t534 = extract<47:40>(v7513)
  t535 = extract<39:32>(v7513)
  t536 = extract<31:24>(v7513)
  t537 = extract<23:16>(v7513)
  t538 = extract<15:8>(v7513)
  t539 = extract<63:56>(v7712)
  t540 = extract<55:48>(v7712)
  t541 = extract<47:40>(v7712)
  t542 = extract<39:32>(v7712)
  t543 = extract<31:24>(v7712)
  t544 = extract<23:16>(v7712)
  t545 = extract<15:8>(v7712)
  t546 = extract<63:56>(v7795)
  t547 = extract<55:48>(v7795)
  t548 = extract<47:40>(v7795)
  t549 = extract<39:32>(v7795)
  t550 = extract<31:24>(v7795)
  t551 = extract<23:16>(v7795)
  t552 = extract<15:8>(v7795)
  t553 = extract<63:56>(v7830)
  t554 = extract<55:48>(v7830)
  t555 = extract<47:40>(v7830)
  t556 = extract<39:32>(v7830)
  t557 = extract<31:24>(v7830)
  t558 = extract<23:16>(v7830)
  t559 = extract<15:8>(v7830)
  t560 = extract<63:56>(v7887)
  t561 = extract<55:48>(v7887)
  t562 = extract<47:40>(v7887)
  t563 = extract<39:32>(v7887)
  t564 = extract<31:24>(v7887)
  t565 = extract<23:16>(v7887)
  t566 = extract<15:8>(v7887)
  t567 = extract<63:56>(v7922)
  t568 = extract<55:48>(v7922)
  t569 = extract<47:40>(v7922)
  t570 = extract<39:32>(v7922)
  t571 = extract<31:24>(v7922)
  t572 = extract<23:16>(v7922)
  t573 = extract<15:8>(v7922)
  t574 = extract<63:56>(v7986)
  t575 = extract<55:48>(v7986)
  t576 = extract<47:40>(v7986)
  t577 = extract<39:32>(v7986)
  t578 = extract<31:24>(v7986)
  t579 = extract<23:16>(v7986)
  t580 = extract<15:8>(v7986)
  t581 = extract<63:56>(v8073)
  t582 = extract<55:48>(v8073)
  t583 = extract<47:40>(v8073)
  t584 = extract<39:32>(v8073)
  t585 = extract<31:24>(v8073)
  t586 = extract<23:16>(v8073)
  t587 = extract<15:8>(v8073)
  t588 = extract<7:0>(v8413)
  t589 = (0x2 * extract<7:0>(v8413))
  t590 = (0x3 * extract<7:0>(v8413))
  t591 = (0x4 * extract<7:0>(v8413))
  t592 = (0x5 * extract<7:0>(v8413))
  t593 = (0x6 * extract<7:0>(v8413))
  t594 = (0x7 * extract<7:0>(v8413))
  t595 = (0x8 * extract<7:0>(v8413))
  t596 = (0x9 * extract<7:0>(v8413))
  t597 = (0xa * extract<7:0>(v8413))
  t598 = (0xb * extract<7:0>(v8413))
  t599 = (0xc * extract<7:0>(v8413))
  t600 = (0xd * extract<7:0>(v8413))
  t601 = (0xe * extract<7:0>(v8413))
  t602 = (0xf * extract<7:0>(v8413))
  t603 = (0x10 * extract<7:0>(v8413))
  t604 = (0x11 * extract<7:0>(v8413))
  t605 = (0x12 * extract<7:0>(v8413))
  t606 = (0x13 * extract<7:0>(v8413))
  t607 = (0x14 * extract<7:0>(v8413))
  t608 = (0x15 * extract<7:0>(v8413))
  t609 = (0x16 * extract<7:0>(v8413))
  t610 = (0x17 * extract<7:0>(v8413))
  t611 = (0x18 * extract<7:0>(v8413))
  t612 = (0x19 * extract<7:0>(v8413))
  t613 = (0x1a * extract<7:0>(v8413))
  t614 = (0x1b * extract<7:0>(v8413))
  t615 = (0x1c * extract<7:0>(v8413))
  t616 = (0x1d * extract<7:0>(v8413))
  t617 = (0x1e * extract<7:0>(v8413))
  t618 = (0x1f * extract<7:0>(v8413))
  t619 = (0x20 * extract<7:0>(v8413))
  t620 = (0x21 * extract<7:0>(v8413))
  t621 = (0x22 * extract<7:0>(v8413))
  t622 = (0x23 * extract<7:0>(v8413))
  t623 = (0x24 * extract<7:0>(v8413))
  t624 = (0x25 * extract<7:0>(v8413))
  t625 = (0x26 * extract<7:0>(v8413))
  t626 = (0x27 * extract<7:0>(v8413))
  t627 = (0x28 * extract<7:0>(v8413))
  t628 = (0x29 * extract<7:0>(v8413))
  t629 = (0x2a * extract<7:0>(v8413))
  t630 = (0x2b * extract<7:0>(v8413))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14241b811: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421eda48: mov rbp, rsp
    rbp = v2770;

    // 0x1421eda57: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1421edac3: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1421edae0: imul rcx, rdx
    rcx = t1;

    // 0x1421edb03: mul rcx
    rax = t2;
    rdx = t3;

    // 0x1421edb06: imul ecx, esi
    rcx = t4;

    // 0x1421edb09: add edx, ecx
    rdx = t5;

    // 0x1421edb10: mov esi, eax
    rsi = t6;

    // 0x1421edb12: and esi, ecx
    rsi = t7;

    // 0x1421edb14: lea r11d, [rdi + rax]
    r11 = t8;

    // 0x1421edb18: mov ebx, r11d
    rbx = t8;

    // 0x1421edb1b: and ebx, ecx
    rbx = t9;

    // 0x1421edb1d: mov r10d, ebx
    r10 = t9;

    // 0x1421edb2c: add r11d, r8d
    r11 = t10;

    // 0x1421edb2f: and r11d, ecx
    r11 = t11;

    // 0x1421edb32: mov r14, rdi
    r14 = v2792;

    // 0x1421edb35: mov r15, rdi
    r15 = v2792;

    // 0x1421edb43: mov rdi, rax
    rdi = v2969;

    // 0x1421edb4d: shr rdi, 0x19
    rdi = t12;

    // 0x1421edb51: mov ebx, edi
    rbx = t13;

    // 0x1421edb5a: and ebx, ecx
    rbx = t14;

    // 0x1421edb67: seta cl
    rcx = t15;

    // 0x1421edb6a: add r14d, ecx
    r14 = t16;

    // 0x1421edb6d: add edi, r14d
    rdi = t17;

    // 0x1421edb77: mov esi, edi
    rsi = t17;

    // 0x1421edb79: and esi, r9d
    rsi = t18;

    // 0x1421edb7c: mov r9d, esi
    r9 = t18;

    // 0x1421edb8a: setb sil
    rsi = t19;

    // 0x1421edb8e: add edi, esi
    rdi = t20;

    // 0x1421edb90: mov r8, rdi
    r8 = v3191;

    // 0x1421edb93: shl r8, 0x19
    r8 = t21;

    // 0x1421edb97: or r11, r8
    r11 = t22;

    // 0x1421edb9a: shl edx, 0xe
    rdx = t23;

    // 0x1421edb9d: shr rax, 0x32
    rax = t24;

    // 0x1421edba1: or eax, edx
    rax = t25;

    // 0x1421edba3: mov rdx, r15
    rdx = v3044;

    // 0x1421edbaa: add eax, edx
    rax = t25;

    // 0x1421edbac: mov r8, rax
    r8 = v3247;

    // 0x1421edbbb: seta dl
    rdx = t26;

    // 0x1421edbc7: sete al
    rax = t27;

    // 0x1421edbca: and eax, ecx
    rax = t28;

    // 0x1421edbcc: or eax, edx
    rax = t29;

    // 0x1421edbdc: sete cl
    rcx = t30;

    // 0x1421edbdf: and ecx, esi
    rcx = t31;

    // 0x1421edbe1: add ecx, r8d
    rcx = t32;

    // 0x1421edbe4: add ecx, eax
    rcx = t33;

    // 0x1421edbe6: shl rcx, 0x32
    rcx = t34;

    // 0x1421edbf4: and r11, rax
    r11 = t35;

    // 0x1421edbfe: sub r11, r14
    r11 = t36;

    // 0x1421edc01: add r11, rcx
    r11 = t37;

    // 0x1421edc37: add r9, rcx
    r9 = v3402;

    // 0x1421edc64: mov r8, r12
    r8 = v2673;

    // 0x1421edc67: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x1421edc89: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2901;

    // 0x1421edc98: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x1421edca2: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x1421edcad: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x1421edcb8: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x1421edcc3: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x1421edcd1: mov rsi, qword ptr [r8 + 0xc0]
    rsi = v2390;

    // 0x1421edcdf: mov r15, qword ptr [r8 + 0xf0]
    r15 = v2406;

    // 0x1421edce6: mov r10, qword ptr [r8 + 0xf8]
    r10 = v2053;

    // 0x1421edced: mov rsi, qword ptr [r8 + 0x120]
    rsi = v2057;

    // 0x1421edcfb: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x1421edd09: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2049;

    // 0x1421edd17: mov al, byte ptr [r11 + r14]
    rax = t38;

    // 0x1421edd1b: shr al, 1
    rax = t38;

    // 0x1421edd2e: add rdx, rdi
    rdx = v3698;

    // 0x1421edd36: sub rdx, rcx
    rdx = v3706;

    // 0x1421edd49: add r9, rcx
    r9 = v3736;

    // 0x1421edd50: add r9, rax
    r9 = v3744;

    // 0x1421edd65: mov rax, r15
    rax = v3622;

    // 0x1421edd6b: mov rsi, r10
    rsi = v3624;

    // 0x1421edd6e: and rcx, r10
    rcx = t39;

    // 0x1421edd75: mov rdx, r10
    rdx = v3624;

    // 0x1421edd7f: shr rdx, 0x22
    rdx = t40;

    // 0x1421edd87: mov rax, r15
    rax = v3622;

    // 0x1421edd97: add rax, rcx
    rax = v3806;

    // 0x1421edd9c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2914;

    // 0x1421edda8: lea r10d, [rax + r9]
    r10 = t41;

    // 0x1421eddac: mov rcx, r9
    rcx = v3872;

    // 0x1421eddaf: mov r9d, r10d
    r9 = t41;

    // 0x1421eddb2: sub r10d, edx
    r10 = t41;

    // 0x1421eddb5: mov rsi, rcx
    rsi = v3892;

    // 0x1421eddb8: shr rsi, 0x17
    rsi = t42;

    // 0x1421eddbc: mov rdx, rax
    rdx = v3862;

    // 0x1421eddca: mov edi, ecx
    rdi = t43;

    // 0x1421eddcc: and edi, esi
    rdi = t44;

    // 0x1421eddce: and r9d, esi
    r9 = t45;

    // 0x1421eddd1: and r10d, esi
    r10 = t46;

    // 0x1421eddd4: mov r15, rcx
    r15 = v3892;

    // 0x1421eddd7: shr r15, 0x18
    r15 = t47;

    // 0x1421edddb: mov r8, rax
    r8 = v3862;

    // 0x1421edde2: lea r11d, [r8 + r15]
    r11 = t48;

    // 0x1421edde6: and r15d, esi
    r15 = t49;

    // 0x1421eddee: seta bl
    rbx = t50;

    // 0x1421eddfa: add r11d, ebx
    r11 = t51;

    // 0x1421eddfd: mov r13d, r11d
    r13 = t51;

    // 0x1421ede00: and r13d, esi
    r13 = t52;

    // 0x1421ede03: sub r11d, edx
    r11 = t51;

    // 0x1421ede06: sub r11d, edi
    r11 = t51;

    // 0x1421ede09: and esi, r11d
    rsi = t53;

    // 0x1421ede0c: shl r11, 0x18
    r11 = t54;

    // 0x1421ede10: or r10, r11
    r10 = t55;

    // 0x1421ede13: mov r11, rcx
    r11 = v3892;

    // 0x1421ede16: shr r11, 0x30
    r11 = t56;

    // 0x1421ede1a: mov r9, rax
    r9 = v3862;

    // 0x1421ede2d: seta cl
    rcx = t57;

    // 0x1421ede30: add r8d, ebx
    r8 = t58;

    // 0x1421ede3d: sete r15b
    r15 = t59;

    // 0x1421ede41: and r15d, ebx
    r15 = t60;

    // 0x1421ede44: or r15d, ecx
    r15 = t61;

    // 0x1421ede65: add r9d, r11d
    r9 = t62;

    // 0x1421ede68: add r9d, r15d
    r9 = t63;

    // 0x1421ede6b: sub r9d, esi
    r9 = t63;

    // 0x1421ede78: and r11, r10
    r11 = t64;

    // 0x1421ede7b: shl r9, 0x30
    r9 = t65;

    // 0x1421ede89: mov rax, qword ptr [rbp - 0x80]
    rax = v3622;

    // 0x1421edea1: mov rdi, rax
    rdi = v4301;

    // 0x1421edea4: mov r8, rdx
    r8 = v4302;

    // 0x1421edeb1: mov rax, rcx
    rax = v4285;

    // 0x1421edeb7: or r11, r9
    r11 = t66;

    // 0x1421edeba: add rax, rdi
    rax = v4306;

    // 0x1421edeca: mov rdi, rax
    rdi = v4326;

    // 0x1421eded0: add rdi, rdi
    rdi = v4346;

    // 0x1421eded3: lea rcx, [rax + r8]
    rcx = v4342;

    // 0x1421eded7: mov rsi, rcx
    rsi = v4361;

    // 0x1421ededa: sub rcx, rdi
    rcx = v4361;

    // 0x1421edee0: mov rdi, rax
    rdi = v4326;

    // 0x1421edf2f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x1421edf43: mov rsi, r11
    rsi = v4319;

    // 0x1421edf46: neg rsi
    rsi = t67;

    // 0x1421edf50: sub rdx, r11
    rdx = t68;

    // 0x1421edf61: mov rax, rdx
    rax = v4545;

    // 0x1421edf69: mov rdx, rsi
    rdx = v4526;

    // 0x1421edf6c: sub rdx, rax
    rdx = v4581;

    // 0x1421edf6f: add rcx, rdx
    rcx = t69;

    // 0x1421edf86: add rsi, rdx
    rsi = t70;

    // 0x1421edf89: add rax, r11
    rax = v4319;

    // 0x1421edf91: add rax, rcx
    rax = v4624;

    // 0x1421edf94: sub rsi, rcx
    rsi = v4616;

    // 0x1421edfa1: add rdi, rsi
    rdi = t71;

    // 0x1421edfa4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2901;

    // 0x1421edfac: add rdi, rax
    rdi = v4636;

    // 0x1421edfbf: mov rax, r14
    rax = v4685;

    // 0x1421edfda: imul rdx, rcx
    rdx = v4705;

    // 0x1421edff5: mov rax, r14
    rax = v4685;

    // 0x1421ee008: imul rdx, rcx
    rdx = v4776;

    // 0x1421ee023: mov rax, r14
    rax = v4685;

    // 0x1421ee036: imul rdx, rcx
    rdx = v4836;

    // 0x1421ee051: mov rax, r14
    rax = v4685;

    // 0x1421ee064: imul rdx, rcx
    rdx = v4896;

    // 0x1421ee07f: mov rax, r14
    rax = v4685;

    // 0x1421ee092: imul rdx, rcx
    rdx = v4956;

    // 0x1421ee0ad: mov rax, r14
    rax = v4685;

    // 0x1421ee0c0: imul rdx, rcx
    rdx = v5016;

    // 0x1421ee0db: mov rax, r14
    rax = v4685;

    // 0x1421ee0ee: imul rdx, rcx
    rdx = v5076;

    // 0x1421ee115: imul rax, rcx
    rax = v5123;

    // 0x1421ee123: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3639;

    // 0x1421ee12a: mov rsi, r9
    rsi = v5137;

    // 0x1421ee12d: xor rsi, rdx
    rsi = t72;

    // 0x1421ee130: imul rsi, rdx
    rsi = t73;

    // 0x1421ee134: mov rcx, rsi
    rcx = v5148;

    // 0x1421ee137: shr rcx, 0x3c
    rcx = t74;

    // 0x1421ee13b: mov r14, rsi
    r14 = v5148;

    // 0x1421ee13e: shr r14, 0x20
    r14 = t75;

    // 0x1421ee142: shr r14, cl
    r14 = t76;

    // 0x1421ee14f: xor r14, rsi
    r14 = t77;

    // 0x1421ee152: imul r14, rdx
    r14 = t78;

    // 0x1421ee160: mov rax, r9
    rax = v5137;

    // 0x1421ee163: xor rax, rdx
    rax = t79;

    // 0x1421ee166: imul rax, rdx
    rax = t80;

    // 0x1421ee16a: mov rcx, rax
    rcx = v5226;

    // 0x1421ee16d: shr rcx, 0x3c
    rcx = t81;

    // 0x1421ee171: mov r8, rax
    r8 = v5226;

    // 0x1421ee174: shr r8, 0x20
    r8 = t82;

    // 0x1421ee178: shr r8, cl
    r8 = t83;

    // 0x1421ee185: mov r12, r9
    r12 = v5137;

    // 0x1421ee188: xor r9, rsi
    r9 = t84;

    // 0x1421ee18b: imul r9, rsi
    r9 = t85;

    // 0x1421ee18f: mov rcx, r9
    rcx = v5266;

    // 0x1421ee192: shr rcx, 0x3c
    rcx = t86;

    // 0x1421ee196: mov r10, r9
    r10 = v5266;

    // 0x1421ee199: shr r10, 0x20
    r10 = t87;

    // 0x1421ee19d: shr r10, cl
    r10 = t88;

    // 0x1421ee1a0: xor r8, rax
    r8 = t89;

    // 0x1421ee1a3: imul r8, rdx
    r8 = t90;

    // 0x1421ee1a7: xor r10, r9
    r10 = t91;

    // 0x1421ee1aa: imul r10, rsi
    r10 = t92;

    // 0x1421ee1ae: xor r8, r14
    r8 = t93;

    // 0x1421ee1bf: add r13, r8
    r13 = t94;

    // 0x1421ee1c2: xor r10, r14
    r10 = t95;

    // 0x1421ee1d1: xor rsi, r10
    rsi = t96;

    // 0x1421ee1d4: setne al
    rax = t97;

    // 0x1421ee1e8: mov rdx, r12
    rdx = v5257;

    // 0x1421ee1eb: mov r8, r12
    r8 = v5257;

    // 0x1421ee1ee: xor rdx, rax
    rdx = t98;

    // 0x1421ee1f1: imul rdx, rax
    rdx = t99;

    // 0x1421ee1f5: mov rcx, rdx
    rcx = v5394;

    // 0x1421ee1f8: shr rcx, 0x3c
    rcx = t100;

    // 0x1421ee1fc: mov r10, rdx
    r10 = v5394;

    // 0x1421ee1ff: shr r10, 0x20
    r10 = t101;

    // 0x1421ee203: shr r10, cl
    r10 = t102;

    // 0x1421ee206: xor r10, rdx
    r10 = t103;

    // 0x1421ee209: imul r10, rax
    r10 = t104;

    // 0x1421ee20d: xor r10, r14
    r10 = t105;

    // 0x1421ee21d: xor rcx, r10
    rcx = t106;

    // 0x1421ee220: setne r12b
    r12 = t107;

    // 0x1421ee226: or rcx, rsi
    rcx = t108;

    // 0x1421ee229: sete dl
    rdx = t109;

    // 0x1421ee236: mov rax, r8
    rax = v5385;

    // 0x1421ee239: xor rax, rsi
    rax = t110;

    // 0x1421ee23c: imul rax, rsi
    rax = t111;

    // 0x1421ee240: mov rcx, rax
    rcx = v5486;

    // 0x1421ee243: shr rcx, 0x3c
    rcx = t112;

    // 0x1421ee247: mov r10, rax
    r10 = v5486;

    // 0x1421ee24a: shr r10, 0x20
    r10 = t113;

    // 0x1421ee24e: shr r10, cl
    r10 = t114;

    // 0x1421ee25b: mov r8, qword ptr [rbp - 0x28]
    r8 = v3756;

    // 0x1421ee263: xor r10, rax
    r10 = t115;

    // 0x1421ee266: imul r10, rsi
    r10 = t116;

    // 0x1421ee26a: xor r10, r14
    r10 = t117;

    // 0x1421ee27c: setne cl
    rcx = t118;

    // 0x1421ee28c: sete r11b
    r11 = t119;

    // 0x1421ee290: and r11d, edx
    r11 = t120;

    // 0x1421ee2a4: mov r9, qword ptr [rbp - 0x80]
    r9 = v3622;

    // 0x1421ee2a8: mov r10, r9
    r10 = v5603;

    // 0x1421ee2ab: xor r10, r8
    r10 = v5601;

    // 0x1421ee2b2: mov rcx, r10
    rcx = v5614;

    // 0x1421ee2b9: mov rdi, r10
    rdi = v5614;

    // 0x1421ee2cd: mov r14, r9
    r14 = v5603;

    // 0x1421ee2d0: xor r14, rsi
    r14 = v5643;

    // 0x1421ee2d7: mov rcx, r14
    rcx = v5654;

    // 0x1421ee2de: mov rax, r14
    rax = v5654;

    // 0x1421ee310: mov rsi, r9
    rsi = v5603;

    // 0x1421ee313: xor rsi, r8
    rsi = v5721;

    // 0x1421ee31a: mov rcx, rsi
    rcx = v5732;

    // 0x1421ee321: mov rdi, rsi
    rdi = v5732;

    // 0x1421ee342: imul r13, r11
    r13 = t121;

    // 0x1421ee348: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2871;

    // 0x1421ee35c: sub r10, r13
    r10 = t122;

    // 0x1421ee373: mov rdi, r9
    rdi = v5603;

    // 0x1421ee376: xor rdi, rdx
    rdi = v5837;

    // 0x1421ee37d: mov rcx, rdi
    rcx = v5848;

    // 0x1421ee384: mov r14, rdi
    r14 = v5848;

    // 0x1421ee3b2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4736;

    // 0x1421ee3c4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4796;

    // 0x1421ee3da: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4856;

    // 0x1421ee3f0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4916;

    // 0x1421ee406: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4976;

    // 0x1421ee41f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5036;

    // 0x1421ee44b: mov rdi, rdx
    rdi = v6024;

    // 0x1421ee458: xor r9, rdx
    r9 = v6033;

    // 0x1421ee45f: mov rcx, r9
    rcx = v6042;

    // 0x1421ee466: mov r8, r9
    r8 = v6042;

    // 0x1421ee47a: add r10, r13
    r10 = v5788;

    // 0x1421ee47d: mov rax, r8
    rax = v6082;

    // 0x1421ee480: sub rax, r10
    rax = t123;

    // 0x1421ee48d: add r9, rax
    r9 = t124;

    // 0x1421ee49a: mov rsi, r11
    rsi = v5916;

    // 0x1421ee49d: xor rsi, rdx
    rsi = v6117;

    // 0x1421ee4a4: mov rcx, rsi
    rcx = v6128;

    // 0x1421ee4ab: mov rax, rsi
    rax = v6128;

    // 0x1421ee4b9: mov rbx, rdi
    rbx = v6031;

    // 0x1421ee4bc: add r9, r10
    r9 = v6089;

    // 0x1421ee4d0: mov rsi, r11
    rsi = v5916;

    // 0x1421ee4d3: mov rdi, r11
    rdi = v5916;

    // 0x1421ee4d6: xor rsi, rdx
    rsi = v6182;

    // 0x1421ee4dd: mov rcx, rsi
    rcx = v6195;

    // 0x1421ee4e4: mov r11, rsi
    r11 = v6195;

    // 0x1421ee502: mov rsi, rdi
    rsi = v6186;

    // 0x1421ee505: mov r14, rdi
    r14 = v6186;

    // 0x1421ee508: xor rsi, rdx
    rsi = v6242;

    // 0x1421ee50f: mov rcx, rsi
    rcx = v6255;

    // 0x1421ee516: mov rdi, rsi
    rdi = v6255;

    // 0x1421ee544: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x1421ee552: mov r15, qword ptr [rbp - 0x18]
    r15 = v2841;

    // 0x1421ee563: sub rax, r9
    rax = t125;

    // 0x1421ee57b: sete r10b
    r10 = t126;

    // 0x1421ee589: mov rsi, r14
    rsi = v6246;

    // 0x1421ee593: xor rsi, rdx
    rsi = v6393;

    // 0x1421ee59a: mov rcx, rsi
    rcx = v6415;

    // 0x1421ee5a1: mov rdi, rsi
    rdi = v6415;

    // 0x1421ee5ab: and r10b, r15b
    r10 = t126;

    // 0x1421ee5d1: mov rdi, rcx
    rdi = v6496;

    // 0x1421ee5d4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5317;

    // 0x1421ee5d8: sub r8, rcx
    r8 = t127;

    // 0x1421ee5e5: add rdx, r8
    rdx = t128;

    // 0x1421ee5f0: add rdx, rcx
    rdx = v6500;

    // 0x1421ee5fa: mov rcx, rdx
    rcx = v6535;

    // 0x1421ee5fd: neg rcx
    rcx = t129;

    // 0x1421ee604: mov rsi, rcx
    rsi = v6556;

    // 0x1421ee607: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3544;

    // 0x1421ee60e: sub rsi, r8
    rsi = t130;

    // 0x1421ee61b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5185;

    // 0x1421ee61f: add rsi, qword ptr [rcx + rdx]
    rsi = v6579;

    // 0x1421ee637: mov rsi, r14
    rsi = v6246;

    // 0x1421ee63a: xor rsi, rdx
    rsi = v6619;

    // 0x1421ee641: mov rcx, rsi
    rcx = v6630;

    // 0x1421ee648: mov r13, rsi
    r13 = v6630;

    // 0x1421ee65c: mov rcx, r13
    rcx = v6670;

    // 0x1421ee65f: sub rcx, r9
    rcx = t131;

    // 0x1421ee662: sub rcx, rax
    rcx = v6679;

    // 0x1421ee66f: add rdx, rcx
    rdx = t132;

    // 0x1421ee672: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2901;

    // 0x1421ee676: mov r10, qword ptr [rbp - 0x78]
    r10 = v3674;

    // 0x1421ee67d: mov r11, rdi
    r11 = v6612;

    // 0x1421ee68b: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x1421ee692: lea rsi, [r9 + rax]
    rsi = v6163;

    // 0x1421ee696: add rsi, rdx
    rsi = v6742;

    // 0x1421ee6a3: sub rdi, rsi
    rdi = t133;

    // 0x1421ee6b2: add rsi, rdi
    rsi = v6744;

    // 0x1421ee6bf: sub rcx, rsi
    rcx = t134;

    // 0x1421ee6c2: add r9, r8
    r9 = t135;

    // 0x1421ee6c5: add r9, rax
    r9 = v6797;

    // 0x1421ee6c8: add r9, rdx
    r9 = v6805;

    // 0x1421ee6cb: add r9, rdi
    r9 = v6813;

    // 0x1421ee6d8: add rax, r9
    rax = t136;

    // 0x1421ee6e3: add rax, rcx
    rax = v6831;

    // 0x1421ee6ed: mov rax, qword ptr [rbp - 0x100]
    rax = v5565;

    // 0x1421ee6f4: or rax, qword ptr [rbp - 0x108]
    rax = t137;

    // 0x1421ee6fb: or r12, rax
    r12 = t138;

    // 0x1421ee6fe: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2792;

    // 0x1421ee705: mov rax, rdi
    rax = v6880;

    // 0x1421ee708: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3557;

    // 0x1421ee70f: sub rax, rsi
    rax = t139;

    // 0x1421ee712: or rbx, qword ptr [rbp - 0x28]
    rbx = v5796;

    // 0x1421ee71a: or r12, rbx
    r12 = v6873;

    // 0x1421ee71d: imul r12, rax
    r12 = t140;

    // 0x1421ee721: mov rax, qword ptr [rbp - 0x10]
    rax = v6356;

    // 0x1421ee725: or rax, r11
    rax = v6716;

    // 0x1421ee736: imul rcx, rsi
    rcx = t141;

    // 0x1421ee73a: sub rcx, r12
    rcx = t142;

    // 0x1421ee741: lea rax, [r12 + rsi]
    rax = t143;

    // 0x1421ee745: add r12, rcx
    r12 = v6919;

    // 0x1421ee748: neg r12
    r12 = t144;

    // 0x1421ee74b: mov rdx, r12
    rdx = v6971;

    // 0x1421ee74e: sub rdx, rsi
    rdx = t145;

    // 0x1421ee751: add rcx, rax
    rcx = v6961;

    // 0x1421ee762: mov r10, qword ptr [rbp - 0x130]
    r10 = v3583;

    // 0x1421ee769: imul r9, r10
    r9 = t146;

    // 0x1421ee76d: add rdx, r9
    rdx = t147;

    // 0x1421ee774: sub r12, rdx
    r12 = v6971;

    // 0x1421ee777: add rcx, rdx
    rcx = v6989;

    // 0x1421ee77e: add rcx, r12
    rcx = v7027;

    // 0x1421ee78e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3570;

    // 0x1421ee795: sub rdx, rax
    rdx = t148;

    // 0x1421ee7a2: add rsi, rdx
    rsi = t149;

    // 0x1421ee7cb: imul rsi, rax
    rsi = v7068;

    // 0x1421ee7cf: add r11, rsi
    r11 = t150;

    // 0x1421ee7d2: mov rax, qword ptr [rbp - 0x170]
    rax = v2969;

    // 0x1421ee7d9: add eax, edi
    rax = t151;

    // 0x1421ee7db: add eax, 8
    rax = t152;

    // 0x1421ee7de: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5973;

    // 0x1421ee7e8: mov r15, qword ptr [rbp - 0x10]
    r15 = v6925;

    // 0x1421ee7f5: and eax, ebx
    rax = t153;

    // 0x1421ee7fd: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3126;

    // 0x1421ee804: adc esi, dword ptr [rbp - 0x178]
    rsi = t154;

    // 0x1421ee80a: and ebx, esi
    rbx = t155;

    // 0x1421ee80c: shl rsi, 0x19
    rsi = t156;

    // 0x1421ee810: or rax, rsi
    rax = t157;

    // 0x1421ee819: mov esi, dword ptr [rbp - 0x84]
    rsi = t29;

    // 0x1421ee81f: adc si, word ptr [rbp - 0x158]
    rsi = t158;

    // 0x1421ee830: and rax, rbx
    rax = t159;

    // 0x1421ee833: movzx esi, si
    rsi = t160;

    // 0x1421ee836: shl rsi, 0x32
    rsi = t161;

    // 0x1421ee83a: sub rax, rdi
    rax = t162;

    // 0x1421ee83d: add rax, rsi
    rax = t163;

    // 0x1421ee840: sub rax, rdx
    rax = v7271;

    // 0x1421ee843: mov r12, qword ptr [rbp - 0x18]
    r12 = v6762;

    // 0x1421ee84b: add rax, rdx
    rax = v7170;

    // 0x1421ee84e: add rdi, rax
    rdi = v6880;

    // 0x1421ee85f: add rax, rdi
    rax = v7301;

    // 0x1421ee862: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6005;

    // 0x1421ee866: sub rdx, r10
    rdx = t164;

    // 0x1421ee86d: lea rsi, [rdx + r10]
    rsi = v7001;

    // 0x1421ee87b: imul r10, rdi
    r10 = t165;

    // 0x1421ee87f: sub r10, rdx
    r10 = v7358;

    // 0x1421ee882: mov r15, r8
    r15 = v6839;

    // 0x1421ee885: or r15, r12
    r15 = v7287;

    // 0x1421ee88c: add r10, rsi
    r10 = v7354;

    // 0x1421ee88f: mov rdx, r10
    rdx = v7383;

    // 0x1421ee892: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3596;

    // 0x1421ee899: mov r10, qword ptr [rbp - 0x50]
    r10 = v5956;

    // 0x1421ee89d: sub rbx, r10
    rbx = v7393;

    // 0x1421ee8a0: mov sil, byte ptr [rbp - 1]
    rsi = t166;

    // 0x1421ee8aa: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6478;

    // 0x1421ee8b8: mov r12, qword ptr [rbp - 0x148]
    r12 = v3495;

    // 0x1421ee8bf: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6845;

    // 0x1421ee8ea: or rdi, r15
    rdi = v7500;

    // 0x1421ee8ed: imul rbx, rdi
    rbx = v7397;

    // 0x1421ee8f1: add rbx, r10
    rbx = v7509;

    // 0x1421ee906: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3622;

    // 0x1421ee92a: mov r8, qword ptr [rbp - 0x110]
    r8 = v4319;

    // 0x1421ee931: sub rbx, r8
    rbx = t167;

    // 0x1421ee934: imul rbx, qword ptr [rbp - 0x98]
    rbx = t168;

    // 0x1421ee93c: mov r10, qword ptr [rbp - 0x118]
    r10 = v4545;

    // 0x1421ee943: sub r10, rbx
    r10 = t169;

    // 0x1421ee94b: add r8, rbx
    r8 = t170;

    // 0x1421ee94e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4526;

    // 0x1421ee955: sub rcx, rbx
    rcx = t171;

    // 0x1421ee958: add rsi, rcx
    rsi = v7590;

    // 0x1421ee95b: add rdx, rcx
    rdx = v7590;

    // 0x1421ee95e: add rax, rcx
    rax = v7590;

    // 0x1421ee961: add r8, r10
    r8 = v7580;

    // 0x1421ee964: sub rsi, r10
    rsi = v7598;

    // 0x1421ee967: sub rdx, r10
    rdx = v7606;

    // 0x1421ee96a: sub rax, r10
    rax = v7614;

    // 0x1421ee96d: mov r11, qword ptr [rbp - 0x10]
    r11 = v6925;

    // 0x1421ee975: add r8, rsi
    r8 = v7622;

    // 0x1421ee978: sub rdx, rsi
    rdx = v7638;

    // 0x1421ee97b: sub rax, rsi
    rax = v7646;

    // 0x1421ee97e: mov r10, qword ptr [rbp - 0x18]
    r10 = v6762;

    // 0x1421ee986: add r8, rdx
    r8 = v7660;

    // 0x1421ee989: sub rax, rdx
    rax = v7676;

    // 0x1421ee98c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6839;

    // 0x1421ee997: add rax, r8
    rax = v7690;

    // 0x1421ee9a2: mov rax, qword ptr [rbp - 0x168]
    rax = v3624;

    // 0x1421ee9a9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5990;

    // 0x1421ee9ad: sub rcx, rax
    rcx = t172;

    // 0x1421ee9b4: sub r9, rax
    r9 = t173;

    // 0x1421ee9b7: sub r9, rcx
    r9 = v7747;

    // 0x1421ee9be: add r9, rcx
    r9 = v7743;

    // 0x1421ee9c1: add rax, r9
    rax = v7731;

    // 0x1421ee9cb: add r9, rax
    r9 = v7775;

    // 0x1421ee9d6: mov rax, qword ptr [rbp - 0x180]
    rax = v3626;

    // 0x1421ee9dd: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5922;

    // 0x1421ee9e1: sub rax, rcx
    rax = v7814;

    // 0x1421ee9e4: imul rax, rdi
    rax = v7818;

    // 0x1421ee9e8: add rax, rcx
    rax = v7826;

    // 0x1421ee9f3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2914;

    // 0x1421ee9fa: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6246;

    // 0x1421eea01: sub rdx, rcx
    rdx = t174;

    // 0x1421eea08: lea rax, [rdx + rcx]
    rax = v7849;

    // 0x1421eea0c: mov rsi, rdx
    rsi = v7861;

    // 0x1421eea19: imul rcx, rdx
    rcx = t175;

    // 0x1421eea1d: sub rcx, rsi
    rcx = v7871;

    // 0x1421eea24: add rcx, rax
    rcx = v7865;

    // 0x1421eea2f: mov rax, qword ptr [rbp - 0xa0]
    rax = v3639;

    // 0x1421eea36: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5939;

    // 0x1421eea3a: sub rax, rcx
    rax = v7906;

    // 0x1421eea3d: imul rax, rdi
    rax = v7910;

    // 0x1421eea41: add rax, rcx
    rax = v7918;

    // 0x1421eea56: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x1421eea5d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3652;

    // 0x1421eea64: sub rdx, rax
    rdx = t176;

    // 0x1421eea71: add rcx, rdx
    rcx = t177;

    // 0x1421eea74: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7964;

    // 0x1421eea86: add rdx, rcx
    rdx = t178;

    // 0x1421eea9b: add rax, qword ptr [rbp - 0x58]
    rax = t179;

    // 0x1421eeaa3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6556;

    // 0x1421eeaa7: sub rdx, rax
    rdx = v8019;

    // 0x1421eeab4: add rcx, rdx
    rcx = t180;

    // 0x1421eeab7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3544;

    // 0x1421eeabe: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6535;

    // 0x1421eeac5: add rdi, rdx
    rdi = t181;

    // 0x1421eeac8: add rdi, rax
    rdi = v8043;

    // 0x1421eead5: add rax, rdi
    rax = t182;

    // 0x1421eeadc: add rax, rcx
    rax = v8061;

    // 0x1421eeb1e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3609;

    // 0x1421eeb35: add rcx, rax
    rcx = v8148;

    // 0x1421eeb4a: mov rax, qword ptr [rbp - 0x98]
    rax = v5583;

    // 0x1421eeb51: imul rdx, rax
    rdx = t183;

    // 0x1421eeb5f: add rcx, rdx
    rcx = t184;

    // 0x1421eeb71: imul rax, rsi
    rax = t185;

    // 0x1421eeb75: sub rdx, rcx
    rdx = v8179;

    // 0x1421eeb78: add rsi, rdx
    rsi = t186;

    // 0x1421eeb80: sub rdx, rsi
    rdx = v8203;

    // 0x1421eeb8d: add r8, rdx
    r8 = t187;

    // 0x1421eeb94: sub rdx, r8
    rdx = v8223;

    // 0x1421eeba1: add r9, rdx
    r9 = t188;

    // 0x1421eeba8: sub rdx, r9
    rdx = v8245;

    // 0x1421eebb5: add r10, rdx
    r10 = t189;

    // 0x1421eebbc: add rax, rdi
    rax = t190;

    // 0x1421eebbf: add rax, rcx
    rax = v8289;

    // 0x1421eebc2: add rax, rsi
    rax = v8297;

    // 0x1421eebc5: add rax, r8
    rax = v8305;

    // 0x1421eebc8: add rax, r9
    rax = v8313;

    // 0x1421eebcb: add rax, r10
    rax = v8321;

    // 0x1421eebd8: add rcx, rax
    rcx = t191;

    // 0x1421eebdb: add rcx, r14
    rcx = t192;

    // 0x1421eebe5: pop rbp
    rbp = v2057;

    // 0x14038e51c: mov rsp, r12
    rsp = v7425;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7039;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7130;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7332;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7391;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7513;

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
    rax = v7712;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7795;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7830;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7887;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7922;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7986;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038e52c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x1403ca72d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14241b822: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14241b833: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421eda47: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421eda69: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb4b18f7e12434a35;

    // 0x1421eda6c: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1421eda7a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd97fb11a7efde6e5;

    // 0x1421eda7d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421eda8d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd97fb11a7efde6e6;

    // 0x1421eda93: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2841;

    // 0x1421edaa3: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe6a52e5b031045c0;

    // 0x1421edaa9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x1421edab9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb4b18f7e12434a36;

    // 0x1421edabf: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2901;

    // 0x1421edacb: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t277;
    *(uint8_t*)0x7fff001fed86 = t278;
    *(uint8_t*)0x7fff001fed85 = t279;
    *(uint8_t*)0x7fff001fed84 = t280;
    *(uint8_t*)0x7fff001fed83 = t281;
    *(uint8_t*)0x7fff001fed82 = t282;
    *(uint8_t*)0x7fff001fed81 = t283;
    *(uint64_t*)0x7fff001fed80 = v2914;

    // 0x1421edb06: imul ecx, esi
    *(bytes<0>*)<sym> = t284;

    // 0x1421edb09: add edx, ecx
    *(bytes<0>*)<sym> = t285;

    // 0x1421edb10: mov esi, eax
    *(bytes<0>*)<sym> = t286;

    // 0x1421edb12: and esi, ecx
    *(bytes<0>*)<sym> = t287;

    // 0x1421edb14: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t288;

    // 0x1421edb1b: and ebx, ecx
    *(bytes<0>*)<sym> = t289;

    // 0x1421edb20: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = t290;
    *(uint8_t*)0x7fff001feda6 = t291;
    *(uint8_t*)0x7fff001feda5 = t292;
    *(uint8_t*)0x7fff001feda4 = t293;
    *(uint32_t*)0x7fff001feda4 = v3006;

    // 0x1421edb2c: add r11d, r8d
    *(bytes<0>*)<sym> = t294;

    // 0x1421edb2f: and r11d, ecx
    *(bytes<0>*)<sym> = t295;

    // 0x1421edb38: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x1421edb46: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t296;
    *(uint8_t*)0x7fff001fecc6 = t297;
    *(uint8_t*)0x7fff001fecc5 = t298;
    *(uint8_t*)0x7fff001fecc4 = t299;
    *(uint8_t*)0x7fff001fecc3 = t300;
    *(uint8_t*)0x7fff001fecc2 = t301;
    *(uint8_t*)0x7fff001fecc1 = t302;
    *(uint64_t*)0x7fff001fecc0 = v2969;

    // 0x1421edb51: mov ebx, edi
    *(bytes<0>*)<sym> = t303;

    // 0x1421edb53: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t304;
    *(uint8_t*)0x7fff001fecbe = t305;
    *(uint8_t*)0x7fff001fecbd = t306;
    *(uint8_t*)0x7fff001fecbc = t307;
    *(uint8_t*)0x7fff001fecbb = t308;
    *(uint8_t*)0x7fff001fecba = t309;
    *(uint8_t*)0x7fff001fecb9 = t310;
    *(uint64_t*)0x7fff001fecb8 = v3077;

    // 0x1421edb5a: and ebx, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x1421edb64: cmp esi, r10d
    *(bytes<0>*)<sym> = t312;

    // 0x1421edb6a: add r14d, ecx
    *(bytes<0>*)<sym> = t313;

    // 0x1421edb6d: add edi, r14d
    *(bytes<0>*)<sym> = t314;

    // 0x1421edb70: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t315;
    *(uint8_t*)0x7fff001fecd6 = t316;
    *(uint8_t*)0x7fff001fecd5 = t317;
    *(uint8_t*)0x7fff001fecd4 = t318;
    *(uint8_t*)0x7fff001fecd3 = t319;
    *(uint8_t*)0x7fff001fecd2 = t320;
    *(uint8_t*)0x7fff001fecd1 = t321;
    *(uint64_t*)0x7fff001fecd0 = v3126;

    // 0x1421edb79: and esi, r9d
    *(bytes<0>*)<sym> = t322;

    // 0x1421edb7f: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = t323;
    *(uint8_t*)0x7fff001fedaa = t324;
    *(uint8_t*)0x7fff001feda9 = t325;
    *(uint8_t*)0x7fff001feda8 = t326;
    *(uint32_t*)0x7fff001feda8 = v3156;

    // 0x1421edb87: cmp r11d, r8d
    *(bytes<0>*)<sym> = t327;

    // 0x1421edb8e: add edi, esi
    *(bytes<0>*)<sym> = t328;

    // 0x1421edb9a: shl edx, 0xe
    *(bytes<0>*)<sym> = t329;

    // 0x1421edba1: or eax, edx
    *(bytes<0>*)<sym> = t330;

    // 0x1421edbaf: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t331;
    *(uint8_t*)0x7fff001fecde = t332;
    *(uint8_t*)0x7fff001fecdd = t333;
    *(uint8_t*)0x7fff001fecdc = t334;
    *(uint8_t*)0x7fff001fecdb = t335;
    *(uint8_t*)0x7fff001fecda = t336;
    *(uint8_t*)0x7fff001fecd9 = t337;
    *(uint64_t*)0x7fff001fecd8 = v3247;

    // 0x1421edbb8: cmp ebx, r9d
    *(bytes<0>*)<sym> = t338;

    // 0x1421edbc0: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t339;

    // 0x1421edbca: and eax, ecx
    *(bytes<0>*)<sym> = t340;

    // 0x1421edbcc: or eax, edx
    *(bytes<0>*)<sym> = t341;

    // 0x1421edbce: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = t342;
    *(uint8_t*)0x7fff001fedae = t343;
    *(uint8_t*)0x7fff001fedad = t344;
    *(uint8_t*)0x7fff001fedac = t345;
    *(uint32_t*)0x7fff001fedac = v3309;

    // 0x1421edbd6: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t346;

    // 0x1421edbdf: and ecx, esi
    *(bytes<0>*)<sym> = t347;

    // 0x1421edbe1: add ecx, r8d
    *(bytes<0>*)<sym> = t348;

    // 0x1421edbe4: add ecx, eax
    *(bytes<0>*)<sym> = t349;

    // 0x1421edc1e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x6a;
    *(uint8_t*)0x7fff001fee06 = 0xab;
    *(uint8_t*)0x7fff001fee05 = 0x6e;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x13;
    *(uint8_t*)0x7fff001fee02 = 0x3b;
    *(uint8_t*)0x7fff001fee01 = 0xe8;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1421edc91: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v3495;

    // 0x1421edc9b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xc4;
    *(uint8_t*)0x7fff001fed8e = 0x2;
    *(uint8_t*)0x7fff001fed8d = 0xaf;
    *(uint8_t*)0x7fff001fed8c = 0xdd;
    *(uint8_t*)0x7fff001fed8b = 0xbe;
    *(uint8_t*)0x7fff001fed8a = 0x42;
    *(uint8_t*)0x7fff001fed89 = 0x8f;
    *(uint64_t*)0x7fff001fed88 = v3544;

    // 0x1421edca6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t350;
    *(uint8_t*)0x7fff001fed0e = t351;
    *(uint8_t*)0x7fff001fed0d = t352;
    *(uint8_t*)0x7fff001fed0c = t353;
    *(uint8_t*)0x7fff001fed0b = t354;
    *(uint8_t*)0x7fff001fed0a = t355;
    *(uint8_t*)0x7fff001fed09 = t356;
    *(uint64_t*)0x7fff001fed08 = v3557;

    // 0x1421edcb1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t357;
    *(uint8_t*)0x7fff001fecfe = t358;
    *(uint8_t*)0x7fff001fecfd = t359;
    *(uint8_t*)0x7fff001fecfc = t360;
    *(uint8_t*)0x7fff001fecfb = t361;
    *(uint8_t*)0x7fff001fecfa = t362;
    *(uint8_t*)0x7fff001fecf9 = t363;
    *(uint64_t*)0x7fff001fecf8 = v3570;

    // 0x1421edcbc: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t364;
    *(uint8_t*)0x7fff001fed06 = t365;
    *(uint8_t*)0x7fff001fed05 = t366;
    *(uint8_t*)0x7fff001fed04 = t367;
    *(uint8_t*)0x7fff001fed03 = t368;
    *(uint8_t*)0x7fff001fed02 = t369;
    *(uint8_t*)0x7fff001fed01 = t370;
    *(uint64_t*)0x7fff001fed00 = v3583;

    // 0x1421edcca: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t371;
    *(uint8_t*)0x7fff001fece6 = t372;
    *(uint8_t*)0x7fff001fece5 = t373;
    *(uint8_t*)0x7fff001fece4 = t374;
    *(uint8_t*)0x7fff001fece3 = t375;
    *(uint8_t*)0x7fff001fece2 = t376;
    *(uint8_t*)0x7fff001fece1 = t377;
    *(uint64_t*)0x7fff001fece0 = v3596;

    // 0x1421edcd8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3609;

    // 0x1421edcf4: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t378;
    *(uint8_t*)0x7fff001fecb6 = t379;
    *(uint8_t*)0x7fff001fecb5 = t380;
    *(uint8_t*)0x7fff001fecb4 = t381;
    *(uint8_t*)0x7fff001fecb3 = t382;
    *(uint8_t*)0x7fff001fecb2 = t383;
    *(uint8_t*)0x7fff001fecb1 = t384;
    *(uint64_t*)0x7fff001fecb0 = v3626;

    // 0x1421edd02: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t385;
    *(uint8_t*)0x7fff001fed96 = t386;
    *(uint8_t*)0x7fff001fed95 = t387;
    *(uint8_t*)0x7fff001fed94 = t388;
    *(uint8_t*)0x7fff001fed93 = t389;
    *(uint8_t*)0x7fff001fed92 = t390;
    *(uint8_t*)0x7fff001fed91 = t391;
    *(uint64_t*)0x7fff001fed90 = v3639;

    // 0x1421edd10: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t392;
    *(uint8_t*)0x7fff001fecae = t393;
    *(uint8_t*)0x7fff001fecad = t394;
    *(uint8_t*)0x7fff001fecac = t395;
    *(uint8_t*)0x7fff001fecab = t396;
    *(uint8_t*)0x7fff001fecaa = t397;
    *(uint8_t*)0x7fff001feca9 = t398;
    *(uint64_t*)0x7fff001feca8 = v3652;

    // 0x1421edd20: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3674;

    // 0x1421edd53: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3756;

    // 0x1421edd61: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3622;

    // 0x1421edd78: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t399;
    *(uint8_t*)0x7fff001fecce = t400;
    *(uint8_t*)0x7fff001feccd = t401;
    *(uint8_t*)0x7fff001feccc = t402;
    *(uint8_t*)0x7fff001feccb = t403;
    *(uint8_t*)0x7fff001fecca = t404;
    *(uint8_t*)0x7fff001fecc9 = t405;
    *(uint64_t*)0x7fff001fecc8 = v3624;

    // 0x1421edda8: lea r10d, [rax + r9]
    *(bytes<0>*)<sym> = t406;

    // 0x1421eddca: mov edi, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x1421eddcc: and edi, esi
    *(bytes<0>*)<sym> = t408;

    // 0x1421eddce: and r9d, esi
    *(bytes<0>*)<sym> = t409;

    // 0x1421eddd1: and r10d, esi
    *(bytes<0>*)<sym> = t409;

    // 0x1421edde2: lea r11d, [r8 + r15]
    *(bytes<0>*)<sym> = t410;

    // 0x1421edde6: and r15d, esi
    *(bytes<0>*)<sym> = t411;

    // 0x1421eddeb: cmp edi, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x1421eddf3: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421eddfa: add r11d, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x1421ede00: and r13d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x1421ede09: and esi, r11d
    *(bytes<0>*)<sym> = t415;

    // 0x1421ede2a: cmp r15d, r13d
    *(bytes<0>*)<sym> = t416;

    // 0x1421ede30: add r8d, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x1421ede36: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t418;

    // 0x1421ede41: and r15d, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x1421ede44: or r15d, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x1421ede49: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421ede55: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421ede65: add r9d, r11d
    *(bytes<0>*)<sym> = t421;

    // 0x1421ede68: add r9d, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x1421edf07: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421edf10: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421edf49: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t423;
    *(uint8_t*)0x7fff001fed16 = t424;
    *(uint8_t*)0x7fff001fed15 = t425;
    *(uint8_t*)0x7fff001fed14 = t426;
    *(uint8_t*)0x7fff001fed13 = t427;
    *(uint8_t*)0x7fff001fed12 = t428;
    *(uint8_t*)0x7fff001fed11 = t429;
    *(uint64_t*)0x7fff001fed10 = v4526;

    // 0x1421edf53: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t430;
    *(uint8_t*)0x7fff001fed1e = t431;
    *(uint8_t*)0x7fff001fed1d = t432;
    *(uint8_t*)0x7fff001fed1c = t433;
    *(uint8_t*)0x7fff001fed1b = t434;
    *(uint8_t*)0x7fff001fed1a = t435;
    *(uint8_t*)0x7fff001fed19 = t436;
    *(uint64_t*)0x7fff001fed18 = v4545;

    // 0x1421edf5a: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t437;
    *(uint8_t*)0x7fff001fed26 = t438;
    *(uint8_t*)0x7fff001fed25 = t439;
    *(uint8_t*)0x7fff001fed24 = t440;
    *(uint8_t*)0x7fff001fed23 = t441;
    *(uint8_t*)0x7fff001fed22 = t442;
    *(uint8_t*)0x7fff001fed21 = t443;
    *(uint64_t*)0x7fff001fed20 = v4319;

    // 0x1421edfe4: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4736;

    // 0x1421ee012: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4796;

    // 0x1421ee040: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4856;

    // 0x1421ee06e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4916;

    // 0x1421ee09c: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4976;

    // 0x1421ee0ca: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5036;

    // 0x1421ee14b: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5185;

    // 0x1421ee1b1: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t444;
    *(uint8_t*)0x7fff001fedf6 = t445;
    *(uint8_t*)0x7fff001fedf5 = t446;
    *(uint8_t*)0x7fff001fedf4 = t447;
    *(uint8_t*)0x7fff001fedf3 = t448;
    *(uint8_t*)0x7fff001fedf2 = t449;
    *(uint8_t*)0x7fff001fedf1 = t450;
    *(uint64_t*)0x7fff001fedf0 = v5317;

    // 0x1421ee1d7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5368;

    // 0x1421ee25f: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff00f = t451;
    *(uint8_t*)0x7fff001ff00e = t452;
    *(uint8_t*)0x7fff001ff00d = t453;
    *(uint8_t*)0x7fff001ff00c = t454;
    *(uint8_t*)0x7fff001ff00b = t455;
    *(uint8_t*)0x7fff001ff00a = t456;
    *(uint8_t*)0x7fff001ff009 = t457;
    *(uint64_t*)0x7fff001ff008 = v4668;

    // 0x1421ee279: cmp r10, rax
    *(bytes<0>*)<sym> = t458;

    // 0x1421ee27f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5565;

    // 0x1421ee290: and r11d, edx
    *(bytes<0>*)<sym> = t459;

    // 0x1421ee293: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t460;
    *(uint8_t*)0x7fff001fed9e = t461;
    *(uint8_t*)0x7fff001fed9d = t462;
    *(uint8_t*)0x7fff001fed9c = t463;
    *(uint8_t*)0x7fff001fed9b = t464;
    *(uint8_t*)0x7fff001fed9a = t465;
    *(uint8_t*)0x7fff001fed99 = t466;
    *(uint64_t*)0x7fff001fed98 = v5583;

    // 0x1421ee34e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5796;

    // 0x1421ee3a5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc2da57d16c5a0869;

    // 0x1421ee3cc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5922;

    // 0x1421ee3e2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5939;

    // 0x1421ee3f8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5956;

    // 0x1421ee40e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5973;

    // 0x1421ee427: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5990;

    // 0x1421ee439: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6005;

    // 0x1421ee54d: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x98;

    // 0x1421ee569: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6356;

    // 0x1421ee574: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xef;
    *(uint8_t*)0x7fff001fed56 = 0xfa;
    *(uint8_t*)0x7fff001fed55 = 0xb7;
    *(uint8_t*)0x7fff001fed54 = 0xbe;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0xf7;
    *(uint8_t*)0x7fff001fed51 = 0x4e;
    *(uint64_t*)0x7fff001fed50 = v6373;

    // 0x1421ee58c: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6246;

    // 0x1421ee5c7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x11;
    *(uint8_t*)0x7fff001fed5e = 0x69;
    *(uint8_t*)0x7fff001fed5d = 0xf4;
    *(uint8_t*)0x7fff001fed5c = 0xe5;
    *(uint8_t*)0x7fff001fed5b = 0xc1;
    *(uint8_t*)0x7fff001fed5a = 0xb6;
    *(uint8_t*)0x7fff001fed59 = 0xf6;
    *(uint64_t*)0x7fff001fed58 = v6478;

    // 0x1421ee5e8: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6161;

    // 0x1421ee5f3: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t467;
    *(uint8_t*)0x7fff001fed66 = t468;
    *(uint8_t*)0x7fff001fed65 = t469;
    *(uint8_t*)0x7fff001fed64 = t470;
    *(uint8_t*)0x7fff001fed63 = t471;
    *(uint8_t*)0x7fff001fed62 = t472;
    *(uint8_t*)0x7fff001fed61 = t473;
    *(uint64_t*)0x7fff001fed60 = v6535;

    // 0x1421ee600: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t474;
    *(uint8_t*)0x7fff001fedf6 = t475;
    *(uint8_t*)0x7fff001fedf5 = t476;
    *(uint8_t*)0x7fff001fedf4 = t477;
    *(uint8_t*)0x7fff001fedf3 = t478;
    *(uint8_t*)0x7fff001fedf2 = t479;
    *(uint8_t*)0x7fff001fedf1 = t480;
    *(uint64_t*)0x7fff001fedf0 = v6556;

    // 0x1421ee623: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t481;
    *(uint8_t*)0x7fff001fedde = t482;
    *(uint8_t*)0x7fff001feddd = t483;
    *(uint8_t*)0x7fff001feddc = t484;
    *(uint8_t*)0x7fff001feddb = t485;
    *(uint8_t*)0x7fff001fedda = t486;
    *(uint8_t*)0x7fff001fedd9 = t487;
    *(uint64_t*)0x7fff001fedd8 = v6591;

    // 0x1421ee680: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6612;

    // 0x1421ee6ae: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6762;

    // 0x1421ee6e6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t488;
    *(uint8_t*)0x7fff001fed6e = t489;
    *(uint8_t*)0x7fff001fed6d = t490;
    *(uint8_t*)0x7fff001fed6c = t491;
    *(uint8_t*)0x7fff001fed6b = t492;
    *(uint8_t*)0x7fff001fed6a = t493;
    *(uint8_t*)0x7fff001fed69 = t494;
    *(uint64_t*)0x7fff001fed68 = v6845;

    // 0x1421ee716: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6894;

    // 0x1421ee728: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6925;

    // 0x1421ee7c7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7108;

    // 0x1421ee7d9: add eax, edi
    *(bytes<0>*)<sym> = t495;

    // 0x1421ee7db: add eax, 8
    *(bytes<0>*)<sym> = t496;

    // 0x1421ee7f5: and eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1421ee7f7: cmp eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t498;

    // 0x1421ee804: adc esi, dword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t499;

    // 0x1421ee80a: and ebx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1421ee813: cmp ebx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t501;

    // 0x1421ee833: movzx esi, si
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x1421ee854: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6839;

    // 0x1421ee8c6: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v7427;

    // 0x1421ee8ca: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v7039;

    // 0x1421ee8cf: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v7130;

    // 0x1421ee8d4: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7332;

    // 0x1421ee8d9: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t525;
    *(uint8_t*)0x7fff001fee96 = t526;
    *(uint8_t*)0x7fff001fee95 = t527;
    *(uint8_t*)0x7fff001fee94 = t528;
    *(uint8_t*)0x7fff001fee93 = t529;
    *(uint8_t*)0x7fff001fee92 = t530;
    *(uint8_t*)0x7fff001fee91 = t531;
    *(uint64_t*)0x7fff001fee90 = v7391;

    // 0x1421ee8f4: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t532;
    *(uint8_t*)0x7fff001feece = t533;
    *(uint8_t*)0x7fff001feecd = t534;
    *(uint8_t*)0x7fff001feecc = t535;
    *(uint8_t*)0x7fff001feecb = t536;
    *(uint8_t*)0x7fff001feeca = t537;
    *(uint8_t*)0x7fff001feec9 = t538;
    *(uint64_t*)0x7fff001feec8 = v7513;

    // 0x1421ee99a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t539;
    *(uint8_t*)0x7fff001fef36 = t540;
    *(uint8_t*)0x7fff001fef35 = t541;
    *(uint8_t*)0x7fff001fef34 = t542;
    *(uint8_t*)0x7fff001fef33 = t543;
    *(uint8_t*)0x7fff001fef32 = t544;
    *(uint8_t*)0x7fff001fef31 = t545;
    *(uint64_t*)0x7fff001fef30 = v7712;

    // 0x1421ee9ce: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t546;
    *(uint8_t*)0x7fff001fef3e = t547;
    *(uint8_t*)0x7fff001fef3d = t548;
    *(uint8_t*)0x7fff001fef3c = t549;
    *(uint8_t*)0x7fff001fef3b = t550;
    *(uint8_t*)0x7fff001fef3a = t551;
    *(uint8_t*)0x7fff001fef39 = t552;
    *(uint64_t*)0x7fff001fef38 = v7795;

    // 0x1421ee9eb: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t553;
    *(uint8_t*)0x7fff001fef66 = t554;
    *(uint8_t*)0x7fff001fef65 = t555;
    *(uint8_t*)0x7fff001fef64 = t556;
    *(uint8_t*)0x7fff001fef63 = t557;
    *(uint8_t*)0x7fff001fef62 = t558;
    *(uint8_t*)0x7fff001fef61 = t559;
    *(uint64_t*)0x7fff001fef60 = v7830;

    // 0x1421eea27: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t560;
    *(uint8_t*)0x7fff001fef96 = t561;
    *(uint8_t*)0x7fff001fef95 = t562;
    *(uint8_t*)0x7fff001fef94 = t563;
    *(uint8_t*)0x7fff001fef93 = t564;
    *(uint8_t*)0x7fff001fef92 = t565;
    *(uint8_t*)0x7fff001fef91 = t566;
    *(uint64_t*)0x7fff001fef90 = v7887;

    // 0x1421eea44: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v7922;

    // 0x1421eea89: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v7986;

    // 0x1421eeadf: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint8_t*)0x7fff001fefdb = t585;
    *(uint8_t*)0x7fff001fefda = t586;
    *(uint8_t*)0x7fff001fefd9 = t587;
    *(uint64_t*)0x7fff001fefd8 = v8073;

    // 0x1421eeb01: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xbc;
    *(uint8_t*)0x7fff001fefe6 = 0xd6;
    *(uint8_t*)0x7fff001fefe5 = 0x6d;
    *(uint8_t*)0x7fff001fefe4 = 0x46;
    *(uint8_t*)0x7fff001fefe3 = 0xe7;
    *(uint8_t*)0x7fff001fefe2 = 0xcd;
    *(uint8_t*)0x7fff001fefe1 = 0x8d;
    *(uint64_t*)0x7fff001fefe0 = v8103;

    // 0x1421eeb38: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0xb2;
    *(uint64_t*)0x7fff001fefe8 = v8156;

    // 0x14038e51f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x14038e524;

    // 0x14038e52c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x14038e530;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;
```
