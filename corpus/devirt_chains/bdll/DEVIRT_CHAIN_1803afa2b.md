# Devirtualized pseudocode — chain bdll_1803afa2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803afa2b` |
| seed | `0xee9b76932e0ad686` |
| insns_emulated | `3355` |
| expected_insns | `824` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681997` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 830 |
| raw mem_writes | 6056 |
| stmts after lifting | 2174 |
| constant-only writes before fold | 1118 |
| constant-only writes after fold  | 1118 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681999
```

## CSE common sub-expressions

```
    t1 = (v2792 + v2912)
    t2 = (v2920 - v2805)
    t3 = (v3653 ^ v3651)
    t4 = (v3655 * v3651)
    t5 = (v3666 >> 0x3c)
    t6 = (v3675 >> 0x20)
    t7 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
    t8 = (v3684 ^ v3662)
    t9 = (v3700 ^ v3698)
   t10 = (v3702 * v3698)
   t11 = (v3713 >> 0x3c)
   t12 = (v3722 >> 0x20)
   t13 = (v3724 >> (zext<64>(extract<7:0>(v3715)) & 0x3f))
   t14 = (v3691 * v3651)
   t15 = (v3731 ^ v3709)
   t16 = (v3742 * v3698)
   t17 = (v3749 ^ v3738)
   t18 = (v3762 ^ v3760)
   t19 = (v3764 * v3760)
   t20 = (v3775 >> 0x3c)
   t21 = (v3784 >> 0x20)
   t22 = (v3786 >> (zext<64>(extract<7:0>(v3777)) & 0x3f))
   t23 = (v3800 ^ v3753)
   t24 = (v3793 ^ v3771)
   t25 = (v3820 * v3760)
   t26 = (v3827 ^ v3738)
   t27 = (v3838 ^ v3831)
   t28 = (v3802 | v3840)
   t29 = concat(0x0, ((v3901 == 1) ? 0x1 : 0x0))
   t30 = (v3907 ^ v3905)
   t31 = (v3920 * v3905)
   t32 = (v3931 >> 0x3c)
   t33 = (v3940 >> 0x20)
   t34 = (v3942 >> (zext<64>(extract<7:0>(v3933)) & 0x3f))
   t35 = (v3949 ^ v3927)
   t36 = (v3956 * v3905)
   t37 = (v3963 ^ v3738)
   t38 = (v3981 ^ v3974)
   t39 = concat(0x0, ((v3995 == 1) ? 0x1 : 0x0))
   t40 = (v3104 ^ v4012)
   t41 = (v4014 * v4012)
   t42 = (v4025 >> 0x3c)
   t43 = (v4034 >> 0x20)
   t44 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t45 = (v4043 ^ v4021)
   t46 = (v4070 * v4012)
   t47 = (v4077 ^ v3738)
   t48 = (v4117 + v4109)
   t49 = (v5105 - v5107)
   t50 = (v5221 * v3052)
   t51 = zext<?>(v5227)
   t52 = zext<?>(v5230)
   t53 = zext<?>(v5238)
   t54 = zext<?>(v5241)
   t55 = zext<?>(v5250)
   t56 = zext<?>(v5255)
   t57 = zext<?>(v5264)
   t58 = zext<?>(v5269)
   t59 = zext<?>(v5279)
   t60 = zext<?>(v5289)
   t61 = zext<?>(v5300)
   t62 = zext<?>(v5303)
   t63 = zext<?>(v5311)
   t64 = zext<?>(v5319)
   t65 = zext<?>(v5327)
   t66 = zext<?>(v5335)
   t67 = zext<?>(v5343)
   t68 = (v5103 >> 0x1a)
   t69 = (v5369 >> 0x1a)
   t70 = zext<?>(v5378)
   t71 = zext<?>(v5381)
   t72 = zext<?>(v5396)
   t73 = zext<?>(v5399)
   t74 = concat(0x0, (((~(v5416) & ~(v5420)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5424)
   t76 = zext<?>(v5427)
   t77 = zext<?>(v5438)
   t78 = zext<?>(v5453)
   t79 = concat(0x0, (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((~(v5499) & ~(v5503)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5514)
   t82 = zext<?>(v5525)
   t83 = concat(0x0, (((~(v5549) & ~(v5553)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5557)
   t85 = zext<?>(v5566)
   t86 = zext<?>(v5574)
   t87 = zext<?>(v5583)
   t88 = zext<?>(v5588)
   t89 = zext<?>(v5596)
   t90 = concat(0x0, (((~(v5615) & ~(v5619)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5623)
   t92 = zext<?>(v5632)
   t93 = zext<?>(v5641)
   t94 = (v5633 << 0x1a)
   t95 = (v5611 | v5649)
   t96 = (v5674 >> 0x34)
   t97 = (v5694 >> 0x34)
   t98 = zext<?>(v5703)
   t99 = zext<?>(v5706)
  t100 = concat(0x0, (((~(v5732) & ~(v5736)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5740)
  t102 = concat(0x0, ((v5761 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5765)
  t104 = zext<?>(v5773)
  t105 = concat(0x0, (((~(v5790) & ~(v5794)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v5798)
  t107 = zext<?>(v5801)
  t108 = zext<?>(v5810)
  t109 = concat(0x0, ((v5831 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5835)
  t111 = zext<?>(v5843)
  t112 = concat(0x0, ((v5863 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v5867)
  t114 = concat(0x0, (((~(v5884) & ~(v5888)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5892)
  t116 = concat(0x0, (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, ((v5946 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5950)
  t119 = zext<?>(v5958)
  t120 = zext<?>(v5966)
  t121 = zext<?>(v5975)
  t122 = zext<?>(v5984)
  t123 = zext<?>(v5993)
  t124 = zext<?>(v6002)
  t125 = zext<?>(v6011)
  t126 = (v6020 & v5656)
  t127 = (v6012 << 0x34)
  t128 = (v6038 + v6029)
  t129 = (v6109 - v6111)
  t130 = (v5223 + v6113)
  t131 = (v6113 + v3052)
  t132 = (v6121 - v6141)
  t133 = (v6129 - v6141)
  t134 = (v6141 + v6111)
  t135 = (v6192 + v6184)
  t136 = (v6214 * v6216)
  t137 = (v6222 + v6218)
  t138 = (v6268 * v6216)
  t139 = (v6274 + v6270)
  t140 = (v6276 + v6264)
  t141 = (v6292 - v6294)
  t142 = (v6318 | v3802)
  t143 = (v6327 - v6216)
  t144 = concat(extract<63:8>(v6308), 0x1)
  t145 = (v6320 | v3840)
  t146 = concat(extract<63:8>(v6206), ((v6351 == 0) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v6206), (((v6351 == 0) ? 0x1 : 0x0) | 0x1))
  t148 = concat(extract<63:8>(v6206), ((((v6351 == 0) ? 0x1 : 0x0) | 0x1) & 0x3b))
  t149 = zext<?>(v6442)
  t150 = (v6445 * v6329)
  t151 = (v6452 + v6216)
  t152 = (v6800 + v4081)
  t153 = (v7203 * v7201)
  t154 = (v7209 >> 0x20)
  t155 = (v7218 >> 0x3c)
  t156 = (v7211 >> (zext<64>(extract<7:0>(v7220)) & 0x3f))
  t157 = (v7205 ^ v7227)
  t158 = (v7265 * v7201)
  t159 = (v7272 ^ v7039)
  t160 = (v7327 * v7276)
  t161 = (v7333 ^ v7329)
  t162 = zext<?>(v7355)
  t163 = (v7365 * v7276)
  t164 = (v7371 ^ v7367)
  t165 = (((~(v7420) & ~(v7424)) == 1) ? v7373 : v7416)
  t166 = (v7428 * v7276)
  t167 = (v7434 ^ v7039)
  t168 = (v7447 ^ v7430)
  t169 = (v7461 * v7276)
  t170 = (v7467 - v7463)
  t171 = extract<63:56>(v2059)
  t172 = extract<55:48>(v2059)
  t173 = extract<47:40>(v2059)
  t174 = extract<39:32>(v2059)
  t175 = extract<31:24>(v2059)
  t176 = extract<23:16>(v2059)
  t177 = extract<15:8>(v2059)
  t178 = extract<63:56>(v2050)
  t179 = extract<55:48>(v2050)
  t180 = extract<47:40>(v2050)
  t181 = extract<39:32>(v2050)
  t182 = extract<31:24>(v2050)
  t183 = extract<23:16>(v2050)
  t184 = extract<15:8>(v2050)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2049)
  t200 = extract<55:48>(v2049)
  t201 = extract<47:40>(v2049)
  t202 = extract<39:32>(v2049)
  t203 = extract<31:24>(v2049)
  t204 = extract<23:16>(v2049)
  t205 = extract<15:8>(v2049)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2247)
  t228 = extract<55:48>(v2247)
  t229 = extract<47:40>(v2247)
  t230 = extract<39:32>(v2247)
  t231 = extract<31:24>(v2247)
  t232 = extract<23:16>(v2247)
  t233 = extract<15:8>(v2247)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2792)
  t256 = extract<55:48>(v2792)
  t257 = extract<47:40>(v2792)
  t258 = extract<39:32>(v2792)
  t259 = extract<31:24>(v2792)
  t260 = extract<23:16>(v2792)
  t261 = extract<15:8>(v2792)
  t262 = extract<63:56>(v3013)
  t263 = extract<55:48>(v3013)
  t264 = extract<47:40>(v3013)
  t265 = extract<39:32>(v3013)
  t266 = extract<31:24>(v3013)
  t267 = extract<23:16>(v3013)
  t268 = extract<15:8>(v3013)
  t269 = extract<63:56>(v3039)
  t270 = extract<55:48>(v3039)
  t271 = extract<47:40>(v3039)
  t272 = extract<39:32>(v3039)
  t273 = extract<31:24>(v3039)
  t274 = extract<23:16>(v3039)
  t275 = extract<15:8>(v3039)
  t276 = extract<63:56>(v3052)
  t277 = extract<55:48>(v3052)
  t278 = extract<47:40>(v3052)
  t279 = extract<39:32>(v3052)
  t280 = extract<31:24>(v3052)
  t281 = extract<23:16>(v3052)
  t282 = extract<15:8>(v3052)
  t283 = extract<63:56>(v3065)
  t284 = extract<55:48>(v3065)
  t285 = extract<47:40>(v3065)
  t286 = extract<39:32>(v3065)
  t287 = extract<31:24>(v3065)
  t288 = extract<23:16>(v3065)
  t289 = extract<15:8>(v3065)
  t290 = extract<63:56>(v3078)
  t291 = extract<55:48>(v3078)
  t292 = extract<47:40>(v3078)
  t293 = extract<39:32>(v3078)
  t294 = extract<31:24>(v3078)
  t295 = extract<23:16>(v3078)
  t296 = extract<15:8>(v3078)
  t297 = extract<63:56>(v3091)
  t298 = extract<55:48>(v3091)
  t299 = extract<47:40>(v3091)
  t300 = extract<39:32>(v3091)
  t301 = extract<31:24>(v3091)
  t302 = extract<23:16>(v3091)
  t303 = extract<15:8>(v3091)
  t304 = extract<63:56>(v3106)
  t305 = extract<55:48>(v3106)
  t306 = extract<47:40>(v3106)
  t307 = extract<39:32>(v3106)
  t308 = extract<31:24>(v3106)
  t309 = extract<23:16>(v3106)
  t310 = extract<15:8>(v3106)
  t311 = extract<63:56>(v3802)
  t312 = extract<55:48>(v3802)
  t313 = extract<47:40>(v3802)
  t314 = extract<39:32>(v3802)
  t315 = extract<31:24>(v3802)
  t316 = extract<23:16>(v3802)
  t317 = extract<15:8>(v3802)
  t318 = extract<63:56>(v3840)
  t319 = extract<55:48>(v3840)
  t320 = extract<47:40>(v3840)
  t321 = extract<39:32>(v3840)
  t322 = extract<31:24>(v3840)
  t323 = extract<23:16>(v3840)
  t324 = extract<15:8>(v3840)
  t325 = extract<63:56>(v3104)
  t326 = extract<55:48>(v3104)
  t327 = extract<47:40>(v3104)
  t328 = extract<39:32>(v3104)
  t329 = extract<31:24>(v3104)
  t330 = extract<23:16>(v3104)
  t331 = extract<15:8>(v3104)
  t332 = extract<63:56>(v3990)
  t333 = extract<55:48>(v3990)
  t334 = extract<47:40>(v3990)
  t335 = extract<39:32>(v3990)
  t336 = extract<31:24>(v3990)
  t337 = extract<23:16>(v3990)
  t338 = extract<15:8>(v3990)
  t339 = extract<63:56>(v4081)
  t340 = extract<55:48>(v4081)
  t341 = extract<47:40>(v4081)
  t342 = extract<39:32>(v4081)
  t343 = extract<31:24>(v4081)
  t344 = extract<23:16>(v4081)
  t345 = extract<15:8>(v4081)
  t346 = extract<63:56>(v5202)
  t347 = extract<55:48>(v5202)
  t348 = extract<47:40>(v5202)
  t349 = extract<39:32>(v5202)
  t350 = extract<31:24>(v5202)
  t351 = extract<23:16>(v5202)
  t352 = extract<15:8>(v5202)
  t353 = extract<31:0>(v5223)
  t354 = (v5227 | extract<31:0>(v5103))
  t355 = extract<31:0>((v5103 + (v5223 * 0x2)))
  t356 = (v5238 - v5230)
  t357 = extract<31:0>((v5223 + v5103))
  t358 = (v5250 - v5230)
  t359 = extract<31:0>((0x1 + v5223))
  t360 = (v5255 & v5264)
  t361 = (v5241 + 0x1)
  t362 = (v5279 - v5269)
  t363 = (v5300 & 0x3ffffff)
  t364 = (v5250 & 0x3ffffff)
  t365 = (v5255 & 0x3ffffff)
  t366 = (v5264 & 0x3ffffff)
  t367 = (v5279 & 0x3ffffff)
  t368 = (v5289 & 0x3ffffff)
  t369 = extract<63:56>(v5344)
  t370 = extract<55:48>(v5344)
  t371 = extract<47:40>(v5344)
  t372 = extract<39:32>(v5344)
  t373 = extract<31:24>(v5343)
  t374 = extract<23:16>(v5343)
  t375 = extract<15:8>(v5343)
  t376 = extract<31:0>(v5371)
  t377 = (v5378 & 0x3ffffff)
  t378 = extract<31:24>(v5381)
  t379 = extract<23:16>(v5381)
  t380 = extract<15:8>(v5381)
  t381 = extract<7:0>(v5381)
  t382 = (v5396 | extract<31:0>(v5362))
  t383 = (v5303 - v5311)
  t384 = extract<31:0>((v5371 + v5362))
  t385 = (v5424 + extract<31:0>(v5422))
  t386 = (v5427 & 0x3ffffff)
  t387 = extract<31:24>(v5438)
  t388 = extract<23:16>(v5438)
  t389 = extract<15:8>(v5438)
  t390 = extract<7:0>(v5438)
  t391 = (v5427 - v5399)
  t392 = (v5327 - v5335)
  t393 = (v5319 - v5311)
  t394 = (((~(v5499) & ~(v5503)) == 1) ? 0x1 : 0x0)
  t395 = extract<31:0>(v5505)
  t396 = (v5453 - extract<31:0>(v5505))
  t397 = (v5514 & 0x3ffffff)
  t398 = extract<31:24>(v5525)
  t399 = extract<23:16>(v5525)
  t400 = extract<15:8>(v5525)
  t401 = extract<7:0>(v5525)
  t402 = (v5303 - v5327)
  t403 = (extract<31:0>(v5555) + extract<31:0>(v5371))
  t404 = (v5557 & 0x3f)
  t405 = (extract<31:0>(v5477) + v5514)
  t406 = extract<31:0>((v5575 + v5567))
  t407 = (v5583 & 0x3ffffff)
  t408 = (v5514 & v5566)
  t409 = (v5343 - v5335)
  t410 = (v5596 + extract<31:0>(v5621))
  t411 = (v5583 - v5623)
  t412 = (0x3ffffff & v5632)
  t413 = extract<63:56>(v5656)
  t414 = extract<55:48>(v5656)
  t415 = extract<47:40>(v5656)
  t416 = extract<39:32>(v5656)
  t417 = extract<31:24>(v5656)
  t418 = extract<23:16>(v5656)
  t419 = extract<15:8>(v5656)
  t420 = extract<63:56>(v5676)
  t421 = extract<55:48>(v5676)
  t422 = extract<47:40>(v5676)
  t423 = extract<39:32>(v5676)
  t424 = extract<31:24>(v5676)
  t425 = extract<23:16>(v5676)
  t426 = extract<15:8>(v5676)
  t427 = extract<31:0>(v5696)
  t428 = (v5703 | extract<31:0>(v5676))
  t429 = extract<31:24>(v5706)
  t430 = extract<23:16>(v5706)
  t431 = extract<15:8>(v5706)
  t432 = extract<7:0>(v5706)
  t433 = (v5381 - v5438)
  t434 = (extract<31:0>(v5362) + extract<31:0>(v5422))
  t435 = (v5740 & 0x3ffffff)
  t436 = (extract<31:0>(v5763) & extract<31:0>(v5422))
  t437 = (v5765 | extract<31:0>(v5738))
  t438 = (v5525 - v5438)
  t439 = (v5399 + v5798)
  t440 = -(v5801)
  t441 = (v5810 & 0x3ffffff)
  t442 = (extract<31:0>(v5833) & v5798)
  t443 = (v5835 | extract<31:0>(v5796))
  t444 = (v5574 & 0x3ffffff)
  t445 = (extract<31:0>(v5865) & concat(v5484, v5485, v5486, v5487))
  t446 = (v5566 - v5588)
  t447 = (extract<31:0>(v5890) | v5867)
  t448 = (v5641 - v5588)
  t449 = (extract<31:0>(v5948) & extract<31:0>(v5621))
  t450 = (v5950 | extract<31:0>(v5915))
  t451 = (v5843 + v5706)
  t452 = (v5966 + v5958)
  t453 = (extract<31:0>(v5696) + extract<31:0>(v5676))
  t454 = (v5984 + v5773)
  t455 = (v5993 + v5892)
  t456 = (v6002 - v5975)
  t457 = extract<63:56>(v6368)
  t458 = extract<55:48>(v6368)
  t459 = extract<47:40>(v6368)
  t460 = extract<39:32>(v6368)
  t461 = extract<31:24>(v6368)
  t462 = extract<23:16>(v6368)
  t463 = extract<15:8>(v6368)
  t464 = extract<63:56>(v6206)
  t465 = extract<55:48>(v6206)
  t466 = extract<47:40>(v6206)
  t467 = extract<39:32>(v6206)
  t468 = extract<31:24>(v6206)
  t469 = extract<23:16>(v6206)
  t470 = extract<15:8>(v6206)
  t471 = extract<63:56>(v6284)
  t472 = extract<55:48>(v6284)
  t473 = extract<47:40>(v6284)
  t474 = extract<39:32>(v6284)
  t475 = extract<31:24>(v6284)
  t476 = extract<23:16>(v6284)
  t477 = extract<15:8>(v6284)
  t478 = extract<63:56>(v6316)
  t479 = extract<55:48>(v6316)
  t480 = extract<47:40>(v6316)
  t481 = extract<39:32>(v6316)
  t482 = extract<31:24>(v6316)
  t483 = extract<23:16>(v6316)
  t484 = extract<15:8>(v6316)
  t485 = ((((v6351 == 0) ? 0x1 : 0x0) | 0x1) & 0x3b)
  t486 = zext<?>(v6441)
  t487 = extract<63:56>(v6456)
  t488 = extract<55:48>(v6456)
  t489 = extract<47:40>(v6456)
  t490 = extract<39:32>(v6456)
  t491 = extract<31:24>(v6456)
  t492 = extract<23:16>(v6456)
  t493 = extract<15:8>(v6456)
  t494 = extract<63:56>(v7033)
  t495 = extract<55:48>(v7033)
  t496 = extract<47:40>(v7033)
  t497 = extract<39:32>(v7033)
  t498 = extract<31:24>(v7033)
  t499 = extract<23:16>(v7033)
  t500 = extract<15:8>(v7033)
  t501 = extract<63:56>(v7037)
  t502 = extract<55:48>(v7037)
  t503 = extract<47:40>(v7037)
  t504 = extract<39:32>(v7037)
  t505 = extract<31:24>(v7037)
  t506 = extract<23:16>(v7037)
  t507 = extract<15:8>(v7037)
  t508 = extract<63:56>(v7057)
  t509 = extract<55:48>(v7057)
  t510 = extract<47:40>(v7057)
  t511 = extract<39:32>(v7057)
  t512 = extract<31:24>(v7057)
  t513 = extract<23:16>(v7057)
  t514 = extract<15:8>(v7057)
  t515 = extract<63:56>(v7053)
  t516 = extract<55:48>(v7053)
  t517 = extract<47:40>(v7053)
  t518 = extract<39:32>(v7053)
  t519 = extract<31:24>(v7053)
  t520 = extract<23:16>(v7053)
  t521 = extract<15:8>(v7053)
  t522 = extract<63:56>(v7011)
  t523 = extract<55:48>(v7011)
  t524 = extract<47:40>(v7011)
  t525 = extract<39:32>(v7011)
  t526 = extract<31:24>(v7011)
  t527 = extract<23:16>(v7011)
  t528 = extract<15:8>(v7011)
  t529 = extract<63:56>(v7067)
  t530 = extract<55:48>(v7067)
  t531 = extract<47:40>(v7067)
  t532 = extract<39:32>(v7067)
  t533 = extract<31:24>(v7067)
  t534 = extract<23:16>(v7067)
  t535 = extract<15:8>(v7067)
  t536 = extract<63:56>(v7045)
  t537 = extract<55:48>(v7045)
  t538 = extract<47:40>(v7045)
  t539 = extract<39:32>(v7045)
  t540 = extract<31:24>(v7045)
  t541 = extract<23:16>(v7045)
  t542 = extract<15:8>(v7045)
  t543 = extract<63:56>(v7193)
  t544 = extract<55:48>(v7193)
  t545 = extract<47:40>(v7193)
  t546 = extract<39:32>(v7193)
  t547 = extract<31:24>(v7193)
  t548 = extract<23:16>(v7193)
  t549 = extract<15:8>(v7193)
  t550 = extract<63:56>(v7195)
  t551 = extract<55:48>(v7195)
  t552 = extract<47:40>(v7195)
  t553 = extract<39:32>(v7195)
  t554 = extract<31:24>(v7195)
  t555 = extract<23:16>(v7195)
  t556 = extract<15:8>(v7195)
  t557 = extract<31:0>(v7335)
  t558 = -(v7382)
  t559 = extract<63:56>(v7039)
  t560 = extract<55:48>(v7039)
  t561 = extract<47:40>(v7039)
  t562 = extract<39:32>(v7039)
  t563 = extract<31:24>(v7039)
  t564 = extract<23:16>(v7039)
  t565 = extract<15:8>(v7039)
  t566 = extract<7:0>(v7463)
  t567 = (0x2 * extract<7:0>(v7463))
  t568 = (0x3 * extract<7:0>(v7463))
  t569 = (0x4 * extract<7:0>(v7463))
  t570 = (0x5 * extract<7:0>(v7463))
  t571 = (0x6 * extract<7:0>(v7463))
  t572 = (0x7 * extract<7:0>(v7463))
  t573 = (0x8 * extract<7:0>(v7463))
  t574 = (0x9 * extract<7:0>(v7463))
  t575 = (0xa * extract<7:0>(v7463))
  t576 = (0xb * extract<7:0>(v7463))
  t577 = (0xc * extract<7:0>(v7463))
  t578 = (0xd * extract<7:0>(v7463))
  t579 = (0xe * extract<7:0>(v7463))
  t580 = (0xf * extract<7:0>(v7463))
  t581 = (0x10 * extract<7:0>(v7463))
  t582 = (0x11 * extract<7:0>(v7463))
  t583 = (0x12 * extract<7:0>(v7463))
  t584 = (0x13 * extract<7:0>(v7463))
  t585 = (0x14 * extract<7:0>(v7463))
  t586 = (0x15 * extract<7:0>(v7463))
  t587 = (0x16 * extract<7:0>(v7463))
  t588 = (0x17 * extract<7:0>(v7463))
  t589 = (0x18 * extract<7:0>(v7463))
  t590 = (0x19 * extract<7:0>(v7463))
  t591 = (0x1a * extract<7:0>(v7463))
  t592 = (0x1b * extract<7:0>(v7463))
  t593 = (0x1c * extract<7:0>(v7463))
  t594 = (0x1d * extract<7:0>(v7463))
  t595 = (0x1e * extract<7:0>(v7463))
  t596 = (0x1f * extract<7:0>(v7463))
  t597 = (0x20 * extract<7:0>(v7463))
  t598 = (0x21 * extract<7:0>(v7463))
  t599 = (0x22 * extract<7:0>(v7463))
  t600 = (0x23 * extract<7:0>(v7463))
  t601 = (0x24 * extract<7:0>(v7463))
  t602 = (0x25 * extract<7:0>(v7463))
  t603 = (0x26 * extract<7:0>(v7463))
  t604 = (0x27 * extract<7:0>(v7463))
  t605 = (0x28 * extract<7:0>(v7463))
  t606 = (0x29 * extract<7:0>(v7463))
  t607 = (0x2a * extract<7:0>(v7463))
  t608 = (0x2b * extract<7:0>(v7463))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814132ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812f8b7d: mov rbp, rsp
    rbp = v2770;

    // 0x1812f8b87: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1812f8b96: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1812f8b9e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1812f8be1: mov rax, rdi
    rax = v2853;

    // 0x1812f8bfb: add rdx, r8
    rdx = v2885;

    // 0x1812f8c18: add r9, r8
    r9 = t1;

    // 0x1812f8c1b: sub r9, rcx
    r9 = t2;

    // 0x1812f8c56: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x1812f8c5e: mov r10, qword ptr [r12 + 0x38]
    r10 = v2050;

    // 0x1812f8c67: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1812f8c73: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x1812f8c7f: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x1812f8c8b: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x1812f8c9a: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x1812f8ca9: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1812f8cb8: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x1812f8cc0: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x1812f8ccf: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x1812f8cef: sub r8, r9
    r8 = v3136;

    // 0x1812f8cf2: add r11, r9
    r11 = v3144;

    // 0x1812f8cf9: add r11, r8
    r11 = v3160;

    // 0x1812f8d42: add rdx, rdi
    rdx = v3233;

    // 0x1812f8d56: mov r8, rbx
    r8 = v3134;

    // 0x1812f8d59: xor r8, rdx
    r8 = v3264;

    // 0x1812f8d60: mov rcx, r8
    rcx = v3275;

    // 0x1812f8d67: mov rdi, r8
    rdi = v3275;

    // 0x1812f8d7e: mov r9, rbx
    r9 = v3134;

    // 0x1812f8d81: xor r9, r8
    r9 = v3311;

    // 0x1812f8d88: mov rcx, r9
    rcx = v3322;

    // 0x1812f8d8f: mov r10, r9
    r10 = v3322;

    // 0x1812f8da4: mov r11, r10
    r11 = v3362;

    // 0x1812f8db1: mov r8, rbx
    r8 = v3134;

    // 0x1812f8db4: xor r8, rdx
    r8 = v3368;

    // 0x1812f8dbb: mov rcx, r8
    rcx = v3379;

    // 0x1812f8dc2: mov r9, r8
    r9 = v3379;

    // 0x1812f8ded: mov r9, rbx
    r9 = v3134;

    // 0x1812f8df0: mov r13, rbx
    r13 = v3134;

    // 0x1812f8dfa: xor r9, rdx
    r9 = v3435;

    // 0x1812f8e01: mov rcx, r9
    rcx = v3459;

    // 0x1812f8e08: mov r10, r9
    r10 = v3459;

    // 0x1812f8e52: mov r9, r13
    r9 = v3439;

    // 0x1812f8e55: xor r9, r8
    r9 = v3559;

    // 0x1812f8e5c: mov rcx, r9
    rcx = v3570;

    // 0x1812f8e63: mov r10, r9
    r10 = v3570;

    // 0x1812f8e8e: mov rbx, rcx
    rbx = v3631;

    // 0x1812f8ea2: mov r9, r14
    r9 = v3104;

    // 0x1812f8ea5: xor r9, r8
    r9 = t3;

    // 0x1812f8ea8: imul r9, r8
    r9 = t4;

    // 0x1812f8eac: mov rcx, r9
    rcx = v3662;

    // 0x1812f8eaf: shr rcx, 0x3c
    rcx = t5;

    // 0x1812f8eb3: mov rdi, r9
    rdi = v3662;

    // 0x1812f8eb6: shr rdi, 0x20
    rdi = t6;

    // 0x1812f8eba: shr rdi, cl
    rdi = t7;

    // 0x1812f8ebd: xor rdi, r9
    rdi = t8;

    // 0x1812f8eca: mov r11, r14
    r11 = v3104;

    // 0x1812f8ecd: xor r11, r10
    r11 = t9;

    // 0x1812f8ed0: imul r11, r10
    r11 = t10;

    // 0x1812f8ed4: mov rcx, r11
    rcx = v3709;

    // 0x1812f8ed7: shr rcx, 0x3c
    rcx = t11;

    // 0x1812f8edb: mov r9, r11
    r9 = v3709;

    // 0x1812f8ede: shr r9, 0x20
    r9 = t12;

    // 0x1812f8ee2: shr r9, cl
    r9 = t13;

    // 0x1812f8ee5: imul rdi, r8
    rdi = t14;

    // 0x1812f8ee9: xor r9, r11
    r9 = t15;

    // 0x1812f8eec: imul r9, r10
    r9 = t16;

    // 0x1812f8ef0: xor r9, rdi
    r9 = t17;

    // 0x1812f8efd: mov r10, r14
    r10 = v3104;

    // 0x1812f8f00: xor r10, r8
    r10 = t18;

    // 0x1812f8f03: imul r10, r8
    r10 = t19;

    // 0x1812f8f07: mov rcx, r10
    rcx = v3771;

    // 0x1812f8f0a: shr rcx, 0x3c
    rcx = t20;

    // 0x1812f8f0e: mov r11, r10
    r11 = v3771;

    // 0x1812f8f11: shr r11, 0x20
    r11 = t21;

    // 0x1812f8f15: shr r11, cl
    r11 = t22;

    // 0x1812f8f22: xor rcx, r9
    rcx = t23;

    // 0x1812f8f2c: xor r11, r10
    r11 = t24;

    // 0x1812f8f2f: imul r11, r8
    r11 = t25;

    // 0x1812f8f33: xor r11, rdi
    r11 = t26;

    // 0x1812f8f40: xor r10, r11
    r10 = t27;

    // 0x1812f8f62: sub r8, rdx
    r8 = v3882;

    // 0x1812f8f69: or rcx, r10
    rcx = t28;

    // 0x1812f8f6c: sete bl
    rbx = t29;

    // 0x1812f8f79: mov r10, r14
    r10 = v3104;

    // 0x1812f8f80: xor r10, r9
    r10 = t30;

    // 0x1812f8f83: imul r10, r9
    r10 = t31;

    // 0x1812f8f87: mov rcx, r10
    rcx = v3927;

    // 0x1812f8f8a: shr rcx, 0x3c
    rcx = t32;

    // 0x1812f8f8e: mov r11, r10
    r11 = v3927;

    // 0x1812f8f91: shr r11, 0x20
    r11 = t33;

    // 0x1812f8f95: shr r11, cl
    r11 = t34;

    // 0x1812f8f98: xor r11, r10
    r11 = t35;

    // 0x1812f8f9b: imul r11, r9
    r11 = t36;

    // 0x1812f8fa2: xor r11, rdi
    r11 = t37;

    // 0x1812f8fb1: xor r9, r11
    r9 = t38;

    // 0x1812f8fbb: sete cl
    rcx = t39;

    // 0x1812f8fbe: mov r11, rcx
    r11 = v4008;

    // 0x1812f8fcb: xor r14, r9
    r14 = t40;

    // 0x1812f8fce: imul r14, r9
    r14 = t41;

    // 0x1812f8fd2: mov rcx, r14
    rcx = v4021;

    // 0x1812f8fd5: shr rcx, 0x3c
    rcx = t42;

    // 0x1812f8fd9: mov rbx, r14
    rbx = v4021;

    // 0x1812f8fdc: shr rbx, 0x20
    rbx = t43;

    // 0x1812f8fe0: shr rbx, cl
    rbx = t44;

    // 0x1812f8fee: xor rbx, r14
    rbx = t45;

    // 0x1812f8ff1: imul rbx, r9
    rbx = t46;

    // 0x1812f8ff5: xor rbx, rdi
    rbx = t47;

    // 0x1812f8fff: add r8, rdx
    r8 = v3858;

    // 0x1812f9002: mov rcx, rbx
    rcx = v4081;

    // 0x1812f9005: sub rcx, r8
    rcx = v4107;

    // 0x1812f9012: add r12, rcx
    r12 = t48;

    // 0x1812f9019: add r12, r8
    r12 = v4099;

    // 0x1812f9026: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3119;

    // 0x1812f902a: mov r9, rsi
    r9 = v4141;

    // 0x1812f902d: xor r9, rdi
    r9 = v4139;

    // 0x1812f9034: mov rcx, r9
    rcx = v4152;

    // 0x1812f903b: mov r8, r9
    r8 = v4152;

    // 0x1812f904f: mov r11, rsi
    r11 = v4141;

    // 0x1812f9052: mov r14, rsi
    r14 = v4141;

    // 0x1812f9055: xor r11, r10
    r11 = v4181;

    // 0x1812f905c: mov rcx, r11
    rcx = v4194;

    // 0x1812f9063: mov rsi, r11
    rsi = v4194;

    // 0x1812f9095: mov r9, r14
    r9 = v4185;

    // 0x1812f9098: xor r9, r8
    r9 = v4261;

    // 0x1812f909f: mov rcx, r9
    rcx = v4272;

    // 0x1812f90a6: mov r10, r9
    r10 = v4272;

    // 0x1812f90df: sub r9, r12
    r9 = v4350;

    // 0x1812f9100: mov rdi, r14
    rdi = v4185;

    // 0x1812f9103: xor rdi, rax
    rdi = v4393;

    // 0x1812f910a: mov rcx, rdi
    rcx = v4404;

    // 0x1812f9111: mov r8, rdi
    r8 = v4404;

    // 0x1812f913f: mov r10, rcx
    r10 = v4467;

    // 0x1812f9150: mov rdi, r14
    rdi = v4185;

    // 0x1812f9153: xor rdi, rax
    rdi = v4487;

    // 0x1812f915a: mov rcx, rdi
    rcx = v4498;

    // 0x1812f9161: mov r8, rdi
    r8 = v4498;

    // 0x1812f9175: sub r8, r12
    r8 = v4538;

    // 0x1812f9178: sub r8, r9
    r8 = v4545;

    // 0x1812f9199: mov rax, r15
    rax = v2807;

    // 0x1812f91b1: mov r10, r14
    r10 = v4185;

    // 0x1812f91b4: xor r10, r8
    r10 = v4600;

    // 0x1812f91bb: mov rcx, r10
    rcx = v4611;

    // 0x1812f91c2: mov rsi, r10
    rsi = v4611;

    // 0x1812f91dd: mov r11, r14
    r11 = v4185;

    // 0x1812f91e0: xor r11, r10
    r11 = v4651;

    // 0x1812f91e7: mov rcx, r11
    rcx = v4662;

    // 0x1812f91ee: mov r8, r11
    r8 = v4662;

    // 0x1812f920c: mov r11, r14
    r11 = v4185;

    // 0x1812f920f: xor r11, r10
    r11 = v4709;

    // 0x1812f9216: mov rcx, r11
    rcx = v4720;

    // 0x1812f921d: mov rbx, r11
    rbx = v4720;

    // 0x1812f9254: add r8, r12
    r8 = v4131;

    // 0x1812f9261: sub r10, r8
    r10 = v4804;

    // 0x1812f9283: mov rax, r14
    rax = v4185;

    // 0x1812f9286: xor r14, r11
    r14 = v4840;

    // 0x1812f928d: mov rcx, r14
    rcx = v4851;

    // 0x1812f9294: mov r15, r14
    r15 = v4851;

    // 0x1812f92c6: mov rbx, rdi
    rbx = v4921;

    // 0x1812f92d3: mov r11, rax
    r11 = v4842;

    // 0x1812f92d6: xor r11, rdi
    r11 = v4930;

    // 0x1812f92dd: mov rcx, r11
    rcx = v4941;

    // 0x1812f92e4: mov rax, r11
    rax = v4941;

    // 0x1812f92eb: shr rax, cl
    rax = v4956;

    // 0x1812f92ff: mov rcx, rax
    rcx = v4981;

    // 0x1812f9302: sub rcx, r12
    rcx = v4999;

    // 0x1812f9305: sub rcx, r9
    rcx = v5001;

    // 0x1812f9308: sub rcx, rdx
    rcx = v5009;

    // 0x1812f930b: sub rcx, r10
    rcx = v5017;

    // 0x1812f931b: add r8, qword ptr [rbp - 0x30]
    r8 = v3000;

    // 0x1812f931f: add r8, r10
    r8 = v5043;

    // 0x1812f933a: add rcx, rax
    rcx = v5061;

    // 0x1812f9341: mov r8, qword ptr [rbp - 0x18]
    r8 = v3013;

    // 0x1812f9345: mov rdx, r8
    rdx = v5103;

    // 0x1812f9348: mov rax, qword ptr [rbp - 0x10]
    rax = v3104;

    // 0x1812f934c: sub rdx, rax
    rdx = t49;

    // 0x1812f934f: or rbx, r13
    rbx = v4814;

    // 0x1812f9356: or rbx, qword ptr [rbp - 0x68]
    rbx = v4360;

    // 0x1812f9361: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3864;

    // 0x1812f9365: or rsi, qword ptr [rbp - 0x70]
    rsi = v4052;

    // 0x1812f936d: or rsi, qword ptr [rbp - 0x28]
    rsi = v4467;

    // 0x1812f9371: or rsi, rbx
    rsi = v5135;

    // 0x1812f937f: add rdx, rax
    rdx = v5107;

    // 0x1812f9393: imul r11, qword ptr [rbp - 0x78]
    r11 = t50;

    // 0x1812f9398: mov eax, r11d
    rax = t51;

    // 0x1812f939b: or eax, r8d
    rax = t52;

    // 0x1812f939e: lea edi, [r8 + r11*2]
    rdi = t53;

    // 0x1812f93a2: sub edi, eax
    rdi = t54;

    // 0x1812f93a4: lea esi, [r11 + r8]
    rsi = t55;

    // 0x1812f93a8: mov edx, esi
    rdx = t55;

    // 0x1812f93aa: sub esi, eax
    rsi = t56;

    // 0x1812f93ac: lea r14d, [r11 + 1]
    r14 = t57;

    // 0x1812f93b0: mov ebx, esi
    rbx = t56;

    // 0x1812f93b2: and esi, r14d
    rsi = t58;

    // 0x1812f93b5: mov rax, rdi
    rax = v5242;

    // 0x1812f93b8: inc eax
    rax = t59;

    // 0x1812f93ba: mov edi, eax
    rdi = t59;

    // 0x1812f93bc: sub eax, esi
    rax = t60;

    // 0x1812f93c3: mov r13d, r11d
    r13 = t61;

    // 0x1812f93c6: and r13d, esi
    r13 = t62;

    // 0x1812f93c9: and edx, esi
    rdx = t63;

    // 0x1812f93cb: and ebx, esi
    rbx = t64;

    // 0x1812f93cd: and r14d, esi
    r14 = t65;

    // 0x1812f93d0: and edi, esi
    rdi = t66;

    // 0x1812f93d2: and eax, esi
    rax = t67;

    // 0x1812f93d8: shr r8, 0x1a
    r8 = t68;

    // 0x1812f93dc: mov r9, r11
    r9 = v5223;

    // 0x1812f93df: shr r9, 0x1a
    r9 = t69;

    // 0x1812f93e3: mov eax, r9d
    rax = t70;

    // 0x1812f93e6: and eax, esi
    rax = t71;

    // 0x1812f93eb: mov r10d, r9d
    r10 = t72;

    // 0x1812f93ee: or r10d, r8d
    r10 = t73;

    // 0x1812f93f7: seta r15b
    r15 = t74;

    // 0x1812f93fb: lea ecx, [r9 + r8]
    rcx = t75;

    // 0x1812f93ff: add ecx, r15d
    rcx = t76;

    // 0x1812f9402: mov eax, ecx
    rax = t76;

    // 0x1812f9404: and eax, esi
    rax = t77;

    // 0x1812f9409: sub ecx, r10d
    rcx = t78;

    // 0x1812f9412: seta r12b
    r12 = t79;

    // 0x1812f941e: seta al
    rax = t80;

    // 0x1812f9424: sub ecx, eax
    rcx = t81;

    // 0x1812f9426: mov eax, ecx
    rax = t81;

    // 0x1812f9428: and eax, esi
    rax = t82;

    // 0x1812f9432: seta al
    rax = t83;

    // 0x1812f9435: add eax, r9d
    rax = t84;

    // 0x1812f9438: and eax, 0x3f
    rax = t85;

    // 0x1812f943b: add r12d, ecx
    r12 = t86;

    // 0x1812f943e: lea edx, [r12 + rax]
    rdx = t87;

    // 0x1812f9442: mov r14d, edx
    r14 = t87;

    // 0x1812f9445: and r14d, esi
    r14 = t88;

    // 0x1812f9448: and ecx, eax
    rcx = t89;

    // 0x1812f944d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5344;

    // 0x1812f9453: seta r13b
    r13 = t90;

    // 0x1812f9457: add ecx, r13d
    rcx = t91;

    // 0x1812f945a: sub edx, ecx
    rdx = t92;

    // 0x1812f945c: and esi, edx
    rsi = t93;

    // 0x1812f945e: shl rdx, 0x1a
    rdx = t94;

    // 0x1812f9462: or rbx, rdx
    rbx = t95;

    // 0x1812f9469: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3013;

    // 0x1812f946d: shr rdx, 0x34
    rdx = t96;

    // 0x1812f9475: mov rdi, r11
    rdi = v5223;

    // 0x1812f9478: shr rdi, 0x34
    rdi = t97;

    // 0x1812f947c: mov ebx, edi
    rbx = t98;

    // 0x1812f947e: or ebx, edx
    rbx = t99;

    // 0x1812f9486: mov ebx, dword ptr [rbp - 0x34]
    rbx = t77;

    // 0x1812f948c: seta r9b
    r9 = t100;

    // 0x1812f9490: add r8d, r15d
    r8 = t101;

    // 0x1812f949c: sete dl
    rdx = t102;

    // 0x1812f949f: and edx, r15d
    rdx = t103;

    // 0x1812f94a2: or edx, r9d
    rdx = t104;

    // 0x1812f94ab: seta r9b
    r9 = t105;

    // 0x1812f94af: mov r15d, dword ptr [rbp - 0x40]
    r15 = t106;

    // 0x1812f94b3: add r10d, r15d
    r10 = t107;

    // 0x1812f94b6: neg r10d
    r10 = t108;

    // 0x1812f94c3: sete r8b
    r8 = t109;

    // 0x1812f94c7: and r8d, r15d
    r8 = t110;

    // 0x1812f94ca: or r8d, r9d
    r8 = t111;

    // 0x1812f94d7: sete r9b
    r9 = t112;

    // 0x1812f94db: and r9d, dword ptr [rbp - 0x80]
    r9 = t113;

    // 0x1812f94e4: seta bl
    rbx = t114;

    // 0x1812f94e7: or ebx, r9d
    rbx = t115;

    // 0x1812f94ef: seta al
    rax = t116;

    // 0x1812f94fc: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3172;

    // 0x1812f9503: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3245;

    // 0x1812f9512: sete sil
    rsi = t117;

    // 0x1812f9516: and esi, r13d
    rsi = t118;

    // 0x1812f9519: or esi, eax
    rsi = t119;

    // 0x1812f951b: add r8d, dword ptr [rbp - 0x3c]
    r8 = t120;

    // 0x1812f951f: add r8d, esi
    r8 = t121;

    // 0x1812f9522: add edi, dword ptr [rbp - 0x18]
    rdi = t122;

    // 0x1812f9525: add edi, edx
    rdi = t123;

    // 0x1812f9527: add edi, ebx
    rdi = t124;

    // 0x1812f9529: sub edi, r8d
    rdi = t125;

    // 0x1812f9536: and rax, qword ptr [rbp - 0x10]
    rax = t126;

    // 0x1812f953a: shl rdi, 0x34
    rdi = t127;

    // 0x1812f953e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3134;

    // 0x1812f9545: sub rax, rcx
    rax = v6022;

    // 0x1812f9548: add rax, rdi
    rax = t128;

    // 0x1812f954b: mov r15, qword ptr [rbp - 0x20]
    r15 = v5155;

    // 0x1812f9553: mov r9, qword ptr [rbp - 0x108]
    r9 = v3039;

    // 0x1812f955a: sub r9, rcx
    r9 = v6060;

    // 0x1812f955d: add rcx, rax
    rcx = v6056;

    // 0x1812f9560: sub r9, rax
    r9 = v6062;

    // 0x1812f9563: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4467;

    // 0x1812f9567: mov r14, qword ptr [rbp - 0x88]
    r14 = v5135;

    // 0x1812f956e: or r14, rdi
    r14 = v6086;

    // 0x1812f9575: add r9, rcx
    r9 = v6070;

    // 0x1812f9582: mov rax, qword ptr [rbp - 0x110]
    rax = v3106;

    // 0x1812f9589: sub rcx, rax
    rcx = t129;

    // 0x1812f958c: add r11, rcx
    r11 = t130;

    // 0x1812f958f: add rcx, qword ptr [rbp - 0x78]
    rcx = t131;

    // 0x1812f959d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2807;

    // 0x1812f95a7: sub r11, rdx
    r11 = t132;

    // 0x1812f95aa: sub rcx, rdx
    rcx = t133;

    // 0x1812f95ad: add rdx, rax
    rdx = t134;

    // 0x1812f95b4: sub rcx, r11
    rcx = v6156;

    // 0x1812f95b7: add rdx, r11
    rdx = v6164;

    // 0x1812f95c4: add rax, rdx
    rax = t135;

    // 0x1812f95cb: add rax, rcx
    rax = v6194;

    // 0x1812f95d8: mov r8, qword ptr [rbp - 0x120]
    r8 = v2792;

    // 0x1812f95df: imul rcx, r8
    rcx = t136;

    // 0x1812f95ed: add rdx, rcx
    rdx = t137;

    // 0x1812f95f9: or rsi, qword ptr [rbp - 0x128]
    rsi = v2957;

    // 0x1812f9600: or rsi, rdi
    rsi = v6243;

    // 0x1812f9603: or rsi, qword ptr [rbp - 0x50]
    rsi = v6250;

    // 0x1812f9607: imul rsi, rdx
    rsi = v6224;

    // 0x1812f9615: imul rdx, r8
    rdx = t138;

    // 0x1812f9623: add rdi, rdx
    rdi = t139;

    // 0x1812f9626: add rdi, rsi
    rdi = t140;

    // 0x1812f9629: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3078;

    // 0x1812f9630: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3065;

    // 0x1812f9637: sub rdx, rsi
    rdx = t141;

    // 0x1812f9642: add rdx, rsi
    rdx = v6294;

    // 0x1812f9645: mov r10, rdx
    r10 = v6308;

    // 0x1812f9648: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3990;

    // 0x1812f964f: or r11, qword ptr [rbp - 0xd0]
    r11 = t142;

    // 0x1812f9656: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3091;

    // 0x1812f965d: sub rsi, r8
    rsi = t143;

    // 0x1812f9660: mov dl, byte ptr [rbp - 2]
    rdx = t144;

    // 0x1812f9665: or r11, qword ptr [rbp - 0xd8]
    r11 = t145;

    // 0x1812f966c: mov r11, qword ptr [rbp - 0x58]
    r11 = v5084;

    // 0x1812f9670: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x1812f967b: mov r11, qword ptr [rbp - 0x98]
    r11 = v5202;

    // 0x1812f969f: setne al
    rax = t146;

    // 0x1812f96a2: or al, dl
    rax = t147;

    // 0x1812f96a4: and al, cl
    rax = t148;

    // 0x1812f96a6: movzx eax, al
    rax = t149;

    // 0x1812f96a9: or rax, r14
    rax = v6443;

    // 0x1812f96ac: imul rax, rsi
    rax = t150;

    // 0x1812f96b0: add rax, r8
    rax = t151;

    // 0x1812f96c7: mov r12, qword ptr [rbp - 0x148]
    r12 = v3026;

    // 0x1812f96ce: mov rcx, r12
    rcx = v6484;

    // 0x1812f96d8: mov r10, qword ptr [rbp - 0x118]
    r10 = v3515;

    // 0x1812f96fd: mov r14, qword ptr [rbp - 0x100]
    r14 = v3631;

    // 0x1812f9712: add rcx, rdx
    rcx = v6536;

    // 0x1812f9719: mov rsi, r15
    rsi = v6054;

    // 0x1812f971c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3119;

    // 0x1812f9740: add r11, r8
    r11 = v6552;

    // 0x1812f9751: add rsi, rdi
    rsi = v6566;

    // 0x1812f9754: mov r15, qword ptr [rbp - 0x68]
    r15 = v4360;

    // 0x1812f975c: add r11, rsi
    r11 = v6594;

    // 0x1812f975f: sub rdi, rsi
    rdi = v6566;

    // 0x1812f9770: add rsi, rdi
    rsi = v6606;

    // 0x1812f9773: mov r9, qword ptr [rbp - 0x28]
    r9 = v4467;

    // 0x1812f977b: add r11, rdi
    r11 = v6630;

    // 0x1812f977e: sub rsi, rdi
    rsi = v6620;

    // 0x1812f9781: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5117;

    // 0x1812f9789: add rsi, r11
    rsi = v6634;

    // 0x1812f9793: add rax, r10
    rax = v6504;

    // 0x1812f97a7: lea rdi, [rax + rsi]
    rdi = v6675;

    // 0x1812f97c0: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4981;

    // 0x1812f97ca: sub r10, rsi
    r10 = v6715;

    // 0x1812f97cd: sub r10, r8
    r10 = v6723;

    // 0x1812f97e5: mov r10, qword ptr [rbp - 0x30]
    r10 = v3000;

    // 0x1812f97ec: add rdi, r8
    rdi = v6755;

    // 0x1812f97fc: add rsi, rax
    rsi = v6773;

    // 0x1812f9810: add rax, qword ptr [rbp - 0xf8]
    rax = t152;

    // 0x1812f981c: mov rdi, r10
    rdi = v6753;

    // 0x1812f982f: add rsi, rax
    rsi = v6826;

    // 0x1812f9847: sub rdx, rcx
    rdx = v6532;

    // 0x1812f9854: add rsi, rdx
    rsi = v6867;

    // 0x1812f985b: sub rdx, rsi
    rdx = v6859;

    // 0x1812f9868: add rdi, rdx
    rdi = v6889;

    // 0x1812f986f: sub rdx, rdi
    rdx = v6881;

    // 0x1812f987c: add r8, rdx
    r8 = v6911;

    // 0x1812f9883: add rax, r12
    rax = v6484;

    // 0x1812f9886: add rax, rcx
    rax = v6925;

    // 0x1812f9889: add rax, rsi
    rax = v6933;

    // 0x1812f988c: add rax, rdi
    rax = v6941;

    // 0x1812f988f: add rax, r8
    rax = v6949;

    // 0x1812f98a3: mov r12, r13
    r12 = v6355;

    // 0x1812f98ad: pop rbp
    rbp = v2057;

    // 0x1803f0137: mov rsp, r12
    rsp = v6983;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6368;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6101;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6206;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6284;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6316;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6456;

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
    rax = v6656;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7017;

    // 0x180019c53: mov rbp, rdx
    rbp = v7027;

    // 0x180019c56: mov rsi, rcx
    rsi = v7025;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5921;

    // 0x180019c6b: mov rdi, r9
    rdi = v7039;

    // 0x180019c6e: imul rdi, rdx
    rdi = t153;

    // 0x180019c72: mov r8, rdi
    r8 = v7205;

    // 0x180019c75: shr r8, 0x20
    r8 = t154;

    // 0x180019c79: mov rcx, rdi
    rcx = v7205;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t155;

    // 0x180019c80: shr r8, cl
    r8 = t156;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7244;

    // 0x180019c97: sub rcx, r12
    rcx = v7246;

    // 0x180019ca3: xor rdi, r8
    rdi = t157;

    // 0x180019ca6: imul rdi, rdx
    rdi = t158;

    // 0x180019caa: xor rdi, r9
    rdi = t159;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7242;

    // 0x180019cb8: sub rcx, r13
    rcx = v7296;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7199;

    // 0x180019cc4: sub rax, r13
    rax = v7244;

    // 0x180019cd1: imul rcx, rdi
    rcx = t160;

    // 0x180019cdf: xor r15, rcx
    r15 = t161;

    // 0x180019ce7: mov rbp, rax
    rbp = v7319;

    // 0x180019cea: mov ecx, r15d
    rcx = t162;

    // 0x180019cfa: imul rcx, rdi
    rcx = t163;

    // 0x180019d08: xor rdx, rcx
    rdx = t164;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7373;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7380;

    // 0x180019d11: add rbp, rax
    rbp = v7319;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7317;

    // 0x180019d23: cmova rbp, rdx
    rbp = t165;

    // 0x180019d31: imul rax, rdi
    rax = t166;

    // 0x180019d44: xor rcx, r9
    rcx = t167;

    // 0x180019d47: xor rcx, rax
    rcx = t168;

    // 0x180019d54: imul rax, rdi
    rax = t169;

    // 0x180019d5f: sub r8, rax
    r8 = t170;

    // 0x180019d62: mov rdx, rbp
    rdx = v7426;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t171;
    *(uint8_t*)0x7fff001fee4e = t172;
    *(uint8_t*)0x7fff001fee4d = t173;
    *(uint8_t*)0x7fff001fee4c = t174;
    *(uint8_t*)0x7fff001fee4b = t175;
    *(uint8_t*)0x7fff001fee4a = t176;
    *(uint8_t*)0x7fff001fee49 = t177;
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
    *(uint8_t*)0x7fff001fee7f = t178;
    *(uint8_t*)0x7fff001fee7e = t179;
    *(uint8_t*)0x7fff001fee7d = t180;
    *(uint8_t*)0x7fff001fee7c = t181;
    *(uint8_t*)0x7fff001fee7b = t182;
    *(uint8_t*)0x7fff001fee7a = t183;
    *(uint8_t*)0x7fff001fee79 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001feebf = t192;
    *(uint8_t*)0x7fff001feebe = t193;
    *(uint8_t*)0x7fff001feebd = t194;
    *(uint8_t*)0x7fff001feebc = t195;
    *(uint8_t*)0x7fff001feebb = t196;
    *(uint8_t*)0x7fff001feeba = t197;
    *(uint8_t*)0x7fff001feeb9 = t198;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t199;
    *(uint8_t*)0x7fff001feec6 = t200;
    *(uint8_t*)0x7fff001feec5 = t201;
    *(uint8_t*)0x7fff001feec4 = t202;
    *(uint8_t*)0x7fff001feec3 = t203;
    *(uint8_t*)0x7fff001feec2 = t204;
    *(uint8_t*)0x7fff001feec1 = t205;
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
    *(uint8_t*)0x7fff001feee7 = t206;
    *(uint8_t*)0x7fff001feee6 = t207;
    *(uint8_t*)0x7fff001feee5 = t208;
    *(uint8_t*)0x7fff001feee4 = t209;
    *(uint8_t*)0x7fff001feee3 = t210;
    *(uint8_t*)0x7fff001feee2 = t211;
    *(uint8_t*)0x7fff001feee1 = t212;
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
    *(uint8_t*)0x7fff001feeff = t213;
    *(uint8_t*)0x7fff001feefe = t214;
    *(uint8_t*)0x7fff001feefd = t215;
    *(uint8_t*)0x7fff001feefc = t216;
    *(uint8_t*)0x7fff001feefb = t217;
    *(uint8_t*)0x7fff001feefa = t218;
    *(uint8_t*)0x7fff001feef9 = t219;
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
    *(uint8_t*)0x7fff001fef0f = t220;
    *(uint8_t*)0x7fff001fef0e = t221;
    *(uint8_t*)0x7fff001fef0d = t222;
    *(uint8_t*)0x7fff001fef0c = t223;
    *(uint8_t*)0x7fff001fef0b = t224;
    *(uint8_t*)0x7fff001fef0a = t225;
    *(uint8_t*)0x7fff001fef09 = t226;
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
    *(uint8_t*)0x7fff001fef37 = t227;
    *(uint8_t*)0x7fff001fef36 = t228;
    *(uint8_t*)0x7fff001fef35 = t229;
    *(uint8_t*)0x7fff001fef34 = t230;
    *(uint8_t*)0x7fff001fef33 = t231;
    *(uint8_t*)0x7fff001fef32 = t232;
    *(uint8_t*)0x7fff001fef31 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef7f = t241;
    *(uint8_t*)0x7fff001fef7e = t242;
    *(uint8_t*)0x7fff001fef7d = t243;
    *(uint8_t*)0x7fff001fef7c = t244;
    *(uint8_t*)0x7fff001fef7b = t245;
    *(uint8_t*)0x7fff001fef7a = t246;
    *(uint8_t*)0x7fff001fef79 = t247;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t248;
    *(uint8_t*)0x7fff001fefbe = t249;
    *(uint8_t*)0x7fff001fefbd = t250;
    *(uint8_t*)0x7fff001fefbc = t251;
    *(uint8_t*)0x7fff001fefbb = t252;
    *(uint8_t*)0x7fff001fefba = t253;
    *(uint8_t*)0x7fff001fefb9 = t254;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803afa42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814132fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18141330c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812f8b7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812f8b8f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t255;
    *(uint8_t*)0x7fff001fed16 = t256;
    *(uint8_t*)0x7fff001fed15 = t257;
    *(uint8_t*)0x7fff001fed14 = t258;
    *(uint8_t*)0x7fff001fed13 = t259;
    *(uint8_t*)0x7fff001fed12 = t260;
    *(uint8_t*)0x7fff001fed11 = t261;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x1812f8bbd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb89e4968eec81897;

    // 0x1812f8bc0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1812f8bd0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb89e4968eec81898;

    // 0x1812f8c2f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xad2110cd4ed3aa7f;

    // 0x1812f8c36: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2957;

    // 0x1812f8c49: cmp r15, r10
    *(bytes<0>*)<sym> = 0xad2110cd4ed3aa80;

    // 0x1812f8c4f: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1812f8c5a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xd3;
    *(uint8_t*)0x7fff001fee06 = 0xbc;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x59;
    *(uint8_t*)0x7fff001fee03 = 0x7b;
    *(uint8_t*)0x7fff001fee02 = 0x1c;
    *(uint8_t*)0x7fff001fee01 = 0x1e;
    *(uint64_t*)0x7fff001fee00 = v3000;

    // 0x1812f8c63: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t262;
    *(uint8_t*)0x7fff001fee1e = t263;
    *(uint8_t*)0x7fff001fee1d = t264;
    *(uint8_t*)0x7fff001fee1c = t265;
    *(uint8_t*)0x7fff001fee1b = t266;
    *(uint8_t*)0x7fff001fee1a = t267;
    *(uint8_t*)0x7fff001fee19 = t268;
    *(uint64_t*)0x7fff001fee18 = v3013;

    // 0x1812f8c6c: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v3026;

    // 0x1812f8c78: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t269;
    *(uint8_t*)0x7fff001fed2e = t270;
    *(uint8_t*)0x7fff001fed2d = t271;
    *(uint8_t*)0x7fff001fed2c = t272;
    *(uint8_t*)0x7fff001fed2b = t273;
    *(uint8_t*)0x7fff001fed2a = t274;
    *(uint8_t*)0x7fff001fed29 = t275;
    *(uint64_t*)0x7fff001fed28 = v3039;

    // 0x1812f8c87: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t276;
    *(uint8_t*)0x7fff001fedbe = t277;
    *(uint8_t*)0x7fff001fedbd = t278;
    *(uint8_t*)0x7fff001fedbc = t279;
    *(uint8_t*)0x7fff001fedbb = t280;
    *(uint8_t*)0x7fff001fedba = t281;
    *(uint8_t*)0x7fff001fedb9 = t282;
    *(uint64_t*)0x7fff001fedb8 = v3052;

    // 0x1812f8c93: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t283;
    *(uint8_t*)0x7fff001fecfe = t284;
    *(uint8_t*)0x7fff001fecfd = t285;
    *(uint8_t*)0x7fff001fecfc = t286;
    *(uint8_t*)0x7fff001fecfb = t287;
    *(uint8_t*)0x7fff001fecfa = t288;
    *(uint8_t*)0x7fff001fecf9 = t289;
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x1812f8ca2: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t290;
    *(uint8_t*)0x7fff001fed06 = t291;
    *(uint8_t*)0x7fff001fed05 = t292;
    *(uint8_t*)0x7fff001fed04 = t293;
    *(uint8_t*)0x7fff001fed03 = t294;
    *(uint8_t*)0x7fff001fed02 = t295;
    *(uint8_t*)0x7fff001fed01 = t296;
    *(uint64_t*)0x7fff001fed00 = v3078;

    // 0x1812f8cb1: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t297;
    *(uint8_t*)0x7fff001fecf6 = t298;
    *(uint8_t*)0x7fff001fecf5 = t299;
    *(uint8_t*)0x7fff001fecf4 = t300;
    *(uint8_t*)0x7fff001fecf3 = t301;
    *(uint8_t*)0x7fff001fecf2 = t302;
    *(uint8_t*)0x7fff001fecf1 = t303;
    *(uint64_t*)0x7fff001fecf0 = v3091;

    // 0x1812f8cc8: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t304;
    *(uint8_t*)0x7fff001fed26 = t305;
    *(uint8_t*)0x7fff001fed25 = t306;
    *(uint8_t*)0x7fff001fed24 = t307;
    *(uint8_t*)0x7fff001fed23 = t308;
    *(uint8_t*)0x7fff001fed22 = t309;
    *(uint8_t*)0x7fff001fed21 = t310;
    *(uint64_t*)0x7fff001fed20 = v3106;

    // 0x1812f8cd7: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3119;

    // 0x1812f8cfc: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xf6;
    *(uint8_t*)0x7fff001fed46 = 0x7a;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0x74;
    *(uint8_t*)0x7fff001fed43 = 0x6f;
    *(uint8_t*)0x7fff001fed42 = 0x6e;
    *(uint8_t*)0x7fff001fed41 = 0xe2;
    *(uint64_t*)0x7fff001fed40 = v3172;

    // 0x1812f8d45: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3245;

    // 0x1812f8df3: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3134;

    // 0x1812f8e2c: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x5;
    *(uint8_t*)0x7fff001fed1e = 0x56;
    *(uint8_t*)0x7fff001fed1d = 0x6e;
    *(uint8_t*)0x7fff001fed1c = 0x82;
    *(uint8_t*)0x7fff001fed1b = 0xf5;
    *(uint8_t*)0x7fff001fed1a = 0x7e;
    *(uint8_t*)0x7fff001fed19 = 0x39;
    *(uint64_t*)0x7fff001fed18 = v3515;

    // 0x1812f8e81: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x41ffcdd8a986c0f4;

    // 0x1812f8e91: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3631;

    // 0x1812f8f25: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t311;
    *(uint8_t*)0x7fff001fed66 = t312;
    *(uint8_t*)0x7fff001fed65 = t313;
    *(uint8_t*)0x7fff001fed64 = t314;
    *(uint8_t*)0x7fff001fed63 = t315;
    *(uint8_t*)0x7fff001fed62 = t316;
    *(uint8_t*)0x7fff001fed61 = t317;
    *(uint64_t*)0x7fff001fed60 = v3802;

    // 0x1812f8f43: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t318;
    *(uint8_t*)0x7fff001fed5e = t319;
    *(uint8_t*)0x7fff001fed5d = t320;
    *(uint8_t*)0x7fff001fed5c = t321;
    *(uint8_t*)0x7fff001fed5b = t322;
    *(uint8_t*)0x7fff001fed5a = t323;
    *(uint8_t*)0x7fff001fed59 = t324;
    *(uint64_t*)0x7fff001fed58 = v3840;

    // 0x1812f8f54: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3864;

    // 0x1812f8f7c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
    *(uint64_t*)0x7fff001fee20 = v3104;

    // 0x1812f8fb4: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t332;
    *(uint8_t*)0x7fff001fed6e = t333;
    *(uint8_t*)0x7fff001fed6d = t334;
    *(uint8_t*)0x7fff001fed6c = t335;
    *(uint8_t*)0x7fff001fed6b = t336;
    *(uint8_t*)0x7fff001fed6a = t337;
    *(uint8_t*)0x7fff001fed69 = t338;
    *(uint64_t*)0x7fff001fed68 = v3990;

    // 0x1812f8fea: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4052;

    // 0x1812f8ff8: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t339;
    *(uint8_t*)0x7fff001fed3e = t340;
    *(uint8_t*)0x7fff001fed3d = t341;
    *(uint8_t*)0x7fff001fed3c = t342;
    *(uint8_t*)0x7fff001fed3b = t343;
    *(uint8_t*)0x7fff001fed3a = t344;
    *(uint8_t*)0x7fff001fed39 = t345;
    *(uint64_t*)0x7fff001fed38 = v4081;

    // 0x1812f90cd: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x3a;

    // 0x1812f90e6: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4360;

    // 0x1812f912f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc7793c1f035f2239;

    // 0x1812f9142: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4467;

    // 0x1812f9196: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x363ac9d87f763726;

    // 0x1812f919c: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x1e;
    *(uint8_t*)0x7fff001fed96 = 0x7;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x3a;
    *(uint8_t*)0x7fff001fed93 = 0xe0;
    *(uint8_t*)0x7fff001fed92 = 0x92;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x1812f926c: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4814;

    // 0x1812f92b5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1d987d3a82642fad;

    // 0x1812f92f8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x6;
    *(uint8_t*)0x7fff001fed7e = 0x55;
    *(uint8_t*)0x7fff001fed7d = 0x3;
    *(uint8_t*)0x7fff001fed7c = 0xfa;
    *(uint8_t*)0x7fff001fed7b = 0x52;
    *(uint8_t*)0x7fff001fed7a = 0x6c;
    *(uint8_t*)0x7fff001fed79 = 0xd2;
    *(uint64_t*)0x7fff001fed78 = v4981;

    // 0x1812f932f: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4928;

    // 0x1812f933d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x54;
    *(uint8_t*)0x7fff001fedde = 0x64;
    *(uint8_t*)0x7fff001feddd = 0x40;
    *(uint8_t*)0x7fff001feddc = 0xa8;
    *(uint8_t*)0x7fff001feddb = 0xd7;
    *(uint8_t*)0x7fff001fedda = 0x7c;
    *(uint8_t*)0x7fff001fedd9 = 0x14;
    *(uint64_t*)0x7fff001fedd8 = v5084;

    // 0x1812f9352: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5117;

    // 0x1812f935a: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5135;

    // 0x1812f9369: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5155;

    // 0x1812f9374: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5180;

    // 0x1812f9382: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t346;
    *(uint8_t*)0x7fff001fed9e = t347;
    *(uint8_t*)0x7fff001fed9d = t348;
    *(uint8_t*)0x7fff001fed9c = t349;
    *(uint8_t*)0x7fff001fed9b = t350;
    *(uint8_t*)0x7fff001fed9a = t351;
    *(uint8_t*)0x7fff001fed99 = t352;
    *(uint64_t*)0x7fff001fed98 = v5202;

    // 0x1812f9398: mov eax, r11d
    *(bytes<0>*)<sym> = t353;

    // 0x1812f939b: or eax, r8d
    *(bytes<0>*)<sym> = t354;

    // 0x1812f939e: lea edi, [r8 + r11*2]
    *(bytes<0>*)<sym> = t355;

    // 0x1812f93a2: sub edi, eax
    *(bytes<0>*)<sym> = t356;

    // 0x1812f93a4: lea esi, [r11 + r8]
    *(bytes<0>*)<sym> = t357;

    // 0x1812f93aa: sub esi, eax
    *(bytes<0>*)<sym> = t358;

    // 0x1812f93ac: lea r14d, [r11 + 1]
    *(bytes<0>*)<sym> = t359;

    // 0x1812f93b2: and esi, r14d
    *(bytes<0>*)<sym> = t360;

    // 0x1812f93b8: inc eax
    *(bytes<0>*)<sym> = t361;

    // 0x1812f93bc: sub eax, esi
    *(bytes<0>*)<sym> = t362;

    // 0x1812f93c3: mov r13d, r11d
    *(bytes<0>*)<sym> = t353;

    // 0x1812f93c6: and r13d, esi
    *(bytes<0>*)<sym> = t363;

    // 0x1812f93c9: and edx, esi
    *(bytes<0>*)<sym> = t364;

    // 0x1812f93cb: and ebx, esi
    *(bytes<0>*)<sym> = t365;

    // 0x1812f93cd: and r14d, esi
    *(bytes<0>*)<sym> = t366;

    // 0x1812f93d0: and edi, esi
    *(bytes<0>*)<sym> = t367;

    // 0x1812f93d2: and eax, esi
    *(bytes<0>*)<sym> = t368;

    // 0x1812f93d4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v5344;

    // 0x1812f93e3: mov eax, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x1812f93e6: and eax, esi
    *(bytes<0>*)<sym> = t377;

    // 0x1812f93e8: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = t378;
    *(uint8_t*)0x7fff001fedee = t379;
    *(uint8_t*)0x7fff001feded = t380;
    *(uint8_t*)0x7fff001fedec = t381;
    *(uint32_t*)0x7fff001fedec = v5381;

    // 0x1812f93eb: mov r10d, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x1812f93ee: or r10d, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x1812f93f4: cmp r13d, edx
    *(bytes<0>*)<sym> = t383;

    // 0x1812f93fb: lea ecx, [r9 + r8]
    *(bytes<0>*)<sym> = t384;

    // 0x1812f93ff: add ecx, r15d
    *(bytes<0>*)<sym> = t385;

    // 0x1812f9404: and eax, esi
    *(bytes<0>*)<sym> = t386;

    // 0x1812f9406: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = t387;
    *(uint8_t*)0x7fff001fedfe = t388;
    *(uint8_t*)0x7fff001fedfd = t389;
    *(uint8_t*)0x7fff001fedfc = t390;
    *(uint32_t*)0x7fff001fedfc = v5438;

    // 0x1812f9409: sub ecx, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x1812f940f: cmp r14d, edi
    *(bytes<0>*)<sym> = t392;

    // 0x1812f9416: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5477;

    // 0x1812f941c: cmp ebx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x1812f9421: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = t394;
    *(uint32_t*)0x7fff001fedf0 = t395;

    // 0x1812f9424: sub ecx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x1812f9428: and eax, esi
    *(bytes<0>*)<sym> = t397;

    // 0x1812f942a: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t398;
    *(uint8_t*)0x7fff001fedfa = t399;
    *(uint8_t*)0x7fff001fedf9 = t400;
    *(uint8_t*)0x7fff001fedf8 = t401;
    *(uint32_t*)0x7fff001fedf8 = v5525;

    // 0x1812f942f: cmp r13d, r14d
    *(bytes<0>*)<sym> = t402;

    // 0x1812f9435: add eax, r9d
    *(bytes<0>*)<sym> = t403;

    // 0x1812f9438: and eax, 0x3f
    *(bytes<0>*)<sym> = t404;

    // 0x1812f943b: add r12d, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x1812f943e: lea edx, [r12 + rax]
    *(bytes<0>*)<sym> = t406;

    // 0x1812f9445: and r14d, esi
    *(bytes<0>*)<sym> = t407;

    // 0x1812f9448: and ecx, eax
    *(bytes<0>*)<sym> = t408;

    // 0x1812f9451: cmp ebx, edi
    *(bytes<0>*)<sym> = t409;

    // 0x1812f9457: add ecx, r13d
    *(bytes<0>*)<sym> = t410;

    // 0x1812f945a: sub edx, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x1812f945c: and esi, edx
    *(bytes<0>*)<sym> = t412;

    // 0x1812f9465: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
    *(uint64_t*)0x7fff001fee20 = v5656;

    // 0x1812f9471: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t420;
    *(uint8_t*)0x7fff001fee1e = t421;
    *(uint8_t*)0x7fff001fee1d = t422;
    *(uint8_t*)0x7fff001fee1c = t423;
    *(uint8_t*)0x7fff001fee1b = t424;
    *(uint8_t*)0x7fff001fee1a = t425;
    *(uint8_t*)0x7fff001fee19 = t426;
    *(uint64_t*)0x7fff001fee18 = v5676;

    // 0x1812f947c: mov ebx, edi
    *(bytes<0>*)<sym> = t427;

    // 0x1812f947e: or ebx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x1812f9480: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = t429;
    *(uint8_t*)0x7fff001fedf6 = t430;
    *(uint8_t*)0x7fff001fedf5 = t431;
    *(uint8_t*)0x7fff001fedf4 = t432;
    *(uint32_t*)0x7fff001fedf4 = v5706;

    // 0x1812f9489: cmp dword ptr [rbp - 0x44], ebx
    *(bytes<0>*)<sym> = t433;

    // 0x1812f9490: add r8d, r15d
    *(bytes<0>*)<sym> = t434;

    // 0x1812f9495: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t435;

    // 0x1812f949f: and edx, r15d
    *(bytes<0>*)<sym> = t436;

    // 0x1812f94a2: or edx, r9d
    *(bytes<0>*)<sym> = t437;

    // 0x1812f94a8: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = t438;

    // 0x1812f94af: mov r15d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t395;

    // 0x1812f94b3: add r10d, r15d
    *(bytes<0>*)<sym> = t439;

    // 0x1812f94b6: neg r10d
    *(bytes<0>*)<sym> = t440;

    // 0x1812f94bc: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t441;

    // 0x1812f94c7: and r8d, r15d
    *(bytes<0>*)<sym> = t442;

    // 0x1812f94ca: or r8d, r9d
    *(bytes<0>*)<sym> = t443;

    // 0x1812f94d0: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t444;

    // 0x1812f94db: and r9d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t445;

    // 0x1812f94e1: cmp eax, r14d
    *(bytes<0>*)<sym> = t446;

    // 0x1812f94e7: or ebx, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x1812f94ec: cmp esi, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1812f950a: mov qword ptr [rsi + r9], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5921;

    // 0x1812f9510: test ecx, ecx
    *(bytes<0>*)<sym> = v5623;

    // 0x1812f9516: and esi, r13d
    *(bytes<0>*)<sym> = t449;

    // 0x1812f9519: or esi, eax
    *(bytes<0>*)<sym> = t450;

    // 0x1812f951b: add r8d, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t451;

    // 0x1812f951f: add r8d, esi
    *(bytes<0>*)<sym> = t452;

    // 0x1812f9522: add edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t453;

    // 0x1812f9525: add edi, edx
    *(bytes<0>*)<sym> = t454;

    // 0x1812f9527: add edi, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x1812f9529: sub edi, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x1812f9677: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0x64;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0xa8;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0x7c;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v6353;

    // 0x1812f9682: mov qword ptr [r13 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t457;
    *(uint8_t*)0x7fff001fee7e = t458;
    *(uint8_t*)0x7fff001fee7d = t459;
    *(uint8_t*)0x7fff001fee7c = t460;
    *(uint8_t*)0x7fff001fee7b = t461;
    *(uint8_t*)0x7fff001fee7a = t462;
    *(uint8_t*)0x7fff001fee79 = t463;
    *(uint64_t*)0x7fff001fee78 = v6368;

    // 0x1812f9686: mov qword ptr [r13 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6101;

    // 0x1812f968a: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t464;
    *(uint8_t*)0x7fff001feec6 = t465;
    *(uint8_t*)0x7fff001feec5 = t466;
    *(uint8_t*)0x7fff001feec4 = t467;
    *(uint8_t*)0x7fff001feec3 = t468;
    *(uint8_t*)0x7fff001feec2 = t469;
    *(uint8_t*)0x7fff001feec1 = t470;
    *(uint64_t*)0x7fff001feec0 = v6206;

    // 0x1812f9691: mov qword ptr [r13 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t471;
    *(uint8_t*)0x7fff001feefe = t472;
    *(uint8_t*)0x7fff001feefd = t473;
    *(uint8_t*)0x7fff001feefc = t474;
    *(uint8_t*)0x7fff001feefb = t475;
    *(uint8_t*)0x7fff001feefa = t476;
    *(uint8_t*)0x7fff001feef9 = t477;
    *(uint64_t*)0x7fff001feef8 = v6284;

    // 0x1812f9698: mov qword ptr [r13 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t478;
    *(uint8_t*)0x7fff001fef0e = t479;
    *(uint8_t*)0x7fff001fef0d = t480;
    *(uint8_t*)0x7fff001fef0c = t481;
    *(uint8_t*)0x7fff001fef0b = t482;
    *(uint8_t*)0x7fff001fef0a = t483;
    *(uint8_t*)0x7fff001fef09 = t484;
    *(uint64_t*)0x7fff001fef08 = v6316;

    // 0x1812f96a6: movzx eax, al
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x1812f96b3: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v6456;

    // 0x1812f978c: mov qword ptr [r13 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v6656;

    // 0x1812f97ff: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6781;

    // 0x1812f9832: mov qword ptr [r13 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6834;

    // 0x1803f013a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1803f013f;

    // 0x1803f0147: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1803f014c;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t494;
    *(uint8_t*)0x7fff001feff6 = t495;
    *(uint8_t*)0x7fff001feff5 = t496;
    *(uint8_t*)0x7fff001feff4 = t497;
    *(uint8_t*)0x7fff001feff3 = t498;
    *(uint8_t*)0x7fff001feff2 = t499;
    *(uint8_t*)0x7fff001feff1 = t500;
    *(uint64_t*)0x7fff001feff0 = v7033;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t501;
    *(uint8_t*)0x7fff001fefee = t502;
    *(uint8_t*)0x7fff001fefed = t503;
    *(uint8_t*)0x7fff001fefec = t504;
    *(uint8_t*)0x7fff001fefeb = t505;
    *(uint8_t*)0x7fff001fefea = t506;
    *(uint8_t*)0x7fff001fefe9 = t507;
    *(uint64_t*)0x7fff001fefe8 = v7037;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t508;
    *(uint8_t*)0x7fff001fefe6 = t509;
    *(uint8_t*)0x7fff001fefe5 = t510;
    *(uint8_t*)0x7fff001fefe4 = t511;
    *(uint8_t*)0x7fff001fefe3 = t512;
    *(uint8_t*)0x7fff001fefe2 = t513;
    *(uint8_t*)0x7fff001fefe1 = t514;
    *(uint64_t*)0x7fff001fefe0 = v7057;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7047;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t515;
    *(uint8_t*)0x7fff001fefd6 = t516;
    *(uint8_t*)0x7fff001fefd5 = t517;
    *(uint8_t*)0x7fff001fefd4 = t518;
    *(uint8_t*)0x7fff001fefd3 = t519;
    *(uint8_t*)0x7fff001fefd2 = t520;
    *(uint8_t*)0x7fff001fefd1 = t521;
    *(uint64_t*)0x7fff001fefd0 = v7053;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t522;
    *(uint8_t*)0x7fff001fefce = t523;
    *(uint8_t*)0x7fff001fefcd = t524;
    *(uint8_t*)0x7fff001fefcc = t525;
    *(uint8_t*)0x7fff001fefcb = t526;
    *(uint8_t*)0x7fff001fefca = t527;
    *(uint8_t*)0x7fff001fefc9 = t528;
    *(uint64_t*)0x7fff001fefc8 = v7011;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t529;
    *(uint8_t*)0x7fff001fefc6 = t530;
    *(uint8_t*)0x7fff001fefc5 = t531;
    *(uint8_t*)0x7fff001fefc4 = t532;
    *(uint8_t*)0x7fff001fefc3 = t533;
    *(uint8_t*)0x7fff001fefc2 = t534;
    *(uint8_t*)0x7fff001fefc1 = t535;
    *(uint64_t*)0x7fff001fefc0 = v7067;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t536;
    *(uint8_t*)0x7fff001fefbe = t537;
    *(uint8_t*)0x7fff001fefbd = t538;
    *(uint8_t*)0x7fff001fefbc = t539;
    *(uint8_t*)0x7fff001fefbb = t540;
    *(uint8_t*)0x7fff001fefba = t541;
    *(uint8_t*)0x7fff001fefb9 = t542;
    *(uint64_t*)0x7fff001fefb8 = v7045;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7199;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7199;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v7193;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7298;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t550;
    *(uint8_t*)0x7fff001fef86 = t551;
    *(uint8_t*)0x7fff001fef85 = t552;
    *(uint8_t*)0x7fff001fef84 = t553;
    *(uint8_t*)0x7fff001fef83 = t554;
    *(uint8_t*)0x7fff001fef82 = t555;
    *(uint8_t*)0x7fff001fef81 = t556;
    *(uint64_t*)0x7fff001fef80 = v7195;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7317;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t559;
    *(uint8_t*)0x7fff001fefa6 = t560;
    *(uint8_t*)0x7fff001fefa5 = t561;
    *(uint8_t*)0x7fff001fefa4 = t562;
    *(uint8_t*)0x7fff001fefa3 = t563;
    *(uint8_t*)0x7fff001fefa2 = t564;
    *(uint8_t*)0x7fff001fefa1 = t565;
    *(uint64_t*)0x7fff001fefa0 = v7039;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;
```
