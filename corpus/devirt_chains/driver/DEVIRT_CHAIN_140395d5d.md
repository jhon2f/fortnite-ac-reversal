# Devirtualized pseudocode — chain driver_140395d5d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140395d5d` |
| seed | `0xf7115a253505a1e1` |
| insns_emulated | `3437` |
| expected_insns | `989` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x722a86cd386585d9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 924 |
| raw mem_writes | 6052 |
| stmts after lifting | 2288 |
| constant-only writes before fold | 1175 |
| constant-only writes after fold  | 1175 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 597 |
| CSE duplicate RHS avoided | 107 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x722a86cd38657335
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x722a86cd386585db
```

## CSE common sub-expressions

```
    t1 = (v5087 ^ v5083)
    t2 = (v5089 * v5083)
    t3 = (v5100 >> 0x3c)
    t4 = (v5109 >> 0x20)
    t5 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
    t6 = (v5118 ^ v5096)
    t7 = (v5137 * v5083)
    t8 = (v5150 ^ v5148)
    t9 = (v5152 * v5148)
   t10 = (v5163 >> 0x3c)
   t11 = (v5172 >> 0x20)
   t12 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t13 = (v5181 ^ v5159)
   t14 = (v5188 * v5148)
   t15 = (v5144 ^ v5195)
   t16 = (v5208 ^ v5206)
   t17 = (v5212 * v5206)
   t18 = (v5223 >> 0x3c)
   t19 = (v5232 >> 0x20)
   t20 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
   t21 = (v5248 ^ v5199)
   t22 = (v5241 ^ v5219)
   t23 = (v5257 * v5206)
   t24 = (v5264 ^ v5195)
   t25 = (v5275 ^ v5268)
   t26 = (v5277 | v5250)
   t27 = concat(extract<63:8>(v5324), ((v5329 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v5324), (((v5329 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v5342 ^ v5340)
   t30 = (v5344 * v5340)
   t31 = (v5355 >> 0x3c)
   t32 = (v5364 >> 0x20)
   t33 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t34 = (v5373 ^ v5351)
   t35 = (v5380 * v5340)
   t36 = (v5387 ^ v5195)
   t37 = concat(0x0, ((v5406 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5413)
   t39 = zext<?>(v5416)
   t40 = (v5428 ^ v5426)
   t41 = (v5430 * v5426)
   t42 = (v5441 >> 0x3c)
   t43 = (v5450 >> 0x20)
   t44 = (v5452 >> (zext<64>(extract<7:0>(v5443)) & 0x3f))
   t45 = (v5459 ^ v5437)
   t46 = (v5466 * v5426)
   t47 = (v5473 ^ v5195)
   t48 = (v5495 - v5129)
   t49 = (v5497 - v5320)
   t50 = (v5513 + v5505)
   t51 = (v5527 ^ v5523)
   t52 = (v5529 * v5523)
   t53 = (v5540 >> 0x3c)
   t54 = (v5549 >> 0x20)
   t55 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
   t56 = (v5567 ^ v5565)
   t57 = (v5571 * v5565)
   t58 = (v5582 >> 0x3c)
   t59 = (v5591 >> 0x20)
   t60 = (v5593 >> (zext<64>(extract<7:0>(v5584)) & 0x3f))
   t61 = (v5558 ^ v5536)
   t62 = (v5607 * v5523)
   t63 = (v5600 ^ v5578)
   t64 = (v5618 * v5565)
   t65 = (v5614 ^ v5625)
   t66 = (v5636 ^ v5629)
   t67 = (v5647 ^ v5645)
   t68 = (v5649 * v5645)
   t69 = (v5660 >> 0x3c)
   t70 = (v5669 >> 0x20)
   t71 = (v5671 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
   t72 = (v5678 ^ v5656)
   t73 = (v5685 * v5645)
   t74 = (v5692 ^ v5625)
   t75 = (v5703 ^ v5696)
   t76 = (v5714 ^ v5712)
   t77 = (v5718 * v5712)
   t78 = (v5729 >> 0x3c)
   t79 = (v5738 >> 0x20)
   t80 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t81 = (v5705 | v5638)
   t82 = (v5747 ^ v5725)
   t83 = (v5761 * v5712)
   t84 = (v5768 ^ v5625)
   t85 = (v5779 ^ v5772)
   t86 = (v5515 * v5424)
   t87 = (v5320 + v5801)
   t88 = (v5816 + v5129)
   t89 = (v5826 - v5818)
   t90 = (v5781 | v5754)
   t91 = concat(0x0, ((v5858 == 1) ? 0x1 : 0x0))
   t92 = (v5875 ^ v5873)
   t93 = (v5877 * v5873)
   t94 = (v5888 >> 0x3c)
   t95 = (v5897 >> 0x20)
   t96 = (v5899 >> (zext<64>(extract<7:0>(v5890)) & 0x3f))
   t97 = (v5906 ^ v5884)
   t98 = (v5913 * v5873)
   t99 = (v5920 ^ v5625)
  t100 = (v5942 - v5129)
  t101 = (v5944 - v5320)
  t102 = (v5952 - v5801)
  t103 = (v5976 + v5968)
  t104 = (v5818 + v2794)
  t105 = (v6044 * v6040)
  t106 = (v6050 * v6040)
  t107 = (v6046 + v6038)
  t108 = (v6064 | v5307)
  t109 = (v6103 - v6038)
  t110 = (v6096 + v6105)
  t111 = (v6105 + v6121)
  t112 = (v6123 * v6066)
  t113 = (v6056 + v6131)
  t114 = (v6113 - v6131)
  t115 = (v6151 - v6131)
  t116 = (v6217 & v6038)
  t117 = (v6219 + v6219)
  t118 = (v6234 + v6038)
  t119 = (v6236 - v6226)
  t120 = (v6244 & v6254)
  t121 = (v6265 >> 0x28)
  t122 = (v6274 >> 0x27)
  t123 = zext<?>(v6283)
  t124 = zext<?>(v6301)
  t125 = (v6246 & v6254)
  t126 = zext<?>(v6325)
  t127 = zext<?>(v6368)
  t128 = (v6369 << 0x28)
  t129 = (v6377 | v6310)
  t130 = concat(extract<63:8>(v6310), 0x1)
  t131 = concat(extract<63:8>(v6310), 0x43)
  t132 = (v6429 - v6263)
  t133 = (v6439 + v6263)
  t134 = (v6473 - v6464)
  t135 = (v6483 + v6475)
  t136 = (v6495 + v6503)
  t137 = (v6526 - v6528)
  t138 = (v6538 + v6528)
  t139 = (v6528 - v6384)
  t140 = (v6569 + v6384)
  t141 = (v6682 - v6675)
  t142 = (v6692 + v6675)
  t143 = (v6774 * v6066)
  t144 = (v6752 + v6782)
  t145 = (v6786 - v6782)
  t146 = (v6719 + v6794)
  t147 = (v6818 - v6794)
  t148 = (v6882 - v6875)
  t149 = (v6892 + v6884)
  t150 = (v6904 + v6912)
  t151 = (v6933 - v6935)
  t152 = (v6029 | v6066)
  t153 = (v6952 * v6937)
  t154 = (v6963 - v6959)
  t155 = (v6979 + v6971)
  t156 = (v6937 - v6959)
  t157 = (v6959 + v6935)
  t158 = (v7046 - v7044)
  t159 = (v7056 + v7044)
  t160 = concat(extract<63:8>(v7005), 0x0)
  t161 = (0xfffffffffffe292b + (v7086 + v7088))
  t162 = concat(extract<63:8>(v7192), 0x1)
  t163 = concat(extract<63:8>(v7192), 0x0)
  t164 = (v7283 * v7276)
  t165 = (v7289 + v7285)
  t166 = (v7291 * v3052)
  t167 = (v7314 - v6384)
  t168 = (v7324 + v6384)
  t169 = (v7356 * v7044)
  t170 = (v7347 * v7044)
  t171 = (v7368 * v7366)
  t172 = (v7370 + v7358)
  t173 = (v7382 * v7044)
  t174 = (v7384 + v4247)
  t175 = (v7362 * v7354)
  t176 = (v7044 * v7366)
  t177 = (v7388 + v7396)
  t178 = (v7400 + v7396)
  t179 = (v7523 - v7491)
  t180 = (v7541 + v7533)
  t181 = (v7543 * v7551)
  t182 = (v7557 - v7491)
  t183 = (v7567 - v7553)
  t184 = (v7583 + v7575)
  t185 = (v7601 + v7553)
  t186 = (v7617 + v7609)
  t187 = (v7688 * v7551)
  t188 = (v7678 - v7690)
  t189 = (v7702 + v7694)
  t190 = (v7716 + v7686)
  t191 = (v7744 + v7690)
  t192 = (v7776 + v7768)
  t193 = (v7778 + v7090)
  t194 = extract<63:56>(v2048)
  t195 = extract<55:48>(v2048)
  t196 = extract<47:40>(v2048)
  t197 = extract<39:32>(v2048)
  t198 = extract<31:24>(v2048)
  t199 = extract<23:16>(v2048)
  t200 = extract<15:8>(v2048)
  t201 = extract<63:56>(v2050)
  t202 = extract<55:48>(v2050)
  t203 = extract<47:40>(v2050)
  t204 = extract<39:32>(v2050)
  t205 = extract<31:24>(v2050)
  t206 = extract<23:16>(v2050)
  t207 = extract<15:8>(v2050)
  t208 = extract<63:56>(v2054)
  t209 = extract<55:48>(v2054)
  t210 = extract<47:40>(v2054)
  t211 = extract<39:32>(v2054)
  t212 = extract<31:24>(v2054)
  t213 = extract<23:16>(v2054)
  t214 = extract<15:8>(v2054)
  t215 = extract<63:56>(v2058)
  t216 = extract<55:48>(v2058)
  t217 = extract<47:40>(v2058)
  t218 = extract<39:32>(v2058)
  t219 = extract<31:24>(v2058)
  t220 = extract<23:16>(v2058)
  t221 = extract<15:8>(v2058)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2051)
  t230 = extract<55:48>(v2051)
  t231 = extract<47:40>(v2051)
  t232 = extract<39:32>(v2051)
  t233 = extract<31:24>(v2051)
  t234 = extract<23:16>(v2051)
  t235 = extract<15:8>(v2051)
  t236 = extract<63:56>(v2053)
  t237 = extract<55:48>(v2053)
  t238 = extract<47:40>(v2053)
  t239 = extract<39:32>(v2053)
  t240 = extract<31:24>(v2053)
  t241 = extract<23:16>(v2053)
  t242 = extract<15:8>(v2053)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2057)
  t251 = extract<55:48>(v2057)
  t252 = extract<47:40>(v2057)
  t253 = extract<39:32>(v2057)
  t254 = extract<31:24>(v2057)
  t255 = extract<23:16>(v2057)
  t256 = extract<15:8>(v2057)
  t257 = extract<63:56>(v2403)
  t258 = extract<55:48>(v2403)
  t259 = extract<47:40>(v2403)
  t260 = extract<39:32>(v2403)
  t261 = extract<31:24>(v2403)
  t262 = extract<23:16>(v2403)
  t263 = extract<15:8>(v2403)
  t264 = extract<63:56>(v2059)
  t265 = extract<55:48>(v2059)
  t266 = extract<47:40>(v2059)
  t267 = extract<39:32>(v2059)
  t268 = extract<31:24>(v2059)
  t269 = extract<23:16>(v2059)
  t270 = extract<15:8>(v2059)
  t271 = extract<63:56>(v2049)
  t272 = extract<55:48>(v2049)
  t273 = extract<47:40>(v2049)
  t274 = extract<39:32>(v2049)
  t275 = extract<31:24>(v2049)
  t276 = extract<23:16>(v2049)
  t277 = extract<15:8>(v2049)
  t278 = extract<63:56>(v2807)
  t279 = extract<55:48>(v2807)
  t280 = extract<47:40>(v2807)
  t281 = extract<39:32>(v2807)
  t282 = extract<31:24>(v2807)
  t283 = extract<23:16>(v2807)
  t284 = extract<15:8>(v2807)
  t285 = extract<63:56>(v2820)
  t286 = extract<55:48>(v2820)
  t287 = extract<47:40>(v2820)
  t288 = extract<39:32>(v2820)
  t289 = extract<31:24>(v2820)
  t290 = extract<23:16>(v2820)
  t291 = extract<15:8>(v2820)
  t292 = extract<63:56>(v2942)
  t293 = extract<55:48>(v2942)
  t294 = extract<47:40>(v2942)
  t295 = extract<39:32>(v2942)
  t296 = extract<31:24>(v2942)
  t297 = extract<23:16>(v2942)
  t298 = extract<15:8>(v2942)
  t299 = extract<63:56>(v2961)
  t300 = extract<55:48>(v2961)
  t301 = extract<47:40>(v2961)
  t302 = extract<39:32>(v2961)
  t303 = extract<31:24>(v2961)
  t304 = extract<23:16>(v2961)
  t305 = extract<15:8>(v2961)
  t306 = extract<63:56>(v2987)
  t307 = extract<55:48>(v2987)
  t308 = extract<47:40>(v2987)
  t309 = extract<39:32>(v2987)
  t310 = extract<31:24>(v2987)
  t311 = extract<23:16>(v2987)
  t312 = extract<15:8>(v2987)
  t313 = extract<63:56>(v3013)
  t314 = extract<55:48>(v3013)
  t315 = extract<47:40>(v3013)
  t316 = extract<39:32>(v3013)
  t317 = extract<31:24>(v3013)
  t318 = extract<23:16>(v3013)
  t319 = extract<15:8>(v3013)
  t320 = extract<63:56>(v3026)
  t321 = extract<55:48>(v3026)
  t322 = extract<47:40>(v3026)
  t323 = extract<39:32>(v3026)
  t324 = extract<31:24>(v3026)
  t325 = extract<23:16>(v3026)
  t326 = extract<15:8>(v3026)
  t327 = extract<63:56>(v3039)
  t328 = extract<55:48>(v3039)
  t329 = extract<47:40>(v3039)
  t330 = extract<39:32>(v3039)
  t331 = extract<31:24>(v3039)
  t332 = extract<23:16>(v3039)
  t333 = extract<15:8>(v3039)
  t334 = extract<63:56>(v3052)
  t335 = extract<55:48>(v3052)
  t336 = extract<47:40>(v3052)
  t337 = extract<39:32>(v3052)
  t338 = extract<31:24>(v3052)
  t339 = extract<23:16>(v3052)
  t340 = extract<15:8>(v3052)
  t341 = extract<63:56>(v3065)
  t342 = extract<55:48>(v3065)
  t343 = extract<47:40>(v3065)
  t344 = extract<39:32>(v3065)
  t345 = extract<31:24>(v3065)
  t346 = extract<23:16>(v3065)
  t347 = extract<15:8>(v3065)
  t348 = extract<63:56>(v3078)
  t349 = extract<55:48>(v3078)
  t350 = extract<47:40>(v3078)
  t351 = extract<39:32>(v3078)
  t352 = extract<31:24>(v3078)
  t353 = extract<23:16>(v3078)
  t354 = extract<15:8>(v3078)
  t355 = (v5391 - v5398)
  t356 = (((v5329 == 1) ? 0x1 : 0x0) & 0x1)
  t357 = zext<?>(v5412)
  t358 = (extract<31:0>(v5410) & v5413)
  t359 = extract<63:56>(v5477)
  t360 = extract<55:48>(v5477)
  t361 = extract<47:40>(v5477)
  t362 = extract<39:32>(v5477)
  t363 = extract<31:24>(v5477)
  t364 = extract<23:16>(v5477)
  t365 = extract<15:8>(v5477)
  t366 = extract<63:56>(v5424)
  t367 = extract<55:48>(v5424)
  t368 = extract<47:40>(v5424)
  t369 = extract<39:32>(v5424)
  t370 = extract<31:24>(v5416)
  t371 = extract<23:16>(v5416)
  t372 = extract<15:8>(v5416)
  t373 = extract<63:56>(v5924)
  t374 = extract<55:48>(v5924)
  t375 = extract<47:40>(v5924)
  t376 = extract<39:32>(v5924)
  t377 = extract<31:24>(v5924)
  t378 = extract<23:16>(v5924)
  t379 = extract<15:8>(v5924)
  t380 = extract<63:56>(v6008)
  t381 = extract<55:48>(v6008)
  t382 = extract<47:40>(v6008)
  t383 = extract<39:32>(v6008)
  t384 = extract<31:24>(v6008)
  t385 = extract<23:16>(v6008)
  t386 = extract<15:8>(v6008)
  t387 = extract<63:56>(v6198)
  t388 = extract<55:48>(v6198)
  t389 = extract<47:40>(v6198)
  t390 = extract<39:32>(v6198)
  t391 = extract<31:24>(v6198)
  t392 = extract<23:16>(v6198)
  t393 = extract<15:8>(v6198)
  t394 = (extract<31:0>(v6276) & 0xfb832f)
  t395 = (v6256 - v6291)
  t396 = (extract<31:0>(v6267) + zext<?>(v6295))
  t397 = (v6256 - v6310)
  t398 = (v6301 - (v6283 + zext<?>(v6319)))
  t399 = (v6325 + 0x7dc197)
  t400 = extract<63:56>(v6443)
  t401 = extract<55:48>(v6443)
  t402 = extract<47:40>(v6443)
  t403 = extract<39:32>(v6443)
  t404 = extract<31:24>(v6443)
  t405 = extract<23:16>(v6443)
  t406 = extract<15:8>(v6443)
  t407 = extract<63:56>(v6507)
  t408 = extract<55:48>(v6507)
  t409 = extract<47:40>(v6507)
  t410 = extract<39:32>(v6507)
  t411 = extract<31:24>(v6507)
  t412 = extract<23:16>(v6507)
  t413 = extract<15:8>(v6507)
  t414 = extract<63:56>(v6542)
  t415 = extract<55:48>(v6542)
  t416 = extract<47:40>(v6542)
  t417 = extract<39:32>(v6542)
  t418 = extract<31:24>(v6542)
  t419 = extract<23:16>(v6542)
  t420 = extract<15:8>(v6542)
  t421 = extract<63:56>(v6696)
  t422 = extract<55:48>(v6696)
  t423 = extract<47:40>(v6696)
  t424 = extract<39:32>(v6696)
  t425 = extract<31:24>(v6696)
  t426 = extract<23:16>(v6696)
  t427 = extract<15:8>(v6696)
  t428 = extract<63:56>(v6854)
  t429 = extract<55:48>(v6854)
  t430 = extract<47:40>(v6854)
  t431 = extract<39:32>(v6854)
  t432 = extract<31:24>(v6854)
  t433 = extract<23:16>(v6854)
  t434 = extract<15:8>(v6854)
  t435 = extract<63:56>(v7090)
  t436 = extract<55:48>(v7090)
  t437 = extract<47:40>(v7090)
  t438 = extract<39:32>(v7090)
  t439 = extract<31:24>(v7090)
  t440 = extract<23:16>(v7090)
  t441 = extract<15:8>(v7090)
  t442 = extract<63:56>(v7116)
  t443 = extract<55:48>(v7116)
  t444 = extract<47:40>(v7116)
  t445 = extract<39:32>(v7116)
  t446 = extract<31:24>(v7116)
  t447 = extract<23:16>(v7116)
  t448 = extract<15:8>(v7116)
  t449 = extract<63:56>(v6573)
  t450 = extract<55:48>(v6573)
  t451 = extract<47:40>(v6573)
  t452 = extract<39:32>(v6573)
  t453 = extract<31:24>(v6573)
  t454 = extract<23:16>(v6573)
  t455 = extract<15:8>(v6573)
  t456 = extract<63:56>(v7140)
  t457 = extract<55:48>(v7140)
  t458 = extract<47:40>(v7140)
  t459 = extract<39:32>(v7140)
  t460 = extract<31:24>(v7140)
  t461 = extract<23:16>(v7140)
  t462 = extract<15:8>(v7140)
  t463 = extract<63:56>(v7153)
  t464 = extract<55:48>(v7153)
  t465 = extract<47:40>(v7153)
  t466 = extract<39:32>(v7153)
  t467 = extract<31:24>(v7153)
  t468 = extract<23:16>(v7153)
  t469 = extract<15:8>(v7153)
  t470 = extract<63:56>(v7166)
  t471 = extract<55:48>(v7166)
  t472 = extract<47:40>(v7166)
  t473 = extract<39:32>(v7166)
  t474 = extract<31:24>(v7166)
  t475 = extract<23:16>(v7166)
  t476 = extract<15:8>(v7166)
  t477 = extract<63:56>(v7179)
  t478 = extract<55:48>(v7179)
  t479 = extract<47:40>(v7179)
  t480 = extract<39:32>(v7179)
  t481 = extract<31:24>(v7179)
  t482 = extract<23:16>(v7179)
  t483 = extract<15:8>(v7179)
  t484 = extract<63:56>(v7192)
  t485 = extract<55:48>(v7192)
  t486 = extract<47:40>(v7192)
  t487 = extract<39:32>(v7192)
  t488 = extract<31:24>(v7192)
  t489 = extract<23:16>(v7192)
  t490 = extract<15:8>(v7192)
  t491 = extract<63:56>(v6916)
  t492 = extract<55:48>(v6916)
  t493 = extract<47:40>(v6916)
  t494 = extract<39:32>(v6916)
  t495 = extract<31:24>(v6916)
  t496 = extract<23:16>(v6916)
  t497 = extract<15:8>(v6916)
  t498 = extract<63:56>(v7033)
  t499 = extract<55:48>(v7033)
  t500 = extract<47:40>(v7033)
  t501 = extract<39:32>(v7033)
  t502 = extract<31:24>(v7033)
  t503 = extract<23:16>(v7033)
  t504 = extract<15:8>(v7033)
  t505 = extract<63:56>(v7060)
  t506 = extract<55:48>(v7060)
  t507 = extract<47:40>(v7060)
  t508 = extract<39:32>(v7060)
  t509 = extract<31:24>(v7060)
  t510 = extract<23:16>(v7060)
  t511 = extract<15:8>(v7060)
  t512 = extract<63:56>(v7299)
  t513 = extract<55:48>(v7299)
  t514 = extract<47:40>(v7299)
  t515 = extract<39:32>(v7299)
  t516 = extract<31:24>(v7299)
  t517 = extract<23:16>(v7299)
  t518 = extract<15:8>(v7299)
  t519 = extract<63:56>(v7328)
  t520 = extract<55:48>(v7328)
  t521 = extract<47:40>(v7328)
  t522 = extract<39:32>(v7328)
  t523 = extract<31:24>(v7328)
  t524 = extract<23:16>(v7328)
  t525 = extract<15:8>(v7328)
  t526 = extract<63:56>(v7444)
  t527 = extract<55:48>(v7444)
  t528 = extract<47:40>(v7444)
  t529 = extract<39:32>(v7444)
  t530 = extract<31:24>(v7444)
  t531 = extract<23:16>(v7444)
  t532 = extract<15:8>(v7444)
  t533 = extract<63:56>(v7633)
  t534 = extract<55:48>(v7633)
  t535 = extract<47:40>(v7633)
  t536 = extract<39:32>(v7633)
  t537 = extract<31:24>(v7633)
  t538 = extract<23:16>(v7633)
  t539 = extract<15:8>(v7633)
  t540 = extract<7:0>(v7854)
  t541 = (0x2 * extract<7:0>(v7854))
  t542 = (0x3 * extract<7:0>(v7854))
  t543 = (0x4 * extract<7:0>(v7854))
  t544 = (0x5 * extract<7:0>(v7854))
  t545 = (0x6 * extract<7:0>(v7854))
  t546 = (0x7 * extract<7:0>(v7854))
  t547 = (0x8 * extract<7:0>(v7854))
  t548 = (0x9 * extract<7:0>(v7854))
  t549 = (0xa * extract<7:0>(v7854))
  t550 = (0xb * extract<7:0>(v7854))
  t551 = (0xc * extract<7:0>(v7854))
  t552 = (0xd * extract<7:0>(v7854))
  t553 = (0xe * extract<7:0>(v7854))
  t554 = (0xf * extract<7:0>(v7854))
  t555 = (0x10 * extract<7:0>(v7854))
  t556 = (0x11 * extract<7:0>(v7854))
  t557 = (0x12 * extract<7:0>(v7854))
  t558 = (0x13 * extract<7:0>(v7854))
  t559 = (0x14 * extract<7:0>(v7854))
  t560 = (0x15 * extract<7:0>(v7854))
  t561 = (0x16 * extract<7:0>(v7854))
  t562 = (0x17 * extract<7:0>(v7854))
  t563 = (0x18 * extract<7:0>(v7854))
  t564 = (0x19 * extract<7:0>(v7854))
  t565 = (0x1a * extract<7:0>(v7854))
  t566 = (0x1b * extract<7:0>(v7854))
  t567 = (0x1c * extract<7:0>(v7854))
  t568 = (0x1d * extract<7:0>(v7854))
  t569 = (0x1e * extract<7:0>(v7854))
  t570 = (0x1f * extract<7:0>(v7854))
  t571 = (0x20 * extract<7:0>(v7854))
  t572 = (0x21 * extract<7:0>(v7854))
  t573 = (0x22 * extract<7:0>(v7854))
  t574 = (0x23 * extract<7:0>(v7854))
  t575 = (0x24 * extract<7:0>(v7854))
  t576 = (0x25 * extract<7:0>(v7854))
  t577 = (0x26 * extract<7:0>(v7854))
  t578 = (0x27 * extract<7:0>(v7854))
  t579 = (0x28 * extract<7:0>(v7854))
  t580 = (0x29 * extract<7:0>(v7854))
  t581 = (0x2a * extract<7:0>(v7854))
  t582 = (0x2b * extract<7:0>(v7854))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14234dcf7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b1a546: mov rbp, rsp
    rbp = v2770;

    // 0x141b1a550: mov rdi, r12
    rdi = v2673;

    // 0x141b1a553: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b1a55e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b1a56a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b1a57f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141b1a58b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141b1a5e4: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x141b1a5f7: mov r8, qword ptr [rdi + 0x88]
    r8 = v2058;

    // 0x141b1a605: mov rdx, qword ptr [rdi + 0xc0]
    rdx = v2390;

    // 0x141b1a613: mov rdx, qword ptr [rdi + 0xe8]
    rdx = v2051;

    // 0x141b1a61e: mov rdx, qword ptr [rdi + 0xf0]
    rdx = v2406;

    // 0x141b1a629: mov r15, qword ptr [rdi + 0xf8]
    r15 = v2053;

    // 0x141b1a637: mov r14, qword ptr [rdi + 0x100]
    r14 = v2055;

    // 0x141b1a642: mov r10, qword ptr [rdi + 0x120]
    r10 = v2057;

    // 0x141b1a650: mov r11, qword ptr [rdi + 0x150]
    r11 = v2403;

    // 0x141b1a65e: mov r9, qword ptr [rdi + 0x158]
    r9 = v2059;

    // 0x141b1a669: mov rdx, qword ptr [rdi + 0x170]
    rdx = v2049;

    // 0x141b1a6e6: mov rax, qword ptr [rbp - 0x40]
    rax = v2833;

    // 0x141b1a7a3: mov r15, rcx
    r15 = v2892;

    // 0x141b1a7eb: mov r11, qword ptr [rbp - 0x88]
    r11 = v2974;

    // 0x141b1a7f2: mov rsi, r11
    rsi = v3505;

    // 0x141b1a815: mov r8, qword ptr [rbp - 0x18]
    r8 = v2846;

    // 0x141b1a884: mov rcx, r12
    rcx = v2894;

    // 0x141b1a8a4: mov r10, r11
    r10 = v3505;

    // 0x141b1a8ad: imul rdi, r14
    rdi = v3681;

    // 0x141b1a8c8: add rdi, rcx
    rdi = v3738;

    // 0x141b1a8cb: mov rcx, qword ptr [rdx + r12]
    rcx = v3554;

    // 0x141b1a8e0: mov r8, qword ptr [rcx + rdi]
    r8 = v3554;

    // 0x141b1a8e4: mov rdx, r12
    rdx = v2894;

    // 0x141b1a8e7: mov rsi, r12
    rsi = v2894;

    // 0x141b1a8ed: imul rdx, r14
    rdx = v3779;

    // 0x141b1a93a: imul rdx, r12
    rdx = v3851;

    // 0x141b1a967: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3000;

    // 0x141b1a96b: mov rax, rdi
    rax = v3943;

    // 0x141b1a97f: mov rcx, rax
    rcx = v3956;

    // 0x141b1a982: mov rsi, rdx
    rsi = v3957;

    // 0x141b1a99f: add rax, rcx
    rax = v3961;

    // 0x141b1a9b1: add r10, r10
    r10 = v3999;

    // 0x141b1a9be: lea rcx, [rax + rsi]
    rcx = v4014;

    // 0x141b1a9c2: mov rdi, rcx
    rdi = v4016;

    // 0x141b1a9c5: sub rcx, r10
    rcx = v4016;

    // 0x141b1a9cb: mov r10, rax
    r10 = v3981;

    // 0x141b1aa16: mov r12, rbx
    r12 = v2859;

    // 0x141b1aa1f: mov rbx, rdx
    rbx = v4135;

    // 0x141b1aa33: mov rdi, r8
    rdi = v3773;

    // 0x141b1aa3d: mov rcx, rdi
    rcx = v4193;

    // 0x141b1aa44: mov rdx, rdi
    rdx = v4193;

    // 0x141b1aa6c: mov rsi, r8
    rsi = v3773;

    // 0x141b1aa6f: mov r13, r8
    r13 = v3773;

    // 0x141b1aa79: mov rcx, rsi
    rcx = v4256;

    // 0x141b1aa80: mov r8, rsi
    r8 = v4256;

    // 0x141b1aa94: mov r10, r13
    r10 = v4247;

    // 0x141b1aa9e: mov rcx, r10
    rcx = v4296;

    // 0x141b1aaa5: mov r11, r10
    r11 = v4296;

    // 0x141b1aadb: mov rsi, r13
    rsi = v4247;

    // 0x141b1aae5: mov rcx, rsi
    rcx = v4385;

    // 0x141b1aaec: mov r10, rsi
    r10 = v4385;

    // 0x141b1ab11: add r9, rbx
    r9 = v4169;

    // 0x141b1ab45: mov r10, r13
    r10 = v4247;

    // 0x141b1ab4f: mov rcx, r10
    rcx = v4519;

    // 0x141b1ab56: mov r11, r10
    r11 = v4519;

    // 0x141b1ab7c: mov r8, rdx
    r8 = v4583;

    // 0x141b1ab89: mov r15, qword ptr [rbp - 0x20]
    r15 = v3000;

    // 0x141b1ab8d: mov r10, r15
    r10 = v4589;

    // 0x141b1ab90: xor r10, rdx
    r10 = v4587;

    // 0x141b1ab97: mov rcx, r10
    rcx = v4600;

    // 0x141b1ab9e: mov rdi, r10
    rdi = v4600;

    // 0x141b1abc0: mov r10, r15
    r10 = v4589;

    // 0x141b1abc3: xor r10, rsi
    r10 = v4658;

    // 0x141b1abca: mov rcx, r10
    rcx = v4669;

    // 0x141b1abd1: mov rdx, r10
    rdx = v4669;

    // 0x141b1abf2: mov r9, rcx
    r9 = v4718;

    // 0x141b1ac06: mov rdi, r15
    rdi = v4589;

    // 0x141b1ac09: xor rdi, rsi
    rdi = v4738;

    // 0x141b1ac10: mov rcx, rdi
    rcx = v4749;

    // 0x141b1ac17: mov r10, rdi
    r10 = v4749;

    // 0x141b1ac57: sub rsi, rax
    rsi = v4840;

    // 0x141b1ac61: imul rsi, rcx
    rsi = v4850;

    // 0x141b1ac65: mov rcx, r9
    rcx = v4725;

    // 0x141b1ac79: mov r9, r15
    r9 = v4589;

    // 0x141b1ac7c: mov r11, r15
    r11 = v4589;

    // 0x141b1ac7f: xor r11, r10
    r11 = v4873;

    // 0x141b1ac86: mov rcx, r11
    rcx = v4886;

    // 0x141b1ac8d: mov r15, r11
    r15 = v4886;

    // 0x141b1acc7: mov r8, rdi
    r8 = v4966;

    // 0x141b1acd8: mov r10, r9
    r10 = v4875;

    // 0x141b1acdb: xor r10, rdi
    r10 = v4986;

    // 0x141b1ace2: mov rcx, r10
    rcx = v4997;

    // 0x141b1ace9: mov r9, r10
    r9 = v4997;

    // 0x141b1ad04: add rsi, rax
    rsi = v4858;

    // 0x141b1ad07: mov rax, r9
    rax = v5037;

    // 0x141b1ad24: mov r10, qword ptr [rbp - 0x60]
    r10 = v3065;

    // 0x141b1ad28: mov rdi, r10
    rdi = v5085;

    // 0x141b1ad2b: xor rdi, rax
    rdi = t1;

    // 0x141b1ad2e: imul rdi, rax
    rdi = t2;

    // 0x141b1ad32: mov rcx, rdi
    rcx = v5096;

    // 0x141b1ad35: shr rcx, 0x3c
    rcx = t3;

    // 0x141b1ad39: mov rdx, rdi
    rdx = v5096;

    // 0x141b1ad3c: shr rdx, 0x20
    rdx = t4;

    // 0x141b1ad40: shr rdx, cl
    rdx = t5;

    // 0x141b1ad47: add r14, rsi
    r14 = v5055;

    // 0x141b1ad4a: xor rdx, rdi
    rdx = t6;

    // 0x141b1ad4d: imul rdx, rax
    rdx = t7;

    // 0x141b1ad5b: mov rdi, r10
    rdi = v5085;

    // 0x141b1ad5e: xor rdi, rsi
    rdi = t8;

    // 0x141b1ad61: imul rdi, rsi
    rdi = t9;

    // 0x141b1ad65: mov rcx, rdi
    rcx = v5159;

    // 0x141b1ad68: shr rcx, 0x3c
    rcx = t10;

    // 0x141b1ad6c: mov rax, rdi
    rax = v5159;

    // 0x141b1ad6f: shr rax, 0x20
    rax = t11;

    // 0x141b1ad73: shr rax, cl
    rax = t12;

    // 0x141b1ad76: xor rax, rdi
    rax = t13;

    // 0x141b1ad79: imul rax, rsi
    rax = t14;

    // 0x141b1ad7d: xor rdx, rax
    rdx = t15;

    // 0x141b1ad8a: mov rdi, r10
    rdi = v5085;

    // 0x141b1ad8d: mov r8, r10
    r8 = v5085;

    // 0x141b1ad90: xor rdi, rsi
    rdi = t16;

    // 0x141b1ad93: imul rdi, rsi
    rdi = t17;

    // 0x141b1ad97: mov rcx, rdi
    rcx = v5219;

    // 0x141b1ad9a: shr rcx, 0x3c
    rcx = t18;

    // 0x141b1ad9e: mov r10, rdi
    r10 = v5219;

    // 0x141b1ada1: shr r10, 0x20
    r10 = t19;

    // 0x141b1ada5: shr r10, cl
    r10 = t20;

    // 0x141b1adb2: xor rcx, rdx
    rcx = t21;

    // 0x141b1adb5: xor r10, rdi
    r10 = t22;

    // 0x141b1adb8: imul r10, rsi
    r10 = t23;

    // 0x141b1adbc: xor r10, rax
    r10 = t24;

    // 0x141b1adc9: xor rdx, r10
    rdx = t25;

    // 0x141b1adcc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3819;

    // 0x141b1add5: mov r9, r12
    r9 = v4151;

    // 0x141b1aded: imul r10, rsi
    r10 = v5299;

    // 0x141b1adf1: or rdx, rcx
    rdx = t26;

    // 0x141b1adf4: sete dl
    rdx = t27;

    // 0x141b1adf7: and dl, dil
    rdx = t28;

    // 0x141b1ae04: mov rdi, r8
    rdi = v5210;

    // 0x141b1ae07: xor rdi, rsi
    rdi = t29;

    // 0x141b1ae0a: imul rdi, rsi
    rdi = t30;

    // 0x141b1ae0e: mov rcx, rdi
    rcx = v5351;

    // 0x141b1ae11: shr rcx, 0x3c
    rcx = t31;

    // 0x141b1ae15: mov r11, rdi
    r11 = v5351;

    // 0x141b1ae18: shr r11, 0x20
    r11 = t32;

    // 0x141b1ae1c: shr r11, cl
    r11 = t33;

    // 0x141b1ae1f: xor r11, rdi
    r11 = t34;

    // 0x141b1ae22: imul r11, rsi
    r11 = t35;

    // 0x141b1ae26: xor r11, rax
    r11 = t36;

    // 0x141b1ae3b: sete sil
    rsi = t37;

    // 0x141b1ae3f: movzx ecx, dl
    rcx = t38;

    // 0x141b1ae42: and esi, ecx
    rsi = t39;

    // 0x141b1ae44: mov rdi, rsi
    rdi = v5417;

    // 0x141b1ae51: mov rsi, r8
    rsi = v5210;

    // 0x141b1ae54: xor rsi, rdx
    rsi = t40;

    // 0x141b1ae57: imul rsi, rdx
    rsi = t41;

    // 0x141b1ae5b: mov rcx, rsi
    rcx = v5437;

    // 0x141b1ae5e: shr rcx, 0x3c
    rcx = t42;

    // 0x141b1ae62: mov r8, rsi
    r8 = v5437;

    // 0x141b1ae65: shr r8, 0x20
    r8 = t43;

    // 0x141b1ae69: shr r8, cl
    r8 = t44;

    // 0x141b1ae6c: xor r8, rsi
    r8 = t45;

    // 0x141b1ae6f: imul r8, rdx
    r8 = t46;

    // 0x141b1ae73: xor r8, rax
    r8 = t47;

    // 0x141b1ae7d: mov rcx, r8
    rcx = v5477;

    // 0x141b1ae80: sub rcx, r14
    rcx = t48;

    // 0x141b1ae83: sub rcx, r10
    rcx = t49;

    // 0x141b1ae90: add rax, rcx
    rax = t50;

    // 0x141b1ae9d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2987;

    // 0x141b1aea1: mov rbx, rdx
    rbx = v5525;

    // 0x141b1aea4: xor rbx, rsi
    rbx = t51;

    // 0x141b1aea7: imul rbx, rsi
    rbx = t52;

    // 0x141b1aeab: mov rcx, rbx
    rcx = v5536;

    // 0x141b1aeae: shr rcx, 0x3c
    rcx = t53;

    // 0x141b1aeb2: mov r11, rbx
    r11 = v5536;

    // 0x141b1aeb5: shr r11, 0x20
    r11 = t54;

    // 0x141b1aeb9: shr r11, cl
    r11 = t55;

    // 0x141b1aec6: mov r13, rdx
    r13 = v5525;

    // 0x141b1aec9: mov r8, rdx
    r8 = v5525;

    // 0x141b1aecc: xor r13, r15
    r13 = t56;

    // 0x141b1aecf: imul r13, r15
    r13 = t57;

    // 0x141b1aed3: mov rcx, r13
    rcx = v5578;

    // 0x141b1aed6: shr rcx, 0x3c
    rcx = t58;

    // 0x141b1aeda: mov rdx, r13
    rdx = v5578;

    // 0x141b1aedd: shr rdx, 0x20
    rdx = t59;

    // 0x141b1aee1: shr rdx, cl
    rdx = t60;

    // 0x141b1aee4: xor r11, rbx
    r11 = t61;

    // 0x141b1aee7: imul r11, rsi
    r11 = t62;

    // 0x141b1aeeb: xor rdx, r13
    rdx = t63;

    // 0x141b1aeee: imul rdx, r15
    rdx = t64;

    // 0x141b1aef2: xor r11, rdx
    r11 = t65;

    // 0x141b1aeff: xor rsi, r11
    rsi = t66;

    // 0x141b1af0c: mov rbx, r8
    rbx = v5569;

    // 0x141b1af0f: xor rbx, r11
    rbx = t67;

    // 0x141b1af12: imul rbx, r11
    rbx = t68;

    // 0x141b1af16: mov rcx, rbx
    rcx = v5656;

    // 0x141b1af19: shr rcx, 0x3c
    rcx = t69;

    // 0x141b1af1d: mov r15, rbx
    r15 = v5656;

    // 0x141b1af20: shr r15, 0x20
    r15 = t70;

    // 0x141b1af24: shr r15, cl
    r15 = t71;

    // 0x141b1af27: xor r15, rbx
    r15 = t72;

    // 0x141b1af2a: imul r15, r11
    r15 = t73;

    // 0x141b1af2e: xor r15, rdx
    r15 = t74;

    // 0x141b1af3b: xor r11, r15
    r11 = t75;

    // 0x141b1af48: mov r15, r8
    r15 = v5569;

    // 0x141b1af4b: mov r12, r8
    r12 = v5569;

    // 0x141b1af4e: xor r15, rbx
    r15 = t76;

    // 0x141b1af51: imul r15, rbx
    r15 = t77;

    // 0x141b1af55: mov rcx, r15
    rcx = v5725;

    // 0x141b1af58: shr rcx, 0x3c
    rcx = t78;

    // 0x141b1af5c: mov r13, r15
    r13 = v5725;

    // 0x141b1af5f: shr r13, 0x20
    r13 = t79;

    // 0x141b1af63: shr r13, cl
    r13 = t80;

    // 0x141b1af66: or r11, rsi
    r11 = t81;

    // 0x141b1af69: xor r13, r15
    r13 = t82;

    // 0x141b1af6c: imul r13, rbx
    r13 = t83;

    // 0x141b1af70: xor r13, rdx
    r13 = t84;

    // 0x141b1af7d: xor rcx, r13
    rcx = t85;

    // 0x141b1af80: mov r13, rdi
    r13 = v5424;

    // 0x141b1af8a: imul rax, rdi
    rax = t86;

    // 0x141b1af8e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3429;

    // 0x141b1af97: lea r15, [r10 + rax]
    r15 = t87;

    // 0x141b1af9b: add r15, r14
    r15 = t88;

    // 0x141b1afa8: sub rsi, r15
    rsi = t89;

    // 0x141b1afb7: or rcx, r11
    rcx = t90;

    // 0x141b1afbf: sete cl
    rcx = t91;

    // 0x141b1afc4: mov rdi, rcx
    rdi = v5864;

    // 0x141b1afd1: mov rbx, r12
    rbx = v5716;

    // 0x141b1afd4: xor rbx, r11
    rbx = t92;

    // 0x141b1afd7: imul rbx, r11
    rbx = t93;

    // 0x141b1afdb: mov rcx, rbx
    rcx = v5884;

    // 0x141b1afde: shr rcx, 0x3c
    rcx = t94;

    // 0x141b1afe2: mov r8, rbx
    r8 = v5884;

    // 0x141b1afe5: shr r8, 0x20
    r8 = t95;

    // 0x141b1afe9: shr r8, cl
    r8 = t96;

    // 0x141b1afec: xor r8, rbx
    r8 = t97;

    // 0x141b1afef: imul r8, r11
    r8 = t98;

    // 0x141b1aff3: xor r8, rdx
    r8 = t99;

    // 0x141b1affd: mov rcx, r8
    rcx = v5924;

    // 0x141b1b000: sub rcx, r14
    rcx = t100;

    // 0x141b1b003: sub rcx, r10
    rcx = t101;

    // 0x141b1b006: sub rcx, rax
    rcx = t102;

    // 0x141b1b009: sub rcx, rsi
    rcx = v5960;

    // 0x141b1b016: add rax, rcx
    rax = t103;

    // 0x141b1b019: add r15, qword ptr [rbp - 0x90]
    r15 = t104;

    // 0x141b1b020: add r15, rsi
    r15 = v5986;

    // 0x141b1b027: mov r10, rdi
    r10 = v5871;

    // 0x141b1b02a: add r15, rax
    r15 = v5994;

    // 0x141b1b034: mov r15, qword ptr [rbp - 0x78]
    r15 = v4966;

    // 0x141b1b038: or r15, qword ptr [rbp - 0x80]
    r15 = v4822;

    // 0x141b1b03c: mov rcx, r15
    rcx = v6029;

    // 0x141b1b03f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2807;

    // 0x141b1b046: imul rcx, rdi
    rcx = v6038;

    // 0x141b1b054: imul rax, rcx
    rax = t105;

    // 0x141b1b062: imul r8, rcx
    r8 = t106;

    // 0x141b1b066: add rax, rdi
    rax = t107;

    // 0x141b1b069: mov r12, r13
    r12 = v5788;

    // 0x141b1b06c: or r12, qword ptr [rbp - 0x70]
    r12 = t108;

    // 0x141b1b073: mov rbx, r9
    rbx = v5295;

    // 0x141b1b07c: mov r11, qword ptr [rbp - 0x100]
    r11 = v3758;

    // 0x141b1b083: mov rdx, r11
    rdx = v6092;

    // 0x141b1b089: mov rcx, r8
    rcx = v6052;

    // 0x141b1b08c: sub rcx, rdi
    rcx = t109;

    // 0x141b1b08f: add rdx, rcx
    rdx = t110;

    // 0x141b1b092: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3026;

    // 0x141b1b096: add rcx, rsi
    rcx = t111;

    // 0x141b1b099: imul rcx, r12
    rcx = t112;

    // 0x141b1b09d: add rax, rcx
    rax = t113;

    // 0x141b1b0a0: sub rdx, rcx
    rdx = t114;

    // 0x141b1b0a3: mov rsi, r8
    rsi = v6052;

    // 0x141b1b0a6: sub rsi, rcx
    rsi = t115;

    // 0x141b1b0ae: add rax, rdx
    rax = v6135;

    // 0x141b1b0b1: sub rsi, rdx
    rsi = v6153;

    // 0x141b1b0b8: mov r9, r10
    r9 = v6006;

    // 0x141b1b0bf: add rsi, rax
    rsi = v6165;

    // 0x141b1b0d3: and rcx, rdi
    rcx = t116;

    // 0x141b1b0d6: add rcx, rcx
    rcx = t117;

    // 0x141b1b0e3: add rax, rdi
    rax = t118;

    // 0x141b1b0e6: mov rdx, rax
    rdx = v6236;

    // 0x141b1b0e9: sub rax, rcx
    rax = t119;

    // 0x141b1b0f6: and rdx, r8
    rdx = t120;

    // 0x141b1b0f9: mov rcx, rdi
    rcx = v6038;

    // 0x141b1b0fc: mov r13, rdi
    r13 = v6038;

    // 0x141b1b0ff: shr r13, 0x28
    r13 = t121;

    // 0x141b1b103: mov rsi, rdi
    rsi = v6038;

    // 0x141b1b106: shr rsi, 0x27
    rsi = t122;

    // 0x141b1b10a: and esi, 0xfb832f
    rsi = t123;

    // 0x141b1b11d: adc r13d, 0
    r13 = t124;

    // 0x141b1b121: and rax, r8
    rax = t125;

    // 0x141b1b127: sbb r13d, esi
    r13 = t126;

    // 0x141b1b12a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3787;

    // 0x141b1b12e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4247;

    // 0x141b1b13c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3880;

    // 0x141b1b143: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3917;

    // 0x141b1b14a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4445;

    // 0x141b1b155: add r13d, 0x7dc197
    r13 = t127;

    // 0x141b1b15c: shl r13, 0x28
    r13 = t128;

    // 0x141b1b160: or r13, rax
    r13 = t129;

    // 0x141b1b163: mov rdx, rbx
    rdx = v6075;

    // 0x141b1b16c: mov al, byte ptr [rbp - 0x50]
    rax = t130;

    // 0x141b1b16f: or al, bl
    rax = t131;

    // 0x141b1b179: or r14, r9
    r14 = v6415;

    // 0x141b1b17c: mov rax, qword ptr [rbp - 0x40]
    rax = v2833;

    // 0x141b1b180: sub rax, rcx
    rax = t132;

    // 0x141b1b183: imul rax, r14
    rax = v6431;

    // 0x141b1b187: add rax, rcx
    rax = t133;

    // 0x141b1b19b: mov r9, rdx
    r9 = v6391;

    // 0x141b1b19e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2961;

    // 0x141b1b1a5: sub rcx, rax
    rcx = t134;

    // 0x141b1b1b2: add rdx, rcx
    rdx = t135;

    // 0x141b1b1c2: imul rdx, r14
    rdx = v6485;

    // 0x141b1b1c6: add rcx, rdx
    rcx = t136;

    // 0x141b1b1cd: mov rax, qword ptr [rbp - 0x58]
    rax = v2942;

    // 0x141b1b1d1: mov rbx, qword ptr [rbp - 0x138]
    rbx = v2820;

    // 0x141b1b1d8: sub rax, rbx
    rax = t137;

    // 0x141b1b1db: imul rax, r14
    rax = v6530;

    // 0x141b1b1df: add rax, rbx
    rax = t138;

    // 0x141b1b1e6: sub rbx, r13
    rbx = t139;

    // 0x141b1b1e9: imul rbx, r14
    rbx = v6561;

    // 0x141b1b1ed: add rbx, r13
    rbx = t140;

    // 0x141b1b1f0: mov rdx, r11
    rdx = v6092;

    // 0x141b1b213: mov rdx, r11
    rdx = v6092;

    // 0x141b1b228: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2987;

    // 0x141b1b22c: sub rcx, rax
    rcx = t141;

    // 0x141b1b22f: imul rcx, r14
    rcx = v6684;

    // 0x141b1b233: add rcx, rax
    rcx = t142;

    // 0x141b1b244: mov r8, qword ptr [rbp - 0x98]
    r8 = v6338;

    // 0x141b1b25d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3000;

    // 0x141b1b261: add r10, rdx
    r10 = v6725;

    // 0x141b1b264: mov r11, r15
    r11 = v6029;

    // 0x141b1b267: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4629;

    // 0x141b1b26b: or r11, rdi
    r11 = v6739;

    // 0x141b1b26e: mov rsi, r11
    rsi = v6743;

    // 0x141b1b271: imul rsi, r10
    rsi = v6731;

    // 0x141b1b275: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3554;

    // 0x141b1b282: add rdx, qword ptr [rbp - 0xf0]
    rdx = v4135;

    // 0x141b1b289: imul rdx, r12
    rdx = t143;

    // 0x141b1b290: add rsi, rdx
    rsi = t144;

    // 0x141b1b293: sub rcx, rdx
    rcx = t145;

    // 0x141b1b296: add rax, rsi
    rax = t146;

    // 0x141b1b299: mov rdx, r10
    rdx = v6731;

    // 0x141b1b29c: sub rdx, rsi
    rdx = t147;

    // 0x141b1b2a4: add rax, rcx
    rax = v6810;

    // 0x141b1b2a7: sub rdx, rcx
    rdx = v6820;

    // 0x141b1b2aa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6006;

    // 0x141b1b2b2: add rdx, rax
    rdx = v6832;

    // 0x141b1b2c6: mov rax, qword ptr [rbp - 0x140]
    rax = v3013;

    // 0x141b1b2cd: sub rax, rdx
    rax = t148;

    // 0x141b1b2da: add rsi, rax
    rsi = t149;

    // 0x141b1b2ea: imul rsi, r14
    rsi = v6894;

    // 0x141b1b2ee: add r8, rsi
    r8 = t150;

    // 0x141b1b2fe: mov r10, qword ptr [rbp - 0x30]
    r10 = v3026;

    // 0x141b1b302: mov rax, qword ptr [rbp - 0x18]
    rax = v4247;

    // 0x141b1b306: sub r10, rax
    r10 = t151;

    // 0x141b1b309: or r15, r12
    r15 = t152;

    // 0x141b1b30c: or r15, rdi
    r15 = v6945;

    // 0x141b1b30f: imul r15, r10
    r15 = t153;

    // 0x141b1b316: sub rdx, r15
    rdx = t154;

    // 0x141b1b323: add rsi, rdx
    rsi = t155;

    // 0x141b1b326: sub r10, r15
    r10 = t156;

    // 0x141b1b329: lea rdx, [r15 + rax]
    rdx = t157;

    // 0x141b1b32d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5836;

    // 0x141b1b335: add rdx, rsi
    rdx = v6997;

    // 0x141b1b338: sub r10, rsi
    r10 = v6989;

    // 0x141b1b33f: add r10, rdx
    r10 = v7005;

    // 0x141b1b342: mov rsi, r10
    rsi = v7025;

    // 0x141b1b345: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4942;

    // 0x141b1b353: mov r10, qword ptr [rbp - 0x158]
    r10 = v3078;

    // 0x141b1b35a: mov r9, qword ptr [rbp - 0x148]
    r9 = v3039;

    // 0x141b1b361: sub r9, r10
    r9 = t158;

    // 0x141b1b364: imul r9, r14
    r9 = v7048;

    // 0x141b1b368: add r9, r10
    r9 = t159;

    // 0x141b1b36b: mov dl, byte ptr [rbp - 1]
    rdx = t160;

    // 0x141b1b384: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6008;

    // 0x141b1b38b: lea rax, [rax + rdi - 0x1d6d5]
    rax = t161;

    // 0x141b1b397: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2792;

    // 0x141b1b3a1: mov rax, qword ptr [rbp - 0xa0]
    rax = v6198;

    // 0x141b1b3b0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6443;

    // 0x141b1b3b8: mov rax, qword ptr [rbp - 0x58]
    rax = v6542;

    // 0x141b1b3c0: mov rax, qword ptr [rbp - 0x50]
    rax = v6507;

    // 0x141b1b3cb: mov rax, qword ptr [rbp - 0x38]
    rax = v6696;

    // 0x141b1b3d6: mov rax, qword ptr [rbp - 0x20]
    rax = v6854;

    // 0x141b1b3f6: mov rbx, rdi
    rbx = v7103;

    // 0x141b1b3f9: setne al
    rax = t162;

    // 0x141b1b3fc: or al, dl
    rax = t162;

    // 0x141b1b3fe: and al, cl
    rax = t163;

    // 0x141b1b400: mov rsi, r15
    rsi = v6999;

    // 0x141b1b403: mov r8, qword ptr [rbp - 0x28]
    r8 = v6006;

    // 0x141b1b407: or rsi, r8
    rsi = v7258;

    // 0x141b1b40a: or rsi, r12
    rsi = v6066;

    // 0x141b1b410: or rsi, rax
    rsi = v7267;

    // 0x141b1b41d: imul rdi, rsi
    rdi = t164;

    // 0x141b1b42b: add rsi, rdi
    rsi = t165;

    // 0x141b1b42e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t166;

    // 0x141b1b43d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3065;

    // 0x141b1b441: sub rsi, r13
    rsi = t167;

    // 0x141b1b444: imul rsi, r14
    rsi = v7316;

    // 0x141b1b448: add rsi, r13
    rsi = t168;

    // 0x141b1b452: or r12, rax
    r12 = v6066;

    // 0x141b1b463: imul rdi, r10
    rdi = t169;

    // 0x141b1b467: imul r12, r10
    r12 = t170;

    // 0x141b1b475: mov rax, r12
    rax = v7362;

    // 0x141b1b478: imul rax, r9
    rax = t171;

    // 0x141b1b47c: add rax, rdi
    rax = t172;

    // 0x141b1b483: imul rdi, r10
    rdi = t173;

    // 0x141b1b487: add rdi, qword ptr [rbp - 0x18]
    rdi = t174;

    // 0x141b1b48b: imul r12, rsi
    r12 = t175;

    // 0x141b1b48f: imul r10, r9
    r10 = t176;

    // 0x141b1b493: add rdi, r12
    rdi = t177;

    // 0x141b1b496: add r10, r12
    r10 = t178;

    // 0x141b1b49d: add rax, rdi
    rax = v7374;

    // 0x141b1b4a0: sub r10, rdi
    r10 = v7412;

    // 0x141b1b4a7: add r10, rax
    r10 = v7424;

    // 0x141b1b4d1: sub rax, rsi
    rax = v7477;

    // 0x141b1b4d4: imul rax, qword ptr [rbp - 0x80]
    rax = v7479;

    // 0x141b1b4d9: add rax, rsi
    rax = v7487;

    // 0x141b1b4dc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5037;

    // 0x141b1b4f8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5477;

    // 0x141b1b4ff: sub rcx, rax
    rcx = t179;

    // 0x141b1b502: sub rcx, rsi
    rcx = v7525;

    // 0x141b1b50f: add rdi, rcx
    rdi = t180;

    // 0x141b1b512: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5424;

    // 0x141b1b519: imul rdi, rdx
    rdi = t181;

    // 0x141b1b51d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5924;

    // 0x141b1b524: sub rcx, rax
    rcx = t182;

    // 0x141b1b527: sub rcx, rsi
    rcx = v7559;

    // 0x141b1b52a: sub rcx, rdi
    rcx = t183;

    // 0x141b1b537: add r9, rcx
    r9 = t184;

    // 0x141b1b541: add rax, rsi
    rax = v7593;

    // 0x141b1b544: add rax, rdi
    rax = t185;

    // 0x141b1b551: add rsi, rax
    rsi = t186;

    // 0x141b1b554: mov r10, r8
    r10 = v7258;

    // 0x141b1b55b: add rsi, r9
    rsi = v7619;

    // 0x141b1b56f: imul rax, r11
    rax = v7652;

    // 0x141b1b57d: imul r11, rcx
    r11 = v7658;

    // 0x141b1b58e: imul rsi, qword ptr [rbp - 0x70]
    rsi = v7666;

    // 0x141b1b5a4: imul rdi, rdx
    rdi = t187;

    // 0x141b1b5a8: sub r11, rdi
    r11 = t188;

    // 0x141b1b5b5: add r8, r11
    r8 = t189;

    // 0x141b1b5bc: sub r11, r8
    r11 = v7694;

    // 0x141b1b5bf: add r11, rcx
    r11 = t190;

    // 0x141b1b5d0: add rax, rdi
    rax = t191;

    // 0x141b1b5d3: add rax, r8
    rax = v7752;

    // 0x141b1b5d6: add rax, r11
    rax = v7760;

    // 0x141b1b5e3: add rcx, rax
    rcx = t192;

    // 0x141b1b5e6: add rcx, qword ptr [rbp - 0x30]
    rcx = t193;

    // 0x141b1b5ea: mov r12, rbx
    r12 = v7238;

    // 0x141b1b5f4: pop rbp
    rbp = v2057;

    // 0x1403eb7e6: mov rsp, r12
    rsp = v7794;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7116;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6573;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7140;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7153;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7166;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7179;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7192;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6916;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7033;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7060;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7299;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7328;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7444;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403eb7f6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t194;
    *(uint8_t*)0x7fff001fee4e = t195;
    *(uint8_t*)0x7fff001fee4d = t196;
    *(uint8_t*)0x7fff001fee4c = t197;
    *(uint8_t*)0x7fff001fee4b = t198;
    *(uint8_t*)0x7fff001fee4a = t199;
    *(uint8_t*)0x7fff001fee49 = t200;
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
    *(uint8_t*)0x7fff001fee77 = t201;
    *(uint8_t*)0x7fff001fee76 = t202;
    *(uint8_t*)0x7fff001fee75 = t203;
    *(uint8_t*)0x7fff001fee74 = t204;
    *(uint8_t*)0x7fff001fee73 = t205;
    *(uint8_t*)0x7fff001fee72 = t206;
    *(uint8_t*)0x7fff001fee71 = t207;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t208;
    *(uint8_t*)0x7fff001fee96 = t209;
    *(uint8_t*)0x7fff001fee95 = t210;
    *(uint8_t*)0x7fff001fee94 = t211;
    *(uint8_t*)0x7fff001fee93 = t212;
    *(uint8_t*)0x7fff001fee92 = t213;
    *(uint8_t*)0x7fff001fee91 = t214;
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
    *(uint8_t*)0x7fff001feecf = t215;
    *(uint8_t*)0x7fff001feece = t216;
    *(uint8_t*)0x7fff001feecd = t217;
    *(uint8_t*)0x7fff001feecc = t218;
    *(uint8_t*)0x7fff001feecb = t219;
    *(uint8_t*)0x7fff001feeca = t220;
    *(uint8_t*)0x7fff001feec9 = t221;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001fef2f = t229;
    *(uint8_t*)0x7fff001fef2e = t230;
    *(uint8_t*)0x7fff001fef2d = t231;
    *(uint8_t*)0x7fff001fef2c = t232;
    *(uint8_t*)0x7fff001fef2b = t233;
    *(uint8_t*)0x7fff001fef2a = t234;
    *(uint8_t*)0x7fff001fef29 = t235;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t236;
    *(uint8_t*)0x7fff001fef3e = t237;
    *(uint8_t*)0x7fff001fef3d = t238;
    *(uint8_t*)0x7fff001fef3c = t239;
    *(uint8_t*)0x7fff001fef3b = t240;
    *(uint8_t*)0x7fff001fef3a = t241;
    *(uint8_t*)0x7fff001fef39 = t242;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t243;
    *(uint8_t*)0x7fff001fef46 = t244;
    *(uint8_t*)0x7fff001fef45 = t245;
    *(uint8_t*)0x7fff001fef44 = t246;
    *(uint8_t*)0x7fff001fef43 = t247;
    *(uint8_t*)0x7fff001fef42 = t248;
    *(uint8_t*)0x7fff001fef41 = t249;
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
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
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
    *(uint8_t*)0x7fff001fef97 = t257;
    *(uint8_t*)0x7fff001fef96 = t258;
    *(uint8_t*)0x7fff001fef95 = t259;
    *(uint8_t*)0x7fff001fef94 = t260;
    *(uint8_t*)0x7fff001fef93 = t261;
    *(uint8_t*)0x7fff001fef92 = t262;
    *(uint8_t*)0x7fff001fef91 = t263;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t264;
    *(uint8_t*)0x7fff001fef9e = t265;
    *(uint8_t*)0x7fff001fef9d = t266;
    *(uint8_t*)0x7fff001fef9c = t267;
    *(uint8_t*)0x7fff001fef9b = t268;
    *(uint8_t*)0x7fff001fef9a = t269;
    *(uint8_t*)0x7fff001fef99 = t270;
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
    *(uint8_t*)0x7fff001fefb7 = t271;
    *(uint8_t*)0x7fff001fefb6 = t272;
    *(uint8_t*)0x7fff001fefb5 = t273;
    *(uint8_t*)0x7fff001fefb4 = t274;
    *(uint8_t*)0x7fff001fefb3 = t275;
    *(uint8_t*)0x7fff001fefb2 = t276;
    *(uint8_t*)0x7fff001fefb1 = t277;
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

    // 0x140395d74: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14234dd08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14234dd19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b1a545: push rbp
    *(uint8_t*)0x7fff001fee37 = t250;
    *(uint8_t*)0x7fff001fee36 = t251;
    *(uint8_t*)0x7fff001fee35 = t252;
    *(uint8_t*)0x7fff001fee34 = t253;
    *(uint8_t*)0x7fff001fee33 = t254;
    *(uint8_t*)0x7fff001fee32 = t255;
    *(uint8_t*)0x7fff001fee31 = t256;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b1a557: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x58;
    *(uint8_t*)0x7fff001feda6 = 0xc8;
    *(uint8_t*)0x7fff001feda5 = 0xb3;
    *(uint8_t*)0x7fff001feda4 = 0x12;
    *(uint8_t*)0x7fff001feda3 = 0xcd;
    *(uint8_t*)0x7fff001feda2 = 0xb;
    *(uint8_t*)0x7fff001feda1 = 0xe3;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x141b1a563: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t278;
    *(uint8_t*)0x7fff001fed16 = t279;
    *(uint8_t*)0x7fff001fed15 = t280;
    *(uint8_t*)0x7fff001fed14 = t281;
    *(uint8_t*)0x7fff001fed13 = t282;
    *(uint8_t*)0x7fff001fed12 = t283;
    *(uint8_t*)0x7fff001fed11 = t284;
    *(uint64_t*)0x7fff001fed10 = v2807;

    // 0x141b1a56f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t285;
    *(uint8_t*)0x7fff001fecfe = t286;
    *(uint8_t*)0x7fff001fecfd = t287;
    *(uint8_t*)0x7fff001fecfc = t288;
    *(uint8_t*)0x7fff001fecfb = t289;
    *(uint8_t*)0x7fff001fecfa = t290;
    *(uint8_t*)0x7fff001fecf9 = t291;
    *(uint64_t*)0x7fff001fecf8 = v2820;

    // 0x141b1a57b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x141b1a587: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x141b1a59d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaaa2187f3db181c7;

    // 0x141b1a5b0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaaa2187f3db181c8;

    // 0x141b1a5dd: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141b1a5e8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t292;
    *(uint8_t*)0x7fff001fedde = t293;
    *(uint8_t*)0x7fff001feddd = t294;
    *(uint8_t*)0x7fff001feddc = t295;
    *(uint8_t*)0x7fff001feddb = t296;
    *(uint8_t*)0x7fff001fedda = t297;
    *(uint8_t*)0x7fff001fedd9 = t298;
    *(uint64_t*)0x7fff001fedd8 = v2942;

    // 0x141b1a5fe: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t299;
    *(uint8_t*)0x7fff001fed06 = t300;
    *(uint8_t*)0x7fff001fed05 = t301;
    *(uint8_t*)0x7fff001fed04 = t302;
    *(uint8_t*)0x7fff001fed03 = t303;
    *(uint8_t*)0x7fff001fed02 = t304;
    *(uint8_t*)0x7fff001fed01 = t305;
    *(uint64_t*)0x7fff001fed00 = v2961;

    // 0x141b1a60c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2974;

    // 0x141b1a61a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t306;
    *(uint8_t*)0x7fff001fedfe = t307;
    *(uint8_t*)0x7fff001fedfd = t308;
    *(uint8_t*)0x7fff001fedfc = t309;
    *(uint8_t*)0x7fff001fedfb = t310;
    *(uint8_t*)0x7fff001fedfa = t311;
    *(uint8_t*)0x7fff001fedf9 = t312;
    *(uint64_t*)0x7fff001fedf8 = v2987;

    // 0x141b1a625: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3000;

    // 0x141b1a630: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t313;
    *(uint8_t*)0x7fff001fecf6 = t314;
    *(uint8_t*)0x7fff001fecf5 = t315;
    *(uint8_t*)0x7fff001fecf4 = t316;
    *(uint8_t*)0x7fff001fecf3 = t317;
    *(uint8_t*)0x7fff001fecf2 = t318;
    *(uint8_t*)0x7fff001fecf1 = t319;
    *(uint64_t*)0x7fff001fecf0 = v3013;

    // 0x141b1a63e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t320;
    *(uint8_t*)0x7fff001fee06 = t321;
    *(uint8_t*)0x7fff001fee05 = t322;
    *(uint8_t*)0x7fff001fee04 = t323;
    *(uint8_t*)0x7fff001fee03 = t324;
    *(uint8_t*)0x7fff001fee02 = t325;
    *(uint8_t*)0x7fff001fee01 = t326;
    *(uint64_t*)0x7fff001fee00 = v3026;

    // 0x141b1a649: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t327;
    *(uint8_t*)0x7fff001fecee = t328;
    *(uint8_t*)0x7fff001feced = t329;
    *(uint8_t*)0x7fff001fecec = t330;
    *(uint8_t*)0x7fff001feceb = t331;
    *(uint8_t*)0x7fff001fecea = t332;
    *(uint8_t*)0x7fff001fece9 = t333;
    *(uint64_t*)0x7fff001fece8 = v3039;

    // 0x141b1a657: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t334;
    *(uint8_t*)0x7fff001fece6 = t335;
    *(uint8_t*)0x7fff001fece5 = t336;
    *(uint8_t*)0x7fff001fece4 = t337;
    *(uint8_t*)0x7fff001fece3 = t338;
    *(uint8_t*)0x7fff001fece2 = t339;
    *(uint8_t*)0x7fff001fece1 = t340;
    *(uint64_t*)0x7fff001fece0 = v3052;

    // 0x141b1a665: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t341;
    *(uint8_t*)0x7fff001fedd6 = t342;
    *(uint8_t*)0x7fff001fedd5 = t343;
    *(uint8_t*)0x7fff001fedd4 = t344;
    *(uint8_t*)0x7fff001fedd3 = t345;
    *(uint8_t*)0x7fff001fedd2 = t346;
    *(uint8_t*)0x7fff001fedd1 = t347;
    *(uint64_t*)0x7fff001fedd0 = v3065;

    // 0x141b1a670: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t348;
    *(uint8_t*)0x7fff001fecde = t349;
    *(uint8_t*)0x7fff001fecdd = t350;
    *(uint8_t*)0x7fff001fecdc = t351;
    *(uint8_t*)0x7fff001fecdb = t352;
    *(uint8_t*)0x7fff001fecda = t353;
    *(uint8_t*)0x7fff001fecd9 = t354;
    *(uint64_t*)0x7fff001fecd8 = v3078;

    // 0x141b1a677: mov qword ptr [rsi + r12], r14
    *(uint8_t*)0x7fff001fecc7 = t320;
    *(uint8_t*)0x7fff001fecc6 = t321;
    *(uint8_t*)0x7fff001fecc5 = t322;
    *(uint8_t*)0x7fff001fecc4 = t323;
    *(uint8_t*)0x7fff001fecc3 = t324;
    *(uint8_t*)0x7fff001fecc2 = t325;
    *(uint8_t*)0x7fff001fecc1 = t326;
    *(uint64_t*)0x7fff001fecc0 = v3026;

    // 0x141b1a69c: mov qword ptr [rsi + r12], rax
    *(uint8_t*)0x7fff001fecc7 = t292;
    *(uint8_t*)0x7fff001fecc6 = t293;
    *(uint8_t*)0x7fff001fecc5 = t294;
    *(uint8_t*)0x7fff001fecc4 = t295;
    *(uint8_t*)0x7fff001fecc3 = t296;
    *(uint8_t*)0x7fff001fecc2 = t297;
    *(uint8_t*)0x7fff001fecc1 = t298;
    *(uint64_t*)0x7fff001fecc0 = v2942;

    // 0x141b1a6c1: mov qword ptr [rsi + r12], r15
    *(uint8_t*)0x7fff001fecc7 = t313;
    *(uint8_t*)0x7fff001fecc6 = t314;
    *(uint8_t*)0x7fff001fecc5 = t315;
    *(uint8_t*)0x7fff001fecc4 = t316;
    *(uint8_t*)0x7fff001fecc3 = t317;
    *(uint8_t*)0x7fff001fecc2 = t318;
    *(uint8_t*)0x7fff001fecc1 = t319;
    *(uint64_t*)0x7fff001fecc0 = v3013;

    // 0x141b1a6ea: mov qword ptr [rsi + r12], rax
    *(uint64_t*)0x7fff001fecc0 = v3217;

    // 0x141b1a70f: mov qword ptr [rsi + r12], r8
    *(uint8_t*)0x7fff001fecc7 = t299;
    *(uint8_t*)0x7fff001fecc6 = t300;
    *(uint8_t*)0x7fff001fecc5 = t301;
    *(uint8_t*)0x7fff001fecc4 = t302;
    *(uint8_t*)0x7fff001fecc3 = t303;
    *(uint8_t*)0x7fff001fecc2 = t304;
    *(uint8_t*)0x7fff001fecc1 = t305;
    *(uint64_t*)0x7fff001fecc0 = v2961;

    // 0x141b1a734: mov qword ptr [rsi + r12], r9
    *(uint8_t*)0x7fff001fecc7 = t341;
    *(uint8_t*)0x7fff001fecc6 = t342;
    *(uint8_t*)0x7fff001fecc5 = t343;
    *(uint8_t*)0x7fff001fecc4 = t344;
    *(uint8_t*)0x7fff001fecc3 = t345;
    *(uint8_t*)0x7fff001fecc2 = t346;
    *(uint8_t*)0x7fff001fecc1 = t347;
    *(uint64_t*)0x7fff001fecc0 = v3065;

    // 0x141b1a759: mov qword ptr [rsi + r12], r10
    *(uint8_t*)0x7fff001fecc7 = t327;
    *(uint8_t*)0x7fff001fecc6 = t328;
    *(uint8_t*)0x7fff001fecc5 = t329;
    *(uint8_t*)0x7fff001fecc4 = t330;
    *(uint8_t*)0x7fff001fecc3 = t331;
    *(uint8_t*)0x7fff001fecc2 = t332;
    *(uint8_t*)0x7fff001fecc1 = t333;
    *(uint64_t*)0x7fff001fecc0 = v3039;

    // 0x141b1a77e: mov qword ptr [rsi + r12], r11
    *(uint8_t*)0x7fff001fecc7 = t334;
    *(uint8_t*)0x7fff001fecc6 = t335;
    *(uint8_t*)0x7fff001fecc5 = t336;
    *(uint8_t*)0x7fff001fecc4 = t337;
    *(uint8_t*)0x7fff001fecc3 = t338;
    *(uint8_t*)0x7fff001fecc2 = t339;
    *(uint8_t*)0x7fff001fecc1 = t340;
    *(uint64_t*)0x7fff001fecc0 = v3052;

    // 0x141b1a7a6: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x141b1a7e7: mov qword ptr [rdi + r12], rsi
    *(uint64_t*)0x7fff001fecc0 = v3461;

    // 0x141b1a81f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x89;
    *(uint8_t*)0x7fff001fed0e = 0xf1;
    *(uint8_t*)0x7fff001fed0d = 0xa5;
    *(uint8_t*)0x7fff001fed0c = 0x21;
    *(uint8_t*)0x7fff001fed0b = 0xf1;
    *(uint8_t*)0x7fff001fed0a = 0x5e;
    *(uint8_t*)0x7fff001fed09 = 0xce;
    *(uint64_t*)0x7fff001fed08 = v3554;

    // 0x141b1a82a: mov qword ptr [r10 + r12], rax
    *(uint8_t*)0x7fff001fecc7 = 0x89;
    *(uint8_t*)0x7fff001fecc6 = 0xf1;
    *(uint8_t*)0x7fff001fecc5 = 0xa5;
    *(uint8_t*)0x7fff001fecc4 = 0x21;
    *(uint8_t*)0x7fff001fecc3 = 0xf1;
    *(uint8_t*)0x7fff001fecc2 = 0x5e;
    *(uint8_t*)0x7fff001fecc1 = 0xce;
    *(uint64_t*)0x7fff001fecc0 = v3554;

    // 0x141b1a866: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x2c65ba25b147ee01;

    // 0x141b1a869: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141b1a87a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x2c65ba25b147ee02;

    // 0x141b1a8cf: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x89;
    *(uint8_t*)0x7fff001fed36 = 0xf1;
    *(uint8_t*)0x7fff001fed35 = 0xa5;
    *(uint8_t*)0x7fff001fed34 = 0x21;
    *(uint8_t*)0x7fff001fed33 = 0xf1;
    *(uint8_t*)0x7fff001fed32 = 0x5e;
    *(uint8_t*)0x7fff001fed31 = 0xce;
    *(uint64_t*)0x7fff001fed30 = v3758;

    // 0x141b1a8f1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x76;
    *(uint8_t*)0x7fff001fedee = 0xe;
    *(uint8_t*)0x7fff001feded = 0xda;
    *(uint8_t*)0x7fff001fedec = 0xdd;
    *(uint8_t*)0x7fff001fedeb = 0xe;
    *(uint8_t*)0x7fff001fedea = 0xc1;
    *(uint8_t*)0x7fff001fede9 = 0x1e;
    *(uint64_t*)0x7fff001fede8 = v3787;

    // 0x141b1a902: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x107cb814aec89a3c;

    // 0x141b1a909: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3819;

    // 0x141b1a941: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3880;

    // 0x141b1a95c: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3429;

    // 0x141b1a960: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3917;

    // 0x141b1a9ee: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1a9f7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1aa22: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x72;
    *(uint8_t*)0x7fff001fed46 = 0x2a;
    *(uint8_t*)0x7fff001fed45 = 0x86;
    *(uint8_t*)0x7fff001fed44 = 0xcd;
    *(uint8_t*)0x7fff001fed43 = 0x38;
    *(uint8_t*)0x7fff001fed42 = 0x65;
    *(uint8_t*)0x7fff001fed41 = 0x73;
    *(uint64_t*)0x7fff001fed40 = v4135;

    // 0x141b1aad7: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x89;
    *(uint8_t*)0x7fff001fee1e = 0xf1;
    *(uint8_t*)0x7fff001fee1d = 0xa5;
    *(uint8_t*)0x7fff001fee1c = 0x21;
    *(uint8_t*)0x7fff001fee1b = 0xf1;
    *(uint8_t*)0x7fff001fee1a = 0x5e;
    *(uint8_t*)0x7fff001fee19 = 0xce;
    *(uint64_t*)0x7fff001fee18 = v4247;

    // 0x141b1ab14: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x72;
    *(uint8_t*)0x7fff001fed6e = 0x2a;
    *(uint8_t*)0x7fff001fed6d = 0x86;
    *(uint8_t*)0x7fff001fed6c = 0xcd;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0x65;
    *(uint8_t*)0x7fff001fed69 = 0x73;
    *(uint64_t*)0x7fff001fed68 = v4445;

    // 0x141b1ab1e: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x17;
    *(uint8_t*)0x7fff001fed1e = 0x86;
    *(uint8_t*)0x7fff001fed1d = 0xfd;
    *(uint8_t*)0x7fff001fed1c = 0xd9;
    *(uint8_t*)0x7fff001fed1b = 0x77;
    *(uint8_t*)0x7fff001fed1a = 0x6b;
    *(uint8_t*)0x7fff001fed19 = 0x1c;
    *(uint64_t*)0x7fff001fed18 = v4464;

    // 0x141b1ab76: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xec796d198340b080;

    // 0x141b1abab: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4629;

    // 0x141b1abf5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x63;
    *(uint8_t*)0x7fff001fed4e = 0xe9;
    *(uint8_t*)0x7fff001fed4d = 0xa8;
    *(uint8_t*)0x7fff001fed4c = 0xc4;
    *(uint8_t*)0x7fff001fed4b = 0x3c;
    *(uint8_t*)0x7fff001fed4a = 0x38;
    *(uint8_t*)0x7fff001fed49 = 0xe8;
    *(uint64_t*)0x7fff001fed48 = v4718;

    // 0x141b1ac38: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x60;
    *(uint8_t*)0x7fff001fed56 = 0xbd;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x98;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0x54;
    *(uint64_t*)0x7fff001fed50 = v4798;

    // 0x141b1ac49: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4822;

    // 0x141b1acb1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x3;
    *(uint8_t*)0x7fff001fed5e = 0xc2;
    *(uint8_t*)0x7fff001fed5d = 0xe9;
    *(uint8_t*)0x7fff001fed5c = 0xe7;
    *(uint8_t*)0x7fff001fed5b = 0xec;
    *(uint8_t*)0x7fff001fed5a = 0xf2;
    *(uint8_t*)0x7fff001fed59 = 0xa2;
    *(uint64_t*)0x7fff001fed58 = v4942;

    // 0x141b1acca: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4966;

    // 0x141b1acfd: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x7c;
    *(uint8_t*)0x7fff001fed3e = 0x60;
    *(uint8_t*)0x7fff001fed3d = 0x78;
    *(uint8_t*)0x7fff001fed3c = 0x20;
    *(uint8_t*)0x7fff001fed3b = 0x65;
    *(uint8_t*)0x7fff001fed3a = 0x7f;
    *(uint8_t*)0x7fff001fed39 = 0x45;
    *(uint64_t*)0x7fff001fed38 = v5037;

    // 0x141b1ade9: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5307;

    // 0x141b1ae33: cmp r11, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x141b1ae3f: movzx ecx, dl
    *(bytes<0>*)<sym> = t356;
    *(bytes<0>*)<sym> = t357;

    // 0x141b1ae42: and esi, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x141b1ae76: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t359;
    *(uint8_t*)0x7fff001fed76 = t360;
    *(uint8_t*)0x7fff001fed75 = t361;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint8_t*)0x7fff001fed73 = t363;
    *(uint8_t*)0x7fff001fed72 = t364;
    *(uint8_t*)0x7fff001fed71 = t365;
    *(uint64_t*)0x7fff001fed70 = v5477;

    // 0x141b1af83: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t366;
    *(uint8_t*)0x7fff001fed7e = t367;
    *(uint8_t*)0x7fff001fed7d = t368;
    *(uint8_t*)0x7fff001fed7c = t369;
    *(uint8_t*)0x7fff001fed7b = t370;
    *(uint8_t*)0x7fff001fed7a = t371;
    *(uint8_t*)0x7fff001fed79 = t372;
    *(uint64_t*)0x7fff001fed78 = v5424;

    // 0x141b1afaf: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5836;

    // 0x141b1aff6: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t373;
    *(uint8_t*)0x7fff001fed8e = t374;
    *(uint8_t*)0x7fff001fed8d = t375;
    *(uint8_t*)0x7fff001fed8c = t376;
    *(uint8_t*)0x7fff001fed8b = t377;
    *(uint8_t*)0x7fff001fed8a = t378;
    *(uint8_t*)0x7fff001fed89 = t379;
    *(uint64_t*)0x7fff001fed88 = v5924;

    // 0x141b1b02d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t380;
    *(uint8_t*)0x7fff001fed86 = t381;
    *(uint8_t*)0x7fff001fed85 = t382;
    *(uint8_t*)0x7fff001fed84 = t383;
    *(uint8_t*)0x7fff001fed83 = t384;
    *(uint8_t*)0x7fff001fed82 = t385;
    *(uint8_t*)0x7fff001fed81 = t386;
    *(uint64_t*)0x7fff001fed80 = v6008;

    // 0x141b1b0bb: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6006;

    // 0x141b1b0c2: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t387;
    *(uint8_t*)0x7fff001fed96 = t388;
    *(uint8_t*)0x7fff001fed95 = t389;
    *(uint8_t*)0x7fff001fed94 = t390;
    *(uint8_t*)0x7fff001fed93 = t391;
    *(uint8_t*)0x7fff001fed92 = t392;
    *(uint8_t*)0x7fff001fed91 = t393;
    *(uint64_t*)0x7fff001fed90 = v6198;

    // 0x141b1b10a: and esi, 0xfb832f
    *(bytes<0>*)<sym> = t394;

    // 0x141b1b11a: cmp rdx, r10
    *(bytes<0>*)<sym> = t395;

    // 0x141b1b11d: adc r13d, 0
    *(bytes<0>*)<sym> = t396;

    // 0x141b1b124: cmp rdx, rax
    *(bytes<0>*)<sym> = t397;

    // 0x141b1b127: sbb r13d, esi
    *(bytes<0>*)<sym> = t398;

    // 0x141b1b135: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0xf1;
    *(uint8_t*)0x7fff001fed9a = 0x5e;
    *(uint8_t*)0x7fff001fed99 = 0xce;
    *(uint64_t*)0x7fff001fed98 = v6338;

    // 0x141b1b151: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x72;
    *(uint8_t*)0x7fff001ff00e = 0x2a;
    *(uint8_t*)0x7fff001ff00d = 0x86;
    *(uint8_t*)0x7fff001ff00c = 0xcd;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0x65;
    *(uint8_t*)0x7fff001ff009 = 0x73;
    *(uint64_t*)0x7fff001ff008 = v6355;

    // 0x141b1b155: add r13d, 0x7dc197
    *(bytes<0>*)<sym> = t399;

    // 0x141b1b18a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t400;
    *(uint8_t*)0x7fff001fedf6 = t401;
    *(uint8_t*)0x7fff001fedf5 = t402;
    *(uint8_t*)0x7fff001fedf4 = t403;
    *(uint8_t*)0x7fff001fedf3 = t404;
    *(uint8_t*)0x7fff001fedf2 = t405;
    *(uint8_t*)0x7fff001fedf1 = t406;
    *(uint64_t*)0x7fff001fedf0 = v6443;

    // 0x141b1b1c9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t407;
    *(uint8_t*)0x7fff001fede6 = t408;
    *(uint8_t*)0x7fff001fede5 = t409;
    *(uint8_t*)0x7fff001fede4 = t410;
    *(uint8_t*)0x7fff001fede3 = t411;
    *(uint8_t*)0x7fff001fede2 = t412;
    *(uint8_t*)0x7fff001fede1 = t413;
    *(uint64_t*)0x7fff001fede0 = v6507;

    // 0x141b1b1e2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t414;
    *(uint8_t*)0x7fff001fedde = t415;
    *(uint8_t*)0x7fff001feddd = t416;
    *(uint8_t*)0x7fff001feddc = t417;
    *(uint8_t*)0x7fff001feddb = t418;
    *(uint8_t*)0x7fff001fedda = t419;
    *(uint8_t*)0x7fff001fedd9 = t420;
    *(uint64_t*)0x7fff001fedd8 = v6542;

    // 0x141b1b20b: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffffff21f15ecea8;

    // 0x141b1b219: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141b1b236: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t421;
    *(uint8_t*)0x7fff001fedfe = t422;
    *(uint8_t*)0x7fff001fedfd = t423;
    *(uint8_t*)0x7fff001fedfc = t424;
    *(uint8_t*)0x7fff001fedfb = t425;
    *(uint8_t*)0x7fff001fedfa = t426;
    *(uint8_t*)0x7fff001fedf9 = t427;
    *(uint64_t*)0x7fff001fedf8 = v6696;

    // 0x141b1b2b5: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t428;
    *(uint8_t*)0x7fff001fee16 = t429;
    *(uint8_t*)0x7fff001fee15 = t430;
    *(uint8_t*)0x7fff001fee14 = t431;
    *(uint8_t*)0x7fff001fee13 = t432;
    *(uint8_t*)0x7fff001fee12 = t433;
    *(uint8_t*)0x7fff001fee11 = t434;
    *(uint64_t*)0x7fff001fee10 = v6854;

    // 0x141b1b393: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t435;
    *(uint8_t*)0x7fff001fee06 = t436;
    *(uint8_t*)0x7fff001fee05 = t437;
    *(uint8_t*)0x7fff001fee04 = t438;
    *(uint8_t*)0x7fff001fee03 = t439;
    *(uint8_t*)0x7fff001fee02 = t440;
    *(uint8_t*)0x7fff001fee01 = t441;
    *(uint64_t*)0x7fff001fee00 = v7090;

    // 0x141b1b39e: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t435;
    *(uint8_t*)0x7fff001fee46 = t436;
    *(uint8_t*)0x7fff001fee45 = t437;
    *(uint8_t*)0x7fff001fee44 = t438;
    *(uint8_t*)0x7fff001fee43 = t439;
    *(uint8_t*)0x7fff001fee42 = t440;
    *(uint8_t*)0x7fff001fee41 = t441;
    *(uint64_t*)0x7fff001fee40 = v7090;

    // 0x141b1b3a8: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
    *(uint64_t*)0x7fff001fee48 = v7116;

    // 0x141b1b3ac: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
    *(uint64_t*)0x7fff001fee70 = v6573;

    // 0x141b1b3b4: mov qword ptr [rdi + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t456;
    *(uint8_t*)0x7fff001fee8e = t457;
    *(uint8_t*)0x7fff001fee8d = t458;
    *(uint8_t*)0x7fff001fee8c = t459;
    *(uint8_t*)0x7fff001fee8b = t460;
    *(uint8_t*)0x7fff001fee8a = t461;
    *(uint8_t*)0x7fff001fee89 = t462;
    *(uint64_t*)0x7fff001fee88 = v7140;

    // 0x141b1b3bc: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
    *(uint64_t*)0x7fff001fee90 = v7153;

    // 0x141b1b3c4: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
    *(uint64_t*)0x7fff001feec8 = v7166;

    // 0x141b1b3cf: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v7179;

    // 0x141b1b3da: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t484;
    *(uint8_t*)0x7fff001fef36 = t485;
    *(uint8_t*)0x7fff001fef35 = t486;
    *(uint8_t*)0x7fff001fef34 = t487;
    *(uint8_t*)0x7fff001fef33 = t488;
    *(uint8_t*)0x7fff001fef32 = t489;
    *(uint8_t*)0x7fff001fef31 = t490;
    *(uint64_t*)0x7fff001fef30 = v7192;

    // 0x141b1b3e1: mov qword ptr [rdi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t491;
    *(uint8_t*)0x7fff001fef3e = t492;
    *(uint8_t*)0x7fff001fef3d = t493;
    *(uint8_t*)0x7fff001fef3c = t494;
    *(uint8_t*)0x7fff001fef3b = t495;
    *(uint8_t*)0x7fff001fef3a = t496;
    *(uint8_t*)0x7fff001fef39 = t497;
    *(uint64_t*)0x7fff001fef38 = v6916;

    // 0x141b1b3e8: mov qword ptr [rdi + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t498;
    *(uint8_t*)0x7fff001fef46 = t499;
    *(uint8_t*)0x7fff001fef45 = t500;
    *(uint8_t*)0x7fff001fef44 = t501;
    *(uint8_t*)0x7fff001fef43 = t502;
    *(uint8_t*)0x7fff001fef42 = t503;
    *(uint8_t*)0x7fff001fef41 = t504;
    *(uint64_t*)0x7fff001fef40 = v7033;

    // 0x141b1b3ef: mov qword ptr [rdi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
    *(uint64_t*)0x7fff001fef60 = v7060;

    // 0x141b1b436: mov qword ptr [rbx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t512;
    *(uint8_t*)0x7fff001fef96 = t513;
    *(uint8_t*)0x7fff001fef95 = t514;
    *(uint8_t*)0x7fff001fef94 = t515;
    *(uint8_t*)0x7fff001fef93 = t516;
    *(uint8_t*)0x7fff001fef92 = t517;
    *(uint8_t*)0x7fff001fef91 = t518;
    *(uint64_t*)0x7fff001fef90 = v7299;

    // 0x141b1b44b: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t519;
    *(uint8_t*)0x7fff001fef9e = t520;
    *(uint8_t*)0x7fff001fef9d = t521;
    *(uint8_t*)0x7fff001fef9c = t522;
    *(uint8_t*)0x7fff001fef9b = t523;
    *(uint8_t*)0x7fff001fef9a = t524;
    *(uint8_t*)0x7fff001fef99 = t525;
    *(uint64_t*)0x7fff001fef98 = v7328;

    // 0x141b1b4aa: mov qword ptr [rbx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v7444;

    // 0x141b1b55e: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t533;
    *(uint8_t*)0x7fff001fefde = t534;
    *(uint8_t*)0x7fff001fefdd = t535;
    *(uint8_t*)0x7fff001fefdc = t536;
    *(uint8_t*)0x7fff001fefdb = t537;
    *(uint8_t*)0x7fff001fefda = t538;
    *(uint8_t*)0x7fff001fefd9 = t539;
    *(uint64_t*)0x7fff001fefd8 = v7633;

    // 0x1403eb7e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x1403eb7ee;

    // 0x1403eb7f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x1403eb7fa;

    // 0x722a86cd38657335: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t540;
    *(uint8_t*)0x722a86cd38657335 = t540;

    // 0x722a86cd38657337: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t541;
    *(uint8_t*)0x722a86cd38657335 = t541;

    // 0x722a86cd38657339: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t542;
    *(uint8_t*)0x722a86cd38657335 = t542;

    // 0x722a86cd3865733b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t543;
    *(uint8_t*)0x722a86cd38657335 = t543;

    // 0x722a86cd3865733d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t544;
    *(uint8_t*)0x722a86cd38657335 = t544;

    // 0x722a86cd3865733f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t545;
    *(uint8_t*)0x722a86cd38657335 = t545;

    // 0x722a86cd38657341: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t546;
    *(uint8_t*)0x722a86cd38657335 = t546;

    // 0x722a86cd38657343: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t547;
    *(uint8_t*)0x722a86cd38657335 = t547;

    // 0x722a86cd38657345: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t548;
    *(uint8_t*)0x722a86cd38657335 = t548;

    // 0x722a86cd38657347: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t549;
    *(uint8_t*)0x722a86cd38657335 = t549;

    // 0x722a86cd38657349: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t550;
    *(uint8_t*)0x722a86cd38657335 = t550;

    // 0x722a86cd3865734b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t551;
    *(uint8_t*)0x722a86cd38657335 = t551;

    // 0x722a86cd3865734d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t552;
    *(uint8_t*)0x722a86cd38657335 = t552;

    // 0x722a86cd3865734f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t553;
    *(uint8_t*)0x722a86cd38657335 = t553;

    // 0x722a86cd38657351: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t554;
    *(uint8_t*)0x722a86cd38657335 = t554;

    // 0x722a86cd38657353: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t555;
    *(uint8_t*)0x722a86cd38657335 = t555;

    // 0x722a86cd38657355: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t556;
    *(uint8_t*)0x722a86cd38657335 = t556;

    // 0x722a86cd38657357: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t557;
    *(uint8_t*)0x722a86cd38657335 = t557;

    // 0x722a86cd38657359: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t558;
    *(uint8_t*)0x722a86cd38657335 = t558;

    // 0x722a86cd3865735b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t559;
    *(uint8_t*)0x722a86cd38657335 = t559;

    // 0x722a86cd3865735d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t560;
    *(uint8_t*)0x722a86cd38657335 = t560;

    // 0x722a86cd3865735f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t561;
    *(uint8_t*)0x722a86cd38657335 = t561;

    // 0x722a86cd38657361: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t562;
    *(uint8_t*)0x722a86cd38657335 = t562;

    // 0x722a86cd38657363: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t563;
    *(uint8_t*)0x722a86cd38657335 = t563;

    // 0x722a86cd38657365: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t564;
    *(uint8_t*)0x722a86cd38657335 = t564;

    // 0x722a86cd38657367: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t565;
    *(uint8_t*)0x722a86cd38657335 = t565;

    // 0x722a86cd38657369: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t566;
    *(uint8_t*)0x722a86cd38657335 = t566;

    // 0x722a86cd3865736b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t567;
    *(uint8_t*)0x722a86cd38657335 = t567;

    // 0x722a86cd3865736d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t568;
    *(uint8_t*)0x722a86cd38657335 = t568;

    // 0x722a86cd3865736f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t569;
    *(uint8_t*)0x722a86cd38657335 = t569;

    // 0x722a86cd38657371: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t570;
    *(uint8_t*)0x722a86cd38657335 = t570;

    // 0x722a86cd38657373: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t571;
    *(uint8_t*)0x722a86cd38657335 = t571;

    // 0x722a86cd38657375: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t572;
    *(uint8_t*)0x722a86cd38657335 = t572;

    // 0x722a86cd38657377: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t573;
    *(uint8_t*)0x722a86cd38657335 = t573;

    // 0x722a86cd38657379: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t574;
    *(uint8_t*)0x722a86cd38657335 = t574;

    // 0x722a86cd3865737b: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t575;
    *(uint8_t*)0x722a86cd38657335 = t575;

    // 0x722a86cd3865737d: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t576;
    *(uint8_t*)0x722a86cd38657335 = t576;

    // 0x722a86cd3865737f: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t577;
    *(uint8_t*)0x722a86cd38657335 = t577;

    // 0x722a86cd38657381: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t578;
    *(uint8_t*)0x722a86cd38657335 = t578;

    // 0x722a86cd38657383: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t579;
    *(uint8_t*)0x722a86cd38657335 = t579;

    // 0x722a86cd38657385: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t580;
    *(uint8_t*)0x722a86cd38657335 = t580;

    // 0x722a86cd38657387: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t581;
    *(uint8_t*)0x722a86cd38657335 = t581;

    // 0x722a86cd38657389: add byte ptr [rax], al
    *(uint8_t*)0x722a86cd38657335 = t582;
    *(uint8_t*)0x722a86cd38657335 = t582;
```
