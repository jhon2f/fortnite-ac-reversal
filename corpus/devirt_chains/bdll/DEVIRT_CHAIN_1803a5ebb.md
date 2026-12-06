# Devirtualized pseudocode — chain bdll_1803a5ebb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a5ebb` |
| seed | `0xb5823cf540e1486f` |
| insns_emulated | `10000` |
| expected_insns | `1147` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x44ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1067 |
| raw mem_writes | 18895 |
| stmts after lifting | 19962 |
| constant-only writes before fold | 18905 |
| constant-only writes after fold  | 18905 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 18246 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x44b0
```

## CSE common sub-expressions

```
    t1 = (v2878 - v2891)
    t2 = (v2903 + v2893)
    t3 = (v2918 + v2910)
    t4 = (v3093 - v3089)
    t5 = (v3103 + v3095)
    t6 = (v3457 + v2893)
    t7 = (v3472 + v3464)
    t8 = zext<?>(v3488)
    t9 = zext<?>(v3493)
   t10 = (v3501 >> 0x1c)
   t11 = concat(0x0, ((v3519 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3527)
   t13 = (v3530 << 0x1c)
   t14 = (v3494 | v3532)
   t15 = (v3546 >> 0x38)
   t16 = concat(0x0, ((v3560 == 1) ? 0x1 : 0x0))
   t17 = (v3539 & v3564)
   t18 = (v3081 - v3482)
   t19 = (v3573 + v3566)
   t20 = concat(0x0, (((v3519 == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((v3519 == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3548)))
   t22 = zext<?>(v3605)
   t23 = (v3606 << 0x38)
   t24 = (v3581 + v3608)
   t25 = (v3625 + v3482)
   t26 = (v3629 + v2795)
   t27 = (v3637 + 0xffffffffffffff38)
   t28 = -(v3629)
   t29 = zext<?>(v3672)
   t30 = zext<?>(v3677)
   t31 = concat(0x0, ((v3694 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v3702)
   t33 = (v3711 << 0x1c)
   t34 = (v3678 | v3713)
   t35 = concat(extract<63:8>(v3713), ((v3732 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, (((v3694 == 1) ? 0x1 : 0x0) & ((v3732 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, ((((v3694 == 1) ? 0x1 : 0x0) & ((v3732 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3548)))
   t38 = zext<?>(v3752)
   t39 = (v3753 << 0x38)
   t40 = (v3720 & v3762)
   t41 = (v3764 | v3755)
   t42 = concat(extract<63:8>(v3755), 0x0)
   t43 = (v3089 + v2891)
   t44 = (v2891 - v3771)
   t45 = (v3800 + v3845)
   t46 = (v3105 - v3845)
   t47 = concat(extract<63:8>(v3548), 0x1)
   t48 = zext<?>(v4082)
   t49 = zext<?>(v4085)
   t50 = zext<?>(v4096)
   t51 = zext<?>(v4108)
   t52 = zext<?>(v4117)
   t53 = (v4145 >> 0x16)
   t54 = concat(0x0, ((v4179 == 0) ? 0x1 : 0x0))
   t55 = concat(0x0, (((~(v4192) & ~(v4196)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4200)
   t57 = zext<?>(v4211)
   t58 = zext<?>(v4233)
   t59 = (v4234 << 0x16)
   t60 = (v4118 | v4244)
   t61 = zext<?>(v4258)
   t62 = zext<?>(v4269)
   t63 = zext<?>(v4277)
   t64 = (v4292 >> 0x2c)
   t65 = concat(0x0, (((~(v4310) & ~(v4314)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4325)
   t67 = concat(0x0, ((v4346 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4350)
   t69 = zext<?>(v4358)
   t70 = concat(0x0, ((v4385 == 0) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4391)
   t73 = zext<?>(v4399)
   t74 = zext<?>(v4407)
   t75 = zext<?>(v4423)
   t76 = zext<?>(v4432)
   t77 = (v4433 << 0x2c)
   t78 = (v4251 & v4448)
   t79 = (v4450 | v4441)
   t80 = (v4466 ^ v4464)
   t81 = (v4468 * v4464)
   t82 = (v4479 >> 0x3c)
   t83 = (v4488 >> 0x20)
   t84 = (v4490 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
   t85 = (v4497 ^ v4475)
   t86 = (v4504 * v4464)
   t87 = (v4517 ^ v4515)
   t88 = (v4519 * v4515)
   t89 = (v4530 >> 0x3c)
   t90 = (v4539 >> 0x20)
   t91 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
   t92 = (v4548 ^ v4526)
   t93 = (v4555 * v4515)
   t94 = (v4562 ^ v4511)
   t95 = (v4573 ^ v4566)
   t96 = (v4584 ^ v4582)
   t97 = (v4586 * v4582)
   t98 = (v4597 >> 0x3c)
   t99 = (v4606 >> 0x20)
  t100 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
  t101 = (v4615 ^ v4593)
  t102 = (v4622 * v4582)
  t103 = (v4629 ^ v4511)
  t104 = (v4651 ^ v4633)
  t105 = (v4653 | v4575)
  t106 = concat(0x0, ((v4672 == 1) ? 0x1 : 0x0))
  t107 = (v4678 ^ v4676)
  t108 = (v4680 * v4676)
  t109 = (v4691 >> 0x3c)
  t110 = (v4700 >> 0x20)
  t111 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
  t112 = (v4709 ^ v4687)
  t113 = (v4716 * v4676)
  t114 = (v4723 ^ v4511)
  t115 = concat(0x0, ((v4742 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v4748)
  t117 = (v4068 * v4756)
  t118 = (v4805 + v4813)
  t119 = (v5033 ^ v5029)
  t120 = (v5035 * v5029)
  t121 = (v5046 >> 0x3c)
  t122 = (v5055 >> 0x20)
  t123 = (v5057 >> (zext<64>(extract<7:0>(v5048)) & 0x3f))
  t124 = (v5073 ^ v5071)
  t125 = (v5077 * v5071)
  t126 = (v5088 >> 0x3c)
  t127 = (v5097 >> 0x20)
  t128 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
  t129 = (v5064 ^ v5042)
  t130 = (v5113 * v5029)
  t131 = (v5106 ^ v5084)
  t132 = (v5124 * v5071)
  t133 = (v5131 ^ v5120)
  t134 = (v5142 + v5135)
  t135 = (v5154 ^ v5152)
  t136 = (v5156 * v5152)
  t137 = (v5167 >> 0x3c)
  t138 = (v5176 >> 0x20)
  t139 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
  t140 = (v5185 ^ v5163)
  t141 = (v5192 * v5152)
  t142 = (v5199 ^ v5120)
  t143 = (v5210 ^ v5203)
  t144 = (v5221 ^ v5219)
  t145 = (v5223 * v5219)
  t146 = (v5234 >> 0x3c)
  t147 = (v5243 >> 0x20)
  t148 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
  t149 = (v5252 ^ v5230)
  t150 = (v5259 * v5219)
  t151 = (v5266 ^ v5120)
  t152 = (v5277 ^ v5270)
  t153 = (v5279 | v5212)
  t154 = concat(0x0, ((v5340 == 1) ? 0x1 : 0x0))
  t155 = (v5346 ^ v5344)
  t156 = (v5348 * v5344)
  t157 = (v5359 >> 0x3c)
  t158 = (v5368 >> 0x20)
  t159 = (v5370 >> (zext<64>(extract<7:0>(v5361)) & 0x3f))
  t160 = (v5377 ^ v5355)
  t161 = (v5384 * v5344)
  t162 = (v5391 ^ v5120)
  t163 = concat(0x0, ((v5410 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v5416)
  t165 = (v5144 * v5424)
  t166 = (v5569 - v5543)
  t167 = (v5579 + v5543)
  t168 = (v5920 - v5912)
  t169 = (v5972 + v5922)
  t170 = -(v6146)
  t171 = (v6156 - v6144)
  t172 = (v6336 - v5912)
  t173 = (v6351 - v6179)
  t174 = (v6367 + v6359)
  t175 = (v6383 - v6381)
  t176 = (v4457 ^ v6393)
  t177 = (v6395 * v6393)
  t178 = (v6406 >> 0x3c)
  t179 = (v6415 >> 0x20)
  t180 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
  t181 = (v6431 + v6385)
  t182 = (v6424 ^ v6402)
  t183 = (v6441 * v6393)
  t184 = (v6448 ^ v4511)
  t185 = (v6148 - v6179)
  t186 = (v6520 + v6512)
  t187 = (v6144 + v3249)
  t188 = (v6530 + v6381)
  t189 = (v6554 + v6546)
  t190 = (v6522 + v6452)
  t191 = zext<?>(v6801)
  t192 = zext<?>(v6812)
  t193 = concat(0x0, (((~(v6838) & ~(v6842)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6846)
  t195 = zext<?>(v6849)
  t196 = zext<?>(v6858)
  t197 = zext<?>(v6867)
  t198 = (v6859 << 0x16)
  t199 = (v6813 | v6875)
  t200 = concat(0x0, ((v6910 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6914)
  t202 = concat(0x0, (((~(v6931) & ~(v6935)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6956)
  t204 = zext<?>(v6964)
  t205 = zext<?>(v6973)
  t206 = (v6882 & v6982)
  t207 = (v6974 << 0x2c)
  t208 = (v6984 | v6991)
  t209 = (v7088 - v7095)
  t210 = (v7105 + v7097)
  t211 = (v7121 * v7095)
  t212 = (v7125 - v7117)
  t213 = (v7117 + v7095)
  t214 = -(v7145)
  t215 = (v7161 - v7123)
  t216 = (v7193 - v7189)
  t217 = (v7153 - v7189)
  t218 = (v7171 + v7189)
  t219 = -(v7257)
  t220 = (v7273 * v7257)
  t221 = (v7275 - v7269)
  t222 = (v7291 + v7257)
  t223 = -(v7291)
  t224 = (v7590 - v7257)
  t225 = (v7592 + v3327)
  t226 = (v7580 + v7618)
  t227 = (v7608 - v7618)
  t228 = (v7582 - v7618)
  t229 = (v7751 + v7743)
  t230 = (v7763 * v5417)
  t231 = (v7769 + v7765)
  t232 = (v7765 - v7781)
  t233 = (v7804 + v7796)
  t234 = (v7837 + v7829)
  t235 = (v7829 - v7849)
  t236 = (v7872 + v7864)
  t237 = (v7896 + v7888)
  t238 = (v6998 - v7915)
  t239 = -(v7988)
  t240 = (v8105 - v8113)
  t241 = (v8195 | v8197)
  t242 = (v8206 * v8197)
  t243 = (v8402 - v8395)
  t244 = (v8412 + v8404)
  t245 = (v8428 + v8422)
  t246 = (v8208 + v2805)
  t247 = (v8641 + v7781)
  t248 = (v8657 + v7849)
  t249 = (v8681 + v6587)
  t250 = (v8697 + v8689)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2247)
  t308 = extract<55:48>(v2247)
  t309 = extract<47:40>(v2247)
  t310 = extract<39:32>(v2247)
  t311 = extract<31:24>(v2247)
  t312 = extract<23:16>(v2247)
  t313 = extract<15:8>(v2247)
  t314 = extract<63:56>(v2058)
  t315 = extract<55:48>(v2058)
  t316 = extract<47:40>(v2058)
  t317 = extract<39:32>(v2058)
  t318 = extract<31:24>(v2058)
  t319 = extract<23:16>(v2058)
  t320 = extract<15:8>(v2058)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2878)
  t336 = extract<55:48>(v2878)
  t337 = extract<47:40>(v2878)
  t338 = extract<39:32>(v2878)
  t339 = extract<31:24>(v2878)
  t340 = extract<23:16>(v2878)
  t341 = extract<15:8>(v2878)
  t342 = extract<63:56>(v3262)
  t343 = extract<55:48>(v3262)
  t344 = extract<47:40>(v3262)
  t345 = extract<39:32>(v3262)
  t346 = extract<31:24>(v3262)
  t347 = extract<23:16>(v3262)
  t348 = extract<15:8>(v3262)
  t349 = extract<63:56>(v3275)
  t350 = extract<55:48>(v3275)
  t351 = extract<47:40>(v3275)
  t352 = extract<39:32>(v3275)
  t353 = extract<31:24>(v3275)
  t354 = extract<23:16>(v3275)
  t355 = extract<15:8>(v3275)
  t356 = extract<63:56>(v3288)
  t357 = extract<55:48>(v3288)
  t358 = extract<47:40>(v3288)
  t359 = extract<39:32>(v3288)
  t360 = extract<31:24>(v3288)
  t361 = extract<23:16>(v3288)
  t362 = extract<15:8>(v3288)
  t363 = extract<63:56>(v3301)
  t364 = extract<55:48>(v3301)
  t365 = extract<47:40>(v3301)
  t366 = extract<39:32>(v3301)
  t367 = extract<31:24>(v3301)
  t368 = extract<23:16>(v3301)
  t369 = extract<15:8>(v3301)
  t370 = extract<63:56>(v3314)
  t371 = extract<55:48>(v3314)
  t372 = extract<47:40>(v3314)
  t373 = extract<39:32>(v3314)
  t374 = extract<31:24>(v3314)
  t375 = extract<23:16>(v3314)
  t376 = extract<15:8>(v3314)
  t377 = extract<63:56>(v3327)
  t378 = extract<55:48>(v3327)
  t379 = extract<47:40>(v3327)
  t380 = extract<39:32>(v3327)
  t381 = extract<31:24>(v3327)
  t382 = extract<23:16>(v3327)
  t383 = extract<15:8>(v3327)
  t384 = extract<63:56>(v3340)
  t385 = extract<55:48>(v3340)
  t386 = extract<47:40>(v3340)
  t387 = extract<39:32>(v3340)
  t388 = extract<31:24>(v3340)
  t389 = extract<23:16>(v3340)
  t390 = extract<15:8>(v3340)
  t391 = extract<63:56>(v3379)
  t392 = extract<55:48>(v3379)
  t393 = extract<47:40>(v3379)
  t394 = extract<39:32>(v3379)
  t395 = extract<31:24>(v3379)
  t396 = extract<23:16>(v3379)
  t397 = extract<15:8>(v3379)
  t398 = extract<31:0>((0x20 + v3486))
  t399 = (v3488 & 0xfffffff)
  t400 = (v3493 - 0x20)
  t401 = extract<31:0>((v3525 + v3503))
  t402 = (v3527 & 0xfffffff)
  t403 = ((((v3519 == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3548))
  t404 = zext<?>(v3604)
  t405 = extract<31:0>((0x18 + v3486))
  t406 = (v3672 & 0xfffffff)
  t407 = (v3677 - 0x18)
  t408 = (extract<31:0>(v3503) + extract<31:0>(v3700))
  t409 = (v3702 & 0xfffffff)
  t410 = ((((v3694 == 1) ? 0x1 : 0x0) & ((v3732 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3548))
  t411 = zext<?>(v3751)
  t412 = extract<31:0>(v4080)
  t413 = -(v4082)
  t414 = (v4085 & 0x3fffff)
  t415 = -(extract<31:0>(v4080))
  t416 = (v4108 & 0x3fffff)
  t417 = extract<31:24>(v4096)
  t418 = extract<23:16>(v4096)
  t419 = extract<15:8>(v4096)
  t420 = extract<7:0>(v4096)
  t421 = (v4096 - v4117)
  t422 = (extract<31:0>(v4156) + extract<31:0>(v4181))
  t423 = -(v4200)
  t424 = extract<63:56>(v4201)
  t425 = extract<55:48>(v4201)
  t426 = extract<47:40>(v4201)
  t427 = extract<39:32>(v4201)
  t428 = extract<31:24>(v4200)
  t429 = extract<23:16>(v4200)
  t430 = extract<15:8>(v4200)
  t431 = (v4211 + extract<31:0>(v4198))
  t432 = (v4258 & 0x3fffff)
  t433 = (v4233 & 0x3fffff)
  t434 = (v4269 - v4277)
  t435 = extract<31:24>(v4269)
  t436 = extract<23:16>(v4269)
  t437 = extract<15:8>(v4269)
  t438 = extract<7:0>(v4269)
  t439 = extract<31:0>(v4198)
  t440 = (v4325 & 0x3fffff)
  t441 = (extract<31:0>(v4348) & extract<31:0>(v4198))
  t442 = (v4350 | extract<31:0>(v4323))
  t443 = (extract<31:0>(v4389) & extract<31:0>(v4181))
  t444 = (v4391 | extract<31:0>(v4387))
  t445 = (v4399 + extract<31:0>(v4294))
  t446 = extract<31:24>(v4407)
  t447 = extract<23:16>(v4407)
  t448 = extract<15:8>(v4407)
  t449 = extract<7:0>(v4407)
  t450 = -(v4407)
  t451 = (v4423 + v4358)
  t452 = extract<63:56>(v4511)
  t453 = extract<55:48>(v4511)
  t454 = extract<47:40>(v4511)
  t455 = extract<39:32>(v4511)
  t456 = extract<31:24>(v4511)
  t457 = extract<23:16>(v4511)
  t458 = extract<15:8>(v4511)
  t459 = (v4727 - v4734)
  t460 = (extract<31:0>(v4746) & extract<31:0>(v4674))
  t461 = extract<63:56>(v4749)
  t462 = extract<55:48>(v4749)
  t463 = extract<47:40>(v4749)
  t464 = extract<39:32>(v4749)
  t465 = extract<31:24>(v4748)
  t466 = extract<23:16>(v4748)
  t467 = extract<15:8>(v4748)
  t468 = (v5395 - v5402)
  t469 = (extract<31:0>(v5414) & extract<31:0>(v5342))
  t470 = extract<63:56>(v5417)
  t471 = extract<55:48>(v5417)
  t472 = extract<47:40>(v5417)
  t473 = extract<39:32>(v5417)
  t474 = extract<31:24>(v5416)
  t475 = extract<23:16>(v5416)
  t476 = extract<15:8>(v5416)
  t477 = extract<63:56>(v6452)
  t478 = extract<55:48>(v6452)
  t479 = extract<47:40>(v6452)
  t480 = extract<39:32>(v6452)
  t481 = extract<31:24>(v6452)
  t482 = extract<23:16>(v6452)
  t483 = extract<15:8>(v6452)
  t484 = extract<63:56>(v6587)
  t485 = extract<55:48>(v6587)
  t486 = extract<47:40>(v6587)
  t487 = extract<39:32>(v6587)
  t488 = extract<31:24>(v6587)
  t489 = extract<23:16>(v6587)
  t490 = extract<15:8>(v6587)
  t491 = extract<63:56>(v6698)
  t492 = extract<55:48>(v6698)
  t493 = extract<47:40>(v6698)
  t494 = extract<39:32>(v6698)
  t495 = extract<31:24>(v6698)
  t496 = extract<23:16>(v6698)
  t497 = extract<15:8>(v6698)
  t498 = -(extract<31:0>(v3327))
  t499 = (v6801 & 0x3fffff)
  t500 = (v4096 - v6812)
  t501 = extract<31:0>(v6844)
  t502 = (v6849 + extract<31:0>(v6844))
  t503 = (0x3fffff & v6858)
  t504 = (v6846 & 0x3fffff)
  t505 = (extract<31:0>(v6912) & extract<31:0>(v6844))
  t506 = (v4269 - v6867)
  t507 = (extract<31:0>(v6937) | v6914)
  t508 = (v6964 + v6956)
  t509 = extract<63:56>(v7490)
  t510 = extract<55:48>(v7490)
  t511 = extract<47:40>(v7490)
  t512 = extract<39:32>(v7490)
  t513 = extract<31:24>(v7490)
  t514 = extract<23:16>(v7490)
  t515 = extract<15:8>(v7490)
  t516 = extract<63:56>(v7503)
  t517 = extract<55:48>(v7503)
  t518 = extract<47:40>(v7503)
  t519 = extract<39:32>(v7503)
  t520 = extract<31:24>(v7503)
  t521 = extract<23:16>(v7503)
  t522 = extract<15:8>(v7503)
  t523 = extract<63:56>(v7249)
  t524 = extract<55:48>(v7249)
  t525 = extract<47:40>(v7249)
  t526 = extract<39:32>(v7249)
  t527 = extract<31:24>(v7249)
  t528 = extract<23:16>(v7249)
  t529 = extract<15:8>(v7249)
  t530 = extract<63:56>(v7674)
  t531 = extract<55:48>(v7674)
  t532 = extract<47:40>(v7674)
  t533 = extract<39:32>(v7674)
  t534 = extract<31:24>(v7674)
  t535 = extract<23:16>(v7674)
  t536 = extract<15:8>(v7674)
  t537 = extract<63:56>(v7781)
  t538 = extract<55:48>(v7781)
  t539 = extract<47:40>(v7781)
  t540 = extract<39:32>(v7781)
  t541 = extract<31:24>(v7781)
  t542 = extract<23:16>(v7781)
  t543 = extract<15:8>(v7781)
  t544 = extract<63:56>(v7849)
  t545 = extract<55:48>(v7849)
  t546 = extract<47:40>(v7849)
  t547 = extract<39:32>(v7849)
  t548 = extract<31:24>(v7849)
  t549 = extract<23:16>(v7849)
  t550 = extract<15:8>(v7849)
  t551 = extract<63:56>(v8002)
  t552 = extract<55:48>(v8002)
  t553 = extract<47:40>(v8002)
  t554 = extract<39:32>(v8002)
  t555 = extract<31:24>(v8002)
  t556 = extract<23:16>(v8002)
  t557 = extract<15:8>(v8002)
  t558 = extract<63:56>(v8436)
  t559 = extract<55:48>(v8436)
  t560 = extract<47:40>(v8436)
  t561 = extract<39:32>(v8436)
  t562 = extract<31:24>(v8436)
  t563 = extract<23:16>(v8436)
  t564 = extract<15:8>(v8436)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bdf319: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807a24c3: mov rbp, rsp
    rbp = v2783;

    // 0x1807a24cd: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x1807a24d9: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2744;

    // 0x1807a2519: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x1807a252c: sub r10, rdi
    r10 = t1;

    // 0x1807a253c: add rax, r10
    rax = t2;

    // 0x1807a2549: add rsi, rax
    rsi = t3;

    // 0x1807a257d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1807a2593: mov rdx, rdi
    rdx = v2891;

    // 0x1807a25a1: mov rax, r9
    rax = v2876;

    // 0x1807a25a8: imul rbx, r9
    rbx = v3037;

    // 0x1807a25b9: mov r8, rdx
    r8 = v3058;

    // 0x1807a25c0: mov r11, rdi
    r11 = v2891;

    // 0x1807a25c6: imul rsi, r9
    rsi = v2920;

    // 0x1807a25ca: mov r9, r11
    r9 = v3081;

    // 0x1807a25cd: sub r9, rsi
    r9 = t4;

    // 0x1807a25d0: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2247;

    // 0x1807a25d8: add r15, r9
    r15 = t5;

    // 0x1807a25db: imul r14, rax
    r14 = v2955;

    // 0x1807a2626: imul r13, rdx
    r13 = v3188;

    // 0x1807a264a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807a2655: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807a265e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1807a2667: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1807a2673: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1807a2682: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1807a2691: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1807a269d: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1807a26bb: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807a26ca: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1807a26e8: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1807a2706: mov r12, rdx
    r12 = v3236;

    // 0x1807a271f: add rax, r10
    rax = t6;

    // 0x1807a272c: add r14, rax
    r14 = t7;

    // 0x1807a272f: imul r14, qword ptr [rbp - 8]
    r14 = v3474;

    // 0x1807a2734: mov r8, qword ptr [rbp - 0x10]
    r8 = v2878;

    // 0x1807a2738: lea r13d, [r8 + 0x20]
    r13 = t8;

    // 0x1807a2741: and r13d, eax
    r13 = t9;

    // 0x1807a2744: mov r10, r8
    r10 = v3486;

    // 0x1807a2747: shr r10, 0x1c
    r10 = t10;

    // 0x1807a2751: setb al
    rax = t11;

    // 0x1807a2754: lea ecx, [rax + r10]
    rcx = t12;

    // 0x1807a2758: mov rbx, rcx
    rbx = v3528;

    // 0x1807a275b: shl rbx, 0x1c
    rbx = t13;

    // 0x1807a275f: or r13, rbx
    r13 = t14;

    // 0x1807a2762: mov rbx, r8
    rbx = v3486;

    // 0x1807a2765: shr rbx, 0x38
    rbx = t15;

    // 0x1807a276f: sete dl
    rdx = t16;

    // 0x1807a277c: and r13, rcx
    r13 = t17;

    // 0x1807a277f: sub r11, r14
    r11 = t18;

    // 0x1807a2782: add r11, r13
    r11 = t19;

    // 0x1807a2785: and al, dl
    rax = t20;

    // 0x1807a2787: add al, bl
    rax = t21;

    // 0x1807a2789: movzx eax, al
    rax = t22;

    // 0x1807a278c: shl rax, 0x38
    rax = t23;

    // 0x1807a2790: add r11, rax
    r11 = t24;

    // 0x1807a2793: mov r13, qword ptr [rbp - 0x18]
    r13 = v3148;

    // 0x1807a2797: imul r11, r13
    r11 = v3615;

    // 0x1807a279b: add r11, r14
    r11 = t25;

    // 0x1807a279e: lea rax, [r11 + rbp]
    rax = t26;

    // 0x1807a27a2: add rax, -0xc8
    rax = t27;

    // 0x1807a27a8: neg r11
    r11 = t28;

    // 0x1807a27ba: lea edx, [r8 + 0x18]
    rdx = t29;

    // 0x1807a27c4: and edx, r14d
    rdx = t30;

    // 0x1807a27cc: setb al
    rax = t31;

    // 0x1807a27cf: add r10d, eax
    r10 = t32;

    // 0x1807a27d2: mov rcx, r10
    rcx = v3703;

    // 0x1807a27d5: shl rcx, 0x1c
    rcx = t33;

    // 0x1807a27d9: or rdx, rcx
    rdx = t34;

    // 0x1807a27e3: sete cl
    rcx = t35;

    // 0x1807a27e6: and al, cl
    rax = t36;

    // 0x1807a27e8: add al, bl
    rax = t37;

    // 0x1807a27ea: movzx eax, al
    rax = t38;

    // 0x1807a27ed: shl rax, 0x38
    rax = t39;

    // 0x1807a27fb: and rdx, r11
    rdx = t40;

    // 0x1807a27fe: or rdx, rax
    rdx = t41;

    // 0x1807a2801: mov rcx, r12
    rcx = v3440;

    // 0x1807a2808: mov al, byte ptr [rbp - 0x70]
    rax = t42;

    // 0x1807a280b: or al, cl
    rax = t42;

    // 0x1807a280d: add rsi, rdi
    rsi = t43;

    // 0x1807a2810: sub rdi, rdx
    rdi = t44;

    // 0x1807a2822: mov rax, qword ptr [rbp - 0x20]
    rax = v3442;

    // 0x1807a2826: add r9, rax
    r9 = v3095;

    // 0x1807a2829: imul r9, r13
    r9 = v3837;

    // 0x1807a282d: add rsi, r9
    rsi = t45;

    // 0x1807a2830: sub r15, r9
    r15 = t46;

    // 0x1807a283b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2984;

    // 0x1807a2842: mov r15, qword ptr [rbp - 0x28]
    r15 = v2965;

    // 0x1807a2849: lea r10, [r15 + rax]
    r10 = v3875;

    // 0x1807a284d: imul r10, qword ptr [rbp - 8]
    r10 = v3883;

    // 0x1807a285e: mov rsi, r8
    rsi = v3869;

    // 0x1807a286e: mov rdx, rsi
    rdx = v3926;

    // 0x1807a2875: or rax, rdx
    rax = v3893;

    // 0x1807a2878: mov rdx, r8
    rdx = v3869;

    // 0x1807a2885: sete bl
    rbx = t47;

    // 0x1807a2892: add r15, rax
    r15 = v3983;

    // 0x1807a289c: add r15, rax
    r15 = v3998;

    // 0x1807a28ad: mov rax, qword ptr [rbp - 0x98]
    rax = v2805;

    // 0x1807a28d0: imul r15, r13
    r15 = v4015;

    // 0x1807a28d4: mov rax, qword ptr [rbp - 0x48]
    rax = v3327;

    // 0x1807a28d8: mov esi, eax
    rsi = t48;

    // 0x1807a28da: neg esi
    rsi = t49;

    // 0x1807a28e1: and esi, ecx
    rsi = t50;

    // 0x1807a28e3: mov ebx, esi
    rbx = t50;

    // 0x1807a28e8: sub r13d, eax
    r13 = t51;

    // 0x1807a28eb: and r13d, ecx
    r13 = t52;

    // 0x1807a28ee: mov rcx, r8
    rcx = v3869;

    // 0x1807a28f9: mov rsi, rax
    rsi = v4080;

    // 0x1807a28fc: mov r11, rax
    r11 = v4080;

    // 0x1807a28ff: shr rsi, 0x16
    rsi = t53;

    // 0x1807a2903: mov r9, rsi
    r9 = v4149;

    // 0x1807a2908: mov eax, ebx
    rax = t50;

    // 0x1807a2912: setne dil
    rdi = t54;

    // 0x1807a291b: seta bl
    rbx = t55;

    // 0x1807a291e: add r9d, edi
    r9 = t56;

    // 0x1807a2923: sub esi, r9d
    rsi = t57;

    // 0x1807a2926: mov rax, r9
    rax = v4201;

    // 0x1807a2930: add esi, ebx
    rsi = t58;

    // 0x1807a2932: mov r9d, esi
    r9 = t58;

    // 0x1807a2935: shl rsi, 0x16
    rsi = t59;

    // 0x1807a2939: or r13, rsi
    r13 = t60;

    // 0x1807a293c: neg eax
    rax = t61;

    // 0x1807a2943: and eax, esi
    rax = t62;

    // 0x1807a2945: and r9d, esi
    r9 = t63;

    // 0x1807a294c: mov rsi, r11
    rsi = v4147;

    // 0x1807a294f: shr rsi, 0x2c
    rsi = t64;

    // 0x1807a295f: seta r11b
    r11 = t65;

    // 0x1807a2963: add ecx, ebx
    rcx = t66;

    // 0x1807a296e: sete r9b
    r9 = t67;

    // 0x1807a2972: and r9d, ebx
    r9 = t68;

    // 0x1807a2975: or r9d, r11d
    r9 = t69;

    // 0x1807a297e: setne cl
    rcx = t70;

    // 0x1807a2981: sete dl
    rdx = t71;

    // 0x1807a2984: and edx, edi
    rdx = t72;

    // 0x1807a2986: or edx, ecx
    rdx = t73;

    // 0x1807a2988: add edx, esi
    rdx = t74;

    // 0x1807a2990: sub r8d, edx
    r8 = t75;

    // 0x1807a2993: add r8d, r9d
    r8 = t76;

    // 0x1807a2996: shl r8, 0x2c
    r8 = t77;

    // 0x1807a29a4: and r13, rax
    r13 = t78;

    // 0x1807a29a7: or r13, r8
    r13 = t79;

    // 0x1807a29b4: mov rsi, r13
    rsi = v4457;

    // 0x1807a29b7: xor rsi, rax
    rsi = t80;

    // 0x1807a29ba: imul rsi, rax
    rsi = t81;

    // 0x1807a29be: mov rcx, rsi
    rcx = v4475;

    // 0x1807a29c1: shr rcx, 0x3c
    rcx = t82;

    // 0x1807a29c5: mov rdx, rsi
    rdx = v4475;

    // 0x1807a29c8: shr rdx, 0x20
    rdx = t83;

    // 0x1807a29cc: shr rdx, cl
    rdx = t84;

    // 0x1807a29cf: xor rdx, rsi
    rdx = t85;

    // 0x1807a29d2: imul rdx, rax
    rdx = t86;

    // 0x1807a29e0: mov rsi, r13
    rsi = v4457;

    // 0x1807a29e3: xor rsi, rax
    rsi = t87;

    // 0x1807a29e6: imul rsi, rax
    rsi = t88;

    // 0x1807a29ea: mov rcx, rsi
    rcx = v4526;

    // 0x1807a29ed: shr rcx, 0x3c
    rcx = t89;

    // 0x1807a29f1: mov r8, rsi
    r8 = v4526;

    // 0x1807a29f4: shr r8, 0x20
    r8 = t90;

    // 0x1807a29f8: shr r8, cl
    r8 = t91;

    // 0x1807a29fb: xor r8, rsi
    r8 = t92;

    // 0x1807a29fe: imul r8, rax
    r8 = t93;

    // 0x1807a2a02: xor r8, rdx
    r8 = t94;

    // 0x1807a2a0f: xor rsi, r8
    rsi = t95;

    // 0x1807a2a1c: mov r8, r13
    r8 = v4457;

    // 0x1807a2a1f: xor r8, rax
    r8 = t96;

    // 0x1807a2a22: imul r8, rax
    r8 = t97;

    // 0x1807a2a26: mov rcx, r8
    rcx = v4593;

    // 0x1807a2a29: shr rcx, 0x3c
    rcx = t98;

    // 0x1807a2a2d: mov r9, r8
    r9 = v4593;

    // 0x1807a2a30: shr r9, 0x20
    r9 = t99;

    // 0x1807a2a34: shr r9, cl
    r9 = t100;

    // 0x1807a2a37: xor r9, r8
    r9 = t101;

    // 0x1807a2a3a: imul r9, rax
    r9 = t102;

    // 0x1807a2a3e: xor r9, rdx
    r9 = t103;

    // 0x1807a2a52: xor rcx, r9
    rcx = t104;

    // 0x1807a2a57: or rcx, rsi
    rcx = t105;

    // 0x1807a2a5a: sete al
    rax = t106;

    // 0x1807a2a67: mov r8, r13
    r8 = v4457;

    // 0x1807a2a6a: xor r8, rsi
    r8 = t107;

    // 0x1807a2a6d: imul r8, rsi
    r8 = t108;

    // 0x1807a2a71: mov rcx, r8
    rcx = v4687;

    // 0x1807a2a74: shr rcx, 0x3c
    rcx = t109;

    // 0x1807a2a78: mov r9, r8
    r9 = v4687;

    // 0x1807a2a7b: shr r9, 0x20
    r9 = t110;

    // 0x1807a2a7f: shr r9, cl
    r9 = t111;

    // 0x1807a2a82: xor r9, r8
    r9 = t112;

    // 0x1807a2a85: imul r9, rsi
    r9 = t113;

    // 0x1807a2a89: xor r9, rdx
    r9 = t114;

    // 0x1807a2a9e: sete cl
    rcx = t115;

    // 0x1807a2aa1: and ecx, eax
    rcx = t116;

    // 0x1807a2aa3: mov rdx, rcx
    rdx = v4749;

    // 0x1807a2aaa: mov rax, qword ptr [rbp - 0x98]
    rax = v2805;

    // 0x1807a2acb: imul r14, rdx
    r14 = t117;

    // 0x1807a2acf: add rcx, r14
    rcx = t118;

    // 0x1807a2ad6: add r10, r15
    r10 = v4076;

    // 0x1807a2ad9: mov r8, qword ptr [rbp - 0x38]
    r8 = v3440;

    // 0x1807a2aef: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2818;

    // 0x1807a2af6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3018;

    // 0x1807a2b0a: mov rcx, rax
    rcx = v4872;

    // 0x1807a2b0d: imul rcx, qword ptr [rbp - 8]
    rcx = v4880;

    // 0x1807a2b3f: mov r14, qword ptr [rbp - 0x18]
    r14 = v3148;

    // 0x1807a2b43: imul rsi, r14
    rsi = v4913;

    // 0x1807a2b51: add rdi, rax
    rdi = v4959;

    // 0x1807a2b63: mov rax, qword ptr [rbp - 0x10]
    rax = v3822;

    // 0x1807a2b6a: mov r11, rax
    r11 = v5009;

    // 0x1807a2b7e: mov r9, qword ptr [rbp - 0x58]
    r9 = v3275;

    // 0x1807a2b82: mov rsi, r9
    rsi = v5031;

    // 0x1807a2b85: xor rsi, rdx
    rsi = t119;

    // 0x1807a2b88: imul rsi, rdx
    rsi = t120;

    // 0x1807a2b8c: mov rcx, rsi
    rcx = v5042;

    // 0x1807a2b8f: shr rcx, 0x3c
    rcx = t121;

    // 0x1807a2b93: mov rax, rsi
    rax = v5042;

    // 0x1807a2b96: shr rax, 0x20
    rax = t122;

    // 0x1807a2b9a: shr rax, cl
    rax = t123;

    // 0x1807a2ba7: mov r8, r9
    r8 = v5031;

    // 0x1807a2baa: mov r12, r9
    r12 = v5031;

    // 0x1807a2bad: xor r8, rdi
    r8 = t124;

    // 0x1807a2bb0: imul r8, rdi
    r8 = t125;

    // 0x1807a2bb4: mov rcx, r8
    rcx = v5084;

    // 0x1807a2bb7: shr rcx, 0x3c
    rcx = t126;

    // 0x1807a2bbb: mov r9, r8
    r9 = v5084;

    // 0x1807a2bbe: shr r9, 0x20
    r9 = t127;

    // 0x1807a2bc2: shr r9, cl
    r9 = t128;

    // 0x1807a2bc5: xor rax, rsi
    rax = t129;

    // 0x1807a2bc8: imul rax, rdx
    rax = t130;

    // 0x1807a2bcc: xor r9, r8
    r9 = t131;

    // 0x1807a2bcf: imul r9, rdi
    r9 = t132;

    // 0x1807a2bd3: xor r9, rax
    r9 = t133;

    // 0x1807a2be0: add r15, r9
    r15 = t134;

    // 0x1807a2bed: mov rsi, r12
    rsi = v5075;

    // 0x1807a2bf0: xor rsi, rdx
    rsi = t135;

    // 0x1807a2bf3: imul rsi, rdx
    rsi = t136;

    // 0x1807a2bf7: mov rcx, rsi
    rcx = v5163;

    // 0x1807a2bfa: shr rcx, 0x3c
    rcx = t137;

    // 0x1807a2bfe: mov rdi, rsi
    rdi = v5163;

    // 0x1807a2c01: shr rdi, 0x20
    rdi = t138;

    // 0x1807a2c05: shr rdi, cl
    rdi = t139;

    // 0x1807a2c08: xor rdi, rsi
    rdi = t140;

    // 0x1807a2c0b: imul rdi, rdx
    rdi = t141;

    // 0x1807a2c0f: xor rdi, rax
    rdi = t142;

    // 0x1807a2c1c: xor rsi, rdi
    rsi = t143;

    // 0x1807a2c29: mov rdi, r12
    rdi = v5075;

    // 0x1807a2c2c: xor rdi, rdx
    rdi = t144;

    // 0x1807a2c2f: imul rdi, rdx
    rdi = t145;

    // 0x1807a2c33: mov rcx, rdi
    rcx = v5230;

    // 0x1807a2c36: shr rcx, 0x3c
    rcx = t146;

    // 0x1807a2c3a: mov r8, rdi
    r8 = v5230;

    // 0x1807a2c3d: shr r8, 0x20
    r8 = t147;

    // 0x1807a2c41: shr r8, cl
    r8 = t148;

    // 0x1807a2c44: xor r8, rdi
    r8 = t149;

    // 0x1807a2c47: imul r8, rdx
    r8 = t150;

    // 0x1807a2c4b: xor r8, rax
    r8 = t151;

    // 0x1807a2c58: xor rcx, r8
    rcx = t152;

    // 0x1807a2c5f: sub r11, r10
    r11 = v5016;

    // 0x1807a2c66: add r11, r10
    r11 = v4847;

    // 0x1807a2c72: or rcx, rsi
    rcx = t153;

    // 0x1807a2c75: sete dl
    rdx = t154;

    // 0x1807a2c82: mov rdi, r12
    rdi = v5075;

    // 0x1807a2c85: xor rdi, rsi
    rdi = t155;

    // 0x1807a2c88: imul rdi, rsi
    rdi = t156;

    // 0x1807a2c8c: mov rcx, rdi
    rcx = v5355;

    // 0x1807a2c8f: shr rcx, 0x3c
    rcx = t157;

    // 0x1807a2c93: mov r8, rdi
    r8 = v5355;

    // 0x1807a2c96: shr r8, 0x20
    r8 = t158;

    // 0x1807a2c9a: shr r8, cl
    r8 = t159;

    // 0x1807a2c9d: xor r8, rdi
    r8 = t160;

    // 0x1807a2ca0: imul r8, rsi
    r8 = t161;

    // 0x1807a2ca4: xor r8, rax
    r8 = t162;

    // 0x1807a2cb9: sete al
    rax = t163;

    // 0x1807a2cbc: and eax, edx
    rax = t164;

    // 0x1807a2cbe: mov r10, rax
    r10 = v5417;

    // 0x1807a2ccf: mov r9, qword ptr [rbp - 0x20]
    r9 = v3442;

    // 0x1807a2cd3: mov rdx, r9
    rdx = v5439;

    // 0x1807a2cd6: xor rdx, rax
    rdx = v5437;

    // 0x1807a2cdd: mov rcx, rdx
    rcx = v5450;

    // 0x1807a2ce4: mov r8, rdx
    r8 = v5450;

    // 0x1807a2cf8: mov rdi, r9
    rdi = v5439;

    // 0x1807a2cfb: mov r11, r9
    r11 = v5439;

    // 0x1807a2cfe: xor rdi, rsi
    rdi = v5479;

    // 0x1807a2d05: mov rcx, rdi
    rcx = v5492;

    // 0x1807a2d0c: mov r9, rdi
    r9 = v5492;

    // 0x1807a2d24: imul r15, r10
    r15 = t165;

    // 0x1807a2d2a: mov rsi, qword ptr [rbp - 8]
    rsi = v2876;

    // 0x1807a2d3e: sub rbx, r15
    rbx = t166;

    // 0x1807a2d41: imul rbx, rax
    rbx = v5571;

    // 0x1807a2d6b: mov rdi, r11
    rdi = v5483;

    // 0x1807a2d6e: xor rdi, rdx
    rdi = v5619;

    // 0x1807a2d75: mov rcx, rdi
    rcx = v5630;

    // 0x1807a2d7c: mov r9, rdi
    r9 = v5630;

    // 0x1807a2db9: mov rdi, r11
    rdi = v5483;

    // 0x1807a2dbc: xor rdi, rdx
    rdi = v5715;

    // 0x1807a2dc3: mov rcx, rdi
    rcx = v5726;

    // 0x1807a2dca: mov r9, rdi
    r9 = v5726;

    // 0x1807a2dd1: shr r9, cl
    r9 = v5741;

    // 0x1807a2ddb: mov rdi, rsi
    rdi = v5549;

    // 0x1807a2e02: mov r9, rdx
    r9 = v5819;

    // 0x1807a2e0f: mov rdx, r11
    rdx = v5483;

    // 0x1807a2e12: xor rdx, rax
    rdx = v5823;

    // 0x1807a2e19: mov rcx, rdx
    rcx = v5834;

    // 0x1807a2e20: mov rsi, rdx
    rsi = v5834;

    // 0x1807a2e46: add rbx, r15
    rbx = t167;

    // 0x1807a2e49: mov rax, rsi
    rax = v5894;

    // 0x1807a2e4c: sub rax, rbx
    rax = t168;

    // 0x1807a2e59: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3366;

    // 0x1807a2e60: mov r9, r11
    r9 = v5932;

    // 0x1807a2e63: xor r9, rdi
    r9 = v5930;

    // 0x1807a2e6a: mov rcx, r9
    rcx = v5943;

    // 0x1807a2e71: mov rdx, r9
    rdx = v5943;

    // 0x1807a2e85: add r10, rax
    r10 = t169;

    // 0x1807a2e99: mov r9, r11
    r9 = v5932;

    // 0x1807a2e9c: xor r9, rdi
    r9 = v5993;

    // 0x1807a2ea3: mov rcx, r9
    rcx = v6004;

    // 0x1807a2eaa: mov rsi, r9
    rsi = v6004;

    // 0x1807a2ec8: mov r9, r11
    r9 = v5932;

    // 0x1807a2ecb: xor r9, rdi
    r9 = v6051;

    // 0x1807a2ed2: mov rcx, r9
    rcx = v6062;

    // 0x1807a2ed9: mov r14, r9
    r14 = v6062;

    // 0x1807a2f0c: mov rax, qword ptr [rbp - 0x18]
    rax = v3148;

    // 0x1807a2f13: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x1807a2f1a: lea rdi, [rbx + r10]
    rdi = v5912;

    // 0x1807a2f1e: mov r9, rdi
    r9 = v6144;

    // 0x1807a2f21: neg r9
    r9 = t170;

    // 0x1807a2f2e: sub r8, rdi
    r8 = t171;

    // 0x1807a2f39: imul r8, rdx
    r8 = v6158;

    // 0x1807a2f51: mov rdx, r11
    rdx = v5932;

    // 0x1807a2f54: xor rdx, r14
    rdx = v6199;

    // 0x1807a2f5b: mov rcx, rdx
    rcx = v6210;

    // 0x1807a2f62: mov rax, rdx
    rax = v6210;

    // 0x1807a2f8e: mov r14, rdx
    r14 = v6278;

    // 0x1807a2f9b: xor r11, rax
    r11 = v6287;

    // 0x1807a2fa2: mov rcx, r11
    rcx = v6296;

    // 0x1807a2fa9: mov r12, r11
    r12 = v6296;

    // 0x1807a2fbd: sub r12, rbx
    r12 = t172;

    // 0x1807a2fc0: sub r12, r10
    r12 = v6343;

    // 0x1807a2fc3: sub r12, r8
    r12 = t173;

    // 0x1807a2fd0: add rsi, r12
    rsi = t174;

    // 0x1807a2fd7: lea rax, [r8 + rsi]
    rax = v6179;

    // 0x1807a2fdb: mov rdx, r9
    rdx = v6148;

    // 0x1807a2fde: sub rdx, rax
    rdx = t175;

    // 0x1807a2feb: xor r13, r10
    r13 = t176;

    // 0x1807a2fee: imul r13, r10
    r13 = t177;

    // 0x1807a2ff2: mov rcx, r13
    rcx = v6402;

    // 0x1807a2ff5: shr rcx, 0x3c
    rcx = t178;

    // 0x1807a2ff9: mov r11, r13
    r11 = v6402;

    // 0x1807a2ffc: shr r11, 0x20
    r11 = t179;

    // 0x1807a3000: shr r11, cl
    r11 = t180;

    // 0x1807a300d: add rcx, rdx
    rcx = t181;

    // 0x1807a3010: xor r11, r13
    r11 = t182;

    // 0x1807a3013: imul r11, r10
    r11 = t183;

    // 0x1807a3017: xor r11, qword ptr [rbp - 0x88]
    r11 = t184;

    // 0x1807a3025: sub r9, r8
    r9 = t185;

    // 0x1807a3028: sub r9, rsi
    r9 = v6470;

    // 0x1807a302b: mov r8, qword ptr [rbp - 0x28]
    r8 = v4749;

    // 0x1807a302f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3440;

    // 0x1807a3040: mov r13, rdx
    r13 = v6504;

    // 0x1807a3043: sub r9, rcx
    r9 = v6478;

    // 0x1807a3050: add rdx, r9
    rdx = t186;

    // 0x1807a3053: add rdi, qword ptr [rbp - 0xa0]
    rdi = t187;

    // 0x1807a305a: add rdi, rax
    rdi = t188;

    // 0x1807a305d: add rdi, rcx
    rdi = v6538;

    // 0x1807a306a: add rax, rdi
    rax = t189;

    // 0x1807a306d: add rdx, r11
    rdx = t190;

    // 0x1807a3078: add rax, rdx
    rax = v6556;

    // 0x1807a307f: or r14, qword ptr [rbp - 0x80]
    r14 = v6166;

    // 0x1807a3088: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2846;

    // 0x1807a308e: mov rax, qword ptr [rbp - 0x40]
    rax = v3262;

    // 0x1807a3092: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4847;

    // 0x1807a3096: sub rax, rdx
    rax = v6626;

    // 0x1807a3099: mov rsi, r14
    rsi = v6606;

    // 0x1807a309c: or rsi, r13
    rsi = v6638;

    // 0x1807a30a3: mov r12, qword ptr [rbp - 0x50]
    r12 = v5551;

    // 0x1807a30aa: mov r9, qword ptr [rbp - 8]
    r9 = v5865;

    // 0x1807a30ae: or rsi, r9
    rsi = v6660;

    // 0x1807a30b1: or rsi, r8
    rsi = v6669;

    // 0x1807a30bb: imul rax, rsi
    rax = v6630;

    // 0x1807a30bf: add rax, rdx
    rax = v6694;

    // 0x1807a30c6: mov rsi, rdx
    rsi = v6628;

    // 0x1807a30c9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3275;

    // 0x1807a30cd: mov rax, qword ptr [rbp - 0xc0]
    rax = v3659;

    // 0x1807a30d4: sub rdi, rax
    rdi = v6719;

    // 0x1807a30dd: or rcx, r9
    rcx = v6667;

    // 0x1807a30e8: add rax, rcx
    rax = v6758;

    // 0x1807a30eb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3442;

    // 0x1807a30ef: sub rdx, rax
    rdx = v6770;

    // 0x1807a30f6: mov r15, r14
    r15 = v6606;

    // 0x1807a30fd: mov r8, rsi
    r8 = v6717;

    // 0x1807a3103: sub r14d, dword ptr [rbp - 0x48]
    r14 = t191;

    // 0x1807a310c: and r14d, ebx
    r14 = t192;

    // 0x1807a310f: mov r9, rsi
    r9 = v6717;

    // 0x1807a3120: seta r10b
    r10 = t193;

    // 0x1807a3124: lea r8d, [r10 + rsi]
    r8 = t194;

    // 0x1807a3128: sub esi, dword ptr [rbp - 0x108]
    rsi = t195;

    // 0x1807a312e: add esi, r10d
    rsi = t196;

    // 0x1807a3131: and ebx, esi
    rbx = t197;

    // 0x1807a3133: shl rsi, 0x16
    rsi = t198;

    // 0x1807a3137: or r14, rsi
    r14 = t199;

    // 0x1807a313a: mov rsi, r9
    rsi = v6820;

    // 0x1807a314b: sete r11b
    r11 = t200;

    // 0x1807a314f: and r11d, r10d
    r11 = t201;

    // 0x1807a315b: seta r8b
    r8 = t202;

    // 0x1807a3169: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4971;

    // 0x1807a3170: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5309;

    // 0x1807a317b: or r8d, r11d
    r8 = t203;

    // 0x1807a317e: sub esi, dword ptr [rbp - 0xa4]
    rsi = t204;

    // 0x1807a3184: add esi, r8d
    rsi = t205;

    // 0x1807a3191: and r14, r8
    r14 = t206;

    // 0x1807a3194: shl rsi, 0x2c
    rsi = t207;

    // 0x1807a3198: or r14, rsi
    r14 = t208;

    // 0x1807a319b: add rax, rdx
    rax = v6780;

    // 0x1807a319e: add rdx, rcx
    rdx = v6758;

    // 0x1807a31a1: mov rcx, rdi
    rcx = v6723;

    // 0x1807a31a4: sub rcx, rdx
    rcx = v7021;

    // 0x1807a31a7: mov r9, r14
    r9 = v6998;

    // 0x1807a31aa: sub r9, rax
    r9 = v7031;

    // 0x1807a31b8: sub rcx, r9
    rcx = v7023;

    // 0x1807a31bb: add r9, rax
    r9 = v7005;

    // 0x1807a31be: mov r10, qword ptr [rbp - 0x28]
    r10 = v6490;

    // 0x1807a31c6: add r9, rcx
    r9 = v7074;

    // 0x1807a31d7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3288;

    // 0x1807a31de: sub rax, rdx
    rax = t209;

    // 0x1807a31eb: add rcx, rax
    rcx = t210;

    // 0x1807a31ee: mov rdi, r12
    rdi = v6658;

    // 0x1807a31f1: imul rcx, r12
    rcx = v7107;

    // 0x1807a31ff: mov rax, rdx
    rax = v7095;

    // 0x1807a3202: imul rsi, rdx
    rsi = t211;

    // 0x1807a3206: sub rsi, rcx
    rsi = t212;

    // 0x1807a3209: mov r11, qword ptr [rbp - 8]
    r11 = v5865;

    // 0x1807a3211: lea r8, [rcx + rdx]
    r8 = t213;

    // 0x1807a3215: add rcx, rsi
    rcx = v7117;

    // 0x1807a3218: neg rcx
    rcx = t214;

    // 0x1807a321b: mov rdx, rcx
    rdx = v7153;

    // 0x1807a321e: sub rdx, rax
    rdx = t215;

    // 0x1807a3221: add rsi, r8
    rsi = v7143;

    // 0x1807a3224: mov rax, qword ptr [rbp - 0xc0]
    rax = v3659;

    // 0x1807a322b: add rax, rdx
    rax = v7163;

    // 0x1807a322e: imul rax, r15
    rax = v7181;

    // 0x1807a3232: add rdx, qword ptr [rbp - 0x70]
    rdx = v7163;

    // 0x1807a3236: sub rdx, rax
    rdx = t216;

    // 0x1807a3239: sub rcx, rax
    rcx = t217;

    // 0x1807a323c: add rsi, rax
    rsi = t218;

    // 0x1807a3243: sub rcx, rdx
    rcx = v7209;

    // 0x1807a3246: add rsi, rdx
    rsi = v7217;

    // 0x1807a324d: add rsi, rcx
    rsi = v7237;

    // 0x1807a3250: mov r12, qword ptr [rbp - 0x128]
    r12 = v3301;

    // 0x1807a3257: mov rax, qword ptr [rbp - 0x20]
    rax = v3442;

    // 0x1807a325b: sub rax, r12
    rax = t219;

    // 0x1807a325e: imul rax, rdi
    rax = v7261;

    // 0x1807a326c: imul rcx, r12
    rcx = t220;

    // 0x1807a3270: sub rcx, rax
    rcx = t221;

    // 0x1807a3277: add rcx, rax
    rcx = v7269;

    // 0x1807a327a: mov rax, qword ptr [rbp - 0x10]
    rax = v3822;

    // 0x1807a327e: mov r10, rax
    r10 = v7299;

    // 0x1807a32a6: or rdx, r8
    rdx = v7339;

    // 0x1807a32fa: mov rbx, qword ptr [rbp - 0x130]
    rbx = v2673;

    // 0x1807a3301: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6587;

    // 0x1807a3308: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6698;

    // 0x1807a3334: add rdx, rax
    rdx = v7565;

    // 0x1807a3337: lea rax, [rcx + r12]
    rax = t222;

    // 0x1807a333b: neg rcx
    rcx = t223;

    // 0x1807a333e: mov rsi, rcx
    rsi = v7582;

    // 0x1807a3341: sub rsi, r12
    rsi = t224;

    // 0x1807a3344: add rdx, rsi
    rdx = v7592;

    // 0x1807a3347: add rsi, qword ptr [rbp - 0x48]
    rsi = t225;

    // 0x1807a334b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6606;

    // 0x1807a334f: imul rdx, rdi
    rdx = v7600;

    // 0x1807a3353: add rax, rdx
    rax = t226;

    // 0x1807a3356: sub rsi, rdx
    rsi = t227;

    // 0x1807a3359: sub rcx, rdx
    rcx = t228;

    // 0x1807a335c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6510;

    // 0x1807a3367: add rax, rsi
    rax = v7622;

    // 0x1807a336a: sub rcx, rsi
    rcx = v7638;

    // 0x1807a336d: mov r13, qword ptr [rbp - 0x28]
    r13 = v6490;

    // 0x1807a3375: add rcx, rax
    rcx = v7652;

    // 0x1807a337f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5606;

    // 0x1807a338d: mov rax, qword ptr [rbp - 0x78]
    rax = v2846;

    // 0x1807a3391: or rax, qword ptr [rbp - 0x80]
    rax = v6640;

    // 0x1807a339c: or rax, rcx
    rax = v7711;

    // 0x1807a33b0: mov rcx, qword ptr [rbp - 8]
    rcx = v5865;

    // 0x1807a33b8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6452;

    // 0x1807a33bf: sub rdx, rsi
    rdx = v7741;

    // 0x1807a33cc: add r8, rdx
    r8 = t229;

    // 0x1807a33cf: mov r12, r8
    r12 = v7753;

    // 0x1807a33dc: imul r8, qword ptr [rbp - 0x68]
    r8 = t230;

    // 0x1807a33eb: add rdx, r8
    rdx = t231;

    // 0x1807a33ee: mov r10, qword ptr [rbp - 0x50]
    r10 = v5551;

    // 0x1807a33f2: imul rdx, r10
    rdx = v7771;

    // 0x1807a33fa: sub r8, rdx
    r8 = t232;

    // 0x1807a3407: add rdx, r8
    rdx = t233;

    // 0x1807a3412: sub r8, rdx
    r8 = v7796;

    // 0x1807a341f: add rcx, r8
    rcx = t234;

    // 0x1807a3422: mov rdx, rdi
    rdx = v7616;

    // 0x1807a3425: imul rcx, rdi
    rcx = v7839;

    // 0x1807a342d: sub r8, rcx
    r8 = t235;

    // 0x1807a343a: add r15, r8
    r15 = t236;

    // 0x1807a343d: mov rdi, r11
    rdi = v7646;

    // 0x1807a3444: sub r8, r15
    r8 = v7864;

    // 0x1807a3451: add r9, r8
    r9 = t237;

    // 0x1807a3454: mov r8, r13
    r8 = v7668;

    // 0x1807a3457: or rax, r13
    rax = v7718;

    // 0x1807a345a: mov r13, qword ptr [rbp - 0x138]
    r13 = v3353;

    // 0x1807a3461: sub r14, r13
    r14 = t238;

    // 0x1807a3476: sub r11, r14
    r11 = v7931;

    // 0x1807a348d: or r8, rdi
    r8 = v7882;

    // 0x1807a3490: mov r12, qword ptr [rbp - 0x70]
    r12 = v3869;

    // 0x1807a3494: mov rdi, r12
    rdi = v7984;

    // 0x1807a3497: mov r9, qword ptr [rbp - 0x140]
    r9 = v3314;

    // 0x1807a349e: sub rdi, r9
    rdi = t239;

    // 0x1807a34a5: add rdi, r9
    rdi = v7988;

    // 0x1807a34b9: imul rdi, rax
    rdi = v8021;

    // 0x1807a34ca: imul r9, qword ptr [rbp - 0x90]
    r9 = v2984;

    // 0x1807a34d9: mov rax, qword ptr [rbp - 0x148]
    rax = v3340;

    // 0x1807a34e0: sub rax, r12
    rax = v8052;

    // 0x1807a34f1: sub rdi, r12
    rdi = v8064;

    // 0x1807a34f4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6740;

    // 0x1807a34fc: sub rdi, rcx
    rdi = v8071;

    // 0x1807a3510: sub rax, rcx
    rax = v8054;

    // 0x1807a3513: imul r9, rdx
    r9 = v8095;

    // 0x1807a3517: add rdi, r9
    rdi = v8113;

    // 0x1807a351a: sub rax, r9
    rax = t240;

    // 0x1807a3521: add rax, rdi
    rax = v8117;

    // 0x1807a352b: add r11, r14
    r11 = v7925;

    // 0x1807a352e: add r11, r13
    r11 = v7915;

    // 0x1807a3546: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3366;

    // 0x1807a3551: mov rdx, r10
    rdx = v7779;

    // 0x1807a3554: mov r9, r10
    r9 = v7779;

    // 0x1807a3557: mov r12, qword ptr [rbp - 0x68]
    r12 = v5417;

    // 0x1807a355b: or r9, r12
    r9 = t241;

    // 0x1807a3568: imul rdi, r12
    rdi = t242;

    // 0x1807a357a: mov rax, r12
    rax = v8212;

    // 0x1807a3581: add rax, r14
    rax = v8189;

    // 0x1807a3594: mov r10, qword ptr [rbp - 0x60]
    r10 = v4847;

    // 0x1807a3598: add r14, r10
    r14 = v8244;

    // 0x1807a359f: add rax, r14
    rax = v8254;

    // 0x1807a35a2: sub r12, r14
    r12 = v8232;

    // 0x1807a35a5: add r11, qword ptr [rbp - 0x118]
    r11 = v5009;

    // 0x1807a35be: add r14, r12
    r14 = v8266;

    // 0x1807a35c1: add r11, r12
    r11 = v8266;

    // 0x1807a35c4: add rcx, r12
    rcx = v8266;

    // 0x1807a35c7: mov r13, qword ptr [rbp - 8]
    r13 = v5865;

    // 0x1807a35cf: add rax, r14
    rax = v8318;

    // 0x1807a35d2: sub r11, r14
    r11 = v8300;

    // 0x1807a35d5: mov r12, rcx
    r12 = v8308;

    // 0x1807a35d8: sub r12, r14
    r12 = v8338;

    // 0x1807a35db: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6606;

    // 0x1807a35e3: add rax, r11
    rax = v8350;

    // 0x1807a35e6: sub r12, r11
    r12 = v8340;

    // 0x1807a35ed: add r12, rax
    r12 = v8354;

    // 0x1807a3605: mov r14, qword ptr [rbp - 0x150]
    r14 = v3379;

    // 0x1807a360c: sub r14, rax
    r14 = t243;

    // 0x1807a3619: add r11, r14
    r11 = t244;

    // 0x1807a361c: imul r11, qword ptr [rbp - 0x88]
    r11 = v8414;

    // 0x1807a3631: add r14, r11
    r14 = t245;

    // 0x1807a363b: or r9, r13
    r9 = v8199;

    // 0x1807a364c: mov r13, qword ptr [rbp - 0x158]
    r13 = v3392;

    // 0x1807a3665: mov r12, r9
    r12 = v8472;

    // 0x1807a366c: add r12, r11
    r12 = v8468;

    // 0x1807a367b: add rax, r9
    rax = v8492;

    // 0x1807a367e: add rax, r10
    rax = v8244;

    // 0x1807a3689: add r13, r9
    r13 = v8492;

    // 0x1807a368c: add r12, rax
    r12 = v8518;

    // 0x1807a368f: sub r13, rax
    r13 = v8526;

    // 0x1807a3696: add r13, r12
    r13 = v8534;

    // 0x1807a36a0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3249;

    // 0x1807a36a7: add rsi, r8
    rsi = v8573;

    // 0x1807a36b7: add rax, qword ptr [rbp - 0x10]
    rax = v8585;

    // 0x1807a36dd: add rdi, qword ptr [rbp - 0x98]
    rdi = t246;

    // 0x1807a36e4: add rdi, qword ptr [rbp - 0x20]
    rdi = t247;

    // 0x1807a36e8: add rdi, qword ptr [rbp - 0x48]
    rdi = v8649;

    // 0x1807a36ec: add rdi, qword ptr [rbp - 0x40]
    rdi = t248;

    // 0x1807a36f0: add rdi, r15
    rdi = v8665;

    // 0x1807a36f3: add rdi, qword ptr [rbp - 0x78]
    rdi = v8673;

    // 0x1807a36f7: add rdi, qword ptr [rbp - 0x18]
    rdi = t249;

    // 0x1807a3705: add rax, rdi
    rax = t250;

    // 0x1807a3708: mov r12, rbx
    r12 = v7488;

    // 0x1807a3712: pop rbp
    rbp = v2057;

    // 0x180390261: mov rsp, r12
    rsp = v8707;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7503;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7078;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7249;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7674;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8002;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8137;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8164;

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
    rax = v8374;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8436;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8554;

    // 0x180390271: call r10
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee7f = t258;
    *(uint8_t*)0x7fff001fee7e = t259;
    *(uint8_t*)0x7fff001fee7d = t260;
    *(uint8_t*)0x7fff001fee7c = t261;
    *(uint8_t*)0x7fff001fee7b = t262;
    *(uint8_t*)0x7fff001fee7a = t263;
    *(uint8_t*)0x7fff001fee79 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001feebf = t272;
    *(uint8_t*)0x7fff001feebe = t273;
    *(uint8_t*)0x7fff001feebd = t274;
    *(uint8_t*)0x7fff001feebc = t275;
    *(uint8_t*)0x7fff001feebb = t276;
    *(uint8_t*)0x7fff001feeba = t277;
    *(uint8_t*)0x7fff001feeb9 = t278;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t279;
    *(uint8_t*)0x7fff001feec6 = t280;
    *(uint8_t*)0x7fff001feec5 = t281;
    *(uint8_t*)0x7fff001feec4 = t282;
    *(uint8_t*)0x7fff001feec3 = t283;
    *(uint8_t*)0x7fff001feec2 = t284;
    *(uint8_t*)0x7fff001feec1 = t285;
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
    *(uint8_t*)0x7fff001feee7 = t286;
    *(uint8_t*)0x7fff001feee6 = t287;
    *(uint8_t*)0x7fff001feee5 = t288;
    *(uint8_t*)0x7fff001feee4 = t289;
    *(uint8_t*)0x7fff001feee3 = t290;
    *(uint8_t*)0x7fff001feee2 = t291;
    *(uint8_t*)0x7fff001feee1 = t292;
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
    *(uint8_t*)0x7fff001feeff = t293;
    *(uint8_t*)0x7fff001feefe = t294;
    *(uint8_t*)0x7fff001feefd = t295;
    *(uint8_t*)0x7fff001feefc = t296;
    *(uint8_t*)0x7fff001feefb = t297;
    *(uint8_t*)0x7fff001feefa = t298;
    *(uint8_t*)0x7fff001feef9 = t299;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t300;
    *(uint8_t*)0x7fff001fef0e = t301;
    *(uint8_t*)0x7fff001fef0d = t302;
    *(uint8_t*)0x7fff001fef0c = t303;
    *(uint8_t*)0x7fff001fef0b = t304;
    *(uint8_t*)0x7fff001fef0a = t305;
    *(uint8_t*)0x7fff001fef09 = t306;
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
    *(uint8_t*)0x7fff001fef37 = t307;
    *(uint8_t*)0x7fff001fef36 = t308;
    *(uint8_t*)0x7fff001fef35 = t309;
    *(uint8_t*)0x7fff001fef34 = t310;
    *(uint8_t*)0x7fff001fef33 = t311;
    *(uint8_t*)0x7fff001fef32 = t312;
    *(uint8_t*)0x7fff001fef31 = t313;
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
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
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
    *(uint8_t*)0x7fff001fef7f = t321;
    *(uint8_t*)0x7fff001fef7e = t322;
    *(uint8_t*)0x7fff001fef7d = t323;
    *(uint8_t*)0x7fff001fef7c = t324;
    *(uint8_t*)0x7fff001fef7b = t325;
    *(uint8_t*)0x7fff001fef7a = t326;
    *(uint8_t*)0x7fff001fef79 = t327;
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
    *(uint8_t*)0x7fff001fefbf = t328;
    *(uint8_t*)0x7fff001fefbe = t329;
    *(uint8_t*)0x7fff001fefbd = t330;
    *(uint8_t*)0x7fff001fefbc = t331;
    *(uint8_t*)0x7fff001fefbb = t332;
    *(uint8_t*)0x7fff001fefba = t333;
    *(uint8_t*)0x7fff001fefb9 = t334;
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

    // 0x1803a5ed2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bdf32a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bdf338: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180bdf34d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1807a24c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807a24d2: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1807a24fa: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x38dd1bc41c83f7ab;

    // 0x1807a2501: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2846;

    // 0x1807a2512: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x38dd1bc41c83f7ac;

    // 0x1807a2521: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x1807a2579: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2965;

    // 0x1807a2585: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2984;

    // 0x1807a258f: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2997;

    // 0x1807a2599: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3018;

    // 0x1807a25a4: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2876;

    // 0x1807a25bc: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3058;

    // 0x1807a25e9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3e50abbe3d0ce17;

    // 0x1807a25fc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3e50abbe3d0ce18;

    // 0x1807a2602: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3148;

    // 0x1807a2639: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xa1;
    *(uint8_t*)0x7fff001fee06 = 0xb1;
    *(uint8_t*)0x7fff001fee05 = 0xf7;
    *(uint8_t*)0x7fff001fee04 = 0xfc;
    *(uint8_t*)0x7fff001fee03 = 0x5d;
    *(uint8_t*)0x7fff001fee02 = 0x7a;
    *(uint8_t*)0x7fff001fee01 = 0xec;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1807a263d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc82b82d8495f620;

    // 0x1807a2643: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1807a264e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xbc;
    *(uint8_t*)0x7fff001fed96 = 0xa2;
    *(uint8_t*)0x7fff001fed95 = 0xc8;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0xc5;
    *(uint8_t*)0x7fff001fed92 = 0xb0;
    *(uint8_t*)0x7fff001fed91 = 0x6a;
    *(uint64_t*)0x7fff001fed90 = v3249;

    // 0x1807a265a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t342;
    *(uint8_t*)0x7fff001fedf6 = t343;
    *(uint8_t*)0x7fff001fedf5 = t344;
    *(uint8_t*)0x7fff001fedf4 = t345;
    *(uint8_t*)0x7fff001fedf3 = t346;
    *(uint8_t*)0x7fff001fedf2 = t347;
    *(uint8_t*)0x7fff001fedf1 = t348;
    *(uint64_t*)0x7fff001fedf0 = v3262;

    // 0x1807a2663: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t349;
    *(uint8_t*)0x7fff001fedde = t350;
    *(uint8_t*)0x7fff001feddd = t351;
    *(uint8_t*)0x7fff001feddc = t352;
    *(uint8_t*)0x7fff001feddb = t353;
    *(uint8_t*)0x7fff001fedda = t354;
    *(uint8_t*)0x7fff001fedd9 = t355;
    *(uint64_t*)0x7fff001fedd8 = v3275;

    // 0x1807a266c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t356;
    *(uint8_t*)0x7fff001fed16 = t357;
    *(uint8_t*)0x7fff001fed15 = t358;
    *(uint8_t*)0x7fff001fed14 = t359;
    *(uint8_t*)0x7fff001fed13 = t360;
    *(uint8_t*)0x7fff001fed12 = t361;
    *(uint8_t*)0x7fff001fed11 = t362;
    *(uint64_t*)0x7fff001fed10 = v3288;

    // 0x1807a267b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t363;
    *(uint8_t*)0x7fff001fed0e = t364;
    *(uint8_t*)0x7fff001fed0d = t365;
    *(uint8_t*)0x7fff001fed0c = t366;
    *(uint8_t*)0x7fff001fed0b = t367;
    *(uint8_t*)0x7fff001fed0a = t368;
    *(uint8_t*)0x7fff001fed09 = t369;
    *(uint64_t*)0x7fff001fed08 = v3301;

    // 0x1807a268a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t370;
    *(uint8_t*)0x7fff001fecf6 = t371;
    *(uint8_t*)0x7fff001fecf5 = t372;
    *(uint8_t*)0x7fff001fecf4 = t373;
    *(uint8_t*)0x7fff001fecf3 = t374;
    *(uint8_t*)0x7fff001fecf2 = t375;
    *(uint8_t*)0x7fff001fecf1 = t376;
    *(uint64_t*)0x7fff001fecf0 = v3314;

    // 0x1807a2699: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t377;
    *(uint8_t*)0x7fff001fedee = t378;
    *(uint8_t*)0x7fff001feded = t379;
    *(uint8_t*)0x7fff001fedec = t380;
    *(uint8_t*)0x7fff001fedeb = t381;
    *(uint8_t*)0x7fff001fedea = t382;
    *(uint8_t*)0x7fff001fede9 = t383;
    *(uint64_t*)0x7fff001fede8 = v3327;

    // 0x1807a26a5: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t384;
    *(uint8_t*)0x7fff001fecee = t385;
    *(uint8_t*)0x7fff001feced = t386;
    *(uint8_t*)0x7fff001fecec = t387;
    *(uint8_t*)0x7fff001feceb = t388;
    *(uint8_t*)0x7fff001fecea = t389;
    *(uint8_t*)0x7fff001fece9 = t390;
    *(uint64_t*)0x7fff001fece8 = v3340;

    // 0x1807a26b4: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3353;

    // 0x1807a26c3: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3366;

    // 0x1807a26d2: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t391;
    *(uint8_t*)0x7fff001fece6 = t392;
    *(uint8_t*)0x7fff001fece5 = t393;
    *(uint8_t*)0x7fff001fece4 = t394;
    *(uint8_t*)0x7fff001fece3 = t395;
    *(uint8_t*)0x7fff001fece2 = t396;
    *(uint8_t*)0x7fff001fece1 = t397;
    *(uint64_t*)0x7fff001fece0 = v3379;

    // 0x1807a26e1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3392;

    // 0x1807a26f0: mov qword ptr [rbx + r8], rax
    *(uint8_t*)0x7fff001fed6f = 0xe;
    *(uint8_t*)0x7fff001fed6e = 0x99;
    *(uint8_t*)0x7fff001fed6d = 0x8e;
    *(uint8_t*)0x7fff001fed6c = 0x2c;
    *(uint8_t*)0x7fff001fed6b = 0xa4;
    *(uint8_t*)0x7fff001fed6a = 0x28;
    *(uint8_t*)0x7fff001fed69 = 0xb4;
    *(uint64_t*)0x7fff001fed68 = v3405;

    // 0x1807a270e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3442;

    // 0x1807a2738: lea r13d, [r8 + 0x20]
    *(bytes<0>*)<sym> = t398;

    // 0x1807a2741: and r13d, eax
    *(bytes<0>*)<sym> = t399;

    // 0x1807a274d: cmp r13d, 0x20
    *(bytes<0>*)<sym> = t400;

    // 0x1807a2754: lea ecx, [rax + r10]
    *(bytes<0>*)<sym> = t401;

    // 0x1807a2769: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t402;

    // 0x1807a2789: movzx eax, al
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x1807a27b3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3659;

    // 0x1807a27ba: lea edx, [r8 + 0x18]
    *(bytes<0>*)<sym> = t405;

    // 0x1807a27c4: and edx, r14d
    *(bytes<0>*)<sym> = t406;

    // 0x1807a27c9: cmp edx, 0x18
    *(bytes<0>*)<sym> = t407;

    // 0x1807a27cf: add r10d, eax
    *(bytes<0>*)<sym> = t408;

    // 0x1807a27dc: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t409;

    // 0x1807a27ea: movzx eax, al
    *(bytes<0>*)<sym> = t410;
    *(bytes<0>*)<sym> = t411;

    // 0x1807a2804: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3440;

    // 0x1807a281e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3822;

    // 0x1807a2867: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807a287f: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807a28d8: mov esi, eax
    *(bytes<0>*)<sym> = t412;

    // 0x1807a28da: neg esi
    *(bytes<0>*)<sym> = t413;

    // 0x1807a28e1: and esi, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x1807a28e8: sub r13d, eax
    *(bytes<0>*)<sym> = t415;

    // 0x1807a28eb: and r13d, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x1807a28f1: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3869;

    // 0x1807a290a: mov dword ptr [rbp - 0xac], ebx
    *(uint8_t*)0x7fff001fed87 = t417;
    *(uint8_t*)0x7fff001fed86 = t418;
    *(uint8_t*)0x7fff001fed85 = t419;
    *(uint8_t*)0x7fff001fed84 = t420;
    *(uint32_t*)0x7fff001fed84 = v4096;

    // 0x1807a2910: test ebx, ebx
    *(bytes<0>*)<sym> = v4096;

    // 0x1807a2918: cmp eax, r13d
    *(bytes<0>*)<sym> = t421;

    // 0x1807a291e: add r9d, edi
    *(bytes<0>*)<sym> = t422;

    // 0x1807a2923: sub esi, r9d
    *(bytes<0>*)<sym> = t423;

    // 0x1807a2929: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t424;
    *(uint8_t*)0x7fff001fed2e = t425;
    *(uint8_t*)0x7fff001fed2d = t426;
    *(uint8_t*)0x7fff001fed2c = t427;
    *(uint8_t*)0x7fff001fed2b = t428;
    *(uint8_t*)0x7fff001fed2a = t429;
    *(uint8_t*)0x7fff001fed29 = t430;
    *(uint64_t*)0x7fff001fed28 = v4201;

    // 0x1807a2930: add esi, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x1807a293c: neg eax
    *(bytes<0>*)<sym> = t423;

    // 0x1807a2943: and eax, esi
    *(bytes<0>*)<sym> = t432;

    // 0x1807a2945: and r9d, esi
    *(bytes<0>*)<sym> = t433;

    // 0x1807a2956: cmp eax, r9d
    *(bytes<0>*)<sym> = t434;

    // 0x1807a2959: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t435;
    *(uint8_t*)0x7fff001fed8a = t436;
    *(uint8_t*)0x7fff001fed89 = t437;
    *(uint8_t*)0x7fff001fed88 = t438;
    *(uint32_t*)0x7fff001fed88 = v4269;

    // 0x1807a2963: add ecx, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x1807a2968: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t440;

    // 0x1807a2972: and r9d, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x1807a2975: or r9d, r11d
    *(bytes<0>*)<sym> = t442;

    // 0x1807a297c: test eax, eax
    *(bytes<0>*)<sym> = v4269;

    // 0x1807a2984: and edx, edi
    *(bytes<0>*)<sym> = t443;

    // 0x1807a2986: or edx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x1807a2988: add edx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x1807a298a: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = t446;
    *(uint8_t*)0x7fff001fed8e = t447;
    *(uint8_t*)0x7fff001fed8d = t448;
    *(uint8_t*)0x7fff001fed8c = t449;
    *(uint32_t*)0x7fff001fed8c = v4407;

    // 0x1807a2990: sub r8d, edx
    *(bytes<0>*)<sym> = t450;

    // 0x1807a2993: add r8d, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x1807a2a41: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t452;
    *(uint8_t*)0x7fff001fedae = t453;
    *(uint8_t*)0x7fff001fedad = t454;
    *(uint8_t*)0x7fff001fedac = t455;
    *(uint8_t*)0x7fff001fedab = t456;
    *(uint8_t*)0x7fff001fedaa = t457;
    *(uint8_t*)0x7fff001feda9 = t458;
    *(uint64_t*)0x7fff001feda8 = v4511;

    // 0x1807a2a96: cmp r9, rcx
    *(bytes<0>*)<sym> = t459;

    // 0x1807a2aa1: and ecx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1807a2aa6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t461;
    *(uint8_t*)0x7fff001fee0e = t462;
    *(uint8_t*)0x7fff001fee0d = t463;
    *(uint8_t*)0x7fff001fee0c = t464;
    *(uint8_t*)0x7fff001fee0b = t465;
    *(uint8_t*)0x7fff001fee0a = t466;
    *(uint8_t*)0x7fff001fee09 = t467;
    *(uint64_t*)0x7fff001fee08 = v4749;

    // 0x1807a2b54: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xaa;
    *(uint8_t*)0x7fff001fed46 = 0xef;
    *(uint8_t*)0x7fff001fed45 = 0x63;
    *(uint8_t*)0x7fff001fed44 = 0xda;
    *(uint8_t*)0x7fff001fed43 = 0xac;
    *(uint8_t*)0x7fff001fed42 = 0x69;
    *(uint8_t*)0x7fff001fed41 = 0xec;
    *(uint64_t*)0x7fff001fed40 = v4971;

    // 0x1807a2b6d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5009;

    // 0x1807a2c5b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4847;

    // 0x1807a2c69: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5309;

    // 0x1807a2cb1: cmp r8, rax
    *(bytes<0>*)<sym> = t468;

    // 0x1807a2cbc: and eax, edx
    *(bytes<0>*)<sym> = t469;

    // 0x1807a2cc1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v5417;

    // 0x1807a2d30: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5551;

    // 0x1807a2d5a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5606;

    // 0x1807a2da2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5693;

    // 0x1807a2df2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea6f3a64359dac1e;

    // 0x1807a2df8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5806;

    // 0x1807a2e31: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5865;

    // 0x1807a2e3f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x67;
    *(uint8_t*)0x7fff001fed26 = 0xfb;
    *(uint8_t*)0x7fff001fed25 = 0x31;
    *(uint8_t*)0x7fff001fed24 = 0x4d;
    *(uint8_t*)0x7fff001fed23 = 0xdd;
    *(uint8_t*)0x7fff001fed22 = 0xd1;
    *(uint8_t*)0x7fff001fed21 = 0xe;
    *(uint64_t*)0x7fff001fed20 = v5894;

    // 0x1807a2f35: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6166;

    // 0x1807a2f82: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd9766fefd6b693bd;

    // 0x1807a301e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v6452;

    // 0x1807a3074: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6490;

    // 0x1807a307b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t484;
    *(uint8_t*)0x7fff001fee1e = t485;
    *(uint8_t*)0x7fff001fee1d = t486;
    *(uint8_t*)0x7fff001fee1c = t487;
    *(uint8_t*)0x7fff001fee1b = t488;
    *(uint8_t*)0x7fff001fee1a = t489;
    *(uint8_t*)0x7fff001fee19 = t490;
    *(uint64_t*)0x7fff001fee18 = v6587;

    // 0x1807a309f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6640;

    // 0x1807a30b4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6676;

    // 0x1807a30c2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t491;
    *(uint8_t*)0x7fff001fedf6 = t492;
    *(uint8_t*)0x7fff001fedf5 = t493;
    *(uint8_t*)0x7fff001fedf4 = t494;
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint64_t*)0x7fff001fedf0 = v6698;

    // 0x1807a30e0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6740;

    // 0x1807a30f9: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6606;

    // 0x1807a3103: sub r14d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t498;

    // 0x1807a310c: and r14d, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x1807a3119: cmp dword ptr [rbp - 0xac], r14d
    *(bytes<0>*)<sym> = t500;

    // 0x1807a3124: lea r8d, [r10 + rsi]
    *(bytes<0>*)<sym> = t501;

    // 0x1807a3128: sub esi, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t423;

    // 0x1807a312e: add esi, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x1807a3131: and ebx, esi
    *(bytes<0>*)<sym> = t503;

    // 0x1807a3144: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t504;

    // 0x1807a314f: and r11d, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x1807a3155: cmp dword ptr [rbp - 0xa8], ebx
    *(bytes<0>*)<sym> = t506;

    // 0x1807a3177: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6943;

    // 0x1807a317b: or r8d, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x1807a317e: sub esi, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t450;

    // 0x1807a3184: add esi, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x1807a31ad: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6510;

    // 0x1807a32cc: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1807a32df: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xffffe001;

    // 0x1807a32e9: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x1fff;

    // 0x1807a32f8: cmp eax, edi
    *(bytes<0>*)<sym> = 0x1fff;

    // 0x1807a3305: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t509;
    *(uint8_t*)0x7fff001fee46 = t510;
    *(uint8_t*)0x7fff001fee45 = t511;
    *(uint8_t*)0x7fff001fee44 = t512;
    *(uint8_t*)0x7fff001fee43 = t513;
    *(uint8_t*)0x7fff001fee42 = t514;
    *(uint8_t*)0x7fff001fee41 = t515;
    *(uint64_t*)0x7fff001fee40 = v7490;

    // 0x1807a330c: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t516;
    *(uint8_t*)0x7fff001fee4e = t517;
    *(uint8_t*)0x7fff001fee4d = t518;
    *(uint8_t*)0x7fff001fee4c = t519;
    *(uint8_t*)0x7fff001fee4b = t520;
    *(uint8_t*)0x7fff001fee4a = t521;
    *(uint8_t*)0x7fff001fee49 = t522;
    *(uint64_t*)0x7fff001fee48 = v7503;

    // 0x1807a3310: mov qword ptr [rbx + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7078;

    // 0x1807a3314: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t523;
    *(uint8_t*)0x7fff001feebe = t524;
    *(uint8_t*)0x7fff001feebd = t525;
    *(uint8_t*)0x7fff001feebc = t526;
    *(uint8_t*)0x7fff001feebb = t527;
    *(uint8_t*)0x7fff001feeba = t528;
    *(uint8_t*)0x7fff001feeb9 = t529;
    *(uint64_t*)0x7fff001feeb8 = v7249;

    // 0x1807a3378: mov qword ptr [rbx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t530;
    *(uint8_t*)0x7fff001feec6 = t531;
    *(uint8_t*)0x7fff001feec5 = t532;
    *(uint8_t*)0x7fff001feec4 = t533;
    *(uint8_t*)0x7fff001feec3 = t534;
    *(uint8_t*)0x7fff001feec2 = t535;
    *(uint8_t*)0x7fff001feec1 = t536;
    *(uint64_t*)0x7fff001feec0 = v7674;

    // 0x1807a33f6: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t537;
    *(uint8_t*)0x7fff001fee16 = t538;
    *(uint8_t*)0x7fff001fee15 = t539;
    *(uint8_t*)0x7fff001fee14 = t540;
    *(uint8_t*)0x7fff001fee13 = t541;
    *(uint8_t*)0x7fff001fee12 = t542;
    *(uint8_t*)0x7fff001fee11 = t543;
    *(uint64_t*)0x7fff001fee10 = v7781;

    // 0x1807a340e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7814;

    // 0x1807a3429: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t544;
    *(uint8_t*)0x7fff001fedf6 = t545;
    *(uint8_t*)0x7fff001fedf5 = t546;
    *(uint8_t*)0x7fff001fedf4 = t547;
    *(uint8_t*)0x7fff001fedf3 = t548;
    *(uint8_t*)0x7fff001fedf2 = t549;
    *(uint8_t*)0x7fff001fedf1 = t550;
    *(uint64_t*)0x7fff001fedf0 = v7849;

    // 0x1807a3481: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7947;

    // 0x1807a3489: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7962;

    // 0x1807a34a8: mov qword ptr [rbx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t551;
    *(uint8_t*)0x7fff001feee6 = t552;
    *(uint8_t*)0x7fff001feee5 = t553;
    *(uint8_t*)0x7fff001feee4 = t554;
    *(uint8_t*)0x7fff001feee3 = t555;
    *(uint8_t*)0x7fff001feee2 = t556;
    *(uint8_t*)0x7fff001feee1 = t557;
    *(uint64_t*)0x7fff001feee0 = v8002;

    // 0x1807a34d2: mov qword ptr [rbx + 0xc0], r9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8037;

    // 0x1807a3524: mov qword ptr [rbx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x4d;
    *(uint8_t*)0x7fff001fef0e = 0x53;
    *(uint8_t*)0x7fff001fef0d = 0xc7;
    *(uint8_t*)0x7fff001fef0c = 0x5c;
    *(uint8_t*)0x7fff001fef0b = 0x32;
    *(uint8_t*)0x7fff001fef0a = 0x84;
    *(uint8_t*)0x7fff001fef09 = 0x59;
    *(uint64_t*)0x7fff001fef08 = v8137;

    // 0x1807a3531: mov qword ptr [rbx + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8164;

    // 0x1807a35f0: mov qword ptr [rbx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8374;

    // 0x1807a3634: mov qword ptr [rbx + 0x178], r14
    *(uint8_t*)0x7fff001fefbf = t558;
    *(uint8_t*)0x7fff001fefbe = t559;
    *(uint8_t*)0x7fff001fefbd = t560;
    *(uint8_t*)0x7fff001fefbc = t561;
    *(uint8_t*)0x7fff001fefbb = t562;
    *(uint8_t*)0x7fff001fefba = t563;
    *(uint8_t*)0x7fff001fefb9 = t564;
    *(uint64_t*)0x7fff001fefb8 = v8436;

    // 0x1807a3699: mov qword ptr [rbx + 0x190], r13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8554;

    // 0x1807a36bb: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd6;
    *(uint8_t*)0x7fff001fefde = 0xed;
    *(uint8_t*)0x7fff001fefdd = 0x80;
    *(uint8_t*)0x7fff001fefdc = 0xaf;
    *(uint8_t*)0x7fff001fefdb = 0x64;
    *(uint8_t*)0x7fff001fefda = 0x35;
    *(uint8_t*)0x7fff001fefd9 = 0xe4;
    *(uint64_t*)0x7fff001fefd8 = v8593;

    // 0x1807a36d6: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8b;
    *(uint8_t*)0x7fff001fefe6 = 0x29;
    *(uint8_t*)0x7fff001fefe5 = 0x8b;
    *(uint8_t*)0x7fff001fefe4 = 0x8d;
    *(uint8_t*)0x7fff001fefe3 = 0xfa;
    *(uint8_t*)0x7fff001fefe2 = 0x16;
    *(uint8_t*)0x7fff001fefe1 = 0xac;
    *(uint64_t*)0x7fff001fefe0 = v8622;

    // 0x180390264: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x180390269;

    // 0x180390271: call r10
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x180390274;

    // 0x44ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
