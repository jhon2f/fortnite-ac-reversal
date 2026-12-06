# Devirtualized pseudocode — chain bdll_1803fa36c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fa36c` |
| seed | `0x290839d93a1122c7` |
| insns_emulated | `3697` |
| expected_insns | `932` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5fbf0a025a96b397` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 938 |
| raw mem_writes | 6510 |
| stmts after lifting | 2276 |
| constant-only writes before fold | 1047 |
| constant-only writes after fold  | 1047 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 558 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x5fbf0a025a969f0f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x536a9f795e9f23da
   r13 = 0xc5a353d40d43d772
   rsp = 0x7fff001feef8
   rip = 0x5fbf0a025a96b399
```

## CSE common sub-expressions

```
    t1 = (v2799 + v2851)
    t2 = (v2799 >> 0x23)
    t3 = (v2873 & v2864)
    t4 = zext<?>(v2890)
    t5 = (v2891 << 0x23)
    t6 = (v2875 - v2906)
    t7 = (v2908 + v2899)
    t8 = (v2937 ^ v2935)
    t9 = (v2939 * v2935)
   t10 = (v2950 >> 0x3c)
   t11 = (v2976 >> 0x12)
   t12 = zext<?>(v2987)
   t13 = (v2980 >> (zext<64>(extract<7:0>(v2952)) & 0x3f))
   t14 = (v2990 ^ v2946)
   t15 = (v3009 * v2935)
   t16 = (v3024 ^ v3022)
   t17 = (v3026 * v3022)
   t18 = (v3037 >> 0x3c)
   t19 = (v3046 >> 0x12)
   t20 = zext<?>(v3057)
   t21 = (v3050 >> (zext<64>(extract<7:0>(v3039)) & 0x3f))
   t22 = (v3060 ^ v3033)
   t23 = (v3067 * v3022)
   t24 = (v3080 ^ v3078)
   t25 = (v3082 * v3078)
   t26 = (v3093 >> 0x3c)
   t27 = (v3102 >> 0x12)
   t28 = zext<?>(v3113)
   t29 = (v3106 >> (zext<64>(extract<7:0>(v3095)) & 0x3f))
   t30 = (v3116 ^ v3089)
   t31 = (v3007 ^ v2057)
   t32 = (v3020 ^ v3074)
   t33 = (v3123 * v3078)
   t34 = (v3185 + v3163)
   t35 = (v3181 ^ v3074)
   t36 = concat(0x0, ((v3219 == 1) ? 0x1 : 0x0))
   t37 = (v3225 ^ v3223)
   t38 = (v3227 * v3223)
   t39 = (v3238 >> 0x3c)
   t40 = (v3247 >> 0x12)
   t41 = zext<?>(v3258)
   t42 = (v3251 >> (zext<64>(extract<7:0>(v3240)) & 0x3f))
   t43 = (v3261 ^ v3234)
   t44 = (v3268 * v3223)
   t45 = (v3275 ^ v3074)
   t46 = concat(0x0, ((v3301 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3305)
   t48 = (v3315 ^ v3313)
   t49 = (v3317 * v3313)
   t50 = (v3328 >> 0x3c)
   t51 = (v3337 >> 0x12)
   t52 = zext<?>(v3348)
   t53 = (v3341 >> (zext<64>(extract<7:0>(v3330)) & 0x3f))
   t54 = (v3351 ^ v3324)
   t55 = (v3358 * v3313)
   t56 = (v3365 ^ v3074)
   t57 = concat(0x0, ((v3384 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3390)
   t59 = (v3195 * v3391)
   t60 = (v3645 - v3409)
   t61 = (v3655 + v3409)
   t62 = (v4034 - v4026)
   t63 = (v4044 + v4036)
   t64 = (v4097 ^ v4095)
   t65 = (v4099 * v4095)
   t66 = (v4110 >> 0x3c)
   t67 = (v4138 >> 0x6)
   t68 = zext<?>(v4149)
   t69 = (v4142 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t70 = (v4152 ^ v4106)
   t71 = (v4167 * v4095)
   t72 = (v4180 ^ v4178)
   t73 = (v4182 * v4178)
   t74 = (v4193 >> 0x3c)
   t75 = (v4202 >> 0x6)
   t76 = zext<?>(v4213)
   t77 = (v4206 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
   t78 = (v4216 ^ v4189)
   t79 = (v4223 * v4178)
   t80 = (v4270 - v4159)
   t81 = (v4230 ^ v4174)
   t82 = concat(0x0, ((v4321 == 1) ? 0x1 : 0x0))
   t83 = (v4327 ^ v4325)
   t84 = (v4329 * v4325)
   t85 = (v4340 >> 0x3c)
   t86 = (v4349 >> 0x6)
   t87 = zext<?>(v4362)
   t88 = (v4355 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t89 = zext<?>(v4372)
   t90 = (v4365 ^ v4336)
   t91 = (v4380 * v4325)
   t92 = (v4387 ^ v4174)
   t93 = concat(0x0, ((v4413 == 1) ? 0x1 : 0x0))
   t94 = (v4419 ^ v4417)
   t95 = (v4421 * v4417)
   t96 = (v4432 >> 0x3c)
   t97 = (v4441 >> 0x6)
   t98 = zext<?>(v4459)
   t99 = (v4452 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
  t100 = (v4462 ^ v4428)
  t101 = (v4469 * v4417)
  t102 = (v4476 ^ v4174)
  t103 = concat(0x0, ((v4502 == 1) ? 0x1 : 0x0))
  t104 = (v2801 ^ v4506)
  t105 = (v4508 * v4506)
  t106 = (v4519 >> 0x3c)
  t107 = (v4528 >> 0x6)
  t108 = zext<?>(v4539)
  t109 = (v4532 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
  t110 = zext<?>(v4549)
  t111 = zext<?>(v4557)
  t112 = (v4542 ^ v4515)
  t113 = (v4576 * v4506)
  t114 = (v4583 ^ v4174)
  t115 = (v4605 - v4280)
  t116 = (v4607 - v4297)
  t117 = (v4636 + v4628)
  t118 = (v4650 ^ v4646)
  t119 = (v4652 * v4646)
  t120 = (v4663 >> 0x3c)
  t121 = (v4691 >> 0x20)
  t122 = zext<?>(v4702)
  t123 = (v4695 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
  t124 = (v4705 ^ v4659)
  t125 = (v4721 ^ v4719)
  t126 = (v4723 * v4719)
  t127 = (v4734 >> 0x3c)
  t128 = (v4743 >> 0x20)
  t129 = zext<?>(v4754)
  t130 = (v4747 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
  t131 = (v4712 * v4646)
  t132 = (v4757 ^ v4730)
  t133 = (v4768 * v4719)
  t134 = (v4638 * v4558)
  t135 = (v4615 + v4779)
  t136 = (v4794 + v4796)
  t137 = (v4806 - v4798)
  t138 = (v4775 ^ v4764)
  t139 = concat(0x0, ((v4855 == 1) ? 0x1 : 0x0))
  t140 = (v4868 ^ v4866)
  t141 = (v4870 * v4866)
  t142 = (v4881 >> 0x3c)
  t143 = (v4890 >> 0x20)
  t144 = zext<?>(v4901)
  t145 = (v4894 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
  t146 = (v4904 ^ v4877)
  t147 = (v4911 * v4866)
  t148 = zext<?>(v4922)
  t149 = zext<?>(v4925)
  t150 = (v4918 ^ v4764)
  t151 = concat(0x0, ((v4955 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v4959)
  t153 = (v4971 ^ v4969)
  t154 = (v4973 * v4969)
  t155 = (v4984 >> 0x3c)
  t156 = (v4993 >> 0x20)
  t157 = zext<?>(v5004)
  t158 = (v4997 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
  t159 = (v5007 ^ v4980)
  t160 = (v5014 * v4969)
  t161 = (v5021 ^ v4764)
  t162 = concat(0x0, ((v5040 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v5055)
  t164 = zext<?>(v5063)
  t165 = (v4648 ^ v5073)
  t166 = (v5075 * v5073)
  t167 = (v5086 >> 0x3c)
  t168 = (v5095 >> 0x20)
  t169 = zext<?>(v5106)
  t170 = (v5099 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t171 = (v5109 ^ v5082)
  t172 = (v5116 * v5073)
  t173 = (v5123 ^ v4764)
  t174 = (v5145 - v4796)
  t175 = (v5147 - v4297)
  t176 = (v5155 - v4779)
  t177 = (v5163 - v4829)
  t178 = (v5179 + v5171)
  t179 = (v4798 + v5191)
  t180 = (v5204 + v4829)
  t181 = (v5220 + v5212)
  t182 = (v5181 * v5071)
  t183 = (v5222 + v5232)
  t184 = (v5277 - v5284)
  t185 = (v5294 + v5286)
  t186 = concat(extract<63:8>(v5025), 0x4a)
  t187 = concat(extract<63:8>(v5286), 0x0)
  t188 = concat(extract<63:8>(v5286), 0x4a)
  t189 = (v5340 * v5284)
  t190 = (v5346 * v5342)
  t191 = (v5342 * v5352)
  t192 = (v5354 + v5284)
  t193 = (v5284 * v5352)
  t194 = (v5296 + v5348)
  t195 = (v5366 + v5348)
  t196 = (v5358 + v5388)
  t197 = (v5378 - v5388)
  t198 = (v5400 * v5230)
  t199 = (v5408 + v5392)
  t200 = concat(extract<63:8>(v4779), 0x0)
  t201 = zext<?>(v5491)
  t202 = concat(extract<63:8>(v5503), 0x1)
  t203 = concat(extract<63:8>(v5503), 0x0)
  t204 = (v5446 + v5485)
  t205 = (v5485 * v5450)
  t206 = (v5446 - v5534)
  t207 = (v5538 + v5542)
  t208 = (v5542 + v3145)
  t209 = (v5534 + v5452)
  t210 = (v5574 * v5550)
  t211 = (v5558 - v5576)
  t212 = (v5550 - v5576)
  t213 = (v5566 + v5576)
  t214 = (v5588 - v5604)
  t215 = (v5596 + v5604)
  t216 = (v5608 * v5230)
  t217 = (v5616 + v5624)
  t218 = concat(extract<63:8>(v5628), 0x4a)
  t219 = zext<?>(v5658)
  t220 = (v5333 * v5487)
  t221 = (v5670 * v5666)
  t222 = (v5666 * v5676)
  t223 = (v5678 + v5487)
  t224 = -(v5487)
  t225 = (v5487 * v5676)
  t226 = (v5690 + v5672)
  t227 = (v5698 + v5672)
  t228 = (v5682 + v5718)
  t229 = (v5710 - v5718)
  t230 = (v5730 * v5230)
  t231 = (v5749 + v5722)
  t232 = zext<?>(v5772)
  t233 = (v5782 * v5773)
  t234 = (v5786 + v5489)
  t235 = zext<?>(v5934)
  t236 = zext<?>(v5949)
  t237 = zext<?>(v5960)
  t238 = zext<?>(v6021)
  t239 = zext<?>(v6185)
  t240 = zext<?>(v6202)
  t241 = zext<?>(v6210)
  t242 = zext<?>(v6332)
  t243 = (v6353 + v4587)
  t244 = zext<?>(v6369)
  t245 = zext<?>(v6372)
  t246 = zext<?>(v6380)
  t247 = zext<?>(v6383)
  t248 = zext<?>(v6391)
  t249 = (v6410 + v5127)
  t250 = zext<?>(v6434)
  t251 = zext<?>(v6437)
  t252 = zext<?>(v6454)
  t253 = zext<?>(v6457)
  t254 = zext<?>(v6486)
  t255 = zext<?>(v6495)
  t256 = zext<?>(v6504)
  t257 = zext<?>(v6515)
  t258 = zext<?>(v6520)
  t259 = zext<?>(v6529)
  t260 = zext<?>(v6538)
  t261 = zext<?>(v6543)
  t262 = zext<?>(v6569)
  t263 = zext<?>(v6574)
  t264 = zext<?>(v6590)
  t265 = zext<?>(v6610)
  t266 = zext<?>(v6613)
  t267 = zext<?>(v6630)
  t268 = zext<?>(v6633)
  t269 = zext<?>(v6641)
  t270 = zext<?>(v6644)
  t271 = (v6652 >> 0x1f)
  t272 = zext<?>(v6663)
  t273 = zext<?>(v6666)
  t274 = zext<?>(v6682)
  t275 = zext<?>(v6691)
  t276 = zext<?>(v6700)
  t277 = zext<?>(v6708)
  t278 = zext<?>(v6716)
  t279 = zext<?>(v6725)
  t280 = (v6361 >> 0x20)
  t281 = zext<?>(v6755)
  t282 = zext<?>(v6772)
  t283 = zext<?>(v6781)
  t284 = (v6418 >> 0x20)
  t285 = zext<?>(v6793)
  t286 = zext<?>(v6810)
  t287 = zext<?>(v6819)
  t288 = zext<?>(v6828)
  t289 = zext<?>(v6841)
  t290 = zext<?>(v6850)
  t291 = zext<?>(v6859)
  t292 = (v6872 + v3163)
  t293 = zext<?>(v6890)
  t294 = (v6654 >> 0x3e)
  t295 = concat(extract<63:8>(v6898), (extract<7:0>(v6898) + zext<?>(v6907)))
  t296 = zext<?>(v7016)
  t297 = zext<?>(v7019)
  t298 = zext<?>(v7027)
  t299 = zext<?>(v7035)
  t300 = zext<?>(v7050)
  t301 = (v6880 >> 0x20)
  t302 = zext<?>(v7097)
  t303 = zext<?>(v7112)
  t304 = (v7142 * v7144)
  t305 = (v7150 * v7144)
  t306 = (v7152 + v7156)
  t307 = (v7152 - v7160)
  t308 = (v7172 + v7164)
  t309 = (v7164 - v7182)
  t310 = (v7186 + v7156)
  t311 = (v7194 * v6513)
  t312 = (v7186 - v7196)
  t313 = (v7208 + v7200)
  t314 = (v7200 - v7218)
  t315 = (v7222 + v7156)
  t316 = (v7230 * v5230)
  t317 = (v7146 + v7073)
  t318 = (v7242 + v7160)
  t319 = (v7250 + v7182)
  t320 = (v7258 + v7196)
  t321 = (v7266 + v7218)
  t322 = (v7274 + v7238)
  t323 = (v7290 + v7282)
  t324 = (v7292 + v6915)
  t325 = zext<?>(v7518)
  t326 = (v7542 * v7540)
  t327 = (v7548 >> 0x20)
  t328 = (v7557 >> 0x3c)
  t329 = (v7550 >> (zext<64>(extract<7:0>(v7559)) & 0x3f))
  t330 = (v7566 ^ v7544)
  t331 = (v7573 * v7540)
  t332 = (v7580 ^ v7532)
  t333 = zext<?>(v7604)
  t334 = zext<?>(v7609)
  t335 = zext<?>(v7625)
  t336 = zext<?>(v7630)
  t337 = zext<?>(v7638)
  t338 = zext<?>(v7676)
  t339 = zext<?>(v7681)
  t340 = (v7699 * v7595)
  t341 = -(v7701)
  t342 = (v7717 * v7595)
  t343 = -(v7719)
  t344 = (v7746 * v7748)
  t345 = -(v7750)
  t346 = (v7766 * v7538)
  t347 = (v7774 ^ v7534)
  t348 = (v7776 ^ v7768)
  t349 = (v7790 * v7536)
  t350 = (v7796 - v7792)
  t351 = extract<63:56>(v2059)
  t352 = extract<55:48>(v2059)
  t353 = extract<47:40>(v2059)
  t354 = extract<39:32>(v2059)
  t355 = extract<31:24>(v2059)
  t356 = extract<23:16>(v2059)
  t357 = extract<15:8>(v2059)
  t358 = extract<63:56>(v2050)
  t359 = extract<55:48>(v2050)
  t360 = extract<47:40>(v2050)
  t361 = extract<39:32>(v2050)
  t362 = extract<31:24>(v2050)
  t363 = extract<23:16>(v2050)
  t364 = extract<15:8>(v2050)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2048)
  t373 = extract<55:48>(v2048)
  t374 = extract<47:40>(v2048)
  t375 = extract<39:32>(v2048)
  t376 = extract<31:24>(v2048)
  t377 = extract<23:16>(v2048)
  t378 = extract<15:8>(v2048)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2054)
  t394 = extract<55:48>(v2054)
  t395 = extract<47:40>(v2054)
  t396 = extract<39:32>(v2054)
  t397 = extract<31:24>(v2054)
  t398 = extract<23:16>(v2054)
  t399 = extract<15:8>(v2054)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2247)
  t408 = extract<55:48>(v2247)
  t409 = extract<47:40>(v2247)
  t410 = extract<39:32>(v2247)
  t411 = extract<31:24>(v2247)
  t412 = extract<23:16>(v2247)
  t413 = extract<15:8>(v2247)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2053)
  t422 = extract<55:48>(v2053)
  t423 = extract<47:40>(v2053)
  t424 = extract<39:32>(v2053)
  t425 = extract<31:24>(v2053)
  t426 = extract<23:16>(v2053)
  t427 = extract<15:8>(v2053)
  t428 = extract<63:56>(v2057)
  t429 = extract<55:48>(v2057)
  t430 = extract<47:40>(v2057)
  t431 = extract<39:32>(v2057)
  t432 = extract<31:24>(v2057)
  t433 = extract<23:16>(v2057)
  t434 = extract<15:8>(v2057)
  t435 = extract<63:56>(v2799)
  t436 = extract<55:48>(v2799)
  t437 = extract<47:40>(v2799)
  t438 = extract<39:32>(v2799)
  t439 = extract<31:24>(v2799)
  t440 = extract<23:16>(v2799)
  t441 = extract<15:8>(v2799)
  t442 = (v2875 - v2851)
  t443 = (extract<31:0>(v2866) + zext<?>(v2884))
  t444 = extract<31:0>(v2952)
  t445 = extract<31:0>(v3039)
  t446 = extract<31:0>(v3095)
  t447 = extract<63:56>(v3130)
  t448 = extract<55:48>(v3130)
  t449 = extract<47:40>(v3130)
  t450 = extract<39:32>(v3130)
  t451 = extract<31:24>(v3130)
  t452 = extract<23:16>(v3130)
  t453 = extract<15:8>(v3130)
  t454 = extract<63:56>(v3145)
  t455 = extract<55:48>(v3145)
  t456 = extract<47:40>(v3145)
  t457 = extract<39:32>(v3145)
  t458 = extract<31:24>(v3145)
  t459 = extract<23:16>(v3145)
  t460 = extract<15:8>(v3145)
  t461 = extract<63:56>(v3163)
  t462 = extract<55:48>(v3163)
  t463 = extract<47:40>(v3163)
  t464 = extract<39:32>(v3163)
  t465 = extract<31:24>(v3163)
  t466 = extract<23:16>(v3163)
  t467 = extract<15:8>(v3163)
  t468 = (v3197 - v3204)
  t469 = extract<31:0>(v3240)
  t470 = (v3279 - v3286)
  t471 = (extract<31:0>(v3221) & extract<31:0>(v3303))
  t472 = extract<31:0>(v3330)
  t473 = (v3369 - v3376)
  t474 = (extract<31:0>(v3388) & v3305)
  t475 = extract<63:56>(v3391)
  t476 = extract<55:48>(v3391)
  t477 = extract<47:40>(v3391)
  t478 = extract<39:32>(v3391)
  t479 = extract<31:24>(v3390)
  t480 = extract<23:16>(v3390)
  t481 = extract<15:8>(v3390)
  t482 = extract<63:56>(v3409)
  t483 = extract<55:48>(v3409)
  t484 = extract<47:40>(v3409)
  t485 = extract<39:32>(v3409)
  t486 = extract<31:24>(v3409)
  t487 = extract<23:16>(v3409)
  t488 = extract<15:8>(v3409)
  t489 = extract<31:0>(v4112)
  t490 = extract<31:0>(v4195)
  t491 = extract<63:56>(v4159)
  t492 = extract<55:48>(v4159)
  t493 = extract<47:40>(v4159)
  t494 = extract<39:32>(v4159)
  t495 = extract<31:24>(v4159)
  t496 = extract<23:16>(v4159)
  t497 = extract<15:8>(v4159)
  t498 = (v4299 - v4306)
  t499 = extract<31:0>(v4342)
  t500 = (extract<31:0>(v4323) & 0x1)
  t501 = (v4391 - v4398)
  t502 = extract<31:0>(v4434)
  t503 = (v4480 - v4487)
  t504 = extract<31:0>(v4521)
  t505 = (extract<31:0>(v4504) & extract<31:0>(v4415))
  t506 = (v4549 & v4372)
  t507 = extract<63:56>(v4558)
  t508 = extract<55:48>(v4558)
  t509 = extract<47:40>(v4558)
  t510 = extract<39:32>(v4558)
  t511 = extract<31:24>(v4557)
  t512 = extract<23:16>(v4557)
  t513 = extract<15:8>(v4557)
  t514 = extract<63:56>(v4587)
  t515 = extract<55:48>(v4587)
  t516 = extract<47:40>(v4587)
  t517 = extract<39:32>(v4587)
  t518 = extract<31:24>(v4587)
  t519 = extract<23:16>(v4587)
  t520 = extract<15:8>(v4587)
  t521 = extract<63:56>(v4297)
  t522 = extract<55:48>(v4297)
  t523 = extract<47:40>(v4297)
  t524 = extract<39:32>(v4297)
  t525 = extract<31:24>(v4297)
  t526 = extract<23:16>(v4297)
  t527 = extract<15:8>(v4297)
  t528 = extract<31:0>(v4665)
  t529 = extract<31:0>(v4736)
  t530 = (v4833 - v4840)
  t531 = ((v4855 == 1) ? 0x1 : 0x0)
  t532 = extract<31:0>(v4857)
  t533 = extract<31:0>(v4883)
  t534 = (v4922 & 0x1)
  t535 = (v4933 - v4940)
  t536 = extract<31:0>(v4957)
  t537 = ((v4955 == 1) ? 0x1 : 0x0)
  t538 = extract<31:0>(v4986)
  t539 = (v5025 - v5032)
  t540 = ((v5040 == 1) ? 0x1 : 0x0)
  t541 = extract<31:0>(v5044)
  t542 = (v4959 & extract<31:0>(v5044))
  t543 = (v5055 & v4925)
  t544 = extract<31:0>(v5088)
  t545 = extract<63:56>(v5127)
  t546 = extract<55:48>(v5127)
  t547 = extract<47:40>(v5127)
  t548 = extract<39:32>(v5127)
  t549 = extract<31:24>(v5127)
  t550 = extract<23:16>(v5127)
  t551 = extract<15:8>(v5127)
  t552 = extract<63:56>(v5236)
  t553 = extract<55:48>(v5236)
  t554 = extract<47:40>(v5236)
  t555 = extract<39:32>(v5236)
  t556 = extract<31:24>(v5236)
  t557 = extract<23:16>(v5236)
  t558 = extract<15:8>(v5236)
  t559 = extract<63:56>(v5412)
  t560 = extract<55:48>(v5412)
  t561 = extract<47:40>(v5412)
  t562 = extract<39:32>(v5412)
  t563 = extract<31:24>(v5412)
  t564 = extract<23:16>(v5412)
  t565 = extract<15:8>(v5412)
  t566 = extract<31:0>(v2058)
  t567 = extract<63:56>(v5628)
  t568 = extract<55:48>(v5628)
  t569 = extract<47:40>(v5628)
  t570 = extract<39:32>(v5628)
  t571 = extract<31:24>(v5628)
  t572 = extract<23:16>(v5628)
  t573 = extract<15:8>(v5628)
  t574 = (0x4a & v4557)
  t575 = extract<63:56>(v5230)
  t576 = extract<55:48>(v5230)
  t577 = extract<47:40>(v5230)
  t578 = extract<39:32>(v5230)
  t579 = extract<31:24>(v5063)
  t580 = extract<23:16>(v5063)
  t581 = extract<15:8>(v5063)
  t582 = extract<63:56>(v5753)
  t583 = extract<55:48>(v5753)
  t584 = extract<47:40>(v5753)
  t585 = extract<39:32>(v5753)
  t586 = extract<31:24>(v5753)
  t587 = extract<23:16>(v5753)
  t588 = extract<15:8>(v5753)
  t589 = (v5658 | v5063)
  t590 = extract<63:56>(v5790)
  t591 = extract<55:48>(v5790)
  t592 = extract<47:40>(v5790)
  t593 = extract<39:32>(v5790)
  t594 = extract<31:24>(v5790)
  t595 = extract<23:16>(v5790)
  t596 = extract<15:8>(v5790)
  t597 = (0x9f33cab1 * v3390)
  t598 = (v5934 + 0xa6cc6c37)
  t599 = (0x67437f8b - v5949)
  t600 = (v5960 + v5949)
  t601 = (0xeec5f90d - v6021)
  t602 = (0x774e046 | v5491)
  t603 = (v5491 - v6202)
  t604 = extract<31:24>(v6210)
  t605 = extract<23:16>(v6210)
  t606 = extract<15:8>(v6210)
  t607 = (v6202 - v6021)
  t608 = (v6369 & 0x1)
  t609 = (v6380 & extract<31:0>(v5044))
  t610 = (v6383 & v6372)
  t611 = extract<31:24>(v6391)
  t612 = extract<23:16>(v6391)
  t613 = extract<15:8>(v6391)
  t614 = extract<7:0>(v6391)
  t615 = extract<31:0>(v6361)
  t616 = (v6434 - v6021)
  t617 = extract<31:0>(v6418)
  t618 = (v6454 - v6021)
  t619 = (v6437 - v6332)
  t620 = (v6457 - v6332)
  t621 = (v6021 + v6332)
  t622 = (v6486 * v4557)
  t623 = (v6495 - v6515)
  t624 = (v6504 + v6515)
  t625 = (v6520 * v6391)
  t626 = (v6529 + v6538)
  t627 = (0x9c306533 * v3390)
  t628 = (v6569 + 0xd5ba86bc)
  t629 = (0xdf4df30b - v6574)
  t630 = extract<31:0>((v6575 + v6599))
  t631 = (0x9716f036 - v6610)
  t632 = extract<31:0>(v6628)
  t633 = (v6630 & 0x7fffffff)
  t634 = extract<31:0>((0x2664 + v6628))
  t635 = (v6641 & 0x7fffffff)
  t636 = extract<31:0>(v6656)
  t637 = (v6663 & 0x7fffffff)
  t638 = (v6644 - v6633)
  t639 = (extract<31:0>(v6656) + zext<?>(v6676))
  t640 = (v6644 - v6574)
  t641 = (0x7fffffff & v6682)
  t642 = (v6682 << 0x1f)
  t643 = (v6691 + v6708)
  t644 = (v6716 - v6590)
  t645 = (extract<31:0>(v6748) - v6610)
  t646 = (v6755 - v6725)
  t647 = (v6772 * v4557)
  t648 = (extract<31:0>(v6786) - v6610)
  t649 = (v6793 - v6725)
  t650 = (v6810 - v6781)
  t651 = (v6819 * v6391)
  t652 = (v6610 + v6725)
  t653 = (v6841 + v6781)
  t654 = (v6850 + v6828)
  t655 = (v6700 >> 0x1)
  t656 = (v6700 - v6666)
  t657 = extract<63:56>(v6915)
  t658 = extract<55:48>(v6915)
  t659 = extract<47:40>(v6915)
  t660 = extract<39:32>(v6915)
  t661 = extract<31:24>(v6915)
  t662 = extract<23:16>(v6915)
  t663 = extract<15:8>(v6915)
  t664 = extract<63:56>(v6928)
  t665 = extract<55:48>(v6928)
  t666 = extract<47:40>(v6928)
  t667 = extract<39:32>(v6928)
  t668 = extract<31:24>(v6928)
  t669 = extract<23:16>(v6928)
  t670 = extract<15:8>(v6928)
  t671 = extract<63:56>(v6941)
  t672 = extract<55:48>(v6941)
  t673 = extract<47:40>(v6941)
  t674 = extract<39:32>(v6941)
  t675 = extract<31:24>(v6941)
  t676 = extract<23:16>(v6941)
  t677 = extract<15:8>(v6941)
  t678 = extract<63:56>(v6954)
  t679 = extract<55:48>(v6954)
  t680 = extract<47:40>(v6954)
  t681 = extract<39:32>(v6954)
  t682 = extract<31:24>(v6954)
  t683 = extract<23:16>(v6954)
  t684 = extract<15:8>(v6954)
  t685 = extract<63:56>(v6967)
  t686 = extract<55:48>(v6967)
  t687 = extract<47:40>(v6967)
  t688 = extract<39:32>(v6967)
  t689 = extract<31:24>(v6967)
  t690 = extract<23:16>(v6967)
  t691 = extract<15:8>(v6967)
  t692 = extract<31:24>(v6543)
  t693 = extract<23:16>(v6543)
  t694 = extract<15:8>(v6543)
  t695 = extract<31:24>(v6859)
  t696 = extract<23:16>(v6859)
  t697 = extract<15:8>(v6859)
  t698 = (extract<7:0>(v6898) + zext<?>(v6907))
  t699 = zext<?>(v7015)
  t700 = (v7016 << 0x1e)
  t701 = (v7019 | v6890)
  t702 = (v7027 - extract<31:0>(v6880))
  t703 = (v7035 + extract<31:0>(v6880))
  t704 = extract<31:24>(v7050)
  t705 = extract<23:16>(v7050)
  t706 = extract<15:8>(v7050)
  t707 = (0x803cb7b7 - extract<31:0>(v7066))
  t708 = (v7097 + extract<31:0>(v7066))
  t709 = extract<31:24>(v7112)
  t710 = extract<23:16>(v7112)
  t711 = extract<15:8>(v7112)
  t712 = extract<7:0>(v7112)
  t713 = extract<63:56>(v7358)
  t714 = extract<55:48>(v7358)
  t715 = extract<47:40>(v7358)
  t716 = extract<39:32>(v7358)
  t717 = extract<31:24>(v7358)
  t718 = extract<23:16>(v7358)
  t719 = extract<15:8>(v7358)
  t720 = extract<63:56>(v7362)
  t721 = extract<55:48>(v7362)
  t722 = extract<47:40>(v7362)
  t723 = extract<39:32>(v7362)
  t724 = extract<31:24>(v7362)
  t725 = extract<23:16>(v7362)
  t726 = extract<15:8>(v7362)
  t727 = extract<63:56>(v7382)
  t728 = extract<55:48>(v7382)
  t729 = extract<47:40>(v7382)
  t730 = extract<39:32>(v7382)
  t731 = extract<31:24>(v7382)
  t732 = extract<23:16>(v7382)
  t733 = extract<15:8>(v7382)
  t734 = extract<63:56>(v7378)
  t735 = extract<55:48>(v7378)
  t736 = extract<47:40>(v7378)
  t737 = extract<39:32>(v7378)
  t738 = extract<31:24>(v7378)
  t739 = extract<23:16>(v7378)
  t740 = extract<15:8>(v7378)
  t741 = extract<63:56>(v7336)
  t742 = extract<55:48>(v7336)
  t743 = extract<47:40>(v7336)
  t744 = extract<39:32>(v7336)
  t745 = extract<31:24>(v7336)
  t746 = extract<23:16>(v7336)
  t747 = extract<15:8>(v7336)
  t748 = extract<63:56>(v7392)
  t749 = extract<55:48>(v7392)
  t750 = extract<47:40>(v7392)
  t751 = extract<39:32>(v7392)
  t752 = extract<31:24>(v7392)
  t753 = extract<23:16>(v7392)
  t754 = extract<15:8>(v7392)
  t755 = extract<63:56>(v7370)
  t756 = extract<55:48>(v7370)
  t757 = extract<47:40>(v7370)
  t758 = extract<39:32>(v7370)
  t759 = extract<31:24>(v7370)
  t760 = extract<23:16>(v7370)
  t761 = extract<15:8>(v7370)
  t762 = extract<31:0>(v7342)
  t763 = extract<63:56>(v7352)
  t764 = extract<55:48>(v7352)
  t765 = extract<47:40>(v7352)
  t766 = extract<39:32>(v7352)
  t767 = extract<31:24>(v7352)
  t768 = extract<23:16>(v7352)
  t769 = extract<15:8>(v7352)
  t770 = extract<63:56>(v7532)
  t771 = extract<55:48>(v7532)
  t772 = extract<47:40>(v7532)
  t773 = extract<39:32>(v7532)
  t774 = extract<31:24>(v7532)
  t775 = extract<23:16>(v7532)
  t776 = extract<15:8>(v7532)
  t777 = (extract<31:0>(v7595) * 0x5c1fa8c2)
  t778 = (v7604 ^ 0xd2df5554)
  t779 = (v7518 & v7609)
  t780 = (extract<31:0>(v7595) * 0x5bf61143)
  t781 = (v7625 ^ 0x9b23dac1)
  t782 = (v7630 & v7518)
  t783 = (v7518 - 0xf)
  t784 = (v7518 - 0xfffffff1)
  t785 = (extract<31:0>(v7595) * 0x82cfb751)
  t786 = (v7676 ^ 0xbeb305fa)
  t787 = extract<31:24>(v7681)
  t788 = extract<23:16>(v7681)
  t789 = extract<15:8>(v7681)
  t790 = extract<7:0>(v7681)
  t791 = extract<7:0>(v7798)
  t792 = (0x2 * extract<7:0>(v7798))
  t793 = (0x3 * extract<7:0>(v7798))
  t794 = (0x4 * extract<7:0>(v7798))
  t795 = (0x5 * extract<7:0>(v7798))
  t796 = (0x6 * extract<7:0>(v7798))
  t797 = (0x7 * extract<7:0>(v7798))
  t798 = (0x8 * extract<7:0>(v7798))
  t799 = (0x9 * extract<7:0>(v7798))
  t800 = (0xa * extract<7:0>(v7798))
  t801 = (0xb * extract<7:0>(v7798))
  t802 = (0xc * extract<7:0>(v7798))
  t803 = (0xd * extract<7:0>(v7798))
  t804 = (0xe * extract<7:0>(v7798))
  t805 = (0xf * extract<7:0>(v7798))
  t806 = (0x10 * extract<7:0>(v7798))
  t807 = (0x11 * extract<7:0>(v7798))
  t808 = (0x12 * extract<7:0>(v7798))
  t809 = (0x13 * extract<7:0>(v7798))
  t810 = (0x14 * extract<7:0>(v7798))
  t811 = (0x15 * extract<7:0>(v7798))
  t812 = (0x16 * extract<7:0>(v7798))
  t813 = (0x17 * extract<7:0>(v7798))
  t814 = (0x18 * extract<7:0>(v7798))
  t815 = (0x19 * extract<7:0>(v7798))
  t816 = (0x1a * extract<7:0>(v7798))
  t817 = (0x1b * extract<7:0>(v7798))
  t818 = (0x1c * extract<7:0>(v7798))
  t819 = (0x1d * extract<7:0>(v7798))
  t820 = (0x1e * extract<7:0>(v7798))
  t821 = (0x1f * extract<7:0>(v7798))
  t822 = (0x20 * extract<7:0>(v7798))
  t823 = (0x21 * extract<7:0>(v7798))
  t824 = (0x22 * extract<7:0>(v7798))
  t825 = (0x23 * extract<7:0>(v7798))
  t826 = (0x24 * extract<7:0>(v7798))
  t827 = (0x25 * extract<7:0>(v7798))
  t828 = (0x26 * extract<7:0>(v7798))
  t829 = (0x27 * extract<7:0>(v7798))
  t830 = (0x28 * extract<7:0>(v7798))
  t831 = (0x29 * extract<7:0>(v7798))
  t832 = (0x2a * extract<7:0>(v7798))
  t833 = (0x2b * extract<7:0>(v7798))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808c65c4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806321c5: mov rbp, rsp
    rbp = v2777;

    // 0x1806321cf: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1806321d4: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x1806321dc: mov rsi, qword ptr [r12 + 0x19c]
    rsi = v2738;

    // 0x180632207: mov r13, rcx
    r13 = v2836;

    // 0x18063221d: lea rcx, [rdx + rax]
    rcx = t1;

    // 0x180632221: shr rdx, 0x23
    rdx = t2;

    // 0x18063222f: and rdi, rcx
    rdi = t3;

    // 0x180632235: adc edx, 0
    rdx = t4;

    // 0x180632238: shl rdx, 0x23
    rdx = t5;

    // 0x180632243: sub rdi, rax
    rdi = t6;

    // 0x180632246: add rdi, rdx
    rdi = t7;

    // 0x180632249: mov rbx, rdi
    rbx = v2916;

    // 0x180632263: mov r9, r15
    r9 = v2801;

    // 0x180632266: xor r9, r8
    r9 = t8;

    // 0x180632269: imul r9, r8
    r9 = t9;

    // 0x18063226d: mov rdx, r9
    rdx = v2946;

    // 0x180632270: shr rdx, 0x3c
    rdx = t10;

    // 0x18063227a: mov r10, r9
    r10 = v2946;

    // 0x18063227f: shr r10, cl
    r10 = t11;

    // 0x180632282: mov ecx, edx
    rcx = t12;

    // 0x180632284: shr r10, cl
    r10 = t13;

    // 0x180632294: mov r14, rcx
    r14 = v2999;

    // 0x180632297: xor r10, r9
    r10 = t14;

    // 0x18063229a: imul r10, r8
    r10 = t15;

    // 0x18063229e: mov r11, r10
    r11 = v3016;

    // 0x1806322ab: mov r9, r15
    r9 = v2801;

    // 0x1806322ae: xor r9, r8
    r9 = t16;

    // 0x1806322b1: imul r9, r8
    r9 = t17;

    // 0x1806322b5: mov rdx, r9
    rdx = v3033;

    // 0x1806322b8: shr rdx, 0x3c
    rdx = t18;

    // 0x1806322bc: mov rdi, r9
    rdi = v3033;

    // 0x1806322c1: shr rdi, cl
    rdi = t19;

    // 0x1806322c4: mov ecx, edx
    rcx = t20;

    // 0x1806322c6: shr rdi, cl
    rdi = t21;

    // 0x1806322c9: xor rdi, r9
    rdi = t22;

    // 0x1806322cc: imul rdi, r8
    rdi = t23;

    // 0x1806322da: mov r9, r15
    r9 = v2801;

    // 0x1806322dd: xor r9, r8
    r9 = t24;

    // 0x1806322e0: imul r9, r8
    r9 = t25;

    // 0x1806322e4: mov rdx, r9
    rdx = v3089;

    // 0x1806322e7: shr rdx, 0x3c
    rdx = t26;

    // 0x1806322eb: mov r10, r9
    r10 = v3089;

    // 0x1806322f0: shr r10, cl
    r10 = t27;

    // 0x1806322f3: mov ecx, edx
    rcx = t28;

    // 0x1806322f5: shr r10, cl
    r10 = t29;

    // 0x1806322f8: xor r10, r9
    r10 = t30;

    // 0x1806322fb: imul rbx, r13
    rbx = v2924;

    // 0x180632303: xor r14, qword ptr [r12 + 0x178]
    r14 = t31;

    // 0x18063230f: xor r11, rdi
    r11 = t32;

    // 0x180632319: imul r10, r8
    r10 = t33;

    // 0x180632327: add rcx, r11
    rcx = t34;

    // 0x18063232a: mov r8, rcx
    r8 = v3187;

    // 0x18063232d: xor r10, rdi
    r10 = t35;

    // 0x18063233f: sete bl
    rbx = t36;

    // 0x18063234c: mov r10, r15
    r10 = v2801;

    // 0x18063234f: xor r10, r9
    r10 = t37;

    // 0x180632352: imul r10, r9
    r10 = t38;

    // 0x180632356: mov rdx, r10
    rdx = v3234;

    // 0x180632359: shr rdx, 0x3c
    rdx = t39;

    // 0x18063235d: mov r14, r10
    r14 = v3234;

    // 0x180632362: shr r14, cl
    r14 = t40;

    // 0x180632365: mov ecx, edx
    rcx = t41;

    // 0x180632367: shr r14, cl
    r14 = t42;

    // 0x18063236a: xor r14, r10
    r14 = t43;

    // 0x18063236d: imul r14, r9
    r14 = t44;

    // 0x180632371: xor r14, rdi
    r14 = t45;

    // 0x180632383: sete dl
    rdx = t46;

    // 0x180632386: and ebx, edx
    rbx = t47;

    // 0x180632392: mov r10, r15
    r10 = v2801;

    // 0x180632395: xor r10, r9
    r10 = t48;

    // 0x180632398: imul r10, r9
    r10 = t49;

    // 0x18063239c: mov rdx, r10
    rdx = v3324;

    // 0x18063239f: shr rdx, 0x3c
    rdx = t50;

    // 0x1806323a3: mov r14, r10
    r14 = v3324;

    // 0x1806323a8: shr r14, cl
    r14 = t51;

    // 0x1806323ab: mov ecx, edx
    rcx = t52;

    // 0x1806323ad: shr r14, cl
    r14 = t53;

    // 0x1806323b0: xor r14, r10
    r14 = t54;

    // 0x1806323b3: imul r14, r9
    r14 = t55;

    // 0x1806323b7: xor r14, rdi
    r14 = t56;

    // 0x1806323cc: sete al
    rax = t57;

    // 0x1806323cf: and eax, ebx
    rax = t58;

    // 0x1806323d5: imul r8, rax
    r8 = t59;

    // 0x180632403: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180632415: mov r9, rax
    r9 = v3459;

    // 0x180632418: mov r11, rax
    r11 = v3459;

    // 0x18063241b: xor r9, rdi
    r9 = v3461;

    // 0x180632422: mov rdx, r9
    rdx = v3474;

    // 0x18063242f: mov r10, r9
    r10 = v3474;

    // 0x18063244d: mov r9, r11
    r9 = v3465;

    // 0x180632450: mov r13, r11
    r13 = v3465;

    // 0x180632453: xor r9, rdi
    r9 = v3535;

    // 0x18063245a: mov rdx, r9
    rdx = v3548;

    // 0x180632461: mov rbx, r9
    rbx = v3548;

    // 0x18063249e: sub r9, r8
    r9 = t60;

    // 0x1806324a1: imul r9, rcx
    r9 = v3647;

    // 0x1806324cc: mov rbx, r13
    rbx = v3539;

    // 0x1806324cf: mov r8, r13
    r8 = v3539;

    // 0x1806324d2: xor rbx, rsi
    rbx = v3702;

    // 0x1806324d9: mov rdx, rbx
    rdx = v3715;

    // 0x1806324e0: mov r14, rbx
    r14 = v3715;

    // 0x18063252c: mov r14, r13
    r14 = v3539;

    // 0x18063252f: xor r14, rbx
    r14 = v3811;

    // 0x180632536: mov rdx, r14
    rdx = v3833;

    // 0x180632544: mov r12, r14
    r12 = v3833;

    // 0x180632581: mov r11, rcx
    r11 = v3928;

    // 0x18063258e: xor r8, rbx
    r8 = v3937;

    // 0x180632595: mov rdx, r8
    rdx = v3946;

    // 0x18063259c: mov rsi, r8
    rsi = v3946;

    // 0x1806325c1: add r9, qword ptr [rbp - 0x30]
    r9 = t61;

    // 0x1806325c5: mov rax, rsi
    rax = v4008;

    // 0x1806325c8: sub rax, r9
    rax = t62;

    // 0x1806325d5: add rcx, rax
    rcx = t63;

    // 0x1806325dc: mov r11, rcx
    r11 = v4054;

    // 0x1806325e9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2803;

    // 0x180632610: mov r10, r15
    r10 = v2801;

    // 0x180632613: xor r10, rdi
    r10 = t64;

    // 0x180632616: imul r10, rdi
    r10 = t65;

    // 0x18063261a: mov rdx, r10
    rdx = v4106;

    // 0x18063261d: shr rdx, 0x3c
    rdx = t66;

    // 0x180632623: mov r8, rsi
    r8 = v4062;

    // 0x180632632: mov rbx, r10
    rbx = v4106;

    // 0x180632637: shr rbx, cl
    rbx = t67;

    // 0x18063263a: mov ecx, edx
    rcx = t68;

    // 0x18063263c: shr rbx, cl
    rbx = t69;

    // 0x18063263f: add r11, r9
    r11 = v4026;

    // 0x180632642: xor rbx, r10
    rbx = t70;

    // 0x180632645: imul rbx, rdi
    rbx = t71;

    // 0x180632653: mov r9, r15
    r9 = v2801;

    // 0x180632656: xor r9, rdi
    r9 = t72;

    // 0x180632659: imul r9, rdi
    r9 = t73;

    // 0x18063265d: mov rdx, r9
    rdx = v4189;

    // 0x180632660: shr rdx, 0x3c
    rdx = t74;

    // 0x180632664: mov r10, r9
    r10 = v4189;

    // 0x180632669: shr r10, cl
    r10 = t75;

    // 0x18063266c: mov ecx, edx
    rcx = t76;

    // 0x18063266e: shr r10, cl
    r10 = t77;

    // 0x180632671: xor r10, r9
    r10 = t78;

    // 0x180632674: imul r10, rdi
    r10 = t79;

    // 0x180632693: sub rdx, r11
    rdx = t80;

    // 0x180632696: mov r14, r11
    r14 = v4159;

    // 0x18063269d: imul rdx, rcx
    rdx = v4272;

    // 0x1806326a1: mov r11, rdx
    r11 = v4293;

    // 0x1806326a4: xor r10, rbx
    r10 = t81;

    // 0x1806326b6: sete dil
    rdi = t82;

    // 0x1806326c4: mov r12, r15
    r12 = v2801;

    // 0x1806326c7: xor r12, r10
    r12 = t83;

    // 0x1806326ca: imul r12, r10
    r12 = t84;

    // 0x1806326ce: mov rdx, r12
    rdx = v4336;

    // 0x1806326d1: shr rdx, 0x3c
    rdx = t85;

    // 0x1806326d5: mov r13, r12
    r13 = v4336;

    // 0x1806326de: shr r13, cl
    r13 = t86;

    // 0x1806326e1: mov ecx, edx
    rcx = t87;

    // 0x1806326e3: shr r13, cl
    r13 = t88;

    // 0x1806326e6: and edi, eax
    rdi = t89;

    // 0x1806326e8: xor r13, r12
    r13 = t90;

    // 0x1806326eb: imul r13, r10
    r13 = t91;

    // 0x1806326ef: xor r13, rbx
    r13 = t92;

    // 0x180632701: sete al
    rax = t93;

    // 0x18063270e: mov r12, r15
    r12 = v2801;

    // 0x180632711: xor r12, r10
    r12 = t94;

    // 0x180632714: imul r12, r10
    r12 = t95;

    // 0x180632718: mov rdx, r12
    rdx = v4428;

    // 0x18063271b: shr rdx, 0x3c
    rdx = t96;

    // 0x18063271f: mov r13, r12
    r13 = v4428;

    // 0x18063272b: shr r13, cl
    r13 = t97;

    // 0x18063272e: mov ecx, edx
    rcx = t98;

    // 0x180632730: shr r13, cl
    r13 = t99;

    // 0x180632733: xor r13, r12
    r13 = t100;

    // 0x180632736: imul r13, r10
    r13 = t101;

    // 0x18063273a: xor r13, rbx
    r13 = t102;

    // 0x18063274d: sete r8b
    r8 = t103;

    // 0x18063275b: xor r15, r10
    r15 = t104;

    // 0x18063275e: imul r15, r10
    r15 = t105;

    // 0x180632762: mov rdx, r15
    rdx = v4515;

    // 0x180632765: shr rdx, 0x3c
    rdx = t106;

    // 0x180632769: mov rsi, r15
    rsi = v4515;

    // 0x18063276f: shr rsi, cl
    rsi = t107;

    // 0x180632772: mov ecx, edx
    rcx = t108;

    // 0x180632774: shr rsi, cl
    rsi = t109;

    // 0x180632777: and r8d, eax
    r8 = t110;

    // 0x18063277a: and r8d, edi
    r8 = t111;

    // 0x180632784: xor rsi, r15
    rsi = t112;

    // 0x180632787: imul rsi, r10
    rsi = t113;

    // 0x18063278b: xor rsi, rbx
    rsi = t114;

    // 0x180632795: mov rax, rsi
    rax = v4587;

    // 0x180632798: sub rax, r14
    rax = t115;

    // 0x18063279b: mov r14, r11
    r14 = v4297;

    // 0x1806327a2: sub rax, r11
    rax = t116;

    // 0x1806327af: add r12, rax
    r12 = t117;

    // 0x1806327bc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2799;

    // 0x1806327c3: mov rdi, r15
    rdi = v4648;

    // 0x1806327c6: xor rdi, rax
    rdi = t118;

    // 0x1806327c9: imul rdi, rax
    rdi = t119;

    // 0x1806327cd: mov rsi, rdi
    rsi = v4659;

    // 0x1806327d0: shr rsi, 0x3c
    rsi = t120;

    // 0x1806327d4: mov r11, qword ptr [rbp - 0x10]
    r11 = v2803;

    // 0x1806327e1: mov r13, rdi
    r13 = v4659;

    // 0x1806327e6: shr r13, cl
    r13 = t121;

    // 0x1806327e9: mov ecx, esi
    rcx = t122;

    // 0x1806327eb: shr r13, cl
    r13 = t123;

    // 0x1806327ee: xor r13, rdi
    r13 = t124;

    // 0x1806327fb: mov r10, r15
    r10 = v4648;

    // 0x1806327fe: xor r10, rdi
    r10 = t125;

    // 0x180632801: imul r10, rdi
    r10 = t126;

    // 0x180632805: mov rsi, r10
    rsi = v4730;

    // 0x180632808: shr rsi, 0x3c
    rsi = t127;

    // 0x18063280c: mov rbx, r10
    rbx = v4730;

    // 0x180632811: shr rbx, cl
    rbx = t128;

    // 0x180632814: mov ecx, esi
    rcx = t129;

    // 0x180632816: shr rbx, cl
    rbx = t130;

    // 0x180632819: imul r13, rax
    r13 = t131;

    // 0x18063281d: xor rbx, r10
    rbx = t132;

    // 0x180632820: imul rbx, rdi
    rbx = t133;

    // 0x180632824: imul r12, r8
    r12 = t134;

    // 0x180632828: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2836;

    // 0x180632835: lea rax, [r14 + r12]
    rax = t135;

    // 0x180632839: mov r14, qword ptr [rbp - 0x50]
    r14 = v4159;

    // 0x18063283d: add rax, r14
    rax = t136;

    // 0x18063284a: sub rdi, rax
    rdi = t137;

    // 0x180632857: imul rdi, rcx
    rdi = v4808;

    // 0x18063285b: xor rbx, r13
    rbx = t138;

    // 0x18063286e: sete r8b
    r8 = t139;

    // 0x180632880: mov rsi, r15
    rsi = v4648;

    // 0x180632883: xor rsi, r11
    rsi = t140;

    // 0x180632886: imul rsi, r11
    rsi = t141;

    // 0x18063288a: mov r10, rsi
    r10 = v4877;

    // 0x18063288d: shr r10, 0x3c
    r10 = t142;

    // 0x180632891: mov rbx, rsi
    rbx = v4877;

    // 0x180632896: shr rbx, cl
    rbx = t143;

    // 0x180632899: mov ecx, r10d
    rcx = t144;

    // 0x18063289c: shr rbx, cl
    rbx = t145;

    // 0x18063289f: xor rbx, rsi
    rbx = t146;

    // 0x1806328a2: imul rbx, r11
    rbx = t147;

    // 0x1806328a6: mov r10d, r8d
    r10 = t148;

    // 0x1806328a9: and r10d, r9d
    r10 = t149;

    // 0x1806328ac: xor rbx, r13
    rbx = t150;

    // 0x1806328be: sete sil
    rsi = t151;

    // 0x1806328c2: mov r11d, esi
    r11 = t152;

    // 0x1806328d2: mov rsi, r15
    rsi = v4648;

    // 0x1806328d5: xor rsi, r9
    rsi = t153;

    // 0x1806328d8: imul rsi, r9
    rsi = t154;

    // 0x1806328dc: mov r8, rsi
    r8 = v4980;

    // 0x1806328df: shr r8, 0x3c
    r8 = t155;

    // 0x1806328e3: mov rbx, rsi
    rbx = v4980;

    // 0x1806328e8: shr rbx, cl
    rbx = t156;

    // 0x1806328eb: mov ecx, r8d
    rcx = t157;

    // 0x1806328ee: shr rbx, cl
    rbx = t158;

    // 0x1806328f1: xor rbx, rsi
    rbx = t159;

    // 0x1806328f4: imul rbx, r9
    rbx = t160;

    // 0x1806328f8: xor rbx, r13
    rbx = t161;

    // 0x18063290d: sete sil
    rsi = t162;

    // 0x180632914: mov ecx, r11d
    rcx = t152;

    // 0x180632917: and ecx, esi
    rcx = t163;

    // 0x180632919: and ecx, r10d
    rcx = t164;

    // 0x18063291c: mov r11, rcx
    r11 = v5064;

    // 0x180632929: xor r15, r8
    r15 = t165;

    // 0x18063292c: imul r15, r8
    r15 = t166;

    // 0x180632930: mov rsi, r15
    rsi = v5082;

    // 0x180632933: shr rsi, 0x3c
    rsi = t167;

    // 0x180632937: mov r10, r15
    r10 = v5082;

    // 0x18063293c: shr r10, cl
    r10 = t168;

    // 0x18063293f: mov ecx, esi
    rcx = t169;

    // 0x180632941: shr r10, cl
    r10 = t170;

    // 0x180632944: xor r10, r15
    r10 = t171;

    // 0x180632947: imul r10, r8
    r10 = t172;

    // 0x18063294b: xor r10, r13
    r10 = t173;

    // 0x180632955: mov rcx, r10
    rcx = v5127;

    // 0x180632958: sub rcx, r14
    rcx = t174;

    // 0x18063295b: sub rcx, qword ptr [rbp - 0x28]
    rcx = t175;

    // 0x18063295f: sub rcx, r12
    rcx = t176;

    // 0x180632962: sub rcx, rdi
    rcx = t177;

    // 0x18063296f: add rdx, rcx
    rdx = t178;

    // 0x180632972: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x180632979: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x180632980: add rax, rcx
    rax = t179;

    // 0x180632983: add rax, rdi
    rax = t180;

    // 0x180632990: add rcx, rax
    rcx = t181;

    // 0x180632993: mov r13, r11
    r13 = v5071;

    // 0x180632996: imul rdx, r11
    rdx = t182;

    // 0x18063299a: add rcx, rdx
    rcx = t183;

    // 0x1806329a1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3979;

    // 0x1806329a5: or rdx, qword ptr [rbp - 0x40]
    rdx = v3627;

    // 0x1806329bb: mov r8, qword ptr [r9 + 0x38]
    r8 = v2050;

    // 0x1806329bf: sub rcx, r8
    rcx = t184;

    // 0x1806329cc: add rax, rcx
    rax = t185;

    // 0x1806329cf: mov bl, byte ptr [rbp - 0x38]
    rbx = t186;

    // 0x1806329d2: mov cl, byte ptr [rbp - 1]
    rcx = t187;

    // 0x1806329d5: or cl, bl
    rcx = t188;

    // 0x1806329df: mov r11, qword ptr [rbp - 0x98]
    r11 = v4558;

    // 0x1806329e6: or ecx, r11d
    rcx = t111;

    // 0x1806329e9: mov rdx, rcx
    rdx = v5333;

    // 0x1806329ec: imul rdx, r8
    rdx = t189;

    // 0x1806329fa: imul rsi, rdx
    rsi = t190;

    // 0x180632a08: imul rdx, rdi
    rdx = t191;

    // 0x180632a0c: add rdx, r8
    rdx = t192;

    // 0x180632a0f: imul r8, rdi
    r8 = t193;

    // 0x180632a13: add rax, rsi
    rax = t194;

    // 0x180632a16: add r8, rsi
    r8 = t195;

    // 0x180632a19: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4816;

    // 0x180632a20: imul rax, r15
    rax = v5370;

    // 0x180632a24: add rdx, rax
    rdx = t196;

    // 0x180632a27: sub r8, rax
    r8 = t197;

    // 0x180632a2a: imul r8, r13
    r8 = t198;

    // 0x180632a2e: add r8, rdx
    r8 = t199;

    // 0x180632a35: mov rax, qword ptr [rbp - 0xd0]
    rax = v3897;

    // 0x180632a40: mov rdx, r9
    rdx = v5189;

    // 0x180632a66: mov r12b, byte ptr [rbp - 2]
    r12 = t200;

    // 0x180632a6a: or bl, r12b
    rbx = t186;

    // 0x180632a74: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x180632a7c: mov rdi, qword ptr [rdx + 0x78]
    rdi = v2048;

    // 0x180632a80: mov r14, qword ptr [rdx + 0x80]
    r14 = v2049;

    // 0x180632a87: mov rax, qword ptr [rdx + 0xc0]
    rax = v2398;

    // 0x180632a8e: mov edx, dword ptr [rdx + 0x120]
    rdx = t201;

    // 0x180632a9e: mov r10, qword ptr [rbp - 0x58]
    r10 = v3130;

    // 0x180632aa6: setne r10b
    r10 = t202;

    // 0x180632aaa: or r10b, r12b
    r10 = t202;

    // 0x180632aad: and r10b, bl
    r10 = t203;

    // 0x180632ab7: lea r10, [rsi + rdi]
    r10 = t204;

    // 0x180632abb: imul rbx, r10
    rbx = v5532;

    // 0x180632abf: imul rdi, r9
    rdi = t205;

    // 0x180632ac3: sub rsi, rbx
    rsi = t206;

    // 0x180632ac6: add rdi, rsi
    rdi = t207;

    // 0x180632ac9: add rsi, qword ptr [rbp - 0x60]
    rsi = t208;

    // 0x180632acd: add rbx, r8
    rbx = t209;

    // 0x180632ad0: mov r8, r11
    r8 = v5331;

    // 0x180632ad3: imul r8, rdi
    r8 = t210;

    // 0x180632ad7: sub rsi, r8
    rsi = t211;

    // 0x180632ada: sub rdi, r8
    rdi = t212;

    // 0x180632add: add rbx, r8
    rbx = t213;

    // 0x180632ae0: imul rsi, r15
    rsi = v5580;

    // 0x180632ae4: sub rdi, rsi
    rdi = t214;

    // 0x180632ae7: add rbx, rsi
    rbx = t215;

    // 0x180632aea: imul rdi, r13
    rdi = t216;

    // 0x180632aee: add rbx, rdi
    rbx = t217;

    // 0x180632af5: mov bl, byte ptr [rbp - 0x38]
    rbx = t218;

    // 0x180632af8: or bl, byte ptr [rbp - 0x68]
    rbx = t218;

    // 0x180632afe: and esi, ecx
    rsi = t219;

    // 0x180632b00: imul rcx, r14
    rcx = t220;

    // 0x180632b0e: imul rdi, rcx
    rdi = t221;

    // 0x180632b1c: imul rcx, r8
    rcx = t222;

    // 0x180632b20: add rcx, r14
    rcx = t223;

    // 0x180632b23: sub rdx, r14
    rdx = t224;

    // 0x180632b26: imul r14, r8
    r14 = t225;

    // 0x180632b2a: add rdx, rdi
    rdx = t226;

    // 0x180632b2d: add r14, rdi
    r14 = t227;

    // 0x180632b30: imul rdx, r15
    rdx = v5702;

    // 0x180632b34: add rcx, rdx
    rcx = t228;

    // 0x180632b37: sub r14, rdx
    r14 = t229;

    // 0x180632b41: imul r14, r13
    r14 = t230;

    // 0x180632b45: add r14, rcx
    r14 = t231;

    // 0x180632b4c: or esi, r13d
    rsi = t232;

    // 0x180632b5d: imul rcx, rsi
    rcx = t233;

    // 0x180632b61: add rcx, rax
    rcx = t234;

    // 0x180632b72: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3539;

    // 0x180632b81: mov rsi, rax
    rsi = v5817;

    // 0x180632bb5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5191;

    // 0x180632bc3: add rsi, rcx
    rsi = v5811;

    // 0x180632bdf: imul eax, dword ptr [rbp - 0x78]
    rax = t235;

    // 0x180632bf0: add eax, r15d
    rax = t236;

    // 0x180632bf6: sub r12d, eax
    r12 = t237;

    // 0x180632c07: mov r10, r8
    r10 = v5969;

    // 0x180632c0a: xor r10, rsi
    r10 = v5971;

    // 0x180632c11: mov rdx, r10
    rdx = v5982;

    // 0x180632c18: mov rdi, r10
    rdi = v5982;

    // 0x180632c2d: imul r12d, ebx
    r12 = t237;

    // 0x180632c31: add r12d, eax
    r12 = t238;

    // 0x180632c45: mov r10, r8
    r10 = v5969;

    // 0x180632c48: xor r10, rsi
    r10 = v6041;

    // 0x180632c4f: mov rdx, r10
    rdx = v6052;

    // 0x180632c56: mov rax, r10
    rax = v6052;

    // 0x180632c85: mov r10, r8
    r10 = v5969;

    // 0x180632c88: xor r10, rdi
    r10 = v6112;

    // 0x180632c8f: mov rdx, r10
    rdx = v6123;

    // 0x180632c96: mov rbx, r10
    rbx = v6123;

    // 0x180632cbe: sub edi, r12d
    rdi = t239;

    // 0x180632cc8: mov edx, dword ptr [rbp - 0x10]
    rdx = t201;

    // 0x180632ccb: or r10d, edx
    r10 = t240;

    // 0x180632cce: sub edx, r10d
    rdx = t241;

    // 0x180632ce6: xor r8, r14
    r8 = v6242;

    // 0x180632ced: mov rdx, r8
    rdx = v6251;

    // 0x180632cf4: mov rsi, r8
    rsi = v6251;

    // 0x180632d24: sub r10d, r12d
    r10 = t242;

    // 0x180632d27: add r10d, ecx
    r10 = t242;

    // 0x180632d34: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5191;

    // 0x180632d3b: add rax, qword ptr [rbp - 0xe0]
    rax = t243;

    // 0x180632d42: mov ecx, dword ptr [rbp - 0x7c]
    rcx = t244;

    // 0x180632d45: and ecx, dword ptr [rbp - 0xb0]
    rcx = t245;

    // 0x180632d4b: mov r14d, dword ptr [rbp - 0x14]
    r14 = t246;

    // 0x180632d4f: and r14d, dword ptr [rbp - 0x80]
    r14 = t247;

    // 0x180632d53: and r14d, ecx
    r14 = t248;

    // 0x180632d56: mov ebx, r14d
    rbx = t248;

    // 0x180632d6a: add rcx, qword ptr [rbp - 0xc8]
    rcx = t249;

    // 0x180632d71: sub r10d, edi
    r10 = t242;

    // 0x180632d74: mov edx, eax
    rdx = t250;

    // 0x180632d76: sub edx, r12d
    rdx = t251;

    // 0x180632d79: sub edx, edi
    rdx = t251;

    // 0x180632d7b: mov esi, ecx
    rsi = t252;

    // 0x180632d7d: sub esi, r12d
    rsi = t253;

    // 0x180632d80: sub esi, edi
    rsi = t253;

    // 0x180632d82: add edi, r12d
    rdi = t238;

    // 0x180632d85: imul r10d, dword ptr [rbp - 0x30]
    r10 = t242;

    // 0x180632d8a: sub edx, r10d
    rdx = t254;

    // 0x180632d8d: sub esi, r10d
    rsi = t255;

    // 0x180632d90: add edi, r10d
    rdi = t256;

    // 0x180632d93: mov r14, qword ptr [rbp - 0x98]
    r14 = v4558;

    // 0x180632d9a: imul edx, r14d
    rdx = t257;

    // 0x180632d9e: sub esi, edx
    rsi = t258;

    // 0x180632da0: add edi, edx
    rdi = t259;

    // 0x180632da2: imul esi, ebx
    rsi = t260;

    // 0x180632da5: add edi, esi
    rdi = t261;

    // 0x180632db4: imul r10d, dword ptr [rbp - 0x78]
    r10 = t262;

    // 0x180632db9: add r10d, r15d
    r10 = t263;

    // 0x180632dc0: sub r13d, r10d
    r13 = t264;

    // 0x180632dc3: imul r13d, dword ptr [rbp - 0x18]
    r13 = t264;

    // 0x180632dcc: lea ebx, [r10 + r13]
    rbx = t265;

    // 0x180632dd0: sub r9d, ebx
    r9 = t266;

    // 0x180632ddd: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2799;

    // 0x180632de4: mov r11d, esi
    r11 = t267;

    // 0x180632de7: and r11d, edx
    r11 = t268;

    // 0x180632dea: lea r8d, [rsi + 0x2664]
    r8 = t269;

    // 0x180632df1: and r8d, edx
    r8 = t270;

    // 0x180632df4: mov r15, rsi
    r15 = v6628;

    // 0x180632df7: mov r12, rsi
    r12 = v6628;

    // 0x180632dfa: shr r15, 0x1f
    r15 = t271;

    // 0x180632dfe: mov esi, r15d
    rsi = t272;

    // 0x180632e01: and esi, edx
    rsi = t273;

    // 0x180632e06: adc r15d, 0
    r15 = t274;

    // 0x180632e0a: sub r8d, r10d
    r8 = t275;

    // 0x180632e0d: and edx, r15d
    rdx = t276;

    // 0x180632e10: shl r15d, 0x1f
    r15 = t277;

    // 0x180632e14: add r8d, r15d
    r8 = t278;

    // 0x180632e17: sub r8d, r13d
    r8 = t279;

    // 0x180632e1a: sub r8d, r9d
    r8 = t279;

    // 0x180632e1d: mov r11, qword ptr [rbp - 0x30]
    r11 = v4252;

    // 0x180632e21: imul r8d, r11d
    r8 = t279;

    // 0x180632e25: shr rax, 0x20
    rax = t280;

    // 0x180632e29: sub eax, ebx
    rax = t281;

    // 0x180632e2b: sub eax, r9d
    rax = t281;

    // 0x180632e2e: sub eax, r8d
    rax = t282;

    // 0x180632e31: imul eax, r14d
    rax = t283;

    // 0x180632e35: shr rcx, 0x20
    rcx = t284;

    // 0x180632e39: sub ecx, ebx
    rcx = t285;

    // 0x180632e3b: sub ecx, r9d
    rcx = t285;

    // 0x180632e3e: sub ecx, r8d
    rcx = t286;

    // 0x180632e41: sub ecx, eax
    rcx = t287;

    // 0x180632e43: imul ecx, dword ptr [rbp - 0x14]
    rcx = t288;

    // 0x180632e47: add r9d, ebx
    r9 = t265;

    // 0x180632e4a: add r9d, r8d
    r9 = t289;

    // 0x180632e4d: add r9d, eax
    r9 = t290;

    // 0x180632e50: add r9d, ecx
    r9 = t291;

    // 0x180632e5d: mov r8, qword ptr [rbp - 0x28]
    r8 = v5191;

    // 0x180632e64: add rax, qword ptr [rbp - 0xf8]
    rax = t292;

    // 0x180632e6b: mov ecx, edx
    rcx = t276;

    // 0x180632e6d: shr ecx, 1
    rcx = t293;

    // 0x180632e6f: shr r12, 0x3e
    r12 = t294;

    // 0x180632e75: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2673;

    // 0x180632e7c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5236;

    // 0x180632e83: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5412;

    // 0x180632e8b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5628;

    // 0x180632e93: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5753;

    // 0x180632e9e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5790;

    // 0x180632ea9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5895;

    // 0x180632ec2: adc r12b, 0
    r12 = t295;

    // 0x180632ec6: movzx edx, r12b
    rdx = t296;

    // 0x180632eca: shl edx, 0x1e
    rdx = t297;

    // 0x180632ecd: or edx, ecx
    rdx = t298;

    // 0x180632ecf: sub edx, eax
    rdx = t299;

    // 0x180632ed1: mov rsi, r11
    rsi = v6742;

    // 0x180632ed4: imul edx, esi
    rdx = t299;

    // 0x180632ed7: add edx, eax
    rdx = t300;

    // 0x180632ee0: shr rax, 0x20
    rax = t301;

    // 0x180632ee4: mov r11, qword ptr [rbp - 0x48]
    r11 = v5472;

    // 0x180632ee8: mov rdx, r8
    rdx = v6870;

    // 0x180632efd: sub edx, eax
    rdx = t302;

    // 0x180632eff: imul edx, esi
    rdx = t302;

    // 0x180632f02: mov r8, rsi
    r8 = v7044;

    // 0x180632f05: add edx, eax
    rdx = t303;

    // 0x180632f23: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3391;

    // 0x180632f27: imul rax, rdx
    rax = t304;

    // 0x180632f35: imul rcx, rdx
    rcx = t305;

    // 0x180632f43: lea rdx, [rcx + rsi]
    rdx = t306;

    // 0x180632f47: imul rdx, qword ptr [rbp - 0x70]
    rdx = v7158;

    // 0x180632f4c: sub rcx, rdx
    rcx = t307;

    // 0x180632f59: add rdi, rcx
    rdi = t308;

    // 0x180632f5c: imul rdi, r8
    rdi = v7174;

    // 0x180632f60: sub rcx, rdi
    rcx = t309;

    // 0x180632f63: lea r8, [rcx + rsi]
    r8 = t310;

    // 0x180632f67: imul r8, r14
    r8 = t311;

    // 0x180632f6b: sub rcx, r8
    rcx = t312;

    // 0x180632f78: add r9, rcx
    r9 = t313;

    // 0x180632f7b: imul r9, qword ptr [rbp - 0xa0]
    r9 = v7210;

    // 0x180632f83: sub rcx, r9
    rcx = t314;

    // 0x180632f86: add rcx, rsi
    rcx = t315;

    // 0x180632f89: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t316;

    // 0x180632f91: add rax, r11
    rax = t317;

    // 0x180632f94: add rax, rdx
    rax = t318;

    // 0x180632f97: add rax, rdi
    rax = t319;

    // 0x180632f9a: add rax, r8
    rax = t320;

    // 0x180632f9d: add rax, r9
    rax = t321;

    // 0x180632fa0: add rax, rcx
    rax = t322;

    // 0x180632fad: add rcx, rax
    rcx = t323;

    // 0x180632fb0: add rcx, rbx
    rcx = t324;

    // 0x180632fb3: mov r12, r10
    r12 = v6913;

    // 0x180632fbd: pop rbp
    rbp = v2057;

    // 0x1803ee9e5: mov rsp, r12
    rsp = v7308;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6928;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6941;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6954;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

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
    rax = v6980;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180199dc0: mov ebp, r8d
    rbp = t325;

    // 0x180199dc8: mov r9, rcx
    r9 = v7350;

    // 0x180199dd5: movabs r10, 0xd1a6315b72acea8f
    r10 = 0xd1a6315b72acea8f;

    // 0x180199ddf: movabs r11, 0xab2d8c806e815e78
    r11 = 0xab2d8c806e815e78;

    // 0x180199df3: mov rdx, rcx
    rdx = v7350;

    // 0x180199df6: imul rdx, rax
    rdx = t326;

    // 0x180199dfa: mov rsi, rdx
    rsi = v7544;

    // 0x180199dfd: shr rsi, 0x20
    rsi = t327;

    // 0x180199e01: mov rcx, rdx
    rcx = v7544;

    // 0x180199e04: shr rcx, 0x3c
    rcx = t328;

    // 0x180199e08: shr rsi, cl
    rsi = t329;

    // 0x180199e0b: xor rsi, rdx
    rsi = t330;

    // 0x180199e0e: imul rsi, rax
    rsi = t331;

    // 0x180199e17: xor rsi, r9
    rsi = t332;

    // 0x180199e23: imul eax, esi, 0x5c1fa8c2
    rax = t333;

    // 0x180199e29: xor eax, 0xd2df5554
    rax = t334;

    // 0x180199e32: imul eax, esi, 0x5bf61143
    rax = t335;

    // 0x180199e38: xor eax, 0x9b23dac1
    rax = t336;

    // 0x180199e3d: and eax, ebp
    rax = t337;

    // 0x180199e54: imul eax, esi, 0x82cfb751
    rax = t338;

    // 0x180199e5a: xor eax, 0xbeb305fa
    rax = t339;

    // 0x180199e81: imul rax, rsi
    rax = t340;

    // 0x180199e8c: neg rax
    rax = t341;

    // 0x180199e8f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180199e9d: imul rax, rsi
    rax = t342;

    // 0x180199ea8: neg rax
    rax = t343;

    // 0x180199eb4: mov r13, rsi
    r13 = v7595;

    // 0x180199ec1: imul r13, rax
    r13 = t344;

    // 0x180199ecc: neg r13
    r13 = t345;

    // 0x180199ecf: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180199ed3: mov rax, rsi
    rax = v7595;

    // 0x180199ed6: imul rax, r11
    rax = t346;

    // 0x180199eda: mov r12, qword ptr [rsp + 0x28]
    r12 = v7532;

    // 0x180199edf: mov r15, r12
    r15 = v7772;

    // 0x180199ee2: xor r15, r8
    r15 = t347;

    // 0x180199ee5: xor r15, rax
    r15 = t348;

    // 0x180199ee8: mov r14, rsi
    r14 = v7595;

    // 0x180199eeb: imul r14, r10
    r14 = t349;

    // 0x180199ef6: sub rax, r14
    rax = t350;

    // 0x180199ef9: mov r8, r15
    r8 = v7783;

    // 0x180199efc: call rax
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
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
    *(uint8_t*)0x7fff001fee7f = t358;
    *(uint8_t*)0x7fff001fee7e = t359;
    *(uint8_t*)0x7fff001fee7d = t360;
    *(uint8_t*)0x7fff001fee7c = t361;
    *(uint8_t*)0x7fff001fee7b = t362;
    *(uint8_t*)0x7fff001fee7a = t363;
    *(uint8_t*)0x7fff001fee79 = t364;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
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
    *(uint8_t*)0x7fff001feebf = t372;
    *(uint8_t*)0x7fff001feebe = t373;
    *(uint8_t*)0x7fff001feebd = t374;
    *(uint8_t*)0x7fff001feebc = t375;
    *(uint8_t*)0x7fff001feebb = t376;
    *(uint8_t*)0x7fff001feeba = t377;
    *(uint8_t*)0x7fff001feeb9 = t378;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t379;
    *(uint8_t*)0x7fff001feec6 = t380;
    *(uint8_t*)0x7fff001feec5 = t381;
    *(uint8_t*)0x7fff001feec4 = t382;
    *(uint8_t*)0x7fff001feec3 = t383;
    *(uint8_t*)0x7fff001feec2 = t384;
    *(uint8_t*)0x7fff001feec1 = t385;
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
    *(uint8_t*)0x7fff001feee7 = t386;
    *(uint8_t*)0x7fff001feee6 = t387;
    *(uint8_t*)0x7fff001feee5 = t388;
    *(uint8_t*)0x7fff001feee4 = t389;
    *(uint8_t*)0x7fff001feee3 = t390;
    *(uint8_t*)0x7fff001feee2 = t391;
    *(uint8_t*)0x7fff001feee1 = t392;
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
    *(uint8_t*)0x7fff001feeff = t393;
    *(uint8_t*)0x7fff001feefe = t394;
    *(uint8_t*)0x7fff001feefd = t395;
    *(uint8_t*)0x7fff001feefc = t396;
    *(uint8_t*)0x7fff001feefb = t397;
    *(uint8_t*)0x7fff001feefa = t398;
    *(uint8_t*)0x7fff001feef9 = t399;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t400;
    *(uint8_t*)0x7fff001fef0e = t401;
    *(uint8_t*)0x7fff001fef0d = t402;
    *(uint8_t*)0x7fff001fef0c = t403;
    *(uint8_t*)0x7fff001fef0b = t404;
    *(uint8_t*)0x7fff001fef0a = t405;
    *(uint8_t*)0x7fff001fef09 = t406;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t407;
    *(uint8_t*)0x7fff001fef36 = t408;
    *(uint8_t*)0x7fff001fef35 = t409;
    *(uint8_t*)0x7fff001fef34 = t410;
    *(uint8_t*)0x7fff001fef33 = t411;
    *(uint8_t*)0x7fff001fef32 = t412;
    *(uint8_t*)0x7fff001fef31 = t413;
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
    *(uint8_t*)0x7fff001fef67 = t414;
    *(uint8_t*)0x7fff001fef66 = t415;
    *(uint8_t*)0x7fff001fef65 = t416;
    *(uint8_t*)0x7fff001fef64 = t417;
    *(uint8_t*)0x7fff001fef63 = t418;
    *(uint8_t*)0x7fff001fef62 = t419;
    *(uint8_t*)0x7fff001fef61 = t420;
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
    *(uint8_t*)0x7fff001fef7f = t421;
    *(uint8_t*)0x7fff001fef7e = t422;
    *(uint8_t*)0x7fff001fef7d = t423;
    *(uint8_t*)0x7fff001fef7c = t424;
    *(uint8_t*)0x7fff001fef7b = t425;
    *(uint8_t*)0x7fff001fef7a = t426;
    *(uint8_t*)0x7fff001fef79 = t427;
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
    *(uint8_t*)0x7fff001fefbf = t428;
    *(uint8_t*)0x7fff001fefbe = t429;
    *(uint8_t*)0x7fff001fefbd = t430;
    *(uint8_t*)0x7fff001fefbc = t431;
    *(uint8_t*)0x7fff001fefbb = t432;
    *(uint8_t*)0x7fff001fefba = t433;
    *(uint8_t*)0x7fff001fefb9 = t434;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fa383: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808c65d5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808c65f2: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2738;

    // 0x1806321c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t428;
    *(uint8_t*)0x7fff001fee36 = t429;
    *(uint8_t*)0x7fff001fee35 = t430;
    *(uint8_t*)0x7fff001fee34 = t431;
    *(uint8_t*)0x7fff001fee33 = t432;
    *(uint8_t*)0x7fff001fee32 = t433;
    *(uint8_t*)0x7fff001fee31 = t434;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806321ee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x78c0db27dc34517;

    // 0x180632201: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x78c0db27dc34518;

    // 0x18063220a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2836;

    // 0x180632216: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v2799;

    // 0x180632232: cmp rdi, rax
    *(bytes<0>*)<sym> = t442;

    // 0x180632235: adc edx, 0
    *(bytes<0>*)<sym> = t443;

    // 0x180632282: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x1806322c4: mov ecx, edx
    *(bytes<0>*)<sym> = t445;

    // 0x1806322f3: mov ecx, edx
    *(bytes<0>*)<sym> = t446;

    // 0x1806322ff: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t447;
    *(uint8_t*)0x7fff001fedde = t448;
    *(uint8_t*)0x7fff001feddd = t449;
    *(uint8_t*)0x7fff001feddc = t450;
    *(uint8_t*)0x7fff001feddb = t451;
    *(uint8_t*)0x7fff001fedda = t452;
    *(uint8_t*)0x7fff001fedd9 = t453;
    *(uint64_t*)0x7fff001fedd8 = v3130;

    // 0x18063230b: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t454;
    *(uint8_t*)0x7fff001fedd6 = t455;
    *(uint8_t*)0x7fff001fedd5 = t456;
    *(uint8_t*)0x7fff001fedd4 = t457;
    *(uint8_t*)0x7fff001fedd3 = t458;
    *(uint8_t*)0x7fff001fedd2 = t459;
    *(uint8_t*)0x7fff001fedd1 = t460;
    *(uint64_t*)0x7fff001fedd0 = v3145;

    // 0x180632312: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t461;
    *(uint8_t*)0x7fff001fed3e = t462;
    *(uint8_t*)0x7fff001fed3d = t463;
    *(uint8_t*)0x7fff001fed3c = t464;
    *(uint8_t*)0x7fff001fed3b = t465;
    *(uint8_t*)0x7fff001fed3a = t466;
    *(uint8_t*)0x7fff001fed39 = t467;
    *(uint64_t*)0x7fff001fed38 = v3163;

    // 0x18063233c: cmp r10, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x180632365: mov ecx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x180632380: cmp r14, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x180632386: and ebx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1806323ab: mov ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x1806323c4: cmp r14, rax
    *(bytes<0>*)<sym> = t473;

    // 0x1806323cf: and eax, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x1806323d1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t475;
    *(uint8_t*)0x7fff001fedbe = t476;
    *(uint8_t*)0x7fff001fedbd = t477;
    *(uint8_t*)0x7fff001fedbc = t478;
    *(uint8_t*)0x7fff001fedbb = t479;
    *(uint8_t*)0x7fff001fedba = t480;
    *(uint8_t*)0x7fff001fedb9 = t481;
    *(uint64_t*)0x7fff001fedb8 = v3391;

    // 0x1806323d9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t482;
    *(uint8_t*)0x7fff001fee06 = t483;
    *(uint8_t*)0x7fff001fee05 = t484;
    *(uint8_t*)0x7fff001fee04 = t485;
    *(uint8_t*)0x7fff001fee03 = t486;
    *(uint8_t*)0x7fff001fee02 = t487;
    *(uint8_t*)0x7fff001fee01 = t488;
    *(uint64_t*)0x7fff001fee00 = v3409;

    // 0x1806323e7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x918ae902d3a2908b;

    // 0x1806323ea: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1806323fa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x918ae902d3a2908c;

    // 0x180632475: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0xdd;
    *(uint8_t*)0x7fff001fee26 = 0xf4;
    *(uint8_t*)0x7fff001fee25 = 0x20;
    *(uint8_t*)0x7fff001fee24 = 0x5d;
    *(uint64_t*)0x7fff001fee20 = v2803;

    // 0x180632486: mov dword ptr [rbp - 0x90], r14d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x180632490: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3627;

    // 0x1806324b7: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3675;

    // 0x180632509: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xc3;
    *(uint8_t*)0x7fff001fed5e = 0x93;
    *(uint8_t*)0x7fff001fed5d = 0x73;
    *(uint8_t*)0x7fff001fed5c = 0xd;
    *(uint8_t*)0x7fff001fed5b = 0x38;
    *(uint8_t*)0x7fff001fed5a = 0xee;
    *(uint8_t*)0x7fff001fed59 = 0x97;
    *(uint64_t*)0x7fff001fed58 = v3782;

    // 0x180632515: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180632525: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3539;

    // 0x18063253d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x180632568: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xf4;
    *(uint8_t*)0x7fff001fed66 = 0x86;
    *(uint8_t*)0x7fff001fed65 = 0x7d;
    *(uint8_t*)0x7fff001fed64 = 0xda;
    *(uint8_t*)0x7fff001fed63 = 0x37;
    *(uint8_t*)0x7fff001fed62 = 0x82;
    *(uint8_t*)0x7fff001fed61 = 0x25;
    *(uint64_t*)0x7fff001fed60 = v3897;

    // 0x180632577: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1806325ac: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3979;

    // 0x1806325ba: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xbf;
    *(uint8_t*)0x7fff001fed46 = 0x84;
    *(uint8_t*)0x7fff001fed45 = 0x9a;
    *(uint8_t*)0x7fff001fed44 = 0x66;
    *(uint8_t*)0x7fff001fed43 = 0x59;
    *(uint8_t*)0x7fff001fed42 = 0xfb;
    *(uint8_t*)0x7fff001fed41 = 0x4a;
    *(uint64_t*)0x7fff001fed40 = v4008;

    // 0x1806325ed: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7a836632e84cab97;

    // 0x1806325f0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180632600: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7a836632e84cab98;

    // 0x18063263a: mov ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x18063266c: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x180632685: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4252;

    // 0x180632699: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t491;
    *(uint8_t*)0x7fff001fede6 = t492;
    *(uint8_t*)0x7fff001fede5 = t493;
    *(uint8_t*)0x7fff001fede4 = t494;
    *(uint8_t*)0x7fff001fede3 = t495;
    *(uint8_t*)0x7fff001fede2 = t496;
    *(uint8_t*)0x7fff001fede1 = t497;
    *(uint64_t*)0x7fff001fede0 = v4159;

    // 0x1806326b3: cmp r10, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x1806326e1: mov ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x1806326e6: and edi, eax
    *(bytes<0>*)<sym> = t500;

    // 0x1806326fe: cmp r13, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x180632725: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x7;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0xe0;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint32_t*)0x7fff001fedac = 0x774e046;

    // 0x18063272e: mov ecx, edx
    *(bytes<0>*)<sym> = t502;

    // 0x18063274a: cmp r13, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x180632772: mov ecx, edx
    *(bytes<0>*)<sym> = t504;

    // 0x180632777: and r8d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x18063277a: and r8d, edi
    *(bytes<0>*)<sym> = t506;

    // 0x18063277d: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t507;
    *(uint8_t*)0x7fff001fed9e = t508;
    *(uint8_t*)0x7fff001fed9d = t509;
    *(uint8_t*)0x7fff001fed9c = t510;
    *(uint8_t*)0x7fff001fed9b = t511;
    *(uint8_t*)0x7fff001fed9a = t512;
    *(uint8_t*)0x7fff001fed99 = t513;
    *(uint64_t*)0x7fff001fed98 = v4558;

    // 0x18063278e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t514;
    *(uint8_t*)0x7fff001fed56 = t515;
    *(uint8_t*)0x7fff001fed55 = t516;
    *(uint8_t*)0x7fff001fed54 = t517;
    *(uint8_t*)0x7fff001fed53 = t518;
    *(uint8_t*)0x7fff001fed52 = t519;
    *(uint8_t*)0x7fff001fed51 = t520;
    *(uint64_t*)0x7fff001fed50 = v4587;

    // 0x18063279e: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t521;
    *(uint8_t*)0x7fff001fee0e = t522;
    *(uint8_t*)0x7fff001fee0d = t523;
    *(uint8_t*)0x7fff001fee0c = t524;
    *(uint8_t*)0x7fff001fee0b = t525;
    *(uint8_t*)0x7fff001fee0a = t526;
    *(uint8_t*)0x7fff001fee09 = t527;
    *(uint64_t*)0x7fff001fee08 = v4297;

    // 0x1806327e9: mov ecx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x180632814: mov ecx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x180632850: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4816;

    // 0x18063286b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x180632872: mov dword ptr [rbp - 0x14], r8d
    *(uint8_t*)0x7fff001fee1c = t531;
    *(uint32_t*)0x7fff001fee1c = t532;

    // 0x180632899: mov ecx, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x1806328a6: mov r10d, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x1806328a9: and r10d, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x1806328bb: cmp rbx, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x1806328c2: mov r11d, esi
    *(bytes<0>*)<sym> = t536;

    // 0x1806328c5: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t537;
    *(uint32_t*)0x7fff001fedb4 = t536;

    // 0x1806328eb: mov ecx, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x180632905: cmp rbx, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x180632911: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t540;
    *(uint32_t*)0x7fff001fedb0 = t541;

    // 0x180632917: and ecx, esi
    *(bytes<0>*)<sym> = t542;

    // 0x180632919: and ecx, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x18063293f: mov ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x18063294e: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t545;
    *(uint8_t*)0x7fff001fed6e = t546;
    *(uint8_t*)0x7fff001fed6d = t547;
    *(uint8_t*)0x7fff001fed6c = t548;
    *(uint8_t*)0x7fff001fed6b = t549;
    *(uint8_t*)0x7fff001fed6a = t550;
    *(uint8_t*)0x7fff001fed69 = t551;
    *(uint64_t*)0x7fff001fed68 = v5127;

    // 0x18063297c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x1a;
    *(uint8_t*)0x7fff001fee0e = 0x7a;
    *(uint8_t*)0x7fff001fee0d = 0xb;
    *(uint8_t*)0x7fff001fee0c = 0x4b;
    *(uint8_t*)0x7fff001fee0b = 0x84;
    *(uint8_t*)0x7fff001fee0a = 0x1b;
    *(uint8_t*)0x7fff001fee09 = 0xda;
    *(uint64_t*)0x7fff001fee08 = v5191;

    // 0x18063299d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t552;
    *(uint8_t*)0x7fff001fede6 = t553;
    *(uint8_t*)0x7fff001fede5 = t554;
    *(uint8_t*)0x7fff001fede4 = t555;
    *(uint8_t*)0x7fff001fede3 = t556;
    *(uint8_t*)0x7fff001fede2 = t557;
    *(uint8_t*)0x7fff001fede1 = t558;
    *(uint64_t*)0x7fff001fede0 = v5236;

    // 0x1806329a9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5257;

    // 0x180632a31: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t559;
    *(uint8_t*)0x7fff001fedf6 = t560;
    *(uint8_t*)0x7fff001fedf5 = t561;
    *(uint8_t*)0x7fff001fedf4 = t562;
    *(uint8_t*)0x7fff001fedf3 = t563;
    *(uint8_t*)0x7fff001fedf2 = t564;
    *(uint8_t*)0x7fff001fedf1 = t565;
    *(uint64_t*)0x7fff001fedf0 = v5412;

    // 0x180632a78: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint64_t*)0x7fff001fede8 = v5472;

    // 0x180632a8e: mov edx, dword ptr [rdx + 0x120]
    *(bytes<0>*)<sym> = t566;

    // 0x180632a94: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint32_t*)0x7fff001fee20 = v5491;

    // 0x180632af1: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t567;
    *(uint8_t*)0x7fff001fedd6 = t568;
    *(uint8_t*)0x7fff001fedd5 = t569;
    *(uint8_t*)0x7fff001fedd4 = t570;
    *(uint8_t*)0x7fff001fedd3 = t571;
    *(uint8_t*)0x7fff001fedd2 = t572;
    *(uint8_t*)0x7fff001fedd1 = t573;
    *(uint64_t*)0x7fff001fedd0 = v5628;

    // 0x180632afe: and esi, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x180632b3a: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t575;
    *(uint8_t*)0x7fff001fed76 = t576;
    *(uint8_t*)0x7fff001fed75 = t577;
    *(uint8_t*)0x7fff001fed74 = t578;
    *(uint8_t*)0x7fff001fed73 = t579;
    *(uint8_t*)0x7fff001fed72 = t580;
    *(uint8_t*)0x7fff001fed71 = t581;
    *(uint64_t*)0x7fff001fed70 = v5230;

    // 0x180632b48: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t582;
    *(uint8_t*)0x7fff001fedfe = t583;
    *(uint8_t*)0x7fff001fedfd = t584;
    *(uint8_t*)0x7fff001fedfc = t585;
    *(uint8_t*)0x7fff001fedfb = t586;
    *(uint8_t*)0x7fff001fedfa = t587;
    *(uint8_t*)0x7fff001fedf9 = t588;
    *(uint64_t*)0x7fff001fedf8 = v5753;

    // 0x180632b4c: or esi, r13d
    *(bytes<0>*)<sym> = t589;

    // 0x180632b64: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t590;
    *(uint8_t*)0x7fff001fedce = t591;
    *(uint8_t*)0x7fff001fedcd = t592;
    *(uint8_t*)0x7fff001fedcc = t593;
    *(uint8_t*)0x7fff001fedcb = t594;
    *(uint8_t*)0x7fff001fedca = t595;
    *(uint8_t*)0x7fff001fedc9 = t596;
    *(uint64_t*)0x7fff001fedc8 = v5790;

    // 0x180632b8f: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee18 = 0x1;
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x180632ba8: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180632bc6: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5895;

    // 0x180632bdf: imul eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t597;

    // 0x180632bf0: add eax, r15d
    *(bytes<0>*)<sym> = t598;

    // 0x180632bf6: sub r12d, eax
    *(bytes<0>*)<sym> = t599;

    // 0x180632c31: add r12d, eax
    *(bytes<0>*)<sym> = t600;

    // 0x180632cbe: sub edi, r12d
    *(bytes<0>*)<sym> = t601;

    // 0x180632ccb: or r10d, edx
    *(bytes<0>*)<sym> = t602;

    // 0x180632cce: sub edx, r10d
    *(bytes<0>*)<sym> = t603;

    // 0x180632cd1: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint32_t*)0x7fff001fee20 = v6210;

    // 0x180632d18: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc5e229a80721262a;

    // 0x180632d24: sub r10d, r12d
    *(bytes<0>*)<sym> = t607;

    // 0x180632d42: mov ecx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t536;

    // 0x180632d45: and ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t608;

    // 0x180632d4b: mov r14d, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t532;

    // 0x180632d4f: and r14d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t609;

    // 0x180632d53: and r14d, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x180632d59: mov dword ptr [rbp - 0x14], r14d
    *(uint8_t*)0x7fff001fee1f = t611;
    *(uint8_t*)0x7fff001fee1e = t612;
    *(uint8_t*)0x7fff001fee1d = t613;
    *(uint8_t*)0x7fff001fee1c = t614;
    *(uint32_t*)0x7fff001fee1c = v6391;

    // 0x180632d74: mov edx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x180632d76: sub edx, r12d
    *(bytes<0>*)<sym> = t616;

    // 0x180632d7b: mov esi, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x180632d7d: sub esi, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x180632d8a: sub edx, r10d
    *(bytes<0>*)<sym> = t619;

    // 0x180632d8d: sub esi, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x180632d90: add edi, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x180632d9a: imul edx, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x180632d9e: sub esi, edx
    *(bytes<0>*)<sym> = t623;

    // 0x180632da0: add edi, edx
    *(bytes<0>*)<sym> = t624;

    // 0x180632da2: imul esi, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x180632da5: add edi, esi
    *(bytes<0>*)<sym> = t626;

    // 0x180632db4: imul r10d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t627;

    // 0x180632db9: add r10d, r15d
    *(bytes<0>*)<sym> = t628;

    // 0x180632dc0: sub r13d, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x180632dcc: lea ebx, [r10 + r13]
    *(bytes<0>*)<sym> = t630;

    // 0x180632dd0: sub r9d, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x180632de4: mov r11d, esi
    *(bytes<0>*)<sym> = t632;

    // 0x180632de7: and r11d, edx
    *(bytes<0>*)<sym> = t633;

    // 0x180632dea: lea r8d, [rsi + 0x2664]
    *(bytes<0>*)<sym> = t634;

    // 0x180632df1: and r8d, edx
    *(bytes<0>*)<sym> = t635;

    // 0x180632dfe: mov esi, r15d
    *(bytes<0>*)<sym> = t636;

    // 0x180632e01: and esi, edx
    *(bytes<0>*)<sym> = t637;

    // 0x180632e03: cmp r8d, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x180632e06: adc r15d, 0
    *(bytes<0>*)<sym> = t639;

    // 0x180632e0a: sub r8d, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x180632e0d: and edx, r15d
    *(bytes<0>*)<sym> = t641;

    // 0x180632e10: shl r15d, 0x1f
    *(bytes<0>*)<sym> = t642;

    // 0x180632e14: add r8d, r15d
    *(bytes<0>*)<sym> = t643;

    // 0x180632e17: sub r8d, r13d
    *(bytes<0>*)<sym> = t644;

    // 0x180632e29: sub eax, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x180632e2e: sub eax, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x180632e31: imul eax, r14d
    *(bytes<0>*)<sym> = t647;

    // 0x180632e39: sub ecx, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x180632e3e: sub ecx, r8d
    *(bytes<0>*)<sym> = t649;

    // 0x180632e41: sub ecx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x180632e43: imul ecx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t651;

    // 0x180632e4a: add r9d, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x180632e4d: add r9d, eax
    *(bytes<0>*)<sym> = t653;

    // 0x180632e50: add r9d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x180632e6d: shr ecx, 1
    *(bytes<0>*)<sym> = t655;

    // 0x180632e73: cmp edx, esi
    *(bytes<0>*)<sym> = t656;

    // 0x180632e80: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t657;
    *(uint8_t*)0x7fff001fee46 = t658;
    *(uint8_t*)0x7fff001fee45 = t659;
    *(uint8_t*)0x7fff001fee44 = t660;
    *(uint8_t*)0x7fff001fee43 = t661;
    *(uint8_t*)0x7fff001fee42 = t662;
    *(uint8_t*)0x7fff001fee41 = t663;
    *(uint64_t*)0x7fff001fee40 = v6915;

    // 0x180632e87: mov qword ptr [r10 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t664;
    *(uint8_t*)0x7fff001fee7e = t665;
    *(uint8_t*)0x7fff001fee7d = t666;
    *(uint8_t*)0x7fff001fee7c = t667;
    *(uint8_t*)0x7fff001fee7b = t668;
    *(uint8_t*)0x7fff001fee7a = t669;
    *(uint8_t*)0x7fff001fee79 = t670;
    *(uint64_t*)0x7fff001fee78 = v6928;

    // 0x180632e8f: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t671;
    *(uint8_t*)0x7fff001feebe = t672;
    *(uint8_t*)0x7fff001feebd = t673;
    *(uint8_t*)0x7fff001feebc = t674;
    *(uint8_t*)0x7fff001feebb = t675;
    *(uint8_t*)0x7fff001feeba = t676;
    *(uint8_t*)0x7fff001feeb9 = t677;
    *(uint64_t*)0x7fff001feeb8 = v6941;

    // 0x180632e97: mov qword ptr [r10 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t678;
    *(uint8_t*)0x7fff001feec6 = t679;
    *(uint8_t*)0x7fff001feec5 = t680;
    *(uint8_t*)0x7fff001feec4 = t681;
    *(uint8_t*)0x7fff001feec3 = t682;
    *(uint8_t*)0x7fff001feec2 = t683;
    *(uint8_t*)0x7fff001feec1 = t684;
    *(uint64_t*)0x7fff001feec0 = v6954;

    // 0x180632ea2: mov qword ptr [r10 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t685;
    *(uint8_t*)0x7fff001fef06 = t686;
    *(uint8_t*)0x7fff001fef05 = t687;
    *(uint8_t*)0x7fff001fef04 = t688;
    *(uint8_t*)0x7fff001fef03 = t689;
    *(uint8_t*)0x7fff001fef02 = t690;
    *(uint8_t*)0x7fff001fef01 = t691;
    *(uint64_t*)0x7fff001fef00 = v6967;

    // 0x180632ead: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6980;

    // 0x180632eb4: mov dword ptr [r10 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = t692;
    *(uint8_t*)0x7fff001fefda = t693;
    *(uint8_t*)0x7fff001fefd9 = t694;
    *(uint32_t*)0x7fff001fefd8 = v6543;

    // 0x180632ebb: mov dword ptr [r10 + 0x19c], r9d
    *(uint8_t*)0x7fff001fefdf = t695;
    *(uint8_t*)0x7fff001fefde = t696;
    *(uint8_t*)0x7fff001fefdd = t697;
    *(uint32_t*)0x7fff001fefdc = v6859;

    // 0x180632ec6: movzx edx, r12b
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x180632eca: shl edx, 0x1e
    *(bytes<0>*)<sym> = t700;

    // 0x180632ecd: or edx, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x180632ecf: sub edx, eax
    *(bytes<0>*)<sym> = t702;

    // 0x180632ed7: add edx, eax
    *(bytes<0>*)<sym> = t703;

    // 0x180632ed9: mov dword ptr [r10 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = t704;
    *(uint8_t*)0x7fff001fefe2 = t705;
    *(uint8_t*)0x7fff001fefe1 = t706;
    *(uint32_t*)0x7fff001fefe0 = v7050;

    // 0x180632efd: sub edx, eax
    *(bytes<0>*)<sym> = t707;

    // 0x180632f05: add edx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x180632f07: mov dword ptr [r10 + 0x1a4], edx
    *(uint8_t*)0x7fff001fefe7 = t709;
    *(uint8_t*)0x7fff001fefe6 = t710;
    *(uint8_t*)0x7fff001fefe5 = t711;
    *(uint8_t*)0x7fff001fefe4 = t712;
    *(uint32_t*)0x7fff001fefe4 = v7112;

    // 0x180632f12: mov dword ptr [r10 + 0x1a8], ecx
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1803ee9e8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ee9ed;

    // 0x1803ee9f5: call 0x180199dad
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ee9fa;

    // 0x180199dad: push r15
    *(uint8_t*)0x7fff001feff7 = t713;
    *(uint8_t*)0x7fff001feff6 = t714;
    *(uint8_t*)0x7fff001feff5 = t715;
    *(uint8_t*)0x7fff001feff4 = t716;
    *(uint8_t*)0x7fff001feff3 = t717;
    *(uint8_t*)0x7fff001feff2 = t718;
    *(uint8_t*)0x7fff001feff1 = t719;
    *(uint64_t*)0x7fff001feff0 = v7358;

    // 0x180199daf: push r14
    *(uint8_t*)0x7fff001fefef = t720;
    *(uint8_t*)0x7fff001fefee = t721;
    *(uint8_t*)0x7fff001fefed = t722;
    *(uint8_t*)0x7fff001fefec = t723;
    *(uint8_t*)0x7fff001fefeb = t724;
    *(uint8_t*)0x7fff001fefea = t725;
    *(uint8_t*)0x7fff001fefe9 = t726;
    *(uint64_t*)0x7fff001fefe8 = v7362;

    // 0x180199db1: push r13
    *(uint8_t*)0x7fff001fefe7 = t727;
    *(uint8_t*)0x7fff001fefe6 = t728;
    *(uint8_t*)0x7fff001fefe5 = t729;
    *(uint8_t*)0x7fff001fefe4 = t730;
    *(uint8_t*)0x7fff001fefe3 = t731;
    *(uint8_t*)0x7fff001fefe2 = t732;
    *(uint8_t*)0x7fff001fefe1 = t733;
    *(uint64_t*)0x7fff001fefe0 = v7382;

    // 0x180199db3: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7372;

    // 0x180199db5: push rsi
    *(uint8_t*)0x7fff001fefd7 = t734;
    *(uint8_t*)0x7fff001fefd6 = t735;
    *(uint8_t*)0x7fff001fefd5 = t736;
    *(uint8_t*)0x7fff001fefd4 = t737;
    *(uint8_t*)0x7fff001fefd3 = t738;
    *(uint8_t*)0x7fff001fefd2 = t739;
    *(uint8_t*)0x7fff001fefd1 = t740;
    *(uint64_t*)0x7fff001fefd0 = v7378;

    // 0x180199db6: push rdi
    *(uint8_t*)0x7fff001fefcf = t741;
    *(uint8_t*)0x7fff001fefce = t742;
    *(uint8_t*)0x7fff001fefcd = t743;
    *(uint8_t*)0x7fff001fefcc = t744;
    *(uint8_t*)0x7fff001fefcb = t745;
    *(uint8_t*)0x7fff001fefca = t746;
    *(uint8_t*)0x7fff001fefc9 = t747;
    *(uint64_t*)0x7fff001fefc8 = v7336;

    // 0x180199db7: push rbp
    *(uint8_t*)0x7fff001fefc7 = t748;
    *(uint8_t*)0x7fff001fefc6 = t749;
    *(uint8_t*)0x7fff001fefc5 = t750;
    *(uint8_t*)0x7fff001fefc4 = t751;
    *(uint8_t*)0x7fff001fefc3 = t752;
    *(uint8_t*)0x7fff001fefc2 = t753;
    *(uint8_t*)0x7fff001fefc1 = t754;
    *(uint64_t*)0x7fff001fefc0 = v7392;

    // 0x180199db8: push rbx
    *(uint8_t*)0x7fff001fefbf = t755;
    *(uint8_t*)0x7fff001fefbe = t756;
    *(uint8_t*)0x7fff001fefbd = t757;
    *(uint8_t*)0x7fff001fefbc = t758;
    *(uint8_t*)0x7fff001fefbb = t759;
    *(uint8_t*)0x7fff001fefba = t760;
    *(uint8_t*)0x7fff001fefb9 = t761;
    *(uint64_t*)0x7fff001fefb8 = v7370;

    // 0x180199dc0: mov ebp, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x180199dc3: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fef27 = t763;
    *(uint8_t*)0x7fff001fef26 = t764;
    *(uint8_t*)0x7fff001fef25 = t765;
    *(uint8_t*)0x7fff001fef24 = t766;
    *(uint8_t*)0x7fff001fef23 = t767;
    *(uint8_t*)0x7fff001fef22 = t768;
    *(uint8_t*)0x7fff001fef21 = t769;
    *(uint64_t*)0x7fff001fef20 = v7352;

    // 0x180199e12: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fef2f = t770;
    *(uint8_t*)0x7fff001fef2e = t771;
    *(uint8_t*)0x7fff001fef2d = t772;
    *(uint8_t*)0x7fff001fef2c = t773;
    *(uint8_t*)0x7fff001fef2b = t774;
    *(uint8_t*)0x7fff001fef2a = t775;
    *(uint8_t*)0x7fff001fef29 = t776;
    *(uint64_t*)0x7fff001fef28 = v7532;

    // 0x180199e23: imul eax, esi, 0x5c1fa8c2
    *(bytes<0>*)<sym> = t777;

    // 0x180199e29: xor eax, 0xd2df5554
    *(bytes<0>*)<sym> = t778;

    // 0x180199e2e: test ebp, eax
    *(bytes<0>*)<sym> = t779;

    // 0x180199e32: imul eax, esi, 0x5bf61143
    *(bytes<0>*)<sym> = t780;

    // 0x180199e38: xor eax, 0x9b23dac1
    *(bytes<0>*)<sym> = t781;

    // 0x180199e3d: and eax, ebp
    *(bytes<0>*)<sym> = t782;

    // 0x180199e45: cmp ebp, 0xf
    *(bytes<0>*)<sym> = t783;

    // 0x180199e48: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v7602;

    // 0x180199e4f: cmp ebp, -0xf
    *(bytes<0>*)<sym> = t784;

    // 0x180199e54: imul eax, esi, 0x82cfb751
    *(bytes<0>*)<sym> = t785;

    // 0x180199e5a: xor eax, 0xbeb305fa
    *(bytes<0>*)<sym> = t786;

    // 0x180199e75: mov dword ptr [rcx], eax
    *(uint8_t*)0x7fff001fef67 = t787;
    *(uint8_t*)0x7fff001fef66 = t788;
    *(uint8_t*)0x7fff001fef65 = t789;
    *(uint8_t*)0x7fff001fef64 = t790;
    *(uint32_t*)0x7fff001fef64 = v7681;

    // 0x180199eaf: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7733;

    // 0x180199efc: call rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x19;
    *(uint8_t*)0x7fff001feef9 = 0x9e;
    *(uint64_t*)0x7fff001feef8 = 0x180199efe;

    // 0x5fbf0a025a969f0f: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t791;
    *(uint8_t*)0x5fbf0a025a969f0f = t791;

    // 0x5fbf0a025a969f11: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t792;
    *(uint8_t*)0x5fbf0a025a969f0f = t792;

    // 0x5fbf0a025a969f13: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t793;
    *(uint8_t*)0x5fbf0a025a969f0f = t793;

    // 0x5fbf0a025a969f15: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t794;
    *(uint8_t*)0x5fbf0a025a969f0f = t794;

    // 0x5fbf0a025a969f17: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t795;
    *(uint8_t*)0x5fbf0a025a969f0f = t795;

    // 0x5fbf0a025a969f19: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t796;
    *(uint8_t*)0x5fbf0a025a969f0f = t796;

    // 0x5fbf0a025a969f1b: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t797;
    *(uint8_t*)0x5fbf0a025a969f0f = t797;

    // 0x5fbf0a025a969f1d: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t798;
    *(uint8_t*)0x5fbf0a025a969f0f = t798;

    // 0x5fbf0a025a969f1f: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t799;
    *(uint8_t*)0x5fbf0a025a969f0f = t799;

    // 0x5fbf0a025a969f21: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t800;
    *(uint8_t*)0x5fbf0a025a969f0f = t800;

    // 0x5fbf0a025a969f23: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t801;
    *(uint8_t*)0x5fbf0a025a969f0f = t801;

    // 0x5fbf0a025a969f25: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t802;
    *(uint8_t*)0x5fbf0a025a969f0f = t802;

    // 0x5fbf0a025a969f27: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t803;
    *(uint8_t*)0x5fbf0a025a969f0f = t803;

    // 0x5fbf0a025a969f29: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t804;
    *(uint8_t*)0x5fbf0a025a969f0f = t804;

    // 0x5fbf0a025a969f2b: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t805;
    *(uint8_t*)0x5fbf0a025a969f0f = t805;

    // 0x5fbf0a025a969f2d: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t806;
    *(uint8_t*)0x5fbf0a025a969f0f = t806;

    // 0x5fbf0a025a969f2f: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t807;
    *(uint8_t*)0x5fbf0a025a969f0f = t807;

    // 0x5fbf0a025a969f31: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t808;
    *(uint8_t*)0x5fbf0a025a969f0f = t808;

    // 0x5fbf0a025a969f33: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t809;
    *(uint8_t*)0x5fbf0a025a969f0f = t809;

    // 0x5fbf0a025a969f35: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t810;
    *(uint8_t*)0x5fbf0a025a969f0f = t810;

    // 0x5fbf0a025a969f37: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t811;
    *(uint8_t*)0x5fbf0a025a969f0f = t811;

    // 0x5fbf0a025a969f39: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t812;
    *(uint8_t*)0x5fbf0a025a969f0f = t812;

    // 0x5fbf0a025a969f3b: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t813;
    *(uint8_t*)0x5fbf0a025a969f0f = t813;

    // 0x5fbf0a025a969f3d: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t814;
    *(uint8_t*)0x5fbf0a025a969f0f = t814;

    // 0x5fbf0a025a969f3f: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t815;
    *(uint8_t*)0x5fbf0a025a969f0f = t815;

    // 0x5fbf0a025a969f41: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t816;
    *(uint8_t*)0x5fbf0a025a969f0f = t816;

    // 0x5fbf0a025a969f43: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t817;
    *(uint8_t*)0x5fbf0a025a969f0f = t817;

    // 0x5fbf0a025a969f45: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t818;
    *(uint8_t*)0x5fbf0a025a969f0f = t818;

    // 0x5fbf0a025a969f47: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t819;
    *(uint8_t*)0x5fbf0a025a969f0f = t819;

    // 0x5fbf0a025a969f49: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t820;
    *(uint8_t*)0x5fbf0a025a969f0f = t820;

    // 0x5fbf0a025a969f4b: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t821;
    *(uint8_t*)0x5fbf0a025a969f0f = t821;

    // 0x5fbf0a025a969f4d: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t822;
    *(uint8_t*)0x5fbf0a025a969f0f = t822;

    // 0x5fbf0a025a969f4f: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t823;
    *(uint8_t*)0x5fbf0a025a969f0f = t823;

    // 0x5fbf0a025a969f51: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t824;
    *(uint8_t*)0x5fbf0a025a969f0f = t824;

    // 0x5fbf0a025a969f53: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t825;
    *(uint8_t*)0x5fbf0a025a969f0f = t825;

    // 0x5fbf0a025a969f55: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t826;
    *(uint8_t*)0x5fbf0a025a969f0f = t826;

    // 0x5fbf0a025a969f57: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t827;
    *(uint8_t*)0x5fbf0a025a969f0f = t827;

    // 0x5fbf0a025a969f59: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t828;
    *(uint8_t*)0x5fbf0a025a969f0f = t828;

    // 0x5fbf0a025a969f5b: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t829;
    *(uint8_t*)0x5fbf0a025a969f0f = t829;

    // 0x5fbf0a025a969f5d: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t830;
    *(uint8_t*)0x5fbf0a025a969f0f = t830;

    // 0x5fbf0a025a969f5f: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t831;
    *(uint8_t*)0x5fbf0a025a969f0f = t831;

    // 0x5fbf0a025a969f61: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t832;
    *(uint8_t*)0x5fbf0a025a969f0f = t832;

    // 0x5fbf0a025a969f63: add byte ptr [rax], al
    *(uint8_t*)0x5fbf0a025a969f0f = t833;
    *(uint8_t*)0x5fbf0a025a969f0f = t833;
```
