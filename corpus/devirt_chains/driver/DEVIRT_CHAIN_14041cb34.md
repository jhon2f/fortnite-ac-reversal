# Devirtualized pseudocode — chain driver_14041cb34

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041cb34` |
| seed | `0x888330be7ac01fe0` |
| insns_emulated | `4000` |
| expected_insns | `1104` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd24ed8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2620 |
| raw mem_writes | 4567 |
| stmts after lifting | 5021 |
| constant-only writes before fold | 2806 |
| constant-only writes after fold  | 2806 |
| byte-stores coalesced | 248 |
| stmts killed by DCE | 2136 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd24eda
```

## CSE common sub-expressions

```
    t1 = (v2837 + v2055)
    t2 = (v2911 - v2888)
    t3 = (v2921 + v2913)
    t4 = zext<?>(v3038)
    t5 = zext<?>(v3053)
    t6 = zext<?>(v3067)
    t7 = zext<?>(v3075)
    t8 = zext<?>(v3083)
    t9 = zext<?>(v3098)
   t10 = zext<?>(v3101)
   t11 = concat(extract<63:16>(v3102), extract<15:0>(v3101))
   t12 = zext<?>(v3150)
   t13 = zext<?>(v3159)
   t14 = zext<?>(v3167)
   t15 = (v5175 ^ v5171)
   t16 = (v5177 * v5171)
   t17 = (v5188 >> 0x3c)
   t18 = (v5197 >> 0x20)
   t19 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
   t20 = (v5206 ^ v5184)
   t21 = (v5221 * v5171)
   t22 = (v5234 ^ v5232)
   t23 = (v5236 * v5232)
   t24 = (v5247 >> 0x3c)
   t25 = (v5256 >> 0x20)
   t26 = (v5258 >> (zext<64>(extract<7:0>(v5249)) & 0x3f))
   t27 = (v5265 ^ v5243)
   t28 = (v5272 * v5232)
   t29 = (v5228 ^ v5279)
   t30 = (v5290 ^ v5283)
   t31 = (v5301 ^ v5299)
   t32 = (v5303 * v5299)
   t33 = (v5314 >> 0x3c)
   t34 = (v5323 >> 0x20)
   t35 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t36 = (v5332 ^ v5310)
   t37 = (v5339 * v5299)
   t38 = (v5346 ^ v5279)
   t39 = (v5357 ^ v5350)
   t40 = (v5359 | v5292)
   t41 = concat(extract<63:8>(v5292), ((v5407 == 1) ? 0x1 : 0x0))
   t42 = (v5424 ^ v5422)
   t43 = (v5426 * v5422)
   t44 = (v5437 >> 0x3c)
   t45 = (v5446 >> 0x20)
   t46 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
   t47 = (v5455 ^ v5433)
   t48 = (v5462 * v5422)
   t49 = (v5469 ^ v5279)
   t50 = (v5487 ^ v5480)
   t51 = concat(0x0, ((v5501 == 1) ? 0x1 : 0x0))
   t52 = (v5173 ^ v5516)
   t53 = (v5518 * v5516)
   t54 = (v5529 >> 0x3c)
   t55 = (v5538 >> 0x20)
   t56 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
   t57 = (v5547 ^ v5525)
   t58 = (v5574 * v5516)
   t59 = (v5581 ^ v5279)
   t60 = (v5603 - v5213)
   t61 = (v5623 + v5615)
   t62 = (v6375 * v6377)
   t63 = (v6383 * v6377)
   t64 = (v6391 - v6423)
   t65 = -(v6419)
   t66 = (v6489 - v6419)
   t67 = (v6707 | v5402)
   t68 = concat(0x7fff001fee, ((v6714 == 0) ? 0x1 : 0x0))
   t69 = concat(0x7fff001fee, (((v6714 == 0) ? 0x1 : 0x0) | 0x1))
   t70 = concat(0x7fff001fee, ((((v6714 == 0) ? 0x1 : 0x0) | 0x1) & 0xb7))
   t71 = zext<?>(v6759)
   t72 = zext<?>(v6775)
   t73 = (v6783 * v6654)
   t74 = (v6854 * v6861)
   t75 = (v6947 * v6932)
   t76 = (v6953 - v6930)
   t77 = (v6844 + v6955)
   t78 = (v7114 * v7116)
   t79 = (v7122 * v7116)
   t80 = (v7118 - v7160)
   t81 = (v7233 * v6861)
   t82 = (v6861 * v7211)
   t83 = (v7327 - v7325)
   t84 = (v7337 + v7329)
   t85 = (v7141 - v7441)
   t86 = -(v7441)
   t87 = (v7765 * v7767)
   t88 = (v7791 * v7767)
   t89 = (v7836 * v6932)
   t90 = (v7838 + v2958)
   t91 = (v8098 * v8091)
   t92 = (v8104 + v8100)
   t93 = (v7124 - v7441)
   t94 = (v8499 - v8493)
   t95 = (v8495 - v8612)
   t96 = (v8614 + v8605)
   t97 = (v8945 + v8622)
   t98 = (v11148 ^ v11144)
   t99 = (v11150 * v11144)
  t100 = (v11161 >> 0x3c)
  t101 = (v11170 >> 0x20)
  t102 = (v11172 >> (zext<64>(extract<7:0>(v11163)) & 0x3f))
  t103 = (v11188 ^ v11186)
  t104 = (v11192 * v11186)
  t105 = (v11203 >> 0x3c)
  t106 = (v11212 >> 0x20)
  t107 = (v11214 >> (zext<64>(extract<7:0>(v11205)) & 0x3f))
  t108 = (v11179 ^ v11157)
  t109 = (v11228 * v11144)
  t110 = (v11221 ^ v11199)
  t111 = (v11239 * v11186)
  t112 = (v11246 ^ v11235)
  t113 = (v11310 ^ v11303)
  t114 = concat(0xb98e4adf921187, ((v11317 == 0) ? 0x1 : 0x0))
  t115 = (v11338 ^ v11336)
  t116 = (v11340 * v11336)
  t117 = (v11351 >> 0x3c)
  t118 = (v11360 >> 0x20)
  t119 = (v11362 >> (zext<64>(extract<7:0>(v11353)) & 0x3f))
  t120 = (v11369 ^ v11347)
  t121 = (v11376 * v11336)
  t122 = (v11383 ^ v11235)
  t123 = concat(0x0, ((v11409 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, ((v11409 == 0) ? 0x1 : 0x0))
  t125 = (v11428 ^ v11426)
  t126 = (v11430 * v11426)
  t127 = (v11441 >> 0x3c)
  t128 = (v11450 >> 0x20)
  t129 = (v11452 >> (zext<64>(extract<7:0>(v11443)) & 0x3f))
  t130 = (v11459 ^ v11437)
  t131 = (v11466 * v11426)
  t132 = (v11473 ^ v11235)
  t133 = zext<?>(v11484)
  t134 = concat(extract<63:8>(v11485), (((v11409 == 0) ? 0x1 : 0x0) | ((v11317 == 0) ? 0x1 : 0x0)))
  t135 = (v11494 ^ v11477)
  t136 = concat(extract<63:8>(v11387), ((v11501 == 0) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v11485), ((((v11409 == 0) ? 0x1 : 0x0) | ((v11317 == 0) ? 0x1 : 0x0)) | ((v11501 == 0) ? 0x1 : 0x0)))
  t138 = concat(extract<63:8>(v11485), (((((v11409 == 0) ? 0x1 : 0x0) | ((v11317 == 0) ? 0x1 : 0x0)) | ((v11501 == 0) ? 0x1 : 0x0)) & 0x1))
  t139 = concat(extract<63:8>(v11485), 0x0)
  t140 = (v11654 * v8732)
  t141 = (v11662 ^ v11660)
  t142 = (v11664 * v11660)
  t143 = (v11675 >> 0x3c)
  t144 = (v11684 >> 0x20)
  t145 = (v11686 >> (zext<64>(extract<7:0>(v11677)) & 0x3f))
  t146 = (v11693 ^ v11671)
  t147 = (v11712 * v11660)
  t148 = (v11725 ^ v11723)
  t149 = (v11727 * v11723)
  t150 = (v11738 >> 0x3c)
  t151 = (v11747 >> 0x20)
  t152 = (v11749 >> (zext<64>(extract<7:0>(v11740)) & 0x3f))
  t153 = (v11756 ^ v11734)
  t154 = (v11763 * v11723)
  t155 = (v11770 ^ v11719)
  t156 = (v11819 ^ v11812)
  t157 = (v11845 ^ v11843)
  t158 = (v11847 * v11843)
  t159 = (v11858 >> 0x3c)
  t160 = (v11867 >> 0x20)
  t161 = (v11869 >> (zext<64>(extract<7:0>(v11860)) & 0x3f))
  t162 = (v11876 ^ v11854)
  t163 = (v11883 * v11843)
  t164 = (v11890 ^ v11719)
  t165 = (v11901 ^ v11894)
  t166 = concat(0xb98e4adf921187, ((v11908 == 1) ? 0x1 : 0x0))
  t167 = (v11929 ^ v11927)
  t168 = (v11931 * v11927)
  t169 = (v11942 >> 0x3c)
  t170 = (v11951 >> 0x20)
  t171 = (v11953 >> (zext<64>(extract<7:0>(v11944)) & 0x3f))
  t172 = (v11960 ^ v11938)
  t173 = (v11967 * v11927)
  t174 = (v11974 ^ v11719)
  t175 = (v11985 ^ v11978)
  t176 = concat(0xb98e4adf921187, ((v11992 == 1) ? 0x1 : 0x0))
  t177 = (v11656 ^ v12011)
  t178 = (v12013 * v12011)
  t179 = (v12024 >> 0x3c)
  t180 = (v12033 >> 0x20)
  t181 = (v12035 >> (zext<64>(extract<7:0>(v12026)) & 0x3f))
  t182 = (v12042 ^ v12020)
  t183 = (v12049 * v12011)
  t184 = (v12056 ^ v11719)
  t185 = (v12060 - v11704)
  t186 = (v12078 - v11808)
  t187 = (v12136 + v12086)
  t188 = concat(0xb98e4adf921187, (((v11908 == 1) ? 0x1 : 0x0) & ((v11826 == 1) ? 0x1 : 0x0)))
  t189 = concat(0xb98e4adf921187, ((((v11908 == 1) ? 0x1 : 0x0) & ((v11826 == 1) ? 0x1 : 0x0)) & ((v11992 == 1) ? 0x1 : 0x0)))
  t190 = zext<?>(v12380)
  t191 = zext<?>(v12383)
  t192 = (v12138 * v12384)
  t193 = (v11808 + v12402)
  t194 = (v12419 + v11704)
  t195 = (v12429 - v12421)
  t196 = (v12586 - v12402)
  t197 = (v12610 + v12602)
  t198 = (v12421 + v8467)
  t199 = (v12636 + v12628)
  t200 = (v12714 * v12716)
  t201 = (v12706 + v12716)
  t202 = (v12698 + v12754)
  t203 = (v12718 + v12706)
  t204 = (v12782 - v12754)
  t205 = (v12766 - v12754)
  t206 = (v12758 + v12818)
  t207 = (v12784 - v12818)
  t208 = (v12774 - v12754)
  t209 = (v12722 - v12852)
  t210 = (v12844 - v12814)
  t211 = (v12860 - v12814)
  t212 = (v12868 * v12384)
  t213 = (v12820 + v12884)
  t214 = (v12828 - v12884)
  t215 = (v12876 - v12884)
  t216 = concat(0x0, (((v11409 == 0) ? 0x1 : 0x0) | ((v11501 == 0) ? 0x1 : 0x0)))
  t217 = concat(0x0, ((((v11409 == 0) ? 0x1 : 0x0) | ((v11501 == 0) ? 0x1 : 0x0)) | ((v11317 == 0) ? 0x1 : 0x0)))
  t218 = concat(0x0, (((((v11409 == 0) ? 0x1 : 0x0) | ((v11501 == 0) ? 0x1 : 0x0)) | ((v11317 == 0) ? 0x1 : 0x0)) & 0x1))
  t219 = concat(0x0, ((v11992 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, (((v11992 == 1) ? 0x1 : 0x0) & ((v11908 == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, ((((v11992 == 1) ? 0x1 : 0x0) & ((v11908 == 1) ? 0x1 : 0x0)) & ((v11826 == 1) ? 0x1 : 0x0)))
  t222 = zext<?>(v13270)
  t223 = zext<?>(v13273)
  t224 = zext<?>(v13281)
  t225 = -(v13478)
  t226 = (v13512 * v13514)
  t227 = (v13516 + v13504)
  t228 = (v13514 + v13504)
  t229 = (v13496 + v13548)
  t230 = (v13528 - v13548)
  t231 = (v13536 - v13548)
  t232 = (v13552 + v13598)
  t233 = (v13560 - v13598)
  t234 = (v13624 - v13616)
  t235 = (v13626 - v13594)
  t236 = (v13666 * v13648)
  t237 = (v13600 + v13668)
  t238 = (v13634 - v13668)
  t239 = (v13713 * v13715)
  t240 = concat(extract<63:8>(v13672), 0x42)
  t241 = (v13774 * v13715)
  t242 = (v13715 * v13754)
  t243 = (v13784 | v13592)
  t244 = (v13793 * v13786)
  t245 = (v13762 + v13801)
  t246 = -(v13801)
  t247 = (v13832 + v13824)
  t248 = (v13889 * v13885)
  t249 = (v13901 + v13891)
  t250 = (v13913 + v13905)
  t251 = (v13923 * v13887)
  t252 = (v13929 * v13887)
  t253 = (v13940 * v13887)
  t254 = (v13925 + v13946)
  t255 = (v13936 - v13946)
  t256 = (v13942 - v13981)
  t257 = (v14000 * v13786)
  t258 = (v14054 - v14008)
  t259 = (v13891 - v13981)
  t260 = (v14373 - v14008)
  t261 = (v14389 + v14369)
  t262 = (v14407 + v14008)
  t263 = -(v14729)
  t264 = (v14753 * v14729)
  t265 = (v14755 - v14749)
  t266 = (v14759 * v14767)
  t267 = (v14769 + v14749)
  t268 = (v14729 + v14773)
  t269 = -(v14773)
  t270 = (v15044 * v14767)
  t271 = (v15036 + v15068)
  t272 = (v15052 - v15068)
  t273 = (v15060 - v15068)
  t274 = (v15130 | v11821)
  t275 = (v15132 | v11903)
  t276 = concat(extract<63:8>(v15159), ((v15164 == 0) ? 0x1 : 0x0))
  t277 = (v15182 | v11312)
  t278 = concat(0x0, ((v15189 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v15310)
  t280 = zext<?>(v15313)
  t281 = zext<?>(v15323)
  t282 = concat(extract<63:8>(v15314), 0x1)
  t283 = zext<?>(v15342)
  t284 = zext<?>(v15373)
  t285 = (v15555 * v15557)
  t286 = (v15575 * v15577)
  t287 = (v15589 * v15585)
  t288 = (v15585 * v15595)
  t289 = (v15597 + v15579)
  t290 = (v15609 * v15577)
  t291 = (v15611 + v15591)
  t292 = (v15623 | v11795)
  t293 = (v15632 * v15615)
  t294 = (v15643 * v15595)
  t295 = (v15645 + v15591)
  t296 = (v15601 + v15639)
  t297 = (v15649 - v15639)
  t298 = (v16082 * v16084)
  t299 = (v16086 & 0xffffffffffffff00)
  t300 = (v16097 | v16090)
  t301 = -(v16099)
  t302 = (v16142 * v16140)
  t303 = (v16144 + v16132)
  t304 = (v16084 + v16132)
  t305 = (v16160 - v16156)
  t306 = (v16184 - v16156)
  t307 = (v16208 - v16204)
  t308 = (v16124 + v16156)
  t309 = (v16216 * v12384)
  t310 = (v16204 + v16240)
  t311 = (v16232 + v16244)
  t312 = (v16194 - v16244)
  t313 = (v16268 - v16156)
  t314 = (v16284 - v16204)
  t315 = (v16292 - v16240)
  t316 = (v16751 - v16743)
  t317 = (v16761 + v16753)
  t318 = (v16763 * v16771)
  t319 = (v16773 + v16743)
  t320 = (v16785 - v16777)
  t321 = (v16809 - v16801)
  t322 = (v16819 + v16811)
  t323 = (v16801 + v8467)
  t324 = (v16841 + v16833)
  t325 = (v16946 * v16771)
  t326 = (v16936 - v16954)
  t327 = (v16966 + v16958)
  t328 = (v16980 + v16884)
  t329 = (v17024 + v16954)
  t330 = (v17056 + v17048)
  t331 = (v17058 + v12661)
  t332 = (v17240 * v17238)
  t333 = (v17246 >> 0x20)
  t334 = (v17255 >> 0x3c)
  t335 = (v17248 >> (zext<64>(extract<7:0>(v17257)) & 0x3f))
  t336 = (v17264 ^ v17242)
  t337 = (v17273 * v17238)
  t338 = (v17280 ^ v17234)
  t339 = (v17236 << 0x30)
  t340 = (v17291 | v17130)
  t341 = (v17305 * v17284)
  t342 = -(v17307)
  t343 = (v17323 * v17284)
  t344 = (v17329 ^ v17234)
  t345 = (v17331 ^ v17325)
  t346 = (v17345 * v17284)
  t347 = (v17351 - v17347)
  t348 = extract<63:56>(v2048)
  t349 = extract<55:48>(v2048)
  t350 = extract<47:40>(v2048)
  t351 = extract<39:32>(v2048)
  t352 = extract<31:24>(v2048)
  t353 = extract<23:16>(v2048)
  t354 = extract<15:8>(v2048)
  t355 = extract<63:56>(v2050)
  t356 = extract<55:48>(v2050)
  t357 = extract<47:40>(v2050)
  t358 = extract<39:32>(v2050)
  t359 = extract<31:24>(v2050)
  t360 = extract<23:16>(v2050)
  t361 = extract<15:8>(v2050)
  t362 = extract<63:56>(v2054)
  t363 = extract<55:48>(v2054)
  t364 = extract<47:40>(v2054)
  t365 = extract<39:32>(v2054)
  t366 = extract<31:24>(v2054)
  t367 = extract<23:16>(v2054)
  t368 = extract<15:8>(v2054)
  t369 = extract<63:56>(v2058)
  t370 = extract<55:48>(v2058)
  t371 = extract<47:40>(v2058)
  t372 = extract<39:32>(v2058)
  t373 = extract<31:24>(v2058)
  t374 = extract<23:16>(v2058)
  t375 = extract<15:8>(v2058)
  t376 = extract<63:56>(v2056)
  t377 = extract<55:48>(v2056)
  t378 = extract<47:40>(v2056)
  t379 = extract<39:32>(v2056)
  t380 = extract<31:24>(v2056)
  t381 = extract<23:16>(v2056)
  t382 = extract<15:8>(v2056)
  t383 = extract<63:56>(v2051)
  t384 = extract<55:48>(v2051)
  t385 = extract<47:40>(v2051)
  t386 = extract<39:32>(v2051)
  t387 = extract<31:24>(v2051)
  t388 = extract<23:16>(v2051)
  t389 = extract<15:8>(v2051)
  t390 = extract<63:56>(v2053)
  t391 = extract<55:48>(v2053)
  t392 = extract<47:40>(v2053)
  t393 = extract<39:32>(v2053)
  t394 = extract<31:24>(v2053)
  t395 = extract<23:16>(v2053)
  t396 = extract<15:8>(v2053)
  t397 = extract<63:56>(v2055)
  t398 = extract<55:48>(v2055)
  t399 = extract<47:40>(v2055)
  t400 = extract<39:32>(v2055)
  t401 = extract<31:24>(v2055)
  t402 = extract<23:16>(v2055)
  t403 = extract<15:8>(v2055)
  t404 = extract<63:56>(v2057)
  t405 = extract<55:48>(v2057)
  t406 = extract<47:40>(v2057)
  t407 = extract<39:32>(v2057)
  t408 = extract<31:24>(v2057)
  t409 = extract<23:16>(v2057)
  t410 = extract<15:8>(v2057)
  t411 = extract<63:56>(v2403)
  t412 = extract<55:48>(v2403)
  t413 = extract<47:40>(v2403)
  t414 = extract<39:32>(v2403)
  t415 = extract<31:24>(v2403)
  t416 = extract<23:16>(v2403)
  t417 = extract<15:8>(v2403)
  t418 = extract<63:56>(v2059)
  t419 = extract<55:48>(v2059)
  t420 = extract<47:40>(v2059)
  t421 = extract<39:32>(v2059)
  t422 = extract<31:24>(v2059)
  t423 = extract<23:16>(v2059)
  t424 = extract<15:8>(v2059)
  t425 = extract<63:56>(v2049)
  t426 = extract<55:48>(v2049)
  t427 = extract<47:40>(v2049)
  t428 = extract<39:32>(v2049)
  t429 = extract<31:24>(v2049)
  t430 = extract<23:16>(v2049)
  t431 = extract<15:8>(v2049)
  t432 = extract<63:56>(v2805)
  t433 = extract<55:48>(v2805)
  t434 = extract<47:40>(v2805)
  t435 = extract<39:32>(v2805)
  t436 = extract<31:24>(v2805)
  t437 = extract<23:16>(v2805)
  t438 = extract<15:8>(v2805)
  t439 = extract<63:56>(v2818)
  t440 = extract<55:48>(v2818)
  t441 = extract<47:40>(v2818)
  t442 = extract<39:32>(v2818)
  t443 = extract<31:24>(v2818)
  t444 = extract<23:16>(v2818)
  t445 = extract<15:8>(v2818)
  t446 = extract<63:56>(v2896)
  t447 = extract<55:48>(v2896)
  t448 = extract<47:40>(v2896)
  t449 = extract<39:32>(v2896)
  t450 = extract<31:24>(v2896)
  t451 = extract<23:16>(v2896)
  t452 = extract<15:8>(v2896)
  t453 = extract<63:56>(v2958)
  t454 = extract<55:48>(v2958)
  t455 = extract<47:40>(v2958)
  t456 = extract<39:32>(v2958)
  t457 = extract<31:24>(v2958)
  t458 = extract<23:16>(v2958)
  t459 = extract<15:8>(v2958)
  t460 = extract<63:56>(v2999)
  t461 = extract<55:48>(v2999)
  t462 = extract<47:40>(v2999)
  t463 = extract<39:32>(v2999)
  t464 = extract<31:24>(v2999)
  t465 = extract<23:16>(v2999)
  t466 = extract<15:8>(v2999)
  t467 = extract<63:56>(v3012)
  t468 = extract<55:48>(v3012)
  t469 = extract<47:40>(v3012)
  t470 = extract<39:32>(v3012)
  t471 = extract<31:24>(v3012)
  t472 = extract<23:16>(v3012)
  t473 = extract<15:8>(v3012)
  t474 = extract<31:0>(v2831)
  t475 = extract<63:56>(v2831)
  t476 = extract<55:48>(v2831)
  t477 = extract<47:40>(v2831)
  t478 = extract<39:32>(v2831)
  t479 = extract<31:24>(v2831)
  t480 = extract<23:16>(v2831)
  t481 = extract<15:8>(v2831)
  t482 = (v3053 & 0x3ffff)
  t483 = (v3038 & 0x3ffff)
  t484 = (v3098 >> 0x12)
  t485 = extract<31:0>(v3142)
  t486 = (v3150 << 0x12)
  t487 = (v3159 | v3083)
  t488 = extract<31:24>(v3167)
  t489 = extract<23:16>(v3167)
  t490 = extract<15:8>(v3167)
  t491 = extract<7:0>(v3167)
  t492 = extract<63:56>(v5402)
  t493 = extract<55:48>(v5402)
  t494 = extract<47:40>(v5402)
  t495 = extract<39:32>(v5402)
  t496 = extract<31:24>(v5402)
  t497 = extract<23:16>(v5402)
  t498 = extract<15:8>(v5402)
  t499 = extract<63:56>(v5496)
  t500 = extract<55:48>(v5496)
  t501 = extract<47:40>(v5496)
  t502 = extract<39:32>(v5496)
  t503 = extract<31:24>(v5496)
  t504 = extract<23:16>(v5496)
  t505 = extract<15:8>(v5496)
  t506 = extract<63:56>(v5585)
  t507 = extract<55:48>(v5585)
  t508 = extract<47:40>(v5585)
  t509 = extract<39:32>(v5585)
  t510 = extract<31:24>(v5585)
  t511 = extract<23:16>(v5585)
  t512 = extract<15:8>(v5585)
  t513 = extract<63:56>(v6644)
  t514 = extract<55:48>(v6644)
  t515 = extract<47:40>(v6644)
  t516 = extract<39:32>(v6644)
  t517 = extract<31:24>(v6644)
  t518 = extract<23:16>(v6644)
  t519 = extract<15:8>(v6644)
  t520 = ((((v6714 == 0) ? 0x1 : 0x0) | 0x1) & 0xb7)
  t521 = zext<?>(v6758)
  t522 = extract<63:56>(v6760)
  t523 = extract<55:48>(v6760)
  t524 = extract<47:40>(v6760)
  t525 = extract<39:32>(v6760)
  t526 = extract<31:24>(v6759)
  t527 = extract<23:16>(v6759)
  t528 = extract<15:8>(v6759)
  t529 = (0xb7 & v6759)
  t530 = extract<63:56>(v6794)
  t531 = extract<55:48>(v6794)
  t532 = extract<47:40>(v6794)
  t533 = extract<39:32>(v6794)
  t534 = extract<31:24>(v6794)
  t535 = extract<23:16>(v6794)
  t536 = extract<15:8>(v6794)
  t537 = extract<63:56>(v6863)
  t538 = extract<55:48>(v6863)
  t539 = extract<47:40>(v6863)
  t540 = extract<39:32>(v6863)
  t541 = extract<31:24>(v6863)
  t542 = extract<23:16>(v6863)
  t543 = extract<15:8>(v6863)
  t544 = extract<63:56>(v6932)
  t545 = extract<55:48>(v6932)
  t546 = extract<47:40>(v6932)
  t547 = extract<39:32>(v6932)
  t548 = extract<31:24>(v6932)
  t549 = extract<23:16>(v6932)
  t550 = extract<15:8>(v6932)
  t551 = extract<63:56>(v6955)
  t552 = extract<55:48>(v6955)
  t553 = extract<47:40>(v6955)
  t554 = extract<39:32>(v6955)
  t555 = extract<31:24>(v6955)
  t556 = extract<23:16>(v6955)
  t557 = extract<15:8>(v6955)
  t558 = extract<63:56>(v7124)
  t559 = extract<55:48>(v7124)
  t560 = extract<47:40>(v7124)
  t561 = extract<39:32>(v7124)
  t562 = extract<31:24>(v7124)
  t563 = extract<23:16>(v7124)
  t564 = extract<15:8>(v7124)
  t565 = extract<63:56>(v7160)
  t566 = extract<55:48>(v7160)
  t567 = extract<47:40>(v7160)
  t568 = extract<39:32>(v7160)
  t569 = extract<31:24>(v7160)
  t570 = extract<23:16>(v7160)
  t571 = extract<15:8>(v7160)
  t572 = extract<63:56>(v7261)
  t573 = extract<55:48>(v7261)
  t574 = extract<47:40>(v7261)
  t575 = extract<39:32>(v7261)
  t576 = extract<31:24>(v7261)
  t577 = extract<23:16>(v7261)
  t578 = extract<15:8>(v7261)
  t579 = extract<63:56>((v7124 - v7441))
  t580 = extract<55:48>((v7124 - v7441))
  t581 = extract<47:40>((v7124 - v7441))
  t582 = extract<39:32>((v7124 - v7441))
  t583 = extract<31:24>((v7124 - v7441))
  t584 = extract<23:16>((v7124 - v7441))
  t585 = extract<15:8>((v7124 - v7441))
  t586 = extract<63:56>(v7712)
  t587 = extract<55:48>(v7712)
  t588 = extract<47:40>(v7712)
  t589 = extract<39:32>(v7712)
  t590 = extract<31:24>(v7712)
  t591 = extract<23:16>(v7712)
  t592 = extract<15:8>(v7712)
  t593 = extract<63:56>(v7815)
  t594 = extract<55:48>(v7815)
  t595 = extract<47:40>(v7815)
  t596 = extract<39:32>(v7815)
  t597 = extract<31:24>(v7815)
  t598 = extract<23:16>(v7815)
  t599 = extract<15:8>(v7815)
  t600 = extract<63:56>(v7974)
  t601 = extract<55:48>(v7974)
  t602 = extract<47:40>(v7974)
  t603 = extract<39:32>(v7974)
  t604 = extract<31:24>(v7974)
  t605 = extract<23:16>(v7974)
  t606 = extract<15:8>(v7974)
  t607 = extract<63:56>(v8228)
  t608 = extract<55:48>(v8228)
  t609 = extract<47:40>(v8228)
  t610 = extract<39:32>(v8228)
  t611 = extract<31:24>(v8228)
  t612 = extract<23:16>(v8228)
  t613 = extract<15:8>(v8228)
  t614 = extract<63:56>(v8440)
  t615 = extract<55:48>(v8440)
  t616 = extract<47:40>(v8440)
  t617 = extract<39:32>(v8440)
  t618 = extract<31:24>(v8440)
  t619 = extract<23:16>(v8440)
  t620 = extract<15:8>(v8440)
  t621 = extract<63:56>(v8480)
  t622 = extract<55:48>(v8480)
  t623 = extract<47:40>(v8480)
  t624 = extract<39:32>(v8480)
  t625 = extract<31:24>(v8480)
  t626 = extract<23:16>(v8480)
  t627 = extract<15:8>(v8480)
  t628 = extract<63:56>(v8493)
  t629 = extract<55:48>(v8493)
  t630 = extract<47:40>(v8493)
  t631 = extract<39:32>(v8493)
  t632 = extract<31:24>(v8493)
  t633 = extract<23:16>(v8493)
  t634 = extract<15:8>(v8493)
  t635 = extract<63:56>(v8693)
  t636 = extract<55:48>(v8693)
  t637 = extract<47:40>(v8693)
  t638 = extract<39:32>(v8693)
  t639 = extract<31:24>(v8693)
  t640 = extract<23:16>(v8693)
  t641 = extract<15:8>(v8693)
  t642 = extract<63:56>(v8719)
  t643 = extract<55:48>(v8719)
  t644 = extract<47:40>(v8719)
  t645 = extract<39:32>(v8719)
  t646 = extract<31:24>(v8719)
  t647 = extract<23:16>(v8719)
  t648 = extract<15:8>(v8719)
  t649 = extract<63:56>(v8732)
  t650 = extract<55:48>(v8732)
  t651 = extract<47:40>(v8732)
  t652 = extract<39:32>(v8732)
  t653 = extract<31:24>(v8732)
  t654 = extract<23:16>(v8732)
  t655 = extract<15:8>(v8732)
  t656 = extract<63:56>(v8760)
  t657 = extract<55:48>(v8760)
  t658 = extract<47:40>(v8760)
  t659 = extract<39:32>(v8760)
  t660 = extract<31:24>(v8760)
  t661 = extract<23:16>(v8760)
  t662 = extract<15:8>(v8760)
  t663 = extract<63:56>(v8812)
  t664 = extract<55:48>(v8812)
  t665 = extract<47:40>(v8812)
  t666 = extract<39:32>(v8812)
  t667 = extract<31:24>(v8812)
  t668 = extract<23:16>(v8812)
  t669 = extract<15:8>(v8812)
  t670 = extract<63:56>(v8825)
  t671 = extract<55:48>(v8825)
  t672 = extract<47:40>(v8825)
  t673 = extract<39:32>(v8825)
  t674 = extract<31:24>(v8825)
  t675 = extract<23:16>(v8825)
  t676 = extract<15:8>(v8825)
  t677 = extract<63:56>(v8864)
  t678 = extract<55:48>(v8864)
  t679 = extract<47:40>(v8864)
  t680 = extract<39:32>(v8864)
  t681 = extract<31:24>(v8864)
  t682 = extract<23:16>(v8864)
  t683 = extract<15:8>(v8864)
  t684 = extract<63:56>(v11312)
  t685 = extract<55:48>(v11312)
  t686 = extract<47:40>(v11312)
  t687 = extract<39:32>(v11312)
  t688 = extract<31:24>(v11312)
  t689 = extract<23:16>(v11312)
  t690 = extract<15:8>(v11312)
  t691 = (v11387 - v11394)
  t692 = extract<31:0>(v11411)
  t693 = ((v11409 == 0) ? 0x1 : 0x0)
  t694 = extract<31:0>(v11420)
  t695 = extract<63:56>(v11496)
  t696 = extract<55:48>(v11496)
  t697 = extract<47:40>(v11496)
  t698 = extract<39:32>(v11496)
  t699 = extract<31:24>(v11496)
  t700 = extract<23:16>(v11496)
  t701 = extract<15:8>(v11496)
  t702 = ((v11501 == 0) ? 0x1 : 0x0)
  t703 = extract<63:56>(v11821)
  t704 = extract<55:48>(v11821)
  t705 = extract<47:40>(v11821)
  t706 = extract<39:32>(v11821)
  t707 = extract<31:24>(v11821)
  t708 = extract<23:16>(v11821)
  t709 = extract<15:8>(v11821)
  t710 = extract<63:56>(v11903)
  t711 = extract<55:48>(v11903)
  t712 = extract<47:40>(v11903)
  t713 = extract<39:32>(v11903)
  t714 = extract<31:24>(v11903)
  t715 = extract<23:16>(v11903)
  t716 = extract<15:8>(v11903)
  t717 = ((v11908 == 1) ? 0x1 : 0x0)
  t718 = extract<63:56>(v11987)
  t719 = extract<55:48>(v11987)
  t720 = extract<47:40>(v11987)
  t721 = extract<39:32>(v11987)
  t722 = extract<31:24>(v11987)
  t723 = extract<23:16>(v11987)
  t724 = extract<15:8>(v11987)
  t725 = ((v11992 == 1) ? 0x1 : 0x0)
  t726 = extract<63:56>(v12060)
  t727 = extract<55:48>(v12060)
  t728 = extract<47:40>(v12060)
  t729 = extract<39:32>(v12060)
  t730 = extract<31:24>(v12060)
  t731 = extract<23:16>(v12060)
  t732 = extract<15:8>(v12060)
  t733 = ((((v11908 == 1) ? 0x1 : 0x0) & ((v11826 == 1) ? 0x1 : 0x0)) & ((v11992 == 1) ? 0x1 : 0x0))
  t734 = zext<?>(v12379)
  t735 = (v12380 & 0x1)
  t736 = extract<63:56>(v12384)
  t737 = extract<55:48>(v12384)
  t738 = extract<47:40>(v12384)
  t739 = extract<39:32>(v12384)
  t740 = extract<31:24>(v12383)
  t741 = extract<23:16>(v12383)
  t742 = extract<15:8>(v12383)
  t743 = extract<63:56>(v12661)
  t744 = extract<55:48>(v12661)
  t745 = extract<47:40>(v12661)
  t746 = extract<39:32>(v12661)
  t747 = extract<31:24>(v12661)
  t748 = extract<23:16>(v12661)
  t749 = extract<15:8>(v12661)
  t750 = extract<63:56>(v12936)
  t751 = extract<55:48>(v12936)
  t752 = extract<47:40>(v12936)
  t753 = extract<39:32>(v12936)
  t754 = extract<31:24>(v12936)
  t755 = extract<23:16>(v12936)
  t756 = extract<15:8>(v12936)
  t757 = ((((v11992 == 1) ? 0x1 : 0x0) & ((v11908 == 1) ? 0x1 : 0x0)) & ((v11826 == 1) ? 0x1 : 0x0))
  t758 = zext<?>(v13269)
  t759 = (v13270 & 0x1)
  t760 = (v13273 | 0x1)
  t761 = extract<63:56>(v13282)
  t762 = extract<55:48>(v13282)
  t763 = extract<47:40>(v13282)
  t764 = extract<39:32>(v13282)
  t765 = extract<31:24>(v13281)
  t766 = extract<23:16>(v13281)
  t767 = extract<15:8>(v13281)
  t768 = extract<63:56>(v13648)
  t769 = extract<55:48>(v13648)
  t770 = extract<47:40>(v13648)
  t771 = extract<39:32>(v13648)
  t772 = extract<63:56>(v13692)
  t773 = extract<55:48>(v13692)
  t774 = extract<47:40>(v13692)
  t775 = extract<39:32>(v13692)
  t776 = extract<31:24>(v13692)
  t777 = extract<23:16>(v13692)
  t778 = extract<15:8>(v13692)
  t779 = extract<63:56>(v13786)
  t780 = extract<55:48>(v13786)
  t781 = extract<47:40>(v13786)
  t782 = extract<39:32>(v13786)
  t783 = extract<31:24>(v13786)
  t784 = extract<23:16>(v13786)
  t785 = extract<15:8>(v13786)
  t786 = extract<63:56>(v13866)
  t787 = extract<55:48>(v13866)
  t788 = extract<47:40>(v13866)
  t789 = extract<39:32>(v13866)
  t790 = extract<31:24>(v13866)
  t791 = extract<23:16>(v13866)
  t792 = extract<15:8>(v13866)
  t793 = extract<63:56>(v13950)
  t794 = extract<55:48>(v13950)
  t795 = extract<47:40>(v13950)
  t796 = extract<39:32>(v13950)
  t797 = extract<31:24>(v13950)
  t798 = extract<23:16>(v13950)
  t799 = extract<15:8>(v13950)
  t800 = extract<63:56>(v14437)
  t801 = extract<55:48>(v14437)
  t802 = extract<47:40>(v14437)
  t803 = extract<39:32>(v14437)
  t804 = extract<31:24>(v14437)
  t805 = extract<23:16>(v14437)
  t806 = extract<15:8>(v14437)
  t807 = extract<63:56>(v15193)
  t808 = extract<55:48>(v15193)
  t809 = extract<47:40>(v15193)
  t810 = extract<39:32>(v15193)
  t811 = extract<31:24>(v15193)
  t812 = extract<23:16>(v15193)
  t813 = extract<15:8>(v15193)
  t814 = extract<63:56>(v15206)
  t815 = extract<55:48>(v15206)
  t816 = extract<47:40>(v15206)
  t817 = extract<39:32>(v15206)
  t818 = extract<31:24>(v15206)
  t819 = extract<23:16>(v15206)
  t820 = extract<15:8>(v15206)
  t821 = extract<63:56>(v15245)
  t822 = extract<55:48>(v15245)
  t823 = extract<47:40>(v15245)
  t824 = extract<39:32>(v15245)
  t825 = extract<31:24>(v15245)
  t826 = extract<23:16>(v15245)
  t827 = extract<15:8>(v15245)
  t828 = extract<63:56>(v15258)
  t829 = extract<55:48>(v15258)
  t830 = extract<47:40>(v15258)
  t831 = extract<39:32>(v15258)
  t832 = extract<31:24>(v15258)
  t833 = extract<23:16>(v15258)
  t834 = extract<15:8>(v15258)
  t835 = extract<63:56>(v15271)
  t836 = extract<55:48>(v15271)
  t837 = extract<47:40>(v15271)
  t838 = extract<39:32>(v15271)
  t839 = extract<31:24>(v15271)
  t840 = extract<23:16>(v15271)
  t841 = extract<15:8>(v15271)
  t842 = extract<63:56>(v14814)
  t843 = extract<55:48>(v14814)
  t844 = extract<47:40>(v14814)
  t845 = extract<39:32>(v14814)
  t846 = extract<31:24>(v14814)
  t847 = extract<23:16>(v14814)
  t848 = extract<15:8>(v14814)
  t849 = extract<63:56>(v15122)
  t850 = extract<55:48>(v15122)
  t851 = extract<47:40>(v15122)
  t852 = extract<39:32>(v15122)
  t853 = extract<31:24>(v15122)
  t854 = extract<23:16>(v15122)
  t855 = extract<15:8>(v15122)
  t856 = (v15310 & extract<31:0>(v15308))
  t857 = (0x1 | v15313)
  t858 = (v15323 | 0x1)
  t859 = ((v15164 == 0) ? 0x1 : 0x0)
  t860 = zext<?>(v15372)
  t861 = extract<63:56>(v15677)
  t862 = extract<55:48>(v15677)
  t863 = extract<47:40>(v15677)
  t864 = extract<39:32>(v15677)
  t865 = extract<31:24>(v15677)
  t866 = extract<23:16>(v15677)
  t867 = extract<15:8>(v15677)
  t868 = extract<63:56>(v15567)
  t869 = extract<55:48>(v15567)
  t870 = extract<47:40>(v15567)
  t871 = extract<39:32>(v15567)
  t872 = extract<31:24>(v15567)
  t873 = extract<23:16>(v15567)
  t874 = extract<15:8>(v15567)
  t875 = extract<63:56>(v16013)
  t876 = extract<55:48>(v16013)
  t877 = extract<47:40>(v16013)
  t878 = extract<39:32>(v16013)
  t879 = extract<31:24>(v16013)
  t880 = extract<23:16>(v16013)
  t881 = extract<15:8>(v16013)
  t882 = extract<63:56>(v16332)
  t883 = extract<55:48>(v16332)
  t884 = extract<47:40>(v16332)
  t885 = extract<39:32>(v16332)
  t886 = extract<31:24>(v16332)
  t887 = extract<23:16>(v16332)
  t888 = extract<15:8>(v16332)
  t889 = extract<63:56>(v16597)
  t890 = extract<55:48>(v16597)
  t891 = extract<47:40>(v16597)
  t892 = extract<39:32>(v16597)
  t893 = extract<31:24>(v16597)
  t894 = extract<23:16>(v16597)
  t895 = extract<15:8>(v16597)
  t896 = extract<63:56>(v16851)
  t897 = extract<55:48>(v16851)
  t898 = extract<47:40>(v16851)
  t899 = extract<39:32>(v16851)
  t900 = extract<31:24>(v16851)
  t901 = extract<23:16>(v16851)
  t902 = extract<15:8>(v16851)
  t903 = extract<63:56>(v17112)
  t904 = extract<55:48>(v17112)
  t905 = extract<47:40>(v17112)
  t906 = extract<39:32>(v17112)
  t907 = extract<31:24>(v17112)
  t908 = extract<23:16>(v17112)
  t909 = extract<15:8>(v17112)
  t910 = extract<63:56>(v17120)
  t911 = extract<55:48>(v17120)
  t912 = extract<47:40>(v17120)
  t913 = extract<39:32>(v17120)
  t914 = extract<31:24>(v17120)
  t915 = extract<23:16>(v17120)
  t916 = extract<15:8>(v17120)
  t917 = extract<63:56>(v17152)
  t918 = extract<55:48>(v17152)
  t919 = extract<47:40>(v17152)
  t920 = extract<39:32>(v17152)
  t921 = extract<31:24>(v17152)
  t922 = extract<23:16>(v17152)
  t923 = extract<15:8>(v17152)
  t924 = extract<63:56>(v17150)
  t925 = extract<55:48>(v17150)
  t926 = extract<47:40>(v17150)
  t927 = extract<39:32>(v17150)
  t928 = extract<31:24>(v17150)
  t929 = extract<23:16>(v17150)
  t930 = extract<15:8>(v17150)
  t931 = extract<7:0>(v17298)
  t932 = (0x2 * extract<7:0>(v17298))
  t933 = (0x3 * extract<7:0>(v17298))
  t934 = (0x4 * extract<7:0>(v17298))
  t935 = (0x5 * extract<7:0>(v17298))
  t936 = (0x6 * extract<7:0>(v17298))
  t937 = (0x7 * extract<7:0>(v17298))
  t938 = (0x8 * extract<7:0>(v17298))
  t939 = (0x9 * extract<7:0>(v17298))
  t940 = (0xa * extract<7:0>(v17298))
  t941 = (0xb * extract<7:0>(v17298))
  t942 = (0xc * extract<7:0>(v17298))
  t943 = (0xd * extract<7:0>(v17298))
  t944 = (0xe * extract<7:0>(v17298))
  t945 = (0xf * extract<7:0>(v17298))
  t946 = (0x10 * extract<7:0>(v17298))
  t947 = (0x11 * extract<7:0>(v17298))
  t948 = (0x12 * extract<7:0>(v17298))
  t949 = (0x13 * extract<7:0>(v17298))
  t950 = (0x14 * extract<7:0>(v17298))
  t951 = (0x15 * extract<7:0>(v17298))
  t952 = (0x16 * extract<7:0>(v17298))
  t953 = (0x17 * extract<7:0>(v17298))
  t954 = (0x18 * extract<7:0>(v17298))
  t955 = (0x19 * extract<7:0>(v17298))
  t956 = (0x1a * extract<7:0>(v17298))
  t957 = (0x1b * extract<7:0>(v17298))
  t958 = (0x1c * extract<7:0>(v17298))
  t959 = (0x1d * extract<7:0>(v17298))
  t960 = (0x1e * extract<7:0>(v17298))
  t961 = (0x1f * extract<7:0>(v17298))
  t962 = (0x20 * extract<7:0>(v17298))
  t963 = (0x21 * extract<7:0>(v17298))
  t964 = (0x22 * extract<7:0>(v17298))
  t965 = (0x23 * extract<7:0>(v17298))
  t966 = (0x24 * extract<7:0>(v17298))
  t967 = (0x25 * extract<7:0>(v17298))
  t968 = (0x26 * extract<7:0>(v17298))
  t969 = (0x27 * extract<7:0>(v17298))
  t970 = (0x28 * extract<7:0>(v17298))
  t971 = (0x29 * extract<7:0>(v17298))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418ba800: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141738212: mov rbp, rsp
    rbp = v2770;

    // 0x14173821c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141738227: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141738233: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14173823c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141738241: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14173827e: add rcx, qword ptr [r12 + 0x100]
    rcx = t1;

    // 0x141738286: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14173829c: mov rax, r14
    rax = v2909;

    // 0x14173829f: sub rax, rcx
    rax = t2;

    // 0x1417382ac: add r10, rax
    r10 = t3;

    // 0x1417382af: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1417382bf: add r10, rcx
    r10 = v2888;

    // 0x1417382c2: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1417382ca: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1417382d9: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1417382ff: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14173830b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14173832e: lea ebx, [rcx + rdx]
    rbx = t4;

    // 0x141738331: mov r9d, ebx
    r9 = t4;

    // 0x141738334: sub ebx, r8d
    rbx = t4;

    // 0x14173833d: mov r15d, edx
    r15 = t5;

    // 0x141738347: and r15d, r8d
    r15 = t6;

    // 0x14173834a: and r9d, r8d
    r9 = t7;

    // 0x14173834d: and ebx, r8d
    rbx = t8;

    // 0x141738353: mov r11d, edx
    r11 = t9;

    // 0x141738356: shr r11d, 0x12
    r11 = t10;

    // 0x14173835a: mov r8d, r11d
    r8 = t10;

    // 0x14173836b: adc r11w, cx
    r11 = t11;

    // 0x14173836f: sub r11d, r8d
    r11 = t12;

    // 0x141738372: shl r11d, 0x12
    r11 = t13;

    // 0x141738376: or r11d, ebx
    r11 = t14;

    // 0x1417383be: mov r8, rdi
    r8 = v2956;

    // 0x1417383c1: mov rbx, r9
    rbx = v3241;

    // 0x1417383d1: mov rsi, r13
    rsi = v2971;

    // 0x1417383d4: mov rax, r13
    rax = v2971;

    // 0x1417383d7: xor rax, rdx
    rax = v3261;

    // 0x1417383de: mov rcx, rax
    rcx = v3274;

    // 0x1417383e5: mov r13, rax
    r13 = v3274;

    // 0x141738414: mov rdx, rsi
    rdx = v3263;

    // 0x141738417: xor rdx, rax
    rdx = v3335;

    // 0x14173841e: mov rcx, rdx
    rcx = v3346;

    // 0x141738425: mov rdi, rdx
    rdi = v3346;

    // 0x14173842c: shr rdi, cl
    rdi = v3361;

    // 0x141738439: mov rbx, rdi
    rbx = v3382;

    // 0x141738453: mov rax, rsi
    rax = v3263;

    // 0x14173845d: xor rax, rdi
    rax = v3404;

    // 0x141738464: mov rcx, rax
    rcx = v3426;

    // 0x14173846b: mov r13, rax
    r13 = v3426;

    // 0x141738493: or rax, rdx
    rax = v3397;

    // 0x1417384a4: mov rdx, rsi
    rdx = v3263;

    // 0x1417384a7: xor rdx, rax
    rdx = v3509;

    // 0x1417384ae: mov rcx, rdx
    rcx = v3520;

    // 0x1417384b5: mov rsi, rdx
    rsi = v3520;

    // 0x1417384ef: mov rdx, rax
    rdx = v3590;

    // 0x1417384f2: mov rdi, r8
    rdi = v3249;

    // 0x1417384fc: mov rax, r8
    rax = v3249;

    // 0x141738512: imul r12, rdx
    r12 = v3316;

    // 0x141738516: mov r11, rdx
    r11 = v3597;

    // 0x14173851c: mov r8, qword ptr [rbp - 8]
    r8 = v3217;

    // 0x141738539: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2833;

    // 0x141738540: mov r10, qword ptr [rbp - 0x38]
    r10 = v2931;

    // 0x14173857f: sub rdi, rsi
    rdi = v3747;

    // 0x14173858f: imul rdx, r11
    rdx = v3731;

    // 0x141738596: add rsi, rcx
    rsi = v3686;

    // 0x14173859d: add rsi, rax
    rsi = v3789;

    // 0x1417385c5: mov rax, r14
    rax = v3824;

    // 0x1417385e2: mov rax, r8
    rax = v3811;

    // 0x1417385e5: xor rax, rsi
    rax = v3852;

    // 0x1417385ec: mov rcx, rax
    rcx = v3863;

    // 0x1417385f3: mov rdi, rax
    rdi = v3863;

    // 0x141738600: mov r9, rdi
    r9 = v3892;

    // 0x14173860d: mov rdi, r8
    rdi = v3811;

    // 0x141738610: xor rdi, rax
    rdi = v3901;

    // 0x141738617: mov rcx, rdi
    rcx = v3912;

    // 0x14173861e: mov r10, rdi
    r10 = v3912;

    // 0x141738659: mov rsi, r8
    rsi = v3811;

    // 0x141738663: xor rsi, rax
    rsi = v3992;

    // 0x14173866a: mov rcx, rsi
    rcx = v4014;

    // 0x141738671: mov r10, rsi
    r10 = v4014;

    // 0x1417386a4: or rax, rdi
    rax = v3972;

    // 0x1417386b5: mov rdi, r8
    rdi = v3811;

    // 0x1417386b8: xor rdi, rax
    rdi = v4117;

    // 0x1417386bf: mov rcx, rdi
    rcx = v4128;

    // 0x1417386c6: mov r10, rdi
    r10 = v4128;

    // 0x1417386fd: imul rdx, rax
    rdx = v3844;

    // 0x141738701: mov r15, rax
    r15 = v4209;

    // 0x141738732: mov rdi, r14
    rdi = v3824;

    // 0x141738748: mov r13, r11
    r13 = v3644;

    // 0x14173874f: imul r10, r11
    r10 = v4272;

    // 0x141738756: mov r8, qword ptr [rbp - 0x30]
    r8 = v2875;

    // 0x14173875e: sub rax, rcx
    rax = v4305;

    // 0x14173876e: mov r11, qword ptr [rbp - 0x38]
    r11 = v2931;

    // 0x141738778: add r12, rcx
    r12 = v4347;

    // 0x14173877b: mov r9, qword ptr [rbp - 8]
    r9 = v3217;

    // 0x141738783: add r12, rsi
    r12 = v4355;

    // 0x14173879a: mov rax, r14
    rax = v3824;

    // 0x1417387ad: imul rcx, r15
    rcx = v4409;

    // 0x1417387b1: mov r12, r15
    r12 = v4220;

    // 0x1417387f9: imul r10, r13
    r10 = v4482;

    // 0x141738804: sub rax, rdx
    rax = v4502;

    // 0x141738814: mov rax, rdi
    rax = v4390;

    // 0x14173881d: add rax, rdx
    rax = v4542;

    // 0x141738820: mov rdi, r9
    rdi = v4363;

    // 0x141738827: add rax, rsi
    rax = v4550;

    // 0x14173885f: mov r9, r8
    r9 = v4313;

    // 0x141738872: sub rcx, rdx
    rcx = v4634;

    // 0x141738889: add rax, rdx
    rax = v4660;

    // 0x14173889d: add rcx, rsi
    rcx = v4678;

    // 0x1417388b1: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3811;

    // 0x1417388b8: mov rsi, r14
    rsi = v4711;

    // 0x1417388bb: xor rsi, rdx
    rsi = v4709;

    // 0x1417388c2: mov rcx, rsi
    rcx = v4722;

    // 0x1417388c9: mov rax, rsi
    rax = v4722;

    // 0x1417388e0: mov r10, r14
    r10 = v4711;

    // 0x1417388e3: mov r13, r14
    r13 = v4711;

    // 0x1417388e6: xor r10, r8
    r10 = v4758;

    // 0x1417388ed: mov rcx, r10
    rcx = v4771;

    // 0x1417388f4: mov rsi, r10
    rsi = v4771;

    // 0x141738916: mov r10, r14
    r10 = v4711;

    // 0x141738919: xor r10, r8
    r10 = v4822;

    // 0x141738920: mov rcx, r10
    rcx = v4833;

    // 0x141738927: mov r15, r10
    r15 = v4833;

    // 0x14173892e: shr r15, cl
    r15 = v4848;

    // 0x14173895f: mov r10, r14
    r10 = v4711;

    // 0x141738962: xor r10, rsi
    r10 = v4899;

    // 0x141738969: mov rcx, r10
    rcx = v4910;

    // 0x141738970: mov r15, r10
    r15 = v4910;

    // 0x1417389a4: mov r10, r14
    r10 = v4711;

    // 0x1417389a7: xor r10, r8
    r10 = v4982;

    // 0x1417389ae: mov rcx, r10
    rcx = v4993;

    // 0x1417389b5: mov r15, r10
    r15 = v4993;

    // 0x1417389e0: mov rdi, rax
    rdi = v5054;

    // 0x1417389f4: mov rsi, r14
    rsi = v4711;

    // 0x1417389f7: xor rsi, rax
    rsi = v5074;

    // 0x1417389fe: mov rcx, rsi
    rcx = v5085;

    // 0x141738a05: mov r8, rsi
    r8 = v5085;

    // 0x141738a22: mov rcx, r8
    rcx = v5125;

    // 0x141738a25: sub rcx, rdx
    rcx = v5147;

    // 0x141738a35: imul rdi, r12
    rdi = v5159;

    // 0x141738a43: mov r14, qword ptr [rbp - 0x58]
    r14 = v2999;

    // 0x141738a47: mov r10, r14
    r10 = v5173;

    // 0x141738a4a: xor r10, r8
    r10 = t15;

    // 0x141738a4d: imul r10, r8
    r10 = t16;

    // 0x141738a51: mov rcx, r10
    rcx = v5184;

    // 0x141738a54: shr rcx, 0x3c
    rcx = t17;

    // 0x141738a58: mov rsi, r10
    rsi = v5184;

    // 0x141738a5b: shr rsi, 0x20
    rsi = t18;

    // 0x141738a5f: shr rsi, cl
    rsi = t19;

    // 0x141738a62: add rdi, rdx
    rdi = v5167;

    // 0x141738a65: xor rsi, r10
    rsi = t20;

    // 0x141738a68: imul rsi, r8
    rsi = t21;

    // 0x141738a76: mov r10, r14
    r10 = v5173;

    // 0x141738a79: xor r10, r8
    r10 = t22;

    // 0x141738a7c: imul r10, r8
    r10 = t23;

    // 0x141738a80: mov rcx, r10
    rcx = v5243;

    // 0x141738a83: shr rcx, 0x3c
    rcx = t24;

    // 0x141738a87: mov rdx, r10
    rdx = v5243;

    // 0x141738a8a: shr rdx, 0x20
    rdx = t25;

    // 0x141738a8e: shr rdx, cl
    rdx = t26;

    // 0x141738a91: xor rdx, r10
    rdx = t27;

    // 0x141738a94: imul rdx, r8
    rdx = t28;

    // 0x141738a98: xor rsi, rdx
    rsi = t29;

    // 0x141738aa5: xor r8, rsi
    r8 = t30;

    // 0x141738ab2: mov r10, r14
    r10 = v5173;

    // 0x141738ab5: xor r10, rsi
    r10 = t31;

    // 0x141738ab8: imul r10, rsi
    r10 = t32;

    // 0x141738abc: mov rcx, r10
    rcx = v5310;

    // 0x141738abf: shr rcx, 0x3c
    rcx = t33;

    // 0x141738ac3: mov r15, r10
    r15 = v5310;

    // 0x141738ac6: shr r15, 0x20
    r15 = t34;

    // 0x141738aca: shr r15, cl
    r15 = t35;

    // 0x141738acd: xor r15, r10
    r15 = t36;

    // 0x141738ad0: imul r15, rsi
    r15 = t37;

    // 0x141738ad4: xor r15, rdx
    r15 = t38;

    // 0x141738ae1: xor rcx, r15
    rcx = t39;

    // 0x141738ae6: mov rsi, r9
    rsi = v4623;

    // 0x141738b00: or rcx, r8
    rcx = t40;

    // 0x141738b07: sete r8b
    r8 = t41;

    // 0x141738b15: mov r15, r14
    r15 = v5173;

    // 0x141738b18: xor r15, r10
    r15 = t42;

    // 0x141738b1b: imul r15, r10
    r15 = t43;

    // 0x141738b1f: mov rcx, r15
    rcx = v5433;

    // 0x141738b22: shr rcx, 0x3c
    rcx = t44;

    // 0x141738b26: mov r12, r15
    r12 = v5433;

    // 0x141738b29: shr r12, 0x20
    r12 = t45;

    // 0x141738b2d: shr r12, cl
    r12 = t46;

    // 0x141738b30: xor r12, r15
    r12 = t47;

    // 0x141738b33: imul r12, r10
    r12 = t48;

    // 0x141738b3a: xor r12, rdx
    r12 = t49;

    // 0x141738b49: xor rcx, r12
    rcx = t50;

    // 0x141738b50: sete al
    rax = t51;

    // 0x141738b5d: xor r14, r8
    r14 = t52;

    // 0x141738b60: imul r14, r8
    r14 = t53;

    // 0x141738b64: mov rcx, r14
    rcx = v5525;

    // 0x141738b67: shr rcx, 0x3c
    rcx = t54;

    // 0x141738b6b: mov r10, r14
    r10 = v5525;

    // 0x141738b6e: shr r10, 0x20
    r10 = t55;

    // 0x141738b72: shr r10, cl
    r10 = t56;

    // 0x141738b7f: xor r10, r14
    r10 = t57;

    // 0x141738b82: imul r10, r8
    r10 = t58;

    // 0x141738b86: xor r10, rdx
    r10 = t59;

    // 0x141738b90: mov rcx, r10
    rcx = v5585;

    // 0x141738b93: sub rcx, rdi
    rcx = t60;

    // 0x141738b96: mov rdx, r9
    rdx = v5398;

    // 0x141738b99: sub rcx, r9
    rcx = v5605;

    // 0x141738ba6: add r9, rcx
    r9 = t61;

    // 0x141738bb5: mov r8, rdx
    r8 = v5613;

    // 0x141738bc6: sub r10, rax
    r10 = v5663;

    // 0x141738bd6: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3263;

    // 0x141738bdd: xor r15, r14
    r15 = v5681;

    // 0x141738be4: mov rcx, r15
    rcx = v5692;

    // 0x141738beb: mov rdx, r15
    rdx = v5692;

    // 0x141738c04: mov rsi, qword ptr [rbp - 8]
    rsi = v3217;

    // 0x141738c17: mov r15, rdx
    r15 = v5732;

    // 0x141738c1d: sub r15, r8
    r15 = v5780;

    // 0x141738c20: sub r15, r9
    r15 = v5788;

    // 0x141738c23: sub r15, r10
    r15 = v5796;

    // 0x141738c30: mov rax, r13
    rax = v4762;

    // 0x141738c33: xor r13, r12
    r13 = v5812;

    // 0x141738c3a: mov rcx, r13
    rcx = v5823;

    // 0x141738c41: mov rbx, r13
    rbx = v5823;

    // 0x141738c69: mov r13, rax
    r13 = v5814;

    // 0x141738c6c: mov rdx, rax
    rdx = v5814;

    // 0x141738c6f: xor r13, r12
    r13 = v5873;

    // 0x141738c76: mov rcx, r13
    rcx = v5886;

    // 0x141738c7d: mov r15, r13
    r15 = v5886;

    // 0x141738c8e: mov rax, qword ptr [rbp - 0x60]
    rax = v3644;

    // 0x141738c98: mov r8, rsi
    r8 = v5750;

    // 0x141738cc0: mov rax, rdx
    rax = v5877;

    // 0x141738cc3: mov rsi, rdx
    rsi = v5877;

    // 0x141738cc6: xor rax, rbx
    rax = v5978;

    // 0x141738ccd: mov rcx, rax
    rcx = v5991;

    // 0x141738cd4: mov r13, rax
    r13 = v5991;

    // 0x141738d04: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4369;

    // 0x141738d20: mov rax, rdx
    rax = v5877;

    // 0x141738d23: xor rax, r8
    rax = v6081;

    // 0x141738d2a: mov rcx, rax
    rcx = v6092;

    // 0x141738d31: mov r13, rax
    r13 = v6092;

    // 0x141738d45: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4564;

    // 0x141738d4c: mov r11, qword ptr [rbp - 0x88]
    r11 = v4690;

    // 0x141738d7d: xor rsi, r13
    rsi = v6175;

    // 0x141738d84: mov rcx, rsi
    rcx = v6184;

    // 0x141738d8b: mov rdx, rsi
    rdx = v6184;

    // 0x141738d9a: mov rbx, rax
    rbx = v6220;

    // 0x141738db1: sub rdx, qword ptr [rbp - 0x70]
    rdx = v6258;

    // 0x141738db5: sub rdx, r9
    rdx = v6266;

    // 0x141738db8: sub rdx, r10
    rdx = v6274;

    // 0x141738dbb: sub rdx, r14
    rdx = v6282;

    // 0x141738dd2: add rdi, qword ptr [rbp - 0x10]
    rdi = v6308;

    // 0x141738dd6: add rdi, r10
    rdi = v6316;

    // 0x141738dd9: add rdi, r14
    rdi = v6324;

    // 0x141738ded: add rax, rcx
    rax = v6342;

    // 0x141738df0: mov r11, rax
    r11 = v6354;

    // 0x141738e04: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2805;

    // 0x141738e0b: imul rax, rsi
    rax = t62;

    // 0x141738e19: imul rdx, rsi
    rdx = t63;

    // 0x141738e1d: mov r14, qword ptr [rbp - 8]
    r14 = v6066;

    // 0x141738e21: sub rsi, r14
    rsi = v6377;

    // 0x141738e24: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5054;

    // 0x141738e2b: mov rcx, r10
    rcx = v6399;

    // 0x141738e36: sub rax, rdi
    rax = v6379;

    // 0x141738e39: mov r12, qword ptr [rbp - 0x80]
    r12 = v4220;

    // 0x141738e3d: imul rax, r12
    rax = v6409;

    // 0x141738e41: add rcx, rax
    rcx = v6419;

    // 0x141738e44: sub rsi, rcx
    rsi = t64;

    // 0x141738e47: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3263;

    // 0x141738e55: sub r8, rdi
    r8 = v6441;

    // 0x141738e58: mov r15, qword ptr [rbp - 0x40]
    r15 = v2833;

    // 0x141738e65: mov r9, qword ptr [rbp - 0x108]
    r9 = v3660;

    // 0x141738e6f: sub r9, rdi
    r9 = v6474;

    // 0x141738e72: sub rdx, rdi
    rdx = v6385;

    // 0x141738e75: lea rcx, [rdi + rax]
    rcx = v6419;

    // 0x141738e79: sub r8, rax
    r8 = t65;

    // 0x141738e7c: sub r9, rax
    r9 = t65;

    // 0x141738e7f: sub rdx, rax
    rdx = t66;

    // 0x141738e82: mov rax, qword ptr [rbp - 0x30]
    rax = v5556;

    // 0x141738e86: or rax, qword ptr [rbp - 0x38]
    rax = v5370;

    // 0x141738e92: add rcx, r8
    rcx = v6497;

    // 0x141738e95: sub r9, r8
    r9 = v6507;

    // 0x141738e98: sub rsi, r8
    rsi = v6431;

    // 0x141738e9b: sub rdx, r8
    rdx = v6515;

    // 0x141738ea3: add rcx, r9
    rcx = v6547;

    // 0x141738ea6: sub rsi, r9
    rsi = v6563;

    // 0x141738ea9: sub rdx, r9
    rdx = v6571;

    // 0x141738eac: mov rax, qword ptr [rbp - 0x60]
    rax = v5928;

    // 0x141738eb4: add rcx, rsi
    rcx = v6583;

    // 0x141738eb7: sub rdx, rsi
    rdx = v6599;

    // 0x141738ec5: add rdx, rcx
    rdx = v6613;

    // 0x141738ec8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2818;

    // 0x141738ecc: sub rsi, r14
    rsi = v6652;

    // 0x141738ecf: or rbx, rax
    rbx = v6607;

    // 0x141738eef: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5496;

    // 0x141738ef3: or rcx, qword ptr [rbp - 0x18]
    rcx = t67;

    // 0x141738ef7: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x141738f05: mov rdx, rcx
    rdx = v6716;

    // 0x141738f08: setne cl
    rcx = t68;

    // 0x141738f0b: or cl, dil
    rcx = t69;

    // 0x141738f0e: and cl, al
    rcx = t70;

    // 0x141738f10: movzx ecx, cl
    rcx = t71;

    // 0x141738f1e: and eax, ecx
    rax = t72;

    // 0x141738f20: or rax, rbx
    rax = v6776;

    // 0x141738f23: imul rax, rsi
    rax = t73;

    // 0x141738f27: add rax, r14
    rax = v6790;

    // 0x141738f2e: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3979;

    // 0x141738f35: or rsi, qword ptr [rbp - 0xa8]
    rsi = v4088;

    // 0x141738f6a: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2831;

    // 0x141738f71: imul rax, rdi
    rax = t74;

    // 0x141738f83: mov rdx, r10
    rdx = v6399;

    // 0x141738f98: add r8, rax
    r8 = v6897;

    // 0x141738f9b: imul r8, r12
    r8 = v6899;

    // 0x141738fa3: mov rbx, r12
    rbx = v6417;

    // 0x141738fa6: mov r9, r12
    r9 = v6417;

    // 0x141738fa9: mov r10, r12
    r10 = v6417;

    // 0x141738fac: mov r8, r12
    r8 = v6417;

    // 0x141738faf: mov rax, qword ptr [rbp - 0x110]
    rax = v2958;

    // 0x141738fb6: imul r8, rax
    r8 = v6930;

    // 0x141738fcb: imul r12, r8
    r12 = t75;

    // 0x141738fcf: mov r8, r12
    r8 = v6949;

    // 0x141738fd2: sub r8, rax
    r8 = t76;

    // 0x141738fdc: add rcx, r8
    rcx = t77;

    // 0x141738fdf: mov r8, qword ptr [rbp - 0x10]
    r8 = v6525;

    // 0x141738fee: mov r11, r13
    r11 = v6439;

    // 0x141739015: add r15, rcx
    r15 = v7024;

    // 0x141739020: mov rax, qword ptr [rbp - 0x118]
    rax = v2986;

    // 0x141739052: add rbx, rax
    rbx = v7076;

    // 0x141739067: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3012;

    // 0x14173906e: imul rbx, r13
    rbx = t78;

    // 0x14173907c: imul rax, r13
    rax = t79;

    // 0x141739084: mov rax, qword ptr [rbp - 0xc8]
    rax = v3811;

    // 0x14173908b: sub r13, rax
    r13 = v7116;

    // 0x14173908e: or r10, rdx
    r10 = v6926;

    // 0x141739091: imul r10, r13
    r10 = v7141;

    // 0x141739095: add rax, r10
    rax = v7156;

    // 0x14173909f: sub rbx, rax
    rbx = t80;

    // 0x1417390a6: mov rdx, r8
    rdx = v6982;

    // 0x1417390a9: or rdx, qword ptr [rbp - 0x100]
    rdx = v4192;

    // 0x1417390b0: or rdx, rsi
    rdx = v6815;

    // 0x1417390c1: mov r14, rdx
    r14 = v7207;

    // 0x1417390c8: add r14, qword ptr [rbp - 0x18]
    r14 = v6863;

    // 0x1417390de: imul r9, rdi
    r9 = t81;

    // 0x1417390e2: imul rdi, rsi
    rdi = t82;

    // 0x1417390e6: mov r15, r11
    r15 = v6999;

    // 0x1417390e9: add r9, r11
    r9 = v7235;

    // 0x1417390ec: add r9, rdx
    r9 = v7245;

    // 0x1417390ef: add rdi, rdx
    rdi = v7239;

    // 0x141739114: sub rcx, qword ptr [rbp - 0x50]
    rcx = v7024;

    // 0x141739118: mov rdx, rcx
    rdx = v7299;

    // 0x14173911b: sub rdx, r11
    rdx = v7307;

    // 0x14173911e: add rax, rdx
    rax = v7291;

    // 0x141739121: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5125;

    // 0x141739125: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5585;

    // 0x14173912c: sub rsi, rdx
    rsi = t83;

    // 0x141739139: add r11, rsi
    r11 = t84;

    // 0x14173913c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5556;

    // 0x141739144: add r11, rdx
    r11 = v7325;

    // 0x141739147: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5732;

    // 0x14173915b: mov r8, rdi
    r8 = v7373;

    // 0x14173915e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5761;

    // 0x14173916d: sub rcx, rax
    rcx = v7299;

    // 0x14173917e: add rdi, rcx
    rdi = v7400;

    // 0x141739181: mov rax, rcx
    rax = v7400;

    // 0x141739184: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5928;

    // 0x141739193: add r10, rbx
    r10 = v7156;

    // 0x141739196: sub r13, r10
    r13 = t85;

    // 0x14173919d: neg r10
    r10 = t86;

    // 0x1417391a8: mov r15, rdx
    r15 = v7383;

    // 0x1417391ab: sub r13, r10
    r13 = v7449;

    // 0x1417391be: mov r13, qword ptr [rbp - 0x68]
    r13 = v6882;

    // 0x1417391d3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5370;

    // 0x1417391df: sub r13, r8
    r13 = v7539;

    // 0x1417391f7: mov r10, rsi
    r10 = v7347;

    // 0x1417391fa: sub r13, r8
    r13 = v7574;

    // 0x141739215: sub r13, rsi
    r13 = v7609;

    // 0x14173922d: mov rsi, rcx
    rsi = v7424;

    // 0x141739230: or rsi, r15
    rsi = v7497;

    // 0x141739237: add r14, r9
    r14 = v7219;

    // 0x14173923a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7261;

    // 0x141739241: sub rcx, r9
    rcx = v7696;

    // 0x141739244: mov r8, qword ptr [rbp - 0x88]
    r8 = v6227;

    // 0x14173924f: add rcx, r14
    rcx = v7688;

    // 0x141739252: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2673;

    // 0x14173925d: mov rax, rsi
    rax = v7677;

    // 0x141739260: or rax, rdx
    rax = v7557;

    // 0x141739263: or rax, r10
    rax = v7607;

    // 0x141739266: or rax, qword ptr [rbp - 0x100]
    rax = v4192;

    // 0x14173926d: or rax, qword ptr [rbp - 0xd0]
    rax = v6815;

    // 0x141739282: mov r10, qword ptr [rbp - 0x150]
    r10 = v2896;

    // 0x141739289: imul rdx, r10
    rdx = t87;

    // 0x14173929f: add rcx, rdx
    rcx = v7769;

    // 0x1417392ac: imul rdx, r10
    rdx = t88;

    // 0x1417392b4: add rax, rdx
    rax = v7793;

    // 0x1417392bb: mov r10, r8
    r10 = v7706;

    // 0x1417392be: add rax, rcx
    rax = v7783;

    // 0x1417392c1: mov r8, r9
    r8 = v7720;

    // 0x1417392d5: imul rax, qword ptr [rbp - 0x138]
    rax = t89;

    // 0x1417392e7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3660;

    // 0x141739309: add rcx, rdx
    rcx = v7893;

    // 0x14173930c: add rcx, qword ptr [rbp - 0x148]
    rcx = v6955;

    // 0x141739313: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6984;

    // 0x14173931a: sub rcx, rdx
    rcx = v7908;

    // 0x141739321: sub r12, rdx
    r12 = v6949;

    // 0x141739324: sub r12, rcx
    r12 = v7930;

    // 0x14173932f: add rax, qword ptr [rbp - 0x110]
    rax = t90;

    // 0x141739336: add rax, rdx
    rax = v7950;

    // 0x141739339: add rax, rcx
    rax = v7958;

    // 0x14173933c: add rax, r12
    rax = v7966;

    // 0x14173933f: mov r12, r8
    r12 = v7823;

    // 0x141739358: add rax, qword ptr [rbp - 0xd8]
    rax = v3263;

    // 0x14173935f: add rax, qword ptr [rbp - 0x50]
    rax = v7036;

    // 0x141739363: add rax, qword ptr [rbp - 0x130]
    rax = v7385;

    // 0x14173936a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7426;

    // 0x141739371: add rax, rcx
    rax = v8025;

    // 0x141739374: sub rdi, rcx
    rdi = v7414;

    // 0x14173937b: add rdi, rax
    rdi = v8027;

    // 0x141739385: or rsi, r10
    rsi = v7813;

    // 0x141739388: mov rax, qword ptr [rbp - 0x80]
    rax = v7076;

    // 0x14173938c: mov r8, qword ptr [rbp - 0x78]
    r8 = v7099;

    // 0x141739390: sub rax, r8
    rax = v8073;

    // 0x141739397: mov rdi, rax
    rdi = v8085;

    // 0x14173939a: or rsi, qword ptr [rbp - 0xb8]
    rsi = v6760;

    // 0x1417393ab: imul rax, rsi
    rax = t91;

    // 0x1417393b9: add rcx, rax
    rcx = t92;

    // 0x1417393de: add rax, qword ptr [rbp - 0x118]
    rax = v2986;

    // 0x1417393e5: add rax, r8
    rax = v8075;

    // 0x1417393e8: add rdi, rax
    rdi = v8143;

    // 0x1417393f3: mov rcx, qword ptr [rbp - 0x48]
    rcx = t93;

    // 0x1417393f7: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v8170;

    // 0x1417393fe: add rbx, qword ptr [rbp - 0xc0]
    rbx = v7160;

    // 0x141739405: mov rax, qword ptr [rbp - 0x10]
    rax = v7482;

    // 0x141739409: sub rcx, rax
    rcx = v8172;

    // 0x14173940c: add rbx, rax
    rbx = v8180;

    // 0x14173940f: mov rax, qword ptr [rbp - 0x18]
    rax = v7507;

    // 0x141739413: sub rcx, rax
    rcx = v8190;

    // 0x141739416: add rbx, rax
    rbx = v8198;

    // 0x14173941d: add rbx, rcx
    rbx = v8216;

    // 0x141739428: mov rax, qword ptr [rbp - 0x98]
    rax = v6240;

    // 0x141739432: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7522;

    // 0x141739436: sub rax, rsi
    rax = v8249;

    // 0x141739439: mov rcx, rax
    rcx = v8259;

    // 0x141739450: add r11, rsi
    r11 = v8279;

    // 0x141739464: add rcx, rax
    rcx = v8297;

    // 0x141739481: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7660;

    // 0x141739485: sub r13, rsi
    r13 = v7642;

    // 0x141739499: add rax, qword ptr [rbp - 0xf8]
    rax = v3249;

    // 0x1417394a4: add rax, qword ptr [rbp - 0x40]
    rax = v8366;

    // 0x1417394a8: add rax, qword ptr [rbp - 0x28]
    rax = v8374;

    // 0x1417394ac: add rax, qword ptr [rbp - 0xa0]
    rax = v8382;

    // 0x1417394b3: add rax, rsi
    rax = v8390;

    // 0x1417394b6: add rax, rcx
    rax = v8398;

    // 0x1417394d4: pop rbp
    rbp = v2057;

    // 0x1421a032f: mov rbp, rsp
    rbp = v8445;

    // 0x1421a0339: mov rax, qword ptr [r12]
    rax = v6362;

    // 0x1421a0344: mov rax, qword ptr [r12 + 8]
    rax = v6644;

    // 0x1421a034d: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1421a0355: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1421a0364: mov rax, rbx
    rax = v8497;

    // 0x1421a0367: sub rax, rdi
    rax = t94;

    // 0x1421a0371: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8309;

    // 0x1421a03c3: mov r8, rdx
    r8 = v8520;

    // 0x1421a03e0: sub rsi, r10
    rsi = t95;

    // 0x1421a03e3: add rsi, rcx
    rsi = t96;

    // 0x1421a03f2: imul rax, rdx
    rax = v8501;

    // 0x1421a0415: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6794;

    // 0x1421a042d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7712;

    // 0x1421a0439: mov rcx, qword ptr [r12 + 0x88]
    rcx = v7815;

    // 0x1421a0448: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1421a0457: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1421a045f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7974;

    // 0x1421a046e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8047;

    // 0x1421a047d: mov rcx, qword ptr [r12 + 0x108]
    rcx = v8114;

    // 0x1421a048c: mov rcx, qword ptr [r12 + 0x128]
    rcx = v8151;

    // 0x1421a049b: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1421a04aa: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1421a04d7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8228;

    // 0x1421a0512: mov r11, rax
    r11 = v8903;

    // 0x1421a0515: xor r11, r10
    r11 = v8905;

    // 0x1421a051c: mov rcx, r11
    rcx = v8916;

    // 0x1421a0523: mov r9, r11
    r9 = v8916;

    // 0x1421a0537: add rdi, rsi
    rdi = t97;

    // 0x1421a054b: mov r11, rax
    r11 = v8903;

    // 0x1421a054e: xor r11, r10
    r11 = v8966;

    // 0x1421a0555: mov rcx, r11
    rcx = v8977;

    // 0x1421a055c: mov rsi, r11
    rsi = v8977;

    // 0x1421a0587: mov r11, rax
    r11 = v8903;

    // 0x1421a058a: xor r11, r9
    r11 = v9033;

    // 0x1421a0591: mov rcx, r11
    rcx = v9044;

    // 0x1421a0598: mov r14, r11
    r14 = v9044;

    // 0x1421a05cd: mov r11, rax
    r11 = v8903;

    // 0x1421a05d0: xor r11, r10
    r11 = v9116;

    // 0x1421a05d7: mov rcx, r11
    rcx = v9127;

    // 0x1421a05de: mov r14, r11
    r14 = v9127;

    // 0x1421a05e5: shr r14, cl
    r14 = v9142;

    // 0x1421a060b: mov rsi, rbx
    rsi = v8497;

    // 0x1421a0618: sub rsi, rcx
    rsi = v9208;

    // 0x1421a061b: imul rsi, rdx
    rsi = v9216;

    // 0x1421a0636: mov rdi, rbx
    rdi = v8497;

    // 0x1421a0649: add rcx, r14
    rcx = v9206;

    // 0x1421a066d: mov r11, r8
    r11 = v8595;

    // 0x1421a067b: mov r8, r10
    r8 = v9317;

    // 0x1421a068a: add rdi, rdx
    rdi = v9248;

    // 0x1421a069e: mov rsi, r15
    rsi = v8758;

    // 0x1421a06b4: imul r9, r13
    r9 = v9386;

    // 0x1421a06c5: mov r15, r11
    r15 = v9315;

    // 0x1421a06cc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8745;

    // 0x1421a06d3: mov r10, rdx
    r10 = v9420;

    // 0x1421a06f6: or rcx, rax
    rcx = v8903;

    // 0x1421a0706: mov r15, r14
    r15 = v9206;

    // 0x1421a071d: mov r13, rcx
    r13 = v9478;

    // 0x1421a0720: mov rdx, rcx
    rdx = v9478;

    // 0x1421a0723: xor r13, r12
    r13 = v9523;

    // 0x1421a072a: mov rcx, r13
    rcx = v9536;

    // 0x1421a0731: mov rax, r13
    rax = v9536;

    // 0x1421a0759: mov r12, rdx
    r12 = v9527;

    // 0x1421a075c: xor r12, r15
    r12 = v9586;

    // 0x1421a0763: mov rcx, r12
    rcx = v9597;

    // 0x1421a076a: mov r13, r12
    r13 = v9597;

    // 0x1421a07a0: mov rsi, rdx
    rsi = v9527;

    // 0x1421a07a3: mov r8, rdx
    r8 = v9527;

    // 0x1421a07aa: xor rsi, r12
    rsi = v9669;

    // 0x1421a07b1: mov rcx, rsi
    rcx = v9693;

    // 0x1421a07b8: mov r13, rsi
    r13 = v9693;

    // 0x1421a07c9: mov rdx, rax
    rdx = v9582;

    // 0x1421a0800: mov r15, r8
    r15 = v9673;

    // 0x1421a0803: xor r15, rsi
    r15 = v9791;

    // 0x1421a080a: mov rcx, r15
    rcx = v9802;

    // 0x1421a0811: mov r12, r15
    r12 = v9802;

    // 0x1421a0861: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9424;

    // 0x1421a0882: imul r14, rcx
    r14 = v9567;

    // 0x1421a0889: imul r10, qword ptr [rbp - 0x30]
    r10 = v9937;

    // 0x1421a0898: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9315;

    // 0x1421a08bf: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9496;

    // 0x1421a08dd: mov rdx, rax
    rdx = v9874;

    // 0x1421a08e0: mov rsi, rax
    rsi = v9874;

    // 0x1421a08e3: xor rsi, r13
    rsi = v10015;

    // 0x1421a08ea: mov rcx, rsi
    rcx = v10028;

    // 0x1421a08f1: mov r11, rsi
    r11 = v10028;

    // 0x1421a0908: xor rax, rsi
    rax = v10064;

    // 0x1421a090f: mov rcx, rax
    rcx = v10073;

    // 0x1421a0916: mov r8, rax
    r8 = v10073;

    // 0x1421a092b: mov r9, qword ptr [rbp - 0x60]
    r9 = v8553;

    // 0x1421a092f: imul r14, r9
    r14 = v9978;

    // 0x1421a095f: mov r11, rdx
    r11 = v10017;

    // 0x1421a0962: mov rax, rdx
    rax = v10017;

    // 0x1421a0969: xor r11, rsi
    r11 = v10170;

    // 0x1421a0970: mov rcx, r11
    rcx = v10194;

    // 0x1421a0977: mov rdi, r11
    rdi = v10194;

    // 0x1421a09bc: mov rdi, rax
    rdi = v10174;

    // 0x1421a09bf: xor rdi, rsi
    rdi = v10282;

    // 0x1421a09c6: mov rcx, rdi
    rcx = v10293;

    // 0x1421a09cd: mov r13, rdi
    r13 = v10293;

    // 0x1421a0a00: imul rcx, r12
    rcx = v10007;

    // 0x1421a0a1e: mov r15, rax
    r15 = v10408;

    // 0x1421a0a2b: mov r10, qword ptr [rbp - 0x68]
    r10 = v9315;

    // 0x1421a0a32: mov rax, qword ptr [rbp - 0x20]
    rax = v9496;

    // 0x1421a0a46: imul rsi, qword ptr [rbp - 0x48]
    rsi = v10441;

    // 0x1421a0a6b: mov r13, qword ptr [rbp - 0x30]
    r13 = v8572;

    // 0x1421a0a6f: imul rcx, r13
    rcx = v10480;

    // 0x1421a0a97: imul rdi, r9
    rdi = v10515;

    // 0x1421a0a9b: mov rax, qword ptr [rbp - 0xd0]
    rax = v8745;

    // 0x1421a0ab5: mov rsi, r14
    rsi = v10455;

    // 0x1421a0ac1: mov r14, qword ptr [rbp - 0x50]
    r14 = v9317;

    // 0x1421a0ac9: add rsi, rdx
    rsi = v10581;

    // 0x1421a0afd: imul rsi, r13
    rsi = v10642;

    // 0x1421a0b38: imul rdi, r9
    rdi = v10681;

    // 0x1421a0b62: mov rsi, rax
    rsi = v10740;

    // 0x1421a0b65: xor rsi, rdx
    rsi = v10744;

    // 0x1421a0b6c: mov rcx, rsi
    rcx = v10755;

    // 0x1421a0b73: mov rdi, rsi
    rdi = v10755;

    // 0x1421a0b80: mov rbx, rdi
    rbx = v10784;

    // 0x1421a0b8d: mov rdi, rax
    rdi = v10740;

    // 0x1421a0b90: xor rdi, rsi
    rdi = v10793;

    // 0x1421a0b97: mov rcx, rdi
    rcx = v10804;

    // 0x1421a0b9e: mov r8, rdi
    r8 = v10804;

    // 0x1421a0bbd: mov rsi, rax
    rsi = v10740;

    // 0x1421a0bc0: xor rsi, rdx
    rsi = v10848;

    // 0x1421a0bc7: mov rcx, rsi
    rcx = v10859;

    // 0x1421a0bce: mov rdi, rsi
    rdi = v10859;

    // 0x1421a0bf9: mov rsi, rax
    rsi = v10740;

    // 0x1421a0c03: xor rsi, rdx
    rsi = v10915;

    // 0x1421a0c0a: mov rcx, rsi
    rcx = v10937;

    // 0x1421a0c11: mov rdi, rsi
    rdi = v10937;

    // 0x1421a0c66: mov rdi, rax
    rdi = v10740;

    // 0x1421a0c69: xor rdi, rsi
    rdi = v11052;

    // 0x1421a0c70: mov rcx, rdi
    rcx = v11063;

    // 0x1421a0c77: mov r9, rdi
    r9 = v11063;

    // 0x1421a0ca2: mov rax, rcx
    rax = v11124;

    // 0x1421a0cb3: mov r14, qword ptr [rbp - 0x100]
    r14 = v8812;

    // 0x1421a0cba: mov rbx, r14
    rbx = v11146;

    // 0x1421a0cbd: xor rbx, r8
    rbx = t98;

    // 0x1421a0cc0: imul rbx, r8
    rbx = t99;

    // 0x1421a0cc4: mov rcx, rbx
    rcx = v11157;

    // 0x1421a0cc7: shr rcx, 0x3c
    rcx = t100;

    // 0x1421a0ccb: mov r9, rbx
    r9 = v11157;

    // 0x1421a0cce: shr r9, 0x20
    r9 = t101;

    // 0x1421a0cd2: shr r9, cl
    r9 = t102;

    // 0x1421a0cdf: mov rdi, r14
    rdi = v11146;

    // 0x1421a0ce2: mov r12, r14
    r12 = v11146;

    // 0x1421a0ce5: xor rdi, rsi
    rdi = t103;

    // 0x1421a0ce8: imul rdi, rsi
    rdi = t104;

    // 0x1421a0cec: mov rcx, rdi
    rcx = v11199;

    // 0x1421a0cef: shr rcx, 0x3c
    rcx = t105;

    // 0x1421a0cf3: mov r14, rdi
    r14 = v11199;

    // 0x1421a0cf6: shr r14, 0x20
    r14 = t106;

    // 0x1421a0cfa: shr r14, cl
    r14 = t107;

    // 0x1421a0cfd: xor r9, rbx
    r9 = t108;

    // 0x1421a0d00: imul r9, r8
    r9 = t109;

    // 0x1421a0d04: xor r14, rdi
    r14 = t110;

    // 0x1421a0d07: imul r14, rsi
    r14 = t111;

    // 0x1421a0d1a: mov r11, r10
    r11 = v10420;

    // 0x1421a0d2e: sub r8, rdx
    r8 = v11289;

    // 0x1421a0d31: imul r8, rax
    r8 = v11291;

    // 0x1421a0d35: xor r14, r9
    r14 = t112;

    // 0x1421a0d42: xor rax, r14
    rax = t113;

    // 0x1421a0d4c: setne r10b
    r10 = t114;

    // 0x1421a0d5e: mov rdi, r12
    rdi = v11190;

    // 0x1421a0d61: xor rdi, rsi
    rdi = t115;

    // 0x1421a0d64: imul rdi, rsi
    rdi = t116;

    // 0x1421a0d68: mov rcx, rdi
    rcx = v11347;

    // 0x1421a0d6b: shr rcx, 0x3c
    rcx = t117;

    // 0x1421a0d6f: mov rbx, rdi
    rbx = v11347;

    // 0x1421a0d72: shr rbx, 0x20
    rbx = t118;

    // 0x1421a0d76: shr rbx, cl
    rbx = t119;

    // 0x1421a0d79: xor rbx, rdi
    rbx = t120;

    // 0x1421a0d7c: imul rbx, rsi
    rbx = t121;

    // 0x1421a0d80: xor rbx, r9
    rbx = t122;

    // 0x1421a0d92: sete al
    rax = t123;

    // 0x1421a0d9b: setne al
    rax = t124;

    // 0x1421a0dab: mov rdi, r12
    rdi = v11190;

    // 0x1421a0dae: xor rdi, rsi
    rdi = t125;

    // 0x1421a0db1: imul rdi, rsi
    rdi = t126;

    // 0x1421a0db5: mov rcx, rdi
    rcx = v11437;

    // 0x1421a0db8: shr rcx, 0x3c
    rcx = t127;

    // 0x1421a0dbc: mov r14, rdi
    r14 = v11437;

    // 0x1421a0dbf: shr r14, 0x20
    r14 = t128;

    // 0x1421a0dc3: shr r14, cl
    r14 = t129;

    // 0x1421a0dc6: xor r14, rdi
    r14 = t130;

    // 0x1421a0dc9: imul r14, rsi
    r14 = t131;

    // 0x1421a0dcd: xor r14, r9
    r14 = t132;

    // 0x1421a0dd0: mov r9d, eax
    r9 = t133;

    // 0x1421a0dd3: or r9b, r10b
    r9 = t134;

    // 0x1421a0de0: xor rax, r14
    rax = t135;

    // 0x1421a0dea: setne bl
    rbx = t136;

    // 0x1421a0dfa: mov rax, qword ptr [rbp - 0x28]
    rax = v9527;

    // 0x1421a0dfe: xor rax, rsi
    rax = v11520;

    // 0x1421a0e05: mov rcx, rax
    rcx = v11531;

    // 0x1421a0e0c: mov rdi, rax
    rdi = v11531;

    // 0x1421a0e21: add r8, rdx
    r8 = v11299;

    // 0x1421a0e34: or r9b, bl
    r9 = t137;

    // 0x1421a0e37: and r9b, r13b
    r9 = t138;

    // 0x1421a0e3a: and r9b, byte ptr [rbp - 0x88]
    r9 = t139;

    // 0x1421a0e41: and r9b, byte ptr [rbp - 0x58]
    r9 = t139;

    // 0x1421a0e4f: mov r9, rcx
    r9 = v11634;

    // 0x1421a0e60: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t140;

    // 0x1421a0e72: mov rdi, rsi
    rdi = v11656;

    // 0x1421a0e75: xor rdi, rdx
    rdi = t141;

    // 0x1421a0e78: imul rdi, rdx
    rdi = t142;

    // 0x1421a0e7c: mov rcx, rdi
    rcx = v11671;

    // 0x1421a0e7f: shr rcx, 0x3c
    rcx = t143;

    // 0x1421a0e83: mov r14, rdi
    r14 = v11671;

    // 0x1421a0e86: shr r14, 0x20
    r14 = t144;

    // 0x1421a0e8a: shr r14, cl
    r14 = t145;

    // 0x1421a0e91: add rax, r8
    rax = v11578;

    // 0x1421a0e94: xor r14, rdi
    r14 = t146;

    // 0x1421a0e97: imul r14, rdx
    r14 = t147;

    // 0x1421a0ea5: mov rdi, rsi
    rdi = v11656;

    // 0x1421a0ea8: xor rdi, rdx
    rdi = t148;

    // 0x1421a0eab: imul rdi, rdx
    rdi = t149;

    // 0x1421a0eaf: mov rcx, rdi
    rcx = v11734;

    // 0x1421a0eb2: shr rcx, 0x3c
    rcx = t150;

    // 0x1421a0eb6: mov r8, rdi
    r8 = v11734;

    // 0x1421a0eb9: shr r8, 0x20
    r8 = t151;

    // 0x1421a0ebd: shr r8, cl
    r8 = t152;

    // 0x1421a0ec0: xor r8, rdi
    r8 = t153;

    // 0x1421a0ec3: imul r8, rdx
    r8 = t154;

    // 0x1421a0eca: mov r15, qword ptr [rbp - 0x60]
    r15 = v8553;

    // 0x1421a0ee5: imul rdx, rcx
    rdx = v11787;

    // 0x1421a0ee9: xor r8, r14
    r8 = t155;

    // 0x1421a0ef6: xor rcx, r8
    rcx = t156;

    // 0x1421a0f0e: mov r8, rsi
    r8 = v11656;

    // 0x1421a0f11: xor r8, rdi
    r8 = t157;

    // 0x1421a0f14: imul r8, rdi
    r8 = t158;

    // 0x1421a0f18: mov rcx, r8
    rcx = v11854;

    // 0x1421a0f1b: shr rcx, 0x3c
    rcx = t159;

    // 0x1421a0f1f: mov r9, r8
    r9 = v11854;

    // 0x1421a0f22: shr r9, 0x20
    r9 = t160;

    // 0x1421a0f26: shr r9, cl
    r9 = t161;

    // 0x1421a0f29: xor r9, r8
    r9 = t162;

    // 0x1421a0f2c: imul r9, rdi
    r9 = t163;

    // 0x1421a0f30: xor r9, r14
    r9 = t164;

    // 0x1421a0f3d: xor rcx, r9
    rcx = t165;

    // 0x1421a0f47: sete r11b
    r11 = t166;

    // 0x1421a0f59: mov r8, rsi
    r8 = v11656;

    // 0x1421a0f5c: xor r8, rdi
    r8 = t167;

    // 0x1421a0f5f: imul r8, rdi
    r8 = t168;

    // 0x1421a0f63: mov rcx, r8
    rcx = v11938;

    // 0x1421a0f66: shr rcx, 0x3c
    rcx = t169;

    // 0x1421a0f6a: mov r9, r8
    r9 = v11938;

    // 0x1421a0f6d: shr r9, 0x20
    r9 = t170;

    // 0x1421a0f71: shr r9, cl
    r9 = t171;

    // 0x1421a0f74: xor r9, r8
    r9 = t172;

    // 0x1421a0f77: imul r9, rdi
    r9 = t173;

    // 0x1421a0f7b: xor r9, r14
    r9 = t174;

    // 0x1421a0f88: xor rcx, r9
    rcx = t175;

    // 0x1421a0f92: sete r10b
    r10 = t176;

    // 0x1421a0fa4: xor rsi, rdi
    rsi = t177;

    // 0x1421a0fa7: imul rsi, rdi
    rsi = t178;

    // 0x1421a0fab: mov rcx, rsi
    rcx = v12020;

    // 0x1421a0fae: shr rcx, 0x3c
    rcx = t179;

    // 0x1421a0fb2: mov r8, rsi
    r8 = v12020;

    // 0x1421a0fb5: shr r8, 0x20
    r8 = t180;

    // 0x1421a0fb9: shr r8, cl
    r8 = t181;

    // 0x1421a0fbc: xor r8, rsi
    r8 = t182;

    // 0x1421a0fbf: imul r8, rdi
    r8 = t183;

    // 0x1421a0fc3: xor r8, r14
    r8 = t184;

    // 0x1421a0fcd: sub r8, rax
    r8 = t185;

    // 0x1421a0fd0: sub r8, rdx
    r8 = t186;

    // 0x1421a0fdd: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8706;

    // 0x1421a0fe4: mov r9, rbx
    r9 = v12096;

    // 0x1421a0fee: mov rcx, r9
    rcx = v12107;

    // 0x1421a0ff5: mov r14, r9
    r14 = v12107;

    // 0x1421a1009: add rsi, r8
    rsi = t187;

    // 0x1421a101d: mov r9, rbx
    r9 = v12096;

    // 0x1421a1027: mov rcx, r9
    rcx = v12168;

    // 0x1421a102e: mov r8, r9
    r8 = v12168;

    // 0x1421a1059: mov r12, rbx
    r12 = v12096;

    // 0x1421a1063: mov rcx, r12
    rcx = v12235;

    // 0x1421a106a: mov r14, r12
    r14 = v12235;

    // 0x1421a1088: mov r12, rbx
    r12 = v12096;

    // 0x1421a1092: mov rcx, r12
    rcx = v12293;

    // 0x1421a1099: mov r13, r12
    r13 = v12293;

    // 0x1421a10ca: and r11b, byte ptr [rbp - 0x78]
    r11 = t188;

    // 0x1421a10ce: and r11b, r10b
    r11 = t189;

    // 0x1421a10d1: movzx r8d, r11b
    r8 = t190;

    // 0x1421a10d5: and r8d, r15d
    r8 = t191;

    // 0x1421a10dc: imul rsi, r8
    rsi = t192;

    // 0x1421a10e0: mov r10, qword ptr [rbp - 0x50]
    r10 = v9317;

    // 0x1421a10e7: mov r12, qword ptr [rbp - 0x68]
    r12 = v9315;

    // 0x1421a10ee: lea r8, [rdx + rsi]
    r8 = t193;

    // 0x1421a10f2: add r8, rax
    r8 = t194;

    // 0x1421a10ff: sub r9, r8
    r9 = t195;

    // 0x1421a1114: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10125;

    // 0x1421a1118: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10993;

    // 0x1421a1141: mov r15, rcx
    r15 = v12498;

    // 0x1421a114e: mov r10, qword ptr [rbp - 0x70]
    r10 = v10017;

    // 0x1421a1152: xor r10, rdi
    r10 = v12507;

    // 0x1421a1159: mov rcx, r10
    rcx = v12518;

    // 0x1421a1160: mov r11, r10
    r11 = v12518;

    // 0x1421a117f: mov rcx, r11
    rcx = v12558;

    // 0x1421a1188: sub rcx, rsi
    rcx = t196;

    // 0x1421a118b: sub rcx, r9
    rcx = v12594;

    // 0x1421a1198: add rax, rcx
    rax = t197;

    // 0x1421a119b: add r8, qword ptr [rbp - 0x120]
    r8 = t198;

    // 0x1421a11a2: add r8, r9
    r8 = v12620;

    // 0x1421a11af: add rcx, r8
    rcx = t199;

    // 0x1421a11ba: add rcx, rax
    rcx = v12638;

    // 0x1421a11c4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11124;

    // 0x1421a11e8: add rax, rbx
    rax = v12096;

    // 0x1421a11f8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8480;

    // 0x1421a11fc: imul rdx, rcx
    rdx = t200;

    // 0x1421a1200: lea r11, [rsi + rcx]
    r11 = t201;

    // 0x1421a1204: mov r10, r12
    r10 = v12410;

    // 0x1421a1210: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9861;

    // 0x1421a121a: mov r8, qword ptr [rbp - 0x18]
    r8 = v11271;

    // 0x1421a121e: imul r8, r11
    r8 = v12722;

    // 0x1421a1222: add rax, r8
    rax = t202;

    // 0x1421a1225: add rdi, rsi
    rdi = v12706;

    // 0x1421a1228: add rdx, rsi
    rdx = t203;

    // 0x1421a122b: lea rcx, [rsi + r14]
    rcx = v12706;

    // 0x1421a122f: sub rcx, r8
    rcx = t204;

    // 0x1421a1232: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11634;

    // 0x1421a123a: sub rdi, r8
    rdi = t205;

    // 0x1421a123d: sub rdi, rsi
    rdi = v12798;

    // 0x1421a1240: imul rdi, qword ptr [rbp - 0x28]
    rdi = v12806;

    // 0x1421a1245: lea r9, [rsi + rdi]
    r9 = v12814;

    // 0x1421a1249: add rax, r9
    rax = t206;

    // 0x1421a124c: sub rcx, r9
    rcx = t207;

    // 0x1421a124f: sub rdx, r8
    rdx = t208;

    // 0x1421a1252: sub rdx, rsi
    rdx = v12836;

    // 0x1421a1255: add rsi, r8
    rsi = v12754;

    // 0x1421a1258: sub r11, rsi
    r11 = t209;

    // 0x1421a125b: sub rdx, rdi
    rdx = t210;

    // 0x1421a125e: sub r11, rdi
    r11 = t211;

    // 0x1421a1261: imul rdx, qword ptr [rbp - 0x40]
    rdx = t212;

    // 0x1421a1266: add rax, rdx
    rax = t213;

    // 0x1421a1269: sub rcx, rdx
    rcx = t214;

    // 0x1421a126c: sub r11, rdx
    r11 = t215;

    // 0x1421a1273: add rax, rcx
    rax = v12888;

    // 0x1421a1276: sub r11, rcx
    r11 = v12904;

    // 0x1421a127d: add r11, rax
    r11 = v12916;

    // 0x1421a128d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8572;

    // 0x1421a1295: mov r10, rax
    r10 = v12968;

    // 0x1421a1298: mov r11, rax
    r11 = v12968;

    // 0x1421a129f: mov r15, qword ptr [rbp - 0x168]
    r15 = v8667;

    // 0x1421a12be: mov rax, r10
    rax = v12992;

    // 0x1421a12c4: mov r9, rax
    r9 = v13002;

    // 0x1421a12cb: add rdx, rdi
    rdx = v13009;

    // 0x1421a12ce: mov rdi, r11
    rdi = v12977;

    // 0x1421a12d1: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8680;

    // 0x1421a12e0: add rsi, rdx
    rsi = v13013;

    // 0x1421a12e3: add r9, r15
    r9 = v12990;

    // 0x1421a12fd: mov rax, r15
    rax = v12990;

    // 0x1421a1303: mov r11, rax
    r11 = v13063;

    // 0x1421a130a: add rdx, r14
    rdx = v13070;

    // 0x1421a1311: add r8, rdx
    r8 = v13074;

    // 0x1421a132c: mov rax, r10
    rax = v12992;

    // 0x1421a1332: mov r10, rax
    r10 = v13104;

    // 0x1421a1335: add rdx, r14
    rdx = v13096;

    // 0x1421a133c: add rdi, rdx
    rdi = v13111;

    // 0x1421a133f: add r11, rax
    r11 = v13104;

    // 0x1421a1345: mov al, byte ptr [rbp - 7]
    rax = t124;

    // 0x1421a1348: or al, byte ptr [rbp - 6]
    rax = t216;

    // 0x1421a134b: or al, byte ptr [rbp - 8]
    rax = t217;

    // 0x1421a134e: and al, bl
    rax = t218;

    // 0x1421a136e: add r9, r11
    r9 = v13208;

    // 0x1421a1374: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9317;

    // 0x1421a137a: mov rax, qword ptr [rbp - 0x60]
    rax = v8553;

    // 0x1421a1382: mov dl, byte ptr [rbp - 4]
    rdx = t219;

    // 0x1421a1385: and dl, byte ptr [rbp - 5]
    rdx = t220;

    // 0x1421a1388: and dl, byte ptr [rbp - 0x78]
    rdx = t221;

    // 0x1421a138b: movzx edx, dl
    rdx = t222;

    // 0x1421a138e: and edx, eax
    rdx = t223;

    // 0x1421a1390: or edx, ecx
    rdx = t224;

    // 0x1421a1396: sub r10, r11
    r10 = v13109;

    // 0x1421a1399: sbb rdi, r8
    rdi = v13123;

    // 0x1421a139c: mov rcx, rdi
    rcx = v13308;

    // 0x1421a13a3: mov r8, r10
    r8 = v13300;

    // 0x1421a13aa: add r9, r8
    r9 = v13324;

    // 0x1421a13ba: mov rdx, qword ptr [rbp - 0x130]
    rdx = v10595;

    // 0x1421a13c1: mov r11, qword ptr [rbp - 0x128]
    r11 = v10719;

    // 0x1421a13e4: mov rax, r15
    rax = v12990;

    // 0x1421a13ea: add rdx, r11
    rdx = v13363;

    // 0x1421a13f1: add r13, rdx
    r13 = v13376;

    // 0x1421a13f4: add rax, r10
    rax = v13300;

    // 0x1421a13fa: sub rax, r8
    rax = v13396;

    // 0x1421a13fd: sbb r13, rcx
    r13 = v13404;

    // 0x1421a1400: mov r15, qword ptr [rbp - 0x38]
    r15 = v12505;

    // 0x1421a140c: add rax, r9
    rax = v13328;

    // 0x1421a1420: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11124;

    // 0x1421a1424: mov rsi, qword ptr [rbp - 0x170]
    rsi = v8493;

    // 0x1421a144b: add rax, rsi
    rax = v13478;

    // 0x1421a144e: sub rcx, rsi
    rcx = t225;

    // 0x1421a145b: mov r10, qword ptr [rbp - 0x178]
    r10 = v8693;

    // 0x1421a1462: imul r11, r10
    r11 = t226;

    // 0x1421a1466: add r11, rcx
    r11 = t227;

    // 0x1421a1469: add r10, rcx
    r10 = t228;

    // 0x1421a146c: add rcx, qword ptr [rbp - 0xb0]
    rcx = v13504;

    // 0x1421a1473: mov r14, qword ptr [rbp - 0x18]
    r14 = v11271;

    // 0x1421a1477: mov rdx, r14
    rdx = v13544;

    // 0x1421a147a: imul rdx, r11
    rdx = v13520;

    // 0x1421a147e: add rax, rdx
    rax = t229;

    // 0x1421a1481: sub r10, rdx
    r10 = t230;

    // 0x1421a1484: mov r8, qword ptr [rbp - 0x20]
    r8 = v11634;

    // 0x1421a1488: mov rsi, r8
    rsi = v13568;

    // 0x1421a148f: sub rcx, rdx
    rcx = t231;

    // 0x1421a1492: sub rcx, rsi
    rcx = v13576;

    // 0x1421a1495: mov r9, qword ptr [rbp - 0x28]
    r9 = v11795;

    // 0x1421a1499: imul rcx, r9
    rcx = v13584;

    // 0x1421a149d: lea rdi, [rsi + rcx]
    rdi = v13594;

    // 0x1421a14a1: add rax, rdi
    rax = t232;

    // 0x1421a14a4: sub r10, rdi
    r10 = t233;

    // 0x1421a14a7: add rsi, rdx
    rsi = v13548;

    // 0x1421a14aa: mov rdi, r11
    rdi = v13520;

    // 0x1421a14ad: sub rdi, rsi
    rdi = t234;

    // 0x1421a14b0: sub rdi, rcx
    rdi = t235;

    // 0x1421a14b3: mov r11, qword ptr [rbp - 0x40]
    r11 = v12384;

    // 0x1421a14b7: mov rdx, r11
    rdx = v13642;

    // 0x1421a14ba: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v12439;

    // 0x1421a14c1: or rdx, rbx
    rdx = v13644;

    // 0x1421a14c8: mov rcx, r10
    rcx = v13608;

    // 0x1421a14cb: imul rcx, rdx
    rcx = t236;

    // 0x1421a14cf: add rax, rcx
    rax = t237;

    // 0x1421a14d2: sub rdi, rcx
    rdi = t238;

    // 0x1421a14d9: add rdi, rax
    rdi = v13672;

    // 0x1421a14f1: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8719;

    // 0x1421a14f8: imul rdx, rdi
    rdx = t239;

    // 0x1421a14fc: mov al, byte ptr [rbp - 1]
    rax = t240;

    // 0x1421a14ff: or al, byte ptr [rbp - 3]
    rax = t240;

    // 0x1421a150a: or r13, r8
    r13 = v13568;

    // 0x1421a150d: mov r10, r8
    r10 = v13568;

    // 0x1421a1510: mov r8, r13
    r8 = v13739;

    // 0x1421a1521: mov rax, r8
    rax = v13750;

    // 0x1421a1528: add rax, rdx
    rax = v13717;

    // 0x1421a1539: imul rcx, rdi
    rcx = t241;

    // 0x1421a153d: imul rdi, rsi
    rdi = t242;

    // 0x1421a1541: mov rdx, r11
    rdx = v13642;

    // 0x1421a1544: or rdx, r9
    rdx = t243;

    // 0x1421a1547: add rcx, r8
    rcx = v13776;

    // 0x1421a154a: imul rcx, rdx
    rcx = t244;

    // 0x1421a1552: add rax, rcx
    rax = t245;

    // 0x1421a1555: sub r8, rcx
    r8 = t246;

    // 0x1421a1558: mov rcx, rdi
    rcx = v13780;

    // 0x1421a155b: add rcx, r8
    rcx = t247;

    // 0x1421a1562: add rax, rcx
    rax = v13816;

    // 0x1421a1565: sub r8, rcx
    r8 = v13824;

    // 0x1421a156c: add r8, rax
    r8 = v13846;

    // 0x1421a1580: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8732;

    // 0x1421a1587: mov r8, rcx
    r8 = v13887;

    // 0x1421a158a: imul r8, r9
    r8 = t248;

    // 0x1421a1598: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8745;

    // 0x1421a159f: mov rax, r11
    rax = v13897;

    // 0x1421a15a6: add rax, r8
    rax = t249;

    // 0x1421a15b3: add r15, rax
    r15 = t250;

    // 0x1421a15c0: imul rsi, rcx
    rsi = t251;

    // 0x1421a15c7: imul r9, rcx
    r9 = t252;

    // 0x1421a15d5: imul r12, rcx
    r12 = t253;

    // 0x1421a15d9: imul r15, r14
    r15 = v13915;

    // 0x1421a15dd: add rsi, r15
    rsi = t254;

    // 0x1421a15e7: sub r9, r15
    r9 = t255;

    // 0x1421a15ee: add r15, r10
    r15 = v13946;

    // 0x1421a15f5: sub r12, r15
    r12 = t256;

    // 0x1421a15f8: imul r12, rdx
    r12 = t257;

    // 0x1421a1606: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10017;

    // 0x1421a160a: mov rsi, rdi
    rsi = v14014;

    // 0x1421a160d: xor rsi, rdx
    rsi = v14012;

    // 0x1421a1614: mov rcx, rsi
    rcx = v14025;

    // 0x1421a161b: mov rax, rsi
    rax = v14025;

    // 0x1421a1622: shr rax, cl
    rax = v14040;

    // 0x1421a1625: sub r9, r10
    r9 = v13969;

    // 0x1421a1628: sub r9, r12
    r9 = t258;

    // 0x1421a163c: mov rsi, rdi
    rsi = v14014;

    // 0x1421a163f: xor rsi, rdx
    rsi = v14081;

    // 0x1421a1646: mov rcx, rsi
    rcx = v14092;

    // 0x1421a164d: mov r10, rsi
    r10 = v14092;

    // 0x1421a1685: mov r10, r11
    r10 = v13897;

    // 0x1421a1695: mov rax, r11
    rax = v13897;

    // 0x1421a16a2: mov rdx, rsi
    rdx = v14150;

    // 0x1421a16f6: or rcx, rdi
    rcx = v14353;

    // 0x1421a1707: sub r8, r15
    r8 = t259;

    // 0x1421a170a: sub r8, r12
    r8 = t260;

    // 0x1421a170d: sub r8, r9
    r8 = v14381;

    // 0x1421a1710: add r8, rcx
    r8 = t261;

    // 0x1421a1713: mov rax, qword ptr [rbp - 0x30]
    rax = v13977;

    // 0x1421a1717: add rax, qword ptr [rbp - 0xa0]
    rax = v13950;

    // 0x1421a171e: add rax, r12
    rax = t262;

    // 0x1421a1721: add rax, r9
    rax = v14415;

    // 0x1421a1724: mov r11, qword ptr [rbp - 0x38]
    r11 = v12505;

    // 0x1421a172c: add rax, r8
    rax = v14423;

    // 0x1421a1733: mov r10, qword ptr [rbp - 0x108]
    r10 = v9861;

    // 0x1421a1740: mov rdx, r10
    rdx = v14456;

    // 0x1421a1787: or r10, rdi
    r10 = v14572;

    // 0x1421a17c3: mov rdx, r10
    rdx = v14586;

    // 0x1421a17d7: mov rcx, qword ptr [rbp - 0x190]
    rcx = v8760;

    // 0x1421a17de: sub rdx, rcx
    rdx = t263;

    // 0x1421a17e1: add rdx, r9
    rdx = v14731;

    // 0x1421a17e4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v11795;

    // 0x1421a17e8: imul rdx, rbx
    rdx = v14739;

    // 0x1421a17f6: imul rax, rcx
    rax = t264;

    // 0x1421a17fa: sub rax, rdx
    rax = t265;

    // 0x1421a17fd: mov r15, qword ptr [rbp - 0x40]
    r15 = v12384;

    // 0x1421a1801: imul rax, r15
    rax = t266;

    // 0x1421a1805: add rax, rdx
    rax = t267;

    // 0x1421a1808: add rcx, rax
    rcx = t268;

    // 0x1421a180b: mov rdx, rcx
    rdx = v14781;

    // 0x1421a180e: mov rcx, r11
    rcx = v14431;

    // 0x1421a1811: mov r12, qword ptr [rbp - 0xa8]
    r12 = v12439;

    // 0x1421a1818: or rcx, r12
    rcx = v14793;

    // 0x1421a181b: neg rax
    rax = t269;

    // 0x1421a1822: add rax, rdx
    rax = v14789;

    // 0x1421a1825: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11124;

    // 0x1421a1829: mov r11, qword ptr [rbp - 0x110]
    r11 = v8773;

    // 0x1421a1842: add rcx, qword ptr [rbp - 0x158]
    rcx = v10740;

    // 0x1421a1865: add rsi, rdx
    rsi = v14846;

    // 0x1421a186d: add rcx, rsi
    rcx = v14864;

    // 0x1421a1870: sub rdx, rsi
    rdx = v14846;

    // 0x1421a188b: mov r10, r11
    r10 = v14824;

    // 0x1421a1892: add r10, rdi
    r10 = v14886;

    // 0x1421a18a3: add r8, rdx
    r8 = v14876;

    // 0x1421a18ab: add r10, rdx
    r10 = v14901;

    // 0x1421a18ae: sub r10, r8
    r10 = v14927;

    // 0x1421a18e1: add r14, rdx
    r14 = v14876;

    // 0x1421a18e4: add rsi, rdx
    rsi = v14876;

    // 0x1421a18e7: add rdi, rdx
    rdi = v14876;

    // 0x1421a18ea: add rcx, r8
    rcx = v14923;

    // 0x1421a18ed: sub r14, r8
    r14 = v14976;

    // 0x1421a18f0: sub rsi, r8
    rsi = v14984;

    // 0x1421a18f3: sub rdi, r8
    rdi = v14992;

    // 0x1421a18f6: imul r9, rbx
    r9 = v14945;

    // 0x1421a18fa: add rcx, r9
    rcx = v15032;

    // 0x1421a1906: imul r14, r15
    r14 = t270;

    // 0x1421a190a: add rcx, r14
    rcx = t271;

    // 0x1421a190d: sub rsi, r14
    rsi = t272;

    // 0x1421a1910: sub rdi, r14
    rdi = t273;

    // 0x1421a1917: add rcx, rsi
    rcx = v15072;

    // 0x1421a191a: sub rdi, rsi
    rdi = v15088;

    // 0x1421a191d: mov r11, qword ptr [rbp - 0x38]
    r11 = v12505;

    // 0x1421a1925: add rdi, rcx
    rdi = v15100;

    // 0x1421a1928: mov rcx, qword ptr [rbp - 0x138]
    rcx = v11987;

    // 0x1421a192f: or rcx, qword ptr [rbp - 0x148]
    rcx = t274;

    // 0x1421a1946: or rcx, qword ptr [rbp - 0x140]
    rcx = t275;

    // 0x1421a194d: setne cl
    rcx = t276;

    // 0x1421a1950: or cl, dl
    rcx = t276;

    // 0x1421a1954: mov rsi, qword ptr [rbp - 0x150]
    rsi = v11496;

    // 0x1421a195b: or rsi, qword ptr [rbp - 0x160]
    rsi = t277;

    // 0x1421a1962: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7982;

    // 0x1421a1969: mov r8, qword ptr [rbp - 0x98]
    r8 = v12661;

    // 0x1421a1973: mov r8, qword ptr [rbp - 0xb8]
    r8 = v12936;

    // 0x1421a197e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v13457;

    // 0x1421a1989: mov r8, qword ptr [rbp - 0x90]
    r8 = v13438;

    // 0x1421a1994: mov r8, qword ptr [rbp - 0x88]
    r8 = v13692;

    // 0x1421a199f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v13866;

    // 0x1421a19aa: mov r8, qword ptr [rbp - 0x30]
    r8 = v14437;

    // 0x1421a19c3: mov rdi, rsi
    rdi = v15191;

    // 0x1421a19c6: sete dl
    rdx = t278;

    // 0x1421a19c9: mov eax, dword ptr [rbp - 0xf0]
    rax = t279;

    // 0x1421a19cf: and eax, edx
    rax = t280;

    // 0x1421a19d7: or edx, eax
    rdx = t281;

    // 0x1421a19d9: mov al, byte ptr [rbp - 9]
    rax = t282;

    // 0x1421a19dc: or al, byte ptr [rbp - 3]
    rax = t282;

    // 0x1421a19e2: or edx, eax
    rdx = t283;

    // 0x1421a19e4: mov esi, edx
    rsi = t283;

    // 0x1421a19ef: mov r9, qword ptr [rbp - 0x18]
    r9 = v11271;

    // 0x1421a19f6: movzx eax, cl
    rax = t284;

    // 0x1421a1a0a: mov rdx, qword ptr [rbp - 0x198]
    rdx = v8786;

    // 0x1421a1a19: add rcx, rdx
    rcx = v15399;

    // 0x1421a1a1c: mov rbx, rdi
    rbx = v15306;

    // 0x1421a1a34: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v8799;

    // 0x1421a1a4d: mov rcx, r13
    rcx = v15440;

    // 0x1421a1a54: add rcx, rsi
    rcx = v15436;

    // 0x1421a1a69: add rdx, r13
    rdx = v15460;

    // 0x1421a1a75: add rcx, rdx
    rcx = v15478;

    // 0x1421a1a78: sub r13, rdx
    r13 = v15460;

    // 0x1421a1a7b: mov rdx, r8
    rdx = v15482;

    // 0x1421a1a7e: add rdx, r13
    rdx = v15494;

    // 0x1421a1a85: add rcx, rdx
    rcx = v15512;

    // 0x1421a1a88: sub r13, rdx
    r13 = v15494;

    // 0x1421a1a8f: add r13, rcx
    r13 = v15516;

    // 0x1421a1aa3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8812;

    // 0x1421a1aaa: imul rsi, rcx
    rsi = t285;

    // 0x1421a1ab2: add rsi, rcx
    rsi = v15557;

    // 0x1421a1abf: mov r12, qword ptr [rbp - 0xe8]
    r12 = v8825;

    // 0x1421a1ac6: imul rax, r12
    rax = t286;

    // 0x1421a1aca: mov rcx, r9
    rcx = v15363;

    // 0x1421a1acd: imul rcx, r12
    rcx = v15577;

    // 0x1421a1adb: imul rdx, rcx
    rdx = t287;

    // 0x1421a1ae9: imul rcx, rdi
    rcx = t288;

    // 0x1421a1aed: add rcx, rax
    rcx = t289;

    // 0x1421a1afa: imul rax, r12
    rax = t290;

    // 0x1421a1afe: add rax, rdx
    rax = t291;

    // 0x1421a1b01: mov r8, qword ptr [rbp - 0x60]
    r8 = v13648;

    // 0x1421a1b05: or r8, qword ptr [rbp - 0x28]
    r8 = t292;

    // 0x1421a1b09: or r8, qword ptr [rbp - 0x20]
    r8 = v15625;

    // 0x1421a1b0d: imul r8, rax
    r8 = t293;

    // 0x1421a1b11: mov rax, r12
    rax = v15577;

    // 0x1421a1b14: imul rax, rdi
    rax = t294;

    // 0x1421a1b18: add rax, rdx
    rax = t295;

    // 0x1421a1b1b: add rcx, r8
    rcx = t296;

    // 0x1421a1b1e: sub rax, r8
    rax = t297;

    // 0x1421a1b25: add rax, rcx
    rax = v15657;

    // 0x1421a1b2f: mov r11, qword ptr [rbp - 0x80]
    r11 = v12968;

    // 0x1421a1b33: mov rcx, r11
    rcx = v15696;

    // 0x1421a1b36: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v8838;

    // 0x1421a1b59: mov rax, rcx
    rax = v15702;

    // 0x1421a1b5f: mov r8, rax
    r8 = v15716;

    // 0x1421a1b62: add rdx, r9
    rdx = v15708;

    // 0x1421a1b65: mov r9, r11
    r9 = v15696;

    // 0x1421a1b68: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v8851;

    // 0x1421a1b77: add rdi, rdx
    rdi = v15723;

    // 0x1421a1b7a: add r8, r12
    r8 = v15700;

    // 0x1421a1b98: mov rax, r12
    rax = v15700;

    // 0x1421a1b9e: mov r11, rax
    r11 = v15777;

    // 0x1421a1ba1: add rdx, r10
    rdx = v15769;

    // 0x1421a1ba8: add rbx, rdx
    rbx = v15784;

    // 0x1421a1bc3: mov rax, rcx
    rax = v15702;

    // 0x1421a1bc9: mov r10, rax
    r10 = v15814;

    // 0x1421a1bcc: add rdx, r14
    rdx = v15806;

    // 0x1421a1bd3: add r9, rdx
    r9 = v15821;

    // 0x1421a1bd6: add r11, rax
    r11 = v15814;

    // 0x1421a1bdc: mov rax, qword ptr [rbp - 0x58]
    rax = v13186;

    // 0x1421a1be8: add r8, r11
    r8 = v15863;

    // 0x1421a1bee: sub r10, r11
    r10 = v15819;

    // 0x1421a1bf1: sbb r9, rbx
    r9 = v15833;

    // 0x1421a1bf4: mov r11, r9
    r11 = v15891;

    // 0x1421a1bf7: mov rax, qword ptr [rbp - 0x50]
    rax = v13282;

    // 0x1421a1bff: mov rbx, r10
    rbx = v15883;

    // 0x1421a1c06: add r8, rbx
    r8 = v15909;

    // 0x1421a1c24: mov rax, r12
    rax = v15700;

    // 0x1421a1c2a: mov rcx, rax
    rcx = v15939;

    // 0x1421a1c2d: add rdx, r14
    rdx = v15931;

    // 0x1421a1c30: mov rax, r13
    rax = v15733;

    // 0x1421a1c37: add rax, rdx
    rax = v15946;

    // 0x1421a1c3a: add rcx, r10
    rcx = v15883;

    // 0x1421a1c40: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7982;

    // 0x1421a1c4e: sub rcx, rbx
    rcx = v15968;

    // 0x1421a1c51: sbb rax, r11
    rax = v15976;

    // 0x1421a1c54: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v15677;

    // 0x1421a1c62: mov r13, qword ptr [rbp - 0x38]
    r13 = v12505;

    // 0x1421a1c6e: add rcx, r8
    rcx = v15913;

    // 0x1421a1c7b: mov rax, qword ptr [rbp - 0x68]
    rax = v9315;

    // 0x1421a1c83: mov rdx, rax
    rdx = v16072;

    // 0x1421a1c90: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v8864;

    // 0x1421a1c97: imul rax, rbx
    rax = t298;

    // 0x1421a1c9b: and rax, 0xffffffffffffff00
    rax = t299;

    // 0x1421a1ca4: or rsi, rax
    rsi = t300;

    // 0x1421a1ca7: mov rdi, rsi
    rdi = v16099;

    // 0x1421a1ccb: add rax, rsi
    rax = v16099;

    // 0x1421a1cce: sub rdx, rsi
    rdx = t301;

    // 0x1421a1cdb: mov rsi, rbx
    rsi = v16084;

    // 0x1421a1cde: imul rsi, rdi
    rsi = t302;

    // 0x1421a1ce2: add rsi, rdx
    rsi = t303;

    // 0x1421a1ce5: imul rsi, qword ptr [rbp - 0x18]
    rsi = v16148;

    // 0x1421a1cea: add rbx, rdx
    rbx = t304;

    // 0x1421a1ced: sub rbx, rsi
    rbx = t305;

    // 0x1421a1cf0: mov r9, qword ptr [rbp - 0x20]
    r9 = v11634;

    // 0x1421a1cf8: mov r12, qword ptr [rbp - 0x70]
    r12 = v10017;

    // 0x1421a1cfc: lea r8, [rdx + r12]
    r8 = v16132;

    // 0x1421a1d00: sub r8, rsi
    r8 = t306;

    // 0x1421a1d03: sub r8, r9
    r8 = v16186;

    // 0x1421a1d06: mov r10, r8
    r10 = v16194;

    // 0x1421a1d09: imul r10, qword ptr [rbp - 0x28]
    r10 = v16202;

    // 0x1421a1d0e: sub rbx, r9
    rbx = v16168;

    // 0x1421a1d11: sub rbx, r10
    rbx = t307;

    // 0x1421a1d14: add rax, rsi
    rax = t308;

    // 0x1421a1d17: add rax, r9
    rax = v16224;

    // 0x1421a1d1a: imul rbx, qword ptr [rbp - 0x40]
    rbx = t309;

    // 0x1421a1d1f: lea r11, [r10 + rbx]
    r11 = t310;

    // 0x1421a1d23: add rax, r11
    rax = t311;

    // 0x1421a1d26: sub r8, r11
    r8 = t312;

    // 0x1421a1d29: mov r11, r12
    r11 = v16182;

    // 0x1421a1d30: add r11, rdx
    r11 = v16132;

    // 0x1421a1d33: sub r11, rsi
    r11 = t313;

    // 0x1421a1d36: sub r11, r9
    r11 = v16276;

    // 0x1421a1d39: sub r11, r10
    r11 = t314;

    // 0x1421a1d3c: sub r11, rbx
    r11 = t315;

    // 0x1421a1d47: add rax, r8
    rax = v16246;

    // 0x1421a1d4a: sub r11, r8
    r11 = v16300;

    // 0x1421a1d51: add r11, rax
    r11 = v16312;

    // 0x1421a1d58: mov r15, qword ptr [rbp - 0x80]
    r15 = v12968;

    // 0x1421a1d5c: mov r9, r15
    r9 = v16351;

    // 0x1421a1d5f: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v8877;

    // 0x1421a1d82: mov rax, r15
    rax = v16357;

    // 0x1421a1d88: mov rdi, rax
    rdi = v16371;

    // 0x1421a1d8b: add rdx, r8
    rdx = v16363;

    // 0x1421a1d8e: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v8890;

    // 0x1421a1d9d: add rsi, rdx
    rsi = v16378;

    // 0x1421a1da0: mov rax, r10
    rax = v16355;

    // 0x1421a1da3: add rdi, r10
    rdi = v16355;

    // 0x1421a1da9: mov r12, qword ptr [rbp - 0xe0]
    r12 = v7982;

    // 0x1421a1dd0: mov r14, rax
    r14 = v16404;

    // 0x1421a1dd6: mov r8, rax
    r8 = v16445;

    // 0x1421a1dd9: add rdx, rcx
    rdx = v16437;

    // 0x1421a1de0: add r10, rdx
    r10 = v16452;

    // 0x1421a1dfb: mov rax, r15
    rax = v16357;

    // 0x1421a1e01: mov rcx, rax
    rcx = v16482;

    // 0x1421a1e04: add rdx, r11
    rdx = v16474;

    // 0x1421a1e0b: add r9, rdx
    r9 = v16489;

    // 0x1421a1e0e: add r8, rax
    r8 = v16482;

    // 0x1421a1e14: mov rax, qword ptr [rbp - 0x58]
    rax = v13186;

    // 0x1421a1e20: add rdi, r8
    rdi = v16531;

    // 0x1421a1e26: sub rcx, r8
    rcx = v16487;

    // 0x1421a1e29: sbb r9, r10
    r9 = v16501;

    // 0x1421a1e2c: mov r8, r9
    r8 = v16559;

    // 0x1421a1e2f: mov rax, qword ptr [rbp - 0x50]
    rax = v13282;

    // 0x1421a1e3b: add rdi, rax
    rdi = v16575;

    // 0x1421a1e3e: mov rbx, rax
    rbx = v16575;

    // 0x1421a1e44: mov rax, qword ptr [rbp - 0x70]
    rax = v16332;

    // 0x1421a1e68: mov rax, r14
    rax = v16443;

    // 0x1421a1e6e: add rdx, r10
    rdx = v16612;

    // 0x1421a1e75: add r13, rdx
    r13 = v16625;

    // 0x1421a1e78: add rax, rcx
    rax = v16551;

    // 0x1421a1e7e: sub rax, rbx
    rax = v16645;

    // 0x1421a1e81: sbb r13, r8
    r13 = v16653;

    // 0x1421a1e84: mov rbx, qword ptr [rbp - 0x38]
    rbx = v12505;

    // 0x1421a1e90: add rax, rdi
    rax = v16579;

    // 0x1421a1eb0: mov rcx, qword ptr [rbp - 0x188]
    rcx = v11008;

    // 0x1421a1eba: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11271;

    // 0x1421a1ebe: imul rax, rsi
    rax = v16729;

    // 0x1421a1ec5: mov rdx, qword ptr [rbp - 0x180]
    rdx = v12060;

    // 0x1421a1ecc: sub rdx, rax
    rdx = t316;

    // 0x1421a1ed9: add rcx, rdx
    rcx = t317;

    // 0x1421a1edc: mov r10, qword ptr [rbp - 0x40]
    r10 = v12384;

    // 0x1421a1ee0: imul rcx, r10
    rcx = t318;

    // 0x1421a1ee4: add rcx, rax
    rcx = t319;

    // 0x1421a1ef1: sub rax, rcx
    rax = t320;

    // 0x1421a1ef4: mov r11, qword ptr [rbp - 0xa8]
    r11 = v12439;

    // 0x1421a1eff: add rax, rcx
    rax = v16777;

    // 0x1421a1f02: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v12558;

    // 0x1421a1f09: sub rdx, rax
    rdx = t321;

    // 0x1421a1f16: add rcx, rdx
    rcx = t322;

    // 0x1421a1f1d: add rax, qword ptr [rbp - 0x120]
    rax = t323;

    // 0x1421a1f2e: add rdx, rax
    rdx = t324;

    // 0x1421a1f31: add rdx, rcx
    rdx = v16843;

    // 0x1421a1f46: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11124;

    // 0x1421a1f66: lea rdx, [rcx + rdi]
    rdx = v16884;

    // 0x1421a1f6a: imul rdx, rsi
    rdx = v16886;

    // 0x1421a1f83: sub rcx, rsi
    rcx = v16892;

    // 0x1421a1f93: imul r8, qword ptr [rbp - 0x28]
    r8 = v16924;

    // 0x1421a1fa8: imul r9, r10
    r9 = t325;

    // 0x1421a1fac: sub rcx, r9
    rcx = t326;

    // 0x1421a1fb9: add r10, rcx
    r10 = t327;

    // 0x1421a1fc0: sub rcx, r10
    rcx = v16958;

    // 0x1421a1fc3: add rcx, rdi
    rcx = t328;

    // 0x1421a1fca: add rax, qword ptr [rbp - 0x118]
    rax = v8758;

    // 0x1421a1fd4: add rax, rsi
    rax = v17008;

    // 0x1421a1fda: add rax, r9
    rax = t329;

    // 0x1421a1fdd: add rax, r10
    rax = v17032;

    // 0x1421a1fe0: add rax, rcx
    rax = v17040;

    // 0x1421a1fed: add rcx, rax
    rcx = t330;

    // 0x1421a1ff0: add rcx, qword ptr [rbp - 0x98]
    rcx = t331;

    // 0x1421a1ffe: pop rbp
    rbp = v8440;

    // 0x14042b4cc: mov rsp, r12
    rsp = v16422;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15206;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15245;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15258;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15271;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14814;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15122;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v15409;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15536;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15567;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16013;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16597;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v17106;

    // 0x14014ff7b: mov rax, rcx
    rax = v17100;

    // 0x14014ff88: mov r10, rsi
    r10 = v17234;

    // 0x14014ff8b: imul r10, r8
    r10 = t332;

    // 0x14014ff8f: mov rbx, r10
    rbx = v17242;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t333;

    // 0x14014ff96: mov rcx, r10
    rcx = v17242;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t334;

    // 0x14014ff9d: shr rbx, cl
    rbx = t335;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v17156;

    // 0x14014ffa3: xor rbx, r10
    rbx = t336;

    // 0x14014ffa6: imul rbx, r8
    rbx = t337;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t338;

    // 0x14014ffad: shl rax, 0x30
    rax = t339;

    // 0x14014ffb1: or rax, r9
    rax = t340;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t341;

    // 0x14014ffc9: neg rcx
    rcx = t342;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t343;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t344;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t345;

    // 0x14014fff8: imul rdx, rbx
    rdx = t346;

    // 0x140150003: sub r9, rdx
    r9 = t347;

    // 0x140150006: mov rdx, rax
    rdx = v17298;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t355;
    *(uint8_t*)0x7fff001fee76 = t356;
    *(uint8_t*)0x7fff001fee75 = t357;
    *(uint8_t*)0x7fff001fee74 = t358;
    *(uint8_t*)0x7fff001fee73 = t359;
    *(uint8_t*)0x7fff001fee72 = t360;
    *(uint8_t*)0x7fff001fee71 = t361;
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
    *(uint8_t*)0x7fff001fee97 = t362;
    *(uint8_t*)0x7fff001fee96 = t363;
    *(uint8_t*)0x7fff001fee95 = t364;
    *(uint8_t*)0x7fff001fee94 = t365;
    *(uint8_t*)0x7fff001fee93 = t366;
    *(uint8_t*)0x7fff001fee92 = t367;
    *(uint8_t*)0x7fff001fee91 = t368;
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
    *(uint8_t*)0x7fff001feecf = t369;
    *(uint8_t*)0x7fff001feece = t370;
    *(uint8_t*)0x7fff001feecd = t371;
    *(uint8_t*)0x7fff001feecc = t372;
    *(uint8_t*)0x7fff001feecb = t373;
    *(uint8_t*)0x7fff001feeca = t374;
    *(uint8_t*)0x7fff001feec9 = t375;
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
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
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
    *(uint8_t*)0x7fff001fef2f = t383;
    *(uint8_t*)0x7fff001fef2e = t384;
    *(uint8_t*)0x7fff001fef2d = t385;
    *(uint8_t*)0x7fff001fef2c = t386;
    *(uint8_t*)0x7fff001fef2b = t387;
    *(uint8_t*)0x7fff001fef2a = t388;
    *(uint8_t*)0x7fff001fef29 = t389;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t390;
    *(uint8_t*)0x7fff001fef3e = t391;
    *(uint8_t*)0x7fff001fef3d = t392;
    *(uint8_t*)0x7fff001fef3c = t393;
    *(uint8_t*)0x7fff001fef3b = t394;
    *(uint8_t*)0x7fff001fef3a = t395;
    *(uint8_t*)0x7fff001fef39 = t396;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t397;
    *(uint8_t*)0x7fff001fef46 = t398;
    *(uint8_t*)0x7fff001fef45 = t399;
    *(uint8_t*)0x7fff001fef44 = t400;
    *(uint8_t*)0x7fff001fef43 = t401;
    *(uint8_t*)0x7fff001fef42 = t402;
    *(uint8_t*)0x7fff001fef41 = t403;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t404;
    *(uint8_t*)0x7fff001fef66 = t405;
    *(uint8_t*)0x7fff001fef65 = t406;
    *(uint8_t*)0x7fff001fef64 = t407;
    *(uint8_t*)0x7fff001fef63 = t408;
    *(uint8_t*)0x7fff001fef62 = t409;
    *(uint8_t*)0x7fff001fef61 = t410;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t411;
    *(uint8_t*)0x7fff001fef96 = t412;
    *(uint8_t*)0x7fff001fef95 = t413;
    *(uint8_t*)0x7fff001fef94 = t414;
    *(uint8_t*)0x7fff001fef93 = t415;
    *(uint8_t*)0x7fff001fef92 = t416;
    *(uint8_t*)0x7fff001fef91 = t417;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t418;
    *(uint8_t*)0x7fff001fef9e = t419;
    *(uint8_t*)0x7fff001fef9d = t420;
    *(uint8_t*)0x7fff001fef9c = t421;
    *(uint8_t*)0x7fff001fef9b = t422;
    *(uint8_t*)0x7fff001fef9a = t423;
    *(uint8_t*)0x7fff001fef99 = t424;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14041cb4b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418ba811: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418ba822: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141738211: push rbp
    *(uint8_t*)0x7fff001fee37 = t404;
    *(uint8_t*)0x7fff001fee36 = t405;
    *(uint8_t*)0x7fff001fee35 = t406;
    *(uint8_t*)0x7fff001fee34 = t407;
    *(uint8_t*)0x7fff001fee33 = t408;
    *(uint8_t*)0x7fff001fee32 = t409;
    *(uint8_t*)0x7fff001fee31 = t410;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141738220: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x14173822c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t432;
    *(uint8_t*)0x7fff001fed86 = t433;
    *(uint8_t*)0x7fff001fed85 = t434;
    *(uint8_t*)0x7fff001fed84 = t435;
    *(uint8_t*)0x7fff001fed83 = t436;
    *(uint8_t*)0x7fff001fed82 = t437;
    *(uint8_t*)0x7fff001fed81 = t438;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x141738238: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t439;
    *(uint8_t*)0x7fff001fede6 = t440;
    *(uint8_t*)0x7fff001fede5 = t441;
    *(uint8_t*)0x7fff001fede4 = t442;
    *(uint8_t*)0x7fff001fede3 = t443;
    *(uint8_t*)0x7fff001fede2 = t444;
    *(uint8_t*)0x7fff001fede1 = t445;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x141738260: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xaff4b33802619995;

    // 0x141738273: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xaff4b33802619996;

    // 0x14173827a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2875;

    // 0x14173828e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t446;
    *(uint8_t*)0x7fff001fece6 = t447;
    *(uint8_t*)0x7fff001fece5 = t448;
    *(uint8_t*)0x7fff001fece4 = t449;
    *(uint8_t*)0x7fff001fece3 = t450;
    *(uint8_t*)0x7fff001fece2 = t451;
    *(uint8_t*)0x7fff001fece1 = t452;
    *(uint64_t*)0x7fff001fece0 = v2896;

    // 0x1417382b7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2931;

    // 0x1417382d2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t453;
    *(uint8_t*)0x7fff001fed26 = t454;
    *(uint8_t*)0x7fff001fed25 = t455;
    *(uint8_t*)0x7fff001fed24 = t456;
    *(uint8_t*)0x7fff001fed23 = t457;
    *(uint8_t*)0x7fff001fed22 = t458;
    *(uint8_t*)0x7fff001fed21 = t459;
    *(uint64_t*)0x7fff001fed20 = v2958;

    // 0x1417382e9: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v2973;

    // 0x1417382f8: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v2986;

    // 0x141738307: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t460;
    *(uint8_t*)0x7fff001fedde = t461;
    *(uint8_t*)0x7fff001feddd = t462;
    *(uint8_t*)0x7fff001feddc = t463;
    *(uint8_t*)0x7fff001feddb = t464;
    *(uint8_t*)0x7fff001fedda = t465;
    *(uint8_t*)0x7fff001fedd9 = t466;
    *(uint64_t*)0x7fff001fedd8 = v2999;

    // 0x141738313: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v3012;

    // 0x14173832e: lea ebx, [rcx + rdx]
    *(bytes<0>*)<sym> = t474;

    // 0x14173833d: mov r15d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x141738340: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t475;
    *(uint8_t*)0x7fff001fed56 = t476;
    *(uint8_t*)0x7fff001fed55 = t477;
    *(uint8_t*)0x7fff001fed54 = t478;
    *(uint8_t*)0x7fff001fed53 = t479;
    *(uint8_t*)0x7fff001fed52 = t480;
    *(uint8_t*)0x7fff001fed51 = t481;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x141738347: and r15d, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x14173834a: and r9d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x14173834d: and ebx, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x141738353: mov r11d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x141738356: shr r11d, 0x12
    *(bytes<0>*)<sym> = t484;

    // 0x141738360: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141738368: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173836f: sub r11d, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x141738372: shl r11d, 0x12
    *(bytes<0>*)<sym> = t486;

    // 0x141738376: or r11d, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x141738383: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6e8b84ee4ca90c23;

    // 0x141738399: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6e8b84ee4ca90c24;

    // 0x14173839c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x1417383a3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3217;

    // 0x1417383ef: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141738456: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3263;

    // 0x14173847f: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3393;

    // 0x1417384c9: mov dword ptr [rcx + r10], r11d
    *(uint8_t*)0x1167 = t488;
    *(uint8_t*)0x1166 = t489;
    *(uint8_t*)0x1165 = t490;
    *(uint8_t*)0x1164 = t491;
    *(uint32_t*)0x1164 = v3167;

    // 0x1417384e1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417384f5: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3249;

    // 0x141738528: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3660;

    // 0x141738648: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3979;

    // 0x14173865c: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3811;

    // 0x141738682: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3941;

    // 0x14173869b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4088;

    // 0x1417386e6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417386ec: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4192;

    // 0x14173874b: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3644;

    // 0x141738786: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v4369;

    // 0x1417387b4: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4220;

    // 0x14173882a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4564;

    // 0x1417388a0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4690;

    // 0x1417389d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x184416c7292b33e3;

    // 0x1417389e3: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5054;

    // 0x141738a1a: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5125;

    // 0x141738aeb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5370;

    // 0x141738b03: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v5402;

    // 0x141738b4c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t499;
    *(uint8_t*)0x7fff001fedbe = t500;
    *(uint8_t*)0x7fff001fedbd = t501;
    *(uint8_t*)0x7fff001fedbc = t502;
    *(uint8_t*)0x7fff001fedbb = t503;
    *(uint8_t*)0x7fff001fedba = t504;
    *(uint8_t*)0x7fff001fedb9 = t505;
    *(uint64_t*)0x7fff001fedb8 = v5496;

    // 0x141738b7b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5556;

    // 0x141738b89: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t506;
    *(uint8_t*)0x7fff001fed96 = t507;
    *(uint8_t*)0x7fff001fed95 = t508;
    *(uint8_t*)0x7fff001fed94 = t509;
    *(uint8_t*)0x7fff001fed93 = t510;
    *(uint8_t*)0x7fff001fed92 = t511;
    *(uint8_t*)0x7fff001fed91 = t512;
    *(uint64_t*)0x7fff001fed90 = v5585;

    // 0x141738bb1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5637;

    // 0x141738bb8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5613;

    // 0x141738c00: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5732;

    // 0x141738c0f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5761;

    // 0x141738c94: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5928;

    // 0x141738caf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3916ea4793bf8ec5;

    // 0x141738cf7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd8544c78f0a3622;

    // 0x141738d0f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6066;

    // 0x141738d53: mov qword ptr [rcx + rdx], r11
    *(uint64_t*)0x7fff001fecd0 = v6125;

    // 0x141738d6d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc61ce83c5ed41559;

    // 0x141738da7: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6240;

    // 0x141738df3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6354;

    // 0x141738e8a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6525;

    // 0x141738eba: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v6227;

    // 0x141738ed2: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v6662;

    // 0x141738efe: mov qword ptr [rcx], r11
    *(uint64_t*)0x7fff001fee40 = v6362;

    // 0x141738f01: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v6644;

    // 0x141738f10: movzx ecx, cl
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x141738f13: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t522;
    *(uint8_t*)0x7fff001fed7e = t523;
    *(uint8_t*)0x7fff001fed7d = t524;
    *(uint8_t*)0x7fff001fed7c = t525;
    *(uint8_t*)0x7fff001fed7b = t526;
    *(uint8_t*)0x7fff001fed7a = t527;
    *(uint8_t*)0x7fff001fed79 = t528;
    *(uint64_t*)0x7fff001fed78 = v6760;

    // 0x141738f1e: and eax, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x141738f2a: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t530;
    *(uint8_t*)0x7fff001fee76 = t531;
    *(uint8_t*)0x7fff001fee75 = t532;
    *(uint8_t*)0x7fff001fee74 = t533;
    *(uint8_t*)0x7fff001fee73 = t534;
    *(uint8_t*)0x7fff001fee72 = t535;
    *(uint8_t*)0x7fff001fee71 = t536;
    *(uint64_t*)0x7fff001fee70 = v6794;

    // 0x141738f3c: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6815;

    // 0x141738f75: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t537;
    *(uint8_t*)0x7fff001fee1e = t538;
    *(uint8_t*)0x7fff001fee1d = t539;
    *(uint8_t*)0x7fff001fee1c = t540;
    *(uint8_t*)0x7fff001fee1b = t541;
    *(uint8_t*)0x7fff001fee1a = t542;
    *(uint8_t*)0x7fff001fee19 = t543;
    *(uint64_t*)0x7fff001fee18 = v6863;

    // 0x141738f8a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6882;

    // 0x141738f9f: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6907;

    // 0x141738fba: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t544;
    *(uint8_t*)0x7fff001fecfe = t545;
    *(uint8_t*)0x7fff001fecfd = t546;
    *(uint8_t*)0x7fff001fecfc = t547;
    *(uint8_t*)0x7fff001fecfb = t548;
    *(uint8_t*)0x7fff001fecfa = t549;
    *(uint8_t*)0x7fff001fecf9 = t550;
    *(uint64_t*)0x7fff001fecf8 = v6932;

    // 0x141738fd5: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t551;
    *(uint8_t*)0x7fff001fecee = t552;
    *(uint8_t*)0x7fff001feced = t553;
    *(uint8_t*)0x7fff001fecec = t554;
    *(uint8_t*)0x7fff001feceb = t555;
    *(uint8_t*)0x7fff001fecea = t556;
    *(uint8_t*)0x7fff001fece9 = t557;
    *(uint64_t*)0x7fff001fece8 = v6955;

    // 0x141738fe7: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v6984;

    // 0x141738ff5: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v7001;

    // 0x14173901c: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v7036;

    // 0x14173902b: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v7053;

    // 0x14173904e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7076;

    // 0x141739059: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v7099;

    // 0x141739080: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t558;
    *(uint8_t*)0x7fff001fedee = t559;
    *(uint8_t*)0x7fff001feded = t560;
    *(uint8_t*)0x7fff001fedec = t561;
    *(uint8_t*)0x7fff001fedeb = t562;
    *(uint8_t*)0x7fff001fedea = t563;
    *(uint8_t*)0x7fff001fede9 = t564;
    *(uint64_t*)0x7fff001fede8 = v7124;

    // 0x141739098: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t565;
    *(uint8_t*)0x7fff001fed76 = t566;
    *(uint8_t*)0x7fff001fed75 = t567;
    *(uint8_t*)0x7fff001fed74 = t568;
    *(uint8_t*)0x7fff001fed73 = t569;
    *(uint8_t*)0x7fff001fed72 = t570;
    *(uint8_t*)0x7fff001fed71 = t571;
    *(uint64_t*)0x7fff001fed70 = v7160;

    // 0x1417390f2: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t572;
    *(uint8_t*)0x7fff001fed56 = t573;
    *(uint8_t*)0x7fff001fed55 = t574;
    *(uint8_t*)0x7fff001fed54 = t575;
    *(uint8_t*)0x7fff001fed53 = t576;
    *(uint8_t*)0x7fff001fed52 = t577;
    *(uint8_t*)0x7fff001fed51 = t578;
    *(uint64_t*)0x7fff001fed50 = v7261;

    // 0x141739166: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v7385;

    // 0x14173918c: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v7426;

    // 0x141739199: sub qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t579;
    *(uint8_t*)0x7fff001fedee = t580;
    *(uint8_t*)0x7fff001feded = t581;
    *(uint8_t*)0x7fff001fedec = t582;
    *(uint8_t*)0x7fff001fedeb = t583;
    *(uint8_t*)0x7fff001fedea = t584;
    *(uint8_t*)0x7fff001fede9 = t585;
    *(uint64_t*)0x7fff001fede8 = t93;

    // 0x1417391a4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7482;

    // 0x1417391b2: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7507;

    // 0x1417391ba: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7522;

    // 0x1417391db: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7559;

    // 0x1417391f3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7592;

    // 0x14173920e: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7627;

    // 0x141739229: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7660;

    // 0x141739259: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t586;
    *(uint8_t*)0x7fff001fee96 = t587;
    *(uint8_t*)0x7fff001fee95 = t588;
    *(uint8_t*)0x7fff001fee94 = t589;
    *(uint8_t*)0x7fff001fee93 = t590;
    *(uint8_t*)0x7fff001fee92 = t591;
    *(uint8_t*)0x7fff001fee91 = t592;
    *(uint64_t*)0x7fff001fee90 = v7712;

    // 0x1417392c4: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t593;
    *(uint8_t*)0x7fff001feece = t594;
    *(uint8_t*)0x7fff001feecd = t595;
    *(uint8_t*)0x7fff001feecc = t596;
    *(uint8_t*)0x7fff001feecb = t597;
    *(uint8_t*)0x7fff001feeca = t598;
    *(uint8_t*)0x7fff001feec9 = t599;
    *(uint64_t*)0x7fff001feec8 = v7815;

    // 0x141739342: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t600;
    *(uint8_t*)0x7fff001fef2e = t601;
    *(uint8_t*)0x7fff001fef2d = t602;
    *(uint8_t*)0x7fff001fef2c = t603;
    *(uint8_t*)0x7fff001fef2b = t604;
    *(uint8_t*)0x7fff001fef2a = t605;
    *(uint8_t*)0x7fff001fef29 = t606;
    *(uint64_t*)0x7fff001fef28 = v7974;

    // 0x14173937e: mov qword ptr [r8 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v8047;

    // 0x1417393c4: mov qword ptr [r12 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v8114;

    // 0x1417393eb: mov qword ptr [r12 + 0x128], rdi
    *(uint64_t*)0x7fff001fef68 = v8151;

    // 0x141739420: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t607;
    *(uint8_t*)0x7fff001fefb6 = t608;
    *(uint8_t*)0x7fff001fefb5 = t609;
    *(uint8_t*)0x7fff001fefb4 = t610;
    *(uint8_t*)0x7fff001fefb3 = t611;
    *(uint8_t*)0x7fff001fefb2 = t612;
    *(uint8_t*)0x7fff001fefb1 = t613;
    *(uint64_t*)0x7fff001fefb0 = v8228;

    // 0x141739467: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8309;

    // 0x1421a032e: push rbp
    *(uint8_t*)0x7fff001fee37 = t614;
    *(uint8_t*)0x7fff001fee36 = t615;
    *(uint8_t*)0x7fff001fee35 = t616;
    *(uint8_t*)0x7fff001fee34 = t617;
    *(uint8_t*)0x7fff001fee33 = t618;
    *(uint8_t*)0x7fff001fee32 = t619;
    *(uint8_t*)0x7fff001fee31 = t620;
    *(uint64_t*)0x7fff001fee30 = v8440;

    // 0x1421a033d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xb9;
    *(uint8_t*)0x7fff001fed16 = 0x35;
    *(uint8_t*)0x7fff001fed15 = 0xd5;
    *(uint8_t*)0x7fff001fed14 = 0x5c;
    *(uint8_t*)0x7fff001fed13 = 0x3a;
    *(uint8_t*)0x7fff001fed12 = 0xc8;
    *(uint8_t*)0x7fff001fed11 = 0x23;
    *(uint64_t*)0x7fff001fed10 = v8467;

    // 0x1421a0349: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t621;
    *(uint8_t*)0x7fff001fedb6 = t622;
    *(uint8_t*)0x7fff001fedb5 = t623;
    *(uint8_t*)0x7fff001fedb4 = t624;
    *(uint8_t*)0x7fff001fedb3 = t625;
    *(uint8_t*)0x7fff001fedb2 = t626;
    *(uint8_t*)0x7fff001fedb1 = t627;
    *(uint64_t*)0x7fff001fedb0 = v8480;

    // 0x1421a036a: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t628;
    *(uint8_t*)0x7fff001fecc6 = t629;
    *(uint8_t*)0x7fff001fecc5 = t630;
    *(uint8_t*)0x7fff001fecc4 = t631;
    *(uint8_t*)0x7fff001fecc3 = t632;
    *(uint8_t*)0x7fff001fecc2 = t633;
    *(uint8_t*)0x7fff001fecc1 = t634;
    *(uint64_t*)0x7fff001fecc0 = v8493;

    // 0x1421a0383: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3fd25b426cdacd3f;

    // 0x1421a0386: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1421a0397: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3fd25b426cdacd40;

    // 0x1421a03ab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8ea9a31054dbd444;

    // 0x1421a03b2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8572;

    // 0x1421a03c0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8ea9a31054dbd443;

    // 0x1421a03c9: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1421a03eb: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v8553;

    // 0x1421a03f6: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v7982;

    // 0x1421a0402: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8667;

    // 0x1421a040e: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v8680;

    // 0x1421a041a: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t635;
    *(uint8_t*)0x7fff001fecbe = t636;
    *(uint8_t*)0x7fff001fecbd = t637;
    *(uint8_t*)0x7fff001fecbc = t638;
    *(uint8_t*)0x7fff001fecbb = t639;
    *(uint8_t*)0x7fff001fecba = t640;
    *(uint8_t*)0x7fff001fecb9 = t641;
    *(uint64_t*)0x7fff001fecb8 = v8693;

    // 0x1421a0426: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8706;

    // 0x1421a0432: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t642;
    *(uint8_t*)0x7fff001fed6e = t643;
    *(uint8_t*)0x7fff001fed6d = t644;
    *(uint8_t*)0x7fff001fed6c = t645;
    *(uint8_t*)0x7fff001fed6b = t646;
    *(uint8_t*)0x7fff001fed6a = t647;
    *(uint8_t*)0x7fff001fed69 = t648;
    *(uint64_t*)0x7fff001fed68 = v8719;

    // 0x1421a0441: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t649;
    *(uint8_t*)0x7fff001fed96 = t650;
    *(uint8_t*)0x7fff001fed95 = t651;
    *(uint8_t*)0x7fff001fed94 = t652;
    *(uint8_t*)0x7fff001fed93 = t653;
    *(uint8_t*)0x7fff001fed92 = t654;
    *(uint8_t*)0x7fff001fed91 = t655;
    *(uint64_t*)0x7fff001fed90 = v8732;

    // 0x1421a0450: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v8745;

    // 0x1421a0467: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t656;
    *(uint8_t*)0x7fff001feca6 = t657;
    *(uint8_t*)0x7fff001feca5 = t658;
    *(uint8_t*)0x7fff001feca4 = t659;
    *(uint8_t*)0x7fff001feca3 = t660;
    *(uint8_t*)0x7fff001feca2 = t661;
    *(uint8_t*)0x7fff001feca1 = t662;
    *(uint64_t*)0x7fff001feca0 = v8760;

    // 0x1421a0476: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8773;

    // 0x1421a0485: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8786;

    // 0x1421a0494: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8799;

    // 0x1421a04a3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t663;
    *(uint8_t*)0x7fff001fed36 = t664;
    *(uint8_t*)0x7fff001fed35 = t665;
    *(uint8_t*)0x7fff001fed34 = t666;
    *(uint8_t*)0x7fff001fed33 = t667;
    *(uint8_t*)0x7fff001fed32 = t668;
    *(uint8_t*)0x7fff001fed31 = t669;
    *(uint64_t*)0x7fff001fed30 = v8812;

    // 0x1421a04b2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t670;
    *(uint8_t*)0x7fff001fed4e = t671;
    *(uint8_t*)0x7fff001fed4d = t672;
    *(uint8_t*)0x7fff001fed4c = t673;
    *(uint8_t*)0x7fff001fed4b = t674;
    *(uint8_t*)0x7fff001fed4a = t675;
    *(uint8_t*)0x7fff001fed49 = t676;
    *(uint64_t*)0x7fff001fed48 = v8825;

    // 0x1421a04c1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8838;

    // 0x1421a04d0: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8851;

    // 0x1421a04df: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t677;
    *(uint8_t*)0x7fff001fec7e = t678;
    *(uint8_t*)0x7fff001fec7d = t679;
    *(uint8_t*)0x7fff001fec7c = t680;
    *(uint8_t*)0x7fff001fec7b = t681;
    *(uint8_t*)0x7fff001fec7a = t682;
    *(uint8_t*)0x7fff001fec79 = t683;
    *(uint64_t*)0x7fff001fec78 = v8864;

    // 0x1421a04ee: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8877;

    // 0x1421a04fd: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8890;

    // 0x1421a05fe: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x5746728cf99f5e3e;

    // 0x1421a062c: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v8758;

    // 0x1421a0656: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xe3c1b8654c96f5b1;

    // 0x1421a0659: setb byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x1421a066a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xe3c1b8654c96f5b2;

    // 0x1421a067e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v9317;

    // 0x1421a06c8: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xb9;
    *(uint8_t*)0x7fff001fedce = 0x8e;
    *(uint8_t*)0x7fff001fedcd = 0x4a;
    *(uint8_t*)0x7fff001fedcc = 0xdf;
    *(uint8_t*)0x7fff001fedcb = 0x92;
    *(uint8_t*)0x7fff001fedca = 0x11;
    *(uint8_t*)0x7fff001fedc9 = 0x87;
    *(uint64_t*)0x7fff001fedc8 = v9315;

    // 0x1421a06d9: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v9424;

    // 0x1421a070c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v9496;

    // 0x1421a07a6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9527;

    // 0x1421a07cc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9582;

    // 0x1421a07e5: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1421a07f2: mov byte ptr [rbp - 9], r13b
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x1421a082f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x89ea8f1f2d5314b6;

    // 0x1421a0840: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9861;

    // 0x1421a0854: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x1421a087e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9920;

    // 0x1421a093a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10125;

    // 0x1421a094e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a0965: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v10017;

    // 0x1421a0988: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v10113;

    // 0x1421a099c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a09ac: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x1421a09eb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a09f6: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1421a0acc: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x82;
    *(uint8_t*)0x7fff001fed06 = 0xe4;
    *(uint8_t*)0x7fff001fed05 = 0xa7;
    *(uint8_t*)0x7fff001fed04 = 0x7d;
    *(uint8_t*)0x7fff001fed03 = 0x95;
    *(uint8_t*)0x7fff001fed02 = 0x82;
    *(uint8_t*)0x7fff001fed01 = 0x41;
    *(uint64_t*)0x7fff001fed00 = v10595;

    // 0x1421a0b3f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v10719;

    // 0x1421a0bfc: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10740;

    // 0x1421a0c36: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v10993;

    // 0x1421a0c40: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0xfa;
    *(uint8_t*)0x7fff001fecae = 0x52;
    *(uint8_t*)0x7fff001fecad = 0x2;
    *(uint8_t*)0x7fff001fecac = 0x32;
    *(uint8_t*)0x7fff001fecab = 0xab;
    *(uint8_t*)0x7fff001fecaa = 0x58;
    *(uint8_t*)0x7fff001feca9 = 0xe2;
    *(uint64_t*)0x7fff001feca8 = v11008;

    // 0x1421a0c95: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4f54c133584239f3;

    // 0x1421a0ca5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11124;

    // 0x1421a0d14: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x42;

    // 0x1421a0d20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11271;

    // 0x1421a0d45: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t684;
    *(uint8_t*)0x7fff001fecd6 = t685;
    *(uint8_t*)0x7fff001fecd5 = t686;
    *(uint8_t*)0x7fff001fecd4 = t687;
    *(uint8_t*)0x7fff001fecd3 = t688;
    *(uint8_t*)0x7fff001fecd2 = t689;
    *(uint8_t*)0x7fff001fecd1 = t690;
    *(uint64_t*)0x7fff001fecd0 = v11312;

    // 0x1421a0d8f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t691;

    // 0x1421a0d95: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = t692;

    // 0x1421a0d9e: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = t693;
    *(uint8_t*)0x7fff001fee29 = t693;

    // 0x1421a0dd0: mov r9d, eax
    *(bytes<0>*)<sym> = t694;

    // 0x1421a0de3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t695;
    *(uint8_t*)0x7fff001fece6 = t696;
    *(uint8_t*)0x7fff001fece5 = t697;
    *(uint8_t*)0x7fff001fece4 = t698;
    *(uint8_t*)0x7fff001fece3 = t699;
    *(uint8_t*)0x7fff001fece2 = t700;
    *(uint8_t*)0x7fff001fece1 = t701;
    *(uint64_t*)0x7fff001fece0 = v11496;

    // 0x1421a0ded: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t702;
    *(uint8_t*)0x7fff001fee2a = t702;

    // 0x1421a0e52: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11634;

    // 0x1421a0ee1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11795;

    // 0x1421a0ef9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t703;
    *(uint8_t*)0x7fff001fecee = t704;
    *(uint8_t*)0x7fff001feced = t705;
    *(uint8_t*)0x7fff001fecec = t706;
    *(uint8_t*)0x7fff001feceb = t707;
    *(uint8_t*)0x7fff001fecea = t708;
    *(uint8_t*)0x7fff001fece9 = t709;
    *(uint64_t*)0x7fff001fece8 = v11821;

    // 0x1421a0f40: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t710;
    *(uint8_t*)0x7fff001fecf6 = t711;
    *(uint8_t*)0x7fff001fecf5 = t712;
    *(uint8_t*)0x7fff001fecf4 = t713;
    *(uint8_t*)0x7fff001fecf3 = t714;
    *(uint8_t*)0x7fff001fecf2 = t715;
    *(uint8_t*)0x7fff001fecf1 = t716;
    *(uint64_t*)0x7fff001fecf0 = v11903;

    // 0x1421a0f4b: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t717;
    *(uint8_t*)0x7fff001fee2b = t717;

    // 0x1421a0f8b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t718;
    *(uint8_t*)0x7fff001fecfe = t719;
    *(uint8_t*)0x7fff001fecfd = t720;
    *(uint8_t*)0x7fff001fecfc = t721;
    *(uint8_t*)0x7fff001fecfb = t722;
    *(uint8_t*)0x7fff001fecfa = t723;
    *(uint8_t*)0x7fff001fecf9 = t724;
    *(uint64_t*)0x7fff001fecf8 = v11987;

    // 0x1421a0f96: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t725;
    *(uint8_t*)0x7fff001fee2c = t725;

    // 0x1421a0fc6: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t726;
    *(uint8_t*)0x7fff001fecb6 = t727;
    *(uint8_t*)0x7fff001fecb5 = t728;
    *(uint8_t*)0x7fff001fecb4 = t729;
    *(uint8_t*)0x7fff001fecb3 = t730;
    *(uint8_t*)0x7fff001fecb2 = t731;
    *(uint8_t*)0x7fff001fecb1 = t732;
    *(uint64_t*)0x7fff001fecb0 = v12060;

    // 0x1421a10d1: movzx r8d, r11b
    *(bytes<0>*)<sym> = t733;
    *(bytes<0>*)<sym> = t734;

    // 0x1421a10d5: and r8d, r15d
    *(bytes<0>*)<sym> = t735;

    // 0x1421a10d8: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t736;
    *(uint8_t*)0x7fff001fedf6 = t737;
    *(uint8_t*)0x7fff001fedf5 = t738;
    *(uint8_t*)0x7fff001fedf4 = t739;
    *(uint8_t*)0x7fff001fedf3 = t740;
    *(uint8_t*)0x7fff001fedf2 = t741;
    *(uint8_t*)0x7fff001fedf1 = t742;
    *(uint64_t*)0x7fff001fedf0 = v12384;

    // 0x1421a110a: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12439;

    // 0x1421a1123: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12467;

    // 0x1421a1178: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x5d;
    *(uint8_t*)0x7fff001fed76 = 0x91;
    *(uint8_t*)0x7fff001fed75 = 0x56;
    *(uint8_t*)0x7fff001fed74 = 0xfb;
    *(uint8_t*)0x7fff001fed73 = 0xcd;
    *(uint8_t*)0x7fff001fed72 = 0xbf;
    *(uint8_t*)0x7fff001fed71 = 0x46;
    *(uint64_t*)0x7fff001fed70 = v12558;

    // 0x1421a11b6: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12505;

    // 0x1421a11bd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t743;
    *(uint8_t*)0x7fff001fed9e = t744;
    *(uint8_t*)0x7fff001fed9d = t745;
    *(uint8_t*)0x7fff001fed9c = t746;
    *(uint8_t*)0x7fff001fed9b = t747;
    *(uint8_t*)0x7fff001fed9a = t748;
    *(uint8_t*)0x7fff001fed99 = t749;
    *(uint64_t*)0x7fff001fed98 = v12661;

    // 0x1421a1280: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t750;
    *(uint8_t*)0x7fff001fed7e = t751;
    *(uint8_t*)0x7fff001fed7d = t752;
    *(uint8_t*)0x7fff001fed7c = t753;
    *(uint8_t*)0x7fff001fed7b = t754;
    *(uint8_t*)0x7fff001fed7a = t755;
    *(uint8_t*)0x7fff001fed79 = t756;
    *(uint64_t*)0x7fff001fed78 = v12936;

    // 0x1421a129b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12968;

    // 0x1421a1362: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13186;

    // 0x1421a138b: movzx edx, dl
    *(bytes<0>*)<sym> = t757;
    *(bytes<0>*)<sym> = t758;

    // 0x1421a138e: and edx, eax
    *(bytes<0>*)<sym> = t759;

    // 0x1421a1390: or edx, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x1421a1392: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t761;
    *(uint8_t*)0x7fff001fede6 = t762;
    *(uint8_t*)0x7fff001fede5 = t763;
    *(uint8_t*)0x7fff001fede4 = t764;
    *(uint8_t*)0x7fff001fede3 = t765;
    *(uint8_t*)0x7fff001fede2 = t766;
    *(uint8_t*)0x7fff001fede1 = t767;
    *(uint64_t*)0x7fff001fede0 = v13282;

    // 0x1421a13c8: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13348;

    // 0x1421a140f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13438;

    // 0x1421a1419: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13457;

    // 0x1421a14c4: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t768;
    *(uint8_t*)0x7fff001fedd6 = t769;
    *(uint8_t*)0x7fff001fedd5 = t770;
    *(uint8_t*)0x7fff001fedd4 = t771;
    *(uint8_t*)0x7fff001fedd3 = t740;
    *(uint8_t*)0x7fff001fedd2 = t741;
    *(uint8_t*)0x7fff001fedd1 = t742;
    *(uint64_t*)0x7fff001fedd0 = v13648;

    // 0x1421a14dc: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t772;
    *(uint8_t*)0x7fff001fedae = t773;
    *(uint8_t*)0x7fff001fedad = t774;
    *(uint8_t*)0x7fff001fedac = t775;
    *(uint8_t*)0x7fff001fedab = t776;
    *(uint8_t*)0x7fff001fedaa = t777;
    *(uint8_t*)0x7fff001feda9 = t778;
    *(uint64_t*)0x7fff001feda8 = v13692;

    // 0x1421a154e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t779;
    *(uint8_t*)0x7fff001fedbe = t780;
    *(uint8_t*)0x7fff001fedbd = t781;
    *(uint8_t*)0x7fff001fedbc = t782;
    *(uint8_t*)0x7fff001fedbb = t783;
    *(uint8_t*)0x7fff001fedba = t784;
    *(uint8_t*)0x7fff001fedb9 = t785;
    *(uint64_t*)0x7fff001fedb8 = v13786;

    // 0x1421a156f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t786;
    *(uint8_t*)0x7fff001fed6e = t787;
    *(uint8_t*)0x7fff001fed6d = t788;
    *(uint8_t*)0x7fff001fed6c = t789;
    *(uint8_t*)0x7fff001fed6b = t790;
    *(uint8_t*)0x7fff001fed6a = t791;
    *(uint8_t*)0x7fff001fed69 = t792;
    *(uint64_t*)0x7fff001fed68 = v13866;

    // 0x1421a15e0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t793;
    *(uint8_t*)0x7fff001fed96 = t794;
    *(uint8_t*)0x7fff001fed95 = t795;
    *(uint8_t*)0x7fff001fed94 = t796;
    *(uint8_t*)0x7fff001fed93 = t797;
    *(uint8_t*)0x7fff001fed92 = t798;
    *(uint8_t*)0x7fff001fed91 = t799;
    *(uint64_t*)0x7fff001fed90 = v13950;

    // 0x1421a15f1: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v13977;

    // 0x1421a16ab: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xffffff30;

    // 0x1421a16cd: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a16d5: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a172f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t800;
    *(uint8_t*)0x7fff001fee06 = t801;
    *(uint8_t*)0x7fff001fee05 = t802;
    *(uint8_t*)0x7fff001fee04 = t803;
    *(uint8_t*)0x7fff001fee03 = t804;
    *(uint8_t*)0x7fff001fee02 = t805;
    *(uint8_t*)0x7fff001fee01 = t806;
    *(uint64_t*)0x7fff001fee00 = v14437;

    // 0x1421a175b: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a1764: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1421a178c: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a1796: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421a17ac: test eax, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x1421a17b8: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1421a1970: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t807;
    *(uint8_t*)0x7fff001fee46 = t808;
    *(uint8_t*)0x7fff001fee45 = t809;
    *(uint8_t*)0x7fff001fee44 = t810;
    *(uint8_t*)0x7fff001fee43 = t811;
    *(uint8_t*)0x7fff001fee42 = t812;
    *(uint8_t*)0x7fff001fee41 = t813;
    *(uint64_t*)0x7fff001fee40 = v15193;

    // 0x1421a197a: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t814;
    *(uint8_t*)0x7fff001fee4e = t815;
    *(uint8_t*)0x7fff001fee4d = t816;
    *(uint8_t*)0x7fff001fee4c = t817;
    *(uint8_t*)0x7fff001fee4b = t818;
    *(uint8_t*)0x7fff001fee4a = t819;
    *(uint8_t*)0x7fff001fee49 = t820;
    *(uint64_t*)0x7fff001fee48 = v15206;

    // 0x1421a1985: mov qword ptr [rsi + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v15219;

    // 0x1421a1990: mov qword ptr [rsi + 0x10], r8
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v15232;

    // 0x1421a199b: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t821;
    *(uint8_t*)0x7fff001fee76 = t822;
    *(uint8_t*)0x7fff001fee75 = t823;
    *(uint8_t*)0x7fff001fee74 = t824;
    *(uint8_t*)0x7fff001fee73 = t825;
    *(uint8_t*)0x7fff001fee72 = t826;
    *(uint8_t*)0x7fff001fee71 = t827;
    *(uint64_t*)0x7fff001fee70 = v15245;

    // 0x1421a19a6: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t828;
    *(uint8_t*)0x7fff001fee96 = t829;
    *(uint8_t*)0x7fff001fee95 = t830;
    *(uint8_t*)0x7fff001fee94 = t831;
    *(uint8_t*)0x7fff001fee93 = t832;
    *(uint8_t*)0x7fff001fee92 = t833;
    *(uint8_t*)0x7fff001fee91 = t834;
    *(uint64_t*)0x7fff001fee90 = v15258;

    // 0x1421a19ae: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t835;
    *(uint8_t*)0x7fff001feece = t836;
    *(uint8_t*)0x7fff001feecd = t837;
    *(uint8_t*)0x7fff001feecc = t838;
    *(uint8_t*)0x7fff001feecb = t839;
    *(uint8_t*)0x7fff001feeca = t840;
    *(uint8_t*)0x7fff001feec9 = t841;
    *(uint64_t*)0x7fff001feec8 = v15271;

    // 0x1421a19b5: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t842;
    *(uint8_t*)0x7fff001fef2e = t843;
    *(uint8_t*)0x7fff001fef2d = t844;
    *(uint8_t*)0x7fff001fef2c = t845;
    *(uint8_t*)0x7fff001fef2b = t846;
    *(uint8_t*)0x7fff001fef2a = t847;
    *(uint8_t*)0x7fff001fef29 = t848;
    *(uint64_t*)0x7fff001fef28 = v14814;

    // 0x1421a19bc: mov qword ptr [rsi + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t849;
    *(uint8_t*)0x7fff001fef36 = t850;
    *(uint8_t*)0x7fff001fef35 = t851;
    *(uint8_t*)0x7fff001fef34 = t852;
    *(uint8_t*)0x7fff001fef33 = t853;
    *(uint8_t*)0x7fff001fef32 = t854;
    *(uint8_t*)0x7fff001fef31 = t855;
    *(uint64_t*)0x7fff001fef30 = v15122;

    // 0x1421a19c9: mov eax, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t692;

    // 0x1421a19cf: and eax, edx
    *(bytes<0>*)<sym> = t856;

    // 0x1421a19d7: or edx, eax
    *(bytes<0>*)<sym> = t857;

    // 0x1421a19e2: or edx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1421a19f6: movzx eax, cl
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x1421a1a1f: mov qword ptr [rdi + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v15409;

    // 0x1421a1a92: mov qword ptr [rbx + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15536;

    // 0x1421a1b28: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t861;
    *(uint8_t*)0x7fff001fed4e = t862;
    *(uint8_t*)0x7fff001fed4d = t863;
    *(uint8_t*)0x7fff001fed4c = t864;
    *(uint8_t*)0x7fff001fed4b = t865;
    *(uint8_t*)0x7fff001fed4a = t866;
    *(uint8_t*)0x7fff001fed49 = t867;
    *(uint64_t*)0x7fff001fed48 = v15677;

    // 0x1421a1c47: mov qword ptr [rdx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t868;
    *(uint8_t*)0x7fff001fef96 = t869;
    *(uint8_t*)0x7fff001fef95 = t870;
    *(uint8_t*)0x7fff001fef94 = t871;
    *(uint8_t*)0x7fff001fef93 = t872;
    *(uint8_t*)0x7fff001fef92 = t873;
    *(uint8_t*)0x7fff001fef91 = t874;
    *(uint64_t*)0x7fff001fef90 = v15567;

    // 0x1421a1c5b: mov qword ptr [rdx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t875;
    *(uint8_t*)0x7fff001fef9e = t876;
    *(uint8_t*)0x7fff001fef9d = t877;
    *(uint8_t*)0x7fff001fef9c = t878;
    *(uint8_t*)0x7fff001fef9b = t879;
    *(uint8_t*)0x7fff001fef9a = t880;
    *(uint8_t*)0x7fff001fef99 = t881;
    *(uint64_t*)0x7fff001fef98 = v16013;

    // 0x1421a1c74: mov qword ptr [rdx + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v16044;

    // 0x1421a1d54: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t882;
    *(uint8_t*)0x7fff001fedc6 = t883;
    *(uint8_t*)0x7fff001fedc5 = t884;
    *(uint8_t*)0x7fff001fedc4 = t885;
    *(uint8_t*)0x7fff001fedc3 = t886;
    *(uint8_t*)0x7fff001fedc2 = t887;
    *(uint8_t*)0x7fff001fedc1 = t888;
    *(uint64_t*)0x7fff001fedc0 = v16332;

    // 0x1421a1db0: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v16036;

    // 0x1421a1e48: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t889;
    *(uint8_t*)0x7fff001fefb6 = t890;
    *(uint8_t*)0x7fff001fefb5 = t891;
    *(uint8_t*)0x7fff001fefb4 = t892;
    *(uint8_t*)0x7fff001fefb3 = t893;
    *(uint8_t*)0x7fff001fefb2 = t894;
    *(uint8_t*)0x7fff001fefb1 = t895;
    *(uint64_t*)0x7fff001fefb0 = v16597;

    // 0x1421a1e96: mov qword ptr [r12 + 0x180], r13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v16695;

    // 0x1421a1e9e: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v16687;

    // 0x1421a1f34: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t896;
    *(uint8_t*)0x7fff001fefde = t897;
    *(uint8_t*)0x7fff001fefdd = t898;
    *(uint8_t*)0x7fff001fefdc = t899;
    *(uint8_t*)0x7fff001fefdb = t900;
    *(uint8_t*)0x7fff001fefda = t901;
    *(uint8_t*)0x7fff001fefd9 = t902;
    *(uint64_t*)0x7fff001fefd8 = v16851;

    // 0x14042b4cf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x14042b4d4;

    // 0x14042b4dc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x14042b4e0;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t903;
    *(uint8_t*)0x7fff001feff6 = t904;
    *(uint8_t*)0x7fff001feff5 = t905;
    *(uint8_t*)0x7fff001feff4 = t906;
    *(uint8_t*)0x7fff001feff3 = t907;
    *(uint8_t*)0x7fff001feff2 = t908;
    *(uint8_t*)0x7fff001feff1 = t909;
    *(uint64_t*)0x7fff001feff0 = v17112;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t910;
    *(uint8_t*)0x7fff001fefee = t911;
    *(uint8_t*)0x7fff001fefed = t912;
    *(uint8_t*)0x7fff001fefec = t913;
    *(uint8_t*)0x7fff001fefeb = t914;
    *(uint8_t*)0x7fff001fefea = t915;
    *(uint8_t*)0x7fff001fefe9 = t916;
    *(uint64_t*)0x7fff001fefe8 = v17120;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t917;
    *(uint8_t*)0x7fff001fefe6 = t918;
    *(uint8_t*)0x7fff001fefe5 = t919;
    *(uint8_t*)0x7fff001fefe4 = t920;
    *(uint8_t*)0x7fff001fefe3 = t921;
    *(uint8_t*)0x7fff001fefe2 = t922;
    *(uint8_t*)0x7fff001fefe1 = t923;
    *(uint64_t*)0x7fff001fefe0 = v17152;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t924;
    *(uint8_t*)0x7fff001fefde = t925;
    *(uint8_t*)0x7fff001fefdd = t926;
    *(uint8_t*)0x7fff001fefdc = t927;
    *(uint8_t*)0x7fff001fefdb = t928;
    *(uint8_t*)0x7fff001fefda = t929;
    *(uint8_t*)0x7fff001fefd9 = t930;
    *(uint64_t*)0x7fff001fefd8 = v17150;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;
```
