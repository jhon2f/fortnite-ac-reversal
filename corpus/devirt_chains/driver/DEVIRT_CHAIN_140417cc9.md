# Devirtualized pseudocode — chain driver_140417cc9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140417cc9` |
| seed | `0xa82c5cf79690bfbf` |
| insns_emulated | `3942` |
| expected_insns | `1260` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd34b71dd7411cafa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 6491 |
| stmts after lifting | 2596 |
| constant-only writes before fold | 1340 |
| constant-only writes after fold  | 1340 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 769 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xeeef6d80d565bf28
   rcx = 0x59a0c1e2858019e6
   rdx = 0xd34b71dd7411b6b8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd34b71dd7411cafc
```

## CSE common sub-expressions

```
    t1 = (v2915 - v3062)
    t2 = concat(v3144, v3145, v3146, v3147, v3673, v3674, v3675, v3676)
    t3 = (v3766 - v3781)
    t4 = (v3791 + v3783)
    t5 = (v3772 + v3801)
    t6 = (v3807 - v3814)
    t7 = (v3830 + v3822)
    t8 = (v3842 - v3814)
    t9 = (v3851 - v3859)
   t10 = (v3871 + v3863)
   t11 = (v3801 + v3781)
   t12 = (v3881 + v3859)
   t13 = (v3897 + v3889)
   t14 = (v3899 + v3907)
   t15 = (v5335 ^ v5331)
   t16 = (v5337 * v5331)
   t17 = (v5348 >> 0x3c)
   t18 = (v5374 >> 0x20)
   t19 = zext<?>(v5385)
   t20 = (v5378 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
   t21 = (v5388 ^ v5344)
   t22 = (v5405 * v5331)
   t23 = (v5418 ^ v5416)
   t24 = (v5420 * v5416)
   t25 = (v5431 >> 0x3c)
   t26 = (v5440 >> 0x20)
   t27 = zext<?>(v5451)
   t28 = (v5444 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t29 = (v5454 ^ v5427)
   t30 = (v5461 * v5416)
   t31 = (v5412 ^ v5468)
   t32 = (v5479 ^ v5472)
   t33 = (v5490 ^ v5488)
   t34 = (v5492 * v5488)
   t35 = (v5503 >> 0x3c)
   t36 = (v5512 >> 0x20)
   t37 = zext<?>(v5523)
   t38 = (v5516 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
   t39 = (v5526 ^ v5499)
   t40 = (v5533 * v5488)
   t41 = (v5540 ^ v5468)
   t42 = (v5551 ^ v5544)
   t43 = (v5553 | v5481)
   t44 = concat(extract<63:8>(v5544), ((v5617 == 1) ? 0x1 : 0x0))
   t45 = concat(extract<63:8>(v5544), (((v5617 == 1) ? 0x1 : 0x0) & 0x1))
   t46 = (v5630 ^ v5628)
   t47 = (v5632 * v5628)
   t48 = (v5643 >> 0x3c)
   t49 = (v5652 >> 0x20)
   t50 = zext<?>(v5663)
   t51 = (v5656 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
   t52 = (v5666 ^ v5639)
   t53 = (v5673 * v5628)
   t54 = (v5680 ^ v5468)
   t55 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5706)
   t57 = zext<?>(v5709)
   t58 = (v5732 ^ v5730)
   t59 = (v5734 * v5730)
   t60 = (v5745 >> 0x3c)
   t61 = (v5754 >> 0x20)
   t62 = zext<?>(v5765)
   t63 = (v5758 >> (zext<64>(extract<7:0>(v5747)) & 0x3f))
   t64 = (v5768 ^ v5741)
   t65 = (v5775 * v5730)
   t66 = (v5782 ^ v5468)
   t67 = (v5804 - v4876)
   t68 = (v5806 - v5097)
   t69 = (v5822 - v5608)
   t70 = (v5838 + v5830)
   t71 = (v5840 * v5717)
   t72 = (v5870 + v5864)
   t73 = zext<?>(v5899)
   t74 = zext<?>(v5902)
   t75 = zext<?>(v5910)
   t76 = zext<?>(v5919)
   t77 = zext<?>(v5924)
   t78 = zext<?>(v5932)
   t79 = zext<?>(v5941)
   t80 = zext<?>(v5944)
   t81 = zext<?>(v5953)
   t82 = (v5961 >> 0x16)
   t83 = (v5970 >> 0x15)
   t84 = zext<?>(v5990)
   t85 = concat(0x0, ((v6007 == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, (((~(v6024) & ~(v6028)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v6032)
   t88 = zext<?>(v6043)
   t89 = zext<?>(v6048)
   t90 = zext<?>(v6057)
   t91 = (v6058 << 0x16)
   t92 = (v5954 | v6068)
   t93 = zext<?>(v6084)
   t94 = zext<?>(v6092)
   t95 = (v6100 >> 0x2c)
   t96 = (v6109 >> 0x2b)
   t97 = zext<?>(v6118)
   t98 = concat(0x0, ((v6135 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((v6155 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v6159)
  t101 = zext<?>(v6167)
  t102 = zext<?>(v6175)
  t103 = zext<?>(v6183)
  t104 = concat(0x0, ((v6204 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6208)
  t106 = concat(0x0, (((~(v6225) & ~(v6229)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6233)
  t108 = zext<?>(v6241)
  t109 = zext<?>(v6249)
  t110 = zext<?>(v6258)
  t111 = zext<?>(v6267)
  t112 = (v6268 << 0x2c)
  t113 = (v6075 & v6283)
  t114 = (v6285 | v6276)
  t115 = (v6318 - v6292)
  t116 = (v6342 - v6334)
  t117 = (v6310 + v6344)
  t118 = (v6320 - v6364)
  t119 = (v6397 - v6334)
  t120 = (v6410 - v6360)
  t121 = (v6334 + v6360)
  t122 = (v6438 + v6440)
  t123 = (v6372 - v6440)
  t124 = zext<?>(v6502)
  t125 = zext<?>(v6505)
  t126 = zext<?>(v6513)
  t127 = zext<?>(v6522)
  t128 = zext<?>(v6527)
  t129 = zext<?>(v6535)
  t130 = zext<?>(v6544)
  t131 = zext<?>(v6553)
  t132 = zext<?>(v6562)
  t133 = (v6570 >> 0x1b)
  t134 = (v6579 >> 0x1a)
  t135 = zext<?>(v6588)
  t136 = concat(0x0, ((v6605 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((~(v6622) & ~(v6626)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6630)
  t139 = zext<?>(v6641)
  t140 = zext<?>(v6646)
  t141 = zext<?>(v6654)
  t142 = zext<?>(v6663)
  t143 = zext<?>(v6672)
  t144 = (v6664 << 0x1b)
  t145 = (v6563 | v6680)
  t146 = (v6694 >> 0x36)
  t147 = (v6500 >> 0x35)
  t148 = zext<?>(v6710)
  t149 = concat(0x0, ((v6727 == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, ((v6747 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6751)
  t152 = zext<?>(v6759)
  t153 = zext<?>(v6767)
  t154 = zext<?>(v6775)
  t155 = concat(0x0, ((v6796 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6800)
  t157 = concat(0x0, (((~(v6817) & ~(v6821)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6825)
  t159 = zext<?>(v6833)
  t160 = zext<?>(v6842)
  t161 = zext<?>(v6851)
  t162 = (v6687 & v6860)
  t163 = (v6862 - v6334)
  t164 = zext<?>(v6877)
  t165 = (v6878 << 0x36)
  t166 = (v6869 + v6886)
  t167 = (v6893 - v6360)
  t168 = (v6909 - v6434)
  t169 = (v6490 + v6945)
  t170 = (v6937 - v6945)
  t171 = (v6957 * v5710)
  t172 = (v6965 + v6949)
  t173 = (v7575 | v7562)
  t174 = (v7591 - v7542)
  t175 = (v7607 - v7542)
  t176 = (v7542 + v7603)
  t177 = (v7609 - v7603)
  t178 = (v7625 * v7582)
  t179 = (v7633 + v7617)
  t180 = (v7754 - v7706)
  t181 = (v7756 - v7750)
  t182 = (v7772 * v7582)
  t183 = (v7780 + v7764)
  t184 = (v7822 | v7549)
  t185 = (v7869 * v7814)
  t186 = (v7899 - v7688)
  t187 = (v7901 - v7679)
  t188 = (v7917 + v7909)
  t189 = (v7582 | v7601)
  t190 = (v7929 * v7919)
  t191 = (v7936 + v7713)
  t192 = (v7983 - v7976)
  t193 = (v8057 - v8049)
  t194 = zext<?>(v8113)
  t195 = zext<?>(v8116)
  t196 = zext<?>(v8124)
  t197 = zext<?>(v8135)
  t198 = zext<?>(v8140)
  t199 = zext<?>(v8148)
  t200 = zext<?>(v8157)
  t201 = zext<?>(v8160)
  t202 = zext<?>(v8169)
  t203 = (v8177 >> 0x14)
  t204 = zext<?>(v8186)
  t205 = concat(0x0, ((v8203 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((~(v8220) & ~(v8224)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v8228)
  t208 = zext<?>(v8250)
  t209 = zext<?>(v8268)
  t210 = zext<?>(v8279)
  t211 = zext<?>(v8288)
  t212 = (v8289 << 0x15)
  t213 = (v8170 | v8301)
  t214 = zext<?>(v8315)
  t215 = zext<?>(v8323)
  t216 = (v8331 >> 0x2a)
  t217 = (v8340 >> 0x29)
  t218 = zext<?>(v8349)
  t219 = concat(0x0, ((v8369 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8373)
  t221 = zext<?>(v8376)
  t222 = concat(0x0, ((v8395 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v8403)
  t224 = concat(0x0, (((~(v8420) & ~(v8424)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v8435)
  t226 = concat(0x0, ((v8442 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v8453)
  t228 = (v8462 & v8308)
  t229 = zext<?>(v8471)
  t230 = zext<?>(v8474)
  t231 = zext<?>(v8482)
  t232 = zext<?>(v8492)
  t233 = zext<?>(v8497)
  t234 = zext<?>(v8505)
  t235 = zext<?>(v8514)
  t236 = zext<?>(v8523)
  t237 = (v8515 << 0x2a)
  t238 = (v8464 | v8531)
  t239 = (v8545 >> 0x3e)
  t240 = (v8111 >> 0x3f)
  t241 = zext<?>(v8561)
  t242 = concat(extract<63:8>(v8562), (extract<7:0>(v8561) ^ v3964))
  t243 = concat(0x1567, ((v8578 == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, (((v8369 == 1) ? 0x1 : 0x0) & v8263))
  t245 = concat(0x0, (((v8395 == 1) ? 0x1 : 0x0) | (((v8369 == 1) ? 0x1 : 0x0) & v8263)))
  t246 = concat(extract<63:8>(v8547), ((v8605 == 1) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v8547), (((v8605 == 1) ? 0x1 : 0x0) & (((v8395 == 1) ? 0x1 : 0x0) | (((v8369 == 1) ? 0x1 : 0x0) & v8263))))
  t248 = concat(extract<63:8>(v8547), ((((v8605 == 1) ? 0x1 : 0x0) & (((v8395 == 1) ? 0x1 : 0x0) | (((v8369 == 1) ? 0x1 : 0x0) & v8263))) | ((v8578 == 1) ? 0x1 : 0x0)))
  t249 = concat(extract<63:8>(v8547), (((((v8605 == 1) ? 0x1 : 0x0) & (((v8395 == 1) ? 0x1 : 0x0) | (((v8369 == 1) ? 0x1 : 0x0) & v8263))) | ((v8578 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8561) ^ v3964)))
  t250 = concat(0x0, (((v8442 == 1) ? 0x1 : 0x0) & v8448))
  t251 = concat(0x0, ((((~(v8420) & ~(v8424)) == 1) ? 0x1 : 0x0) | (((v8442 == 1) ? 0x1 : 0x0) & v8448)))
  t252 = zext<?>(v8644)
  t253 = zext<?>(v8653)
  t254 = concat(extract<63:8>(v8454), ((v8667 == 1) ? 0x1 : 0x0))
  t255 = concat(extract<63:8>(v8454), (((v8667 == 1) ? 0x1 : 0x0) & ((((~(v8420) & ~(v8424)) == 1) ? 0x1 : 0x0) | (((v8442 == 1) ? 0x1 : 0x0) & v8448))))
  t256 = concat(extract<63:8>(v8753), (((~(v8680) & ~(v8684)) == 1) ? 0x1 : 0x0))
  t257 = concat(extract<63:8>(v8753), ((((~(v8680) & ~(v8684)) == 1) ? 0x1 : 0x0) | (((v8667 == 1) ? 0x1 : 0x0) & ((((~(v8420) & ~(v8424)) == 1) ? 0x1 : 0x0) | (((v8442 == 1) ? 0x1 : 0x0) & v8448)))))
  t258 = concat(extract<63:8>(v8753), (((((~(v8680) & ~(v8684)) == 1) ? 0x1 : 0x0) | (((v8667 == 1) ? 0x1 : 0x0) & ((((~(v8420) & ~(v8424)) == 1) ? 0x1 : 0x0) | (((v8442 == 1) ? 0x1 : 0x0) & v8448)))) ^ (((((v8605 == 1) ? 0x1 : 0x0) & (((v8395 == 1) ? 0x1 : 0x0) | (((v8369 == 1) ? 0x1 : 0x0) & v8263))) | ((v8578 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8561) ^ v3964))))
  t259 = zext<?>(v8783)
  t260 = (v8784 << 0x3f)
  t261 = ((extract<0:0>((v8538 >> 0x3f)) == 0) ? v8538 : (v8538 & (v8538 - 0x8000000000000000)))
  t262 = (v8794 - v8796)
  t263 = (v8798 - v8045)
  t264 = (v8806 + v8786)
  t265 = (v8836 - v8796)
  t266 = (v8838 - v8045)
  t267 = (v8854 - v8832)
  t268 = (v8886 - v8870)
  t269 = (v8878 + v8870)
  t270 = (v8888 - v8906)
  t271 = (v8896 + v8906)
  t272 = (v8910 * v8926)
  t273 = (v8918 + v8928)
  t274 = (v9001 - v8979)
  t275 = (v9025 + v9017)
  t276 = (v9027 * v8926)
  t277 = (v9061 + v9069)
  t278 = (v9247 * v8926)
  t279 = (v9301 + v9255)
  t280 = (v9317 + v9309)
  t281 = (v9319 + v8686)
  t282 = (v9477 * v9475)
  t283 = (v9483 >> 0x20)
  t284 = (v9492 >> 0x3c)
  t285 = (v9485 >> (zext<64>(extract<7:0>(v9494)) & 0x3f))
  t286 = (v9501 ^ v9479)
  t287 = (v9508 * v9475)
  t288 = (v9515 ^ v9473)
  t289 = concat(extract<63:8>(v9413), 0x0)
  t290 = (v9530 * v9519)
  t291 = (v9536 ^ v9473)
  t292 = (v9538 ^ v9532)
  t293 = (v9552 * v9519)
  t294 = (v9558 - v9554)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v2805)
  t380 = extract<55:48>(v2805)
  t381 = extract<47:40>(v2805)
  t382 = extract<39:32>(v2805)
  t383 = extract<31:24>(v2805)
  t384 = extract<23:16>(v2805)
  t385 = extract<15:8>(v2805)
  t386 = extract<63:56>(v2982)
  t387 = extract<55:48>(v2982)
  t388 = extract<47:40>(v2982)
  t389 = extract<39:32>(v2982)
  t390 = extract<31:24>(v2982)
  t391 = extract<23:16>(v2982)
  t392 = extract<15:8>(v2982)
  t393 = extract<63:56>(v2995)
  t394 = extract<55:48>(v2995)
  t395 = extract<47:40>(v2995)
  t396 = extract<39:32>(v2995)
  t397 = extract<31:24>(v2995)
  t398 = extract<23:16>(v2995)
  t399 = extract<15:8>(v2995)
  t400 = extract<63:56>(v3008)
  t401 = extract<55:48>(v3008)
  t402 = extract<47:40>(v3008)
  t403 = extract<39:32>(v3008)
  t404 = extract<31:24>(v3008)
  t405 = extract<23:16>(v3008)
  t406 = extract<15:8>(v3008)
  t407 = extract<63:56>(v3034)
  t408 = extract<55:48>(v3034)
  t409 = extract<47:40>(v3034)
  t410 = extract<39:32>(v3034)
  t411 = extract<31:24>(v3034)
  t412 = extract<23:16>(v3034)
  t413 = extract<15:8>(v3034)
  t414 = extract<63:56>(v3049)
  t415 = extract<55:48>(v3049)
  t416 = extract<47:40>(v3049)
  t417 = extract<39:32>(v3049)
  t418 = extract<31:24>(v3049)
  t419 = extract<23:16>(v3049)
  t420 = extract<15:8>(v3049)
  t421 = extract<63:56>(v3066)
  t422 = extract<55:48>(v3066)
  t423 = extract<47:40>(v3066)
  t424 = extract<39:32>(v3066)
  t425 = extract<31:24>(v3066)
  t426 = extract<23:16>(v3066)
  t427 = extract<15:8>(v3066)
  t428 = extract<63:56>(v3064)
  t429 = extract<55:48>(v3064)
  t430 = extract<47:40>(v3064)
  t431 = extract<39:32>(v3064)
  t432 = extract<31:24>(v3064)
  t433 = extract<23:16>(v3064)
  t434 = extract<15:8>(v3064)
  t435 = extract<63:56>(v3062)
  t436 = extract<55:48>(v3062)
  t437 = extract<47:40>(v3062)
  t438 = extract<39:32>(v3062)
  t439 = extract<31:24>(v3062)
  t440 = extract<23:16>(v3062)
  t441 = extract<15:8>(v3062)
  t442 = extract<63:56>(v3911)
  t443 = extract<55:48>(v3911)
  t444 = extract<47:40>(v3911)
  t445 = extract<39:32>(v3911)
  t446 = extract<31:24>(v3911)
  t447 = extract<23:16>(v3911)
  t448 = extract<15:8>(v3911)
  t449 = extract<31:0>(v5350)
  t450 = extract<31:0>(v5433)
  t451 = extract<31:0>(v5505)
  t452 = extract<31:0>(v5645)
  t453 = (v5684 - v5691)
  t454 = (((v5617 == 1) ? 0x1 : 0x0) & 0x1)
  t455 = zext<?>(v5705)
  t456 = (extract<31:0>(v5703) & v5706)
  t457 = extract<63:56>(v5710)
  t458 = extract<55:48>(v5710)
  t459 = extract<47:40>(v5710)
  t460 = extract<39:32>(v5710)
  t461 = extract<31:24>(v5709)
  t462 = extract<23:16>(v5709)
  t463 = extract<15:8>(v5709)
  t464 = extract<31:0>(v5747)
  t465 = extract<63:56>(v5786)
  t466 = extract<55:48>(v5786)
  t467 = extract<47:40>(v5786)
  t468 = extract<39:32>(v5786)
  t469 = extract<31:24>(v5786)
  t470 = extract<23:16>(v5786)
  t471 = extract<15:8>(v5786)
  t472 = extract<63:56>(v5878)
  t473 = extract<55:48>(v5878)
  t474 = extract<47:40>(v5878)
  t475 = extract<39:32>(v5878)
  t476 = extract<31:24>(v5878)
  t477 = extract<23:16>(v5878)
  t478 = extract<15:8>(v5878)
  t479 = extract<31:0>(v5333)
  t480 = (v5899 & 0x1ea9f7)
  t481 = (v5902 + v5902)
  t482 = extract<31:0>((v5897 + v5333))
  t483 = (v5919 & 0x3fffff)
  t484 = -(v5910)
  t485 = extract<31:0>((v5933 + v5333))
  t486 = (v5941 + 0x1ea9f7)
  t487 = (v5944 & 0x3fffff)
  t488 = extract<63:56>(v5972)
  t489 = extract<55:48>(v5972)
  t490 = extract<47:40>(v5972)
  t491 = extract<39:32>(v5972)
  t492 = extract<31:24>(v5972)
  t493 = extract<23:16>(v5972)
  t494 = extract<15:8>(v5972)
  t495 = (extract<31:0>(v5972) & 0x1f499e)
  t496 = (v5924 - 0x1ea9f7)
  t497 = (v5953 - v5924)
  t498 = (extract<31:0>(v5963) + extract<31:0>(v6013))
  t499 = extract<31:0>((v6033 + v6041))
  t500 = (v6043 - v5990)
  t501 = (v6048 - extract<31:0>(v6030))
  t502 = (v6043 & 0x3fffff)
  t503 = (v6057 & 0x3fffff)
  t504 = (extract<31:0>(v6111) & 0xd3ec8)
  t505 = (v6084 - 0xfa4cf)
  t506 = (v6032 & 0x3fffff)
  t507 = (extract<31:0>(v6157) & extract<31:0>(v6013))
  t508 = (v6159 | extract<31:0>(v6141))
  t509 = (v5990 | extract<31:0>(v6030))
  t510 = -(v6175)
  t511 = (v6183 & 0x3fffff)
  t512 = (extract<31:0>(v6206) & extract<31:0>(v6030))
  t513 = (v6092 - v6084)
  t514 = (extract<31:0>(v6231) | v6208)
  t515 = (v6233 | v6118)
  t516 = (v6167 + extract<31:0>(v6102))
  t517 = (v6249 - v6241)
  t518 = (v6258 + 0xe9f64)
  t519 = extract<63:56>(v6334)
  t520 = extract<55:48>(v6334)
  t521 = extract<47:40>(v6334)
  t522 = extract<39:32>(v6334)
  t523 = extract<31:24>(v6334)
  t524 = extract<23:16>(v6334)
  t525 = extract<15:8>(v6334)
  t526 = extract<63:56>(v6456)
  t527 = extract<55:48>(v6456)
  t528 = extract<47:40>(v6456)
  t529 = extract<39:32>(v6456)
  t530 = extract<31:24>(v6456)
  t531 = extract<23:16>(v6456)
  t532 = extract<15:8>(v6456)
  t533 = extract<31:0>(v6500)
  t534 = (v6502 & 0x11e3723)
  t535 = (v6505 + v6505)
  t536 = extract<31:0>((v6498 + v5333))
  t537 = (v6522 & 0x7ffffff)
  t538 = -(v6513)
  t539 = (v6535 + extract<31:0>(v5333))
  t540 = (v6544 + 0x11e3723)
  t541 = (v6553 & 0x7ffffff)
  t542 = (extract<31:0>(v6581) & 0x7e2a0f4)
  t543 = (v6527 - 0x11e3723)
  t544 = (v6562 - v6527)
  t545 = (extract<31:0>(v6572) + extract<31:0>(v6611))
  t546 = extract<31:0>((v6631 + v6639))
  t547 = (v6641 & 0x7ffffff)
  t548 = (v6641 - v6588)
  t549 = (v6654 - extract<31:0>(v6628))
  t550 = (0x7ffffff & v6663)
  t551 = (extract<31:0>(v6703) & 0x53)
  t552 = (v6646 - 0x7f1507a)
  t553 = (v6630 & 0x7ffffff)
  t554 = (extract<31:0>(v6749) & extract<31:0>(v6611))
  t555 = (v6751 | extract<31:0>(v6733))
  t556 = (v6588 | extract<31:0>(v6628))
  t557 = -(v6767)
  t558 = (v6775 & 0x7ffffff)
  t559 = (extract<31:0>(v6798) & extract<31:0>(v6628))
  t560 = (v6672 - v6646)
  t561 = (extract<31:0>(v6823) | v6800)
  t562 = (v6825 + v6710)
  t563 = (v6759 + extract<31:0>(v6696))
  t564 = (v6842 - v6833)
  t565 = (v6851 + 0x229)
  t566 = extract<63:56>(v6969)
  t567 = extract<55:48>(v6969)
  t568 = extract<47:40>(v6969)
  t569 = extract<39:32>(v6969)
  t570 = extract<31:24>(v6969)
  t571 = extract<23:16>(v6969)
  t572 = extract<15:8>(v6969)
  t573 = extract<63:56>(v7637)
  t574 = extract<55:48>(v7637)
  t575 = extract<47:40>(v7637)
  t576 = extract<39:32>(v7637)
  t577 = extract<31:24>(v7637)
  t578 = extract<23:16>(v7637)
  t579 = extract<15:8>(v7637)
  t580 = extract<63:56>(v7784)
  t581 = extract<55:48>(v7784)
  t582 = extract<47:40>(v7784)
  t583 = extract<39:32>(v7784)
  t584 = extract<31:24>(v7784)
  t585 = extract<23:16>(v7784)
  t586 = extract<15:8>(v7784)
  t587 = extract<63:56>(v7880)
  t588 = extract<55:48>(v7880)
  t589 = extract<47:40>(v7880)
  t590 = extract<39:32>(v7880)
  t591 = extract<31:24>(v7880)
  t592 = extract<23:16>(v7880)
  t593 = extract<15:8>(v7880)
  t594 = extract<63:56>(v7940)
  t595 = extract<55:48>(v7940)
  t596 = extract<47:40>(v7940)
  t597 = extract<39:32>(v7940)
  t598 = extract<31:24>(v7940)
  t599 = extract<23:16>(v7940)
  t600 = extract<15:8>(v7940)
  t601 = extract<63:56>(v8059)
  t602 = extract<55:48>(v8059)
  t603 = extract<47:40>(v8059)
  t604 = extract<39:32>(v8059)
  t605 = extract<31:24>(v8059)
  t606 = extract<23:16>(v8059)
  t607 = extract<15:8>(v8059)
  t608 = extract<31:0>(v8111)
  t609 = (v8113 & 0x4e2f9)
  t610 = (v8116 + v8116)
  t611 = extract<31:0>((v8133 + v8111))
  t612 = (v8135 & 0x1fffff)
  t613 = -(v8124)
  t614 = extract<31:0>((v8149 + v8111))
  t615 = (v8157 + 0x14e2f9)
  t616 = (v8160 & 0x1fffff)
  t617 = (extract<31:0>(v8179) & 0x3908f)
  t618 = (v8140 - 0x14e2f9)
  t619 = (v8169 - v8140)
  t620 = extract<31:0>(v8226)
  t621 = extract<63:56>(v8235)
  t622 = extract<55:48>(v8235)
  t623 = extract<47:40>(v8235)
  t624 = extract<39:32>(v8235)
  t625 = extract<31:24>(v8235)
  t626 = extract<23:16>(v8235)
  t627 = extract<15:8>(v8235)
  t628 = (extract<31:0>(v8248) + extract<31:0>(v8209))
  t629 = extract<31:0>(v8209)
  t630 = (0x11c847 + v8250)
  t631 = (v8268 - v8186)
  t632 = (v8279 - v8228)
  t633 = (v8268 & 0x1fffff)
  t634 = (v8288 & 0x1fffff)
  t635 = (extract<31:0>(v8342) & 0xaceb7)
  t636 = (v8250 & 0x1fffff)
  t637 = extract<31:0>(v8371)
  t638 = (v8373 & extract<31:0>(v8209))
  t639 = (v8315 - 0x11c847)
  t640 = (v8376 | extract<31:0>(v8401))
  t641 = (v8323 - v8315)
  t642 = (v8186 + v8228)
  t643 = (v8403 + extract<31:0>(v8333))
  t644 = extract<31:0>(v8451)
  t645 = (v8471 & v8228)
  t646 = (v8474 | extract<31:0>(v8426))
  t647 = extract<31:0>((v8454 + v8490))
  t648 = (v8492 & 0x1fffff)
  t649 = (v8492 - v8349)
  t650 = (v8505 - v8482)
  t651 = (0x1fffff & v8514)
  t652 = (extract<31:0>(v8554) ^ extract<31:0>(v8547))
  t653 = (v8497 - 0x15675b)
  t654 = (v8453 & 0x1fffff)
  t655 = (v8482 + v8349)
  t656 = -(v8644)
  t657 = (v8653 & 0x1fffff)
  t658 = (v8523 - v8497)
  t659 = extract<63:56>(v8686)
  t660 = extract<55:48>(v8686)
  t661 = extract<47:40>(v8686)
  t662 = extract<39:32>(v8686)
  t663 = extract<31:24>(v8686)
  t664 = extract<23:16>(v8686)
  t665 = extract<15:8>(v8686)
  t666 = extract<63:56>(v8701)
  t667 = extract<55:48>(v8701)
  t668 = extract<47:40>(v8701)
  t669 = extract<39:32>(v8701)
  t670 = extract<31:24>(v8701)
  t671 = extract<23:16>(v8701)
  t672 = extract<15:8>(v8701)
  t673 = extract<63:56>(v8714)
  t674 = extract<55:48>(v8714)
  t675 = extract<47:40>(v8714)
  t676 = extract<39:32>(v8714)
  t677 = extract<31:24>(v8714)
  t678 = extract<23:16>(v8714)
  t679 = extract<15:8>(v8714)
  t680 = extract<63:56>(v8727)
  t681 = extract<55:48>(v8727)
  t682 = extract<47:40>(v8727)
  t683 = extract<39:32>(v8727)
  t684 = extract<31:24>(v8727)
  t685 = extract<23:16>(v8727)
  t686 = extract<15:8>(v8727)
  t687 = extract<63:56>(v8740)
  t688 = extract<55:48>(v8740)
  t689 = extract<47:40>(v8740)
  t690 = extract<39:32>(v8740)
  t691 = extract<31:24>(v8740)
  t692 = extract<23:16>(v8740)
  t693 = extract<15:8>(v8740)
  t694 = extract<63:56>(v8753)
  t695 = extract<55:48>(v8753)
  t696 = extract<47:40>(v8753)
  t697 = extract<39:32>(v8753)
  t698 = extract<31:24>(v8753)
  t699 = extract<23:16>(v8753)
  t700 = extract<15:8>(v8753)
  t701 = (((((~(v8680) & ~(v8684)) == 1) ? 0x1 : 0x0) | (((v8667 == 1) ? 0x1 : 0x0) & ((((~(v8420) & ~(v8424)) == 1) ? 0x1 : 0x0) | (((v8442 == 1) ? 0x1 : 0x0) & v8448)))) ^ (((((v8605 == 1) ? 0x1 : 0x0) & (((v8395 == 1) ? 0x1 : 0x0) | (((v8369 == 1) ? 0x1 : 0x0) & v8263))) | ((v8578 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8561) ^ v3964)))
  t702 = zext<?>(v8782)
  t703 = extract<63:56>(v8932)
  t704 = extract<55:48>(v8932)
  t705 = extract<47:40>(v8932)
  t706 = extract<39:32>(v8932)
  t707 = extract<31:24>(v8932)
  t708 = extract<23:16>(v8932)
  t709 = extract<15:8>(v8932)
  t710 = extract<63:56>(v9073)
  t711 = extract<55:48>(v9073)
  t712 = extract<47:40>(v9073)
  t713 = extract<39:32>(v9073)
  t714 = extract<31:24>(v9073)
  t715 = extract<23:16>(v9073)
  t716 = extract<15:8>(v9073)
  t717 = extract<63:56>(v9383)
  t718 = extract<55:48>(v9383)
  t719 = extract<47:40>(v9383)
  t720 = extract<39:32>(v9383)
  t721 = extract<31:24>(v9383)
  t722 = extract<23:16>(v9383)
  t723 = extract<15:8>(v9383)
  t724 = extract<63:56>(v9413)
  t725 = extract<55:48>(v9413)
  t726 = extract<47:40>(v9413)
  t727 = extract<39:32>(v9413)
  t728 = extract<31:24>(v9413)
  t729 = extract<23:16>(v9413)
  t730 = extract<15:8>(v9413)
  t731 = extract<7:0>(v9554)
  t732 = (0x2 * extract<7:0>(v9554))
  t733 = (0x3 * extract<7:0>(v9554))
  t734 = (0x4 * extract<7:0>(v9554))
  t735 = (0x5 * extract<7:0>(v9554))
  t736 = (0x6 * extract<7:0>(v9554))
  t737 = (0x7 * extract<7:0>(v9554))
  t738 = (0x8 * extract<7:0>(v9554))
  t739 = (0x9 * extract<7:0>(v9554))
  t740 = (0xa * extract<7:0>(v9554))
  t741 = (0xb * extract<7:0>(v9554))
  t742 = (0xc * extract<7:0>(v9554))
  t743 = (0xd * extract<7:0>(v9554))
  t744 = (0xe * extract<7:0>(v9554))
  t745 = (0xf * extract<7:0>(v9554))
  t746 = (0x10 * extract<7:0>(v9554))
  t747 = (0x11 * extract<7:0>(v9554))
  t748 = (0x12 * extract<7:0>(v9554))
  t749 = (0x13 * extract<7:0>(v9554))
  t750 = (0x14 * extract<7:0>(v9554))
  t751 = (0x15 * extract<7:0>(v9554))
  t752 = (0x16 * extract<7:0>(v9554))
  t753 = (0x17 * extract<7:0>(v9554))
  t754 = (0x18 * extract<7:0>(v9554))
  t755 = (0x19 * extract<7:0>(v9554))
  t756 = (0x1a * extract<7:0>(v9554))
  t757 = (0x1b * extract<7:0>(v9554))
  t758 = (0x1c * extract<7:0>(v9554))
  t759 = (0x1d * extract<7:0>(v9554))
  t760 = (0x1e * extract<7:0>(v9554))
  t761 = (0x1f * extract<7:0>(v9554))
  t762 = (0x20 * extract<7:0>(v9554))
  t763 = (0x21 * extract<7:0>(v9554))
  t764 = (0x22 * extract<7:0>(v9554))
  t765 = (0x23 * extract<7:0>(v9554))
  t766 = (0x24 * extract<7:0>(v9554))
  t767 = (0x25 * extract<7:0>(v9554))
  t768 = (0x26 * extract<7:0>(v9554))
  t769 = (0x27 * extract<7:0>(v9554))
  t770 = (0x28 * extract<7:0>(v9554))
  t771 = (0x29 * extract<7:0>(v9554))
  t772 = (0x2a * extract<7:0>(v9554))
  t773 = (0x2b * extract<7:0>(v9554))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14155e3c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d50d05: mov rbp, rsp
    rbp = v2770;

    // 0x141d50d0f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d50d1a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d50d23: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141d50d2b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141d50d89: mov rcx, rdx
    rcx = v2820;

    // 0x141d50d99: mov rsi, r13
    rsi = v2915;

    // 0x141d50d9f: mov r9, rsi
    r9 = v2919;

    // 0x141d50db5: imul r10, rdx
    r10 = v2939;

    // 0x141d50dbf: mov r10, r12
    r10 = v2673;

    // 0x141d50dc9: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141d50dd5: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141d50de1: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141d50df0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141d50dff: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141d50e0e: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141d50e16: mov rdi, qword ptr [r10 + 0xf8]
    rdi = v2053;

    // 0x141d50e21: mov r15, qword ptr [r10 + 0x120]
    r15 = v2057;

    // 0x141d50e28: mov r9, qword ptr [r10 + 0x158]
    r9 = v2059;

    // 0x141d50e2f: mov rdi, qword ptr [r10 + 0x170]
    rdi = v2049;

    // 0x141d50e58: mov r10, rsi
    r10 = v2919;

    // 0x141d50e6b: imul r11, rdx
    r11 = v3113;

    // 0x141d50e90: mov r9, rsi
    r9 = v2919;

    // 0x141d50ea3: imul r10, rdx
    r10 = v3175;

    // 0x141d50ed6: mov rax, rsi
    rax = v2919;

    // 0x141d50ee9: imul r10, rdx
    r10 = v3250;

    // 0x141d50f1f: mov r10, rsi
    r10 = v2919;

    // 0x141d50f32: imul r11, rdx
    r11 = v3332;

    // 0x141d50f65: mov r10, rsi
    r10 = v2919;

    // 0x141d50f78: imul r11, rdx
    r11 = v3407;

    // 0x141d50fbb: imul r10, rdx
    r10 = v3480;

    // 0x141d50fcd: sub r13, r15
    r13 = t1;

    // 0x141d50fd0: imul r13, rdx
    r13 = v3530;

    // 0x141d51002: imul rdi, r8
    rdi = v3570;

    // 0x141d51034: mov rbx, qword ptr [rbp - 8]
    rbx = v2862;

    // 0x141d51038: imul rdx, rbx
    rdx = v3620;

    // 0x141d5107e: mov rax, rdi
    rax = v3593;

    // 0x141d5108b: imul r9, r11
    r9 = v3706;

    // 0x141d51099: mov rsi, qword ptr [r13 + r15]
    rsi = t2;

    // 0x141d510a8: mov rax, rcx
    rax = v2904;

    // 0x141d510ae: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3021;

    // 0x141d510b9: sub rsi, rdx
    rsi = t3;

    // 0x141d510c6: add rcx, rsi
    rcx = t4;

    // 0x141d510c9: imul rcx, r8
    rcx = v3793;

    // 0x141d510da: add r9, rcx
    r9 = t5;

    // 0x141d510dd: sub rsi, r9
    rsi = t6;

    // 0x141d510ea: add r10, rsi
    r10 = t7;

    // 0x141d510fa: mov r8, rax
    r8 = v3770;

    // 0x141d510fd: sub rsi, r9
    rsi = t8;

    // 0x141d51100: imul r10, rbx
    r10 = v3832;

    // 0x141d51104: sub rsi, r10
    rsi = t9;

    // 0x141d51111: add r9, rsi
    r9 = t10;

    // 0x141d51114: add rcx, rdx
    rcx = t11;

    // 0x141d51117: add rcx, r10
    rcx = t12;

    // 0x141d51124: add rax, rcx
    rax = t13;

    // 0x141d51127: imul r9, r11
    r9 = v3873;

    // 0x141d5112b: add rax, r9
    rax = t14;

    // 0x141d5113f: mov r9, r12
    r9 = v3047;

    // 0x141d51142: xor r9, rbx
    r9 = v3930;

    // 0x141d51149: mov rsi, r9
    rsi = v3941;

    // 0x141d5115d: mov rax, r9
    rax = v3941;

    // 0x141d5116d: mov r11, r12
    r11 = v3047;

    // 0x141d5117a: xor r11, r9
    r11 = v4011;

    // 0x141d51181: mov rsi, r11
    rsi = v4020;

    // 0x141d51188: mov r10, r11
    r10 = v4020;

    // 0x141d51199: mov r14, r12
    r14 = v3047;

    // 0x141d511a6: xor r14, r15
    r14 = v4059;

    // 0x141d511ad: mov rsi, r14
    rsi = v4068;

    // 0x141d511b4: mov rbx, r14
    rbx = v4068;

    // 0x141d511d2: mov r9, r12
    r9 = v3047;

    // 0x141d511df: xor r9, r11
    r9 = v4132;

    // 0x141d511e6: mov rsi, r9
    rsi = v4141;

    // 0x141d511ed: mov r14, r9
    r14 = v4141;

    // 0x141d51207: xor r14, r9
    r14 = v4141;

    // 0x141d5123d: mov r11, r12
    r11 = v3047;

    // 0x141d5124a: xor r11, r14
    r11 = v4256;

    // 0x141d51251: mov rsi, r11
    rsi = v4265;

    // 0x141d51258: mov r15, r11
    r15 = v4265;

    // 0x141d5128d: mov rsi, r12
    rsi = v3047;

    // 0x141d5129a: xor rsi, r11
    rsi = v4350;

    // 0x141d512a1: mov rdx, rsi
    rdx = v4359;

    // 0x141d512a8: mov r10, rsi
    r10 = v4359;

    // 0x141d512c1: mov r11, r12
    r11 = v3047;

    // 0x141d512ce: xor r11, rbx
    r11 = v4407;

    // 0x141d512d5: mov rdx, r11
    rdx = v4416;

    // 0x141d512dc: mov rsi, r11
    rsi = v4416;

    // 0x141d51301: mov r10, r12
    r10 = v3047;

    // 0x141d5130e: xor r10, rbx
    r10 = v4478;

    // 0x141d51315: mov rdx, r10
    rdx = v4487;

    // 0x141d5131c: mov r14, r10
    r14 = v4487;

    // 0x141d51348: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2892;

    // 0x141d5135c: sub r10, r9
    r10 = v4573;

    // 0x141d5135f: imul r10, rax
    r10 = v4575;

    // 0x141d51369: mov r11, r12
    r11 = v3047;

    // 0x141d51376: xor r11, r14
    r11 = v4598;

    // 0x141d5137d: mov rdx, r11
    rdx = v4607;

    // 0x141d51384: mov r15, r11
    r15 = v4607;

    // 0x141d51399: mov rdx, rdi
    rdx = v4553;

    // 0x141d513b6: mov r8, r12
    r8 = v3047;

    // 0x141d513c3: xor r8, r11
    r8 = v4690;

    // 0x141d513ca: mov rdx, r8
    rdx = v4699;

    // 0x141d513d1: mov r14, r8
    r14 = v4699;

    // 0x141d513df: mov rcx, rax
    rcx = v4684;

    // 0x141d513f9: add r10, r9
    r10 = v4583;

    // 0x141d513fc: mov rax, r14
    rax = v4763;

    // 0x141d51413: mov r9, r12
    r9 = v3047;

    // 0x141d51420: xor r9, r8
    r9 = v4815;

    // 0x141d51427: mov rdx, r9
    rdx = v4824;

    // 0x141d5142e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3849;

    // 0x141d51438: mov rsi, r9
    rsi = v4824;

    // 0x141d51445: add r15, r10
    r15 = v4781;

    // 0x141d51448: mov r11, r12
    r11 = v3047;

    // 0x141d51455: xor r11, rbx
    r11 = v4886;

    // 0x141d5145c: mov rdx, r11
    rdx = v4895;

    // 0x141d51463: mov r10, r11
    r10 = v4895;

    // 0x141d51481: mov r8, r12
    r8 = v3047;

    // 0x141d5148e: xor r8, r9
    r8 = v4959;

    // 0x141d51495: mov rdx, r8
    rdx = v4968;

    // 0x141d5149c: mov r11, r8
    r11 = v4968;

    // 0x141d514b6: mov rdx, rcx
    rdx = v5003;

    // 0x141d514d8: mov r10, qword ptr [rbp - 8]
    r10 = v2862;

    // 0x141d514e2: mov r14, rdi
    r14 = v4837;

    // 0x141d514f9: imul r9, rcx
    r9 = v5076;

    // 0x141d514fd: mov rcx, rdx
    rcx = v5010;

    // 0x141d51509: mov r11, r12
    r11 = v3047;

    // 0x141d51510: mov rdi, r12
    rdi = v3047;

    // 0x141d5151d: xor rdi, r8
    rdi = v5134;

    // 0x141d51524: mov rdx, rdi
    rdx = v5143;

    // 0x141d5152b: mov r10, rdi
    r10 = v5143;

    // 0x141d51563: mov r12, rdx
    r12 = v5220;

    // 0x141d5156a: mov rdi, r11
    rdi = v5119;

    // 0x141d51577: xor rdi, r8
    rdi = v5242;

    // 0x141d5157e: mov rdx, rdi
    rdx = v5251;

    // 0x141d51585: mov r10, rdi
    r10 = v5251;

    // 0x141d5158f: shr r10, cl
    r10 = v5268;

    // 0x141d515a3: mov rdi, r10
    rdi = v5295;

    // 0x141d515b6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3008;

    // 0x141d515bd: mov r11, r13
    r11 = v5333;

    // 0x141d515c0: xor r11, r10
    r11 = t15;

    // 0x141d515c3: imul r11, r10
    r11 = t16;

    // 0x141d515c7: mov rdx, r11
    rdx = v5344;

    // 0x141d515ca: shr rdx, 0x3c
    rdx = t17;

    // 0x141d515d5: mov r8, r11
    r8 = v5344;

    // 0x141d515da: shr r8, cl
    r8 = t18;

    // 0x141d515dd: mov ecx, edx
    rcx = t19;

    // 0x141d515df: shr r8, cl
    r8 = t20;

    // 0x141d515ef: xor r8, r11
    r8 = t21;

    // 0x141d515f2: imul r8, r10
    r8 = t22;

    // 0x141d51600: mov r11, r13
    r11 = v5333;

    // 0x141d51603: xor r11, r10
    r11 = t23;

    // 0x141d51606: imul r11, r10
    r11 = t24;

    // 0x141d5160a: mov rdx, r11
    rdx = v5427;

    // 0x141d5160d: shr rdx, 0x3c
    rdx = t25;

    // 0x141d51611: mov rdi, r11
    rdi = v5427;

    // 0x141d51616: shr rdi, cl
    rdi = t26;

    // 0x141d51619: mov ecx, edx
    rcx = t27;

    // 0x141d5161b: shr rdi, cl
    rdi = t28;

    // 0x141d5161e: xor rdi, r11
    rdi = t29;

    // 0x141d51621: imul rdi, r10
    rdi = t30;

    // 0x141d51625: xor r8, rdi
    r8 = t31;

    // 0x141d51632: xor r10, r8
    r10 = t32;

    // 0x141d5163f: mov r11, r13
    r11 = v5333;

    // 0x141d51642: xor r11, r8
    r11 = t33;

    // 0x141d51645: imul r11, r8
    r11 = t34;

    // 0x141d51649: mov rdx, r11
    rdx = v5499;

    // 0x141d5164c: shr rdx, 0x3c
    rdx = t35;

    // 0x141d51650: mov rbx, r11
    rbx = v5499;

    // 0x141d51655: shr rbx, cl
    rbx = t36;

    // 0x141d51658: mov ecx, edx
    rcx = t37;

    // 0x141d5165a: shr rbx, cl
    rbx = t38;

    // 0x141d5165d: xor rbx, r11
    rbx = t39;

    // 0x141d51660: imul rbx, r8
    rbx = t40;

    // 0x141d51664: xor rbx, rdi
    rbx = t41;

    // 0x141d51671: xor rcx, rbx
    rcx = t42;

    // 0x141d51678: mov r11, qword ptr [rbp - 0x18]
    r11 = v3668;

    // 0x141d51682: lea r12, [r9 + rsi]
    r12 = v5097;

    // 0x141d5169d: imul r8, rdx
    r8 = v5587;

    // 0x141d516a1: or rcx, r10
    rcx = t43;

    // 0x141d516a4: sete bl
    rbx = t44;

    // 0x141d516a7: and bl, r11b
    rbx = t45;

    // 0x141d516b4: mov r11, r13
    r11 = v5333;

    // 0x141d516b7: xor r11, r10
    r11 = t46;

    // 0x141d516ba: imul r11, r10
    r11 = t47;

    // 0x141d516be: mov rdx, r11
    rdx = v5639;

    // 0x141d516c1: shr rdx, 0x3c
    rdx = t48;

    // 0x141d516c5: mov r14, r11
    r14 = v5639;

    // 0x141d516ca: shr r14, cl
    r14 = t49;

    // 0x141d516cd: mov ecx, edx
    rcx = t50;

    // 0x141d516cf: shr r14, cl
    r14 = t51;

    // 0x141d516d2: xor r14, r11
    r14 = t52;

    // 0x141d516d5: imul r14, r10
    r14 = t53;

    // 0x141d516d9: xor r14, rdi
    r14 = t54;

    // 0x141d516ee: sete dl
    rdx = t55;

    // 0x141d516f1: movzx ecx, bl
    rcx = t56;

    // 0x141d516f4: and edx, ecx
    rdx = t57;

    // 0x141d516f6: mov r14, rdx
    r14 = v5710;

    // 0x141d51707: mov r11, r13
    r11 = v5333;

    // 0x141d5170a: xor r11, r10
    r11 = t58;

    // 0x141d5170d: imul r11, r10
    r11 = t59;

    // 0x141d51711: mov rdx, r11
    rdx = v5741;

    // 0x141d51714: shr rdx, 0x3c
    rdx = t60;

    // 0x141d51718: mov rbx, r11
    rbx = v5741;

    // 0x141d5171d: shr rbx, cl
    rbx = t61;

    // 0x141d51720: mov ecx, edx
    rcx = t62;

    // 0x141d51722: shr rbx, cl
    rbx = t63;

    // 0x141d51725: xor rbx, r11
    rbx = t64;

    // 0x141d51728: imul rbx, r10
    rbx = t65;

    // 0x141d5172c: xor rbx, rdi
    rbx = t66;

    // 0x141d51736: mov rax, rbx
    rax = v5786;

    // 0x141d51739: sub rax, r15
    rax = t67;

    // 0x141d5173c: sub rax, r9
    rax = t68;

    // 0x141d5173f: sub rax, rsi
    rax = v5814;

    // 0x141d51742: sub rax, r8
    rax = t69;

    // 0x141d5174f: add rcx, rax
    rcx = t70;

    // 0x141d5175c: imul rcx, r14
    rcx = t71;

    // 0x141d5176d: add r12, rcx
    r12 = t72;

    // 0x141d5177c: mov ecx, r13d
    rcx = t73;

    // 0x141d5177f: and ecx, eax
    rcx = t74;

    // 0x141d51781: add ecx, ecx
    rcx = t75;

    // 0x141d51783: lea edi, [rax + r13]
    rdi = t76;

    // 0x141d5178c: and edi, edx
    rdi = t77;

    // 0x141d5178e: neg ecx
    rcx = t78;

    // 0x141d51790: lea r15d, [rcx + r13]
    r15 = t79;

    // 0x141d51794: add r15d, 0x1ea9f7
    r15 = t80;

    // 0x141d5179b: and r15d, edx
    r15 = t81;

    // 0x141d5179e: mov rdx, r13
    rdx = v5333;

    // 0x141d517a1: shr rdx, 0x16
    rdx = t82;

    // 0x141d517a5: mov rcx, r13
    rcx = v5333;

    // 0x141d517a8: shr rcx, 0x15
    rcx = t83;

    // 0x141d517b3: and ecx, 0x1f499e
    rcx = t84;

    // 0x141d517bd: setb sil
    rsi = t85;

    // 0x141d517c6: seta al
    rax = t86;

    // 0x141d517c9: add edx, esi
    rdx = t87;

    // 0x141d517d1: lea r8d, [rdx + r10]
    r8 = t88;

    // 0x141d517d5: mov ebx, r8d
    rbx = t88;

    // 0x141d517d8: sub r8d, ecx
    r8 = t89;

    // 0x141d517db: sub r8d, eax
    r8 = t90;

    // 0x141d517de: mov edi, r8d
    rdi = t90;

    // 0x141d517e1: shl r8, 0x16
    r8 = t91;

    // 0x141d517e5: or r15, r8
    r15 = t92;

    // 0x141d517ee: and ebx, r8d
    rbx = t93;

    // 0x141d517f1: and edi, r8d
    rdi = t94;

    // 0x141d517f4: mov r8, r13
    r8 = v5333;

    // 0x141d517f7: shr r8, 0x2c
    r8 = t95;

    // 0x141d517fb: mov r11, r13
    r11 = v5333;

    // 0x141d517fe: shr r11, 0x2b
    r11 = t96;

    // 0x141d51802: and r11d, 0xd3ec8
    r11 = t97;

    // 0x141d5180f: setb r14b
    r14 = t98;

    // 0x141d5181c: sete r10b
    r10 = t99;

    // 0x141d51820: and r10d, esi
    r10 = t100;

    // 0x141d51823: or r10d, r14d
    r10 = t101;

    // 0x141d51826: or ecx, eax
    rcx = t102;

    // 0x141d51828: neg ecx
    rcx = t103;

    // 0x141d51832: sete dl
    rdx = t104;

    // 0x141d51835: and edx, eax
    rdx = t105;

    // 0x141d5183b: seta al
    rax = t106;

    // 0x141d5183e: or eax, edx
    rax = t107;

    // 0x141d51840: or eax, r11d
    rax = t108;

    // 0x141d51843: add r10d, r8d
    r10 = t109;

    // 0x141d51846: sub r10d, eax
    r10 = t110;

    // 0x141d51849: add r10d, 0xe9f64
    r10 = t111;

    // 0x141d51850: shl r10, 0x2c
    r10 = t112;

    // 0x141d5185e: and r15, rax
    r15 = t113;

    // 0x141d51861: or r15, r10
    r15 = t114;

    // 0x141d5187f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x141d51883: sub rdx, r15
    rdx = t115;

    // 0x141d51886: mov rax, qword ptr [rbp - 0x88]
    rax = v4330;

    // 0x141d51891: add r15, rax
    r15 = v6292;

    // 0x141d51894: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x141d51898: sub rcx, r15
    rcx = t116;

    // 0x141d5189b: add r9, rcx
    r9 = t117;

    // 0x141d5189e: imul r9, qword ptr [rbp - 0x80]
    r9 = v6352;

    // 0x141d518a3: add rax, r9
    rax = v6360;

    // 0x141d518a6: sub rdx, rax
    rdx = t118;

    // 0x141d518a9: mov rax, rdx
    rax = v6372;

    // 0x141d518b5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3062;

    // 0x141d518c0: sub rdi, r15
    rdi = t119;

    // 0x141d518c3: sub rdi, r9
    rdi = t120;

    // 0x141d518c6: sub rdi, rax
    rdi = v6418;

    // 0x141d518c9: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6426;

    // 0x141d518ce: lea r14, [r15 + r9]
    r14 = t121;

    // 0x141d518d2: add rax, rdi
    rax = v6434;

    // 0x141d518d5: add r14, rax
    r14 = t122;

    // 0x141d518d8: sub rdx, rax
    rdx = t123;

    // 0x141d518eb: add r14, rdx
    r14 = v6448;

    // 0x141d518f3: mov rsi, r13
    rsi = v5333;

    // 0x141d518f6: mov ecx, esi
    rcx = t124;

    // 0x141d518f8: and ecx, eax
    rcx = t125;

    // 0x141d518fa: add ecx, ecx
    rcx = t126;

    // 0x141d518fc: lea edx, [rax + r13]
    rdx = t127;

    // 0x141d51906: and edx, r8d
    rdx = t128;

    // 0x141d51909: neg ecx
    rcx = t129;

    // 0x141d5190b: add ecx, r13d
    rcx = t130;

    // 0x141d5190e: add ecx, 0x11e3723
    rcx = t131;

    // 0x141d51914: and ecx, r8d
    rcx = t132;

    // 0x141d51917: mov r15, r13
    r15 = v5333;

    // 0x141d5191a: shr r15, 0x1b
    r15 = t133;

    // 0x141d5191e: mov r11, r13
    r11 = v5333;

    // 0x141d51921: shr r11, 0x1a
    r11 = t134;

    // 0x141d51925: and r11d, 0x7e2a0f4
    r11 = t135;

    // 0x141d51931: setb r12b
    r12 = t136;

    // 0x141d51939: seta bl
    rbx = t137;

    // 0x141d5193c: add r15d, r12d
    r15 = t138;

    // 0x141d51944: lea edx, [r15 + rax]
    rdx = t139;

    // 0x141d51948: mov r13d, edx
    r13 = t139;

    // 0x141d5194b: and r13d, r8d
    r13 = t140;

    // 0x141d5194e: sub edx, r11d
    rdx = t141;

    // 0x141d51951: sub edx, ebx
    rdx = t142;

    // 0x141d51953: and r8d, edx
    r8 = t143;

    // 0x141d51956: shl rdx, 0x1b
    rdx = t144;

    // 0x141d5195a: or rcx, rdx
    rcx = t145;

    // 0x141d5195d: mov r10, rsi
    r10 = v6500;

    // 0x141d51960: shr r10, 0x36
    r10 = t146;

    // 0x141d51964: shr rsi, 0x35
    rsi = t147;

    // 0x141d51968: and esi, 0x53
    rsi = t148;

    // 0x141d51970: setb dl
    rdx = t149;

    // 0x141d5197c: sete al
    rax = t150;

    // 0x141d5197f: and eax, r12d
    rax = t151;

    // 0x141d51982: or eax, edx
    rax = t152;

    // 0x141d51984: or r11d, ebx
    r11 = t153;

    // 0x141d51987: neg r11d
    r11 = t154;

    // 0x141d51993: sete dl
    rdx = t155;

    // 0x141d51996: and edx, ebx
    rdx = t156;

    // 0x141d5199d: seta bl
    rbx = t157;

    // 0x141d519a0: or ebx, edx
    rbx = t158;

    // 0x141d519a2: add ebx, esi
    rbx = t159;

    // 0x141d519a4: add eax, r10d
    rax = t160;

    // 0x141d519a7: sub eax, ebx
    rax = t161;

    // 0x141d519b3: and rcx, rdx
    rcx = t162;

    // 0x141d519b6: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t163;

    // 0x141d519bd: add eax, 0x229
    rax = t164;

    // 0x141d519c2: shl rax, 0x36
    rax = t165;

    // 0x141d519c6: add rcx, rax
    rcx = t166;

    // 0x141d519c9: sub rcx, r9
    rcx = t167;

    // 0x141d519cc: sub rcx, qword ptr [rbp - 0x50]
    rcx = v6901;

    // 0x141d519d0: sub rcx, rdi
    rcx = t168;

    // 0x141d519d3: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6475;

    // 0x141d519da: sub rcx, rsi
    rcx = v6917;

    // 0x141d519dd: mov rax, qword ptr [rbp - 0x28]
    rax = v6456;

    // 0x141d519e1: sub rax, rsi
    rax = v6935;

    // 0x141d519e4: imul rcx, qword ptr [rbp - 0x78]
    rcx = v6927;

    // 0x141d519e9: add r14, rcx
    r14 = t169;

    // 0x141d519ec: sub rax, rcx
    rax = t170;

    // 0x141d519ef: imul rax, qword ptr [rbp - 0x18]
    rax = t171;

    // 0x141d519f4: add rax, r14
    rax = t172;

    // 0x141d519fb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3047;

    // 0x141d519ff: mov r11, rbx
    r11 = v6988;

    // 0x141d51a0a: mov r12, rbx
    r12 = v6988;

    // 0x141d51a1b: mov rax, r9
    rax = v7017;

    // 0x141d51a29: mov rcx, r8
    rcx = v7030;

    // 0x141d51a3b: add rcx, rsi
    rcx = v7043;

    // 0x141d51a3e: mov r10, rcx
    r10 = v7058;

    // 0x141d51a41: add rcx, rax
    rcx = v7023;

    // 0x141d51a75: mov rsi, rcx
    rsi = v7068;

    // 0x141d51aea: mov r9, rdx
    r9 = v7083;

    // 0x141d51b65: mov r8, qword ptr [rbp - 0x78]
    r8 = v5595;

    // 0x141d51b69: mov rcx, r8
    rcx = v7549;

    // 0x141d51b70: mov r15, qword ptr [rbp - 0x20]
    r15 = v4734;

    // 0x141d51b74: or rcx, r15
    rcx = v7553;

    // 0x141d51b77: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5710;

    // 0x141d51b7b: mov r12, rbx
    r12 = v7569;

    // 0x141d51b7e: mov r13, qword ptr [rbp - 8]
    r13 = v5220;

    // 0x141d51b82: or r12, r13
    r12 = v7571;

    // 0x141d51b85: or r12, rcx
    r12 = t173;

    // 0x141d51b88: mov r9, qword ptr [rbp - 0x68]
    r9 = v3049;

    // 0x141d51b8c: mov rcx, r9
    rcx = v7589;

    // 0x141d51b8f: sub rcx, rax
    rcx = t174;

    // 0x141d51b92: mov r10, qword ptr [rbp - 0x80]
    r10 = v4555;

    // 0x141d51b96: imul rcx, r10
    rcx = v7593;

    // 0x141d51b9a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2982;

    // 0x141d51ba1: sub rdx, rax
    rdx = t175;

    // 0x141d51ba4: add rax, rcx
    rax = t176;

    // 0x141d51ba7: sub rdx, rcx
    rdx = t177;

    // 0x141d51baa: imul rdx, r12
    rdx = t178;

    // 0x141d51bae: add rdx, rax
    rdx = t179;

    // 0x141d51bc2: mov r11, qword ptr [rbp - 0x48]
    r11 = v3849;

    // 0x141d51bed: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2818;

    // 0x141d51bfa: mov r14, rdx
    r14 = v7698;

    // 0x141d51c1d: imul rsi, r10
    rsi = v7742;

    // 0x141d51c21: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3034;

    // 0x141d51c28: sub rdx, rcx
    rdx = t180;

    // 0x141d51c2e: sub rdx, rsi
    rdx = t181;

    // 0x141d51c31: imul rdx, r12
    rdx = t182;

    // 0x141d51c35: add rdx, rcx
    rdx = t183;

    // 0x141d51c3f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5196;

    // 0x141d51c4d: sub r9, rcx
    r9 = v7589;

    // 0x141d51c50: mov rdx, rbx
    rdx = v7569;

    // 0x141d51c53: or rdx, r8
    rdx = t184;

    // 0x141d51c74: or rsi, rdx
    rsi = v7824;

    // 0x141d51c77: imul rsi, r9
    rsi = t185;

    // 0x141d51c7b: add rsi, rcx
    rsi = v7876;

    // 0x141d51c82: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3062;

    // 0x141d51c86: sub rcx, rdi
    rcx = t186;

    // 0x141d51c89: sub rcx, rax
    rcx = t187;

    // 0x141d51c96: add rax, rcx
    rax = t188;

    // 0x141d51c99: mov rsi, r10
    rsi = v7601;

    // 0x141d51c9c: or r12, r10
    r12 = t189;

    // 0x141d51c9f: imul r12, rax
    r12 = t190;

    // 0x141d51ca3: add r12, r14
    r12 = t191;

    // 0x141d51cb6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3066;

    // 0x141d51cbd: sub rdx, r14
    rdx = t192;

    // 0x141d51cc0: mov rax, qword ptr [rbp - 0x88]
    rax = v4330;

    // 0x141d51cd8: add r14, rax
    r14 = v7976;

    // 0x141d51cef: imul r10, rsi
    r10 = v8037;

    // 0x141d51cf3: add rax, r10
    rax = v8045;

    // 0x141d51cf6: mov rcx, rdx
    rcx = v7985;

    // 0x141d51cf9: sub rcx, rax
    rcx = t193;

    // 0x141d51d0b: or r13, qword ptr [rbp - 0x10]
    r13 = v5084;

    // 0x141d51d13: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3008;

    // 0x141d51d1a: mov eax, r13d
    rax = t194;

    // 0x141d51d1d: and eax, 0x4e2f9
    rax = t195;

    // 0x141d51d22: add eax, eax
    rax = t196;

    // 0x141d51d29: lea edx, [rcx + r13]
    rdx = t197;

    // 0x141d51d33: and edx, r12d
    rdx = t198;

    // 0x141d51d36: neg eax
    rax = t199;

    // 0x141d51d38: lea ebx, [rax + r13]
    rbx = t200;

    // 0x141d51d3c: add ebx, 0x14e2f9
    rbx = t201;

    // 0x141d51d42: and ebx, r12d
    rbx = t202;

    // 0x141d51d45: mov r8, r13
    r8 = v8111;

    // 0x141d51d48: shr r8, 0x14
    r8 = t203;

    // 0x141d51d4c: and r8d, 0x3908f
    r8 = t204;

    // 0x141d51d58: setb r11b
    r11 = t205;

    // 0x141d51d60: seta al
    rax = t206;

    // 0x141d51d63: mov esi, eax
    rsi = t207;

    // 0x141d51d6f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3747;

    // 0x141d51d76: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3911;

    // 0x141d51d81: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5972;

    // 0x141d51d88: add ecx, r11d
    rcx = t208;

    // 0x141d51d94: add eax, ecx
    rax = t209;

    // 0x141d51d96: mov r9d, eax
    r9 = t209;

    // 0x141d51d99: sub eax, r8d
    rax = t210;

    // 0x141d51d9c: sub eax, esi
    rax = t211;

    // 0x141d51d9e: mov r15d, esi
    r15 = t207;

    // 0x141d51da1: mov edx, eax
    rdx = t211;

    // 0x141d51da3: shl rax, 0x15
    rax = t212;

    // 0x141d51da7: or rbx, rax
    rbx = t213;

    // 0x141d51daa: and r9d, r12d
    r9 = t214;

    // 0x141d51dad: and edx, r12d
    rdx = t215;

    // 0x141d51db0: mov rax, r13
    rax = v8111;

    // 0x141d51db3: shr rax, 0x2a
    rax = t216;

    // 0x141d51db7: mov r14, r13
    r14 = v8111;

    // 0x141d51dba: shr r14, 0x29
    r14 = t217;

    // 0x141d51dbe: and r14d, 0xaceb7
    r14 = t218;

    // 0x141d51dcd: sete dil
    rdi = t219;

    // 0x141d51dd1: mov ecx, edi
    rcx = t220;

    // 0x141d51dd3: and ecx, r11d
    rcx = t221;

    // 0x141d51de1: setb sil
    rsi = t222;

    // 0x141d51de5: or ecx, esi
    rcx = t223;

    // 0x141d51ded: seta r11b
    r11 = t224;

    // 0x141d51df3: add r8d, r15d
    r8 = t225;

    // 0x141d51dfa: sete dl
    rdx = t226;

    // 0x141d51dfd: add ecx, eax
    rcx = t227;

    // 0x141d51e09: and r8, rbx
    r8 = t228;

    // 0x141d51e0c: mov r9d, edx
    r9 = t229;

    // 0x141d51e0f: and r9d, r15d
    r9 = t230;

    // 0x141d51e12: or r9d, r11d
    r9 = t231;

    // 0x141d51e1b: lea eax, [rcx + r15]
    rax = t232;

    // 0x141d51e1f: mov ebx, eax
    rbx = t232;

    // 0x141d51e21: and ebx, r12d
    rbx = t233;

    // 0x141d51e24: sub eax, r14d
    rax = t234;

    // 0x141d51e27: sub eax, r9d
    rax = t235;

    // 0x141d51e2a: and r12d, eax
    r12 = t236;

    // 0x141d51e2d: shl rax, 0x2a
    rax = t237;

    // 0x141d51e31: or r8, rax
    r8 = t238;

    // 0x141d51e34: mov rax, r13
    rax = v8111;

    // 0x141d51e37: shr rax, 0x3e
    rax = t239;

    // 0x141d51e3b: shr r13, 0x3f
    r13 = t240;

    // 0x141d51e3f: xor r13d, eax
    r13 = t241;

    // 0x141d51e42: xor r13b, byte ptr [rbp - 0x48]
    r13 = t242;

    // 0x141d51e49: setb r15b
    r15 = t243;

    // 0x141d51e4d: and dil, byte ptr [rbp - 0x60]
    rdi = t244;

    // 0x141d51e51: or sil, dil
    rsi = t245;

    // 0x141d51e5a: sete al
    rax = t246;

    // 0x141d51e5d: and al, sil
    rax = t247;

    // 0x141d51e60: or al, r15b
    rax = t248;

    // 0x141d51e63: xor al, r13b
    rax = t249;

    // 0x141d51e66: and dl, byte ptr [rbp - 0x58]
    rdx = t250;

    // 0x141d51e69: or r11b, dl
    r11 = t251;

    // 0x141d51e6c: add r9d, r14d
    r9 = t252;

    // 0x141d51e6f: neg r9d
    r9 = t253;

    // 0x141d51e79: sete cl
    rcx = t254;

    // 0x141d51e7c: and cl, r11b
    rcx = t255;

    // 0x141d51e82: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5878;

    // 0x141d51e89: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2673;

    // 0x141d51e93: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6969;

    // 0x141d51e9b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7637;

    // 0x141d51ea6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7784;

    // 0x141d51eb4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7880;

    // 0x141d51ebf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7940;

    // 0x141d51eca: seta dl
    rdx = t256;

    // 0x141d51ecd: or dl, cl
    rdx = t257;

    // 0x141d51ecf: xor dl, al
    rdx = t258;

    // 0x141d51ed1: movzx eax, dl
    rax = t259;

    // 0x141d51ed4: shl rax, 0x3f
    rax = t260;

    // 0x141d51ed8: btr r8, 0x3f
    r8 = t261;

    // 0x141d51edd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8008;

    // 0x141d51ee1: sub r8, rcx
    r8 = t262;

    // 0x141d51ee4: sub r8, r10
    r8 = t263;

    // 0x141d51ee7: add r8, rax
    r8 = t264;

    // 0x141d51eea: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8078;

    // 0x141d51eee: sub r8, rdx
    r8 = v8814;

    // 0x141d51ef1: imul r8, qword ptr [rbp - 0x70]
    r8 = v8824;

    // 0x141d51ef6: mov rax, qword ptr [rbp - 0x120]
    rax = v2995;

    // 0x141d51efd: sub rax, rcx
    rax = t265;

    // 0x141d51f00: sub rax, r10
    rax = t266;

    // 0x141d51f03: sub rax, rdx
    rax = v8846;

    // 0x141d51f06: sub rax, r8
    rax = t267;

    // 0x141d51f09: add r8, rdx
    r8 = v8832;

    // 0x141d51f0f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8059;

    // 0x141d51f16: sub rcx, r8
    rcx = t268;

    // 0x141d51f19: add r10, r8
    r10 = t269;

    // 0x141d51f1c: mov r12, qword ptr [rbp - 0x78]
    r12 = v5595;

    // 0x141d51f20: imul rax, r12
    rax = v8862;

    // 0x141d51f24: sub rcx, rax
    rcx = t270;

    // 0x141d51f27: add r10, rax
    r10 = t271;

    // 0x141d51f2a: mov r11, qword ptr [rbp - 0x18]
    r11 = v5710;

    // 0x141d51f2e: imul rcx, r11
    rcx = t272;

    // 0x141d51f32: add r10, rcx
    r10 = t273;

    // 0x141d51f3c: mov r8, qword ptr [rbp - 0x118]
    r8 = v4210;

    // 0x141d51f43: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4763;

    // 0x141d51f5a: mov r9, qword ptr [rbp - 0x20]
    r9 = v4734;

    // 0x141d51f62: lea rcx, [r8 + rax]
    rcx = v8951;

    // 0x141d51f66: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x141d51f7d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5786;

    // 0x141d51f84: sub rdx, rcx
    rdx = t274;

    // 0x141d51f87: mov r10, qword ptr [rbp - 8]
    r10 = v5220;

    // 0x141d51f8f: sub rdx, rsi
    rdx = v9003;

    // 0x141d51f9c: add rcx, rdx
    rcx = t275;

    // 0x141d51fa2: add r8, rax
    r8 = v9035;

    // 0x141d51fa5: add r8, rsi
    r8 = v9043;

    // 0x141d51fb5: imul rcx, r11
    rcx = t276;

    // 0x141d51fb9: add rax, rcx
    rax = t277;

    // 0x141d51fef: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4330;

    // 0x141d52012: add rcx, rax
    rcx = v9143;

    // 0x141d52015: imul rcx, qword ptr [rbp - 0x80]
    rcx = v9145;

    // 0x141d5202f: sub rax, rdx
    rax = v9157;

    // 0x141d5203f: imul rsi, qword ptr [rbp - 0x10]
    rsi = v9183;

    // 0x141d52058: sub rax, r8
    rax = v9195;

    // 0x141d52068: imul r9, r12
    r9 = v9227;

    // 0x141d52072: imul rax, r11
    rax = t278;

    // 0x141d52076: mov rdi, r14
    rdi = v9133;

    // 0x141d52079: add rdi, qword ptr [rbp - 0xb0]
    rdi = v3021;

    // 0x141d52083: add rdi, rdx
    rdi = v9269;

    // 0x141d52089: add rdi, r8
    rdi = v9285;

    // 0x141d5208f: add rdi, rax
    rdi = t279;

    // 0x141d5209c: add rax, rdi
    rax = t280;

    // 0x141d5209f: add rax, rbx
    rax = t281;

    // 0x141d520a2: mov r12, r15
    r12 = v8688;

    // 0x141d520ac: pop rbp
    rbp = v2057;

    // 0x140476eb4: mov rsp, r12
    rsp = v9335;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8701;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8714;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v8727;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8740;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8753;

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
    rdx = v8932;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v9363;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v9363;

    // 0x140016112: imul r9, r8
    r9 = t282;

    // 0x140016116: mov r10, r9
    r10 = v9479;

    // 0x140016119: shr r10, 0x20
    r10 = t283;

    // 0x14001611d: mov rcx, r9
    rcx = v9479;

    // 0x140016120: shr rcx, 0x3c
    rcx = t284;

    // 0x140016124: shr r10, cl
    r10 = t285;

    // 0x140016127: xor r10, r9
    r10 = t286;

    // 0x14001612a: imul r10, r8
    r10 = t287;

    // 0x14001612e: xor r10, rax
    r10 = t288;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t289;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t290;

    // 0x140016155: xor rcx, rax
    rcx = t291;

    // 0x140016158: xor rcx, rdx
    rcx = t292;

    // 0x140016165: imul rax, r10
    rax = t293;

    // 0x140016170: sub rdx, rax
    rdx = t294;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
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
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x140417ce0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14155e3d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14155e3e3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d50d04: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d50d13: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xf;
    *(uint8_t*)0x7fff001fed7e = 0xa0;
    *(uint8_t*)0x7fff001fed7d = 0x55;
    *(uint8_t*)0x7fff001fed7c = 0xcb;
    *(uint8_t*)0x7fff001fed7b = 0xb5;
    *(uint8_t*)0x7fff001fed7a = 0xc;
    *(uint8_t*)0x7fff001fed79 = 0xd3;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x141d50d1f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t379;
    *(uint8_t*)0x7fff001fee0e = t380;
    *(uint8_t*)0x7fff001fee0d = t381;
    *(uint8_t*)0x7fff001fee0c = t382;
    *(uint8_t*)0x7fff001fee0b = t383;
    *(uint8_t*)0x7fff001fee0a = t384;
    *(uint8_t*)0x7fff001fee09 = t385;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141d50d4a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3c81fddf326feebf;

    // 0x141d50d5d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3c81fddf326feec0;

    // 0x141d50d64: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2862;

    // 0x141d50d75: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x46dae4964a47d41a;

    // 0x141d50d86: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x46dae4964a47d419;

    // 0x141d50dc2: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141d50dce: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t386;
    *(uint8_t*)0x7fff001feda6 = t387;
    *(uint8_t*)0x7fff001feda5 = t388;
    *(uint8_t*)0x7fff001feda4 = t389;
    *(uint8_t*)0x7fff001feda3 = t390;
    *(uint8_t*)0x7fff001feda2 = t391;
    *(uint8_t*)0x7fff001feda1 = t392;
    *(uint64_t*)0x7fff001feda0 = v2982;

    // 0x141d50dda: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t393;
    *(uint8_t*)0x7fff001fed16 = t394;
    *(uint8_t*)0x7fff001fed15 = t395;
    *(uint8_t*)0x7fff001fed14 = t396;
    *(uint8_t*)0x7fff001fed13 = t397;
    *(uint8_t*)0x7fff001fed12 = t398;
    *(uint8_t*)0x7fff001fed11 = t399;
    *(uint64_t*)0x7fff001fed10 = v2995;

    // 0x141d50de9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t400;
    *(uint8_t*)0x7fff001fed8e = t401;
    *(uint8_t*)0x7fff001fed8d = t402;
    *(uint8_t*)0x7fff001fed8c = t403;
    *(uint8_t*)0x7fff001fed8b = t404;
    *(uint8_t*)0x7fff001fed8a = t405;
    *(uint8_t*)0x7fff001fed89 = t406;
    *(uint64_t*)0x7fff001fed88 = v3008;

    // 0x141d50df8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3021;

    // 0x141d50e07: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t407;
    *(uint8_t*)0x7fff001fed9e = t408;
    *(uint8_t*)0x7fff001fed9d = t409;
    *(uint8_t*)0x7fff001fed9c = t410;
    *(uint8_t*)0x7fff001fed9b = t411;
    *(uint8_t*)0x7fff001fed9a = t412;
    *(uint8_t*)0x7fff001fed99 = t413;
    *(uint64_t*)0x7fff001fed98 = v3034;

    // 0x141d50e1d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t414;
    *(uint8_t*)0x7fff001fedce = t415;
    *(uint8_t*)0x7fff001fedcd = t416;
    *(uint8_t*)0x7fff001fedcc = t417;
    *(uint8_t*)0x7fff001fedcb = t418;
    *(uint8_t*)0x7fff001fedca = t419;
    *(uint8_t*)0x7fff001fedc9 = t420;
    *(uint64_t*)0x7fff001fedc8 = v3049;

    // 0x141d50e36: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t421;
    *(uint8_t*)0x7fff001fed96 = t422;
    *(uint8_t*)0x7fff001fed95 = t423;
    *(uint8_t*)0x7fff001fed94 = t424;
    *(uint8_t*)0x7fff001fed93 = t425;
    *(uint8_t*)0x7fff001fed92 = t426;
    *(uint8_t*)0x7fff001fed91 = t427;
    *(uint64_t*)0x7fff001fed90 = v3066;

    // 0x141d50e47: mov qword ptr [r10 + rax], r9
    *(uint8_t*)0x7fff001fed0f = t428;
    *(uint8_t*)0x7fff001fed0e = t429;
    *(uint8_t*)0x7fff001fed0d = t430;
    *(uint8_t*)0x7fff001fed0c = t431;
    *(uint8_t*)0x7fff001fed0b = t432;
    *(uint8_t*)0x7fff001fed0a = t433;
    *(uint8_t*)0x7fff001fed09 = t434;
    *(uint64_t*)0x7fff001fed08 = v3064;

    // 0x141d50e7f: mov qword ptr [r10 + rax], r9
    *(uint8_t*)0x7fff001fed0f = t428;
    *(uint8_t*)0x7fff001fed0e = t429;
    *(uint8_t*)0x7fff001fed0d = t430;
    *(uint8_t*)0x7fff001fed0c = t431;
    *(uint8_t*)0x7fff001fed0b = t432;
    *(uint8_t*)0x7fff001fed0a = t433;
    *(uint8_t*)0x7fff001fed09 = t434;
    *(uint64_t*)0x7fff001fed08 = v3064;

    // 0x141d50f01: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x5121ccd8;

    // 0x141d50fc2: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x141d50fc9: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t435;
    *(uint8_t*)0x7fff001fedf6 = t436;
    *(uint8_t*)0x7fff001fedf5 = t437;
    *(uint8_t*)0x7fff001fedf4 = t438;
    *(uint8_t*)0x7fff001fedf3 = t439;
    *(uint8_t*)0x7fff001fedf2 = t440;
    *(uint8_t*)0x7fff001fedf1 = t441;
    *(uint64_t*)0x7fff001fedf0 = v3062;

    // 0x141d50ffe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2892;

    // 0x141d51049: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xa519cd3c19172fc;

    // 0x141d5105a: mov dword ptr [r10 + r9], esi
    *(uint8_t*)0x7fff001fed0b = 0x4f;
    *(uint8_t*)0x7fff001fed0a = 0x66;
    *(uint8_t*)0x7fff001fed09 = 0xd;
    *(uint32_t*)0x7fff001fed08 = 0x4f660d38;

    // 0x141d51087: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3668;

    // 0x141d51092: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x5b;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0x8;
    *(uint8_t*)0x7fff001fed24 = 0xb4;
    *(uint8_t*)0x7fff001fed23 = 0xdf;
    *(uint8_t*)0x7fff001fed22 = 0xea;
    *(uint8_t*)0x7fff001fed21 = 0x5b;
    *(uint64_t*)0x7fff001fed20 = v3747;

    // 0x141d5112e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t442;
    *(uint8_t*)0x7fff001fed2e = t443;
    *(uint8_t*)0x7fff001fed2d = t444;
    *(uint8_t*)0x7fff001fed2c = t445;
    *(uint8_t*)0x7fff001fed2b = t446;
    *(uint8_t*)0x7fff001fed2a = t447;
    *(uint8_t*)0x7fff001fed29 = t448;
    *(uint64_t*)0x7fff001fed28 = v3911;

    // 0x141d51153: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xb7;
    *(uint8_t*)0x7fff001fedee = 0xde;
    *(uint8_t*)0x7fff001feded = 0x11;
    *(uint8_t*)0x7fff001fedec = 0xf2;
    *(uint8_t*)0x7fff001fedeb = 0x9d;
    *(uint8_t*)0x7fff001fedea = 0xc;
    *(uint8_t*)0x7fff001fede9 = 0xbe;
    *(uint64_t*)0x7fff001fede8 = v3849;

    // 0x141d51221: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xf7;
    *(uint8_t*)0x7fff001fed1e = 0x38;
    *(uint8_t*)0x7fff001fed1d = 0x4;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xda;
    *(uint8_t*)0x7fff001fed1a = 0xf9;
    *(uint8_t*)0x7fff001fed19 = 0xd5;
    *(uint64_t*)0x7fff001fed18 = v4210;

    // 0x141d51279: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7261877d2858f3a4;

    // 0x141d51286: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4330;

    // 0x141d5134e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4555;

    // 0x141d513ad: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa94e882504293983;

    // 0x141d513e4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4734;

    // 0x141d513f2: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0xa3;
    *(uint8_t*)0x7fff001fed36 = 0x6;
    *(uint8_t*)0x7fff001fed35 = 0x8f;
    *(uint8_t*)0x7fff001fed34 = 0x85;
    *(uint8_t*)0x7fff001fed33 = 0x63;
    *(uint8_t*)0x7fff001fed32 = 0xed;
    *(uint8_t*)0x7fff001fed31 = 0x16;
    *(uint64_t*)0x7fff001fed30 = v4763;

    // 0x141d514b9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xa0;
    *(uint8_t*)0x7fff001fedd6 = 0xbe;
    *(uint8_t*)0x7fff001fedd5 = 0xe;
    *(uint8_t*)0x7fff001fedd4 = 0x82;
    *(uint64_t*)0x7fff001fedd0 = v5003;

    // 0x141d514d4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xcc;
    *(uint8_t*)0x7fff001fedde = 0xb5;
    *(uint8_t*)0x7fff001feddd = 0xc5;
    *(uint8_t*)0x7fff001feddc = 0xb4;
    *(uint64_t*)0x7fff001fedd8 = v5043;

    // 0x141d514f5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5084;

    // 0x141d5150c: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3047;

    // 0x141d5154f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0x57;
    *(uint8_t*)0x7fff001fed5d = 0x4d;
    *(uint8_t*)0x7fff001fed5c = 0x3;
    *(uint8_t*)0x7fff001fed5b = 0xc2;
    *(uint8_t*)0x7fff001fed5a = 0x6f;
    *(uint8_t*)0x7fff001fed59 = 0x2a;
    *(uint64_t*)0x7fff001fed58 = v5196;

    // 0x141d51566: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5220;

    // 0x141d5159c: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xb3;
    *(uint8_t*)0x7fff001fed46 = 0x2c;
    *(uint8_t*)0x7fff001fed45 = 0xbe;
    *(uint8_t*)0x7fff001fed44 = 0x1a;
    *(uint8_t*)0x7fff001fed43 = 0x60;
    *(uint8_t*)0x7fff001fed42 = 0xe7;
    *(uint8_t*)0x7fff001fed41 = 0xa4;
    *(uint64_t*)0x7fff001fed40 = v5295;

    // 0x141d515dd: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x141d51619: mov ecx, edx
    *(bytes<0>*)<sym> = t450;

    // 0x141d51658: mov ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x141d51699: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5595;

    // 0x141d516cd: mov ecx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x141d516e6: cmp r14, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x141d516f1: movzx ecx, bl
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x141d516f4: and edx, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x141d516f9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t457;
    *(uint8_t*)0x7fff001fee1e = t458;
    *(uint8_t*)0x7fff001fee1d = t459;
    *(uint8_t*)0x7fff001fee1c = t460;
    *(uint8_t*)0x7fff001fee1b = t461;
    *(uint8_t*)0x7fff001fee1a = t462;
    *(uint8_t*)0x7fff001fee19 = t463;
    *(uint64_t*)0x7fff001fee18 = v5710;

    // 0x141d51720: mov ecx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x141d5172f: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t465;
    *(uint8_t*)0x7fff001fed4e = t466;
    *(uint8_t*)0x7fff001fed4d = t467;
    *(uint8_t*)0x7fff001fed4c = t468;
    *(uint8_t*)0x7fff001fed4b = t469;
    *(uint8_t*)0x7fff001fed4a = t470;
    *(uint8_t*)0x7fff001fed49 = t471;
    *(uint64_t*)0x7fff001fed48 = v5786;

    // 0x141d51770: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t472;
    *(uint8_t*)0x7fff001fed56 = t473;
    *(uint8_t*)0x7fff001fed55 = t474;
    *(uint8_t*)0x7fff001fed54 = t475;
    *(uint8_t*)0x7fff001fed53 = t476;
    *(uint8_t*)0x7fff001fed52 = t477;
    *(uint8_t*)0x7fff001fed51 = t478;
    *(uint64_t*)0x7fff001fed50 = v5878;

    // 0x141d5177c: mov ecx, r13d
    *(bytes<0>*)<sym> = t479;

    // 0x141d5177f: and ecx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x141d51781: add ecx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x141d51783: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t482;

    // 0x141d5178c: and edi, edx
    *(bytes<0>*)<sym> = t483;

    // 0x141d5178e: neg ecx
    *(bytes<0>*)<sym> = t484;

    // 0x141d51790: lea r15d, [rcx + r13]
    *(bytes<0>*)<sym> = t485;

    // 0x141d51794: add r15d, 0x1ea9f7
    *(bytes<0>*)<sym> = t486;

    // 0x141d5179b: and r15d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x141d517ac: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t488;
    *(uint8_t*)0x7fff001fed66 = t489;
    *(uint8_t*)0x7fff001fed65 = t490;
    *(uint8_t*)0x7fff001fed64 = t491;
    *(uint8_t*)0x7fff001fed63 = t492;
    *(uint8_t*)0x7fff001fed62 = t493;
    *(uint8_t*)0x7fff001fed61 = t494;
    *(uint64_t*)0x7fff001fed60 = v5972;

    // 0x141d517b3: and ecx, 0x1f499e
    *(bytes<0>*)<sym> = t495;

    // 0x141d517bb: cmp edi, eax
    *(bytes<0>*)<sym> = t496;

    // 0x141d517c3: cmp r15d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x141d517c9: add edx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x141d517d1: lea r8d, [rdx + r10]
    *(bytes<0>*)<sym> = t499;

    // 0x141d517d8: sub r8d, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x141d517db: sub r8d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x141d517ee: and ebx, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x141d517f1: and edi, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x141d51802: and r11d, 0xd3ec8
    *(bytes<0>*)<sym> = t504;

    // 0x141d5180c: cmp ebx, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x141d51816: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t506;

    // 0x141d51820: and r10d, esi
    *(bytes<0>*)<sym> = t507;

    // 0x141d51823: or r10d, r14d
    *(bytes<0>*)<sym> = t508;

    // 0x141d51826: or ecx, eax
    *(bytes<0>*)<sym> = t509;

    // 0x141d51828: neg ecx
    *(bytes<0>*)<sym> = t510;

    // 0x141d5182c: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t511;

    // 0x141d51835: and edx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x141d51839: cmp edi, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x141d5183e: or eax, edx
    *(bytes<0>*)<sym> = t514;

    // 0x141d51840: or eax, r11d
    *(bytes<0>*)<sym> = t515;

    // 0x141d51843: add r10d, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x141d51846: sub r10d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x141d51849: add r10d, 0xe9f64
    *(bytes<0>*)<sym> = t518;

    // 0x141d518b1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6382;

    // 0x141d518b9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t519;
    *(uint8_t*)0x7fff001fed76 = t520;
    *(uint8_t*)0x7fff001fed75 = t521;
    *(uint8_t*)0x7fff001fed74 = t522;
    *(uint8_t*)0x7fff001fed73 = t523;
    *(uint8_t*)0x7fff001fed72 = t524;
    *(uint8_t*)0x7fff001fed71 = t525;
    *(uint64_t*)0x7fff001fed70 = v6334;

    // 0x141d518db: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t526;
    *(uint8_t*)0x7fff001fee0e = t527;
    *(uint8_t*)0x7fff001fee0d = t528;
    *(uint8_t*)0x7fff001fee0c = t529;
    *(uint8_t*)0x7fff001fee0b = t530;
    *(uint8_t*)0x7fff001fee0a = t531;
    *(uint8_t*)0x7fff001fee09 = t532;
    *(uint64_t*)0x7fff001fee08 = v6456;

    // 0x141d518e4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6475;

    // 0x141d518f6: mov ecx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x141d518f8: and ecx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x141d518fa: add ecx, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x141d518fc: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t536;

    // 0x141d51906: and edx, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x141d51909: neg ecx
    *(bytes<0>*)<sym> = t538;

    // 0x141d5190b: add ecx, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x141d5190e: add ecx, 0x11e3723
    *(bytes<0>*)<sym> = t540;

    // 0x141d51914: and ecx, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x141d51925: and r11d, 0x7e2a0f4
    *(bytes<0>*)<sym> = t542;

    // 0x141d5192f: cmp edx, eax
    *(bytes<0>*)<sym> = t543;

    // 0x141d51937: cmp ecx, edx
    *(bytes<0>*)<sym> = t544;

    // 0x141d5193c: add r15d, r12d
    *(bytes<0>*)<sym> = t545;

    // 0x141d51944: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t546;

    // 0x141d5194b: and r13d, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x141d5194e: sub edx, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x141d51951: sub edx, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x141d51953: and r8d, edx
    *(bytes<0>*)<sym> = t550;

    // 0x141d51968: and esi, 0x53
    *(bytes<0>*)<sym> = t551;

    // 0x141d5196d: cmp r13d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x141d51975: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t553;

    // 0x141d5197f: and eax, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x141d51982: or eax, edx
    *(bytes<0>*)<sym> = t555;

    // 0x141d51984: or r11d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141d51987: neg r11d
    *(bytes<0>*)<sym> = t557;

    // 0x141d5198c: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t558;

    // 0x141d51996: and edx, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x141d5199a: cmp r8d, r13d
    *(bytes<0>*)<sym> = t560;

    // 0x141d519a0: or ebx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x141d519a2: add ebx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x141d519a4: add eax, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x141d519a7: sub eax, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x141d519bd: add eax, 0x229
    *(bytes<0>*)<sym> = t565;

    // 0x141d519f7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t566;
    *(uint8_t*)0x7fff001fee0e = t567;
    *(uint8_t*)0x7fff001fee0d = t568;
    *(uint8_t*)0x7fff001fee0c = t569;
    *(uint8_t*)0x7fff001fee0b = t570;
    *(uint8_t*)0x7fff001fee0a = t571;
    *(uint8_t*)0x7fff001fee09 = t572;
    *(uint64_t*)0x7fff001fee08 = v6969;

    // 0x141d51a37: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7043;

    // 0x141d51a8e: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d51a95: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x25d31a;

    // 0x141d51af4: cmp qword ptr [rbp - 0x50], r10
    *(bytes<0>*)<sym> = v7043;

    // 0x141d51afc: cmp rdx, r10
    *(bytes<0>*)<sym> = v7083;

    // 0x141d51b1c: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d51b2b: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d51b41: cmp esi, edi
    *(bytes<0>*)<sym> = 0xb97c4;

    // 0x141d51bb1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t573;
    *(uint8_t*)0x7fff001feda6 = t574;
    *(uint8_t*)0x7fff001feda5 = t575;
    *(uint8_t*)0x7fff001feda4 = t576;
    *(uint8_t*)0x7fff001feda3 = t577;
    *(uint8_t*)0x7fff001feda2 = t578;
    *(uint8_t*)0x7fff001feda1 = t579;
    *(uint64_t*)0x7fff001feda0 = v7637;

    // 0x141d51c38: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t580;
    *(uint8_t*)0x7fff001fed9e = t581;
    *(uint8_t*)0x7fff001fed9d = t582;
    *(uint8_t*)0x7fff001fed9c = t583;
    *(uint8_t*)0x7fff001fed9b = t584;
    *(uint8_t*)0x7fff001fed9a = t585;
    *(uint8_t*)0x7fff001fed99 = t586;
    *(uint64_t*)0x7fff001fed98 = v7784;

    // 0x141d51c7e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t587;
    *(uint8_t*)0x7fff001fee06 = t588;
    *(uint8_t*)0x7fff001fee05 = t589;
    *(uint8_t*)0x7fff001fee04 = t590;
    *(uint8_t*)0x7fff001fee03 = t591;
    *(uint8_t*)0x7fff001fee02 = t592;
    *(uint8_t*)0x7fff001fee01 = t593;
    *(uint64_t*)0x7fff001fee00 = v7880;

    // 0x141d51ca6: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t594;
    *(uint8_t*)0x7fff001fedf6 = t595;
    *(uint8_t*)0x7fff001fedf5 = t596;
    *(uint8_t*)0x7fff001fedf4 = t597;
    *(uint8_t*)0x7fff001fedf3 = t598;
    *(uint8_t*)0x7fff001fedf2 = t599;
    *(uint8_t*)0x7fff001fedf1 = t600;
    *(uint64_t*)0x7fff001fedf0 = v7940;

    // 0x141d51cdb: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8008;

    // 0x141d51cfc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t601;
    *(uint8_t*)0x7fff001fed96 = t602;
    *(uint8_t*)0x7fff001fed95 = t603;
    *(uint8_t*)0x7fff001fed94 = t604;
    *(uint8_t*)0x7fff001fed93 = t605;
    *(uint8_t*)0x7fff001fed92 = t606;
    *(uint8_t*)0x7fff001fed91 = t607;
    *(uint64_t*)0x7fff001fed90 = v8059;

    // 0x141d51d07: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8078;

    // 0x141d51d0f: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8093;

    // 0x141d51d1a: mov eax, r13d
    *(bytes<0>*)<sym> = t608;

    // 0x141d51d1d: and eax, 0x4e2f9
    *(bytes<0>*)<sym> = t609;

    // 0x141d51d22: add eax, eax
    *(bytes<0>*)<sym> = t610;

    // 0x141d51d29: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t611;

    // 0x141d51d33: and edx, r12d
    *(bytes<0>*)<sym> = t612;

    // 0x141d51d36: neg eax
    *(bytes<0>*)<sym> = t613;

    // 0x141d51d38: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t614;

    // 0x141d51d3c: add ebx, 0x14e2f9
    *(bytes<0>*)<sym> = t615;

    // 0x141d51d42: and ebx, r12d
    *(bytes<0>*)<sym> = t616;

    // 0x141d51d4c: and r8d, 0x3908f
    *(bytes<0>*)<sym> = t617;

    // 0x141d51d56: cmp edx, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x141d51d5e: cmp ebx, edx
    *(bytes<0>*)<sym> = t619;

    // 0x141d51d63: mov esi, eax
    *(bytes<0>*)<sym> = t620;

    // 0x141d51d7d: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t621;
    *(uint8_t*)0x7fff001ff00e = t622;
    *(uint8_t*)0x7fff001ff00d = t623;
    *(uint8_t*)0x7fff001ff00c = t624;
    *(uint8_t*)0x7fff001ff00b = t625;
    *(uint8_t*)0x7fff001ff00a = t626;
    *(uint8_t*)0x7fff001ff009 = t627;
    *(uint64_t*)0x7fff001ff008 = v8235;

    // 0x141d51d88: add ecx, r11d
    *(bytes<0>*)<sym> = t628;

    // 0x141d51d8b: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t629;

    // 0x141d51d94: add eax, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x141d51d99: sub eax, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x141d51d9c: sub eax, esi
    *(bytes<0>*)<sym> = t632;

    // 0x141d51daa: and r9d, r12d
    *(bytes<0>*)<sym> = t633;

    // 0x141d51dad: and edx, r12d
    *(bytes<0>*)<sym> = t634;

    // 0x141d51dbe: and r14d, 0xaceb7
    *(bytes<0>*)<sym> = t635;

    // 0x141d51dc7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t636;

    // 0x141d51dd1: mov ecx, edi
    *(bytes<0>*)<sym> = t637;

    // 0x141d51dd3: and ecx, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x141d51dde: cmp r9d, r11d
    *(bytes<0>*)<sym> = t639;

    // 0x141d51de5: or ecx, esi
    *(bytes<0>*)<sym> = t640;

    // 0x141d51dea: cmp edx, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x141d51df3: add r8d, r15d
    *(bytes<0>*)<sym> = t642;

    // 0x141d51df6: mov dword ptr [rbp - 0x58], r15d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = v8228;

    // 0x141d51dfd: add ecx, eax
    *(bytes<0>*)<sym> = t643;

    // 0x141d51e0c: mov r9d, edx
    *(bytes<0>*)<sym> = t644;

    // 0x141d51e0f: and r9d, r15d
    *(bytes<0>*)<sym> = t645;

    // 0x141d51e12: or r9d, r11d
    *(bytes<0>*)<sym> = t646;

    // 0x141d51e1b: lea eax, [rcx + r15]
    *(bytes<0>*)<sym> = t647;

    // 0x141d51e21: and ebx, r12d
    *(bytes<0>*)<sym> = t648;

    // 0x141d51e24: sub eax, r14d
    *(bytes<0>*)<sym> = t649;

    // 0x141d51e27: sub eax, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x141d51e2a: and r12d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x141d51e3f: xor r13d, eax
    *(bytes<0>*)<sym> = t652;

    // 0x141d51e46: cmp ebx, r15d
    *(bytes<0>*)<sym> = t653;

    // 0x141d51e54: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t654;

    // 0x141d51e6c: add r9d, r14d
    *(bytes<0>*)<sym> = t655;

    // 0x141d51e6f: neg r9d
    *(bytes<0>*)<sym> = t656;

    // 0x141d51e72: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t657;

    // 0x141d51e7f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x141d51e90: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t659;
    *(uint8_t*)0x7fff001fee46 = t660;
    *(uint8_t*)0x7fff001fee45 = t661;
    *(uint8_t*)0x7fff001fee44 = t662;
    *(uint8_t*)0x7fff001fee43 = t663;
    *(uint8_t*)0x7fff001fee42 = t664;
    *(uint8_t*)0x7fff001fee41 = t665;
    *(uint64_t*)0x7fff001fee40 = v8686;

    // 0x141d51e97: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t666;
    *(uint8_t*)0x7fff001fee4e = t667;
    *(uint8_t*)0x7fff001fee4d = t668;
    *(uint8_t*)0x7fff001fee4c = t669;
    *(uint8_t*)0x7fff001fee4b = t670;
    *(uint8_t*)0x7fff001fee4a = t671;
    *(uint8_t*)0x7fff001fee49 = t672;
    *(uint64_t*)0x7fff001fee48 = v8701;

    // 0x141d51ea2: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t673;
    *(uint8_t*)0x7fff001fee76 = t674;
    *(uint8_t*)0x7fff001fee75 = t675;
    *(uint8_t*)0x7fff001fee74 = t676;
    *(uint8_t*)0x7fff001fee73 = t677;
    *(uint8_t*)0x7fff001fee72 = t678;
    *(uint8_t*)0x7fff001fee71 = t679;
    *(uint64_t*)0x7fff001fee70 = v8714;

    // 0x141d51ead: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t680;
    *(uint8_t*)0x7fff001fef2e = t681;
    *(uint8_t*)0x7fff001fef2d = t682;
    *(uint8_t*)0x7fff001fef2c = t683;
    *(uint8_t*)0x7fff001fef2b = t684;
    *(uint8_t*)0x7fff001fef2a = t685;
    *(uint8_t*)0x7fff001fef29 = t686;
    *(uint64_t*)0x7fff001fef28 = v8727;

    // 0x141d51eb8: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t687;
    *(uint8_t*)0x7fff001fef3e = t688;
    *(uint8_t*)0x7fff001fef3d = t689;
    *(uint8_t*)0x7fff001fef3c = t690;
    *(uint8_t*)0x7fff001fef3b = t691;
    *(uint8_t*)0x7fff001fef3a = t692;
    *(uint8_t*)0x7fff001fef39 = t693;
    *(uint64_t*)0x7fff001fef38 = v8740;

    // 0x141d51ec3: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t694;
    *(uint8_t*)0x7fff001fef66 = t695;
    *(uint8_t*)0x7fff001fef65 = t696;
    *(uint8_t*)0x7fff001fef64 = t697;
    *(uint8_t*)0x7fff001fef63 = t698;
    *(uint8_t*)0x7fff001fef62 = t699;
    *(uint8_t*)0x7fff001fef61 = t700;
    *(uint64_t*)0x7fff001fef60 = v8753;

    // 0x141d51ed1: movzx eax, dl
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x141d51f35: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t703;
    *(uint8_t*)0x7fff001fefb6 = t704;
    *(uint8_t*)0x7fff001fefb5 = t705;
    *(uint8_t*)0x7fff001fefb4 = t706;
    *(uint8_t*)0x7fff001fefb3 = t707;
    *(uint8_t*)0x7fff001fefb2 = t708;
    *(uint8_t*)0x7fff001fefb1 = t709;
    *(uint64_t*)0x7fff001fefb0 = v8932;

    // 0x141d51fbc: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t710;
    *(uint8_t*)0x7fff001fefde = t711;
    *(uint8_t*)0x7fff001fefdd = t712;
    *(uint8_t*)0x7fff001fefdc = t713;
    *(uint8_t*)0x7fff001fefdb = t714;
    *(uint8_t*)0x7fff001fefda = t715;
    *(uint8_t*)0x7fff001fefd9 = t716;
    *(uint64_t*)0x7fff001fefd8 = v9073;

    // 0x141d51fd7: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x26;
    *(uint8_t*)0x7fff001fefe6 = 0xd8;
    *(uint8_t*)0x7fff001fefe5 = 0x72;
    *(uint8_t*)0x7fff001fefe4 = 0x40;
    *(uint8_t*)0x7fff001fefe3 = 0xb9;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0x67;
    *(uint64_t*)0x7fff001fefe0 = v9102;

    // 0x140476eb7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x140476ebc;

    // 0x140476ec4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6e;
    *(uint64_t*)0x7fff001feff8 = 0x140476ec8;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t717;
    *(uint8_t*)0x7fff001feff6 = t718;
    *(uint8_t*)0x7fff001feff5 = t719;
    *(uint8_t*)0x7fff001feff4 = t720;
    *(uint8_t*)0x7fff001feff3 = t721;
    *(uint8_t*)0x7fff001feff2 = t722;
    *(uint8_t*)0x7fff001feff1 = t723;
    *(uint64_t*)0x7fff001feff0 = v9383;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t724;
    *(uint8_t*)0x7fff001fefee = t725;
    *(uint8_t*)0x7fff001fefed = t726;
    *(uint8_t*)0x7fff001fefec = t727;
    *(uint8_t*)0x7fff001fefeb = t728;
    *(uint8_t*)0x7fff001fefea = t729;
    *(uint8_t*)0x7fff001fefe9 = t730;
    *(uint64_t*)0x7fff001fefe8 = v9413;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xd34b71dd7411b6b8: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t731;
    *(uint8_t*)0xeeef6d80d565bf28 = t731;

    // 0xd34b71dd7411b6ba: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t732;
    *(uint8_t*)0xeeef6d80d565bf28 = t732;

    // 0xd34b71dd7411b6bc: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t733;
    *(uint8_t*)0xeeef6d80d565bf28 = t733;

    // 0xd34b71dd7411b6be: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t734;
    *(uint8_t*)0xeeef6d80d565bf28 = t734;

    // 0xd34b71dd7411b6c0: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t735;
    *(uint8_t*)0xeeef6d80d565bf28 = t735;

    // 0xd34b71dd7411b6c2: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t736;
    *(uint8_t*)0xeeef6d80d565bf28 = t736;

    // 0xd34b71dd7411b6c4: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t737;
    *(uint8_t*)0xeeef6d80d565bf28 = t737;

    // 0xd34b71dd7411b6c6: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t738;
    *(uint8_t*)0xeeef6d80d565bf28 = t738;

    // 0xd34b71dd7411b6c8: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t739;
    *(uint8_t*)0xeeef6d80d565bf28 = t739;

    // 0xd34b71dd7411b6ca: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t740;
    *(uint8_t*)0xeeef6d80d565bf28 = t740;

    // 0xd34b71dd7411b6cc: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t741;
    *(uint8_t*)0xeeef6d80d565bf28 = t741;

    // 0xd34b71dd7411b6ce: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t742;
    *(uint8_t*)0xeeef6d80d565bf28 = t742;

    // 0xd34b71dd7411b6d0: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t743;
    *(uint8_t*)0xeeef6d80d565bf28 = t743;

    // 0xd34b71dd7411b6d2: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t744;
    *(uint8_t*)0xeeef6d80d565bf28 = t744;

    // 0xd34b71dd7411b6d4: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t745;
    *(uint8_t*)0xeeef6d80d565bf28 = t745;

    // 0xd34b71dd7411b6d6: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t746;
    *(uint8_t*)0xeeef6d80d565bf28 = t746;

    // 0xd34b71dd7411b6d8: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t747;
    *(uint8_t*)0xeeef6d80d565bf28 = t747;

    // 0xd34b71dd7411b6da: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t748;
    *(uint8_t*)0xeeef6d80d565bf28 = t748;

    // 0xd34b71dd7411b6dc: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t749;
    *(uint8_t*)0xeeef6d80d565bf28 = t749;

    // 0xd34b71dd7411b6de: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t750;
    *(uint8_t*)0xeeef6d80d565bf28 = t750;

    // 0xd34b71dd7411b6e0: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t751;
    *(uint8_t*)0xeeef6d80d565bf28 = t751;

    // 0xd34b71dd7411b6e2: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t752;
    *(uint8_t*)0xeeef6d80d565bf28 = t752;

    // 0xd34b71dd7411b6e4: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t753;
    *(uint8_t*)0xeeef6d80d565bf28 = t753;

    // 0xd34b71dd7411b6e6: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t754;
    *(uint8_t*)0xeeef6d80d565bf28 = t754;

    // 0xd34b71dd7411b6e8: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t755;
    *(uint8_t*)0xeeef6d80d565bf28 = t755;

    // 0xd34b71dd7411b6ea: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t756;
    *(uint8_t*)0xeeef6d80d565bf28 = t756;

    // 0xd34b71dd7411b6ec: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t757;
    *(uint8_t*)0xeeef6d80d565bf28 = t757;

    // 0xd34b71dd7411b6ee: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t758;
    *(uint8_t*)0xeeef6d80d565bf28 = t758;

    // 0xd34b71dd7411b6f0: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t759;
    *(uint8_t*)0xeeef6d80d565bf28 = t759;

    // 0xd34b71dd7411b6f2: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t760;
    *(uint8_t*)0xeeef6d80d565bf28 = t760;

    // 0xd34b71dd7411b6f4: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t761;
    *(uint8_t*)0xeeef6d80d565bf28 = t761;

    // 0xd34b71dd7411b6f6: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t762;
    *(uint8_t*)0xeeef6d80d565bf28 = t762;

    // 0xd34b71dd7411b6f8: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t763;
    *(uint8_t*)0xeeef6d80d565bf28 = t763;

    // 0xd34b71dd7411b6fa: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t764;
    *(uint8_t*)0xeeef6d80d565bf28 = t764;

    // 0xd34b71dd7411b6fc: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t765;
    *(uint8_t*)0xeeef6d80d565bf28 = t765;

    // 0xd34b71dd7411b6fe: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t766;
    *(uint8_t*)0xeeef6d80d565bf28 = t766;

    // 0xd34b71dd7411b700: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t767;
    *(uint8_t*)0xeeef6d80d565bf28 = t767;

    // 0xd34b71dd7411b702: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t768;
    *(uint8_t*)0xeeef6d80d565bf28 = t768;

    // 0xd34b71dd7411b704: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t769;
    *(uint8_t*)0xeeef6d80d565bf28 = t769;

    // 0xd34b71dd7411b706: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t770;
    *(uint8_t*)0xeeef6d80d565bf28 = t770;

    // 0xd34b71dd7411b708: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t771;
    *(uint8_t*)0xeeef6d80d565bf28 = t771;

    // 0xd34b71dd7411b70a: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t772;
    *(uint8_t*)0xeeef6d80d565bf28 = t772;

    // 0xd34b71dd7411b70c: add byte ptr [rax], al
    *(uint8_t*)0xeeef6d80d565bf28 = t773;
    *(uint8_t*)0xeeef6d80d565bf28 = t773;
```
