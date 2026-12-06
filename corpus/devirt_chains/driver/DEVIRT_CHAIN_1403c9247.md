# Devirtualized pseudocode — chain driver_1403c9247

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c9247` |
| seed | `0x8cc92e147618555e` |
| insns_emulated | `3547` |
| expected_insns | `1055` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3dc68ce82f68e10f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1029 |
| raw mem_writes | 6144 |
| stmts after lifting | 2467 |
| constant-only writes before fold | 1185 |
| constant-only writes after fold  | 1185 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 623 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x6b1b851f3c76760f
   rdx = 0x3dc68ce82f68ce59
   r12 = 0x1
   r13 = 0x0
   rsp = 0x7fff001feea8
   rip = 0x3dc68ce82f68e111
```

## CSE common sub-expressions

```
    t1 = (v2841 >> 0x3d)
    t2 = (v2941 * v2792)
    t3 = (v2949 ^ v2947)
    t4 = (v2953 * v2947)
    t5 = (v2964 >> 0x3c)
    t6 = (v2973 >> 0x20)
    t7 = (v2975 >> (zext<64>(extract<7:0>(v2966)) & 0x3f))
    t8 = (v2991 ^ v2989)
    t9 = (v2993 * v2989)
   t10 = (v3004 >> 0x3c)
   t11 = (v3013 >> 0x20)
   t12 = (v3015 >> (zext<64>(extract<7:0>(v3006)) & 0x3f))
   t13 = (v2982 ^ v2960)
   t14 = (v3029 * v2947)
   t15 = (v3022 ^ v3000)
   t16 = (v3040 * v2989)
   t17 = (v3047 ^ v3036)
   t18 = (v3058 ^ v3051)
   t19 = (v3093 ^ v3078)
   t20 = (v3095 * v3078)
   t21 = (v3106 >> 0x3c)
   t22 = (v3115 >> 0x20)
   t23 = (v3117 >> (zext<64>(extract<7:0>(v3108)) & 0x3f))
   t24 = (v3124 ^ v3102)
   t25 = (v3131 * v3078)
   t26 = (v3138 ^ v3036)
   t27 = (v3162 ^ v3142)
   t28 = (v3080 ^ v3182)
   t29 = (v3184 * v3182)
   t30 = (v3195 >> 0x3c)
   t31 = (v3204 >> 0x20)
   t32 = (v3206 >> (zext<64>(extract<7:0>(v3197)) & 0x3f))
   t33 = (v3213 ^ v3191)
   t34 = (v3220 * v3182)
   t35 = (v3227 ^ v3149)
   t36 = (v3562 ^ v3533)
   t37 = concat(0x0, ((v3576 == 1) ? 0x1 : 0x0))
   t38 = (v3571 | v3060)
   t39 = (v4106 | v4113)
   t40 = concat(0x0, ((v4120 == 0) ? 0x1 : 0x0))
   t41 = concat(0x0, (((v4120 == 0) ? 0x1 : 0x0) & 0xe))
   t42 = zext<?>(v4139)
   t43 = (v4140 | v4088)
   t44 = (v4160 * v4142)
   t45 = (v4166 + v4162)
   t46 = (v4168 * v2059)
   t47 = (v4441 & v2841)
   t48 = zext<?>(v4462)
   t49 = zext<?>(v4465)
   t50 = zext<?>(v4473)
   t51 = zext<?>(v4476)
   t52 = (v4484 >> 0x19)
   t53 = zext<?>(v4504)
   t54 = zext<?>(v4507)
   t55 = zext<?>(v4523)
   t56 = (v4524 << 0x19)
   t57 = (v4545 | v4477)
   t58 = zext<?>(v4559)
   t59 = (v4567 >> 0x32)
   t60 = concat(extract<63:16>(v4569), (extract<15:0>(v4569) + zext<?>(v4578)))
   t61 = zext<?>(v4593)
   t62 = (v4594 << 0x32)
   t63 = (v4552 & v4603)
   t64 = (v4605 | v4596)
   t65 = (v4621 - v4612)
   t66 = (v4113 | v3060)
   t67 = concat(0x0, ((v4643 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4649)
   t69 = (v4623 * v4650)
   t70 = (v4657 + v4612)
   t71 = (v4713 - v4663)
   t72 = (v4760 * v4661)
   t73 = (v4787 + v4795)
   t74 = (v4809 + v4770)
   t75 = (v4840 * v4661)
   t76 = (v4867 + v4875)
   t77 = (v4887 + v4850)
   t78 = (v4920 - v4813)
   t79 = (v4932 - v4813)
   t80 = (v4813 + v4908)
   t81 = (v4912 - v4891)
   t82 = (v4967 - v4891)
   t83 = (v4891 + v4908)
   t84 = (v4908 - v4663)
   t85 = (v4990 + v4901)
   t86 = (v4663 + v4725)
   t87 = (v4998 - v4725)
   t88 = (v5022 + v5014)
   t89 = (v5032 + v4922)
   t90 = (v4939 - v5044)
   t91 = (v5056 + v5048)
   t92 = (v4947 + v5044)
   t93 = (v5066 + v5076)
   t94 = (v5088 + v4963)
   t95 = (v4974 - v5098)
   t96 = (v5110 + v5102)
   t97 = (v4982 + v5098)
   t98 = (v5120 + v5128)
   t99 = (v5283 ^ v5279)
  t100 = (v5285 * v5279)
  t101 = (v5296 >> 0x3c)
  t102 = (v5305 >> 0x20)
  t103 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
  t104 = (v5314 ^ v5292)
  t105 = (v5332 ^ v5330)
  t106 = (v5334 * v5330)
  t107 = (v5345 >> 0x3c)
  t108 = (v5354 >> 0x20)
  t109 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
  t110 = (v5328 * v5279)
  t111 = (v5363 ^ v5341)
  t112 = (v5374 * v5330)
  t113 = (v5387 ^ v5385)
  t114 = (v5389 * v5385)
  t115 = (v5400 >> 0x3c)
  t116 = (v5409 >> 0x20)
  t117 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
  t118 = (v5418 ^ v5396)
  t119 = (v5425 * v5385)
  t120 = (v5432 ^ v5381)
  t121 = (v5443 ^ v5436)
  t122 = (v5454 ^ v5452)
  t123 = (v5456 * v5452)
  t124 = (v5467 >> 0x3c)
  t125 = (v5476 >> 0x20)
  t126 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
  t127 = (v5485 ^ v5463)
  t128 = (v5492 * v5452)
  t129 = (v5499 ^ v5381)
  t130 = (v5510 ^ v5503)
  t131 = (v5370 ^ v5381)
  t132 = (v5537 + v5519)
  t133 = (v5512 | v5445)
  t134 = concat(0x0, ((v5559 == 1) ? 0x1 : 0x0))
  t135 = (v5565 ^ v5563)
  t136 = (v5567 * v5563)
  t137 = (v5578 >> 0x3c)
  t138 = (v5587 >> 0x20)
  t139 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t140 = (v5596 ^ v5574)
  t141 = (v5603 * v5563)
  t142 = (v5610 ^ v5381)
  t143 = concat(0x0, ((v5636 == 1) ? 0x1 : 0x0))
  t144 = (v5657 ^ v5655)
  t145 = (v5659 * v5655)
  t146 = (v5670 >> 0x3c)
  t147 = (v5679 >> 0x20)
  t148 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
  t149 = zext<?>(v5710)
  t150 = (v5688 ^ v5666)
  t151 = (v5718 * v5655)
  t152 = (v5725 ^ v3036)
  t153 = zext<?>(v5749)
  t154 = (v5539 * v5711)
  t155 = (v5785 - v5759)
  t156 = (v5797 + v5759)
  t157 = (v5822 - v5814)
  t158 = (v5832 + v5824)
  t159 = (v5834 * v5750)
  t160 = (v5842 + v5814)
  t161 = (v5936 - v5859)
  t162 = (v5950 - v5859)
  t163 = (v5952 - v5946)
  t164 = (v6008 + v5960)
  t165 = (v6040 + v5859)
  t166 = (v6050 - v5859)
  t167 = (v6052 - v5946)
  t168 = (v6076 - v6042)
  t169 = (v6068 - v6086)
  t170 = (v6098 + v6090)
  t171 = (v6042 + v4202)
  t172 = (v6108 + v6086)
  t173 = (v6124 + v6116)
  t174 = (v6157 * v6159)
  t175 = (v6159 - v6165)
  t176 = (v5763 * v6167)
  t177 = (v6165 + v6175)
  t178 = -(v6179)
  t179 = (v6175 + v6197)
  t180 = (v6167 - v6201)
  t181 = (v6161 - v6179)
  t182 = (v6227 - v6179)
  t183 = (v6179 + v6197)
  t184 = (v6217 - v6197)
  t185 = (v6234 - v6197)
  t186 = (v6244 * v5846)
  t187 = (v6242 + v6260)
  t188 = (v6209 - v6260)
  t189 = (v6252 - v6260)
  t190 = (v6264 + v6288)
  t191 = (v6280 - v6288)
  t192 = (v6308 + v6300)
  t193 = (v6318 + v6292)
  t194 = zext<?>(v6332)
  t195 = zext<?>(v6337)
  t196 = zext<?>(v6345)
  t197 = zext<?>(v6348)
  t198 = zext<?>(v6356)
  t199 = zext<?>(v6365)
  t200 = zext<?>(v6368)
  t201 = zext<?>(v6376)
  t202 = zext<?>(v6385)
  t203 = zext<?>(v6394)
  t204 = zext<?>(v6403)
  t205 = (v6411 >> 0x19)
  t206 = zext<?>(v6420)
  t207 = zext<?>(v6423)
  t208 = (v6431 >> 0x18)
  t209 = zext<?>(v6440)
  t210 = concat(0x0, (((~(v6457) & ~(v6461)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6488)
  t212 = zext<?>(v6499)
  t213 = zext<?>(v6508)
  t214 = (v6509 << 0x19)
  t215 = (v6519 | v6404)
  t216 = zext<?>(v6533)
  t217 = zext<?>(v6541)
  t218 = (v6549 >> 0x32)
  t219 = (v6330 >> 0x31)
  t220 = zext<?>(v6565)
  t221 = concat(0x0, (((~(v6582) & ~(v6586)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6590)
  t223 = zext<?>(v6599)
  t224 = concat(0x0, ((v6620 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6624)
  t226 = zext<?>(v6632)
  t227 = zext<?>(v6640)
  t228 = concat(extract<63:16>(v6551), (extract<15:0>(v6551) + zext<?>(v6650)))
  t229 = zext<?>(v6690)
  t230 = (v6526 & v6699)
  t231 = zext<?>(v6708)
  t232 = (v6709 << 0x32)
  t233 = (v6701 | v6717)
  t234 = (v6731 & v6724)
  t235 = (v6724 >> 0x22)
  t236 = (v6747 * v6740)
  t237 = (v6753 * v6733)
  t238 = (v6755 + v6749)
  t239 = (v6778 | v5750)
  t240 = (v6813 + v6821)
  t241 = (v6823 * v6785)
  t242 = (v6840 - v6759)
  t243 = (v6842 * v6831)
  t244 = (v6850 + v6759)
  t245 = (v6838 & 0xffffffffffffff00)
  t246 = (v6886 | v6893)
  t247 = (v6902 * v6895)
  t248 = (v6895 - v6854)
  t249 = (v6904 - v6854)
  t250 = (v6854 + v6918)
  t251 = (v6922 - v6918)
  t252 = (v6973 - v6971)
  t253 = (v6987 * v6971)
  t254 = (v6989 - v6983)
  t255 = (v6993 * v5750)
  t256 = (v7001 + v6983)
  t257 = (v6971 + v7005)
  t258 = -(v7005)
  t259 = (v7029 + v7013)
  t260 = (v7052 * v4142)
  t261 = (v7058 + v7054)
  t262 = (v7060 * v4241)
  t263 = (v7083 * v6821)
  t264 = (v7085 + v6813)
  t265 = (v7089 - v6825)
  t266 = (v7121 - v6825)
  t267 = (v7113 - v6825)
  t268 = (v6825 + v6803)
  t269 = (v7159 - v7175)
  t270 = (v7167 + v7175)
  t271 = (v7195 + v7187)
  t272 = (v7242 * v6831)
  t273 = (v7254 * v7256)
  t274 = (v7256 + v7232)
  t275 = (v7258 + v7232)
  t276 = (v7262 - v7250)
  t277 = (v7270 - v7250)
  t278 = (v7250 + v6864)
  t279 = (v7286 - v7302)
  t280 = (v7294 + v7302)
  t281 = (v7322 + v7314)
  t282 = (v7475 * v7477)
  t283 = (v7614 * v7616)
  t284 = -(v7618)
  t285 = (v7606 - v7618)
  t286 = (v7658 | v7660)
  t287 = (v7642 - v7654)
  t288 = (v7669 * v7662)
  t289 = (v7632 + v7654)
  t290 = (v7689 - v7654)
  t291 = (v7681 + v7677)
  t292 = (v7691 - v7677)
  t293 = (v7715 + v7699)
  t294 = (v7827 - v7825)
  t295 = (v7837 + v7829)
  t296 = (v7839 * v7660)
  t297 = (v7847 + v7825)
  t298 = (v7859 - v7851)
  t299 = (v7875 - v7851)
  t300 = (v7877 - v7871)
  t301 = (v7895 + v7893)
  t302 = (v6029 - v7851)
  t303 = (v7909 - v7871)
  t304 = (v7933 + v7925)
  t305 = (v7851 + v4202)
  t306 = (v7943 + v7871)
  t307 = (v7967 + v7959)
  t308 = (v8000 * v7616)
  t309 = (v8006 * v7616)
  t310 = (v8012 + v8008)
  t311 = (v8008 - v8022)
  t312 = (v8034 + v8026)
  t313 = (v8036 * v7660)
  t314 = (v8026 - v8044)
  t315 = (v8056 + v8048)
  t316 = (v8048 - v8066)
  t317 = (v8078 + v8070)
  t318 = (v8100 + v8092)
  t319 = (v8092 - v8110)
  t320 = (v8122 + v8114)
  t321 = (v8002 + v4254)
  t322 = (v8136 + v8022)
  t323 = (v8144 + v8044)
  t324 = (v8152 + v8066)
  t325 = (v8168 + v8110)
  t326 = (v8192 + v8184)
  t327 = (v8194 + v6138)
  t328 = zext<?>(v8422)
  t329 = zext<?>(v8425)
  t330 = (v8420 << 0x32)
  t331 = (v8428 | v8294)
  t332 = (v8444 * v8442)
  t333 = (v8450 >> 0x20)
  t334 = (v8459 >> 0x3c)
  t335 = (v8452 >> (zext<64>(extract<7:0>(v8461)) & 0x3f))
  t336 = (v8468 ^ v8446)
  t337 = (v8475 * v8442)
  t338 = (v8482 ^ v8435)
  t339 = (v8493 * v8486)
  t340 = (v8499 ^ v8435)
  t341 = (v8501 ^ v8495)
  t342 = (v8515 * v8486)
  t343 = (v8521 - v8517)
  t344 = extract<63:56>(v2048)
  t345 = extract<55:48>(v2048)
  t346 = extract<47:40>(v2048)
  t347 = extract<39:32>(v2048)
  t348 = extract<31:24>(v2048)
  t349 = extract<23:16>(v2048)
  t350 = extract<15:8>(v2048)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2057)
  t401 = extract<55:48>(v2057)
  t402 = extract<47:40>(v2057)
  t403 = extract<39:32>(v2057)
  t404 = extract<31:24>(v2057)
  t405 = extract<23:16>(v2057)
  t406 = extract<15:8>(v2057)
  t407 = extract<63:56>(v2403)
  t408 = extract<55:48>(v2403)
  t409 = extract<47:40>(v2403)
  t410 = extract<39:32>(v2403)
  t411 = extract<31:24>(v2403)
  t412 = extract<23:16>(v2403)
  t413 = extract<15:8>(v2403)
  t414 = extract<63:56>(v2059)
  t415 = extract<55:48>(v2059)
  t416 = extract<47:40>(v2059)
  t417 = extract<39:32>(v2059)
  t418 = extract<31:24>(v2059)
  t419 = extract<23:16>(v2059)
  t420 = extract<15:8>(v2059)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2792)
  t429 = extract<55:48>(v2792)
  t430 = extract<47:40>(v2792)
  t431 = extract<39:32>(v2792)
  t432 = extract<31:24>(v2792)
  t433 = extract<23:16>(v2792)
  t434 = extract<15:8>(v2792)
  t435 = extract<63:56>(v2841)
  t436 = extract<55:48>(v2841)
  t437 = extract<47:40>(v2841)
  t438 = extract<39:32>(v2841)
  t439 = extract<31:24>(v2841)
  t440 = extract<23:16>(v2841)
  t441 = extract<15:8>(v2841)
  t442 = extract<63:56>(v2911)
  t443 = extract<55:48>(v2911)
  t444 = extract<47:40>(v2911)
  t445 = extract<39:32>(v2911)
  t446 = extract<31:24>(v2911)
  t447 = extract<23:16>(v2911)
  t448 = extract<15:8>(v2911)
  t449 = extract<63:56>(v3060)
  t450 = extract<55:48>(v3060)
  t451 = extract<47:40>(v3060)
  t452 = extract<39:32>(v3060)
  t453 = extract<31:24>(v3060)
  t454 = extract<23:16>(v3060)
  t455 = extract<15:8>(v3060)
  t456 = extract<63:56>(v2951)
  t457 = extract<55:48>(v2951)
  t458 = extract<47:40>(v2951)
  t459 = extract<39:32>(v2951)
  t460 = extract<31:24>(v2951)
  t461 = extract<23:16>(v2951)
  t462 = extract<15:8>(v2951)
  t463 = extract<63:56>(v3036)
  t464 = extract<55:48>(v3036)
  t465 = extract<47:40>(v3036)
  t466 = extract<39:32>(v3036)
  t467 = extract<31:24>(v3036)
  t468 = extract<23:16>(v3036)
  t469 = extract<15:8>(v3036)
  t470 = extract<63:56>(v3164)
  t471 = extract<55:48>(v3164)
  t472 = extract<47:40>(v3164)
  t473 = extract<39:32>(v3164)
  t474 = extract<31:24>(v3164)
  t475 = extract<23:16>(v3164)
  t476 = extract<15:8>(v3164)
  t477 = (((v4120 == 0) ? 0x1 : 0x0) & 0xe)
  t478 = zext<?>(v4138)
  t479 = extract<63:56>(v4142)
  t480 = extract<55:48>(v4142)
  t481 = extract<47:40>(v4142)
  t482 = extract<39:32>(v4142)
  t483 = extract<31:24>(v4142)
  t484 = extract<23:16>(v4142)
  t485 = extract<15:8>(v4142)
  t486 = extract<63:56>(v4187)
  t487 = extract<55:48>(v4187)
  t488 = extract<47:40>(v4187)
  t489 = extract<39:32>(v4187)
  t490 = extract<31:24>(v4187)
  t491 = extract<23:16>(v4187)
  t492 = extract<15:8>(v4187)
  t493 = extract<63:56>(v4215)
  t494 = extract<55:48>(v4215)
  t495 = extract<47:40>(v4215)
  t496 = extract<39:32>(v4215)
  t497 = extract<31:24>(v4215)
  t498 = extract<23:16>(v4215)
  t499 = extract<15:8>(v4215)
  t500 = extract<63:56>(v4228)
  t501 = extract<55:48>(v4228)
  t502 = extract<47:40>(v4228)
  t503 = extract<39:32>(v4228)
  t504 = extract<31:24>(v4228)
  t505 = extract<23:16>(v4228)
  t506 = extract<15:8>(v4228)
  t507 = extract<63:56>(v4241)
  t508 = extract<55:48>(v4241)
  t509 = extract<47:40>(v4241)
  t510 = extract<39:32>(v4241)
  t511 = extract<31:24>(v4241)
  t512 = extract<23:16>(v4241)
  t513 = extract<15:8>(v4241)
  t514 = extract<63:56>(v4267)
  t515 = extract<55:48>(v4267)
  t516 = extract<47:40>(v4267)
  t517 = extract<39:32>(v4267)
  t518 = extract<31:24>(v4267)
  t519 = extract<23:16>(v4267)
  t520 = extract<15:8>(v4267)
  t521 = extract<63:56>(v4308)
  t522 = extract<55:48>(v4308)
  t523 = extract<47:40>(v4308)
  t524 = extract<39:32>(v4308)
  t525 = extract<31:24>(v4308)
  t526 = extract<23:16>(v4308)
  t527 = extract<15:8>(v4308)
  t528 = extract<63:56>(v4347)
  t529 = extract<55:48>(v4347)
  t530 = extract<47:40>(v4347)
  t531 = extract<39:32>(v4347)
  t532 = extract<31:24>(v4347)
  t533 = extract<23:16>(v4347)
  t534 = extract<15:8>(v4347)
  t535 = extract<63:56>(v4386)
  t536 = extract<55:48>(v4386)
  t537 = extract<47:40>(v4386)
  t538 = extract<39:32>(v4386)
  t539 = extract<31:24>(v4386)
  t540 = extract<23:16>(v4386)
  t541 = extract<15:8>(v4386)
  t542 = extract<31:0>(v4280)
  t543 = (v4462 & 0x1ffffff)
  t544 = extract<31:0>((0x8 + v4280))
  t545 = (v4473 & 0x1ffffff)
  t546 = extract<63:56>(v4280)
  t547 = extract<55:48>(v4280)
  t548 = extract<47:40>(v4280)
  t549 = extract<39:32>(v4280)
  t550 = extract<31:24>(v4280)
  t551 = extract<23:16>(v4280)
  t552 = extract<15:8>(v4280)
  t553 = extract<31:0>(v4497)
  t554 = (v4504 & 0x1ffffff)
  t555 = (v4476 - v4465)
  t556 = (extract<31:0>(v4497) + zext<?>(v4517))
  t557 = extract<63:56>(v4453)
  t558 = extract<55:48>(v4453)
  t559 = extract<47:40>(v4453)
  t560 = extract<39:32>(v4453)
  t561 = extract<31:24>(v4453)
  t562 = extract<23:16>(v4453)
  t563 = extract<15:8>(v4453)
  t564 = (v4523 & 0x1ffffff)
  t565 = (v4559 - v4507)
  t566 = (extract<15:0>(v4569) + zext<?>(v4578))
  t567 = zext<?>(v4592)
  t568 = (extract<31:0>(v4647) & extract<31:0>(v4645))
  t569 = extract<63:56>(v5519)
  t570 = extract<55:48>(v5519)
  t571 = extract<47:40>(v5519)
  t572 = extract<39:32>(v5519)
  t573 = extract<31:24>(v5519)
  t574 = extract<23:16>(v5519)
  t575 = extract<15:8>(v5519)
  t576 = (v5614 - v5621)
  t577 = (extract<31:0>(v5653) & extract<31:0>(v5561))
  t578 = extract<63:56>(v5729)
  t579 = extract<55:48>(v5729)
  t580 = extract<47:40>(v5729)
  t581 = extract<39:32>(v5729)
  t582 = extract<31:24>(v5729)
  t583 = extract<23:16>(v5729)
  t584 = extract<15:8>(v5729)
  t585 = (v4649 & 0x1)
  t586 = extract<63:56>(v5711)
  t587 = extract<55:48>(v5711)
  t588 = extract<47:40>(v5711)
  t589 = extract<39:32>(v5711)
  t590 = extract<31:24>(v5710)
  t591 = extract<23:16>(v5710)
  t592 = extract<15:8>(v5710)
  t593 = extract<63:56>(v5750)
  t594 = extract<55:48>(v5750)
  t595 = extract<47:40>(v5750)
  t596 = extract<39:32>(v5750)
  t597 = extract<31:24>(v5749)
  t598 = extract<23:16>(v5749)
  t599 = extract<15:8>(v5749)
  t600 = extract<63:56>(v6138)
  t601 = extract<55:48>(v6138)
  t602 = extract<47:40>(v6138)
  t603 = extract<39:32>(v6138)
  t604 = extract<31:24>(v6138)
  t605 = extract<23:16>(v6138)
  t606 = extract<15:8>(v6138)
  t607 = extract<31:0>(v6330)
  t608 = (v6332 & 0x1ffffff)
  t609 = (v6345 & 0xecf2d3)
  t610 = (v6348 + v6348)
  t611 = extract<31:0>((0x1ecf2d3 + v6330))
  t612 = (v6365 & 0x1ffffff)
  t613 = -(v6356)
  t614 = (v6376 + extract<31:0>(v6330))
  t615 = (v6385 + 0x1ecf2d3)
  t616 = (v6394 & 0x1ffffff)
  t617 = extract<31:0>(v6413)
  t618 = (v6420 & 0x1ffffff)
  t619 = (extract<31:0>(v6433) & 0xa7b86b)
  t620 = (v6403 - v6368)
  t621 = (v6368 - v6337)
  t622 = ((extract<31:0>(v6413) + 0x53dc35) + zext<?>(v6482))
  t623 = (v6488 - v6440)
  t624 = (v6499 - extract<31:0>(v6463))
  t625 = (v6508 & 0x1ffffff)
  t626 = (v6488 & 0x1ffffff)
  t627 = (extract<31:0>(v6558) & 0x494)
  t628 = (v6533 - v6541)
  t629 = (v6440 + extract<31:0>(v6463))
  t630 = -(v6590)
  t631 = (v6599 & 0x1ffffff)
  t632 = (extract<31:0>(v6622) & extract<31:0>(v6463))
  t633 = (v6624 | extract<31:0>(v6588))
  t634 = (v6632 | v6565)
  t635 = (v6541 - v6423)
  t636 = extract<63:56>(v6658)
  t637 = extract<55:48>(v6658)
  t638 = extract<47:40>(v6658)
  t639 = extract<39:32>(v6658)
  t640 = extract<31:24>(v6658)
  t641 = extract<23:16>(v6658)
  t642 = extract<15:8>(v6658)
  t643 = extract<63:56>(v6322)
  t644 = extract<55:48>(v6322)
  t645 = extract<47:40>(v6322)
  t646 = extract<39:32>(v6322)
  t647 = extract<31:24>(v6322)
  t648 = extract<23:16>(v6322)
  t649 = extract<15:8>(v6322)
  t650 = (extract<31:0>(v6671) - v6640)
  t651 = (v6690 + 0x24a)
  t652 = extract<63:56>(v6952)
  t653 = extract<55:48>(v6952)
  t654 = extract<47:40>(v6952)
  t655 = extract<39:32>(v6952)
  t656 = extract<31:24>(v6952)
  t657 = extract<23:16>(v6952)
  t658 = extract<15:8>(v6952)
  t659 = extract<63:56>(v7033)
  t660 = extract<55:48>(v7033)
  t661 = extract<47:40>(v7033)
  t662 = extract<39:32>(v7033)
  t663 = extract<31:24>(v7033)
  t664 = extract<23:16>(v7033)
  t665 = extract<15:8>(v7033)
  t666 = extract<63:56>(v7068)
  t667 = extract<55:48>(v7068)
  t668 = extract<47:40>(v7068)
  t669 = extract<39:32>(v7068)
  t670 = extract<31:24>(v7068)
  t671 = extract<23:16>(v7068)
  t672 = extract<15:8>(v7068)
  t673 = extract<63:56>(v7211)
  t674 = extract<55:48>(v7211)
  t675 = extract<47:40>(v7211)
  t676 = extract<39:32>(v7211)
  t677 = extract<31:24>(v7211)
  t678 = extract<23:16>(v7211)
  t679 = extract<15:8>(v7211)
  t680 = extract<63:56>(v7336)
  t681 = extract<55:48>(v7336)
  t682 = extract<47:40>(v7336)
  t683 = extract<39:32>(v7336)
  t684 = extract<31:24>(v7336)
  t685 = extract<23:16>(v7336)
  t686 = extract<15:8>(v7336)
  t687 = extract<63:56>(v7487)
  t688 = extract<55:48>(v7487)
  t689 = extract<47:40>(v7487)
  t690 = extract<39:32>(v7487)
  t691 = extract<31:24>(v7487)
  t692 = extract<23:16>(v7487)
  t693 = extract<15:8>(v7487)
  t694 = extract<63:56>(v7506)
  t695 = extract<55:48>(v7506)
  t696 = extract<47:40>(v7506)
  t697 = extract<39:32>(v7506)
  t698 = extract<31:24>(v7506)
  t699 = extract<23:16>(v7506)
  t700 = extract<15:8>(v7506)
  t701 = extract<63:56>(v7719)
  t702 = extract<55:48>(v7719)
  t703 = extract<47:40>(v7719)
  t704 = extract<39:32>(v7719)
  t705 = extract<31:24>(v7719)
  t706 = extract<23:16>(v7719)
  t707 = extract<15:8>(v7719)
  t708 = extract<63:56>(v7981)
  t709 = extract<55:48>(v7981)
  t710 = extract<47:40>(v7981)
  t711 = extract<39:32>(v7981)
  t712 = extract<31:24>(v7981)
  t713 = extract<23:16>(v7981)
  t714 = extract<15:8>(v7981)
  t715 = extract<63:56>(v8274)
  t716 = extract<55:48>(v8274)
  t717 = extract<47:40>(v8274)
  t718 = extract<39:32>(v8274)
  t719 = extract<31:24>(v8274)
  t720 = extract<23:16>(v8274)
  t721 = extract<15:8>(v8274)
  t722 = extract<63:56>(v8250)
  t723 = extract<55:48>(v8250)
  t724 = extract<47:40>(v8250)
  t725 = extract<39:32>(v8250)
  t726 = extract<31:24>(v8250)
  t727 = extract<23:16>(v8250)
  t728 = extract<15:8>(v8250)
  t729 = extract<63:56>(v8272)
  t730 = extract<55:48>(v8272)
  t731 = extract<47:40>(v8272)
  t732 = extract<39:32>(v8272)
  t733 = extract<31:24>(v8272)
  t734 = extract<23:16>(v8272)
  t735 = extract<15:8>(v8272)
  t736 = extract<63:56>(v8258)
  t737 = extract<55:48>(v8258)
  t738 = extract<47:40>(v8258)
  t739 = extract<39:32>(v8258)
  t740 = extract<31:24>(v8258)
  t741 = extract<23:16>(v8258)
  t742 = extract<15:8>(v8258)
  t743 = extract<63:56>(v8290)
  t744 = extract<55:48>(v8290)
  t745 = extract<47:40>(v8290)
  t746 = extract<39:32>(v8290)
  t747 = extract<31:24>(v8290)
  t748 = extract<23:16>(v8290)
  t749 = extract<15:8>(v8290)
  t750 = extract<63:56>(v8280)
  t751 = extract<55:48>(v8280)
  t752 = extract<47:40>(v8280)
  t753 = extract<39:32>(v8280)
  t754 = extract<31:24>(v8280)
  t755 = extract<23:16>(v8280)
  t756 = extract<15:8>(v8280)
  t757 = extract<63:56>(v8288)
  t758 = extract<55:48>(v8288)
  t759 = extract<47:40>(v8288)
  t760 = extract<39:32>(v8288)
  t761 = extract<31:24>(v8288)
  t762 = extract<23:16>(v8288)
  t763 = extract<15:8>(v8288)
  t764 = extract<31:0>(v8244)
  t765 = extract<31:0>(v8238)
  t766 = extract<7:0>(v8517)
  t767 = (0x2 * extract<7:0>(v8517))
  t768 = (0x3 * extract<7:0>(v8517))
  t769 = (0x4 * extract<7:0>(v8517))
  t770 = (0x5 * extract<7:0>(v8517))
  t771 = (0x6 * extract<7:0>(v8517))
  t772 = (0x7 * extract<7:0>(v8517))
  t773 = (0x8 * extract<7:0>(v8517))
  t774 = (0x9 * extract<7:0>(v8517))
  t775 = (0xa * extract<7:0>(v8517))
  t776 = (0xb * extract<7:0>(v8517))
  t777 = (0xc * extract<7:0>(v8517))
  t778 = (0xd * extract<7:0>(v8517))
  t779 = (0xe * extract<7:0>(v8517))
  t780 = (0xf * extract<7:0>(v8517))
  t781 = (0x10 * extract<7:0>(v8517))
  t782 = (0x11 * extract<7:0>(v8517))
  t783 = (0x12 * extract<7:0>(v8517))
  t784 = (0x13 * extract<7:0>(v8517))
  t785 = (0x14 * extract<7:0>(v8517))
  t786 = (0x15 * extract<7:0>(v8517))
  t787 = (0x16 * extract<7:0>(v8517))
  t788 = (0x17 * extract<7:0>(v8517))
  t789 = (0x18 * extract<7:0>(v8517))
  t790 = (0x19 * extract<7:0>(v8517))
  t791 = (0x1a * extract<7:0>(v8517))
  t792 = (0x1b * extract<7:0>(v8517))
  t793 = (0x1c * extract<7:0>(v8517))
  t794 = (0x1d * extract<7:0>(v8517))
  t795 = (0x1e * extract<7:0>(v8517))
  t796 = (0x1f * extract<7:0>(v8517))
  t797 = (0x20 * extract<7:0>(v8517))
  t798 = (0x21 * extract<7:0>(v8517))
  t799 = (0x22 * extract<7:0>(v8517))
  t800 = (0x23 * extract<7:0>(v8517))
  t801 = (0x24 * extract<7:0>(v8517))
  t802 = (0x25 * extract<7:0>(v8517))
  t803 = (0x26 * extract<7:0>(v8517))
  t804 = (0x27 * extract<7:0>(v8517))
  t805 = (0x28 * extract<7:0>(v8517))
  t806 = (0x29 * extract<7:0>(v8517))
  t807 = (0x2a * extract<7:0>(v8517))
  t808 = (0x2b * extract<7:0>(v8517))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141924b57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14296b82b: mov rbp, rsp
    rbp = v2770;

    // 0x14296b835: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14296b841: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14296b84d: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14296b867: mov r15, rdx
    r15 = v2837;

    // 0x14296b86a: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14296b8a9: shr rdx, cl
    rdx = t1;

    // 0x14296b8b6: mov r14, r8
    r14 = v2929;

    // 0x14296b8c7: imul rcx, rsi
    rcx = t2;

    // 0x14296b8d5: mov rdx, rcx
    rdx = v2943;

    // 0x14296b8d8: mov r10, rcx
    r10 = v2943;

    // 0x14296b8db: xor rdx, rax
    rdx = t3;

    // 0x14296b8de: imul rdx, rax
    rdx = t4;

    // 0x14296b8e2: mov rcx, rdx
    rcx = v2960;

    // 0x14296b8e5: shr rcx, 0x3c
    rcx = t5;

    // 0x14296b8e9: mov r11, rdx
    r11 = v2960;

    // 0x14296b8ec: shr r11, 0x20
    r11 = t6;

    // 0x14296b8f0: shr r11, cl
    r11 = t7;

    // 0x14296b8fd: mov r8, r10
    r8 = v2951;

    // 0x14296b900: xor r8, rsi
    r8 = t8;

    // 0x14296b903: imul r8, rsi
    r8 = t9;

    // 0x14296b907: mov rcx, r8
    rcx = v3000;

    // 0x14296b90a: shr rcx, 0x3c
    rcx = t10;

    // 0x14296b90e: mov r9, r8
    r9 = v3000;

    // 0x14296b911: shr r9, 0x20
    r9 = t11;

    // 0x14296b915: shr r9, cl
    r9 = t12;

    // 0x14296b918: xor r11, rdx
    r11 = t13;

    // 0x14296b91b: imul r11, rax
    r11 = t14;

    // 0x14296b91f: xor r9, r8
    r9 = t15;

    // 0x14296b922: imul r9, rsi
    r9 = t16;

    // 0x14296b926: xor r9, r11
    r9 = t17;

    // 0x14296b933: xor rax, r9
    rax = t18;

    // 0x14296b944: mov r8, r10
    r8 = v2951;

    // 0x14296b94e: mov rdx, r10
    rdx = v2951;

    // 0x14296b951: xor rdx, rax
    rdx = t19;

    // 0x14296b954: imul rdx, rax
    rdx = t20;

    // 0x14296b958: mov rcx, rdx
    rcx = v3102;

    // 0x14296b95b: shr rcx, 0x3c
    rcx = t21;

    // 0x14296b95f: mov rsi, rdx
    rsi = v3102;

    // 0x14296b962: shr rsi, 0x20
    rsi = t22;

    // 0x14296b966: shr rsi, cl
    rsi = t23;

    // 0x14296b969: xor rsi, rdx
    rsi = t24;

    // 0x14296b96c: imul rsi, rax
    rsi = t25;

    // 0x14296b970: xor rsi, r11
    rsi = t26;

    // 0x14296b973: mov rbx, r11
    rbx = v3036;

    // 0x14296b984: xor rax, rsi
    rax = t27;

    // 0x14296b995: xor r8, rsi
    r8 = t28;

    // 0x14296b998: imul r8, rsi
    r8 = t29;

    // 0x14296b99c: mov rcx, r8
    rcx = v3191;

    // 0x14296b99f: shr rcx, 0x3c
    rcx = t30;

    // 0x14296b9a3: mov rax, r8
    rax = v3191;

    // 0x14296b9a6: shr rax, 0x20
    rax = t31;

    // 0x14296b9aa: shr rax, cl
    rax = t32;

    // 0x14296b9ad: xor rax, r8
    rax = t33;

    // 0x14296b9b0: imul rax, rsi
    rax = t34;

    // 0x14296b9c3: mov r8, rcx
    r8 = v3231;

    // 0x14296b9c6: mov r11, rcx
    r11 = v3231;

    // 0x14296b9d0: mov rcx, r8
    rcx = v3246;

    // 0x14296b9d7: mov rdx, r8
    rdx = v3246;

    // 0x14296b9ee: mov r10, r11
    r10 = v3237;

    // 0x14296b9f8: mov rcx, r10
    rcx = v3293;

    // 0x14296b9ff: mov r8, r10
    r8 = v3293;

    // 0x14296ba25: mov r9, r11
    r9 = v3237;

    // 0x14296ba2f: mov rcx, r9
    rcx = v3366;

    // 0x14296ba36: mov r10, r9
    r10 = v3366;

    // 0x14296ba78: mov r9, r11
    r9 = v3237;

    // 0x14296ba82: mov rcx, r9
    rcx = v3460;

    // 0x14296ba89: mov r10, r9
    r10 = v3460;

    // 0x14296ba90: shr r10, cl
    r10 = v3475;

    // 0x14296baaa: imul r14, r15
    r14 = v2937;

    // 0x14296bab2: mov r13, r15
    r13 = v2839;

    // 0x14296bab5: xor rax, rbx
    rax = t35;

    // 0x14296bac0: mov r11, rdx
    r11 = v3554;

    // 0x14296bad3: xor rsi, rax
    rsi = t36;

    // 0x14296bad6: sete cl
    rcx = t37;

    // 0x14296bb00: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14296bb12: mov r9, rax
    r9 = v3622;

    // 0x14296bb15: xor r9, r8
    r9 = v3624;

    // 0x14296bb1c: mov rcx, r9
    rcx = v3635;

    // 0x14296bb23: mov r10, r9
    r10 = v3635;

    // 0x14296bb34: mov rbx, r10
    rbx = v3671;

    // 0x14296bb41: mov r9, rax
    r9 = v3622;

    // 0x14296bb44: xor r9, r8
    r9 = v3677;

    // 0x14296bb4b: mov rcx, r9
    rcx = v3688;

    // 0x14296bb52: mov r10, r9
    r10 = v3688;

    // 0x14296bb7d: mov r15, rax
    r15 = v3622;

    // 0x14296bb87: xor r15, r10
    r15 = v3744;

    // 0x14296bb8e: mov rcx, r15
    rcx = v3766;

    // 0x14296bb95: mov r9, r15
    r9 = v3766;

    // 0x14296bbba: xor rax, r10
    rax = v3824;

    // 0x14296bbc1: mov rcx, rax
    rcx = v3833;

    // 0x14296bbc8: mov r15, rax
    r15 = v3833;

    // 0x14296bbf9: mov r10, rdi
    r10 = v2818;

    // 0x14296bc16: mov rbx, r13
    rbx = v3531;

    // 0x14296bc30: mov rdx, rax
    rdx = v3978;

    // 0x14296bc42: mov rdi, r11
    rdi = v3927;

    // 0x14296bc45: or rdi, rax
    rdi = v4009;

    // 0x14296bc64: mov rcx, rax
    rcx = v4055;

    // 0x14296bc67: or rcx, rdx
    rcx = v4068;

    // 0x14296bc7b: or rsi, qword ptr [rbp - 0x10]
    rsi = t38;

    // 0x14296bc7f: mov r14, qword ptr [rbp - 0x50]
    r14 = v3164;

    // 0x14296bc83: or rsi, r14
    rsi = t39;

    // 0x14296bc86: setne al
    rax = t40;

    // 0x14296bc89: or al, r13b
    rax = t40;

    // 0x14296bc8c: and al, r15b
    rax = t41;

    // 0x14296bc8f: movzx ecx, al
    rcx = t42;

    // 0x14296bc92: or rcx, rdi
    rcx = t43;

    // 0x14296bca6: imul rax, rcx
    rax = t44;

    // 0x14296bcb4: add rcx, rax
    rcx = t45;

    // 0x14296bcbe: imul rcx, qword ptr [r12 + 0x158]
    rcx = t46;

    // 0x14296bcce: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14296bcd9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14296bce5: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14296bcf1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14296bcfd: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14296bd09: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14296bd18: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14296bd3e: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14296bd6b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14296bd98: mov rax, qword ptr [rbp - 0xc8]
    rax = v2911;

    // 0x14296bda6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3516;

    // 0x14296bde6: imul rsi, rbx
    rsi = v4422;

    // 0x14296bdea: and rdi, qword ptr [rbp - 0xa0]
    rdi = t47;

    // 0x14296bdf7: mov eax, edx
    rax = t48;

    // 0x14296bdf9: and eax, r11d
    rax = t49;

    // 0x14296bdfc: lea r8d, [rdx + 8]
    r8 = t50;

    // 0x14296be00: and r8d, r11d
    r8 = t51;

    // 0x14296be03: mov rcx, rdx
    rcx = v4280;

    // 0x14296be0d: shr rcx, 0x19
    rcx = t52;

    // 0x14296be11: mov r9d, ecx
    r9 = t53;

    // 0x14296be14: and r9d, r11d
    r9 = t54;

    // 0x14296be1a: adc ecx, 0
    rcx = t55;

    // 0x14296be21: mov eax, ecx
    rax = t55;

    // 0x14296be23: shl rcx, 0x19
    rcx = t56;

    // 0x14296be27: or rcx, r8
    rcx = t57;

    // 0x14296be2a: and eax, r11d
    rax = t58;

    // 0x14296be2d: mov rsi, rdx
    rsi = v4280;

    // 0x14296be30: shr rsi, 0x32
    rsi = t59;

    // 0x14296be37: adc si, 0
    rsi = t60;

    // 0x14296be3b: movzx eax, si
    rax = t61;

    // 0x14296be3e: shl rax, 0x32
    rax = t62;

    // 0x14296be4c: and rcx, rdx
    rcx = t63;

    // 0x14296be4f: or rcx, rax
    rcx = t64;

    // 0x14296be59: mov r11, rsi
    r11 = v4619;

    // 0x14296be5c: sub r11, rcx
    r11 = t65;

    // 0x14296be61: or r14, qword ptr [rbp - 0x10]
    r14 = t66;

    // 0x14296be65: sete al
    rax = t67;

    // 0x14296be68: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3578;

    // 0x14296be6c: and edi, eax
    rdi = t68;

    // 0x14296be6e: imul r11, rdi
    r11 = t69;

    // 0x14296be72: mov rbx, rdi
    rbx = v4650;

    // 0x14296be75: add r11, rcx
    r11 = t70;

    // 0x14296be9d: mov r14, qword ptr [rbp - 0x30]
    r14 = v3608;

    // 0x14296bea4: mov r8, r15
    r8 = v4388;

    // 0x14296bea7: sub r8, r11
    r8 = t71;

    // 0x14296beae: imul r8, rax
    r8 = v4715;

    // 0x14296bebf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2805;

    // 0x14296bec6: mov rcx, rsi
    rcx = v4740;

    // 0x14296bef6: imul r9, rbx
    r9 = t72;

    // 0x14296befa: mov r13, rbx
    r13 = v4661;

    // 0x14296befd: add rdi, r9
    rdi = t73;

    // 0x14296bf00: imul rdi, r12
    rdi = v4801;

    // 0x14296bf04: add rdi, rcx
    rdi = t74;

    // 0x14296bf41: imul rcx, rbx
    rcx = t75;

    // 0x14296bf45: add rsi, rcx
    rsi = t76;

    // 0x14296bf48: imul rsi, r12
    rsi = v4879;

    // 0x14296bf4c: add rsi, r9
    rsi = t77;

    // 0x14296bf5c: mov rax, rdx
    rax = v4738;

    // 0x14296bf69: mov r9, rcx
    r9 = v4912;

    // 0x14296bf6c: sub r9, rdi
    r9 = t78;

    // 0x14296bf7c: sub rdx, rdi
    rdx = t79;

    // 0x14296bf7f: add rdi, rax
    rdi = t80;

    // 0x14296bf82: sub rcx, rsi
    rcx = t81;

    // 0x14296bf85: mov rbx, rcx
    rbx = v4955;

    // 0x14296bf95: sub rcx, rsi
    rcx = t82;

    // 0x14296bf98: add rsi, rax
    rsi = t83;

    // 0x14296bf9b: sub rax, r11
    rax = t84;

    // 0x14296bf9e: add rax, r15
    rax = t85;

    // 0x14296bfa1: add r11, r8
    r11 = t86;

    // 0x14296bfa4: sub rax, r8
    rax = t87;

    // 0x14296bfb1: add r8, rax
    r8 = t88;

    // 0x14296bfbe: add rax, r9
    rax = t89;

    // 0x14296bfc1: mov r15, r14
    r15 = v4704;

    // 0x14296bfc4: imul rax, r14
    rax = v5034;

    // 0x14296bfc8: sub rdx, rax
    rdx = t90;

    // 0x14296bfd5: add r9, rdx
    r9 = t91;

    // 0x14296bfd8: add rdi, rax
    rdi = t92;

    // 0x14296bfdb: mov r14, qword ptr [rbp - 0x40]
    r14 = v3531;

    // 0x14296bfdf: imul r9, r14
    r9 = v5058;

    // 0x14296bfe3: add rdi, r9
    rdi = t93;

    // 0x14296bff0: add rax, rbx
    rax = t94;

    // 0x14296bff3: imul rax, r15
    rax = v5090;

    // 0x14296bff7: sub rcx, rax
    rcx = t95;

    // 0x14296c004: add rdx, rcx
    rdx = t96;

    // 0x14296c007: add rsi, rax
    rsi = t97;

    // 0x14296c00a: imul rdx, r14
    rdx = v5112;

    // 0x14296c00e: add rsi, rdx
    rsi = t98;

    // 0x14296c03f: imul rdx, r12
    rdx = v5179;

    // 0x14296c063: imul r8, r14
    r8 = v5024;

    // 0x14296c067: imul r9, r14
    r9 = v5218;

    // 0x14296c093: mov r10, qword ptr [rbp - 0x78]
    r10 = v4241;

    // 0x14296c097: mov rdx, r10
    rdx = v5281;

    // 0x14296c09a: xor rdx, rax
    rdx = t99;

    // 0x14296c09d: imul rdx, rax
    rdx = t100;

    // 0x14296c0a1: mov rcx, rdx
    rcx = v5292;

    // 0x14296c0a4: shr rcx, 0x3c
    rcx = t101;

    // 0x14296c0a8: mov r9, rdx
    r9 = v5292;

    // 0x14296c0ab: shr r9, 0x20
    r9 = t102;

    // 0x14296c0af: shr r9, cl
    r9 = t103;

    // 0x14296c0b2: xor r9, rdx
    r9 = t104;

    // 0x14296c0b5: mov r15, r9
    r15 = v5321;

    // 0x14296c0c2: mov r9, r10
    r9 = v5281;

    // 0x14296c0c5: xor r9, rdx
    r9 = t105;

    // 0x14296c0c8: imul r9, rdx
    r9 = t106;

    // 0x14296c0cc: mov rcx, r9
    rcx = v5341;

    // 0x14296c0cf: shr rcx, 0x3c
    rcx = t107;

    // 0x14296c0d3: mov rbx, r9
    rbx = v5341;

    // 0x14296c0d6: shr rbx, 0x20
    rbx = t108;

    // 0x14296c0da: shr rbx, cl
    rbx = t109;

    // 0x14296c0dd: imul r15, rax
    r15 = t110;

    // 0x14296c0e1: xor rbx, r9
    rbx = t111;

    // 0x14296c0e4: imul rbx, rdx
    rbx = t112;

    // 0x14296c0f2: mov rdx, r10
    rdx = v5281;

    // 0x14296c0f5: xor rdx, rax
    rdx = t113;

    // 0x14296c0f8: imul rdx, rax
    rdx = t114;

    // 0x14296c0fc: mov rcx, rdx
    rcx = v5396;

    // 0x14296c0ff: shr rcx, 0x3c
    rcx = t115;

    // 0x14296c103: mov r9, rdx
    r9 = v5396;

    // 0x14296c106: shr r9, 0x20
    r9 = t116;

    // 0x14296c10a: shr r9, cl
    r9 = t117;

    // 0x14296c10d: xor r9, rdx
    r9 = t118;

    // 0x14296c110: imul r9, rax
    r9 = t119;

    // 0x14296c114: xor r9, rbx
    r9 = t120;

    // 0x14296c121: xor r14, r9
    r14 = t121;

    // 0x14296c12e: mov rdx, r10
    rdx = v5281;

    // 0x14296c131: xor rdx, rax
    rdx = t122;

    // 0x14296c134: imul rdx, rax
    rdx = t123;

    // 0x14296c138: mov rcx, rdx
    rcx = v5463;

    // 0x14296c13b: shr rcx, 0x3c
    rcx = t124;

    // 0x14296c13f: mov r9, rdx
    r9 = v5463;

    // 0x14296c142: shr r9, 0x20
    r9 = t125;

    // 0x14296c146: shr r9, cl
    r9 = t126;

    // 0x14296c149: xor r9, rdx
    r9 = t127;

    // 0x14296c14c: imul r9, rax
    r9 = t128;

    // 0x14296c150: xor r9, rbx
    r9 = t129;

    // 0x14296c15d: xor rcx, r9
    rcx = t130;

    // 0x14296c160: xor r15, rbx
    r15 = t131;

    // 0x14296c171: add rax, r15
    rax = t132;

    // 0x14296c177: or rcx, r14
    rcx = t133;

    // 0x14296c17a: sete r9b
    r9 = t134;

    // 0x14296c188: mov r14, r10
    r14 = v5281;

    // 0x14296c18b: xor r14, rdx
    r14 = t135;

    // 0x14296c18e: imul r14, rdx
    r14 = t136;

    // 0x14296c192: mov rcx, r14
    rcx = v5574;

    // 0x14296c195: shr rcx, 0x3c
    rcx = t137;

    // 0x14296c199: mov r15, r14
    r15 = v5574;

    // 0x14296c19c: shr r15, 0x20
    r15 = t138;

    // 0x14296c1a0: shr r15, cl
    r15 = t139;

    // 0x14296c1a3: xor r15, r14
    r15 = t140;

    // 0x14296c1a6: imul r15, rdx
    r15 = t141;

    // 0x14296c1aa: xor r15, rbx
    r15 = t142;

    // 0x14296c1c4: sete dl
    rdx = t143;

    // 0x14296c1c7: mov r8, rdx
    r8 = v5651;

    // 0x14296c1d4: mov r10, qword ptr [rbp - 0x88]
    r10 = v2951;

    // 0x14296c1db: xor r10, rdx
    r10 = t144;

    // 0x14296c1de: imul r10, rdx
    r10 = t145;

    // 0x14296c1e2: mov rcx, r10
    rcx = v5666;

    // 0x14296c1e5: shr rcx, 0x3c
    rcx = t146;

    // 0x14296c1e9: mov rbx, r10
    rbx = v5666;

    // 0x14296c1ec: shr rbx, 0x20
    rbx = t147;

    // 0x14296c1f0: shr rbx, cl
    rbx = t148;

    // 0x14296c205: and r8d, r9d
    r8 = t149;

    // 0x14296c208: xor rbx, r10
    rbx = t150;

    // 0x14296c20b: imul rbx, rdx
    rbx = t151;

    // 0x14296c20f: xor rbx, qword ptr [rbp - 0x28]
    rbx = t152;

    // 0x14296c217: mov rdi, r13
    rdi = v4799;

    // 0x14296c21a: and edi, r12d
    rdi = t153;

    // 0x14296c220: imul rax, r8
    rax = t154;

    // 0x14296c224: mov r12, r8
    r12 = v5711;

    // 0x14296c22b: mov r11, qword ptr [rbp - 0x70]
    r11 = v3905;

    // 0x14296c23c: sub rdx, rax
    rdx = t155;

    // 0x14296c242: imul rdx, rcx
    rdx = v5787;

    // 0x14296c246: mov r15, rcx
    r15 = v5795;

    // 0x14296c24d: add rdx, rax
    rdx = t156;

    // 0x14296c250: mov rcx, rbx
    rcx = v5729;

    // 0x14296c253: sub rcx, rdx
    rcx = t157;

    // 0x14296c260: add rax, rcx
    rax = t158;

    // 0x14296c263: imul rax, rdi
    rax = t159;

    // 0x14296c267: mov rbx, rdi
    rbx = v5750;

    // 0x14296c26e: add rax, rdx
    rax = t160;

    // 0x14296c27b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3237;

    // 0x14296c286: mov rcx, rdi
    rcx = v5878;

    // 0x14296c28d: mov r8, rdi
    r8 = v5878;

    // 0x14296c2b3: sub rdx, rax
    rdx = t161;

    // 0x14296c2b6: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5938;

    // 0x14296c2bb: mov rdi, r8
    rdi = v5918;

    // 0x14296c2be: sub rdi, rax
    rdi = t162;

    // 0x14296c2c1: sub rdi, rdx
    rdi = t163;

    // 0x14296c2ce: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3622;

    // 0x14296c2d5: xor r10, r9
    r10 = v5968;

    // 0x14296c2dc: mov rcx, r10
    rcx = v5979;

    // 0x14296c2e3: mov r14, r10
    r14 = v5979;

    // 0x14296c2f7: add rcx, rdi
    rcx = t164;

    // 0x14296c30d: lea rdi, [rdx + rcx]
    rdi = v5946;

    // 0x14296c311: add rdi, rax
    rdi = t165;

    // 0x14296c314: mov r9, r14
    r9 = v6029;

    // 0x14296c317: sub r9, rax
    r9 = t166;

    // 0x14296c31a: sub r9, rdx
    r9 = t167;

    // 0x14296c31d: sub r9, rcx
    r9 = v6060;

    // 0x14296c32a: sub rax, rdi
    rax = t168;

    // 0x14296c32d: imul rax, qword ptr [rbp - 0x90]
    rax = v6078;

    // 0x14296c335: sub r9, rax
    r9 = t169;

    // 0x14296c342: add rcx, r9
    rcx = t170;

    // 0x14296c345: add rdi, qword ptr [rbp - 0xc0]
    rdi = t171;

    // 0x14296c34c: add rdi, rax
    rdi = t172;

    // 0x14296c359: add rax, rdi
    rax = t173;

    // 0x14296c364: add rax, rcx
    rax = v6126;

    // 0x14296c375: mov rax, qword ptr [rbp - 0xe8]
    rax = v4215;

    // 0x14296c37c: imul rcx, rax
    rcx = t174;

    // 0x14296c380: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2841;

    // 0x14296c387: sub rax, r8
    rax = t175;

    // 0x14296c38a: imul r12, rax
    r12 = t176;

    // 0x14296c38e: add r8, r12
    r8 = t177;

    // 0x14296c391: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5697;

    // 0x14296c395: sub rdx, r8
    rdx = t178;

    // 0x14296c398: imul rdx, r15
    rdx = v6189;

    // 0x14296c39c: add r12, rdx
    r12 = t179;

    // 0x14296c39f: sub rax, r12
    rax = t180;

    // 0x14296c3a2: sub rcx, r8
    rcx = t181;

    // 0x14296c3b2: sub r9, r8
    r9 = t182;

    // 0x14296c3b5: lea r10, [r8 + rdx]
    r10 = t183;

    // 0x14296c3b9: sub rcx, rdx
    rcx = t184;

    // 0x14296c3bc: sub r9, rdx
    r9 = t185;

    // 0x14296c3bf: imul rcx, rbx
    rcx = t186;

    // 0x14296c3c3: add r10, rcx
    r10 = t187;

    // 0x14296c3c6: sub rax, rcx
    rax = t188;

    // 0x14296c3c9: sub r9, rcx
    r9 = t189;

    // 0x14296c3cc: imul rax, qword ptr [rbp - 0xb0]
    rax = v6272;

    // 0x14296c3d4: add r10, rax
    r10 = t190;

    // 0x14296c3d7: sub r9, rax
    r9 = t191;

    // 0x14296c3e4: add r8, r9
    r8 = t192;

    // 0x14296c3e7: imul r8, qword ptr [rbp - 0xb8]
    r8 = v6310;

    // 0x14296c3ef: add r8, r10
    r8 = t193;

    // 0x14296c3f2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2951;

    // 0x14296c3f9: mov ecx, edi
    rcx = t194;

    // 0x14296c400: and ecx, ebx
    rcx = t195;

    // 0x14296c402: mov eax, edi
    rax = t196;

    // 0x14296c404: and eax, 0xecf2d3
    rax = t197;

    // 0x14296c409: add eax, eax
    rax = t198;

    // 0x14296c40b: lea r13d, [rdi + 0x1ecf2d3]
    r13 = t199;

    // 0x14296c412: and r13d, ebx
    r13 = t200;

    // 0x14296c415: neg eax
    rax = t201;

    // 0x14296c417: add eax, edi
    rax = t202;

    // 0x14296c419: add eax, 0x1ecf2d3
    rax = t203;

    // 0x14296c41e: and eax, ebx
    rax = t204;

    // 0x14296c420: mov rdx, rdi
    rdx = v6330;

    // 0x14296c423: shr rdx, 0x19
    rdx = t205;

    // 0x14296c427: mov r9d, edx
    r9 = t206;

    // 0x14296c42a: and r9d, ebx
    r9 = t207;

    // 0x14296c42d: mov r10, rdi
    r10 = v6330;

    // 0x14296c430: shr r10, 0x18
    r10 = t208;

    // 0x14296c434: and r10d, 0xa7b86b
    r10 = t209;

    // 0x14296c441: seta r11b
    r11 = t210;

    // 0x14296c44f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5260;

    // 0x14296c45d: adc edx, 0x53dc35
    rdx = t211;

    // 0x14296c463: mov ecx, edx
    rcx = t211;

    // 0x14296c465: sub ecx, r10d
    rcx = t212;

    // 0x14296c468: sub ecx, r11d
    rcx = t213;

    // 0x14296c46b: mov r15d, ecx
    r15 = t213;

    // 0x14296c46e: shl rcx, 0x19
    rcx = t214;

    // 0x14296c472: or rcx, rax
    rcx = t215;

    // 0x14296c475: and r15d, ebx
    r15 = t216;

    // 0x14296c478: and edx, ebx
    rdx = t217;

    // 0x14296c47a: mov rsi, rdi
    rsi = v6330;

    // 0x14296c47d: shr rsi, 0x32
    rsi = t218;

    // 0x14296c481: shr rdi, 0x31
    rdi = t219;

    // 0x14296c485: and edi, 0x494
    rdi = t220;

    // 0x14296c490: seta al
    rax = t221;

    // 0x14296c493: add r10d, r11d
    r10 = t222;

    // 0x14296c496: neg r10d
    r10 = t223;

    // 0x14296c4a3: sete r15b
    r15 = t224;

    // 0x14296c4a7: and r15d, r11d
    r15 = t225;

    // 0x14296c4aa: or r15d, eax
    r15 = t226;

    // 0x14296c4ad: or r15d, edi
    r15 = t227;

    // 0x14296c4b3: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2673;

    // 0x14296c4ba: mov rax, qword ptr [rbp - 0x10]
    rax = v6138;

    // 0x14296c4c1: adc si, 0
    rsi = t228;

    // 0x14296c4c9: sub esi, r15d
    rsi = t229;

    // 0x14296c4d6: and rcx, rax
    rcx = t230;

    // 0x14296c4d9: add esi, 0x24a
    rsi = t231;

    // 0x14296c4df: shl rsi, 0x32
    rsi = t232;

    // 0x14296c4e3: or rcx, rsi
    rcx = t233;

    // 0x14296c4f0: and rax, rcx
    rax = t234;

    // 0x14296c4f3: shr rcx, 0x22
    rcx = t235;

    // 0x14296c501: imul rdx, rcx
    rdx = t236;

    // 0x14296c50f: imul r10, rax
    r10 = t237;

    // 0x14296c513: add r10, rdx
    r10 = t238;

    // 0x14296c516: mov rax, qword ptr [rbp - 0x68]
    rax = v4009;

    // 0x14296c523: or rax, qword ptr [rbp - 0x18]
    rax = t239;

    // 0x14296c531: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3905;

    // 0x14296c549: mov r15, qword ptr [rbp - 0x100]
    r15 = v4267;

    // 0x14296c550: lea rcx, [r11 + r15]
    rcx = t240;

    // 0x14296c554: imul rcx, rax
    rcx = t241;

    // 0x14296c558: mov r13, qword ptr [rbp - 0x80]
    r13 = v3927;

    // 0x14296c55c: or rax, r13
    rax = v6785;

    // 0x14296c55f: mov r9, qword ptr [rbp - 0x108]
    r9 = v4228;

    // 0x14296c566: mov rsi, r9
    rsi = v6838;

    // 0x14296c569: sub rsi, r10
    rsi = t242;

    // 0x14296c56c: imul rsi, rax
    rsi = t243;

    // 0x14296c570: add rsi, r10
    rsi = t244;

    // 0x14296c588: and r9, 0xffffffffffffff00
    r9 = t245;

    // 0x14296c593: or r9, rdi
    r9 = t246;

    // 0x14296c5a0: imul rdi, r9
    rdi = t247;

    // 0x14296c5a4: sub r9, rsi
    r9 = t248;

    // 0x14296c5a7: mov r12, qword ptr [rbp - 0x90]
    r12 = v4055;

    // 0x14296c5ae: imul r9, r12
    r9 = v6908;

    // 0x14296c5b2: sub rdi, rsi
    rdi = t249;

    // 0x14296c5b5: add rsi, r9
    rsi = t250;

    // 0x14296c5b8: sub rdi, r9
    rdi = t251;

    // 0x14296c5bb: mov r8, qword ptr [rbp - 0x98]
    r8 = v3978;

    // 0x14296c5c6: add rdi, rsi
    rdi = v6930;

    // 0x14296c5cd: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2792;

    // 0x14296c5d4: mov r9, qword ptr [rbp - 0x110]
    r9 = v4280;

    // 0x14296c5db: sub r9, rsi
    r9 = t252;

    // 0x14296c5de: imul r9, qword ptr [rbp - 0x28]
    r9 = v6975;

    // 0x14296c5ed: imul rdi, rsi
    rdi = t253;

    // 0x14296c5f1: sub rdi, r9
    rdi = t254;

    // 0x14296c5f4: imul rdi, qword ptr [rbp - 0x18]
    rdi = t255;

    // 0x14296c5f9: add rdi, r9
    rdi = t256;

    // 0x14296c5fc: add rsi, rdi
    rsi = t257;

    // 0x14296c5ff: neg rdi
    rdi = t258;

    // 0x14296c602: imul rdi, qword ptr [rbp - 0x118]
    rdi = v7021;

    // 0x14296c60a: add rdi, rsi
    rdi = t259;

    // 0x14296c61b: imul rsi, qword ptr [rbp - 0x120]
    rsi = t260;

    // 0x14296c62d: add rdi, rsi
    rdi = t261;

    // 0x14296c630: imul rdi, qword ptr [rbp - 0x78]
    rdi = t262;

    // 0x14296c646: imul rsi, r15
    rsi = t263;

    // 0x14296c64a: add rsi, r11
    rsi = t264;

    // 0x14296c64d: sub rsi, rcx
    rsi = t265;

    // 0x14296c65a: mov r15, qword ptr [rbp - 0x20]
    r15 = v5697;

    // 0x14296c662: add rdi, r11
    rdi = v6813;

    // 0x14296c665: lea r9, [r11 + r15]
    r9 = v6813;

    // 0x14296c669: sub r9, rcx
    r9 = t266;

    // 0x14296c66c: sub rdi, rcx
    rdi = t267;

    // 0x14296c66f: add rcx, rdx
    rcx = t268;

    // 0x14296c676: sub r9, rsi
    r9 = v7123;

    // 0x14296c679: sub rdi, rsi
    rdi = v7131;

    // 0x14296c67c: add rcx, rsi
    rcx = v7139;

    // 0x14296c67f: imul r9, r12
    r9 = v7151;

    // 0x14296c683: sub rdi, r9
    rdi = t269;

    // 0x14296c686: add rcx, r9
    rcx = t270;

    // 0x14296c693: add rdx, rcx
    rdx = t271;

    // 0x14296c69a: mov r11, r8
    r11 = v6946;

    // 0x14296c69d: add rdx, rdi
    rdx = v7197;

    // 0x14296c6b4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3622;

    // 0x14296c6bb: add rsi, rcx
    rsi = v7232;

    // 0x14296c6be: imul rsi, rax
    rsi = t272;

    // 0x14296c6cc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2911;

    // 0x14296c6d3: imul rax, rdx
    rax = t273;

    // 0x14296c6d7: add rdx, rcx
    rdx = t274;

    // 0x14296c6da: add rax, rcx
    rax = t275;

    // 0x14296c6dd: sub rdx, rsi
    rdx = t276;

    // 0x14296c6e0: sub rax, rsi
    rax = t277;

    // 0x14296c6e3: add rsi, r10
    rsi = t278;

    // 0x14296c6e6: imul rdx, r12
    rdx = v7278;

    // 0x14296c6ea: sub rax, rdx
    rax = t279;

    // 0x14296c6ed: add rsi, rdx
    rsi = t280;

    // 0x14296c6fa: add rcx, rsi
    rcx = t281;

    // 0x14296c701: add rcx, rax
    rcx = v7324;

    // 0x14296c715: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4282;

    // 0x14296c724: add rax, rcx
    rax = v7357;

    // 0x14296c731: mov r10, r12
    r10 = v6916;

    // 0x14296c748: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4295;

    // 0x14296c768: add rsi, rdx
    rsi = v7410;

    // 0x14296c77d: add rax, rdx
    rax = v7436;

    // 0x14296c784: add rax, rsi
    rax = v7426;

    // 0x14296c798: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4308;

    // 0x14296c79f: imul rax, rcx
    rax = t282;

    // 0x14296c7a7: add rax, rcx
    rax = v7477;

    // 0x14296c7b1: mov rax, qword ptr [rbp - 0x148]
    rax = v4187;

    // 0x14296c7bf: mov r8, qword ptr [rbp - 0x140]
    r8 = v4321;

    // 0x14296c7c6: mov rax, r8
    rax = v7519;

    // 0x14296c7e8: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4334;

    // 0x14296c7f7: add rsi, rdx
    rsi = v7536;

    // 0x14296c7fa: add rsi, rcx
    rsi = v7529;

    // 0x14296c7fd: add rax, r8
    rax = v7519;

    // 0x14296c811: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4347;

    // 0x14296c818: sub rsi, r15
    rsi = v7604;

    // 0x14296c81b: mov rcx, rsi
    rcx = v7606;

    // 0x14296c81e: mov r12, qword ptr [rbp - 0x30]
    r12 = v5711;

    // 0x14296c822: imul rcx, r12
    rcx = t283;

    // 0x14296c826: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5638;

    // 0x14296c82a: sub rdi, r15
    rdi = v7622;

    // 0x14296c82d: lea rax, [rcx + r15]
    rax = v7618;

    // 0x14296c831: sub rdi, rcx
    rdi = t284;

    // 0x14296c834: sub rsi, rcx
    rsi = t285;

    // 0x14296c837: mov rcx, rdi
    rcx = v7634;

    // 0x14296c83a: mov r15, qword ptr [rbp - 0x28]
    r15 = v5795;

    // 0x14296c83e: imul rcx, r15
    rcx = v7650;

    // 0x14296c842: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4024;

    // 0x14296c849: mov r9, qword ptr [rbp - 0x18]
    r9 = v5750;

    // 0x14296c84d: or rdx, r9
    rdx = t286;

    // 0x14296c850: sub rsi, rcx
    rsi = t287;

    // 0x14296c853: imul rsi, rdx
    rsi = t288;

    // 0x14296c857: add rax, rcx
    rax = t289;

    // 0x14296c85a: mov rdx, rdi
    rdx = v7634;

    // 0x14296c85d: sub rdx, rcx
    rdx = t290;

    // 0x14296c860: add rax, rsi
    rax = t291;

    // 0x14296c863: sub rdx, rsi
    rdx = t292;

    // 0x14296c866: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v7707;

    // 0x14296c86e: add rdx, rax
    rdx = t293;

    // 0x14296c878: mov r8, qword ptr [rbp - 0x160]
    r8 = v4360;

    // 0x14296c87f: mov rcx, r8
    rcx = v7738;

    // 0x14296c890: mov rax, rcx
    rax = v7742;

    // 0x14296c8a4: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4373;

    // 0x14296c8b3: add rsi, rdx
    rsi = v7751;

    // 0x14296c8b6: add rsi, rdi
    rsi = v7757;

    // 0x14296c8b9: add rax, r8
    rax = v7738;

    // 0x14296c8cd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5519;

    // 0x14296c8d1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5729;

    // 0x14296c8d5: sub rdx, rcx
    rdx = t294;

    // 0x14296c8e2: add rax, rdx
    rax = t295;

    // 0x14296c8e5: imul rax, r9
    rax = t296;

    // 0x14296c8e9: add rax, rcx
    rax = t297;

    // 0x14296c8f6: sub rcx, rax
    rcx = t298;

    // 0x14296c8f9: mov r8, qword ptr [rbp - 0x68]
    r8 = v4009;

    // 0x14296c8fd: imul rcx, r8
    rcx = v7861;

    // 0x14296c901: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5918;

    // 0x14296c905: sub rdx, rax
    rdx = t299;

    // 0x14296c908: sub rdx, rcx
    rdx = t300;

    // 0x14296c90b: mov rsi, rdx
    rsi = v7885;

    // 0x14296c918: add rdx, rsi
    rdx = t301;

    // 0x14296c91f: sub r14, rax
    r14 = t302;

    // 0x14296c922: sub r14, rcx
    r14 = t303;

    // 0x14296c925: sub r14, rdx
    r14 = v7917;

    // 0x14296c932: add rsi, r14
    rsi = t304;

    // 0x14296c935: add rax, qword ptr [rbp - 0xc0]
    rax = t305;

    // 0x14296c93c: add rax, rcx
    rax = t306;

    // 0x14296c93f: add rax, rdx
    rax = v7951;

    // 0x14296c94c: add rcx, rax
    rcx = t307;

    // 0x14296c953: add rcx, rsi
    rcx = v7969;

    // 0x14296c967: imul rax, r12
    rax = t308;

    // 0x14296c975: imul rdx, r12
    rdx = t309;

    // 0x14296c983: add rcx, rdx
    rcx = t310;

    // 0x14296c986: imul rcx, r15
    rcx = v8014;

    // 0x14296c98a: sub rdx, rcx
    rdx = t311;

    // 0x14296c997: add rsi, rdx
    rsi = t312;

    // 0x14296c99a: imul rsi, r9
    rsi = t313;

    // 0x14296c99e: sub rdx, rsi
    rdx = t314;

    // 0x14296c9ab: add rdi, rdx
    rdi = t315;

    // 0x14296c9ae: imul rdi, r8
    rdi = v8058;

    // 0x14296c9b2: sub rdx, rdi
    rdx = t316;

    // 0x14296c9bf: add r8, rdx
    r8 = t317;

    // 0x14296c9c6: sub rdx, r8
    rdx = v8070;

    // 0x14296c9d3: add r9, rdx
    r9 = t318;

    // 0x14296c9d6: imul r9, r10
    r9 = v8102;

    // 0x14296c9da: sub rdx, r9
    rdx = t319;

    // 0x14296c9e7: add r10, rdx
    r10 = t320;

    // 0x14296c9ee: add rax, qword ptr [rbp - 0x60]
    rax = t321;

    // 0x14296c9f2: add rax, rcx
    rax = t322;

    // 0x14296c9f5: add rax, rsi
    rax = t323;

    // 0x14296c9f8: add rax, rdi
    rax = t324;

    // 0x14296c9fb: add rax, r8
    rax = v8160;

    // 0x14296c9fe: add rax, r9
    rax = t325;

    // 0x14296ca01: add rax, r10
    rax = v8176;

    // 0x14296ca0e: add rcx, rax
    rcx = t326;

    // 0x14296ca11: add rcx, qword ptr [rbp - 0x10]
    rcx = t327;

    // 0x14296ca15: mov r12, rbx
    r12 = v6656;

    // 0x14296ca1f: pop rbp
    rbp = v2057;

    // 0x140428691: mov rsp, r12
    rsp = v8210;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6322;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6952;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7033;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7068;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7211;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7336;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7367;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7456;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7487;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7506;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7719;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400842d7: mov rdi, r9
    rdi = v8268;

    // 0x1400842da: mov r12d, r8d
    r12 = t328;

    // 0x1400842dd: mov ebx, ecx
    rbx = t329;

    // 0x1400842df: shl rdi, 0x32
    rdi = t330;

    // 0x1400842e3: or rdi, rdx
    rdi = t331;

    // 0x1400842f0: mov rdx, rdi
    rdx = v8435;

    // 0x1400842f3: imul rdx, rax
    rdx = t332;

    // 0x1400842f7: mov r13, rdx
    r13 = v8446;

    // 0x1400842fa: shr r13, 0x20
    r13 = t333;

    // 0x1400842fe: mov rcx, rdx
    rcx = v8446;

    // 0x140084301: shr rcx, 0x3c
    rcx = t334;

    // 0x140084305: shr r13, cl
    r13 = t335;

    // 0x140084308: xor r13, rdx
    r13 = t336;

    // 0x14008430b: imul r13, rax
    r13 = t337;

    // 0x14008430f: xor r13, rdi
    r13 = t338;

    // 0x14008431c: imul rax, r13
    rax = t339;

    // 0x14008432a: xor rcx, rdi
    rcx = t340;

    // 0x14008432d: xor rcx, rax
    rcx = t341;

    // 0x14008433a: imul rax, r13
    rax = t342;

    // 0x140084345: sub rdx, rax
    rdx = t343;

    // 0x140084348: call rdx
    rsp = 0x7fff001feea8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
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
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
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
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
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
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t386;
    *(uint8_t*)0x7fff001fef3e = t387;
    *(uint8_t*)0x7fff001fef3d = t388;
    *(uint8_t*)0x7fff001fef3c = t389;
    *(uint8_t*)0x7fff001fef3b = t390;
    *(uint8_t*)0x7fff001fef3a = t391;
    *(uint8_t*)0x7fff001fef39 = t392;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t393;
    *(uint8_t*)0x7fff001fef46 = t394;
    *(uint8_t*)0x7fff001fef45 = t395;
    *(uint8_t*)0x7fff001fef44 = t396;
    *(uint8_t*)0x7fff001fef43 = t397;
    *(uint8_t*)0x7fff001fef42 = t398;
    *(uint8_t*)0x7fff001fef41 = t399;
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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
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
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c925e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141924b68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141924b79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14296b82a: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14296b83a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t428;
    *(uint8_t*)0x7fff001fecc6 = t429;
    *(uint8_t*)0x7fff001fecc5 = t430;
    *(uint8_t*)0x7fff001fecc4 = t431;
    *(uint8_t*)0x7fff001fecc3 = t432;
    *(uint8_t*)0x7fff001fecc2 = t433;
    *(uint8_t*)0x7fff001fecc1 = t434;
    *(uint64_t*)0x7fff001fecc0 = v2792;

    // 0x14296b849: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14296b861: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x148850d1185e1982;

    // 0x14296b872: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t435;
    *(uint8_t*)0x7fff001fed96 = t436;
    *(uint8_t*)0x7fff001fed95 = t437;
    *(uint8_t*)0x7fff001fed94 = t438;
    *(uint8_t*)0x7fff001fed93 = t439;
    *(uint8_t*)0x7fff001fed92 = t440;
    *(uint8_t*)0x7fff001fed91 = t441;
    *(uint64_t*)0x7fff001fed90 = v2841;

    // 0x14296b890: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x2;
    *(uint64_t*)0x7fff001fedd8 = v2865;

    // 0x14296b8ac: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t442;
    *(uint8_t*)0x7fff001fed6e = t443;
    *(uint8_t*)0x7fff001fed6d = t444;
    *(uint8_t*)0x7fff001fed6c = t445;
    *(uint8_t*)0x7fff001fed6b = t446;
    *(uint8_t*)0x7fff001fed6a = t447;
    *(uint8_t*)0x7fff001fed69 = t448;
    *(uint64_t*)0x7fff001fed68 = v2911;

    // 0x14296b936: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
    *(uint64_t*)0x7fff001fee20 = v3060;

    // 0x14296b947: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t456;
    *(uint8_t*)0x7fff001fedae = t457;
    *(uint8_t*)0x7fff001fedad = t458;
    *(uint8_t*)0x7fff001fedac = t459;
    *(uint8_t*)0x7fff001fedab = t460;
    *(uint8_t*)0x7fff001fedaa = t461;
    *(uint8_t*)0x7fff001feda9 = t462;
    *(uint64_t*)0x7fff001feda8 = v2951;

    // 0x14296b976: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t463;
    *(uint8_t*)0x7fff001fee0e = t464;
    *(uint8_t*)0x7fff001fee0d = t465;
    *(uint8_t*)0x7fff001fee0c = t466;
    *(uint8_t*)0x7fff001fee0b = t467;
    *(uint8_t*)0x7fff001fee0a = t468;
    *(uint8_t*)0x7fff001fee09 = t469;
    *(uint64_t*)0x7fff001fee08 = v3036;

    // 0x14296b987: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t470;
    *(uint8_t*)0x7fff001fede6 = t471;
    *(uint8_t*)0x7fff001fede5 = t472;
    *(uint8_t*)0x7fff001fede4 = t473;
    *(uint8_t*)0x7fff001fede3 = t474;
    *(uint8_t*)0x7fff001fede2 = t475;
    *(uint8_t*)0x7fff001fede1 = t476;
    *(uint64_t*)0x7fff001fede0 = v3164;

    // 0x14296ba21: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3237;

    // 0x14296ba57: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xe7;
    *(uint8_t*)0x7fff001fed46 = 0x3a;
    *(uint8_t*)0x7fff001fed45 = 0x89;
    *(uint8_t*)0x7fff001fed44 = 0xc4;
    *(uint8_t*)0x7fff001fed43 = 0xf5;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0x84;
    *(uint64_t*)0x7fff001fed40 = v3322;

    // 0x14296baae: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3516;

    // 0x14296bac3: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14296bad9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3578;

    // 0x14296bae9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4b1a3858830d1e4e;

    // 0x14296baf9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7e7dd1bcb0d598e3;

    // 0x14296bb80: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3622;

    // 0x14296bba9: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x65;
    *(uint8_t*)0x7fff001fed5e = 0x6c;
    *(uint8_t*)0x7fff001fed5d = 0x17;
    *(uint8_t*)0x7fff001fed5c = 0xa7;
    *(uint8_t*)0x7fff001fed5b = 0xaf;
    *(uint8_t*)0x7fff001fed5a = 0x24;
    *(uint8_t*)0x7fff001fed59 = 0xea;
    *(uint64_t*)0x7fff001fed58 = v3675;

    // 0x14296bbff: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3608;

    // 0x14296bc09: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3927;

    // 0x14296bc2c: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3531;

    // 0x14296bc33: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3978;

    // 0x14296bc3e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4009;

    // 0x14296bc48: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4024;

    // 0x14296bc55: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0xe;

    // 0x14296bc5d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4055;

    // 0x14296bc6a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4070;

    // 0x14296bc74: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4088;

    // 0x14296bc8f: movzx ecx, al
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x14296bc95: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t479;
    *(uint8_t*)0x7fff001fed16 = t480;
    *(uint8_t*)0x7fff001fed15 = t481;
    *(uint8_t*)0x7fff001fed14 = t482;
    *(uint8_t*)0x7fff001fed13 = t483;
    *(uint8_t*)0x7fff001fed12 = t484;
    *(uint8_t*)0x7fff001fed11 = t485;
    *(uint64_t*)0x7fff001fed10 = v4142;

    // 0x14296bcb7: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14296bcc7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t486;
    *(uint8_t*)0x7fff001fecee = t487;
    *(uint8_t*)0x7fff001feced = t488;
    *(uint8_t*)0x7fff001fecec = t489;
    *(uint8_t*)0x7fff001feceb = t490;
    *(uint8_t*)0x7fff001fecea = t491;
    *(uint8_t*)0x7fff001fece9 = t492;
    *(uint64_t*)0x7fff001fece8 = v4187;

    // 0x14296bcd2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xf9;
    *(uint8_t*)0x7fff001fed76 = 0xdd;
    *(uint8_t*)0x7fff001fed75 = 0x2;
    *(uint8_t*)0x7fff001fed74 = 0xcc;
    *(uint8_t*)0x7fff001fed73 = 0x4e;
    *(uint8_t*)0x7fff001fed72 = 0xb3;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v4202;

    // 0x14296bcde: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t493;
    *(uint8_t*)0x7fff001fed4e = t494;
    *(uint8_t*)0x7fff001fed4d = t495;
    *(uint8_t*)0x7fff001fed4c = t496;
    *(uint8_t*)0x7fff001fed4b = t497;
    *(uint8_t*)0x7fff001fed4a = t498;
    *(uint8_t*)0x7fff001fed49 = t499;
    *(uint64_t*)0x7fff001fed48 = v4215;

    // 0x14296bcea: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t500;
    *(uint8_t*)0x7fff001fed2e = t501;
    *(uint8_t*)0x7fff001fed2d = t502;
    *(uint8_t*)0x7fff001fed2c = t503;
    *(uint8_t*)0x7fff001fed2b = t504;
    *(uint8_t*)0x7fff001fed2a = t505;
    *(uint8_t*)0x7fff001fed29 = t506;
    *(uint64_t*)0x7fff001fed28 = v4228;

    // 0x14296bcf9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t507;
    *(uint8_t*)0x7fff001fedbe = t508;
    *(uint8_t*)0x7fff001fedbd = t509;
    *(uint8_t*)0x7fff001fedbc = t510;
    *(uint8_t*)0x7fff001fedbb = t511;
    *(uint8_t*)0x7fff001fedba = t512;
    *(uint8_t*)0x7fff001fedb9 = t513;
    *(uint64_t*)0x7fff001fedb8 = v4241;

    // 0x14296bd05: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v4254;

    // 0x14296bd11: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t514;
    *(uint8_t*)0x7fff001fed36 = t515;
    *(uint8_t*)0x7fff001fed35 = t516;
    *(uint8_t*)0x7fff001fed34 = t517;
    *(uint8_t*)0x7fff001fed33 = t518;
    *(uint8_t*)0x7fff001fed32 = t519;
    *(uint8_t*)0x7fff001fed31 = t520;
    *(uint64_t*)0x7fff001fed30 = v4267;

    // 0x14296bd28: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4282;

    // 0x14296bd37: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4295;

    // 0x14296bd46: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t521;
    *(uint8_t*)0x7fff001fecfe = t522;
    *(uint8_t*)0x7fff001fecfd = t523;
    *(uint8_t*)0x7fff001fecfc = t524;
    *(uint8_t*)0x7fff001fecfb = t525;
    *(uint8_t*)0x7fff001fecfa = t526;
    *(uint8_t*)0x7fff001fecf9 = t527;
    *(uint64_t*)0x7fff001fecf8 = v4308;

    // 0x14296bd55: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4321;

    // 0x14296bd64: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4334;

    // 0x14296bd73: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t528;
    *(uint8_t*)0x7fff001fecde = t529;
    *(uint8_t*)0x7fff001fecdd = t530;
    *(uint8_t*)0x7fff001fecdc = t531;
    *(uint8_t*)0x7fff001fecdb = t532;
    *(uint8_t*)0x7fff001fecda = t533;
    *(uint8_t*)0x7fff001fecd9 = t534;
    *(uint64_t*)0x7fff001fecd8 = v4347;

    // 0x14296bd82: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4360;

    // 0x14296bd91: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4373;

    // 0x14296bdaa: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff02f = t535;
    *(uint8_t*)0x7fff001ff02e = t536;
    *(uint8_t*)0x7fff001ff02d = t537;
    *(uint8_t*)0x7fff001ff02c = t538;
    *(uint8_t*)0x7fff001ff02b = t539;
    *(uint8_t*)0x7fff001ff02a = t540;
    *(uint8_t*)0x7fff001ff029 = t541;
    *(uint64_t*)0x7fff001ff028 = v4386;

    // 0x14296bdf7: mov eax, edx
    *(bytes<0>*)<sym> = t542;

    // 0x14296bdf9: and eax, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x14296bdfc: lea r8d, [rdx + 8]
    *(bytes<0>*)<sym> = t544;

    // 0x14296be00: and r8d, r11d
    *(bytes<0>*)<sym> = t545;

    // 0x14296be06: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t546;
    *(uint8_t*)0x7fff001fed26 = t547;
    *(uint8_t*)0x7fff001fed25 = t548;
    *(uint8_t*)0x7fff001fed24 = t549;
    *(uint8_t*)0x7fff001fed23 = t550;
    *(uint8_t*)0x7fff001fed22 = t551;
    *(uint8_t*)0x7fff001fed21 = t552;
    *(uint64_t*)0x7fff001fed20 = v4280;

    // 0x14296be11: mov r9d, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x14296be14: and r9d, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x14296be17: cmp r8d, eax
    *(bytes<0>*)<sym> = t555;

    // 0x14296be1a: adc ecx, 0
    *(bytes<0>*)<sym> = t556;

    // 0x14296be1d: mov qword ptr [rsi + r15], rdi
    *(uint8_t*)0x7fff001ff027 = t557;
    *(uint8_t*)0x7fff001ff026 = t558;
    *(uint8_t*)0x7fff001ff025 = t559;
    *(uint8_t*)0x7fff001ff024 = t560;
    *(uint8_t*)0x7fff001ff023 = t561;
    *(uint8_t*)0x7fff001ff022 = t562;
    *(uint8_t*)0x7fff001ff021 = t563;
    *(uint64_t*)0x7fff001ff020 = v4453;

    // 0x14296be2a: and eax, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x14296be34: cmp eax, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x14296be3b: movzx eax, si
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x14296be6c: and edi, eax
    *(bytes<0>*)<sym> = t568;

    // 0x14296be82: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4b1a3858830d1e4d;

    // 0x14296be96: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7e7dd1bcb0d598e4;

    // 0x14296c02b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xa8;
    *(uint8_t*)0x7fff001fedc6 = 0x8f;
    *(uint8_t*)0x7fff001fedc5 = 0xe3;
    *(uint8_t*)0x7fff001fedc4 = 0xc;
    *(uint8_t*)0x7fff001fedc3 = 0x61;
    *(uint8_t*)0x7fff001fedc2 = 0xad;
    *(uint8_t*)0x7fff001fedc1 = 0xe6;
    *(uint64_t*)0x7fff001fedc0 = v3905;

    // 0x14296c082: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x8;
    *(uint8_t*)0x7fff001fed51 = 0x42;
    *(uint64_t*)0x7fff001fed50 = v5260;

    // 0x14296c163: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t569;
    *(uint8_t*)0x7fff001fede6 = t570;
    *(uint8_t*)0x7fff001fede5 = t571;
    *(uint8_t*)0x7fff001fede4 = t572;
    *(uint8_t*)0x7fff001fede3 = t573;
    *(uint8_t*)0x7fff001fede2 = t574;
    *(uint8_t*)0x7fff001fede1 = t575;
    *(uint64_t*)0x7fff001fede0 = v5519;

    // 0x14296c1b9: cmp r15, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x14296c1c0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5638;

    // 0x14296c201: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5697;

    // 0x14296c205: and r8d, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x14296c213: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t578;
    *(uint8_t*)0x7fff001fedf6 = t579;
    *(uint8_t*)0x7fff001fedf5 = t580;
    *(uint8_t*)0x7fff001fedf4 = t581;
    *(uint8_t*)0x7fff001fedf3 = t582;
    *(uint8_t*)0x7fff001fedf2 = t583;
    *(uint8_t*)0x7fff001fedf1 = t584;
    *(uint64_t*)0x7fff001fedf0 = v5729;

    // 0x14296c21a: and edi, r12d
    *(bytes<0>*)<sym> = t585;

    // 0x14296c227: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t586;
    *(uint8_t*)0x7fff001fee06 = t587;
    *(uint8_t*)0x7fff001fee05 = t588;
    *(uint8_t*)0x7fff001fee04 = t589;
    *(uint8_t*)0x7fff001fee03 = t590;
    *(uint8_t*)0x7fff001fee02 = t591;
    *(uint8_t*)0x7fff001fee01 = t592;
    *(uint64_t*)0x7fff001fee00 = v5711;

    // 0x14296c249: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5795;

    // 0x14296c26a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t593;
    *(uint8_t*)0x7fff001fee1e = t594;
    *(uint8_t*)0x7fff001fee1d = t595;
    *(uint8_t*)0x7fff001fee1c = t596;
    *(uint8_t*)0x7fff001fee1b = t597;
    *(uint8_t*)0x7fff001fee1a = t598;
    *(uint8_t*)0x7fff001fee19 = t599;
    *(uint64_t*)0x7fff001fee18 = v5750;

    // 0x14296c2a5: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xe;
    *(uint8_t*)0x7fff001fedee = 0x7a;
    *(uint8_t*)0x7fff001feded = 0x81;
    *(uint8_t*)0x7fff001fedec = 0x57;
    *(uint8_t*)0x7fff001fedeb = 0x4;
    *(uint8_t*)0x7fff001fedea = 0xdc;
    *(uint8_t*)0x7fff001fede9 = 0x7e;
    *(uint64_t*)0x7fff001fede8 = v5918;

    // 0x14296c367: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v6138;

    // 0x14296c3f9: mov ecx, edi
    *(bytes<0>*)<sym> = t607;

    // 0x14296c400: and ecx, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x14296c402: mov eax, edi
    *(bytes<0>*)<sym> = t607;

    // 0x14296c404: and eax, 0xecf2d3
    *(bytes<0>*)<sym> = t609;

    // 0x14296c409: add eax, eax
    *(bytes<0>*)<sym> = t610;

    // 0x14296c40b: lea r13d, [rdi + 0x1ecf2d3]
    *(bytes<0>*)<sym> = t611;

    // 0x14296c412: and r13d, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x14296c415: neg eax
    *(bytes<0>*)<sym> = t613;

    // 0x14296c417: add eax, edi
    *(bytes<0>*)<sym> = t614;

    // 0x14296c419: add eax, 0x1ecf2d3
    *(bytes<0>*)<sym> = t615;

    // 0x14296c41e: and eax, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x14296c427: mov r9d, edx
    *(bytes<0>*)<sym> = t617;

    // 0x14296c42a: and r9d, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x14296c434: and r10d, 0xa7b86b
    *(bytes<0>*)<sym> = t619;

    // 0x14296c43e: cmp eax, r13d
    *(bytes<0>*)<sym> = t620;

    // 0x14296c456: mov qword ptr [r15 + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v6467;

    // 0x14296c45a: cmp r13d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x14296c45d: adc edx, 0x53dc35
    *(bytes<0>*)<sym> = t622;

    // 0x14296c465: sub ecx, r10d
    *(bytes<0>*)<sym> = t623;

    // 0x14296c468: sub ecx, r11d
    *(bytes<0>*)<sym> = t624;

    // 0x14296c475: and r15d, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x14296c478: and edx, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x14296c485: and edi, 0x494
    *(bytes<0>*)<sym> = t627;

    // 0x14296c48d: cmp r15d, edx
    *(bytes<0>*)<sym> = t628;

    // 0x14296c493: add r10d, r11d
    *(bytes<0>*)<sym> = t629;

    // 0x14296c496: neg r10d
    *(bytes<0>*)<sym> = t630;

    // 0x14296c49c: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t631;

    // 0x14296c4a7: and r15d, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x14296c4aa: or r15d, eax
    *(bytes<0>*)<sym> = t633;

    // 0x14296c4ad: or r15d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x14296c4b0: cmp edx, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x14296c4be: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t636;
    *(uint8_t*)0x7fff001fee46 = t637;
    *(uint8_t*)0x7fff001fee45 = t638;
    *(uint8_t*)0x7fff001fee44 = t639;
    *(uint8_t*)0x7fff001fee43 = t640;
    *(uint8_t*)0x7fff001fee42 = t641;
    *(uint8_t*)0x7fff001fee41 = t642;
    *(uint64_t*)0x7fff001fee40 = v6658;

    // 0x14296c4c5: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t643;
    *(uint8_t*)0x7fff001fee4e = t644;
    *(uint8_t*)0x7fff001fee4d = t645;
    *(uint8_t*)0x7fff001fee4c = t646;
    *(uint8_t*)0x7fff001fee4b = t647;
    *(uint8_t*)0x7fff001fee4a = t648;
    *(uint8_t*)0x7fff001fee49 = t649;
    *(uint64_t*)0x7fff001fee48 = v6322;

    // 0x14296c4c9: sub esi, r15d
    *(bytes<0>*)<sym> = t650;

    // 0x14296c4d9: add esi, 0x24a
    *(bytes<0>*)<sym> = t651;

    // 0x14296c5c9: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t652;
    *(uint8_t*)0x7fff001fee76 = t653;
    *(uint8_t*)0x7fff001fee75 = t654;
    *(uint8_t*)0x7fff001fee74 = t655;
    *(uint8_t*)0x7fff001fee73 = t656;
    *(uint8_t*)0x7fff001fee72 = t657;
    *(uint8_t*)0x7fff001fee71 = t658;
    *(uint64_t*)0x7fff001fee70 = v6952;

    // 0x14296c60d: mov qword ptr [rbx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t659;
    *(uint8_t*)0x7fff001fee96 = t660;
    *(uint8_t*)0x7fff001fee95 = t661;
    *(uint8_t*)0x7fff001fee94 = t662;
    *(uint8_t*)0x7fff001fee93 = t663;
    *(uint8_t*)0x7fff001fee92 = t664;
    *(uint8_t*)0x7fff001fee91 = t665;
    *(uint64_t*)0x7fff001fee90 = v7033;

    // 0x14296c635: mov qword ptr [rbx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t666;
    *(uint8_t*)0x7fff001feece = t667;
    *(uint8_t*)0x7fff001feecd = t668;
    *(uint8_t*)0x7fff001feecc = t669;
    *(uint8_t*)0x7fff001feecb = t670;
    *(uint8_t*)0x7fff001feeca = t671;
    *(uint8_t*)0x7fff001feec9 = t672;
    *(uint64_t*)0x7fff001feec8 = v7068;

    // 0x14296c6a0: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t673;
    *(uint8_t*)0x7fff001fef2e = t674;
    *(uint8_t*)0x7fff001fef2d = t675;
    *(uint8_t*)0x7fff001fef2c = t676;
    *(uint8_t*)0x7fff001fef2b = t677;
    *(uint8_t*)0x7fff001fef2a = t678;
    *(uint8_t*)0x7fff001fef29 = t679;
    *(uint64_t*)0x7fff001fef28 = v7211;

    // 0x14296c704: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t680;
    *(uint8_t*)0x7fff001fef36 = t681;
    *(uint8_t*)0x7fff001fef35 = t682;
    *(uint8_t*)0x7fff001fef34 = t683;
    *(uint8_t*)0x7fff001fef33 = t684;
    *(uint8_t*)0x7fff001fef32 = t685;
    *(uint8_t*)0x7fff001fef31 = t686;
    *(uint64_t*)0x7fff001fef30 = v7336;

    // 0x14296c727: mov qword ptr [rbx + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7367;

    // 0x14296c787: mov qword ptr [rbx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7456;

    // 0x14296c7aa: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t687;
    *(uint8_t*)0x7fff001fef96 = t688;
    *(uint8_t*)0x7fff001fef95 = t689;
    *(uint8_t*)0x7fff001fef94 = t690;
    *(uint8_t*)0x7fff001fef93 = t691;
    *(uint8_t*)0x7fff001fef92 = t692;
    *(uint8_t*)0x7fff001fef91 = t693;
    *(uint64_t*)0x7fff001fef90 = v7487;

    // 0x14296c7b8: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t694;
    *(uint8_t*)0x7fff001fef9e = t695;
    *(uint8_t*)0x7fff001fef9d = t696;
    *(uint8_t*)0x7fff001fef9c = t697;
    *(uint8_t*)0x7fff001fef9b = t698;
    *(uint8_t*)0x7fff001fef9a = t699;
    *(uint8_t*)0x7fff001fef99 = t700;
    *(uint64_t*)0x7fff001fef98 = v7506;

    // 0x14296c803: mov qword ptr [rbx + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7574;

    // 0x14296c80a: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7566;

    // 0x14296c871: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t701;
    *(uint8_t*)0x7fff001fefb6 = t702;
    *(uint8_t*)0x7fff001fefb5 = t703;
    *(uint8_t*)0x7fff001fefb4 = t704;
    *(uint8_t*)0x7fff001fefb3 = t705;
    *(uint8_t*)0x7fff001fefb2 = t706;
    *(uint8_t*)0x7fff001fefb1 = t707;
    *(uint64_t*)0x7fff001fefb0 = v7719;

    // 0x14296c8bf: mov qword ptr [rbx + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v7795;

    // 0x14296c8c6: mov qword ptr [rbx + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7787;

    // 0x14296c956: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t708;
    *(uint8_t*)0x7fff001fefde = t709;
    *(uint8_t*)0x7fff001fefdd = t710;
    *(uint8_t*)0x7fff001fefdc = t711;
    *(uint8_t*)0x7fff001fefdb = t712;
    *(uint8_t*)0x7fff001fefda = t713;
    *(uint8_t*)0x7fff001fefd9 = t714;
    *(uint64_t*)0x7fff001fefd8 = v7981;

    // 0x140428694: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x140428699;

    // 0x1404286a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1404286a5;

    // 0x1400842c4: push r15
    *(uint8_t*)0x7fff001feff7 = t715;
    *(uint8_t*)0x7fff001feff6 = t716;
    *(uint8_t*)0x7fff001feff5 = t717;
    *(uint8_t*)0x7fff001feff4 = t718;
    *(uint8_t*)0x7fff001feff3 = t719;
    *(uint8_t*)0x7fff001feff2 = t720;
    *(uint8_t*)0x7fff001feff1 = t721;
    *(uint64_t*)0x7fff001feff0 = v8274;

    // 0x1400842c6: push r14
    *(uint8_t*)0x7fff001fefef = t722;
    *(uint8_t*)0x7fff001fefee = t723;
    *(uint8_t*)0x7fff001fefed = t724;
    *(uint8_t*)0x7fff001fefec = t725;
    *(uint8_t*)0x7fff001fefeb = t726;
    *(uint8_t*)0x7fff001fefea = t727;
    *(uint8_t*)0x7fff001fefe9 = t728;
    *(uint64_t*)0x7fff001fefe8 = v8250;

    // 0x1400842c8: push r13
    *(uint8_t*)0x7fff001fefe7 = t729;
    *(uint8_t*)0x7fff001fefe6 = t730;
    *(uint8_t*)0x7fff001fefe5 = t731;
    *(uint8_t*)0x7fff001fefe4 = t732;
    *(uint8_t*)0x7fff001fefe3 = t733;
    *(uint8_t*)0x7fff001fefe2 = t734;
    *(uint8_t*)0x7fff001fefe1 = t735;
    *(uint64_t*)0x7fff001fefe0 = v8272;

    // 0x1400842ca: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8248;

    // 0x1400842cc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t736;
    *(uint8_t*)0x7fff001fefd6 = t737;
    *(uint8_t*)0x7fff001fefd5 = t738;
    *(uint8_t*)0x7fff001fefd4 = t739;
    *(uint8_t*)0x7fff001fefd3 = t740;
    *(uint8_t*)0x7fff001fefd2 = t741;
    *(uint8_t*)0x7fff001fefd1 = t742;
    *(uint64_t*)0x7fff001fefd0 = v8258;

    // 0x1400842cd: push rdi
    *(uint8_t*)0x7fff001fefcf = t743;
    *(uint8_t*)0x7fff001fefce = t744;
    *(uint8_t*)0x7fff001fefcd = t745;
    *(uint8_t*)0x7fff001fefcc = t746;
    *(uint8_t*)0x7fff001fefcb = t747;
    *(uint8_t*)0x7fff001fefca = t748;
    *(uint8_t*)0x7fff001fefc9 = t749;
    *(uint64_t*)0x7fff001fefc8 = v8290;

    // 0x1400842ce: push rbp
    *(uint8_t*)0x7fff001fefc7 = t750;
    *(uint8_t*)0x7fff001fefc6 = t751;
    *(uint8_t*)0x7fff001fefc5 = t752;
    *(uint8_t*)0x7fff001fefc4 = t753;
    *(uint8_t*)0x7fff001fefc3 = t754;
    *(uint8_t*)0x7fff001fefc2 = t755;
    *(uint8_t*)0x7fff001fefc1 = t756;
    *(uint64_t*)0x7fff001fefc0 = v8280;

    // 0x1400842cf: push rbx
    *(uint8_t*)0x7fff001fefbf = t757;
    *(uint8_t*)0x7fff001fefbe = t758;
    *(uint8_t*)0x7fff001fefbd = t759;
    *(uint8_t*)0x7fff001fefbc = t760;
    *(uint8_t*)0x7fff001fefbb = t761;
    *(uint8_t*)0x7fff001fefba = t762;
    *(uint8_t*)0x7fff001fefb9 = t763;
    *(uint64_t*)0x7fff001fefb8 = v8288;

    // 0x1400842da: mov r12d, r8d
    *(bytes<0>*)<sym> = t764;

    // 0x1400842dd: mov ebx, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x140084348: call rdx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0x8;
    *(uint8_t*)0x7fff001feea9 = 0x43;
    *(uint64_t*)0x7fff001feea8 = 0x14008434a;

    // 0x3dc68ce82f68ce59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x3dc68ce82f68ce5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x3dc68ce82f68ce5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x3dc68ce82f68ce5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x3dc68ce82f68ce61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x3dc68ce82f68ce63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x3dc68ce82f68ce65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x3dc68ce82f68ce67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x3dc68ce82f68ce69: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x3dc68ce82f68ce6b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x3dc68ce82f68ce6d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x3dc68ce82f68ce6f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x3dc68ce82f68ce71: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x3dc68ce82f68ce73: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x3dc68ce82f68ce75: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x3dc68ce82f68ce77: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x3dc68ce82f68ce79: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x3dc68ce82f68ce7b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x3dc68ce82f68ce7d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x3dc68ce82f68ce7f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x3dc68ce82f68ce81: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x3dc68ce82f68ce83: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x3dc68ce82f68ce85: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x3dc68ce82f68ce87: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x3dc68ce82f68ce89: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x3dc68ce82f68ce8b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x3dc68ce82f68ce8d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x3dc68ce82f68ce8f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x3dc68ce82f68ce91: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x3dc68ce82f68ce93: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x3dc68ce82f68ce95: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x3dc68ce82f68ce97: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x3dc68ce82f68ce99: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x3dc68ce82f68ce9b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x3dc68ce82f68ce9d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x3dc68ce82f68ce9f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x3dc68ce82f68cea1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x3dc68ce82f68cea3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x3dc68ce82f68cea5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x3dc68ce82f68cea7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x3dc68ce82f68cea9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x3dc68ce82f68ceab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x3dc68ce82f68cead: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;
```
