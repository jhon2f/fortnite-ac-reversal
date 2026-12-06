# Devirtualized pseudocode — chain driver_14044d1d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044d1d2` |
| seed | `0xce2e32a53faed41d` |
| insns_emulated | `3735` |
| expected_insns | `1049` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x897ae6a1501575c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1032 |
| raw mem_writes | 6317 |
| stmts after lifting | 2247 |
| constant-only writes before fold | 1178 |
| constant-only writes after fold  | 1178 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 627 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x897ae6a150156180
   rcx = 0xead2867f5ecece95
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x897ae6a1501575c4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3237)
    t2 = (v3249 - v3245)
    t3 = (v3270 + v3251)
    t4 = (v3272 - v3230)
    t5 = (v3280 * v3238)
    t6 = (v3251 + v2927)
    t7 = (v3292 - v3230)
    t8 = (v3309 - v3288)
    t9 = (v3230 + v3245)
   t10 = (v3354 ^ v3352)
   t11 = (v3356 * v3352)
   t12 = (v3367 >> 0x3c)
   t13 = (v3393 >> 0x20)
   t14 = zext<?>(v3404)
   t15 = (v3397 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t16 = (v3329 + v3288)
   t17 = (v3414 + v3325)
   t18 = (v3407 ^ v3363)
   t19 = (v3441 * v3352)
   t20 = (v3454 ^ v3452)
   t21 = (v3456 * v3452)
   t22 = (v3467 >> 0x3c)
   t23 = (v3476 >> 0x20)
   t24 = zext<?>(v3487)
   t25 = (v3480 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t26 = (v3490 ^ v3463)
   t27 = (v3497 * v3452)
   t28 = (v3448 ^ v3504)
   t29 = (v3515 + v3508)
   t30 = (v3527 ^ v3525)
   t31 = (v3529 * v3525)
   t32 = (v3540 >> 0x3c)
   t33 = (v3549 >> 0x20)
   t34 = zext<?>(v3560)
   t35 = (v3553 >> (zext<64>(extract<7:0>(v3542)) & 0x3f))
   t36 = (v3563 ^ v3536)
   t37 = (v3570 * v3525)
   t38 = (v3577 ^ v3504)
   t39 = (v3588 ^ v3581)
   t40 = (v3599 ^ v3597)
   t41 = (v3601 * v3597)
   t42 = (v3612 >> 0x3c)
   t43 = (v3621 >> 0x20)
   t44 = zext<?>(v3632)
   t45 = (v3625 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t46 = (v3635 ^ v3608)
   t47 = (v3642 * v3597)
   t48 = (v3649 ^ v3504)
   t49 = (v3660 ^ v3653)
   t50 = (v3662 | v3590)
   t51 = concat(0x0, ((v3705 == 1) ? 0x1 : 0x0))
   t52 = (v3337 ^ v3709)
   t53 = (v3711 * v3709)
   t54 = (v3722 >> 0x3c)
   t55 = (v3731 >> 0x20)
   t56 = zext<?>(v3742)
   t57 = (v3735 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t58 = (v3745 ^ v3718)
   t59 = (v3752 * v3709)
   t60 = (v3759 ^ v3504)
   t61 = concat(0x0, ((v3785 == 1) ? 0x1 : 0x0))
   t62 = (v3793 ^ v3791)
   t63 = (v3795 * v3791)
   t64 = (v3806 >> 0x3c)
   t65 = (v3832 >> 0xc)
   t66 = zext<?>(v3843)
   t67 = (v3836 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t68 = zext<?>(v3853)
   t69 = (v3874 ^ v3872)
   t70 = (v3876 * v3872)
   t71 = (v3887 >> 0x3c)
   t72 = (v3896 >> 0xc)
   t73 = zext<?>(v3907)
   t74 = (v3900 >> (zext<64>(extract<7:0>(v3889)) & 0x3f))
   t75 = (v3846 ^ v3802)
   t76 = (v3917 * v3791)
   t77 = (v3910 ^ v3883)
   t78 = (v3928 * v3872)
   t79 = (v3935 ^ v3924)
   t80 = (v3948 ^ v3946)
   t81 = (v3950 * v3946)
   t82 = (v3961 >> 0x3c)
   t83 = (v3970 >> 0xc)
   t84 = zext<?>(v3981)
   t85 = (v3974 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t86 = (v3991 ^ v3939)
   t87 = (v3984 ^ v3957)
   t88 = (v4000 * v3946)
   t89 = (v4007 ^ v3924)
   t90 = (v4018 ^ v4011)
   t91 = (v3517 * v3854)
   t92 = (v4051 - v4027)
   t93 = (v4053 + 0x4251f)
   t94 = (v4020 | v3993)
   t95 = concat(extract<63:8>(v3939), ((v4078 == 1) ? 0x1 : 0x0))
   t96 = (v4084 ^ v4082)
   t97 = (v4086 * v4082)
   t98 = (v4097 >> 0x3c)
   t99 = (v4106 >> 0xc)
  t100 = zext<?>(v4117)
  t101 = (v4110 >> (zext<64>(extract<7:0>(v4099)) & 0x3f))
  t102 = (v4120 ^ v4093)
  t103 = (v4127 * v4082)
  t104 = (v4134 ^ v3924)
  t105 = concat(0x0, ((v4160 == 1) ? 0x1 : 0x0))
  t106 = (v4190 ^ v4188)
  t107 = (v4192 * v4188)
  t108 = (v4203 >> 0x3c)
  t109 = (v4212 >> 0xc)
  t110 = zext<?>(v4223)
  t111 = (v4216 >> (zext<64>(extract<7:0>(v4205)) & 0x3f))
  t112 = (v4226 ^ v4199)
  t113 = (v4233 * v4188)
  t114 = (v4240 ^ v3924)
  t115 = (v4244 - v4251)
  t116 = (v4267 + v4259)
  t117 = (v4537 - v4289)
  t118 = (v4762 - v4289)
  t119 = (v4796 + v4777)
  t120 = (v5053 - v5045)
  t121 = (v5276 - v5043)
  t122 = (v5310 + v5302)
  t123 = (v5045 + v5322)
  t124 = (v5351 + v5343)
  t125 = zext<?>(v5384)
  t126 = zext<?>(v5387)
  t127 = zext<?>(v5395)
  t128 = (v3789 + v5404)
  t129 = (v5406 - v5396)
  t130 = (v5408 & v5418)
  t131 = (v5427 >> 0x22)
  t132 = (v5436 >> 0x21)
  t133 = zext<?>(v5445)
  t134 = zext<?>(v5461)
  t135 = (v5410 & v5418)
  t136 = zext<?>(v5485)
  t137 = zext<?>(v5494)
  t138 = (v5495 << 0x22)
  t139 = (v5503 | v5470)
  t140 = (v5517 - v5510)
  t141 = (v5538 * v5519)
  t142 = (v5510 + v5540)
  t143 = zext<?>(v5552)
  t144 = zext<?>(v5555)
  t145 = zext<?>(v5563)
  t146 = zext<?>(v5574)
  t147 = zext<?>(v5579)
  t148 = zext<?>(v5587)
  t149 = zext<?>(v5596)
  t150 = zext<?>(v5599)
  t151 = zext<?>(v5608)
  t152 = (v5616 >> 0x16)
  t153 = (v5625 >> 0x15)
  t154 = zext<?>(v5634)
  t155 = concat(0x0, ((v5651 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, (((~(v5668) & ~(v5672)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5676)
  t158 = zext<?>(v5687)
  t159 = zext<?>(v5692)
  t160 = zext<?>(v5700)
  t161 = zext<?>(v5709)
  t162 = zext<?>(v5718)
  t163 = (v5710 << 0x16)
  t164 = (v5609 | v5726)
  t165 = (v5740 >> 0x2c)
  t166 = (v5749 >> 0x2b)
  t167 = zext<?>(v5758)
  t168 = concat(0x0, ((v5775 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, ((v5795 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5799)
  t171 = zext<?>(v5807)
  t172 = concat(0x0, (((~(v5824) & ~(v5828)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5832)
  t174 = zext<?>(v5841)
  t175 = concat(0x0, ((v5862 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v5866)
  t177 = zext<?>(v5874)
  t178 = zext<?>(v5882)
  t179 = zext<?>(v5890)
  t180 = zext<?>(v5899)
  t181 = (v5908 & v5733)
  t182 = zext<?>(v5917)
  t183 = (v5918 << 0x2c)
  t184 = (v5910 | v5926)
  t185 = (v5940 - v5540)
  t186 = (v5933 - v5544)
  t187 = zext<?>(v6024)
  t188 = zext<?>(v6027)
  t189 = zext<?>(v6035)
  t190 = zext<?>(v6038)
  t191 = zext<?>(v6046)
  t192 = zext<?>(v6055)
  t193 = zext<?>(v6058)
  t194 = zext<?>(v6066)
  t195 = zext<?>(v6075)
  t196 = zext<?>(v6078)
  t197 = zext<?>(v6087)
  t198 = (v6095 >> 0x1a)
  t199 = zext<?>(v6104)
  t200 = zext<?>(v6107)
  t201 = (v6115 >> 0x19)
  t202 = zext<?>(v6124)
  t203 = concat(0x0, (((~(v6141) & ~(v6145)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v6157)
  t205 = zext<?>(v6168)
  t206 = zext<?>(v6177)
  t207 = (v6178 << 0x1a)
  t208 = (v6088 | v6188)
  t209 = zext<?>(v6204)
  t210 = (v6212 >> 0x34)
  t211 = (v3789 >> 0x33)
  t212 = zext<?>(v6228)
  t213 = zext<?>(v6236)
  t214 = concat(0x0, (((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v6261)
  t216 = zext<?>(v6270)
  t217 = concat(0x0, ((v6291 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6295)
  t219 = zext<?>(v6303)
  t220 = zext<?>(v6311)
  t221 = concat(extract<63:16>(v6214), (extract<15:0>(v6214) + zext<?>(v6322)))
  t222 = zext<?>(v6336)
  t223 = zext<?>(v6345)
  t224 = (v6346 << 0x34)
  t225 = (v6195 & v6361)
  t226 = (v6363 | v6354)
  t227 = (v6370 - v5544)
  t228 = (v6773 - v6721)
  t229 = (v6775 * v6764)
  t230 = (v7352 - v6783)
  t231 = (v7374 + v6721)
  t232 = (v7448 - v7450)
  t233 = (v7460 + v7450)
  t234 = (v7571 - v7578)
  t235 = (v7642 - v7644)
  t236 = (v6903 - v7697)
  t237 = (v7705 + v7713)
  t238 = (v7715 * v3854)
  t239 = (v7721 - v7697)
  t240 = (v7723 + v7713)
  t241 = (v7713 - v7717)
  t242 = (v7723 + v7733)
  t243 = (v7705 + v7733)
  t244 = (v7795 + v7733)
  t245 = (v7840 * v7731)
  t246 = (v7847 + v7853)
  t247 = (v7717 + v7853)
  t248 = (v7975 * v7968)
  t249 = (v7968 * v7981)
  t250 = (v7987 + v7983)
  t251 = (v8009 + v8001)
  t252 = (v8031 + v8023)
  t253 = (v8053 + v8045)
  t254 = (v7977 + v3140)
  t255 = (v8107 + v8099)
  t256 = (v8109 + v5365)
  t257 = (v8295 * v8293)
  t258 = (v8301 >> 0x20)
  t259 = (v8310 >> 0x3c)
  t260 = (v8303 >> (zext<64>(extract<7:0>(v8312)) & 0x3f))
  t261 = (v8319 ^ v8297)
  t262 = (v8326 * v8293)
  t263 = (v8333 ^ v8289)
  t264 = (v8357 * v8337)
  t265 = (v8363 ^ v8289)
  t266 = (v8365 ^ v8359)
  t267 = (v8337 * v8291)
  t268 = (v8383 - v8379)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v3179)
  t354 = extract<55:48>(v3179)
  t355 = extract<47:40>(v3179)
  t356 = extract<39:32>(v3179)
  t357 = extract<31:24>(v3179)
  t358 = extract<23:16>(v3179)
  t359 = extract<15:8>(v3179)
  t360 = (extract<31:0>(v3179) >> 0x1f)
  t361 = extract<63:56>(v3245)
  t362 = extract<55:48>(v3245)
  t363 = extract<47:40>(v3245)
  t364 = extract<39:32>(v3245)
  t365 = extract<31:24>(v3245)
  t366 = extract<23:16>(v3245)
  t367 = extract<15:8>(v3245)
  t368 = extract<31:0>(v3369)
  t369 = extract<63:56>(v3422)
  t370 = extract<55:48>(v3422)
  t371 = extract<47:40>(v3422)
  t372 = extract<39:32>(v3422)
  t373 = extract<31:24>(v3422)
  t374 = extract<23:16>(v3422)
  t375 = extract<15:8>(v3422)
  t376 = extract<31:0>(v3469)
  t377 = extract<31:0>(v3542)
  t378 = extract<31:0>(v3614)
  t379 = extract<31:0>(v3724)
  t380 = (v3763 - v3770)
  t381 = extract<31:0>(v3808)
  t382 = (extract<31:0>(v3787) & extract<31:0>(v3707))
  t383 = extract<63:56>(v3854)
  t384 = extract<55:48>(v3854)
  t385 = extract<47:40>(v3854)
  t386 = extract<39:32>(v3854)
  t387 = extract<31:24>(v3853)
  t388 = extract<23:16>(v3853)
  t389 = extract<15:8>(v3853)
  t390 = extract<31:0>(v3889)
  t391 = extract<31:0>(v3963)
  t392 = extract<31:0>(v4099)
  t393 = (v4145 - v4152)
  t394 = extract<31:0>(v4205)
  t395 = extract<63:56>(v4289)
  t396 = extract<55:48>(v4289)
  t397 = extract<47:40>(v4289)
  t398 = extract<39:32>(v4289)
  t399 = extract<31:24>(v4289)
  t400 = extract<23:16>(v4289)
  t401 = extract<15:8>(v4289)
  t402 = extract<63:56>(v5365)
  t403 = extract<55:48>(v5365)
  t404 = extract<47:40>(v5365)
  t405 = extract<39:32>(v5365)
  t406 = extract<31:24>(v5365)
  t407 = extract<23:16>(v5365)
  t408 = extract<15:8>(v5365)
  t409 = extract<31:0>(v3789)
  t410 = (v5384 & 0x234e8065)
  t411 = (v5387 + v5387)
  t412 = (extract<31:0>(v5438) & 0x30c11c35)
  t413 = (v5420 - v5404)
  t414 = (extract<31:0>(v5429) + zext<?>(v5455))
  t415 = (v5420 - v5470)
  t416 = (v5461 - (v5445 + zext<?>(v5479)))
  t417 = (v5485 + 0x18608e1a)
  t418 = extract<63:56>(v5519)
  t419 = extract<55:48>(v5519)
  t420 = extract<47:40>(v5519)
  t421 = extract<39:32>(v5519)
  t422 = extract<31:24>(v5519)
  t423 = extract<23:16>(v5519)
  t424 = extract<15:8>(v5519)
  t425 = (v5552 & 0x14bec0)
  t426 = (v5555 + v5555)
  t427 = extract<31:0>((v3789 + v5572))
  t428 = (v5574 & 0x3fffff)
  t429 = -(v5563)
  t430 = extract<31:0>((v3789 + v5588))
  t431 = (v5596 + 0x34bec0)
  t432 = (v5599 & 0x3fffff)
  t433 = (extract<31:0>(v5627) & 0x1fb3a9)
  t434 = (v5579 - 0x34bec0)
  t435 = (v5608 - v5579)
  t436 = (extract<31:0>(v5618) + extract<31:0>(v5657))
  t437 = extract<31:0>((v5677 + v5685))
  t438 = (v5687 & 0x3fffff)
  t439 = (v5687 - v5634)
  t440 = (v5700 - extract<31:0>(v5674))
  t441 = (0x3fffff & v5709)
  t442 = (extract<31:0>(v5751) & 0xa30c6)
  t443 = (v5692 - 0xfd9d4)
  t444 = (v5676 & 0x3fffff)
  t445 = (extract<31:0>(v5797) & extract<31:0>(v5657))
  t446 = (v5799 | extract<31:0>(v5781))
  t447 = (v5718 - v5692)
  t448 = (v5634 + extract<31:0>(v5674))
  t449 = -(v5832)
  t450 = (v5841 & 0x3fffff)
  t451 = (extract<31:0>(v5864) & extract<31:0>(v5674))
  t452 = (v5866 | extract<31:0>(v5830))
  t453 = (v5874 | v5758)
  t454 = (v5807 + extract<31:0>(v5742))
  t455 = (v5890 - v5882)
  t456 = (v5899 + 0xd1863)
  t457 = extract<63:56>(v5989)
  t458 = extract<55:48>(v5989)
  t459 = extract<47:40>(v5989)
  t460 = extract<39:32>(v5989)
  t461 = extract<31:24>(v5989)
  t462 = extract<23:16>(v5989)
  t463 = extract<15:8>(v5989)
  t464 = (v6024 & 0x3ffffff)
  t465 = (v6035 & 0x1f42014)
  t466 = (v6038 + v6038)
  t467 = extract<31:0>((0x3f42014 + v3789))
  t468 = (v6055 & 0x3ffffff)
  t469 = -(v6046)
  t470 = extract<31:0>((v3789 + v6067))
  t471 = (v6075 + 0x3f42014)
  t472 = (v6078 & 0x3ffffff)
  t473 = extract<31:0>(v6097)
  t474 = (v6104 & 0x3ffffff)
  t475 = (extract<31:0>(v6117) & 0x3fd4e4b)
  t476 = (v6087 - v6058)
  t477 = (v6058 - v6027)
  t478 = ((extract<31:0>(v6097) + 0x3fea725) + zext<?>(v6151))
  t479 = (v6157 - v6124)
  t480 = (v6168 - extract<31:0>(v6147))
  t481 = (v6177 & 0x3ffffff)
  t482 = (extract<31:0>(v6221) & 0x641)
  t483 = (v6157 & 0x3ffffff)
  t484 = (v6204 - v6236)
  t485 = (v6124 + extract<31:0>(v6147))
  t486 = -(v6261)
  t487 = (v6270 & 0x3ffffff)
  t488 = (extract<31:0>(v6293) & extract<31:0>(v6147))
  t489 = (v6295 | extract<31:0>(v6259))
  t490 = (v6303 + v6228)
  t491 = (v6236 - v6107)
  t492 = (extract<31:0>(v6328) - v6311)
  t493 = (v6336 + 0xb20)
  t494 = extract<63:56>(v6463)
  t495 = extract<55:48>(v6463)
  t496 = extract<47:40>(v6463)
  t497 = extract<39:32>(v6463)
  t498 = extract<31:24>(v6463)
  t499 = extract<23:16>(v6463)
  t500 = extract<15:8>(v6463)
  t501 = extract<63:56>(v6746)
  t502 = extract<55:48>(v6746)
  t503 = extract<47:40>(v6746)
  t504 = extract<39:32>(v6746)
  t505 = extract<63:56>(v6877)
  t506 = extract<55:48>(v6877)
  t507 = extract<47:40>(v6877)
  t508 = extract<39:32>(v6877)
  t509 = extract<31:24>(v6877)
  t510 = extract<23:16>(v6877)
  t511 = extract<15:8>(v6877)
  t512 = extract<63:56>(v6890)
  t513 = extract<55:48>(v6890)
  t514 = extract<47:40>(v6890)
  t515 = extract<39:32>(v6890)
  t516 = extract<31:24>(v6890)
  t517 = extract<23:16>(v6890)
  t518 = extract<15:8>(v6890)
  t519 = extract<63:56>(v7221)
  t520 = extract<55:48>(v7221)
  t521 = extract<47:40>(v7221)
  t522 = extract<39:32>(v7221)
  t523 = extract<31:24>(v7221)
  t524 = extract<23:16>(v7221)
  t525 = extract<15:8>(v7221)
  t526 = extract<63:56>(v7236)
  t527 = extract<55:48>(v7236)
  t528 = extract<47:40>(v7236)
  t529 = extract<39:32>(v7236)
  t530 = extract<31:24>(v7236)
  t531 = extract<23:16>(v7236)
  t532 = extract<15:8>(v7236)
  t533 = extract<63:56>(v7382)
  t534 = extract<55:48>(v7382)
  t535 = extract<47:40>(v7382)
  t536 = extract<39:32>(v7382)
  t537 = extract<31:24>(v7382)
  t538 = extract<23:16>(v7382)
  t539 = extract<15:8>(v7382)
  t540 = extract<63:56>(v7592)
  t541 = extract<55:48>(v7592)
  t542 = extract<47:40>(v7592)
  t543 = extract<39:32>(v7592)
  t544 = extract<31:24>(v7592)
  t545 = extract<23:16>(v7592)
  t546 = extract<15:8>(v7592)
  t547 = extract<63:56>(v7658)
  t548 = extract<55:48>(v7658)
  t549 = extract<47:40>(v7658)
  t550 = extract<39:32>(v7658)
  t551 = extract<31:24>(v7658)
  t552 = extract<23:16>(v7658)
  t553 = extract<15:8>(v7658)
  t554 = extract<63:56>(v7464)
  t555 = extract<55:48>(v7464)
  t556 = extract<47:40>(v7464)
  t557 = extract<39:32>(v7464)
  t558 = extract<31:24>(v7464)
  t559 = extract<23:16>(v7464)
  t560 = extract<15:8>(v7464)
  t561 = extract<63:56>(v7861)
  t562 = extract<55:48>(v7861)
  t563 = extract<47:40>(v7861)
  t564 = extract<39:32>(v7861)
  t565 = extract<31:24>(v7861)
  t566 = extract<23:16>(v7861)
  t567 = extract<15:8>(v7861)
  t568 = extract<63:56>(v7904)
  t569 = extract<55:48>(v7904)
  t570 = extract<47:40>(v7904)
  t571 = extract<39:32>(v7904)
  t572 = extract<31:24>(v7904)
  t573 = extract<23:16>(v7904)
  t574 = extract<15:8>(v7904)
  t575 = extract<63:56>(v8165)
  t576 = extract<55:48>(v8165)
  t577 = extract<47:40>(v8165)
  t578 = extract<39:32>(v8165)
  t579 = extract<31:24>(v8165)
  t580 = extract<23:16>(v8165)
  t581 = extract<15:8>(v8165)
  t582 = extract<63:56>(v8173)
  t583 = extract<55:48>(v8173)
  t584 = extract<47:40>(v8173)
  t585 = extract<39:32>(v8173)
  t586 = extract<31:24>(v8173)
  t587 = extract<23:16>(v8173)
  t588 = extract<15:8>(v8173)
  t589 = extract<63:56>(v8205)
  t590 = extract<55:48>(v8205)
  t591 = extract<47:40>(v8205)
  t592 = extract<39:32>(v8205)
  t593 = extract<31:24>(v8205)
  t594 = extract<23:16>(v8205)
  t595 = extract<15:8>(v8205)
  t596 = extract<63:56>(v8203)
  t597 = extract<55:48>(v8203)
  t598 = extract<47:40>(v8203)
  t599 = extract<39:32>(v8203)
  t600 = extract<31:24>(v8203)
  t601 = extract<23:16>(v8203)
  t602 = extract<15:8>(v8203)
  t603 = extract<63:56>(v8159)
  t604 = extract<55:48>(v8159)
  t605 = extract<47:40>(v8159)
  t606 = extract<39:32>(v8159)
  t607 = extract<31:24>(v8159)
  t608 = extract<23:16>(v8159)
  t609 = extract<15:8>(v8159)
  t610 = extract<7:0>(v8385)
  t611 = (0x2 * extract<7:0>(v8385))
  t612 = (0x3 * extract<7:0>(v8385))
  t613 = (0x4 * extract<7:0>(v8385))
  t614 = (0x5 * extract<7:0>(v8385))
  t615 = (0x6 * extract<7:0>(v8385))
  t616 = (0x7 * extract<7:0>(v8385))
  t617 = (0x8 * extract<7:0>(v8385))
  t618 = (0x9 * extract<7:0>(v8385))
  t619 = (0xa * extract<7:0>(v8385))
  t620 = (0xb * extract<7:0>(v8385))
  t621 = (0xc * extract<7:0>(v8385))
  t622 = (0xd * extract<7:0>(v8385))
  t623 = (0xe * extract<7:0>(v8385))
  t624 = (0xf * extract<7:0>(v8385))
  t625 = (0x10 * extract<7:0>(v8385))
  t626 = (0x11 * extract<7:0>(v8385))
  t627 = (0x12 * extract<7:0>(v8385))
  t628 = (0x13 * extract<7:0>(v8385))
  t629 = (0x14 * extract<7:0>(v8385))
  t630 = (0x15 * extract<7:0>(v8385))
  t631 = (0x16 * extract<7:0>(v8385))
  t632 = (0x17 * extract<7:0>(v8385))
  t633 = (0x18 * extract<7:0>(v8385))
  t634 = (0x19 * extract<7:0>(v8385))
  t635 = (0x1a * extract<7:0>(v8385))
  t636 = (0x1b * extract<7:0>(v8385))
  t637 = (0x1c * extract<7:0>(v8385))
  t638 = (0x1d * extract<7:0>(v8385))
  t639 = (0x1e * extract<7:0>(v8385))
  t640 = (0x1f * extract<7:0>(v8385))
  t641 = (0x20 * extract<7:0>(v8385))
  t642 = (0x21 * extract<7:0>(v8385))
  t643 = (0x22 * extract<7:0>(v8385))
  t644 = (0x23 * extract<7:0>(v8385))
  t645 = (0x24 * extract<7:0>(v8385))
  t646 = (0x25 * extract<7:0>(v8385))
  t647 = (0x26 * extract<7:0>(v8385))
  t648 = (0x27 * extract<7:0>(v8385))
  t649 = (0x28 * extract<7:0>(v8385))
  t650 = (0x29 * extract<7:0>(v8385))
  t651 = (0x2a * extract<7:0>(v8385))
  t652 = (0x2b * extract<7:0>(v8385))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab61e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ae87a8: mov rbp, rsp
    rbp = v2770;

    // 0x140ae87b2: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140ae87ba: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140ae87d9: mov r11, r12
    r11 = v2673;

    // 0x140ae881a: mov rbx, rdi
    rbx = v2874;

    // 0x140ae883b: add r14, rax
    r14 = v2798;

    // 0x140ae8845: mov rcx, rax
    rcx = v2927;

    // 0x140ae8889: sub rcx, rdx
    rcx = v3000;

    // 0x140ae88a0: add r14, rdx
    r14 = v3030;

    // 0x140ae88a3: add r14, rdi
    r14 = v3038;

    // 0x140ae88eb: sub rdx, rdi
    rdx = v3114;

    // 0x140ae88fb: mov rdx, qword ptr [r11 + 0xc0]
    rdx = v2390;

    // 0x140ae890c: add rcx, rdi
    rcx = v3153;

    // 0x140ae891c: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x140ae892a: mov rdi, rsi
    rdi = v2989;

    // 0x140ae8935: add rdx, r9
    rdx = v3171;

    // 0x140ae894c: shr ecx, 0x1f
    rcx = t1;

    // 0x140ae894f: mov rdx, qword ptr [r11 + 0x150]
    rdx = v2403;

    // 0x140ae8956: mov r10, r11
    r10 = v2807;

    // 0x140ae8963: sub r9, rdx
    r9 = t2;

    // 0x140ae8971: add r11, r9
    r11 = t3;

    // 0x140ae8974: sub r11, rsi
    r11 = t4;

    // 0x140ae8977: imul r11, rcx
    r11 = t5;

    // 0x140ae897b: add r9, rax
    r9 = t6;

    // 0x140ae897e: mov rax, rbx
    rax = v2876;

    // 0x140ae8981: or rax, rdi
    rax = v3300;

    // 0x140ae8984: sub r9, rsi
    r9 = t7;

    // 0x140ae8987: sub r9, r11
    r9 = t8;

    // 0x140ae898a: imul r9, rax
    r9 = v3317;

    // 0x140ae898e: add rsi, rdx
    rsi = t9;

    // 0x140ae8991: mov rdi, qword ptr [r10 + 0x158]
    rdi = v2059;

    // 0x140ae8998: mov r13, r10
    r13 = v3247;

    // 0x140ae89a9: mov r14, rdi
    r14 = v3337;

    // 0x140ae89ac: xor r14, rbx
    r14 = t10;

    // 0x140ae89af: imul r14, rbx
    r14 = t11;

    // 0x140ae89b3: mov rdx, r14
    rdx = v3363;

    // 0x140ae89b6: shr rdx, 0x3c
    rdx = t12;

    // 0x140ae89c1: mov r10, r14
    r10 = v3363;

    // 0x140ae89c6: shr r10, cl
    r10 = t13;

    // 0x140ae89c9: mov ecx, edx
    rcx = t14;

    // 0x140ae89cb: shr r10, cl
    r10 = t15;

    // 0x140ae89ce: add rsi, r11
    rsi = t16;

    // 0x140ae89d1: add rsi, r9
    rsi = t17;

    // 0x140ae89db: xor r10, r14
    r10 = t18;

    // 0x140ae89de: imul r10, rbx
    r10 = t19;

    // 0x140ae89ec: mov rbx, rdi
    rbx = v3337;

    // 0x140ae89ef: xor rbx, r9
    rbx = t20;

    // 0x140ae89f2: imul rbx, r9
    rbx = t21;

    // 0x140ae89f6: mov rdx, rbx
    rdx = v3463;

    // 0x140ae89f9: shr rdx, 0x3c
    rdx = t22;

    // 0x140ae89fd: mov r11, rbx
    r11 = v3463;

    // 0x140ae8a02: shr r11, cl
    r11 = t23;

    // 0x140ae8a05: mov ecx, edx
    rcx = t24;

    // 0x140ae8a07: shr r11, cl
    r11 = t25;

    // 0x140ae8a0a: xor r11, rbx
    r11 = t26;

    // 0x140ae8a0d: imul r11, r9
    r11 = t27;

    // 0x140ae8a11: xor r10, r11
    r10 = t28;

    // 0x140ae8a1e: add r9, r10
    r9 = t29;

    // 0x140ae8a2b: mov rbx, rdi
    rbx = v3337;

    // 0x140ae8a2e: xor rbx, r10
    rbx = t30;

    // 0x140ae8a31: imul rbx, r10
    rbx = t31;

    // 0x140ae8a35: mov rdx, rbx
    rdx = v3536;

    // 0x140ae8a38: shr rdx, 0x3c
    rdx = t32;

    // 0x140ae8a3c: mov r14, rbx
    r14 = v3536;

    // 0x140ae8a41: shr r14, cl
    r14 = t33;

    // 0x140ae8a44: mov ecx, edx
    rcx = t34;

    // 0x140ae8a46: shr r14, cl
    r14 = t35;

    // 0x140ae8a49: xor r14, rbx
    r14 = t36;

    // 0x140ae8a4c: imul r14, r10
    r14 = t37;

    // 0x140ae8a50: xor r14, r11
    r14 = t38;

    // 0x140ae8a5d: xor r10, r14
    r10 = t39;

    // 0x140ae8a6a: mov r14, rdi
    r14 = v3337;

    // 0x140ae8a6d: xor r14, rbx
    r14 = t40;

    // 0x140ae8a70: imul r14, rbx
    r14 = t41;

    // 0x140ae8a74: mov rdx, r14
    rdx = v3608;

    // 0x140ae8a77: shr rdx, 0x3c
    rdx = t42;

    // 0x140ae8a7b: mov r15, r14
    r15 = v3608;

    // 0x140ae8a80: shr r15, cl
    r15 = t43;

    // 0x140ae8a83: mov ecx, edx
    rcx = t44;

    // 0x140ae8a85: shr r15, cl
    r15 = t45;

    // 0x140ae8a88: xor r15, r14
    r15 = t46;

    // 0x140ae8a8b: imul r15, rbx
    r15 = t47;

    // 0x140ae8a8f: xor r15, r11
    r15 = t48;

    // 0x140ae8a9c: xor rcx, r15
    rcx = t49;

    // 0x140ae8ab3: or rcx, r10
    rcx = t50;

    // 0x140ae8ab6: sete bl
    rbx = t51;

    // 0x140ae8ac3: xor rdi, r10
    rdi = t52;

    // 0x140ae8ac6: imul rdi, r10
    rdi = t53;

    // 0x140ae8aca: mov rdx, rdi
    rdx = v3718;

    // 0x140ae8acd: shr rdx, 0x3c
    rdx = t54;

    // 0x140ae8ad1: mov r14, rdi
    r14 = v3718;

    // 0x140ae8ad6: shr r14, cl
    r14 = t55;

    // 0x140ae8ad9: mov ecx, edx
    rcx = t56;

    // 0x140ae8adb: shr r14, cl
    r14 = t57;

    // 0x140ae8ade: xor r14, rdi
    r14 = t58;

    // 0x140ae8ae1: imul r14, r10
    r14 = t59;

    // 0x140ae8ae5: xor r14, r11
    r14 = t60;

    // 0x140ae8af7: sete sil
    rsi = t61;

    // 0x140ae8afb: mov r10, qword ptr [r13 + 0x88]
    r10 = v2058;

    // 0x140ae8b0c: mov r15, r10
    r15 = v3789;

    // 0x140ae8b0f: xor r15, r14
    r15 = t62;

    // 0x140ae8b12: imul r15, r14
    r15 = t63;

    // 0x140ae8b16: mov rdx, r15
    rdx = v3802;

    // 0x140ae8b19: shr rdx, 0x3c
    rdx = t64;

    // 0x140ae8b24: mov r11, r15
    r11 = v3802;

    // 0x140ae8b29: shr r11, cl
    r11 = t65;

    // 0x140ae8b2c: mov ecx, edx
    rcx = t66;

    // 0x140ae8b2e: shr r11, cl
    r11 = t67;

    // 0x140ae8b31: and esi, ebx
    rsi = t68;

    // 0x140ae8b41: mov r13, r10
    r13 = v3789;

    // 0x140ae8b44: xor r13, rbx
    r13 = t69;

    // 0x140ae8b47: imul r13, rbx
    r13 = t70;

    // 0x140ae8b4b: mov rdx, r13
    rdx = v3883;

    // 0x140ae8b4e: shr rdx, 0x3c
    rdx = t71;

    // 0x140ae8b52: mov rdi, r13
    rdi = v3883;

    // 0x140ae8b57: shr rdi, cl
    rdi = t72;

    // 0x140ae8b5a: mov ecx, edx
    rcx = t73;

    // 0x140ae8b5c: shr rdi, cl
    rdi = t74;

    // 0x140ae8b5f: xor r11, r15
    r11 = t75;

    // 0x140ae8b62: imul r11, r14
    r11 = t76;

    // 0x140ae8b66: xor rdi, r13
    rdi = t77;

    // 0x140ae8b69: imul rdi, rbx
    rdi = t78;

    // 0x140ae8b6d: xor rdi, r11
    rdi = t79;

    // 0x140ae8b7a: mov r14, r10
    r14 = v3789;

    // 0x140ae8b7d: xor r14, rbx
    r14 = t80;

    // 0x140ae8b80: imul r14, rbx
    r14 = t81;

    // 0x140ae8b84: mov rdx, r14
    rdx = v3957;

    // 0x140ae8b87: shr rdx, 0x3c
    rdx = t82;

    // 0x140ae8b8b: mov r15, r14
    r15 = v3957;

    // 0x140ae8b90: shr r15, cl
    r15 = t83;

    // 0x140ae8b93: mov ecx, edx
    rcx = t84;

    // 0x140ae8b95: shr r15, cl
    r15 = t85;

    // 0x140ae8ba2: xor rcx, rdi
    rcx = t86;

    // 0x140ae8ba5: xor r15, r14
    r15 = t87;

    // 0x140ae8ba8: imul r15, rbx
    r15 = t88;

    // 0x140ae8bac: xor r15, r11
    r15 = t89;

    // 0x140ae8bb9: xor rdx, r15
    rdx = t90;

    // 0x140ae8bbc: imul r9, rsi
    r9 = t91;

    // 0x140ae8bd4: sub rbx, r9
    rbx = t92;

    // 0x140ae8bd7: add rbx, 0x4251f
    rbx = t93;

    // 0x140ae8be2: or rdx, rcx
    rdx = t94;

    // 0x140ae8be5: sete dil
    rdi = t95;

    // 0x140ae8bf3: mov r15, r10
    r15 = v3789;

    // 0x140ae8bf6: xor r15, r14
    r15 = t96;

    // 0x140ae8bf9: imul r15, r14
    r15 = t97;

    // 0x140ae8bfd: mov rdx, r15
    rdx = v4093;

    // 0x140ae8c00: shr rdx, 0x3c
    rdx = t98;

    // 0x140ae8c04: mov r13, r15
    r13 = v4093;

    // 0x140ae8c09: shr r13, cl
    r13 = t99;

    // 0x140ae8c0c: mov ecx, edx
    rcx = t100;

    // 0x140ae8c0e: shr r13, cl
    r13 = t101;

    // 0x140ae8c11: xor r13, r15
    r13 = t102;

    // 0x140ae8c14: imul r13, r14
    r13 = t103;

    // 0x140ae8c1b: xor r13, r11
    r13 = t104;

    // 0x140ae8c30: sete dl
    rdx = t105;

    // 0x140ae8c39: mov rsi, rdx
    rsi = v4168;

    // 0x140ae8c4a: mov r14, r10
    r14 = v3789;

    // 0x140ae8c4d: xor r14, rdi
    r14 = t106;

    // 0x140ae8c50: imul r14, rdi
    r14 = t107;

    // 0x140ae8c54: mov rdx, r14
    rdx = v4199;

    // 0x140ae8c57: shr rdx, 0x3c
    rdx = t108;

    // 0x140ae8c5b: mov r15, r14
    r15 = v4199;

    // 0x140ae8c60: shr r15, cl
    r15 = t109;

    // 0x140ae8c63: mov ecx, edx
    rcx = t110;

    // 0x140ae8c65: shr r15, cl
    r15 = t111;

    // 0x140ae8c68: xor r15, r14
    r15 = t112;

    // 0x140ae8c6b: imul r15, rdi
    r15 = t113;

    // 0x140ae8c6f: xor r15, r11
    r15 = t114;

    // 0x140ae8c72: add rbx, r9
    rbx = v4027;

    // 0x140ae8c75: sub r15, rbx
    r15 = t115;

    // 0x140ae8c82: add rax, r15
    rax = t116;

    // 0x140ae8c89: add rax, rbx
    rax = v4251;

    // 0x140ae8c8c: mov rdi, rax
    rdi = v4281;

    // 0x140ae8c8f: mov rax, qword ptr [rbp - 0x18]
    rax = v3247;

    // 0x140ae8ca1: mov rbx, rax
    rbx = v4293;

    // 0x140ae8ca4: mov r14, rax
    r14 = v4293;

    // 0x140ae8cae: mov rdx, rbx
    rdx = v4308;

    // 0x140ae8cb5: mov rsi, r8
    rsi = v2794;

    // 0x140ae8cc2: mov r11, rbx
    r11 = v4308;

    // 0x140ae8ce0: mov rbx, r14
    rbx = v4299;

    // 0x140ae8ce3: mov r8, r14
    r8 = v4299;

    // 0x140ae8ced: mov rdx, rbx
    rdx = v4395;

    // 0x140ae8cf4: mov r14, rbx
    r14 = v4395;

    // 0x140ae8d22: mov r14, r8
    r14 = v4386;

    // 0x140ae8d2c: mov rdx, r14
    rdx = v4466;

    // 0x140ae8d33: mov r15, r14
    r15 = v4466;

    // 0x140ae8d59: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2906;

    // 0x140ae8d6a: sub r9, rdi
    r9 = t117;

    // 0x140ae8d8c: mov r15, r8
    r15 = v4386;

    // 0x140ae8d8f: mov r13, r8
    r13 = v4386;

    // 0x140ae8da0: mov rdx, r15
    rdx = v4608;

    // 0x140ae8da7: mov r12, r15
    r12 = v4608;

    // 0x140ae8dd3: mov rsi, rdx
    rsi = v4683;

    // 0x140ae8de0: mov r14, r13
    r14 = v4588;

    // 0x140ae8dea: mov rdx, r14
    rdx = v4698;

    // 0x140ae8df1: mov r15, r14
    r15 = v4698;

    // 0x140ae8e11: sub r15, rdi
    r15 = t118;

    // 0x140ae8e14: sub r15, r9
    r15 = v4769;

    // 0x140ae8e25: add r8, r15
    r8 = t119;

    // 0x140ae8e28: mov rax, qword ptr [rbp - 0x18]
    rax = v3247;

    // 0x140ae8e2c: mov rdi, qword ptr [rax + 0xf0]
    rdi = v2406;

    // 0x140ae8e3d: mov r14, rdi
    r14 = v4808;

    // 0x140ae8e40: xor r14, r11
    r14 = v4810;

    // 0x140ae8e47: mov rdx, r14
    rdx = v4821;

    // 0x140ae8e4e: mov r13, qword ptr [rbp - 0x70]
    r13 = v2794;

    // 0x140ae8e59: mov rbx, r14
    rbx = v4821;

    // 0x140ae8e77: mov r15, rdi
    r15 = v4808;

    // 0x140ae8e7a: xor r15, r14
    r15 = v4884;

    // 0x140ae8e81: mov rdx, r15
    rdx = v4895;

    // 0x140ae8e88: mov r11, r15
    r11 = v4895;

    // 0x140ae8eb6: mov r15, rdi
    r15 = v4808;

    // 0x140ae8eb9: xor r15, rbx
    r15 = v4955;

    // 0x140ae8ec0: mov rdx, r15
    rdx = v4966;

    // 0x140ae8ec7: mov r12, r15
    r12 = v4966;

    // 0x140ae8ef2: mov rsi, qword ptr [rbp - 8]
    rsi = v2989;

    // 0x140ae8efd: mov r9, qword ptr [rbp - 0x20]
    r9 = v4289;

    // 0x140ae8f01: add rbx, r9
    rbx = v5043;

    // 0x140ae8f0e: sub r15, rbx
    r15 = t120;

    // 0x140ae8f34: mov r12, rdi
    r12 = v4808;

    // 0x140ae8f37: xor r12, rsi
    r12 = v5096;

    // 0x140ae8f3e: mov rdx, r12
    rdx = v5118;

    // 0x140ae8f45: mov r13, r12
    r13 = v5118;

    // 0x140ae8f77: mov r12, rdx
    r12 = v5185;

    // 0x140ae8f88: xor rdi, rsi
    rdi = v5205;

    // 0x140ae8f8f: mov rdx, rdi
    rdx = v5214;

    // 0x140ae8f96: mov r13, rdi
    r13 = v5214;

    // 0x140ae8fb4: mov rax, r13
    rax = v5258;

    // 0x140ae8fb7: sub rax, r9
    rax = t121;

    // 0x140ae8fba: sub rax, qword ptr [rbp - 0x28]
    rax = v5278;

    // 0x140ae8fbe: sub rax, r8
    rax = v5286;

    // 0x140ae8fc1: sub rax, r15
    rax = v5294;

    // 0x140ae8fce: add rcx, rax
    rcx = t122;

    // 0x140ae8fd1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3247;

    // 0x140ae8fd5: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x140ae8fdc: add rbx, rax
    rbx = t123;

    // 0x140ae8fdf: add rbx, r15
    rbx = v5335;

    // 0x140ae8fec: add rax, rbx
    rax = t124;

    // 0x140ae8ff3: add rax, rcx
    rax = v5353;

    // 0x140ae8ffa: mov ecx, r10d
    rcx = t125;

    // 0x140ae8ffd: and ecx, 0x234e8065
    rcx = t126;

    // 0x140ae9003: add ecx, ecx
    rcx = t127;

    // 0x140ae900f: lea rax, [r10 + r9]
    rax = t128;

    // 0x140ae9013: mov rdx, rax
    rdx = v5406;

    // 0x140ae9016: sub rax, rcx
    rax = t129;

    // 0x140ae9023: and rdx, r8
    rdx = t130;

    // 0x140ae9026: mov rdi, r10
    rdi = v3789;

    // 0x140ae9029: shr rdi, 0x22
    rdi = t131;

    // 0x140ae902d: mov rcx, r10
    rcx = v3789;

    // 0x140ae9030: shr rcx, 0x21
    rcx = t132;

    // 0x140ae9034: and ecx, 0x30c11c35
    rcx = t133;

    // 0x140ae903d: adc edi, 0
    rdi = t134;

    // 0x140ae9040: and rax, r8
    rax = t135;

    // 0x140ae9046: sbb edi, ecx
    rdi = t136;

    // 0x140ae9048: add edi, 0x18608e1a
    rdi = t137;

    // 0x140ae904e: shl rdi, 0x22
    rdi = t138;

    // 0x140ae9052: or rdi, rax
    rdi = t139;

    // 0x140ae9055: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x140ae9059: sub rax, rdi
    rax = t140;

    // 0x140ae9060: mov r8, qword ptr [rbp - 0x40]
    r8 = v3854;

    // 0x140ae9064: imul r8, rax
    r8 = t141;

    // 0x140ae9068: add rdi, r8
    rdi = t142;

    // 0x140ae906b: mov eax, r10d
    rax = t143;

    // 0x140ae906e: and eax, 0x14bec0
    rax = t144;

    // 0x140ae9073: add eax, eax
    rax = t145;

    // 0x140ae907a: lea r14d, [r10 + rbx]
    r14 = t146;

    // 0x140ae9083: and r14d, edx
    r14 = t147;

    // 0x140ae9086: neg eax
    rax = t148;

    // 0x140ae9088: lea esi, [r10 + rax]
    rsi = t149;

    // 0x140ae908c: add esi, 0x34bec0
    rsi = t150;

    // 0x140ae9092: and esi, edx
    rsi = t151;

    // 0x140ae9094: mov r9, r10
    r9 = v3789;

    // 0x140ae9097: shr r9, 0x16
    r9 = t152;

    // 0x140ae909b: mov r11, r10
    r11 = v3789;

    // 0x140ae909e: shr r11, 0x15
    r11 = t153;

    // 0x140ae90a2: and r11d, 0x1fb3a9
    r11 = t154;

    // 0x140ae90af: setb r15b
    r15 = t155;

    // 0x140ae90b8: seta bl
    rbx = t156;

    // 0x140ae90bb: add r9d, r15d
    r9 = t157;

    // 0x140ae90c4: lea r14d, [r9 + r12]
    r14 = t158;

    // 0x140ae90c8: mov ecx, r14d
    rcx = t158;

    // 0x140ae90cb: and ecx, edx
    rcx = t159;

    // 0x140ae90cd: sub r14d, r11d
    r14 = t160;

    // 0x140ae90d0: sub r14d, ebx
    r14 = t161;

    // 0x140ae90d3: and edx, r14d
    rdx = t162;

    // 0x140ae90d6: shl r14, 0x16
    r14 = t163;

    // 0x140ae90da: or rsi, r14
    rsi = t164;

    // 0x140ae90dd: mov r13, r10
    r13 = v3789;

    // 0x140ae90e0: shr r13, 0x2c
    r13 = t165;

    // 0x140ae90e4: mov r14, r10
    r14 = v3789;

    // 0x140ae90e7: shr r14, 0x2b
    r14 = t166;

    // 0x140ae90eb: and r14d, 0xa30c6
    r14 = t167;

    // 0x140ae90f7: setb al
    rax = t168;

    // 0x140ae9104: sete r12b
    r12 = t169;

    // 0x140ae9108: and r12d, r15d
    r12 = t170;

    // 0x140ae910b: or r12d, eax
    r12 = t171;

    // 0x140ae9112: seta al
    rax = t172;

    // 0x140ae9115: add r11d, ebx
    r11 = t173;

    // 0x140ae9118: neg r11d
    r11 = t174;

    // 0x140ae9124: sete cl
    rcx = t175;

    // 0x140ae9127: and ecx, ebx
    rcx = t176;

    // 0x140ae9129: or ecx, eax
    rcx = t177;

    // 0x140ae912b: or ecx, r14d
    rcx = t178;

    // 0x140ae912e: add r12d, r13d
    r12 = t179;

    // 0x140ae9131: sub r12d, ecx
    r12 = t180;

    // 0x140ae913e: and rdx, rsi
    rdx = t181;

    // 0x140ae9141: add r12d, 0xd1863
    r12 = t182;

    // 0x140ae9148: shl r12, 0x2c
    r12 = t183;

    // 0x140ae914c: or rdx, r12
    rdx = t184;

    // 0x140ae914f: mov rcx, qword ptr [rbp - 8]
    rcx = v5519;

    // 0x140ae9153: sub rcx, r8
    rcx = t185;

    // 0x140ae9156: sub rdx, rdi
    rdx = t186;

    // 0x140ae915e: mov rax, qword ptr [rbp - 0x10]
    rax = v4733;

    // 0x140ae9162: or rax, qword ptr [rbp - 0x30]
    rax = v4558;

    // 0x140ae9166: or rax, qword ptr [rbp - 0x38]
    rax = v4168;

    // 0x140ae9171: sub rcx, rdx
    rcx = v5942;

    // 0x140ae917c: lea rsi, [rdi + rdx]
    rsi = v5544;

    // 0x140ae9180: add rsi, rcx
    rsi = v6012;

    // 0x140ae9188: mov eax, r10d
    rax = t187;

    // 0x140ae918b: and eax, ebx
    rax = t188;

    // 0x140ae918d: mov r8d, r10d
    r8 = t189;

    // 0x140ae9190: and r8d, 0x1f42014
    r8 = t190;

    // 0x140ae9197: add r8d, r8d
    r8 = t191;

    // 0x140ae919a: lea r14d, [r10 + 0x3f42014]
    r14 = t192;

    // 0x140ae91a1: and r14d, ebx
    r14 = t193;

    // 0x140ae91a4: neg r8d
    r8 = t194;

    // 0x140ae91a7: lea r11d, [r10 + r8]
    r11 = t195;

    // 0x140ae91ab: add r11d, 0x3f42014
    r11 = t196;

    // 0x140ae91b2: and r11d, ebx
    r11 = t197;

    // 0x140ae91b5: mov r15, r10
    r15 = v3789;

    // 0x140ae91b8: shr r15, 0x1a
    r15 = t198;

    // 0x140ae91bc: mov r12d, r15d
    r12 = t199;

    // 0x140ae91bf: and r12d, ebx
    r12 = t200;

    // 0x140ae91c2: mov r9, r10
    r9 = v3789;

    // 0x140ae91c5: shr r9, 0x19
    r9 = t201;

    // 0x140ae91c9: and r9d, 0x3fd4e4b
    r9 = t202;

    // 0x140ae91d5: seta bl
    rbx = t203;

    // 0x140ae91db: adc r15d, 0x3fea725
    r15 = t204;

    // 0x140ae91e2: mov eax, r15d
    rax = t204;

    // 0x140ae91e5: sub eax, r9d
    rax = t205;

    // 0x140ae91e8: sub eax, ebx
    rax = t206;

    // 0x140ae91ea: mov r8d, eax
    r8 = t206;

    // 0x140ae91ed: shl rax, 0x1a
    rax = t207;

    // 0x140ae91f1: or r11, rax
    r11 = t208;

    // 0x140ae91f9: and r8d, eax
    r8 = t209;

    // 0x140ae91fc: mov r13, r10
    r13 = v3789;

    // 0x140ae91ff: shr r13, 0x34
    r13 = t210;

    // 0x140ae9203: shr r10, 0x33
    r10 = t211;

    // 0x140ae9207: and r10d, 0x641
    r10 = t212;

    // 0x140ae920e: and r15d, eax
    r15 = t213;

    // 0x140ae9216: seta al
    rax = t214;

    // 0x140ae9219: add r9d, ebx
    r9 = t215;

    // 0x140ae921c: neg r9d
    r9 = t216;

    // 0x140ae9229: sete r8b
    r8 = t217;

    // 0x140ae922d: and r8d, ebx
    r8 = t218;

    // 0x140ae9230: or r8d, eax
    r8 = t219;

    // 0x140ae9233: add r8d, r10d
    r8 = t220;

    // 0x140ae9239: adc r13w, 0
    r13 = t221;

    // 0x140ae923e: sub r13d, r8d
    r13 = t222;

    // 0x140ae9241: add r13d, 0xb20
    r13 = t223;

    // 0x140ae9248: shl r13, 0x34
    r13 = t224;

    // 0x140ae9256: and r11, rax
    r11 = t225;

    // 0x140ae9259: or r11, r13
    r11 = t226;

    // 0x140ae925c: sub r11, rdi
    r11 = t227;

    // 0x140ae925f: sub r11, rdx
    r11 = v6377;

    // 0x140ae9262: sub r11, rcx
    r11 = v6385;

    // 0x140ae9265: mov rax, qword ptr [rbp - 8]
    rax = v5989;

    // 0x140ae9269: sub rax, rcx
    rax = v6401;

    // 0x140ae926c: mov r9, qword ptr [rbp - 0x68]
    r9 = v5063;

    // 0x140ae9274: add rsi, r11
    rsi = v6014;

    // 0x140ae9277: sub rax, r11
    rax = v6403;

    // 0x140ae927a: mov r11, qword ptr [rbp - 0x58]
    r11 = v5185;

    // 0x140ae9282: mov r10, rax
    r10 = v6435;

    // 0x140ae9285: mov r8, qword ptr [rbp - 0x60]
    r8 = v4808;

    // 0x140ae9289: mov rdi, r8
    rdi = v6441;

    // 0x140ae929a: mov rax, rdi
    rax = v6445;

    // 0x140ae92a0: mov rcx, rax
    rcx = v6456;

    // 0x140ae92a3: add r10, rsi
    r10 = v6417;

    // 0x140ae92b9: mov rdx, r8
    rdx = v6441;

    // 0x140ae92c6: mov r15, r8
    r15 = v6441;

    // 0x140ae92d8: add rax, rcx
    rax = v6461;

    // 0x140ae92e7: lea rsi, [rax + rcx]
    rsi = v6555;

    // 0x140ae9305: add rdi, rdi
    rdi = v6571;

    // 0x140ae9308: mov rsi, rcx
    rsi = v6561;

    // 0x140ae930b: sub rcx, rdi
    rcx = v6561;

    // 0x140ae9311: mov r8, rax
    r8 = v6539;

    // 0x140ae931b: mov rdx, rax
    rdx = v6539;

    // 0x140ae935d: mov r10, qword ptr [rbp - 0x40]
    r10 = v3854;

    // 0x140ae9361: or r10, qword ptr [rbp - 0x48]
    r10 = v6728;

    // 0x140ae9365: mov rax, r10
    rax = v6730;

    // 0x140ae9368: or rax, qword ptr [rbp - 0x30]
    rax = v6737;

    // 0x140ae936c: or rax, qword ptr [rbp - 0x10]
    rax = v6739;

    // 0x140ae9377: or rax, qword ptr [rbp - 0x38]
    rax = v6746;

    // 0x140ae937b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3247;

    // 0x140ae937f: mov r14, qword ptr [rbx + 0x30]
    r14 = v2050;

    // 0x140ae9383: sub r14, r8
    r14 = t228;

    // 0x140ae9386: imul r14, rax
    r14 = t229;

    // 0x140ae938a: mov rcx, r15
    rcx = v6522;

    // 0x140ae939b: mov rax, rcx
    rax = v6789;

    // 0x140ae93a1: mov rsi, rax
    rsi = v6800;

    // 0x140ae93c4: mov r13, rax
    r13 = v6828;

    // 0x140ae93c9: or r11, r9
    r11 = v6411;

    // 0x140ae93d0: add r13, rsi
    r13 = v6805;

    // 0x140ae93d5: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x140ae93e0: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x140ae93ee: mov r11, qword ptr [rbx + 0x170]
    r11 = v2049;

    // 0x140ae93ff: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3046;

    // 0x140ae9406: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3209;

    // 0x140ae943b: mov rcx, r13
    rcx = v6861;

    // 0x140ae9442: mov rax, r13
    rax = v6861;

    // 0x140ae9469: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3422;

    // 0x140ae949f: mov rsi, r13
    rsi = v6861;

    // 0x140ae94d3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5365;

    // 0x140ae94d7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3247;

    // 0x140ae94de: mov rdi, qword ptr [rbp - 8]
    rdi = v6463;

    // 0x140ae9522: sub r12, r14
    r12 = t230;

    // 0x140ae9525: mov r15, qword ptr [rbp - 0x78]
    r15 = v6843;

    // 0x140ae952d: add r12, r14
    r12 = v6783;

    // 0x140ae9530: add r12, r8
    r12 = t231;

    // 0x140ae9537: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x140ae9545: or rdx, qword ptr [rbp - 0xc8]
    rdx = v2874;

    // 0x140ae9559: mov r14, qword ptr [rbp - 0x10]
    r14 = v4733;

    // 0x140ae955d: or rdx, r14
    rdx = v7416;

    // 0x140ae9560: or rdx, r15
    rdx = v7434;

    // 0x140ae9563: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3179;

    // 0x140ae956a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4386;

    // 0x140ae9571: sub r9, rdi
    r9 = t232;

    // 0x140ae9574: imul r9, rdx
    r9 = v7452;

    // 0x140ae9578: add r9, rdi
    r9 = t233;

    // 0x140ae9598: imul rsi, rdx
    rsi = v7482;

    // 0x140ae95d4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2792;

    // 0x140ae95e4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6877;

    // 0x140ae95e8: sub rdi, rsi
    rdi = t234;

    // 0x140ae95ef: add rdi, rsi
    rdi = v7578;

    // 0x140ae9603: imul rsi, rdx
    rsi = v7611;

    // 0x140ae9620: mov rdx, rax
    rdx = v7563;

    // 0x140ae9623: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6890;

    // 0x140ae962a: sub rdx, rsi
    rdx = t235;

    // 0x140ae9631: add rdx, rsi
    rdx = v7644;

    // 0x140ae9652: sub r11, rdx
    r11 = t236;

    // 0x140ae965f: lea rsi, [r11 + r8]
    rsi = t237;

    // 0x140ae9663: imul rsi, qword ptr [rbp - 0x40]
    rsi = t238;

    // 0x140ae9668: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3245;

    // 0x140ae966f: sub r9, rdx
    r9 = t239;

    // 0x140ae9672: lea rdi, [r9 + r8]
    rdi = t240;

    // 0x140ae9676: sub r8, rsi
    r8 = t241;

    // 0x140ae9679: add r9, r8
    r9 = t242;

    // 0x140ae9681: add r11, r8
    r11 = t243;

    // 0x140ae9684: sub r11, r9
    r11 = v7753;

    // 0x140ae969b: add rax, r8
    rax = t244;

    // 0x140ae969e: sub rax, r9
    rax = v7803;

    // 0x140ae96a1: sub rax, r11
    rax = v7811;

    // 0x140ae96a8: mov r8, qword ptr [rbp - 0x38]
    r8 = v4168;

    // 0x140ae96ac: or r15, r8
    r15 = v7831;

    // 0x140ae96af: or r15, qword ptr [rbp - 0x90]
    r15 = v6746;

    // 0x140ae96b6: imul r15, rdi
    r15 = t245;

    // 0x140ae96c7: add r15, rcx
    r15 = t246;

    // 0x140ae96d1: add rsi, rcx
    rsi = t247;

    // 0x140ae96d4: add rsi, r9
    rsi = v7880;

    // 0x140ae96d7: add rsi, r11
    rsi = v7888;

    // 0x140ae96da: add rsi, rax
    rsi = v7896;

    // 0x140ae9703: mov r9, qword ptr [rbp - 0x58]
    r9 = v5185;

    // 0x140ae970b: add rcx, rax
    rcx = v7935;

    // 0x140ae9715: or r10, r8
    r10 = v6730;

    // 0x140ae9722: imul rax, r10
    rax = t248;

    // 0x140ae9730: imul r10, rcx
    r10 = t249;

    // 0x140ae973e: add rcx, r10
    rcx = t250;

    // 0x140ae9746: sub r10, rcx
    r10 = v7983;

    // 0x140ae9753: add rdx, r10
    rdx = t251;

    // 0x140ae975a: sub r10, rdx
    r10 = v8001;

    // 0x140ae9767: add rsi, r10
    rsi = t252;

    // 0x140ae976f: sub r10, rsi
    r10 = v8023;

    // 0x140ae977c: add rdi, r10
    rdi = t253;

    // 0x140ae9783: add rax, qword ptr [rbp - 0xe8]
    rax = t254;

    // 0x140ae978a: add rax, rcx
    rax = v8067;

    // 0x140ae978d: add rax, rdx
    rax = v8075;

    // 0x140ae9790: add rax, rsi
    rax = v8083;

    // 0x140ae9793: add rax, rdi
    rax = v8091;

    // 0x140ae97a0: add rcx, rax
    rcx = t255;

    // 0x140ae97a3: add rcx, qword ptr [rbp - 0x20]
    rcx = t256;

    // 0x140ae97a7: mov r12, rbx
    r12 = v7223;

    // 0x140ae97b1: pop rbp
    rbp = v2057;

    // 0x1403b3e07: mov rsp, r12
    rsp = v8125;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7236;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7382;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7504;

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
    r9 = v7592;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7627;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7658;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7464;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7861;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7904;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8209;

    // 0x14001603c: mov rax, rcx
    rax = v8153;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8153;

    // 0x140016056: imul r10, r9
    r10 = t257;

    // 0x14001605a: mov rbx, r10
    rbx = v8297;

    // 0x14001605d: shr rbx, 0x20
    rbx = t258;

    // 0x140016061: mov rcx, r10
    rcx = v8297;

    // 0x140016064: shr rcx, 0x3c
    rcx = t259;

    // 0x140016068: shr rbx, cl
    rbx = t260;

    // 0x14001606b: xor rbx, r10
    rbx = t261;

    // 0x14001606e: imul rbx, r9
    rbx = t262;

    // 0x140016072: xor rbx, rax
    rbx = t263;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t264;

    // 0x140016099: xor rdi, rax
    rdi = t265;

    // 0x14001609c: xor rdi, rcx
    rdi = t266;

    // 0x14001609f: imul rbx, rdx
    rbx = t267;

    // 0x1400160aa: sub rax, rbx
    rax = t268;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8372;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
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
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x14044d1e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab61f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab6205: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ae87a7: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ae87df: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb3757aa19859cf38;

    // 0x140ae8813: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x81a1f9961d4fa857;

    // 0x140ae881d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2874;

    // 0x140ae8830: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x81a1f9961d4fa858;

    // 0x140ae8837: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x140ae884b: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x140ae8872: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x58c808e6a14a2fee;

    // 0x140ae88a6: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x9b;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0xc2;
    *(uint8_t*)0x7fff001fed74 = 0x9;
    *(uint8_t*)0x7fff001fed73 = 0x9c;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0xfb;
    *(uint64_t*)0x7fff001fed70 = v3046;

    // 0x140ae8902: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3140;

    // 0x140ae8923: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t353;
    *(uint8_t*)0x7fff001fed66 = t354;
    *(uint8_t*)0x7fff001fed65 = t355;
    *(uint8_t*)0x7fff001fed64 = t356;
    *(uint8_t*)0x7fff001fed63 = t357;
    *(uint8_t*)0x7fff001fed62 = t358;
    *(uint8_t*)0x7fff001fed61 = t359;
    *(uint64_t*)0x7fff001fed60 = v3179;

    // 0x140ae892d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2989;

    // 0x140ae8938: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0x60;
    *(uint64_t*)0x7fff001fed78 = v3209;

    // 0x140ae894c: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t360;

    // 0x140ae8966: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t361;
    *(uint8_t*)0x7fff001fed5e = t362;
    *(uint8_t*)0x7fff001fed5d = t363;
    *(uint8_t*)0x7fff001fed5c = t364;
    *(uint8_t*)0x7fff001fed5b = t365;
    *(uint8_t*)0x7fff001fed5a = t366;
    *(uint8_t*)0x7fff001fed59 = t367;
    *(uint64_t*)0x7fff001fed58 = v3245;

    // 0x140ae899b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v3247;

    // 0x140ae89c9: mov ecx, edx
    *(bytes<0>*)<sym> = t368;

    // 0x140ae89d4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t369;
    *(uint8_t*)0x7fff001fed86 = t370;
    *(uint8_t*)0x7fff001fed85 = t371;
    *(uint8_t*)0x7fff001fed84 = t372;
    *(uint8_t*)0x7fff001fed83 = t373;
    *(uint8_t*)0x7fff001fed82 = t374;
    *(uint8_t*)0x7fff001fed81 = t375;
    *(uint64_t*)0x7fff001fed80 = v3422;

    // 0x140ae8a05: mov ecx, edx
    *(bytes<0>*)<sym> = t376;

    // 0x140ae8a44: mov ecx, edx
    *(bytes<0>*)<sym> = t377;

    // 0x140ae8a83: mov ecx, edx
    *(bytes<0>*)<sym> = t378;

    // 0x140ae8aae: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x63;
    *(uint8_t*)0x7fff001fede6 = 0x36;
    *(uint8_t*)0x7fff001fede5 = 0x2b;
    *(uint8_t*)0x7fff001fede4 = 0x77;
    *(uint32_t*)0x7fff001fede4 = 0x63362b77;

    // 0x140ae8ad9: mov ecx, edx
    *(bytes<0>*)<sym> = t379;

    // 0x140ae8af4: cmp r14, rax
    *(bytes<0>*)<sym> = t380;

    // 0x140ae8b2c: mov ecx, edx
    *(bytes<0>*)<sym> = t381;

    // 0x140ae8b31: and esi, ebx
    *(bytes<0>*)<sym> = t382;

    // 0x140ae8b33: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t383;
    *(uint8_t*)0x7fff001fedf6 = t384;
    *(uint8_t*)0x7fff001fedf5 = t385;
    *(uint8_t*)0x7fff001fedf4 = t386;
    *(uint8_t*)0x7fff001fedf3 = t387;
    *(uint8_t*)0x7fff001fedf2 = t388;
    *(uint8_t*)0x7fff001fedf1 = t389;
    *(uint64_t*)0x7fff001fedf0 = v3854;

    // 0x140ae8b5a: mov ecx, edx
    *(bytes<0>*)<sym> = t390;

    // 0x140ae8b93: mov ecx, edx
    *(bytes<0>*)<sym> = t391;

    // 0x140ae8bc6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4033;

    // 0x140ae8c0c: mov ecx, edx
    *(bytes<0>*)<sym> = t392;

    // 0x140ae8c28: cmp r13, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x140ae8c3c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4168;

    // 0x140ae8c63: mov ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x140ae8cb8: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x27;
    *(uint8_t*)0x7fff001fedc6 = 0x57;
    *(uint8_t*)0x7fff001fedc5 = 0x75;
    *(uint8_t*)0x7fff001fedc4 = 0xe0;
    *(uint8_t*)0x7fff001fedc3 = 0x63;
    *(uint8_t*)0x7fff001fedc2 = 0x36;
    *(uint8_t*)0x7fff001fedc1 = 0xa;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x140ae8d6d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t395;
    *(uint8_t*)0x7fff001fee16 = t396;
    *(uint8_t*)0x7fff001fee15 = t397;
    *(uint8_t*)0x7fff001fee14 = t398;
    *(uint8_t*)0x7fff001fee13 = t399;
    *(uint8_t*)0x7fff001fee12 = t400;
    *(uint8_t*)0x7fff001fee11 = t401;
    *(uint64_t*)0x7fff001fee10 = v4289;

    // 0x140ae8d74: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4558;

    // 0x140ae8d92: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4386;

    // 0x140ae8dcd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1c52f8a9b822fea0;

    // 0x140ae8e03: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4733;

    // 0x140ae8e17: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4571;

    // 0x140ae8f14: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5063;

    // 0x140ae8f30: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4808;

    // 0x140ae8f66: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9e6ce059847f9b94;

    // 0x140ae8f7a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5185;

    // 0x140ae8fad: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xb7;
    *(uint8_t*)0x7fff001fed96 = 0x6d;
    *(uint8_t*)0x7fff001fed95 = 0xcf;
    *(uint8_t*)0x7fff001fed94 = 0x83;
    *(uint8_t*)0x7fff001fed93 = 0xa8;
    *(uint8_t*)0x7fff001fed92 = 0x35;
    *(uint8_t*)0x7fff001fed91 = 0x9b;
    *(uint64_t*)0x7fff001fed90 = v5258;

    // 0x140ae8fd8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x92;
    *(uint8_t*)0x7fff001fee0e = 0x43;
    *(uint8_t*)0x7fff001fee0d = 0xdf;
    *(uint8_t*)0x7fff001fee0c = 0xb3;
    *(uint8_t*)0x7fff001fee0b = 0x25;
    *(uint8_t*)0x7fff001fee0a = 0xc9;
    *(uint8_t*)0x7fff001fee09 = 0x7e;
    *(uint64_t*)0x7fff001fee08 = v5322;

    // 0x140ae8ff6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t402;
    *(uint8_t*)0x7fff001fee16 = t403;
    *(uint8_t*)0x7fff001fee15 = t404;
    *(uint8_t*)0x7fff001fee14 = t405;
    *(uint8_t*)0x7fff001fee13 = t406;
    *(uint8_t*)0x7fff001fee12 = t407;
    *(uint8_t*)0x7fff001fee11 = t408;
    *(uint64_t*)0x7fff001fee10 = v5365;

    // 0x140ae8ffa: mov ecx, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x140ae8ffd: and ecx, 0x234e8065
    *(bytes<0>*)<sym> = t410;

    // 0x140ae9003: add ecx, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x140ae9034: and ecx, 0x30c11c35
    *(bytes<0>*)<sym> = t412;

    // 0x140ae903a: cmp rdx, r9
    *(bytes<0>*)<sym> = t413;

    // 0x140ae903d: adc edi, 0
    *(bytes<0>*)<sym> = t414;

    // 0x140ae9043: cmp rdx, rax
    *(bytes<0>*)<sym> = t415;

    // 0x140ae9046: sbb edi, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x140ae9048: add edi, 0x18608e1a
    *(bytes<0>*)<sym> = t417;

    // 0x140ae905c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t418;
    *(uint8_t*)0x7fff001fee2e = t419;
    *(uint8_t*)0x7fff001fee2d = t420;
    *(uint8_t*)0x7fff001fee2c = t421;
    *(uint8_t*)0x7fff001fee2b = t422;
    *(uint8_t*)0x7fff001fee2a = t423;
    *(uint8_t*)0x7fff001fee29 = t424;
    *(uint64_t*)0x7fff001fee28 = v5519;

    // 0x140ae906b: mov eax, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x140ae906e: and eax, 0x14bec0
    *(bytes<0>*)<sym> = t425;

    // 0x140ae9073: add eax, eax
    *(bytes<0>*)<sym> = t426;

    // 0x140ae907a: lea r14d, [r10 + rbx]
    *(bytes<0>*)<sym> = t427;

    // 0x140ae9083: and r14d, edx
    *(bytes<0>*)<sym> = t428;

    // 0x140ae9086: neg eax
    *(bytes<0>*)<sym> = t429;

    // 0x140ae9088: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t430;

    // 0x140ae908c: add esi, 0x34bec0
    *(bytes<0>*)<sym> = t431;

    // 0x140ae9092: and esi, edx
    *(bytes<0>*)<sym> = t432;

    // 0x140ae90a2: and r11d, 0x1fb3a9
    *(bytes<0>*)<sym> = t433;

    // 0x140ae90ac: cmp r14d, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x140ae90b5: cmp esi, r14d
    *(bytes<0>*)<sym> = t435;

    // 0x140ae90bb: add r9d, r15d
    *(bytes<0>*)<sym> = t436;

    // 0x140ae90c4: lea r14d, [r9 + r12]
    *(bytes<0>*)<sym> = t437;

    // 0x140ae90cb: and ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x140ae90cd: sub r14d, r11d
    *(bytes<0>*)<sym> = t439;

    // 0x140ae90d0: sub r14d, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x140ae90d3: and edx, r14d
    *(bytes<0>*)<sym> = t441;

    // 0x140ae90eb: and r14d, 0xa30c6
    *(bytes<0>*)<sym> = t442;

    // 0x140ae90f4: cmp ecx, r12d
    *(bytes<0>*)<sym> = t443;

    // 0x140ae90fd: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t444;

    // 0x140ae9108: and r12d, r15d
    *(bytes<0>*)<sym> = t445;

    // 0x140ae910b: or r12d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x140ae9110: cmp edx, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x140ae9115: add r11d, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x140ae9118: neg r11d
    *(bytes<0>*)<sym> = t449;

    // 0x140ae911d: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t450;

    // 0x140ae9127: and ecx, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x140ae9129: or ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x140ae912b: or ecx, r14d
    *(bytes<0>*)<sym> = t453;

    // 0x140ae912e: add r12d, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x140ae9131: sub r12d, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x140ae9141: add r12d, 0xd1863
    *(bytes<0>*)<sym> = t456;

    // 0x140ae916a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5971;

    // 0x140ae9174: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t457;
    *(uint8_t*)0x7fff001fee2e = t458;
    *(uint8_t*)0x7fff001fee2d = t459;
    *(uint8_t*)0x7fff001fee2c = t460;
    *(uint8_t*)0x7fff001fee2b = t461;
    *(uint8_t*)0x7fff001fee2a = t462;
    *(uint8_t*)0x7fff001fee29 = t463;
    *(uint64_t*)0x7fff001fee28 = v5989;

    // 0x140ae9188: mov eax, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x140ae918b: and eax, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x140ae918d: mov r8d, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x140ae9190: and r8d, 0x1f42014
    *(bytes<0>*)<sym> = t465;

    // 0x140ae9197: add r8d, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x140ae919a: lea r14d, [r10 + 0x3f42014]
    *(bytes<0>*)<sym> = t467;

    // 0x140ae91a1: and r14d, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x140ae91a4: neg r8d
    *(bytes<0>*)<sym> = t469;

    // 0x140ae91a7: lea r11d, [r10 + r8]
    *(bytes<0>*)<sym> = t470;

    // 0x140ae91ab: add r11d, 0x3f42014
    *(bytes<0>*)<sym> = t471;

    // 0x140ae91b2: and r11d, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x140ae91bc: mov r12d, r15d
    *(bytes<0>*)<sym> = t473;

    // 0x140ae91bf: and r12d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x140ae91c9: and r9d, 0x3fd4e4b
    *(bytes<0>*)<sym> = t475;

    // 0x140ae91d2: cmp r11d, r14d
    *(bytes<0>*)<sym> = t476;

    // 0x140ae91d8: cmp r14d, eax
    *(bytes<0>*)<sym> = t477;

    // 0x140ae91db: adc r15d, 0x3fea725
    *(bytes<0>*)<sym> = t478;

    // 0x140ae91e5: sub eax, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x140ae91e8: sub eax, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x140ae91f9: and r8d, eax
    *(bytes<0>*)<sym> = t481;

    // 0x140ae9207: and r10d, 0x641
    *(bytes<0>*)<sym> = t482;

    // 0x140ae920e: and r15d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x140ae9213: cmp r8d, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x140ae9219: add r9d, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x140ae921c: neg r9d
    *(bytes<0>*)<sym> = t486;

    // 0x140ae9222: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t487;

    // 0x140ae922d: and r8d, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x140ae9230: or r8d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x140ae9233: add r8d, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x140ae9236: cmp r15d, r12d
    *(bytes<0>*)<sym> = t491;

    // 0x140ae923e: sub r13d, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x140ae9241: add r13d, 0xb20
    *(bytes<0>*)<sym> = t493;

    // 0x140ae92a6: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t494;
    *(uint8_t*)0x7fff001fee2e = t495;
    *(uint8_t*)0x7fff001fee2d = t496;
    *(uint8_t*)0x7fff001fee2c = t497;
    *(uint8_t*)0x7fff001fee2b = t498;
    *(uint8_t*)0x7fff001fee2a = t499;
    *(uint8_t*)0x7fff001fee29 = t500;
    *(uint64_t*)0x7fff001fee28 = v6463;

    // 0x140ae933c: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9345: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6630;

    // 0x140ae9370: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t501;
    *(uint8_t*)0x7fff001feda6 = t502;
    *(uint8_t*)0x7fff001feda5 = t503;
    *(uint8_t*)0x7fff001feda4 = t504;
    *(uint8_t*)0x7fff001feda3 = t387;
    *(uint8_t*)0x7fff001feda2 = t388;
    *(uint8_t*)0x7fff001feda1 = t389;
    *(uint64_t*)0x7fff001feda0 = v6746;

    // 0x140ae93cc: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6843;

    // 0x140ae93dc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t505;
    *(uint8_t*)0x7fff001fedb6 = t506;
    *(uint8_t*)0x7fff001fedb5 = t507;
    *(uint8_t*)0x7fff001fedb4 = t508;
    *(uint8_t*)0x7fff001fedb3 = t509;
    *(uint8_t*)0x7fff001fedb2 = t510;
    *(uint8_t*)0x7fff001fedb1 = t511;
    *(uint64_t*)0x7fff001fedb0 = v6877;

    // 0x140ae93e7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t512;
    *(uint8_t*)0x7fff001fedae = t513;
    *(uint8_t*)0x7fff001fedad = t514;
    *(uint8_t*)0x7fff001fedac = t515;
    *(uint8_t*)0x7fff001fedab = t516;
    *(uint8_t*)0x7fff001fedaa = t517;
    *(uint8_t*)0x7fff001feda9 = t518;
    *(uint64_t*)0x7fff001feda8 = v6890;

    // 0x140ae940d: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6909;

    // 0x140ae9450: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9458: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9474: mov word ptr [rsi + rdi], r15w
    *(uint8_t*)0x7fff001fed41 = 0x2b;
    *(uint8_t*)0x7fff001fed40 = 0x77;
    *(uint16_t*)0x7fff001fed40 = 0x2b77;

    // 0x140ae94b5: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94c7: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94d0: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94db: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t519;
    *(uint8_t*)0x7fff001fee46 = t520;
    *(uint8_t*)0x7fff001fee45 = t521;
    *(uint8_t*)0x7fff001fee44 = t522;
    *(uint8_t*)0x7fff001fee43 = t523;
    *(uint8_t*)0x7fff001fee42 = t524;
    *(uint8_t*)0x7fff001fee41 = t525;
    *(uint64_t*)0x7fff001fee40 = v7221;

    // 0x140ae94e2: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t526;
    *(uint8_t*)0x7fff001fee4e = t527;
    *(uint8_t*)0x7fff001fee4d = t528;
    *(uint8_t*)0x7fff001fee4c = t529;
    *(uint8_t*)0x7fff001fee4b = t530;
    *(uint8_t*)0x7fff001fee4a = t531;
    *(uint8_t*)0x7fff001fee49 = t532;
    *(uint64_t*)0x7fff001fee48 = v7236;

    // 0x140ae94f0: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9533: mov qword ptr [rbx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v7382;

    // 0x140ae959f: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7504;

    // 0x140ae95f2: mov qword ptr [rbx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t540;
    *(uint8_t*)0x7fff001fef2e = t541;
    *(uint8_t*)0x7fff001fef2d = t542;
    *(uint8_t*)0x7fff001fef2c = t543;
    *(uint8_t*)0x7fff001fef2b = t544;
    *(uint8_t*)0x7fff001fef2a = t545;
    *(uint8_t*)0x7fff001fef29 = t546;
    *(uint64_t*)0x7fff001fef28 = v7592;

    // 0x140ae9619: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7627;

    // 0x140ae9634: mov qword ptr [rbx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t547;
    *(uint8_t*)0x7fff001fef3e = t548;
    *(uint8_t*)0x7fff001fef3d = t549;
    *(uint8_t*)0x7fff001fef3c = t550;
    *(uint8_t*)0x7fff001fef3b = t551;
    *(uint8_t*)0x7fff001fef3a = t552;
    *(uint8_t*)0x7fff001fef39 = t553;
    *(uint64_t*)0x7fff001fef38 = v7658;

    // 0x140ae963b: mov qword ptr [rbx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t554;
    *(uint8_t*)0x7fff001fef66 = t555;
    *(uint8_t*)0x7fff001fef65 = t556;
    *(uint8_t*)0x7fff001fef64 = t557;
    *(uint8_t*)0x7fff001fef63 = t558;
    *(uint8_t*)0x7fff001fef62 = t559;
    *(uint8_t*)0x7fff001fef61 = t560;
    *(uint64_t*)0x7fff001fef60 = v7464;

    // 0x140ae96ca: mov qword ptr [rbx + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t561;
    *(uint8_t*)0x7fff001fef96 = t562;
    *(uint8_t*)0x7fff001fef95 = t563;
    *(uint8_t*)0x7fff001fef94 = t564;
    *(uint8_t*)0x7fff001fef93 = t565;
    *(uint8_t*)0x7fff001fef92 = t566;
    *(uint8_t*)0x7fff001fef91 = t567;
    *(uint64_t*)0x7fff001fef90 = v7861;

    // 0x140ae96dd: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v7904;

    // 0x140ae970e: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7949;

    // 0x1403b3e0a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403b3e0f;

    // 0x1403b3e17: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3e1b;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v8165;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v8173;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t589;
    *(uint8_t*)0x7fff001fefe6 = t590;
    *(uint8_t*)0x7fff001fefe5 = t591;
    *(uint8_t*)0x7fff001fefe4 = t592;
    *(uint8_t*)0x7fff001fefe3 = t593;
    *(uint8_t*)0x7fff001fefe2 = t594;
    *(uint8_t*)0x7fff001fefe1 = t595;
    *(uint64_t*)0x7fff001fefe0 = v8205;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t596;
    *(uint8_t*)0x7fff001fefde = t597;
    *(uint8_t*)0x7fff001fefdd = t598;
    *(uint8_t*)0x7fff001fefdc = t599;
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint8_t*)0x7fff001fefd9 = t602;
    *(uint64_t*)0x7fff001fefd8 = v8203;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0c7 = t603;
    *(uint8_t*)0x7fff001ff0c6 = t604;
    *(uint8_t*)0x7fff001ff0c5 = t605;
    *(uint8_t*)0x7fff001ff0c4 = t606;
    *(uint8_t*)0x7fff001ff0c3 = t607;
    *(uint8_t*)0x7fff001ff0c2 = t608;
    *(uint8_t*)0x7fff001ff0c1 = t609;
    *(uint64_t*)0x7fff001ff0c0 = v8159;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x897ae6a150156180: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t610;
    *(uint8_t*)0x897ae6a150156180 = t610;

    // 0x897ae6a150156182: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t611;
    *(uint8_t*)0x897ae6a150156180 = t611;

    // 0x897ae6a150156184: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t612;
    *(uint8_t*)0x897ae6a150156180 = t612;

    // 0x897ae6a150156186: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t613;
    *(uint8_t*)0x897ae6a150156180 = t613;

    // 0x897ae6a150156188: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t614;
    *(uint8_t*)0x897ae6a150156180 = t614;

    // 0x897ae6a15015618a: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t615;
    *(uint8_t*)0x897ae6a150156180 = t615;

    // 0x897ae6a15015618c: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t616;
    *(uint8_t*)0x897ae6a150156180 = t616;

    // 0x897ae6a15015618e: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t617;
    *(uint8_t*)0x897ae6a150156180 = t617;

    // 0x897ae6a150156190: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t618;
    *(uint8_t*)0x897ae6a150156180 = t618;

    // 0x897ae6a150156192: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t619;
    *(uint8_t*)0x897ae6a150156180 = t619;

    // 0x897ae6a150156194: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t620;
    *(uint8_t*)0x897ae6a150156180 = t620;

    // 0x897ae6a150156196: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t621;
    *(uint8_t*)0x897ae6a150156180 = t621;

    // 0x897ae6a150156198: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t622;
    *(uint8_t*)0x897ae6a150156180 = t622;

    // 0x897ae6a15015619a: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t623;
    *(uint8_t*)0x897ae6a150156180 = t623;

    // 0x897ae6a15015619c: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t624;
    *(uint8_t*)0x897ae6a150156180 = t624;

    // 0x897ae6a15015619e: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t625;
    *(uint8_t*)0x897ae6a150156180 = t625;

    // 0x897ae6a1501561a0: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t626;
    *(uint8_t*)0x897ae6a150156180 = t626;

    // 0x897ae6a1501561a2: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t627;
    *(uint8_t*)0x897ae6a150156180 = t627;

    // 0x897ae6a1501561a4: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t628;
    *(uint8_t*)0x897ae6a150156180 = t628;

    // 0x897ae6a1501561a6: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t629;
    *(uint8_t*)0x897ae6a150156180 = t629;

    // 0x897ae6a1501561a8: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t630;
    *(uint8_t*)0x897ae6a150156180 = t630;

    // 0x897ae6a1501561aa: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t631;
    *(uint8_t*)0x897ae6a150156180 = t631;

    // 0x897ae6a1501561ac: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t632;
    *(uint8_t*)0x897ae6a150156180 = t632;

    // 0x897ae6a1501561ae: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t633;
    *(uint8_t*)0x897ae6a150156180 = t633;

    // 0x897ae6a1501561b0: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t634;
    *(uint8_t*)0x897ae6a150156180 = t634;

    // 0x897ae6a1501561b2: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t635;
    *(uint8_t*)0x897ae6a150156180 = t635;

    // 0x897ae6a1501561b4: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t636;
    *(uint8_t*)0x897ae6a150156180 = t636;

    // 0x897ae6a1501561b6: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t637;
    *(uint8_t*)0x897ae6a150156180 = t637;

    // 0x897ae6a1501561b8: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t638;
    *(uint8_t*)0x897ae6a150156180 = t638;

    // 0x897ae6a1501561ba: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t639;
    *(uint8_t*)0x897ae6a150156180 = t639;

    // 0x897ae6a1501561bc: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t640;
    *(uint8_t*)0x897ae6a150156180 = t640;

    // 0x897ae6a1501561be: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t641;
    *(uint8_t*)0x897ae6a150156180 = t641;

    // 0x897ae6a1501561c0: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t642;
    *(uint8_t*)0x897ae6a150156180 = t642;

    // 0x897ae6a1501561c2: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t643;
    *(uint8_t*)0x897ae6a150156180 = t643;

    // 0x897ae6a1501561c4: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t644;
    *(uint8_t*)0x897ae6a150156180 = t644;

    // 0x897ae6a1501561c6: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t645;
    *(uint8_t*)0x897ae6a150156180 = t645;

    // 0x897ae6a1501561c8: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t646;
    *(uint8_t*)0x897ae6a150156180 = t646;

    // 0x897ae6a1501561ca: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t647;
    *(uint8_t*)0x897ae6a150156180 = t647;

    // 0x897ae6a1501561cc: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t648;
    *(uint8_t*)0x897ae6a150156180 = t648;

    // 0x897ae6a1501561ce: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t649;
    *(uint8_t*)0x897ae6a150156180 = t649;

    // 0x897ae6a1501561d0: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t650;
    *(uint8_t*)0x897ae6a150156180 = t650;

    // 0x897ae6a1501561d2: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t651;
    *(uint8_t*)0x897ae6a150156180 = t651;

    // 0x897ae6a1501561d4: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t652;
    *(uint8_t*)0x897ae6a150156180 = t652;
```
