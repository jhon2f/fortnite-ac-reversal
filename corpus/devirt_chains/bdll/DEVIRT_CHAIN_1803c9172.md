# Devirtualized pseudocode — chain bdll_1803c9172

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c9172` |
| seed | `0xd0875141aa04b895` |
| insns_emulated | `4000` |
| expected_insns | `1320` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x98113944919ca18e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1284 |
| raw mem_writes | 6599 |
| stmts after lifting | 2823 |
| constant-only writes before fold | 1483 |
| constant-only writes after fold  | 1483 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 865 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x76d137257b30a9f0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x98113944919ca190
```

## CSE common sub-expressions

```
    t1 = (v2888 - v2818)
    t2 = (v2909 - v2870)
    t3 = (v2987 + v2922)
    t4 = (v3168 - v3166)
    t5 = (v2870 + v3178)
    t6 = (v3305 + v3297)
    t7 = (v3307 + v3315)
    t8 = (v2890 - v3329)
    t9 = (v3355 + v3347)
   t10 = (v3869 >> 0x2a)
   t11 = zext<?>(v3887)
   t12 = (v3896 >> 0x29)
   t13 = (v3857 + v3867)
   t14 = zext<?>(v3916)
   t15 = zext<?>(v3924)
   t16 = (v3867 & v3976)
   t17 = (v3998 & v3976)
   t18 = (v3907 & v3978)
   t19 = (v4011 * 0x2)
   t20 = (v4040 - v4038)
   t21 = zext<?>(v4058)
   t22 = (v4067 & v3976)
   t23 = concat(0x0, (((~(v4085) & ~(v4089)) == 1) ? 0x1 : 0x0))
   t24 = (v3905 + v4117)
   t25 = (v4125 - v4038)
   t26 = (v4042 | v4117)
   t27 = (v4133 - v4141)
   t28 = zext<?>(v4160)
   t29 = (v4148 & v3976)
   t30 = zext<?>(v4219)
   t31 = zext<?>(v4235)
   t32 = zext<?>(v4244)
   t33 = (v4150 & v3976)
   t34 = zext<?>(v4268)
   t35 = (v4269 << 0x2a)
   t36 = (v4284 + v4277)
   t37 = (v3957 - v4302)
   t38 = (v4317 + v2049)
   t39 = (v4344 + v3170)
   t40 = (v4354 + v4346)
   t41 = (v4356 + v4545)
   t42 = (v4587 + v4595)
   t43 = (v4633 - v4626)
   t44 = (v4643 + v4635)
   t45 = (v4655 - v4657)
   t46 = (v4587 + v4659)
   t47 = (v4678 - v4599)
   t48 = (v4599 + v4578)
   t49 = (v4626 - v4694)
   t50 = (v4706 + v4702)
   t51 = (v4734 + v4726)
   t52 = (v4694 + v4657)
   t53 = (v4995 + v4752)
   t54 = (v4997 + v4988)
   t55 = (v5127 - v5116)
   t56 = (v5137 + v5129)
   t57 = (v5116 + v3170)
   t58 = (v5155 + v5147)
   t59 = (v5157 + v5167)
   t60 = (v5313 - v5306)
   t61 = (v5323 + v5315)
   t62 = (v5355 - v5347)
   t63 = (v5357 + v5306)
   t64 = (v5365 + v5373)
   t65 = (v5399 + v5391)
   t66 = zext<?>(v5473)
   t67 = (v5474 ^ v5463)
   t68 = (v5476 & v5442)
   t69 = (v5106 ^ v5471)
   t70 = (v5507 >> 0x2)
   t71 = (v5618 - v5483)
   t72 = (v5680 + v5688)
   t73 = (v5680 + v5696)
   t74 = (v5698 - v5692)
   t75 = (v5671 + v5714)
   t76 = (v5716 + v5692)
   t77 = (v5688 + v5755)
   t78 = (v5755 + v5696)
   t79 = (v5763 - v5783)
   t80 = (v5800 + v5798)
   t81 = (v5773 - v5814)
   t82 = (v5814 + v5746)
   t83 = (v5783 - v5826)
   t84 = (v5834 + v5810)
   t85 = (v5862 + v5854)
   t86 = (v5826 + v5714)
   t87 = (v6707 ^ v6703)
   t88 = (v6709 * v6703)
   t89 = (v6720 >> 0x3c)
   t90 = (v6729 >> 0x20)
   t91 = (v6731 >> (zext<64>(extract<7:0>(v6722)) & 0x3f))
   t92 = (v6738 ^ v6716)
   t93 = (v6760 * v6703)
   t94 = (v6773 ^ v6771)
   t95 = (v6775 * v6771)
   t96 = (v6786 >> 0x3c)
   t97 = (v6795 >> 0x20)
   t98 = (v6797 >> (zext<64>(extract<7:0>(v6788)) & 0x3f))
   t99 = (v6804 ^ v6782)
  t100 = (v6811 * v6771)
  t101 = (v6767 ^ v6818)
  t102 = (v6831 ^ v6829)
  t103 = (v6833 * v6829)
  t104 = (v6844 >> 0x3c)
  t105 = (v6853 >> 0x20)
  t106 = (v6855 >> (zext<64>(extract<7:0>(v6846)) & 0x3f))
  t107 = (v6869 ^ v6822)
  t108 = (v6862 ^ v6840)
  t109 = (v6878 * v6829)
  t110 = (v6885 ^ v6818)
  t111 = (v6896 ^ v6889)
  t112 = (v6898 | v6871)
  t113 = (v6914 ^ v6912)
  t114 = (v6916 * v6912)
  t115 = (v6927 >> 0x3c)
  t116 = (v6936 >> 0x20)
  t117 = (v6938 >> (zext<64>(extract<7:0>(v6929)) & 0x3f))
  t118 = (v6945 ^ v6923)
  t119 = (v6952 * v6912)
  t120 = (v6959 ^ v6818)
  t121 = (v6970 ^ v6963)
  t122 = (v6972 | v6905)
  t123 = concat(0xe0ec8956375dfc, ((v6984 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v7015)
  t125 = (v7137 ^ v7135)
  t126 = (v7139 * v7135)
  t127 = (v7150 >> 0x3c)
  t128 = (v7159 >> 0x20)
  t129 = (v7161 >> (zext<64>(extract<7:0>(v7152)) & 0x3f))
  t130 = (v7177 ^ v7175)
  t131 = (v7179 * v7175)
  t132 = (v7190 >> 0x3c)
  t133 = (v7199 >> 0x20)
  t134 = (v7201 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
  t135 = (v7168 ^ v7146)
  t136 = (v7215 * v7135)
  t137 = (v7208 ^ v7186)
  t138 = (v7226 * v7175)
  t139 = (v7222 ^ v7233)
  t140 = (v7244 ^ v7237)
  t141 = (v7255 ^ v7253)
  t142 = (v7257 * v7253)
  t143 = (v7268 >> 0x3c)
  t144 = (v7277 >> 0x20)
  t145 = (v7279 >> (zext<64>(extract<7:0>(v7270)) & 0x3f))
  t146 = (v7286 ^ v7264)
  t147 = (v7293 * v7253)
  t148 = (v7300 ^ v7233)
  t149 = (v7311 ^ v7304)
  t150 = (v7324 ^ v7322)
  t151 = (v7337 * v7322)
  t152 = (v7348 >> 0x3c)
  t153 = (v7357 >> 0x20)
  t154 = (v7359 >> (zext<64>(extract<7:0>(v7350)) & 0x3f))
  t155 = (v7320 | v7246)
  t156 = (v7366 ^ v7344)
  t157 = (v7393 * v7322)
  t158 = (v7400 ^ v7233)
  t159 = (v7466 ^ v7404)
  t160 = concat(0x0, ((v7480 == 1) ? 0x1 : 0x0))
  t161 = (v7475 | v7380)
  t162 = concat(0x0, ((v7500 == 0) ? 0x1 : 0x0))
  t163 = (v7723 - v7003)
  t164 = (v7830 - v7837)
  t165 = (v7847 + v7839)
  t166 = (v7857 + v7837)
  t167 = (v7871 - v7863)
  t168 = (v7887 - v7863)
  t169 = (v7973 << 0x2a)
  t170 = (v7975 + v4069)
  t171 = (v7982 >> 0x38)
  t172 = (v8026 * v8028)
  t173 = (v8034 - v8022)
  t174 = (v8063 - v8022)
  t175 = (v8085 * v8028)
  t176 = (v8093 + v2818)
  t177 = (v8108 - v8022)
  t178 = (v8087 + v8110)
  t179 = (v8100 + v8110)
  t180 = (v8142 + v8150)
  t181 = (v8190 + v8182)
  t182 = (v8297 + v8150)
  t183 = (v8480 - v8488)
  t184 = (v8565 - v8352)
  t185 = concat(0x0, ((v8597 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v8603)
  t187 = (v8604 | v8577)
  t188 = (v8618 - v8352)
  t189 = zext<?>(v8632)
  t190 = (v8640 * v8620)
  t191 = (v8669 * v8651)
  t192 = (v8671 + v8352)
  t193 = (v8647 + v8352)
  t194 = (v8702 - v8463)
  t195 = (v8704 * v8651)
  t196 = (v8712 + v8463)
  t197 = (v8737 * v8651)
  t198 = -(v8772)
  t199 = (v8772 + v8784)
  t200 = (v8790 - v8784)
  t201 = (v8774 - v8784)
  t202 = (v7813 + v8352)
  t203 = (v9656 << 0x38)
  t204 = (v9788 | v9790)
  t205 = (v9806 * v9804)
  t206 = (v9812 >> 0x20)
  t207 = (v9821 >> 0x3c)
  t208 = (v9814 >> (zext<64>(extract<7:0>(v9823)) & 0x3f))
  t209 = zext<?>(v9837)
  t210 = (v9830 ^ v9808)
  t211 = (v9840 * v9804)
  t212 = (v9847 ^ v9797)
  t213 = (v9858 * v9851)
  t214 = -(v9860)
  t215 = (v9876 * v9851)
  t216 = -(v9878)
  t217 = (v9894 * v9851)
  t218 = -(v9896)
  t219 = (v9912 * v9851)
  t220 = (v9918 ^ v9797)
  t221 = (v9920 ^ v9914)
  t222 = (v9934 * v9851)
  t223 = (v9940 - v9936)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2247)
  t281 = extract<55:48>(v2247)
  t282 = extract<47:40>(v2247)
  t283 = extract<39:32>(v2247)
  t284 = extract<31:24>(v2247)
  t285 = extract<23:16>(v2247)
  t286 = extract<15:8>(v2247)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2818)
  t309 = extract<55:48>(v2818)
  t310 = extract<47:40>(v2818)
  t311 = extract<39:32>(v2818)
  t312 = extract<31:24>(v2818)
  t313 = extract<23:16>(v2818)
  t314 = extract<15:8>(v2818)
  t315 = extract<63:56>(v2890)
  t316 = extract<55:48>(v2890)
  t317 = extract<47:40>(v2890)
  t318 = extract<39:32>(v2890)
  t319 = extract<31:24>(v2890)
  t320 = extract<23:16>(v2890)
  t321 = extract<15:8>(v2890)
  t322 = extract<63:56>(v3170)
  t323 = extract<55:48>(v3170)
  t324 = extract<47:40>(v3170)
  t325 = extract<39:32>(v3170)
  t326 = extract<31:24>(v3170)
  t327 = extract<23:16>(v3170)
  t328 = extract<15:8>(v3170)
  t329 = extract<63:56>(v3357)
  t330 = extract<55:48>(v3357)
  t331 = extract<47:40>(v3357)
  t332 = extract<39:32>(v3357)
  t333 = extract<31:24>(v3357)
  t334 = extract<23:16>(v3357)
  t335 = extract<15:8>(v3357)
  t336 = (0x1536f + extract<31:0>(v3871))
  t337 = (extract<31:0>(v3898) & 0x2a6de)
  t338 = (v3887 - v3916)
  t339 = extract<63:56>(v3867)
  t340 = extract<55:48>(v3867)
  t341 = extract<47:40>(v3867)
  t342 = extract<39:32>(v3867)
  t343 = extract<31:24>(v3867)
  t344 = extract<23:16>(v3867)
  t345 = extract<15:8>(v3867)
  t346 = (v4000 - v3991)
  t347 = (v3924 + zext<?>(v4052))
  t348 = (v4069 - v4000)
  t349 = extract<63:56>(v4069)
  t350 = extract<55:48>(v4069)
  t351 = extract<47:40>(v4069)
  t352 = extract<39:32>(v4069)
  t353 = extract<31:24>(v4069)
  t354 = extract<23:16>(v4069)
  t355 = extract<15:8>(v4069)
  t356 = (v4058 - extract<31:0>(v4102))
  t357 = extract<63:56>(v4161)
  t358 = extract<55:48>(v4161)
  t359 = extract<47:40>(v4161)
  t360 = extract<39:32>(v4161)
  t361 = extract<31:24>(v4160)
  t362 = extract<23:16>(v4160)
  t363 = extract<15:8>(v4160)
  t364 = (v4160 | 0x3fff)
  t365 = (v4203 - v4069)
  t366 = ((v4058 + 0x3fff) + zext<?>(v4229))
  t367 = (v4235 - extract<31:0>(v4102))
  t368 = (v4203 - v4253)
  t369 = (v4244 - (v4219 + zext<?>(v4262)))
  t370 = extract<63:56>(v4302)
  t371 = extract<55:48>(v4302)
  t372 = extract<47:40>(v4302)
  t373 = extract<39:32>(v4302)
  t374 = extract<31:24>(v4302)
  t375 = extract<23:16>(v4302)
  t376 = extract<15:8>(v4302)
  t377 = extract<63:56>(v4325)
  t378 = extract<55:48>(v4325)
  t379 = extract<47:40>(v4325)
  t380 = extract<39:32>(v4325)
  t381 = extract<31:24>(v4325)
  t382 = extract<23:16>(v4325)
  t383 = extract<15:8>(v4325)
  t384 = extract<63:56>(v4377)
  t385 = extract<55:48>(v4377)
  t386 = extract<47:40>(v4377)
  t387 = extract<39:32>(v4377)
  t388 = extract<31:24>(v4377)
  t389 = extract<23:16>(v4377)
  t390 = extract<15:8>(v4377)
  t391 = extract<63:56>(v4390)
  t392 = extract<55:48>(v4390)
  t393 = extract<47:40>(v4390)
  t394 = extract<39:32>(v4390)
  t395 = extract<31:24>(v4390)
  t396 = extract<23:16>(v4390)
  t397 = extract<15:8>(v4390)
  t398 = extract<63:56>(v4416)
  t399 = extract<55:48>(v4416)
  t400 = extract<47:40>(v4416)
  t401 = extract<39:32>(v4416)
  t402 = extract<31:24>(v4416)
  t403 = extract<23:16>(v4416)
  t404 = extract<15:8>(v4416)
  t405 = extract<63:56>(v4429)
  t406 = extract<55:48>(v4429)
  t407 = extract<47:40>(v4429)
  t408 = extract<39:32>(v4429)
  t409 = extract<31:24>(v4429)
  t410 = extract<23:16>(v4429)
  t411 = extract<15:8>(v4429)
  t412 = extract<63:56>(v4455)
  t413 = extract<55:48>(v4455)
  t414 = extract<47:40>(v4455)
  t415 = extract<39:32>(v4455)
  t416 = extract<31:24>(v4455)
  t417 = extract<23:16>(v4455)
  t418 = extract<15:8>(v4455)
  t419 = extract<63:56>(v4468)
  t420 = extract<55:48>(v4468)
  t421 = extract<47:40>(v4468)
  t422 = extract<39:32>(v4468)
  t423 = extract<31:24>(v4468)
  t424 = extract<23:16>(v4468)
  t425 = extract<15:8>(v4468)
  t426 = extract<63:56>(v4659)
  t427 = extract<55:48>(v4659)
  t428 = extract<47:40>(v4659)
  t429 = extract<39:32>(v4659)
  t430 = extract<31:24>(v4659)
  t431 = extract<23:16>(v4659)
  t432 = extract<15:8>(v4659)
  t433 = extract<63:56>(v5005)
  t434 = extract<55:48>(v5005)
  t435 = extract<47:40>(v5005)
  t436 = extract<39:32>(v5005)
  t437 = extract<31:24>(v5005)
  t438 = extract<23:16>(v5005)
  t439 = extract<15:8>(v5005)
  t440 = extract<63:56>(v5171)
  t441 = extract<55:48>(v5171)
  t442 = extract<47:40>(v5171)
  t443 = extract<39:32>(v5171)
  t444 = extract<31:24>(v5171)
  t445 = extract<23:16>(v5171)
  t446 = extract<15:8>(v5171)
  t447 = extract<31:0>(v5471)
  t448 = extract<63:56>(v5514)
  t449 = extract<55:48>(v5514)
  t450 = extract<47:40>(v5514)
  t451 = extract<39:32>(v5514)
  t452 = extract<31:24>(v5514)
  t453 = extract<23:16>(v5514)
  t454 = extract<15:8>(v5514)
  t455 = extract<63:56>(v5650)
  t456 = extract<55:48>(v5650)
  t457 = extract<47:40>(v5650)
  t458 = extract<39:32>(v5650)
  t459 = extract<31:24>(v5650)
  t460 = extract<23:16>(v5650)
  t461 = extract<15:8>(v5650)
  t462 = extract<63:56>(v6747)
  t463 = extract<55:48>(v6747)
  t464 = extract<47:40>(v6747)
  t465 = extract<39:32>(v6747)
  t466 = extract<31:24>(v6747)
  t467 = extract<23:16>(v6747)
  t468 = extract<15:8>(v6747)
  t469 = extract<63:56>(v6988)
  t470 = extract<55:48>(v6988)
  t471 = extract<47:40>(v6988)
  t472 = extract<39:32>(v6988)
  t473 = extract<31:24>(v6988)
  t474 = extract<23:16>(v6988)
  t475 = extract<15:8>(v6988)
  t476 = ((v6984 == 1) ? 0x1 : 0x0)
  t477 = zext<?>(v7014)
  t478 = extract<63:56>(v7003)
  t479 = extract<55:48>(v7003)
  t480 = extract<47:40>(v7003)
  t481 = extract<39:32>(v7003)
  t482 = extract<31:24>(v7003)
  t483 = extract<23:16>(v7003)
  t484 = extract<15:8>(v7003)
  t485 = extract<63:56>(v7373)
  t486 = extract<55:48>(v7373)
  t487 = extract<47:40>(v7373)
  t488 = extract<39:32>(v7373)
  t489 = extract<31:24>(v7373)
  t490 = extract<23:16>(v7373)
  t491 = extract<15:8>(v7373)
  t492 = extract<63:56>(v7813)
  t493 = extract<55:48>(v7813)
  t494 = extract<47:40>(v7813)
  t495 = extract<39:32>(v7813)
  t496 = extract<31:24>(v7813)
  t497 = extract<23:16>(v7813)
  t498 = extract<15:8>(v7813)
  t499 = extract<63:56>(v7945)
  t500 = extract<55:48>(v7945)
  t501 = extract<47:40>(v7945)
  t502 = extract<39:32>(v7945)
  t503 = extract<31:24>(v7945)
  t504 = extract<23:16>(v7945)
  t505 = extract<15:8>(v7945)
  t506 = extract<63:56>(v8278)
  t507 = extract<55:48>(v8278)
  t508 = extract<47:40>(v8278)
  t509 = extract<39:32>(v8278)
  t510 = extract<31:24>(v8278)
  t511 = extract<23:16>(v8278)
  t512 = extract<15:8>(v8278)
  t513 = extract<63:56>((v7813 + v8352))
  t514 = extract<55:48>((v7813 + v8352))
  t515 = extract<47:40>((v7813 + v8352))
  t516 = extract<39:32>((v7813 + v8352))
  t517 = extract<31:24>((v7813 + v8352))
  t518 = extract<23:16>((v7813 + v8352))
  t519 = extract<15:8>((v7813 + v8352))
  t520 = (extract<31:0>(v8601) & extract<31:0>(v8599))
  t521 = (0x1 & extract<31:0>(v8611))
  t522 = extract<63:56>(v8675)
  t523 = extract<55:48>(v8675)
  t524 = extract<47:40>(v8675)
  t525 = extract<39:32>(v8675)
  t526 = extract<31:24>(v8675)
  t527 = extract<23:16>(v8675)
  t528 = extract<15:8>(v8675)
  t529 = extract<63:56>(v8716)
  t530 = extract<55:48>(v8716)
  t531 = extract<47:40>(v8716)
  t532 = extract<39:32>(v8716)
  t533 = extract<31:24>(v8716)
  t534 = extract<23:16>(v8716)
  t535 = extract<15:8>(v8716)
  t536 = extract<63:56>(v8749)
  t537 = extract<55:48>(v8749)
  t538 = extract<47:40>(v8749)
  t539 = extract<39:32>(v8749)
  t540 = extract<31:24>(v8749)
  t541 = extract<23:16>(v8749)
  t542 = extract<15:8>(v8749)
  t543 = extract<63:56>(v8985)
  t544 = extract<55:48>(v8985)
  t545 = extract<47:40>(v8985)
  t546 = extract<39:32>(v8985)
  t547 = extract<31:24>(v8985)
  t548 = extract<23:16>(v8985)
  t549 = extract<15:8>(v8985)
  t550 = extract<63:56>(v8998)
  t551 = extract<55:48>(v8998)
  t552 = extract<47:40>(v8998)
  t553 = extract<39:32>(v8998)
  t554 = extract<31:24>(v8998)
  t555 = extract<23:16>(v8998)
  t556 = extract<15:8>(v8998)
  t557 = extract<63:56>(v9011)
  t558 = extract<55:48>(v9011)
  t559 = extract<47:40>(v9011)
  t560 = extract<39:32>(v9011)
  t561 = extract<31:24>(v9011)
  t562 = extract<23:16>(v9011)
  t563 = extract<15:8>(v9011)
  t564 = extract<63:56>(v8548)
  t565 = extract<55:48>(v8548)
  t566 = extract<47:40>(v8548)
  t567 = extract<39:32>(v8548)
  t568 = extract<31:24>(v8548)
  t569 = extract<23:16>(v8548)
  t570 = extract<15:8>(v8548)
  t571 = extract<63:56>(v9035)
  t572 = extract<55:48>(v9035)
  t573 = extract<47:40>(v9035)
  t574 = extract<39:32>(v9035)
  t575 = extract<31:24>(v9035)
  t576 = extract<23:16>(v9035)
  t577 = extract<15:8>(v9035)
  t578 = extract<63:56>(v8694)
  t579 = extract<55:48>(v8694)
  t580 = extract<47:40>(v8694)
  t581 = extract<39:32>(v8694)
  t582 = extract<31:24>(v8694)
  t583 = extract<23:16>(v8694)
  t584 = extract<15:8>(v8694)
  t585 = extract<63:56>(v9059)
  t586 = extract<55:48>(v9059)
  t587 = extract<47:40>(v9059)
  t588 = extract<39:32>(v9059)
  t589 = extract<31:24>(v9059)
  t590 = extract<23:16>(v9059)
  t591 = extract<15:8>(v9059)
  t592 = extract<63:56>(v9072)
  t593 = extract<55:48>(v9072)
  t594 = extract<47:40>(v9072)
  t595 = extract<39:32>(v9072)
  t596 = extract<31:24>(v9072)
  t597 = extract<23:16>(v9072)
  t598 = extract<15:8>(v9072)
  t599 = extract<63:56>(v8846)
  t600 = extract<55:48>(v8846)
  t601 = extract<47:40>(v8846)
  t602 = extract<39:32>(v8846)
  t603 = extract<31:24>(v8846)
  t604 = extract<23:16>(v8846)
  t605 = extract<15:8>(v8846)
  t606 = extract<63:56>(v9664)
  t607 = extract<55:48>(v9664)
  t608 = extract<47:40>(v9664)
  t609 = extract<39:32>(v9664)
  t610 = extract<31:24>(v9664)
  t611 = extract<23:16>(v9664)
  t612 = extract<15:8>(v9664)
  t613 = extract<63:56>(v9668)
  t614 = extract<55:48>(v9668)
  t615 = extract<47:40>(v9668)
  t616 = extract<39:32>(v9668)
  t617 = extract<31:24>(v9668)
  t618 = extract<23:16>(v9668)
  t619 = extract<15:8>(v9668)
  t620 = extract<63:56>(v9684)
  t621 = extract<55:48>(v9684)
  t622 = extract<47:40>(v9684)
  t623 = extract<39:32>(v9684)
  t624 = extract<31:24>(v9684)
  t625 = extract<23:16>(v9684)
  t626 = extract<15:8>(v9684)
  t627 = extract<63:56>(v9642)
  t628 = extract<55:48>(v9642)
  t629 = extract<47:40>(v9642)
  t630 = extract<39:32>(v9642)
  t631 = extract<31:24>(v9642)
  t632 = extract<23:16>(v9642)
  t633 = extract<15:8>(v9642)
  t634 = extract<63:56>(v9676)
  t635 = extract<55:48>(v9676)
  t636 = extract<47:40>(v9676)
  t637 = extract<39:32>(v9676)
  t638 = extract<31:24>(v9676)
  t639 = extract<23:16>(v9676)
  t640 = extract<15:8>(v9676)
  t641 = extract<31:0>(v9648)
  t642 = extract<7:0>(v9936)
  t643 = (0x2 * extract<7:0>(v9936))
  t644 = (0x3 * extract<7:0>(v9936))
  t645 = (0x4 * extract<7:0>(v9936))
  t646 = (0x5 * extract<7:0>(v9936))
  t647 = (0x6 * extract<7:0>(v9936))
  t648 = (0x7 * extract<7:0>(v9936))
  t649 = (0x8 * extract<7:0>(v9936))
  t650 = (0x9 * extract<7:0>(v9936))
  t651 = (0xa * extract<7:0>(v9936))
  t652 = (0xb * extract<7:0>(v9936))
  t653 = (0xc * extract<7:0>(v9936))
  t654 = (0xd * extract<7:0>(v9936))
  t655 = (0xe * extract<7:0>(v9936))
  t656 = (0xf * extract<7:0>(v9936))
  t657 = (0x10 * extract<7:0>(v9936))
  t658 = (0x11 * extract<7:0>(v9936))
  t659 = (0x12 * extract<7:0>(v9936))
  t660 = (0x13 * extract<7:0>(v9936))
  t661 = (0x14 * extract<7:0>(v9936))
  t662 = (0x15 * extract<7:0>(v9936))
  t663 = (0x16 * extract<7:0>(v9936))
  t664 = (0x17 * extract<7:0>(v9936))
  t665 = (0x18 * extract<7:0>(v9936))
  t666 = (0x19 * extract<7:0>(v9936))
  t667 = (0x1a * extract<7:0>(v9936))
  t668 = (0x1b * extract<7:0>(v9936))
  t669 = (0x1c * extract<7:0>(v9936))
  t670 = (0x1d * extract<7:0>(v9936))
  t671 = (0x1e * extract<7:0>(v9936))
  t672 = (0x1f * extract<7:0>(v9936))
  t673 = (0x20 * extract<7:0>(v9936))
  t674 = (0x21 * extract<7:0>(v9936))
  t675 = (0x22 * extract<7:0>(v9936))
  t676 = (0x23 * extract<7:0>(v9936))
  t677 = (0x24 * extract<7:0>(v9936))
  t678 = (0x25 * extract<7:0>(v9936))
  t679 = (0x26 * extract<7:0>(v9936))
  t680 = (0x27 * extract<7:0>(v9936))
  t681 = (0x28 * extract<7:0>(v9936))
  t682 = (0x29 * extract<7:0>(v9936))
  t683 = (0x2a * extract<7:0>(v9936))
  t684 = (0x2b * extract<7:0>(v9936))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815a7d15: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a96618: mov rbp, rsp
    rbp = v2783;

    // 0x180a96629: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180a96631: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x180a96639: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x180a96664: mov r13, rdx
    r13 = v2853;

    // 0x180a96683: sub r11, r15
    r11 = t1;

    // 0x180a9668a: mov rdi, r11
    rdi = v2890;

    // 0x180a96691: sub rdi, rdx
    rdi = t2;

    // 0x180a96698: mov r10, rsi
    r10 = v2816;

    // 0x180a966ac: mov r9, rax
    r9 = v2930;

    // 0x180a966af: mov rbx, rax
    rbx = v2930;

    // 0x180a966b2: xor r9, r8
    r9 = v2945;

    // 0x180a966b9: mov rcx, r9
    rcx = v2958;

    // 0x180a966c0: mov rax, r9
    rax = v2958;

    // 0x180a966d4: add rsi, rdi
    rsi = t3;

    // 0x180a966e8: mov r8, rbx
    r8 = v2949;

    // 0x180a966eb: xor r8, rdi
    r8 = v3008;

    // 0x180a966f2: mov rcx, r8
    rcx = v3019;

    // 0x180a966f9: mov r9, r8
    r9 = v3019;

    // 0x180a9670d: mov r14, r9
    r14 = v3055;

    // 0x180a9671a: mov r8, rbx
    r8 = v2949;

    // 0x180a96724: xor r8, rdi
    r8 = v3068;

    // 0x180a9672b: mov rcx, r8
    rcx = v3090;

    // 0x180a96732: mov r9, r8
    r9 = v3090;

    // 0x180a9676b: mov r8, r15
    r8 = v2818;

    // 0x180a9676e: sub r8, rax
    r8 = t4;

    // 0x180a96771: mov r15, r8
    r15 = v3170;

    // 0x180a9677a: or rdi, rcx
    rdi = v3121;

    // 0x180a9678a: mov r8, rbx
    r8 = v2949;

    // 0x180a9678d: xor r8, rdi
    r8 = v3207;

    // 0x180a96794: mov rcx, r8
    rcx = v3218;

    // 0x180a9679b: mov r9, r8
    r9 = v3218;

    // 0x180a967ca: add rdx, r15
    rdx = t5;

    // 0x180a967d7: add r14, rdx
    r14 = t6;

    // 0x180a967da: imul rsi, rcx
    rsi = v2989;

    // 0x180a967de: add r14, rsi
    r14 = t7;

    // 0x180a967f2: sub r11, rax
    r11 = t8;

    // 0x180a967ff: add rax, r11
    rax = t9;

    // 0x180a96813: mov r8, rax
    r8 = v3376;

    // 0x180a96816: mov rdx, rax
    rdx = v3376;

    // 0x180a96819: xor r8, rsi
    r8 = v3378;

    // 0x180a96820: mov rcx, r8
    rcx = v3391;

    // 0x180a96827: mov rax, r8
    rax = v3391;

    // 0x180a9683b: mov rbx, rdx
    rbx = v3382;

    // 0x180a9683e: xor rbx, r9
    rbx = v3420;

    // 0x180a96845: mov rcx, rbx
    rcx = v3431;

    // 0x180a9684c: mov r15, rbx
    r15 = v3431;

    // 0x180a9687e: mov r9, rdx
    r9 = v3382;

    // 0x180a96881: xor r9, rsi
    r9 = v3498;

    // 0x180a96888: mov rcx, r9
    rcx = v3509;

    // 0x180a9688f: mov rbx, r9
    rbx = v3509;

    // 0x180a968bd: or rcx, r8
    rcx = v3491;

    // 0x180a968ce: mov r9, rdx
    r9 = v3382;

    // 0x180a968d1: xor r9, r8
    r9 = v3596;

    // 0x180a968d8: mov rcx, r9
    rcx = v3607;

    // 0x180a968df: mov rbx, r9
    rbx = v3607;

    // 0x180a96907: mov rdi, r8
    rdi = v3671;

    // 0x180a9691b: mov r9, rdx
    r9 = v3382;

    // 0x180a9691e: xor r9, r8
    r9 = v3675;

    // 0x180a96925: mov rcx, r9
    rcx = v3697;

    // 0x180a9692c: mov rax, r9
    rax = v3697;

    // 0x180a96954: mov r8, rdx
    r8 = v3382;

    // 0x180a96957: xor r8, rsi
    r8 = v3766;

    // 0x180a9695e: mov rcx, r8
    rcx = v3777;

    // 0x180a96965: mov rdi, r8
    rdi = v3777;

    // 0x180a9696c: shr rdi, cl
    rdi = v3792;

    // 0x180a969a1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x180a969a8: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x180a969b0: mov r8, rbx
    r8 = v3867;

    // 0x180a969b3: shr r8, 0x2a
    r8 = t10;

    // 0x180a969b7: mov rcx, rsi
    rcx = v3857;

    // 0x180a969be: add ecx, r8d
    rcx = t11;

    // 0x180a969c1: mov r8, rbx
    r8 = v3867;

    // 0x180a969c4: shr r8, 0x29
    r8 = t12;

    // 0x180a969c8: lea r9, [rsi + rbx]
    r9 = t13;

    // 0x180a969cc: mov r13, rsi
    r13 = v3857;

    // 0x180a969d3: and r8d, esi
    r8 = t14;

    // 0x180a969d6: sub ecx, r8d
    rcx = t15;

    // 0x180a969e3: mov r11, qword ptr [rbp - 0x68]
    r11 = v2820;

    // 0x180a969ea: mov r10, rdx
    r10 = v3937;

    // 0x180a96a08: mov rax, rbx
    rax = v3867;

    // 0x180a96a0f: and rbx, rsi
    rbx = t16;

    // 0x180a96a12: mov r15, r9
    r15 = v3905;

    // 0x180a96a15: and r15, rsi
    r15 = t17;

    // 0x180a96a1e: and r13, rax
    r13 = t18;

    // 0x180a96a2f: lea rax, [rax + r13*2]
    rax = t19;

    // 0x180a96a33: mov r8, r9
    r8 = v3905;

    // 0x180a96a36: sub r8, rax
    r8 = t20;

    // 0x180a96a3c: adc ecx, 0
    rcx = t21;

    // 0x180a96a3f: mov r13, r8
    r13 = v4042;

    // 0x180a96a42: and r13, rsi
    r13 = t22;

    // 0x180a96a51: seta bl
    rbx = t23;

    // 0x180a96a61: mov rdi, r12
    rdi = v3865;

    // 0x180a96a71: add r9, r12
    r9 = t24;

    // 0x180a96a74: sub r9, rax
    r9 = t25;

    // 0x180a96a77: or r8, r12
    r8 = t26;

    // 0x180a96a7a: mov rax, r9
    rax = v4133;

    // 0x180a96a7d: sub r9, r8
    r9 = t27;

    // 0x180a96a80: mov r15d, ecx
    r15 = t21;

    // 0x180a96a83: sub r15d, ebx
    r15 = t28;

    // 0x180a96a9a: mov rdx, r8
    rdx = v4182;

    // 0x180a96aa4: and rax, rsi
    rax = t29;

    // 0x180a96aab: mov r8d, r15d
    r8 = t28;

    // 0x180a96aae: or r8d, r12d
    r8 = t30;

    // 0x180a96ab4: adc ecx, r12d
    rcx = t31;

    // 0x180a96ab7: sub ecx, ebx
    rcx = t32;

    // 0x180a96ab9: and r9, rsi
    r9 = t33;

    // 0x180a96abf: sbb ecx, r8d
    rcx = t34;

    // 0x180a96ac2: shl rcx, 0x2a
    rcx = t35;

    // 0x180a96ac6: add r9, rdx
    r9 = v4253;

    // 0x180a96ac9: add r9, rcx
    r9 = t36;

    // 0x180a96acc: mov r12, qword ptr [rbp - 0x50]
    r12 = v3726;

    // 0x180a96ad0: imul r9, r12
    r9 = v4292;

    // 0x180a96adb: sub r10, r9
    r10 = t37;

    // 0x180a96ade: add r10, qword ptr [rdi + 0x80]
    r10 = t38;

    // 0x180a96aec: mov rax, qword ptr [rbp - 0x48]
    rax = v3329;

    // 0x180a96af0: add rax, qword ptr [rbp - 0x10]
    rax = t39;

    // 0x180a96afe: add rsi, rax
    rsi = t40;

    // 0x180a96b01: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x180a96b08: mov rax, qword ptr [rdi + 8]
    rax = v2059;

    // 0x180a96b10: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x180a96b1b: mov rcx, qword ptr [rdi + 0x50]
    rcx = v2234;

    // 0x180a96b26: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180a96b31: mov rax, qword ptr [rdi + 0xa0]
    rax = v2055;

    // 0x180a96b3f: mov rax, qword ptr [rdi + 0xc0]
    rax = v2398;

    // 0x180a96b4d: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x180a96b5b: mov rax, qword ptr [rdi + 0xf0]
    rax = v2247;

    // 0x180a96b69: mov rax, qword ptr [rdi + 0x198]
    rax = v2729;

    // 0x180a96b95: or r13, qword ptr [rbp - 0x78]
    r13 = v4529;

    // 0x180a96b99: mov rax, qword ptr [rbp - 0x40]
    rax = v3357;

    // 0x180a96b9d: imul rax, r13
    rax = v4543;

    // 0x180a96ba5: add rsi, rax
    rsi = t41;

    // 0x180a96ba8: mov r14, qword ptr [rbp - 0x20]
    r14 = v2853;

    // 0x180a96bba: mov rcx, r11
    rcx = v3935;

    // 0x180a96bcd: mov r10, qword ptr [rbp - 0x18]
    r10 = v2890;

    // 0x180a96bd1: lea rax, [rdx + r10]
    rax = t42;

    // 0x180a96bd5: imul rax, r12
    rax = v4597;

    // 0x180a96bed: mov r15, r9
    r15 = v4620;

    // 0x180a96bfd: mov r9, r10
    r9 = v4595;

    // 0x180a96c00: sub r9, r8
    r9 = t43;

    // 0x180a96c0d: add rbx, r9
    rbx = t44;

    // 0x180a96c14: mov r11, r10
    r11 = v4653;

    // 0x180a96c17: mov r9, qword ptr [rbp - 0x60]
    r9 = v2818;

    // 0x180a96c1b: sub r11, r9
    r11 = t45;

    // 0x180a96c25: add rdx, r11
    rdx = t46;

    // 0x180a96c28: sub rdx, rax
    rdx = t47;

    // 0x180a96c2b: add rax, rdi
    rax = t48;

    // 0x180a96c2e: imul rbx, r13
    rbx = v4645;

    // 0x180a96c32: sub r8, rax
    r8 = t49;

    // 0x180a96c35: add r8, rbx
    r8 = t50;

    // 0x180a96c3c: sub r8, rdx
    r8 = v4714;

    // 0x180a96c49: add rdi, r8
    rdi = t51;

    // 0x180a96c4c: add rax, r9
    rax = t52;

    // 0x180a96c4f: mov rbx, r9
    rbx = v4657;

    // 0x180a96c52: add rax, rdx
    rax = v4744;

    // 0x180a96c59: add rax, rdi
    rax = v4754;

    // 0x180a96c5c: mov rdi, r10
    rdi = v4653;

    // 0x180a96c90: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4442;

    // 0x180a96cab: imul rsi, r12
    rsi = v4835;

    // 0x180a96cc2: add rax, rdx
    rax = v4873;

    // 0x180a96cf1: imul rsi, r12
    rsi = v4925;

    // 0x180a96d09: add rax, rdx
    rax = v4955;

    // 0x180a96d23: add rsi, rbx
    rsi = t53;

    // 0x180a96d26: add rsi, rdx
    rsi = t54;

    // 0x180a96d55: imul rsi, r12
    rsi = v5045;

    // 0x180a96d69: add rdx, rax
    rdx = v5075;

    // 0x180a96d93: mov r13, rcx
    r13 = v4576;

    // 0x180a96d96: mov r14, qword ptr [rbp - 0x18]
    r14 = v2890;

    // 0x180a96d9a: mov rsi, r14
    rsi = v5125;

    // 0x180a96d9d: sub rsi, rax
    rsi = t55;

    // 0x180a96daa: add r9, rsi
    r9 = t56;

    // 0x180a96dad: add rax, qword ptr [rbp - 0x10]
    rax = t57;

    // 0x180a96dbb: add rsi, rax
    rsi = t58;

    // 0x180a96dbe: mov r8, qword ptr [rbp - 0x30]
    r8 = v4536;

    // 0x180a96dc2: imul r9, r8
    r9 = v5139;

    // 0x180a96dc6: add rsi, r9
    rsi = t59;

    // 0x180a96dda: mov r9, r11
    r9 = v4817;

    // 0x180a96e21: mov rsi, r8
    rsi = v5165;

    // 0x180a96e24: imul rax, r8
    rax = v5211;

    // 0x180a96e3e: mov rcx, r14
    rcx = v5125;

    // 0x180a96e41: sub rcx, rax
    rcx = t60;

    // 0x180a96e4e: add rdi, rcx
    rdi = t61;

    // 0x180a96e51: mov r8, qword ptr [rbp - 0x50]
    r8 = v3726;

    // 0x180a96e55: imul r11, r8
    r11 = v5288;

    // 0x180a96e5f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2818;

    // 0x180a96e63: sub rcx, r9
    rcx = t62;

    // 0x180a96e66: add rcx, rax
    rcx = t63;

    // 0x180a96e69: imul rdi, rsi
    rdi = v5325;

    // 0x180a96e6d: add rcx, rdi
    rcx = t64;

    // 0x180a96e70: mov r14, qword ptr [rbp - 0x28]
    r14 = v4622;

    // 0x180a96e78: sub rcx, r12
    rcx = v5377;

    // 0x180a96e85: add rax, rcx
    rax = t65;

    // 0x180a96e88: add r9, r12
    r9 = v5347;

    // 0x180a96e8b: mov r12, qword ptr [rbp - 0x20]
    r12 = v2853;

    // 0x180a96e93: add r9, rax
    r9 = v5409;

    // 0x180a96ebd: mov rsi, r13
    rsi = v5123;

    // 0x180a96ecd: mov r10, qword ptr [rbp - 0x70]
    r10 = v3867;

    // 0x180a96ed1: mov eax, r10d
    rax = t66;

    // 0x180a96ed4: xor rax, rdi
    rax = t67;

    // 0x180a96ed7: and rax, rcx
    rax = t68;

    // 0x180a96ee2: xor rbx, r10
    rbx = t69;

    // 0x180a96ee5: shr rbx, cl
    rbx = t70;

    // 0x180a96eef: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5171;

    // 0x180a96f09: mov r10, qword ptr [rbp - 0x40]
    r10 = v4776;

    // 0x180a96f0d: mov rcx, r10
    rcx = v5555;

    // 0x180a96f3a: or r10, rdi
    r10 = v5568;

    // 0x180a96f41: sub r10, rax
    r10 = t71;

    // 0x180a96f48: mov r13, r12
    r13 = v5417;

    // 0x180a96f4b: add r10, rax
    r10 = v5483;

    // 0x180a96f6f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2890;

    // 0x180a96f73: lea rcx, [rax + rdi]
    rcx = t72;

    // 0x180a96f77: imul rcx, r8
    rcx = v5690;

    // 0x180a96f7b: mov r12, qword ptr [rbp - 0x88]
    r12 = v4659;

    // 0x180a96f82: add rax, r12
    rax = t73;

    // 0x180a96f85: sub rax, rcx
    rax = t74;

    // 0x180a96f88: mov r10, qword ptr [rbp - 0x60]
    r10 = v2818;

    // 0x180a96f8c: add rbx, r10
    rbx = t75;

    // 0x180a96f8f: add rbx, rcx
    rbx = t76;

    // 0x180a96f96: add rbx, rax
    rbx = v5724;

    // 0x180a96fb3: mov rax, rdi
    rax = v5688;

    // 0x180a96fb6: add rdi, rcx
    rdi = t77;

    // 0x180a96fb9: add rcx, r12
    rcx = t78;

    // 0x180a96fc9: sub rax, r12
    rax = t79;

    // 0x180a96fcc: mov rsi, rax
    rsi = v5790;

    // 0x180a96fd9: add rax, rsi
    rax = t80;

    // 0x180a96fdc: imul rax, qword ptr [rbp - 0x30]
    rax = v5802;

    // 0x180a96fe1: imul rdi, r8
    rdi = v5765;

    // 0x180a96fe5: sub rcx, rdi
    rcx = t81;

    // 0x180a96fe8: add rdi, r11
    rdi = t82;

    // 0x180a96feb: sub r12, rdi
    r12 = t83;

    // 0x180a96fee: add r12, rax
    r12 = t84;

    // 0x180a96ff5: sub r12, rcx
    r12 = v5842;

    // 0x180a97002: add rax, r12
    rax = t85;

    // 0x180a97005: add rdi, r10
    rdi = t86;

    // 0x180a97008: add rdi, rcx
    rdi = v5872;

    // 0x180a9700f: add rdi, rax
    rdi = v5880;

    // 0x180a9701c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3382;

    // 0x180a97023: xor rdx, rax
    rdx = v5900;

    // 0x180a9702a: mov rcx, rdx
    rcx = v5911;

    // 0x180a97031: mov r12, rdx
    r12 = v5911;

    // 0x180a97060: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2816;

    // 0x180a97067: mov r13, rsi
    r13 = v5970;

    // 0x180a9706a: xor r13, r12
    r13 = v5968;

    // 0x180a97071: mov rcx, r13
    rcx = v5981;

    // 0x180a97078: mov r10, r13
    r10 = v5981;

    // 0x180a9708c: mov r14, rsi
    r14 = v5970;

    // 0x180a9708f: xor r14, rdx
    r14 = v6010;

    // 0x180a97096: mov rcx, r14
    rcx = v6021;

    // 0x180a9709d: mov rax, r14
    rax = v6021;

    // 0x180a970a4: shr rax, cl
    rax = v6036;

    // 0x180a970cf: mov r14, rsi
    r14 = v5970;

    // 0x180a970d2: xor r14, r10
    r14 = v6088;

    // 0x180a970d9: mov rcx, r14
    rcx = v6099;

    // 0x180a970e0: mov r12, r14
    r12 = v6099;

    // 0x180a97101: imul r11, qword ptr [rbp - 0x50]
    r11 = v5960;

    // 0x180a9711a: mov r14, rsi
    r14 = v5970;

    // 0x180a9711d: xor r14, rdx
    r14 = v6175;

    // 0x180a97124: mov rcx, r14
    rcx = v6186;

    // 0x180a9712b: mov r12, r14
    r12 = v6186;

    // 0x180a97152: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5534;

    // 0x180a97164: mov r14, rdx
    r14 = v6267;

    // 0x180a97171: mov r8, rsi
    r8 = v5970;

    // 0x180a97174: xor r8, rdx
    r8 = v6271;

    // 0x180a9717b: mov rcx, r8
    rcx = v6282;

    // 0x180a97182: mov rsi, r8
    rsi = v6282;

    // 0x180a971a8: mov rax, rsi
    rax = v6347;

    // 0x180a971bf: add r8, r11
    r8 = v6155;

    // 0x180a971cc: mov r13, qword ptr [rbp - 0x38]
    r13 = v4481;

    // 0x180a971d0: mov rax, r13
    rax = v6399;

    // 0x180a971da: mov rcx, rax
    rcx = v6410;

    // 0x180a971e1: mov r11, rax
    r11 = v6410;

    // 0x180a971f8: mov rdx, r13
    rdx = v6399;

    // 0x180a97202: mov rcx, rdx
    rcx = v6457;

    // 0x180a97209: mov r10, rdx
    r10 = v6457;

    // 0x180a9722b: mov rdx, r13
    rdx = v6399;

    // 0x180a97235: mov rcx, rdx
    rcx = v6519;

    // 0x180a9723c: mov r14, rdx
    r14 = v6519;

    // 0x180a97243: shr r14, cl
    r14 = v6534;

    // 0x180a97277: mov rdx, r13
    rdx = v6399;

    // 0x180a97281: mov rcx, rdx
    rcx = v6602;

    // 0x180a97288: mov r10, rdx
    r10 = v6602;

    // 0x180a972a9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2820;

    // 0x180a972ad: mov r10, qword ptr [rbp - 0x28]
    r10 = v4622;

    // 0x180a972da: mov r12, qword ptr [rbp - 0x58]
    r12 = v4377;

    // 0x180a972de: mov rdx, r12
    rdx = v6705;

    // 0x180a972e1: xor rdx, rax
    rdx = t87;

    // 0x180a972e4: imul rdx, rax
    rdx = t88;

    // 0x180a972e8: mov rcx, rdx
    rcx = v6716;

    // 0x180a972eb: shr rcx, 0x3c
    rcx = t89;

    // 0x180a972ef: mov rsi, rdx
    rsi = v6716;

    // 0x180a972f2: shr rsi, 0x20
    rsi = t90;

    // 0x180a972f6: shr rsi, cl
    rsi = t91;

    // 0x180a97303: mov r15, qword ptr [rbp - 0x90]
    r15 = v5650;

    // 0x180a9730e: xor rsi, rdx
    rsi = t92;

    // 0x180a97311: imul rsi, rax
    rsi = t93;

    // 0x180a9731f: mov r9, r12
    r9 = v6705;

    // 0x180a97322: xor r9, rax
    r9 = t94;

    // 0x180a97325: imul r9, rax
    r9 = t95;

    // 0x180a97329: mov rcx, r9
    rcx = v6782;

    // 0x180a9732c: shr rcx, 0x3c
    rcx = t96;

    // 0x180a97330: mov rdx, r9
    rdx = v6782;

    // 0x180a97333: shr rdx, 0x20
    rdx = t97;

    // 0x180a97337: shr rdx, cl
    rdx = t98;

    // 0x180a9733a: xor rdx, r9
    rdx = t99;

    // 0x180a9733d: imul rdx, rax
    rdx = t100;

    // 0x180a97341: xor rsi, rdx
    rsi = t101;

    // 0x180a9734e: mov r9, r12
    r9 = v6705;

    // 0x180a97351: xor r9, rax
    r9 = t102;

    // 0x180a97354: imul r9, rax
    r9 = t103;

    // 0x180a97358: mov rcx, r9
    rcx = v6840;

    // 0x180a9735b: shr rcx, 0x3c
    rcx = t104;

    // 0x180a9735f: mov r15, r9
    r15 = v6840;

    // 0x180a97362: shr r15, 0x20
    r15 = t105;

    // 0x180a97366: shr r15, cl
    r15 = t106;

    // 0x180a97373: xor rcx, rsi
    rcx = t107;

    // 0x180a97376: xor r15, r9
    r15 = t108;

    // 0x180a97379: imul r15, rax
    r15 = t109;

    // 0x180a9737d: xor r15, rdx
    r15 = t110;

    // 0x180a9738a: xor rax, r15
    rax = t111;

    // 0x180a9738d: or rax, rcx
    rax = t112;

    // 0x180a9739a: mov r9, r12
    r9 = v6705;

    // 0x180a9739d: xor r9, rsi
    r9 = t113;

    // 0x180a973a0: imul r9, rsi
    r9 = t114;

    // 0x180a973a4: mov rcx, r9
    rcx = v6923;

    // 0x180a973a7: shr rcx, 0x3c
    rcx = t115;

    // 0x180a973ab: mov r15, r9
    r15 = v6923;

    // 0x180a973ae: shr r15, 0x20
    r15 = t116;

    // 0x180a973b2: shr r15, cl
    r15 = t117;

    // 0x180a973b5: xor r15, r9
    r15 = t118;

    // 0x180a973b8: imul r15, rsi
    r15 = t119;

    // 0x180a973bc: xor r15, rdx
    r15 = t120;

    // 0x180a973c9: xor rcx, r15
    rcx = t121;

    // 0x180a973cc: or rcx, rax
    rcx = t122;

    // 0x180a973d9: mov rax, qword ptr [rax + rbx]
    rax = v6747;

    // 0x180a973ee: mov r12, qword ptr [rax + rdi]
    r12 = v6747;

    // 0x180a973f2: sete al
    rax = t123;

    // 0x180a973f5: or al, r14b
    rax = t123;

    // 0x180a973f8: movzx eax, al
    rax = t124;

    // 0x180a973fe: mov r15, rax
    r15 = v7018;

    // 0x180a9740f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4481;

    // 0x180a9741a: mov rcx, rdx
    rcx = v7049;

    // 0x180a97421: mov rsi, rdx
    rsi = v7049;

    // 0x180a9743c: mov rax, rsi
    rax = v7089;

    // 0x180a97442: sub rax, r13
    rax = v7109;

    // 0x180a9745c: mov r11, r12
    r11 = v7003;

    // 0x180a9745f: xor r11, rdx
    r11 = t125;

    // 0x180a97462: imul r11, rdx
    r11 = t126;

    // 0x180a97466: mov rcx, r11
    rcx = v7146;

    // 0x180a97469: shr rcx, 0x3c
    rcx = t127;

    // 0x180a9746d: mov rsi, r11
    rsi = v7146;

    // 0x180a97470: shr rsi, 0x20
    rsi = t128;

    // 0x180a97474: shr rsi, cl
    rsi = t129;

    // 0x180a97481: mov r14, r12
    r14 = v7003;

    // 0x180a97484: xor r14, rbx
    r14 = t130;

    // 0x180a97487: imul r14, rbx
    r14 = t131;

    // 0x180a9748b: mov rcx, r14
    rcx = v7186;

    // 0x180a9748e: shr rcx, 0x3c
    rcx = t132;

    // 0x180a97492: mov rax, r14
    rax = v7186;

    // 0x180a97495: shr rax, 0x20
    rax = t133;

    // 0x180a97499: shr rax, cl
    rax = t134;

    // 0x180a9749c: xor rsi, r11
    rsi = t135;

    // 0x180a9749f: imul rsi, rdx
    rsi = t136;

    // 0x180a974a3: xor rax, r14
    rax = t137;

    // 0x180a974a6: imul rax, rbx
    rax = t138;

    // 0x180a974aa: xor rsi, rax
    rsi = t139;

    // 0x180a974b7: xor rdx, rsi
    rdx = t140;

    // 0x180a974c4: mov r11, r12
    r11 = v7003;

    // 0x180a974c7: xor r11, rsi
    r11 = t141;

    // 0x180a974ca: imul r11, rsi
    r11 = t142;

    // 0x180a974ce: mov rcx, r11
    rcx = v7264;

    // 0x180a974d1: shr rcx, 0x3c
    rcx = t143;

    // 0x180a974d5: mov rbx, r11
    rbx = v7264;

    // 0x180a974d8: shr rbx, 0x20
    rbx = t144;

    // 0x180a974dc: shr rbx, cl
    rbx = t145;

    // 0x180a974df: xor rbx, r11
    rbx = t146;

    // 0x180a974e2: imul rbx, rsi
    rbx = t147;

    // 0x180a974e6: xor rbx, rax
    rbx = t148;

    // 0x180a974f3: xor rcx, rbx
    rcx = t149;

    // 0x180a974f6: mov r10, rcx
    r10 = v7313;

    // 0x180a97503: mov r11, r12
    r11 = v7003;

    // 0x180a9750d: xor r11, rsi
    r11 = t150;

    // 0x180a97510: imul r11, rsi
    r11 = t151;

    // 0x180a97514: mov rcx, r11
    rcx = v7344;

    // 0x180a97517: shr rcx, 0x3c
    rcx = t152;

    // 0x180a9751b: mov rbx, r11
    rbx = v7344;

    // 0x180a9751e: shr rbx, 0x20
    rbx = t153;

    // 0x180a97522: shr rbx, cl
    rbx = t154;

    // 0x180a97525: or r10, rdx
    r10 = t155;

    // 0x180a97528: mov r14, r10
    r14 = v7373;

    // 0x180a97532: xor rbx, r11
    rbx = t156;

    // 0x180a97535: imul rbx, rsi
    rbx = t157;

    // 0x180a97539: xor rbx, rax
    rbx = t158;

    // 0x180a97540: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2853;

    // 0x180a9754d: lea rcx, [r10 + r8]
    rcx = v6389;

    // 0x180a97569: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4496;

    // 0x180a97580: xor rax, rbx
    rax = t159;

    // 0x180a97583: sete r11b
    r11 = t160;

    // 0x180a9758e: or rax, r14
    rax = t161;

    // 0x180a97596: setne al
    rax = t162;

    // 0x180a9759c: mov r9, rax
    r9 = v7506;

    // 0x180a9759f: add rcx, rdx
    rcx = v7428;

    // 0x180a975b9: mov r11, qword ptr [rbp - 0x170]
    r11 = v2949;

    // 0x180a975c0: xor r11, rbx
    r11 = v7533;

    // 0x180a975c7: mov rcx, r11
    rcx = v7544;

    // 0x180a975ce: mov r14, r11
    r14 = v7544;

    // 0x180a975d8: mov r15, qword ptr [rbp - 0x78]
    r15 = v3279;

    // 0x180a975ed: mov rcx, r14
    rcx = v7593;

    // 0x180a975f3: sub rcx, r13
    rcx = v7602;

    // 0x180a975f6: sub rcx, rdi
    rcx = v7610;

    // 0x180a975fd: sub rcx, rdx
    rcx = v7618;

    // 0x180a97600: sub rcx, rax
    rcx = v7630;

    // 0x180a97614: add r8, r10
    r8 = v7656;

    // 0x180a97617: add r8, rdx
    r8 = v7664;

    // 0x180a9761a: add r8, rax
    r8 = v7672;

    // 0x180a9762a: mov r13, r15
    r13 = v7575;

    // 0x180a97631: add rcx, rdi
    rcx = v7690;

    // 0x180a9763b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4377;

    // 0x180a9763f: sub rsi, r12
    rsi = t163;

    // 0x180a97642: mov r15, qword ptr [rbp - 0x38]
    r15 = v7440;

    // 0x180a97646: mov r8, r15
    r8 = v7733;

    // 0x180a97649: mov r11, qword ptr [rbp - 0x30]
    r11 = v6662;

    // 0x180a9764d: or r8, r11
    r8 = v7737;

    // 0x180a97650: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6318;

    // 0x180a97654: or r8, rdi
    r8 = v7746;

    // 0x180a97657: mov r10, qword ptr [rbp - 0x28]
    r10 = v7018;

    // 0x180a9765b: or r8, r10
    r8 = v7755;

    // 0x180a9765e: mov rcx, r8
    rcx = v7757;

    // 0x180a97661: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3726;

    // 0x180a97665: or rcx, rdx
    rcx = v7766;

    // 0x180a9766c: or rcx, r13
    rcx = v7768;

    // 0x180a9766f: mov rbx, r9
    rbx = v7513;

    // 0x180a97676: or rcx, r9
    rcx = v7786;

    // 0x180a97679: imul rcx, rsi
    rcx = v7725;

    // 0x180a97692: mov r9, qword ptr [rbp - 0x100]
    r9 = v6988;

    // 0x180a97699: sub rcx, r9
    rcx = t164;

    // 0x180a976a6: add rax, rcx
    rax = t165;

    // 0x180a976a9: imul rax, rdx
    rax = v7849;

    // 0x180a976ad: mov rsi, rdx
    rsi = v7766;

    // 0x180a976b0: add rax, r9
    rax = t166;

    // 0x180a976b3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4390;

    // 0x180a976ba: sub rdx, rax
    rdx = t167;

    // 0x180a976bd: mov rcx, rdx
    rcx = v7873;

    // 0x180a976c4: mov r9, qword ptr [rbp - 0x40]
    r9 = v5618;

    // 0x180a976c8: sub r9, rax
    r9 = t168;

    // 0x180a976cb: add rax, rcx
    rax = v7863;

    // 0x180a976ce: sub r9, rcx
    r9 = v7889;

    // 0x180a976d1: sub rdx, rcx
    rdx = v7873;

    // 0x180a976d8: add rax, r9
    rax = v7897;

    // 0x180a976db: sub rdx, r9
    rdx = v7913;

    // 0x180a976e2: add rdx, rax
    rdx = v7925;

    // 0x180a976ec: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3751;

    // 0x180a976f9: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4161;

    // 0x180a97700: shl r9, 0x2a
    r9 = t169;

    // 0x180a97704: add r9, qword ptr [rbp - 0x120]
    r9 = t170;

    // 0x180a97711: shr r9, cl
    r9 = t171;

    // 0x180a97714: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4182;

    // 0x180a9771b: add r9, rbx
    r9 = v8005;

    // 0x180a9771e: imul r9, rsi
    r9 = v8014;

    // 0x180a9772c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4416;

    // 0x180a97733: imul rax, rsi
    rax = t172;

    // 0x180a97737: add rax, rbx
    rax = v8030;

    // 0x180a9773a: sub rax, r9
    rax = t173;

    // 0x180a97741: mov rcx, r10
    rcx = v7755;

    // 0x180a97744: or rcx, r11
    rcx = v7737;

    // 0x180a97747: lea r10, [rbx + rsi]
    r10 = v8028;

    // 0x180a9774b: sub r10, r9
    r10 = t174;

    // 0x180a9774e: sub r10, rax
    r10 = v8065;

    // 0x180a9775f: imul rdx, rsi
    rdx = t175;

    // 0x180a97771: add rcx, qword ptr [rbp - 0x60]
    rcx = t176;

    // 0x180a97775: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3957;

    // 0x180a9777c: sub rsi, r9
    rsi = t177;

    // 0x180a9777f: add rdx, rsi
    rdx = t178;

    // 0x180a97782: add rcx, rsi
    rcx = t179;

    // 0x180a97785: sub rdx, rax
    rdx = v8118;

    // 0x180a97788: sub rdx, r10
    rdx = v8134;

    // 0x180a97795: add rdx, rdi
    rdx = t180;

    // 0x180a97798: mov rbx, rdx
    rbx = v8152;

    // 0x180a9779f: sub rcx, rax
    rcx = v8126;

    // 0x180a977a2: sub rcx, r10
    rcx = v8166;

    // 0x180a977a5: sub rcx, rbx
    rcx = v8174;

    // 0x180a977b2: add r15, rcx
    r15 = t181;

    // 0x180a977c6: mov rcx, r9
    rcx = v8022;

    // 0x180a977c9: add rcx, rsi
    rcx = v8210;

    // 0x180a977cc: add rcx, rax
    rcx = v8212;

    // 0x180a977cf: add rcx, r10
    rcx = v8220;

    // 0x180a977d2: sub rdx, rbx
    rdx = v8152;

    // 0x180a977d5: add rcx, rbx
    rcx = v8228;

    // 0x180a977d8: mov r9, qword ptr [rbp - 0x18]
    r9 = v7513;

    // 0x180a977e0: sub rdx, r15
    rdx = v8236;

    // 0x180a977e3: add rcx, r15
    rcx = v8244;

    // 0x180a977ea: add rcx, rdx
    rcx = v8266;

    // 0x180a977f4: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4325;

    // 0x180a977fb: add rdx, rdi
    rdx = t182;

    // 0x180a977fe: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4791;

    // 0x180a9780c: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4020;

    // 0x180a9781d: lea rbx, [rdi + r12]
    rbx = v8322;

    // 0x180a97821: mov rcx, rbx
    rcx = v8324;

    // 0x180a97824: sub rbx, r10
    rbx = v8324;

    // 0x180a97837: mov r11, qword ptr [rbp - 0xf8]
    r11 = v7003;

    // 0x180a97846: mov r10, rdi
    r10 = v8307;

    // 0x180a9784d: mov r15, rdi
    r15 = v8307;

    // 0x180a9787e: mov rax, qword ptr [rbp - 0xe8]
    rax = v4182;

    // 0x180a97885: sub rax, r8
    rax = v8470;

    // 0x180a97888: add rax, r10
    rax = v8463;

    // 0x180a9788b: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4302;

    // 0x180a97892: sub rax, rcx
    rax = t183;

    // 0x180a97895: add rsi, rcx
    rsi = v8488;

    // 0x180a97898: sub rdx, r8
    rdx = v8299;

    // 0x180a9789b: add rsi, r8
    rsi = v8498;

    // 0x180a978a2: sub rdx, rax
    rdx = v8506;

    // 0x180a978a5: add rsi, rax
    rsi = v8514;

    // 0x180a978a8: mov r9, r13
    r9 = v7698;

    // 0x180a978af: add rsi, rdx
    rsi = v8534;

    // 0x180a978b2: mov rax, qword ptr [rbp - 0x150]
    rax = v4516;

    // 0x180a978bc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4429;

    // 0x180a978c3: sub rdx, r11
    rdx = t184;

    // 0x180a978d6: sete cl
    rcx = t185;

    // 0x180a978d9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7482;

    // 0x180a978e0: and r13d, ecx
    r13 = t186;

    // 0x180a978e3: or r13, rax
    r13 = t187;

    // 0x180a978e6: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4455;

    // 0x180a978ed: sub rcx, r11
    rcx = t188;

    // 0x180a978f0: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7768;

    // 0x180a978f7: and r8d, r13d
    r8 = t189;

    // 0x180a978fa: or r8d, r9d
    r8 = t189;

    // 0x180a978fd: imul r8, rcx
    r8 = t190;

    // 0x180a97901: or r13, r9
    r13 = v8611;

    // 0x180a97908: mov rax, rdx
    rax = v8567;

    // 0x180a9790b: imul rax, r13
    rax = t191;

    // 0x180a9790f: add rax, r11
    rax = t192;

    // 0x180a97919: add r8, r11
    r8 = t193;

    // 0x180a9791c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4468;

    // 0x180a97923: sub rax, r10
    rax = t194;

    // 0x180a97926: imul rax, r13
    rax = t195;

    // 0x180a9792a: add rax, r10
    rax = t196;

    // 0x180a97934: mov rax, qword ptr [rbp - 0x70]
    rax = v3867;

    // 0x180a97938: sub rax, rdi
    rax = v8735;

    // 0x180a9793b: imul rax, r13
    rax = t197;

    // 0x180a9793f: add rax, rdi
    rax = v8745;

    // 0x180a97946: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2816;

    // 0x180a9794d: mov rdx, r15
    rdx = v8768;

    // 0x180a97950: mov rax, qword ptr [rbp - 0xb0]
    rax = v5514;

    // 0x180a97957: sub rdx, rax
    rdx = t198;

    // 0x180a9795a: mov rdi, rbx
    rdi = v8628;

    // 0x180a9795d: imul rdi, rdx
    rdi = v8774;

    // 0x180a97961: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6254;

    // 0x180a97968: sub rcx, rax
    rcx = t198;

    // 0x180a9796b: add rax, rdi
    rax = t199;

    // 0x180a9796e: sub rcx, rdi
    rcx = t200;

    // 0x180a97971: sub rdx, rdi
    rdx = t201;

    // 0x180a97979: add rax, rcx
    rax = v8798;

    // 0x180a9797c: sub rdx, rcx
    rdx = v8814;

    // 0x180a97983: add rdx, rax
    rdx = v8826;

    // 0x180a97986: mov rax, qword ptr [rbp - 0x48]
    rax = v4364;

    // 0x180a9798d: mov rdi, rax
    rdi = v8856;

    // 0x180a97990: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6347;

    // 0x180a979ab: mov r10, r15
    r10 = v8768;

    // 0x180a979ae: mov r13, r15
    r13 = v8768;

    // 0x180a979c9: or r9, r10
    r9 = v8889;

    // 0x180a979cc: mov r10, r13
    r10 = v8898;

    // 0x180a979d6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x180a979dd: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7704;

    // 0x180a979e7: mov r11, qword ptr [rbp - 0x20]
    r11 = t202;

    // 0x180a979ef: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7945;

    // 0x180a979fa: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8278;

    // 0x180a97a0c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8675;

    // 0x180a97a21: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8716;

    // 0x180a97a2f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8749;

    // 0x180a97a45: mov r11, rcx
    r11 = v8970;

    // 0x180a97a5d: add rdx, rcx
    rdx = v9108;

    // 0x180a97a70: mov r13, qword ptr [rbp - 0x30]
    r13 = v6662;

    // 0x180a97a78: sub rdi, rcx
    rdi = v8868;

    // 0x180a97a88: add rcx, r12
    rcx = v8866;

    // 0x180a97a8b: mov r9, qword ptr [rbp - 0x28]
    r9 = v7018;

    // 0x180a97aa0: sub rdi, rdx
    rdi = v9190;

    // 0x180a97aa3: mov r10, qword ptr [rbp - 0x38]
    r10 = v7440;

    // 0x180a97aae: sub r14, rdx
    r14 = v9212;

    // 0x180a97ab1: sub r14, rdi
    r14 = v9220;

    // 0x180a97ac1: mov r8, qword ptr [rbp - 0x48]
    r8 = v4364;

    // 0x180a97ac8: add rcx, rdx
    rcx = v9248;

    // 0x180a97acb: add rcx, rdi
    rcx = v9256;

    // 0x180a97adb: mov r14, qword ptr [rbp - 0x78]
    r14 = v8542;

    // 0x180a97ae3: add rdx, rsi
    rdx = v9274;

    // 0x180a97aed: mov rbx, qword ptr [rbp - 0x178]
    rbx = v4403;

    // 0x180a97b18: add rdx, rcx
    rdx = v9337;

    // 0x180a97b58: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3726;

    // 0x180a97b5c: imul rax, rdx
    rax = v9410;

    // 0x180a97b6a: imul rcx, rdx
    rcx = v9418;

    // 0x180a97b80: sub rcx, rdx
    rcx = v9420;

    // 0x180a97b94: sub rcx, rsi
    rcx = v9438;

    // 0x180a97ba8: sub rcx, rdi
    rcx = v9460;

    // 0x180a97bbd: sub rcx, r9
    rcx = v9482;

    // 0x180a97bd2: sub rcx, r10
    rcx = v9498;

    // 0x180a97bdf: add rax, rdx
    rax = v9540;

    // 0x180a97be2: add rax, rsi
    rax = v9548;

    // 0x180a97be5: add rax, rdi
    rax = v9556;

    // 0x180a97be8: add rax, r9
    rax = v9564;

    // 0x180a97beb: add rax, r10
    rax = v9572;

    // 0x180a97bee: add rax, rcx
    rax = v9580;

    // 0x180a97c01: mov r12, r11
    r12 = v9104;

    // 0x180a97c0b: pop rbp
    rbp = v2057;

    // 0x180396c5a: mov rsp, r12
    rsp = v9614;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8985;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8998;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9011;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8548;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9035;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8694;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9059;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9072;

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
    rax = v8846;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019b1e8: mov rdi, rdx
    rdi = v9658;

    // 0x18019b1eb: shl rcx, 0x38
    rcx = t203;

    // 0x18019b1ef: or rdi, rcx
    rdi = t204;

    // 0x18019b1fc: mov rdx, rdi
    rdx = v9797;

    // 0x18019b1ff: imul rdx, rax
    rdx = t205;

    // 0x18019b203: mov r14, rdx
    r14 = v9808;

    // 0x18019b206: shr r14, 0x20
    r14 = t206;

    // 0x18019b20a: mov rcx, rdx
    rcx = v9808;

    // 0x18019b20d: shr rcx, 0x3c
    rcx = t207;

    // 0x18019b211: shr r14, cl
    r14 = t208;

    // 0x18019b214: mov esi, r8d
    rsi = t209;

    // 0x18019b217: xor r14, rdx
    r14 = t210;

    // 0x18019b21a: imul r14, rax
    r14 = t211;

    // 0x18019b21e: xor r14, rdi
    r14 = t212;

    // 0x18019b22b: imul rax, r14
    rax = t213;

    // 0x18019b236: neg rax
    rax = t214;

    // 0x18019b239: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019b247: imul rax, r14
    rax = t215;

    // 0x18019b252: neg rax
    rax = t216;

    // 0x18019b255: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019b263: imul rax, r14
    rax = t217;

    // 0x18019b26e: neg rax
    rax = t218;

    // 0x18019b271: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019b27f: imul rax, r14
    rax = t219;

    // 0x18019b28d: xor r8, rdi
    r8 = t220;

    // 0x18019b290: xor r8, rax
    r8 = t221;

    // 0x18019b29d: imul rax, r14
    rax = t222;

    // 0x18019b2a8: sub r9, rax
    r9 = t223;

    // 0x18019b2ab: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee7f = t231;
    *(uint8_t*)0x7fff001fee7e = t232;
    *(uint8_t*)0x7fff001fee7d = t233;
    *(uint8_t*)0x7fff001fee7c = t234;
    *(uint8_t*)0x7fff001fee7b = t235;
    *(uint8_t*)0x7fff001fee7a = t236;
    *(uint8_t*)0x7fff001fee79 = t237;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001feebf = t245;
    *(uint8_t*)0x7fff001feebe = t246;
    *(uint8_t*)0x7fff001feebd = t247;
    *(uint8_t*)0x7fff001feebc = t248;
    *(uint8_t*)0x7fff001feebb = t249;
    *(uint8_t*)0x7fff001feeba = t250;
    *(uint8_t*)0x7fff001feeb9 = t251;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t252;
    *(uint8_t*)0x7fff001feec6 = t253;
    *(uint8_t*)0x7fff001feec5 = t254;
    *(uint8_t*)0x7fff001feec4 = t255;
    *(uint8_t*)0x7fff001feec3 = t256;
    *(uint8_t*)0x7fff001feec2 = t257;
    *(uint8_t*)0x7fff001feec1 = t258;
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
    *(uint8_t*)0x7fff001feee7 = t259;
    *(uint8_t*)0x7fff001feee6 = t260;
    *(uint8_t*)0x7fff001feee5 = t261;
    *(uint8_t*)0x7fff001feee4 = t262;
    *(uint8_t*)0x7fff001feee3 = t263;
    *(uint8_t*)0x7fff001feee2 = t264;
    *(uint8_t*)0x7fff001feee1 = t265;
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
    *(uint8_t*)0x7fff001feeff = t266;
    *(uint8_t*)0x7fff001feefe = t267;
    *(uint8_t*)0x7fff001feefd = t268;
    *(uint8_t*)0x7fff001feefc = t269;
    *(uint8_t*)0x7fff001feefb = t270;
    *(uint8_t*)0x7fff001feefa = t271;
    *(uint8_t*)0x7fff001feef9 = t272;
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
    *(uint8_t*)0x7fff001fef0f = t273;
    *(uint8_t*)0x7fff001fef0e = t274;
    *(uint8_t*)0x7fff001fef0d = t275;
    *(uint8_t*)0x7fff001fef0c = t276;
    *(uint8_t*)0x7fff001fef0b = t277;
    *(uint8_t*)0x7fff001fef0a = t278;
    *(uint8_t*)0x7fff001fef09 = t279;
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
    *(uint8_t*)0x7fff001fef37 = t280;
    *(uint8_t*)0x7fff001fef36 = t281;
    *(uint8_t*)0x7fff001fef35 = t282;
    *(uint8_t*)0x7fff001fef34 = t283;
    *(uint8_t*)0x7fff001fef33 = t284;
    *(uint8_t*)0x7fff001fef32 = t285;
    *(uint8_t*)0x7fff001fef31 = t286;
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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef7f = t294;
    *(uint8_t*)0x7fff001fef7e = t295;
    *(uint8_t*)0x7fff001fef7d = t296;
    *(uint8_t*)0x7fff001fef7c = t297;
    *(uint8_t*)0x7fff001fef7b = t298;
    *(uint8_t*)0x7fff001fef7a = t299;
    *(uint8_t*)0x7fff001fef79 = t300;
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
    *(uint8_t*)0x7fff001fefbf = t301;
    *(uint8_t*)0x7fff001fefbe = t302;
    *(uint8_t*)0x7fff001fefbd = t303;
    *(uint8_t*)0x7fff001fefbc = t304;
    *(uint8_t*)0x7fff001fefbb = t305;
    *(uint8_t*)0x7fff001fefba = t306;
    *(uint8_t*)0x7fff001fefb9 = t307;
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

    // 0x1803c9189: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815a7d26: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815a7d34: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815a7d49: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180a96617: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a96622: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x180a9664b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa89b47c9fea3c3cd;

    // 0x180a9664e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180a9665e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa89b47c9fea3c3ce;

    // 0x180a96667: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2853;

    // 0x180a96678: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0xe;
    *(uint8_t*)0x7fff001fedce = 0x73;
    *(uint8_t*)0x7fff001fedcd = 0xbc;
    *(uint8_t*)0x7fff001fedcc = 0xb1;
    *(uint8_t*)0x7fff001fedcb = 0x9c;
    *(uint8_t*)0x7fff001fedca = 0x39;
    *(uint8_t*)0x7fff001fedc9 = 0x70;
    *(uint64_t*)0x7fff001fedc8 = v2820;

    // 0x180a96686: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t308;
    *(uint8_t*)0x7fff001fedd6 = t309;
    *(uint8_t*)0x7fff001fedd5 = t310;
    *(uint8_t*)0x7fff001fedd4 = t311;
    *(uint8_t*)0x7fff001fedd3 = t312;
    *(uint8_t*)0x7fff001fedd2 = t313;
    *(uint8_t*)0x7fff001fedd1 = t314;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x180a9668d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t315;
    *(uint8_t*)0x7fff001fee1e = t316;
    *(uint8_t*)0x7fff001fee1d = t317;
    *(uint8_t*)0x7fff001fee1c = t318;
    *(uint8_t*)0x7fff001fee1b = t319;
    *(uint8_t*)0x7fff001fee1a = t320;
    *(uint8_t*)0x7fff001fee19 = t321;
    *(uint64_t*)0x7fff001fee18 = v2890;

    // 0x180a9669b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2816;

    // 0x180a9671d: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2949;

    // 0x180a96750: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3066;

    // 0x180a96774: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
    *(uint64_t*)0x7fff001fee20 = v3170;

    // 0x180a967b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a967c6: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3279;

    // 0x180a967ee: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3329;

    // 0x180a96802: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t329;
    *(uint8_t*)0x7fff001fedf6 = t330;
    *(uint8_t*)0x7fff001fedf5 = t331;
    *(uint8_t*)0x7fff001fedf4 = t332;
    *(uint8_t*)0x7fff001fedf3 = t333;
    *(uint8_t*)0x7fff001fedf2 = t334;
    *(uint8_t*)0x7fff001fedf1 = t335;
    *(uint64_t*)0x7fff001fedf0 = v3357;

    // 0x180a968a0: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3467;

    // 0x180a96900: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a96914: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3382;

    // 0x180a96938: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3726;

    // 0x180a96943: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x2e;
    *(uint8_t*)0x7fff001fecf6 = 0xbc;
    *(uint8_t*)0x7fff001fecf5 = 0x7c;
    *(uint8_t*)0x7fff001fecf4 = 0xd6;
    *(uint8_t*)0x7fff001fecf3 = 0xe0;
    *(uint8_t*)0x7fff001fecf2 = 0x19;
    *(uint8_t*)0x7fff001fecf1 = 0xfd;
    *(uint64_t*)0x7fff001fecf0 = v3751;

    // 0x180a96976: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x6a;
    *(uint8_t*)0x7fff001fecee = 0x9f;
    *(uint8_t*)0x7fff001feced = 0xc6;
    *(uint8_t*)0x7fff001fecec = 0x70;
    *(uint8_t*)0x7fff001feceb = 0x6e;
    *(uint8_t*)0x7fff001fecea = 0x9d;
    *(uint8_t*)0x7fff001fece9 = 0x77;
    *(uint64_t*)0x7fff001fece8 = v3813;

    // 0x180a9698d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x44;
    *(uint8_t*)0x7fff001fed1e = 0x23;
    *(uint8_t*)0x7fff001fed1d = 0xba;
    *(uint8_t*)0x7fff001fed1c = 0xa6;
    *(uint8_t*)0x7fff001fed1b = 0x8e;
    *(uint8_t*)0x7fff001fed1a = 0x84;
    *(uint8_t*)0x7fff001fed19 = 0x8a;
    *(uint64_t*)0x7fff001fed18 = v3828;

    // 0x180a969be: add ecx, r8d
    *(bytes<0>*)<sym> = t336;

    // 0x180a969d3: and r8d, esi
    *(bytes<0>*)<sym> = t337;

    // 0x180a969d6: sub ecx, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x180a969ed: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xf3;
    *(uint8_t*)0x7fff001fecfe = 0xac;
    *(uint8_t*)0x7fff001fecfd = 0x8b;
    *(uint8_t*)0x7fff001fecfc = 0xf5;
    *(uint8_t*)0x7fff001fecfb = 0x78;
    *(uint8_t*)0x7fff001fecfa = 0x3;
    *(uint8_t*)0x7fff001fecf9 = 0x6;
    *(uint64_t*)0x7fff001fecf8 = v3937;

    // 0x180a969f7: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xc;
    *(uint8_t*)0x7fff001fed0e = 0x53;
    *(uint8_t*)0x7fff001fed0d = 0x74;
    *(uint8_t*)0x7fff001fed0c = 0xa;
    *(uint8_t*)0x7fff001fed0b = 0x87;
    *(uint8_t*)0x7fff001fed0a = 0xfc;
    *(uint8_t*)0x7fff001fed09 = 0xf9;
    *(uint64_t*)0x7fff001fed08 = v3957;

    // 0x180a96a0b: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t339;
    *(uint8_t*)0x7fff001fedc6 = t340;
    *(uint8_t*)0x7fff001fedc5 = t341;
    *(uint8_t*)0x7fff001fedc4 = t342;
    *(uint8_t*)0x7fff001fedc3 = t343;
    *(uint8_t*)0x7fff001fedc2 = t344;
    *(uint8_t*)0x7fff001fedc1 = t345;
    *(uint64_t*)0x7fff001fedc0 = v3867;

    // 0x180a96a28: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4020;

    // 0x180a96a39: cmp r15, rbx
    *(bytes<0>*)<sym> = t346;

    // 0x180a96a3c: adc ecx, 0
    *(bytes<0>*)<sym> = t347;

    // 0x180a96a47: cmp r13, r15
    *(bytes<0>*)<sym> = t348;

    // 0x180a96a4a: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t349;
    *(uint8_t*)0x7fff001fed16 = t350;
    *(uint8_t*)0x7fff001fed15 = t351;
    *(uint8_t*)0x7fff001fed14 = t352;
    *(uint8_t*)0x7fff001fed13 = t353;
    *(uint8_t*)0x7fff001fed12 = t354;
    *(uint8_t*)0x7fff001fed11 = t355;
    *(uint64_t*)0x7fff001fed10 = v4069;

    // 0x180a96a83: sub r15d, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x180a96a86: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t357;
    *(uint8_t*)0x7fff001fed6e = t358;
    *(uint8_t*)0x7fff001fed6d = t359;
    *(uint8_t*)0x7fff001fed6c = t360;
    *(uint8_t*)0x7fff001fed6b = t361;
    *(uint8_t*)0x7fff001fed6a = t362;
    *(uint8_t*)0x7fff001fed69 = t363;
    *(uint64_t*)0x7fff001fed68 = v4161;

    // 0x180a96a9d: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4182;

    // 0x180a96aae: or r8d, r12d
    *(bytes<0>*)<sym> = t364;

    // 0x180a96ab1: cmp rax, r13
    *(bytes<0>*)<sym> = t365;

    // 0x180a96ab4: adc ecx, r12d
    *(bytes<0>*)<sym> = t366;

    // 0x180a96ab7: sub ecx, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x180a96abc: cmp rax, r9
    *(bytes<0>*)<sym> = t368;

    // 0x180a96abf: sbb ecx, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x180a96ad4: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t370;
    *(uint8_t*)0x7fff001fecde = t371;
    *(uint8_t*)0x7fff001fecdd = t372;
    *(uint8_t*)0x7fff001fecdc = t373;
    *(uint8_t*)0x7fff001fecdb = t374;
    *(uint8_t*)0x7fff001fecda = t375;
    *(uint8_t*)0x7fff001fecd9 = t376;
    *(uint64_t*)0x7fff001fecd8 = v4302;

    // 0x180a96ae5: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t377;
    *(uint8_t*)0x7fff001fed06 = t378;
    *(uint8_t*)0x7fff001fed05 = t379;
    *(uint8_t*)0x7fff001fed04 = t380;
    *(uint8_t*)0x7fff001fed03 = t381;
    *(uint8_t*)0x7fff001fed02 = t382;
    *(uint8_t*)0x7fff001fed01 = t383;
    *(uint64_t*)0x7fff001fed00 = v4325;

    // 0x180a96b04: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xda;
    *(uint8_t*)0x7fff001fedee = 0x2a;
    *(uint8_t*)0x7fff001feded = 0x64;
    *(uint8_t*)0x7fff001fedec = 0x7a;
    *(uint8_t*)0x7fff001fedeb = 0xef;
    *(uint8_t*)0x7fff001fedea = 0xfc;
    *(uint8_t*)0x7fff001fede9 = 0xd4;
    *(uint64_t*)0x7fff001fede8 = v4364;

    // 0x180a96b0c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t384;
    *(uint8_t*)0x7fff001fedde = t385;
    *(uint8_t*)0x7fff001feddd = t386;
    *(uint8_t*)0x7fff001feddc = t387;
    *(uint8_t*)0x7fff001feddb = t388;
    *(uint8_t*)0x7fff001fedda = t389;
    *(uint8_t*)0x7fff001fedd9 = t390;
    *(uint64_t*)0x7fff001fedd8 = v4377;

    // 0x180a96b14: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t391;
    *(uint8_t*)0x7fff001fed76 = t392;
    *(uint8_t*)0x7fff001fed75 = t393;
    *(uint8_t*)0x7fff001fed74 = t394;
    *(uint8_t*)0x7fff001fed73 = t395;
    *(uint8_t*)0x7fff001fed72 = t396;
    *(uint8_t*)0x7fff001fed71 = t397;
    *(uint64_t*)0x7fff001fed70 = v4390;

    // 0x180a96b1f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v4403;

    // 0x180a96b2a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t398;
    *(uint8_t*)0x7fff001fed26 = t399;
    *(uint8_t*)0x7fff001fed25 = t400;
    *(uint8_t*)0x7fff001fed24 = t401;
    *(uint8_t*)0x7fff001fed23 = t402;
    *(uint8_t*)0x7fff001fed22 = t403;
    *(uint8_t*)0x7fff001fed21 = t404;
    *(uint64_t*)0x7fff001fed20 = v4416;

    // 0x180a96b38: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t405;
    *(uint8_t*)0x7fff001fed66 = t406;
    *(uint8_t*)0x7fff001fed65 = t407;
    *(uint8_t*)0x7fff001fed64 = t408;
    *(uint8_t*)0x7fff001fed63 = t409;
    *(uint8_t*)0x7fff001fed62 = t410;
    *(uint8_t*)0x7fff001fed61 = t411;
    *(uint64_t*)0x7fff001fed60 = v4429;

    // 0x180a96b46: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4442;

    // 0x180a96b54: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t412;
    *(uint8_t*)0x7fff001fecce = t413;
    *(uint8_t*)0x7fff001feccd = t414;
    *(uint8_t*)0x7fff001feccc = t415;
    *(uint8_t*)0x7fff001feccb = t416;
    *(uint8_t*)0x7fff001fecca = t417;
    *(uint8_t*)0x7fff001fecc9 = t418;
    *(uint64_t*)0x7fff001fecc8 = v4455;

    // 0x180a96b62: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t419;
    *(uint8_t*)0x7fff001fed5e = t420;
    *(uint8_t*)0x7fff001fed5d = t421;
    *(uint8_t*)0x7fff001fed5c = t422;
    *(uint8_t*)0x7fff001fed5b = t423;
    *(uint8_t*)0x7fff001fed5a = t424;
    *(uint8_t*)0x7fff001fed59 = t425;
    *(uint64_t*)0x7fff001fed58 = v4468;

    // 0x180a96b70: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4481;

    // 0x180a96b7d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4496;

    // 0x180a96b8a: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4516;

    // 0x180a96ba1: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4536;

    // 0x180a96be6: cmp r11, r8
    *(bytes<0>*)<sym> = 0xe435f006a8812032;

    // 0x180a96c1e: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v4659;

    // 0x180a96c63: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4776;

    // 0x180a96c75: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4791;

    // 0x180a96ccf: mov qword ptr [rdx + rax], r9
    *(uint64_t*)0x7fff001fecb0 = v4791;

    // 0x180a96d01: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v4622;

    // 0x180a96d33: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fecb7 = t433;
    *(uint8_t*)0x7fff001fecb6 = t434;
    *(uint8_t*)0x7fff001fecb5 = t435;
    *(uint8_t*)0x7fff001fecb4 = t436;
    *(uint8_t*)0x7fff001fecb3 = t437;
    *(uint8_t*)0x7fff001fecb2 = t438;
    *(uint8_t*)0x7fff001fecb1 = t439;
    *(uint64_t*)0x7fff001fecb0 = v5005;

    // 0x180a96dc9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t440;
    *(uint8_t*)0x7fff001fee26 = t441;
    *(uint8_t*)0x7fff001fee25 = t442;
    *(uint8_t*)0x7fff001fee24 = t443;
    *(uint8_t*)0x7fff001fee23 = t444;
    *(uint8_t*)0x7fff001fee22 = t445;
    *(uint8_t*)0x7fff001fee21 = t446;
    *(uint64_t*)0x7fff001fee20 = v5171;

    // 0x180a96ed1: mov eax, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x180a96ee8: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t448;
    *(uint8_t*)0x7fff001fed86 = t449;
    *(uint8_t*)0x7fff001fed85 = t450;
    *(uint8_t*)0x7fff001fed84 = t451;
    *(uint8_t*)0x7fff001fed83 = t452;
    *(uint8_t*)0x7fff001fed82 = t453;
    *(uint8_t*)0x7fff001fed81 = t454;
    *(uint64_t*)0x7fff001fed80 = v5514;

    // 0x180a96ef7: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5534;

    // 0x180a96f21: cmp rdi, rcx
    *(bytes<0>*)<sym> = v5568;

    // 0x180a96f32: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t448;
    *(uint8_t*)0x7fff001fecb6 = t449;
    *(uint8_t*)0x7fff001fecb5 = t450;
    *(uint8_t*)0x7fff001fecb4 = t451;
    *(uint8_t*)0x7fff001fecb3 = t452;
    *(uint8_t*)0x7fff001fecb2 = t453;
    *(uint8_t*)0x7fff001fecb1 = t454;
    *(uint64_t*)0x7fff001fecb0 = v5514;

    // 0x180a96f3d: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x1b;
    *(uint64_t*)0x7fff001fedf0 = v5618;

    // 0x180a96f4e: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t455;
    *(uint8_t*)0x7fff001feda6 = t456;
    *(uint8_t*)0x7fff001feda5 = t457;
    *(uint8_t*)0x7fff001feda4 = t458;
    *(uint8_t*)0x7fff001feda3 = t459;
    *(uint8_t*)0x7fff001feda2 = t460;
    *(uint8_t*)0x7fff001feda1 = t461;
    *(uint64_t*)0x7fff001feda0 = v5650;

    // 0x180a9714b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2a376aa9f5ff2d62;

    // 0x180a9715a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6254;

    // 0x180a9718c: mov dword ptr [r15 + r13], r12d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180a97193: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6318;

    // 0x180a971a1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x5e;
    *(uint8_t*)0x7fff001fed96 = 0xe2;
    *(uint8_t*)0x7fff001fed95 = 0x41;
    *(uint8_t*)0x7fff001fed94 = 0x93;
    *(uint8_t*)0x7fff001fed93 = 0xac;
    *(uint8_t*)0x7fff001fed92 = 0xf4;
    *(uint8_t*)0x7fff001fed91 = 0xbc;
    *(uint64_t*)0x7fff001fed90 = v6347;

    // 0x180a972b4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6662;

    // 0x180a9730a: mov qword ptr [rcx + r9], r15
    *(uint8_t*)0x7fff001fecb7 = t462;
    *(uint8_t*)0x7fff001fecb6 = t463;
    *(uint8_t*)0x7fff001fecb5 = t464;
    *(uint8_t*)0x7fff001fecb4 = t465;
    *(uint8_t*)0x7fff001fecb3 = t466;
    *(uint8_t*)0x7fff001fecb2 = t467;
    *(uint8_t*)0x7fff001fecb1 = t468;
    *(uint64_t*)0x7fff001fecb0 = v6747;

    // 0x180a973dd: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t469;
    *(uint8_t*)0x7fff001fed36 = t470;
    *(uint8_t*)0x7fff001fed35 = t471;
    *(uint8_t*)0x7fff001fed34 = t472;
    *(uint8_t*)0x7fff001fed33 = t473;
    *(uint8_t*)0x7fff001fed32 = t474;
    *(uint8_t*)0x7fff001fed31 = t475;
    *(uint64_t*)0x7fff001fed30 = v6988;

    // 0x180a973f8: movzx eax, al
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x180a97401: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7018;

    // 0x180a97435: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x7d;
    *(uint8_t*)0x7fff001feda6 = 0x9;
    *(uint8_t*)0x7fff001feda5 = 0x6;
    *(uint8_t*)0x7fff001feda4 = 0x10;
    *(uint8_t*)0x7fff001feda3 = 0xe1;
    *(uint8_t*)0x7fff001feda2 = 0xee;
    *(uint8_t*)0x7fff001feda1 = 0x1a;
    *(uint64_t*)0x7fff001feda0 = v7089;

    // 0x180a97506: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t478;
    *(uint8_t*)0x7fff001fed3e = t479;
    *(uint8_t*)0x7fff001fed3d = t480;
    *(uint8_t*)0x7fff001fed3c = t481;
    *(uint8_t*)0x7fff001fed3b = t482;
    *(uint8_t*)0x7fff001fed3a = t483;
    *(uint8_t*)0x7fff001fed39 = t484;
    *(uint64_t*)0x7fff001fed38 = v7003;

    // 0x180a9752b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t485;
    *(uint8_t*)0x7fff001fedae = t486;
    *(uint8_t*)0x7fff001fedad = t487;
    *(uint8_t*)0x7fff001fedac = t488;
    *(uint8_t*)0x7fff001fedab = t489;
    *(uint8_t*)0x7fff001fedaa = t490;
    *(uint8_t*)0x7fff001feda9 = t491;
    *(uint64_t*)0x7fff001feda8 = v7373;

    // 0x180a97561: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7440;

    // 0x180a97587: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7482;

    // 0x180a97634: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xae;
    *(uint8_t*)0x7fff001fed7e = 0x55;
    *(uint8_t*)0x7fff001fed7d = 0x81;
    *(uint8_t*)0x7fff001fed7c = 0x22;
    *(uint8_t*)0x7fff001fed7b = 0xfc;
    *(uint8_t*)0x7fff001fed7a = 0x52;
    *(uint8_t*)0x7fff001fed79 = 0x7a;
    *(uint64_t*)0x7fff001fed78 = v7704;

    // 0x180a97668: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7768;

    // 0x180a97672: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7513;

    // 0x180a9767d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t492;
    *(uint8_t*)0x7fff001fee16 = t493;
    *(uint8_t*)0x7fff001fee15 = t494;
    *(uint8_t*)0x7fff001fee14 = t495;
    *(uint8_t*)0x7fff001fee13 = t496;
    *(uint8_t*)0x7fff001fee12 = t497;
    *(uint8_t*)0x7fff001fee11 = t498;
    *(uint64_t*)0x7fff001fee10 = v7813;

    // 0x180a976e5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t499;
    *(uint8_t*)0x7fff001fed76 = t500;
    *(uint8_t*)0x7fff001fed75 = t501;
    *(uint8_t*)0x7fff001fed74 = t502;
    *(uint8_t*)0x7fff001fed73 = t503;
    *(uint8_t*)0x7fff001fed72 = t504;
    *(uint8_t*)0x7fff001fed71 = t505;
    *(uint64_t*)0x7fff001fed70 = v7945;

    // 0x180a977ed: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t506;
    *(uint8_t*)0x7fff001fed6e = t507;
    *(uint8_t*)0x7fff001fed6d = t508;
    *(uint8_t*)0x7fff001fed6c = t509;
    *(uint8_t*)0x7fff001fed6b = t510;
    *(uint8_t*)0x7fff001fed6a = t511;
    *(uint8_t*)0x7fff001fed69 = t512;
    *(uint64_t*)0x7fff001fed68 = v8278;

    // 0x180a9783e: add qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t513;
    *(uint8_t*)0x7fff001fee16 = t514;
    *(uint8_t*)0x7fff001fee15 = t515;
    *(uint8_t*)0x7fff001fee14 = t516;
    *(uint8_t*)0x7fff001fee13 = t517;
    *(uint8_t*)0x7fff001fee12 = t518;
    *(uint8_t*)0x7fff001fee11 = t519;
    *(uint64_t*)0x7fff001fee10 = t202;

    // 0x180a9785d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a97866: cmp rcx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a978ce: cmp qword ptr [rbp - 0x88], 0
    *(bytes<0>*)<sym> = v7373;

    // 0x180a978e0: and r13d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x180a978f7: and r8d, r13d
    *(bytes<0>*)<sym> = t521;

    // 0x180a97904: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8542;

    // 0x180a97912: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t522;
    *(uint8_t*)0x7fff001fed66 = t523;
    *(uint8_t*)0x7fff001fed65 = t524;
    *(uint8_t*)0x7fff001fed64 = t525;
    *(uint8_t*)0x7fff001fed63 = t526;
    *(uint8_t*)0x7fff001fed62 = t527;
    *(uint8_t*)0x7fff001fed61 = t528;
    *(uint64_t*)0x7fff001fed60 = v8675;

    // 0x180a9792d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t529;
    *(uint8_t*)0x7fff001fed5e = t530;
    *(uint8_t*)0x7fff001fed5d = t531;
    *(uint8_t*)0x7fff001fed5c = t532;
    *(uint8_t*)0x7fff001fed5b = t533;
    *(uint8_t*)0x7fff001fed5a = t534;
    *(uint8_t*)0x7fff001fed59 = t535;
    *(uint64_t*)0x7fff001fed58 = v8716;

    // 0x180a97942: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t536;
    *(uint8_t*)0x7fff001fedc6 = t537;
    *(uint8_t*)0x7fff001fedc5 = t538;
    *(uint8_t*)0x7fff001fedc4 = t539;
    *(uint8_t*)0x7fff001fedc3 = t540;
    *(uint8_t*)0x7fff001fedc2 = t541;
    *(uint8_t*)0x7fff001fedc1 = t542;
    *(uint64_t*)0x7fff001fedc0 = v8749;

    // 0x180a979bb: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x28;

    // 0x180a979d3: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a979e4: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = 0xae;
    *(uint8_t*)0x7fff001fee46 = 0x55;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0x22;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x52;
    *(uint8_t*)0x7fff001fee41 = 0x7a;
    *(uint64_t*)0x7fff001fee40 = v8972;

    // 0x180a979eb: mov qword ptr [rcx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t543;
    *(uint8_t*)0x7fff001fee4e = t544;
    *(uint8_t*)0x7fff001fee4d = t545;
    *(uint8_t*)0x7fff001fee4c = t546;
    *(uint8_t*)0x7fff001fee4b = t547;
    *(uint8_t*)0x7fff001fee4a = t548;
    *(uint8_t*)0x7fff001fee49 = t549;
    *(uint64_t*)0x7fff001fee48 = v8985;

    // 0x180a979f6: mov qword ptr [rcx + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t550;
    *(uint8_t*)0x7fff001fee7e = t551;
    *(uint8_t*)0x7fff001fee7d = t552;
    *(uint8_t*)0x7fff001fee7c = t553;
    *(uint8_t*)0x7fff001fee7b = t554;
    *(uint8_t*)0x7fff001fee7a = t555;
    *(uint8_t*)0x7fff001fee79 = t556;
    *(uint64_t*)0x7fff001fee78 = v8998;

    // 0x180a97a01: mov qword ptr [rcx + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t557;
    *(uint8_t*)0x7fff001feebe = t558;
    *(uint8_t*)0x7fff001feebd = t559;
    *(uint8_t*)0x7fff001feebc = t560;
    *(uint8_t*)0x7fff001feebb = t561;
    *(uint8_t*)0x7fff001feeba = t562;
    *(uint8_t*)0x7fff001feeb9 = t563;
    *(uint64_t*)0x7fff001feeb8 = v9011;

    // 0x180a97a05: mov qword ptr [rcx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t564;
    *(uint8_t*)0x7fff001feec6 = t565;
    *(uint8_t*)0x7fff001feec5 = t566;
    *(uint8_t*)0x7fff001feec4 = t567;
    *(uint8_t*)0x7fff001feec3 = t568;
    *(uint8_t*)0x7fff001feec2 = t569;
    *(uint8_t*)0x7fff001feec1 = t570;
    *(uint64_t*)0x7fff001feec0 = v8548;

    // 0x180a97a13: mov qword ptr [rcx + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t571;
    *(uint8_t*)0x7fff001feee6 = t572;
    *(uint8_t*)0x7fff001feee5 = t573;
    *(uint8_t*)0x7fff001feee4 = t574;
    *(uint8_t*)0x7fff001feee3 = t575;
    *(uint8_t*)0x7fff001feee2 = t576;
    *(uint8_t*)0x7fff001feee1 = t577;
    *(uint64_t*)0x7fff001feee0 = v9035;

    // 0x180a97a1a: mov qword ptr [rcx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t578;
    *(uint8_t*)0x7fff001fef0e = t579;
    *(uint8_t*)0x7fff001fef0d = t580;
    *(uint8_t*)0x7fff001fef0c = t581;
    *(uint8_t*)0x7fff001fef0b = t582;
    *(uint8_t*)0x7fff001fef0a = t583;
    *(uint8_t*)0x7fff001fef09 = t584;
    *(uint64_t*)0x7fff001fef08 = v8694;

    // 0x180a97a28: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t585;
    *(uint8_t*)0x7fff001fef36 = t586;
    *(uint8_t*)0x7fff001fef35 = t587;
    *(uint8_t*)0x7fff001fef34 = t588;
    *(uint8_t*)0x7fff001fef33 = t589;
    *(uint8_t*)0x7fff001fef32 = t590;
    *(uint8_t*)0x7fff001fef31 = t591;
    *(uint64_t*)0x7fff001fef30 = v9059;

    // 0x180a97a33: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
    *(uint64_t*)0x7fff001fef60 = v9072;

    // 0x180a97a3e: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
    *(uint64_t*)0x7fff001fefb0 = v8846;

    // 0x180a97ae6: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9288;

    // 0x180a97b1b: mov qword ptr [r11 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9349;

    // 0x180a97b2c: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9368;

    // 0x180a97b47: mov qword ptr [r11 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v9391;

    // 0x180396c5d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x180396c62;

    // 0x180396c6a: call 0x18019b1dd
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x180396c6f;

    // 0x18019b1dd: push r15
    *(uint8_t*)0x7fff001feff7 = t606;
    *(uint8_t*)0x7fff001feff6 = t607;
    *(uint8_t*)0x7fff001feff5 = t608;
    *(uint8_t*)0x7fff001feff4 = t609;
    *(uint8_t*)0x7fff001feff3 = t610;
    *(uint8_t*)0x7fff001feff2 = t611;
    *(uint8_t*)0x7fff001feff1 = t612;
    *(uint64_t*)0x7fff001feff0 = v9664;

    // 0x18019b1df: push r14
    *(uint8_t*)0x7fff001fefef = t613;
    *(uint8_t*)0x7fff001fefee = t614;
    *(uint8_t*)0x7fff001fefed = t615;
    *(uint8_t*)0x7fff001fefec = t616;
    *(uint8_t*)0x7fff001fefeb = t617;
    *(uint8_t*)0x7fff001fefea = t618;
    *(uint8_t*)0x7fff001fefe9 = t619;
    *(uint64_t*)0x7fff001fefe8 = v9668;

    // 0x18019b1e1: push rsi
    *(uint8_t*)0x7fff001fefe7 = t620;
    *(uint8_t*)0x7fff001fefe6 = t621;
    *(uint8_t*)0x7fff001fefe5 = t622;
    *(uint8_t*)0x7fff001fefe4 = t623;
    *(uint8_t*)0x7fff001fefe3 = t624;
    *(uint8_t*)0x7fff001fefe2 = t625;
    *(uint8_t*)0x7fff001fefe1 = t626;
    *(uint64_t*)0x7fff001fefe0 = v9684;

    // 0x18019b1e2: push rdi
    *(uint8_t*)0x7fff001fefdf = t627;
    *(uint8_t*)0x7fff001fefde = t628;
    *(uint8_t*)0x7fff001fefdd = t629;
    *(uint8_t*)0x7fff001fefdc = t630;
    *(uint8_t*)0x7fff001fefdb = t631;
    *(uint8_t*)0x7fff001fefda = t632;
    *(uint8_t*)0x7fff001fefd9 = t633;
    *(uint64_t*)0x7fff001fefd8 = v9642;

    // 0x18019b1e3: push rbx
    *(uint8_t*)0x7fff001fefd7 = t634;
    *(uint8_t*)0x7fff001fefd6 = t635;
    *(uint8_t*)0x7fff001fefd5 = t636;
    *(uint8_t*)0x7fff001fefd4 = t637;
    *(uint8_t*)0x7fff001fefd3 = t638;
    *(uint8_t*)0x7fff001fefd2 = t639;
    *(uint8_t*)0x7fff001fefd1 = t640;
    *(uint64_t*)0x7fff001fefd0 = v9676;

    // 0x18019b214: mov esi, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x18019b2ab: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xb2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019b2ae;

    // 0x98113944919c8d76: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t642;
    *(uint8_t*)0x76d137257b30a9f0 = t642;

    // 0x98113944919c8d78: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t643;
    *(uint8_t*)0x76d137257b30a9f0 = t643;

    // 0x98113944919c8d7a: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t644;
    *(uint8_t*)0x76d137257b30a9f0 = t644;

    // 0x98113944919c8d7c: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t645;
    *(uint8_t*)0x76d137257b30a9f0 = t645;

    // 0x98113944919c8d7e: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t646;
    *(uint8_t*)0x76d137257b30a9f0 = t646;

    // 0x98113944919c8d80: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t647;
    *(uint8_t*)0x76d137257b30a9f0 = t647;

    // 0x98113944919c8d82: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t648;
    *(uint8_t*)0x76d137257b30a9f0 = t648;

    // 0x98113944919c8d84: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t649;
    *(uint8_t*)0x76d137257b30a9f0 = t649;

    // 0x98113944919c8d86: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t650;
    *(uint8_t*)0x76d137257b30a9f0 = t650;

    // 0x98113944919c8d88: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t651;
    *(uint8_t*)0x76d137257b30a9f0 = t651;

    // 0x98113944919c8d8a: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t652;
    *(uint8_t*)0x76d137257b30a9f0 = t652;

    // 0x98113944919c8d8c: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t653;
    *(uint8_t*)0x76d137257b30a9f0 = t653;

    // 0x98113944919c8d8e: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t654;
    *(uint8_t*)0x76d137257b30a9f0 = t654;

    // 0x98113944919c8d90: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t655;
    *(uint8_t*)0x76d137257b30a9f0 = t655;

    // 0x98113944919c8d92: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t656;
    *(uint8_t*)0x76d137257b30a9f0 = t656;

    // 0x98113944919c8d94: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t657;
    *(uint8_t*)0x76d137257b30a9f0 = t657;

    // 0x98113944919c8d96: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t658;
    *(uint8_t*)0x76d137257b30a9f0 = t658;

    // 0x98113944919c8d98: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t659;
    *(uint8_t*)0x76d137257b30a9f0 = t659;

    // 0x98113944919c8d9a: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t660;
    *(uint8_t*)0x76d137257b30a9f0 = t660;

    // 0x98113944919c8d9c: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t661;
    *(uint8_t*)0x76d137257b30a9f0 = t661;

    // 0x98113944919c8d9e: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t662;
    *(uint8_t*)0x76d137257b30a9f0 = t662;

    // 0x98113944919c8da0: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t663;
    *(uint8_t*)0x76d137257b30a9f0 = t663;

    // 0x98113944919c8da2: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t664;
    *(uint8_t*)0x76d137257b30a9f0 = t664;

    // 0x98113944919c8da4: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t665;
    *(uint8_t*)0x76d137257b30a9f0 = t665;

    // 0x98113944919c8da6: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t666;
    *(uint8_t*)0x76d137257b30a9f0 = t666;

    // 0x98113944919c8da8: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t667;
    *(uint8_t*)0x76d137257b30a9f0 = t667;

    // 0x98113944919c8daa: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t668;
    *(uint8_t*)0x76d137257b30a9f0 = t668;

    // 0x98113944919c8dac: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t669;
    *(uint8_t*)0x76d137257b30a9f0 = t669;

    // 0x98113944919c8dae: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t670;
    *(uint8_t*)0x76d137257b30a9f0 = t670;

    // 0x98113944919c8db0: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t671;
    *(uint8_t*)0x76d137257b30a9f0 = t671;

    // 0x98113944919c8db2: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t672;
    *(uint8_t*)0x76d137257b30a9f0 = t672;

    // 0x98113944919c8db4: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t673;
    *(uint8_t*)0x76d137257b30a9f0 = t673;

    // 0x98113944919c8db6: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t674;
    *(uint8_t*)0x76d137257b30a9f0 = t674;

    // 0x98113944919c8db8: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t675;
    *(uint8_t*)0x76d137257b30a9f0 = t675;

    // 0x98113944919c8dba: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t676;
    *(uint8_t*)0x76d137257b30a9f0 = t676;

    // 0x98113944919c8dbc: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t677;
    *(uint8_t*)0x76d137257b30a9f0 = t677;

    // 0x98113944919c8dbe: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t678;
    *(uint8_t*)0x76d137257b30a9f0 = t678;

    // 0x98113944919c8dc0: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t679;
    *(uint8_t*)0x76d137257b30a9f0 = t679;

    // 0x98113944919c8dc2: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t680;
    *(uint8_t*)0x76d137257b30a9f0 = t680;

    // 0x98113944919c8dc4: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t681;
    *(uint8_t*)0x76d137257b30a9f0 = t681;

    // 0x98113944919c8dc6: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t682;
    *(uint8_t*)0x76d137257b30a9f0 = t682;

    // 0x98113944919c8dc8: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t683;
    *(uint8_t*)0x76d137257b30a9f0 = t683;

    // 0x98113944919c8dca: add byte ptr [rax], al
    *(uint8_t*)0x76d137257b30a9f0 = t684;
    *(uint8_t*)0x76d137257b30a9f0 = t684;
```
