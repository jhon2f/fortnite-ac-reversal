# Devirtualized pseudocode — chain driver_14048600b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048600b` |
| seed | `0xb551ce9a87da20bc` |
| insns_emulated | `3654` |
| expected_insns | `961` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdf3d8a838680804e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 943 |
| raw mem_writes | 6331 |
| stmts after lifting | 2150 |
| constant-only writes before fold | 1203 |
| constant-only writes after fold  | 1203 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 627 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0xa6ffe2fbdbfe3c6e
   rcx = 0x28822172f6448db0
   rdx = 0xdf3d8a8386806bf6
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xdf3d8a8386808050
```

## CSE common sub-expressions

```
    t1 = (v2964 ^ v2962)
    t2 = (v2966 * v2962)
    t3 = (v2977 >> 0x3c)
    t4 = (v3003 >> 0x20)
    t5 = zext<?>(v3014)
    t6 = (v3007 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
    t7 = (v3045 ^ v3043)
    t8 = (v3047 * v3043)
    t9 = (v3058 >> 0x3c)
   t10 = (v3067 >> 0x20)
   t11 = zext<?>(v3078)
   t12 = (v3071 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
   t13 = (v3017 ^ v2973)
   t14 = (v3088 * v2962)
   t15 = (v3081 ^ v3054)
   t16 = (v3099 * v3043)
   t17 = (v3106 ^ v3095)
   t18 = (v3117 ^ v3110)
   t19 = concat(0x0, ((v3131 == 0) ? 0x1 : 0x0))
   t20 = (v3159 ^ v3157)
   t21 = (v3161 * v3157)
   t22 = (v3172 >> 0x3c)
   t23 = (v3181 >> 0x20)
   t24 = zext<?>(v3196)
   t25 = (v3189 >> (zext<64>(extract<7:0>(v3174)) & 0x3f))
   t26 = (v3199 ^ v3168)
   t27 = (v3206 * v3157)
   t28 = (v3213 ^ v3095)
   t29 = (v3237 ^ v3230)
   t30 = concat(0x0, ((v3251 == 0) ? 0x1 : 0x0))
   t31 = (v3268 ^ v3266)
   t32 = (v3270 * v3266)
   t33 = (v3281 >> 0x3c)
   t34 = (v3290 >> 0x20)
   t35 = zext<?>(v3301)
   t36 = (v3294 >> (zext<64>(extract<7:0>(v3283)) & 0x3f))
   t37 = (v3304 ^ v3277)
   t38 = (v3311 * v3266)
   t39 = (v3318 ^ v3217)
   t40 = concat(0x0, ((v3351 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3351 == 0) ? 0x1 : 0x0))
   t42 = (v3785 ^ v3783)
   t43 = (v3787 * v3783)
   t44 = (v3798 >> 0x3c)
   t45 = (v3807 >> 0x20)
   t46 = zext<?>(v3818)
   t47 = (v3811 >> (zext<64>(extract<7:0>(v3800)) & 0x3f))
   t48 = (v3821 ^ v3794)
   t49 = (v3828 * v3783)
   t50 = (v3841 ^ v3839)
   t51 = (v3843 * v3839)
   t52 = (v3854 >> 0x3c)
   t53 = (v3863 >> 0x20)
   t54 = zext<?>(v3874)
   t55 = (v3867 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
   t56 = (v3877 ^ v3850)
   t57 = (v3884 * v3839)
   t58 = (v3891 ^ v3835)
   t59 = (v3902 ^ v3895)
   t60 = (v3924 ^ v3911)
   t61 = (v3926 * v3911)
   t62 = (v3937 >> 0x3c)
   t63 = (v3946 >> 0x20)
   t64 = zext<?>(v3961)
   t65 = (v3954 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
   t66 = (v3964 ^ v3933)
   t67 = (v3971 * v3911)
   t68 = (v3978 ^ v3835)
   t69 = (v3989 ^ v3982)
   t70 = (v3991 | v3904)
   t71 = concat(extract<63:8>(v3904), ((v4003 == 1) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v3904), 0x0)
   t73 = (v4016 ^ v4014)
   t74 = (v4018 * v4014)
   t75 = (v4029 >> 0x3c)
   t76 = (v4038 >> 0x20)
   t77 = zext<?>(v4049)
   t78 = (v4042 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t79 = (v4052 ^ v4025)
   t80 = (v4059 * v4014)
   t81 = (v4066 ^ v3835)
   t82 = concat(0x0, ((v4085 == 1) ? 0x1 : 0x0))
   t83 = (v4844 | v3366)
   t84 = (v3264 | v4846)
   t85 = (v4943 * v4936)
   t86 = (v4949 + v4945)
   t87 = (v4965 ^ v4961)
   t88 = (v4967 * v4961)
   t89 = (v4978 >> 0x3c)
   t90 = concat(extract<63:8>(v4945), 0x20)
   t91 = (v4987 >> 0x20)
   t92 = zext<?>(v4998)
   t93 = (v4991 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
   t94 = (v5001 ^ v4974)
   t95 = (v5008 * v4961)
   t96 = (v5015 ^ v3095)
   t97 = (v4959 * 0x600000000400)
   t98 = (v5054 + v5019)
   t99 = (v5071 | v3126)
  t100 = concat(0x0, ((v5078 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v4974), 0xa0)
  t102 = zext<?>(v5110)
  t103 = zext<?>(v5239)
  t104 = (v5056 * v5240)
  t105 = (v5280 - v5276)
  t106 = (v5302 - v5294)
  t107 = (v4963 ^ v5312)
  t108 = (v5314 * v5312)
  t109 = (v5325 >> 0x3c)
  t110 = zext<?>(v5336)
  t111 = (v5334 >> 0x20)
  t112 = zext<?>(v5346)
  t113 = (v5339 >> (zext<64>(extract<7:0>(v5327)) & 0x3f))
  t114 = (v5356 + v5304)
  t115 = (v5349 ^ v5321)
  t116 = (v5366 * v5312)
  t117 = (v5373 ^ v3835)
  t118 = (v5407 - v5399)
  t119 = (v5463 + v5409)
  t120 = (v5510 - v5508)
  t121 = (v5491 - v5399)
  t122 = (v5594 + v5542)
  t123 = (v5633 - v5399)
  t124 = (v5671 + v5663)
  t125 = (v5508 + v5129)
  t126 = (v5705 + v5697)
  t127 = (v5738 - v5740)
  t128 = (v5752 * v5742)
  t129 = (v5760 - v5740)
  t130 = (v5740 + v5754)
  t131 = (v5762 - v5754)
  t132 = (v5742 - v5754)
  t133 = zext<?>(v6207)
  t134 = zext<?>(v6210)
  t135 = (v6211 + v6211)
  t136 = (v6226 + v6205)
  t137 = (v6228 - v6218)
  t138 = (v6248 & v6246)
  t139 = (v6236 & v6246)
  t140 = (v6238 & v6246)
  t141 = (v6271 >> 0x22)
  t142 = (v6205 >> 0x21)
  t143 = zext<?>(v6287)
  t144 = concat(0x0, (((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6312)
  t146 = zext<?>(v6378)
  t147 = zext<?>(v6398)
  t148 = zext<?>(v6407)
  t149 = (v6408 << 0x22)
  t150 = (v6416 | v6264)
  t151 = (v6430 * v6423)
  t152 = (v6436 * v6432)
  t153 = (v6438 + v6423)
  t154 = (v6450 - v6423)
  t155 = (v6460 * v6432)
  t156 = (v6462 + v6452)
  t157 = (v6706 + v6697)
  t158 = (v6740 + v6738)
  t159 = (v6847 * v5750)
  t160 = (v6849 + v6853)
  t161 = (v6853 - v6863)
  t162 = (v6865 + v6873)
  t163 = (v6877 + 0x2bfeb)
  t164 = (v6863 + v6637)
  t165 = (v6915 - v6907)
  t166 = (v6925 + v6917)
  t167 = (v7005 - v6997)
  t168 = (v7015 + v6997)
  t169 = (v7127 - v7125)
  t170 = (v7137 + v7129)
  t171 = (v7125 + v6897)
  t172 = (v7157 + v7155)
  t173 = (v7190 * v5750)
  t174 = (v7196 + v7192)
  t175 = (v7218 + v7210)
  t176 = (v7232 + v7240)
  t177 = (v7256 + v7248)
  t178 = (v7240 + v7270)
  t179 = (v7298 + v7290)
  t180 = (v7360 + v7352)
  t181 = (v7362 + v5719)
  t182 = (v7518 * v7516)
  t183 = (v7524 >> 0x20)
  t184 = (v7533 >> 0x3c)
  t185 = (v7526 >> (zext<64>(extract<7:0>(v7535)) & 0x3f))
  t186 = (v7542 ^ v7520)
  t187 = (v7549 * v7516)
  t188 = (v7556 ^ v7460)
  t189 = concat(extract<63:8>(v7454), 0x0)
  t190 = (v7571 * v7560)
  t191 = (v7577 ^ v7460)
  t192 = (v7579 ^ v7573)
  t193 = (v7593 * v7560)
  t194 = (v7599 - v7595)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<31:0>(v2979)
  t280 = extract<31:0>(v3060)
  t281 = extract<63:56>(v3126)
  t282 = extract<55:48>(v3126)
  t283 = extract<47:40>(v3126)
  t284 = extract<39:32>(v3126)
  t285 = extract<31:24>(v3126)
  t286 = extract<23:16>(v3126)
  t287 = extract<15:8>(v3126)
  t288 = extract<31:0>(v3174)
  t289 = extract<63:56>(v3095)
  t290 = extract<55:48>(v3095)
  t291 = extract<47:40>(v3095)
  t292 = extract<39:32>(v3095)
  t293 = extract<31:24>(v3095)
  t294 = extract<23:16>(v3095)
  t295 = extract<15:8>(v3095)
  t296 = extract<63:56>(v3246)
  t297 = extract<55:48>(v3246)
  t298 = extract<47:40>(v3246)
  t299 = extract<39:32>(v3246)
  t300 = extract<31:24>(v3246)
  t301 = extract<23:16>(v3246)
  t302 = extract<15:8>(v3246)
  t303 = extract<31:0>(v3283)
  t304 = (v3322 - v3329)
  t305 = extract<31:0>(v3800)
  t306 = extract<31:0>(v3856)
  t307 = extract<63:56>(v2831)
  t308 = extract<55:48>(v2831)
  t309 = extract<47:40>(v2831)
  t310 = extract<39:32>(v2831)
  t311 = extract<31:24>(v2831)
  t312 = extract<23:16>(v2831)
  t313 = extract<15:8>(v2831)
  t314 = extract<31:0>(v3939)
  t315 = extract<31:0>(v4031)
  t316 = (v4070 - v4077)
  t317 = extract<31:0>(v4980)
  t318 = extract<63:56>(v5019)
  t319 = extract<55:48>(v5019)
  t320 = extract<47:40>(v5019)
  t321 = extract<39:32>(v5019)
  t322 = extract<31:24>(v5019)
  t323 = extract<23:16>(v5019)
  t324 = extract<15:8>(v5019)
  t325 = extract<63:56>(v5039)
  t326 = extract<55:48>(v5039)
  t327 = extract<47:40>(v5039)
  t328 = extract<39:32>(v5039)
  t329 = extract<31:24>(v5039)
  t330 = extract<23:16>(v5039)
  t331 = extract<15:8>(v5039)
  t332 = extract<31:0>(v5108)
  t333 = extract<63:56>(v5142)
  t334 = extract<55:48>(v5142)
  t335 = extract<47:40>(v5142)
  t336 = extract<39:32>(v5142)
  t337 = extract<31:24>(v5142)
  t338 = extract<23:16>(v5142)
  t339 = extract<15:8>(v5142)
  t340 = extract<63:56>(v5155)
  t341 = extract<55:48>(v5155)
  t342 = extract<47:40>(v5155)
  t343 = extract<39:32>(v5155)
  t344 = extract<31:24>(v5155)
  t345 = extract<23:16>(v5155)
  t346 = extract<15:8>(v5155)
  t347 = extract<63:56>(v5181)
  t348 = extract<55:48>(v5181)
  t349 = extract<47:40>(v5181)
  t350 = extract<39:32>(v5181)
  t351 = extract<31:24>(v5181)
  t352 = extract<23:16>(v5181)
  t353 = extract<15:8>(v5181)
  t354 = extract<63:56>(v5194)
  t355 = extract<55:48>(v5194)
  t356 = extract<47:40>(v5194)
  t357 = extract<39:32>(v5194)
  t358 = extract<31:24>(v5194)
  t359 = extract<23:16>(v5194)
  t360 = extract<15:8>(v5194)
  t361 = extract<63:56>(v5207)
  t362 = extract<55:48>(v5207)
  t363 = extract<47:40>(v5207)
  t364 = extract<39:32>(v5207)
  t365 = extract<31:24>(v5207)
  t366 = extract<23:16>(v5207)
  t367 = extract<15:8>(v5207)
  t368 = (extract<31:0>(v5237) & extract<31:0>(v5080))
  t369 = extract<63:56>(v5240)
  t370 = extract<55:48>(v5240)
  t371 = extract<47:40>(v5240)
  t372 = extract<39:32>(v5240)
  t373 = extract<31:24>(v5239)
  t374 = extract<23:16>(v5239)
  t375 = extract<15:8>(v5239)
  t376 = extract<31:0>(v5327)
  t377 = extract<63:56>(v5377)
  t378 = extract<55:48>(v5377)
  t379 = extract<47:40>(v5377)
  t380 = extract<39:32>(v5377)
  t381 = extract<31:24>(v5377)
  t382 = extract<23:16>(v5377)
  t383 = extract<15:8>(v5377)
  t384 = extract<63:56>(v5719)
  t385 = extract<55:48>(v5719)
  t386 = extract<47:40>(v5719)
  t387 = extract<39:32>(v5719)
  t388 = extract<31:24>(v5719)
  t389 = extract<23:16>(v5719)
  t390 = extract<15:8>(v5719)
  t391 = extract<31:0>(v6205)
  t392 = (v6207 & 0x88ce5c5f)
  t393 = (extract<31:0>(v6280) & 0x69e4e20)
  t394 = (v6264 - v6257)
  t395 = (extract<31:0>(v6310) | v6287)
  t396 = (v6257 - v6250)
  t397 = extract<63:56>(v6330)
  t398 = extract<55:48>(v6330)
  t399 = extract<47:40>(v6330)
  t400 = extract<39:32>(v6330)
  t401 = extract<31:24>(v6330)
  t402 = extract<23:16>(v6330)
  t403 = extract<15:8>(v6330)
  t404 = extract<63:56>(v5845)
  t405 = extract<55:48>(v5845)
  t406 = extract<47:40>(v5845)
  t407 = extract<39:32>(v5845)
  t408 = extract<31:24>(v5845)
  t409 = extract<23:16>(v5845)
  t410 = extract<15:8>(v5845)
  t411 = extract<63:56>(v6354)
  t412 = extract<55:48>(v6354)
  t413 = extract<47:40>(v6354)
  t414 = extract<39:32>(v6354)
  t415 = extract<31:24>(v6354)
  t416 = extract<23:16>(v6354)
  t417 = extract<15:8>(v6354)
  t418 = (extract<31:0>(v6273) + zext<?>(v6322))
  t419 = (v6378 - v6312)
  t420 = (v6398 + 0x34f2710)
  t421 = extract<63:56>(v6478)
  t422 = extract<55:48>(v6478)
  t423 = extract<47:40>(v6478)
  t424 = extract<39:32>(v6478)
  t425 = extract<31:24>(v6478)
  t426 = extract<23:16>(v6478)
  t427 = extract<15:8>(v6478)
  t428 = extract<63:56>(v7029)
  t429 = extract<55:48>(v7029)
  t430 = extract<47:40>(v7029)
  t431 = extract<39:32>(v7029)
  t432 = extract<31:24>(v7029)
  t433 = extract<23:16>(v7029)
  t434 = extract<15:8>(v7029)
  t435 = extract<63:56>(v7171)
  t436 = extract<55:48>(v7171)
  t437 = extract<47:40>(v7171)
  t438 = extract<39:32>(v7171)
  t439 = extract<31:24>(v7171)
  t440 = extract<23:16>(v7171)
  t441 = extract<15:8>(v7171)
  t442 = extract<63:56>(v7424)
  t443 = extract<55:48>(v7424)
  t444 = extract<47:40>(v7424)
  t445 = extract<39:32>(v7424)
  t446 = extract<31:24>(v7424)
  t447 = extract<23:16>(v7424)
  t448 = extract<15:8>(v7424)
  t449 = extract<63:56>(v7454)
  t450 = extract<55:48>(v7454)
  t451 = extract<47:40>(v7454)
  t452 = extract<39:32>(v7454)
  t453 = extract<31:24>(v7454)
  t454 = extract<23:16>(v7454)
  t455 = extract<15:8>(v7454)
  t456 = extract<7:0>(v7595)
  t457 = (0x2 * extract<7:0>(v7595))
  t458 = (0x3 * extract<7:0>(v7595))
  t459 = (0x4 * extract<7:0>(v7595))
  t460 = (0x5 * extract<7:0>(v7595))
  t461 = (0x6 * extract<7:0>(v7595))
  t462 = (0x7 * extract<7:0>(v7595))
  t463 = (0x8 * extract<7:0>(v7595))
  t464 = (0x9 * extract<7:0>(v7595))
  t465 = (0xa * extract<7:0>(v7595))
  t466 = (0xb * extract<7:0>(v7595))
  t467 = (0xc * extract<7:0>(v7595))
  t468 = (0xd * extract<7:0>(v7595))
  t469 = (0xe * extract<7:0>(v7595))
  t470 = (0xf * extract<7:0>(v7595))
  t471 = (0x10 * extract<7:0>(v7595))
  t472 = (0x11 * extract<7:0>(v7595))
  t473 = (0x12 * extract<7:0>(v7595))
  t474 = (0x13 * extract<7:0>(v7595))
  t475 = (0x14 * extract<7:0>(v7595))
  t476 = (0x15 * extract<7:0>(v7595))
  t477 = (0x16 * extract<7:0>(v7595))
  t478 = (0x17 * extract<7:0>(v7595))
  t479 = (0x18 * extract<7:0>(v7595))
  t480 = (0x19 * extract<7:0>(v7595))
  t481 = (0x1a * extract<7:0>(v7595))
  t482 = (0x1b * extract<7:0>(v7595))
  t483 = (0x1c * extract<7:0>(v7595))
  t484 = (0x1d * extract<7:0>(v7595))
  t485 = (0x1e * extract<7:0>(v7595))
  t486 = (0x1f * extract<7:0>(v7595))
  t487 = (0x20 * extract<7:0>(v7595))
  t488 = (0x21 * extract<7:0>(v7595))
  t489 = (0x22 * extract<7:0>(v7595))
  t490 = (0x23 * extract<7:0>(v7595))
  t491 = (0x24 * extract<7:0>(v7595))
  t492 = (0x25 * extract<7:0>(v7595))
  t493 = (0x26 * extract<7:0>(v7595))
  t494 = (0x27 * extract<7:0>(v7595))
  t495 = (0x28 * extract<7:0>(v7595))
  t496 = (0x29 * extract<7:0>(v7595))
  t497 = (0x2a * extract<7:0>(v7595))
  t498 = (0x2b * extract<7:0>(v7595))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141857da9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ab6726: mov rbp, rsp
    rbp = v2809;

    // 0x142ab6730: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x142ab6738: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142ab6747: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x142ab67a3: add rdx, rax
    rdx = v2890;

    // 0x142ab67c4: mov r9, rax
    r9 = v2952;

    // 0x142ab67d1: mov r8, r15
    r8 = v2831;

    // 0x142ab67d4: xor r8, rsi
    r8 = t1;

    // 0x142ab67d7: imul r8, rsi
    r8 = t2;

    // 0x142ab67db: mov rax, r8
    rax = v2973;

    // 0x142ab67de: shr rax, 0x3c
    rax = t3;

    // 0x142ab67eb: mov r11, r8
    r11 = v2973;

    // 0x142ab67f0: shr r11, cl
    r11 = t4;

    // 0x142ab67f3: mov ecx, eax
    rcx = t5;

    // 0x142ab67f5: shr r11, cl
    r11 = t6;

    // 0x142ab6809: mov r9, r15
    r9 = v2831;

    // 0x142ab680c: xor r9, rdx
    r9 = t7;

    // 0x142ab680f: imul r9, rdx
    r9 = t8;

    // 0x142ab6813: mov rax, r9
    rax = v3054;

    // 0x142ab6816: shr rax, 0x3c
    rax = t9;

    // 0x142ab681a: mov r10, r9
    r10 = v3054;

    // 0x142ab681f: shr r10, cl
    r10 = t10;

    // 0x142ab6822: mov ecx, eax
    rcx = t11;

    // 0x142ab6824: shr r10, cl
    r10 = t12;

    // 0x142ab6827: xor r11, r8
    r11 = t13;

    // 0x142ab682a: imul r11, rsi
    r11 = t14;

    // 0x142ab682e: xor r10, r9
    r10 = t15;

    // 0x142ab6831: imul r10, rdx
    r10 = t16;

    // 0x142ab6835: xor r10, r11
    r10 = t17;

    // 0x142ab6844: xor rax, r10
    rax = t18;

    // 0x142ab684b: setne cl
    rcx = t19;

    // 0x142ab685c: mov rsi, r15
    rsi = v2831;

    // 0x142ab685f: xor rsi, rdx
    rsi = t20;

    // 0x142ab6862: imul rsi, rdx
    rsi = t21;

    // 0x142ab6866: mov rax, rsi
    rax = v3168;

    // 0x142ab6869: shr rax, 0x3c
    rax = t22;

    // 0x142ab686d: mov r8, rsi
    r8 = v3168;

    // 0x142ab6875: shr r8, cl
    r8 = t23;

    // 0x142ab6878: mov ecx, eax
    rcx = t24;

    // 0x142ab687a: shr r8, cl
    r8 = t25;

    // 0x142ab687d: xor r8, rsi
    r8 = t26;

    // 0x142ab6880: imul r8, rdx
    r8 = t27;

    // 0x142ab6884: mov r9, r11
    r9 = v3095;

    // 0x142ab688b: xor r8, r11
    r8 = t28;

    // 0x142ab689b: xor rax, r8
    rax = t29;

    // 0x142ab68a2: setne r11b
    r11 = t30;

    // 0x142ab68b0: mov rsi, r15
    rsi = v2831;

    // 0x142ab68b3: xor rsi, rdx
    rsi = t31;

    // 0x142ab68b6: imul rsi, rdx
    rsi = t32;

    // 0x142ab68ba: mov rax, rsi
    rax = v3277;

    // 0x142ab68bd: shr rax, 0x3c
    rax = t33;

    // 0x142ab68c1: mov r8, rsi
    r8 = v3277;

    // 0x142ab68c6: shr r8, cl
    r8 = t34;

    // 0x142ab68c9: mov ecx, eax
    rcx = t35;

    // 0x142ab68cb: shr r8, cl
    r8 = t36;

    // 0x142ab68ce: xor r8, rsi
    r8 = t37;

    // 0x142ab68d1: imul r8, rdx
    r8 = t38;

    // 0x142ab68d5: xor r8, r9
    r8 = t39;

    // 0x142ab68e9: sete cl
    rcx = t40;

    // 0x142ab68f0: setne dl
    rdx = t41;

    // 0x142ab68f7: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x142ab6909: mov rdx, rcx
    rdx = v3379;

    // 0x142ab690c: mov r8, rcx
    r8 = v3379;

    // 0x142ab6916: mov rsi, rdx
    rsi = v3394;

    // 0x142ab6924: mov r9, rdx
    r9 = v3394;

    // 0x142ab6943: mov rdx, r8
    rdx = v3385;

    // 0x142ab6946: mov r13, r8
    r13 = v3385;

    // 0x142ab6950: mov rsi, rdx
    rsi = v3460;

    // 0x142ab6957: mov r8, rdx
    r8 = v3460;

    // 0x142ab696f: mov rbx, r9
    rbx = v3443;

    // 0x142ab697f: mov r9, rax
    r9 = v3515;

    // 0x142ab6993: mov rdx, r13
    rdx = v3451;

    // 0x142ab69a1: mov rsi, rdx
    rsi = v3557;

    // 0x142ab69a8: mov r8, rdx
    r8 = v3557;

    // 0x142ab69e1: mov rax, r9
    rax = v3522;

    // 0x142ab69f4: mov r8, r13
    r8 = v3451;

    // 0x142ab69fe: mov rsi, r8
    rsi = v3681;

    // 0x142ab6a05: mov r9, r8
    r9 = v3681;

    // 0x142ab6a4f: mov rdx, r15
    rdx = v2831;

    // 0x142ab6a52: xor rdx, rax
    rdx = t42;

    // 0x142ab6a55: imul rdx, rax
    rdx = t43;

    // 0x142ab6a59: mov rsi, rdx
    rsi = v3794;

    // 0x142ab6a5c: shr rsi, 0x3c
    rsi = t44;

    // 0x142ab6a60: mov r13, rdx
    r13 = v3794;

    // 0x142ab6a66: shr r13, cl
    r13 = t45;

    // 0x142ab6a69: mov ecx, esi
    rcx = t46;

    // 0x142ab6a6b: shr r13, cl
    r13 = t47;

    // 0x142ab6a6e: xor r13, rdx
    r13 = t48;

    // 0x142ab6a71: imul r13, rax
    r13 = t49;

    // 0x142ab6a7f: mov rdx, r15
    rdx = v2831;

    // 0x142ab6a82: xor rdx, rax
    rdx = t50;

    // 0x142ab6a85: imul rdx, rax
    rdx = t51;

    // 0x142ab6a89: mov rsi, rdx
    rsi = v3850;

    // 0x142ab6a8c: shr rsi, 0x3c
    rsi = t52;

    // 0x142ab6a90: mov r8, rdx
    r8 = v3850;

    // 0x142ab6a96: shr r8, cl
    r8 = t53;

    // 0x142ab6a99: mov ecx, esi
    rcx = t54;

    // 0x142ab6a9b: shr r8, cl
    r8 = t55;

    // 0x142ab6a9e: xor r8, rdx
    r8 = t56;

    // 0x142ab6aa1: imul r8, rax
    r8 = t57;

    // 0x142ab6aa5: xor r8, r13
    r8 = t58;

    // 0x142ab6ab2: xor rax, r8
    rax = t59;

    // 0x142ab6ac6: mov r8, r15
    r8 = v2831;

    // 0x142ab6ac9: xor r8, rdx
    r8 = t60;

    // 0x142ab6acc: imul r8, rdx
    r8 = t61;

    // 0x142ab6ad0: mov rsi, r8
    rsi = v3933;

    // 0x142ab6ad3: shr rsi, 0x3c
    rsi = t62;

    // 0x142ab6ad7: mov r9, r8
    r9 = v3933;

    // 0x142ab6ae1: shr r9, cl
    r9 = t63;

    // 0x142ab6ae4: mov ecx, esi
    rcx = t64;

    // 0x142ab6ae6: shr r9, cl
    r9 = t65;

    // 0x142ab6ae9: xor r9, r8
    r9 = t66;

    // 0x142ab6aec: imul r9, rdx
    r9 = t67;

    // 0x142ab6af0: xor r9, r13
    r9 = t68;

    // 0x142ab6afd: xor rcx, r9
    rcx = t69;

    // 0x142ab6b00: or rcx, rax
    rcx = t70;

    // 0x142ab6b03: sete al
    rax = t71;

    // 0x142ab6b06: and al, dil
    rax = t72;

    // 0x142ab6b13: mov rdi, r15
    rdi = v2831;

    // 0x142ab6b16: xor rdi, rdx
    rdi = t73;

    // 0x142ab6b19: imul rdi, rdx
    rdi = t74;

    // 0x142ab6b1d: mov rsi, rdi
    rsi = v4025;

    // 0x142ab6b20: shr rsi, 0x3c
    rsi = t75;

    // 0x142ab6b24: mov r8, rdi
    r8 = v4025;

    // 0x142ab6b2a: shr r8, cl
    r8 = t76;

    // 0x142ab6b2d: mov ecx, esi
    rcx = t77;

    // 0x142ab6b2f: shr r8, cl
    r8 = t78;

    // 0x142ab6b32: xor r8, rdi
    r8 = t79;

    // 0x142ab6b35: imul r8, rdx
    r8 = t80;

    // 0x142ab6b39: xor r8, r13
    r8 = t81;

    // 0x142ab6b4e: sete cl
    rcx = t82;

    // 0x142ab6b6a: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x142ab6b7c: mov rdi, rax
    rdi = v4123;

    // 0x142ab6b7f: mov r9, rax
    r9 = v4123;

    // 0x142ab6b89: mov rsi, rdi
    rsi = v4138;

    // 0x142ab6b93: mov r15, r14
    r15 = v2846;

    // 0x142ab6ba3: mov rax, rdi
    rax = v4138;

    // 0x142ab6ba9: shr rax, cl
    rax = v4181;

    // 0x142ab6bc2: mov rdi, r9
    rdi = v4129;

    // 0x142ab6bc5: mov r10, r9
    r10 = v4129;

    // 0x142ab6bcf: mov rsi, r10
    rsi = v4225;

    // 0x142ab6bd6: mov r9, r10
    r9 = v4225;

    // 0x142ab6bdc: shr r9, cl
    r9 = v4238;

    // 0x142ab6c05: mov r10, rdi
    r10 = v4214;

    // 0x142ab6c13: mov rsi, r10
    rsi = v4307;

    // 0x142ab6c1a: mov r8, r12
    r8 = v2673;

    // 0x142ab6c24: mov r12, r10
    r12 = v4307;

    // 0x142ab6c2a: shr r12, cl
    r12 = v4333;

    // 0x142ab6c66: mov rsi, rdi
    rsi = v4214;

    // 0x142ab6c70: mov r15, rsi
    r15 = v4420;

    // 0x142ab6c77: mov r12, rsi
    r12 = v4420;

    // 0x142ab6c7d: shr r12, cl
    r12 = v4433;

    // 0x142ab6cb3: mov rcx, qword ptr [r8 + 0x1a8]
    rcx = v2755;

    // 0x142ab6cc4: mov rax, rcx
    rax = v4512;

    // 0x142ab6cc7: mov rdx, rcx
    rdx = v4512;

    // 0x142ab6cd1: mov rsi, rax
    rsi = v4527;

    // 0x142ab6cd8: mov r12, rax
    r12 = v4527;

    // 0x142ab6ce1: shr r12, cl
    r12 = v4540;

    // 0x142ab6cf6: mov rax, rdx
    rax = v4518;

    // 0x142ab6cf9: mov rsi, rdx
    rsi = v4518;

    // 0x142ab6d03: mov rdx, rsi
    rdx = v4582;

    // 0x142ab6d0a: mov r14, rsi
    r14 = v4582;

    // 0x142ab6d10: shr r14, cl
    r14 = v4595;

    // 0x142ab6d30: mov rdi, rax
    rdi = v4571;

    // 0x142ab6d41: mov rsi, rdi
    rsi = v4659;

    // 0x142ab6d48: mov r15, rdi
    r15 = v4659;

    // 0x142ab6d52: shr r15, cl
    r15 = v4672;

    // 0x142ab6d8e: mov r15, rax
    r15 = v4571;

    // 0x142ab6d98: mov rsi, r15
    rsi = v4752;

    // 0x142ab6d9f: mov r12, r15
    r12 = v4752;

    // 0x142ab6da5: shr r12, cl
    r12 = v4765;

    // 0x142ab6dda: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3144;

    // 0x142ab6dde: or rcx, qword ptr [rbp - 0x18]
    rcx = t83;

    // 0x142ab6de2: or r11, rcx
    r11 = t84;

    // 0x142ab6de5: mov rdx, rax
    rdx = v4826;

    // 0x142ab6de8: or rdx, qword ptr [rbp - 0x88]
    rdx = v4494;

    // 0x142ab6dfb: mov r10, qword ptr [rbp - 0x70]
    r10 = v3641;

    // 0x142ab6dff: mov rcx, r10
    rcx = v4893;

    // 0x142ab6e02: or rcx, rax
    rcx = v4880;

    // 0x142ab6e05: or rcx, rdx
    rcx = v4862;

    // 0x142ab6e0f: or r11, qword ptr [rbp - 0x30]
    r11 = v4853;

    // 0x142ab6e13: or r11, qword ptr [rbp - 0x60]
    r11 = v4922;

    // 0x142ab6e17: or r11, rcx
    r11 = v4929;

    // 0x142ab6e24: imul rcx, r11
    rcx = t85;

    // 0x142ab6e32: add rax, rcx
    rax = t86;

    // 0x142ab6e35: mov r11, rax
    r11 = v4951;

    // 0x142ab6e42: mov r9, qword ptr [rbp - 0x90]
    r9 = v2831;

    // 0x142ab6e49: mov rdi, r9
    rdi = v4963;

    // 0x142ab6e4c: xor rdi, rdx
    rdi = t87;

    // 0x142ab6e4f: imul rdi, rdx
    rdi = t88;

    // 0x142ab6e53: mov rsi, rdi
    rsi = v4974;

    // 0x142ab6e56: shr rsi, 0x3c
    rsi = t89;

    // 0x142ab6e5a: mov rax, rdi
    rax = v4974;

    // 0x142ab6e5d: mov cl, byte ptr [rbp - 0x58]
    rcx = t90;

    // 0x142ab6e60: shr rax, cl
    rax = t91;

    // 0x142ab6e63: mov ecx, esi
    rcx = t92;

    // 0x142ab6e65: shr rax, cl
    rax = t93;

    // 0x142ab6e68: xor rax, rdi
    rax = t94;

    // 0x142ab6e6b: imul rax, rdx
    rax = t95;

    // 0x142ab6e6f: xor rax, qword ptr [rbp - 0x40]
    rax = t96;

    // 0x142ab6e77: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x142ab6e7e: imul r11, qword ptr [r8 + 0x48]
    r11 = t97;

    // 0x142ab6e94: add rsi, rax
    rsi = t98;

    // 0x142ab6e9a: mov rax, qword ptr [rbp - 0x48]
    rax = v3246;

    // 0x142ab6e9e: or rax, qword ptr [rbp - 0x20]
    rax = t99;

    // 0x142ab6ea2: sete r11b
    r11 = t100;

    // 0x142ab6eb0: mov r12, qword ptr [rbp - 0x80]
    r12 = v3451;

    // 0x142ab6ebb: mov rdx, r12
    rdx = v5093;

    // 0x142ab6ec2: mov r15, r12
    r15 = v5093;

    // 0x142ab6ec5: mov dil, byte ptr [rbp - 1]
    rdi = t101;

    // 0x142ab6ec9: mov ecx, edi
    rcx = t102;

    // 0x142ab6ed3: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x142ab6eda: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x142ab6ee5: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x142ab6ef0: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2406;

    // 0x142ab6efe: mov rcx, qword ptr [r8 + 0x100]
    rcx = v2055;

    // 0x142ab6f0c: mov rcx, qword ptr [r8 + 0x120]
    rcx = v2057;

    // 0x142ab6f17: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x142ab6f2f: mov rax, qword ptr [rbp - 0x28]
    rax = v2922;

    // 0x142ab6f33: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3024;

    // 0x142ab6f3b: mov rax, qword ptr [rbp - 0x78]
    rax = v3353;

    // 0x142ab6f3f: and eax, r11d
    rax = t103;

    // 0x142ab6f51: imul rsi, rax
    rsi = t104;

    // 0x142ab6f5f: sub r11, rsi
    r11 = t105;

    // 0x142ab6f66: add r11, rsi
    r11 = v5276;

    // 0x142ab6f69: mov rsi, r15
    rsi = v5269;

    // 0x142ab6f6c: sub rsi, r11
    rsi = t106;

    // 0x142ab6f79: xor r9, r10
    r9 = t107;

    // 0x142ab6f7c: imul r9, r10
    r9 = t108;

    // 0x142ab6f80: mov rdx, r9
    rdx = v5321;

    // 0x142ab6f83: shr rdx, 0x3c
    rdx = t109;

    // 0x142ab6f87: mov rax, r9
    rax = v5321;

    // 0x142ab6f8a: mov ecx, edi
    rcx = t110;

    // 0x142ab6f8c: shr rax, cl
    rax = t111;

    // 0x142ab6f8f: mov ecx, edx
    rcx = t112;

    // 0x142ab6f91: shr rax, cl
    rax = t113;

    // 0x142ab6f9e: add r12, rsi
    r12 = t114;

    // 0x142ab6fa1: xor rax, r9
    rax = t115;

    // 0x142ab6fa4: imul rax, r10
    rax = t116;

    // 0x142ab6fa8: xor rax, r13
    rax = t117;

    // 0x142ab6fb4: add r12, r11
    r12 = v5294;

    // 0x142ab6fb7: mov r11, rax
    r11 = v5377;

    // 0x142ab6fba: sub r11, r12
    r11 = t118;

    // 0x142ab6fc7: mov r13, qword ptr [rbp - 0x68]
    r13 = v4214;

    // 0x142ab6fd2: mov rdx, r13
    rdx = v5428;

    // 0x142ab6fd9: mov rax, r13
    rax = v5428;

    // 0x142ab6fe3: shr rax, cl
    rax = v5441;

    // 0x142ab6ff5: add rbx, r11
    rbx = t119;

    // 0x142ab7006: mov r9, rax
    r9 = v5484;

    // 0x142ab7012: lea rdi, [r12 + rbx]
    rdi = v5399;

    // 0x142ab7020: sub r13, rdi
    r13 = t120;

    // 0x142ab7023: mov r10, qword ptr [rbp - 0x10]
    r10 = v4880;

    // 0x142ab702b: sub r9, r12
    r9 = t121;

    // 0x142ab702e: sub r9, rbx
    r9 = v5526;

    // 0x142ab7031: sub r9, r13
    r9 = v5534;

    // 0x142ab703e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4571;

    // 0x142ab704c: mov rax, rdx
    rax = v5561;

    // 0x142ab7053: mov r11, rdx
    r11 = v5561;

    // 0x142ab7059: shr r11, cl
    r11 = v5574;

    // 0x142ab706b: add rax, r9
    rax = t122;

    // 0x142ab707c: mov rcx, r11
    rcx = v5615;

    // 0x142ab707f: sub rcx, r12
    rcx = t123;

    // 0x142ab7082: sub rcx, rbx
    rcx = v5635;

    // 0x142ab708d: sub rcx, r13
    rcx = v5643;

    // 0x142ab7090: sub rcx, rax
    rcx = v5655;

    // 0x142ab709d: add rdx, rcx
    rdx = t124;

    // 0x142ab70a0: add rdi, qword ptr [rbp - 0x20]
    rdi = t125;

    // 0x142ab70a4: add rdi, r13
    rdi = v5681;

    // 0x142ab70a7: add rdi, rax
    rdi = v5689;

    // 0x142ab70b4: add rax, rdi
    rax = t126;

    // 0x142ab70bf: add rax, rdx
    rax = v5707;

    // 0x142ab70c6: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5142;

    // 0x142ab70cd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5155;

    // 0x142ab70d4: sub r11, rdx
    r11 = t127;

    // 0x142ab70d7: mov r13, qword ptr [rbp - 0x78]
    r13 = v5240;

    // 0x142ab70db: mov rax, r13
    rax = v5750;

    // 0x142ab70de: imul rax, r11
    rax = t128;

    // 0x142ab70e2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4214;

    // 0x142ab70e6: mov rcx, rbx
    rcx = v5758;

    // 0x142ab70e9: sub rcx, rdx
    rcx = t129;

    // 0x142ab70ec: add rdx, rax
    rdx = t130;

    // 0x142ab70ef: sub rcx, rax
    rcx = t131;

    // 0x142ab70f2: sub r11, rax
    r11 = t132;

    // 0x142ab70fa: add rdx, rcx
    rdx = v5770;

    // 0x142ab70fd: sub r11, rcx
    r11 = v5786;

    // 0x142ab7100: mov rax, r10
    rax = v5520;

    // 0x142ab7103: mov r12, qword ptr [rbp - 0x30]
    r12 = v3765;

    // 0x142ab7107: or rax, r12
    rax = v5816;

    // 0x142ab710a: or rax, qword ptr [rbp - 0x18]
    rax = v4862;

    // 0x142ab710e: mov r14, qword ptr [rbp - 0x60]
    r14 = v4093;

    // 0x142ab7112: or rax, r14
    rax = v5832;

    // 0x142ab7119: add r11, rdx
    r11 = v5798;

    // 0x142ab7126: mov r8, qword ptr [rbp - 0x80]
    r8 = v3451;

    // 0x142ab712a: mov rsi, r8
    rsi = v5855;

    // 0x142ab7134: mov rdx, rsi
    rdx = v5866;

    // 0x142ab713b: mov rdi, rsi
    rdi = v5866;

    // 0x142ab7161: mov rdx, r8
    rdx = v5917;

    // 0x142ab7168: mov r9, r8
    r9 = v5917;

    // 0x142ab71ad: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3741;

    // 0x142ab71c5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5168;

    // 0x142ab71cc: lea rdx, [r8 + rsi]
    rdx = v6002;

    // 0x142ab71e9: or rsi, r14
    rsi = v6040;

    // 0x142ab71ec: imul rsi, rdx
    rsi = v6008;

    // 0x142ab71f0: mov rdi, rbx
    rdi = v5758;

    // 0x142ab71fe: sub rdx, rcx
    rdx = v6008;

    // 0x142ab720c: add rsi, rcx
    rsi = v6095;

    // 0x142ab721c: add rcx, rdx
    rcx = v6091;

    // 0x142ab7222: mov rsi, r13
    rsi = v5750;

    // 0x142ab7237: add rdi, rax
    rdi = v6129;

    // 0x142ab723a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5181;

    // 0x142ab7241: sub r8, rax
    r8 = v6151;

    // 0x142ab7252: add rdx, r8
    rdx = v6153;

    // 0x142ab7255: mov r10, r12
    r10 = v5816;

    // 0x142ab7258: mov rbx, r12
    rbx = v5816;

    // 0x142ab725b: or r10, r14
    r10 = v5832;

    // 0x142ab725e: or r10, qword ptr [rbp - 0xe0]
    r10 = v4904;

    // 0x142ab7269: add rdx, rdi
    rdx = v6143;

    // 0x142ab726c: mov r9, qword ptr [rbp - 0x90]
    r9 = v2831;

    // 0x142ab7273: mov esi, r9d
    rsi = t133;

    // 0x142ab7276: and esi, 0x88ce5c5f
    rsi = t134;

    // 0x142ab727c: add rsi, rsi
    rsi = t135;

    // 0x142ab7284: add rdi, r9
    rdi = t136;

    // 0x142ab7287: mov r12, rdi
    r12 = v6228;

    // 0x142ab728a: sub rdi, rsi
    rdi = t137;

    // 0x142ab7297: mov rax, r9
    rax = v6205;

    // 0x142ab729a: and rax, rsi
    rax = t138;

    // 0x142ab729d: and r12, rsi
    r12 = t139;

    // 0x142ab72a0: and rdi, rsi
    rdi = t140;

    // 0x142ab72a3: mov r8, r9
    r8 = v6205;

    // 0x142ab72a6: shr r8, 0x22
    r8 = t141;

    // 0x142ab72aa: shr r9, 0x21
    r9 = t142;

    // 0x142ab72ae: and r9d, 0x69e4e20
    r9 = t143;

    // 0x142ab72ba: seta sil
    rsi = t144;

    // 0x142ab72be: or esi, r9d
    rsi = t145;

    // 0x142ab72c4: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x142ab72cb: mov rax, qword ptr [rbp - 0x28]
    rax = v5719;

    // 0x142ab72d8: mov rax, qword ptr [rbp - 0xe8]
    rax = v5039;

    // 0x142ab72ec: adc r8d, 0
    r8 = t146;

    // 0x142ab72f8: sub r8d, esi
    r8 = t147;

    // 0x142ab72fb: add r8d, 0x34f2710
    r8 = t148;

    // 0x142ab7302: shl r8, 0x22
    r8 = t149;

    // 0x142ab7306: or r8, rdi
    r8 = t150;

    // 0x142ab7309: mov rcx, r13
    rcx = v5750;

    // 0x142ab730c: imul rcx, r8
    rcx = t151;

    // 0x142ab731a: imul rdx, rcx
    rdx = t152;

    // 0x142ab731e: add rdx, r8
    rdx = t153;

    // 0x142ab7321: mov rax, qword ptr [rbp - 0xd8]
    rax = v5207;

    // 0x142ab7328: sub rax, r8
    rax = t154;

    // 0x142ab7335: imul rsi, rcx
    rsi = t155;

    // 0x142ab7339: add rsi, rax
    rsi = t156;

    // 0x142ab7340: add rsi, rdx
    rsi = v6442;

    // 0x142ab734b: mov r9, qword ptr [rbp - 0x68]
    r9 = v4214;

    // 0x142ab7358: mov rcx, r9
    rcx = v6497;

    // 0x142ab7369: mov rsi, rcx
    rsi = v6534;

    // 0x142ab7373: mov rsi, r9
    rsi = v6497;

    // 0x142ab73ab: mov r8, qword ptr [rbp - 0x70]
    r8 = v3641;

    // 0x142ab73b3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5129;

    // 0x142ab73ba: sub r15, rcx
    r15 = v6639;

    // 0x142ab73ce: add rax, rcx
    rax = v6633;

    // 0x142ab73d1: mov rsi, r9
    rsi = v6497;

    // 0x142ab73d4: sub rsi, rax
    rsi = v6677;

    // 0x142ab73eb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5194;

    // 0x142ab73ef: sub rdx, rax
    rdx = v6704;

    // 0x142ab73f2: add rdx, rcx
    rdx = t157;

    // 0x142ab73f5: mov rcx, rsi
    rcx = v6687;

    // 0x142ab73fc: mov r11, r14
    r11 = v5832;

    // 0x142ab73ff: sub rdx, rcx
    rdx = v6714;

    // 0x142ab7402: mov r9, rdx
    r9 = v6730;

    // 0x142ab740f: add rdx, r9
    rdx = t158;

    // 0x142ab7412: sub rsi, rcx
    rsi = v6687;

    // 0x142ab7415: add rcx, rax
    rcx = v6669;

    // 0x142ab7418: mov r14, qword ptr [rbp - 0x10]
    r14 = v4880;

    // 0x142ab7420: sub rsi, rdx
    rsi = v6750;

    // 0x142ab7423: add rcx, rdx
    rcx = v6768;

    // 0x142ab7426: mov r10, qword ptr [rbp - 0x88]
    r10 = v4494;

    // 0x142ab7431: add rcx, rsi
    rcx = v6790;

    // 0x142ab743e: sub rax, rcx
    rax = v6802;

    // 0x142ab744b: add rdx, rcx
    rdx = v6812;

    // 0x142ab744e: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4826;

    // 0x142ab7459: add rdx, rax
    rdx = v6814;

    // 0x142ab746e: imul rax, r13
    rax = t159;

    // 0x142ab7472: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2833;

    // 0x142ab7479: add rax, rcx
    rax = t160;

    // 0x142ab747c: mov r15, qword ptr [rbp - 0x58]
    r15 = v5019;

    // 0x142ab7480: sub rcx, r15
    rcx = t161;

    // 0x142ab748d: lea rsi, [rcx + rdx]
    rsi = t162;

    // 0x142ab7491: add rcx, rdx
    rcx = t162;

    // 0x142ab7494: add rcx, 0x2bfeb
    rcx = t163;

    // 0x142ab749f: mov r9, rdi
    r9 = v6637;

    // 0x142ab74a2: add r15, rdi
    r15 = t164;

    // 0x142ab74a5: add r15, rcx
    r15 = v6899;

    // 0x142ab74a8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3451;

    // 0x142ab74ac: sub rdi, r15
    rdi = t165;

    // 0x142ab74b9: add rdx, rdi
    rdx = t166;

    // 0x142ab74bc: mov rdi, rdx
    rdi = v6927;

    // 0x142ab74c3: add rcx, rdi
    rcx = v6937;

    // 0x142ab74c6: sub rsi, rcx
    rsi = v6875;

    // 0x142ab74c9: sub rdx, rdi
    rdx = v6927;

    // 0x142ab74cc: add rdi, r15
    rdi = v6907;

    // 0x142ab74d3: sub rdx, rsi
    rdx = v6957;

    // 0x142ab74d6: add rdi, rsi
    rdi = v6965;

    // 0x142ab74dd: add rdi, rdx
    rdi = v6985;

    // 0x142ab74ea: sub rcx, rdi
    rcx = t167;

    // 0x142ab74f7: add rdx, rdi
    rdx = t168;

    // 0x142ab74fe: add rdx, rcx
    rdx = v7017;

    // 0x142ab751e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5615;

    // 0x142ab7525: sub rdx, rcx
    rdx = v7064;

    // 0x142ab7528: mov rsi, rdx
    rsi = v7072;

    // 0x142ab7542: add rsi, rcx
    rsi = v7092;

    // 0x142ab7549: add rsi, rdx
    rsi = v7094;

    // 0x142ab7554: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5377;

    // 0x142ab7558: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5484;

    // 0x142ab755c: sub rsi, rdx
    rsi = t169;

    // 0x142ab7569: add rcx, rsi
    rcx = t170;

    // 0x142ab756c: add rdx, r9
    rdx = t171;

    // 0x142ab756f: mov rsi, rdx
    rsi = v7147;

    // 0x142ab757c: add rdx, rsi
    rdx = t172;

    // 0x142ab7583: add rdx, rcx
    rdx = v7159;

    // 0x142ab7598: imul rcx, r13
    rcx = t173;

    // 0x142ab75a6: add rdx, rcx
    rdx = t174;

    // 0x142ab75ad: sub rcx, rdx
    rcx = v7192;

    // 0x142ab75ba: add rsi, rcx
    rsi = t175;

    // 0x142ab75c2: sub rcx, rsi
    rcx = v7210;

    // 0x142ab75cf: lea r8, [rcx + rdi]
    r8 = t176;

    // 0x142ab75d7: sub rcx, r8
    rcx = v7232;

    // 0x142ab75e4: add r9, rcx
    r9 = t177;

    // 0x142ab75eb: sub rcx, r9
    rcx = v7248;

    // 0x142ab75ee: add rdi, rcx
    rdi = t178;

    // 0x142ab75f5: sub rcx, rdi
    rcx = v7270;

    // 0x142ab7602: add r10, rcx
    r10 = t179;

    // 0x142ab7609: add rax, rdx
    rax = v6855;

    // 0x142ab760c: add rax, rsi
    rax = v7312;

    // 0x142ab760f: add rax, r8
    rax = v7320;

    // 0x142ab7612: add rax, r9
    rax = v7328;

    // 0x142ab7615: add rax, rdi
    rax = v7336;

    // 0x142ab7618: add rax, r10
    rax = v7344;

    // 0x142ab7625: add rcx, rax
    rcx = t180;

    // 0x142ab7628: add rcx, qword ptr [rbp - 0x28]
    rcx = t181;

    // 0x142ab7633: pop rbp
    rbp = v2057;

    // 0x140454905: mov rsp, r12
    rsp = v6328;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5845;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6354;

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
    rax = v6121;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6197;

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
    rdx = v6478;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002560e: mov rax, rcx
    rax = v7404;

    // 0x140025611: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14002561b: mov r9, rdx
    r9 = v7460;

    // 0x14002561e: imul r9, r8
    r9 = t182;

    // 0x140025622: mov r10, r9
    r10 = v7520;

    // 0x140025625: shr r10, 0x20
    r10 = t183;

    // 0x140025629: mov rcx, r9
    rcx = v7520;

    // 0x14002562c: shr rcx, 0x3c
    rcx = t184;

    // 0x140025630: shr r10, cl
    r10 = t185;

    // 0x140025633: xor r10, r9
    r10 = t186;

    // 0x140025636: imul r10, r8
    r10 = t187;

    // 0x14002563a: xor r10, rdx
    r10 = t188;

    // 0x14002563d: mov bl, byte ptr [rax + 8]
    rbx = t189;

    // 0x140025640: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140025653: imul rax, r10
    rax = t190;

    // 0x140025661: xor rcx, rdx
    rcx = t191;

    // 0x140025664: xor rcx, rax
    rcx = t192;

    // 0x140025671: imul rax, r10
    rax = t193;

    // 0x14002567c: sub rdx, rax
    rdx = t194;

    // 0x14002567f: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x140486022: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141857dba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141857dc8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141857dda: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141857dec: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141857e01: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142ab6725: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ab6740: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v2833;

    // 0x142ab6766: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdfc67f290596c617;

    // 0x142ab6769: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x142ab6779: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdfc67f290596c618;

    // 0x142ab67a6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2922;

    // 0x142ab67f3: mov ecx, eax
    *(bytes<0>*)<sym> = t279;

    // 0x142ab67fb: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3024;

    // 0x142ab6822: mov ecx, eax
    *(bytes<0>*)<sym> = t280;

    // 0x142ab6847: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t281;
    *(uint8_t*)0x7fff001fee16 = t282;
    *(uint8_t*)0x7fff001fee15 = t283;
    *(uint8_t*)0x7fff001fee14 = t284;
    *(uint8_t*)0x7fff001fee13 = t285;
    *(uint8_t*)0x7fff001fee12 = t286;
    *(uint8_t*)0x7fff001fee11 = t287;
    *(uint64_t*)0x7fff001fee10 = v3126;

    // 0x142ab684e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3144;

    // 0x142ab6878: mov ecx, eax
    *(bytes<0>*)<sym> = t288;

    // 0x142ab6887: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t289;
    *(uint8_t*)0x7fff001fedf6 = t290;
    *(uint8_t*)0x7fff001fedf5 = t291;
    *(uint8_t*)0x7fff001fedf4 = t292;
    *(uint8_t*)0x7fff001fedf3 = t293;
    *(uint8_t*)0x7fff001fedf2 = t294;
    *(uint8_t*)0x7fff001fedf1 = t295;
    *(uint64_t*)0x7fff001fedf0 = v3095;

    // 0x142ab689e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t296;
    *(uint8_t*)0x7fff001fedee = t297;
    *(uint8_t*)0x7fff001feded = t298;
    *(uint8_t*)0x7fff001fedec = t299;
    *(uint8_t*)0x7fff001fedeb = t300;
    *(uint8_t*)0x7fff001fedea = t301;
    *(uint8_t*)0x7fff001fede9 = t302;
    *(uint64_t*)0x7fff001fede8 = v3246;

    // 0x142ab68c9: mov ecx, eax
    *(bytes<0>*)<sym> = t303;

    // 0x142ab68e6: cmp r8, rax
    *(bytes<0>*)<sym> = t304;

    // 0x142ab68ec: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3353;

    // 0x142ab68f3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3366;

    // 0x142ab6982: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x12;
    *(uint8_t*)0x7fff001fed36 = 0xe9;
    *(uint8_t*)0x7fff001fed35 = 0x8b;
    *(uint8_t*)0x7fff001fed34 = 0xc6;
    *(uint8_t*)0x7fff001fed33 = 0xb4;
    *(uint8_t*)0x7fff001fed32 = 0x61;
    *(uint8_t*)0x7fff001fed31 = 0xa0;
    *(uint64_t*)0x7fff001fed30 = v3515;

    // 0x142ab6996: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x1c;
    *(uint8_t*)0x7fff001fedb6 = 0x3b;
    *(uint8_t*)0x7fff001fedb5 = 0x66;
    *(uint8_t*)0x7fff001fedb4 = 0x12;
    *(uint8_t*)0x7fff001fedb3 = 0x8b;
    *(uint8_t*)0x7fff001fedb2 = 0xad;
    *(uint8_t*)0x7fff001fedb1 = 0x79;
    *(uint64_t*)0x7fff001fedb0 = v3451;

    // 0x142ab69c0: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3511;

    // 0x142ab69d1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb9;
    *(uint8_t*)0x7fff001fed2e = 0x48;
    *(uint8_t*)0x7fff001fed2d = 0xf3;
    *(uint8_t*)0x7fff001fed2c = 0xf1;
    *(uint8_t*)0x7fff001fed2b = 0x61;
    *(uint8_t*)0x7fff001fed2a = 0xf5;
    *(uint8_t*)0x7fff001fed29 = 0x51;
    *(uint64_t*)0x7fff001fed28 = v3621;

    // 0x142ab69dd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3641;

    // 0x142ab6a2d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x9;
    *(uint8_t*)0x7fff001fed46 = 0xd1;
    *(uint8_t*)0x7fff001fed45 = 0xf;
    *(uint8_t*)0x7fff001fed44 = 0xec;
    *(uint8_t*)0x7fff001fed43 = 0x31;
    *(uint8_t*)0x7fff001fed42 = 0xa1;
    *(uint8_t*)0x7fff001fed41 = 0x9b;
    *(uint64_t*)0x7fff001fed40 = v3741;

    // 0x142ab6a41: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3765;

    // 0x142ab6a69: mov ecx, esi
    *(bytes<0>*)<sym> = t305;

    // 0x142ab6a99: mov ecx, esi
    *(bytes<0>*)<sym> = t306;

    // 0x142ab6abf: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t307;
    *(uint8_t*)0x7fff001feda6 = t308;
    *(uint8_t*)0x7fff001feda5 = t309;
    *(uint8_t*)0x7fff001feda4 = t310;
    *(uint8_t*)0x7fff001feda3 = t311;
    *(uint8_t*)0x7fff001feda2 = t312;
    *(uint8_t*)0x7fff001feda1 = t313;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x142ab6add: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0xa0;

    // 0x142ab6ae4: mov ecx, esi
    *(bytes<0>*)<sym> = t314;

    // 0x142ab6b2d: mov ecx, esi
    *(bytes<0>*)<sym> = t315;

    // 0x142ab6b46: cmp r8, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x142ab6b56: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4093;

    // 0x142ab6b64: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8a0a456ebc3cc7ac;

    // 0x142ab6b96: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x2e;
    *(uint8_t*)0x7fff001fed3e = 0x78;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0xcb;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0x6d;
    *(uint8_t*)0x7fff001fed39 = 0x47;
    *(uint64_t*)0x7fff001fed38 = v2846;

    // 0x142ab6c08: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x33;
    *(uint8_t*)0x7fff001fedce = 0x82;
    *(uint8_t*)0x7fff001fedcd = 0xd1;
    *(uint8_t*)0x7fff001fedcc = 0x17;
    *(uint8_t*)0x7fff001fedcb = 0x8f;
    *(uint8_t*)0x7fff001fedca = 0xd9;
    *(uint8_t*)0x7fff001fedc9 = 0xec;
    *(uint64_t*)0x7fff001fedc8 = v4214;

    // 0x142ab6c1d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x142ab6c3c: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xa9;
    *(uint8_t*)0x7fff001fed66 = 0xac;
    *(uint8_t*)0x7fff001fed65 = 0x17;
    *(uint8_t*)0x7fff001fed64 = 0x18;
    *(uint8_t*)0x7fff001fed63 = 0x2d;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0x8b;
    *(uint64_t*)0x7fff001fed60 = v4265;

    // 0x142ab6c9c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x534078c4d689624f;

    // 0x142ab6cac: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4494;

    // 0x142ab6d33: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xed;
    *(uint8_t*)0x7fff001fed8e = 0xb2;
    *(uint8_t*)0x7fff001fed8d = 0x64;
    *(uint8_t*)0x7fff001fed8c = 0xfa;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0x1e;
    *(uint8_t*)0x7fff001fed89 = 0xe0;
    *(uint64_t*)0x7fff001fed88 = v4571;

    // 0x142ab6d4e: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x40;

    // 0x142ab6dc3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x641ff6990c79632d;

    // 0x142ab6dd3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4826;

    // 0x142ab6def: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4862;

    // 0x142ab6df7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4880;

    // 0x142ab6e08: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4904;

    // 0x142ab6e63: mov ecx, esi
    *(bytes<0>*)<sym> = t317;

    // 0x142ab6e73: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t318;
    *(uint8_t*)0x7fff001fedde = t319;
    *(uint8_t*)0x7fff001feddd = t320;
    *(uint8_t*)0x7fff001feddc = t321;
    *(uint8_t*)0x7fff001feddb = t322;
    *(uint8_t*)0x7fff001fedda = t323;
    *(uint8_t*)0x7fff001fedd9 = t324;
    *(uint64_t*)0x7fff001fedd8 = v5019;

    // 0x142ab6e83: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t325;
    *(uint8_t*)0x7fff001fed4e = t326;
    *(uint8_t*)0x7fff001fed4d = t327;
    *(uint8_t*)0x7fff001fed4c = t328;
    *(uint8_t*)0x7fff001fed4b = t329;
    *(uint8_t*)0x7fff001fed4a = t330;
    *(uint8_t*)0x7fff001fed49 = t331;
    *(uint64_t*)0x7fff001fed48 = v5039;

    // 0x142ab6ec9: mov ecx, edi
    *(bytes<0>*)<sym> = t332;

    // 0x142ab6ed6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x47;
    *(uint8_t*)0x7fff001fee16 = 0x13;
    *(uint8_t*)0x7fff001fee15 = 0x32;
    *(uint8_t*)0x7fff001fee14 = 0xae;
    *(uint8_t*)0x7fff001fee13 = 0xce;
    *(uint8_t*)0x7fff001fee12 = 0xd5;
    *(uint8_t*)0x7fff001fee11 = 0xaf;
    *(uint64_t*)0x7fff001fee10 = v5129;

    // 0x142ab6ede: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t333;
    *(uint8_t*)0x7fff001fed7e = t334;
    *(uint8_t*)0x7fff001fed7d = t335;
    *(uint8_t*)0x7fff001fed7c = t336;
    *(uint8_t*)0x7fff001fed7b = t337;
    *(uint8_t*)0x7fff001fed7a = t338;
    *(uint8_t*)0x7fff001fed79 = t339;
    *(uint64_t*)0x7fff001fed78 = v5142;

    // 0x142ab6ee9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t340;
    *(uint8_t*)0x7fff001fed86 = t341;
    *(uint8_t*)0x7fff001fed85 = t342;
    *(uint8_t*)0x7fff001fed84 = t343;
    *(uint8_t*)0x7fff001fed83 = t344;
    *(uint8_t*)0x7fff001fed82 = t345;
    *(uint8_t*)0x7fff001fed81 = t346;
    *(uint64_t*)0x7fff001fed80 = v5155;

    // 0x142ab6ef7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5168;

    // 0x142ab6f05: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t347;
    *(uint8_t*)0x7fff001fed6e = t348;
    *(uint8_t*)0x7fff001fed6d = t349;
    *(uint8_t*)0x7fff001fed6c = t350;
    *(uint8_t*)0x7fff001fed6b = t351;
    *(uint8_t*)0x7fff001fed6a = t352;
    *(uint8_t*)0x7fff001fed69 = t353;
    *(uint64_t*)0x7fff001fed68 = v5181;

    // 0x142ab6f13: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t354;
    *(uint8_t*)0x7fff001fedf6 = t355;
    *(uint8_t*)0x7fff001fedf5 = t356;
    *(uint8_t*)0x7fff001fedf4 = t357;
    *(uint8_t*)0x7fff001fedf3 = t358;
    *(uint8_t*)0x7fff001fedf2 = t359;
    *(uint8_t*)0x7fff001fedf1 = t360;
    *(uint64_t*)0x7fff001fedf0 = v5194;

    // 0x142ab6f1e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t361;
    *(uint8_t*)0x7fff001fed5e = t362;
    *(uint8_t*)0x7fff001fed5d = t363;
    *(uint8_t*)0x7fff001fed5c = t364;
    *(uint8_t*)0x7fff001fed5b = t365;
    *(uint8_t*)0x7fff001fed5a = t366;
    *(uint8_t*)0x7fff001fed59 = t367;
    *(uint64_t*)0x7fff001fed58 = v5207;

    // 0x142ab6f37: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x56;
    *(uint64_t*)0x7fff001ff008 = v5224;

    // 0x142ab6f3f: and eax, r11d
    *(bytes<0>*)<sym> = t368;

    // 0x142ab6f42: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t369;
    *(uint8_t*)0x7fff001fedbe = t370;
    *(uint8_t*)0x7fff001fedbd = t371;
    *(uint8_t*)0x7fff001fedbc = t372;
    *(uint8_t*)0x7fff001fedbb = t373;
    *(uint8_t*)0x7fff001fedba = t374;
    *(uint8_t*)0x7fff001fedb9 = t375;
    *(uint64_t*)0x7fff001fedb8 = v5240;

    // 0x142ab6f8a: mov ecx, edi
    *(bytes<0>*)<sym> = t332;

    // 0x142ab6f8f: mov ecx, edx
    *(bytes<0>*)<sym> = t376;

    // 0x142ab6fab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t377;
    *(uint8_t*)0x7fff001fede6 = t378;
    *(uint8_t*)0x7fff001fede5 = t379;
    *(uint8_t*)0x7fff001fede4 = t380;
    *(uint8_t*)0x7fff001fede3 = t381;
    *(uint8_t*)0x7fff001fede2 = t382;
    *(uint8_t*)0x7fff001fede1 = t383;
    *(uint64_t*)0x7fff001fede0 = v5377;

    // 0x142ab7009: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xdb;
    *(uint8_t*)0x7fff001fedee = 0x31;
    *(uint8_t*)0x7fff001feded = 0xca;
    *(uint8_t*)0x7fff001fedec = 0xde;
    *(uint8_t*)0x7fff001fedeb = 0xed;
    *(uint8_t*)0x7fff001fedea = 0x8e;
    *(uint8_t*)0x7fff001fede9 = 0x66;
    *(uint64_t*)0x7fff001fede8 = v5484;

    // 0x142ab7078: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x6a;
    *(uint8_t*)0x7fff001fedfe = 0xa4;
    *(uint8_t*)0x7fff001fedfd = 0x4c;
    *(uint8_t*)0x7fff001fedfc = 0xcf;
    *(uint8_t*)0x7fff001fedfb = 0xaf;
    *(uint8_t*)0x7fff001fedfa = 0xd9;
    *(uint8_t*)0x7fff001fedf9 = 0xe8;
    *(uint64_t*)0x7fff001fedf8 = v5615;

    // 0x142ab70c2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t384;
    *(uint8_t*)0x7fff001fee0e = t385;
    *(uint8_t*)0x7fff001fee0d = t386;
    *(uint8_t*)0x7fff001fee0c = t387;
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint64_t*)0x7fff001fee08 = v5719;

    // 0x142ab7273: mov esi, r9d
    *(bytes<0>*)<sym> = t391;

    // 0x142ab7276: and esi, 0x88ce5c5f
    *(bytes<0>*)<sym> = t392;

    // 0x142ab72ae: and r9d, 0x69e4e20
    *(bytes<0>*)<sym> = t393;

    // 0x142ab72b7: cmp rdi, r12
    *(bytes<0>*)<sym> = t394;

    // 0x142ab72be: or esi, r9d
    *(bytes<0>*)<sym> = t395;

    // 0x142ab72c1: cmp r12, rax
    *(bytes<0>*)<sym> = t396;

    // 0x142ab72cf: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v6330;

    // 0x142ab72d3: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v5845;

    // 0x142ab72df: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t411;
    *(uint8_t*)0x7fff001fee8e = t412;
    *(uint8_t*)0x7fff001fee8d = t413;
    *(uint8_t*)0x7fff001fee8c = t414;
    *(uint8_t*)0x7fff001fee8b = t415;
    *(uint8_t*)0x7fff001fee8a = t416;
    *(uint8_t*)0x7fff001fee89 = t417;
    *(uint64_t*)0x7fff001fee88 = v6354;

    // 0x142ab72e4: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6121;

    // 0x142ab72ec: adc r8d, 0
    *(bytes<0>*)<sym> = t418;

    // 0x142ab72f0: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v6197;

    // 0x142ab72f8: sub r8d, esi
    *(bytes<0>*)<sym> = t419;

    // 0x142ab72fb: add r8d, 0x34f2710
    *(bytes<0>*)<sym> = t420;

    // 0x142ab7343: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
    *(uint64_t*)0x7fff001fefb0 = v6478;

    // 0x142ab7361: cmp eax, 0x20
    *(bytes<0>*)<sym> = 0x7d9ec63;

    // 0x142ab737c: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x5a22f1;

    // 0x142ab745c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0x46;
    *(uint8_t*)0x7fff001fefdd = 0x11;
    *(uint8_t*)0x7fff001fefdc = 0x5f;
    *(uint8_t*)0x7fff001fefdb = 0xc;
    *(uint8_t*)0x7fff001fefda = 0x97;
    *(uint8_t*)0x7fff001fefd9 = 0x8e;
    *(uint64_t*)0x7fff001fefd8 = v6828;

    // 0x142ab7501: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t428;
    *(uint8_t*)0x7fff001fefe6 = t429;
    *(uint8_t*)0x7fff001fefe5 = t430;
    *(uint8_t*)0x7fff001fefe4 = t431;
    *(uint8_t*)0x7fff001fefe3 = t432;
    *(uint8_t*)0x7fff001fefe2 = t433;
    *(uint8_t*)0x7fff001fefe1 = t434;
    *(uint64_t*)0x7fff001fefe0 = v7029;

    // 0x142ab754c: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7106;

    // 0x142ab7586: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t435;
    *(uint8_t*)0x7fff001feff6 = t436;
    *(uint8_t*)0x7fff001feff5 = t437;
    *(uint8_t*)0x7fff001feff4 = t438;
    *(uint8_t*)0x7fff001feff3 = t439;
    *(uint8_t*)0x7fff001feff2 = t440;
    *(uint8_t*)0x7fff001feff1 = t441;
    *(uint64_t*)0x7fff001feff0 = v7171;

    // 0x140454908: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x14045490d;

    // 0x140454915: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x140454919;

    // 0x140025608: push rsi
    *(uint8_t*)0x7fff001feff7 = t442;
    *(uint8_t*)0x7fff001feff6 = t443;
    *(uint8_t*)0x7fff001feff5 = t444;
    *(uint8_t*)0x7fff001feff4 = t445;
    *(uint8_t*)0x7fff001feff3 = t446;
    *(uint8_t*)0x7fff001feff2 = t447;
    *(uint8_t*)0x7fff001feff1 = t448;
    *(uint64_t*)0x7fff001feff0 = v7424;

    // 0x140025609: push rbx
    *(uint8_t*)0x7fff001fefef = t449;
    *(uint8_t*)0x7fff001fefee = t450;
    *(uint8_t*)0x7fff001fefed = t451;
    *(uint8_t*)0x7fff001fefec = t452;
    *(uint8_t*)0x7fff001fefeb = t453;
    *(uint8_t*)0x7fff001fefea = t454;
    *(uint8_t*)0x7fff001fefe9 = t455;
    *(uint64_t*)0x7fff001fefe8 = v7454;

    // 0x14002567f: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x56;
    *(uint64_t*)0x7fff001fefb8 = 0x140025681;

    // 0xdf3d8a8386806bf6: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t456;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t456;

    // 0xdf3d8a8386806bf8: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t457;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t457;

    // 0xdf3d8a8386806bfa: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t458;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t458;

    // 0xdf3d8a8386806bfc: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t459;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t459;

    // 0xdf3d8a8386806bfe: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t460;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t460;

    // 0xdf3d8a8386806c00: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t461;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t461;

    // 0xdf3d8a8386806c02: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t462;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t462;

    // 0xdf3d8a8386806c04: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t463;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t463;

    // 0xdf3d8a8386806c06: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t464;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t464;

    // 0xdf3d8a8386806c08: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t465;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t465;

    // 0xdf3d8a8386806c0a: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t466;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t466;

    // 0xdf3d8a8386806c0c: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t467;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t467;

    // 0xdf3d8a8386806c0e: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t468;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t468;

    // 0xdf3d8a8386806c10: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t469;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t469;

    // 0xdf3d8a8386806c12: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t470;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t470;

    // 0xdf3d8a8386806c14: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t471;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t471;

    // 0xdf3d8a8386806c16: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t472;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t472;

    // 0xdf3d8a8386806c18: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t473;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t473;

    // 0xdf3d8a8386806c1a: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t474;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t474;

    // 0xdf3d8a8386806c1c: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t475;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t475;

    // 0xdf3d8a8386806c1e: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t476;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t476;

    // 0xdf3d8a8386806c20: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t477;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t477;

    // 0xdf3d8a8386806c22: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t478;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t478;

    // 0xdf3d8a8386806c24: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t479;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t479;

    // 0xdf3d8a8386806c26: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t480;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t480;

    // 0xdf3d8a8386806c28: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t481;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t481;

    // 0xdf3d8a8386806c2a: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t482;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t482;

    // 0xdf3d8a8386806c2c: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t483;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t483;

    // 0xdf3d8a8386806c2e: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t484;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t484;

    // 0xdf3d8a8386806c30: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t485;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t485;

    // 0xdf3d8a8386806c32: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t486;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t486;

    // 0xdf3d8a8386806c34: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t487;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t487;

    // 0xdf3d8a8386806c36: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t488;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t488;

    // 0xdf3d8a8386806c38: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t489;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t489;

    // 0xdf3d8a8386806c3a: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t490;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t490;

    // 0xdf3d8a8386806c3c: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t491;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t491;

    // 0xdf3d8a8386806c3e: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t492;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t492;

    // 0xdf3d8a8386806c40: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t493;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t493;

    // 0xdf3d8a8386806c42: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t494;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t494;

    // 0xdf3d8a8386806c44: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t495;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t495;

    // 0xdf3d8a8386806c46: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t496;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t496;

    // 0xdf3d8a8386806c48: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t497;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t497;

    // 0xdf3d8a8386806c4a: add byte ptr [rax], al
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t498;
    *(uint8_t*)0xa6ffe2fbdbfe3c6e = t498;
```
