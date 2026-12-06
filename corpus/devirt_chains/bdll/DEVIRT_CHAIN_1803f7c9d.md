# Devirtualized pseudocode — chain bdll_1803f7c9d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f7c9d` |
| seed | `0x106b9106f5642427` |
| insns_emulated | `4000` |
| expected_insns | `1851` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x104e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1694 |
| raw mem_writes | 6042 |
| stmts after lifting | 3642 |
| constant-only writes before fold | 2105 |
| constant-only writes after fold  | 2105 |
| byte-stores coalesced | 187 |
| stmts killed by DCE | 1423 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001ff0a0
   r12 = 0x7fff001ff058
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1050
```

## CSE common sub-expressions

```
    t1 = (v3195 + v2055)
    t2 = (v3460 - v3462)
    t3 = (v3472 - v3447)
    t4 = (v3709 + v3464)
    t5 = (v5097 * v5099)
    t6 = (v5107 ^ v5105)
    t7 = (v5109 * v5105)
    t8 = (v5120 >> 0x3c)
    t9 = (v5129 >> 0x20)
   t10 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
   t11 = (v5138 ^ v5116)
   t12 = (v5154 ^ v5152)
   t13 = (v5156 * v5152)
   t14 = (v5167 >> 0x3c)
   t15 = (v5176 >> 0x20)
   t16 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t17 = (v5145 * v5105)
   t18 = (v5185 ^ v5163)
   t19 = (v5196 * v5152)
   t20 = (v5192 ^ v5203)
   t21 = concat(0x0, ((v5257 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v5261)
   t23 = (v5273 ^ v5271)
   t24 = (v5275 * v5271)
   t25 = (v5286 >> 0x3c)
   t26 = (v5295 >> 0x20)
   t27 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t28 = (v5304 ^ v5282)
   t29 = (v5311 * v5271)
   t30 = (v5318 ^ v5203)
   t31 = concat(0x0, ((v5337 == 1) ? 0x1 : 0x0))
   t32 = (v5347 ^ v5345)
   t33 = (v5349 * v5345)
   t34 = (v5360 >> 0x3c)
   t35 = (v5369 >> 0x20)
   t36 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
   t37 = (v5378 ^ v5356)
   t38 = (v5385 * v5345)
   t39 = concat(extract<63:8>(v5396), (((v5257 == 1) ? 0x1 : 0x0) & ((v5337 == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v5396), 0x0)
   t41 = zext<?>(v5412)
   t42 = (v5392 ^ v5203)
   t43 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
   t44 = (v5450 ^ v5448)
   t45 = (v5452 * v5448)
   t46 = (v5463 >> 0x3c)
   t47 = (v5472 >> 0x20)
   t48 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
   t49 = (v5510 * v5099)
   t50 = (v5518 + v5514)
   t51 = (v5539 + v5518)
   t52 = (v5514 + v5564)
   t53 = (v5539 + v5564)
   t54 = (v5564 + v5101)
   t55 = (v5481 ^ v5459)
   t56 = (v5618 * v5625)
   t57 = (v5627 ^ v5203)
   t58 = (v5695 + v5687)
   t59 = (v5795 * v5791)
   t60 = (v5797 - v5784)
   t61 = (v5801 + v5809)
   t62 = (v5876 * v5793)
   t63 = (v5911 - v5886)
   t64 = (v5913 + v5921)
   t65 = zext<?>(v5935)
   t66 = (v5936 - v5931)
   t67 = (v5938 - v5886)
   t68 = (v5946 + v5921)
   t69 = (v5882 - v5823)
   t70 = (v5962 + v5809)
   t71 = (v5931 + v5886)
   t72 = (v5878 - v5823)
   t73 = (v6271 + v6279)
   t74 = (v6419 - v6417)
   t75 = (v6421 - v6410)
   t76 = (v6439 + v6437)
   t77 = (v6466 - v6453)
   t78 = (v6482 + v6474)
   t79 = (v6441 - v6453)
   t80 = (v6500 + v6453)
   t81 = (v6538 + v6530)
   t82 = (v6575 - v6573)
   t83 = -(v6573)
   t84 = (v6573 + v6585)
   t85 = (v6591 - v6585)
   t86 = (v6577 - v6585)
   t87 = (v6674 + v6666)
   t88 = (v6709 + v3199)
   t89 = zext<?>(v7007)
   t90 = concat(extract<63:8>(v7008), (((v5437 == 1) ? 0x1 : 0x0) & ((v5337 == 1) ? 0x1 : 0x0)))
   t91 = concat(extract<63:8>(v7008), 0x0)
   t92 = zext<?>(v7026)
   t93 = zext<?>(v7103)
   t94 = (v7417 + v5631)
   t95 = (v7999 * v7997)
   t96 = (v8018 ^ v8016)
   t97 = (v8022 * v8016)
   t98 = (v8033 >> 0x3c)
   t99 = (v8042 >> 0x20)
  t100 = (v8044 >> (zext<64>(extract<7:0>(v8035)) & 0x3f))
  t101 = (v8060 ^ v8058)
  t102 = (v8064 * v8058)
  t103 = (v8075 >> 0x3c)
  t104 = (v8084 >> 0x20)
  t105 = (v8086 >> (zext<64>(extract<7:0>(v8077)) & 0x3f))
  t106 = (v8051 ^ v8029)
  t107 = (v8100 * v8016)
  t108 = (v8093 ^ v8071)
  t109 = (v8111 * v8058)
  t110 = (v8107 ^ v8118)
  t111 = (v8129 ^ v8122)
  t112 = (v8153 ^ v8138)
  t113 = (v8155 * v8138)
  t114 = (v8166 >> 0x3c)
  t115 = (v8175 >> 0x20)
  t116 = (v8177 >> (zext<64>(extract<7:0>(v8168)) & 0x3f))
  t117 = (v8184 ^ v8162)
  t118 = (v8191 * v8138)
  t119 = (v8198 ^ v8118)
  t120 = (v8222 ^ v8202)
  t121 = (v8224 | v8131)
  t122 = concat(0x0, ((v8278 == 1) ? 0x1 : 0x0))
  t123 = (v8284 ^ v8282)
  t124 = (v8286 * v8282)
  t125 = (v8297 >> 0x3c)
  t126 = (v8306 >> 0x20)
  t127 = (v8308 >> (zext<64>(extract<7:0>(v8299)) & 0x3f))
  t128 = (v8315 ^ v8293)
  t129 = (v8322 * v8282)
  t130 = (v8329 ^ v8209)
  t131 = concat(0x0, ((v8348 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v8354)
  t133 = (v8373 * v8355)
  t134 = (v8375 + v2234)
  t135 = (v8519 * v7997)
  t136 = (v8525 & v8521)
  t137 = (v8534 & v8536)
  t138 = (v8567 >> 0x29)
  t139 = zext<?>(v8584)
  t140 = (v8585 << 0x29)
  t141 = (v8593 | v8538)
  t142 = (v8609 - v8600)
  t143 = (v8690 - v8669)
  t144 = (v8692 - v8686)
  t145 = (v8742 & v8536)
  t146 = zext<?>(v8772)
  t147 = (v8773 << 0x29)
  t148 = (v8781 | v8750)
  t149 = (v8795 * v8439)
  t150 = zext<?>(v8810)
  t151 = (v8833 - v8788)
  t152 = zext<?>(v8858)
  t153 = zext<?>(v8866)
  t154 = zext<?>(v8892)
  t155 = zext<?>(v8908)
  t156 = concat(0x0, (((~(v8953) & ~(v8957)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v8978)
  t158 = zext<?>(v8989)
  t159 = zext<?>(v9013)
  t160 = zext<?>(v9021)
  t161 = zext<?>(v9029)
  t162 = zext<?>(v9044)
  t163 = zext<?>(v9047)
  t164 = concat(0x0, (((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v9072)
  t166 = concat(extract<63:8>(v9073), ((v9086 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, ((((~(v8953) & ~(v8957)) == 1) ? 0x1 : 0x0) & ((v9086 == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, (((((~(v8953) & ~(v8957)) == 1) ? 0x1 : 0x0) & ((v9086 == 1) ? 0x1 : 0x0)) | (((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0)))
  t169 = concat(extract<63:8>(v9048), extract<7:0>(v9047))
  t170 = concat(extract<63:8>(v9048), (extract<7:0>(v9047) + (((((~(v8953) & ~(v8957)) == 1) ? 0x1 : 0x0) & ((v9086 == 1) ? 0x1 : 0x0)) | (((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0))))
  t171 = zext<?>(v9186)
  t172 = zext<?>(v9189)
  t173 = zext<?>(v9197)
  t174 = zext<?>(v9205)
  t175 = (v9270 * v9278)
  t176 = (v9294 - v9280)
  t177 = (v9280 + v9260)
  t178 = (v9385 * v9278)
  t179 = (v9260 + v9393)
  t180 = (v9286 - v9393)
  t181 = (v9415 ^ v9413)
  t182 = (v9417 * v9413)
  t183 = (v9428 >> 0x3c)
  t184 = (v9437 >> 0x20)
  t185 = (v9439 >> (zext<64>(extract<7:0>(v9430)) & 0x3f))
  t186 = (v9446 ^ v9424)
  t187 = (v9460 * v9413)
  t188 = (v9504 ^ v8118)
  t189 = (v9679 + v9508)
  t190 = (v9681 * v9278)
  t191 = (v9706 - v9689)
  t192 = (v9729 + v9689)
  t193 = (v9920 - v9912)
  t194 = (v9930 + v9922)
  t195 = (v10163 - v9986)
  t196 = (v10403 - v9986)
  t197 = (v10421 + v10413)
  t198 = (v10645 - v10624)
  t199 = (v10624 + v8400)
  t200 = (v10830 - v9986)
  t201 = (v10869 + v10861)
  t202 = (v11099 - v11116)
  t203 = (v11153 - v11160)
  t204 = (v11170 + v11162)
  t205 = zext<?>(v11208)
  t206 = zext<?>(v11213)
  t207 = zext<?>(v11216)
  t208 = (v11240 * v11248)
  t209 = -(v11250)
  t210 = (v11250 + v11276)
  t211 = (v11264 - v11276)
  t212 = (v11307 + v9508)
  t213 = (v11309 * v11248)
  t214 = (v11323 - v11319)
  t215 = (v11333 + v11325)
  t216 = (v11319 + v8400)
  t217 = (v11376 * v11317)
  t218 = (v11382 * v11217)
  t219 = (v11388 + v11384)
  t220 = (v11390 * v11374)
  t221 = (v11413 * v11374)
  t222 = (v11160 + v11378)
  t223 = -(v11419)
  t224 = (v11447 + v11455)
  t225 = (v11384 - v11398)
  t226 = (v11480 + v11465)
  t227 = (v11494 + v11415)
  t228 = (v11455 - v11459)
  t229 = (v11516 - v11432)
  t230 = (v11480 + v11530)
  t231 = (v11532 - v11490)
  t232 = -(v11280)
  t233 = (v11652 - v11355)
  t234 = (v11415 - v11504)
  t235 = (v11697 + v11689)
  t236 = (v11730 + v11722)
  t237 = (v11447 + v11508)
  t238 = (v11508 - v7997)
  t239 = (v11772 + v8478)
  t240 = (v11780 - v11378)
  t241 = (v11459 + v11419)
  t242 = (v11848 + v11840)
  t243 = (v11885 * v11217)
  t244 = (v11887 + v11398)
  t245 = (v11899 * v8439)
  t246 = (v11901 + v11480)
  t247 = (v11905 - v11490)
  t248 = (v11935 + v11480)
  t249 = (v11891 + v11490)
  t250 = (v11937 - v11490)
  t251 = (v12191 + v11355)
  t252 = (v12272 + v12264)
  t253 = (v11504 + v8379)
  t254 = (v12326 + v12318)
  t255 = (v12328 + v10883)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2056)
  t271 = extract<55:48>(v2056)
  t272 = extract<47:40>(v2056)
  t273 = extract<39:32>(v2056)
  t274 = extract<31:24>(v2056)
  t275 = extract<23:16>(v2056)
  t276 = extract<15:8>(v2056)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2049)
  t285 = extract<55:48>(v2049)
  t286 = extract<47:40>(v2049)
  t287 = extract<39:32>(v2049)
  t288 = extract<31:24>(v2049)
  t289 = extract<23:16>(v2049)
  t290 = extract<15:8>(v2049)
  t291 = extract<63:56>(v2055)
  t292 = extract<55:48>(v2055)
  t293 = extract<47:40>(v2055)
  t294 = extract<39:32>(v2055)
  t295 = extract<31:24>(v2055)
  t296 = extract<23:16>(v2055)
  t297 = extract<15:8>(v2055)
  t298 = extract<63:56>(v2054)
  t299 = extract<55:48>(v2054)
  t300 = extract<47:40>(v2054)
  t301 = extract<39:32>(v2054)
  t302 = extract<31:24>(v2054)
  t303 = extract<23:16>(v2054)
  t304 = extract<15:8>(v2054)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2247)
  t313 = extract<55:48>(v2247)
  t314 = extract<47:40>(v2247)
  t315 = extract<39:32>(v2247)
  t316 = extract<31:24>(v2247)
  t317 = extract<23:16>(v2247)
  t318 = extract<15:8>(v2247)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2053)
  t327 = extract<55:48>(v2053)
  t328 = extract<47:40>(v2053)
  t329 = extract<39:32>(v2053)
  t330 = extract<31:24>(v2053)
  t331 = extract<23:16>(v2053)
  t332 = extract<15:8>(v2053)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v3199)
  t341 = extract<55:48>(v3199)
  t342 = extract<47:40>(v3199)
  t343 = extract<39:32>(v3199)
  t344 = extract<31:24>(v3199)
  t345 = extract<23:16>(v3199)
  t346 = extract<15:8>(v3199)
  t347 = extract<63:56>(v3447)
  t348 = extract<55:48>(v3447)
  t349 = extract<47:40>(v3447)
  t350 = extract<39:32>(v3447)
  t351 = extract<31:24>(v3447)
  t352 = extract<23:16>(v3447)
  t353 = extract<15:8>(v3447)
  t354 = extract<63:56>(v3918)
  t355 = extract<55:48>(v3918)
  t356 = extract<47:40>(v3918)
  t357 = extract<39:32>(v3918)
  t358 = extract<31:24>(v3918)
  t359 = extract<23:16>(v3918)
  t360 = extract<15:8>(v3918)
  t361 = extract<63:56>(v3931)
  t362 = extract<55:48>(v3931)
  t363 = extract<47:40>(v3931)
  t364 = extract<39:32>(v3931)
  t365 = extract<31:24>(v3931)
  t366 = extract<23:16>(v3931)
  t367 = extract<15:8>(v3931)
  t368 = extract<63:56>(v3944)
  t369 = extract<55:48>(v3944)
  t370 = extract<47:40>(v3944)
  t371 = extract<39:32>(v3944)
  t372 = extract<31:24>(v3944)
  t373 = extract<23:16>(v3944)
  t374 = extract<15:8>(v3944)
  t375 = extract<63:56>(v3957)
  t376 = extract<55:48>(v3957)
  t377 = extract<47:40>(v3957)
  t378 = extract<39:32>(v3957)
  t379 = extract<31:24>(v3957)
  t380 = extract<23:16>(v3957)
  t381 = extract<15:8>(v3957)
  t382 = extract<63:56>(v3970)
  t383 = extract<55:48>(v3970)
  t384 = extract<47:40>(v3970)
  t385 = extract<39:32>(v3970)
  t386 = extract<31:24>(v3970)
  t387 = extract<23:16>(v3970)
  t388 = extract<15:8>(v3970)
  t389 = (v5235 - v5242)
  t390 = extract<31:0>(v5259)
  t391 = (v5322 - v5329)
  t392 = ((v5337 == 1) ? 0x1 : 0x0)
  t393 = extract<31:0>(v5405)
  t394 = (v5415 - v5422)
  t395 = ((v5437 == 1) ? 0x1 : 0x0)
  t396 = extract<31:0>(v5439)
  t397 = extract<63:56>(v5572)
  t398 = extract<55:48>(v5572)
  t399 = extract<47:40>(v5572)
  t400 = extract<39:32>(v5572)
  t401 = extract<31:24>(v5572)
  t402 = extract<23:16>(v5572)
  t403 = extract<15:8>(v5572)
  t404 = extract<63:56>(v5591)
  t405 = extract<55:48>(v5591)
  t406 = extract<47:40>(v5591)
  t407 = extract<39:32>(v5591)
  t408 = extract<31:24>(v5591)
  t409 = extract<23:16>(v5591)
  t410 = extract<15:8>(v5591)
  t411 = extract<63:56>(v5631)
  t412 = extract<55:48>(v5631)
  t413 = extract<47:40>(v5631)
  t414 = extract<39:32>(v5631)
  t415 = extract<31:24>(v5631)
  t416 = extract<23:16>(v5631)
  t417 = extract<15:8>(v5631)
  t418 = extract<31:0>(v5878)
  t419 = extract<63:56>(v6554)
  t420 = extract<55:48>(v6554)
  t421 = extract<47:40>(v6554)
  t422 = extract<39:32>(v6554)
  t423 = extract<31:24>(v6554)
  t424 = extract<23:16>(v6554)
  t425 = extract<15:8>(v6554)
  t426 = extract<63:56>(v6647)
  t427 = extract<55:48>(v6647)
  t428 = extract<47:40>(v6647)
  t429 = extract<39:32>(v6647)
  t430 = extract<31:24>(v6647)
  t431 = extract<23:16>(v6647)
  t432 = extract<15:8>(v6647)
  t433 = extract<63:56>(v6690)
  t434 = extract<55:48>(v6690)
  t435 = extract<47:40>(v6690)
  t436 = extract<39:32>(v6690)
  t437 = extract<31:24>(v6690)
  t438 = extract<23:16>(v6690)
  t439 = extract<15:8>(v6690)
  t440 = extract<31:0>(v7019)
  t441 = extract<63:56>(v7425)
  t442 = extract<55:48>(v7425)
  t443 = extract<47:40>(v7425)
  t444 = extract<39:32>(v7425)
  t445 = extract<31:24>(v7425)
  t446 = extract<23:16>(v7425)
  t447 = extract<15:8>(v7425)
  t448 = extract<63:56>(v7644)
  t449 = extract<55:48>(v7644)
  t450 = extract<47:40>(v7644)
  t451 = extract<39:32>(v7644)
  t452 = extract<31:24>(v7644)
  t453 = extract<23:16>(v7644)
  t454 = extract<15:8>(v7644)
  t455 = extract<63:56>(v7997)
  t456 = extract<55:48>(v7997)
  t457 = extract<47:40>(v7997)
  t458 = extract<39:32>(v7997)
  t459 = extract<31:24>(v7997)
  t460 = extract<23:16>(v7997)
  t461 = extract<15:8>(v7997)
  t462 = extract<63:56>(v8062)
  t463 = extract<55:48>(v8062)
  t464 = extract<47:40>(v8062)
  t465 = extract<39:32>(v8062)
  t466 = extract<31:24>(v8062)
  t467 = extract<23:16>(v8062)
  t468 = extract<15:8>(v8062)
  t469 = extract<63:56>(v8118)
  t470 = extract<55:48>(v8118)
  t471 = extract<47:40>(v8118)
  t472 = extract<39:32>(v8118)
  t473 = extract<31:24>(v8118)
  t474 = extract<23:16>(v8118)
  t475 = extract<15:8>(v8118)
  t476 = (v8333 - v8340)
  t477 = (extract<31:0>(v8352) & extract<31:0>(v8280))
  t478 = extract<63:56>(v8355)
  t479 = extract<55:48>(v8355)
  t480 = extract<47:40>(v8355)
  t481 = extract<39:32>(v8355)
  t482 = extract<31:24>(v8354)
  t483 = extract<23:16>(v8354)
  t484 = extract<15:8>(v8354)
  t485 = extract<63:56>(v8379)
  t486 = extract<55:48>(v8379)
  t487 = extract<47:40>(v8379)
  t488 = extract<39:32>(v8379)
  t489 = extract<31:24>(v8379)
  t490 = extract<23:16>(v8379)
  t491 = extract<15:8>(v8379)
  t492 = extract<63:56>(v8426)
  t493 = extract<55:48>(v8426)
  t494 = extract<47:40>(v8426)
  t495 = extract<39:32>(v8426)
  t496 = extract<31:24>(v8426)
  t497 = extract<23:16>(v8426)
  t498 = extract<15:8>(v8426)
  t499 = extract<63:56>(v8439)
  t500 = extract<55:48>(v8439)
  t501 = extract<47:40>(v8439)
  t502 = extract<39:32>(v8439)
  t503 = extract<31:24>(v8439)
  t504 = extract<23:16>(v8439)
  t505 = extract<15:8>(v8439)
  t506 = extract<63:56>(v8478)
  t507 = extract<55:48>(v8478)
  t508 = extract<47:40>(v8478)
  t509 = extract<39:32>(v8478)
  t510 = extract<31:24>(v8478)
  t511 = extract<23:16>(v8478)
  t512 = extract<15:8>(v8478)
  t513 = (v8538 - v8527)
  t514 = (extract<31:0>(v8569) + zext<?>(v8578))
  t515 = (extract<31:0>(v8569) + zext<?>(v8766))
  t516 = extract<31:0>(v8797)
  t517 = (v8810 & 0x1fff)
  t518 = extract<31:0>(v8813)
  t519 = extract<63:56>(v8813)
  t520 = extract<55:48>(v8813)
  t521 = extract<47:40>(v8813)
  t522 = extract<39:32>(v8813)
  t523 = extract<31:24>(v8813)
  t524 = extract<23:16>(v8813)
  t525 = extract<15:8>(v8813)
  t526 = (v8892 >> 0xd)
  t527 = -(extract<15:0>(v8858))
  t528 = (v8908 + extract<31:0>(v8959))
  t529 = (v8978 & 0x1fff)
  t530 = (0x1fff & v8978)
  t531 = (v8978 << 0xd)
  t532 = (v9021 | v8866)
  t533 = extract<31:0>(v8895)
  t534 = (v9044 >> 0x1a)
  t535 = -(extract<15:0>(v8989))
  t536 = (v9072 & 0x1fff)
  t537 = (extract<7:0>(v9047) + (((((~(v8953) & ~(v8957)) == 1) ? 0x1 : 0x0) & ((v9086 == 1) ? 0x1 : 0x0)) | (((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0)))
  t538 = zext<?>(v9185)
  t539 = (v9186 << 0x1a)
  t540 = (v9029 & 0x3ffffff)
  t541 = (v9197 | v9189)
  t542 = extract<31:24>(v9205)
  t543 = extract<23:16>(v9205)
  t544 = extract<15:8>(v9205)
  t545 = extract<63:56>(v9508)
  t546 = extract<55:48>(v9508)
  t547 = extract<47:40>(v9508)
  t548 = extract<39:32>(v9508)
  t549 = extract<31:24>(v9508)
  t550 = extract<23:16>(v9508)
  t551 = extract<15:8>(v9508)
  t552 = extract<63:56>(v10883)
  t553 = extract<55:48>(v10883)
  t554 = extract<47:40>(v10883)
  t555 = extract<39:32>(v10883)
  t556 = extract<31:24>(v10883)
  t557 = extract<23:16>(v10883)
  t558 = extract<15:8>(v10883)
  t559 = extract<63:56>(v10891)
  t560 = extract<55:48>(v10891)
  t561 = extract<47:40>(v10891)
  t562 = extract<39:32>(v10891)
  t563 = extract<31:24>(v10891)
  t564 = extract<23:16>(v10891)
  t565 = extract<15:8>(v10891)
  t566 = extract<63:56>(v11130)
  t567 = extract<55:48>(v11130)
  t568 = extract<47:40>(v11130)
  t569 = extract<39:32>(v11130)
  t570 = extract<31:24>(v11130)
  t571 = extract<23:16>(v11130)
  t572 = extract<15:8>(v11130)
  t573 = (0x74c2e899 * extract<31:0>(v11206))
  t574 = extract<31:0>((v11184 + v11209))
  t575 = (v11213 + 0xc93f4e41)
  t576 = extract<63:56>(v11217)
  t577 = extract<55:48>(v11217)
  t578 = extract<47:40>(v11217)
  t579 = extract<39:32>(v11217)
  t580 = extract<31:24>(v11216)
  t581 = extract<23:16>(v11216)
  t582 = extract<15:8>(v11216)
  t583 = extract<63:56>(v11288)
  t584 = extract<55:48>(v11288)
  t585 = extract<47:40>(v11288)
  t586 = extract<39:32>(v11288)
  t587 = extract<31:24>(v11288)
  t588 = extract<23:16>(v11288)
  t589 = extract<15:8>(v11288)
  t590 = extract<63:56>(v11355)
  t591 = extract<55:48>(v11355)
  t592 = extract<47:40>(v11355)
  t593 = extract<39:32>(v11355)
  t594 = extract<31:24>(v11355)
  t595 = extract<23:16>(v11355)
  t596 = extract<15:8>(v11355)
  t597 = extract<63:56>(v11398)
  t598 = extract<55:48>(v11398)
  t599 = extract<47:40>(v11398)
  t600 = extract<39:32>(v11398)
  t601 = extract<31:24>(v11398)
  t602 = extract<23:16>(v11398)
  t603 = extract<15:8>(v11398)
  t604 = extract<63:56>(v11419)
  t605 = extract<55:48>(v11419)
  t606 = extract<47:40>(v11419)
  t607 = extract<39:32>(v11419)
  t608 = extract<31:24>(v11419)
  t609 = extract<23:16>(v11419)
  t610 = extract<15:8>(v11419)
  t611 = extract<63:56>(v11378)
  t612 = extract<55:48>(v11378)
  t613 = extract<47:40>(v11378)
  t614 = extract<39:32>(v11378)
  t615 = extract<31:24>(v11378)
  t616 = extract<23:16>(v11378)
  t617 = extract<15:8>(v11378)
  t618 = extract<63:56>(v11546)
  t619 = extract<55:48>(v11546)
  t620 = extract<47:40>(v11546)
  t621 = extract<39:32>(v11546)
  t622 = extract<31:24>(v11546)
  t623 = extract<23:16>(v11546)
  t624 = extract<15:8>(v11546)
  t625 = extract<63:56>(v11592)
  t626 = extract<55:48>(v11592)
  t627 = extract<47:40>(v11592)
  t628 = extract<39:32>(v11592)
  t629 = extract<31:24>(v11592)
  t630 = extract<23:16>(v11592)
  t631 = extract<15:8>(v11592)
  t632 = extract<63:56>(v11864)
  t633 = extract<55:48>(v11864)
  t634 = extract<47:40>(v11864)
  t635 = extract<39:32>(v11864)
  t636 = extract<31:24>(v11864)
  t637 = extract<23:16>(v11864)
  t638 = extract<15:8>(v11864)
  t639 = extract<63:56>(v11997)
  t640 = extract<55:48>(v11997)
  t641 = extract<47:40>(v11997)
  t642 = extract<39:32>(v11997)
  t643 = extract<31:24>(v11997)
  t644 = extract<23:16>(v11997)
  t645 = extract<15:8>(v11997)
  t646 = extract<63:56>(v12094)
  t647 = extract<55:48>(v12094)
  t648 = extract<47:40>(v12094)
  t649 = extract<39:32>(v12094)
  t650 = extract<31:24>(v12094)
  t651 = extract<23:16>(v12094)
  t652 = extract<15:8>(v12094)
  t653 = extract<63:56>(v12172)
  t654 = extract<55:48>(v12172)
  t655 = extract<47:40>(v12172)
  t656 = extract<39:32>(v12172)
  t657 = extract<31:24>(v12172)
  t658 = extract<23:16>(v12172)
  t659 = extract<15:8>(v12172)
  t660 = extract<63:56>(v12201)
  t661 = extract<55:48>(v12201)
  t662 = extract<47:40>(v12201)
  t663 = extract<39:32>(v12201)
  t664 = extract<31:24>(v12201)
  t665 = extract<23:16>(v12201)
  t666 = extract<15:8>(v12201)
  t667 = extract<7:0>(v12424)
  t668 = (0x2 * extract<7:0>(v12424))
  t669 = (0x3 * extract<7:0>(v12424))
  t670 = (0x4 * extract<7:0>(v12424))
  t671 = (0x5 * extract<7:0>(v12424))
  t672 = (0x6 * extract<7:0>(v12424))
  t673 = (0x7 * extract<7:0>(v12424))
  t674 = (0x8 * extract<7:0>(v12424))
  t675 = (0x9 * extract<7:0>(v12424))
  t676 = (0xa * extract<7:0>(v12424))
  t677 = (0xb * extract<7:0>(v12424))
  t678 = (0xc * extract<7:0>(v12424))
  t679 = (0xd * extract<7:0>(v12424))
  t680 = (0xe * extract<7:0>(v12424))
  t681 = (0xf * extract<7:0>(v12424))
  t682 = (0x10 * extract<7:0>(v12424))
  t683 = (0x11 * extract<7:0>(v12424))
  t684 = (0x12 * extract<7:0>(v12424))
  t685 = (0x13 * extract<7:0>(v12424))
  t686 = (0x14 * extract<7:0>(v12424))
  t687 = (0x15 * extract<7:0>(v12424))
  t688 = (0x16 * extract<7:0>(v12424))
  t689 = (0x17 * extract<7:0>(v12424))
  t690 = (0x18 * extract<7:0>(v12424))
  t691 = (0x19 * extract<7:0>(v12424))
  t692 = (0x1a * extract<7:0>(v12424))
  t693 = (0x1b * extract<7:0>(v12424))
  t694 = (0x1c * extract<7:0>(v12424))
  t695 = (0x1d * extract<7:0>(v12424))
  t696 = (0x1e * extract<7:0>(v12424))
  t697 = (0x1f * extract<7:0>(v12424))
  t698 = (0x20 * extract<7:0>(v12424))
  t699 = (0x21 * extract<7:0>(v12424))
  t700 = (0x22 * extract<7:0>(v12424))
  t701 = (0x23 * extract<7:0>(v12424))
  t702 = (0x24 * extract<7:0>(v12424))
  t703 = (0x25 * extract<7:0>(v12424))
  t704 = (0x26 * extract<7:0>(v12424))
  t705 = (0x27 * extract<7:0>(v12424))
  t706 = (0x28 * extract<7:0>(v12424))
  t707 = (0x29 * extract<7:0>(v12424))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800c8531: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808d2529: mov rbp, rsp
    rbp = v2770;

    // 0x1808d2533: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1808d253b: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1808d2543: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1808d256e: mov r15, rcx
    r15 = v2829;

    // 0x1808d2586: mov rsi, r13
    rsi = v2792;

    // 0x1808d25a9: mov r8, rax
    r8 = v2883;

    // 0x1808d25ac: xor r8, rsi
    r8 = v2885;

    // 0x1808d25b3: mov rcx, r8
    rcx = v2896;

    // 0x1808d25ba: mov rdi, r8
    rdi = v2896;

    // 0x1808d25ce: mov r10, rax
    r10 = v2883;

    // 0x1808d25d1: xor r10, r9
    r10 = v2925;

    // 0x1808d25d8: mov rcx, r10
    rcx = v2936;

    // 0x1808d25df: mov r11, r10
    r11 = v2936;

    // 0x1808d2611: mov r9, rax
    r9 = v2883;

    // 0x1808d2614: xor r9, rsi
    r9 = v3003;

    // 0x1808d261b: mov rcx, r9
    rcx = v3014;

    // 0x1808d2622: mov r10, r9
    r10 = v3014;

    // 0x1808d265a: mov r9, rax
    r9 = v2883;

    // 0x1808d265d: xor r9, r8
    r9 = v3090;

    // 0x1808d2664: mov rcx, r9
    rcx = v3101;

    // 0x1808d266b: mov r10, r9
    r10 = v3101;

    // 0x1808d2696: mov r8, rcx
    r8 = v3162;

    // 0x1808d26b2: add rcx, qword ptr [r12 + 0xa0]
    rcx = t1;

    // 0x1808d26e8: mov rcx, r8
    rcx = v3169;

    // 0x1808d26ef: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1808d26f4: mov r13, r12
    r13 = v2673;

    // 0x1808d273d: mov r8, rax
    r8 = v2883;

    // 0x1808d2740: xor r8, rsi
    r8 = v3343;

    // 0x1808d2747: mov rcx, r8
    rcx = v3354;

    // 0x1808d274e: mov r10, r8
    r10 = v3354;

    // 0x1808d2755: shr r10, cl
    r10 = v3369;

    // 0x1808d2769: mov r9, rax
    r9 = v2883;

    // 0x1808d276c: mov rsi, rax
    rsi = v2883;

    // 0x1808d276f: xor r9, r8
    r9 = v3394;

    // 0x1808d2776: mov rcx, r9
    rcx = v3407;

    // 0x1808d277d: mov r12, r9
    r12 = v3407;

    // 0x1808d278e: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x1808d279c: mov r9, rax
    r9 = v3447;

    // 0x1808d27a3: sub r9, rcx
    r9 = t2;

    // 0x1808d27ad: sub r8, rax
    r8 = t3;

    // 0x1808d27d8: mov r11, rsi
    r11 = v3398;

    // 0x1808d27db: xor r11, r10
    r11 = v3517;

    // 0x1808d27e2: mov rcx, r11
    rcx = v3528;

    // 0x1808d27e9: mov rbx, r11
    rbx = v3528;

    // 0x1808d2822: mov r11, rsi
    r11 = v3398;

    // 0x1808d2829: xor r11, rax
    r11 = v3601;

    // 0x1808d2830: mov rcx, r11
    rcx = v3623;

    // 0x1808d2837: mov rbx, r11
    rbx = v3623;

    // 0x1808d2873: imul r8, r15
    r8 = v3474;

    // 0x1808d2877: add r8, r9
    r8 = t4;

    // 0x1808d2884: mov r9, rsi
    r9 = v3398;

    // 0x1808d2887: xor r9, r10
    r9 = v3721;

    // 0x1808d288e: mov rcx, r9
    rcx = v3732;

    // 0x1808d2895: mov r11, r9
    r11 = v3732;

    // 0x1808d28a2: mov rax, r11
    rax = v3761;

    // 0x1808d28af: mov rbx, r14
    rbx = v2794;

    // 0x1808d28b2: xor rbx, r11
    rbx = v3770;

    // 0x1808d28b9: mov rcx, rbx
    rcx = v3781;

    // 0x1808d28c0: mov r9, rbx
    r9 = v3781;

    // 0x1808d28e9: mov r11, r14
    r11 = v2794;

    // 0x1808d28ec: xor r11, rdi
    r11 = v3843;

    // 0x1808d28f3: mov rcx, r11
    rcx = v3854;

    // 0x1808d28fa: mov r10, r11
    r10 = v3854;

    // 0x1808d2912: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1808d291d: mov rcx, qword ptr [r13 + 8]
    rcx = v2059;

    // 0x1808d2928: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1808d2933: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x1808d293e: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1808d2949: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x1808d297f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3330;

    // 0x1808d298d: sub rdi, r8
    rdi = v4030;

    // 0x1808d29ce: mov r11, r14
    r11 = v2794;

    // 0x1808d29d1: xor r11, r10
    r11 = v4101;

    // 0x1808d29d8: mov rcx, r11
    rcx = v4112;

    // 0x1808d29df: mov rbx, r11
    rbx = v4112;

    // 0x1808d2a10: mov r11, r14
    r11 = v2794;

    // 0x1808d2a13: mov rax, r14
    rax = v2794;

    // 0x1808d2a1d: xor r11, r10
    r11 = v4175;

    // 0x1808d2a24: mov rcx, r11
    rcx = v4199;

    // 0x1808d2a2b: mov r14, r11
    r14 = v4199;

    // 0x1808d2a6a: mov r11, rax
    r11 = v4179;

    // 0x1808d2a6d: xor r11, rsi
    r11 = v4283;

    // 0x1808d2a74: mov rcx, r11
    rcx = v4294;

    // 0x1808d2a7b: mov r14, r11
    r14 = v4294;

    // 0x1808d2a89: add rax, r8
    rax = v4323;

    // 0x1808d2a9a: sub r14, rdx
    r14 = v4346;

    // 0x1808d2abb: add rdi, rdx
    rdi = v4060;

    // 0x1808d2ac8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3398;

    // 0x1808d2acc: xor rdx, rax
    rdx = v4403;

    // 0x1808d2ad3: mov rcx, rdx
    rcx = v4414;

    // 0x1808d2ada: mov rsi, rdx
    rsi = v4414;

    // 0x1808d2af5: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x1808d2b0d: sub rbx, rdi
    rbx = v4494;

    // 0x1808d2b14: mov rdx, rsi
    rdx = v4454;

    // 0x1808d2b17: sub rdx, rdi
    rdx = v4508;

    // 0x1808d2b1a: mov r11, rdi
    r11 = v4395;

    // 0x1808d2b1d: sub rdx, rbx
    rdx = v4510;

    // 0x1808d2b20: mov r12, rbx
    r12 = v4504;

    // 0x1808d2b2d: mov rdi, r8
    rdi = v4333;

    // 0x1808d2b30: xor rdi, rsi
    rdi = v4530;

    // 0x1808d2b37: mov rcx, rdi
    rcx = v4541;

    // 0x1808d2b3e: mov rax, rdi
    rax = v4541;

    // 0x1808d2b66: mov rsi, r8
    rsi = v4333;

    // 0x1808d2b69: xor rsi, rdx
    rsi = v4591;

    // 0x1808d2b70: mov rcx, rsi
    rcx = v4602;

    // 0x1808d2b77: mov rdi, rsi
    rdi = v4602;

    // 0x1808d2bbb: mov rsi, r8
    rsi = v4333;

    // 0x1808d2bbe: xor rsi, rdx
    rsi = v4699;

    // 0x1808d2bc5: mov rcx, rsi
    rcx = v4710;

    // 0x1808d2bcc: mov rdi, rsi
    rdi = v4710;

    // 0x1808d2bd3: shr rdi, cl
    rdi = v4725;

    // 0x1808d2c05: mov rsi, r8
    rsi = v4333;

    // 0x1808d2c0f: xor rsi, rdx
    rsi = v4785;

    // 0x1808d2c16: mov rcx, rsi
    rcx = v4807;

    // 0x1808d2c1d: mov rdi, rsi
    rdi = v4807;

    // 0x1808d2c60: mov rdi, r8
    rdi = v4333;

    // 0x1808d2c63: xor rdi, rsi
    rdi = v4898;

    // 0x1808d2c6a: mov rcx, rdi
    rcx = v4909;

    // 0x1808d2c71: mov r8, rdi
    r8 = v4909;

    // 0x1808d2c89: sub r8, r11
    r8 = v4949;

    // 0x1808d2c93: sub r8, r12
    r8 = v4967;

    // 0x1808d2c9a: sub r8, rbx
    r8 = v4986;

    // 0x1808d2cc7: add rax, r11
    rax = v4518;

    // 0x1808d2cca: add rax, rcx
    rax = v5043;

    // 0x1808d2cd7: sub rbx, rax
    rbx = v5087;

    // 0x1808d2ce4: mov r12, qword ptr [rbp - 0x38]
    r12 = v3970;

    // 0x1808d2ce8: imul r11, r12
    r11 = t5;

    // 0x1808d2cf6: mov rax, r11
    rax = v5101;

    // 0x1808d2cf9: xor rax, rsi
    rax = t6;

    // 0x1808d2cfc: imul rax, rsi
    rax = t7;

    // 0x1808d2d00: mov rcx, rax
    rcx = v5116;

    // 0x1808d2d03: shr rcx, 0x3c
    rcx = t8;

    // 0x1808d2d07: mov rdx, rax
    rdx = v5116;

    // 0x1808d2d0a: shr rdx, 0x20
    rdx = t9;

    // 0x1808d2d0e: shr rdx, cl
    rdx = t10;

    // 0x1808d2d11: xor rdx, rax
    rdx = t11;

    // 0x1808d2d1e: mov r8, r11
    r8 = v5101;

    // 0x1808d2d21: xor r8, rdi
    r8 = t12;

    // 0x1808d2d24: imul r8, rdi
    r8 = t13;

    // 0x1808d2d28: mov rcx, r8
    rcx = v5163;

    // 0x1808d2d2b: shr rcx, 0x3c
    rcx = t14;

    // 0x1808d2d2f: mov r9, r8
    r9 = v5163;

    // 0x1808d2d32: shr r9, 0x20
    r9 = t15;

    // 0x1808d2d36: shr r9, cl
    r9 = t16;

    // 0x1808d2d39: imul rdx, rsi
    rdx = t17;

    // 0x1808d2d3d: xor r9, r8
    r9 = t18;

    // 0x1808d2d40: imul r9, rdi
    r9 = t19;

    // 0x1808d2d47: mov r15, qword ptr [rbp - 0x60]
    r15 = v2829;

    // 0x1808d2d59: xor rdx, r9
    rdx = t20;

    // 0x1808d2d6b: sete sil
    rsi = t21;

    // 0x1808d2d6f: mov r8d, esi
    r8 = t22;

    // 0x1808d2d82: mov rsi, r11
    rsi = v5101;

    // 0x1808d2d85: xor rsi, rdx
    rsi = t23;

    // 0x1808d2d88: imul rsi, rdx
    rsi = t24;

    // 0x1808d2d8c: mov rcx, rsi
    rcx = v5282;

    // 0x1808d2d8f: shr rcx, 0x3c
    rcx = t25;

    // 0x1808d2d93: mov rdi, rsi
    rdi = v5282;

    // 0x1808d2d96: shr rdi, 0x20
    rdi = t26;

    // 0x1808d2d9a: shr rdi, cl
    rdi = t27;

    // 0x1808d2d9d: xor rdi, rsi
    rdi = t28;

    // 0x1808d2da0: imul rdi, rdx
    rdi = t29;

    // 0x1808d2da4: xor rdi, r9
    rdi = t30;

    // 0x1808d2db4: sete r13b
    r13 = t31;

    // 0x1808d2dc6: mov rsi, r11
    rsi = v5101;

    // 0x1808d2dc9: xor rsi, rdx
    rsi = t32;

    // 0x1808d2dcc: imul rsi, rdx
    rsi = t33;

    // 0x1808d2dd0: mov rcx, rsi
    rcx = v5356;

    // 0x1808d2dd3: shr rcx, 0x3c
    rcx = t34;

    // 0x1808d2dd7: mov rdi, rsi
    rdi = v5356;

    // 0x1808d2dda: shr rdi, 0x20
    rdi = t35;

    // 0x1808d2dde: shr rdi, cl
    rdi = t36;

    // 0x1808d2de1: xor rdi, rsi
    rdi = t37;

    // 0x1808d2de4: imul rdi, rdx
    rdi = t38;

    // 0x1808d2de8: mov ecx, r8d
    rcx = t22;

    // 0x1808d2deb: and cl, r13b
    rcx = t39;

    // 0x1808d2dee: and cl, r15b
    rcx = t40;

    // 0x1808d2df1: mov r15d, ecx
    r15 = t41;

    // 0x1808d2df4: xor rdi, r9
    rdi = t42;

    // 0x1808d2e07: sete r14b
    r14 = t43;

    // 0x1808d2e1c: mov r10, r11
    r10 = v5101;

    // 0x1808d2e1f: xor r10, rcx
    r10 = t44;

    // 0x1808d2e22: imul r10, rcx
    r10 = t45;

    // 0x1808d2e26: mov rcx, r10
    rcx = v5459;

    // 0x1808d2e29: shr rcx, 0x3c
    rcx = t46;

    // 0x1808d2e2d: mov rsi, r10
    rsi = v5459;

    // 0x1808d2e30: shr rsi, 0x20
    rsi = t47;

    // 0x1808d2e34: shr rsi, cl
    rsi = t48;

    // 0x1808d2e37: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4476;

    // 0x1808d2e3b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4373;

    // 0x1808d2e42: or rdx, r8
    rdx = v5490;

    // 0x1808d2e56: mov rcx, r12
    rcx = v5099;

    // 0x1808d2e59: imul r13, r12
    r13 = t49;

    // 0x1808d2e67: lea rax, [r12 + r13]
    rax = t50;

    // 0x1808d2e6b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3162;

    // 0x1808d2e7a: sub rcx, rax
    rcx = v5512;

    // 0x1808d2e7d: lea rax, [rcx + r12]
    rax = t51;

    // 0x1808d2e8c: sub r12, rax
    r12 = v5518;

    // 0x1808d2e8f: add r13, r12
    r13 = t52;

    // 0x1808d2e99: add rcx, r12
    rcx = t53;

    // 0x1808d2ea0: add r12, r11
    r12 = t54;

    // 0x1808d2ea3: xor rsi, r10
    rsi = t55;

    // 0x1808d2eb0: imul rsi, rcx
    rsi = t56;

    // 0x1808d2eb4: xor rsi, r9
    rsi = t57;

    // 0x1808d2ebe: mov rax, rsi
    rax = v5631;

    // 0x1808d2ec1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4518;

    // 0x1808d2ec5: sub rax, rsi
    rax = v5649;

    // 0x1808d2ec8: sub rax, qword ptr [rbp - 0xf8]
    rax = v5653;

    // 0x1808d2ecf: sub rax, qword ptr [rbp - 0x30]
    rax = v5661;

    // 0x1808d2ed3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5043;

    // 0x1808d2eda: sub rax, rdx
    rax = v5669;

    // 0x1808d2edd: sub rax, rbx
    rax = v5679;

    // 0x1808d2eea: add rcx, rax
    rcx = t58;

    // 0x1808d2eed: add rsi, qword ptr [rbp - 0xc0]
    rsi = v3905;

    // 0x1808d2ef4: add rsi, qword ptr [rbp - 0x10]
    rsi = v5705;

    // 0x1808d2ef8: add rsi, rdx
    rsi = v5713;

    // 0x1808d2efb: add rsi, rbx
    rsi = v5721;

    // 0x1808d2f0d: add rsi, rcx
    rsi = v5729;

    // 0x1808d2f1e: mov rax, qword ptr [rbp - 0x40]
    rax = v2796;

    // 0x1808d2f2f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3918;

    // 0x1808d2f36: mov rsi, rdx
    rsi = v5793;

    // 0x1808d2f39: imul rsi, r9
    rsi = t59;

    // 0x1808d2f3d: sub rsi, rcx
    rsi = t60;

    // 0x1808d2f4a: add rsi, r10
    rsi = t61;

    // 0x1808d2f51: add rsi, rcx
    rsi = v5784;

    // 0x1808d2f68: or r14, qword ptr [rbp - 0x68]
    r14 = v4642;

    // 0x1808d2f6c: or r14, qword ptr [rbp - 0x20]
    r14 = v3300;

    // 0x1808d2f7a: imul r15, rdx
    r15 = t62;

    // 0x1808d2f7e: mov rdi, rdx
    rdi = v5793;

    // 0x1808d2f8e: or r14, qword ptr [rbp - 0x48]
    r14 = v5869;

    // 0x1808d2f96: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3957;

    // 0x1808d2f9a: sub rdx, rcx
    rdx = t63;

    // 0x1808d2fa7: add rdx, rax
    rdx = t64;

    // 0x1808d2faa: imul r14, rdx
    r14 = v5923;

    // 0x1808d2fae: mov r11d, r15d
    r11 = t65;

    // 0x1808d2fb1: sub r11, r14
    r11 = t66;

    // 0x1808d2fb4: sub r11, rcx
    r11 = t67;

    // 0x1808d2fb7: add r11, rax
    r11 = t68;

    // 0x1808d2fba: sub rdi, rsi
    rdi = t69;

    // 0x1808d2fbd: add rdi, r10
    rdi = t70;

    // 0x1808d2fc0: mov r10, r8
    r10 = v5490;

    // 0x1808d2fcc: sub rdx, r11
    rdx = v5923;

    // 0x1808d2fd6: add r14, rcx
    r14 = t71;

    // 0x1808d2fd9: mov r8, rcx
    r8 = v5886;

    // 0x1808d2fdf: sub r8, r10
    r8 = v6025;

    // 0x1808d2fec: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3398;

    // 0x1808d2ff0: mov rdx, rbx
    rdx = v6043;

    // 0x1808d2ff3: xor rdx, r13
    rdx = v6041;

    // 0x1808d2ffa: mov rcx, rdx
    rcx = v6054;

    // 0x1808d3001: mov rax, rdx
    rax = v6054;

    // 0x1808d3029: xor rbx, rdx
    rbx = v6104;

    // 0x1808d3030: mov rcx, rbx
    rcx = v6113;

    // 0x1808d3037: mov r8, rbx
    r8 = v6113;

    // 0x1808d306e: sub rax, r10
    rax = v6179;

    // 0x1808d3071: sub rax, r9
    rax = v6187;

    // 0x1808d3081: sub r15, rsi
    r15 = t72;

    // 0x1808d3084: sub r15, r10
    r15 = v6213;

    // 0x1808d308b: sub r15, r9
    r15 = v6221;

    // 0x1808d3093: sub rdi, rax
    rdi = v5970;

    // 0x1808d3096: sub rdi, rcx
    rdi = v6243;

    // 0x1808d309e: sub r15, rcx
    r15 = v6231;

    // 0x1808d30a1: sub r15, rdi
    r15 = v6263;

    // 0x1808d30ae: add r15, rdx
    r15 = t73;

    // 0x1808d30b1: add rsi, rax
    rsi = v5823;

    // 0x1808d30b4: add rsi, rcx
    rsi = v6289;

    // 0x1808d30b7: add rsi, rdi
    rsi = v6297;

    // 0x1808d30c7: mov rax, qword ptr [rbp - 0x10]
    rax = v5739;

    // 0x1808d30cb: mov r10, qword ptr [rbp - 0x50]
    r10 = v5218;

    // 0x1808d30cf: or rax, r10
    rax = v6325;

    // 0x1808d30da: add rdx, r15
    rdx = v6345;

    // 0x1808d30e7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5761;

    // 0x1808d30fa: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3259;

    // 0x1808d3112: mov r15, qword ptr [rbp - 0x40]
    r15 = v2796;

    // 0x1808d3119: mov r13, qword ptr [rbp - 0x168]
    r13 = v2792;

    // 0x1808d3120: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3931;

    // 0x1808d3127: sub rsi, r13
    rsi = t74;

    // 0x1808d312a: sub rsi, rdx
    rsi = t75;

    // 0x1808d312d: mov rdi, rsi
    rdi = v6429;

    // 0x1808d313a: add rsi, rdi
    rsi = t76;

    // 0x1808d313d: mov rax, qword ptr [rbp - 0x20]
    rax = v5893;

    // 0x1808d3141: mov rdi, rax
    rdi = v6449;

    // 0x1808d3144: imul rdi, rsi
    rdi = v6441;

    // 0x1808d3158: sub r8, rdi
    r8 = t77;

    // 0x1808d3165: add r9, r8
    r9 = t78;

    // 0x1808d3168: sub rsi, rdi
    rsi = t79;

    // 0x1808d316e: mov r8, r13
    r8 = v6417;

    // 0x1808d3171: add rdx, rdi
    rdx = t80;

    // 0x1808d3178: sub rsi, r9
    rsi = v6492;

    // 0x1808d317b: add rdx, r9
    rdx = v6510;

    // 0x1808d3188: add rdi, rdx
    rdi = t81;

    // 0x1808d318b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5739;

    // 0x1808d3193: add rdi, rsi
    rdi = v6540;

    // 0x1808d319a: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3447;

    // 0x1808d31a1: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3944;

    // 0x1808d31a8: sub rdi, rsi
    rdi = t82;

    // 0x1808d31ab: imul rax, rdi
    rax = v6577;

    // 0x1808d31af: mov r9, qword ptr [rbp - 0x120]
    r9 = v4011;

    // 0x1808d31b6: sub r9, rsi
    r9 = t83;

    // 0x1808d31b9: add rsi, rax
    rsi = t84;

    // 0x1808d31bc: sub r9, rax
    r9 = t85;

    // 0x1808d31bf: sub rdi, rax
    rdi = t86;

    // 0x1808d31c6: add rsi, r9
    rsi = v6599;

    // 0x1808d31c9: sub rdi, r9
    rdi = v6615;

    // 0x1808d31d0: add rdi, rsi
    rdi = v6627;

    // 0x1808d31d7: add r14, r11
    r14 = v6015;

    // 0x1808d31e4: add rdx, r14
    rdx = t87;

    // 0x1808d31e7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5996;

    // 0x1808d31ef: add rdx, rsi
    rdx = v6676;

    // 0x1808d3203: add rsi, qword ptr [rbp - 0x170]
    rsi = t88;

    // 0x1808d3225: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5492;

    // 0x1808d322c: mov r10, qword ptr [rbp - 0x78]
    r10 = v3162;

    // 0x1808d3230: or rdx, r10
    rdx = v6737;

    // 0x1808d3233: mov r14, qword ptr [rbp - 0x68]
    r14 = v4642;

    // 0x1808d3237: or rdx, r14
    rdx = v6746;

    // 0x1808d323a: mov r11, qword ptr [rbp - 0x28]
    r11 = v6327;

    // 0x1808d323e: or rdx, r11
    rdx = v6755;

    // 0x1808d3241: mov r13, qword ptr [rbp - 0x48]
    r13 = v5025;

    // 0x1808d3245: or rdx, r13
    rdx = v6764;

    // 0x1808d324c: add rdi, rsi
    rdi = v6727;

    // 0x1808d3256: mov rax, qword ptr [rbp - 0xd0]
    rax = v5572;

    // 0x1808d325d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5524;

    // 0x1808d3264: sub rax, r9
    rax = v6796;

    // 0x1808d326b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5591;

    // 0x1808d326f: sub rsi, rax
    rsi = v6812;

    // 0x1808d3276: sub r12, r9
    r12 = v5610;

    // 0x1808d3279: sub r12, rax
    r12 = v6826;

    // 0x1808d327c: sub r12, rsi
    r12 = v6834;

    // 0x1808d3283: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5549;

    // 0x1808d328a: add rdi, r9
    rdi = v6798;

    // 0x1808d328d: add rdi, rax
    rdi = v6808;

    // 0x1808d3290: add rdi, rsi
    rdi = v6822;

    // 0x1808d329d: add rax, rdi
    rax = v6880;

    // 0x1808d32a0: add rax, r12
    rax = v6882;

    // 0x1808d32da: add rdx, rsi
    rdx = v6931;

    // 0x1808d32f1: mov rax, qword ptr [rbp - 0x140]
    rax = v3996;

    // 0x1808d3305: mov r9, qword ptr [rbp - 0x148]
    r9 = v3983;

    // 0x1808d331f: mov ebx, dword ptr [rbp - 0x84]
    rbx = t89;

    // 0x1808d3325: and bl, byte ptr [rbp - 1]
    rbx = t90;

    // 0x1808d3328: mov rax, qword ptr [rbp - 0x60]
    rax = v2829;

    // 0x1808d332c: and bl, al
    rbx = t91;

    // 0x1808d332e: mov r12d, ebx
    r12 = t92;

    // 0x1808d3331: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3330;

    // 0x1808d334d: mov r11, qword ptr [rbp - 0x138]
    r11 = v4088;

    // 0x1808d3378: mov r12d, dword ptr [rbp - 0x88]
    r12 = t93;

    // 0x1808d3399: mov r8, r11
    r8 = v7067;

    // 0x1808d33a8: mov rax, r8
    rax = v7161;

    // 0x1808d33b2: add rdx, r9
    rdx = v7175;

    // 0x1808d33b5: add rax, rsi
    rax = v6960;

    // 0x1808d33b8: adc rdx, rdi
    rdx = v6977;

    // 0x1808d33e3: mov rax, qword ptr [rbp - 0x30]
    rax = v5840;

    // 0x1808d33f0: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2794;

    // 0x1808d33f7: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4333;

    // 0x1808d33fe: sub rdx, rsi
    rdx = v7263;

    // 0x1808d3404: mov r9, qword ptr [rbp - 0x10]
    r9 = v5739;

    // 0x1808d340f: add rax, rsi
    rax = v7265;

    // 0x1808d342e: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4454;

    // 0x1808d3435: sub rsi, rax
    rsi = v7328;

    // 0x1808d3449: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3905;

    // 0x1808d3450: add rax, rdi
    rax = v7352;

    // 0x1808d3453: add rax, rdx
    rax = v7354;

    // 0x1808d3474: mov r11, r9
    r11 = v7282;

    // 0x1808d3477: add rsi, rdx
    rsi = v7382;

    // 0x1808d348e: add rax, qword ptr [rbp - 0xf0]
    rax = t94;

    // 0x1808d34b4: lea rax, [rsi + rdx]
    rax = v7450;

    // 0x1808d34c0: sub rsi, rax
    rsi = v7446;

    // 0x1808d34cd: add rdi, rsi
    rdi = v7466;

    // 0x1808d34d5: sub rsi, rdi
    rsi = v7458;

    // 0x1808d34e2: add r8, rsi
    r8 = v7488;

    // 0x1808d34e9: sub rsi, r8
    rsi = v7480;

    // 0x1808d34ec: mov r10, r8
    r10 = v7498;

    // 0x1808d34f9: add r8, rsi
    r8 = v7512;

    // 0x1808d3500: sub rsi, r8
    rsi = v7502;

    // 0x1808d3503: add rdx, rsi
    rdx = v7450;

    // 0x1808d350b: sub rsi, rdx
    rsi = v7526;

    // 0x1808d3518: add r9, rsi
    r9 = v7554;

    // 0x1808d351f: add rax, qword ptr [rbp - 0x180]
    rax = v3251;

    // 0x1808d3526: add rax, rdi
    rax = v7568;

    // 0x1808d3529: add rax, r10
    rax = v7576;

    // 0x1808d352c: add rax, r8
    rax = v7584;

    // 0x1808d352f: add rax, rdx
    rax = v7592;

    // 0x1808d3532: add rax, r9
    rax = v7600;

    // 0x1808d3546: mov r12, rcx
    r12 = v6382;

    // 0x1808d3550: pop rbp
    rbp = v2057;

    // 0x1809d8d96: mov rbp, rsp
    rbp = v7649;

    // 0x1809d8da0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1809d8da8: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7396;

    // 0x1809d8dba: mov rax, rcx
    rax = v7671;

    // 0x1809d8dc8: mov r15, rcx
    r15 = v7671;

    // 0x1809d8dcb: mov rsi, rcx
    rsi = v7671;

    // 0x1809d8e17: mov r8, rcx
    r8 = v7816;

    // 0x1809d8e2b: mov rdi, rdx
    rdi = v7673;

    // 0x1809d8e2e: mov rcx, rsi
    rcx = v7701;

    // 0x1809d8e44: imul rdx, r8
    rdx = v7862;

    // 0x1809d8eb0: mov r10, rcx
    r10 = v7993;

    // 0x1809d8eb3: mov r13, qword ptr [r12 + 0x78]
    r13 = v6647;

    // 0x1809d8ec2: imul rcx, r13
    rcx = t95;

    // 0x1809d8ed7: mov rsi, rcx
    rsi = v8001;

    // 0x1809d8eda: mov r8, rcx
    r8 = v8001;

    // 0x1809d8edd: xor rsi, rdx
    rsi = t96;

    // 0x1809d8ee0: imul rsi, rdx
    rsi = t97;

    // 0x1809d8ee4: mov rcx, rsi
    rcx = v8029;

    // 0x1809d8ee7: shr rcx, 0x3c
    rcx = t98;

    // 0x1809d8eeb: mov rax, rsi
    rax = v8029;

    // 0x1809d8eee: shr rax, 0x20
    rax = t99;

    // 0x1809d8ef2: shr rax, cl
    rax = t100;

    // 0x1809d8eff: mov r9, r8
    r9 = v8020;

    // 0x1809d8f02: mov r11, r8
    r11 = v8020;

    // 0x1809d8f05: xor r9, rdi
    r9 = t101;

    // 0x1809d8f08: imul r9, rdi
    r9 = t102;

    // 0x1809d8f0c: mov rcx, r9
    rcx = v8071;

    // 0x1809d8f0f: shr rcx, 0x3c
    rcx = t103;

    // 0x1809d8f13: mov r8, r9
    r8 = v8071;

    // 0x1809d8f16: shr r8, 0x20
    r8 = t104;

    // 0x1809d8f1a: shr r8, cl
    r8 = t105;

    // 0x1809d8f1d: xor rax, rsi
    rax = t106;

    // 0x1809d8f20: imul rax, rdx
    rax = t107;

    // 0x1809d8f24: xor r8, r9
    r8 = t108;

    // 0x1809d8f27: imul r8, rdi
    r8 = t109;

    // 0x1809d8f2b: xor rax, r8
    rax = t110;

    // 0x1809d8f38: xor rdx, rax
    rdx = t111;

    // 0x1809d8f45: mov r9, r11
    r9 = v8062;

    // 0x1809d8f4c: mov rsi, r11
    rsi = v8062;

    // 0x1809d8f4f: xor rsi, rax
    rsi = t112;

    // 0x1809d8f52: imul rsi, rax
    rsi = t113;

    // 0x1809d8f56: mov rcx, rsi
    rcx = v8162;

    // 0x1809d8f59: shr rcx, 0x3c
    rcx = t114;

    // 0x1809d8f5d: mov rdi, rsi
    rdi = v8162;

    // 0x1809d8f60: shr rdi, 0x20
    rdi = t115;

    // 0x1809d8f64: shr rdi, cl
    rdi = t116;

    // 0x1809d8f67: xor rdi, rsi
    rdi = t117;

    // 0x1809d8f6a: imul rdi, rax
    rdi = t118;

    // 0x1809d8f6e: xor rdi, r8
    rdi = t119;

    // 0x1809d8f71: mov r11, r8
    r11 = v8118;

    // 0x1809d8f82: xor rcx, rdi
    rcx = t120;

    // 0x1809d8f8f: sub rax, r14
    rax = v8233;

    // 0x1809d8f96: mov r8, r10
    r8 = v7995;

    // 0x1809d8f9f: or rcx, rdx
    rcx = t121;

    // 0x1809d8fa2: sete sil
    rsi = t122;

    // 0x1809d8fb0: mov rdi, r9
    rdi = v8140;

    // 0x1809d8fb3: xor rdi, rdx
    rdi = t123;

    // 0x1809d8fb6: imul rdi, rdx
    rdi = t124;

    // 0x1809d8fba: mov rcx, rdi
    rcx = v8293;

    // 0x1809d8fbd: shr rcx, 0x3c
    rcx = t125;

    // 0x1809d8fc1: mov r9, rdi
    r9 = v8293;

    // 0x1809d8fc4: shr r9, 0x20
    r9 = t126;

    // 0x1809d8fc8: shr r9, cl
    r9 = t127;

    // 0x1809d8fcb: xor r9, rdi
    r9 = t128;

    // 0x1809d8fce: imul r9, rdx
    r9 = t129;

    // 0x1809d8fd2: xor r9, r11
    r9 = t130;

    // 0x1809d8fe7: sete dl
    rdx = t131;

    // 0x1809d8fea: and edx, esi
    rdx = t132;

    // 0x1809d8ffa: imul rcx, rdx
    rcx = t133;

    // 0x1809d8ffe: add rcx, qword ptr [r12 + 0x50]
    rcx = t134;

    // 0x1809d900a: lea rcx, [r15 + r14]
    rcx = v7874;

    // 0x1809d900e: mov rdx, qword ptr [r12]
    rdx = v6363;

    // 0x1809d9019: mov rdx, qword ptr [r12 + 8]
    rdx = v6349;

    // 0x1809d9022: mov rdx, qword ptr [r12 + 0x38]
    rdx = v6554;

    // 0x1809d902e: mov rbx, qword ptr [r12 + 0x80]
    rbx = v6690;

    // 0x1809d903d: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v6777;

    // 0x1809d904c: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v6890;

    // 0x1809d905b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x1809d906a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v6939;

    // 0x1809d9079: mov rdx, qword ptr [r12 + 0x170]
    rdx = v7295;

    // 0x1809d9093: imul r11, r13
    r11 = t135;

    // 0x1809d90a1: and rcx, r11
    rcx = t136;

    // 0x1809d90a4: lea rdx, [rax + r11]
    rdx = v8521;

    // 0x1809d90b2: and rdx, r13
    rdx = t137;

    // 0x1809d90b5: mov rsi, rax
    rsi = v8517;

    // 0x1809d90b8: mov r14, rax
    r14 = v8517;

    // 0x1809d90c3: mov rax, r11
    rax = v8521;

    // 0x1809d90c6: shr rax, 0x29
    rax = t138;

    // 0x1809d90cd: adc esi, eax
    rsi = t139;

    // 0x1809d90cf: shl rsi, 0x29
    rsi = t140;

    // 0x1809d90d3: or rsi, rdx
    rsi = t141;

    // 0x1809d90dd: mov rcx, r15
    rcx = v8607;

    // 0x1809d90e0: sub rcx, rsi
    rcx = t142;

    // 0x1809d90e3: mov r9, qword ptr [rbp - 0x40]
    r9 = v7816;

    // 0x1809d90e7: imul rcx, r9
    rcx = v8611;

    // 0x1809d90ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7671;

    // 0x1809d90fe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7714;

    // 0x1809d910c: mov rcx, r14
    rcx = v8547;

    // 0x1809d9112: imul rcx, r9
    rcx = v8678;

    // 0x1809d9116: mov rsi, rdi
    rsi = v8478;

    // 0x1809d9119: sub rsi, rdx
    rsi = t143;

    // 0x1809d911f: sub rsi, rcx
    rsi = t144;

    // 0x1809d912e: mov rcx, r8
    rcx = v8720;

    // 0x1809d9134: add r11, r8
    r11 = v8521;

    // 0x1809d9137: and r11, r13
    r11 = t145;

    // 0x1809d9141: adc r8d, eax
    r8 = t146;

    // 0x1809d9144: shl r8, 0x29
    r8 = t147;

    // 0x1809d9148: or r8, r11
    r8 = t148;

    // 0x1809d9155: imul rax, rbx
    rax = t149;

    // 0x1809d915f: lea edx, [r10 + rax]
    rdx = t150;

    // 0x1809d9163: mov rcx, rax
    rcx = v8797;

    // 0x1809d9166: mov edi, edx
    rdi = t150;

    // 0x1809d9168: sub edx, r14d
    rdx = t150;

    // 0x1809d916b: sub edx, r14d
    rdx = t150;

    // 0x1809d916e: mov r11, r15
    r11 = v8607;

    // 0x1809d9171: sub r11, r8
    r11 = t151;

    // 0x1809d9174: imul r11, r9
    r11 = v8835;

    // 0x1809d9184: and edi, r13d
    rdi = t152;

    // 0x1809d9187: and edx, r13d
    rdx = t153;

    // 0x1809d9197: mov esi, ecx
    rsi = t154;

    // 0x1809d9199: mov r9, rcx
    r9 = v8813;

    // 0x1809d91a3: shr esi, 0xd
    rsi = t155;

    // 0x1809d91a6: add r15d, esi
    r15 = t155;

    // 0x1809d91bc: seta r12b
    r12 = t156;

    // 0x1809d91c8: add r15d, r12d
    r15 = t157;

    // 0x1809d91cb: mov edi, r15d
    rdi = t157;

    // 0x1809d91ce: and edi, r13d
    rdi = t158;

    // 0x1809d91d1: sub r15d, ecx
    r15 = t157;

    // 0x1809d91d4: sub r15d, eax
    r15 = t157;

    // 0x1809d91d7: and r13d, r15d
    r13 = t159;

    // 0x1809d91da: shl r15d, 0xd
    r15 = t160;

    // 0x1809d91de: or r15d, edx
    r15 = t161;

    // 0x1809d91e5: mov edx, r9d
    rdx = t162;

    // 0x1809d91e8: shr edx, 0x1a
    rdx = t163;

    // 0x1809d91f2: seta bl
    rbx = t164;

    // 0x1809d91f5: add esi, r12d
    rsi = t165;

    // 0x1809d91fe: sete sil
    rsi = t166;

    // 0x1809d9202: and r12b, sil
    r12 = t167;

    // 0x1809d9205: or r12b, bl
    r12 = t168;

    // 0x1809d9223: add dl, r10b
    rdx = t169;

    // 0x1809d9226: add dl, r12b
    rdx = t170;

    // 0x1809d9229: sub dl, al
    rdx = t170;

    // 0x1809d922b: movzx eax, dl
    rax = t171;

    // 0x1809d922e: shl eax, 0x1a
    rax = t172;

    // 0x1809d9231: and r15d, 0x3ffffff
    r15 = t173;

    // 0x1809d9238: or r15d, eax
    r15 = t174;

    // 0x1809d923f: mov r8, qword ptr [rbp - 0x18]
    r8 = v7671;

    // 0x1809d9258: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7714;

    // 0x1809d9272: mov r10, qword ptr [rbp - 0x50]
    r10 = v8355;

    // 0x1809d9276: imul rax, r10
    rax = t175;

    // 0x1809d9284: mov rcx, r12
    rcx = v9286;

    // 0x1809d9287: sub rcx, rax
    rcx = t176;

    // 0x1809d928a: add rax, r15
    rax = t177;

    // 0x1809d928d: mov r11, qword ptr [rbp - 0x40]
    r11 = v7816;

    // 0x1809d9291: imul rcx, r11
    rcx = v9296;

    // 0x1809d92a8: mov rax, r8
    rax = v9220;

    // 0x1809d92b6: mov rcx, rdi
    rcx = v9241;

    // 0x1809d92c6: imul rax, r10
    rax = t178;

    // 0x1809d92ca: add r15, rax
    r15 = t179;

    // 0x1809d92cd: sub r12, rax
    r12 = t180;

    // 0x1809d92da: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8062;

    // 0x1809d92de: xor rsi, rax
    rsi = t181;

    // 0x1809d92e1: imul rsi, rax
    rsi = t182;

    // 0x1809d92e5: mov rcx, rsi
    rcx = v9424;

    // 0x1809d92e8: shr rcx, 0x3c
    rcx = t183;

    // 0x1809d92ec: mov rdx, rsi
    rdx = v9424;

    // 0x1809d92ef: shr rdx, 0x20
    rdx = t184;

    // 0x1809d92f3: shr rdx, cl
    rdx = t185;

    // 0x1809d92f6: xor rdx, rsi
    rdx = t186;

    // 0x1809d92f9: mov r8, rdx
    r8 = v9453;

    // 0x1809d9306: mov r9, qword ptr [rbp - 0x10]
    r9 = v8720;

    // 0x1809d930a: mov rdi, r9
    rdi = v9464;

    // 0x1809d930d: xor rdi, rdx
    rdi = v9462;

    // 0x1809d9314: mov rcx, rdi
    rcx = v9475;

    // 0x1809d931b: mov rsi, rdi
    rsi = v9475;

    // 0x1809d9325: imul r8, rax
    r8 = t187;

    // 0x1809d9329: xor r8, qword ptr [rbp - 0x38]
    r8 = t188;

    // 0x1809d9342: mov rdi, r9
    rdi = v9464;

    // 0x1809d9345: mov r14, r9
    r14 = v9464;

    // 0x1809d9348: xor rdi, rdx
    rdi = v9537;

    // 0x1809d934f: mov rcx, rdi
    rcx = v9550;

    // 0x1809d9356: mov rax, rdi
    rax = v9550;

    // 0x1809d9374: mov rdi, r9
    rdi = v9464;

    // 0x1809d9377: xor rdi, rdx
    rdi = v9597;

    // 0x1809d937e: mov rcx, rdi
    rcx = v9608;

    // 0x1809d9385: mov r9, rdi
    r9 = v9608;

    // 0x1809d93b3: mov rdi, r11
    rdi = v9312;

    // 0x1809d93b6: imul r12, r11
    r12 = v9405;

    // 0x1809d93c4: add rax, r8
    rax = t189;

    // 0x1809d93c7: imul rax, r10
    rax = t190;

    // 0x1809d93cd: mov r8, r11
    r8 = v9312;

    // 0x1809d93d0: mov r13, qword ptr [rbp - 0x28]
    r13 = v7840;

    // 0x1809d93e1: sub r11, rax
    r11 = t191;

    // 0x1809d93eb: imul r11, rdi
    r11 = v9708;

    // 0x1809d9402: mov r9, r14
    r9 = v9541;

    // 0x1809d9405: xor r9, rdi
    r9 = v9749;

    // 0x1809d940c: mov rcx, r9
    rcx = v9760;

    // 0x1809d9413: mov r10, r9
    r10 = v9760;

    // 0x1809d9442: mov r8, rdi
    r8 = v9823;

    // 0x1809d9453: mov r9, r14
    r9 = v9541;

    // 0x1809d9456: xor r9, rdx
    r9 = v9843;

    // 0x1809d945d: mov rcx, r9
    rcx = v9854;

    // 0x1809d9464: mov rdi, r9
    rdi = v9854;

    // 0x1809d947c: add r11, rax
    r11 = t192;

    // 0x1809d947f: mov rax, rdi
    rax = v9894;

    // 0x1809d9482: sub rax, r11
    rax = t193;

    // 0x1809d948f: add r10, rax
    r10 = t194;

    // 0x1809d949c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8517;

    // 0x1809d94a0: mov rsi, rdi
    rsi = v9942;

    // 0x1809d94a3: xor rsi, rdx
    rsi = v9940;

    // 0x1809d94aa: mov rcx, rsi
    rcx = v9953;

    // 0x1809d94b1: mov rax, rsi
    rax = v9953;

    // 0x1809d94bf: add r10, r11
    r10 = v9912;

    // 0x1809d94d3: mov r9, rdi
    r9 = v9942;

    // 0x1809d94d6: xor r9, rsi
    r9 = v10005;

    // 0x1809d94dd: mov rcx, r9
    rcx = v10016;

    // 0x1809d94e4: mov rdx, r9
    rdx = v10016;

    // 0x1809d9502: mov r9, rdi
    r9 = v9942;

    // 0x1809d9505: xor r9, rsi
    r9 = v10063;

    // 0x1809d950c: mov rcx, r9
    rcx = v10074;

    // 0x1809d9513: mov rbx, r9
    rbx = v10074;

    // 0x1809d954d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7913;

    // 0x1809d955e: sub r8, r10
    r8 = t195;

    // 0x1809d9580: mov rbx, rdi
    rbx = v9942;

    // 0x1809d9583: xor rbx, r9
    rbx = v10210;

    // 0x1809d958a: mov rcx, rbx
    rcx = v10221;

    // 0x1809d9591: mov r14, rbx
    r14 = v10221;

    // 0x1809d959b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8452;

    // 0x1809d95d5: mov r13, rsi
    r13 = v10314;

    // 0x1809d95e6: mov r9, rdi
    r9 = v9942;

    // 0x1809d95e9: xor r9, rdx
    r9 = v10334;

    // 0x1809d95f0: mov rcx, r9
    rcx = v10345;

    // 0x1809d95f7: mov rsi, r9
    rsi = v10345;

    // 0x1809d960f: mov rax, rsi
    rax = v10385;

    // 0x1809d9612: sub rax, r10
    rax = t196;

    // 0x1809d9615: sub rax, r8
    rax = v10405;

    // 0x1809d9622: add rdi, rax
    rdi = t197;

    // 0x1809d962f: mov r11, qword ptr [rbp - 0x58]
    r11 = v8504;

    // 0x1809d9633: mov rbx, r11
    rbx = v10433;

    // 0x1809d9636: xor rbx, r9
    rbx = v10431;

    // 0x1809d963d: mov rcx, rbx
    rcx = v10444;

    // 0x1809d9644: mov rdx, rbx
    rdx = v10444;

    // 0x1809d965b: mov r15, r11
    r15 = v10433;

    // 0x1809d965e: xor r15, r14
    r15 = v10480;

    // 0x1809d9665: mov rcx, r15
    rcx = v10491;

    // 0x1809d966c: mov rbx, r15
    rbx = v10491;

    // 0x1809d968e: mov r14, r11
    r14 = v10433;

    // 0x1809d9691: xor r14, r9
    r14 = v10542;

    // 0x1809d9698: mov rcx, r14
    rcx = v10553;

    // 0x1809d969f: mov r15, r14
    r15 = v10553;

    // 0x1809d96d5: add r9, r10
    r9 = v9986;

    // 0x1809d96d8: mov rax, qword ptr [rbp - 0x28]
    rax = v7840;

    // 0x1809d96de: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7995;

    // 0x1809d96ef: sub r14, r9
    r14 = t198;

    // 0x1809d96f2: add r9, qword ptr [rbp - 0xb8]
    r9 = t199;

    // 0x1809d9700: add r9, r14
    r9 = v10655;

    // 0x1809d9714: mov rax, r11
    rax = v10433;

    // 0x1809d9717: xor rax, r12
    rax = v10686;

    // 0x1809d971e: mov rcx, rax
    rcx = v10697;

    // 0x1809d9725: mov r13, rax
    r13 = v10697;

    // 0x1809d9759: mov r12, r11
    r12 = v10433;

    // 0x1809d975c: xor r12, rax
    r12 = v10770;

    // 0x1809d9763: mov rcx, r12
    rcx = v10781;

    // 0x1809d976a: mov r13, r12
    r13 = v10781;

    // 0x1809d9784: sub r13, r10
    r13 = t200;

    // 0x1809d9787: sub r13, r8
    r13 = v10837;

    // 0x1809d978a: sub r13, rdi
    r13 = v10845;

    // 0x1809d978d: sub r13, r14
    r13 = v10853;

    // 0x1809d979a: add rax, r13
    rax = t201;

    // 0x1809d97a1: add rax, r9
    rax = v10669;

    // 0x1809d97a4: mov rdi, rax
    rdi = v10883;

    // 0x1809d97ab: or rsi, rbx
    rsi = v10663;

    // 0x1809d97bf: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10290;

    // 0x1809d97d4: or rdx, rsi
    rdx = v10956;

    // 0x1809d97e8: imul rcx, rdx
    rcx = v10976;

    // 0x1809d97fe: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7634;

    // 0x1809d980c: mov rdx, rcx
    rdx = v10996;

    // 0x1809d980f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7786;

    // 0x1809d9816: or rcx, rax
    rcx = v10915;

    // 0x1809d9819: or rcx, qword ptr [rbp - 0x18]
    rcx = v10173;

    // 0x1809d9824: or rcx, rsi
    rcx = v10904;

    // 0x1809d9827: or rcx, qword ptr [rbp - 0x40]
    rcx = v10314;

    // 0x1809d982b: mov r12, qword ptr [rbp - 0x20]
    r12 = v9823;

    // 0x1809d982f: or rcx, r12
    rcx = v11063;

    // 0x1809d9851: add rcx, rax
    rcx = v11089;

    // 0x1809d9854: mov rax, qword ptr [rbp - 0x90]
    rax = v8491;

    // 0x1809d9863: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8426;

    // 0x1809d986a: sub rax, rcx
    rax = t202;

    // 0x1809d9871: add rax, rcx
    rax = v11116;

    // 0x1809d9882: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7840;

    // 0x1809d9889: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7997;

    // 0x1809d9890: sub rax, rcx
    rax = t203;

    // 0x1809d989d: add rsi, rax
    rsi = t204;

    // 0x1809d98a0: mov rbx, rsi
    rbx = v11172;

    // 0x1809d98b6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8813;

    // 0x1809d98bd: imul edx, esi
    rdx = t205;

    // 0x1809d98c0: lea r8d, [rax + rdx]
    r8 = t206;

    // 0x1809d98c4: add r8d, 0xc93f4e41
    r8 = t207;

    // 0x1809d98dc: mov r15, r11
    r15 = v10433;

    // 0x1809d98df: sub r10, r11
    r10 = v11236;

    // 0x1809d98e2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8355;

    // 0x1809d98e6: imul r10, rdi
    r10 = t208;

    // 0x1809d98ea: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8720;

    // 0x1809d98ee: sub rdx, r11
    rdx = v11254;

    // 0x1809d98f1: sub rdx, r10
    rdx = t209;

    // 0x1809d98f4: mov rax, rdx
    rax = v11264;

    // 0x1809d98f7: mov r9, qword ptr [rbp - 0x30]
    r9 = v9716;

    // 0x1809d98fb: imul rax, r9
    rax = v11272;

    // 0x1809d98ff: add r10, rax
    r10 = t210;

    // 0x1809d9902: sub rdx, rax
    rdx = t211;

    // 0x1809d9913: add r11, qword ptr [rbp - 0x38]
    r11 = t212;

    // 0x1809d9917: mov rdx, rdi
    rdx = v11248;

    // 0x1809d991a: imul r11, rdi
    r11 = t213;

    // 0x1809d991e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9894;

    // 0x1809d9922: sub rdi, r11
    rdi = t214;

    // 0x1809d992f: add rax, rdi
    rax = t215;

    // 0x1809d9936: add r11, qword ptr [rbp - 0xb8]
    r11 = t216;

    // 0x1809d993d: add r11, rax
    r11 = v11347;

    // 0x1809d9944: mov rax, rdx
    rax = v11317;

    // 0x1809d9947: mov rdi, rbx
    rdi = v11180;

    // 0x1809d994a: imul rdi, rdx
    rdi = t217;

    // 0x1809d9958: imul rbx, r8
    rbx = t218;

    // 0x1809d995c: mov rdx, rsi
    rdx = v11206;

    // 0x1809d995f: add rdx, rbx
    rdx = t219;

    // 0x1809d9962: imul rdx, rax
    rdx = t220;

    // 0x1809d9977: imul r8, rax
    r8 = t221;

    // 0x1809d997b: lea rax, [rcx + rdi]
    rax = t222;

    // 0x1809d9983: mov r13, rdi
    r13 = v11378;

    // 0x1809d998a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8517;

    // 0x1809d998e: sub rsi, rax
    rsi = t223;

    // 0x1809d999b: lea rcx, [rsi + rax]
    rcx = t224;

    // 0x1809d999f: imul rcx, r9
    rcx = v11457;

    // 0x1809d99b9: sub rbx, rdx
    rbx = t225;

    // 0x1809d99bc: lea r14, [rbx + rdi]
    r14 = t226;

    // 0x1809d99c0: imul r14, r9
    r14 = v11488;

    // 0x1809d99ce: add rdi, r8
    rdi = t227;

    // 0x1809d99d1: imul rdi, r9
    rdi = v11496;

    // 0x1809d99d5: sub rax, rcx
    rax = t228;

    // 0x1809d99d8: mov rdx, rax
    rdx = v11508;

    // 0x1809d99db: sub rdx, r13
    rdx = t229;

    // 0x1809d99e2: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8439;

    // 0x1809d99e9: lea r11, [rbx + r9]
    r11 = t230;

    // 0x1809d99ed: sub r11, r14
    r11 = t231;

    // 0x1809d99f4: add r15, r10
    r15 = v11280;

    // 0x1809d99fb: neg r10
    r10 = t232;

    // 0x1809d99fe: mov r15, r12
    r15 = v11063;

    // 0x1809d9a0c: mov r9, qword ptr [rbp - 0x10]
    r9 = v11288;

    // 0x1809d9a10: sub r9, r15
    r9 = v11590;

    // 0x1809d9a17: mov r13, r9
    r13 = v11592;

    // 0x1809d9a1a: mov r9, qword ptr [rbp - 0x18]
    r9 = v10173;

    // 0x1809d9a26: sub r10, r15
    r10 = v11565;

    // 0x1809d9a29: sub r10, r13
    r10 = v11630;

    // 0x1809d9a2c: mov r15, qword ptr [rbp - 0x40]
    r15 = v10314;

    // 0x1809d9a3e: sub r13, qword ptr [rbp - 0x28]
    r13 = t233;

    // 0x1809d9a46: sub r8, rdi
    r8 = t234;

    // 0x1809d9a51: sub r8, r12
    r8 = v11666;

    // 0x1809d9a5e: add r12, r8
    r12 = t235;

    // 0x1809d9a69: sub r8, r12
    r8 = v11689;

    // 0x1809d9a76: add r9, r8
    r9 = t236;

    // 0x1809d9a81: mov r9, r15
    r9 = v11646;

    // 0x1809d9a84: or r9, qword ptr [rbp - 0x18]
    r9 = v10173;

    // 0x1809d9a88: add rsi, rax
    rsi = t237;

    // 0x1809d9a8b: sub rax, qword ptr [rbp - 0xc8]
    rax = t238;

    // 0x1809d9a92: add rax, qword ptr [rbp - 0xd8]
    rax = t239;

    // 0x1809d9a99: sub rax, qword ptr [rbp - 0x60]
    rax = t240;

    // 0x1809d9a9d: add rcx, qword ptr [rbp - 0x70]
    rcx = t241;

    // 0x1809d9aa1: sub rsi, rdx
    rsi = v11764;

    // 0x1809d9aa4: sub rax, rdx
    rax = v11788;

    // 0x1809d9aa7: add rcx, rdx
    rcx = v11796;

    // 0x1809d9aae: sub rax, rsi
    rax = v11812;

    // 0x1809d9ab1: add rcx, rsi
    rcx = v11820;

    // 0x1809d9abe: add rdx, rcx
    rdx = t242;

    // 0x1809d9ac1: mov r15, qword ptr [rbp - 0xe8]
    r15 = v10904;

    // 0x1809d9acc: add rdx, rax
    rdx = v11850;

    // 0x1809d9acf: mov r12, qword ptr [rbp - 0xc0]
    r12 = v7634;

    // 0x1809d9ae5: imul rax, qword ptr [rbp - 0x98]
    rax = t243;

    // 0x1809d9aed: add rax, qword ptr [rbp - 0xa0]
    rax = t244;

    // 0x1809d9afe: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t245;

    // 0x1809d9b06: add rcx, rbx
    rcx = t246;

    // 0x1809d9b09: sub rcx, r14
    rcx = t247;

    // 0x1809d9b0c: sub rcx, r11
    rcx = v11913;

    // 0x1809d9b13: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8465;

    // 0x1809d9b1c: add rdx, rbx
    rdx = t248;

    // 0x1809d9b1f: add rax, r14
    rax = t249;

    // 0x1809d9b22: sub rdx, r14
    rdx = t250;

    // 0x1809d9b25: add rax, r11
    rax = v11945;

    // 0x1809d9b28: sub rdx, r11
    rdx = v11953;

    // 0x1809d9b2b: add rax, rcx
    rax = v11961;

    // 0x1809d9b2e: sub rdx, rcx
    rdx = v11969;

    // 0x1809d9b35: add rdx, rax
    rdx = v11977;

    // 0x1809d9b52: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11065;

    // 0x1809d9b5d: add rax, qword ptr [rbp - 0x48]
    rax = v11465;

    // 0x1809d9b81: add rcx, rax
    rcx = v12053;

    // 0x1809d9b9a: imul rax, qword ptr [rbp - 0x88]
    rax = v12078;

    // 0x1809d9baf: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v8478;

    // 0x1809d9bbf: mov rax, qword ptr [rbp - 0x80]
    rax = v11101;

    // 0x1809d9bcb: mov rax, qword ptr [rbp - 0x58]
    rax = v11546;

    // 0x1809d9bcf: add rax, qword ptr [rbp - 0x90]
    rax = v12122;

    // 0x1809d9bd6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11615;

    // 0x1809d9bda: add rax, rdx
    rax = v12124;

    // 0x1809d9bdd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11592;

    // 0x1809d9be1: sub rcx, rdx
    rcx = v12142;

    // 0x1809d9be4: add rax, r10
    rax = v12134;

    // 0x1809d9be7: sub rcx, r10
    rcx = v12144;

    // 0x1809d9bee: add rcx, rax
    rcx = v12152;

    // 0x1809d9c03: add rax, qword ptr [rbp - 0x28]
    rax = t251;

    // 0x1809d9c07: add rax, r13
    rax = v12193;

    // 0x1809d9c41: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11740;

    // 0x1809d9c45: sub r8, rdx
    r8 = v11722;

    // 0x1809d9c52: add rax, r8
    rax = t252;

    // 0x1809d9c59: add rdi, qword ptr [rbp - 0x100]
    rdi = t253;

    // 0x1809d9c60: add rdi, qword ptr [rbp - 0x20]
    rdi = v12286;

    // 0x1809d9c64: add rdi, qword ptr [rbp - 0x50]
    rdi = v12294;

    // 0x1809d9c68: add rdi, rdx
    rdi = v12302;

    // 0x1809d9c6b: add rdi, rax
    rdi = v12310;

    // 0x1809d9c78: add rax, rdi
    rax = t254;

    // 0x1809d9c7b: add rax, qword ptr [rbp - 0x68]
    rax = t255;

    // 0x1809d9c86: pop rbp
    rbp = v7644;

    // 0x1803d233d: mov rsp, r12
    rsp = v11872;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10992;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11130;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11864;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11997;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12028;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12063;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12094;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12109;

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
    rax = v12172;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d234d: call qword ptr [rax + 0x38]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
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
    *(uint8_t*)0x7fff001fee7f = t263;
    *(uint8_t*)0x7fff001fee7e = t264;
    *(uint8_t*)0x7fff001fee7d = t265;
    *(uint8_t*)0x7fff001fee7c = t266;
    *(uint8_t*)0x7fff001fee7b = t267;
    *(uint8_t*)0x7fff001fee7a = t268;
    *(uint8_t*)0x7fff001fee79 = t269;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t270;
    *(uint8_t*)0x7fff001fee26 = t271;
    *(uint8_t*)0x7fff001fee25 = t272;
    *(uint8_t*)0x7fff001fee24 = t273;
    *(uint8_t*)0x7fff001fee23 = t274;
    *(uint8_t*)0x7fff001fee22 = t275;
    *(uint8_t*)0x7fff001fee21 = t276;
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
    *(uint8_t*)0x7fff001feebf = t277;
    *(uint8_t*)0x7fff001feebe = t278;
    *(uint8_t*)0x7fff001feebd = t279;
    *(uint8_t*)0x7fff001feebc = t280;
    *(uint8_t*)0x7fff001feebb = t281;
    *(uint8_t*)0x7fff001feeba = t282;
    *(uint8_t*)0x7fff001feeb9 = t283;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t284;
    *(uint8_t*)0x7fff001feec6 = t285;
    *(uint8_t*)0x7fff001feec5 = t286;
    *(uint8_t*)0x7fff001feec4 = t287;
    *(uint8_t*)0x7fff001feec3 = t288;
    *(uint8_t*)0x7fff001feec2 = t289;
    *(uint8_t*)0x7fff001feec1 = t290;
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
    *(uint8_t*)0x7fff001feee7 = t291;
    *(uint8_t*)0x7fff001feee6 = t292;
    *(uint8_t*)0x7fff001feee5 = t293;
    *(uint8_t*)0x7fff001feee4 = t294;
    *(uint8_t*)0x7fff001feee3 = t295;
    *(uint8_t*)0x7fff001feee2 = t296;
    *(uint8_t*)0x7fff001feee1 = t297;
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
    *(uint8_t*)0x7fff001feeff = t298;
    *(uint8_t*)0x7fff001feefe = t299;
    *(uint8_t*)0x7fff001feefd = t300;
    *(uint8_t*)0x7fff001feefc = t301;
    *(uint8_t*)0x7fff001feefb = t302;
    *(uint8_t*)0x7fff001feefa = t303;
    *(uint8_t*)0x7fff001feef9 = t304;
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
    *(uint8_t*)0x7fff001fef0f = t305;
    *(uint8_t*)0x7fff001fef0e = t306;
    *(uint8_t*)0x7fff001fef0d = t307;
    *(uint8_t*)0x7fff001fef0c = t308;
    *(uint8_t*)0x7fff001fef0b = t309;
    *(uint8_t*)0x7fff001fef0a = t310;
    *(uint8_t*)0x7fff001fef09 = t311;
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
    *(uint8_t*)0x7fff001fef37 = t312;
    *(uint8_t*)0x7fff001fef36 = t313;
    *(uint8_t*)0x7fff001fef35 = t314;
    *(uint8_t*)0x7fff001fef34 = t315;
    *(uint8_t*)0x7fff001fef33 = t316;
    *(uint8_t*)0x7fff001fef32 = t317;
    *(uint8_t*)0x7fff001fef31 = t318;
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
    *(uint8_t*)0x7fff001fef67 = t319;
    *(uint8_t*)0x7fff001fef66 = t320;
    *(uint8_t*)0x7fff001fef65 = t321;
    *(uint8_t*)0x7fff001fef64 = t322;
    *(uint8_t*)0x7fff001fef63 = t323;
    *(uint8_t*)0x7fff001fef62 = t324;
    *(uint8_t*)0x7fff001fef61 = t325;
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
    *(uint8_t*)0x7fff001fef7f = t326;
    *(uint8_t*)0x7fff001fef7e = t327;
    *(uint8_t*)0x7fff001fef7d = t328;
    *(uint8_t*)0x7fff001fef7c = t329;
    *(uint8_t*)0x7fff001fef7b = t330;
    *(uint8_t*)0x7fff001fef7a = t331;
    *(uint8_t*)0x7fff001fef79 = t332;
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
    *(uint8_t*)0x7fff001fefbf = t333;
    *(uint8_t*)0x7fff001fefbe = t334;
    *(uint8_t*)0x7fff001fefbd = t335;
    *(uint8_t*)0x7fff001fefbc = t336;
    *(uint8_t*)0x7fff001fefbb = t337;
    *(uint8_t*)0x7fff001fefba = t338;
    *(uint8_t*)0x7fff001fefb9 = t339;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f7cb4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c8542: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c8553: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808d2528: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808d2555: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x634c8ecbece1f801;

    // 0x1808d2558: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1808d2568: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x634c8ecbece1f802;

    // 0x1808d2571: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2829;

    // 0x1808d2689: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd46355ddb68f7b5b;

    // 0x1808d2699: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3162;

    // 0x1808d26a7: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1808d26ba: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t340;
    *(uint8_t*)0x7fff001fecc6 = t341;
    *(uint8_t*)0x7fff001fecc5 = t342;
    *(uint8_t*)0x7fff001fecc4 = t343;
    *(uint8_t*)0x7fff001fecc3 = t344;
    *(uint8_t*)0x7fff001fecc2 = t345;
    *(uint8_t*)0x7fff001fecc1 = t346;
    *(uint64_t*)0x7fff001fecc0 = v3199;

    // 0x1808d26d7: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xef;
    *(uint8_t*)0x7fff001fecbe = 0x34;
    *(uint8_t*)0x7fff001fecbd = 0x9d;
    *(uint8_t*)0x7fff001fecbc = 0xe9;
    *(uint8_t*)0x7fff001fecbb = 0xeb;
    *(uint8_t*)0x7fff001fecba = 0x43;
    *(uint8_t*)0x7fff001fecb9 = 0xf4;
    *(uint64_t*)0x7fff001fecb8 = v3224;

    // 0x1808d26f7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3251;

    // 0x1808d270a: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x1808d270e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeae154dd4782e13b;

    // 0x1808d2715: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3300;

    // 0x1808d2725: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeae154dd4782e13c;

    // 0x1808d272c: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3330;

    // 0x1808d2795: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t347;
    *(uint8_t*)0x7fff001fecde = t348;
    *(uint8_t*)0x7fff001fecdd = t349;
    *(uint8_t*)0x7fff001fecdc = t350;
    *(uint8_t*)0x7fff001fecdb = t351;
    *(uint8_t*)0x7fff001fecda = t352;
    *(uint8_t*)0x7fff001fecd9 = t353;
    *(uint64_t*)0x7fff001fecd8 = v3447;

    // 0x1808d27bf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d27c8: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1808d280a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d2811: mov dword ptr [rbp - 0xa4], r10d
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1808d2825: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3398;

    // 0x1808d285b: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d2866: mov dword ptr [rbp - 0x9c], eax
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1808d28d1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xe2;
    *(uint8_t*)0x7fff001fecd6 = 0x7c;
    *(uint8_t*)0x7fff001fecd5 = 0xef;
    *(uint8_t*)0x7fff001fecd4 = 0x2e;
    *(uint8_t*)0x7fff001fecd3 = 0xd4;
    *(uint8_t*)0x7fff001fecd2 = 0xb7;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3814;

    // 0x1808d290b: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v3259;

    // 0x1808d2916: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3905;

    // 0x1808d2921: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t354;
    *(uint8_t*)0x7fff001fed2e = t355;
    *(uint8_t*)0x7fff001fed2d = t356;
    *(uint8_t*)0x7fff001fed2c = t357;
    *(uint8_t*)0x7fff001fed2b = t358;
    *(uint8_t*)0x7fff001fed2a = t359;
    *(uint8_t*)0x7fff001fed29 = t360;
    *(uint64_t*)0x7fff001fed28 = v3918;

    // 0x1808d292c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t361;
    *(uint8_t*)0x7fff001fed1e = t362;
    *(uint8_t*)0x7fff001fed1d = t363;
    *(uint8_t*)0x7fff001fed1c = t364;
    *(uint8_t*)0x7fff001fed1b = t365;
    *(uint8_t*)0x7fff001fed1a = t366;
    *(uint8_t*)0x7fff001fed19 = t367;
    *(uint64_t*)0x7fff001fed18 = v3931;

    // 0x1808d2937: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t368;
    *(uint8_t*)0x7fff001fed0e = t369;
    *(uint8_t*)0x7fff001fed0d = t370;
    *(uint8_t*)0x7fff001fed0c = t371;
    *(uint8_t*)0x7fff001fed0b = t372;
    *(uint8_t*)0x7fff001fed0a = t373;
    *(uint8_t*)0x7fff001fed09 = t374;
    *(uint64_t*)0x7fff001fed08 = v3944;

    // 0x1808d2945: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t375;
    *(uint8_t*)0x7fff001fedc6 = t376;
    *(uint8_t*)0x7fff001fedc5 = t377;
    *(uint8_t*)0x7fff001fedc4 = t378;
    *(uint8_t*)0x7fff001fedc3 = t379;
    *(uint8_t*)0x7fff001fedc2 = t380;
    *(uint8_t*)0x7fff001fedc1 = t381;
    *(uint64_t*)0x7fff001fedc0 = v3957;

    // 0x1808d2950: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t382;
    *(uint8_t*)0x7fff001fedfe = t383;
    *(uint8_t*)0x7fff001fedfd = t384;
    *(uint8_t*)0x7fff001fedfc = t385;
    *(uint8_t*)0x7fff001fedfb = t386;
    *(uint8_t*)0x7fff001fedfa = t387;
    *(uint8_t*)0x7fff001fedf9 = t388;
    *(uint64_t*)0x7fff001fedf8 = v3970;

    // 0x1808d295b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3983;

    // 0x1808d2969: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3996;

    // 0x1808d2978: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4011;

    // 0x1808d29b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1b977aa2bff2af8b;

    // 0x1808d29bd: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4088;

    // 0x1808d29fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf89e4684251695b5;

    // 0x1808d2a03: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1808d2a16: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2794;

    // 0x1808d2a51: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd98cb2f382bd5813;

    // 0x1808d2a5a: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1808d2ab0: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4373;

    // 0x1808d2aee: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x1d;
    *(uint8_t*)0x7fff001fed06 = 0x71;
    *(uint8_t*)0x7fff001fed05 = 0x7d;
    *(uint8_t*)0x7fff001fed04 = 0x3b;
    *(uint8_t*)0x7fff001fed03 = 0xbc;
    *(uint8_t*)0x7fff001fed02 = 0x21;
    *(uint8_t*)0x7fff001fed01 = 0x9e;
    *(uint64_t*)0x7fff001fed00 = v4454;

    // 0x1808d2aff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4476;

    // 0x1808d2b8b: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v4642;

    // 0x1808d2ba2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf47b95b25f901b9;

    // 0x1808d2bab: mov dword ptr [rbp - 0x94], edx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1808d2bec: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7070b4f9f5c3e45e;

    // 0x1808d2bf5: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1808d2c08: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4333;

    // 0x1808d2c46: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc795708ed53166e6;

    // 0x1808d2c50: mov dword ptr [rbp - 0x8c], esi
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1808d2c85: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4518;

    // 0x1808d2c8c: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v4528;

    // 0x1808d2c96: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4660;

    // 0x1808d2cb0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5025;

    // 0x1808d2cb8: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5043;

    // 0x1808d2cc3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5058;

    // 0x1808d2d51: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5218;

    // 0x1808d2d68: cmp rdx, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x1808d2d6f: mov r8d, esi
    *(bytes<0>*)<sym> = t390;

    // 0x1808d2d72: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = t390;

    // 0x1808d2db1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x1808d2db8: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t392;
    *(uint8_t*)0x7fff001fee2f = t392;

    // 0x1808d2df1: mov r15d, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x1808d2e04: cmp rdi, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x1808d2e0b: mov dword ptr [rbp - 0x84], r14d
    *(uint8_t*)0x7fff001fedac = t395;
    *(uint32_t*)0x7fff001fedac = t396;

    // 0x1808d2e45: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5492;

    // 0x1808d2e73: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5524;

    // 0x1808d2e85: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5549;

    // 0x1808d2e92: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t397;
    *(uint8_t*)0x7fff001fed66 = t398;
    *(uint8_t*)0x7fff001fed65 = t399;
    *(uint8_t*)0x7fff001fed64 = t400;
    *(uint8_t*)0x7fff001fed63 = t401;
    *(uint8_t*)0x7fff001fed62 = t402;
    *(uint8_t*)0x7fff001fed61 = t403;
    *(uint64_t*)0x7fff001fed60 = v5572;

    // 0x1808d2e9c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t404;
    *(uint8_t*)0x7fff001fedfe = t405;
    *(uint8_t*)0x7fff001fedfd = t406;
    *(uint8_t*)0x7fff001fedfc = t407;
    *(uint8_t*)0x7fff001fedfb = t408;
    *(uint8_t*)0x7fff001fedfa = t409;
    *(uint8_t*)0x7fff001fedf9 = t410;
    *(uint64_t*)0x7fff001fedf8 = v5591;

    // 0x1808d2eb7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t411;
    *(uint8_t*)0x7fff001fed46 = t412;
    *(uint8_t*)0x7fff001fed45 = t413;
    *(uint8_t*)0x7fff001fed44 = t414;
    *(uint8_t*)0x7fff001fed43 = t415;
    *(uint8_t*)0x7fff001fed42 = t416;
    *(uint8_t*)0x7fff001fed41 = t417;
    *(uint64_t*)0x7fff001fed40 = v5631;

    // 0x1808d2f05: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5739;

    // 0x1808d2f10: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5761;

    // 0x1808d2f5d: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5840;

    // 0x1808d2f92: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5893;

    // 0x1808d2fae: mov r11d, r15d
    *(bytes<0>*)<sym> = t418;

    // 0x1808d2fd2: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5996;

    // 0x1808d30d2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6327;

    // 0x1808d30f6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6363;

    // 0x1808d3101: mov qword ptr [rcx], rsi
    *(uint64_t*)0x7fff001fee40 = v6363;

    // 0x1808d3104: mov qword ptr [rcx + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v6349;

    // 0x1808d3196: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t419;
    *(uint8_t*)0x7fff001fee7e = t420;
    *(uint8_t*)0x7fff001fee7d = t421;
    *(uint8_t*)0x7fff001fee7c = t422;
    *(uint8_t*)0x7fff001fee7b = t423;
    *(uint8_t*)0x7fff001fee7a = t424;
    *(uint8_t*)0x7fff001fee79 = t425;
    *(uint64_t*)0x7fff001fee78 = v6554;

    // 0x1808d31d3: mov qword ptr [rcx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t426;
    *(uint8_t*)0x7fff001feebe = t427;
    *(uint8_t*)0x7fff001feebd = t428;
    *(uint8_t*)0x7fff001feebc = t429;
    *(uint8_t*)0x7fff001feebb = t430;
    *(uint8_t*)0x7fff001feeba = t431;
    *(uint8_t*)0x7fff001feeb9 = t432;
    *(uint64_t*)0x7fff001feeb8 = v6647;

    // 0x1808d31f2: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t433;
    *(uint8_t*)0x7fff001feec6 = t434;
    *(uint8_t*)0x7fff001feec5 = t435;
    *(uint8_t*)0x7fff001feec4 = t436;
    *(uint8_t*)0x7fff001feec3 = t437;
    *(uint8_t*)0x7fff001feec2 = t438;
    *(uint8_t*)0x7fff001feec1 = t439;
    *(uint64_t*)0x7fff001feec0 = v6690;

    // 0x1808d324f: mov qword ptr [rcx + 0xa0], rdi
    *(uint64_t*)0x7fff001feee0 = v6777;

    // 0x1808d32a3: mov qword ptr [rcx + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v6890;

    // 0x1808d32dd: mov qword ptr [rcx + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v6939;

    // 0x1808d331f: mov ebx, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t396;

    // 0x1808d332e: mov r12d, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x1808d3378: mov r12d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t390;

    // 0x1808d33d5: mov qword ptr [rcx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7205;

    // 0x1808d33dc: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7215;

    // 0x1808d3412: mov qword ptr [rcx + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7295;

    // 0x1808d347a: mov qword ptr [rcx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7396;

    // 0x1808d3495: mov qword ptr [rcx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t441;
    *(uint8_t*)0x7fff001fefe6 = t442;
    *(uint8_t*)0x7fff001fefe5 = t443;
    *(uint8_t*)0x7fff001fefe4 = t444;
    *(uint8_t*)0x7fff001fefe3 = t445;
    *(uint8_t*)0x7fff001fefe2 = t446;
    *(uint8_t*)0x7fff001fefe1 = t447;
    *(uint64_t*)0x7fff001fefe0 = v7425;

    // 0x1809d8d95: push rbp
    *(uint8_t*)0x7fff001fee37 = t448;
    *(uint8_t*)0x7fff001fee36 = t449;
    *(uint8_t*)0x7fff001fee35 = t450;
    *(uint8_t*)0x7fff001fee34 = t451;
    *(uint8_t*)0x7fff001fee33 = t452;
    *(uint8_t*)0x7fff001fee32 = t453;
    *(uint8_t*)0x7fff001fee31 = t454;
    *(uint64_t*)0x7fff001fee30 = v7644;

    // 0x1809d8dc0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7679;

    // 0x1809d8dce: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7671;

    // 0x1809d8dd6: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v7714;

    // 0x1809d8ddd: cmp rax, 0x78
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d8df8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x360962310753c71;

    // 0x1809d8dfe: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7786;

    // 0x1809d8e11: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x360962310753c72;

    // 0x1809d8e1a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7816;

    // 0x1809d8e55: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf56d33405ca3baa9;

    // 0x1809d8e6b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf56d33405ca3baaa;

    // 0x1809d8e72: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7913;

    // 0x1809d8e83: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7840;

    // 0x1809d8eaa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf1479c40143d2136;

    // 0x1809d8ec6: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t455;
    *(uint8_t*)0x7fff001fed6e = t456;
    *(uint8_t*)0x7fff001fed6d = t457;
    *(uint8_t*)0x7fff001fed6c = t458;
    *(uint8_t*)0x7fff001fed6b = t459;
    *(uint8_t*)0x7fff001fed6a = t460;
    *(uint8_t*)0x7fff001fed69 = t461;
    *(uint64_t*)0x7fff001fed68 = v7997;

    // 0x1809d8f48: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t462;
    *(uint8_t*)0x7fff001fee06 = t463;
    *(uint8_t*)0x7fff001fee05 = t464;
    *(uint8_t*)0x7fff001fee04 = t465;
    *(uint8_t*)0x7fff001fee03 = t466;
    *(uint8_t*)0x7fff001fee02 = t467;
    *(uint8_t*)0x7fff001fee01 = t468;
    *(uint64_t*)0x7fff001fee00 = v8062;

    // 0x1809d8f74: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t469;
    *(uint8_t*)0x7fff001fedfe = t470;
    *(uint8_t*)0x7fff001fedfd = t471;
    *(uint8_t*)0x7fff001fedfc = t472;
    *(uint8_t*)0x7fff001fedfb = t473;
    *(uint8_t*)0x7fff001fedfa = t474;
    *(uint8_t*)0x7fff001fedf9 = t475;
    *(uint64_t*)0x7fff001fedf8 = v8118;

    // 0x1809d8f99: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v7995;

    // 0x1809d8fdf: cmp r9, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x1809d8fea: and edx, esi
    *(bytes<0>*)<sym> = t477;

    // 0x1809d8fec: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t478;
    *(uint8_t*)0x7fff001fede6 = t479;
    *(uint8_t*)0x7fff001fede5 = t480;
    *(uint8_t*)0x7fff001fede4 = t481;
    *(uint8_t*)0x7fff001fede3 = t482;
    *(uint8_t*)0x7fff001fede2 = t483;
    *(uint8_t*)0x7fff001fede1 = t484;
    *(uint64_t*)0x7fff001fede0 = v8355;

    // 0x1809d9003: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v8379;

    // 0x1809d9012: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x86;
    *(uint8_t*)0x7fff001fed7e = 0xb9;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0x46;
    *(uint64_t*)0x7fff001fed78 = v8400;

    // 0x1809d901e: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v8413;

    // 0x1809d9027: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t492;
    *(uint8_t*)0x7fff001fed9e = t493;
    *(uint8_t*)0x7fff001fed9d = t494;
    *(uint8_t*)0x7fff001fed9c = t495;
    *(uint8_t*)0x7fff001fed9b = t496;
    *(uint8_t*)0x7fff001fed9a = t497;
    *(uint8_t*)0x7fff001fed99 = t498;
    *(uint64_t*)0x7fff001fed98 = v8426;

    // 0x1809d9036: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t499;
    *(uint8_t*)0x7fff001fed66 = t500;
    *(uint8_t*)0x7fff001fed65 = t501;
    *(uint8_t*)0x7fff001fed64 = t502;
    *(uint8_t*)0x7fff001fed63 = t503;
    *(uint8_t*)0x7fff001fed62 = t504;
    *(uint8_t*)0x7fff001fed61 = t505;
    *(uint64_t*)0x7fff001fed60 = v8439;

    // 0x1809d9045: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xdb;
    *(uint8_t*)0x7fff001fed86 = 0xaa;
    *(uint8_t*)0x7fff001fed85 = 0xe;
    *(uint8_t*)0x7fff001fed84 = 0x2f;
    *(uint8_t*)0x7fff001fed83 = 0xd2;
    *(uint8_t*)0x7fff001fed82 = 0xc5;
    *(uint8_t*)0x7fff001fed81 = 0x64;
    *(uint64_t*)0x7fff001fed80 = v8452;

    // 0x1809d9054: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x36;
    *(uint8_t*)0x7fff001fed3e = 0xee;
    *(uint8_t*)0x7fff001fed3d = 0x12;
    *(uint8_t*)0x7fff001fed3c = 0x46;
    *(uint8_t*)0x7fff001fed3b = 0xe8;
    *(uint8_t*)0x7fff001fed3a = 0xc6;
    *(uint8_t*)0x7fff001fed39 = 0x60;
    *(uint64_t*)0x7fff001fed38 = v8465;

    // 0x1809d9063: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v8478;

    // 0x1809d9072: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v8491;

    // 0x1809d9081: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8504;

    // 0x1809d90bb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8517;

    // 0x1809d90ca: cmp rdx, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1809d90cd: adc esi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1809d90fa: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x58;

    // 0x1809d912a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8720;

    // 0x1809d913e: cmp r11, rcx
    *(bytes<0>*)<sym> = v8750;

    // 0x1809d9141: adc r8d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1809d915f: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t516;

    // 0x1809d9184: and edi, r13d
    *(bytes<0>*)<sym> = t517;

    // 0x1809d9187: and edx, r13d
    *(bytes<0>*)<sym> = t517;

    // 0x1809d9197: mov esi, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x1809d919c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t519;
    *(uint8_t*)0x7fff001fed96 = t520;
    *(uint8_t*)0x7fff001fed95 = t521;
    *(uint8_t*)0x7fff001fed94 = t522;
    *(uint8_t*)0x7fff001fed93 = t523;
    *(uint8_t*)0x7fff001fed92 = t524;
    *(uint8_t*)0x7fff001fed91 = t525;
    *(uint64_t*)0x7fff001fed90 = v8813;

    // 0x1809d91a3: shr esi, 0xd
    *(bytes<0>*)<sym> = t526;

    // 0x1809d91af: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v7634;

    // 0x1809d91b9: cmp ax, di
    *(bytes<0>*)<sym> = t527;

    // 0x1809d91c2: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d91c8: add r15d, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x1809d91ce: and edi, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x1809d91d7: and r13d, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x1809d91da: shl r15d, 0xd
    *(bytes<0>*)<sym> = t531;

    // 0x1809d91de: or r15d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x1809d91e5: mov edx, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x1809d91e8: shr edx, 0x1a
    *(bytes<0>*)<sym> = t534;

    // 0x1809d91ef: cmp bx, di
    *(bytes<0>*)<sym> = t535;

    // 0x1809d91f5: add esi, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x1809d91f8: test esi, 0x1fff
    *(bytes<0>*)<sym> = t536;

    // 0x1809d9208: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d9213: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d922b: movzx eax, dl
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x1809d922e: shl eax, 0x1a
    *(bytes<0>*)<sym> = t539;

    // 0x1809d9231: and r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t540;

    // 0x1809d9238: or r15d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x1809d923b: mov dword ptr [r11 + r8], r15d
    *(uint8_t*)0x7fff001fed53 = t542;
    *(uint8_t*)0x7fff001fed52 = t543;
    *(uint8_t*)0x7fff001fed51 = t544;
    *(uint32_t*)0x7fff001fed50 = v9205;

    // 0x1809d9254: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d92a4: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed50 = v9320;

    // 0x1809d92b2: cmp rax, 0x68
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d932d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t545;
    *(uint8_t*)0x7fff001fedfe = t546;
    *(uint8_t*)0x7fff001fedfd = t547;
    *(uint8_t*)0x7fff001fedfc = t548;
    *(uint8_t*)0x7fff001fedfb = t549;
    *(uint8_t*)0x7fff001fedfa = t550;
    *(uint8_t*)0x7fff001fedf9 = t551;
    *(uint64_t*)0x7fff001fedf8 = v9508;

    // 0x1809d93e7: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v9716;

    // 0x1809d9431: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7f5751c698740cfd;

    // 0x1809d9445: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9823;

    // 0x1809d9478: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v9894;

    // 0x1809d9547: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x62;

    // 0x1809d9564: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10173;

    // 0x1809d956f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v10190;

    // 0x1809d95a2: mov qword ptr [r12 + r15], rcx
    *(uint8_t*)0x7fff001fed57 = 0xdb;
    *(uint8_t*)0x7fff001fed56 = 0xaa;
    *(uint8_t*)0x7fff001fed55 = 0xe;
    *(uint8_t*)0x7fff001fed54 = 0x2f;
    *(uint8_t*)0x7fff001fed53 = 0xd2;
    *(uint8_t*)0x7fff001fed52 = 0xc5;
    *(uint8_t*)0x7fff001fed51 = 0x64;
    *(uint64_t*)0x7fff001fed50 = v10250;

    // 0x1809d95c0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x98;
    *(uint8_t*)0x7fff001fed46 = 0x80;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0xd0;
    *(uint8_t*)0x7fff001fed43 = 0x59;
    *(uint8_t*)0x7fff001fed42 = 0xcf;
    *(uint8_t*)0x7fff001fed41 = 0x7b;
    *(uint64_t*)0x7fff001fed40 = v10290;

    // 0x1809d95d8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10314;

    // 0x1809d960b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xfe;
    *(uint8_t*)0x7fff001fedbe = 0xad;
    *(uint8_t*)0x7fff001fedbd = 0xb0;
    *(uint8_t*)0x7fff001fedbc = 0xf3;
    *(uint8_t*)0x7fff001fedbb = 0x3;
    *(uint8_t*)0x7fff001fedba = 0x7;
    *(uint8_t*)0x7fff001fedb9 = 0xdb;
    *(uint64_t*)0x7fff001fedb8 = v10385;

    // 0x1809d9748: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb9f9f1e5d0c0532a;

    // 0x1809d97a7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t552;
    *(uint8_t*)0x7fff001fedce = t553;
    *(uint8_t*)0x7fff001fedcd = t554;
    *(uint8_t*)0x7fff001fedcc = t555;
    *(uint8_t*)0x7fff001fedcb = t556;
    *(uint8_t*)0x7fff001fedca = t557;
    *(uint8_t*)0x7fff001fedc9 = t558;
    *(uint64_t*)0x7fff001fedc8 = v10883;

    // 0x1809d97d7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10958;

    // 0x1809d9805: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v10891;

    // 0x1809d9808: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10992;

    // 0x1809d981d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10904;

    // 0x1809d9832: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11065;

    // 0x1809d985f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v11101;

    // 0x1809d9874: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t566;
    *(uint8_t*)0x7fff001fee7e = t567;
    *(uint8_t*)0x7fff001fee7d = t568;
    *(uint8_t*)0x7fff001fee7c = t569;
    *(uint8_t*)0x7fff001fee7b = t570;
    *(uint8_t*)0x7fff001fee7a = t571;
    *(uint8_t*)0x7fff001fee79 = t572;
    *(uint64_t*)0x7fff001fee78 = v11130;

    // 0x1809d98bd: imul edx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x1809d98c0: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t574;

    // 0x1809d98c4: add r8d, 0xc93f4e41
    *(bytes<0>*)<sym> = t575;

    // 0x1809d98cb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t576;
    *(uint8_t*)0x7fff001fed9e = t577;
    *(uint8_t*)0x7fff001fed9d = t578;
    *(uint8_t*)0x7fff001fed9c = t579;
    *(uint8_t*)0x7fff001fed9b = t580;
    *(uint8_t*)0x7fff001fed9a = t581;
    *(uint8_t*)0x7fff001fed99 = t582;
    *(uint64_t*)0x7fff001fed98 = v11217;

    // 0x1809d9905: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t583;
    *(uint8_t*)0x7fff001fee26 = t584;
    *(uint8_t*)0x7fff001fee25 = t585;
    *(uint8_t*)0x7fff001fee24 = t586;
    *(uint8_t*)0x7fff001fee23 = t587;
    *(uint8_t*)0x7fff001fee22 = t588;
    *(uint8_t*)0x7fff001fee21 = t589;
    *(uint64_t*)0x7fff001fee20 = v11288;

    // 0x1809d9940: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t590;
    *(uint8_t*)0x7fff001fee0e = t591;
    *(uint8_t*)0x7fff001fee0d = t592;
    *(uint8_t*)0x7fff001fee0c = t593;
    *(uint8_t*)0x7fff001fee0b = t594;
    *(uint8_t*)0x7fff001fee0a = t595;
    *(uint8_t*)0x7fff001fee09 = t596;
    *(uint64_t*)0x7fff001fee08 = v11355;

    // 0x1809d9966: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t597;
    *(uint8_t*)0x7fff001fed96 = t598;
    *(uint8_t*)0x7fff001fed95 = t599;
    *(uint8_t*)0x7fff001fed94 = t600;
    *(uint8_t*)0x7fff001fed93 = t601;
    *(uint8_t*)0x7fff001fed92 = t602;
    *(uint8_t*)0x7fff001fed91 = t603;
    *(uint64_t*)0x7fff001fed90 = v11398;

    // 0x1809d997f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t604;
    *(uint8_t*)0x7fff001fedc6 = t605;
    *(uint8_t*)0x7fff001fedc5 = t606;
    *(uint8_t*)0x7fff001fedc4 = t607;
    *(uint8_t*)0x7fff001fedc3 = t608;
    *(uint8_t*)0x7fff001fedc2 = t609;
    *(uint8_t*)0x7fff001fedc1 = t610;
    *(uint64_t*)0x7fff001fedc0 = v11419;

    // 0x1809d9986: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t611;
    *(uint8_t*)0x7fff001fedd6 = t612;
    *(uint8_t*)0x7fff001fedd5 = t613;
    *(uint8_t*)0x7fff001fedd4 = t614;
    *(uint8_t*)0x7fff001fedd3 = t615;
    *(uint8_t*)0x7fff001fedd2 = t616;
    *(uint8_t*)0x7fff001fedd1 = t617;
    *(uint64_t*)0x7fff001fedd0 = v11378;

    // 0x1809d99b5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v11465;

    // 0x1809d99f7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t618;
    *(uint8_t*)0x7fff001fedde = t619;
    *(uint8_t*)0x7fff001feddd = t620;
    *(uint8_t*)0x7fff001feddc = t621;
    *(uint8_t*)0x7fff001feddb = t622;
    *(uint8_t*)0x7fff001fedda = t623;
    *(uint8_t*)0x7fff001fedd9 = t624;
    *(uint64_t*)0x7fff001fedd8 = v11546;

    // 0x1809d9a05: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11575;

    // 0x1809d9a13: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t625;
    *(uint8_t*)0x7fff001fee26 = t626;
    *(uint8_t*)0x7fff001fee25 = t627;
    *(uint8_t*)0x7fff001fee24 = t628;
    *(uint8_t*)0x7fff001fee23 = t629;
    *(uint8_t*)0x7fff001fee22 = t630;
    *(uint8_t*)0x7fff001fee21 = t631;
    *(uint64_t*)0x7fff001fee20 = v11592;

    // 0x1809d9a22: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11615;

    // 0x1809d9a4d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11674;

    // 0x1809d9a65: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11707;

    // 0x1809d9a7d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11740;

    // 0x1809d9ad6: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t632;
    *(uint8_t*)0x7fff001feebe = t633;
    *(uint8_t*)0x7fff001feebd = t634;
    *(uint8_t*)0x7fff001feebc = t635;
    *(uint8_t*)0x7fff001feebb = t636;
    *(uint8_t*)0x7fff001feeba = t637;
    *(uint8_t*)0x7fff001feeb9 = t638;
    *(uint64_t*)0x7fff001feeb8 = v11864;

    // 0x1809d9b38: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t639;
    *(uint8_t*)0x7fff001feec6 = t640;
    *(uint8_t*)0x7fff001feec5 = t641;
    *(uint8_t*)0x7fff001feec4 = t642;
    *(uint8_t*)0x7fff001feec3 = t643;
    *(uint8_t*)0x7fff001feec2 = t644;
    *(uint8_t*)0x7fff001feec1 = t645;
    *(uint64_t*)0x7fff001feec0 = v11997;

    // 0x1809d9b61: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xf0;
    *(uint64_t*)0x7fff001feee0 = v12028;

    // 0x1809d9b88: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v12063;

    // 0x1809d9bb7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t646;
    *(uint8_t*)0x7fff001fef36 = t647;
    *(uint8_t*)0x7fff001fef35 = t648;
    *(uint8_t*)0x7fff001fef34 = t649;
    *(uint8_t*)0x7fff001fef33 = t650;
    *(uint8_t*)0x7fff001fef32 = t651;
    *(uint8_t*)0x7fff001fef31 = t652;
    *(uint64_t*)0x7fff001fef30 = v12094;

    // 0x1809d9bc3: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v12109;

    // 0x1809d9bf1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t653;
    *(uint8_t*)0x7fff001fefb6 = t654;
    *(uint8_t*)0x7fff001fefb5 = t655;
    *(uint8_t*)0x7fff001fefb4 = t656;
    *(uint8_t*)0x7fff001fefb3 = t657;
    *(uint8_t*)0x7fff001fefb2 = t658;
    *(uint8_t*)0x7fff001fefb1 = t659;
    *(uint64_t*)0x7fff001fefb0 = v12172;

    // 0x1809d9c0a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t660;
    *(uint8_t*)0x7fff001fefde = t661;
    *(uint8_t*)0x7fff001fefdd = t662;
    *(uint8_t*)0x7fff001fefdc = t663;
    *(uint8_t*)0x7fff001fefdb = t664;
    *(uint8_t*)0x7fff001fefda = t665;
    *(uint8_t*)0x7fff001fefd9 = t666;
    *(uint64_t*)0x7fff001fefd8 = v12201;

    // 0x1809d9c1c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0xdc;
    *(uint8_t*)0x7fff001fefe5 = 0x22;
    *(uint8_t*)0x7fff001fefe4 = 0x62;
    *(uint8_t*)0x7fff001fefe3 = 0x37;
    *(uint8_t*)0x7fff001fefe2 = 0xed;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v12220;

    // 0x1809d9c39: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xe5;
    *(uint8_t*)0x7fff001fefee = 0x56;
    *(uint8_t*)0x7fff001fefed = 0x85;
    *(uint8_t*)0x7fff001fefec = 0xa2;
    *(uint8_t*)0x7fff001fefeb = 0xe9;
    *(uint8_t*)0x7fff001fefea = 0x4c;
    *(uint8_t*)0x7fff001fefe9 = 0x5d;
    *(uint64_t*)0x7fff001fefe8 = v12243;

    // 0x1803d2340: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1803d2345;

    // 0x1803d234d: call qword ptr [rax + 0x38]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1803d2350;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;
```
