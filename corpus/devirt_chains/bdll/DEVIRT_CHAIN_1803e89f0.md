# Devirtualized pseudocode — chain bdll_1803e89f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e89f0` |
| seed | `0x8fac543e05805700` |
| insns_emulated | `3794` |
| expected_insns | `1050` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf7788d58ef8a013f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 6536 |
| stmts after lifting | 2419 |
| constant-only writes before fold | 1224 |
| constant-only writes after fold  | 1224 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 636 |
| CSE duplicate RHS avoided | 93 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xabff7c99e5efadd2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feda8
   rip = 0xf7788d58ef8a0141
```

## CSE common sub-expressions

```
    t1 = (v3954 - v3642)
    t2 = (v3956 + v3947)
    t3 = (v3972 + v3964)
    t4 = (v4120 + v4124)
    t5 = (v4120 & v4124)
    t6 = (v4128 + v4128)
    t7 = (v4126 - v4135)
    t8 = (v4122 & v4170)
    t9 = (v4143 & v4170)
   t10 = (v4206 >> 0x26)
   t11 = (v4215 >> 0x26)
   t12 = (v4233 >> 0x25)
   t13 = (v4242 >> 0x25)
   t14 = zext<?>(v4259)
   t15 = zext<?>(v4268)
   t16 = zext<?>(v4271)
   t17 = zext<?>(v4287)
   t18 = (v4145 & v4170)
   t19 = zext<?>(v4311)
   t20 = (v4312 << 0x26)
   t21 = (v4333 | v4296)
   t22 = (v4362 + v3129)
   t23 = (v4369 - v4340)
   t24 = (v4385 + v4377)
   t25 = (v3728 - v4340)
   t26 = (v4450 ^ v4446)
   t27 = (v4452 * v4446)
   t28 = (v4463 >> 0x3c)
   t29 = (v4472 >> 0x20)
   t30 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t31 = (v4490 ^ v4488)
   t32 = (v4492 * v4488)
   t33 = (v4503 >> 0x3c)
   t34 = (v4512 >> 0x20)
   t35 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t36 = (v4481 ^ v4459)
   t37 = (v4528 * v4446)
   t38 = (v4521 ^ v4499)
   t39 = (v4539 * v4488)
   t40 = (v4552 ^ v4550)
   t41 = (v4554 * v4550)
   t42 = (v4565 >> 0x3c)
   t43 = (v4574 >> 0x20)
   t44 = (v4576 >> (zext<64>(extract<7:0>(v4567)) & 0x3f))
   t45 = (v4583 ^ v4561)
   t46 = (v4590 * v4550)
   t47 = (v4597 ^ v4546)
   t48 = (v4610 ^ v4608)
   t49 = (v4612 * v4608)
   t50 = (v4623 >> 0x3c)
   t51 = (v4632 >> 0x20)
   t52 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
   t53 = (v4648 ^ v4601)
   t54 = (v4641 ^ v4619)
   t55 = (v4657 * v4608)
   t56 = (v4664 ^ v4546)
   t57 = (v4675 ^ v4668)
   t58 = (v4535 ^ v4546)
   t59 = (v4702 + v4684)
   t60 = (v4677 | v4650)
   t61 = concat(0x0, ((v4724 == 1) ? 0x1 : 0x0))
   t62 = (v4730 ^ v4728)
   t63 = (v4732 * v4728)
   t64 = (v4743 >> 0x3c)
   t65 = (v4752 >> 0x20)
   t66 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
   t67 = (v4761 ^ v4739)
   t68 = (v4768 * v4728)
   t69 = (v4775 ^ v4546)
   t70 = concat(0x0, ((v4801 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4864)
   t72 = (v4704 * v4865)
   t73 = (v5069 - v5028)
   t74 = (v5249 - v5256)
   t75 = (v5272 + v5264)
   t76 = (v5298 ^ v5294)
   t77 = (v5300 * v5294)
   t78 = (v5311 >> 0x3c)
   t79 = (v5320 >> 0x20)
   t80 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t81 = (v5329 ^ v5307)
   t82 = (v5345 ^ v5343)
   t83 = (v5347 * v5343)
   t84 = (v5358 >> 0x3c)
   t85 = (v5367 >> 0x20)
   t86 = (v5369 >> (zext<64>(extract<7:0>(v5360)) & 0x3f))
   t87 = (v5336 * v5294)
   t88 = (v5376 ^ v5354)
   t89 = (v5387 * v5343)
   t90 = (v5383 ^ v5394)
   t91 = (v5407 ^ v5405)
   t92 = (v5409 * v5405)
   t93 = (v5420 >> 0x3c)
   t94 = (v5429 >> 0x20)
   t95 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
   t96 = (v5445 ^ v5398)
   t97 = (v5438 ^ v5416)
   t98 = (v5454 * v5405)
   t99 = (v5461 ^ v5394)
  t100 = (v5472 ^ v5465)
  t101 = (v5474 | v5447)
  t102 = (v5490 ^ v5488)
  t103 = (v5494 * v5488)
  t104 = (v5505 >> 0x3c)
  t105 = (v5514 >> 0x20)
  t106 = (v5516 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
  t107 = (v5523 ^ v5501)
  t108 = (v5530 * v5488)
  t109 = (v5537 ^ v5394)
  t110 = (v5548 ^ v5541)
  t111 = (v5568 - v5286)
  t112 = (v5550 | v5481)
  t113 = concat(0x0, ((v5600 == 1) ? 0x1 : 0x0))
  t114 = (v5615 ^ v5613)
  t115 = (v5617 * v5613)
  t116 = (v5628 >> 0x3c)
  t117 = (v5637 >> 0x20)
  t118 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
  t119 = (v5646 ^ v5624)
  t120 = (v5653 * v5613)
  t121 = (v5660 ^ v5394)
  t122 = (v5664 - v5286)
  t123 = (v5689 ^ v5687)
  t124 = (v5691 * v5687)
  t125 = (v5702 >> 0x3c)
  t126 = (v5711 >> 0x20)
  t127 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
  t128 = (v5727 + v5679)
  t129 = (v5720 ^ v5698)
  t130 = (v5737 * v5687)
  t131 = (v5750 ^ v5748)
  t132 = (v5752 * v5748)
  t133 = (v5763 >> 0x3c)
  t134 = (v5772 >> 0x20)
  t135 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
  t136 = (v5781 ^ v5759)
  t137 = (v5788 * v5748)
  t138 = (v5795 ^ v5744)
  t139 = (v5808 ^ v5806)
  t140 = (v5810 * v5806)
  t141 = (v5821 >> 0x3c)
  t142 = (v5830 >> 0x20)
  t143 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t144 = (v5846 ^ v5799)
  t145 = (v5839 ^ v5817)
  t146 = (v5855 * v5806)
  t147 = (v5862 ^ v5744)
  t148 = (v5873 ^ v5866)
  t149 = (v5875 | v5848)
  t150 = (v5891 ^ v5889)
  t151 = (v5893 * v5889)
  t152 = (v5904 >> 0x3c)
  t153 = (v5913 >> 0x20)
  t154 = (v5915 >> (zext<64>(extract<7:0>(v5906)) & 0x3f))
  t155 = (v5922 ^ v5900)
  t156 = (v5929 * v5889)
  t157 = (v5936 ^ v5744)
  t158 = (v5947 ^ v5940)
  t159 = (v5981 - v5973)
  t160 = (v5949 | v5882)
  t161 = concat(0x0, ((v6020 == 1) ? 0x1 : 0x0))
  t162 = (v6026 ^ v6024)
  t163 = (v6028 * v6024)
  t164 = (v6039 >> 0x3c)
  t165 = (v6048 >> 0x20)
  t166 = (v6050 >> (zext<64>(extract<7:0>(v6041)) & 0x3f))
  t167 = (v6057 ^ v6035)
  t168 = (v6071 * v6024)
  t169 = (v6078 ^ v5744)
  t170 = (v6100 - v5286)
  t171 = (v6134 + v6126)
  t172 = (v5973 + v2927)
  t173 = (v6160 + v6152)
  t174 = (v4448 - v6217)
  t175 = (v6303 + v6217)
  t176 = (v6455 - v6379)
  t177 = (v6457 + v6505)
  t178 = (v6505 - v6509)
  t179 = (v6509 + v6379)
  t180 = (v6457 + v6513)
  t181 = (v6513 - v6379)
  t182 = (v6563 + v6546)
  t183 = (v6573 + v6563)
  t184 = (v6587 - v6521)
  t185 = (v6700 + v6692)
  t186 = -(v6739)
  t187 = (v6760 - v6737)
  t188 = (v6772 * v6762)
  t189 = (v6741 - v6774)
  t190 = (v6786 + v6778)
  t191 = (v6762 - v6800)
  t192 = (v6388 + v6778)
  t193 = (v6844 + v6836)
  t194 = (v6800 + v6770)
  t195 = (v6884 * v6886)
  t196 = (v6886 + v6778)
  t197 = (v6888 + v6778)
  t198 = (v7029 * v7031)
  t199 = (v7037 * v7031)
  t200 = (v7043 * v7045)
  t201 = (v7045 - v7062)
  t202 = (v7072 + v7062)
  t203 = (v7062 - v7088)
  t204 = (v7090 + v7109)
  t205 = (v7031 * v7111)
  t206 = (v7086 + v7119)
  t207 = (v7131 - v7123)
  t208 = (v7141 + v7133)
  t209 = (v7168 + v7039)
  t210 = (v7251 + v7243)
  t211 = (v7111 - v7276)
  t212 = (v7119 + v7088)
  t213 = (v7298 - v7290)
  t214 = (v7324 + v7316)
  t215 = (v7334 - v7336)
  t216 = (v7346 + v7336)
  t217 = (v7375 - v7290)
  t218 = (v7435 + v7443)
  t219 = (v7276 + v7088)
  t220 = (v7489 + v7481)
  t221 = (v6741 - v7346)
  t222 = (v7590 + v7594)
  t223 = (v7594 + v7581)
  t224 = -(v7760)
  t225 = (v7772 + v7760)
  t226 = (v7754 - v7776)
  t227 = (v7790 + v7782)
  t228 = (v7762 - v7812)
  t229 = (v7828 - v7812)
  t230 = (v7838 - v7812)
  t231 = (v7840 - v7780)
  t232 = (v7908 + v7900)
  t233 = (v7941 - v7943)
  t234 = (v7957 - v7943)
  t235 = (v7977 + v7975)
  t236 = (v7943 + v2927)
  t237 = (v8003 + v7995)
  t238 = (v8046 + v8038)
  t239 = (v8068 + v8060)
  t240 = (v8090 + v8082)
  t241 = (v8112 + v8104)
  t242 = (v7033 + v3025)
  t243 = (v8182 + v8174)
  t244 = (v8184 + v6185)
  t245 = (v8354 * v8352)
  t246 = (v8360 >> 0x20)
  t247 = (v8369 >> 0x3c)
  t248 = (v8362 >> (zext<64>(extract<7:0>(v8371)) & 0x3f))
  t249 = (v8378 ^ v8356)
  t250 = (v8385 * v8352)
  t251 = (v8392 ^ v8350)
  t252 = -(v8411)
  t253 = (v8425 + 0x8)
  t254 = (0xfffffffffffffff8 + (v8451 + v8427))
  t255 = (v8498 * v8396)
  t256 = (v8504 ^ v8500)
  t257 = ((v8515 == 0) ? v8494 : v8506)
  t258 = (v8536 * v8396)
  t259 = (v8350 ^ v8542)
  t260 = (v8544 ^ v8538)
  t261 = (v8558 * v8396)
  t262 = (v8564 - v8560)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2056)
  t278 = extract<55:48>(v2056)
  t279 = extract<47:40>(v2056)
  t280 = extract<39:32>(v2056)
  t281 = extract<31:24>(v2056)
  t282 = extract<23:16>(v2056)
  t283 = extract<15:8>(v2056)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2055)
  t299 = extract<55:48>(v2055)
  t300 = extract<47:40>(v2055)
  t301 = extract<39:32>(v2055)
  t302 = extract<31:24>(v2055)
  t303 = extract<23:16>(v2055)
  t304 = extract<15:8>(v2055)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2247)
  t320 = extract<55:48>(v2247)
  t321 = extract<47:40>(v2247)
  t322 = extract<39:32>(v2247)
  t323 = extract<31:24>(v2247)
  t324 = extract<23:16>(v2247)
  t325 = extract<15:8>(v2247)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = extract<63:56>(v2999)
  t348 = extract<55:48>(v2999)
  t349 = extract<47:40>(v2999)
  t350 = extract<39:32>(v2999)
  t351 = extract<31:24>(v2999)
  t352 = extract<23:16>(v2999)
  t353 = extract<15:8>(v2999)
  t354 = extract<63:56>(v3012)
  t355 = extract<55:48>(v3012)
  t356 = extract<47:40>(v3012)
  t357 = extract<39:32>(v3012)
  t358 = extract<31:24>(v3012)
  t359 = extract<23:16>(v3012)
  t360 = extract<15:8>(v3012)
  t361 = extract<63:56>(v3038)
  t362 = extract<55:48>(v3038)
  t363 = extract<47:40>(v3038)
  t364 = extract<39:32>(v3038)
  t365 = extract<31:24>(v3038)
  t366 = extract<23:16>(v3038)
  t367 = extract<15:8>(v3038)
  t368 = extract<63:56>(v3051)
  t369 = extract<55:48>(v3051)
  t370 = extract<47:40>(v3051)
  t371 = extract<39:32>(v3051)
  t372 = extract<31:24>(v3051)
  t373 = extract<23:16>(v3051)
  t374 = extract<15:8>(v3051)
  t375 = extract<63:56>(v3064)
  t376 = extract<55:48>(v3064)
  t377 = extract<47:40>(v3064)
  t378 = extract<39:32>(v3064)
  t379 = extract<31:24>(v3064)
  t380 = extract<23:16>(v3064)
  t381 = extract<15:8>(v3064)
  t382 = extract<63:56>(v3077)
  t383 = extract<55:48>(v3077)
  t384 = extract<47:40>(v3077)
  t385 = extract<39:32>(v3077)
  t386 = extract<31:24>(v3077)
  t387 = extract<23:16>(v3077)
  t388 = extract<15:8>(v3077)
  t389 = extract<63:56>(v3090)
  t390 = extract<55:48>(v3090)
  t391 = extract<47:40>(v3090)
  t392 = extract<39:32>(v3090)
  t393 = extract<31:24>(v3090)
  t394 = extract<23:16>(v3090)
  t395 = extract<15:8>(v3090)
  t396 = extract<63:56>(v3103)
  t397 = extract<55:48>(v3103)
  t398 = extract<47:40>(v3103)
  t399 = extract<39:32>(v3103)
  t400 = extract<31:24>(v3103)
  t401 = extract<23:16>(v3103)
  t402 = extract<15:8>(v3103)
  t403 = extract<63:56>(v3131)
  t404 = extract<55:48>(v3131)
  t405 = extract<47:40>(v3131)
  t406 = extract<39:32>(v3131)
  t407 = extract<31:24>(v3131)
  t408 = extract<23:16>(v3131)
  t409 = extract<15:8>(v3131)
  t410 = extract<63:56>(v3129)
  t411 = extract<55:48>(v3129)
  t412 = extract<47:40>(v3129)
  t413 = extract<39:32>(v3129)
  t414 = extract<31:24>(v3129)
  t415 = extract<23:16>(v3129)
  t416 = extract<15:8>(v3129)
  t417 = (extract<31:0>(v4208) + zext<?>(v4253))
  t418 = extract<31:0>((v4244 + (v4260 * 0x2)))
  t419 = (v4268 & extract<31:0>(v4235))
  t420 = (v4188 - v4181)
  t421 = ((v4259 + extract<31:0>(v4217)) + zext<?>(v4281))
  t422 = (v4188 - v4296)
  t423 = (v4287 - (v4271 + zext<?>(v4305)))
  t424 = extract<63:56>(v4340)
  t425 = extract<55:48>(v4340)
  t426 = extract<47:40>(v4340)
  t427 = extract<39:32>(v4340)
  t428 = extract<31:24>(v4340)
  t429 = extract<23:16>(v4340)
  t430 = extract<15:8>(v4340)
  t431 = extract<63:56>(v4387)
  t432 = extract<55:48>(v4387)
  t433 = extract<47:40>(v4387)
  t434 = extract<39:32>(v4387)
  t435 = extract<31:24>(v4387)
  t436 = extract<23:16>(v4387)
  t437 = extract<15:8>(v4387)
  t438 = extract<63:56>(v4684)
  t439 = extract<55:48>(v4684)
  t440 = extract<47:40>(v4684)
  t441 = extract<39:32>(v4684)
  t442 = extract<31:24>(v4684)
  t443 = extract<23:16>(v4684)
  t444 = extract<15:8>(v4684)
  t445 = (v4779 - v4786)
  t446 = extract<63:56>(v4438)
  t447 = extract<55:48>(v4438)
  t448 = extract<47:40>(v4438)
  t449 = extract<39:32>(v4438)
  t450 = extract<31:24>(v4438)
  t451 = extract<23:16>(v4438)
  t452 = extract<15:8>(v4438)
  t453 = (extract<31:0>(v4805) & extract<31:0>(v4726))
  t454 = extract<63:56>(v4865)
  t455 = extract<55:48>(v4865)
  t456 = extract<47:40>(v4865)
  t457 = extract<39:32>(v4865)
  t458 = extract<31:24>(v4864)
  t459 = extract<23:16>(v4864)
  t460 = extract<15:8>(v4864)
  t461 = extract<63:56>(v6082)
  t462 = extract<55:48>(v6082)
  t463 = extract<47:40>(v6082)
  t464 = extract<39:32>(v6082)
  t465 = extract<31:24>(v6082)
  t466 = extract<23:16>(v6082)
  t467 = extract<15:8>(v6082)
  t468 = extract<63:56>(v6185)
  t469 = extract<55:48>(v6185)
  t470 = extract<47:40>(v6185)
  t471 = extract<39:32>(v6185)
  t472 = extract<31:24>(v6185)
  t473 = extract<23:16>(v6185)
  t474 = extract<15:8>(v6185)
  t475 = extract<63:56>(v6307)
  t476 = extract<55:48>(v6307)
  t477 = extract<47:40>(v6307)
  t478 = extract<39:32>(v6307)
  t479 = extract<31:24>(v6307)
  t480 = extract<23:16>(v6307)
  t481 = extract<15:8>(v6307)
  t482 = extract<63:56>(v6716)
  t483 = extract<55:48>(v6716)
  t484 = extract<47:40>(v6716)
  t485 = extract<39:32>(v6716)
  t486 = extract<31:24>(v6716)
  t487 = extract<23:16>(v6716)
  t488 = extract<15:8>(v6716)
  t489 = extract<63:56>(v6741)
  t490 = extract<55:48>(v6741)
  t491 = extract<47:40>(v6741)
  t492 = extract<39:32>(v6741)
  t493 = extract<31:24>(v6741)
  t494 = extract<23:16>(v6741)
  t495 = extract<15:8>(v6741)
  t496 = extract<63:56>(v7010)
  t497 = extract<55:48>(v7010)
  t498 = extract<47:40>(v7010)
  t499 = extract<39:32>(v7010)
  t500 = extract<31:24>(v7010)
  t501 = extract<23:16>(v7010)
  t502 = extract<15:8>(v7010)
  t503 = extract<63:56>(v7047)
  t504 = extract<55:48>(v7047)
  t505 = extract<47:40>(v7047)
  t506 = extract<39:32>(v7047)
  t507 = extract<31:24>(v7047)
  t508 = extract<23:16>(v7047)
  t509 = extract<15:8>(v7047)
  t510 = extract<63:56>((v6741 - v7346))
  t511 = extract<55:48>((v6741 - v7346))
  t512 = extract<47:40>((v6741 - v7346))
  t513 = extract<39:32>((v6741 - v7346))
  t514 = extract<31:24>((v6741 - v7346))
  t515 = extract<23:16>((v6741 - v7346))
  t516 = extract<15:8>((v6741 - v7346))
  t517 = extract<63:56>(v7499)
  t518 = extract<55:48>(v7499)
  t519 = extract<47:40>(v7499)
  t520 = extract<39:32>(v7499)
  t521 = extract<31:24>(v7499)
  t522 = extract<23:16>(v7499)
  t523 = extract<15:8>(v7499)
  t524 = extract<63:56>(v7640)
  t525 = extract<55:48>(v7640)
  t526 = extract<47:40>(v7640)
  t527 = extract<39:32>(v7640)
  t528 = extract<31:24>(v7640)
  t529 = extract<23:16>(v7640)
  t530 = extract<15:8>(v7640)
  t531 = extract<63:56>(v7076)
  t532 = extract<55:48>(v7076)
  t533 = extract<47:40>(v7076)
  t534 = extract<39:32>(v7076)
  t535 = extract<31:24>(v7076)
  t536 = extract<23:16>(v7076)
  t537 = extract<15:8>(v7076)
  t538 = extract<63:56>(v7922)
  t539 = extract<55:48>(v7922)
  t540 = extract<47:40>(v7922)
  t541 = extract<39:32>(v7922)
  t542 = extract<31:24>(v7922)
  t543 = extract<23:16>(v7922)
  t544 = extract<15:8>(v7922)
  t545 = extract<63:56>(v8017)
  t546 = extract<55:48>(v8017)
  t547 = extract<47:40>(v8017)
  t548 = extract<39:32>(v8017)
  t549 = extract<31:24>(v8017)
  t550 = extract<23:16>(v8017)
  t551 = extract<15:8>(v8017)
  t552 = extract<63:56>(v8268)
  t553 = extract<55:48>(v8268)
  t554 = extract<47:40>(v8268)
  t555 = extract<39:32>(v8268)
  t556 = extract<31:24>(v8268)
  t557 = extract<23:16>(v8268)
  t558 = extract<15:8>(v8268)
  t559 = extract<63:56>(v8226)
  t560 = extract<55:48>(v8226)
  t561 = extract<47:40>(v8226)
  t562 = extract<39:32>(v8226)
  t563 = extract<31:24>(v8226)
  t564 = extract<23:16>(v8226)
  t565 = extract<15:8>(v8226)
  t566 = (v8425 & 0x7)
  t567 = (v8506 - v8494)
  t568 = extract<7:0>(v8560)
  t569 = (0x2 * extract<7:0>(v8560))
  t570 = (0x3 * extract<7:0>(v8560))
  t571 = (0x4 * extract<7:0>(v8560))
  t572 = (0x5 * extract<7:0>(v8560))
  t573 = (0x6 * extract<7:0>(v8560))
  t574 = (0x7 * extract<7:0>(v8560))
  t575 = (0x8 * extract<7:0>(v8560))
  t576 = (0x9 * extract<7:0>(v8560))
  t577 = (0xa * extract<7:0>(v8560))
  t578 = (0xb * extract<7:0>(v8560))
  t579 = (0xc * extract<7:0>(v8560))
  t580 = (0xd * extract<7:0>(v8560))
  t581 = (0xe * extract<7:0>(v8560))
  t582 = (0xf * extract<7:0>(v8560))
  t583 = (0x10 * extract<7:0>(v8560))
  t584 = (0x11 * extract<7:0>(v8560))
  t585 = (0x12 * extract<7:0>(v8560))
  t586 = (0x13 * extract<7:0>(v8560))
  t587 = (0x14 * extract<7:0>(v8560))
  t588 = (0x15 * extract<7:0>(v8560))
  t589 = (0x16 * extract<7:0>(v8560))
  t590 = (0x17 * extract<7:0>(v8560))
  t591 = (0x18 * extract<7:0>(v8560))
  t592 = (0x19 * extract<7:0>(v8560))
  t593 = (0x1a * extract<7:0>(v8560))
  t594 = (0x1b * extract<7:0>(v8560))
  t595 = (0x1c * extract<7:0>(v8560))
  t596 = (0x1d * extract<7:0>(v8560))
  t597 = (0x1e * extract<7:0>(v8560))
  t598 = (0x1f * extract<7:0>(v8560))
  t599 = (0x20 * extract<7:0>(v8560))
  t600 = (0x21 * extract<7:0>(v8560))
  t601 = (0x22 * extract<7:0>(v8560))
  t602 = (0x23 * extract<7:0>(v8560))
  t603 = (0x24 * extract<7:0>(v8560))
  t604 = (0x25 * extract<7:0>(v8560))
  t605 = (0x26 * extract<7:0>(v8560))
  t606 = (0x27 * extract<7:0>(v8560))
  t607 = (0x28 * extract<7:0>(v8560))
  t608 = (0x29 * extract<7:0>(v8560))
  t609 = (0x2a * extract<7:0>(v8560))
  t610 = (0x2b * extract<7:0>(v8560))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e17c8d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813123a2: mov rbp, rsp
    rbp = v2770;

    // 0x1813123ac: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1813123b4: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1813123d3: mov rdi, rsi
    rdi = v2807;

    // 0x181312413: mov r8, rcx
    r8 = v2882;

    // 0x181312430: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x181312451: mov rdi, rcx
    rdi = v2957;

    // 0x181312454: or rdi, r8
    rdi = v2970;

    // 0x181312457: imul rdx, rdi
    rdx = v2827;

    // 0x181312461: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x18131246a: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181312473: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18131247f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181312488: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181312494: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x1813124a0: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1813124af: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1813124be: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2247;

    // 0x1813124dc: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x1813124e4: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1813124ec: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x181312513: mov r9, rsi
    r9 = v2807;

    // 0x181312526: imul r10, rdi
    r10 = v3180;

    // 0x18131254b: mov r9, rsi
    r9 = v2807;

    // 0x18131255e: imul r10, rdi
    r10 = v3242;

    // 0x181312583: mov r8, rsi
    r8 = v2807;

    // 0x181312596: imul r9, rdi
    r9 = v3304;

    // 0x1813125bb: mov r8, rsi
    r8 = v2807;

    // 0x1813125ce: imul r9, rdi
    r9 = v3366;

    // 0x1813125f7: mov r8, rsi
    r8 = v2807;

    // 0x18131260a: imul r9, rdi
    r9 = v3439;

    // 0x18131262f: mov r8, rsi
    r8 = v2807;

    // 0x181312642: imul r9, rdi
    r9 = v3501;

    // 0x181312667: mov r8, rsi
    r8 = v2807;

    // 0x181312687: mov rcx, r11
    rcx = v2792;

    // 0x1813126a7: imul r9, rdi
    r9 = v3563;

    // 0x1813126ca: mov r9, rdx
    r9 = v3642;

    // 0x1813126dd: imul r10, rdi
    r10 = v3656;

    // 0x1813126ff: mov r8, rsi
    r8 = v2807;

    // 0x18131273c: imul r10, rdi
    r10 = v3710;

    // 0x181312751: mov r8, rsi
    r8 = v2807;

    // 0x181312764: imul r10, rdi
    r10 = v3791;

    // 0x1813127a9: imul r8, rdi
    r8 = v3862;

    // 0x1813127ee: mov r10, r13
    r10 = v3129;

    // 0x1813127f1: sub r10, rdx
    r10 = t1;

    // 0x1813127f4: add r10, rdi
    r10 = t2;

    // 0x181312801: add r8, r10
    r8 = t3;

    // 0x181312812: mov rax, r14
    rax = v2794;

    // 0x18131281c: mov r10, rcx
    r10 = v3581;

    // 0x181312825: sub rdi, r8
    rdi = v4018;

    // 0x181312845: lea rax, [r8 + rdx]
    rax = v3642;

    // 0x181312849: sub r14, r8
    r14 = v4053;

    // 0x18131284c: mov r8, qword ptr [rbp - 8]
    r8 = v2914;

    // 0x181312854: add rax, rbx
    rax = v4061;

    // 0x18131285b: sub r14, rbx
    r14 = v4063;

    // 0x18131286b: mov r15, rax
    r15 = v4106;

    // 0x18131286e: mov rax, qword ptr [rbp - 0x80]
    rax = v3133;

    // 0x181312872: mov r13, qword ptr [rbp - 0x20]
    r13 = v2999;

    // 0x181312876: lea r14, [rax + r13]
    r14 = v4118;

    // 0x18131287a: mov rdx, r14
    rdx = v4120;

    // 0x18131287d: mov r10, qword ptr [rbp - 0x48]
    r10 = v3064;

    // 0x181312881: lea rbx, [r14 + r10]
    rbx = t4;

    // 0x181312885: and r14, r10
    r14 = t5;

    // 0x181312888: add r14, r14
    r14 = t6;

    // 0x18131288b: mov rsi, rbx
    rsi = v4126;

    // 0x18131288e: sub rbx, r14
    rbx = t7;

    // 0x181312891: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2882;

    // 0x1813128a7: mov r15, rax
    r15 = v4116;

    // 0x1813128ad: and rdx, r14
    rdx = t8;

    // 0x1813128b0: and rsi, r14
    rsi = t9;

    // 0x1813128ba: mov r12, r13
    r12 = v4118;

    // 0x1813128bd: shr r12, 0x26
    r12 = t10;

    // 0x1813128c1: mov r13, r10
    r13 = v4124;

    // 0x1813128c4: shr r13, 0x26
    r13 = t11;

    // 0x1813128c8: mov rcx, rax
    rcx = v4116;

    // 0x1813128cf: mov rax, r10
    rax = v4124;

    // 0x1813128d2: shr rax, 0x25
    rax = t12;

    // 0x1813128d6: mov r10, rdx
    r10 = v4181;

    // 0x1813128d9: shr r10, 0x25
    r10 = t13;

    // 0x1813128e0: adc ecx, r12d
    rcx = t14;

    // 0x1813128e3: lea r10d, [r10 + rcx*2]
    r10 = t15;

    // 0x1813128e7: and r10d, eax
    r10 = t16;

    // 0x1813128ed: adc ecx, r13d
    rcx = t17;

    // 0x1813128f0: and rbx, r14
    rbx = t18;

    // 0x1813128f6: sbb ecx, r10d
    rcx = t19;

    // 0x181312907: shl rcx, 0x26
    rcx = t20;

    // 0x18131290b: or rcx, rbx
    rcx = t21;

    // 0x18131291f: mov r12, qword ptr [rbp - 0x10]
    r12 = v2794;

    // 0x181312926: add rax, qword ptr [rbp - 0x58]
    rax = t22;

    // 0x18131292a: sub rax, rcx
    rax = t23;

    // 0x181312937: add r10, rax
    r10 = t24;

    // 0x181312941: sub r9, rcx
    r9 = t25;

    // 0x181312948: sub r10, r9
    r10 = v4387;

    // 0x18131294b: add r9, rcx
    r9 = v4340;

    // 0x181312952: add r10, r9
    r10 = v4426;

    // 0x18131295f: mov r13, qword ptr [rbp - 0x20]
    r13 = v2999;

    // 0x181312963: mov rbx, r13
    rbx = v4448;

    // 0x181312966: xor rbx, r9
    rbx = t26;

    // 0x181312969: imul rbx, r9
    rbx = t27;

    // 0x18131296d: mov rcx, rbx
    rcx = v4459;

    // 0x181312970: shr rcx, 0x3c
    rcx = t28;

    // 0x181312974: mov rsi, rbx
    rsi = v4459;

    // 0x181312977: shr rsi, 0x20
    rsi = t29;

    // 0x18131297b: shr rsi, cl
    rsi = t30;

    // 0x181312988: mov r11, r13
    r11 = v4448;

    // 0x18131298b: xor r11, rdx
    r11 = t31;

    // 0x18131298e: imul r11, rdx
    r11 = t32;

    // 0x181312992: mov rcx, r11
    rcx = v4499;

    // 0x181312995: shr rcx, 0x3c
    rcx = t33;

    // 0x181312999: mov rax, r11
    rax = v4499;

    // 0x18131299c: shr rax, 0x20
    rax = t34;

    // 0x1813129a0: shr rax, cl
    rax = t35;

    // 0x1813129a3: xor rsi, rbx
    rsi = t36;

    // 0x1813129a6: imul rsi, r9
    rsi = t37;

    // 0x1813129aa: xor rax, r11
    rax = t38;

    // 0x1813129ad: imul rax, rdx
    rax = t39;

    // 0x1813129bb: mov r11, r13
    r11 = v4448;

    // 0x1813129be: xor r11, rdx
    r11 = t40;

    // 0x1813129c1: imul r11, rdx
    r11 = t41;

    // 0x1813129c5: mov rcx, r11
    rcx = v4561;

    // 0x1813129c8: shr rcx, 0x3c
    rcx = t42;

    // 0x1813129cc: mov r9, r11
    r9 = v4561;

    // 0x1813129cf: shr r9, 0x20
    r9 = t43;

    // 0x1813129d3: shr r9, cl
    r9 = t44;

    // 0x1813129d6: xor r9, r11
    r9 = t45;

    // 0x1813129d9: imul r9, rdx
    r9 = t46;

    // 0x1813129dd: xor r9, rax
    r9 = t47;

    // 0x1813129ea: mov r11, r13
    r11 = v4448;

    // 0x1813129ed: xor r11, rdx
    r11 = t48;

    // 0x1813129f0: imul r11, rdx
    r11 = t49;

    // 0x1813129f4: mov rcx, r11
    rcx = v4619;

    // 0x1813129f7: shr rcx, 0x3c
    rcx = t50;

    // 0x1813129fb: mov rbx, r11
    rbx = v4619;

    // 0x1813129fe: shr rbx, 0x20
    rbx = t51;

    // 0x181312a02: shr rbx, cl
    rbx = t52;

    // 0x181312a0f: xor rcx, r9
    rcx = t53;

    // 0x181312a12: xor rbx, r11
    rbx = t54;

    // 0x181312a15: imul rbx, rdx
    rbx = t55;

    // 0x181312a19: xor rbx, rax
    rbx = t56;

    // 0x181312a26: xor rdx, rbx
    rdx = t57;

    // 0x181312a29: xor rsi, rax
    rsi = t58;

    // 0x181312a3d: add r9, rsi
    r9 = t59;

    // 0x181312a42: or rdx, rcx
    rdx = t60;

    // 0x181312a45: sete bl
    rbx = t61;

    // 0x181312a52: mov r11, r13
    r11 = v4448;

    // 0x181312a55: xor r11, rdx
    r11 = t62;

    // 0x181312a58: imul r11, rdx
    r11 = t63;

    // 0x181312a5c: mov rcx, r11
    rcx = v4739;

    // 0x181312a5f: shr rcx, 0x3c
    rcx = t64;

    // 0x181312a63: mov r14, r11
    r14 = v4739;

    // 0x181312a66: shr r14, 0x20
    r14 = t65;

    // 0x181312a6a: shr r14, cl
    r14 = t66;

    // 0x181312a6d: xor r14, r11
    r14 = t67;

    // 0x181312a70: imul r14, rdx
    r14 = t68;

    // 0x181312a74: xor r14, rax
    r14 = t69;

    // 0x181312a86: sete cl
    rcx = t70;

    // 0x181312a89: mov r11, rcx
    r11 = v4803;

    // 0x181312a96: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3133;

    // 0x181312a9a: mov rdx, rsi
    rdx = v4809;

    // 0x181312a9d: xor rdx, rax
    rdx = v4807;

    // 0x181312aa4: mov rcx, rdx
    rcx = v4820;

    // 0x181312aab: mov r14, rdx
    r14 = v4820;

    // 0x181312ab5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4077;

    // 0x181312ab9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4155;

    // 0x181312ac1: and r11d, ebx
    r11 = t71;

    // 0x181312ad9: mov rdi, rsi
    rdi = v4809;

    // 0x181312adc: xor rdi, rdx
    rdi = v4894;

    // 0x181312ae3: mov rcx, rdi
    rcx = v4905;

    // 0x181312aea: mov rax, rdi
    rax = v4905;

    // 0x181312af1: shr rax, cl
    rax = v4920;

    // 0x181312b08: mov rdi, rsi
    rdi = v4809;

    // 0x181312b0b: xor rdi, rdx
    rdi = v4952;

    // 0x181312b12: mov rcx, rdi
    rcx = v4963;

    // 0x181312b19: mov r8, rdi
    r8 = v4963;

    // 0x181312b47: imul r9, r11
    r9 = t72;

    // 0x181312b57: mov r14, r12
    r14 = v4360;

    // 0x181312b5a: mov r15, qword ptr [rbp - 0x28]
    r15 = v3932;

    // 0x181312b6f: sub r10, r9
    r10 = t73;

    // 0x181312b86: mov r11, rsi
    r11 = v4809;

    // 0x181312b89: xor r11, r8
    r11 = v5092;

    // 0x181312b90: mov rcx, r11
    rcx = v5103;

    // 0x181312b97: mov rbx, r11
    rbx = v5103;

    // 0x181312b9e: shr rbx, cl
    rbx = v5118;

    // 0x181312bc0: mov rdi, rdx
    rdi = v5174;

    // 0x181312bcd: mov r8, rsi
    r8 = v4809;

    // 0x181312bd0: xor r8, rdx
    r8 = v5178;

    // 0x181312bd7: mov rcx, r8
    rcx = v5189;

    // 0x181312bde: mov r11, r8
    r11 = v5189;

    // 0x181312bfc: add r10, r9
    r10 = v5028;

    // 0x181312bff: sub r11, r10
    r11 = t74;

    // 0x181312c0c: add r12, r11
    r12 = t75;

    // 0x181312c13: add r12, r10
    r12 = v5256;

    // 0x181312c20: mov r15, qword ptr [rbp - 0x38]
    r15 = v3051;

    // 0x181312c24: mov rax, r15
    rax = v5296;

    // 0x181312c27: xor rax, r9
    rax = t76;

    // 0x181312c2a: imul rax, r9
    rax = t77;

    // 0x181312c2e: mov rcx, rax
    rcx = v5307;

    // 0x181312c31: shr rcx, 0x3c
    rcx = t78;

    // 0x181312c35: mov rsi, rax
    rsi = v5307;

    // 0x181312c38: shr rsi, 0x20
    rsi = t79;

    // 0x181312c3c: shr rsi, cl
    rsi = t80;

    // 0x181312c3f: xor rsi, rax
    rsi = t81;

    // 0x181312c4c: mov r10, r15
    r10 = v5296;

    // 0x181312c4f: xor r10, rdx
    r10 = t82;

    // 0x181312c52: imul r10, rdx
    r10 = t83;

    // 0x181312c56: mov rcx, r10
    rcx = v5354;

    // 0x181312c59: shr rcx, 0x3c
    rcx = t84;

    // 0x181312c5d: mov rax, r10
    rax = v5354;

    // 0x181312c60: shr rax, 0x20
    rax = t85;

    // 0x181312c64: shr rax, cl
    rax = t86;

    // 0x181312c67: imul rsi, r9
    rsi = t87;

    // 0x181312c6b: xor rax, r10
    rax = t88;

    // 0x181312c6e: imul rax, rdx
    rax = t89;

    // 0x181312c72: xor rsi, rax
    rsi = t90;

    // 0x181312c7f: mov r9, r15
    r9 = v5296;

    // 0x181312c82: xor r9, rdx
    r9 = t91;

    // 0x181312c85: imul r9, rdx
    r9 = t92;

    // 0x181312c89: mov rcx, r9
    rcx = v5416;

    // 0x181312c8c: shr rcx, 0x3c
    rcx = t93;

    // 0x181312c90: mov r10, r9
    r10 = v5416;

    // 0x181312c93: shr r10, 0x20
    r10 = t94;

    // 0x181312c97: shr r10, cl
    r10 = t95;

    // 0x181312ca4: xor rcx, rsi
    rcx = t96;

    // 0x181312ca7: xor r10, r9
    r10 = t97;

    // 0x181312caa: imul r10, rdx
    r10 = t98;

    // 0x181312cae: xor r10, rax
    r10 = t99;

    // 0x181312cbb: xor rsi, r10
    rsi = t100;

    // 0x181312cbe: or rsi, rcx
    rsi = t101;

    // 0x181312ccb: mov r9, r15
    r9 = v5296;

    // 0x181312cce: mov r11, r15
    r11 = v5296;

    // 0x181312cd1: xor r9, rdx
    r9 = t102;

    // 0x181312cd4: imul r9, rdx
    r9 = t103;

    // 0x181312cd8: mov rcx, r9
    rcx = v5501;

    // 0x181312cdb: shr rcx, 0x3c
    rcx = t104;

    // 0x181312cdf: mov r10, r9
    r10 = v5501;

    // 0x181312ce2: shr r10, 0x20
    r10 = t105;

    // 0x181312ce6: shr r10, cl
    r10 = t106;

    // 0x181312ce9: xor r10, r9
    r10 = t107;

    // 0x181312cec: imul r10, rdx
    r10 = t108;

    // 0x181312cf0: xor r10, rax
    r10 = t109;

    // 0x181312cfd: xor rcx, r10
    rcx = t110;

    // 0x181312d00: mov rdi, qword ptr [rbp - 8]
    rdi = v2914;

    // 0x181312d13: sub r15, r12
    r15 = t111;

    // 0x181312d24: or rcx, rsi
    rcx = t112;

    // 0x181312d2d: sete r9b
    r9 = t113;

    // 0x181312d3e: mov rsi, r11
    rsi = v5492;

    // 0x181312d41: xor rsi, rdx
    rsi = t114;

    // 0x181312d44: imul rsi, rdx
    rsi = t115;

    // 0x181312d48: mov rcx, rsi
    rcx = v5624;

    // 0x181312d4b: shr rcx, 0x3c
    rcx = t116;

    // 0x181312d4f: mov r10, rsi
    r10 = v5624;

    // 0x181312d52: shr r10, 0x20
    r10 = t117;

    // 0x181312d56: shr r10, cl
    r10 = t118;

    // 0x181312d59: xor r10, rsi
    r10 = t119;

    // 0x181312d5c: imul r10, rdx
    r10 = t120;

    // 0x181312d60: xor r10, rax
    r10 = t121;

    // 0x181312d63: sub r10, r12
    r10 = t122;

    // 0x181312d66: sub r10, r15
    r10 = v5671;

    // 0x181312d73: mov r11, r13
    r11 = v4448;

    // 0x181312d76: xor r11, rdx
    r11 = t123;

    // 0x181312d79: imul r11, rdx
    r11 = t124;

    // 0x181312d7d: mov rcx, r11
    rcx = v5698;

    // 0x181312d80: shr rcx, 0x3c
    rcx = t125;

    // 0x181312d84: mov rsi, r11
    rsi = v5698;

    // 0x181312d87: shr rsi, 0x20
    rsi = t126;

    // 0x181312d8b: shr rsi, cl
    rsi = t127;

    // 0x181312d98: add r8, r10
    r8 = t128;

    // 0x181312d9b: xor rsi, r11
    rsi = t129;

    // 0x181312d9e: imul rsi, rdx
    rsi = t130;

    // 0x181312dac: mov r11, r13
    r11 = v4448;

    // 0x181312daf: xor r11, rdx
    r11 = t131;

    // 0x181312db2: imul r11, rdx
    r11 = t132;

    // 0x181312db6: mov rcx, r11
    rcx = v5759;

    // 0x181312db9: shr rcx, 0x3c
    rcx = t133;

    // 0x181312dbd: mov r10, r11
    r10 = v5759;

    // 0x181312dc0: shr r10, 0x20
    r10 = t134;

    // 0x181312dc4: shr r10, cl
    r10 = t135;

    // 0x181312dc7: xor r10, r11
    r10 = t136;

    // 0x181312dca: imul r10, rdx
    r10 = t137;

    // 0x181312dce: xor r10, rsi
    r10 = t138;

    // 0x181312ddb: mov r11, r13
    r11 = v4448;

    // 0x181312dde: xor r11, rdx
    r11 = t139;

    // 0x181312de1: imul r11, rdx
    r11 = t140;

    // 0x181312de5: mov rcx, r11
    rcx = v5817;

    // 0x181312de8: shr rcx, 0x3c
    rcx = t141;

    // 0x181312dec: mov rbx, r11
    rbx = v5817;

    // 0x181312def: shr rbx, 0x20
    rbx = t142;

    // 0x181312df3: shr rbx, cl
    rbx = t143;

    // 0x181312e00: xor rcx, r10
    rcx = t144;

    // 0x181312e03: xor rbx, r11
    rbx = t145;

    // 0x181312e06: imul rbx, rdx
    rbx = t146;

    // 0x181312e0a: xor rbx, rsi
    rbx = t147;

    // 0x181312e17: xor r14, rbx
    r14 = t148;

    // 0x181312e1a: or r14, rcx
    r14 = t149;

    // 0x181312e27: mov r10, r13
    r10 = v4448;

    // 0x181312e2a: xor r10, rdx
    r10 = t150;

    // 0x181312e2d: imul r10, rdx
    r10 = t151;

    // 0x181312e31: mov rcx, r10
    rcx = v5900;

    // 0x181312e34: shr rcx, 0x3c
    rcx = t152;

    // 0x181312e38: mov r11, r10
    r11 = v5900;

    // 0x181312e3b: shr r11, 0x20
    r11 = t153;

    // 0x181312e3f: shr r11, cl
    r11 = t154;

    // 0x181312e42: xor r11, r10
    r11 = t155;

    // 0x181312e45: imul r11, rdx
    r11 = t156;

    // 0x181312e49: xor r11, rsi
    r11 = t157;

    // 0x181312e56: xor rcx, r11
    rcx = t158;

    // 0x181312e5d: mov rax, qword ptr [rbp - 0x18]
    rax = v2882;

    // 0x181312e6a: add r10, r12
    r10 = v5286;

    // 0x181312e77: sub rbx, r10
    rbx = t159;

    // 0x181312e87: or rcx, r14
    rcx = t160;

    // 0x181312e8a: sete dil
    rdi = t161;

    // 0x181312e98: mov r11, r13
    r11 = v4448;

    // 0x181312e9b: xor r11, rdx
    r11 = t162;

    // 0x181312e9e: imul r11, rdx
    r11 = t163;

    // 0x181312ea2: mov rcx, r11
    rcx = v6035;

    // 0x181312ea5: shr rcx, 0x3c
    rcx = t164;

    // 0x181312ea9: mov r14, r11
    r14 = v6035;

    // 0x181312eac: shr r14, 0x20
    r14 = t165;

    // 0x181312eb0: shr r14, cl
    r14 = t166;

    // 0x181312eb5: xor r14, r11
    r14 = t167;

    // 0x181312eb8: imul r14, rdx
    r14 = t168;

    // 0x181312ebc: xor r14, rsi
    r14 = t169;

    // 0x181312ec6: mov rcx, r14
    rcx = v6082;

    // 0x181312ec9: sub rcx, r12
    rcx = t170;

    // 0x181312ecc: sub rcx, r15
    rcx = v6102;

    // 0x181312ecf: sub rcx, r8
    rcx = v6110;

    // 0x181312ed2: sub rcx, rbx
    rcx = v6118;

    // 0x181312edf: add rax, rcx
    rax = t171;

    // 0x181312ee2: add r10, qword ptr [rbp - 0xc8]
    r10 = t172;

    // 0x181312ee9: add r10, rbx
    r10 = v6144;

    // 0x181312ef6: add rdx, r10
    rdx = t173;

    // 0x181312f04: add rdx, rax
    rdx = v6162;

    // 0x181312f0e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x181312f18: mov r10, qword ptr [rbp - 0x50]
    r10 = v3038;

    // 0x181312f1c: sub r13, r10
    r13 = t174;

    // 0x181312f2e: or rdi, qword ptr [rbp - 8]
    rdi = v5991;

    // 0x181312f36: mov rax, qword ptr [rbp - 0x60]
    rax = v2957;

    // 0x181312f3a: or rax, rsi
    rax = v6267;

    // 0x181312f3d: or rax, r9
    rax = v6269;

    // 0x181312f40: mov r14, r9
    r14 = v5606;

    // 0x181312f43: or rax, rdi
    rax = v6276;

    // 0x181312f4a: imul r13, rax
    r13 = v6219;

    // 0x181312f4e: add r13, r10
    r13 = t175;

    // 0x181312f55: mov r10, rcx
    r10 = v6204;

    // 0x181312f62: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2794;

    // 0x181312f7d: mov r9, rdx
    r9 = v6349;

    // 0x181312fdb: mov r11, qword ptr [rbp - 0x78]
    r11 = v3012;

    // 0x181312fdf: sub r11, rdi
    r11 = t176;

    // 0x181312ff1: mov r13, qword ptr [rbp - 0x28]
    r13 = v5220;

    // 0x181312ff5: or r8, r13
    r8 = v6467;

    // 0x181313006: lea rsi, [r11 + rdx]
    rsi = t177;

    // 0x18131300a: imul rsi, r8
    rsi = v6507;

    // 0x18131300e: sub rdx, rsi
    rdx = t178;

    // 0x181313011: add rsi, rdi
    rsi = t179;

    // 0x18131301a: mov r8, r9
    r8 = v6357;

    // 0x181313020: add r11, rdx
    r11 = t180;

    // 0x181313023: mov r9, r11
    r9 = v6553;

    // 0x181313026: sub rdx, rdi
    rdx = t181;

    // 0x181313037: lea rdi, [rdx + r8]
    rdi = t182;

    // 0x18131303b: add rcx, rdx
    rcx = t183;

    // 0x181313048: sub rdx, rsi
    rdx = t184;

    // 0x18131304b: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5578;

    // 0x181313056: mov r8, r9
    r8 = v6561;

    // 0x181313059: sub r8, rdx
    r8 = v6603;

    // 0x18131305c: sub rdi, rdx
    rdi = v6577;

    // 0x18131305f: sub rcx, rdx
    rcx = v6579;

    // 0x181313062: add rdx, rsi
    rdx = v6521;

    // 0x181313065: mov r15, r14
    r15 = v6283;

    // 0x181313073: sub rdi, r8
    rdi = v6613;

    // 0x181313076: sub rcx, r8
    rcx = v6621;

    // 0x181313079: add rdx, r8
    rdx = v6629;

    // 0x18131307c: mov r12, qword ptr [rbp - 8]
    r12 = v5991;

    // 0x181313084: sub rcx, rdi
    rcx = v6662;

    // 0x181313087: add rdx, rdi
    rdx = v6670;

    // 0x181313094: add rsi, rdx
    rsi = t185;

    // 0x181313097: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6064;

    // 0x1813130a2: add rsi, rcx
    rsi = v6702;

    // 0x1813130a5: mov r14, r10
    r14 = v6326;

    // 0x1813130ac: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3077;

    // 0x1813130b3: mov rdx, rcx
    rdx = v6737;

    // 0x1813130b6: neg rdx
    rdx = t186;

    // 0x1813130bd: mov r10, qword ptr [rbp - 0x50]
    r10 = v3038;

    // 0x1813130c1: sub r10, rcx
    r10 = t187;

    // 0x1813130c4: mov r9, rcx
    r9 = v6737;

    // 0x1813130c7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4865;

    // 0x1813130cb: imul rcx, r10
    rcx = t188;

    // 0x1813130cf: sub rdx, rcx
    rdx = t189;

    // 0x1813130d2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3103;

    // 0x1813130d9: add rsi, rdx
    rsi = t190;

    // 0x1813130e1: add rcx, rsi
    rcx = v6774;

    // 0x1813130e4: sub r10, rcx
    r10 = t191;

    // 0x1813130eb: add rax, rdx
    rax = t192;

    // 0x1813130ee: sub rax, rsi
    rax = v6820;

    // 0x1813130f1: sub rax, r13
    rax = v6828;

    // 0x1813130fe: add r8, rax
    r8 = t193;

    // 0x181313101: add rcx, r9
    rcx = t194;

    // 0x18131310c: add rcx, rax
    rcx = v6854;

    // 0x18131310f: sub r10, rax
    r10 = v6808;

    // 0x18131311c: mov r9, qword ptr [rbp - 0x48]
    r9 = v3064;

    // 0x181313120: imul rax, r9
    rax = t195;

    // 0x181313124: add r9, rdx
    r9 = t196;

    // 0x181313127: add rax, rdx
    rax = t197;

    // 0x18131312a: sub r9, rsi
    r9 = v6892;

    // 0x18131312d: sub rax, rsi
    rax = v6900;

    // 0x181313130: sub r9, r13
    r9 = v6908;

    // 0x181313133: sub rax, r13
    rax = v6916;

    // 0x181313136: sub r9, r8
    r9 = v6924;

    // 0x181313139: sub rax, r8
    rax = v6932;

    // 0x18131313c: mov rdx, r10
    rdx = v6876;

    // 0x181313143: add rcx, rdx
    rcx = v6868;

    // 0x181313146: sub r9, rdx
    r9 = v6940;

    // 0x181313149: sub rax, rdx
    rax = v6948;

    // 0x181313150: add rcx, r9
    rcx = v6962;

    // 0x181313153: sub rax, r9
    rax = v6978;

    // 0x18131315a: add rax, rcx
    rax = v6990;

    // 0x18131316b: mov r10, qword ptr [rbp - 0x30]
    r10 = v4865;

    // 0x18131316f: imul r15, r10
    r15 = t198;

    // 0x18131317d: imul rbx, r10
    rbx = t199;

    // 0x18131318b: mov r14, qword ptr [rbp - 0x58]
    r14 = v3129;

    // 0x18131318f: imul rax, r14
    rax = t200;

    // 0x181313197: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3051;

    // 0x18131319b: sub r14, rcx
    r14 = t201;

    // 0x18131319e: imul r14, qword ptr [rbp - 0x60]
    r14 = v7064;

    // 0x1813131a3: add r14, rcx
    r14 = t202;

    // 0x1813131a6: mov rax, qword ptr [rbp - 0x88]
    rax = v3581;

    // 0x1813131ad: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6397;

    // 0x1813131b8: sub rcx, rsi
    rcx = t203;

    // 0x1813131c9: add rcx, rax
    rcx = t204;

    // 0x1813131cc: imul r10, rcx
    r10 = t205;

    // 0x1813131d0: add rdx, r10
    rdx = t206;

    // 0x1813131d3: mov rax, qword ptr [rbp - 0xd8]
    rax = v6417;

    // 0x1813131da: sub rax, rdx
    rax = t207;

    // 0x1813131e7: add r8, rax
    r8 = t208;

    // 0x1813131ea: mov rax, qword ptr [rbp - 0x40]
    rax = v5051;

    // 0x1813131f2: mov rdx, r11
    rdx = v6597;

    // 0x1813131f5: mov r13, r11
    r13 = v6597;

    // 0x1813131f8: or r13, rax
    r13 = v7151;

    // 0x181313205: add rdi, rbx
    rdi = t209;

    // 0x18131320c: mov r11, rdi
    r11 = v7178;

    // 0x181313213: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6467;

    // 0x18131321a: or r9, rdx
    r9 = v7195;

    // 0x18131321d: mov r12, qword ptr [rbp - 0x90]
    r12 = v6283;

    // 0x181313224: or r9, r12
    r9 = v7197;

    // 0x181313227: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5220;

    // 0x18131322b: or r9, rdi
    r9 = v7206;

    // 0x18131322e: or r13, r12
    r13 = v7204;

    // 0x181313231: or r13, qword ptr [rbp - 0x18]
    r13 = v6249;

    // 0x181313235: or r13, rdi
    r13 = v7213;

    // 0x181313238: sub rbx, r11
    rbx = v7039;

    // 0x181313245: add rax, rbx
    rax = t210;

    // 0x181313250: lea rdx, [r10 + r8]
    rdx = v7119;

    // 0x181313254: sub rcx, rdx
    rcx = t211;

    // 0x18131325b: add r10, rsi
    r10 = t212;

    // 0x18131325e: mov rax, qword ptr [rbp - 0x70]
    rax = v6437;

    // 0x181313262: sub rax, r10
    rax = t213;

    // 0x181313265: sub rax, r8
    rax = v7300;

    // 0x181313268: sub rax, rdi
    rax = v7308;

    // 0x181313275: add rsi, rax
    rsi = t214;

    // 0x181313278: mov rax, qword ptr [rbp - 0x118]
    rax = v3090;

    // 0x18131327f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3077;

    // 0x181313286: sub rax, r11
    rax = t215;

    // 0x181313289: imul r9, rax
    r9 = v7338;

    // 0x181313291: add r9, r11
    r9 = t216;

    // 0x181313294: mov rax, r11
    rax = v7336;

    // 0x181313297: sub rax, r10
    rax = t217;

    // 0x18131329a: sub rax, r8
    rax = v7377;

    // 0x18131329d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5578;

    // 0x1813132a8: sub rcx, rdi
    rcx = v7278;

    // 0x1813132ab: sub rcx, rsi
    rcx = v7399;

    // 0x1813132b2: sub rax, rdi
    rax = v7385;

    // 0x1813132b5: sub rax, rsi
    rax = v7419;

    // 0x1813132b8: sub rax, rcx
    rax = v7427;

    // 0x1813132c5: add rax, r8
    rax = t218;

    // 0x1813132cd: add rdx, qword ptr [rbp - 0x38]
    rdx = t219;

    // 0x1813132d1: add rdx, rdi
    rdx = v7457;

    // 0x1813132d4: add rdx, rsi
    rdx = v7465;

    // 0x1813132d7: add rdx, rcx
    rdx = v7473;

    // 0x1813132e4: add rcx, rdx
    rcx = t220;

    // 0x1813132e7: add rcx, rax
    rcx = v7491;

    // 0x1813132ea: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x181313303: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3581;

    // 0x18131331b: imul rcx, qword ptr [rbp - 0x60]
    rcx = v7530;

    // 0x181313346: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3116;

    // 0x18131334d: mov r8, qword ptr [rbp - 0x68]
    r8 = v6349;

    // 0x181313362: mov rcx, qword ptr [rbp - 0x10]
    rcx = t221;

    // 0x181313366: add rax, rcx
    rax = t222;

    // 0x181313369: add rcx, r8
    rcx = t223;

    // 0x18131336c: mov r10, r8
    r10 = v7581;

    // 0x181313374: sub rax, rcx
    rax = v7596;

    // 0x181313377: add r9, rcx
    r9 = v7367;

    // 0x18131337a: mov r8, qword ptr [rbp - 0x98]
    r8 = v6064;

    // 0x181313385: add r9, rax
    r9 = v7626;

    // 0x181313390: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3133;

    // 0x181313394: mov rax, qword ptr [rbp - 0xb8]
    rax = v3103;

    // 0x18131339b: sub rax, rcx
    rax = v7661;

    // 0x1813133a2: add r13, rcx
    r13 = v7659;

    // 0x1813133ad: mov rax, qword ptr [rbp - 0x120]
    rax = v2852;

    // 0x1813133b4: or rax, qword ptr [rbp - 0x20]
    rax = v7694;

    // 0x1813133bb: or rax, r8
    rax = v7696;

    // 0x1813133be: imul rax, rdx
    rax = v7703;

    // 0x1813133e3: mov rsi, rcx
    rsi = v7659;

    // 0x1813133e6: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4340;

    // 0x1813133ed: sub rsi, rdx
    rsi = t224;

    // 0x1813133f0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6487;

    // 0x1813133f4: imul rdi, rsi
    rdi = v7762;

    // 0x1813133f8: lea rcx, [rdi + rdx]
    rcx = t225;

    // 0x1813133fc: mov r14, rdi
    r14 = v7772;

    // 0x1813133ff: mov rdi, rdx
    rdi = v7760;

    // 0x181313402: sub rax, rcx
    rax = t226;

    // 0x18131340f: add rdx, rax
    rdx = t227;

    // 0x181313416: add rcx, rdx
    rcx = v7776;

    // 0x181313419: add rdx, r14
    rdx = v7778;

    // 0x18131341c: sub rsi, rdx
    rsi = t228;

    // 0x18131341f: mov rax, qword ptr [rbp - 0x108]
    rax = v4387;

    // 0x181313426: sub rax, rdx
    rax = t229;

    // 0x181313429: mov r10, qword ptr [rbp - 0x50]
    r10 = v7047;

    // 0x18131342d: sub r10, rdx
    r10 = t230;

    // 0x181313430: sub r10, rdi
    r10 = t231;

    // 0x181313433: mov r9, qword ptr [rbp - 0x90]
    r9 = v6283;

    // 0x18131343e: add rcx, rsi
    rcx = v7804;

    // 0x181313441: sub rax, rsi
    rax = v7830;

    // 0x181313444: sub r10, rsi
    r10 = v7848;

    // 0x181313447: mov rsi, qword ptr [rbp - 8]
    rsi = v5991;

    // 0x18131344f: add rcx, rax
    rcx = v7862;

    // 0x181313452: sub r10, rax
    r10 = v7878;

    // 0x18131345f: add rax, r10
    rax = t232;

    // 0x181313466: add rax, rcx
    rax = v7892;

    // 0x18131347b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4684;

    // 0x181313482: sub rax, rdx
    rax = t233;

    // 0x181313489: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6082;

    // 0x181313490: sub rcx, rdx
    rcx = t234;

    // 0x181313493: sub rcx, rax
    rcx = v7959;

    // 0x181313496: mov rdi, rcx
    rdi = v7967;

    // 0x1813134a3: add rcx, rdi
    rcx = t235;

    // 0x1813134a6: add rdx, qword ptr [rbp - 0xc8]
    rdx = t236;

    // 0x1813134ad: add rdx, rax
    rdx = v7987;

    // 0x1813134ba: add rax, rdx
    rax = t237;

    // 0x1813134c1: add rax, rcx
    rax = v8005;

    // 0x1813134cc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7261;

    // 0x1813134d0: sub rbx, rdi
    rbx = v7243;

    // 0x1813134dd: add rax, rbx
    rax = t238;

    // 0x1813134e4: sub rbx, rax
    rbx = v8038;

    // 0x1813134f1: add rcx, rbx
    rcx = t239;

    // 0x1813134f8: sub rbx, rcx
    rbx = v8060;

    // 0x181313505: add rdx, rbx
    rdx = t240;

    // 0x18131350c: sub rbx, rdx
    rbx = v8082;

    // 0x181313519: add rsi, rbx
    rsi = t241;

    // 0x181313520: add r15, qword ptr [rbp - 0xc0]
    r15 = t242;

    // 0x181313527: add r15, qword ptr [rbp - 0x58]
    r15 = v8126;

    // 0x18131352b: add r15, rdi
    r15 = v8134;

    // 0x18131352e: add r15, rax
    r15 = v8142;

    // 0x181313531: add r15, rcx
    r15 = v8150;

    // 0x181313534: add r15, rdx
    r15 = v8158;

    // 0x181313537: add r15, rsi
    r15 = v8166;

    // 0x181313544: add rax, r15
    rax = t243;

    // 0x181313547: add rax, qword ptr [rbp - 0xf0]
    rax = t244;

    // 0x181313555: pop rbp
    rbp = v2057;

    // 0x1803ab6c9: mov rsp, r12
    rsp = v7507;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6307;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6716;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7010;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7499;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7640;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7675;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7722;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7076;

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
    rax = v7922;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801a11b4: mov rdi, rdx
    rdi = v8242;

    // 0x1801a11b7: mov rsi, rcx
    rsi = v8240;

    // 0x1801a11c4: mov rdx, rcx
    rdx = v8240;

    // 0x1801a11c7: imul rdx, rax
    rdx = t245;

    // 0x1801a11cb: mov rbx, rdx
    rbx = v8356;

    // 0x1801a11ce: shr rbx, 0x20
    rbx = t246;

    // 0x1801a11d2: mov rcx, rdx
    rcx = v8356;

    // 0x1801a11d5: shr rcx, 0x3c
    rcx = t247;

    // 0x1801a11d9: shr rbx, cl
    rbx = t248;

    // 0x1801a11dc: xor rbx, rdx
    rbx = t249;

    // 0x1801a11df: imul rbx, rax
    rbx = t250;

    // 0x1801a11e3: xor rbx, rsi
    rbx = t251;

    // 0x1801a11ef: mov rcx, rdi
    rcx = v8348;

    // 0x180292970: mov rax, rcx
    rax = v8411;

    // 0x180292973: neg rcx
    rcx = t252;

    // 0x180292997: movabs r11, 0x8101010101010100
    r11 = 0x8101010101010100;

    // 0x1802929a4: mov r9, r8
    r9 = v8443;

    // 0x1802929a7: add rax, 8
    rax = t253;

    // 0x1802929ab: add r9, rdx
    r9 = v8449;

    // 0x1802929b4: and rdx, r11
    rdx = v8469;

    // 0x180292a12: lea rax, [rax + rcx - 8]
    rax = t254;

    // 0x1801a1201: imul rdx, rbx
    rdx = t255;

    // 0x1801a120f: xor rcx, rdx
    rcx = t256;

    // 0x1801a1215: cmovae rcx, rax
    rcx = t257;

    // 0x1801a125f: imul rax, rbx
    rax = t258;

    // 0x1801a126d: xor rsi, rcx
    rsi = t259;

    // 0x1801a1270: xor rsi, rax
    rsi = t260;

    // 0x1801a127d: imul rax, rbx
    rax = t261;

    // 0x1801a1288: sub r9, rax
    r9 = t262;

    // 0x1801a128b: lea r8, [rsp + 0x20]
    r8 = 0x7fff001fedd0;

    // 0x1801a1290: xor ecx, ecx
    rcx = 0x0;

    // 0x1801a1292: mov rdx, rsi
    rdx = v8551;

    // 0x1801a1295: call r9
    rsp = 0x7fff001feda8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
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
    *(uint8_t*)0x7fff001fee7f = t270;
    *(uint8_t*)0x7fff001fee7e = t271;
    *(uint8_t*)0x7fff001fee7d = t272;
    *(uint8_t*)0x7fff001fee7c = t273;
    *(uint8_t*)0x7fff001fee7b = t274;
    *(uint8_t*)0x7fff001fee7a = t275;
    *(uint8_t*)0x7fff001fee79 = t276;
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
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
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
    *(uint8_t*)0x7fff001feebf = t284;
    *(uint8_t*)0x7fff001feebe = t285;
    *(uint8_t*)0x7fff001feebd = t286;
    *(uint8_t*)0x7fff001feebc = t287;
    *(uint8_t*)0x7fff001feebb = t288;
    *(uint8_t*)0x7fff001feeba = t289;
    *(uint8_t*)0x7fff001feeb9 = t290;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t291;
    *(uint8_t*)0x7fff001feec6 = t292;
    *(uint8_t*)0x7fff001feec5 = t293;
    *(uint8_t*)0x7fff001feec4 = t294;
    *(uint8_t*)0x7fff001feec3 = t295;
    *(uint8_t*)0x7fff001feec2 = t296;
    *(uint8_t*)0x7fff001feec1 = t297;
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
    *(uint8_t*)0x7fff001feee7 = t298;
    *(uint8_t*)0x7fff001feee6 = t299;
    *(uint8_t*)0x7fff001feee5 = t300;
    *(uint8_t*)0x7fff001feee4 = t301;
    *(uint8_t*)0x7fff001feee3 = t302;
    *(uint8_t*)0x7fff001feee2 = t303;
    *(uint8_t*)0x7fff001feee1 = t304;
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
    *(uint8_t*)0x7fff001feeff = t305;
    *(uint8_t*)0x7fff001feefe = t306;
    *(uint8_t*)0x7fff001feefd = t307;
    *(uint8_t*)0x7fff001feefc = t308;
    *(uint8_t*)0x7fff001feefb = t309;
    *(uint8_t*)0x7fff001feefa = t310;
    *(uint8_t*)0x7fff001feef9 = t311;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t312;
    *(uint8_t*)0x7fff001fef0e = t313;
    *(uint8_t*)0x7fff001fef0d = t314;
    *(uint8_t*)0x7fff001fef0c = t315;
    *(uint8_t*)0x7fff001fef0b = t316;
    *(uint8_t*)0x7fff001fef0a = t317;
    *(uint8_t*)0x7fff001fef09 = t318;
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
    *(uint8_t*)0x7fff001fef37 = t319;
    *(uint8_t*)0x7fff001fef36 = t320;
    *(uint8_t*)0x7fff001fef35 = t321;
    *(uint8_t*)0x7fff001fef34 = t322;
    *(uint8_t*)0x7fff001fef33 = t323;
    *(uint8_t*)0x7fff001fef32 = t324;
    *(uint8_t*)0x7fff001fef31 = t325;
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
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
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
    *(uint8_t*)0x7fff001fef7f = t333;
    *(uint8_t*)0x7fff001fef7e = t334;
    *(uint8_t*)0x7fff001fef7d = t335;
    *(uint8_t*)0x7fff001fef7c = t336;
    *(uint8_t*)0x7fff001fef7b = t337;
    *(uint8_t*)0x7fff001fef7a = t338;
    *(uint8_t*)0x7fff001fef79 = t339;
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
    *(uint8_t*)0x7fff001fefbf = t340;
    *(uint8_t*)0x7fff001fefbe = t341;
    *(uint8_t*)0x7fff001fefbd = t342;
    *(uint8_t*)0x7fff001fefbc = t343;
    *(uint8_t*)0x7fff001fefbb = t344;
    *(uint8_t*)0x7fff001fefba = t345;
    *(uint8_t*)0x7fff001fefb9 = t346;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e8a07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e17c9e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e17caf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813123a1: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813123f3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x8270842d9fa2c49f;

    // 0x1813123fa: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2852;

    // 0x18131240d: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x8270842d9fa2c4a0;

    // 0x181312416: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2882;

    // 0x181312426: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa52945f270698196;

    // 0x18131242c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x181312434: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xa4;
    *(uint8_t*)0x7fff001fed6e = 0x5f;
    *(uint8_t*)0x7fff001fed6d = 0xf8;
    *(uint8_t*)0x7fff001fed6c = 0x95;
    *(uint8_t*)0x7fff001fed6b = 0xb6;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0x30;
    *(uint64_t*)0x7fff001fed68 = v2927;

    // 0x181312447: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa52945f270698195;

    // 0x18131244d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2957;

    // 0x181312466: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t347;
    *(uint8_t*)0x7fff001fee16 = t348;
    *(uint8_t*)0x7fff001fee15 = t349;
    *(uint8_t*)0x7fff001fee14 = t350;
    *(uint8_t*)0x7fff001fee13 = t351;
    *(uint8_t*)0x7fff001fee12 = t352;
    *(uint8_t*)0x7fff001fee11 = t353;
    *(uint64_t*)0x7fff001fee10 = v2999;

    // 0x18131246f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t354;
    *(uint8_t*)0x7fff001fedbe = t355;
    *(uint8_t*)0x7fff001fedbd = t356;
    *(uint8_t*)0x7fff001fedbc = t357;
    *(uint8_t*)0x7fff001fedbb = t358;
    *(uint8_t*)0x7fff001fedba = t359;
    *(uint8_t*)0x7fff001fedb9 = t360;
    *(uint64_t*)0x7fff001fedb8 = v3012;

    // 0x181312478: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3025;

    // 0x181312484: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t361;
    *(uint8_t*)0x7fff001fede6 = t362;
    *(uint8_t*)0x7fff001fede5 = t363;
    *(uint8_t*)0x7fff001fede4 = t364;
    *(uint8_t*)0x7fff001fede3 = t365;
    *(uint8_t*)0x7fff001fede2 = t366;
    *(uint8_t*)0x7fff001fede1 = t367;
    *(uint64_t*)0x7fff001fede0 = v3038;

    // 0x181312490: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t368;
    *(uint8_t*)0x7fff001fedfe = t369;
    *(uint8_t*)0x7fff001fedfd = t370;
    *(uint8_t*)0x7fff001fedfc = t371;
    *(uint8_t*)0x7fff001fedfb = t372;
    *(uint8_t*)0x7fff001fedfa = t373;
    *(uint8_t*)0x7fff001fedf9 = t374;
    *(uint64_t*)0x7fff001fedf8 = v3051;

    // 0x18131249c: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v3064;

    // 0x1813124a8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t382;
    *(uint8_t*)0x7fff001fed86 = t383;
    *(uint8_t*)0x7fff001fed85 = t384;
    *(uint8_t*)0x7fff001fed84 = t385;
    *(uint8_t*)0x7fff001fed83 = t386;
    *(uint8_t*)0x7fff001fed82 = t387;
    *(uint8_t*)0x7fff001fed81 = t388;
    *(uint64_t*)0x7fff001fed80 = v3077;

    // 0x1813124b7: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t389;
    *(uint8_t*)0x7fff001fed1e = t390;
    *(uint8_t*)0x7fff001fed1d = t391;
    *(uint8_t*)0x7fff001fed1c = t392;
    *(uint8_t*)0x7fff001fed1b = t393;
    *(uint8_t*)0x7fff001fed1a = t394;
    *(uint8_t*)0x7fff001fed19 = t395;
    *(uint64_t*)0x7fff001fed18 = v3090;

    // 0x1813124c6: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t396;
    *(uint8_t*)0x7fff001fed7e = t397;
    *(uint8_t*)0x7fff001fed7d = t398;
    *(uint8_t*)0x7fff001fed7c = t399;
    *(uint8_t*)0x7fff001fed7b = t400;
    *(uint8_t*)0x7fff001fed7a = t401;
    *(uint8_t*)0x7fff001fed79 = t402;
    *(uint64_t*)0x7fff001fed78 = v3103;

    // 0x1813124d5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3116;

    // 0x1813124f4: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3133;

    // 0x181312502: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001fed0f = t375;
    *(uint8_t*)0x7fff001fed0e = t376;
    *(uint8_t*)0x7fff001fed0d = t377;
    *(uint8_t*)0x7fff001fed0c = t378;
    *(uint8_t*)0x7fff001fed0b = t379;
    *(uint8_t*)0x7fff001fed0a = t380;
    *(uint8_t*)0x7fff001fed09 = t381;
    *(uint64_t*)0x7fff001fed08 = v3064;

    // 0x18131253a: mov qword ptr [r9 + rax], rcx
    *(uint8_t*)0x7fff001fed0f = t382;
    *(uint8_t*)0x7fff001fed0e = t383;
    *(uint8_t*)0x7fff001fed0d = t384;
    *(uint8_t*)0x7fff001fed0c = t385;
    *(uint8_t*)0x7fff001fed0b = t386;
    *(uint8_t*)0x7fff001fed0a = t387;
    *(uint8_t*)0x7fff001fed09 = t388;
    *(uint64_t*)0x7fff001fed08 = v3077;

    // 0x181312572: mov qword ptr [r9 + rax], r8
    *(uint8_t*)0x7fff001fed0f = t403;
    *(uint8_t*)0x7fff001fed0e = t404;
    *(uint8_t*)0x7fff001fed0d = t405;
    *(uint8_t*)0x7fff001fed0c = t406;
    *(uint8_t*)0x7fff001fed0b = t407;
    *(uint8_t*)0x7fff001fed0a = t408;
    *(uint8_t*)0x7fff001fed09 = t409;
    *(uint64_t*)0x7fff001fed08 = v3131;

    // 0x1813125aa: mov qword ptr [r8 + rax], rdx
    *(uint64_t*)0x7fff001fed08 = v3116;

    // 0x1813125e2: mov qword ptr [r8 + rax], r13
    *(uint8_t*)0x7fff001fed0f = t410;
    *(uint8_t*)0x7fff001fed0e = t411;
    *(uint8_t*)0x7fff001fed0d = t412;
    *(uint8_t*)0x7fff001fed0c = t413;
    *(uint8_t*)0x7fff001fed0b = t414;
    *(uint8_t*)0x7fff001fed0a = t415;
    *(uint8_t*)0x7fff001fed09 = t416;
    *(uint64_t*)0x7fff001fed08 = v3129;

    // 0x1813125e6: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t410;
    *(uint8_t*)0x7fff001fedde = t411;
    *(uint8_t*)0x7fff001feddd = t412;
    *(uint8_t*)0x7fff001feddc = t413;
    *(uint8_t*)0x7fff001feddb = t414;
    *(uint8_t*)0x7fff001fedda = t415;
    *(uint8_t*)0x7fff001fedd9 = t416;
    *(uint64_t*)0x7fff001fedd8 = v3129;

    // 0x18131261e: mov qword ptr [r8 + rax], rbx
    *(uint8_t*)0x7fff001fed0f = t347;
    *(uint8_t*)0x7fff001fed0e = t348;
    *(uint8_t*)0x7fff001fed0d = t349;
    *(uint8_t*)0x7fff001fed0c = t350;
    *(uint8_t*)0x7fff001fed0b = t351;
    *(uint8_t*)0x7fff001fed0a = t352;
    *(uint8_t*)0x7fff001fed09 = t353;
    *(uint64_t*)0x7fff001fed08 = v2999;

    // 0x181312656: mov qword ptr [r8 + rax], r15
    *(uint8_t*)0x7fff001fed0f = t396;
    *(uint8_t*)0x7fff001fed0e = t397;
    *(uint8_t*)0x7fff001fed0d = t398;
    *(uint8_t*)0x7fff001fed0c = t399;
    *(uint8_t*)0x7fff001fed0b = t400;
    *(uint8_t*)0x7fff001fed0a = t401;
    *(uint8_t*)0x7fff001fed09 = t402;
    *(uint64_t*)0x7fff001fed08 = v3103;

    // 0x1813126ab: mov qword ptr [r9 + r8], r10
    *(uint64_t*)0x7fff001fed08 = v3602;

    // 0x1813126ee: mov qword ptr [rax + r10], r8
    *(uint64_t*)0x7fff001fed08 = v3583;

    // 0x181312740: mov qword ptr [r10 + r9], r8
    *(uint64_t*)0x7fff001fed08 = v3747;

    // 0x181312787: mov word ptr [r8 + rax], bx
    *(uint16_t*)0x7fff001fed08 = 0xbb97;

    // 0x1813127ad: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3581;

    // 0x1813127c4: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xfa846451789bc9f7;

    // 0x1813127d7: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xfa846451789bc9f8;

    // 0x1813127dd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3932;

    // 0x181312815: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x181312857: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4077;

    // 0x181312899: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4155;

    // 0x1813128b3: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1813128dd: cmp rdx, r15
    *(bytes<0>*)<sym> = v4181;

    // 0x1813128e0: adc ecx, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x1813128e3: lea r10d, [r10 + rcx*2]
    *(bytes<0>*)<sym> = t418;

    // 0x1813128e7: and r10d, eax
    *(bytes<0>*)<sym> = t419;

    // 0x1813128ea: cmp rsi, rdx
    *(bytes<0>*)<sym> = t420;

    // 0x1813128ed: adc ecx, r13d
    *(bytes<0>*)<sym> = t421;

    // 0x1813128f3: cmp rsi, rbx
    *(bytes<0>*)<sym> = t422;

    // 0x1813128f6: sbb ecx, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x181312903: mov qword ptr [rax + r11], r9
    *(uint64_t*)0x7fff001fed08 = v3728;

    // 0x18131290e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t424;
    *(uint8_t*)0x7fff001fed36 = t425;
    *(uint8_t*)0x7fff001fed35 = t426;
    *(uint8_t*)0x7fff001fed34 = t427;
    *(uint8_t*)0x7fff001fed33 = t428;
    *(uint8_t*)0x7fff001fed32 = t429;
    *(uint8_t*)0x7fff001fed31 = t430;
    *(uint64_t*)0x7fff001fed30 = v4340;

    // 0x18131293a: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t431;
    *(uint8_t*)0x7fff001fed2e = t432;
    *(uint8_t*)0x7fff001fed2d = t433;
    *(uint8_t*)0x7fff001fed2c = t434;
    *(uint8_t*)0x7fff001fed2b = t435;
    *(uint8_t*)0x7fff001fed2a = t436;
    *(uint8_t*)0x7fff001fed29 = t437;
    *(uint64_t*)0x7fff001fed28 = v4387;

    // 0x181312a2c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t438;
    *(uint8_t*)0x7fff001fed3e = t439;
    *(uint8_t*)0x7fff001fed3d = t440;
    *(uint8_t*)0x7fff001fed3c = t441;
    *(uint8_t*)0x7fff001fed3b = t442;
    *(uint8_t*)0x7fff001fed3a = t443;
    *(uint8_t*)0x7fff001fed39 = t444;
    *(uint64_t*)0x7fff001fed38 = v4684;

    // 0x181312a83: cmp r14, rax
    *(bytes<0>*)<sym> = t445;

    // 0x181312abd: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001fed0f = t446;
    *(uint8_t*)0x7fff001fed0e = t447;
    *(uint8_t*)0x7fff001fed0d = t448;
    *(uint8_t*)0x7fff001fed0c = t449;
    *(uint8_t*)0x7fff001fed0b = t450;
    *(uint8_t*)0x7fff001fed0a = t451;
    *(uint8_t*)0x7fff001fed09 = t452;
    *(uint64_t*)0x7fff001fed08 = v4438;

    // 0x181312ac1: and r11d, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x181312ac4: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v4865;

    // 0x181312b61: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5051;

    // 0x181312bba: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d9f4ed279d74ad0;

    // 0x181312bee: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5220;

    // 0x181312d19: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5578;

    // 0x181312e7d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5991;

    // 0x181312ebf: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t461;
    *(uint8_t*)0x7fff001fed4e = t462;
    *(uint8_t*)0x7fff001fed4d = t463;
    *(uint8_t*)0x7fff001fed4c = t464;
    *(uint8_t*)0x7fff001fed4b = t465;
    *(uint8_t*)0x7fff001fed4a = t466;
    *(uint8_t*)0x7fff001fed49 = t467;
    *(uint64_t*)0x7fff001fed48 = v6082;

    // 0x181312ef9: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6064;

    // 0x181312f07: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t468;
    *(uint8_t*)0x7fff001fed46 = t469;
    *(uint8_t*)0x7fff001fed45 = t470;
    *(uint8_t*)0x7fff001fed44 = t471;
    *(uint8_t*)0x7fff001fed43 = t472;
    *(uint8_t*)0x7fff001fed42 = t473;
    *(uint8_t*)0x7fff001fed41 = t474;
    *(uint64_t*)0x7fff001fed40 = v6185;

    // 0x181312f15: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v6185;

    // 0x181312f2a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6231;

    // 0x181312f32: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6249;

    // 0x181312f46: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6285;

    // 0x181312f51: mov qword ptr [rcx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v6307;

    // 0x181312f80: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x6a;
    *(uint8_t*)0x7fff001fedce = 0x20;
    *(uint8_t*)0x7fff001fedcd = 0xdf;
    *(uint8_t*)0x7fff001fedcc = 0xb8;
    *(uint8_t*)0x7fff001fedcb = 0xa;
    *(uint8_t*)0x7fff001fedca = 0x37;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v6349;

    // 0x181312faf: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xaf;
    *(uint8_t*)0x7fff001fed56 = 0x32;
    *(uint8_t*)0x7fff001fed55 = 0xaa;
    *(uint8_t*)0x7fff001fed54 = 0x2b;
    *(uint8_t*)0x7fff001fed53 = 0x4d;
    *(uint8_t*)0x7fff001fed52 = 0x77;
    *(uint8_t*)0x7fff001fed51 = 0x25;
    *(uint64_t*)0x7fff001fed50 = v6397;

    // 0x181312fc3: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x4f;
    *(uint8_t*)0x7fff001fed5e = 0xb7;
    *(uint8_t*)0x7fff001fed5d = 0x87;
    *(uint8_t*)0x7fff001fed5c = 0x6f;
    *(uint8_t*)0x7fff001fed5b = 0x19;
    *(uint8_t*)0x7fff001fed5a = 0x6b;
    *(uint8_t*)0x7fff001fed59 = 0x19;
    *(uint64_t*)0x7fff001fed58 = v6417;

    // 0x181312fd7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x97;
    *(uint8_t*)0x7fff001fedc6 = 0x6c;
    *(uint8_t*)0x7fff001fedc5 = 0xed;
    *(uint8_t*)0x7fff001fedc4 = 0x6f;
    *(uint8_t*)0x7fff001fedc3 = 0x48;
    *(uint8_t*)0x7fff001fedc2 = 0x32;
    *(uint8_t*)0x7fff001fedc1 = 0x1a;
    *(uint64_t*)0x7fff001fedc0 = v6437;

    // 0x181312fea: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6467;

    // 0x181312ff8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6487;

    // 0x181313068: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6283;

    // 0x1813130a8: mov qword ptr [r10 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t482;
    *(uint8_t*)0x7fff001fee7e = t483;
    *(uint8_t*)0x7fff001fee7d = t484;
    *(uint8_t*)0x7fff001fee7c = t485;
    *(uint8_t*)0x7fff001fee7b = t486;
    *(uint8_t*)0x7fff001fee7a = t487;
    *(uint8_t*)0x7fff001fee79 = t488;
    *(uint64_t*)0x7fff001fee78 = v6716;

    // 0x1813130b9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
    *(uint64_t*)0x7fff001fee20 = v6741;

    // 0x18131315d: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t496;
    *(uint8_t*)0x7fff001feebe = t497;
    *(uint8_t*)0x7fff001feebd = t498;
    *(uint8_t*)0x7fff001feebc = t499;
    *(uint8_t*)0x7fff001feebb = t500;
    *(uint8_t*)0x7fff001feeba = t501;
    *(uint8_t*)0x7fff001feeb9 = t502;
    *(uint64_t*)0x7fff001feeb8 = v7010;

    // 0x181313193: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t503;
    *(uint8_t*)0x7fff001fede6 = t504;
    *(uint8_t*)0x7fff001fede5 = t505;
    *(uint8_t*)0x7fff001fede4 = t506;
    *(uint8_t*)0x7fff001fede3 = t507;
    *(uint8_t*)0x7fff001fede2 = t508;
    *(uint8_t*)0x7fff001fede1 = t509;
    *(uint64_t*)0x7fff001fede0 = v7047;

    // 0x1813131bb: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xaf;
    *(uint8_t*)0x7fff001fedfe = 0x33;
    *(uint8_t*)0x7fff001fedfd = 0x2a;
    *(uint8_t*)0x7fff001fedfc = 0x2a;
    *(uint8_t*)0x7fff001fedfb = 0x4d;
    *(uint8_t*)0x7fff001fedfa = 0x97;
    *(uint8_t*)0x7fff001fedf9 = 0x15;
    *(uint64_t*)0x7fff001fedf8 = v7088;

    // 0x18131320f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7178;

    // 0x18131324c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7261;

    // 0x18131328d: sub qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t510;
    *(uint8_t*)0x7fff001fee26 = t511;
    *(uint8_t*)0x7fff001fee25 = t512;
    *(uint8_t*)0x7fff001fee24 = t513;
    *(uint8_t*)0x7fff001fee23 = t514;
    *(uint8_t*)0x7fff001fee22 = t515;
    *(uint8_t*)0x7fff001fee21 = t516;
    *(uint64_t*)0x7fff001fee20 = t221;

    // 0x1813132f1: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t517;
    *(uint8_t*)0x7fff001feec6 = t518;
    *(uint8_t*)0x7fff001feec5 = t519;
    *(uint8_t*)0x7fff001feec4 = t520;
    *(uint8_t*)0x7fff001feec3 = t521;
    *(uint8_t*)0x7fff001feec2 = t522;
    *(uint8_t*)0x7fff001feec1 = t523;
    *(uint64_t*)0x7fff001feec0 = v7499;

    // 0x18131333e: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7558;

    // 0x181313388: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t524;
    *(uint8_t*)0x7fff001fef0e = t525;
    *(uint8_t*)0x7fff001fef0d = t526;
    *(uint8_t*)0x7fff001fef0c = t527;
    *(uint8_t*)0x7fff001fef0b = t528;
    *(uint8_t*)0x7fff001fef0a = t529;
    *(uint8_t*)0x7fff001fef09 = t530;
    *(uint64_t*)0x7fff001fef08 = v7640;

    // 0x1813133a5: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7675;

    // 0x1813133c5: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7722;

    // 0x1813133cd: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t531;
    *(uint8_t*)0x7fff001fef66 = t532;
    *(uint8_t*)0x7fff001fef65 = t533;
    *(uint8_t*)0x7fff001fef64 = t534;
    *(uint8_t*)0x7fff001fef63 = t535;
    *(uint8_t*)0x7fff001fef62 = t536;
    *(uint8_t*)0x7fff001fef61 = t537;
    *(uint64_t*)0x7fff001fef60 = v7076;

    // 0x181313469: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t538;
    *(uint8_t*)0x7fff001fefb6 = t539;
    *(uint8_t*)0x7fff001fefb5 = t540;
    *(uint8_t*)0x7fff001fefb4 = t541;
    *(uint8_t*)0x7fff001fefb3 = t542;
    *(uint8_t*)0x7fff001fefb2 = t543;
    *(uint8_t*)0x7fff001fefb1 = t544;
    *(uint64_t*)0x7fff001fefb0 = v7922;

    // 0x1813134c4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t545;
    *(uint8_t*)0x7fff001fefde = t546;
    *(uint8_t*)0x7fff001fefdd = t547;
    *(uint8_t*)0x7fff001fefdc = t548;
    *(uint8_t*)0x7fff001fefdb = t549;
    *(uint8_t*)0x7fff001fefda = t550;
    *(uint8_t*)0x7fff001fefd9 = t551;
    *(uint64_t*)0x7fff001fefd8 = v8017;

    // 0x1803ab6cc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ab6d1;

    // 0x1803ab6d9: call 0x1801a11aa
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1803ab6de;

    // 0x1801a11aa: push rsi
    *(uint8_t*)0x7fff001feff7 = t552;
    *(uint8_t*)0x7fff001feff6 = t553;
    *(uint8_t*)0x7fff001feff5 = t554;
    *(uint8_t*)0x7fff001feff4 = t555;
    *(uint8_t*)0x7fff001feff3 = t556;
    *(uint8_t*)0x7fff001feff2 = t557;
    *(uint8_t*)0x7fff001feff1 = t558;
    *(uint64_t*)0x7fff001feff0 = v8268;

    // 0x1801a11ab: push rdi
    *(uint8_t*)0x7fff001fefef = t559;
    *(uint8_t*)0x7fff001fefee = t560;
    *(uint8_t*)0x7fff001fefed = t561;
    *(uint8_t*)0x7fff001fefec = t562;
    *(uint8_t*)0x7fff001fefeb = t563;
    *(uint8_t*)0x7fff001fefea = t564;
    *(uint8_t*)0x7fff001fefe9 = t565;
    *(uint64_t*)0x7fff001fefe8 = v8226;

    // 0x1801a11ac: push rbx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8260;

    // 0x1801a11e6: test rdi, rdi
    *(bytes<0>*)<sym> = v8348;

    // 0x180292976: test rax, 7
    *(bytes<0>*)<sym> = t566;

    // 0x1802929bd: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801a1212: cmp rcx, rax
    *(bytes<0>*)<sym> = t567;

    // 0x1801a1219: test rcx, rcx
    *(bytes<0>*)<sym> = v8521;

    // 0x1801a124e: mov word ptr [rsp + rcx*2 + 0x20], 0
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint16_t*)0x7fff001fedd0 = 0x0;

    // 0x1801a1295: call r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0x1a;
    *(uint8_t*)0x7fff001feda9 = 0x12;
    *(uint64_t*)0x7fff001feda8 = 0x1801a1298;

    // 0xf7788d58ef89ecc7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xf7788d58ef89ecc9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xf7788d58ef89eccb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xf7788d58ef89eccd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xf7788d58ef89eccf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xf7788d58ef89ecd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xf7788d58ef89ecd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xf7788d58ef89ecd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xf7788d58ef89ecd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xf7788d58ef89ecd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xf7788d58ef89ecdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xf7788d58ef89ecdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xf7788d58ef89ecdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xf7788d58ef89ece1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xf7788d58ef89ece3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xf7788d58ef89ece5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xf7788d58ef89ece7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xf7788d58ef89ece9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xf7788d58ef89eceb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xf7788d58ef89eced: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xf7788d58ef89ecef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xf7788d58ef89ecf1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xf7788d58ef89ecf3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xf7788d58ef89ecf5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xf7788d58ef89ecf7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xf7788d58ef89ecf9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xf7788d58ef89ecfb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xf7788d58ef89ecfd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xf7788d58ef89ecff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xf7788d58ef89ed01: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xf7788d58ef89ed03: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xf7788d58ef89ed05: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xf7788d58ef89ed07: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xf7788d58ef89ed09: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xf7788d58ef89ed0b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xf7788d58ef89ed0d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xf7788d58ef89ed0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xf7788d58ef89ed11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xf7788d58ef89ed13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xf7788d58ef89ed15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xf7788d58ef89ed17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xf7788d58ef89ed19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xf7788d58ef89ed1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;
```
