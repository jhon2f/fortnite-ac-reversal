# Devirtualized pseudocode — chain bdll_1803b0c35

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b0c35` |
| seed | `0xc3dae37a949f50ec` |
| insns_emulated | `3486` |
| expected_insns | `1778` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb8d1026bc9887459` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 969 |
| raw mem_writes | 5950 |
| stmts after lifting | 2188 |
| constant-only writes before fold | 1118 |
| constant-only writes after fold  | 1118 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 566 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x18
   rdx = 0x8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb8d1026bc988745b
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2794)
    t2 = (v2846 - v2826)
    t3 = (v2862 + v2854)
    t4 = (v3236 + v2794)
    t5 = (v3252 ^ v3250)
    t6 = (v3254 * v3250)
    t7 = (v3265 >> 0x3c)
    t8 = (v3274 >> 0x20)
    t9 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
   t10 = (v3283 ^ v3261)
   t11 = (v3299 ^ v3297)
   t12 = (v3301 * v3297)
   t13 = (v3312 >> 0x3c)
   t14 = (v3321 >> 0x20)
   t15 = (v3323 >> (zext<64>(extract<7:0>(v3314)) & 0x3f))
   t16 = (v3290 * v3250)
   t17 = (v3330 ^ v3308)
   t18 = (v3341 * v3297)
   t19 = (v3337 ^ v3348)
   t20 = (v3359 ^ v3352)
   t21 = concat(0x0, ((v3373 == 0) ? 0x1 : 0x0))
   t22 = (v3390 ^ v3388)
   t23 = (v3392 * v3388)
   t24 = (v3403 >> 0x3c)
   t25 = (v3412 >> 0x20)
   t26 = (v3414 >> (zext<64>(extract<7:0>(v3405)) & 0x3f))
   t27 = (v3421 ^ v3399)
   t28 = (v3428 * v3388)
   t29 = (v3435 ^ v3348)
   t30 = (v3446 ^ v3439)
   t31 = concat(0x0, ((v3460 == 0) ? 0x1 : 0x0))
   t32 = (v3455 | v3368)
   t33 = concat(0x0, ((v3487 == 1) ? 0x1 : 0x0))
   t34 = (v3493 ^ v3491)
   t35 = (v3495 * v3491)
   t36 = (v3506 >> 0x3c)
   t37 = (v3515 >> 0x20)
   t38 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
   t39 = (v3524 ^ v3502)
   t40 = (v3531 * v3491)
   t41 = (v3538 ^ v3348)
   t42 = concat(0x0, ((v3564 == 0) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v3564 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3583)
   t45 = (v3602 * v2906)
   t46 = (v3663 - v3676)
   t47 = (v3678 + v3656)
   t48 = (v3694 + v3686)
   t49 = (v4041 + v2906)
   t50 = (v4045 - v3609)
   t51 = (v4061 + v3248)
   t52 = (v4063 + v3609)
   t53 = (v3240 ^ v4836)
   t54 = (v4838 * v4836)
   t55 = (v4849 >> 0x3c)
   t56 = (v4858 >> 0x20)
   t57 = (v4860 >> (zext<64>(extract<7:0>(v4851)) & 0x3f))
   t58 = zext<?>(v4876)
   t59 = (v4867 ^ v4845)
   t60 = (v4897 * v4836)
   t61 = (v4904 ^ v3348)
   t62 = (v4934 + v4348)
   t63 = (v4969 - v4961)
   t64 = (v4990 + v4971)
   t65 = (v4992 * v4884)
   t66 = (v4961 + v5000)
   t67 = (v5041 - v5026)
   t68 = (v5068 & v5070)
   t69 = -(v5081)
   t70 = (v5083 & v5070)
   t71 = (v5098 - v5079)
   t72 = (v5066 >> 0x21)
   t73 = (v5115 >> 0x21)
   t74 = zext<?>(v5132)
   t75 = zext<?>(v5141)
   t76 = (v5100 & v5070)
   t77 = zext<?>(v5165)
   t78 = (v5166 << 0x21)
   t79 = (v5174 | v5150)
   t80 = (v5190 ^ v5188)
   t81 = (v5192 * v5188)
   t82 = (v5203 >> 0x3c)
   t83 = (v5212 >> 0x20)
   t84 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t85 = (v5221 ^ v5199)
   t86 = (v5237 ^ v5235)
   t87 = (v5239 * v5235)
   t88 = (v5250 >> 0x3c)
   t89 = (v5259 >> 0x20)
   t90 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
   t91 = (v5228 * v5188)
   t92 = (v5268 ^ v5246)
   t93 = (v5279 * v5235)
   t94 = (v5286 ^ v5275)
   t95 = concat(0x0, ((v5312 == 1) ? 0x1 : 0x0))
   t96 = (v5318 ^ v5316)
   t97 = (v5320 * v5316)
   t98 = (v5331 >> 0x3c)
   t99 = (v5340 >> 0x20)
  t100 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
  t101 = (v5349 ^ v5327)
  t102 = (v5356 * v5316)
  t103 = (v5363 ^ v5275)
  t104 = concat(0x0, ((v5396 == 1) ? 0x1 : 0x0))
  t105 = (v5402 ^ v5400)
  t106 = (v5404 * v5400)
  t107 = (v5415 >> 0x3c)
  t108 = (v5424 >> 0x20)
  t109 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
  t110 = (v5433 ^ v5411)
  t111 = (v5440 * v5400)
  t112 = (v5447 ^ v5275)
  t113 = concat(0x0, ((v5473 == 1) ? 0x1 : 0x0))
  t114 = (v5181 ^ v5477)
  t115 = (v5479 * v5477)
  t116 = (v5490 >> 0x3c)
  t117 = (v5499 >> 0x20)
  t118 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t119 = zext<?>(v5515)
  t120 = (v5508 ^ v5486)
  t121 = (v5541 * v5477)
  t122 = (v5548 ^ v5275)
  t123 = (v5570 - v5572)
  t124 = (v5574 - v5039)
  t125 = (v5602 + v5594)
  t126 = (v5614 ^ v5612)
  t127 = (v5616 * v5612)
  t128 = (v5627 >> 0x3c)
  t129 = (v5636 >> 0x20)
  t130 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
  t131 = (v5645 ^ v5623)
  t132 = (v5661 ^ v5659)
  t133 = (v5663 * v5659)
  t134 = (v5674 >> 0x3c)
  t135 = (v5683 >> 0x20)
  t136 = (v5685 >> (zext<64>(extract<7:0>(v5676)) & 0x3f))
  t137 = (v5652 * v5612)
  t138 = (v5692 ^ v5670)
  t139 = (v5703 * v5659)
  t140 = (v5699 ^ v5710)
  t141 = (v5723 ^ v5721)
  t142 = (v5725 * v5721)
  t143 = (v5736 >> 0x3c)
  t144 = (v5745 >> 0x20)
  t145 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
  t146 = (v5761 ^ v5714)
  t147 = (v5754 ^ v5732)
  t148 = (v5770 * v5721)
  t149 = (v5777 ^ v5710)
  t150 = (v5788 ^ v5781)
  t151 = (v5790 | v5763)
  t152 = (v5079 ^ v5804)
  t153 = (v5806 * v5804)
  t154 = (v5817 >> 0x3c)
  t155 = (v5826 >> 0x20)
  t156 = (v5828 >> (zext<64>(extract<7:0>(v5819)) & 0x3f))
  t157 = (v5835 ^ v5813)
  t158 = (v5842 * v5804)
  t159 = (v5849 ^ v5710)
  t160 = (v5860 ^ v5853)
  t161 = (v5862 | v5797)
  t162 = concat(0x0, ((v5885 == 0) ? 0x1 : 0x0))
  t163 = zext<?>(v5893)
  t164 = (v5997 - v5590)
  t165 = (v6069 + v6021)
  t166 = (v6414 - v5590)
  t167 = (v6456 + v6448)
  t168 = (v6466 + v4097)
  t169 = (v6502 + v6500)
  t170 = (v6578 - v6580)
  t171 = (v6582 * v6594)
  t172 = (v6601 + v6580)
  t173 = (v6685 - v6678)
  t174 = (v6687 * v6571)
  t175 = (v6701 * v6594)
  t176 = (v6678 + v6695)
  t177 = (v6723 - v6695)
  t178 = (v6772 - v6774)
  t179 = (v6776 * v6594)
  t180 = (v6797 | v3566)
  t181 = (v6790 | v6799)
  t182 = (v6815 * v6774)
  t183 = (v6821 * v6774)
  t184 = (v6829 * v6827)
  t185 = (v6831 + v6817)
  t186 = (v6823 * v6813)
  t187 = (v6784 + v6774)
  t188 = (v6855 * v6774)
  t189 = (v6774 * v6827)
  t190 = (v6857 + v6843)
  t191 = (v6861 + v6843)
  t192 = (v6933 - v6935)
  t193 = concat(0x0, (((v3564 == 0) ? 0x1 : 0x0) | v3472))
  t194 = concat(0x0, (((v3373 == 0) ? 0x1 : 0x0) | (((v3564 == 0) ? 0x1 : 0x0) | v3472)))
  t195 = zext<?>(v7059)
  t196 = zext<?>(v7062)
  t197 = (v7086 * v6937)
  t198 = (v7093 + v6935)
  t199 = (v7123 * v7116)
  t200 = (v7129 + v7125)
  t201 = (v7131 * v4188)
  t202 = (v7154 * v7116)
  t203 = (v7160 + v7156)
  t204 = (v7211 + v7203)
  t205 = (v7213 * v7221)
  t206 = (v7235 - v7227)
  t207 = (v7251 - v7227)
  t208 = (v7271 + v7269)
  t209 = (v5970 - v7227)
  t210 = (v7311 + v7303)
  t211 = (v6405 - v7227)
  t212 = (v7359 + v7351)
  t213 = (v7227 + v4097)
  t214 = (v7401 + v7393)
  t215 = (v7482 * v7221)
  t216 = (v7472 - v7484)
  t217 = (v7496 + v7488)
  t218 = (v7518 + v7510)
  t219 = (v7540 + v7532)
  t220 = (v7554 + v7480)
  t221 = (v7574 + v7484)
  t222 = (v7622 + v7614)
  t223 = (v7624 + v6516)
  t224 = (v7816 * v7814)
  t225 = (v7822 >> 0x20)
  t226 = (v7831 >> 0x3c)
  t227 = (v7824 >> (zext<64>(extract<7:0>(v7833)) & 0x3f))
  t228 = (v7818 ^ v7840)
  t229 = (v7860 * v7814)
  t230 = (v7867 ^ v7672)
  t231 = (0x8 + v7812)
  t232 = (0x8 + v7682)
  t233 = (v7884 * v7871)
  t234 = (v7890 ^ v7672)
  t235 = (v7892 ^ v7886)
  t236 = zext<?>(v7906)
  t237 = zext<?>(v7909)
  t238 = (v7882 >> 0x7)
  t239 = (v7878 * v7871)
  t240 = (v7928 - v7924)
  t241 = extract<63:56>(v2059)
  t242 = extract<55:48>(v2059)
  t243 = extract<47:40>(v2059)
  t244 = extract<39:32>(v2059)
  t245 = extract<31:24>(v2059)
  t246 = extract<23:16>(v2059)
  t247 = extract<15:8>(v2059)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2048)
  t263 = extract<55:48>(v2048)
  t264 = extract<47:40>(v2048)
  t265 = extract<39:32>(v2048)
  t266 = extract<31:24>(v2048)
  t267 = extract<23:16>(v2048)
  t268 = extract<15:8>(v2048)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2247)
  t298 = extract<55:48>(v2247)
  t299 = extract<47:40>(v2247)
  t300 = extract<39:32>(v2247)
  t301 = extract<31:24>(v2247)
  t302 = extract<23:16>(v2247)
  t303 = extract<15:8>(v2247)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2057)
  t319 = extract<55:48>(v2057)
  t320 = extract<47:40>(v2057)
  t321 = extract<39:32>(v2057)
  t322 = extract<31:24>(v2057)
  t323 = extract<23:16>(v2057)
  t324 = extract<15:8>(v2057)
  t325 = extract<63:56>(v2906)
  t326 = extract<55:48>(v2906)
  t327 = extract<47:40>(v2906)
  t328 = extract<39:32>(v2906)
  t329 = extract<31:24>(v2906)
  t330 = extract<23:16>(v2906)
  t331 = extract<15:8>(v2906)
  t332 = (v3542 - v3549)
  t333 = (extract<31:0>(v3581) & extract<31:0>(v3489))
  t334 = extract<63:56>(v3584)
  t335 = extract<55:48>(v3584)
  t336 = extract<47:40>(v3584)
  t337 = extract<39:32>(v3584)
  t338 = extract<31:24>(v3583)
  t339 = extract<23:16>(v3583)
  t340 = extract<15:8>(v3583)
  t341 = extract<63:56>(v2794)
  t342 = extract<55:48>(v2794)
  t343 = extract<47:40>(v2794)
  t344 = extract<39:32>(v2794)
  t345 = extract<31:24>(v2794)
  t346 = extract<23:16>(v2794)
  t347 = extract<15:8>(v2794)
  t348 = extract<63:56>(v4110)
  t349 = extract<55:48>(v4110)
  t350 = extract<47:40>(v4110)
  t351 = extract<39:32>(v4110)
  t352 = extract<31:24>(v4110)
  t353 = extract<23:16>(v4110)
  t354 = extract<15:8>(v4110)
  t355 = extract<63:56>(v4123)
  t356 = extract<55:48>(v4123)
  t357 = extract<47:40>(v4123)
  t358 = extract<39:32>(v4123)
  t359 = extract<31:24>(v4123)
  t360 = extract<23:16>(v4123)
  t361 = extract<15:8>(v4123)
  t362 = extract<63:56>(v4149)
  t363 = extract<55:48>(v4149)
  t364 = extract<47:40>(v4149)
  t365 = extract<39:32>(v4149)
  t366 = extract<31:24>(v4149)
  t367 = extract<23:16>(v4149)
  t368 = extract<15:8>(v4149)
  t369 = extract<63:56>(v4162)
  t370 = extract<55:48>(v4162)
  t371 = extract<47:40>(v4162)
  t372 = extract<39:32>(v4162)
  t373 = extract<31:24>(v4162)
  t374 = extract<23:16>(v4162)
  t375 = extract<15:8>(v4162)
  t376 = extract<63:56>(v4175)
  t377 = extract<55:48>(v4175)
  t378 = extract<47:40>(v4175)
  t379 = extract<39:32>(v4175)
  t380 = extract<31:24>(v4175)
  t381 = extract<23:16>(v4175)
  t382 = extract<15:8>(v4175)
  t383 = extract<63:56>(v4188)
  t384 = extract<55:48>(v4188)
  t385 = extract<47:40>(v4188)
  t386 = extract<39:32>(v4188)
  t387 = extract<31:24>(v4188)
  t388 = extract<23:16>(v4188)
  t389 = extract<15:8>(v4188)
  t390 = (0x1 & v3583)
  t391 = extract<63:56>(v4877)
  t392 = extract<55:48>(v4877)
  t393 = extract<47:40>(v4877)
  t394 = extract<39:32>(v4877)
  t395 = extract<31:24>(v4876)
  t396 = extract<23:16>(v4876)
  t397 = extract<15:8>(v4876)
  t398 = extract<63:56>(v4938)
  t399 = extract<55:48>(v4938)
  t400 = extract<47:40>(v4938)
  t401 = extract<39:32>(v4938)
  t402 = extract<31:24>(v4938)
  t403 = extract<23:16>(v4938)
  t404 = extract<15:8>(v4938)
  t405 = extract<63:56>(v5026)
  t406 = extract<55:48>(v5026)
  t407 = extract<47:40>(v5026)
  t408 = extract<39:32>(v5026)
  t409 = extract<31:24>(v5026)
  t410 = extract<23:16>(v5026)
  t411 = extract<15:8>(v5026)
  t412 = (v5091 - 0x1)
  t413 = ((extract<31:0>(v5108) + 0xffffffff) + zext<?>(v5126))
  t414 = (v5132 - extract<31:0>(v5117))
  t415 = (v5150 - v5072)
  t416 = (v5141 + zext<?>(v5159))
  t417 = (v5290 - v5297)
  t418 = (v5374 - v5381)
  t419 = (v5451 - v5458)
  t420 = (extract<31:0>(v5475) & extract<31:0>(v5398))
  t421 = extract<63:56>(v5552)
  t422 = extract<55:48>(v5552)
  t423 = extract<47:40>(v5552)
  t424 = extract<39:32>(v5552)
  t425 = extract<31:24>(v5552)
  t426 = extract<23:16>(v5552)
  t427 = extract<15:8>(v5552)
  t428 = (extract<31:0>(v5891) & 0x1)
  t429 = extract<63:56>(v6516)
  t430 = extract<55:48>(v6516)
  t431 = extract<47:40>(v6516)
  t432 = extract<39:32>(v6516)
  t433 = extract<31:24>(v6516)
  t434 = extract<23:16>(v6516)
  t435 = extract<15:8>(v6516)
  t436 = extract<63:56>(v6605)
  t437 = extract<55:48>(v6605)
  t438 = extract<47:40>(v6605)
  t439 = extract<39:32>(v6605)
  t440 = extract<31:24>(v6605)
  t441 = extract<23:16>(v6605)
  t442 = extract<15:8>(v6605)
  t443 = extract<63:56>(v6961)
  t444 = extract<55:48>(v6961)
  t445 = extract<47:40>(v6961)
  t446 = extract<39:32>(v6961)
  t447 = extract<31:24>(v6961)
  t448 = extract<23:16>(v6961)
  t449 = extract<15:8>(v6961)
  t450 = extract<63:56>(v6974)
  t451 = extract<55:48>(v6974)
  t452 = extract<47:40>(v6974)
  t453 = extract<39:32>(v6974)
  t454 = extract<31:24>(v6974)
  t455 = extract<23:16>(v6974)
  t456 = extract<15:8>(v6974)
  t457 = extract<63:56>(v6764)
  t458 = extract<55:48>(v6764)
  t459 = extract<47:40>(v6764)
  t460 = extract<39:32>(v6764)
  t461 = extract<31:24>(v6764)
  t462 = extract<23:16>(v6764)
  t463 = extract<15:8>(v6764)
  t464 = extract<63:56>(v6847)
  t465 = extract<55:48>(v6847)
  t466 = extract<47:40>(v6847)
  t467 = extract<39:32>(v6847)
  t468 = extract<31:24>(v6847)
  t469 = extract<23:16>(v6847)
  t470 = extract<15:8>(v6847)
  t471 = extract<63:56>(v6713)
  t472 = extract<55:48>(v6713)
  t473 = extract<47:40>(v6713)
  t474 = extract<39:32>(v6713)
  t475 = extract<31:24>(v6713)
  t476 = extract<23:16>(v6713)
  t477 = extract<15:8>(v6713)
  t478 = extract<63:56>(v6922)
  t479 = extract<55:48>(v6922)
  t480 = extract<47:40>(v6922)
  t481 = extract<39:32>(v6922)
  t482 = extract<31:24>(v6922)
  t483 = extract<23:16>(v6922)
  t484 = extract<15:8>(v6922)
  t485 = (((v3373 == 0) ? 0x1 : 0x0) | (((v3564 == 0) ? 0x1 : 0x0) | v3472))
  t486 = zext<?>(v7058)
  t487 = (0x1 & v7059)
  t488 = extract<63:56>(v7097)
  t489 = extract<55:48>(v7097)
  t490 = extract<47:40>(v7097)
  t491 = extract<39:32>(v7097)
  t492 = extract<31:24>(v7097)
  t493 = extract<23:16>(v7097)
  t494 = extract<15:8>(v7097)
  t495 = extract<63:56>(v7139)
  t496 = extract<55:48>(v7139)
  t497 = extract<47:40>(v7139)
  t498 = extract<39:32>(v7139)
  t499 = extract<31:24>(v7139)
  t500 = extract<23:16>(v7139)
  t501 = extract<15:8>(v7139)
  t502 = extract<63:56>(v7417)
  t503 = extract<55:48>(v7417)
  t504 = extract<47:40>(v7417)
  t505 = extract<39:32>(v7417)
  t506 = extract<31:24>(v7417)
  t507 = extract<23:16>(v7417)
  t508 = extract<15:8>(v7417)
  t509 = extract<63:56>(v7688)
  t510 = extract<55:48>(v7688)
  t511 = extract<47:40>(v7688)
  t512 = extract<39:32>(v7688)
  t513 = extract<31:24>(v7688)
  t514 = extract<23:16>(v7688)
  t515 = extract<15:8>(v7688)
  t516 = extract<63:56>(v7692)
  t517 = extract<55:48>(v7692)
  t518 = extract<47:40>(v7692)
  t519 = extract<39:32>(v7692)
  t520 = extract<31:24>(v7692)
  t521 = extract<23:16>(v7692)
  t522 = extract<15:8>(v7692)
  t523 = extract<63:56>(v7708)
  t524 = extract<55:48>(v7708)
  t525 = extract<47:40>(v7708)
  t526 = extract<39:32>(v7708)
  t527 = extract<31:24>(v7708)
  t528 = extract<23:16>(v7708)
  t529 = extract<15:8>(v7708)
  t530 = extract<63:56>(v7666)
  t531 = extract<55:48>(v7666)
  t532 = extract<47:40>(v7666)
  t533 = extract<39:32>(v7666)
  t534 = extract<31:24>(v7666)
  t535 = extract<23:16>(v7666)
  t536 = extract<15:8>(v7666)
  t537 = extract<63:56>(v7700)
  t538 = extract<55:48>(v7700)
  t539 = extract<47:40>(v7700)
  t540 = extract<39:32>(v7700)
  t541 = extract<31:24>(v7700)
  t542 = extract<23:16>(v7700)
  t543 = extract<15:8>(v7700)
  t544 = extract<31:0>(v7882)
  t545 = (v7906 & 0x7f)
  t546 = extract<7:0>(v7917)
  t547 = (0x2 * extract<7:0>(v7917))
  t548 = (0x3 * extract<7:0>(v7917))
  t549 = (0x4 * extract<7:0>(v7917))
  t550 = (0x5 * extract<7:0>(v7917))
  t551 = (0x6 * extract<7:0>(v7917))
  t552 = (0x7 * extract<7:0>(v7917))
  t553 = (0x8 * extract<7:0>(v7917))
  t554 = (0x9 * extract<7:0>(v7917))
  t555 = (0xa * extract<7:0>(v7917))
  t556 = (0xb * extract<7:0>(v7917))
  t557 = (0xc * extract<7:0>(v7917))
  t558 = (0xd * extract<7:0>(v7917))
  t559 = (0xe * extract<7:0>(v7917))
  t560 = (0xf * extract<7:0>(v7917))
  t561 = (0x10 * extract<7:0>(v7917))
  t562 = (0x11 * extract<7:0>(v7917))
  t563 = (0x12 * extract<7:0>(v7917))
  t564 = (0x13 * extract<7:0>(v7917))
  t565 = (0x14 * extract<7:0>(v7917))
  t566 = (0x15 * extract<7:0>(v7917))
  t567 = (0x16 * extract<7:0>(v7917))
  t568 = (0x17 * extract<7:0>(v7917))
  t569 = (0x18 * extract<7:0>(v7917))
  t570 = (0x19 * extract<7:0>(v7917))
  t571 = (0x1a * extract<7:0>(v7917))
  t572 = (0x1b * extract<7:0>(v7917))
  t573 = (0x1c * extract<7:0>(v7917))
  t574 = (0x1d * extract<7:0>(v7917))
  t575 = (0x1e * extract<7:0>(v7917))
  t576 = (0x1f * extract<7:0>(v7917))
  t577 = (0x20 * extract<7:0>(v7917))
  t578 = (0x21 * extract<7:0>(v7917))
  t579 = (0x22 * extract<7:0>(v7917))
  t580 = (0x23 * extract<7:0>(v7917))
  t581 = (0x24 * extract<7:0>(v7917))
  t582 = (0x25 * extract<7:0>(v7917))
  t583 = (0x26 * extract<7:0>(v7917))
  t584 = (0x27 * extract<7:0>(v7917))
  t585 = (0x28 * extract<7:0>(v7917))
  t586 = (0x29 * extract<7:0>(v7917))
  t587 = (0x2a * extract<7:0>(v7917))
  t588 = (0x2b * extract<7:0>(v7917))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ac837b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811759da: mov rbp, rsp
    rbp = v2770;

    // 0x1811759e4: mov rax, r12
    rax = v2673;

    // 0x1811759e7: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x1811759ef: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1811759fe: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x181175a06: mov r11, rax
    r11 = v2792;

    // 0x181175a25: sub rax, r10
    rax = t1;

    // 0x181175a28: sub rax, rsi
    rax = t2;

    // 0x181175a42: mov rdi, rbx
    rdi = v2864;

    // 0x181175a45: xor rdi, rdx
    rdi = v2866;

    // 0x181175a4c: mov rcx, rdi
    rcx = v2877;

    // 0x181175a53: mov rsi, rdi
    rsi = v2877;

    // 0x181175a5d: add r9, rax
    r9 = t3;

    // 0x181175a75: mov rdx, rbx
    rdx = v2864;

    // 0x181175a78: xor rdx, rax
    rdx = v2936;

    // 0x181175a7f: mov rcx, rdx
    rcx = v2947;

    // 0x181175a86: mov r9, rdx
    r9 = v2947;

    // 0x181175ab1: mov rsi, rbx
    rsi = v2864;

    // 0x181175ab4: xor rsi, rdx
    rsi = v3003;

    // 0x181175abb: mov rcx, rsi
    rcx = v3014;

    // 0x181175ac2: mov r8, rsi
    r8 = v3014;

    // 0x181175ac9: shr r8, cl
    r8 = v3029;

    // 0x181175af6: mov r8, rbx
    r8 = v2864;

    // 0x181175af9: xor r8, rsi
    r8 = v3090;

    // 0x181175b00: mov rcx, r8
    rcx = v3101;

    // 0x181175b07: mov r14, r8
    r14 = v3101;

    // 0x181175b28: or rcx, rax
    rcx = v2996;

    // 0x181175b31: or rdx, rcx
    rdx = v3157;

    // 0x181175b37: mov rdx, rax
    rdx = v3189;

    // 0x181175b6d: add r13, r10
    r13 = t4;

    // 0x181175b70: mov r11, r10
    r11 = v2794;

    // 0x181175b7d: mov r8, r13
    r8 = v3240;

    // 0x181175b80: xor r8, rax
    r8 = t5;

    // 0x181175b83: imul r8, rax
    r8 = t6;

    // 0x181175b87: mov rcx, r8
    rcx = v3261;

    // 0x181175b8a: shr rcx, 0x3c
    rcx = t7;

    // 0x181175b8e: mov rsi, r8
    rsi = v3261;

    // 0x181175b91: shr rsi, 0x20
    rsi = t8;

    // 0x181175b95: shr rsi, cl
    rsi = t9;

    // 0x181175b98: xor rsi, r8
    rsi = t10;

    // 0x181175ba5: mov r15, r13
    r15 = v3240;

    // 0x181175ba8: xor r15, r14
    r15 = t11;

    // 0x181175bab: imul r15, r14
    r15 = t12;

    // 0x181175baf: mov rcx, r15
    rcx = v3308;

    // 0x181175bb2: shr rcx, 0x3c
    rcx = t13;

    // 0x181175bb6: mov r8, r15
    r8 = v3308;

    // 0x181175bb9: shr r8, 0x20
    r8 = t14;

    // 0x181175bbd: shr r8, cl
    r8 = t15;

    // 0x181175bc0: imul rsi, rax
    rsi = t16;

    // 0x181175bc4: xor r8, r15
    r8 = t17;

    // 0x181175bc7: imul r8, r14
    r8 = t18;

    // 0x181175bcb: xor rsi, r8
    rsi = t19;

    // 0x181175bda: xor rax, rsi
    rax = t20;

    // 0x181175bdd: setne cl
    rcx = t21;

    // 0x181175bf1: mov r14, r13
    r14 = v3240;

    // 0x181175bf4: xor r14, rsi
    r14 = t22;

    // 0x181175bf7: imul r14, rsi
    r14 = t23;

    // 0x181175bfb: mov rcx, r14
    rcx = v3399;

    // 0x181175bfe: shr rcx, 0x3c
    rcx = t24;

    // 0x181175c02: mov r15, r14
    r15 = v3399;

    // 0x181175c05: shr r15, 0x20
    r15 = t25;

    // 0x181175c09: shr r15, cl
    r15 = t26;

    // 0x181175c0c: xor r15, r14
    r15 = t27;

    // 0x181175c0f: imul r15, rsi
    r15 = t28;

    // 0x181175c13: xor r15, r8
    r15 = t29;

    // 0x181175c22: xor rcx, r15
    rcx = t30;

    // 0x181175c25: setne sil
    rsi = t31;

    // 0x181175c32: or rcx, rax
    rcx = t32;

    // 0x181175c35: sete sil
    rsi = t33;

    // 0x181175c43: mov r14, r13
    r14 = v3240;

    // 0x181175c46: xor r14, rax
    r14 = t34;

    // 0x181175c49: imul r14, rax
    r14 = t35;

    // 0x181175c4d: mov rcx, r14
    rcx = v3502;

    // 0x181175c50: shr rcx, 0x3c
    rcx = t36;

    // 0x181175c54: mov r15, r14
    r15 = v3502;

    // 0x181175c57: shr r15, 0x20
    r15 = t37;

    // 0x181175c5b: shr r15, cl
    r15 = t38;

    // 0x181175c5e: xor r15, r14
    r15 = t39;

    // 0x181175c61: imul r15, rax
    r15 = t40;

    // 0x181175c65: xor r15, r8
    r15 = t41;

    // 0x181175c77: setne cl
    rcx = t42;

    // 0x181175c86: sete dil
    rdi = t43;

    // 0x181175c8a: and edi, esi
    rdi = t44;

    // 0x181175c90: or rdi, rdx
    rdi = v3584;

    // 0x181175c93: imul rdi, qword ptr [rbp - 0x10]
    rdi = t45;

    // 0x181175cbf: mov rcx, r10
    rcx = v2794;

    // 0x181175ccd: sub rcx, rdx
    rcx = t46;

    // 0x181175cd0: add rcx, rax
    rcx = t47;

    // 0x181175cdd: add r12, rcx
    r12 = t48;

    // 0x181175cea: mov r10, rbx
    r10 = v2864;

    // 0x181175ced: mov r15, rbx
    r15 = v2864;

    // 0x181175cf0: xor r15, r14
    r15 = v3704;

    // 0x181175cf7: mov rcx, r15
    rcx = v3717;

    // 0x181175cfe: mov rax, r15
    rax = v3717;

    // 0x181175d15: mov r15, rbx
    r15 = v2864;

    // 0x181175d18: xor r15, rdx
    r15 = v3753;

    // 0x181175d1f: mov rcx, r15
    rcx = v3764;

    // 0x181175d26: mov rsi, r15
    rsi = v3764;

    // 0x181175d5c: mov rdx, rbx
    rdx = v2864;

    // 0x181175d5f: xor rdx, rax
    rdx = v3834;

    // 0x181175d66: mov rcx, rdx
    rcx = v3845;

    // 0x181175d6d: mov r15, rdx
    r15 = v3845;

    // 0x181175da3: mov rdx, r10
    rdx = v3706;

    // 0x181175dad: xor rdx, rax
    rdx = v3924;

    // 0x181175db4: mov rcx, rdx
    rcx = v3946;

    // 0x181175dbb: mov r15, rdx
    r15 = v3946;

    // 0x181175df2: imul r12, rcx
    r12 = v3696;

    // 0x181175df6: add r12, qword ptr [rbp - 0x10]
    r12 = t49;

    // 0x181175dfa: sub r12, rdi
    r12 = t50;

    // 0x181175dfd: mov rax, qword ptr [rbp - 0x30]
    rax = v2826;

    // 0x181175e01: add rax, r11
    rax = t51;

    // 0x181175e04: add rax, rdi
    rax = t52;

    // 0x181175e07: mov r15, qword ptr [rbp - 0x18]
    r15 = v3641;

    // 0x181175e0f: add rax, r12
    rax = v4071;

    // 0x181175e12: mov rdx, rax
    rdx = v4085;

    // 0x181175e15: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x181175e19: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x181175e20: mov rax, qword ptr [r11 + 8]
    rax = v2059;

    // 0x181175e28: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x181175e30: mov rax, qword ptr [r11 + 0x50]
    rax = v2234;

    // 0x181175e3b: mov rax, qword ptr [r11 + 0x78]
    rax = v2048;

    // 0x181175e46: mov rax, qword ptr [r11 + 0x80]
    rax = v2049;

    // 0x181175e54: mov rax, qword ptr [r11 + 0xf0]
    rax = v2247;

    // 0x181175e62: mov rax, qword ptr [r11 + 0x138]
    rax = v2053;

    // 0x181175e89: mov r11, rbx
    r11 = v4207;

    // 0x181175e99: mov rax, rdi
    rax = v4203;

    // 0x181175ea6: mov rdx, rdi
    rdx = v4203;

    // 0x181175eba: add r14, rdx
    r14 = v4264;

    // 0x181175ebd: imul r14, rcx
    r14 = v4279;

    // 0x181175ecb: xor r10, rax
    r10 = v4291;

    // 0x181175ed2: mov rcx, r10
    rcx = v4300;

    // 0x181175ed9: mov rbx, r10
    rbx = v4300;

    // 0x181175f0b: mov r12, qword ptr [rbp - 0x58]
    r12 = v3077;

    // 0x181175f1c: mov r9, rdi
    r9 = v4203;

    // 0x181175f1f: xor r9, rax
    r9 = v4395;

    // 0x181175f26: mov rcx, r9
    rcx = v4406;

    // 0x181175f2d: mov r10, r9
    r10 = v4406;

    // 0x181175f44: mov r15, rdi
    r15 = v4203;

    // 0x181175f47: xor r15, r9
    r15 = v4442;

    // 0x181175f4e: mov rcx, r15
    rcx = v4453;

    // 0x181175f55: mov r11, r15
    r11 = v4453;

    // 0x181175f77: mov r9, rdi
    r9 = v4203;

    // 0x181175f7a: xor r9, rax
    r9 = v4504;

    // 0x181175f81: mov rcx, r9
    rcx = v4515;

    // 0x181175f88: mov r15, r9
    r15 = v4515;

    // 0x181175fc4: imul rsi, r12
    rsi = v4361;

    // 0x181175fe0: mov r9, rdi
    r9 = v4203;

    // 0x181175fea: xor r9, rax
    r9 = v4633;

    // 0x181175ff1: mov rcx, r9
    rcx = v4655;

    // 0x181175ff8: mov r15, r9
    r15 = v4655;

    // 0x181176025: mov r15, rax
    r15 = v4729;

    // 0x181176032: xor rdi, rdx
    rdi = v4733;

    // 0x181176039: mov rcx, rdi
    rcx = v4742;

    // 0x181176040: mov r9, rdi
    r9 = v4742;

    // 0x18117607c: xor r13, rax
    r13 = t53;

    // 0x18117607f: imul r13, rax
    r13 = t54;

    // 0x181176083: mov rcx, r13
    rcx = v4845;

    // 0x181176086: shr rcx, 0x3c
    rcx = t55;

    // 0x18117608a: mov rdx, r13
    rdx = v4845;

    // 0x18117608d: shr rdx, 0x20
    rdx = t56;

    // 0x181176091: shr rdx, cl
    rdx = t57;

    // 0x181176097: and ecx, dword ptr [rbp - 0x20]
    rcx = t58;

    // 0x18117609a: mov r9, rcx
    r9 = v4877;

    // 0x1811760a1: xor rdx, r13
    rdx = t59;

    // 0x1811760a4: imul rdx, rax
    rdx = t60;

    // 0x1811760a8: xor rdx, r8
    rdx = t61;

    // 0x1811760ab: mov r8, qword ptr [rbp - 0x40]
    r8 = v2809;

    // 0x1811760be: add rdx, rbx
    rdx = t62;

    // 0x1811760cc: add rdi, rsi
    rdi = v4602;

    // 0x1811760cf: mov rax, rdx
    rax = v4938;

    // 0x1811760d2: sub rax, rdi
    rax = t63;

    // 0x1811760e3: add rcx, rax
    rcx = t64;

    // 0x1811760e6: imul rcx, r9
    rcx = t65;

    // 0x1811760ea: mov rax, r8
    rax = v4915;

    // 0x1811760ed: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3641;

    // 0x1811760f7: lea rdx, [rdi + rcx]
    rdx = t66;

    // 0x181176102: mov r11, rcx
    r11 = v5000;

    // 0x18117610f: sub rcx, rdx
    rcx = t67;

    // 0x18117611a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x18117611e: mov rax, rdi
    rax = v5066;

    // 0x18117612b: and rax, rsi
    rax = t68;

    // 0x18117612e: mov r13, qword ptr [rbp - 0x78]
    r13 = v4110;

    // 0x181176132: mov rcx, r13
    rcx = v5079;

    // 0x181176135: neg rcx
    rcx = t69;

    // 0x181176138: and rcx, rsi
    rcx = t70;

    // 0x18117613b: mov rdx, rdi
    rdx = v5066;

    // 0x18117613e: sub rdx, r13
    rdx = t71;

    // 0x181176141: shr rdi, 0x21
    rdi = t72;

    // 0x181176145: mov r8, r13
    r8 = v5079;

    // 0x181176148: shr r8, 0x21
    r8 = t73;

    // 0x181176150: adc edi, -1
    rdi = t74;

    // 0x181176153: sub edi, r8d
    rdi = t75;

    // 0x181176156: and rdx, rsi
    rdx = t76;

    // 0x18117615c: adc edi, 0
    rdi = t77;

    // 0x18117615f: shl rdi, 0x21
    rdi = t78;

    // 0x181176163: or rdi, rdx
    rdi = t79;

    // 0x181176170: mov rsi, rdi
    rsi = v5181;

    // 0x181176173: xor rsi, rdx
    rsi = t80;

    // 0x181176176: imul rsi, rdx
    rsi = t81;

    // 0x18117617a: mov rcx, rsi
    rcx = v5199;

    // 0x18117617d: shr rcx, 0x3c
    rcx = t82;

    // 0x181176181: mov rax, rsi
    rax = v5199;

    // 0x181176184: shr rax, 0x20
    rax = t83;

    // 0x181176188: shr rax, cl
    rax = t84;

    // 0x18117618b: xor rax, rsi
    rax = t85;

    // 0x181176198: mov r8, rdi
    r8 = v5181;

    // 0x18117619b: xor r8, rsi
    r8 = t86;

    // 0x18117619e: imul r8, rsi
    r8 = t87;

    // 0x1811761a2: mov rcx, r8
    rcx = v5246;

    // 0x1811761a5: shr rcx, 0x3c
    rcx = t88;

    // 0x1811761a9: mov r9, r8
    r9 = v5246;

    // 0x1811761ac: shr r9, 0x20
    r9 = t89;

    // 0x1811761b0: shr r9, cl
    r9 = t90;

    // 0x1811761b3: imul rax, rdx
    rax = t91;

    // 0x1811761b7: xor r9, r8
    r9 = t92;

    // 0x1811761ba: imul r9, rsi
    r9 = t93;

    // 0x1811761be: xor r9, rax
    r9 = t94;

    // 0x1811761d0: sete sil
    rsi = t95;

    // 0x1811761de: mov r8, rdi
    r8 = v5181;

    // 0x1811761e1: xor r8, rdx
    r8 = t96;

    // 0x1811761e4: imul r8, rdx
    r8 = t97;

    // 0x1811761e8: mov rcx, r8
    rcx = v5327;

    // 0x1811761eb: shr rcx, 0x3c
    rcx = t98;

    // 0x1811761ef: mov r9, r8
    r9 = v5327;

    // 0x1811761f2: shr r9, 0x20
    r9 = t99;

    // 0x1811761f6: shr r9, cl
    r9 = t100;

    // 0x1811761f9: xor r9, r8
    r9 = t101;

    // 0x1811761fc: imul r9, rdx
    r9 = t102;

    // 0x181176202: xor r9, rax
    r9 = t103;

    // 0x181176215: sete r8b
    r8 = t104;

    // 0x181176223: mov r9, rdi
    r9 = v5181;

    // 0x181176226: xor r9, rdx
    r9 = t105;

    // 0x181176229: imul r9, rdx
    r9 = t106;

    // 0x18117622d: mov rcx, r9
    rcx = v5411;

    // 0x181176230: shr rcx, 0x3c
    rcx = t107;

    // 0x181176234: mov r10, r9
    r10 = v5411;

    // 0x181176237: shr r10, 0x20
    r10 = t108;

    // 0x18117623b: shr r10, cl
    r10 = t109;

    // 0x18117623e: xor r10, r9
    r10 = t110;

    // 0x181176241: imul r10, rdx
    r10 = t111;

    // 0x181176245: xor r10, rax
    r10 = t112;

    // 0x181176258: sete r9b
    r9 = t113;

    // 0x181176266: xor rdi, rdx
    rdi = t114;

    // 0x181176269: imul rdi, rdx
    rdi = t115;

    // 0x18117626d: mov rcx, rdi
    rcx = v5486;

    // 0x181176270: shr rcx, 0x3c
    rcx = t116;

    // 0x181176274: mov r10, rdi
    r10 = v5486;

    // 0x181176277: shr r10, 0x20
    r10 = t117;

    // 0x18117627b: shr r10, cl
    r10 = t118;

    // 0x18117627e: and r9d, r8d
    r9 = t119;

    // 0x18117628b: xor r10, rdi
    r10 = t120;

    // 0x18117628e: imul r10, rdx
    r10 = t121;

    // 0x181176292: xor r10, rax
    r10 = t122;

    // 0x18117629c: mov rax, r10
    rax = v5552;

    // 0x18117629f: mov r15, qword ptr [rbp - 0x70]
    r15 = v4961;

    // 0x1811762a3: sub rax, r15
    rax = t123;

    // 0x1811762a6: sub rax, r11
    rax = t124;

    // 0x1811762a9: mov r12, r11
    r12 = v5039;

    // 0x1811762ac: mov r10, qword ptr [rbp - 0x68]
    r10 = v5051;

    // 0x1811762b0: sub rax, r10
    rax = v5582;

    // 0x1811762bd: add r11, rax
    r11 = t125;

    // 0x1811762ca: mov rax, r13
    rax = v5079;

    // 0x1811762cd: xor rax, rdx
    rax = t126;

    // 0x1811762d0: imul rax, rdx
    rax = t127;

    // 0x1811762d4: mov rcx, rax
    rcx = v5623;

    // 0x1811762d7: shr rcx, 0x3c
    rcx = t128;

    // 0x1811762db: mov rsi, rax
    rsi = v5623;

    // 0x1811762de: shr rsi, 0x20
    rsi = t129;

    // 0x1811762e2: shr rsi, cl
    rsi = t130;

    // 0x1811762e5: xor rsi, rax
    rsi = t131;

    // 0x1811762f2: mov r8, r13
    r8 = v5079;

    // 0x1811762f5: xor r8, rdi
    r8 = t132;

    // 0x1811762f8: imul r8, rdi
    r8 = t133;

    // 0x1811762fc: mov rcx, r8
    rcx = v5670;

    // 0x1811762ff: shr rcx, 0x3c
    rcx = t134;

    // 0x181176303: mov rax, r8
    rax = v5670;

    // 0x181176306: shr rax, 0x20
    rax = t135;

    // 0x18117630a: shr rax, cl
    rax = t136;

    // 0x18117630d: imul rsi, rdx
    rsi = t137;

    // 0x181176311: xor rax, r8
    rax = t138;

    // 0x181176314: imul rax, rdi
    rax = t139;

    // 0x181176318: xor rsi, rax
    rsi = t140;

    // 0x181176325: mov rdi, r13
    rdi = v5079;

    // 0x181176328: xor rdi, rdx
    rdi = t141;

    // 0x18117632b: imul rdi, rdx
    rdi = t142;

    // 0x18117632f: mov rcx, rdi
    rcx = v5732;

    // 0x181176332: shr rcx, 0x3c
    rcx = t143;

    // 0x181176336: mov r8, rdi
    r8 = v5732;

    // 0x181176339: shr r8, 0x20
    r8 = t144;

    // 0x18117633d: shr r8, cl
    r8 = t145;

    // 0x18117634a: xor rcx, rsi
    rcx = t146;

    // 0x18117634d: xor r8, rdi
    r8 = t147;

    // 0x181176350: imul r8, rdx
    r8 = t148;

    // 0x181176354: xor r8, rax
    r8 = t149;

    // 0x181176361: xor rdx, r8
    rdx = t150;

    // 0x181176364: or rdx, rcx
    rdx = t151;

    // 0x181176371: xor r13, rsi
    r13 = t152;

    // 0x181176374: imul r13, rsi
    r13 = t153;

    // 0x181176378: mov rcx, r13
    rcx = v5813;

    // 0x18117637b: shr rcx, 0x3c
    rcx = t154;

    // 0x18117637f: mov r8, r13
    r8 = v5813;

    // 0x181176382: shr r8, 0x20
    r8 = t155;

    // 0x181176386: shr r8, cl
    r8 = t156;

    // 0x181176389: xor r8, r13
    r8 = t157;

    // 0x18117638c: imul r8, rsi
    r8 = t158;

    // 0x181176390: xor r8, rax
    r8 = t159;

    // 0x18117639d: xor rax, r8
    rax = t160;

    // 0x1811763a6: or rax, rdx
    rax = t161;

    // 0x1811763b2: setne cl
    rcx = t162;

    // 0x1811763b5: and ecx, dword ptr [rbp - 0x5c]
    rcx = t163;

    // 0x1811763b8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4019;

    // 0x1811763c0: mov r14, rdx
    r14 = v5910;

    // 0x1811763cd: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3706;

    // 0x1811763d4: xor rsi, rdx
    rsi = v5919;

    // 0x1811763db: mov rcx, rsi
    rcx = v5930;

    // 0x1811763e2: mov r13, rsi
    r13 = v5930;

    // 0x1811763e9: shr r13, cl
    r13 = v5945;

    // 0x1811763f7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2796;

    // 0x181176404: or rdi, rax
    rdi = v5889;

    // 0x181176407: mov rdx, r13
    rdx = v5970;

    // 0x18117640d: sub rdx, r12
    rdx = t164;

    // 0x181176410: sub rdx, r10
    rdx = v6005;

    // 0x181176413: sub rdx, r11
    rdx = v6013;

    // 0x181176420: mov r9, rdi
    r9 = v5988;

    // 0x181176423: xor r9, rsi
    r9 = v6029;

    // 0x18117642a: mov rcx, r9
    rcx = v6040;

    // 0x181176431: mov rax, r9
    rax = v6040;

    // 0x181176445: add r8, rdx
    r8 = t165;

    // 0x181176459: mov rsi, rdi
    rsi = v5988;

    // 0x18117645c: xor rsi, rdx
    rsi = v6090;

    // 0x181176463: mov rcx, rsi
    rcx = v6101;

    // 0x18117646a: mov r9, rsi
    r9 = v6101;

    // 0x18117647f: mov r10, r14
    r10 = v5917;

    // 0x1811764a6: mov r9, rdi
    r9 = v5988;

    // 0x1811764a9: xor r9, rdx
    r9 = v6184;

    // 0x1811764b0: mov rcx, r9
    rcx = v6195;

    // 0x1811764b7: mov r14, r9
    r14 = v6195;

    // 0x1811764e9: mov r15, rdi
    r15 = v5988;

    // 0x1811764ec: xor r15, r9
    r15 = v6268;

    // 0x1811764f3: mov rcx, r15
    rcx = v6279;

    // 0x1811764fa: mov r14, r15
    r14 = v6279;

    // 0x181176525: mov r9, rcx
    r9 = v6340;

    // 0x181176532: xor rdi, r14
    rdi = v6349;

    // 0x181176539: mov rcx, rdi
    rcx = v6358;

    // 0x181176540: mov rdx, rdi
    rdx = v6358;

    // 0x181176557: mov rax, rdx
    rax = v6405;

    // 0x18117655e: sub rax, r12
    rax = t166;

    // 0x181176561: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5051;

    // 0x181176565: sub rax, rcx
    rax = v6422;

    // 0x181176568: sub rax, r11
    rax = v6432;

    // 0x18117656b: sub rax, r8
    rax = v6440;

    // 0x181176578: add rsi, rax
    rsi = t167;

    // 0x18117657b: mov rax, qword ptr [rbp - 0xc0]
    rax = v5026;

    // 0x181176582: add rax, qword ptr [rbp - 0x30]
    rax = t168;

    // 0x181176586: add rax, rcx
    rax = v6468;

    // 0x181176589: add rax, r11
    rax = v6476;

    // 0x18117658c: add rax, r8
    rax = v6484;

    // 0x18117658f: mov rcx, rax
    rcx = v6492;

    // 0x18117659c: add rax, rcx
    rax = t169;

    // 0x1811765a3: add rax, rsi
    rax = v6504;

    // 0x1811765aa: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3189;

    // 0x1811765b1: or r11, qword ptr [rbp - 0x40]
    r11 = v5008;

    // 0x1811765b5: mov rax, r11
    rax = v6537;

    // 0x1811765b8: or rax, r10
    rax = v6145;

    // 0x1811765bb: or rax, qword ptr [rbp - 0x28]
    rax = v4771;

    // 0x1811765bf: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5523;

    // 0x1811765c6: mov rsi, r10
    rsi = v6560;

    // 0x1811765c9: or rsi, qword ptr [rbp - 0x20]
    rsi = v4877;

    // 0x1811765cd: or rsi, rax
    rsi = v6564;

    // 0x1811765d0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4123;

    // 0x1811765d4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4110;

    // 0x1811765d8: sub rcx, rdi
    rcx = t170;

    // 0x1811765db: mov rax, r9
    rax = v6387;

    // 0x1811765de: mov r14, r9
    r14 = v6387;

    // 0x1811765e1: or rax, rsi
    rax = v6571;

    // 0x1811765e4: imul rcx, rax
    rcx = t171;

    // 0x1811765e8: add rcx, rdi
    rcx = t172;

    // 0x1811765f9: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4203;

    // 0x181176600: mov r8, r9
    r8 = v6626;

    // 0x18117660d: mov rdi, r9
    rdi = v6626;

    // 0x18117661e: or rdi, rbx
    rdi = v6639;

    // 0x181176621: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4149;

    // 0x181176628: sub rcx, rdi
    rcx = t173;

    // 0x18117662b: imul rcx, rsi
    rcx = t174;

    // 0x18117662f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2794;

    // 0x181176633: sub rsi, r9
    rsi = v6699;

    // 0x181176636: imul rsi, rax
    rsi = t175;

    // 0x18117663a: add rsi, r9
    rsi = v6709;

    // 0x18117663d: mov rbx, r9
    rbx = v6626;

    // 0x181176643: add rdi, rcx
    rdi = t176;

    // 0x181176646: sub rbx, rcx
    rbx = t177;

    // 0x181176649: mov r9, r14
    r9 = v6592;

    // 0x181176654: add rbx, rdi
    rbx = v6731;

    // 0x181176657: mov r15, qword ptr [rbp - 0x118]
    r15 = v4162;

    // 0x18117665e: mov r8, qword ptr [rbp - 0x110]
    r8 = v4175;

    // 0x181176665: sub r15, r8
    r15 = t178;

    // 0x181176668: imul r15, rax
    r15 = t179;

    // 0x18117666c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3462;

    // 0x181176673: or rcx, r11
    rcx = v6788;

    // 0x181176676: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3375;

    // 0x18117667d: or rdi, qword ptr [rbp - 0x88]
    rdi = t180;

    // 0x181176684: or rcx, rdi
    rcx = t181;

    // 0x181176695: imul rax, r8
    rax = t182;

    // 0x181176699: mov r14, rcx
    r14 = v6806;

    // 0x18117669c: imul r14, r8
    r14 = t183;

    // 0x1811766aa: mov r11, r14
    r11 = v6823;

    // 0x1811766ad: imul r11, r12
    r11 = t184;

    // 0x1811766b1: add r11, rax
    r11 = t185;

    // 0x1811766b4: imul r14, rdi
    r14 = t186;

    // 0x1811766b8: add r15, r8
    r15 = t187;

    // 0x1811766c5: imul rdi, r8
    rdi = t188;

    // 0x1811766c9: imul r8, r12
    r8 = t189;

    // 0x1811766cd: add rdi, r14
    rdi = t190;

    // 0x1811766d0: add r8, r14
    r8 = t191;

    // 0x1811766d7: add r11, rdi
    r11 = v6835;

    // 0x1811766da: sub r8, rdi
    r8 = v6873;

    // 0x1811766dd: mov rdi, r9
    rdi = v6747;

    // 0x1811766e0: or rdi, qword ptr [rbp - 0x38]
    rdi = v5917;

    // 0x1811766e8: add r8, r11
    r8 = v6885;

    // 0x1811766eb: mov r14, r8
    r14 = v6914;

    // 0x1811766ee: mov rax, qword ptr [rbp - 0xe8]
    rax = v4711;

    // 0x1811766fc: mov r8, qword ptr [rbp - 0x130]
    r8 = v3223;

    // 0x181176703: mov r9, qword ptr [rbp - 0x50]
    r9 = v2794;

    // 0x181176707: sub r8, r9
    r8 = t192;

    // 0x181176714: mov r12, qword ptr [rbp - 0x80]
    r12 = v2792;

    // 0x181176718: mov rax, qword ptr [rbp - 0x18]
    rax = v6516;

    // 0x181176720: mov rax, qword ptr [rbp - 0x10]
    rax = v6605;

    // 0x18117674a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3566;

    // 0x181176751: or bl, byte ptr [rbp - 0x90]
    rbx = t193;

    // 0x181176757: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3375;

    // 0x18117675e: or sil, byte ptr [rbp - 0xa0]
    rsi = t21;

    // 0x181176765: or sil, bl
    rsi = t194;

    // 0x181176768: movzx esi, sil
    rsi = t195;

    // 0x18117676c: and r11d, esi
    r11 = t196;

    // 0x18117676f: or rdi, r10
    rdi = v6560;

    // 0x181176772: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5008;

    // 0x181176776: or r11, rbx
    r11 = v7063;

    // 0x181176779: or r11, rdi
    r11 = v7079;

    // 0x18117677c: imul r11, r8
    r11 = t197;

    // 0x181176780: add r11, r9
    r11 = t198;

    // 0x18117678b: or rdi, rcx
    rdi = v6806;

    // 0x181176798: imul rax, rdi
    rax = t199;

    // 0x1811767a6: add rsi, rax
    rsi = t200;

    // 0x1811767a9: imul rsi, qword ptr [rbp - 0x120]
    rsi = t201;

    // 0x1811767c3: imul rax, rdi
    rax = t202;

    // 0x1811767d1: add rsi, rax
    rsi = t203;

    // 0x1811767f5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4771;

    // 0x1811767fd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4938;

    // 0x181176804: sub rdi, rsi
    rdi = v7201;

    // 0x181176811: add rax, rdi
    rax = t204;

    // 0x181176814: mov r9, qword ptr [rbp - 0x20]
    r9 = v4877;

    // 0x181176818: imul rax, r9
    rax = t205;

    // 0x18117681c: add rax, rsi
    rax = v7223;

    // 0x181176829: sub rsi, rax
    rsi = t206;

    // 0x181176830: mov r11, rbx
    r11 = v7077;

    // 0x181176833: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5552;

    // 0x18117683a: sub rdi, rax
    rdi = t207;

    // 0x18117683d: sub rdi, rsi
    rdi = v7253;

    // 0x181176840: mov r8, rdi
    r8 = v7261;

    // 0x18117684d: add rdi, r8
    rdi = t208;

    // 0x181176854: mov rbx, r10
    rbx = v6560;

    // 0x181176857: sub r13, rax
    r13 = t209;

    // 0x18117685a: sub r13, rsi
    r13 = v7287;

    // 0x18117685d: sub r13, rdi
    r13 = v7295;

    // 0x18117686a: add r8, r13
    r8 = t210;

    // 0x18117686d: mov r14, qword ptr [rbp - 0x38]
    r14 = v5917;

    // 0x181176875: sub rdx, rax
    rdx = t211;

    // 0x181176878: sub rdx, rsi
    rdx = v7327;

    // 0x18117687b: sub rdx, rdi
    rdx = v7335;

    // 0x18117687e: sub rdx, r8
    rdx = v7343;

    // 0x18117688b: add r10, rdx
    r10 = t212;

    // 0x18117688e: add rax, qword ptr [rbp - 0x30]
    rax = t213;

    // 0x181176892: add rax, rsi
    rax = v7369;

    // 0x181176895: add rax, rdi
    rax = v7377;

    // 0x181176898: add rax, r8
    rax = v7385;

    // 0x1811768a5: add rdx, rax
    rdx = t214;

    // 0x1811768a8: mov r15, qword ptr [rbp - 0x48]
    r15 = v6592;

    // 0x1811768b0: add rdx, r10
    rdx = v7403;

    // 0x1811768c5: mov rax, qword ptr [rbp - 0x58]
    rax = v4388;

    // 0x1811768c9: imul rsi, rax
    rsi = v7436;

    // 0x1811768de: imul rdx, rax
    rdx = v7452;

    // 0x1811768f3: sub rdx, rax
    rdx = v7454;

    // 0x181176904: imul rdi, r9
    rdi = t215;

    // 0x181176908: sub rdx, rdi
    rdx = t216;

    // 0x181176915: add r8, rdx
    r8 = t217;

    // 0x18117691c: sub rdx, r8
    rdx = v7488;

    // 0x181176929: add r11, rdx
    r11 = t218;

    // 0x181176930: sub rdx, r11
    rdx = v7510;

    // 0x18117693d: add rbx, rdx
    rbx = t219;

    // 0x181176944: sub rdx, rbx
    rdx = v7532;

    // 0x181176947: add rdx, r10
    rdx = t220;

    // 0x18117694e: add rax, rsi
    rax = v7444;

    // 0x181176951: add rax, rdi
    rax = t221;

    // 0x181176954: add rax, r8
    rax = v7582;

    // 0x181176957: add rax, r11
    rax = v7590;

    // 0x18117695a: add rax, rbx
    rax = v7598;

    // 0x18117695d: add rax, rdx
    rax = v7606;

    // 0x18117696a: add rdx, rax
    rdx = t222;

    // 0x18117696d: add rdx, qword ptr [rbp - 0x18]
    rdx = t223;

    // 0x181176978: pop rbp
    rbp = v2057;

    // 0x1803b0c20: mov rsp, r12
    rsp = v6959;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6974;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6764;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6847;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6713;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6922;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7097;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7139;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7170;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18006a4c3: mov rsi, rcx
    rsi = v7680;

    // 0x18006a4d0: mov r15, r8
    r15 = v7672;

    // 0x18006a4d3: imul r15, rax
    r15 = t224;

    // 0x18006a4d7: mov r9, r15
    r9 = v7818;

    // 0x18006a4da: shr r9, 0x20
    r9 = t225;

    // 0x18006a4de: mov rcx, r15
    rcx = v7818;

    // 0x18006a4e1: shr rcx, 0x3c
    rcx = t226;

    // 0x18006a4e5: shr r9, cl
    r9 = t227;

    // 0x18006a4f2: mov rdi, rdx
    rdi = v7682;

    // 0x18006a4f5: xor r15, r9
    r15 = t228;

    // 0x18006a4f8: imul r15, rax
    r15 = t229;

    // 0x18006a4fc: xor r15, r8
    r15 = t230;

    // 0x18006a509: lea rcx, [rsi + 8]
    rcx = t231;

    // 0x18006a50d: lea rax, [rdx + 8]
    rax = t232;

    // 0x18006a51b: imul rdx, r15
    rdx = t233;

    // 0x18006a529: xor rbx, r8
    rbx = t234;

    // 0x18006a52c: xor rbx, rdx
    rbx = t235;

    // 0x18006a52f: mov edx, eax
    rdx = t236;

    // 0x18006a531: and edx, 0x7f
    rdx = t237;

    // 0x18006a534: shr rax, 7
    rax = t238;

    // 0x18006a538: imul r14, r15
    r14 = t239;

    // 0x18006a543: sub r10, r14
    r10 = t240;

    // 0x18006a546: mov r8, rax
    r8 = v7917;

    // 0x18006a549: mov r9, rbx
    r9 = v7899;

    // 0x18006a54c: call r10
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee7f = t248;
    *(uint8_t*)0x7fff001fee7e = t249;
    *(uint8_t*)0x7fff001fee7d = t250;
    *(uint8_t*)0x7fff001fee7c = t251;
    *(uint8_t*)0x7fff001fee7b = t252;
    *(uint8_t*)0x7fff001fee7a = t253;
    *(uint8_t*)0x7fff001fee79 = t254;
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
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001feebf = t262;
    *(uint8_t*)0x7fff001feebe = t263;
    *(uint8_t*)0x7fff001feebd = t264;
    *(uint8_t*)0x7fff001feebc = t265;
    *(uint8_t*)0x7fff001feebb = t266;
    *(uint8_t*)0x7fff001feeba = t267;
    *(uint8_t*)0x7fff001feeb9 = t268;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t269;
    *(uint8_t*)0x7fff001feec6 = t270;
    *(uint8_t*)0x7fff001feec5 = t271;
    *(uint8_t*)0x7fff001feec4 = t272;
    *(uint8_t*)0x7fff001feec3 = t273;
    *(uint8_t*)0x7fff001feec2 = t274;
    *(uint8_t*)0x7fff001feec1 = t275;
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
    *(uint8_t*)0x7fff001feee7 = t276;
    *(uint8_t*)0x7fff001feee6 = t277;
    *(uint8_t*)0x7fff001feee5 = t278;
    *(uint8_t*)0x7fff001feee4 = t279;
    *(uint8_t*)0x7fff001feee3 = t280;
    *(uint8_t*)0x7fff001feee2 = t281;
    *(uint8_t*)0x7fff001feee1 = t282;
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
    *(uint8_t*)0x7fff001feeff = t283;
    *(uint8_t*)0x7fff001feefe = t284;
    *(uint8_t*)0x7fff001feefd = t285;
    *(uint8_t*)0x7fff001feefc = t286;
    *(uint8_t*)0x7fff001feefb = t287;
    *(uint8_t*)0x7fff001feefa = t288;
    *(uint8_t*)0x7fff001feef9 = t289;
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
    *(uint8_t*)0x7fff001fef0f = t290;
    *(uint8_t*)0x7fff001fef0e = t291;
    *(uint8_t*)0x7fff001fef0d = t292;
    *(uint8_t*)0x7fff001fef0c = t293;
    *(uint8_t*)0x7fff001fef0b = t294;
    *(uint8_t*)0x7fff001fef0a = t295;
    *(uint8_t*)0x7fff001fef09 = t296;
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
    *(uint8_t*)0x7fff001fef37 = t297;
    *(uint8_t*)0x7fff001fef36 = t298;
    *(uint8_t*)0x7fff001fef35 = t299;
    *(uint8_t*)0x7fff001fef34 = t300;
    *(uint8_t*)0x7fff001fef33 = t301;
    *(uint8_t*)0x7fff001fef32 = t302;
    *(uint8_t*)0x7fff001fef31 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef7f = t311;
    *(uint8_t*)0x7fff001fef7e = t312;
    *(uint8_t*)0x7fff001fef7d = t313;
    *(uint8_t*)0x7fff001fef7c = t314;
    *(uint8_t*)0x7fff001fef7b = t315;
    *(uint8_t*)0x7fff001fef7a = t316;
    *(uint8_t*)0x7fff001fef79 = t317;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t318;
    *(uint8_t*)0x7fff001fefbe = t319;
    *(uint8_t*)0x7fff001fefbd = t320;
    *(uint8_t*)0x7fff001fefbc = t321;
    *(uint8_t*)0x7fff001fefbb = t322;
    *(uint8_t*)0x7fff001fefba = t323;
    *(uint8_t*)0x7fff001fefb9 = t324;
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

    // 0x1803b0c4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ac838c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ac839d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811759d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t318;
    *(uint8_t*)0x7fff001fee36 = t319;
    *(uint8_t*)0x7fff001fee35 = t320;
    *(uint8_t*)0x7fff001fee34 = t321;
    *(uint8_t*)0x7fff001fee33 = t322;
    *(uint8_t*)0x7fff001fee32 = t323;
    *(uint8_t*)0x7fff001fee31 = t324;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811759f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x181175a09: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x181175a1a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2826;

    // 0x181175a60: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x181175ae8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3077;

    // 0x181175b2b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3157;

    // 0x181175b3a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3189;

    // 0x181175b62: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3223;

    // 0x181175be0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3375;

    // 0x181175c29: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3462;

    // 0x181175c74: cmp r15, rax
    *(bytes<0>*)<sym> = t332;

    // 0x181175c7a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3566;

    // 0x181175c8a: and edi, esi
    *(bytes<0>*)<sym> = t333;

    // 0x181175c8c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t334;
    *(uint8_t*)0x7fff001fee16 = t335;
    *(uint8_t*)0x7fff001fee15 = t336;
    *(uint8_t*)0x7fff001fee14 = t337;
    *(uint8_t*)0x7fff001fee13 = t338;
    *(uint8_t*)0x7fff001fee12 = t339;
    *(uint8_t*)0x7fff001fee11 = t340;
    *(uint64_t*)0x7fff001fee10 = v3584;

    // 0x181175ca4: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x181175ca8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfcd398c6ab713110;

    // 0x181175cae: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3641;

    // 0x181175cc2: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t341;
    *(uint8_t*)0x7fff001fede6 = t342;
    *(uint8_t*)0x7fff001fede5 = t343;
    *(uint8_t*)0x7fff001fede4 = t344;
    *(uint8_t*)0x7fff001fede3 = t345;
    *(uint8_t*)0x7fff001fede2 = t346;
    *(uint8_t*)0x7fff001fede1 = t347;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x181175d4b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181175d81: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3804;

    // 0x181175d91: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181175da6: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3706;

    // 0x181175dc8: mov dword ptr [rbp - 0x5c], ebx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x181175ddf: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181175dea: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4019;

    // 0x181175e1c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xb6;
    *(uint8_t*)0x7fff001fee06 = 0x1c;
    *(uint8_t*)0x7fff001fee05 = 0x11;
    *(uint8_t*)0x7fff001fee04 = 0x11;
    *(uint8_t*)0x7fff001fee03 = 0xc1;
    *(uint8_t*)0x7fff001fee02 = 0x82;
    *(uint8_t*)0x7fff001fee01 = 0x10;
    *(uint64_t*)0x7fff001fee00 = v4097;

    // 0x181175e24: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t348;
    *(uint8_t*)0x7fff001fedbe = t349;
    *(uint8_t*)0x7fff001fedbd = t350;
    *(uint8_t*)0x7fff001fedbc = t351;
    *(uint8_t*)0x7fff001fedbb = t352;
    *(uint8_t*)0x7fff001fedba = t353;
    *(uint8_t*)0x7fff001fedb9 = t354;
    *(uint64_t*)0x7fff001fedb8 = v4110;

    // 0x181175e2c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
    *(uint64_t*)0x7fff001fee20 = v4123;

    // 0x181175e34: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v4136;

    // 0x181175e3f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t362;
    *(uint8_t*)0x7fff001fed2e = t363;
    *(uint8_t*)0x7fff001fed2d = t364;
    *(uint8_t*)0x7fff001fed2c = t365;
    *(uint8_t*)0x7fff001fed2b = t366;
    *(uint8_t*)0x7fff001fed2a = t367;
    *(uint8_t*)0x7fff001fed29 = t368;
    *(uint64_t*)0x7fff001fed28 = v4149;

    // 0x181175e4d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t369;
    *(uint8_t*)0x7fff001fed1e = t370;
    *(uint8_t*)0x7fff001fed1d = t371;
    *(uint8_t*)0x7fff001fed1c = t372;
    *(uint8_t*)0x7fff001fed1b = t373;
    *(uint8_t*)0x7fff001fed1a = t374;
    *(uint8_t*)0x7fff001fed19 = t375;
    *(uint64_t*)0x7fff001fed18 = v4162;

    // 0x181175e5b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t376;
    *(uint8_t*)0x7fff001fed26 = t377;
    *(uint8_t*)0x7fff001fed25 = t378;
    *(uint8_t*)0x7fff001fed24 = t379;
    *(uint8_t*)0x7fff001fed23 = t380;
    *(uint8_t*)0x7fff001fed22 = t381;
    *(uint8_t*)0x7fff001fed21 = t382;
    *(uint64_t*)0x7fff001fed20 = v4175;

    // 0x181175e69: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t383;
    *(uint8_t*)0x7fff001fed16 = t384;
    *(uint8_t*)0x7fff001fed15 = t385;
    *(uint8_t*)0x7fff001fed14 = t386;
    *(uint8_t*)0x7fff001fed13 = t387;
    *(uint8_t*)0x7fff001fed12 = t388;
    *(uint8_t*)0x7fff001fed11 = t389;
    *(uint64_t*)0x7fff001fed10 = v4188;

    // 0x181175ead: cmp r14, rax
    *(bytes<0>*)<sym> = v4232;

    // 0x181175f03: cmp qword ptr [rbp - 0x28], 0
    *(bytes<0>*)<sym> = v3157;

    // 0x181175f9f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x4d;
    *(uint8_t*)0x7fff001fed46 = 0x9f;
    *(uint8_t*)0x7fff001fed45 = 0xd;
    *(uint8_t*)0x7fff001fed44 = 0x23;
    *(uint8_t*)0x7fff001fed43 = 0x93;
    *(uint8_t*)0x7fff001fed42 = 0x8a;
    *(uint8_t*)0x7fff001fed41 = 0x2f;
    *(uint64_t*)0x7fff001fed40 = v4546;

    // 0x181175fbd: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x49;
    *(uint8_t*)0x7fff001fed3e = 0x78;
    *(uint8_t*)0x7fff001fed3d = 0x62;
    *(uint8_t*)0x7fff001fed3c = 0xa3;
    *(uint8_t*)0x7fff001fed3b = 0xb6;
    *(uint8_t*)0x7fff001fed3a = 0x2b;
    *(uint8_t*)0x7fff001fed39 = 0x1b;
    *(uint64_t*)0x7fff001fed38 = v4584;

    // 0x181175fc8: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4388;

    // 0x181175fe3: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4203;

    // 0x18117601b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x1;
    *(uint8_t*)0x7fff001fed4e = 0xba;
    *(uint8_t*)0x7fff001fed4d = 0xe4;
    *(uint8_t*)0x7fff001fed4c = 0xec;
    *(uint8_t*)0x7fff001fed4b = 0x8a;
    *(uint8_t*)0x7fff001fed4a = 0x5;
    *(uint8_t*)0x7fff001fed49 = 0x6e;
    *(uint64_t*)0x7fff001fed48 = v4711;

    // 0x18117604d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4771;

    // 0x18117605b: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x20;
    *(uint8_t*)0x7fff001fed36 = 0xc0;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0x74;
    *(uint8_t*)0x7fff001fed33 = 0xb0;
    *(uint8_t*)0x7fff001fed32 = 0x15;
    *(uint8_t*)0x7fff001fed31 = 0x9d;
    *(uint64_t*)0x7fff001fed30 = v4800;

    // 0x181176097: and ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t390;

    // 0x18117609d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t391;
    *(uint8_t*)0x7fff001fee16 = t392;
    *(uint8_t*)0x7fff001fee15 = t393;
    *(uint8_t*)0x7fff001fee14 = t394;
    *(uint8_t*)0x7fff001fee13 = t395;
    *(uint8_t*)0x7fff001fee12 = t396;
    *(uint8_t*)0x7fff001fee11 = t397;
    *(uint64_t*)0x7fff001fee10 = v4877;

    // 0x1811760c1: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t398;
    *(uint8_t*)0x7fff001fed56 = t399;
    *(uint8_t*)0x7fff001fed55 = t400;
    *(uint8_t*)0x7fff001fed54 = t401;
    *(uint8_t*)0x7fff001fed53 = t402;
    *(uint8_t*)0x7fff001fed52 = t403;
    *(uint8_t*)0x7fff001fed51 = t404;
    *(uint64_t*)0x7fff001fed50 = v4938;

    // 0x1811760d5: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xda;
    *(uint8_t*)0x7fff001fedc6 = 0xed;
    *(uint8_t*)0x7fff001fedc5 = 0xdc;
    *(uint8_t*)0x7fff001fedc4 = 0xeb;
    *(uint8_t*)0x7fff001fedc3 = 0x73;
    *(uint8_t*)0x7fff001fedc2 = 0x8d;
    *(uint8_t*)0x7fff001fedc1 = 0x7e;
    *(uint64_t*)0x7fff001fedc0 = v4961;

    // 0x1811760f3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5008;

    // 0x1811760fb: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t405;
    *(uint8_t*)0x7fff001fed76 = t406;
    *(uint8_t*)0x7fff001fed75 = t407;
    *(uint8_t*)0x7fff001fed74 = t408;
    *(uint8_t*)0x7fff001fed73 = t409;
    *(uint8_t*)0x7fff001fed72 = t410;
    *(uint8_t*)0x7fff001fed71 = t411;
    *(uint64_t*)0x7fff001fed70 = v5026;

    // 0x181176116: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5051;

    // 0x18117614c: cmp rcx, 1
    *(bytes<0>*)<sym> = t412;

    // 0x181176150: adc edi, -1
    *(bytes<0>*)<sym> = t413;

    // 0x181176153: sub edi, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x181176159: cmp rdx, rax
    *(bytes<0>*)<sym> = t415;

    // 0x18117615c: adc edi, 0
    *(bytes<0>*)<sym> = t416;

    // 0x1811761cd: cmp r9, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x181176212: cmp r9, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x181176255: cmp r10, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x18117627e: and r9d, r8d
    *(bytes<0>*)<sym> = t420;

    // 0x181176284: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5523;

    // 0x181176295: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t421;
    *(uint8_t*)0x7fff001fed66 = t422;
    *(uint8_t*)0x7fff001fed65 = t423;
    *(uint8_t*)0x7fff001fed64 = t424;
    *(uint8_t*)0x7fff001fed63 = t425;
    *(uint8_t*)0x7fff001fed62 = t426;
    *(uint8_t*)0x7fff001fed61 = t427;
    *(uint64_t*)0x7fff001fed60 = v5552;

    // 0x1811763b5: and ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t428;

    // 0x181176482: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5917;

    // 0x181176495: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811764d9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181176518: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811765a6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t429;
    *(uint8_t*)0x7fff001fee1e = t430;
    *(uint8_t*)0x7fff001fee1d = t431;
    *(uint8_t*)0x7fff001fee1c = t432;
    *(uint8_t*)0x7fff001fee1b = t433;
    *(uint8_t*)0x7fff001fee1a = t434;
    *(uint8_t*)0x7fff001fee19 = t435;
    *(uint64_t*)0x7fff001fee18 = v6516;

    // 0x1811765eb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
    *(uint64_t*)0x7fff001fee20 = v6605;

    // 0x181176614: cmp rbx, r8
    *(bytes<0>*)<sym> = v6639;

    // 0x18117664c: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6592;

    // 0x18117671c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t443;
    *(uint8_t*)0x7fff001fee46 = t444;
    *(uint8_t*)0x7fff001fee45 = t445;
    *(uint8_t*)0x7fff001fee44 = t446;
    *(uint8_t*)0x7fff001fee43 = t447;
    *(uint8_t*)0x7fff001fee42 = t448;
    *(uint8_t*)0x7fff001fee41 = t449;
    *(uint64_t*)0x7fff001fee40 = v6961;

    // 0x181176724: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
    *(uint64_t*)0x7fff001fee78 = v6974;

    // 0x181176729: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t457;
    *(uint8_t*)0x7fff001feebe = t458;
    *(uint8_t*)0x7fff001feebd = t459;
    *(uint8_t*)0x7fff001feebc = t460;
    *(uint8_t*)0x7fff001feebb = t461;
    *(uint8_t*)0x7fff001feeba = t462;
    *(uint8_t*)0x7fff001feeb9 = t463;
    *(uint64_t*)0x7fff001feeb8 = v6764;

    // 0x18117672e: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t464;
    *(uint8_t*)0x7fff001feec6 = t465;
    *(uint8_t*)0x7fff001feec5 = t466;
    *(uint8_t*)0x7fff001feec4 = t467;
    *(uint8_t*)0x7fff001feec3 = t468;
    *(uint8_t*)0x7fff001feec2 = t469;
    *(uint8_t*)0x7fff001feec1 = t470;
    *(uint64_t*)0x7fff001feec0 = v6847;

    // 0x181176736: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t471;
    *(uint8_t*)0x7fff001feefe = t472;
    *(uint8_t*)0x7fff001feefd = t473;
    *(uint8_t*)0x7fff001feefc = t474;
    *(uint8_t*)0x7fff001feefb = t475;
    *(uint8_t*)0x7fff001feefa = t476;
    *(uint8_t*)0x7fff001feef9 = t477;
    *(uint64_t*)0x7fff001feef8 = v6713;

    // 0x18117673e: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t478;
    *(uint8_t*)0x7fff001fef36 = t479;
    *(uint8_t*)0x7fff001fef35 = t480;
    *(uint8_t*)0x7fff001fef34 = t481;
    *(uint8_t*)0x7fff001fef33 = t482;
    *(uint8_t*)0x7fff001fef32 = t483;
    *(uint8_t*)0x7fff001fef31 = t484;
    *(uint64_t*)0x7fff001fef30 = v6922;

    // 0x181176768: movzx esi, sil
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x18117676c: and r11d, esi
    *(bytes<0>*)<sym> = t487;

    // 0x181176783: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t488;
    *(uint8_t*)0x7fff001fef3e = t489;
    *(uint8_t*)0x7fff001fef3d = t490;
    *(uint8_t*)0x7fff001fef3c = t491;
    *(uint8_t*)0x7fff001fef3b = t492;
    *(uint8_t*)0x7fff001fef3a = t493;
    *(uint8_t*)0x7fff001fef39 = t494;
    *(uint64_t*)0x7fff001fef38 = v7097;

    // 0x1811767b1: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t495;
    *(uint8_t*)0x7fff001fef7e = t496;
    *(uint8_t*)0x7fff001fef7d = t497;
    *(uint8_t*)0x7fff001fef7c = t498;
    *(uint8_t*)0x7fff001fef7b = t499;
    *(uint8_t*)0x7fff001fef7a = t500;
    *(uint8_t*)0x7fff001fef79 = t501;
    *(uint64_t*)0x7fff001fef78 = v7139;

    // 0x1811767dc: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7170;

    // 0x1811768b3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v7417;

    // 0x1803b0c23: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x1803b0c28;

    // 0x1803b0c30: call 0x18006a4b8
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x1803b0c35;

    // 0x18006a4b8: push r15
    *(uint8_t*)0x7fff001feff7 = t509;
    *(uint8_t*)0x7fff001feff6 = t510;
    *(uint8_t*)0x7fff001feff5 = t511;
    *(uint8_t*)0x7fff001feff4 = t512;
    *(uint8_t*)0x7fff001feff3 = t513;
    *(uint8_t*)0x7fff001feff2 = t514;
    *(uint8_t*)0x7fff001feff1 = t515;
    *(uint64_t*)0x7fff001feff0 = v7688;

    // 0x18006a4ba: push r14
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v7692;

    // 0x18006a4bc: push rsi
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v7708;

    // 0x18006a4bd: push rdi
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v7666;

    // 0x18006a4be: push rbx
    *(uint8_t*)0x7fff001fefd7 = t537;
    *(uint8_t*)0x7fff001fefd6 = t538;
    *(uint8_t*)0x7fff001fefd5 = t539;
    *(uint8_t*)0x7fff001fefd4 = t540;
    *(uint8_t*)0x7fff001fefd3 = t541;
    *(uint8_t*)0x7fff001fefd2 = t542;
    *(uint8_t*)0x7fff001fefd1 = t543;
    *(uint64_t*)0x7fff001fefd0 = v7700;

    // 0x18006a4ea: cmp ecx, dword ptr [rsi]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18006a52f: mov edx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x18006a531: and edx, 0x7f
    *(bytes<0>*)<sym> = t545;

    // 0x18006a54c: call r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x6;
    *(uint8_t*)0x7fff001fefa9 = 0xa5;
    *(uint64_t*)0x7fff001fefa8 = 0x18006a54f;

    // 0xb8d1026bc988618b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xb8d1026bc988618d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xb8d1026bc988618f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xb8d1026bc9886191: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xb8d1026bc9886193: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xb8d1026bc9886195: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xb8d1026bc9886197: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xb8d1026bc9886199: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xb8d1026bc988619b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xb8d1026bc988619d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xb8d1026bc988619f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xb8d1026bc98861a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xb8d1026bc98861a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xb8d1026bc98861a5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xb8d1026bc98861a7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xb8d1026bc98861a9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xb8d1026bc98861ab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xb8d1026bc98861ad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xb8d1026bc98861af: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xb8d1026bc98861b1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xb8d1026bc98861b3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xb8d1026bc98861b5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xb8d1026bc98861b7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xb8d1026bc98861b9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xb8d1026bc98861bb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xb8d1026bc98861bd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xb8d1026bc98861bf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xb8d1026bc98861c1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xb8d1026bc98861c3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xb8d1026bc98861c5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xb8d1026bc98861c7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xb8d1026bc98861c9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xb8d1026bc98861cb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xb8d1026bc98861cd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xb8d1026bc98861cf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xb8d1026bc98861d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xb8d1026bc98861d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xb8d1026bc98861d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xb8d1026bc98861d7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xb8d1026bc98861d9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xb8d1026bc98861db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xb8d1026bc98861dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xb8d1026bc98861df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;
```
