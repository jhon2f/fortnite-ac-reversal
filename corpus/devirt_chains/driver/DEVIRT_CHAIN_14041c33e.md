# Devirtualized pseudocode — chain driver_14041c33e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c33e` |
| seed | `0x586a8379113109f1` |
| insns_emulated | `3772` |
| expected_insns | `1112` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6b2c83839358ec49` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1057 |
| raw mem_writes | 6339 |
| stmts after lifting | 2284 |
| constant-only writes before fold | 1286 |
| constant-only writes after fold  | 1286 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 708 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x6b2c83839358d7fd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6b2c83839358ec4b
```

## CSE common sub-expressions

```
    t1 = (v4945 ^ v4941)
    t2 = (v4947 * v4941)
    t3 = (v4958 >> 0x3c)
    t4 = (v4967 >> 0x20)
    t5 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
    t6 = (v4985 ^ v4983)
    t7 = (v4989 * v4983)
    t8 = (v5000 >> 0x3c)
    t9 = (v5009 >> 0x20)
   t10 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t11 = (v4976 ^ v4954)
   t12 = (v5025 * v4941)
   t13 = (v5018 ^ v4996)
   t14 = (v5036 * v4983)
   t15 = (v5049 ^ v5047)
   t16 = (v5051 * v5047)
   t17 = (v5062 >> 0x3c)
   t18 = (v5071 >> 0x20)
   t19 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
   t20 = (v5080 ^ v5058)
   t21 = (v5087 * v5047)
   t22 = (v5094 ^ v5043)
   t23 = (v5107 ^ v5105)
   t24 = (v5109 * v5105)
   t25 = (v5120 >> 0x3c)
   t26 = (v5129 >> 0x20)
   t27 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
   t28 = (v5145 ^ v5098)
   t29 = (v5138 ^ v5116)
   t30 = (v5154 * v5105)
   t31 = (v5161 ^ v5043)
   t32 = (v5172 ^ v5165)
   t33 = (v5032 ^ v5043)
   t34 = (v5199 + v5181)
   t35 = (v5174 | v5147)
   t36 = concat(0x0, ((v5221 == 1) ? 0x1 : 0x0))
   t37 = (v5227 ^ v5225)
   t38 = (v5229 * v5225)
   t39 = (v5240 >> 0x3c)
   t40 = (v5249 >> 0x20)
   t41 = (v5251 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t42 = (v5258 ^ v5236)
   t43 = (v5265 * v5225)
   t44 = (v5272 ^ v5043)
   t45 = concat(0x0, ((v5298 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5342)
   t47 = (v5201 * v5343)
   t48 = (v5405 - v5392)
   t49 = (v5379 - v5432)
   t50 = (v5452 ^ v5448)
   t51 = (v5454 * v5448)
   t52 = (v5465 >> 0x3c)
   t53 = (v5474 >> 0x20)
   t54 = (v5476 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
   t55 = (v5490 + v5440)
   t56 = (v5483 ^ v5461)
   t57 = (v5500 * v5448)
   t58 = (v5513 ^ v5511)
   t59 = (v5517 * v5511)
   t60 = (v5528 >> 0x3c)
   t61 = (v5537 >> 0x20)
   t62 = (v5539 >> (zext<64>(extract<7:0>(v5530)) & 0x3f))
   t63 = (v5546 ^ v5524)
   t64 = (v5553 * v5511)
   t65 = (v5560 ^ v5507)
   t66 = (v5571 ^ v5564)
   t67 = (v5450 ^ v5580)
   t68 = (v5582 * v5580)
   t69 = (v5593 >> 0x3c)
   t70 = (v5602 >> 0x20)
   t71 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
   t72 = (v5611 ^ v5589)
   t73 = (v5618 * v5580)
   t74 = (v5625 ^ v5507)
   t75 = (v5638 ^ v5636)
   t76 = (v5642 * v5636)
   t77 = (v5653 >> 0x3c)
   t78 = (v5662 >> 0x20)
   t79 = (v5664 >> (zext<64>(extract<7:0>(v5655)) & 0x3f))
   t80 = (v5678 ^ v5629)
   t81 = (v5680 | v5573)
   t82 = (v5671 ^ v5649)
   t83 = (v5694 * v5636)
   t84 = (v5701 ^ v5507)
   t85 = (v5712 ^ v5705)
   t86 = (v5714 | v5687)
   t87 = concat(0x0, ((v5759 == 1) ? 0x1 : 0x0))
   t88 = (v5765 ^ v5763)
   t89 = (v5767 * v5763)
   t90 = (v5778 >> 0x3c)
   t91 = (v5787 >> 0x20)
   t92 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
   t93 = (v5796 ^ v5774)
   t94 = (v5821 * v5763)
   t95 = (v5828 ^ v5507)
   t96 = (v5832 - v5839)
   t97 = (v5855 + v5847)
   t98 = (v6082 - v6080)
   t99 = (v6281 - v5839)
  t100 = (v6347 + v6299)
  t101 = (v6377 - v5839)
  t102 = (v6444 + v6436)
  t103 = (v6080 + v2792)
  t104 = (v6478 + v6470)
  t105 = (v6526 - v6528)
  t106 = (v6538 * v6530)
  t107 = (v6544 - v6528)
  t108 = (v6528 + v6540)
  t109 = (v6546 - v6540)
  t110 = (v6530 - v6540)
  t111 = (v6757 - v6524)
  t112 = (v6840 + v6767)
  t113 = (v7129 * v5343)
  t114 = (v7137 - v7131)
  t115 = (v7119 + v7159)
  t116 = (v7254 - v7159)
  t117 = (v7250 - v7186)
  t118 = (v7321 - v7328)
  t119 = (v7338 + v7330)
  t120 = (v7359 - v7369)
  t121 = (v7385 + v7377)
  t122 = (v7435 & v7437)
  t123 = (v7439 + v7439)
  t124 = (v7437 + v7454)
  t125 = (v7456 - v7446)
  t126 = (v7458 & v6967)
  t127 = (v7475 >> 0x29)
  t128 = (v7437 >> 0x28)
  t129 = zext<?>(v7491)
  t130 = zext<?>(v7507)
  t131 = (v7460 & v6967)
  t132 = zext<?>(v7531)
  t133 = zext<?>(v7540)
  t134 = (v7541 << 0x29)
  t135 = (v7549 | v7516)
  t136 = (v7572 - v7556)
  t137 = zext<?>(v7612)
  t138 = zext<?>(v7615)
  t139 = zext<?>(v7623)
  t140 = zext<?>(v7626)
  t141 = zext<?>(v7634)
  t142 = zext<?>(v7643)
  t143 = zext<?>(v7646)
  t144 = zext<?>(v7654)
  t145 = zext<?>(v7663)
  t146 = zext<?>(v7666)
  t147 = zext<?>(v7675)
  t148 = (v7683 >> 0x1f)
  t149 = zext<?>(v7692)
  t150 = zext<?>(v7695)
  t151 = (v7703 >> 0x1e)
  t152 = zext<?>(v7712)
  t153 = concat(0x0, (((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v7762)
  t155 = zext<?>(v7773)
  t156 = zext<?>(v7782)
  t157 = (v7783 << 0x1f)
  t158 = (v7676 | v7793)
  t159 = zext<?>(v7807)
  t160 = zext<?>(v7815)
  t161 = (v7825 >> 0x3e)
  t162 = (v7823 >> 0x3d)
  t163 = concat(extract<63:8>(v7834), (extract<7:0>(v7834) & 0x2))
  t164 = zext<?>(v7848)
  t165 = zext<?>(v7857)
  t166 = concat(extract<63:8>(v7858), ((v7871 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) & ((v7871 == 1) ? 0x1 : 0x0)))
  t168 = concat(extract<63:8>(v7858), (((~(v7884) & ~(v7888)) == 1) ? 0x1 : 0x0))
  t169 = concat(extract<63:8>(v7858), ((((~(v7884) & ~(v7888)) == 1) ? 0x1 : 0x0) | ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) & ((v7871 == 1) ? 0x1 : 0x0))))
  t170 = concat(extract<63:8>(v7858), (((((~(v7884) & ~(v7888)) == 1) ? 0x1 : 0x0) | ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) & ((v7871 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7834) & 0x2)))
  t171 = concat(extract<63:8>(v7827), (extract<7:0>(v7827) + zext<?>(v7908)))
  t172 = (v7800 & v7998)
  t173 = concat(extract<63:8>(v7827), ((extract<7:0>(v7827) + zext<?>(v7908)) - (((((~(v7884) & ~(v7888)) == 1) ? 0x1 : 0x0) | ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) & ((v7871 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7834) & 0x2))))
  t174 = concat(extract<63:8>(v7827), (((extract<7:0>(v7827) + zext<?>(v7908)) - (((((~(v7884) & ~(v7888)) == 1) ? 0x1 : 0x0) | ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) & ((v7871 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7834) & 0x2))) + 0x1))
  t175 = zext<?>(v8023)
  t176 = (v8024 << 0x3e)
  t177 = (v8000 - v7556)
  t178 = (v8033 + v8026)
  t179 = (v8049 + v7556)
  t180 = (v8041 - v8049)
  t181 = (v8063 - v8061)
  t182 = (v8120 - v8118)
  t183 = (v8130 + v8122)
  t184 = (v8154 - v8146)
  t185 = (v8164 + v8156)
  t186 = (v8180 - v8146)
  t187 = (v8200 + v8198)
  t188 = (v8146 + v2792)
  t189 = (v8232 + v8224)
  t190 = (v8261 * v8263)
  t191 = (v8269 * v8263)
  t192 = (v8275 + v8271)
  t193 = (v8289 + v8297)
  t194 = (v8313 + v8305)
  t195 = (v8335 + v8327)
  t196 = (v8357 + v8349)
  t197 = (v8371 + v8297)
  t198 = (v8265 + v2997)
  t199 = (v8447 + v8439)
  t200 = (v8449 + v7916)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2805)
  t286 = extract<55:48>(v2805)
  t287 = extract<47:40>(v2805)
  t288 = extract<39:32>(v2805)
  t289 = extract<31:24>(v2805)
  t290 = extract<23:16>(v2805)
  t291 = extract<15:8>(v2805)
  t292 = extract<63:56>(v2984)
  t293 = extract<55:48>(v2984)
  t294 = extract<47:40>(v2984)
  t295 = extract<39:32>(v2984)
  t296 = extract<31:24>(v2984)
  t297 = extract<23:16>(v2984)
  t298 = extract<15:8>(v2984)
  t299 = extract<63:56>(v3012)
  t300 = extract<55:48>(v3012)
  t301 = extract<47:40>(v3012)
  t302 = extract<39:32>(v3012)
  t303 = extract<31:24>(v3012)
  t304 = extract<23:16>(v3012)
  t305 = extract<15:8>(v3012)
  t306 = extract<63:56>(v3025)
  t307 = extract<55:48>(v3025)
  t308 = extract<47:40>(v3025)
  t309 = extract<39:32>(v3025)
  t310 = extract<31:24>(v3025)
  t311 = extract<23:16>(v3025)
  t312 = extract<15:8>(v3025)
  t313 = extract<63:56>(v3038)
  t314 = extract<55:48>(v3038)
  t315 = extract<47:40>(v3038)
  t316 = extract<39:32>(v3038)
  t317 = extract<31:24>(v3038)
  t318 = extract<23:16>(v3038)
  t319 = extract<15:8>(v3038)
  t320 = extract<63:56>(v2982)
  t321 = extract<55:48>(v2982)
  t322 = extract<47:40>(v2982)
  t323 = extract<39:32>(v2982)
  t324 = extract<31:24>(v2982)
  t325 = extract<23:16>(v2982)
  t326 = extract<15:8>(v2982)
  t327 = extract<63:56>(v5181)
  t328 = extract<55:48>(v5181)
  t329 = extract<47:40>(v5181)
  t330 = extract<39:32>(v5181)
  t331 = extract<31:24>(v5181)
  t332 = extract<23:16>(v5181)
  t333 = extract<15:8>(v5181)
  t334 = (v5276 - v5283)
  t335 = (extract<31:0>(v5300) & extract<31:0>(v5223))
  t336 = extract<63:56>(v5343)
  t337 = extract<55:48>(v5343)
  t338 = extract<47:40>(v5343)
  t339 = extract<39:32>(v5343)
  t340 = extract<31:24>(v5342)
  t341 = extract<23:16>(v5342)
  t342 = extract<15:8>(v5342)
  t343 = extract<63:56>(v6505)
  t344 = extract<55:48>(v6505)
  t345 = extract<47:40>(v6505)
  t346 = extract<39:32>(v6505)
  t347 = extract<31:24>(v6505)
  t348 = extract<23:16>(v6505)
  t349 = extract<15:8>(v6505)
  t350 = extract<63:56>(v6948)
  t351 = extract<55:48>(v6948)
  t352 = extract<47:40>(v6948)
  t353 = extract<39:32>(v6948)
  t354 = extract<31:24>(v6948)
  t355 = extract<23:16>(v6948)
  t356 = extract<15:8>(v6948)
  t357 = extract<63:56>(v7300)
  t358 = extract<55:48>(v7300)
  t359 = extract<47:40>(v7300)
  t360 = extract<39:32>(v7300)
  t361 = extract<31:24>(v7300)
  t362 = extract<23:16>(v7300)
  t363 = extract<15:8>(v7300)
  t364 = (extract<31:0>(v7484) & 0x324d99)
  t365 = (v7468 - v7454)
  t366 = (extract<31:0>(v7477) + zext<?>(v7501))
  t367 = (v7468 - v7516)
  t368 = (v7507 - (v7491 + zext<?>(v7525)))
  t369 = (v7531 + 0x1926cc)
  t370 = extract<63:56>(v7574)
  t371 = extract<55:48>(v7574)
  t372 = extract<47:40>(v7574)
  t373 = extract<39:32>(v7574)
  t374 = extract<31:24>(v7574)
  t375 = extract<23:16>(v7574)
  t376 = extract<15:8>(v7574)
  t377 = extract<63:56>(v7593)
  t378 = extract<55:48>(v7593)
  t379 = extract<47:40>(v7593)
  t380 = extract<39:32>(v7593)
  t381 = extract<31:24>(v7593)
  t382 = extract<23:16>(v7593)
  t383 = extract<15:8>(v7593)
  t384 = extract<31:0>(v7610)
  t385 = (v7612 & 0x7fffffff)
  t386 = (v7623 & 0x25b8cfeb)
  t387 = (v7626 + v7626)
  t388 = extract<31:0>((0x65b8cfeb + v7610))
  t389 = (v7643 & 0x7fffffff)
  t390 = -(v7634)
  t391 = extract<31:0>((v7610 + v7655))
  t392 = (v7663 + 0x65b8cfeb)
  t393 = (v7666 & 0x7fffffff)
  t394 = extract<31:0>(v7685)
  t395 = (v7692 & 0x7fffffff)
  t396 = (extract<31:0>(v7705) & 0x59517acd)
  t397 = (v7675 - v7646)
  t398 = (v7646 - v7615)
  t399 = ((extract<31:0>(v7685) + 0x2ca8bd66) + zext<?>(v7756))
  t400 = (v7762 - v7712)
  t401 = (v7773 - extract<31:0>(v7735))
  t402 = (v7782 & 0x7fffffff)
  t403 = (v7762 & 0x7fffffff)
  t404 = (v7712 + extract<31:0>(v7735))
  t405 = -(v7848)
  t406 = (v7857 & 0x7fffffff)
  t407 = (v7807 - v7815)
  t408 = (v7815 - v7695)
  t409 = extract<63:56>(v7916)
  t410 = extract<55:48>(v7916)
  t411 = extract<47:40>(v7916)
  t412 = extract<39:32>(v7916)
  t413 = extract<31:24>(v7916)
  t414 = extract<23:16>(v7916)
  t415 = extract<15:8>(v7916)
  t416 = extract<63:56>(v6702)
  t417 = extract<55:48>(v6702)
  t418 = extract<47:40>(v6702)
  t419 = extract<39:32>(v6702)
  t420 = extract<31:24>(v6702)
  t421 = extract<23:16>(v6702)
  t422 = extract<15:8>(v6702)
  t423 = extract<63:56>(v7940)
  t424 = extract<55:48>(v7940)
  t425 = extract<47:40>(v7940)
  t426 = extract<39:32>(v7940)
  t427 = extract<31:24>(v7940)
  t428 = extract<23:16>(v7940)
  t429 = extract<15:8>(v7940)
  t430 = extract<63:56>(v7966)
  t431 = extract<55:48>(v7966)
  t432 = extract<47:40>(v7966)
  t433 = extract<39:32>(v7966)
  t434 = extract<31:24>(v7966)
  t435 = extract<23:16>(v7966)
  t436 = extract<15:8>(v7966)
  t437 = extract<63:56>(v7427)
  t438 = extract<55:48>(v7427)
  t439 = extract<47:40>(v7427)
  t440 = extract<39:32>(v7427)
  t441 = extract<31:24>(v7427)
  t442 = extract<23:16>(v7427)
  t443 = extract<15:8>(v7427)
  t444 = (((extract<7:0>(v7827) + zext<?>(v7908)) - (((((~(v7884) & ~(v7888)) == 1) ? 0x1 : 0x0) | ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) & ((v7871 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7834) & 0x2))) + 0x1)
  t445 = zext<?>(v8022)
  t446 = extract<63:56>(v8099)
  t447 = extract<55:48>(v8099)
  t448 = extract<47:40>(v8099)
  t449 = extract<39:32>(v8099)
  t450 = extract<31:24>(v8099)
  t451 = extract<23:16>(v8099)
  t452 = extract<15:8>(v8099)
  t453 = extract<63:56>(v8242)
  t454 = extract<55:48>(v8242)
  t455 = extract<47:40>(v8242)
  t456 = extract<39:32>(v8242)
  t457 = extract<31:24>(v8242)
  t458 = extract<23:16>(v8242)
  t459 = extract<15:8>(v8242)
  t460 = extract<7:0>(v8523)
  t461 = (0x2 * extract<7:0>(v8523))
  t462 = (0x3 * extract<7:0>(v8523))
  t463 = (0x4 * extract<7:0>(v8523))
  t464 = (0x5 * extract<7:0>(v8523))
  t465 = (0x6 * extract<7:0>(v8523))
  t466 = (0x7 * extract<7:0>(v8523))
  t467 = (0x8 * extract<7:0>(v8523))
  t468 = (0x9 * extract<7:0>(v8523))
  t469 = (0xa * extract<7:0>(v8523))
  t470 = (0xb * extract<7:0>(v8523))
  t471 = (0xc * extract<7:0>(v8523))
  t472 = (0xd * extract<7:0>(v8523))
  t473 = (0xe * extract<7:0>(v8523))
  t474 = (0xf * extract<7:0>(v8523))
  t475 = (0x10 * extract<7:0>(v8523))
  t476 = (0x11 * extract<7:0>(v8523))
  t477 = (0x12 * extract<7:0>(v8523))
  t478 = (0x13 * extract<7:0>(v8523))
  t479 = (0x14 * extract<7:0>(v8523))
  t480 = (0x15 * extract<7:0>(v8523))
  t481 = (0x16 * extract<7:0>(v8523))
  t482 = (0x17 * extract<7:0>(v8523))
  t483 = (0x18 * extract<7:0>(v8523))
  t484 = (0x19 * extract<7:0>(v8523))
  t485 = (0x1a * extract<7:0>(v8523))
  t486 = (0x1b * extract<7:0>(v8523))
  t487 = (0x1c * extract<7:0>(v8523))
  t488 = (0x1d * extract<7:0>(v8523))
  t489 = (0x1e * extract<7:0>(v8523))
  t490 = (0x1f * extract<7:0>(v8523))
  t491 = (0x20 * extract<7:0>(v8523))
  t492 = (0x21 * extract<7:0>(v8523))
  t493 = (0x22 * extract<7:0>(v8523))
  t494 = (0x23 * extract<7:0>(v8523))
  t495 = (0x24 * extract<7:0>(v8523))
  t496 = (0x25 * extract<7:0>(v8523))
  t497 = (0x26 * extract<7:0>(v8523))
  t498 = (0x27 * extract<7:0>(v8523))
  t499 = (0x28 * extract<7:0>(v8523))
  t500 = (0x29 * extract<7:0>(v8523))
  t501 = (0x2a * extract<7:0>(v8523))
  t502 = (0x2b * extract<7:0>(v8523))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140019a97: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a3e86d: mov rbp, rsp
    rbp = v2770;

    // 0x140a3e877: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a3e882: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a3e88b: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140a3e893: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140a3e8af: mov rdx, r14
    rdx = v2831;

    // 0x140a3e8b5: mov rcx, rdx
    rcx = v2835;

    // 0x140a3e90d: mov rcx, r8
    rcx = v2929;

    // 0x140a3e910: or rcx, r13
    rcx = v2942;

    // 0x140a3e917: imul rdi, rcx
    rdi = v2855;

    // 0x140a3e921: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140a3e926: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140a3e932: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140a3e93a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a3e946: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x140a3e952: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a3e961: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140a3e988: mov rdi, rdx
    rdi = v2835;

    // 0x140a3e99b: imul r8, rcx
    r8 = v3085;

    // 0x140a3e9c0: mov rdi, rdx
    rdi = v2835;

    // 0x140a3e9d3: imul r8, rcx
    r8 = v3147;

    // 0x140a3e9f8: mov rdi, rdx
    rdi = v2835;

    // 0x140a3ea0b: imul r8, rcx
    r8 = v3209;

    // 0x140a3ea6a: imul rdi, rcx
    rdi = v3269;

    // 0x140a3ea72: mov r10, r8
    r10 = v3287;

    // 0x140a3ea89: mov rsi, r14
    rsi = v2831;

    // 0x140a3ea8f: mov rdi, rsi
    rdi = v3353;

    // 0x140a3eaa2: imul r8, rcx
    r8 = v3373;

    // 0x140a3ead7: imul rdi, rcx
    rdi = v3433;

    // 0x140a3eafe: mov rcx, r9
    rcx = v2997;

    // 0x140a3eb36: add r14, rsi
    r14 = v2831;

    // 0x140a3eb39: sub rdx, rsi
    rdx = v3541;

    // 0x140a3eb5b: mov rax, rcx
    rax = v3583;

    // 0x140a3eb5e: mov r9, rcx
    r9 = v3583;

    // 0x140a3eb68: mov rcx, rax
    rcx = v3598;

    // 0x140a3eb6f: mov rsi, rax
    rsi = v3598;

    // 0x140a3eb86: mov r8, r9
    r8 = v3589;

    // 0x140a3eb89: mov r10, r9
    r10 = v3589;

    // 0x140a3eb93: mov rcx, r8
    rcx = v3647;

    // 0x140a3eb9a: mov r13, r8
    r13 = v3647;

    // 0x140a3ebbc: mov rbx, r15
    rbx = v2820;

    // 0x140a3ebcd: mov r15, r11
    r15 = v2818;

    // 0x140a3ebfd: mov r8, r9
    r8 = v3589;

    // 0x140a3ec07: mov rcx, r8
    rcx = v3783;

    // 0x140a3ec0e: mov r9, r8
    r9 = v3783;

    // 0x140a3ec15: shr r9, cl
    r9 = v3798;

    // 0x140a3ec4f: mov r8, r10
    r8 = v3638;

    // 0x140a3ec59: mov rcx, r8
    rcx = v3886;

    // 0x140a3ec60: mov r9, r8
    r9 = v3886;

    // 0x140a3ecd8: mov rax, r10
    rax = v3638;

    // 0x140a3ece2: mov rcx, r10
    rcx = v4047;

    // 0x140a3ece9: mov rdx, r10
    rdx = v4047;

    // 0x140a3ed00: mov rbx, rax
    rbx = v4038;

    // 0x140a3ed0a: mov rcx, rbx
    rcx = v4094;

    // 0x140a3ed11: mov r10, rbx
    r10 = v4094;

    // 0x140a3ed33: mov r11, rax
    r11 = v4038;

    // 0x140a3ed41: mov rcx, r11
    rcx = v4167;

    // 0x140a3ed48: mov rbx, r11
    rbx = v4167;

    // 0x140a3ed4f: shr rbx, cl
    rbx = v4182;

    // 0x140a3ed98: mov rcx, rax
    rcx = v4272;

    // 0x140a3ed9f: mov r11, rax
    r11 = v4272;

    // 0x140a3edd5: add rdi, r8
    rdi = v4355;

    // 0x140a3edd8: sub rdi, rsi
    rdi = v4363;

    // 0x140a3edeb: add r14, rsi
    r14 = v4389;

    // 0x140a3edee: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2880;

    // 0x140a3edf6: add r14, rcx
    r14 = v4397;

    // 0x140a3ee05: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2999;

    // 0x140a3ee09: mov rsi, rdi
    rsi = v4432;

    // 0x140a3ee0f: mov rbx, rdi
    rbx = v4432;

    // 0x140a3ee12: mov r15, rdi
    r15 = v4432;

    // 0x140a3ee23: mov rdi, r10
    rdi = v4461;

    // 0x140a3ee31: add rdi, r8
    rdi = v4474;

    // 0x140a3ee3b: mov r11, r9
    r11 = v4486;

    // 0x140a3ee42: add r11, rdi
    r11 = v4478;

    // 0x140a3ee4f: add r14, r14
    r14 = v4509;

    // 0x140a3ee5c: add rcx, r11
    rcx = v4524;

    // 0x140a3ee5f: mov rsi, rcx
    rsi = v4526;

    // 0x140a3ee62: sub rcx, r14
    rcx = v4526;

    // 0x140a3ee79: mov r12, r15
    r12 = v4445;

    // 0x140a3eea1: mov r14, rdi
    r14 = v4478;

    // 0x140a3eeb1: mov rbx, r11
    rbx = v4499;

    // 0x140a3eec7: mov rax, r11
    rax = v4656;

    // 0x140a3ef1c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2820;

    // 0x140a3ef30: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2997;

    // 0x140a3ef54: mov r12, qword ptr [rbp - 0x10]
    r12 = v2899;

    // 0x140a3ef5c: sub r8, rsi
    r8 = v4878;

    // 0x140a3ef70: add rdi, rax
    rdi = v4812;

    // 0x140a3ef73: add rdi, rsi
    rdi = v4914;

    // 0x140a3ef87: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3025;

    // 0x140a3ef8e: mov r9, rsi
    r9 = v4943;

    // 0x140a3ef91: xor r9, r8
    r9 = t1;

    // 0x140a3ef94: imul r9, r8
    r9 = t2;

    // 0x140a3ef98: mov rcx, r9
    rcx = v4954;

    // 0x140a3ef9b: shr rcx, 0x3c
    rcx = t3;

    // 0x140a3ef9f: mov rdi, r9
    rdi = v4954;

    // 0x140a3efa2: shr rdi, 0x20
    rdi = t4;

    // 0x140a3efa6: shr rdi, cl
    rdi = t5;

    // 0x140a3efb3: mov r11, rsi
    r11 = v4943;

    // 0x140a3efb6: mov rdx, rsi
    rdx = v4943;

    // 0x140a3efb9: xor r11, r10
    r11 = t6;

    // 0x140a3efbc: imul r11, r10
    r11 = t7;

    // 0x140a3efc0: mov rcx, r11
    rcx = v4996;

    // 0x140a3efc3: shr rcx, 0x3c
    rcx = t8;

    // 0x140a3efc7: mov rsi, r11
    rsi = v4996;

    // 0x140a3efca: shr rsi, 0x20
    rsi = t9;

    // 0x140a3efce: shr rsi, cl
    rsi = t10;

    // 0x140a3efd1: xor rdi, r9
    rdi = t11;

    // 0x140a3efd4: imul rdi, r8
    rdi = t12;

    // 0x140a3efd8: xor rsi, r11
    rsi = t13;

    // 0x140a3efdb: imul rsi, r10
    rsi = t14;

    // 0x140a3efe9: mov r10, rdx
    r10 = v4987;

    // 0x140a3efec: xor r10, r9
    r10 = t15;

    // 0x140a3efef: imul r10, r9
    r10 = t16;

    // 0x140a3eff3: mov rcx, r10
    rcx = v5058;

    // 0x140a3eff6: shr rcx, 0x3c
    rcx = t17;

    // 0x140a3effa: mov r8, r10
    r8 = v5058;

    // 0x140a3effd: shr r8, 0x20
    r8 = t18;

    // 0x140a3f001: shr r8, cl
    r8 = t19;

    // 0x140a3f004: xor r8, r10
    r8 = t20;

    // 0x140a3f007: imul r8, r9
    r8 = t21;

    // 0x140a3f00b: xor r8, rsi
    r8 = t22;

    // 0x140a3f018: mov r10, rdx
    r10 = v4987;

    // 0x140a3f01b: xor r10, r9
    r10 = t23;

    // 0x140a3f01e: imul r10, r9
    r10 = t24;

    // 0x140a3f022: mov rcx, r10
    rcx = v5116;

    // 0x140a3f025: shr rcx, 0x3c
    rcx = t25;

    // 0x140a3f029: mov r11, r10
    r11 = v5116;

    // 0x140a3f02c: shr r11, 0x20
    r11 = t26;

    // 0x140a3f030: shr r11, cl
    r11 = t27;

    // 0x140a3f03d: xor rcx, r8
    rcx = t28;

    // 0x140a3f040: xor r11, r10
    r11 = t29;

    // 0x140a3f043: imul r11, r9
    r11 = t30;

    // 0x140a3f047: xor r11, rsi
    r11 = t31;

    // 0x140a3f054: xor r9, r11
    r9 = t32;

    // 0x140a3f057: xor rdi, rsi
    rdi = t33;

    // 0x140a3f06b: add r8, rdi
    r8 = t34;

    // 0x140a3f070: or r9, rcx
    r9 = t35;

    // 0x140a3f073: sete bl
    rbx = t36;

    // 0x140a3f080: mov r10, rdx
    r10 = v4987;

    // 0x140a3f083: xor r10, r9
    r10 = t37;

    // 0x140a3f086: imul r10, r9
    r10 = t38;

    // 0x140a3f08a: mov rcx, r10
    rcx = v5236;

    // 0x140a3f08d: shr rcx, 0x3c
    rcx = t39;

    // 0x140a3f091: mov r11, r10
    r11 = v5236;

    // 0x140a3f094: shr r11, 0x20
    r11 = t40;

    // 0x140a3f098: shr r11, cl
    r11 = t41;

    // 0x140a3f09b: xor r11, r10
    r11 = t42;

    // 0x140a3f09e: imul r11, r9
    r11 = t43;

    // 0x140a3f0a2: xor r11, rsi
    r11 = t44;

    // 0x140a3f0b4: sete dil
    rdi = t45;

    // 0x140a3f0c2: mov r9, qword ptr [rbp - 8]
    r9 = v4038;

    // 0x140a3f0cd: mov rcx, r9
    rcx = v5313;

    // 0x140a3f0d4: mov r10, r9
    r10 = v5313;

    // 0x140a3f0de: and edi, ebx
    rdi = t46;

    // 0x140a3f0ee: mov r9, r10
    r9 = v5372;

    // 0x140a3f0f8: imul r8, rdi
    r8 = t47;

    // 0x140a3f10c: sub rsi, r8
    rsi = t48;

    // 0x140a3f11a: add rsi, r8
    rsi = v5392;

    // 0x140a3f11d: sub r9, rsi
    r9 = t49;

    // 0x140a3f12a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2805;

    // 0x140a3f12e: mov r11, rbx
    r11 = v5450;

    // 0x140a3f131: xor r11, r10
    r11 = t50;

    // 0x140a3f134: imul r11, r10
    r11 = t51;

    // 0x140a3f138: mov rcx, r11
    rcx = v5461;

    // 0x140a3f13b: shr rcx, 0x3c
    rcx = t52;

    // 0x140a3f13f: mov r8, r11
    r8 = v5461;

    // 0x140a3f142: shr r8, 0x20
    r8 = t53;

    // 0x140a3f146: shr r8, cl
    r8 = t54;

    // 0x140a3f153: add rdi, r9
    rdi = t55;

    // 0x140a3f156: xor r8, r11
    r8 = t56;

    // 0x140a3f159: imul r8, r10
    r8 = t57;

    // 0x140a3f167: mov r10, rbx
    r10 = v5450;

    // 0x140a3f16a: mov rax, rbx
    rax = v5450;

    // 0x140a3f16d: xor r10, r9
    r10 = t58;

    // 0x140a3f170: imul r10, r9
    r10 = t59;

    // 0x140a3f174: mov rcx, r10
    rcx = v5524;

    // 0x140a3f177: shr rcx, 0x3c
    rcx = t60;

    // 0x140a3f17b: mov r11, r10
    r11 = v5524;

    // 0x140a3f17e: shr r11, 0x20
    r11 = t61;

    // 0x140a3f182: shr r11, cl
    r11 = t62;

    // 0x140a3f185: xor r11, r10
    r11 = t63;

    // 0x140a3f188: imul r11, r9
    r11 = t64;

    // 0x140a3f18c: xor r11, r8
    r11 = t65;

    // 0x140a3f199: xor r9, r11
    r9 = t66;

    // 0x140a3f1a6: xor rbx, r11
    rbx = t67;

    // 0x140a3f1a9: imul rbx, r11
    rbx = t68;

    // 0x140a3f1ad: mov rcx, rbx
    rcx = v5589;

    // 0x140a3f1b0: shr rcx, 0x3c
    rcx = t69;

    // 0x140a3f1b4: mov r10, rbx
    r10 = v5589;

    // 0x140a3f1b7: shr r10, 0x20
    r10 = t70;

    // 0x140a3f1bb: shr r10, cl
    r10 = t71;

    // 0x140a3f1be: xor r10, rbx
    r10 = t72;

    // 0x140a3f1c1: imul r10, r11
    r10 = t73;

    // 0x140a3f1c5: xor r10, r8
    r10 = t74;

    // 0x140a3f1d2: mov rbx, rax
    rbx = v5515;

    // 0x140a3f1d5: mov r13, rax
    r13 = v5515;

    // 0x140a3f1d8: xor rbx, r11
    rbx = t75;

    // 0x140a3f1db: imul rbx, r11
    rbx = t76;

    // 0x140a3f1df: mov rcx, rbx
    rcx = v5649;

    // 0x140a3f1e2: shr rcx, 0x3c
    rcx = t77;

    // 0x140a3f1e6: mov r14, rbx
    r14 = v5649;

    // 0x140a3f1e9: shr r14, 0x20
    r14 = t78;

    // 0x140a3f1ed: shr r14, cl
    r14 = t79;

    // 0x140a3f1fa: xor rcx, r10
    rcx = t80;

    // 0x140a3f1fd: or rcx, r9
    rcx = t81;

    // 0x140a3f200: xor r14, rbx
    r14 = t82;

    // 0x140a3f203: imul r14, r11
    r14 = t83;

    // 0x140a3f207: xor r14, r8
    r14 = t84;

    // 0x140a3f214: xor r9, r14
    r9 = t85;

    // 0x140a3f217: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3967;

    // 0x140a3f21b: mov rax, r12
    rax = v4886;

    // 0x140a3f22a: or r9, rcx
    r9 = t86;

    // 0x140a3f22d: sete dl
    rdx = t87;

    // 0x140a3f23a: mov r10, r13
    r10 = v5640;

    // 0x140a3f23d: xor r10, r9
    r10 = t88;

    // 0x140a3f240: imul r10, r9
    r10 = t89;

    // 0x140a3f244: mov rcx, r10
    rcx = v5774;

    // 0x140a3f247: shr rcx, 0x3c
    rcx = t90;

    // 0x140a3f24b: mov r11, r10
    r11 = v5774;

    // 0x140a3f24e: shr r11, 0x20
    r11 = t91;

    // 0x140a3f252: shr r11, cl
    r11 = t92;

    // 0x140a3f25b: xor r11, r10
    r11 = t93;

    // 0x140a3f25e: imul r11, r9
    r11 = t94;

    // 0x140a3f262: xor r11, r8
    r11 = t95;

    // 0x140a3f265: add rdi, rsi
    rdi = v5432;

    // 0x140a3f268: sub r11, rdi
    r11 = t96;

    // 0x140a3f275: add r9, r11
    r9 = t97;

    // 0x140a3f282: mov rax, qword ptr [rbp - 8]
    rax = v4038;

    // 0x140a3f286: mov r11, rax
    r11 = v5867;

    // 0x140a3f290: mov rcx, r11
    rcx = v5878;

    // 0x140a3f297: mov r10, r11
    r10 = v5878;

    // 0x140a3f2ab: mov r14, rax
    r14 = v5867;

    // 0x140a3f2ae: mov r13, rax
    r13 = v5867;

    // 0x140a3f2b8: mov rcx, r14
    rcx = v5920;

    // 0x140a3f2bf: mov rsi, r14
    rsi = v5920;

    // 0x140a3f2f1: mov r11, rax
    r11 = v5867;

    // 0x140a3f2fb: mov rcx, r11
    rcx = v5998;

    // 0x140a3f302: mov rbx, r11
    rbx = v5998;

    // 0x140a3f327: mov rax, qword ptr [rbp - 0x48]
    rax = v2820;

    // 0x140a3f333: mov rax, qword ptr [rbp - 0x20]
    rax = v2880;

    // 0x140a3f33a: lea r11, [rdi + r9]
    r11 = v5839;

    // 0x140a3f348: sub r12, r11
    r12 = t98;

    // 0x140a3f368: mov rdx, r13
    rdx = v5911;

    // 0x140a3f36b: mov r14, r13
    r14 = v5911;

    // 0x140a3f375: mov rcx, r14
    rcx = v6131;

    // 0x140a3f37c: mov r13, r14
    r13 = v6131;

    // 0x140a3f390: mov r14, rax
    r14 = v6071;

    // 0x140a3f3bb: mov r10, rdx
    r10 = v6120;

    // 0x140a3f3be: mov r15, rdx
    r15 = v6120;

    // 0x140a3f3c8: mov rcx, r10
    rcx = v6223;

    // 0x140a3f3cf: mov rdx, r10
    rdx = v6223;

    // 0x140a3f3ea: mov rsi, rdx
    rsi = v6263;

    // 0x140a3f3ed: sub rsi, rdi
    rsi = t99;

    // 0x140a3f3f0: sub rsi, r9
    rsi = v6283;

    // 0x140a3f3f3: sub rsi, r12
    rsi = v6291;

    // 0x140a3f400: mov r10, r15
    r10 = v6214;

    // 0x140a3f40a: mov rcx, r10
    rcx = v6318;

    // 0x140a3f411: mov rdx, r10
    rdx = v6318;

    // 0x140a3f425: add rcx, rsi
    rcx = t100;

    // 0x140a3f428: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4333;

    // 0x140a3f43e: sub rdx, rdi
    rdx = t101;

    // 0x140a3f441: sub rdx, r9
    rdx = v6395;

    // 0x140a3f444: mov r8, rax
    r8 = v6203;

    // 0x140a3f452: sub rdx, r12
    rdx = v6403;

    // 0x140a3f455: sub rdx, rcx
    rdx = v6428;

    // 0x140a3f462: add rax, rdx
    rax = t102;

    // 0x140a3f465: add r11, qword ptr [rbp - 0xa0]
    r11 = t103;

    // 0x140a3f46c: add r11, r12
    r11 = v6454;

    // 0x140a3f46f: add r11, rcx
    r11 = v6462;

    // 0x140a3f47c: add rcx, r11
    rcx = t104;

    // 0x140a3f483: mov r11, rsi
    r11 = v6359;

    // 0x140a3f48a: add rcx, rax
    rcx = v6480;

    // 0x140a3f491: mov r10, qword ptr [rbp - 0x60]
    r10 = v2805;

    // 0x140a3f495: mov r9, r10
    r9 = v6524;

    // 0x140a3f498: mov rax, qword ptr [rbp - 0x40]
    rax = v3012;

    // 0x140a3f49c: sub r9, rax
    r9 = t105;

    // 0x140a3f49f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5343;

    // 0x140a3f4a3: imul rdx, r9
    rdx = t106;

    // 0x140a3f4a7: mov rcx, r15
    rcx = v6214;

    // 0x140a3f4aa: sub rcx, rax
    rcx = t107;

    // 0x140a3f4ad: add rax, rdx
    rax = t108;

    // 0x140a3f4b0: sub rcx, rdx
    rcx = t109;

    // 0x140a3f4b3: sub r9, rdx
    r9 = t110;

    // 0x140a3f4b6: mov rdx, rcx
    rdx = v6562;

    // 0x140a3f4be: add rax, rdx
    rax = v6554;

    // 0x140a3f4c1: sub r9, rdx
    r9 = v6570;

    // 0x140a3f4c4: sub rcx, rdx
    rcx = v6562;

    // 0x140a3f4c7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5725;

    // 0x140a3f4cb: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5803;

    // 0x140a3f4cf: or rdx, rsi
    rdx = v6610;

    // 0x140a3f4dd: add rax, rdx
    rax = v6584;

    // 0x140a3f4e0: sub rcx, rdx
    rcx = v6600;

    // 0x140a3f4e3: sub r9, rdx
    r9 = v6592;

    // 0x140a3f4e6: mov r14, qword ptr [rbp - 0x80]
    r14 = v6092;

    // 0x140a3f4ee: add rax, rcx
    rax = v6634;

    // 0x140a3f4f1: sub r9, rcx
    r9 = v6650;

    // 0x140a3f4f4: or r11, r8
    r11 = v6411;

    // 0x140a3f4ff: add r9, rax
    r9 = v6664;

    // 0x140a3f502: mov rax, qword ptr [rbp - 0x28]
    rax = v3950;

    // 0x140a3f50c: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3759;

    // 0x140a3f516: mov r13, qword ptr [rbp - 0x108]
    r13 = v2929;

    // 0x140a3f52c: mov r8, qword ptr [rbp - 0x70]
    r8 = v2984;

    // 0x140a3f530: sub r8, r10
    r8 = t111;

    // 0x140a3f533: mov r15, r10
    r15 = v6524;

    // 0x140a3f536: or r14, rsi
    r14 = v6610;

    // 0x140a3f539: or r14, r11
    r14 = v6680;

    // 0x140a3f53f: or rax, r14
    rax = v6783;

    // 0x140a3f542: mov rdi, rax
    rdi = v6785;

    // 0x140a3f54f: mov r11, qword ptr [rbp - 8]
    r11 = v4038;

    // 0x140a3f553: mov r10, r11
    r10 = v6796;

    // 0x140a3f55d: mov rcx, r10
    rcx = v6807;

    // 0x140a3f564: mov rsi, r10
    rsi = v6807;

    // 0x140a3f56e: imul rdi, r8
    rdi = v6759;

    // 0x140a3f572: mov rbx, rdi
    rbx = v6836;

    // 0x140a3f57f: mov rdi, r11
    rdi = v6796;

    // 0x140a3f589: mov rcx, rdi
    rcx = v6853;

    // 0x140a3f590: mov r11, rdi
    r11 = v6853;

    // 0x140a3f5cc: add rbx, r15
    rbx = t112;

    // 0x140a3f5e0: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2818;

    // 0x140a3f5e7: mov rcx, rbx
    rcx = v6969;

    // 0x140a3f5ed: mov r8, rsi
    r8 = v6922;

    // 0x140a3f5fa: mov rax, rbx
    rax = v6969;

    // 0x140a3f611: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3950;

    // 0x140a3f615: or rdi, r13
    rdi = v7044;

    // 0x140a3f63e: or rdi, r14
    rdi = v7060;

    // 0x140a3f644: imul rdx, rdi
    rdx = v7086;

    // 0x140a3f64f: mov r13, qword ptr [rbp - 0x30]
    r13 = v2999;

    // 0x140a3f653: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4812;

    // 0x140a3f65d: mov rsi, r13
    rsi = v7121;

    // 0x140a3f660: imul rsi, qword ptr [rbp - 0x68]
    rsi = t113;

    // 0x140a3f665: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3287;

    // 0x140a3f66f: sub rdx, rsi
    rdx = t114;

    // 0x140a3f672: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5415;

    // 0x140a3f67a: add rdx, rsi
    rdx = v7131;

    // 0x140a3f697: add r10, rdx
    r10 = t115;

    // 0x140a3f69a: mov rsi, rbx
    rsi = v6969;

    // 0x140a3f6c2: mov rcx, r13
    rcx = v7121;

    // 0x140a3f6c5: sub rcx, rdx
    rcx = t116;

    // 0x140a3f6c8: mov rsi, r10
    rsi = v7186;

    // 0x140a3f6cb: sub rax, r10
    rax = t117;

    // 0x140a3f6ce: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5725;

    // 0x140a3f6d6: add rsi, rax
    rsi = v7264;

    // 0x140a3f6d9: sub rcx, rax
    rcx = v7256;

    // 0x140a3f6e0: add rcx, rsi
    rcx = v7280;

    // 0x140a3f6f5: mov r8, qword ptr [rbp - 0x88]
    r8 = v3025;

    // 0x140a3f6fc: sub rax, r8
    rax = t118;

    // 0x140a3f709: add rcx, rax
    rcx = t119;

    // 0x140a3f72b: mov rax, r8
    rax = v7328;

    // 0x140a3f72e: add rax, rcx
    rax = v7367;

    // 0x140a3f731: sub rsi, rax
    rsi = t120;

    // 0x140a3f73e: add rdi, rsi
    rdi = t121;

    // 0x140a3f745: add rax, rdi
    rax = v7369;

    // 0x140a3f748: add rdi, rcx
    rdi = v7363;

    // 0x140a3f752: add rdi, rax
    rdi = v7399;

    // 0x140a3f75f: mov r11, qword ptr [rbp - 0x60]
    r11 = v2805;

    // 0x140a3f763: and rax, r11
    rax = t122;

    // 0x140a3f766: add rax, rax
    rax = t123;

    // 0x140a3f773: lea rsi, [r11 + rcx]
    rsi = t124;

    // 0x140a3f777: mov r8, rsi
    r8 = v7456;

    // 0x140a3f77a: sub rsi, rax
    rsi = t125;

    // 0x140a3f77d: and r8, r15
    r8 = t126;

    // 0x140a3f780: mov rdx, r11
    rdx = v7437;

    // 0x140a3f783: shr rdx, 0x29
    rdx = t127;

    // 0x140a3f787: shr r11, 0x28
    r11 = t128;

    // 0x140a3f78b: and r11d, 0x324d99
    r11 = t129;

    // 0x140a3f795: adc edx, 0
    rdx = t130;

    // 0x140a3f798: and rsi, r15
    rsi = t131;

    // 0x140a3f79e: sbb edx, r11d
    rdx = t132;

    // 0x140a3f7a1: add edx, 0x1926cc
    rdx = t133;

    // 0x140a3f7a7: shl rdx, 0x29
    rdx = t134;

    // 0x140a3f7ab: or rdx, rsi
    rdx = t135;

    // 0x140a3f7ae: mov rcx, qword ptr [rbp - 8]
    rcx = v6930;

    // 0x140a3f7b2: or rcx, qword ptr [rbp - 0xb8]
    rcx = v7563;

    // 0x140a3f7b9: mov rax, qword ptr [rbp - 0x78]
    rax = v3038;

    // 0x140a3f7bd: sub rax, rdx
    rax = t136;

    // 0x140a3f7c4: imul rcx, rax
    rcx = v7574;

    // 0x140a3f7d2: mov r10, qword ptr [rbp - 0x70]
    r10 = v2984;

    // 0x140a3f7d6: mov esi, r10d
    rsi = t137;

    // 0x140a3f7d9: and esi, r8d
    rsi = t138;

    // 0x140a3f7dc: mov eax, r10d
    rax = t139;

    // 0x140a3f7df: and eax, 0x25b8cfeb
    rax = t140;

    // 0x140a3f7e4: add eax, eax
    rax = t141;

    // 0x140a3f7e6: lea ebx, [r10 + 0x65b8cfeb]
    rbx = t142;

    // 0x140a3f7ed: and ebx, r8d
    rbx = t143;

    // 0x140a3f7f0: neg eax
    rax = t144;

    // 0x140a3f7f2: lea r11d, [r10 + rax]
    r11 = t145;

    // 0x140a3f7f6: add r11d, 0x65b8cfeb
    r11 = t146;

    // 0x140a3f7fd: and r11d, r8d
    r11 = t147;

    // 0x140a3f800: mov rcx, r10
    rcx = v7610;

    // 0x140a3f803: shr rcx, 0x1f
    rcx = t148;

    // 0x140a3f807: mov r15d, ecx
    r15 = t149;

    // 0x140a3f80a: and r15d, r8d
    r15 = t150;

    // 0x140a3f80d: mov rax, r10
    rax = v7610;

    // 0x140a3f810: shr rax, 0x1e
    rax = t151;

    // 0x140a3f814: and eax, 0x59517acd
    rax = t152;

    // 0x140a3f81f: seta r12b
    r12 = t153;

    // 0x140a3f82d: mov r14, qword ptr [rbp - 0x100]
    r14 = v4411;

    // 0x140a3f834: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4922;

    // 0x140a3f842: adc ecx, 0x2ca8bd66
    rcx = t154;

    // 0x140a3f848: mov esi, ecx
    rsi = t154;

    // 0x140a3f84a: sub esi, eax
    rsi = t155;

    // 0x140a3f84c: sub esi, r12d
    rsi = t156;

    // 0x140a3f84f: mov ebx, esi
    rbx = t156;

    // 0x140a3f851: shl rsi, 0x1f
    rsi = t157;

    // 0x140a3f855: or r11, rsi
    r11 = t158;

    // 0x140a3f858: and ebx, r8d
    rbx = t159;

    // 0x140a3f85b: and ecx, r8d
    rcx = t160;

    // 0x140a3f85e: mov r8, qword ptr [rbp - 0x70]
    r8 = v2984;

    // 0x140a3f862: mov rsi, r8
    rsi = v7823;

    // 0x140a3f865: shr rsi, 0x3e
    rsi = t161;

    // 0x140a3f869: shr r8, 0x3d
    r8 = t162;

    // 0x140a3f86d: and r8b, 2
    r8 = t163;

    // 0x140a3f871: add eax, r12d
    rax = t164;

    // 0x140a3f874: neg eax
    rax = t165;

    // 0x140a3f87b: sete al
    rax = t166;

    // 0x140a3f87e: and r12b, al
    r12 = t167;

    // 0x140a3f883: seta al
    rax = t168;

    // 0x140a3f886: or al, r12b
    rax = t169;

    // 0x140a3f889: or al, r8b
    rax = t170;

    // 0x140a3f88f: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x140a3f896: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6505;

    // 0x140a3f8a3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6948;

    // 0x140a3f8b2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7098;

    // 0x140a3f8be: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7300;

    // 0x140a3f8d2: adc sil, 0
    rsi = t171;

    // 0x140a3f8e0: and r11, rcx
    r11 = t172;

    // 0x140a3f8e3: sub sil, al
    rsi = t173;

    // 0x140a3f8e6: inc sil
    rsi = t174;

    // 0x140a3f8e9: movzx eax, sil
    rax = t175;

    // 0x140a3f8ed: shl rax, 0x3e
    rax = t176;

    // 0x140a3f8f1: sub r11, rdx
    r11 = t177;

    // 0x140a3f8f4: add r11, rax
    r11 = t178;

    // 0x140a3f8f7: mov rcx, qword ptr [rbp - 8]
    rcx = v7593;

    // 0x140a3f8fb: lea rax, [rcx + rdx]
    rax = t179;

    // 0x140a3f8ff: sub r11, rcx
    r11 = t180;

    // 0x140a3f902: mov rdx, rcx
    rdx = v8049;

    // 0x140a3f905: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7574;

    // 0x140a3f909: sub rcx, rdx
    rcx = t181;

    // 0x140a3f90c: mov r10, qword ptr [rbp - 0x80]
    r10 = v6092;

    // 0x140a3f914: add rax, r11
    rax = v8051;

    // 0x140a3f917: sub rcx, r11
    rcx = v8065;

    // 0x140a3f91f: add rcx, rax
    rcx = v8079;

    // 0x140a3f92a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5181;

    // 0x140a3f931: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5372;

    // 0x140a3f938: sub rdx, rcx
    rdx = t182;

    // 0x140a3f945: add rax, rdx
    rax = t183;

    // 0x140a3f948: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5725;

    // 0x140a3f950: add rax, rcx
    rax = v8118;

    // 0x140a3f953: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6263;

    // 0x140a3f95a: sub rdx, rax
    rdx = t184;

    // 0x140a3f967: add rcx, rdx
    rcx = t185;

    // 0x140a3f96a: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6203;

    // 0x140a3f975: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6377;

    // 0x140a3f979: sub rdx, rax
    rdx = t186;

    // 0x140a3f97c: sub rdx, rcx
    rdx = v8182;

    // 0x140a3f97f: mov rsi, rdx
    rsi = v8190;

    // 0x140a3f98c: add rdx, rsi
    rdx = t187;

    // 0x140a3f98f: add rax, qword ptr [rbp - 0xa0]
    rax = t188;

    // 0x140a3f996: mov r11, qword ptr [rbp - 0x58]
    r11 = v6359;

    // 0x140a3f99e: add rax, rcx
    rax = v8210;

    // 0x140a3f9ab: add rcx, rax
    rcx = t189;

    // 0x140a3f9ae: add rcx, rdx
    rcx = v8234;

    // 0x140a3f9c3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5343;

    // 0x140a3f9c7: imul rax, rdx
    rax = t190;

    // 0x140a3f9d5: imul rcx, rdx
    rcx = t191;

    // 0x140a3f9e3: add rdx, rcx
    rdx = t192;

    // 0x140a3f9eb: sub rcx, rdx
    rcx = v8271;

    // 0x140a3f9f8: lea rsi, [rcx + r8]
    rsi = t193;

    // 0x140a3fa00: sub rcx, rsi
    rcx = v8289;

    // 0x140a3fa0d: add rdi, rcx
    rdi = t194;

    // 0x140a3fa15: sub rcx, rdi
    rcx = v8305;

    // 0x140a3fa22: add r9, rcx
    r9 = t195;

    // 0x140a3fa29: sub rcx, r9
    rcx = v8327;

    // 0x140a3fa36: add r10, rcx
    r10 = t196;

    // 0x140a3fa3d: sub rcx, r10
    rcx = v8349;

    // 0x140a3fa40: add rcx, r8
    rcx = t197;

    // 0x140a3fa47: add rax, qword ptr [rbp - 0x98]
    rax = t198;

    // 0x140a3fa4e: add rax, rdx
    rax = v8391;

    // 0x140a3fa51: add rax, rsi
    rax = v8399;

    // 0x140a3fa54: add rax, rdi
    rax = v8407;

    // 0x140a3fa57: add rax, r9
    rax = v8415;

    // 0x140a3fa5a: add rax, r10
    rax = v8423;

    // 0x140a3fa5d: add rax, rcx
    rax = v8431;

    // 0x140a3fa6a: add rcx, rax
    rcx = t199;

    // 0x140a3fa6d: add rcx, rbx
    rcx = t200;

    // 0x140a3fa77: pop rbp
    rbp = v2057;

    // 0x1403918e6: mov rsp, r12
    rsp = v7914;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6702;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v7940;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7966;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7427;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8099;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403918f6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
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
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x14041c355: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140019aa8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140019ab9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a3e86c: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a3e87b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xf8;
    *(uint8_t*)0x7fff001fed96 = 0x2b;
    *(uint8_t*)0x7fff001fed95 = 0xac;
    *(uint8_t*)0x7fff001fed94 = 0x4a;
    *(uint8_t*)0x7fff001fed93 = 0x1b;
    *(uint8_t*)0x7fff001fed92 = 0x15;
    *(uint8_t*)0x7fff001fed91 = 0x8f;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x140a3e887: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t285;
    *(uint8_t*)0x7fff001fedd6 = t286;
    *(uint8_t*)0x7fff001fedd5 = t287;
    *(uint8_t*)0x7fff001fedd4 = t288;
    *(uint8_t*)0x7fff001fedd3 = t289;
    *(uint8_t*)0x7fff001fedd2 = t290;
    *(uint8_t*)0x7fff001fedd1 = t291;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140a3e8d5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc5b8b765b5ca578e;

    // 0x140a3e8e8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe3e2fa0f85906a36;

    // 0x140a3e8ee: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2899;

    // 0x140a3e8ff: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe3e2fa0f85906a35;

    // 0x140a3e906: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2929;

    // 0x140a3e913: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2880;

    // 0x140a3e92e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t292;
    *(uint8_t*)0x7fff001fedc6 = t293;
    *(uint8_t*)0x7fff001fedc5 = t294;
    *(uint8_t*)0x7fff001fedc4 = t295;
    *(uint8_t*)0x7fff001fedc3 = t296;
    *(uint8_t*)0x7fff001fedc2 = t297;
    *(uint8_t*)0x7fff001fedc1 = t298;
    *(uint64_t*)0x7fff001fedc0 = v2984;

    // 0x140a3e942: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2999;

    // 0x140a3e94e: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t299;
    *(uint8_t*)0x7fff001fedf6 = t300;
    *(uint8_t*)0x7fff001fedf5 = t301;
    *(uint8_t*)0x7fff001fedf4 = t302;
    *(uint8_t*)0x7fff001fedf3 = t303;
    *(uint8_t*)0x7fff001fedf2 = t304;
    *(uint8_t*)0x7fff001fedf1 = t305;
    *(uint64_t*)0x7fff001fedf0 = v3012;

    // 0x140a3e95a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t306;
    *(uint8_t*)0x7fff001fedae = t307;
    *(uint8_t*)0x7fff001fedad = t308;
    *(uint8_t*)0x7fff001fedac = t309;
    *(uint8_t*)0x7fff001fedab = t310;
    *(uint8_t*)0x7fff001fedaa = t311;
    *(uint8_t*)0x7fff001feda9 = t312;
    *(uint64_t*)0x7fff001feda8 = v3025;

    // 0x140a3e969: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t313;
    *(uint8_t*)0x7fff001fedbe = t314;
    *(uint8_t*)0x7fff001fedbd = t315;
    *(uint8_t*)0x7fff001fedbc = t316;
    *(uint8_t*)0x7fff001fedbb = t317;
    *(uint8_t*)0x7fff001fedba = t318;
    *(uint8_t*)0x7fff001fedb9 = t319;
    *(uint64_t*)0x7fff001fedb8 = v3038;

    // 0x140a3e977: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fed17 = t320;
    *(uint8_t*)0x7fff001fed16 = t321;
    *(uint8_t*)0x7fff001fed15 = t322;
    *(uint8_t*)0x7fff001fed14 = t323;
    *(uint8_t*)0x7fff001fed13 = t324;
    *(uint8_t*)0x7fff001fed12 = t325;
    *(uint8_t*)0x7fff001fed11 = t326;
    *(uint64_t*)0x7fff001fed10 = v2982;

    // 0x140a3e9af: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001fed17 = t292;
    *(uint8_t*)0x7fff001fed16 = t293;
    *(uint8_t*)0x7fff001fed15 = t294;
    *(uint8_t*)0x7fff001fed14 = t295;
    *(uint8_t*)0x7fff001fed13 = t296;
    *(uint8_t*)0x7fff001fed12 = t297;
    *(uint8_t*)0x7fff001fed11 = t298;
    *(uint64_t*)0x7fff001fed10 = v2984;

    // 0x140a3e9e7: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fed17 = t306;
    *(uint8_t*)0x7fff001fed16 = t307;
    *(uint8_t*)0x7fff001fed15 = t308;
    *(uint8_t*)0x7fff001fed14 = t309;
    *(uint8_t*)0x7fff001fed13 = t310;
    *(uint8_t*)0x7fff001fed12 = t311;
    *(uint8_t*)0x7fff001fed11 = t312;
    *(uint64_t*)0x7fff001fed10 = v3025;

    // 0x140a3ea1f: mov qword ptr [rdi + rsi], rbx
    *(uint8_t*)0x7fff001fed17 = t299;
    *(uint8_t*)0x7fff001fed16 = t300;
    *(uint8_t*)0x7fff001fed15 = t301;
    *(uint8_t*)0x7fff001fed14 = t302;
    *(uint8_t*)0x7fff001fed13 = t303;
    *(uint8_t*)0x7fff001fed12 = t304;
    *(uint8_t*)0x7fff001fed11 = t305;
    *(uint64_t*)0x7fff001fed10 = v3012;

    // 0x140a3ea6e: mov qword ptr [rdi + r8], rsi
    *(uint64_t*)0x7fff001fed10 = v3306;

    // 0x140a3ea75: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x15;
    *(uint8_t*)0x7fff001fed26 = 0xb8;
    *(uint8_t*)0x7fff001fed25 = 0xa3;
    *(uint8_t*)0x7fff001fed24 = 0xd4;
    *(uint8_t*)0x7fff001fed23 = 0x87;
    *(uint8_t*)0x7fff001fed22 = 0xa5;
    *(uint8_t*)0x7fff001fed21 = 0xa8;
    *(uint64_t*)0x7fff001fed20 = v3287;

    // 0x140a3eab6: mov qword ptr [rdi + rdx], r10
    *(uint8_t*)0x7fff001fed17 = 0x15;
    *(uint8_t*)0x7fff001fed16 = 0xb8;
    *(uint8_t*)0x7fff001fed15 = 0xa3;
    *(uint8_t*)0x7fff001fed14 = 0xd4;
    *(uint8_t*)0x7fff001fed13 = 0x87;
    *(uint8_t*)0x7fff001fed12 = 0xa5;
    *(uint8_t*)0x7fff001fed11 = 0xa8;
    *(uint64_t*)0x7fff001fed10 = v3329;

    // 0x140a3eadb: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2997;

    // 0x140a3ebbf: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xe;
    *(uint8_t*)0x7fff001fedee = 0x5;
    *(uint8_t*)0x7fff001feded = 0xc2;
    *(uint8_t*)0x7fff001fedec = 0x8e;
    *(uint8_t*)0x7fff001fedeb = 0x8c;
    *(uint8_t*)0x7fff001fedea = 0x9a;
    *(uint8_t*)0x7fff001fede9 = 0x8c;
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x140a3ebd0: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2818;

    // 0x140a3ebec: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3759;

    // 0x140a3ec35: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3846;

    // 0x140a3ec80: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2e0971c523473caf;

    // 0x140a3ec87: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3950;

    // 0x140a3ec95: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3967;

    // 0x140a3ed36: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4038;

    // 0x140a3ed69: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4123;

    // 0x140a3edbd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x222d8cc65459474d;

    // 0x140a3edca: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4333;

    // 0x140a3edf9: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0xa3;
    *(uint8_t*)0x7fff001fed36 = 0xcf;
    *(uint8_t*)0x7fff001fed35 = 0x4e;
    *(uint8_t*)0x7fff001fed34 = 0x6a;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xcb;
    *(uint8_t*)0x7fff001fed31 = 0xf3;
    *(uint64_t*)0x7fff001fed30 = v4411;

    // 0x140a3ee6c: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140a3eed1: cmp r8, r14
    *(bytes<0>*)<sym> = v4474;

    // 0x140a3eed8: cmp r11, r14
    *(bytes<0>*)<sym> = v4656;

    // 0x140a3eef7: cmp rsi, rbx
    *(bytes<0>*)<sym> = v4672;

    // 0x140a3ef00: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a3ef3a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x6b;
    *(uint8_t*)0x7fff001fed8e = 0x2c;
    *(uint8_t*)0x7fff001fed8d = 0x83;
    *(uint8_t*)0x7fff001fed8c = 0x83;
    *(uint8_t*)0x7fff001fed8b = 0x93;
    *(uint8_t*)0x7fff001fed8a = 0x58;
    *(uint8_t*)0x7fff001fed89 = 0xd7;
    *(uint64_t*)0x7fff001fed88 = v4812;

    // 0x140a3ef76: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x6b;
    *(uint8_t*)0x7fff001fed56 = 0x2c;
    *(uint8_t*)0x7fff001fed55 = 0x83;
    *(uint8_t*)0x7fff001fed54 = 0x83;
    *(uint8_t*)0x7fff001fed53 = 0x93;
    *(uint8_t*)0x7fff001fed52 = 0x58;
    *(uint8_t*)0x7fff001fed51 = 0xd7;
    *(uint64_t*)0x7fff001fed50 = v4922;

    // 0x140a3f05a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t327;
    *(uint8_t*)0x7fff001fed4e = t328;
    *(uint8_t*)0x7fff001fed4d = t329;
    *(uint8_t*)0x7fff001fed4c = t330;
    *(uint8_t*)0x7fff001fed4b = t331;
    *(uint8_t*)0x7fff001fed4a = t332;
    *(uint8_t*)0x7fff001fed49 = t333;
    *(uint64_t*)0x7fff001fed48 = v5181;

    // 0x140a3f0b1: cmp r11, rcx
    *(bytes<0>*)<sym> = t334;

    // 0x140a3f0de: and edi, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x140a3f0e0: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t336;
    *(uint8_t*)0x7fff001fedce = t337;
    *(uint8_t*)0x7fff001fedcd = t338;
    *(uint8_t*)0x7fff001fedcc = t339;
    *(uint8_t*)0x7fff001fedcb = t340;
    *(uint8_t*)0x7fff001fedca = t341;
    *(uint8_t*)0x7fff001fedc9 = t342;
    *(uint64_t*)0x7fff001fedc8 = v5343;

    // 0x140a3f0f1: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x9f;
    *(uint8_t*)0x7fff001fed66 = 0xb9;
    *(uint8_t*)0x7fff001fed65 = 0xbf;
    *(uint8_t*)0x7fff001fed64 = 0x9c;
    *(uint8_t*)0x7fff001fed63 = 0x70;
    *(uint8_t*)0x7fff001fed62 = 0x5f;
    *(uint8_t*)0x7fff001fed61 = 0xb5;
    *(uint64_t*)0x7fff001fed60 = v5372;

    // 0x140a3f112: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5415;

    // 0x140a3f220: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5725;

    // 0x140a3f257: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5803;

    // 0x140a3f34f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6092;

    // 0x140a3f3a0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdac785dd7095b280;

    // 0x140a3f3e3: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xfc;
    *(uint8_t*)0x7fff001fed6e = 0xba;
    *(uint8_t*)0x7fff001fed6d = 0x32;
    *(uint8_t*)0x7fff001fed6c = 0xc9;
    *(uint8_t*)0x7fff001fed6b = 0x42;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0x36;
    *(uint64_t*)0x7fff001fed68 = v6263;

    // 0x140a3f43a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x4;
    *(uint8_t*)0x7fff001fee16 = 0xad;
    *(uint8_t*)0x7fff001fee15 = 0x74;
    *(uint8_t*)0x7fff001fee14 = 0xc5;
    *(uint8_t*)0x7fff001fee13 = 0xad;
    *(uint8_t*)0x7fff001fee12 = 0x47;
    *(uint8_t*)0x7fff001fee11 = 0xcb;
    *(uint64_t*)0x7fff001fee10 = v6377;

    // 0x140a3f447: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6203;

    // 0x140a3f486: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6359;

    // 0x140a3f48d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t343;
    *(uint8_t*)0x7fff001fedfe = t344;
    *(uint8_t*)0x7fff001fedfd = t345;
    *(uint8_t*)0x7fff001fedfc = t346;
    *(uint8_t*)0x7fff001fedfb = t347;
    *(uint8_t*)0x7fff001fedfa = t348;
    *(uint8_t*)0x7fff001fedf9 = t349;
    *(uint64_t*)0x7fff001fedf8 = v6505;

    // 0x140a3f4d2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6612;

    // 0x140a3f4fb: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6680;

    // 0x140a3f5c8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6930;

    // 0x140a3f5cf: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t350;
    *(uint8_t*)0x7fff001fed86 = t351;
    *(uint8_t*)0x7fff001fed85 = t352;
    *(uint8_t*)0x7fff001fed84 = t353;
    *(uint8_t*)0x7fff001fed83 = t354;
    *(uint8_t*)0x7fff001fed82 = t355;
    *(uint8_t*)0x7fff001fed81 = t356;
    *(uint64_t*)0x7fff001fed80 = v6948;

    // 0x140a3f605: cmp r10, r8
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x140a3f64b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v7098;

    // 0x140a3f6a7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfffffff68d62b307;

    // 0x140a3f6e3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t357;
    *(uint8_t*)0x7fff001fee06 = t358;
    *(uint8_t*)0x7fff001fee05 = t359;
    *(uint8_t*)0x7fff001fee04 = t360;
    *(uint8_t*)0x7fff001fee03 = t361;
    *(uint8_t*)0x7fff001fee02 = t362;
    *(uint8_t*)0x7fff001fee01 = t363;
    *(uint64_t*)0x7fff001fee00 = v7300;

    // 0x140a3f78b: and r11d, 0x324d99
    *(bytes<0>*)<sym> = t364;

    // 0x140a3f792: cmp r8, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x140a3f795: adc edx, 0
    *(bytes<0>*)<sym> = t366;

    // 0x140a3f79b: cmp r8, rsi
    *(bytes<0>*)<sym> = t367;

    // 0x140a3f79e: sbb edx, r11d
    *(bytes<0>*)<sym> = t368;

    // 0x140a3f7a1: add edx, 0x1926cc
    *(bytes<0>*)<sym> = t369;

    // 0x140a3f7c0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t370;
    *(uint8_t*)0x7fff001fedbe = t371;
    *(uint8_t*)0x7fff001fedbd = t372;
    *(uint8_t*)0x7fff001fedbc = t373;
    *(uint8_t*)0x7fff001fedbb = t374;
    *(uint8_t*)0x7fff001fedba = t375;
    *(uint8_t*)0x7fff001fedb9 = t376;
    *(uint64_t*)0x7fff001fedb8 = v7574;

    // 0x140a3f7c8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t377;
    *(uint8_t*)0x7fff001fee2e = t378;
    *(uint8_t*)0x7fff001fee2d = t379;
    *(uint8_t*)0x7fff001fee2c = t380;
    *(uint8_t*)0x7fff001fee2b = t381;
    *(uint8_t*)0x7fff001fee2a = t382;
    *(uint8_t*)0x7fff001fee29 = t383;
    *(uint64_t*)0x7fff001fee28 = v7593;

    // 0x140a3f7d6: mov esi, r10d
    *(bytes<0>*)<sym> = t384;

    // 0x140a3f7d9: and esi, r8d
    *(bytes<0>*)<sym> = t385;

    // 0x140a3f7dc: mov eax, r10d
    *(bytes<0>*)<sym> = t384;

    // 0x140a3f7df: and eax, 0x25b8cfeb
    *(bytes<0>*)<sym> = t386;

    // 0x140a3f7e4: add eax, eax
    *(bytes<0>*)<sym> = t387;

    // 0x140a3f7e6: lea ebx, [r10 + 0x65b8cfeb]
    *(bytes<0>*)<sym> = t388;

    // 0x140a3f7ed: and ebx, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x140a3f7f0: neg eax
    *(bytes<0>*)<sym> = t390;

    // 0x140a3f7f2: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t391;

    // 0x140a3f7f6: add r11d, 0x65b8cfeb
    *(bytes<0>*)<sym> = t392;

    // 0x140a3f7fd: and r11d, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x140a3f807: mov r15d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x140a3f80a: and r15d, r8d
    *(bytes<0>*)<sym> = t395;

    // 0x140a3f814: and eax, 0x59517acd
    *(bytes<0>*)<sym> = t396;

    // 0x140a3f81c: cmp r11d, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x140a3f83b: mov qword ptr [r13 + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0x6b;
    *(uint8_t*)0x7fff001ff00e = 0x2c;
    *(uint8_t*)0x7fff001ff00d = 0x83;
    *(uint8_t*)0x7fff001ff00c = 0x83;
    *(uint8_t*)0x7fff001ff00b = 0x93;
    *(uint8_t*)0x7fff001ff00a = 0x58;
    *(uint8_t*)0x7fff001ff009 = 0xd7;
    *(uint64_t*)0x7fff001ff008 = v7741;

    // 0x140a3f840: cmp ebx, esi
    *(bytes<0>*)<sym> = t398;

    // 0x140a3f842: adc ecx, 0x2ca8bd66
    *(bytes<0>*)<sym> = t399;

    // 0x140a3f84a: sub esi, eax
    *(bytes<0>*)<sym> = t400;

    // 0x140a3f84c: sub esi, r12d
    *(bytes<0>*)<sym> = t401;

    // 0x140a3f858: and ebx, r8d
    *(bytes<0>*)<sym> = t402;

    // 0x140a3f85b: and ecx, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x140a3f871: add eax, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x140a3f874: neg eax
    *(bytes<0>*)<sym> = t405;

    // 0x140a3f876: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t406;

    // 0x140a3f881: cmp ebx, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x140a3f88c: cmp ecx, r15d
    *(bytes<0>*)<sym> = t408;

    // 0x140a3f89a: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v7916;

    // 0x140a3f89e: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v6702;

    // 0x140a3f8aa: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t423;
    *(uint8_t*)0x7fff001feece = t424;
    *(uint8_t*)0x7fff001feecd = t425;
    *(uint8_t*)0x7fff001feecc = t426;
    *(uint8_t*)0x7fff001feecb = t427;
    *(uint8_t*)0x7fff001feeca = t428;
    *(uint8_t*)0x7fff001feec9 = t429;
    *(uint64_t*)0x7fff001feec8 = v7940;

    // 0x140a3f8b6: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7953;

    // 0x140a3f8c2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v7966;

    // 0x140a3f8ca: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
    *(uint64_t*)0x7fff001fef98 = v7427;

    // 0x140a3f8e9: movzx eax, sil
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x140a3f922: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
    *(uint64_t*)0x7fff001fefb0 = v8099;

    // 0x140a3f9b1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t453;
    *(uint8_t*)0x7fff001fefde = t454;
    *(uint8_t*)0x7fff001fefdd = t455;
    *(uint8_t*)0x7fff001fefdc = t456;
    *(uint8_t*)0x7fff001fefdb = t457;
    *(uint8_t*)0x7fff001fefda = t458;
    *(uint8_t*)0x7fff001fefd9 = t459;
    *(uint64_t*)0x7fff001fefd8 = v8242;

    // 0x1403918e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1403918ee;

    // 0x1403918f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1403918fa;

    // 0x6b2c83839358d7fd: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t460;
    *(uint8_t*)0x6b2c83839358d7fd = t460;

    // 0x6b2c83839358d7ff: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t461;
    *(uint8_t*)0x6b2c83839358d7fd = t461;

    // 0x6b2c83839358d801: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t462;
    *(uint8_t*)0x6b2c83839358d7fd = t462;

    // 0x6b2c83839358d803: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t463;
    *(uint8_t*)0x6b2c83839358d7fd = t463;

    // 0x6b2c83839358d805: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t464;
    *(uint8_t*)0x6b2c83839358d7fd = t464;

    // 0x6b2c83839358d807: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t465;
    *(uint8_t*)0x6b2c83839358d7fd = t465;

    // 0x6b2c83839358d809: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t466;
    *(uint8_t*)0x6b2c83839358d7fd = t466;

    // 0x6b2c83839358d80b: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t467;
    *(uint8_t*)0x6b2c83839358d7fd = t467;

    // 0x6b2c83839358d80d: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t468;
    *(uint8_t*)0x6b2c83839358d7fd = t468;

    // 0x6b2c83839358d80f: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t469;
    *(uint8_t*)0x6b2c83839358d7fd = t469;

    // 0x6b2c83839358d811: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t470;
    *(uint8_t*)0x6b2c83839358d7fd = t470;

    // 0x6b2c83839358d813: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t471;
    *(uint8_t*)0x6b2c83839358d7fd = t471;

    // 0x6b2c83839358d815: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t472;
    *(uint8_t*)0x6b2c83839358d7fd = t472;

    // 0x6b2c83839358d817: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t473;
    *(uint8_t*)0x6b2c83839358d7fd = t473;

    // 0x6b2c83839358d819: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t474;
    *(uint8_t*)0x6b2c83839358d7fd = t474;

    // 0x6b2c83839358d81b: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t475;
    *(uint8_t*)0x6b2c83839358d7fd = t475;

    // 0x6b2c83839358d81d: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t476;
    *(uint8_t*)0x6b2c83839358d7fd = t476;

    // 0x6b2c83839358d81f: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t477;
    *(uint8_t*)0x6b2c83839358d7fd = t477;

    // 0x6b2c83839358d821: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t478;
    *(uint8_t*)0x6b2c83839358d7fd = t478;

    // 0x6b2c83839358d823: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t479;
    *(uint8_t*)0x6b2c83839358d7fd = t479;

    // 0x6b2c83839358d825: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t480;
    *(uint8_t*)0x6b2c83839358d7fd = t480;

    // 0x6b2c83839358d827: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t481;
    *(uint8_t*)0x6b2c83839358d7fd = t481;

    // 0x6b2c83839358d829: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t482;
    *(uint8_t*)0x6b2c83839358d7fd = t482;

    // 0x6b2c83839358d82b: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t483;
    *(uint8_t*)0x6b2c83839358d7fd = t483;

    // 0x6b2c83839358d82d: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t484;
    *(uint8_t*)0x6b2c83839358d7fd = t484;

    // 0x6b2c83839358d82f: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t485;
    *(uint8_t*)0x6b2c83839358d7fd = t485;

    // 0x6b2c83839358d831: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t486;
    *(uint8_t*)0x6b2c83839358d7fd = t486;

    // 0x6b2c83839358d833: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t487;
    *(uint8_t*)0x6b2c83839358d7fd = t487;

    // 0x6b2c83839358d835: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t488;
    *(uint8_t*)0x6b2c83839358d7fd = t488;

    // 0x6b2c83839358d837: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t489;
    *(uint8_t*)0x6b2c83839358d7fd = t489;

    // 0x6b2c83839358d839: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t490;
    *(uint8_t*)0x6b2c83839358d7fd = t490;

    // 0x6b2c83839358d83b: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t491;
    *(uint8_t*)0x6b2c83839358d7fd = t491;

    // 0x6b2c83839358d83d: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t492;
    *(uint8_t*)0x6b2c83839358d7fd = t492;

    // 0x6b2c83839358d83f: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t493;
    *(uint8_t*)0x6b2c83839358d7fd = t493;

    // 0x6b2c83839358d841: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t494;
    *(uint8_t*)0x6b2c83839358d7fd = t494;

    // 0x6b2c83839358d843: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t495;
    *(uint8_t*)0x6b2c83839358d7fd = t495;

    // 0x6b2c83839358d845: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t496;
    *(uint8_t*)0x6b2c83839358d7fd = t496;

    // 0x6b2c83839358d847: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t497;
    *(uint8_t*)0x6b2c83839358d7fd = t497;

    // 0x6b2c83839358d849: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t498;
    *(uint8_t*)0x6b2c83839358d7fd = t498;

    // 0x6b2c83839358d84b: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t499;
    *(uint8_t*)0x6b2c83839358d7fd = t499;

    // 0x6b2c83839358d84d: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t500;
    *(uint8_t*)0x6b2c83839358d7fd = t500;

    // 0x6b2c83839358d84f: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t501;
    *(uint8_t*)0x6b2c83839358d7fd = t501;

    // 0x6b2c83839358d851: add byte ptr [rax], al
    *(uint8_t*)0x6b2c83839358d7fd = t502;
    *(uint8_t*)0x6b2c83839358d7fd = t502;
```
