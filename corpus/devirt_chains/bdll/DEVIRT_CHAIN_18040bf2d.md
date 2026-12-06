# Devirtualized pseudocode — chain bdll_18040bf2d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040bf2d` |
| seed | `0x218f9248596e9cbb` |
| insns_emulated | `3569` |
| expected_insns | `977` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x21bccab663f9e885` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 953 |
| raw mem_writes | 6279 |
| stmts after lifting | 2350 |
| constant-only writes before fold | 1180 |
| constant-only writes after fold  | 1180 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 543 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0xf5b895a062cb6108
   rcx = 0xb6961d0d664194c1
   rdx = 0x20000
   r12 = 0x98d786df9bf6e4cc
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x21bccab663f9e887
```

## CSE common sub-expressions

```
    t1 = (v3276 & v3199)
    t2 = (v2900 >> 0x22)
    t3 = (0x20 + v3274)
    t4 = (v3292 & v3199)
    t5 = zext<?>(v3309)
    t6 = zext<?>(v3312)
    t7 = (v3313 << 0x22)
    t8 = (v3321 | v3294)
    t9 = (v3335 - v3328)
   t10 = (0x30 + v3274)
   t11 = (v3360 & v3199)
   t12 = zext<?>(v3388)
   t13 = zext<?>(v3391)
   t14 = (v3392 << 0x22)
   t15 = (v3400 | v3373)
   t16 = (v3425 - v3407)
   t17 = (0x40 + v3274)
   t18 = (v3458 & v3199)
   t19 = zext<?>(v3475)
   t20 = zext<?>(v3478)
   t21 = (v3479 << 0x22)
   t22 = (v3487 | v3460)
   t23 = (v3531 - v3494)
   t24 = (0x48 + v3274)
   t25 = (v3569 & v3199)
   t26 = zext<?>(v3586)
   t27 = zext<?>(v3589)
   t28 = (v3590 << 0x22)
   t29 = (v3598 | v3571)
   t30 = (v3631 - v3605)
   t31 = (0x50 + v3274)
   t32 = (v3735 & v3748)
   t33 = zext<?>(v3765)
   t34 = zext<?>(v3768)
   t35 = (v3769 << 0x22)
   t36 = (v3750 - v3731)
   t37 = (v3795 + v3788)
   t38 = (v3803 - v3688)
   t39 = (v3811 - v3649)
   t40 = (v3819 + v3708)
   t41 = (v3710 - v3837)
   t42 = (v3841 - v3731)
   t43 = (v3867 + v3837)
   t44 = (v3899 - v3906)
   t45 = (v3916 + v3908)
   t46 = (v3926 + v3906)
   t47 = (0x18 + v3274)
   t48 = (v3938 & v3940)
   t49 = zext<?>(v3957)
   t50 = (v3958 << 0x22)
   t51 = (v3979 | v3942)
   t52 = (v3995 - v3986)
   t53 = (v4032 & v4028)
   t54 = (0x38 + v4030)
   t55 = (v4041 & v4028)
   t56 = (v4050 >> 0x21)
   t57 = zext<?>(v4067)
   t58 = (v4068 << 0x21)
   t59 = (v4043 - v3993)
   t60 = (v4083 + v4076)
   t61 = (v4145 - v4153)
   t62 = (v4165 + v4157)
   t63 = (v4175 + v4153)
   t64 = (v4207 ^ v4203)
   t65 = (v4209 * v4203)
   t66 = (v4220 >> 0x3c)
   t67 = (v4229 >> 0x20)
   t68 = (v4231 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
   t69 = (v4238 ^ v4216)
   t70 = (v4264 * v4203)
   t71 = (v4277 ^ v4275)
   t72 = (v4279 * v4275)
   t73 = (v4290 >> 0x3c)
   t74 = (v4299 >> 0x20)
   t75 = (v4301 >> (zext<64>(extract<7:0>(v4292)) & 0x3f))
   t76 = (v4308 ^ v4286)
   t77 = (v4315 * v4275)
   t78 = (v4271 ^ v4322)
   t79 = (v4333 + v4326)
   t80 = (v4345 ^ v4343)
   t81 = (v4347 * v4343)
   t82 = (v4358 >> 0x3c)
   t83 = (v4367 >> 0x20)
   t84 = (v4369 >> (zext<64>(extract<7:0>(v4360)) & 0x3f))
   t85 = (v4376 ^ v4354)
   t86 = (v4383 * v4343)
   t87 = (v4390 ^ v4322)
   t88 = (v4403 ^ v4401)
   t89 = (v4405 * v4401)
   t90 = (v4416 >> 0x3c)
   t91 = (v4425 >> 0x20)
   t92 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t93 = (v4441 ^ v4394)
   t94 = (v4434 ^ v4412)
   t95 = (v4450 * v4401)
   t96 = (v4457 ^ v4322)
   t97 = (v4468 ^ v4461)
   t98 = (v4181 + v2795)
   t99 = (v4477 + 0xfffffffffffffeb0)
  t100 = -(v4181)
  t101 = (v4470 | v4443)
  t102 = concat(0x0, ((v4511 == 1) ? 0x1 : 0x0))
  t103 = (v4205 ^ v4515)
  t104 = (v4517 * v4515)
  t105 = (v4528 >> 0x3c)
  t106 = (v4537 >> 0x20)
  t107 = (v4539 >> (zext<64>(extract<7:0>(v4530)) & 0x3f))
  t108 = (v4546 ^ v4524)
  t109 = (v4560 * v4515)
  t110 = (v4567 ^ v4322)
  t111 = concat(0x0, ((v4593 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4641)
  t113 = (v4335 * v4649)
  t114 = (v4728 - v4724)
  t115 = concat(extract<63:8>(v4571), 0x0)
  t116 = (v4738 + v4724)
  t117 = (v5048 - v5040)
  t118 = (v5058 + v5050)
  t119 = (v5110 ^ v5106)
  t120 = (v5112 * v5106)
  t121 = (v5123 >> 0x3c)
  t122 = (v5132 >> 0x20)
  t123 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
  t124 = (v5141 ^ v5119)
  t125 = (v5160 * v5106)
  t126 = (v5173 ^ v5171)
  t127 = (v5175 * v5171)
  t128 = (v5186 >> 0x3c)
  t129 = (v5195 >> 0x20)
  t130 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
  t131 = (v5204 ^ v5182)
  t132 = (v5211 * v5171)
  t133 = (v5235 - v5152)
  t134 = (v5218 ^ v5167)
  t135 = concat(0x0, ((v5277 == 1) ? 0x1 : 0x0))
  t136 = (v5287 ^ v5285)
  t137 = (v5289 * v5285)
  t138 = (v5300 >> 0x3c)
  t139 = (v5309 >> 0x20)
  t140 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
  t141 = (v5318 ^ v5296)
  t142 = (v5325 * v5285)
  t143 = (v5332 ^ v5167)
  t144 = zext<?>(v5366)
  t145 = concat(extract<63:8>(v5336), ((v5351 == 1) ? 0x1 : 0x0))
  t146 = (v5377 ^ v5375)
  t147 = (v5379 * v5375)
  t148 = (v5390 >> 0x3c)
  t149 = (v5399 >> 0x20)
  t150 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
  t151 = (v5408 ^ v5386)
  t152 = (v5430 * v5375)
  t153 = (v5437 ^ v5167)
  t154 = concat(0x312125404b7000, ((v5456 == 1) ? 0x1 : 0x0))
  t155 = (v5466 ^ v5464)
  t156 = (v5468 * v5464)
  t157 = (v5479 >> 0x3c)
  t158 = (v5488 >> 0x20)
  t159 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
  t160 = (v5497 ^ v5475)
  t161 = (v5504 * v5464)
  t162 = (v5511 ^ v5167)
  t163 = (v5533 - v5152)
  t164 = (v5535 - v5258)
  t165 = (v5551 + v5543)
  t166 = zext<?>(v5579)
  t167 = concat(extract<63:8>(v5580), (((v5351 == 1) ? 0x1 : 0x0) & ((v5277 == 1) ? 0x1 : 0x0)))
  t168 = concat(extract<63:8>(v5580), ((((v5351 == 1) ? 0x1 : 0x0) & ((v5277 == 1) ? 0x1 : 0x0)) & ((v5456 == 1) ? 0x1 : 0x0)))
  t169 = zext<?>(v5597)
  t170 = zext<?>(v5600)
  t171 = (v5553 * v5601)
  t172 = (v5152 + v5258)
  t173 = (v5636 + v5619)
  t174 = (v5646 - v5638)
  t175 = (v5681 - v5673)
  t176 = (v5152 + v2805)
  t177 = (v5691 + v5258)
  t178 = (v5699 + v5619)
  t179 = (v5755 - v5757)
  t180 = (v5769 * v5759)
  t181 = (v5757 + v5771)
  t182 = (v5787 - v5775)
  t183 = (v5802 + v5794)
  t184 = (v5860 - v5853)
  t185 = (v5874 | v5767)
  t186 = (v5907 >> 0x8)
  t187 = (v5916 * v5862)
  t188 = (v5909 - v5870)
  t189 = (v5935 - v5920)
  t190 = (v5918 - v5920)
  t191 = (v5920 + v5870)
  t192 = (v5959 + v5967)
  t193 = (v5951 - v5967)
  t194 = (v5979 * v6005)
  t195 = (v6023 + v5971)
  t196 = (v5775 + v5881)
  t197 = (0x36f7d + (v6199 + v5747))
  t198 = (v6103 - v6110)
  t199 = (v6271 + v6264)
  t200 = (v6287 * v3023)
  t201 = (v5881 + v5771)
  t202 = (v5759 - v6314)
  t203 = (v6289 - v6110)
  t204 = (v6346 - v6110)
  t205 = (v6332 + v6110)
  t206 = (v6336 - v6332)
  t207 = (v6353 - v6332)
  t208 = (v6322 - v6332)
  t209 = (v6363 * v6387)
  t210 = (v6361 + v6389)
  t211 = (v6371 - v6389)
  t212 = (v6379 - v6389)
  t213 = (v6468 - v6466)
  t214 = (v6478 * v6470)
  t215 = (v6486 - v6466)
  t216 = (v6493 - v6480)
  t217 = (v6509 + v6501)
  t218 = (v6519 + v6480)
  t219 = (v6533 - v6525)
  t220 = (v6543 * v6387)
  t221 = (v6525 + v6545)
  t222 = (v6535 - v6545)
  t223 = (v6565 + v6549)
  t224 = -(v6549)
  t225 = (v6630 - v6632)
  t226 = (v6642 * v6634)
  t227 = -(v6632)
  t228 = (v6632 + v6644)
  t229 = (v6652 - v6644)
  t230 = (v6634 - v6644)
  t231 = (v6660 + v6684)
  t232 = (v6676 - v6684)
  t233 = (v6696 * v6005)
  t234 = (v6704 + v6688)
  t235 = (v6748 | v6755)
  t236 = (v5885 | v6757)
  t237 = (v6764 * v6729)
  t238 = (v6771 + v6727)
  t239 = (v6819 | v6755)
  t240 = (v6837 * v6835)
  t241 = (v6843 + v6839)
  t242 = (v6845 * v3129)
  t243 = (v6880 * v4642)
  t244 = (v6878 - v6882)
  t245 = (v6942 - v6868)
  t246 = (v6954 + v6944)
  t247 = (v6960 + v6944)
  t248 = (v6934 + v6870)
  t249 = (v6972 - v6990)
  t250 = (v6980 - v6990)
  t251 = (v7014 * v6757)
  t252 = (v6882 + v5834)
  t253 = (v7026 + v6990)
  t254 = (v7042 + v7022)
  t255 = concat(0x0, ((v5456 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, (((v5456 == 1) ? 0x1 : 0x0) & ((v5277 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, ((((v5456 == 1) ? 0x1 : 0x0) & ((v5277 == 1) ? 0x1 : 0x0)) & ((v5351 == 1) ? 0x1 : 0x0)))
  t258 = zext<?>(v7161)
  t259 = zext<?>(v7164)
  t260 = zext<?>(v7179)
  t261 = (v7474 + v7450)
  t262 = (v7492 + v7484)
  t263 = (v7494 * v6833)
  t264 = (v7514 - v7506)
  t265 = (v7524 + v7506)
  t266 = (v7652 * v6833)
  t267 = (v7642 - v7660)
  t268 = (v7672 + v7664)
  t269 = (v7686 + v7694)
  t270 = (v7716 + v7660)
  t271 = (v7748 + v7740)
  t272 = (v7750 + v6201)
  t273 = (v7958 * v7956)
  t274 = (v7964 >> 0x20)
  t275 = (v7973 >> 0x3c)
  t276 = (v7966 >> (zext<64>(extract<7:0>(v7975)) & 0x3f))
  t277 = (v7982 ^ v7960)
  t278 = (v7991 * v7956)
  t279 = (v7998 ^ v7954)
  t280 = (v7952 << 0x8)
  t281 = (v8009 | v5367)
  t282 = (v8037 * v8002)
  t283 = (v8043 ^ v8039)
  t284 = (v7989 << (zext<64>(extract<7:0>(v8045)) & 0x3f))
  t285 = (v8075 * v8002)
  t286 = (v8081 ^ v7954)
  t287 = (v8083 ^ v8077)
  t288 = (v8097 * v8002)
  t289 = (v8103 - v8099)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2056)
  t305 = extract<55:48>(v2056)
  t306 = extract<47:40>(v2056)
  t307 = extract<39:32>(v2056)
  t308 = extract<31:24>(v2056)
  t309 = extract<23:16>(v2056)
  t310 = extract<15:8>(v2056)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v2055)
  t326 = extract<55:48>(v2055)
  t327 = extract<47:40>(v2055)
  t328 = extract<39:32>(v2055)
  t329 = extract<31:24>(v2055)
  t330 = extract<23:16>(v2055)
  t331 = extract<15:8>(v2055)
  t332 = extract<63:56>(v2054)
  t333 = extract<55:48>(v2054)
  t334 = extract<47:40>(v2054)
  t335 = extract<39:32>(v2054)
  t336 = extract<31:24>(v2054)
  t337 = extract<23:16>(v2054)
  t338 = extract<15:8>(v2054)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2247)
  t347 = extract<55:48>(v2247)
  t348 = extract<47:40>(v2247)
  t349 = extract<39:32>(v2247)
  t350 = extract<31:24>(v2247)
  t351 = extract<23:16>(v2247)
  t352 = extract<15:8>(v2247)
  t353 = extract<63:56>(v2058)
  t354 = extract<55:48>(v2058)
  t355 = extract<47:40>(v2058)
  t356 = extract<39:32>(v2058)
  t357 = extract<31:24>(v2058)
  t358 = extract<23:16>(v2058)
  t359 = extract<15:8>(v2058)
  t360 = extract<63:56>(v2053)
  t361 = extract<55:48>(v2053)
  t362 = extract<47:40>(v2053)
  t363 = extract<39:32>(v2053)
  t364 = extract<31:24>(v2053)
  t365 = extract<23:16>(v2053)
  t366 = extract<15:8>(v2053)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v3010)
  t375 = extract<55:48>(v3010)
  t376 = extract<47:40>(v3010)
  t377 = extract<39:32>(v3010)
  t378 = extract<31:24>(v3010)
  t379 = extract<23:16>(v3010)
  t380 = extract<15:8>(v3010)
  t381 = extract<63:56>(v3023)
  t382 = extract<55:48>(v3023)
  t383 = extract<47:40>(v3023)
  t384 = extract<39:32>(v3023)
  t385 = extract<31:24>(v3023)
  t386 = extract<23:16>(v3023)
  t387 = extract<15:8>(v3023)
  t388 = extract<63:56>(v3036)
  t389 = extract<55:48>(v3036)
  t390 = extract<47:40>(v3036)
  t391 = extract<39:32>(v3036)
  t392 = extract<31:24>(v3036)
  t393 = extract<23:16>(v3036)
  t394 = extract<15:8>(v3036)
  t395 = extract<63:56>(v3062)
  t396 = extract<55:48>(v3062)
  t397 = extract<47:40>(v3062)
  t398 = extract<39:32>(v3062)
  t399 = extract<31:24>(v3062)
  t400 = extract<23:16>(v3062)
  t401 = extract<15:8>(v3062)
  t402 = extract<63:56>(v3075)
  t403 = extract<55:48>(v3075)
  t404 = extract<47:40>(v3075)
  t405 = extract<39:32>(v3075)
  t406 = extract<31:24>(v3075)
  t407 = extract<23:16>(v3075)
  t408 = extract<15:8>(v3075)
  t409 = extract<63:56>(v3090)
  t410 = extract<55:48>(v3090)
  t411 = extract<47:40>(v3090)
  t412 = extract<39:32>(v3090)
  t413 = extract<31:24>(v3090)
  t414 = extract<23:16>(v3090)
  t415 = extract<15:8>(v3090)
  t416 = extract<63:56>(v3103)
  t417 = extract<55:48>(v3103)
  t418 = extract<47:40>(v3103)
  t419 = extract<39:32>(v3103)
  t420 = extract<31:24>(v3103)
  t421 = extract<23:16>(v3103)
  t422 = extract<15:8>(v3103)
  t423 = extract<63:56>(v3129)
  t424 = extract<55:48>(v3129)
  t425 = extract<47:40>(v3129)
  t426 = extract<39:32>(v3129)
  t427 = extract<31:24>(v3129)
  t428 = extract<23:16>(v3129)
  t429 = extract<15:8>(v3129)
  t430 = (v3294 - 0x20)
  t431 = extract<31:0>(v3285)
  t432 = (v3309 + zext<?>(v3303))
  t433 = extract<63:56>(v3360)
  t434 = extract<55:48>(v3360)
  t435 = extract<47:40>(v3360)
  t436 = extract<39:32>(v3360)
  t437 = extract<31:24>(v3360)
  t438 = extract<23:16>(v3360)
  t439 = extract<15:8>(v3360)
  t440 = (v3373 - v3278)
  t441 = (v3388 + zext<?>(v3382))
  t442 = extract<63:56>(v3407)
  t443 = extract<55:48>(v3407)
  t444 = extract<47:40>(v3407)
  t445 = extract<39:32>(v3407)
  t446 = extract<31:24>(v3407)
  t447 = extract<23:16>(v3407)
  t448 = extract<15:8>(v3407)
  t449 = (v3460 - v3278)
  t450 = (v3475 + zext<?>(v3469))
  t451 = (v3571 - 0x48)
  t452 = (v3586 + zext<?>(v3580))
  t453 = extract<63:56>(v3274)
  t454 = extract<55:48>(v3274)
  t455 = extract<47:40>(v3274)
  t456 = extract<39:32>(v3274)
  t457 = extract<31:24>(v3274)
  t458 = extract<23:16>(v3274)
  t459 = extract<15:8>(v3274)
  t460 = (v3750 - v3278)
  t461 = (v3765 + zext<?>(v3759))
  t462 = (v3942 - 0x18)
  t463 = (extract<31:0>(v3285) + zext<?>(v3951))
  t464 = extract<63:56>(v3930)
  t465 = extract<55:48>(v3930)
  t466 = extract<47:40>(v3930)
  t467 = extract<39:32>(v3930)
  t468 = extract<31:24>(v3930)
  t469 = extract<23:16>(v3930)
  t470 = extract<15:8>(v3930)
  t471 = (v4043 - v4034)
  t472 = (extract<31:0>(v4052) + zext<?>(v4061))
  t473 = (v4571 - v4578)
  t474 = (extract<31:0>(v4597) & extract<31:0>(v4513))
  t475 = extract<63:56>(v4642)
  t476 = extract<55:48>(v4642)
  t477 = extract<47:40>(v4642)
  t478 = extract<39:32>(v4642)
  t479 = extract<31:24>(v4641)
  t480 = extract<23:16>(v4641)
  t481 = extract<15:8>(v4641)
  t482 = (v5262 - v5269)
  t483 = ((v5277 == 1) ? 0x1 : 0x0)
  t484 = (v5336 - v5343)
  t485 = zext<?>(v3370)
  t486 = ((v5351 == 1) ? 0x1 : 0x0)
  t487 = extract<63:56>(v5367)
  t488 = extract<55:48>(v5367)
  t489 = extract<47:40>(v5367)
  t490 = extract<39:32>(v5367)
  t491 = extract<31:24>(v5366)
  t492 = extract<23:16>(v5366)
  t493 = extract<15:8>(v5366)
  t494 = (v5441 - v5448)
  t495 = ((v5456 == 1) ? 0x1 : 0x0)
  t496 = extract<63:56>(v5515)
  t497 = extract<55:48>(v5515)
  t498 = extract<47:40>(v5515)
  t499 = extract<39:32>(v5515)
  t500 = extract<31:24>(v5515)
  t501 = extract<23:16>(v5515)
  t502 = extract<15:8>(v5515)
  t503 = extract<31:0>(v5369)
  t504 = ((((v5351 == 1) ? 0x1 : 0x0) & ((v5277 == 1) ? 0x1 : 0x0)) & ((v5456 == 1) ? 0x1 : 0x0))
  t505 = zext<?>(v5596)
  t506 = (v5597 & 0x1)
  t507 = extract<63:56>(v5601)
  t508 = extract<55:48>(v5601)
  t509 = extract<47:40>(v5601)
  t510 = extract<39:32>(v5601)
  t511 = extract<31:24>(v5600)
  t512 = extract<23:16>(v5600)
  t513 = extract<15:8>(v5600)
  t514 = extract<63:56>(v6005)
  t515 = extract<55:48>(v6005)
  t516 = extract<47:40>(v6005)
  t517 = extract<39:32>(v6005)
  t518 = extract<63:56>(v6027)
  t519 = extract<55:48>(v6027)
  t520 = extract<47:40>(v6027)
  t521 = extract<39:32>(v6027)
  t522 = extract<31:24>(v6027)
  t523 = extract<23:16>(v6027)
  t524 = extract<15:8>(v6027)
  t525 = extract<63:56>(v6201)
  t526 = extract<55:48>(v6201)
  t527 = extract<47:40>(v6201)
  t528 = extract<39:32>(v6201)
  t529 = extract<31:24>(v6201)
  t530 = extract<23:16>(v6201)
  t531 = extract<15:8>(v6201)
  t532 = extract<63:56>(v6227)
  t533 = extract<55:48>(v6227)
  t534 = extract<47:40>(v6227)
  t535 = extract<39:32>(v6227)
  t536 = extract<31:24>(v6227)
  t537 = extract<23:16>(v6227)
  t538 = extract<15:8>(v6227)
  t539 = extract<63:56>(v6445)
  t540 = extract<55:48>(v6445)
  t541 = extract<47:40>(v6445)
  t542 = extract<39:32>(v6445)
  t543 = extract<31:24>(v6445)
  t544 = extract<23:16>(v6445)
  t545 = extract<15:8>(v6445)
  t546 = extract<63:56>(v6611)
  t547 = extract<55:48>(v6611)
  t548 = extract<47:40>(v6611)
  t549 = extract<39:32>(v6611)
  t550 = extract<31:24>(v6611)
  t551 = extract<23:16>(v6611)
  t552 = extract<15:8>(v6611)
  t553 = extract<63:56>(v6708)
  t554 = extract<55:48>(v6708)
  t555 = extract<47:40>(v6708)
  t556 = extract<39:32>(v6708)
  t557 = extract<31:24>(v6708)
  t558 = extract<23:16>(v6708)
  t559 = extract<15:8>(v6708)
  t560 = extract<63:56>(v6775)
  t561 = extract<55:48>(v6775)
  t562 = extract<47:40>(v6775)
  t563 = extract<39:32>(v6775)
  t564 = extract<31:24>(v6775)
  t565 = extract<23:16>(v6775)
  t566 = extract<15:8>(v6775)
  t567 = extract<63:56>(v6853)
  t568 = extract<55:48>(v6853)
  t569 = extract<47:40>(v6853)
  t570 = extract<39:32>(v6853)
  t571 = extract<31:24>(v6853)
  t572 = extract<23:16>(v6853)
  t573 = extract<15:8>(v6853)
  t574 = ((((v5456 == 1) ? 0x1 : 0x0) & ((v5277 == 1) ? 0x1 : 0x0)) & ((v5351 == 1) ? 0x1 : 0x0))
  t575 = zext<?>(v7160)
  t576 = (v7161 & 0x1)
  t577 = (v7164 | 0x1)
  t578 = extract<63:56>(v7050)
  t579 = extract<55:48>(v7050)
  t580 = extract<47:40>(v7050)
  t581 = extract<39:32>(v7050)
  t582 = extract<31:24>(v7050)
  t583 = extract<23:16>(v7050)
  t584 = extract<15:8>(v7050)
  t585 = extract<63:56>(v7538)
  t586 = extract<55:48>(v7538)
  t587 = extract<47:40>(v7538)
  t588 = extract<39:32>(v7538)
  t589 = extract<31:24>(v7538)
  t590 = extract<23:16>(v7538)
  t591 = extract<15:8>(v7538)
  t592 = extract<63:56>(v7814)
  t593 = extract<55:48>(v7814)
  t594 = extract<47:40>(v7814)
  t595 = extract<39:32>(v7814)
  t596 = extract<31:24>(v7814)
  t597 = extract<23:16>(v7814)
  t598 = extract<15:8>(v7814)
  t599 = extract<63:56>(v7818)
  t600 = extract<55:48>(v7818)
  t601 = extract<47:40>(v7818)
  t602 = extract<39:32>(v7818)
  t603 = extract<31:24>(v7818)
  t604 = extract<23:16>(v7818)
  t605 = extract<15:8>(v7818)
  t606 = extract<63:56>(v7828)
  t607 = extract<55:48>(v7828)
  t608 = extract<47:40>(v7828)
  t609 = extract<39:32>(v7828)
  t610 = extract<31:24>(v7828)
  t611 = extract<23:16>(v7828)
  t612 = extract<15:8>(v7828)
  t613 = extract<63:56>(v7834)
  t614 = extract<55:48>(v7834)
  t615 = extract<47:40>(v7834)
  t616 = extract<39:32>(v7834)
  t617 = extract<31:24>(v7834)
  t618 = extract<23:16>(v7834)
  t619 = extract<15:8>(v7834)
  t620 = extract<63:56>(v7792)
  t621 = extract<55:48>(v7792)
  t622 = extract<47:40>(v7792)
  t623 = extract<39:32>(v7792)
  t624 = extract<31:24>(v7792)
  t625 = extract<23:16>(v7792)
  t626 = extract<15:8>(v7792)
  t627 = extract<63:56>(v7826)
  t628 = extract<55:48>(v7826)
  t629 = extract<47:40>(v7826)
  t630 = extract<39:32>(v7826)
  t631 = extract<31:24>(v7826)
  t632 = extract<23:16>(v7826)
  t633 = extract<15:8>(v7826)
  t634 = -(v7989)
  t635 = extract<7:0>(v8099)
  t636 = (0x2 * extract<7:0>(v8099))
  t637 = (0x3 * extract<7:0>(v8099))
  t638 = (0x4 * extract<7:0>(v8099))
  t639 = (0x5 * extract<7:0>(v8099))
  t640 = (0x6 * extract<7:0>(v8099))
  t641 = (0x7 * extract<7:0>(v8099))
  t642 = (0x8 * extract<7:0>(v8099))
  t643 = (0x9 * extract<7:0>(v8099))
  t644 = (0xa * extract<7:0>(v8099))
  t645 = (0xb * extract<7:0>(v8099))
  t646 = (0xc * extract<7:0>(v8099))
  t647 = (0xd * extract<7:0>(v8099))
  t648 = (0xe * extract<7:0>(v8099))
  t649 = (0xf * extract<7:0>(v8099))
  t650 = (0x10 * extract<7:0>(v8099))
  t651 = (0x11 * extract<7:0>(v8099))
  t652 = (0x12 * extract<7:0>(v8099))
  t653 = (0x13 * extract<7:0>(v8099))
  t654 = (0x14 * extract<7:0>(v8099))
  t655 = (0x15 * extract<7:0>(v8099))
  t656 = (0x16 * extract<7:0>(v8099))
  t657 = (0x17 * extract<7:0>(v8099))
  t658 = (0x18 * extract<7:0>(v8099))
  t659 = (0x19 * extract<7:0>(v8099))
  t660 = (0x1a * extract<7:0>(v8099))
  t661 = (0x1b * extract<7:0>(v8099))
  t662 = (0x1c * extract<7:0>(v8099))
  t663 = (0x1d * extract<7:0>(v8099))
  t664 = (0x1e * extract<7:0>(v8099))
  t665 = (0x1f * extract<7:0>(v8099))
  t666 = (0x20 * extract<7:0>(v8099))
  t667 = (0x21 * extract<7:0>(v8099))
  t668 = (0x22 * extract<7:0>(v8099))
  t669 = (0x23 * extract<7:0>(v8099))
  t670 = (0x24 * extract<7:0>(v8099))
  t671 = (0x25 * extract<7:0>(v8099))
  t672 = (0x26 * extract<7:0>(v8099))
  t673 = (0x27 * extract<7:0>(v8099))
  t674 = (0x28 * extract<7:0>(v8099))
  t675 = (0x29 * extract<7:0>(v8099))
  t676 = (0x2a * extract<7:0>(v8099))
  t677 = (0x2b * extract<7:0>(v8099))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181068005: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809efe04: mov rbp, rsp
    rbp = v2783;

    // 0x1809efe0e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809efe19: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1809efe28: mov rdi, rax
    rdi = v2820;

    // 0x1809efe2b: mov rbx, rax
    rbx = v2820;

    // 0x1809efe2e: sub rdi, r10
    rdi = v2822;

    // 0x1809efe31: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1809efe4b: mov rdx, rcx
    rdx = v2853;

    // 0x1809efe6b: mov rcx, r12
    rcx = v2673;

    // 0x1809efe6e: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1809efe8c: mov r14, rax
    r14 = v2921;

    // 0x1809efeb3: mov r12, r9
    r12 = v2834;

    // 0x1809efebd: mov r13, r8
    r13 = v2946;

    // 0x1809efeca: imul rax, rdx
    rax = v2985;

    // 0x1809efed9: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1809efee1: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x1809efeec: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x1809eff05: mov rax, qword ptr [rcx + 0xa0]
    rax = v2055;

    // 0x1809eff10: mov rax, qword ptr [rcx + 0xb8]
    rax = v2054;

    // 0x1809eff1e: mov r15, qword ptr [rcx + 0xc0]
    r15 = v2398;

    // 0x1809eff25: mov rax, qword ptr [rcx + 0xc8]
    rax = v2051;

    // 0x1809eff33: mov rax, qword ptr [rcx + 0xf0]
    rax = v2247;

    // 0x1809eff4f: mov rax, qword ptr [rcx + 0x120]
    rax = v2058;

    // 0x1809eff86: mov rax, r10
    rax = v2818;

    // 0x1809effa9: or rax, rdi
    rax = v3201;

    // 0x1809effac: mov rdi, rbx
    rdi = v2824;

    // 0x1809effc1: mov rdx, r11
    rdx = v2900;

    // 0x1809effc4: mov rdi, r11
    rdi = v2900;

    // 0x1809effc7: and rdi, rsi
    rdi = t1;

    // 0x1809effca: shr r11, 0x22
    r11 = t2;

    // 0x1809effce: lea rax, [rdx + 0x20]
    rax = t3;

    // 0x1809effd2: and rax, rsi
    rax = t4;

    // 0x1809effd9: mov r8d, r11d
    r8 = t5;

    // 0x1809effdc: adc r8d, 0
    r8 = t6;

    // 0x1809effe0: shl r8, 0x22
    r8 = t7;

    // 0x1809effe4: or r8, rax
    r8 = t8;

    // 0x1809effe7: mov rax, rbx
    rax = v2824;

    // 0x1809effea: sub rax, r8
    rax = t9;

    // 0x1809efff5: lea rax, [rdx + 0x30]
    rax = t10;

    // 0x1809efffd: and rax, rsi
    rax = t11;

    // 0x1809f0003: mov ecx, r11d
    rcx = t12;

    // 0x1809f0006: adc ecx, 0
    rcx = t13;

    // 0x1809f0009: shl rcx, 0x22
    rcx = t14;

    // 0x1809f000d: or rcx, rax
    rcx = t15;

    // 0x1809f0014: mov rax, rbx
    rax = v2824;

    // 0x1809f0017: sub rax, rcx
    rax = t16;

    // 0x1809f0022: lea rax, [rdx + 0x40]
    rax = t17;

    // 0x1809f0026: and rax, rsi
    rax = t18;

    // 0x1809f002c: mov r8d, r11d
    r8 = t19;

    // 0x1809f002f: adc r8d, 0
    r8 = t20;

    // 0x1809f0033: shl r8, 0x22
    r8 = t21;

    // 0x1809f0037: or r8, rax
    r8 = t22;

    // 0x1809f0058: mov rax, rbx
    rax = v2824;

    // 0x1809f005b: mov r10, rbx
    r10 = v2824;

    // 0x1809f005e: sub rax, r8
    rax = t23;

    // 0x1809f006d: lea rax, [rdx + 0x48]
    rax = t24;

    // 0x1809f0071: and rax, rsi
    rax = t25;

    // 0x1809f0078: mov r9d, r11d
    r9 = t26;

    // 0x1809f007b: adc r9d, 0
    r9 = t27;

    // 0x1809f007f: shl r9, 0x22
    r9 = t28;

    // 0x1809f0083: or r9, rax
    r9 = t29;

    // 0x1809f00a0: mov rax, r10
    rax = v3533;

    // 0x1809f00a3: mov rsi, r10
    rsi = v3533;

    // 0x1809f00a6: sub rax, r9
    rax = t30;

    // 0x1809f00d3: mov r10, rsi
    r10 = v3633;

    // 0x1809f00d6: mov rcx, r15
    rcx = v3088;

    // 0x1809f00dc: mov r14, r10
    r14 = v3690;

    // 0x1809f00ef: mov r15, r14
    r15 = v3710;

    // 0x1809f00f6: imul r15, r13
    r15 = v3718;

    // 0x1809f00fa: lea r13, [rdx + 0x50]
    r13 = t31;

    // 0x1809f010c: and r13, r12
    r13 = t32;

    // 0x1809f0112: mov edi, r11d
    rdi = t33;

    // 0x1809f0115: adc edi, 0
    rdi = t34;

    // 0x1809f011c: shl rdi, 0x22
    rdi = t35;

    // 0x1809f0120: sub r13, r15
    r13 = t36;

    // 0x1809f0123: add r13, rdi
    r13 = t37;

    // 0x1809f0126: sub r13, rcx
    r13 = t38;

    // 0x1809f0129: sub r13, r8
    r13 = t39;

    // 0x1809f012c: add r13, rsi
    r13 = t40;

    // 0x1809f012f: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2885;

    // 0x1809f0136: imul r13, rbx
    r13 = v3827;

    // 0x1809f013a: sub r14, r13
    r14 = t41;

    // 0x1809f013d: sub r14, r15
    r14 = t42;

    // 0x1809f0143: mov rsi, rcx
    rsi = v3688;

    // 0x1809f0149: add r8, r13
    r8 = t43;

    // 0x1809f0151: add r8, r14
    r8 = v3875;

    // 0x1809f015e: mov r12, qword ptr [rbp - 0x40]
    r12 = v2834;

    // 0x1809f0165: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3129;

    // 0x1809f016c: sub rax, r9
    rax = t44;

    // 0x1809f0179: add rcx, rax
    rcx = t45;

    // 0x1809f017c: imul rcx, rbx
    rcx = v3918;

    // 0x1809f0180: add rcx, r9
    rcx = t46;

    // 0x1809f0183: lea rax, [rdx + 0x18]
    rax = t47;

    // 0x1809f0191: and rax, rdi
    rax = t48;

    // 0x1809f0198: adc r11d, 0
    r11 = t49;

    // 0x1809f01aa: shl r11, 0x22
    r11 = t50;

    // 0x1809f01ae: or r11, rax
    r11 = t51;

    // 0x1809f01b8: mov rdi, rdx
    rdi = v3993;

    // 0x1809f01bb: sub rdi, r11
    rdi = t52;

    // 0x1809f01be: mov r15, qword ptr [rbp - 0x18]
    r15 = v2927;

    // 0x1809f01e1: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3075;

    // 0x1809f01e8: mov rax, r9
    rax = v4030;

    // 0x1809f01eb: and rax, rcx
    rax = t53;

    // 0x1809f01ee: lea r8, [r9 + 0x38]
    r8 = t54;

    // 0x1809f01f2: and r8, rcx
    r8 = t55;

    // 0x1809f01f5: mov rcx, r9
    rcx = v4030;

    // 0x1809f01f8: shr rcx, 0x21
    rcx = t56;

    // 0x1809f01ff: adc ecx, 0
    rcx = t57;

    // 0x1809f0202: shl rcx, 0x21
    rcx = t58;

    // 0x1809f0206: sub r8, rdx
    r8 = t59;

    // 0x1809f0209: add r8, rcx
    r8 = t60;

    // 0x1809f021c: mov rcx, rsi
    rcx = v3865;

    // 0x1809f0222: mov r14, rax
    r14 = v4118;

    // 0x1809f0238: imul r8, qword ptr [rbp - 0x78]
    r8 = v4091;

    // 0x1809f023d: sub rcx, r8
    rcx = t61;

    // 0x1809f024a: add rsi, rcx
    rsi = t62;

    // 0x1809f024d: imul rsi, rbx
    rsi = v4167;

    // 0x1809f0251: mov r12, rbx
    r12 = v3835;

    // 0x1809f0254: add rsi, r8
    rsi = t63;

    // 0x1809f0272: mov rax, qword ptr [rbp - 0x98]
    rax = v3036;

    // 0x1809f0279: mov r10, rax
    r10 = v4205;

    // 0x1809f027c: xor r10, rdx
    r10 = t64;

    // 0x1809f027f: imul r10, rdx
    r10 = t65;

    // 0x1809f0283: mov rcx, r10
    rcx = v4216;

    // 0x1809f0286: shr rcx, 0x3c
    rcx = t66;

    // 0x1809f028a: mov r9, r10
    r9 = v4216;

    // 0x1809f028d: shr r9, 0x20
    r9 = t67;

    // 0x1809f0291: shr r9, cl
    r9 = t68;

    // 0x1809f0294: add r14, r8
    r14 = v4126;

    // 0x1809f029b: xor r9, r10
    r9 = t69;

    // 0x1809f029e: imul r9, rdx
    r9 = t70;

    // 0x1809f02ac: mov r10, rax
    r10 = v4205;

    // 0x1809f02af: xor r10, rdx
    r10 = t71;

    // 0x1809f02b2: imul r10, rdx
    r10 = t72;

    // 0x1809f02b6: mov rcx, r10
    rcx = v4286;

    // 0x1809f02b9: shr rcx, 0x3c
    rcx = t73;

    // 0x1809f02bd: mov r8, r10
    r8 = v4286;

    // 0x1809f02c0: shr r8, 0x20
    r8 = t74;

    // 0x1809f02c4: shr r8, cl
    r8 = t75;

    // 0x1809f02c7: xor r8, r10
    r8 = t76;

    // 0x1809f02ca: imul r8, rdx
    r8 = t77;

    // 0x1809f02ce: xor r9, r8
    r9 = t78;

    // 0x1809f02db: add r14, r9
    r14 = t79;

    // 0x1809f02e8: mov rbx, rax
    rbx = v4205;

    // 0x1809f02eb: xor rbx, r10
    rbx = t80;

    // 0x1809f02ee: imul rbx, r10
    rbx = t81;

    // 0x1809f02f2: mov rcx, rbx
    rcx = v4354;

    // 0x1809f02f5: shr rcx, 0x3c
    rcx = t82;

    // 0x1809f02f9: mov r9, rbx
    r9 = v4354;

    // 0x1809f02fc: shr r9, 0x20
    r9 = t83;

    // 0x1809f0300: shr r9, cl
    r9 = t84;

    // 0x1809f0303: xor r9, rbx
    r9 = t85;

    // 0x1809f0306: imul r9, r10
    r9 = t86;

    // 0x1809f030a: xor r9, r8
    r9 = t87;

    // 0x1809f0317: mov rbx, rax
    rbx = v4205;

    // 0x1809f031a: xor rbx, r10
    rbx = t88;

    // 0x1809f031d: imul rbx, r10
    rbx = t89;

    // 0x1809f0321: mov rcx, rbx
    rcx = v4412;

    // 0x1809f0324: shr rcx, 0x3c
    rcx = t90;

    // 0x1809f0328: mov r15, rbx
    r15 = v4412;

    // 0x1809f032b: shr r15, 0x20
    r15 = t91;

    // 0x1809f032f: shr r15, cl
    r15 = t92;

    // 0x1809f033c: xor rcx, r9
    rcx = t93;

    // 0x1809f033f: xor r15, rbx
    r15 = t94;

    // 0x1809f0342: imul r15, r10
    r15 = t95;

    // 0x1809f0346: xor r15, r8
    r15 = t96;

    // 0x1809f0353: xor rbx, r15
    rbx = t97;

    // 0x1809f0356: lea r10, [rsi + rbp]
    r10 = t98;

    // 0x1809f035a: add r10, -0x150
    r10 = t99;

    // 0x1809f0361: neg rsi
    rsi = t100;

    // 0x1809f036c: or rbx, rcx
    rbx = t101;

    // 0x1809f036f: sete r9b
    r9 = t102;

    // 0x1809f037d: xor rax, rbx
    rax = t103;

    // 0x1809f0380: imul rax, rbx
    rax = t104;

    // 0x1809f0384: mov rcx, rax
    rcx = v4524;

    // 0x1809f0387: shr rcx, 0x3c
    rcx = t105;

    // 0x1809f038b: mov r15, rax
    r15 = v4524;

    // 0x1809f038e: shr r15, 0x20
    r15 = t106;

    // 0x1809f0392: shr r15, cl
    r15 = t107;

    // 0x1809f0399: xor r15, rax
    r15 = t108;

    // 0x1809f039c: imul r15, rbx
    r15 = t109;

    // 0x1809f03a0: xor r15, r8
    r15 = t110;

    // 0x1809f03b2: sete cl
    rcx = t111;

    // 0x1809f03b5: mov r8, rcx
    r8 = v4595;

    // 0x1809f03c2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3049;

    // 0x1809f03c6: mov rdi, rdx
    rdi = v4601;

    // 0x1809f03c9: xor rdi, rax
    rdi = v4599;

    // 0x1809f03d0: mov rcx, rdi
    rcx = v4612;

    // 0x1809f03d7: mov r11, rdi
    r11 = v4612;

    // 0x1809f03e1: and r8d, r9d
    r8 = t112;

    // 0x1809f03e4: mov r9, r8
    r9 = v4642;

    // 0x1809f03ff: mov rdi, rdx
    rdi = v4601;

    // 0x1809f0402: xor rdi, rax
    rdi = v4673;

    // 0x1809f0409: mov rcx, rdi
    rcx = v4684;

    // 0x1809f0410: mov r8, rdi
    r8 = v4684;

    // 0x1809f0417: shr r8, cl
    r8 = v4699;

    // 0x1809f0421: imul r14, r9
    r14 = t113;

    // 0x1809f042f: sub rdi, r14
    rdi = t114;

    // 0x1809f0432: imul rdi, qword ptr [rbp - 0x68]
    rdi = v4730;

    // 0x1809f0453: sete r15b
    r15 = t115;

    // 0x1809f0465: mov r9, rdx
    r9 = v4601;

    // 0x1809f0468: xor r9, rax
    r9 = v4785;

    // 0x1809f046f: mov rcx, r9
    rcx = v4796;

    // 0x1809f0476: mov r11, r9
    r11 = v4796;

    // 0x1809f04b3: mov r9, rdx
    r9 = v4601;

    // 0x1809f04b6: xor r9, rax
    r9 = v4879;

    // 0x1809f04bd: mov rcx, r9
    rcx = v4890;

    // 0x1809f04c4: mov r11, r9
    r11 = v4890;

    // 0x1809f0503: xor rdx, rax
    rdx = v4973;

    // 0x1809f050a: mov rcx, rdx
    rcx = v4982;

    // 0x1809f0511: mov r9, rdx
    r9 = v4982;

    // 0x1809f052c: add rdi, r14
    rdi = t116;

    // 0x1809f052f: mov rax, r9
    rax = v5022;

    // 0x1809f0532: sub rax, rdi
    rax = t117;

    // 0x1809f053f: add r8, rax
    r8 = t118;

    // 0x1809f0550: mov r11, rax
    r11 = v5086;

    // 0x1809f0561: mov r14, qword ptr [rbp - 0x38]
    r14 = v3274;

    // 0x1809f0565: mov r9, r14
    r9 = v5108;

    // 0x1809f0568: xor r9, rax
    r9 = t119;

    // 0x1809f056b: imul r9, rax
    r9 = t120;

    // 0x1809f056f: mov rcx, r9
    rcx = v5119;

    // 0x1809f0572: shr rcx, 0x3c
    rcx = t121;

    // 0x1809f0576: mov rdx, r9
    rdx = v5119;

    // 0x1809f0579: shr rdx, 0x20
    rdx = t122;

    // 0x1809f057d: shr rdx, cl
    rdx = t123;

    // 0x1809f0584: add r8, rdi
    r8 = v5040;

    // 0x1809f0587: xor rdx, r9
    rdx = t124;

    // 0x1809f058a: imul rdx, rax
    rdx = t125;

    // 0x1809f0598: mov rdi, r14
    rdi = v5108;

    // 0x1809f059b: xor rdi, rax
    rdi = t126;

    // 0x1809f059e: imul rdi, rax
    rdi = t127;

    // 0x1809f05a2: mov rcx, rdi
    rcx = v5182;

    // 0x1809f05a5: shr rcx, 0x3c
    rcx = t128;

    // 0x1809f05a9: mov r9, rdi
    r9 = v5182;

    // 0x1809f05ac: shr r9, 0x20
    r9 = t129;

    // 0x1809f05b0: shr r9, cl
    r9 = t130;

    // 0x1809f05b3: xor r9, rdi
    r9 = t131;

    // 0x1809f05b6: imul r9, rax
    r9 = t132;

    // 0x1809f05ba: mov r15, r12
    r15 = v4179;

    // 0x1809f05c0: mov r13, qword ptr [rbp - 0x40]
    r13 = v2834;

    // 0x1809f05d1: sub rdi, r8
    rdi = t133;

    // 0x1809f05db: imul rdi, rax
    rdi = v5237;

    // 0x1809f05df: xor r9, rdx
    r9 = t134;

    // 0x1809f05ef: sete r12b
    r12 = t135;

    // 0x1809f0601: mov r9, r14
    r9 = v5108;

    // 0x1809f0604: xor r9, rax
    r9 = t136;

    // 0x1809f0607: imul r9, rax
    r9 = t137;

    // 0x1809f060b: mov rcx, r9
    rcx = v5296;

    // 0x1809f060e: shr rcx, 0x3c
    rcx = t138;

    // 0x1809f0612: mov r11, r9
    r11 = v5296;

    // 0x1809f0615: shr r11, 0x20
    r11 = t139;

    // 0x1809f0619: shr r11, cl
    r11 = t140;

    // 0x1809f061c: xor r11, r9
    r11 = t141;

    // 0x1809f061f: imul r11, rax
    r11 = t142;

    // 0x1809f0623: xor r11, rdx
    r11 = t143;

    // 0x1809f063b: movzx eax, byte ptr [rbp - 0x10]
    rax = t144;

    // 0x1809f063f: sete r11b
    r11 = t145;

    // 0x1809f0651: mov r9, r14
    r9 = v5108;

    // 0x1809f0654: xor r9, rsi
    r9 = t146;

    // 0x1809f0657: imul r9, rsi
    r9 = t147;

    // 0x1809f065b: mov rcx, r9
    rcx = v5386;

    // 0x1809f065e: shr rcx, 0x3c
    rcx = t148;

    // 0x1809f0662: mov r10, r9
    r10 = v5386;

    // 0x1809f0665: shr r10, 0x20
    r10 = t149;

    // 0x1809f0669: shr r10, cl
    r10 = t150;

    // 0x1809f0676: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4245;

    // 0x1809f067e: xor r10, r9
    r10 = t151;

    // 0x1809f0681: imul r10, rsi
    r10 = t152;

    // 0x1809f0685: xor r10, rdx
    r10 = t153;

    // 0x1809f0695: sete bl
    rbx = t154;

    // 0x1809f06a5: mov rsi, r14
    rsi = v5108;

    // 0x1809f06a8: xor rsi, rax
    rsi = t155;

    // 0x1809f06ab: imul rsi, rax
    rsi = t156;

    // 0x1809f06af: mov rcx, rsi
    rcx = v5475;

    // 0x1809f06b2: shr rcx, 0x3c
    rcx = t157;

    // 0x1809f06b6: mov r9, rsi
    r9 = v5475;

    // 0x1809f06b9: shr r9, 0x20
    r9 = t158;

    // 0x1809f06bd: shr r9, cl
    r9 = t159;

    // 0x1809f06c0: xor r9, rsi
    r9 = t160;

    // 0x1809f06c3: imul r9, rax
    r9 = t161;

    // 0x1809f06c7: xor r9, rdx
    r9 = t162;

    // 0x1809f06ce: mov rcx, r9
    rcx = v5515;

    // 0x1809f06d1: sub rcx, r8
    rcx = t163;

    // 0x1809f06d4: sub rcx, rdi
    rcx = t164;

    // 0x1809f06e1: add rax, rcx
    rax = t165;

    // 0x1809f06f1: mov ecx, r11d
    rcx = t166;

    // 0x1809f06f4: and cl, r12b
    rcx = t167;

    // 0x1809f06f7: and cl, bl
    rcx = t168;

    // 0x1809f06f9: movzx ecx, cl
    rcx = t169;

    // 0x1809f06fc: and ecx, r15d
    rcx = t170;

    // 0x1809f0703: imul rax, rcx
    rax = t171;

    // 0x1809f0707: mov rbx, r13
    rbx = v5226;

    // 0x1809f070c: mov r9, qword ptr [rbp - 0x48]
    r9 = v2853;

    // 0x1809f0713: lea rdx, [r8 + rdi]
    rdx = t172;

    // 0x1809f0717: add rdx, rax
    rdx = t173;

    // 0x1809f0724: sub rsi, rdx
    rsi = t174;

    // 0x1809f0732: add rdx, rsi
    rdx = v5638;

    // 0x1809f073f: sub rcx, rdx
    rcx = t175;

    // 0x1809f0742: add r8, qword ptr [rbp - 0xc0]
    r8 = t176;

    // 0x1809f0749: add r8, rdi
    r8 = t177;

    // 0x1809f074c: add r8, rax
    r8 = t178;

    // 0x1809f074f: add r8, rsi
    r8 = v5707;

    // 0x1809f0752: mov r15, r10
    r15 = v5572;

    // 0x1809f0760: add r8, rcx
    r8 = v5715;

    // 0x1809f0763: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3023;

    // 0x1809f076a: mov r13, qword ptr [rbp - 0x60]
    r13 = v3062;

    // 0x1809f076e: sub rsi, r13
    rsi = t179;

    // 0x1809f0771: mov r10, qword ptr [rbp - 0x88]
    r10 = v4642;

    // 0x1809f0778: mov r12, r10
    r12 = v5767;

    // 0x1809f077b: imul r12, rsi
    r12 = t180;

    // 0x1809f077f: add r13, r12
    r13 = t181;

    // 0x1809f078c: mov rcx, rbx
    rcx = v5623;

    // 0x1809f0792: sub rax, r13
    rax = t182;

    // 0x1809f079f: add r9, rax
    r9 = t183;

    // 0x1809f07d1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3010;

    // 0x1809f07d5: sub rdx, rax
    rdx = t184;

    // 0x1809f07d8: mov r11, rax
    r11 = v5853;

    // 0x1809f07db: mov r14, qword ptr [rbp - 0x28]
    r14 = v5086;

    // 0x1809f07df: or r14, qword ptr [rbp - 0x68]
    r14 = v2965;

    // 0x1809f07e3: imul r9, r14
    r9 = v5804;

    // 0x1809f07e7: or r14, r10
    r14 = t185;

    // 0x1809f07f0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3407;

    // 0x1809f07f4: shr rdi, cl
    rdi = t186;

    // 0x1809f07f7: mov rax, r14
    rax = v5885;

    // 0x1809f07fa: mov rcx, rdx
    rcx = v5862;

    // 0x1809f07fd: imul rax, rdx
    rax = t187;

    // 0x1809f0808: sub rdi, r11
    rdi = t188;

    // 0x1809f080b: sub rdi, rax
    rdi = t189;

    // 0x1809f080e: sub rcx, rax
    rcx = t190;

    // 0x1809f0811: add rax, r11
    rax = t191;

    // 0x1809f0814: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5943;

    // 0x1809f0819: add rax, rdi
    rax = t192;

    // 0x1809f081c: sub rcx, rdi
    rcx = t193;

    // 0x1809f081f: or r15, qword ptr [rbp - 0x20]
    r15 = v5656;

    // 0x1809f082a: or r15, qword ptr [rbp - 0x10]
    r15 = v5601;

    // 0x1809f0835: imul rcx, r15
    rcx = t194;

    // 0x1809f0839: add rcx, rax
    rcx = t195;

    // 0x1809f084a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5353;

    // 0x1809f084e: mov r11, rdx
    r11 = v6048;

    // 0x1809f0854: add r11, r11
    r11 = v6052;

    // 0x1809f0857: add rcx, rdx
    rcx = v6046;

    // 0x1809f085a: mov rdi, rcx
    rdi = v6067;

    // 0x1809f085d: sub rcx, r11
    rcx = v6067;

    // 0x1809f0860: mov r15, rdx
    r15 = v6048;

    // 0x1809f0876: add r13, r9
    r13 = t196;

    // 0x1809f0879: mov r10, rdx
    r10 = v6048;

    // 0x1809f088d: mov rbx, rdx
    rbx = v6048;

    // 0x1809f0894: mov r11, rdx
    r11 = v6048;

    // 0x1809f08bb: lea rdx, [rdx + r8 + 0x36f7d]
    rdx = t197;

    // 0x1809f08c7: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x1809f08ce: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6027;

    // 0x1809f08e5: sub rcx, r13
    rcx = t198;

    // 0x1809f08e8: add rcx, rbx
    rcx = t199;

    // 0x1809f08f5: imul r8, qword ptr [rbp - 0xb0]
    r8 = t200;

    // 0x1809f0907: mov r10, qword ptr [rbp - 0x40]
    r10 = v2834;

    // 0x1809f091b: add r9, r12
    r9 = t201;

    // 0x1809f091e: sub rsi, r9
    rsi = t202;

    // 0x1809f0921: mov r12, qword ptr [rbp - 0x18]
    r12 = v5245;

    // 0x1809f0925: imul rcx, r12
    rcx = v6279;

    // 0x1809f0929: sub r8, r13
    r8 = t203;

    // 0x1809f092c: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3116;

    // 0x1809f0936: sub rax, r13
    rax = t204;

    // 0x1809f0939: lea rdx, [rcx + r13]
    rdx = t205;

    // 0x1809f093d: sub r8, rcx
    r8 = t206;

    // 0x1809f0940: sub rax, rcx
    rax = t207;

    // 0x1809f0943: sub rsi, rcx
    rsi = t208;

    // 0x1809f0946: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5601;

    // 0x1809f094a: imul r8, rdi
    r8 = t209;

    // 0x1809f094e: add rdx, r8
    rdx = t210;

    // 0x1809f0951: sub rax, r8
    rax = t211;

    // 0x1809f0954: sub rsi, r8
    rsi = t212;

    // 0x1809f0957: mov r9, qword ptr [rbp - 0x20]
    r9 = v5656;

    // 0x1809f095f: add rdx, rax
    rdx = v6393;

    // 0x1809f0962: sub rsi, rax
    rsi = v6409;

    // 0x1809f0965: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5725;

    // 0x1809f096d: add rsi, rdx
    rsi = v6423;

    // 0x1809f0970: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x1809f0978: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3103;

    // 0x1809f097f: mov r8, qword ptr [rbp - 0x98]
    r8 = v3036;

    // 0x1809f0986: sub r8, rsi
    r8 = t213;

    // 0x1809f0989: mov rax, r14
    rax = v5885;

    // 0x1809f098c: imul rax, r8
    rax = t214;

    // 0x1809f099d: sub rcx, rsi
    rcx = t215;

    // 0x1809f09a0: sub rcx, rax
    rcx = t216;

    // 0x1809f09ad: add rdx, rcx
    rdx = t217;

    // 0x1809f09b0: imul rdx, r12
    rdx = v6511;

    // 0x1809f09b4: mov r10, r12
    r10 = v6330;

    // 0x1809f09b7: add rdx, rax
    rdx = t218;

    // 0x1809f09ba: mov rcx, r8
    rcx = v6470;

    // 0x1809f09bd: sub rcx, rdx
    rcx = t219;

    // 0x1809f09c0: mov rax, rcx
    rax = v6535;

    // 0x1809f09c3: imul rax, rdi
    rax = t220;

    // 0x1809f09c7: add rdx, rax
    rdx = t221;

    // 0x1809f09ca: sub rcx, rax
    rcx = t222;

    // 0x1809f09cd: mov rax, rsi
    rax = v6466;

    // 0x1809f09d0: add rax, rdx
    rax = t223;

    // 0x1809f09d3: neg rdx
    rdx = t224;

    // 0x1809f09da: add rax, rdx
    rax = v6567;

    // 0x1809f09dd: mov rsi, rax
    rsi = v6587;

    // 0x1809f09e0: mov rax, rcx
    rax = v6557;

    // 0x1809f09e3: sub rax, rdx
    rax = v6597;

    // 0x1809f09ea: add rax, rsi
    rax = v6595;

    // 0x1809f09f4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3090;

    // 0x1809f09fb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3075;

    // 0x1809f0a02: sub rsi, rdx
    rsi = t225;

    // 0x1809f0a05: mov rax, r14
    rax = v5885;

    // 0x1809f0a08: imul rax, rsi
    rax = t226;

    // 0x1809f0a0c: mov r8, qword ptr [rbp - 0x118]
    r8 = v2818;

    // 0x1809f0a13: mov rcx, r8
    rcx = v6648;

    // 0x1809f0a16: sub rcx, rdx
    rcx = t227;

    // 0x1809f0a19: add rdx, rax
    rdx = t228;

    // 0x1809f0a1c: sub rcx, rax
    rcx = t229;

    // 0x1809f0a1f: sub rsi, rax
    rsi = t230;

    // 0x1809f0a22: imul rcx, r12
    rcx = v6668;

    // 0x1809f0a26: add rdx, rcx
    rdx = t231;

    // 0x1809f0a29: sub rsi, rcx
    rsi = t232;

    // 0x1809f0a2c: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t233;

    // 0x1809f0a34: add rsi, rdx
    rsi = t234;

    // 0x1809f0a3e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5870;

    // 0x1809f0a48: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4954;

    // 0x1809f0a4f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5987;

    // 0x1809f0a56: or rsi, r12
    rsi = v6737;

    // 0x1809f0a59: or r12, r10
    r12 = v6523;

    // 0x1809f0a5c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5601;

    // 0x1809f0a60: or r12, rdx
    r12 = t235;

    // 0x1809f0a63: or r14, r12
    r14 = t236;

    // 0x1809f0a66: imul r14, r15
    r14 = t237;

    // 0x1809f0a6a: add r14, r9
    r14 = t238;

    // 0x1809f0a74: mov rax, qword ptr [rbp - 0x100]
    rax = v4766;

    // 0x1809f0a85: mov rax, qword ptr [rbp - 0x110]
    rax = v3673;

    // 0x1809f0a8c: or rax, r10
    rax = v6523;

    // 0x1809f0a92: or rax, rdx
    rax = t239;

    // 0x1809f0a95: mov r15, rdx
    r15 = v6755;

    // 0x1809f0a98: mov rcx, rax
    rcx = v6826;

    // 0x1809f0aa5: imul rax, rcx
    rax = t240;

    // 0x1809f0ab3: add rcx, rax
    rcx = t241;

    // 0x1809f0ab6: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t242;

    // 0x1809f0ac5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5814;

    // 0x1809f0add: imul rsi, qword ptr [rbp - 0x88]
    rsi = t243;

    // 0x1809f0ae5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5353;

    // 0x1809f0b05: or r11, rdx
    r11 = v6897;

    // 0x1809f0b08: sub rax, rsi
    rax = t244;

    // 0x1809f0b0b: mov rdx, rax
    rdx = v6934;

    // 0x1809f0b0e: sub rdx, rdi
    rdx = t245;

    // 0x1809f0b1b: imul rcx, r11
    rcx = v6952;

    // 0x1809f0b29: imul rdi, r11
    rdi = v6958;

    // 0x1809f0b2d: add rcx, rdx
    rcx = t246;

    // 0x1809f0b30: add rdi, rdx
    rdi = t247;

    // 0x1809f0b33: add rax, r8
    rax = t248;

    // 0x1809f0b36: mov r14, qword ptr [rbp - 0x68]
    r14 = v2965;

    // 0x1809f0b3a: imul rcx, r14
    rcx = v6964;

    // 0x1809f0b3e: sub rdi, rcx
    rdi = t249;

    // 0x1809f0b46: sub rax, rcx
    rax = t250;

    // 0x1809f0b49: sub rax, rdi
    rax = v7006;

    // 0x1809f0b4c: imul rax, r12
    rax = t251;

    // 0x1809f0b50: add rsi, qword ptr [rbp - 0xe8]
    rsi = t252;

    // 0x1809f0b57: add rsi, rcx
    rsi = t253;

    // 0x1809f0b5a: add rsi, rdi
    rsi = v7034;

    // 0x1809f0b5d: add rsi, rax
    rsi = t254;

    // 0x1809f0b6a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3155;

    // 0x1809f0b71: mov rax, rcx
    rax = v7060;

    // 0x1809f0b85: mov rax, rcx
    rax = v7060;

    // 0x1809f0b8c: add rdx, rax
    rdx = v7084;

    // 0x1809f0b8f: mov r13, qword ptr [rbp - 0x138]
    r13 = v3142;

    // 0x1809f0b9a: add r11, rdx
    r11 = v7088;

    // 0x1809f0b9d: mov rax, qword ptr [rbp - 0x40]
    rax = v2834;

    // 0x1809f0ba4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2853;

    // 0x1809f0baa: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2885;

    // 0x1809f0bb5: mov dl, byte ptr [rbp - 1]
    rdx = t255;

    // 0x1809f0bb8: and dl, byte ptr [rbp - 2]
    rdx = t256;

    // 0x1809f0bbb: and dl, byte ptr [rbp - 3]
    rdx = t257;

    // 0x1809f0bbe: movzx edx, dl
    rdx = t258;

    // 0x1809f0bc1: and edx, edi
    rdx = t259;

    // 0x1809f0bc6: or edx, eax
    rdx = t260;

    // 0x1809f0bd7: or eax, edx
    rax = t260;

    // 0x1809f0bd9: mov r8, rax
    r8 = v7212;

    // 0x1809f0be3: mov r10, rax
    r10 = v7225;

    // 0x1809f0be6: mov rdi, rdx
    rdi = v7226;

    // 0x1809f0be9: add rdi, r8
    rdi = v7221;

    // 0x1809f0bf6: mov rbx, rdi
    rbx = v7234;

    // 0x1809f0c00: mov r9, rax
    r9 = v7250;

    // 0x1809f0c03: mov r8, rdx
    r8 = v7251;

    // 0x1809f0c14: add r8, rax
    r8 = v7261;

    // 0x1809f0c17: add r8, rbx
    r8 = v7246;

    // 0x1809f0c1a: add r9, qword ptr [rbp - 0x30]
    r9 = v7064;

    // 0x1809f0c39: mov rax, rcx
    rax = v7060;

    // 0x1809f0c3f: mov rcx, rax
    rcx = v7307;

    // 0x1809f0c42: add rdx, r11
    rdx = v7299;

    // 0x1809f0c45: mov rax, r13
    rax = v7096;

    // 0x1809f0c4c: add rax, rdx
    rax = v7314;

    // 0x1809f0c4f: mov r11, rax
    r11 = v7328;

    // 0x1809f0c60: mov rax, r10
    rax = v7230;

    // 0x1809f0c6a: add rdx, r12
    rdx = v7351;

    // 0x1809f0c6d: add rdx, rdi
    rdx = v7340;

    // 0x1809f0c70: add rax, rcx
    rax = v7312;

    // 0x1809f0c76: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1809f0c82: mov r10, qword ptr [rbp - 0x38]
    r10 = v5725;

    // 0x1809f0c8e: add rax, r9
    rax = v7281;

    // 0x1809f0cae: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2805;

    // 0x1809f0cbf: mov r8, qword ptr [rbp - 0x28]
    r8 = v5086;

    // 0x1809f0cc7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5515;

    // 0x1809f0ccb: add rdx, rsi
    rdx = t261;

    // 0x1809f0cce: sub rdx, rax
    rdx = v7476;

    // 0x1809f0cdb: add rcx, rdx
    rcx = t262;

    // 0x1809f0cde: imul rcx, r15
    rcx = t263;

    // 0x1809f0ce2: add rcx, rax
    rcx = v7502;

    // 0x1809f0cef: sub rax, rcx
    rax = t264;

    // 0x1809f0cfc: add rdx, rcx
    rdx = t265;

    // 0x1809f0d03: add rdx, rax
    rdx = v7526;

    // 0x1809f0d29: add rax, rcx
    rax = v7559;

    // 0x1809f0d45: imul rdi, r14
    rdi = v7594;

    // 0x1809f0d5a: sub rdi, rax
    rdi = v7602;

    // 0x1809f0d6a: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7630;

    // 0x1809f0d7f: imul rdx, r15
    rdx = t266;

    // 0x1809f0d83: sub rdi, rdx
    rdi = t267;

    // 0x1809f0d90: add rsi, rdi
    rsi = t268;

    // 0x1809f0d98: sub rdi, rsi
    rdi = v7664;

    // 0x1809f0da5: add rdi, r8
    rdi = t269;

    // 0x1809f0dac: add rax, qword ptr [rbp - 0x140]
    rax = v2991;

    // 0x1809f0db6: add rax, rdx
    rax = t270;

    // 0x1809f0db9: add rax, rsi
    rax = v7724;

    // 0x1809f0dbc: add rax, rdi
    rax = v7732;

    // 0x1809f0dc9: add rcx, rax
    rcx = t271;

    // 0x1809f0dcc: add rcx, qword ptr [rbp - 0x60]
    rcx = t272;

    // 0x1809f0dd7: pop rbp
    rbp = v2057;

    // 0x1804024ac: mov rsp, r12
    rsp = v7387;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6227;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6445;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6611;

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
    r9 = v6708;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6775;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6853;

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
    rax = v7050;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d9f1: mov rsi, r9
    rsi = v7820;

    // 0x18006d9f4: mov rdi, r8
    rdi = v7798;

    // 0x18006d9f7: mov r14, rcx
    r14 = v7806;

    // 0x18006da04: mov r8, rcx
    r8 = v7806;

    // 0x18006da07: imul r8, rax
    r8 = t273;

    // 0x18006da0b: mov r12, r8
    r12 = v7960;

    // 0x18006da0e: shr r12, 0x20
    r12 = t274;

    // 0x18006da12: mov rcx, r8
    rcx = v7960;

    // 0x18006da15: shr rcx, 0x3c
    rcx = t275;

    // 0x18006da19: shr r12, cl
    r12 = t276;

    // 0x18006da1c: mov rbx, rdx
    rbx = v7808;

    // 0x18006da1f: xor r12, r8
    r12 = t277;

    // 0x18006da22: imul r12, rax
    r12 = t278;

    // 0x18006da26: xor r12, r14
    r12 = t279;

    // 0x18006da29: shl rdi, 8
    rdi = t280;

    // 0x18006da2d: or rdi, qword ptr [rsp + 0x80]
    rdi = t281;

    // 0x18006da3c: mov r8, rdx
    r8 = v8025;

    // 0x18006da3f: sub r8, rax
    r8 = v8027;

    // 0x18006da4c: imul r9, r12
    r9 = t282;

    // 0x18006da5a: xor rcx, r9
    rcx = t283;

    // 0x18006da69: shl rbx, cl
    rbx = t284;

    // 0x18006da76: imul rax, r12
    rax = t285;

    // 0x18006da84: xor rcx, r14
    rcx = t286;

    // 0x18006da87: xor rcx, rax
    rcx = t287;

    // 0x18006da94: imul rax, r12
    rax = t288;

    // 0x18006da9f: sub r8, rax
    r8 = t289;

    // 0x18006daa2: mov rdx, rbx
    rdx = v8068;

    // 0x18006daa5: call r8
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee7f = t297;
    *(uint8_t*)0x7fff001fee7e = t298;
    *(uint8_t*)0x7fff001fee7d = t299;
    *(uint8_t*)0x7fff001fee7c = t300;
    *(uint8_t*)0x7fff001fee7b = t301;
    *(uint8_t*)0x7fff001fee7a = t302;
    *(uint8_t*)0x7fff001fee79 = t303;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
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
    *(uint8_t*)0x7fff001feebf = t311;
    *(uint8_t*)0x7fff001feebe = t312;
    *(uint8_t*)0x7fff001feebd = t313;
    *(uint8_t*)0x7fff001feebc = t314;
    *(uint8_t*)0x7fff001feebb = t315;
    *(uint8_t*)0x7fff001feeba = t316;
    *(uint8_t*)0x7fff001feeb9 = t317;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t318;
    *(uint8_t*)0x7fff001feec6 = t319;
    *(uint8_t*)0x7fff001feec5 = t320;
    *(uint8_t*)0x7fff001feec4 = t321;
    *(uint8_t*)0x7fff001feec3 = t322;
    *(uint8_t*)0x7fff001feec2 = t323;
    *(uint8_t*)0x7fff001feec1 = t324;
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
    *(uint8_t*)0x7fff001feee7 = t325;
    *(uint8_t*)0x7fff001feee6 = t326;
    *(uint8_t*)0x7fff001feee5 = t327;
    *(uint8_t*)0x7fff001feee4 = t328;
    *(uint8_t*)0x7fff001feee3 = t329;
    *(uint8_t*)0x7fff001feee2 = t330;
    *(uint8_t*)0x7fff001feee1 = t331;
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
    *(uint8_t*)0x7fff001feeff = t332;
    *(uint8_t*)0x7fff001feefe = t333;
    *(uint8_t*)0x7fff001feefd = t334;
    *(uint8_t*)0x7fff001feefc = t335;
    *(uint8_t*)0x7fff001feefb = t336;
    *(uint8_t*)0x7fff001feefa = t337;
    *(uint8_t*)0x7fff001feef9 = t338;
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
    *(uint8_t*)0x7fff001fef0f = t339;
    *(uint8_t*)0x7fff001fef0e = t340;
    *(uint8_t*)0x7fff001fef0d = t341;
    *(uint8_t*)0x7fff001fef0c = t342;
    *(uint8_t*)0x7fff001fef0b = t343;
    *(uint8_t*)0x7fff001fef0a = t344;
    *(uint8_t*)0x7fff001fef09 = t345;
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
    *(uint8_t*)0x7fff001fef37 = t346;
    *(uint8_t*)0x7fff001fef36 = t347;
    *(uint8_t*)0x7fff001fef35 = t348;
    *(uint8_t*)0x7fff001fef34 = t349;
    *(uint8_t*)0x7fff001fef33 = t350;
    *(uint8_t*)0x7fff001fef32 = t351;
    *(uint8_t*)0x7fff001fef31 = t352;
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
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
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
    *(uint8_t*)0x7fff001fef7f = t360;
    *(uint8_t*)0x7fff001fef7e = t361;
    *(uint8_t*)0x7fff001fef7d = t362;
    *(uint8_t*)0x7fff001fef7c = t363;
    *(uint8_t*)0x7fff001fef7b = t364;
    *(uint8_t*)0x7fff001fef7a = t365;
    *(uint8_t*)0x7fff001fef79 = t366;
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
    *(uint8_t*)0x7fff001fefbf = t367;
    *(uint8_t*)0x7fff001fefbe = t368;
    *(uint8_t*)0x7fff001fefbd = t369;
    *(uint8_t*)0x7fff001fefbc = t370;
    *(uint8_t*)0x7fff001fefbb = t371;
    *(uint8_t*)0x7fff001fefba = t372;
    *(uint8_t*)0x7fff001fefb9 = t373;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040bf44: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181068016: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181068024: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181068039: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1809efe03: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809efe12: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x94;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0xa3;
    *(uint8_t*)0x7fff001fed74 = 0xe6;
    *(uint8_t*)0x7fff001fed73 = 0x71;
    *(uint8_t*)0x7fff001fed72 = 0xab;
    *(uint8_t*)0x7fff001fed71 = 0x91;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x1809efe45: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe3237f21e66bb708;

    // 0x1809efe4e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2853;

    // 0x1809efe5e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1b7c0c525df8f2ba;

    // 0x1809efe64: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2885;

    // 0x1809efe7d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1b7c0c525df8f2b9;

    // 0x1809efe9c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2233be3ac9019b5a;

    // 0x1809efea3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1809efeb9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2965;

    // 0x1809efed2: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xc4;
    *(uint8_t*)0x7fff001fecf6 = 0xf6;
    *(uint8_t*)0x7fff001fecf5 = 0x47;
    *(uint8_t*)0x7fff001fecf4 = 0x9a;
    *(uint8_t*)0x7fff001fecf3 = 0x2f;
    *(uint8_t*)0x7fff001fecf2 = 0x24;
    *(uint8_t*)0x7fff001fecf1 = 0x3f;
    *(uint64_t*)0x7fff001fecf0 = v2991;

    // 0x1809efedd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t374;
    *(uint8_t*)0x7fff001fee06 = t375;
    *(uint8_t*)0x7fff001fee05 = t376;
    *(uint8_t*)0x7fff001fee04 = t377;
    *(uint8_t*)0x7fff001fee03 = t378;
    *(uint8_t*)0x7fff001fee02 = t379;
    *(uint8_t*)0x7fff001fee01 = t380;
    *(uint64_t*)0x7fff001fee00 = v3010;

    // 0x1809efee5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t381;
    *(uint8_t*)0x7fff001fed86 = t382;
    *(uint8_t*)0x7fff001fed85 = t383;
    *(uint8_t*)0x7fff001fed84 = t384;
    *(uint8_t*)0x7fff001fed83 = t385;
    *(uint8_t*)0x7fff001fed82 = t386;
    *(uint8_t*)0x7fff001fed81 = t387;
    *(uint64_t*)0x7fff001fed80 = v3023;

    // 0x1809efef3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t388;
    *(uint8_t*)0x7fff001fed9e = t389;
    *(uint8_t*)0x7fff001fed9d = t390;
    *(uint8_t*)0x7fff001fed9c = t391;
    *(uint8_t*)0x7fff001fed9b = t392;
    *(uint8_t*)0x7fff001fed9a = t393;
    *(uint8_t*)0x7fff001fed99 = t394;
    *(uint64_t*)0x7fff001fed98 = v3036;

    // 0x1809eff01: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x1809eff0c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t395;
    *(uint8_t*)0x7fff001fedd6 = t396;
    *(uint8_t*)0x7fff001fedd5 = t397;
    *(uint8_t*)0x7fff001fedd4 = t398;
    *(uint8_t*)0x7fff001fedd3 = t399;
    *(uint8_t*)0x7fff001fedd2 = t400;
    *(uint8_t*)0x7fff001fedd1 = t401;
    *(uint64_t*)0x7fff001fedd0 = v3062;

    // 0x1809eff17: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t402;
    *(uint8_t*)0x7fff001fed96 = t403;
    *(uint8_t*)0x7fff001fed95 = t404;
    *(uint8_t*)0x7fff001fed94 = t405;
    *(uint8_t*)0x7fff001fed93 = t406;
    *(uint8_t*)0x7fff001fed92 = t407;
    *(uint8_t*)0x7fff001fed91 = t408;
    *(uint64_t*)0x7fff001fed90 = v3075;

    // 0x1809eff2c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t409;
    *(uint8_t*)0x7fff001fed0e = t410;
    *(uint8_t*)0x7fff001fed0d = t411;
    *(uint8_t*)0x7fff001fed0c = t412;
    *(uint8_t*)0x7fff001fed0b = t413;
    *(uint8_t*)0x7fff001fed0a = t414;
    *(uint8_t*)0x7fff001fed09 = t415;
    *(uint64_t*)0x7fff001fed08 = v3090;

    // 0x1809eff3a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t416;
    *(uint8_t*)0x7fff001fed16 = t417;
    *(uint8_t*)0x7fff001fed15 = t418;
    *(uint8_t*)0x7fff001fed14 = t419;
    *(uint8_t*)0x7fff001fed13 = t420;
    *(uint8_t*)0x7fff001fed12 = t421;
    *(uint8_t*)0x7fff001fed11 = t422;
    *(uint64_t*)0x7fff001fed10 = v3103;

    // 0x1809eff48: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3116;

    // 0x1809eff56: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t423;
    *(uint8_t*)0x7fff001fed8e = t424;
    *(uint8_t*)0x7fff001fed8d = t425;
    *(uint8_t*)0x7fff001fed8c = t426;
    *(uint8_t*)0x7fff001fed8b = t427;
    *(uint8_t*)0x7fff001fed8a = t428;
    *(uint8_t*)0x7fff001fed89 = t429;
    *(uint64_t*)0x7fff001fed88 = v3129;

    // 0x1809eff64: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3142;

    // 0x1809eff72: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3155;

    // 0x1809eff7f: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0xeb752be3;

    // 0x1809eff82: mov qword ptr [rdi + r10], r10
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2818;

    // 0x1809eff9e: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809effb6: mov qword ptr [rdi + rax], r10
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2818;

    // 0x1809effba: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x1809effd5: cmp rax, 0x20
    *(bytes<0>*)<sym> = t430;

    // 0x1809effd9: mov r8d, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1809effdc: adc r8d, 0
    *(bytes<0>*)<sym> = t432;

    // 0x1809efff1: mov qword ptr [rax + r8], r10
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v2818;

    // 0x1809efff9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v3360;

    // 0x1809f0000: cmp rax, rdi
    *(bytes<0>*)<sym> = t440;

    // 0x1809f0003: mov ecx, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1809f0006: adc ecx, 0
    *(bytes<0>*)<sym> = t441;

    // 0x1809f0010: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t442;
    *(uint8_t*)0x7fff001fedde = t443;
    *(uint8_t*)0x7fff001feddd = t444;
    *(uint8_t*)0x7fff001feddc = t445;
    *(uint8_t*)0x7fff001feddb = t446;
    *(uint8_t*)0x7fff001fedda = t447;
    *(uint8_t*)0x7fff001fedd9 = t448;
    *(uint64_t*)0x7fff001fedd8 = v3407;

    // 0x1809f001e: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x1809f0029: cmp rax, rdi
    *(bytes<0>*)<sym> = t449;

    // 0x1809f002c: mov r8d, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1809f002f: adc r8d, 0
    *(bytes<0>*)<sym> = t450;

    // 0x1809f0044: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xa6;
    *(uint8_t*)0x7fff001fedf6 = 0xf0;
    *(uint8_t*)0x7fff001fedf5 = 0x5f;
    *(uint8_t*)0x7fff001fedf4 = 0xa1;
    *(uint8_t*)0x7fff001fedf3 = 0x4;
    *(uint8_t*)0x7fff001fedf2 = 0x98;
    *(uint8_t*)0x7fff001fedf1 = 0x99;
    *(uint64_t*)0x7fff001fedf0 = v2834;

    // 0x1809f0065: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2927;

    // 0x1809f0069: mov qword ptr [rax + r8], r9
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint64_t*)0x40 = v3523;

    // 0x1809f0074: cmp rax, 0x48
    *(bytes<0>*)<sym> = t451;

    // 0x1809f0078: mov r9d, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1809f007b: adc r9d, 0
    *(bytes<0>*)<sym> = t452;

    // 0x1809f00c6: cmp r12, r10
    *(bytes<0>*)<sym> = 0x2233be3ac9019b59;

    // 0x1809f00cc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3673;

    // 0x1809f00f2: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2983;

    // 0x1809f00fe: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t453;
    *(uint8_t*)0x7fff001fedfe = t454;
    *(uint8_t*)0x7fff001fedfd = t455;
    *(uint8_t*)0x7fff001fedfc = t456;
    *(uint8_t*)0x7fff001fedfb = t457;
    *(uint8_t*)0x7fff001fedfa = t458;
    *(uint8_t*)0x7fff001fedf9 = t459;
    *(uint64_t*)0x7fff001fedf8 = v3274;

    // 0x1809f010f: cmp r13, rdi
    *(bytes<0>*)<sym> = t460;

    // 0x1809f0112: mov edi, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1809f0115: adc edi, 0
    *(bytes<0>*)<sym> = t461;

    // 0x1809f0118: mov qword ptr [rax + r9], rbx
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint64_t*)0x48 = v3623;

    // 0x1809f0194: cmp rax, 0x18
    *(bytes<0>*)<sym> = t462;

    // 0x1809f0198: adc r11d, 0
    *(bytes<0>*)<sym> = t463;

    // 0x1809f01a6: mov qword ptr [rdi + r8], rcx
    *(uint8_t*)0x57 = t464;
    *(uint8_t*)0x56 = t465;
    *(uint8_t*)0x55 = t466;
    *(uint8_t*)0x54 = t467;
    *(uint8_t*)0x53 = t468;
    *(uint8_t*)0x52 = t469;
    *(uint8_t*)0x51 = t470;
    *(uint64_t*)0x50 = v3930;

    // 0x1809f01fc: cmp r8, rax
    *(bytes<0>*)<sym> = t471;

    // 0x1809f01ff: adc ecx, 0
    *(bytes<0>*)<sym> = t472;

    // 0x1809f0297: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4245;

    // 0x1809f0395: mov dword ptr [rdi + r11], r13d
    *(uint8_t*)0x1b = 0x3f;
    *(uint8_t*)0x1a = 0x80;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint32_t*)0x18 = 0x3f800000;

    // 0x1809f03af: cmp r15, rax
    *(bytes<0>*)<sym> = t473;

    // 0x1809f03e1: and r8d, r9d
    *(bytes<0>*)<sym> = t474;

    // 0x1809f03e7: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t475;
    *(uint8_t*)0x7fff001fedae = t476;
    *(uint8_t*)0x7fff001fedad = t477;
    *(uint8_t*)0x7fff001fedac = t478;
    *(uint8_t*)0x7fff001fedab = t479;
    *(uint8_t*)0x7fff001fedaa = t480;
    *(uint8_t*)0x7fff001feda9 = t481;
    *(uint64_t*)0x7fff001feda8 = v4642;

    // 0x1809f0446: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbc5722e157ce6a3b;

    // 0x1809f044c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4766;

    // 0x1809f0457: mov byte ptr [rbp - 6], r15b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1809f0496: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf61808a5147f778d;

    // 0x1809f049c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4860;

    // 0x1809f04a6: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1809f04e4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaf2dbb8ea7af2b3f;

    // 0x1809f04ea: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4954;

    // 0x1809f04f5: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1809f0525: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xa6;
    *(uint8_t*)0x7fff001fed2e = 0xb5;
    *(uint8_t*)0x7fff001fed2d = 0xfb;
    *(uint8_t*)0x7fff001fed2c = 0xc7;
    *(uint8_t*)0x7fff001fed2b = 0x35;
    *(uint8_t*)0x7fff001fed2a = 0xa4;
    *(uint8_t*)0x7fff001fed29 = 0x12;
    *(uint64_t*)0x7fff001fed28 = v5022;

    // 0x1809f0553: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5086;

    // 0x1809f05d7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5245;

    // 0x1809f05ec: cmp r9, rax
    *(bytes<0>*)<sym> = t482;

    // 0x1809f05f3: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t483;
    *(uint8_t*)0x7fff001fee2e = t483;

    // 0x1809f0630: cmp r11, rax
    *(bytes<0>*)<sym> = t484;

    // 0x1809f0637: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5353;

    // 0x1809f063b: movzx eax, byte ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t485;

    // 0x1809f0643: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t486;
    *(uint8_t*)0x7fff001fee2d = t486;

    // 0x1809f067a: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff027 = t487;
    *(uint8_t*)0x7fff001ff026 = t488;
    *(uint8_t*)0x7fff001ff025 = t489;
    *(uint8_t*)0x7fff001ff024 = t490;
    *(uint8_t*)0x7fff001ff023 = t491;
    *(uint8_t*)0x7fff001ff022 = t492;
    *(uint8_t*)0x7fff001ff021 = t493;
    *(uint64_t*)0x7fff001ff020 = v5367;

    // 0x1809f0692: cmp r10, rax
    *(bytes<0>*)<sym> = t494;

    // 0x1809f0698: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t495;
    *(uint8_t*)0x7fff001fee2f = t495;

    // 0x1809f06ca: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v5515;

    // 0x1809f06f1: mov ecx, r11d
    *(bytes<0>*)<sym> = t503;

    // 0x1809f06f9: movzx ecx, cl
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x1809f06fc: and ecx, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x1809f06ff: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t507;
    *(uint8_t*)0x7fff001fee26 = t508;
    *(uint8_t*)0x7fff001fee25 = t509;
    *(uint8_t*)0x7fff001fee24 = t510;
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
    *(uint64_t*)0x7fff001fee20 = v5601;

    // 0x1809f072a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5656;

    // 0x1809f075c: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5725;

    // 0x1809f07af: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xbf;
    *(uint8_t*)0x7fff001fed56 = 0x5e;
    *(uint8_t*)0x7fff001fed55 = 0xf5;
    *(uint8_t*)0x7fff001fed54 = 0x68;
    *(uint8_t*)0x7fff001fed53 = 0x86;
    *(uint8_t*)0x7fff001fed52 = 0x76;
    *(uint8_t*)0x7fff001fed51 = 0xe6;
    *(uint64_t*)0x7fff001fed50 = v5814;

    // 0x1809f07c3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x8a;
    *(uint8_t*)0x7fff001fed4e = 0xc9;
    *(uint8_t*)0x7fff001fed4d = 0x9a;
    *(uint8_t*)0x7fff001fed4c = 0xc4;
    *(uint8_t*)0x7fff001fed4b = 0x4e;
    *(uint8_t*)0x7fff001fed4a = 0xb8;
    *(uint8_t*)0x7fff001fed49 = 0x11;
    *(uint64_t*)0x7fff001fed48 = v5834;

    // 0x1809f0801: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x8a;
    *(uint8_t*)0x7fff001fed66 = 0xc9;
    *(uint8_t*)0x7fff001fed65 = 0xfa;
    *(uint8_t*)0x7fff001fed64 = 0xc4;
    *(uint8_t*)0x7fff001fed63 = 0x4e;
    *(uint8_t*)0x7fff001fed62 = 0xb8;
    *(uint8_t*)0x7fff001fed61 = 0x15;
    *(uint64_t*)0x7fff001fed60 = v5870;

    // 0x1809f0823: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5987;

    // 0x1809f082e: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t514;
    *(uint8_t*)0x7fff001fed6e = t515;
    *(uint8_t*)0x7fff001fed6d = t516;
    *(uint8_t*)0x7fff001fed6c = t517;
    *(uint8_t*)0x7fff001fed6b = t511;
    *(uint8_t*)0x7fff001fed6a = t512;
    *(uint8_t*)0x7fff001fed69 = t513;
    *(uint64_t*)0x7fff001fed68 = v6005;

    // 0x1809f083c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v6027;

    // 0x1809f0889: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6122;

    // 0x1809f08a6: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f08ae: cmp rdi, r15
    *(bytes<0>*)<sym> = v6096;

    // 0x1809f08c3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t525;
    *(uint8_t*)0x7fff001fedd6 = t526;
    *(uint8_t*)0x7fff001fedd5 = t527;
    *(uint8_t*)0x7fff001fedd4 = t528;
    *(uint8_t*)0x7fff001fedd3 = t529;
    *(uint8_t*)0x7fff001fedd2 = t530;
    *(uint8_t*)0x7fff001fedd1 = t531;
    *(uint64_t*)0x7fff001fedd0 = v6201;

    // 0x1809f08cb: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v6201;

    // 0x1809f08d2: mov qword ptr [rdi + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t532;
    *(uint8_t*)0x7fff001fee7e = t533;
    *(uint8_t*)0x7fff001fee7d = t534;
    *(uint8_t*)0x7fff001fee7c = t535;
    *(uint8_t*)0x7fff001fee7b = t536;
    *(uint8_t*)0x7fff001fee7a = t537;
    *(uint8_t*)0x7fff001fee79 = t538;
    *(uint64_t*)0x7fff001fee78 = v6227;

    // 0x1809f0974: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t539;
    *(uint8_t*)0x7fff001feebe = t540;
    *(uint8_t*)0x7fff001feebd = t541;
    *(uint8_t*)0x7fff001feebc = t542;
    *(uint8_t*)0x7fff001feebb = t543;
    *(uint8_t*)0x7fff001feeba = t544;
    *(uint8_t*)0x7fff001feeb9 = t545;
    *(uint64_t*)0x7fff001feeb8 = v6445;

    // 0x1809f09ed: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t546;
    *(uint8_t*)0x7fff001feec6 = t547;
    *(uint8_t*)0x7fff001feec5 = t548;
    *(uint8_t*)0x7fff001feec4 = t549;
    *(uint8_t*)0x7fff001feec3 = t550;
    *(uint8_t*)0x7fff001feec2 = t551;
    *(uint8_t*)0x7fff001feec1 = t552;
    *(uint64_t*)0x7fff001feec0 = v6611;

    // 0x1809f0a37: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t553;
    *(uint8_t*)0x7fff001fef0e = t554;
    *(uint8_t*)0x7fff001fef0d = t555;
    *(uint8_t*)0x7fff001fef0c = t556;
    *(uint8_t*)0x7fff001fef0b = t557;
    *(uint8_t*)0x7fff001fef0a = t558;
    *(uint8_t*)0x7fff001fef09 = t559;
    *(uint64_t*)0x7fff001fef08 = v6708;

    // 0x1809f0a6d: mov qword ptr [r13 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t560;
    *(uint8_t*)0x7fff001fef3e = t561;
    *(uint8_t*)0x7fff001fef3d = t562;
    *(uint8_t*)0x7fff001fef3c = t563;
    *(uint8_t*)0x7fff001fef3b = t564;
    *(uint8_t*)0x7fff001fef3a = t565;
    *(uint8_t*)0x7fff001fef39 = t566;
    *(uint64_t*)0x7fff001fef38 = v6775;

    // 0x1809f0abe: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t567;
    *(uint8_t*)0x7fff001fef66 = t568;
    *(uint8_t*)0x7fff001fef65 = t569;
    *(uint8_t*)0x7fff001fef64 = t570;
    *(uint8_t*)0x7fff001fef63 = t571;
    *(uint8_t*)0x7fff001fef62 = t572;
    *(uint8_t*)0x7fff001fef61 = t573;
    *(uint64_t*)0x7fff001fef60 = v6853;

    // 0x1809f0af9: cmp rdx, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = v6897;

    // 0x1809f0b77: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7064;

    // 0x1809f0bbe: movzx edx, dl
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x1809f0bc1: and edx, edi
    *(bytes<0>*)<sym> = t576;

    // 0x1809f0bc6: or edx, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1809f0c7a: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
    *(uint64_t*)0x7fff001fefb0 = v7050;

    // 0x1809f0c94: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7410;

    // 0x1809f0c9c: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7418;

    // 0x1809f0d06: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t585;
    *(uint8_t*)0x7fff001fefde = t586;
    *(uint8_t*)0x7fff001fefdd = t587;
    *(uint8_t*)0x7fff001fefdc = t588;
    *(uint8_t*)0x7fff001fefdb = t589;
    *(uint8_t*)0x7fff001fefda = t590;
    *(uint8_t*)0x7fff001fefd9 = t591;
    *(uint64_t*)0x7fff001fefd8 = v7538;

    // 0x1809f0d2c: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7573;

    // 0x1804024af: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1804024b4;

    // 0x1804024bc: call 0x18006d9e4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1804024c1;

    // 0x18006d9e4: push r15
    *(uint8_t*)0x7fff001feff7 = t592;
    *(uint8_t*)0x7fff001feff6 = t593;
    *(uint8_t*)0x7fff001feff5 = t594;
    *(uint8_t*)0x7fff001feff4 = t595;
    *(uint8_t*)0x7fff001feff3 = t596;
    *(uint8_t*)0x7fff001feff2 = t597;
    *(uint8_t*)0x7fff001feff1 = t598;
    *(uint64_t*)0x7fff001feff0 = v7814;

    // 0x18006d9e6: push r14
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v7818;

    // 0x18006d9e8: push r12
    *(uint8_t*)0x7fff001fefe7 = t606;
    *(uint8_t*)0x7fff001fefe6 = t607;
    *(uint8_t*)0x7fff001fefe5 = t608;
    *(uint8_t*)0x7fff001fefe4 = t609;
    *(uint8_t*)0x7fff001fefe3 = t610;
    *(uint8_t*)0x7fff001fefe2 = t611;
    *(uint8_t*)0x7fff001fefe1 = t612;
    *(uint64_t*)0x7fff001fefe0 = v7828;

    // 0x18006d9ea: push rsi
    *(uint8_t*)0x7fff001fefdf = t613;
    *(uint8_t*)0x7fff001fefde = t614;
    *(uint8_t*)0x7fff001fefdd = t615;
    *(uint8_t*)0x7fff001fefdc = t616;
    *(uint8_t*)0x7fff001fefdb = t617;
    *(uint8_t*)0x7fff001fefda = t618;
    *(uint8_t*)0x7fff001fefd9 = t619;
    *(uint64_t*)0x7fff001fefd8 = v7834;

    // 0x18006d9eb: push rdi
    *(uint8_t*)0x7fff001fefd7 = t620;
    *(uint8_t*)0x7fff001fefd6 = t621;
    *(uint8_t*)0x7fff001fefd5 = t622;
    *(uint8_t*)0x7fff001fefd4 = t623;
    *(uint8_t*)0x7fff001fefd3 = t624;
    *(uint8_t*)0x7fff001fefd2 = t625;
    *(uint8_t*)0x7fff001fefd1 = t626;
    *(uint64_t*)0x7fff001fefd0 = v7792;

    // 0x18006d9ec: push rbx
    *(uint8_t*)0x7fff001fefcf = t627;
    *(uint8_t*)0x7fff001fefce = t628;
    *(uint8_t*)0x7fff001fefcd = t629;
    *(uint8_t*)0x7fff001fefcc = t630;
    *(uint8_t*)0x7fff001fefcb = t631;
    *(uint8_t*)0x7fff001fefca = t632;
    *(uint8_t*)0x7fff001fefc9 = t633;
    *(uint64_t*)0x7fff001fefc8 = v7826;

    // 0x18006da60: cmp r8, rbx
    *(bytes<0>*)<sym> = t634;

    // 0x18006daa5: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x6;
    *(uint8_t*)0x7fff001fef99 = 0xda;
    *(uint64_t*)0x7fff001fef98 = 0x18006daa8;

    // 0x21bccab663f9d51f: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t635;
    *(uint8_t*)0xf5b895a062cb6108 = t635;

    // 0x21bccab663f9d521: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t636;
    *(uint8_t*)0xf5b895a062cb6108 = t636;

    // 0x21bccab663f9d523: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t637;
    *(uint8_t*)0xf5b895a062cb6108 = t637;

    // 0x21bccab663f9d525: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t638;
    *(uint8_t*)0xf5b895a062cb6108 = t638;

    // 0x21bccab663f9d527: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t639;
    *(uint8_t*)0xf5b895a062cb6108 = t639;

    // 0x21bccab663f9d529: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t640;
    *(uint8_t*)0xf5b895a062cb6108 = t640;

    // 0x21bccab663f9d52b: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t641;
    *(uint8_t*)0xf5b895a062cb6108 = t641;

    // 0x21bccab663f9d52d: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t642;
    *(uint8_t*)0xf5b895a062cb6108 = t642;

    // 0x21bccab663f9d52f: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t643;
    *(uint8_t*)0xf5b895a062cb6108 = t643;

    // 0x21bccab663f9d531: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t644;
    *(uint8_t*)0xf5b895a062cb6108 = t644;

    // 0x21bccab663f9d533: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t645;
    *(uint8_t*)0xf5b895a062cb6108 = t645;

    // 0x21bccab663f9d535: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t646;
    *(uint8_t*)0xf5b895a062cb6108 = t646;

    // 0x21bccab663f9d537: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t647;
    *(uint8_t*)0xf5b895a062cb6108 = t647;

    // 0x21bccab663f9d539: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t648;
    *(uint8_t*)0xf5b895a062cb6108 = t648;

    // 0x21bccab663f9d53b: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t649;
    *(uint8_t*)0xf5b895a062cb6108 = t649;

    // 0x21bccab663f9d53d: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t650;
    *(uint8_t*)0xf5b895a062cb6108 = t650;

    // 0x21bccab663f9d53f: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t651;
    *(uint8_t*)0xf5b895a062cb6108 = t651;

    // 0x21bccab663f9d541: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t652;
    *(uint8_t*)0xf5b895a062cb6108 = t652;

    // 0x21bccab663f9d543: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t653;
    *(uint8_t*)0xf5b895a062cb6108 = t653;

    // 0x21bccab663f9d545: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t654;
    *(uint8_t*)0xf5b895a062cb6108 = t654;

    // 0x21bccab663f9d547: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t655;
    *(uint8_t*)0xf5b895a062cb6108 = t655;

    // 0x21bccab663f9d549: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t656;
    *(uint8_t*)0xf5b895a062cb6108 = t656;

    // 0x21bccab663f9d54b: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t657;
    *(uint8_t*)0xf5b895a062cb6108 = t657;

    // 0x21bccab663f9d54d: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t658;
    *(uint8_t*)0xf5b895a062cb6108 = t658;

    // 0x21bccab663f9d54f: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t659;
    *(uint8_t*)0xf5b895a062cb6108 = t659;

    // 0x21bccab663f9d551: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t660;
    *(uint8_t*)0xf5b895a062cb6108 = t660;

    // 0x21bccab663f9d553: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t661;
    *(uint8_t*)0xf5b895a062cb6108 = t661;

    // 0x21bccab663f9d555: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t662;
    *(uint8_t*)0xf5b895a062cb6108 = t662;

    // 0x21bccab663f9d557: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t663;
    *(uint8_t*)0xf5b895a062cb6108 = t663;

    // 0x21bccab663f9d559: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t664;
    *(uint8_t*)0xf5b895a062cb6108 = t664;

    // 0x21bccab663f9d55b: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t665;
    *(uint8_t*)0xf5b895a062cb6108 = t665;

    // 0x21bccab663f9d55d: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t666;
    *(uint8_t*)0xf5b895a062cb6108 = t666;

    // 0x21bccab663f9d55f: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t667;
    *(uint8_t*)0xf5b895a062cb6108 = t667;

    // 0x21bccab663f9d561: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t668;
    *(uint8_t*)0xf5b895a062cb6108 = t668;

    // 0x21bccab663f9d563: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t669;
    *(uint8_t*)0xf5b895a062cb6108 = t669;

    // 0x21bccab663f9d565: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t670;
    *(uint8_t*)0xf5b895a062cb6108 = t670;

    // 0x21bccab663f9d567: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t671;
    *(uint8_t*)0xf5b895a062cb6108 = t671;

    // 0x21bccab663f9d569: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t672;
    *(uint8_t*)0xf5b895a062cb6108 = t672;

    // 0x21bccab663f9d56b: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t673;
    *(uint8_t*)0xf5b895a062cb6108 = t673;

    // 0x21bccab663f9d56d: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t674;
    *(uint8_t*)0xf5b895a062cb6108 = t674;

    // 0x21bccab663f9d56f: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t675;
    *(uint8_t*)0xf5b895a062cb6108 = t675;

    // 0x21bccab663f9d571: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t676;
    *(uint8_t*)0xf5b895a062cb6108 = t676;

    // 0x21bccab663f9d573: add byte ptr [rax], al
    *(uint8_t*)0xf5b895a062cb6108 = t677;
    *(uint8_t*)0xf5b895a062cb6108 = t677;
```
