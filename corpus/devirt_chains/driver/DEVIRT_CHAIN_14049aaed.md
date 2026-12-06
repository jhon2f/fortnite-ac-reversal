# Devirtualized pseudocode — chain driver_14049aaed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049aaed` |
| seed | `0x752e8ef58808e452` |
| insns_emulated | `4000` |
| expected_insns | `1284` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd9520` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1199 |
| raw mem_writes | 6622 |
| stmts after lifting | 2597 |
| constant-only writes before fold | 1364 |
| constant-only writes after fold  | 1364 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 724 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.02 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd9522
```

## CSE common sub-expressions

```
    t1 = (v2893 - v2857)
    t2 = (v2895 - v2863)
    t3 = (v2922 + v2914)
    t4 = (v2938 + v2857)
    t5 = (v3672 - v3651)
    t6 = (v3674 - v3668)
    t7 = concat(v3992, v3993, v3994, v3995, v4225, v4226, v4227, v4228)
    t8 = (v4740 + v4623)
    t9 = (v5215 ^ v5211)
   t10 = (v5217 * v5211)
   t11 = (v5228 >> 0x3c)
   t12 = (v5237 >> 0x20)
   t13 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t14 = (v5246 ^ v5224)
   t15 = (v5271 * v5211)
   t16 = (v5284 ^ v5282)
   t17 = (v5286 * v5282)
   t18 = (v5297 >> 0x3c)
   t19 = (v5306 >> 0x20)
   t20 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t21 = (v5315 ^ v5293)
   t22 = (v5322 * v5282)
   t23 = (v5329 ^ v5278)
   t24 = (v5342 ^ v5340)
   t25 = (v5344 * v5340)
   t26 = (v5355 >> 0x3c)
   t27 = (v5364 >> 0x20)
   t28 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t29 = (v5380 ^ v5333)
   t30 = (v5373 ^ v5351)
   t31 = (v5389 * v5340)
   t32 = (v5396 ^ v5278)
   t33 = (v5407 ^ v5400)
   t34 = (v5409 | v5382)
   t35 = (v5425 ^ v5423)
   t36 = (v5427 * v5423)
   t37 = (v5438 >> 0x3c)
   t38 = (v5447 >> 0x20)
   t39 = (v5449 >> (zext<64>(extract<7:0>(v5440)) & 0x3f))
   t40 = (v5456 ^ v5434)
   t41 = (v5463 * v5423)
   t42 = (v5470 ^ v5278)
   t43 = (v5481 ^ v5474)
   t44 = (v5483 | v5416)
   t45 = concat(0x0, ((v5540 == 1) ? 0x1 : 0x0))
   t46 = (v5548 ^ v5546)
   t47 = (v5550 * v5546)
   t48 = (v5561 >> 0x3c)
   t49 = (v5570 >> 0x20)
   t50 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
   t51 = zext<?>(v5586)
   t52 = (v5579 ^ v5557)
   t53 = (v5605 * v5546)
   t54 = (v5612 ^ v5278)
   t55 = (v5642 - v5634)
   t56 = (v5652 + v5644)
   t57 = (v5654 * v5587)
   t58 = (v5662 + v5634)
   t59 = (v5874 - v5666)
   t60 = (v6087 - v5666)
   t61 = (v6109 ^ v6105)
   t62 = (v6111 * v6105)
   t63 = (v6122 >> 0x3c)
   t64 = (v6131 >> 0x20)
   t65 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t66 = (v6147 + v6097)
   t67 = (v6140 ^ v6118)
   t68 = (v6157 * v6105)
   t69 = (v6170 ^ v6168)
   t70 = (v6174 * v6168)
   t71 = (v6185 >> 0x3c)
   t72 = (v6194 >> 0x20)
   t73 = (v6196 >> (zext<64>(extract<7:0>(v6187)) & 0x3f))
   t74 = (v6203 ^ v6181)
   t75 = (v6210 * v6168)
   t76 = (v6217 ^ v6164)
   t77 = (v6228 ^ v6221)
   t78 = (v6239 ^ v6237)
   t79 = (v6241 * v6237)
   t80 = (v6252 >> 0x3c)
   t81 = (v6261 >> 0x20)
   t82 = (v6263 >> (zext<64>(extract<7:0>(v6254)) & 0x3f))
   t83 = (v6270 ^ v6248)
   t84 = (v6277 * v6237)
   t85 = (v6284 ^ v6164)
   t86 = (v6295 ^ v6288)
   t87 = (v6329 - v6321)
   t88 = (v6297 | v6230)
   t89 = concat(0x2948c6, ((v6361 == 1) ? 0x1 : 0x0))
   t90 = (v6367 ^ v6365)
   t91 = (v6371 * v6365)
   t92 = (v6382 >> 0x3c)
   t93 = (v6391 >> 0x20)
   t94 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
   t95 = (v6400 ^ v6378)
   t96 = (v6414 * v6365)
   t97 = (v6421 ^ v6164)
   t98 = concat(0x0, ((v6447 == 1) ? 0x1 : 0x0))
   t99 = (v6453 ^ v6451)
  t100 = (v6455 * v6451)
  t101 = (v6466 >> 0x3c)
  t102 = (v6475 >> 0x20)
  t103 = (v6477 >> (zext<64>(extract<7:0>(v6468)) & 0x3f))
  t104 = (v6484 ^ v6462)
  t105 = (v6513 * v6451)
  t106 = (v6520 ^ v6164)
  t107 = (v6524 - v5666)
  t108 = (v6563 + v6555)
  t109 = (v6321 + v2792)
  t110 = (v6589 + v6581)
  t111 = (v6622 - v6624)
  t112 = (v6670 - v6662)
  t113 = (v6672 + v6680)
  t114 = (v6626 - v6694)
  t115 = (v6690 + v6662)
  t116 = (v6729 * v5587)
  t117 = (v6710 + v6731)
  t118 = (v6737 - v6744)
  t119 = (v6754 + v6746)
  t120 = (v6821 & v6806)
  t121 = (v6830 >> 0x16)
  t122 = (v6834 & v6806)
  t123 = zext<?>(v6958)
  t124 = (v6702 - v6768)
  t125 = zext<?>(v7056)
  t126 = zext<?>(v7059)
  t127 = zext<?>(v7067)
  t128 = zext<?>(v7075)
  t129 = (v7096 >> 0x1c)
  t130 = zext<?>(v7118)
  t131 = (v6832 >> 0x2c)
  t132 = (v7311 >> 0x37)
  t133 = (v7354 >> 0x1b)
  t134 = zext<?>(v7423)
  t135 = zext<?>(v7456)
  t136 = (v7444 << 0x1c)
  t137 = (v6956 >> 0x38)
  t138 = zext<?>(v7493)
  t139 = concat(0x0, (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, extract<7:0>(v7471))
  t141 = concat(0x0, (extract<7:0>(v7471) + (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)))
  t142 = (v7611 + v7464)
  t143 = zext<?>(v7616)
  t144 = (v7617 << 0x38)
  t145 = (v7613 & v7626)
  t146 = (v7628 | v7619)
  t147 = (v7635 >> 0x26)
  t148 = (v7679 - v6787)
  t149 = (v7689 + v6710)
  t150 = (v7793 & 0xffffffffffffff00)
  t151 = (v7802 | v7795)
  t152 = (v7830 - v7804)
  t153 = (v7822 ^ v7856)
  t154 = (v7856 - v7848)
  t155 = (v7832 - v7879)
  t156 = (v7895 * v7899)
  t157 = (v7907 - v7848)
  t158 = (v7914 - v7875)
  t159 = (v7922 - v7901)
  t160 = (v7938 + v7930)
  t161 = (v7994 - v7848)
  t162 = (v8007 - v7875)
  t163 = (v8015 - v7901)
  t164 = (v7875 + v7848)
  t165 = (v7897 - v8039)
  t166 = (v8047 + v8039)
  t167 = (v8031 + v8071)
  t168 = zext<?>(v8121)
  t169 = zext<?>(v8129)
  t170 = zext<?>(v8138)
  t171 = zext<?>(v8147)
  t172 = zext<?>(v8150)
  t173 = zext<?>(v8161)
  t174 = zext<?>(v8169)
  t175 = (v8188 - v7858)
  t176 = (v8236 + v7858)
  t177 = (v8248 | v7873)
  t178 = (v8264 - v8266)
  t179 = (v8257 * v8268)
  t180 = (v8291 - v8287)
  t181 = (v8293 + v8312)
  t182 = (v8266 + v8320)
  t183 = concat(0x0, (((~(v8345) & ~(v8349)) == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, (((~(v8362) & ~(v8366)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v8370)
  t186 = zext<?>(v8373)
  t187 = (v8382 << 0x1c)
  t188 = (v8170 | v8384)
  t189 = zext<?>(v8400)
  t190 = zext<?>(v8467)
  t191 = concat(extract<63:8>(v8374), (((~(v8478) & ~(v8482)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v8494)
  t193 = concat(extract<63:8>(v8495), ((v8509 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, ((((~(v8362) & ~(v8366)) == 1) ? 0x1 : 0x0) & ((v8509 == 1) ? 0x1 : 0x0)))
  t195 = concat(0x0, (((((~(v8362) & ~(v8366)) == 1) ? 0x1 : 0x0) & ((v8509 == 1) ? 0x1 : 0x0)) | (((~(v8478) & ~(v8482)) == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, ((((((~(v8362) & ~(v8366)) == 1) ? 0x1 : 0x0) & ((v8509 == 1) ? 0x1 : 0x0)) | (((~(v8478) & ~(v8482)) == 1) ? 0x1 : 0x0)) - zext<?>(v8529)))
  t197 = (v8391 & v8593)
  t198 = concat(0x0, -(((((((~(v8362) & ~(v8366)) == 1) ? 0x1 : 0x0) & ((v8509 == 1) ? 0x1 : 0x0)) | (((~(v8478) & ~(v8482)) == 1) ? 0x1 : 0x0)) - zext<?>(v8529))))
  t199 = zext<?>(v8611)
  t200 = (v8612 << 0x38)
  t201 = (v8595 + v8614)
  t202 = (v8621 + v8293)
  t203 = (v8645 - v8320)
  t204 = (v8750 - v8718)
  t205 = (v8752 - v8746)
  t206 = (v8856 * v8858)
  t207 = (v8876 - v8860)
  t208 = (v8902 * v8762)
  t209 = (v8760 + v8909)
  t210 = (v8770 - v8909)
  t211 = (v8762 - v8909)
  t212 = (v8990 - v2957)
  t213 = (v8992 - v7974)
  t214 = (v9010 + v9008)
  t215 = (v9028 + v9020)
  t216 = (v9065 - v8860)
  t217 = (v9105 - v9089)
  t218 = (v9192 * v8858)
  t219 = (v9172 - v9200)
  t220 = (v9214 + v9212)
  t221 = (v9200 + v9182)
  t222 = (v9232 + v9224)
  t223 = (v9269 + v5616)
  t224 = (v9320 * v8858)
  t225 = (v9310 - v9328)
  t226 = (v9332 + v9340)
  t227 = (v9356 + v9348)
  t228 = (v9378 + v9370)
  t229 = (v9392 + v9340)
  t230 = (v9420 + v9328)
  t231 = (v9468 + v9460)
  t232 = (v9470 + v6603)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v2403)
  t297 = extract<55:48>(v2403)
  t298 = extract<47:40>(v2403)
  t299 = extract<39:32>(v2403)
  t300 = extract<31:24>(v2403)
  t301 = extract<23:16>(v2403)
  t302 = extract<15:8>(v2403)
  t303 = extract<63:56>(v2059)
  t304 = extract<55:48>(v2059)
  t305 = extract<47:40>(v2059)
  t306 = extract<39:32>(v2059)
  t307 = extract<31:24>(v2059)
  t308 = extract<23:16>(v2059)
  t309 = extract<15:8>(v2059)
  t310 = extract<63:56>(v2049)
  t311 = extract<55:48>(v2049)
  t312 = extract<47:40>(v2049)
  t313 = extract<39:32>(v2049)
  t314 = extract<31:24>(v2049)
  t315 = extract<23:16>(v2049)
  t316 = extract<15:8>(v2049)
  t317 = extract<63:56>(v2805)
  t318 = extract<55:48>(v2805)
  t319 = extract<47:40>(v2805)
  t320 = extract<39:32>(v2805)
  t321 = extract<31:24>(v2805)
  t322 = extract<23:16>(v2805)
  t323 = extract<15:8>(v2805)
  t324 = extract<63:56>(v2818)
  t325 = extract<55:48>(v2818)
  t326 = extract<47:40>(v2818)
  t327 = extract<39:32>(v2818)
  t328 = extract<31:24>(v2818)
  t329 = extract<23:16>(v2818)
  t330 = extract<15:8>(v2818)
  t331 = extract<63:56>(v2844)
  t332 = extract<55:48>(v2844)
  t333 = extract<47:40>(v2844)
  t334 = extract<39:32>(v2844)
  t335 = extract<31:24>(v2844)
  t336 = extract<23:16>(v2844)
  t337 = extract<15:8>(v2844)
  t338 = extract<63:56>(v2857)
  t339 = extract<55:48>(v2857)
  t340 = extract<47:40>(v2857)
  t341 = extract<39:32>(v2857)
  t342 = extract<31:24>(v2857)
  t343 = extract<23:16>(v2857)
  t344 = extract<15:8>(v2857)
  t345 = extract<63:56>(v2961)
  t346 = extract<55:48>(v2961)
  t347 = extract<47:40>(v2961)
  t348 = extract<39:32>(v2961)
  t349 = extract<31:24>(v2961)
  t350 = extract<23:16>(v2961)
  t351 = extract<15:8>(v2961)
  t352 = extract<63:56>(v2987)
  t353 = extract<55:48>(v2987)
  t354 = extract<47:40>(v2987)
  t355 = extract<39:32>(v2987)
  t356 = extract<31:24>(v2987)
  t357 = extract<23:16>(v2987)
  t358 = extract<15:8>(v2987)
  t359 = extract<63:56>(v3000)
  t360 = extract<55:48>(v3000)
  t361 = extract<47:40>(v3000)
  t362 = extract<39:32>(v3000)
  t363 = extract<31:24>(v3000)
  t364 = extract<23:16>(v3000)
  t365 = extract<15:8>(v3000)
  t366 = extract<63:56>(v3013)
  t367 = extract<55:48>(v3013)
  t368 = extract<47:40>(v3013)
  t369 = extract<39:32>(v3013)
  t370 = extract<31:24>(v3013)
  t371 = extract<23:16>(v3013)
  t372 = extract<15:8>(v3013)
  t373 = extract<63:56>(v3026)
  t374 = extract<55:48>(v3026)
  t375 = extract<47:40>(v3026)
  t376 = extract<39:32>(v3026)
  t377 = extract<31:24>(v3026)
  t378 = extract<23:16>(v3026)
  t379 = extract<15:8>(v3026)
  t380 = extract<63:56>(v3039)
  t381 = extract<55:48>(v3039)
  t382 = extract<47:40>(v3039)
  t383 = extract<39:32>(v3039)
  t384 = extract<31:24>(v3039)
  t385 = extract<23:16>(v3039)
  t386 = extract<15:8>(v3039)
  t387 = extract<63:56>(v3989)
  t388 = extract<55:48>(v3989)
  t389 = extract<47:40>(v3989)
  t390 = extract<39:32>(v3989)
  t391 = extract<31:24>(v3989)
  t392 = extract<23:16>(v3989)
  t393 = extract<15:8>(v3989)
  t394 = (extract<31:0>(v5544) & 0x1)
  t395 = extract<63:56>(v5587)
  t396 = extract<55:48>(v5587)
  t397 = extract<47:40>(v5587)
  t398 = extract<39:32>(v5587)
  t399 = extract<31:24>(v5586)
  t400 = extract<23:16>(v5586)
  t401 = extract<15:8>(v5586)
  t402 = extract<63:56>(v5616)
  t403 = extract<55:48>(v5616)
  t404 = extract<47:40>(v5616)
  t405 = extract<39:32>(v5616)
  t406 = extract<31:24>(v5616)
  t407 = extract<23:16>(v5616)
  t408 = extract<15:8>(v5616)
  t409 = (v6425 - v6432)
  t410 = extract<63:56>(v6603)
  t411 = extract<55:48>(v6603)
  t412 = extract<47:40>(v6603)
  t413 = extract<39:32>(v6603)
  t414 = extract<31:24>(v6603)
  t415 = extract<23:16>(v6603)
  t416 = extract<15:8>(v6603)
  t417 = extract<63:56>(v6710)
  t418 = extract<55:48>(v6710)
  t419 = extract<47:40>(v6710)
  t420 = extract<39:32>(v6710)
  t421 = extract<31:24>(v6710)
  t422 = extract<23:16>(v6710)
  t423 = extract<15:8>(v6710)
  t424 = extract<63:56>(v6768)
  t425 = extract<55:48>(v6768)
  t426 = extract<47:40>(v6768)
  t427 = extract<39:32>(v6768)
  t428 = extract<31:24>(v6768)
  t429 = extract<23:16>(v6768)
  t430 = extract<15:8>(v6768)
  t431 = extract<63:56>(v6787)
  t432 = extract<55:48>(v6787)
  t433 = extract<47:40>(v6787)
  t434 = extract<39:32>(v6787)
  t435 = extract<31:24>(v6787)
  t436 = extract<23:16>(v6787)
  t437 = extract<15:8>(v6787)
  t438 = extract<31:0>(v6956)
  t439 = extract<63:56>(v6978)
  t440 = extract<55:48>(v6978)
  t441 = extract<47:40>(v6978)
  t442 = extract<39:32>(v6978)
  t443 = extract<31:24>(v6956)
  t444 = extract<23:16>(v6956)
  t445 = extract<15:8>(v6956)
  t446 = extract<63:56>(v6999)
  t447 = extract<55:48>(v6999)
  t448 = extract<47:40>(v6999)
  t449 = extract<39:32>(v6999)
  t450 = extract<31:24>(v6999)
  t451 = extract<23:16>(v6999)
  t452 = extract<15:8>(v6999)
  t453 = (v7056 & 0xfffffff)
  t454 = (v6958 & 0xfffffff)
  t455 = extract<63:56>(v7076)
  t456 = extract<55:48>(v7076)
  t457 = extract<47:40>(v7076)
  t458 = extract<39:32>(v7076)
  t459 = extract<31:24>(v7075)
  t460 = extract<23:16>(v7075)
  t461 = extract<15:8>(v7075)
  t462 = extract<63:56>(v7098)
  t463 = extract<55:48>(v7098)
  t464 = extract<47:40>(v7098)
  t465 = extract<39:32>(v7098)
  t466 = extract<31:24>(v7098)
  t467 = extract<23:16>(v7098)
  t468 = extract<15:8>(v7098)
  t469 = (extract<31:0>(v7098) & 0xfffffff)
  t470 = extract<31:24>(v7118)
  t471 = extract<23:16>(v7118)
  t472 = extract<15:8>(v7118)
  t473 = extract<7:0>(v7118)
  t474 = extract<31:0>(v7421)
  t475 = (v7423 & 0xfffffff)
  t476 = (v7118 - v7493)
  t477 = (extract<7:0>(v7471) + (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0))
  t478 = zext<?>(v7615)
  t479 = extract<63:56>(v7644)
  t480 = extract<55:48>(v7644)
  t481 = extract<47:40>(v7644)
  t482 = extract<39:32>(v7644)
  t483 = extract<31:24>(v7644)
  t484 = extract<23:16>(v7644)
  t485 = extract<15:8>(v7644)
  t486 = extract<63:56>(v7753)
  t487 = extract<55:48>(v7753)
  t488 = extract<47:40>(v7753)
  t489 = extract<39:32>(v7753)
  t490 = extract<31:24>(v7753)
  t491 = extract<23:16>(v7753)
  t492 = extract<15:8>(v7753)
  t493 = (v6958 | 0x3ffffff)
  t494 = (0x3ffffff + v6958)
  t495 = -(v8121)
  t496 = extract<31:0>((v8117 + v8139))
  t497 = (v8147 + 0x3ffffff)
  t498 = (v8129 & 0xfffffff)
  t499 = (v8150 & 0xfffffff)
  t500 = extract<63:56>(v7858)
  t501 = extract<55:48>(v7858)
  t502 = extract<47:40>(v7858)
  t503 = extract<39:32>(v7858)
  t504 = extract<31:24>(v7858)
  t505 = extract<23:16>(v7858)
  t506 = extract<15:8>(v7858)
  t507 = extract<63:56>(v8268)
  t508 = extract<55:48>(v8268)
  t509 = extract<47:40>(v8268)
  t510 = extract<39:32>(v8268)
  t511 = extract<31:24>(v8268)
  t512 = extract<23:16>(v8268)
  t513 = extract<15:8>(v8268)
  t514 = extract<63:56>(v8293)
  t515 = extract<55:48>(v8293)
  t516 = extract<47:40>(v8293)
  t517 = extract<39:32>(v8293)
  t518 = extract<31:24>(v8293)
  t519 = extract<23:16>(v8293)
  t520 = extract<15:8>(v8293)
  t521 = (v7075 - v8161)
  t522 = (v8169 - v8161)
  t523 = extract<31:0>(v8351)
  t524 = (v8370 - extract<31:0>(v8368))
  t525 = (extract<31:0>(v8398) & 0xf)
  t526 = (extract<31:0>(v8351) + v8400)
  t527 = (v8373 - v8467)
  t528 = -(v8400)
  t529 = (v8494 - extract<31:0>(v8368))
  t530 = (v8467 - v8400)
  t531 = extract<63:56>(v8537)
  t532 = extract<55:48>(v8537)
  t533 = extract<47:40>(v8537)
  t534 = extract<39:32>(v8537)
  t535 = extract<31:24>(v8537)
  t536 = extract<23:16>(v8537)
  t537 = extract<15:8>(v8537)
  t538 = extract<63:56>(v8550)
  t539 = extract<55:48>(v8550)
  t540 = extract<47:40>(v8550)
  t541 = extract<39:32>(v8550)
  t542 = extract<31:24>(v8550)
  t543 = extract<23:16>(v8550)
  t544 = extract<15:8>(v8550)
  t545 = extract<63:56>(v8107)
  t546 = extract<55:48>(v8107)
  t547 = extract<47:40>(v8107)
  t548 = extract<39:32>(v8107)
  t549 = extract<31:24>(v8107)
  t550 = extract<23:16>(v8107)
  t551 = extract<15:8>(v8107)
  t552 = extract<63:56>(v8240)
  t553 = extract<55:48>(v8240)
  t554 = extract<47:40>(v8240)
  t555 = extract<39:32>(v8240)
  t556 = extract<31:24>(v8240)
  t557 = extract<23:16>(v8240)
  t558 = extract<15:8>(v8240)
  t559 = -(((((((~(v8362) & ~(v8366)) == 1) ? 0x1 : 0x0) & ((v8509 == 1) ? 0x1 : 0x0)) | (((~(v8478) & ~(v8482)) == 1) ? 0x1 : 0x0)) - zext<?>(v8529)))
  t560 = zext<?>(v8610)
  t561 = extract<63:56>(v8679)
  t562 = extract<55:48>(v8679)
  t563 = extract<47:40>(v8679)
  t564 = extract<39:32>(v8679)
  t565 = extract<31:24>(v8679)
  t566 = extract<23:16>(v8679)
  t567 = extract<15:8>(v8679)
  t568 = extract<63:56>(v8971)
  t569 = extract<55:48>(v8971)
  t570 = extract<47:40>(v8971)
  t571 = extract<39:32>(v8971)
  t572 = extract<31:24>(v8971)
  t573 = extract<23:16>(v8971)
  t574 = extract<15:8>(v8971)
  t575 = extract<63:56>(v9036)
  t576 = extract<55:48>(v9036)
  t577 = extract<47:40>(v9036)
  t578 = extract<39:32>(v9036)
  t579 = extract<31:24>(v9036)
  t580 = extract<23:16>(v9036)
  t581 = extract<15:8>(v9036)
  t582 = extract<63:56>(v9149)
  t583 = extract<55:48>(v9149)
  t584 = extract<47:40>(v9149)
  t585 = extract<39:32>(v9149)
  t586 = extract<31:24>(v9149)
  t587 = extract<23:16>(v9149)
  t588 = extract<15:8>(v9149)
  t589 = extract<63:56>(v9248)
  t590 = extract<55:48>(v9248)
  t591 = extract<47:40>(v9248)
  t592 = extract<39:32>(v9248)
  t593 = extract<31:24>(v9248)
  t594 = extract<23:16>(v9248)
  t595 = extract<15:8>(v9248)
  t596 = extract<63:56>(v9277)
  t597 = extract<55:48>(v9277)
  t598 = extract<47:40>(v9277)
  t599 = extract<39:32>(v9277)
  t600 = extract<31:24>(v9277)
  t601 = extract<23:16>(v9277)
  t602 = extract<15:8>(v9277)
  t603 = extract<7:0>(v9544)
  t604 = (0x2 * extract<7:0>(v9544))
  t605 = (0x3 * extract<7:0>(v9544))
  t606 = (0x4 * extract<7:0>(v9544))
  t607 = (0x5 * extract<7:0>(v9544))
  t608 = (0x6 * extract<7:0>(v9544))
  t609 = (0x7 * extract<7:0>(v9544))
  t610 = (0x8 * extract<7:0>(v9544))
  t611 = (0x9 * extract<7:0>(v9544))
  t612 = (0xa * extract<7:0>(v9544))
  t613 = (0xb * extract<7:0>(v9544))
  t614 = (0xc * extract<7:0>(v9544))
  t615 = (0xd * extract<7:0>(v9544))
  t616 = (0xe * extract<7:0>(v9544))
  t617 = (0xf * extract<7:0>(v9544))
  t618 = (0x10 * extract<7:0>(v9544))
  t619 = (0x11 * extract<7:0>(v9544))
  t620 = (0x12 * extract<7:0>(v9544))
  t621 = (0x13 * extract<7:0>(v9544))
  t622 = (0x14 * extract<7:0>(v9544))
  t623 = (0x15 * extract<7:0>(v9544))
  t624 = (0x16 * extract<7:0>(v9544))
  t625 = (0x17 * extract<7:0>(v9544))
  t626 = (0x18 * extract<7:0>(v9544))
  t627 = (0x19 * extract<7:0>(v9544))
  t628 = (0x1a * extract<7:0>(v9544))
  t629 = (0x1b * extract<7:0>(v9544))
  t630 = (0x1c * extract<7:0>(v9544))
  t631 = (0x1d * extract<7:0>(v9544))
  t632 = (0x1e * extract<7:0>(v9544))
  t633 = (0x1f * extract<7:0>(v9544))
  t634 = (0x20 * extract<7:0>(v9544))
  t635 = (0x21 * extract<7:0>(v9544))
  t636 = (0x22 * extract<7:0>(v9544))
  t637 = (0x23 * extract<7:0>(v9544))
  t638 = (0x24 * extract<7:0>(v9544))
  t639 = (0x25 * extract<7:0>(v9544))
  t640 = (0x26 * extract<7:0>(v9544))
  t641 = (0x27 * extract<7:0>(v9544))
  t642 = (0x28 * extract<7:0>(v9544))
  t643 = (0x29 * extract<7:0>(v9544))
  t644 = (0x2a * extract<7:0>(v9544))
  t645 = (0x2b * extract<7:0>(v9544))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14269401f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424b242f: mov rbp, rsp
    rbp = v2770;

    // 0x1424b2439: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424b2444: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424b244d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424b2462: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1424b246b: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1424b2473: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1424b249a: mov r14, rdx
    r14 = v2887;

    // 0x1424b24a4: mov rax, rbx
    rax = v2891;

    // 0x1424b24a7: sub rax, r9
    rax = t1;

    // 0x1424b24b1: sub rax, r8
    rax = t2;

    // 0x1424b24be: add rcx, rax
    rcx = t3;

    // 0x1424b24c1: imul rcx, rdx
    rcx = v2924;

    // 0x1424b24d6: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1424b24de: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1424b24e6: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1424b24f5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1424b2501: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1424b250d: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1424b2519: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1424b2528: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1424b2534: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1424b2543: lea rsi, [r10 + r9]
    rsi = t4;

    // 0x1424b255e: mov r9, rbx
    r9 = v2891;

    // 0x1424b2564: mov rsi, r9
    rsi = v3078;

    // 0x1424b257b: imul r10, r14
    r10 = v3098;

    // 0x1424b25b7: imul r10, r14
    r10 = v3171;

    // 0x1424b25d9: mov r9, r11
    r9 = v2859;

    // 0x1424b25df: mov r11, rbx
    r11 = v2891;

    // 0x1424b25e5: mov r14, r11
    r14 = v3216;

    // 0x1424b261b: mov r15, rax
    r15 = v3275;

    // 0x1424b2650: imul rcx, r14
    rcx = v3236;

    // 0x1424b2682: imul r15, r14
    r15 = v3402;

    // 0x1424b2696: add r13, rdx
    r13 = v3430;

    // 0x1424b26b3: add r15, rdx
    r15 = v3457;

    // 0x1424b26bd: mov r12, r15
    r12 = v3459;

    // 0x1424b26de: mov r9, rdx
    r9 = v3201;

    // 0x1424b26f6: mov r9, r13
    r9 = v3516;

    // 0x1424b272c: mov rdx, rax
    rdx = v3636;

    // 0x1424b2736: mov rax, rbx
    rax = v3643;

    // 0x1424b2739: mov r13, qword ptr [rbp - 0x28]
    r13 = v2889;

    // 0x1424b273d: imul rax, r13
    rax = v3664;

    // 0x1424b2741: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3013;

    // 0x1424b2748: sub rdi, rdx
    rdi = t5;

    // 0x1424b274b: sub rdi, rax
    rdi = t6;

    // 0x1424b2755: mov r12, qword ptr [rbp - 0x18]
    r12 = v3307;

    // 0x1424b275d: add r9, rdi
    r9 = v3698;

    // 0x1424b2760: sub rbx, rdi
    rbx = v3690;

    // 0x1424b276d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3205;

    // 0x1424b2784: imul r15, r13
    r15 = v3743;

    // 0x1424b27bc: sub rax, rdi
    rax = v3799;

    // 0x1424b27cc: mov rax, qword ptr [rbp - 0x30]
    rax = v2938;

    // 0x1424b27da: add rax, rdi
    rax = v3839;

    // 0x1424b27ee: add rax, rax
    rax = v3868;

    // 0x1424b27fb: lea r15, [rsi + rdi]
    r15 = v3883;

    // 0x1424b27ff: mov r12, r15
    r12 = v3885;

    // 0x1424b2802: sub r15, rax
    r15 = v3885;

    // 0x1424b2805: mov rax, qword ptr [rbp - 0x20]
    rax = v3275;

    // 0x1424b281b: mov rdx, rsi
    rdx = v3150;

    // 0x1424b2844: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2987;

    // 0x1424b2860: mov rax, rdx
    rax = v4019;

    // 0x1424b2890: mov rdx, rsi
    rdx = v4093;

    // 0x1424b28a0: mov r10, rdi
    r10 = v4114;

    // 0x1424b28fc: mov r8, rdi
    r8 = v4246;

    // 0x1424b28ff: mov r10, qword ptr [rbp - 0x58]
    r10 = v2974;

    // 0x1424b2903: mov rcx, r10
    rcx = v4255;

    // 0x1424b2914: mov rax, rcx
    rax = v4259;

    // 0x1424b291a: mov rsi, rax
    rsi = v4270;

    // 0x1424b2939: mov rax, rcx
    rax = v4289;

    // 0x1424b294a: add rax, rsi
    rax = v4275;

    // 0x1424b297d: mov rdx, rax
    rdx = v4317;

    // 0x1424b298a: mov r14, rax
    r14 = v4317;

    // 0x1424b29c0: mov r12, rax
    r12 = v4317;

    // 0x1424b29f4: mov rsi, qword ptr [rbx + r9]
    rsi = t7;

    // 0x1424b2a2c: mov rcx, r8
    rcx = v4253;

    // 0x1424b2a3c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2889;

    // 0x1424b2a40: imul rax, rbx
    rax = v4726;

    // 0x1424b2a54: mov r13, qword ptr [rbp - 0x10]
    r13 = v3205;

    // 0x1424b2a65: add rcx, rsi
    rcx = t8;

    // 0x1424b2a68: mov r14, qword ptr [rbp - 0x18]
    r14 = v3307;

    // 0x1424b2a70: add rax, rcx
    rax = v4748;

    // 0x1424b2a73: sub rdx, rcx
    rdx = v4775;

    // 0x1424b2a83: mov r15, qword ptr [rbp - 0x20]
    r15 = v3275;

    // 0x1424b2a8b: add rcx, rax
    rcx = v4797;

    // 0x1424b2a9f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3054;

    // 0x1424b2aa6: mov rsi, rdx
    rsi = v4850;

    // 0x1424b2aa9: xor rsi, rax
    rsi = v4848;

    // 0x1424b2ab0: mov rcx, rsi
    rcx = v4861;

    // 0x1424b2ab7: mov r8, rsi
    r8 = v4861;

    // 0x1424b2acb: mov r9, rdx
    r9 = v4850;

    // 0x1424b2ace: mov r10, rdx
    r10 = v4850;

    // 0x1424b2ad1: xor r9, rdi
    r9 = v4890;

    // 0x1424b2ad8: mov rcx, r9
    rcx = v4903;

    // 0x1424b2adf: mov rdx, r9
    rdx = v4903;

    // 0x1424b2b01: mov rdi, r10
    rdi = v4894;

    // 0x1424b2b04: xor rdi, rsi
    rdi = v4954;

    // 0x1424b2b0b: mov rcx, rdi
    rcx = v4965;

    // 0x1424b2b12: mov rax, rdi
    rax = v4965;

    // 0x1424b2b30: mov rdi, r10
    rdi = v4894;

    // 0x1424b2b33: xor rdi, rsi
    rdi = v5012;

    // 0x1424b2b3a: mov rcx, rdi
    rcx = v5023;

    // 0x1424b2b41: mov r9, rdi
    r9 = v5023;

    // 0x1424b2b99: mov r9, r10
    r9 = v4894;

    // 0x1424b2b9c: xor r9, rdi
    r9 = v5132;

    // 0x1424b2ba3: mov rcx, r9
    rcx = v5143;

    // 0x1424b2baa: mov r10, r9
    r10 = v5143;

    // 0x1424b2bd0: mov r8, rdx
    r8 = v5207;

    // 0x1424b2bdd: mov r11, qword ptr [rbp - 0x48]
    r11 = v2844;

    // 0x1424b2be1: mov r9, r11
    r9 = v5213;

    // 0x1424b2be4: xor r9, rdi
    r9 = t9;

    // 0x1424b2be7: imul r9, rdi
    r9 = t10;

    // 0x1424b2beb: mov rcx, r9
    rcx = v5224;

    // 0x1424b2bee: shr rcx, 0x3c
    rcx = t11;

    // 0x1424b2bf2: mov rdx, r9
    rdx = v5224;

    // 0x1424b2bf5: shr rdx, 0x20
    rdx = t12;

    // 0x1424b2bf9: shr rdx, cl
    rdx = t13;

    // 0x1424b2c06: xor rdx, r9
    rdx = t14;

    // 0x1424b2c09: imul rdx, rdi
    rdx = t15;

    // 0x1424b2c17: mov r9, r11
    r9 = v5213;

    // 0x1424b2c1a: xor r9, rdi
    r9 = t16;

    // 0x1424b2c1d: imul r9, rdi
    r9 = t17;

    // 0x1424b2c21: mov rcx, r9
    rcx = v5293;

    // 0x1424b2c24: shr rcx, 0x3c
    rcx = t18;

    // 0x1424b2c28: mov rsi, r9
    rsi = v5293;

    // 0x1424b2c2b: shr rsi, 0x20
    rsi = t19;

    // 0x1424b2c2f: shr rsi, cl
    rsi = t20;

    // 0x1424b2c32: xor rsi, r9
    rsi = t21;

    // 0x1424b2c35: imul rsi, rdi
    rsi = t22;

    // 0x1424b2c39: xor rsi, rdx
    rsi = t23;

    // 0x1424b2c46: mov r9, r11
    r9 = v5213;

    // 0x1424b2c49: xor r9, rdi
    r9 = t24;

    // 0x1424b2c4c: imul r9, rdi
    r9 = t25;

    // 0x1424b2c50: mov rcx, r9
    rcx = v5351;

    // 0x1424b2c53: shr rcx, 0x3c
    rcx = t26;

    // 0x1424b2c57: mov r10, r9
    r10 = v5351;

    // 0x1424b2c5a: shr r10, 0x20
    r10 = t27;

    // 0x1424b2c5e: shr r10, cl
    r10 = t28;

    // 0x1424b2c6b: xor rcx, rsi
    rcx = t29;

    // 0x1424b2c6e: xor r10, r9
    r10 = t30;

    // 0x1424b2c71: imul r10, rdi
    r10 = t31;

    // 0x1424b2c75: xor r10, rdx
    r10 = t32;

    // 0x1424b2c82: xor r9, r10
    r9 = t33;

    // 0x1424b2c85: or r9, rcx
    r9 = t34;

    // 0x1424b2c92: mov rdi, r11
    rdi = v5213;

    // 0x1424b2c95: xor rdi, rsi
    rdi = t35;

    // 0x1424b2c98: imul rdi, rsi
    rdi = t36;

    // 0x1424b2c9c: mov rcx, rdi
    rcx = v5434;

    // 0x1424b2c9f: shr rcx, 0x3c
    rcx = t37;

    // 0x1424b2ca3: mov r10, rdi
    r10 = v5434;

    // 0x1424b2ca6: shr r10, 0x20
    r10 = t38;

    // 0x1424b2caa: shr r10, cl
    r10 = t39;

    // 0x1424b2cad: xor r10, rdi
    r10 = t40;

    // 0x1424b2cb0: imul r10, rsi
    r10 = t41;

    // 0x1424b2cb4: xor r10, rdx
    r10 = t42;

    // 0x1424b2cc1: xor rcx, r10
    rcx = t43;

    // 0x1424b2cdb: sub rsi, rax
    rsi = v5514;

    // 0x1424b2cde: imul rsi, rdi
    rsi = v5516;

    // 0x1424b2ce4: or rcx, r9
    rcx = t44;

    // 0x1424b2ce7: sete dil
    rdi = t45;

    // 0x1424b2ceb: mov r9, rdi
    r9 = v5542;

    // 0x1424b2cf8: mov r10, r11
    r10 = v5213;

    // 0x1424b2cfb: xor r10, rdi
    r10 = t46;

    // 0x1424b2cfe: imul r10, rdi
    r10 = t47;

    // 0x1424b2d02: mov rcx, r10
    rcx = v5557;

    // 0x1424b2d05: shr rcx, 0x3c
    rcx = t48;

    // 0x1424b2d09: mov r8, r10
    r8 = v5557;

    // 0x1424b2d0c: shr r8, 0x20
    r8 = t49;

    // 0x1424b2d10: shr r8, cl
    r8 = t50;

    // 0x1424b2d13: and r9d, ebx
    r9 = t51;

    // 0x1424b2d1a: xor r8, r10
    r8 = t52;

    // 0x1424b2d1d: imul r8, rdi
    r8 = t53;

    // 0x1424b2d21: xor r8, rdx
    r8 = t54;

    // 0x1424b2d2b: add rsi, rax
    rsi = v5524;

    // 0x1424b2d2e: mov rcx, r8
    rcx = v5616;

    // 0x1424b2d31: sub rcx, rsi
    rcx = t55;

    // 0x1424b2d3e: add r12, rcx
    r12 = t56;

    // 0x1424b2d41: imul r12, r9
    r12 = t57;

    // 0x1424b2d45: add r12, rsi
    r12 = t58;

    // 0x1424b2d52: mov rax, qword ptr [rbp - 0x58]
    rax = v2974;

    // 0x1424b2d56: mov rsi, rax
    rsi = v5676;

    // 0x1424b2d59: xor rsi, rdi
    rsi = v5674;

    // 0x1424b2d60: mov rcx, rsi
    rcx = v5687;

    // 0x1424b2d67: mov rdx, rsi
    rdx = v5687;

    // 0x1424b2d7e: mov r9, rax
    r9 = v5676;

    // 0x1424b2d81: mov r10, rax
    r10 = v5676;

    // 0x1424b2d84: xor r9, r8
    r9 = v5723;

    // 0x1424b2d8b: mov rcx, r9
    rcx = v5736;

    // 0x1424b2d92: mov rsi, r9
    rsi = v5736;

    // 0x1424b2db4: mov r8, rax
    r8 = v5676;

    // 0x1424b2db7: xor r8, rdi
    r8 = v5787;

    // 0x1424b2dbe: mov rcx, r8
    rcx = v5798;

    // 0x1424b2dc5: mov r9, r8
    r9 = v5798;

    // 0x1424b2df6: mov rax, r14
    rax = v4791;

    // 0x1424b2e05: sub rdx, r12
    rdx = t59;

    // 0x1424b2e26: mov r8, r10
    r8 = v5727;

    // 0x1424b2e29: xor r8, rdi
    r8 = v5917;

    // 0x1424b2e30: mov rcx, r8
    rcx = v5928;

    // 0x1424b2e37: mov r9, r8
    r9 = v5928;

    // 0x1424b2e5e: mov r9, rdi
    r9 = v5992;

    // 0x1424b2e6b: mov r8, r10
    r8 = v5727;

    // 0x1424b2e6e: xor r8, rdi
    r8 = v5996;

    // 0x1424b2e75: mov rcx, r8
    rcx = v6007;

    // 0x1424b2e7c: mov r10, r8
    r10 = v6007;

    // 0x1424b2e8c: mov rbx, r9
    rbx = v6038;

    // 0x1424b2ea4: mov r8, r10
    r8 = v6069;

    // 0x1424b2ea7: sub r8, r12
    r8 = t60;

    // 0x1424b2eaa: sub r8, rdx
    r8 = v6089;

    // 0x1424b2eb7: mov r11, qword ptr [rbp - 0x90]
    r11 = v2857;

    // 0x1424b2ebe: mov r10, r11
    r10 = v6107;

    // 0x1424b2ec1: xor r10, r9
    r10 = t61;

    // 0x1424b2ec4: imul r10, r9
    r10 = t62;

    // 0x1424b2ec8: mov rcx, r10
    rcx = v6118;

    // 0x1424b2ecb: shr rcx, 0x3c
    rcx = t63;

    // 0x1424b2ecf: mov rdi, r10
    rdi = v6118;

    // 0x1424b2ed2: shr rdi, 0x20
    rdi = t64;

    // 0x1424b2ed6: shr rdi, cl
    rdi = t65;

    // 0x1424b2ee3: add rsi, r8
    rsi = t66;

    // 0x1424b2ee6: xor rdi, r10
    rdi = t67;

    // 0x1424b2ee9: imul rdi, r9
    rdi = t68;

    // 0x1424b2ef7: mov r9, r11
    r9 = v6107;

    // 0x1424b2efa: mov r14, r11
    r14 = v6107;

    // 0x1424b2efd: xor r9, r8
    r9 = t69;

    // 0x1424b2f00: imul r9, r8
    r9 = t70;

    // 0x1424b2f04: mov rcx, r9
    rcx = v6181;

    // 0x1424b2f07: shr rcx, 0x3c
    rcx = t71;

    // 0x1424b2f0b: mov r11, r9
    r11 = v6181;

    // 0x1424b2f0e: shr r11, 0x20
    r11 = t72;

    // 0x1424b2f12: shr r11, cl
    r11 = t73;

    // 0x1424b2f15: xor r11, r9
    r11 = t74;

    // 0x1424b2f18: imul r11, r8
    r11 = t75;

    // 0x1424b2f1c: xor r11, rdi
    r11 = t76;

    // 0x1424b2f29: xor r10, r11
    r10 = t77;

    // 0x1424b2f36: mov r9, r14
    r9 = v6172;

    // 0x1424b2f39: xor r9, r8
    r9 = t78;

    // 0x1424b2f3c: imul r9, r8
    r9 = t79;

    // 0x1424b2f40: mov rcx, r9
    rcx = v6248;

    // 0x1424b2f43: shr rcx, 0x3c
    rcx = t80;

    // 0x1424b2f47: mov r11, r9
    r11 = v6248;

    // 0x1424b2f4a: shr r11, 0x20
    r11 = t81;

    // 0x1424b2f4e: shr r11, cl
    r11 = t82;

    // 0x1424b2f51: xor r11, r9
    r11 = t83;

    // 0x1424b2f54: imul r11, r8
    r11 = t84;

    // 0x1424b2f58: xor r11, rdi
    r11 = t85;

    // 0x1424b2f65: xor rcx, r11
    rcx = t86;

    // 0x1424b2f6f: mov rax, r15
    rax = v4823;

    // 0x1424b2f78: add r8, r12
    r8 = v5666;

    // 0x1424b2f85: sub r9, r8
    r9 = t87;

    // 0x1424b2f94: or rcx, r10
    rcx = t88;

    // 0x1424b2f97: sete bl
    rbx = t89;

    // 0x1424b2fa4: mov r11, r14
    r11 = v6172;

    // 0x1424b2fa7: mov r15, r14
    r15 = v6172;

    // 0x1424b2faa: xor r11, r10
    r11 = t90;

    // 0x1424b2fad: imul r11, r10
    r11 = t91;

    // 0x1424b2fb1: mov rcx, r11
    rcx = v6378;

    // 0x1424b2fb4: shr rcx, 0x3c
    rcx = t92;

    // 0x1424b2fb8: mov r14, r11
    r14 = v6378;

    // 0x1424b2fbb: shr r14, 0x20
    r14 = t93;

    // 0x1424b2fbf: shr r14, cl
    r14 = t94;

    // 0x1424b2fc4: xor r14, r11
    r14 = t95;

    // 0x1424b2fc7: imul r14, r10
    r14 = t96;

    // 0x1424b2fcb: xor r14, rdi
    r14 = t97;

    // 0x1424b2fdd: sete al
    rax = t98;

    // 0x1424b2fea: mov r11, r15
    r11 = v6369;

    // 0x1424b2fed: xor r11, r10
    r11 = t99;

    // 0x1424b2ff0: imul r11, r10
    r11 = t100;

    // 0x1424b2ff4: mov rcx, r11
    rcx = v6462;

    // 0x1424b2ff7: shr rcx, 0x3c
    rcx = t101;

    // 0x1424b2ffb: mov r14, r11
    r14 = v6462;

    // 0x1424b2ffe: shr r14, 0x20
    r14 = t102;

    // 0x1424b3002: shr r14, cl
    r14 = t103;

    // 0x1424b3008: mov rbx, rax
    rbx = v6449;

    // 0x1424b3011: xor r14, r11
    r14 = t104;

    // 0x1424b3014: imul r14, r10
    r14 = t105;

    // 0x1424b3018: xor r14, rdi
    r14 = t106;

    // 0x1424b301b: sub r14, r12
    r14 = t107;

    // 0x1424b301e: sub r14, rdx
    r14 = v6531;

    // 0x1424b3021: sub r14, rsi
    r14 = v6539;

    // 0x1424b3024: sub r14, r9
    r14 = v6547;

    // 0x1424b3031: add rax, r14
    rax = t108;

    // 0x1424b3034: add r8, qword ptr [rbp - 0xf0]
    r8 = t109;

    // 0x1424b303b: add r8, r9
    r8 = v6573;

    // 0x1424b3048: add rcx, r8
    rcx = t110;

    // 0x1424b304f: add rcx, rax
    rcx = v6591;

    // 0x1424b3059: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x1424b305d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4623;

    // 0x1424b3061: sub r13, rsi
    r13 = t111;

    // 0x1424b3064: mov rax, qword ptr [rbp - 0x88]
    rax = v5253;

    // 0x1424b3079: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3205;

    // 0x1424b3087: add rsi, rax
    rsi = v6624;

    // 0x1424b308a: mov rdi, rdx
    rdi = v6644;

    // 0x1424b308d: sub rdi, rsi
    rdi = t112;

    // 0x1424b309a: add rdi, rdx
    rdi = t113;

    // 0x1424b309d: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6682;

    // 0x1424b30a2: add rax, rdi
    rax = v6690;

    // 0x1424b30a5: sub r13, rax
    r13 = t114;

    // 0x1424b30a8: add rdi, rsi
    rdi = t115;

    // 0x1424b30b2: mov rdx, r13
    rdx = v6702;

    // 0x1424b30b5: imul rdx, qword ptr [rbp - 0x80]
    rdx = t116;

    // 0x1424b30c7: lea rcx, [rdi + rdx]
    rcx = t117;

    // 0x1424b30cb: sub rax, rcx
    rax = t118;

    // 0x1424b30d8: add rsi, rax
    rsi = t119;

    // 0x1424b30e0: add rdx, rsi
    rdx = v6731;

    // 0x1424b30e7: add rsi, rcx
    rsi = v6744;

    // 0x1424b30f6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2974;

    // 0x1424b30fa: mov r12, rdi
    r12 = v6808;

    // 0x1424b3100: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3000;

    // 0x1424b3104: mov r15, rdx
    r15 = v6819;

    // 0x1424b3107: and r15, rax
    r15 = t120;

    // 0x1424b310a: mov r10, rdx
    r10 = v6819;

    // 0x1424b310d: mov r14, rdx
    r14 = v6819;

    // 0x1424b3110: shr r10, 0x16
    r10 = t121;

    // 0x1424b3114: and r10, rax
    r10 = t122;

    // 0x1424b311e: mov rax, r15
    rax = v6823;

    // 0x1424b3125: mov rcx, rax
    rcx = v6864;

    // 0x1424b312f: mov rdx, r10
    rdx = v6841;

    // 0x1424b3136: mov rax, rdx
    rax = v6883;

    // 0x1424b313d: mov r8, r15
    r8 = v6823;

    // 0x1424b3144: mov rbx, r8
    rbx = v6898;

    // 0x1424b314b: add rbx, rcx
    rbx = v6868;

    // 0x1424b314e: mov r11, rbx
    r11 = v6911;

    // 0x1424b3151: add rbx, rax
    rbx = v6889;

    // 0x1424b3168: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3013;

    // 0x1424b316f: lea ecx, [rbx + r9]
    rcx = t123;

    // 0x1424b3178: mov rax, rcx
    rax = v6959;

    // 0x1424b317b: sub eax, ebx
    rax = t123;

    // 0x1424b317d: mov rbx, rax
    rbx = v6978;

    // 0x1424b3187: sub r13, qword ptr [rbp - 0x18]
    r13 = t124;

    // 0x1424b319b: mov rax, qword ptr [rbp - 0x10]
    rax = v3205;

    // 0x1424b31ac: mov eax, r9d
    rax = t125;

    // 0x1424b31af: and eax, r13d
    rax = t126;

    // 0x1424b31b2: and ecx, r13d
    rcx = t127;

    // 0x1424b31b5: and ebx, r13d
    rbx = t128;

    // 0x1424b31b8: mov r13, rbx
    r13 = v7076;

    // 0x1424b31c2: mov rbx, r9
    rbx = v6956;

    // 0x1424b31c5: shr rbx, 0x1c
    rbx = t129;

    // 0x1424b31d5: and ebx, esi
    rbx = t130;

    // 0x1424b31fa: shr r14, 0x2c
    r14 = t131;

    // 0x1424b3202: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2974;

    // 0x1424b320e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6938;

    // 0x1424b3212: mov rax, rsi
    rax = v7208;

    // 0x1424b3243: mov r8, rsi
    r8 = v7208;

    // 0x1424b3248: mov rdi, r9
    rdi = v6956;

    // 0x1424b324b: shr rdi, 0x37
    rdi = t132;

    // 0x1424b3260: mov r14, r9
    r14 = v6956;

    // 0x1424b3263: shr r14, 0x1b
    r14 = t133;

    // 0x1424b3267: mov rax, r8
    rax = v7301;

    // 0x1424b3284: mov r12, qword ptr [rbp - 0xc0]
    r12 = v7148;

    // 0x1424b328b: mov rax, qword ptr [rbp - 0xd0]
    rax = v7098;

    // 0x1424b3292: lea r10d, [r12 + rax]
    r10 = t134;

    // 0x1424b3296: mov edi, r10d
    rdi = t134;

    // 0x1424b3299: sub edi, esi
    rdi = t134;

    // 0x1424b329d: add edi, edx
    rdi = t134;

    // 0x1424b329f: mov r11d, edi
    r11 = t134;

    // 0x1424b32a7: and r11d, eax
    r11 = t135;

    // 0x1424b32aa: shl rdi, 0x1c
    rdi = t136;

    // 0x1424b32ae: shr r9, 0x38
    r9 = t137;

    // 0x1424b32b5: add r10d, edx
    r10 = t134;

    // 0x1424b32b8: and r10d, eax
    r10 = t138;

    // 0x1424b32c2: seta r8b
    r8 = t139;

    // 0x1424b32d7: or al, r8b
    rax = t139;

    // 0x1424b32f6: add cl, r9b
    rcx = t140;

    // 0x1424b32f9: add cl, al
    rcx = t141;

    // 0x1424b32fb: sub cl, r8b
    rcx = t141;

    // 0x1424b32fe: mov rax, qword ptr [rbp - 0xc8]
    rax = v7076;

    // 0x1424b3305: lea rsi, [rax + rdi]
    rsi = t142;

    // 0x1424b3309: movzx eax, cl
    rax = t143;

    // 0x1424b330c: shl rax, 0x38
    rax = t144;

    // 0x1424b331a: and rsi, rcx
    rsi = t145;

    // 0x1424b331d: or rsi, rax
    rsi = t146;

    // 0x1424b3323: shr rsi, cl
    rsi = t147;

    // 0x1424b332a: mov rax, qword ptr [rbp - 0x30]
    rax = v3847;

    // 0x1424b332e: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3903;

    // 0x1424b3335: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4829;

    // 0x1424b3340: mov rax, rsi
    rax = v7644;

    // 0x1424b3343: sub rax, qword ptr [rbp - 0x108]
    rax = t148;

    // 0x1424b334a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6768;

    // 0x1424b334e: add rdx, qword ptr [rbp - 0x110]
    rdx = t149;

    // 0x1424b3355: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7018;

    // 0x1424b335c: sub rax, rsi
    rax = v7681;

    // 0x1424b335f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6999;

    // 0x1424b3363: sub rcx, rsi
    rcx = v7709;

    // 0x1424b3366: add rdx, rsi
    rdx = v7691;

    // 0x1424b3369: mov r13, qword ptr [rbp - 0x78]
    r13 = v6339;

    // 0x1424b3371: sub rcx, rax
    rcx = v7711;

    // 0x1424b3374: add rdx, rax
    rdx = v7719;

    // 0x1424b337c: add rdx, rcx
    rdx = v7741;

    // 0x1424b3383: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3205;

    // 0x1424b338d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2818;

    // 0x1424b3391: mov rcx, rsi
    rcx = v7791;

    // 0x1424b3394: and rcx, 0xffffffffffffff00
    rcx = t150;

    // 0x1424b339f: or r11, rcx
    r11 = t151;

    // 0x1424b33bc: mov rcx, rsi
    rcx = v7791;

    // 0x1424b33bf: sub rcx, r11
    rcx = t152;

    // 0x1424b33c2: mov r12, qword ptr [rbp - 0x88]
    r12 = v5253;

    // 0x1424b33c9: mov rax, r12
    rax = v7840;

    // 0x1424b33d0: add r11, rax
    r11 = v7804;

    // 0x1424b33d3: mov r10, qword ptr [rbp - 0x70]
    r10 = v3026;

    // 0x1424b33d7: xor r9, r10
    r9 = t153;

    // 0x1424b33da: sub r10, r11
    r10 = t154;

    // 0x1424b33dd: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5496;

    // 0x1424b33e1: imul r10, rbx
    r10 = v7865;

    // 0x1424b33e5: add rax, r10
    rax = v7875;

    // 0x1424b33e8: sub rcx, rax
    rcx = t155;

    // 0x1424b33eb: mov rax, rcx
    rax = v7887;

    // 0x1424b33ee: mov r8, rcx
    r8 = v7887;

    // 0x1424b33f1: mov r15, qword ptr [rbp - 0x80]
    r15 = v5587;

    // 0x1424b33f5: imul rax, r15
    rax = t156;

    // 0x1424b3406: sub rcx, r11
    rcx = t157;

    // 0x1424b3409: sub rcx, r10
    rcx = t158;

    // 0x1424b340c: sub rcx, rax
    rcx = t159;

    // 0x1424b3419: add rsi, rcx
    rsi = t160;

    // 0x1424b341c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6038;

    // 0x1424b3420: or rcx, qword ptr [rbp - 0x48]
    rcx = v5884;

    // 0x1424b343d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2957;

    // 0x1424b344c: sub rdi, r11
    rdi = t161;

    // 0x1424b344f: sub rdi, r10
    rdi = t162;

    // 0x1424b3452: sub rdi, rax
    rdi = t163;

    // 0x1424b3455: sub rdi, rsi
    rdi = v8023;

    // 0x1424b3458: add rsi, rax
    rsi = v7901;

    // 0x1424b345b: add r10, r11
    r10 = t164;

    // 0x1424b345e: sub r8, rsi
    r8 = t165;

    // 0x1424b3461: add r10, rsi
    r10 = t166;

    // 0x1424b346e: add rdi, rax
    rdi = t167;

    // 0x1424b3475: sub r8, rdi
    r8 = v8055;

    // 0x1424b3478: add r10, rdi
    r10 = v8063;

    // 0x1424b347b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6495;

    // 0x1424b3483: add r10, r8
    r10 = v8093;

    // 0x1424b348b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6978;

    // 0x1424b3492: mov ecx, esi
    rcx = t123;

    // 0x1424b3494: or ecx, eax
    rcx = t168;

    // 0x1424b3496: add eax, esi
    rax = t169;

    // 0x1424b3498: neg ecx
    rcx = t170;

    // 0x1424b349a: lea r11d, [rsi + rcx]
    r11 = t171;

    // 0x1424b349e: add r11d, 0x3ffffff
    r11 = t172;

    // 0x1424b34aa: and eax, ecx
    rax = t173;

    // 0x1424b34ac: and r11d, ecx
    r11 = t174;

    // 0x1424b34af: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3205;

    // 0x1424b34b8: mov r13, qword ptr [rbp - 0x178]
    r13 = v2831;

    // 0x1424b34c3: sub r13, r9
    r13 = t175;

    // 0x1424b34cc: or rcx, rdi
    rcx = v8211;

    // 0x1424b34d3: imul r13, rcx
    r13 = v8201;

    // 0x1424b34d7: add r13, r9
    r13 = t176;

    // 0x1424b34da: mov rsi, r15
    rsi = v7899;

    // 0x1424b34dd: or rsi, rbx
    rsi = t177;

    // 0x1424b34e0: or rsi, r12
    rsi = v8250;

    // 0x1424b34e3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2961;

    // 0x1424b34ea: mov r9, qword ptr [rbp - 0x140]
    r9 = v4253;

    // 0x1424b34f1: sub rcx, r9
    rcx = t178;

    // 0x1424b34fb: imul rsi, rcx
    rsi = t179;

    // 0x1424b34ff: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4707;

    // 0x1424b3506: sub rcx, rsi
    rcx = t180;

    // 0x1424b3510: mov r8, qword ptr [rbp - 0x90]
    r8 = v2857;

    // 0x1424b3517: lea rbx, [rcx + r8]
    rbx = t181;

    // 0x1424b3520: add rsi, rbx
    rsi = v8287;

    // 0x1424b3523: add r9, rsi
    r9 = t182;

    // 0x1424b352e: seta cl
    rcx = t183;

    // 0x1424b3537: seta r15b
    r15 = t184;

    // 0x1424b353b: mov eax, ecx
    rax = t185;

    // 0x1424b353d: sub eax, r15d
    rax = t186;

    // 0x1424b3540: mov r8, rax
    r8 = v8374;

    // 0x1424b3543: shl r8, 0x1c
    r8 = t187;

    // 0x1424b3547: or r11, r8
    r11 = t188;

    // 0x1424b354a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7098;

    // 0x1424b3551: and edx, 0xf
    rdx = t189;

    // 0x1424b3554: mov r12, qword ptr [rbp - 0x118]
    r12 = v7212;

    // 0x1424b355f: add r12d, edx
    r12 = t189;

    // 0x1424b3562: add r12d, dword ptr [rbp - 0xc0]
    r12 = t189;

    // 0x1424b3571: mov r8d, r12d
    r8 = t189;

    // 0x1424b3574: sub r8d, r14d
    r8 = t189;

    // 0x1424b357d: sub r8d, edx
    r8 = t189;

    // 0x1424b3580: add ecx, r8d
    rcx = t190;

    // 0x1424b3585: seta al
    rax = t191;

    // 0x1424b358b: sub r14d, r12d
    r14 = t192;

    // 0x1424b3591: sete r14b
    r14 = t193;

    // 0x1424b3595: and r15b, r14b
    r15 = t194;

    // 0x1424b3598: or r15b, al
    r15 = t195;

    // 0x1424b359e: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x1424b35a5: mov rax, qword ptr [rbp - 0xd8]
    rax = v6603;

    // 0x1424b35b0: mov rax, qword ptr [rbp - 0x18]
    rax = v7753;

    // 0x1424b35c3: sbb r15b, 0
    r15 = t196;

    // 0x1424b35d1: and r11, rax
    r11 = t197;

    // 0x1424b35d4: neg r15b
    r15 = t198;

    // 0x1424b35d7: movzx eax, r15b
    rax = t199;

    // 0x1424b35db: shl rax, 0x38
    rax = t200;

    // 0x1424b35df: add r11, rax
    r11 = t201;

    // 0x1424b35e2: add r11, qword ptr [rbp - 0x98]
    r11 = t202;

    // 0x1424b35e9: sub r11, rbx
    r11 = v8629;

    // 0x1424b35ec: mov rax, qword ptr [rbp - 0xb0]
    rax = v8268;

    // 0x1424b35f3: sub rax, rsi
    rax = t203;

    // 0x1424b35fb: add r9, r11
    r9 = v8328;

    // 0x1424b35fe: sub rax, r11
    rax = v8647;

    // 0x1424b3605: add rax, r9
    rax = v8659;

    // 0x1424b3610: mov r15, qword ptr [rbp - 0x58]
    r15 = v2974;

    // 0x1424b3614: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3636;

    // 0x1424b361e: mov rax, r15
    rax = v8702;

    // 0x1424b3621: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5253;

    // 0x1424b362c: add rcx, rax
    rcx = v8700;

    // 0x1424b362f: sub r15, rax
    r15 = v8702;

    // 0x1424b3632: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4676;

    // 0x1424b363c: mov r9, qword ptr [rbp - 0x38]
    r9 = v5496;

    // 0x1424b3640: imul rsi, r9
    rsi = v8736;

    // 0x1424b3644: mov r10, qword ptr [rbp - 0x60]
    r10 = v7644;

    // 0x1424b3648: sub r10, rcx
    r10 = t204;

    // 0x1424b3652: sub r10, rsi
    r10 = t205;

    // 0x1424b3655: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3039;

    // 0x1424b365c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3054;

    // 0x1424b3663: sub rbx, r11
    rbx = v8778;

    // 0x1424b3670: mov rcx, rdx
    rcx = v8712;

    // 0x1424b3689: add r11, rcx
    r11 = v8804;

    // 0x1424b368c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6644;

    // 0x1424b3693: sub rdx, r11
    rdx = v8816;

    // 0x1424b36a7: add rcx, rdx
    rcx = v8836;

    // 0x1424b36aa: sub rbx, rcx
    rbx = v8782;

    // 0x1424b36ad: mov rcx, rbx
    rcx = v8848;

    // 0x1424b36b0: mov r9, qword ptr [rbp - 0x80]
    r9 = v5587;

    // 0x1424b36b4: imul rcx, r9
    rcx = t206;

    // 0x1424b36b8: mov r8, qword ptr [rbp - 0x90]
    r8 = v2857;

    // 0x1424b36bf: sub r8, r11
    r8 = v8864;

    // 0x1424b36c2: mov r14, r11
    r14 = v8808;

    // 0x1424b36c5: sub r8, rdx
    r8 = v8866;

    // 0x1424b36c8: sub r8, rcx
    r8 = t207;

    // 0x1424b36cb: mov r13, qword ptr [rbp - 0x30]
    r13 = v7950;

    // 0x1424b36d3: mov r11, r8
    r11 = v8894;

    // 0x1424b36d6: mov r8, r13
    r8 = v8892;

    // 0x1424b36d9: or r8, r9
    r8 = v8858;

    // 0x1424b36dc: imul r8, r15
    r8 = t208;

    // 0x1424b36e0: add rax, r8
    rax = t209;

    // 0x1424b36e3: sub r10, r8
    r10 = t210;

    // 0x1424b36e6: sub r15, r8
    r15 = t211;

    // 0x1424b36e9: mov r13, qword ptr [rbp - 0x78]
    r13 = v6339;

    // 0x1424b36ed: mov r8, r10
    r8 = v8921;

    // 0x1424b36f4: add rax, r8
    rax = v8913;

    // 0x1424b36f7: mov r10, r8
    r10 = v8941;

    // 0x1424b36fa: mov r8, r15
    r8 = v8929;

    // 0x1424b36fd: sub r8, r10
    r8 = v8955;

    // 0x1424b3700: mov r10, qword ptr [rbp - 0x20]
    r10 = v6495;

    // 0x1424b3708: add r8, rax
    r8 = v8945;

    // 0x1424b3713: mov rax, qword ptr [rbp - 0xa0]
    rax = v3013;

    // 0x1424b371a: sub rax, qword ptr [rbp - 0xa8]
    rax = t212;

    // 0x1424b3721: sub rax, qword ptr [rbp - 0x70]
    rax = t213;

    // 0x1424b3725: mov r8, rax
    r8 = v9000;

    // 0x1424b3732: add rax, r8
    rax = t214;

    // 0x1424b3735: imul rax, qword ptr [rbp - 0x10]
    rax = v9012;

    // 0x1424b373a: mov r8, qword ptr [rbp - 0x50]
    r8 = v7994;

    // 0x1424b374b: add r8, rax
    r8 = t215;

    // 0x1424b3756: mov r8, qword ptr [rbp - 0x68]
    r8 = v7858;

    // 0x1424b375a: sub r8, r14
    r8 = v9055;

    // 0x1424b375d: sub r8, rdx
    r8 = v9057;

    // 0x1424b3760: sub r8, rcx
    r8 = t216;

    // 0x1424b3763: sub r8, r11
    r8 = v9073;

    // 0x1424b3766: add r11, rcx
    r11 = v8860;

    // 0x1424b3769: add rdx, r14
    rdx = v8874;

    // 0x1424b376c: mov rax, rbx
    rax = v8848;

    // 0x1424b376f: sub rax, r11
    rax = t217;

    // 0x1424b3772: add rdx, r11
    rdx = v9089;

    // 0x1424b3779: sub rax, r8
    rax = v9107;

    // 0x1424b377c: add rdx, r8
    rdx = v9115;

    // 0x1424b3783: mov rbx, r10
    rbx = v8965;

    // 0x1424b3786: add rdx, rax
    rdx = v9135;

    // 0x1424b3791: mov rax, qword ptr [rbp - 0x160]
    rax = v5088;

    // 0x1424b3798: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6069;

    // 0x1424b37a2: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2792;

    // 0x1424b37b9: imul rcx, r9
    rcx = t218;

    // 0x1424b37bd: sub rdx, rcx
    rdx = t219;

    // 0x1424b37c0: mov r10, rdx
    r10 = v9204;

    // 0x1424b37cd: add rdx, r10
    rdx = t220;

    // 0x1424b37d0: add rcx, rax
    rcx = t221;

    // 0x1424b37dd: add rax, rcx
    rax = t222;

    // 0x1424b37e0: mov r10, qword ptr [rbp - 0x28]
    r10 = v6038;

    // 0x1424b37e8: add rax, rdx
    rax = v9234;

    // 0x1424b3800: add rax, qword ptr [rbp - 0x148]
    rax = t223;

    // 0x1424b3819: add rax, rdi
    rax = v9296;

    // 0x1424b381c: imul rax, qword ptr [rbp - 0x38]
    rax = v9298;

    // 0x1424b3831: imul rcx, r9
    rcx = t224;

    // 0x1424b3835: sub rdi, rcx
    rdi = t225;

    // 0x1424b3842: lea rdx, [rdi + r8]
    rdx = t226;

    // 0x1424b384b: sub rdi, rdx
    rdi = v9332;

    // 0x1424b3858: add r9, rdi
    r9 = t227;

    // 0x1424b385f: sub rdi, r9
    rdi = v9348;

    // 0x1424b386c: add r10, rdi
    r10 = t228;

    // 0x1424b3873: sub rdi, r10
    rdi = v9370;

    // 0x1424b3876: add rdi, r8
    rdi = t229;

    // 0x1424b387d: add rsi, qword ptr [rbp - 0xe8]
    rsi = v2959;

    // 0x1424b3887: add rsi, rcx
    rsi = t230;

    // 0x1424b388a: add rsi, rdx
    rsi = v9428;

    // 0x1424b388d: add rsi, r9
    rsi = v9436;

    // 0x1424b3890: add rsi, r10
    rsi = v9444;

    // 0x1424b3893: add rsi, rdi
    rsi = v9452;

    // 0x1424b38a0: add rax, rsi
    rax = t231;

    // 0x1424b38a3: add rax, qword ptr [rbp - 0xd8]
    rax = t232;

    // 0x1424b38b1: pop rbp
    rbp = v2057;

    // 0x14046567d: mov rsp, r12
    rsp = v8535;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8550;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8107;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8240;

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
    r9 = v8679;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8971;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9036;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v9149;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046568d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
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
    *(uint8_t*)0x7fff001fee97 = t247;
    *(uint8_t*)0x7fff001fee96 = t248;
    *(uint8_t*)0x7fff001fee95 = t249;
    *(uint8_t*)0x7fff001fee94 = t250;
    *(uint8_t*)0x7fff001fee93 = t251;
    *(uint8_t*)0x7fff001fee92 = t252;
    *(uint8_t*)0x7fff001fee91 = t253;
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
    *(uint8_t*)0x7fff001feecf = t254;
    *(uint8_t*)0x7fff001feece = t255;
    *(uint8_t*)0x7fff001feecd = t256;
    *(uint8_t*)0x7fff001feecc = t257;
    *(uint8_t*)0x7fff001feecb = t258;
    *(uint8_t*)0x7fff001feeca = t259;
    *(uint8_t*)0x7fff001feec9 = t260;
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
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t275;
    *(uint8_t*)0x7fff001fef3e = t276;
    *(uint8_t*)0x7fff001fef3d = t277;
    *(uint8_t*)0x7fff001fef3c = t278;
    *(uint8_t*)0x7fff001fef3b = t279;
    *(uint8_t*)0x7fff001fef3a = t280;
    *(uint8_t*)0x7fff001fef39 = t281;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t282;
    *(uint8_t*)0x7fff001fef46 = t283;
    *(uint8_t*)0x7fff001fef45 = t284;
    *(uint8_t*)0x7fff001fef44 = t285;
    *(uint8_t*)0x7fff001fef43 = t286;
    *(uint8_t*)0x7fff001fef42 = t287;
    *(uint8_t*)0x7fff001fef41 = t288;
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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef97 = t296;
    *(uint8_t*)0x7fff001fef96 = t297;
    *(uint8_t*)0x7fff001fef95 = t298;
    *(uint8_t*)0x7fff001fef94 = t299;
    *(uint8_t*)0x7fff001fef93 = t300;
    *(uint8_t*)0x7fff001fef92 = t301;
    *(uint8_t*)0x7fff001fef91 = t302;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t303;
    *(uint8_t*)0x7fff001fef9e = t304;
    *(uint8_t*)0x7fff001fef9d = t305;
    *(uint8_t*)0x7fff001fef9c = t306;
    *(uint8_t*)0x7fff001fef9b = t307;
    *(uint8_t*)0x7fff001fef9a = t308;
    *(uint8_t*)0x7fff001fef99 = t309;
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
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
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

    // 0x14049ab04: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142694030: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142694041: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424b242e: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424b243d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa0;
    *(uint8_t*)0x7fff001fed46 = 0xd4;
    *(uint8_t*)0x7fff001fed45 = 0xbd;
    *(uint8_t*)0x7fff001fed44 = 0x7;
    *(uint8_t*)0x7fff001fed43 = 0x95;
    *(uint8_t*)0x7fff001fed42 = 0x78;
    *(uint8_t*)0x7fff001fed41 = 0x85;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1424b2449: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t317;
    *(uint8_t*)0x7fff001fede6 = t318;
    *(uint8_t*)0x7fff001fede5 = t319;
    *(uint8_t*)0x7fff001fede4 = t320;
    *(uint8_t*)0x7fff001fede3 = t321;
    *(uint8_t*)0x7fff001fede2 = t322;
    *(uint8_t*)0x7fff001fede1 = t323;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1424b2452: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t324;
    *(uint8_t*)0x7fff001fedce = t325;
    *(uint8_t*)0x7fff001fedcd = t326;
    *(uint8_t*)0x7fff001fedcc = t327;
    *(uint8_t*)0x7fff001fedcb = t328;
    *(uint8_t*)0x7fff001fedca = t329;
    *(uint8_t*)0x7fff001fedc9 = t330;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1424b245b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v2831;

    // 0x1424b2467: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t331;
    *(uint8_t*)0x7fff001fedee = t332;
    *(uint8_t*)0x7fff001feded = t333;
    *(uint8_t*)0x7fff001fedec = t334;
    *(uint8_t*)0x7fff001fedeb = t335;
    *(uint8_t*)0x7fff001fedea = t336;
    *(uint8_t*)0x7fff001fede9 = t337;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x1424b2494: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1746fa39680c584a;

    // 0x1424b24aa: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t338;
    *(uint8_t*)0x7fff001feda6 = t339;
    *(uint8_t*)0x7fff001feda5 = t340;
    *(uint8_t*)0x7fff001feda4 = t341;
    *(uint8_t*)0x7fff001feda3 = t342;
    *(uint8_t*)0x7fff001feda2 = t343;
    *(uint8_t*)0x7fff001feda1 = t344;
    *(uint64_t*)0x7fff001feda0 = v2857;

    // 0x1424b24d2: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2938;

    // 0x1424b24ee: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t345;
    *(uint8_t*)0x7fff001fed86 = t346;
    *(uint8_t*)0x7fff001fed85 = t347;
    *(uint8_t*)0x7fff001fed84 = t348;
    *(uint8_t*)0x7fff001fed83 = t349;
    *(uint8_t*)0x7fff001fed82 = t350;
    *(uint8_t*)0x7fff001fed81 = t351;
    *(uint64_t*)0x7fff001fed80 = v2961;

    // 0x1424b24fd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x1424b2509: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v2987;

    // 0x1424b2515: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t359;
    *(uint8_t*)0x7fff001fedd6 = t360;
    *(uint8_t*)0x7fff001fedd5 = t361;
    *(uint8_t*)0x7fff001fedd4 = t362;
    *(uint8_t*)0x7fff001fedd3 = t363;
    *(uint8_t*)0x7fff001fedd2 = t364;
    *(uint8_t*)0x7fff001fedd1 = t365;
    *(uint64_t*)0x7fff001fedd0 = v3000;

    // 0x1424b2521: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t366;
    *(uint8_t*)0x7fff001fed96 = t367;
    *(uint8_t*)0x7fff001fed95 = t368;
    *(uint8_t*)0x7fff001fed94 = t369;
    *(uint8_t*)0x7fff001fed93 = t370;
    *(uint8_t*)0x7fff001fed92 = t371;
    *(uint8_t*)0x7fff001fed91 = t372;
    *(uint64_t*)0x7fff001fed90 = v3013;

    // 0x1424b2530: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t373;
    *(uint8_t*)0x7fff001fedc6 = t374;
    *(uint8_t*)0x7fff001fedc5 = t375;
    *(uint8_t*)0x7fff001fedc4 = t376;
    *(uint8_t*)0x7fff001fedc3 = t377;
    *(uint8_t*)0x7fff001fedc2 = t378;
    *(uint8_t*)0x7fff001fedc1 = t379;
    *(uint64_t*)0x7fff001fedc0 = v3026;

    // 0x1424b253c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t380;
    *(uint8_t*)0x7fff001fecb6 = t381;
    *(uint8_t*)0x7fff001fecb5 = t382;
    *(uint8_t*)0x7fff001fecb4 = t383;
    *(uint8_t*)0x7fff001fecb3 = t384;
    *(uint8_t*)0x7fff001fecb2 = t385;
    *(uint8_t*)0x7fff001fecb1 = t386;
    *(uint64_t*)0x7fff001fecb0 = v3039;

    // 0x1424b254a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3054;

    // 0x1424b2577: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2889;

    // 0x1424b2582: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2959;

    // 0x1424b2602: cmp r9, r14
    *(bytes<0>*)<sym> = 0xb243383e6ec24955;

    // 0x1424b2605: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1424b2615: cmp r9, r14
    *(bytes<0>*)<sym> = 0xb243383e6ec24956;

    // 0x1424b261e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3275;

    // 0x1424b262e: cmp r9, r14
    *(bytes<0>*)<sym> = 0xd4ba0923c7c76e42;

    // 0x1424b2634: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3307;

    // 0x1424b2642: cmp r9, r14
    *(bytes<0>*)<sym> = 0xd4ba0923c7c76e41;

    // 0x1424b2657: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2957;

    // 0x1424b266e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3205;

    // 0x1424b26b6: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1424b26f0: cmp r9, r13
    *(bytes<0>*)<sym> = 0xfffffffb91c0a1c8;

    // 0x1424b2710: cmp r12, r13
    *(bytes<0>*)<sym> = 0xa4da99cb8;

    // 0x1424b2718: cmp r12, r15
    *(bytes<0>*)<sym> = 0x98523870;

    // 0x1424b272f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xb0;
    *(uint8_t*)0x7fff001fecce = 0x1e;
    *(uint8_t*)0x7fff001feccd = 0xd7;
    *(uint8_t*)0x7fff001feccc = 0x1e;
    *(uint8_t*)0x7fff001feccb = 0x23;
    *(uint8_t*)0x7fff001fecca = 0x96;
    *(uint8_t*)0x7fff001fecc9 = 0xc2;
    *(uint64_t*)0x7fff001fecc8 = v3636;

    // 0x1424b27dd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3847;

    // 0x1424b2811: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3903;

    // 0x1424b282c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b2835: cmp r12, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b2848: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7fff001fecaf = t387;
    *(uint8_t*)0x7fff001fecae = t388;
    *(uint8_t*)0x7fff001fecad = t389;
    *(uint8_t*)0x7fff001fecac = t390;
    *(uint8_t*)0x7fff001fecab = t391;
    *(uint8_t*)0x7fff001fecaa = t392;
    *(uint8_t*)0x7fff001feca9 = t393;
    *(uint64_t*)0x7fff001feca8 = v3989;

    // 0x1424b28d0: cmp rax, r10
    *(bytes<0>*)<sym> = 0x462fd150000000;

    // 0x1424b28d9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x1d882980000000;

    // 0x1424b28ef: mov dword ptr [rax + rcx], r11d
    *(uint8_t*)0x7fff001fecab = 0x7b;
    *(uint8_t*)0x7fff001fecaa = 0x64;
    *(uint8_t*)0x7fff001feca9 = 0xc0;
    *(uint32_t*)0x7fff001feca8 = 0x7b64c024;

    // 0x1424b299b: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b29a1: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x4d8064;

    // 0x1424b29da: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b29f1: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xb324b;

    // 0x1424b29f8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = v3992;
    *(uint8_t*)0x7fff001fedf6 = v3993;
    *(uint8_t*)0x7fff001fedf5 = v3994;
    *(uint8_t*)0x7fff001fedf4 = v3995;
    *(uint8_t*)0x7fff001fedf3 = v4225;
    *(uint8_t*)0x7fff001fedf2 = v4226;
    *(uint8_t*)0x7fff001fedf1 = v4227;
    *(uint64_t*)0x7fff001fedf0 = v4623;

    // 0x1424b2a1e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x84;
    *(uint8_t*)0x7fff001fecde = 0x3e;
    *(uint8_t*)0x7fff001fecdd = 0x5;
    *(uint8_t*)0x7fff001fecdc = 0x99;
    *(uint8_t*)0x7fff001fecdb = 0x25;
    *(uint8_t*)0x7fff001fecda = 0xcd;
    *(uint8_t*)0x7fff001fecd9 = 0x80;
    *(uint64_t*)0x7fff001fecd8 = v4676;

    // 0x1424b2a25: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xbd;
    *(uint8_t*)0x7fff001fecf6 = 0x1;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0x8c;
    *(uint8_t*)0x7fff001fecf3 = 0xe3;
    *(uint8_t*)0x7fff001fecf2 = 0xb5;
    *(uint8_t*)0x7fff001fecf1 = 0x8d;
    *(uint64_t*)0x7fff001fecf0 = v4253;

    // 0x1424b2a32: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4707;

    // 0x1424b2a8e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x84;
    *(uint8_t*)0x7fff001fed06 = 0x3e;
    *(uint8_t*)0x7fff001fed05 = 0x5;
    *(uint8_t*)0x7fff001fed04 = 0x99;
    *(uint8_t*)0x7fff001fed03 = 0x25;
    *(uint8_t*)0x7fff001fed02 = 0xcd;
    *(uint8_t*)0x7fff001fed01 = 0x80;
    *(uint64_t*)0x7fff001fed00 = v4829;

    // 0x1424b2b72: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x71;
    *(uint8_t*)0x7fff001fecd6 = 0x91;
    *(uint8_t*)0x7fff001fecd5 = 0xba;
    *(uint8_t*)0x7fff001fecd4 = 0xee;
    *(uint8_t*)0x7fff001fecd3 = 0x32;
    *(uint8_t*)0x7fff001fecd2 = 0xfe;
    *(uint8_t*)0x7fff001fecd1 = 0x11;
    *(uint64_t*)0x7fff001fecd0 = v5088;

    // 0x1424b2bca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x818242fb6546f534;

    // 0x1424b2bff: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5253;

    // 0x1424b2ccd: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5496;

    // 0x1424b2d13: and r9d, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x1424b2d16: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t395;
    *(uint8_t*)0x7fff001fedb6 = t396;
    *(uint8_t*)0x7fff001fedb5 = t397;
    *(uint8_t*)0x7fff001fedb4 = t398;
    *(uint8_t*)0x7fff001fedb3 = t399;
    *(uint8_t*)0x7fff001fedb2 = t400;
    *(uint8_t*)0x7fff001fedb1 = t401;
    *(uint64_t*)0x7fff001fedb0 = v5587;

    // 0x1424b2d24: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t402;
    *(uint8_t*)0x7fff001fecee = t403;
    *(uint8_t*)0x7fff001feced = t404;
    *(uint8_t*)0x7fff001fecec = t405;
    *(uint8_t*)0x7fff001feceb = t406;
    *(uint8_t*)0x7fff001fecea = t407;
    *(uint8_t*)0x7fff001fece9 = t408;
    *(uint64_t*)0x7fff001fece8 = v5616;

    // 0x1424b2e0c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5884;

    // 0x1424b2e57: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x159643269fcc0003;

    // 0x1424b2e8f: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6038;

    // 0x1424b2e9d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x72;
    *(uint8_t*)0x7fff001fecfe = 0x42;
    *(uint8_t*)0x7fff001fecfd = 0x19;
    *(uint8_t*)0x7fff001fecfc = 0x18;
    *(uint8_t*)0x7fff001fecfb = 0xd5;
    *(uint8_t*)0x7fff001fecfa = 0xfe;
    *(uint8_t*)0x7fff001fecf9 = 0x3c;
    *(uint64_t*)0x7fff001fecf8 = v6069;

    // 0x1424b2f8c: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6339;

    // 0x1424b2fda: cmp r14, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x1424b300d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6495;

    // 0x1424b3052: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t410;
    *(uint8_t*)0x7fff001fed5e = t411;
    *(uint8_t*)0x7fff001fed5d = t412;
    *(uint8_t*)0x7fff001fed5c = t413;
    *(uint8_t*)0x7fff001fed5b = t414;
    *(uint8_t*)0x7fff001fed5a = t415;
    *(uint8_t*)0x7fff001fed59 = t416;
    *(uint64_t*)0x7fff001fed58 = v6603;

    // 0x1424b3080: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x9a;
    *(uint8_t*)0x7fff001fed0e = 0x51;
    *(uint8_t*)0x7fff001fed0d = 0xa6;
    *(uint8_t*)0x7fff001fed0c = 0x4d;
    *(uint8_t*)0x7fff001fed0b = 0xc8;
    *(uint8_t*)0x7fff001fed0a = 0xe2;
    *(uint8_t*)0x7fff001fed09 = 0xf8;
    *(uint64_t*)0x7fff001fed08 = v6644;

    // 0x1424b30ab: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t417;
    *(uint8_t*)0x7fff001fed26 = t418;
    *(uint8_t*)0x7fff001fed25 = t419;
    *(uint8_t*)0x7fff001fed24 = t420;
    *(uint8_t*)0x7fff001fed23 = t421;
    *(uint8_t*)0x7fff001fed22 = t422;
    *(uint8_t*)0x7fff001fed21 = t423;
    *(uint64_t*)0x7fff001fed20 = v6710;

    // 0x1424b30e3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t424;
    *(uint8_t*)0x7fff001fee1e = t425;
    *(uint8_t*)0x7fff001fee1d = t426;
    *(uint8_t*)0x7fff001fee1c = t427;
    *(uint8_t*)0x7fff001fee1b = t428;
    *(uint8_t*)0x7fff001fee1a = t429;
    *(uint8_t*)0x7fff001fee19 = t430;
    *(uint64_t*)0x7fff001fee18 = v6768;

    // 0x1424b30ea: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t431;
    *(uint8_t*)0x7fff001fed2e = t432;
    *(uint8_t*)0x7fff001fed2d = t433;
    *(uint8_t*)0x7fff001fed2c = t434;
    *(uint8_t*)0x7fff001fed2b = t435;
    *(uint8_t*)0x7fff001fed2a = t436;
    *(uint8_t*)0x7fff001fed29 = t437;
    *(uint64_t*)0x7fff001fed28 = v6787;

    // 0x1424b3128: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6864;

    // 0x1424b3164: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6938;

    // 0x1424b316f: lea ecx, [rbx + r9]
    *(bytes<0>*)<sym> = t438;

    // 0x1424b3180: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t439;
    *(uint8_t*)0x7fff001fed16 = t440;
    *(uint8_t*)0x7fff001fed15 = t441;
    *(uint8_t*)0x7fff001fed14 = t442;
    *(uint8_t*)0x7fff001fed13 = t443;
    *(uint8_t*)0x7fff001fed12 = t444;
    *(uint8_t*)0x7fff001fed11 = t445;
    *(uint64_t*)0x7fff001fed10 = v6978;

    // 0x1424b318b: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t446;
    *(uint8_t*)0x7fff001fede6 = t447;
    *(uint8_t*)0x7fff001fede5 = t448;
    *(uint8_t*)0x7fff001fede4 = t449;
    *(uint8_t*)0x7fff001fede3 = t450;
    *(uint8_t*)0x7fff001fede2 = t451;
    *(uint8_t*)0x7fff001fede1 = t452;
    *(uint64_t*)0x7fff001fede0 = v6999;

    // 0x1424b3194: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7018;

    // 0x1424b31a3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x26;

    // 0x1424b31ac: mov eax, r9d
    *(bytes<0>*)<sym> = t438;

    // 0x1424b31af: and eax, r13d
    *(bytes<0>*)<sym> = t453;

    // 0x1424b31b2: and ecx, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x1424b31b5: and ebx, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x1424b31bb: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t455;
    *(uint8_t*)0x7fff001fed6e = t456;
    *(uint8_t*)0x7fff001fed6d = t457;
    *(uint8_t*)0x7fff001fed6c = t458;
    *(uint8_t*)0x7fff001fed6b = t459;
    *(uint8_t*)0x7fff001fed6a = t460;
    *(uint8_t*)0x7fff001fed69 = t461;
    *(uint64_t*)0x7fff001fed68 = v7076;

    // 0x1424b31c9: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t462;
    *(uint8_t*)0x7fff001fed66 = t463;
    *(uint8_t*)0x7fff001fed65 = t464;
    *(uint8_t*)0x7fff001fed64 = t465;
    *(uint8_t*)0x7fff001fed63 = t466;
    *(uint8_t*)0x7fff001fed62 = t467;
    *(uint8_t*)0x7fff001fed61 = t468;
    *(uint64_t*)0x7fff001fed60 = v7098;

    // 0x1424b31d5: and ebx, esi
    *(bytes<0>*)<sym> = t469;

    // 0x1424b31d7: mov dword ptr [rbp - 0xb4], ebx
    *(uint8_t*)0x7fff001fed7f = t470;
    *(uint8_t*)0x7fff001fed7e = t471;
    *(uint8_t*)0x7fff001fed7d = t472;
    *(uint8_t*)0x7fff001fed7c = t473;
    *(uint32_t*)0x7fff001fed7c = v7118;

    // 0x1424b31df: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b31e4: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7148;

    // 0x1424b31ed: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b3219: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7212;

    // 0x1424b322a: cmp qword ptr [rbp - 0xf8], r11
    *(bytes<0>*)<sym> = v6864;

    // 0x1424b3240: cmp rsi, r11
    *(bytes<0>*)<sym> = v7208;

    // 0x1424b326e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7365;

    // 0x1424b327a: mov dword ptr [rbp - 0xb8], r13d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1424b3292: lea r10d, [r12 + rax]
    *(bytes<0>*)<sym> = t474;

    // 0x1424b32a7: and r11d, eax
    *(bytes<0>*)<sym> = t475;

    // 0x1424b32b8: and r10d, eax
    *(bytes<0>*)<sym> = t475;

    // 0x1424b32bb: cmp dword ptr [rbp - 0xb4], r10d
    *(bytes<0>*)<sym> = t476;

    // 0x1424b32c9: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b32da: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b32e0: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b3309: movzx eax, cl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x1424b3326: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t479;
    *(uint8_t*)0x7fff001fedd6 = t480;
    *(uint8_t*)0x7fff001fedd5 = t481;
    *(uint8_t*)0x7fff001fedd4 = t482;
    *(uint8_t*)0x7fff001fedd3 = t483;
    *(uint8_t*)0x7fff001fedd2 = t484;
    *(uint8_t*)0x7fff001fedd1 = t485;
    *(uint64_t*)0x7fff001fedd0 = v7644;

    // 0x1424b333c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v7666;

    // 0x1424b337f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v7753;

    // 0x1424b3424: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7950;

    // 0x1424b3439: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x78;
    *(uint8_t*)0x7fff001fedc6 = 0x72;
    *(uint8_t*)0x7fff001fedc5 = 0x38;
    *(uint8_t*)0x7fff001fedc4 = 0xde;
    *(uint8_t*)0x7fff001fedc3 = 0xa2;
    *(uint8_t*)0x7fff001fedc2 = 0xf7;
    *(uint8_t*)0x7fff001fedc1 = 0xbb;
    *(uint64_t*)0x7fff001fedc0 = v7974;

    // 0x1424b3448: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x78;
    *(uint8_t*)0x7fff001fede6 = 0x72;
    *(uint8_t*)0x7fff001fede5 = 0xb8;
    *(uint8_t*)0x7fff001fede4 = 0xdd;
    *(uint8_t*)0x7fff001fede3 = 0xa3;
    *(uint8_t*)0x7fff001fede2 = 0x17;
    *(uint8_t*)0x7fff001fede1 = 0xab;
    *(uint64_t*)0x7fff001fede0 = v7994;

    // 0x1424b3494: or ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1424b3496: add eax, esi
    *(bytes<0>*)<sym> = t494;

    // 0x1424b3498: neg ecx
    *(bytes<0>*)<sym> = t495;

    // 0x1424b349a: lea r11d, [rsi + rcx]
    *(bytes<0>*)<sym> = t496;

    // 0x1424b349e: add r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t497;

    // 0x1424b34aa: and eax, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1424b34ac: and r11d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x1424b34bf: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t500;
    *(uint8_t*)0x7fff001fedce = t501;
    *(uint8_t*)0x7fff001fedcd = t502;
    *(uint8_t*)0x7fff001fedcc = t503;
    *(uint8_t*)0x7fff001fedcb = t504;
    *(uint8_t*)0x7fff001fedca = t505;
    *(uint8_t*)0x7fff001fedc9 = t506;
    *(uint64_t*)0x7fff001fedc8 = v7858;

    // 0x1424b34cf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8218;

    // 0x1424b34f4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t507;
    *(uint8_t*)0x7fff001fed86 = t508;
    *(uint8_t*)0x7fff001fed85 = t509;
    *(uint8_t*)0x7fff001fed84 = t510;
    *(uint8_t*)0x7fff001fed83 = t511;
    *(uint8_t*)0x7fff001fed82 = t512;
    *(uint8_t*)0x7fff001fed81 = t513;
    *(uint64_t*)0x7fff001fed80 = v8268;

    // 0x1424b3509: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t514;
    *(uint8_t*)0x7fff001fed9e = t515;
    *(uint8_t*)0x7fff001fed9d = t516;
    *(uint8_t*)0x7fff001fed9c = t517;
    *(uint8_t*)0x7fff001fed9b = t518;
    *(uint8_t*)0x7fff001fed9a = t519;
    *(uint8_t*)0x7fff001fed99 = t520;
    *(uint64_t*)0x7fff001fed98 = v8293;

    // 0x1424b3528: cmp dword ptr [rbp - 0xc8], eax
    *(bytes<0>*)<sym> = t521;

    // 0x1424b3534: cmp r11d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1424b353b: mov eax, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1424b353d: sub eax, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x1424b3551: and edx, 0xf
    *(bytes<0>*)<sym> = t525;

    // 0x1424b3580: add ecx, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x1424b3583: cmp eax, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1424b358b: sub r14d, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x1424b358e: cmp r14d, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x1424b359b: cmp ecx, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x1424b35ac: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v8537;

    // 0x1424b35b4: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t538;
    *(uint8_t*)0x7fff001fee4e = t539;
    *(uint8_t*)0x7fff001fee4d = t540;
    *(uint8_t*)0x7fff001fee4c = t541;
    *(uint8_t*)0x7fff001fee4b = t542;
    *(uint8_t*)0x7fff001fee4a = t543;
    *(uint8_t*)0x7fff001fee49 = t544;
    *(uint64_t*)0x7fff001fee48 = v8550;

    // 0x1424b35b9: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t545;
    *(uint8_t*)0x7fff001fee76 = t546;
    *(uint8_t*)0x7fff001fee75 = t547;
    *(uint8_t*)0x7fff001fee74 = t548;
    *(uint8_t*)0x7fff001fee73 = t549;
    *(uint8_t*)0x7fff001fee72 = t550;
    *(uint8_t*)0x7fff001fee71 = t551;
    *(uint64_t*)0x7fff001fee70 = v8107;

    // 0x1424b35be: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t552;
    *(uint8_t*)0x7fff001fee8e = t553;
    *(uint8_t*)0x7fff001fee8d = t554;
    *(uint8_t*)0x7fff001fee8c = t555;
    *(uint8_t*)0x7fff001fee8b = t556;
    *(uint8_t*)0x7fff001fee8a = t557;
    *(uint8_t*)0x7fff001fee89 = t558;
    *(uint64_t*)0x7fff001fee88 = v8240;

    // 0x1424b35d7: movzx eax, r15b
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x1424b3608: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t561;
    *(uint8_t*)0x7fff001fef2e = t562;
    *(uint8_t*)0x7fff001fef2d = t563;
    *(uint8_t*)0x7fff001fef2c = t564;
    *(uint8_t*)0x7fff001fef2b = t565;
    *(uint8_t*)0x7fff001fef2a = t566;
    *(uint8_t*)0x7fff001fef29 = t567;
    *(uint64_t*)0x7fff001fef28 = v8679;

    // 0x1424b370b: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t568;
    *(uint8_t*)0x7fff001fef36 = t569;
    *(uint8_t*)0x7fff001fef35 = t570;
    *(uint8_t*)0x7fff001fef34 = t571;
    *(uint8_t*)0x7fff001fef33 = t572;
    *(uint8_t*)0x7fff001fef32 = t573;
    *(uint8_t*)0x7fff001fef31 = t574;
    *(uint64_t*)0x7fff001fef30 = v8971;

    // 0x1424b374e: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t575;
    *(uint8_t*)0x7fff001fef66 = t576;
    *(uint8_t*)0x7fff001fef65 = t577;
    *(uint8_t*)0x7fff001fef64 = t578;
    *(uint8_t*)0x7fff001fef63 = t579;
    *(uint8_t*)0x7fff001fef62 = t580;
    *(uint8_t*)0x7fff001fef61 = t581;
    *(uint64_t*)0x7fff001fef60 = v9036;

    // 0x1424b3789: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v9149;

    // 0x1424b37eb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t589;
    *(uint8_t*)0x7fff001fefde = t590;
    *(uint8_t*)0x7fff001fefdd = t591;
    *(uint8_t*)0x7fff001fefdc = t592;
    *(uint8_t*)0x7fff001fefdb = t593;
    *(uint8_t*)0x7fff001fefda = t594;
    *(uint8_t*)0x7fff001fefd9 = t595;
    *(uint64_t*)0x7fff001fefd8 = v9248;

    // 0x1424b3807: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t596;
    *(uint8_t*)0x7fff001fefe6 = t597;
    *(uint8_t*)0x7fff001fefe5 = t598;
    *(uint8_t*)0x7fff001fefe4 = t599;
    *(uint8_t*)0x7fff001fefe3 = t600;
    *(uint8_t*)0x7fff001fefe2 = t601;
    *(uint8_t*)0x7fff001fefe1 = t602;
    *(uint64_t*)0x7fff001fefe0 = v9277;

    // 0x140465680: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x140465685;

    // 0x14046568d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x140465691;

    // 0x843e059925cd8064: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t603;
    *(uint8_t*)0x843e059925cd8064 = t603;

    // 0x843e059925cd8066: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t604;
    *(uint8_t*)0x843e059925cd8064 = t604;

    // 0x843e059925cd8068: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t605;
    *(uint8_t*)0x843e059925cd8064 = t605;

    // 0x843e059925cd806a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t606;
    *(uint8_t*)0x843e059925cd8064 = t606;

    // 0x843e059925cd806c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t607;
    *(uint8_t*)0x843e059925cd8064 = t607;

    // 0x843e059925cd806e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t608;
    *(uint8_t*)0x843e059925cd8064 = t608;

    // 0x843e059925cd8070: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t609;
    *(uint8_t*)0x843e059925cd8064 = t609;

    // 0x843e059925cd8072: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t610;
    *(uint8_t*)0x843e059925cd8064 = t610;

    // 0x843e059925cd8074: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t611;
    *(uint8_t*)0x843e059925cd8064 = t611;

    // 0x843e059925cd8076: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t612;
    *(uint8_t*)0x843e059925cd8064 = t612;

    // 0x843e059925cd8078: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t613;
    *(uint8_t*)0x843e059925cd8064 = t613;

    // 0x843e059925cd807a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t614;
    *(uint8_t*)0x843e059925cd8064 = t614;

    // 0x843e059925cd807c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t615;
    *(uint8_t*)0x843e059925cd8064 = t615;

    // 0x843e059925cd807e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t616;
    *(uint8_t*)0x843e059925cd8064 = t616;

    // 0x843e059925cd8080: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t617;
    *(uint8_t*)0x843e059925cd8064 = t617;

    // 0x843e059925cd8082: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t618;
    *(uint8_t*)0x843e059925cd8064 = t618;

    // 0x843e059925cd8084: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t619;
    *(uint8_t*)0x843e059925cd8064 = t619;

    // 0x843e059925cd8086: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t620;
    *(uint8_t*)0x843e059925cd8064 = t620;

    // 0x843e059925cd8088: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t621;
    *(uint8_t*)0x843e059925cd8064 = t621;

    // 0x843e059925cd808a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t622;
    *(uint8_t*)0x843e059925cd8064 = t622;

    // 0x843e059925cd808c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t623;
    *(uint8_t*)0x843e059925cd8064 = t623;

    // 0x843e059925cd808e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t624;
    *(uint8_t*)0x843e059925cd8064 = t624;

    // 0x843e059925cd8090: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t625;
    *(uint8_t*)0x843e059925cd8064 = t625;

    // 0x843e059925cd8092: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t626;
    *(uint8_t*)0x843e059925cd8064 = t626;

    // 0x843e059925cd8094: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t627;
    *(uint8_t*)0x843e059925cd8064 = t627;

    // 0x843e059925cd8096: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t628;
    *(uint8_t*)0x843e059925cd8064 = t628;

    // 0x843e059925cd8098: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t629;
    *(uint8_t*)0x843e059925cd8064 = t629;

    // 0x843e059925cd809a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t630;
    *(uint8_t*)0x843e059925cd8064 = t630;

    // 0x843e059925cd809c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t631;
    *(uint8_t*)0x843e059925cd8064 = t631;

    // 0x843e059925cd809e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t632;
    *(uint8_t*)0x843e059925cd8064 = t632;

    // 0x843e059925cd80a0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t633;
    *(uint8_t*)0x843e059925cd8064 = t633;

    // 0x843e059925cd80a2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t634;
    *(uint8_t*)0x843e059925cd8064 = t634;

    // 0x843e059925cd80a4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t635;
    *(uint8_t*)0x843e059925cd8064 = t635;

    // 0x843e059925cd80a6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t636;
    *(uint8_t*)0x843e059925cd8064 = t636;

    // 0x843e059925cd80a8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t637;
    *(uint8_t*)0x843e059925cd8064 = t637;

    // 0x843e059925cd80aa: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t638;
    *(uint8_t*)0x843e059925cd8064 = t638;

    // 0x843e059925cd80ac: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t639;
    *(uint8_t*)0x843e059925cd8064 = t639;

    // 0x843e059925cd80ae: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t640;
    *(uint8_t*)0x843e059925cd8064 = t640;

    // 0x843e059925cd80b0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t641;
    *(uint8_t*)0x843e059925cd8064 = t641;

    // 0x843e059925cd80b2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t642;
    *(uint8_t*)0x843e059925cd8064 = t642;

    // 0x843e059925cd80b4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t643;
    *(uint8_t*)0x843e059925cd8064 = t643;

    // 0x843e059925cd80b6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t644;
    *(uint8_t*)0x843e059925cd8064 = t644;

    // 0x843e059925cd80b8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t645;
    *(uint8_t*)0x843e059925cd8064 = t645;
```
