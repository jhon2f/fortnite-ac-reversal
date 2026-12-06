# Devirtualized pseudocode — chain bdll_180394a39

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180394a39` |
| seed | `0x453a9cdaab320b8c` |
| insns_emulated | `10000` |
| expected_insns | `972` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3ece` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1744 |
| raw mem_writes | 17911 |
| stmts after lifting | 19655 |
| constant-only writes before fold | 18224 |
| constant-only writes after fold  | 18224 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 17565 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3ed0
```

## CSE common sub-expressions

```
    t1 = (v3195 + v2055)
    t2 = (v3460 - v3462)
    t3 = (v3472 - v3447)
    t4 = (v3709 + v3464)
    t5 = (v4030 - v4026)
    t6 = (v4323 + v4026)
    t7 = (v5097 * v5099)
    t8 = (v5107 ^ v5105)
    t9 = (v5109 * v5105)
   t10 = (v5120 >> 0x3c)
   t11 = (v5129 >> 0x20)
   t12 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
   t13 = (v5138 ^ v5116)
   t14 = (v5154 ^ v5152)
   t15 = (v5156 * v5152)
   t16 = (v5167 >> 0x3c)
   t17 = (v5176 >> 0x20)
   t18 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t19 = (v5145 * v5105)
   t20 = (v5185 ^ v5163)
   t21 = (v5196 * v5152)
   t22 = (v5192 ^ v5203)
   t23 = concat(0x0, ((v5257 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v5261)
   t25 = (v5273 ^ v5271)
   t26 = (v5275 * v5271)
   t27 = (v5286 >> 0x3c)
   t28 = (v5295 >> 0x20)
   t29 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t30 = (v5304 ^ v5282)
   t31 = (v5311 * v5271)
   t32 = (v5318 ^ v5203)
   t33 = concat(0x0, ((v5337 == 1) ? 0x1 : 0x0))
   t34 = (v5347 ^ v5345)
   t35 = (v5349 * v5345)
   t36 = (v5360 >> 0x3c)
   t37 = (v5369 >> 0x20)
   t38 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
   t39 = (v5378 ^ v5356)
   t40 = (v5385 * v5345)
   t41 = concat(extract<63:8>(v5396), (((v5257 == 1) ? 0x1 : 0x0) & ((v5337 == 1) ? 0x1 : 0x0)))
   t42 = concat(extract<63:8>(v5396), 0x0)
   t43 = zext<?>(v5412)
   t44 = (v5392 ^ v5203)
   t45 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
   t46 = (v5450 ^ v5448)
   t47 = (v5452 * v5448)
   t48 = (v5463 >> 0x3c)
   t49 = (v5472 >> 0x20)
   t50 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
   t51 = (v5510 * v5099)
   t52 = (v5518 + v5514)
   t53 = (v5539 + v5518)
   t54 = (v5518 - v5549)
   t55 = (v5514 + v5564)
   t56 = (v5539 + v5564)
   t57 = (v5564 + v5101)
   t58 = (v5481 ^ v5459)
   t59 = (v5618 * v5625)
   t60 = (v5627 ^ v5203)
   t61 = (v5653 - v4528)
   t62 = (v5661 - v4660)
   t63 = (v5695 + v5687)
   t64 = (v5795 * v5791)
   t65 = (v5797 - v5784)
   t66 = (v5801 + v5809)
   t67 = (v5876 * v5793)
   t68 = (v5911 - v5886)
   t69 = (v5913 + v5921)
   t70 = zext<?>(v5935)
   t71 = (v5936 - v5931)
   t72 = (v5938 - v5886)
   t73 = (v5946 + v5921)
   t74 = (v5882 - v5823)
   t75 = (v5962 + v5809)
   t76 = (v5931 + v5886)
   t77 = (v5878 - v5823)
   t78 = (v6221 - v6175)
   t79 = (v5970 - v6229)
   t80 = (v6271 + v6279)
   t81 = (v6419 - v6417)
   t82 = (v6421 - v6410)
   t83 = (v6439 + v6437)
   t84 = (v6466 - v6453)
   t85 = (v6482 + v6474)
   t86 = (v6441 - v6453)
   t87 = (v6500 + v6453)
   t88 = (v6538 + v6530)
   t89 = (v6575 - v6573)
   t90 = -(v6573)
   t91 = (v6573 + v6585)
   t92 = (v6591 - v6585)
   t93 = (v6577 - v6585)
   t94 = (v6674 + v6666)
   t95 = (v6709 + v3199)
   t96 = (v6727 + v6773)
   t97 = (v6812 - v6808)
   t98 = (v6826 - v6808)
   t99 = (v6856 + v6808)
  t100 = (v6880 + v6872)
  t101 = zext<?>(v7007)
  t102 = concat(extract<63:8>(v7008), (((v5437 == 1) ? 0x1 : 0x0) & ((v5337 == 1) ? 0x1 : 0x0)))
  t103 = concat(extract<63:8>(v7008), 0x0)
  t104 = zext<?>(v7026)
  t105 = zext<?>(v7103)
  t106 = (v7417 + v5631)
  t107 = (v8074 + v6777)
  t108 = (v8339 - v8341)
  t109 = (v8351 - v8326)
  t110 = (v8588 + v8343)
  t111 = (v8909 - v8905)
  t112 = (v9202 + v8905)
  t113 = (v9976 * v9978)
  t114 = (v9986 ^ v9984)
  t115 = (v9988 * v9984)
  t116 = (v9999 >> 0x3c)
  t117 = (v10008 >> 0x20)
  t118 = (v10010 >> (zext<64>(extract<7:0>(v10001)) & 0x3f))
  t119 = (v10017 ^ v9995)
  t120 = (v10033 ^ v10031)
  t121 = (v10035 * v10031)
  t122 = (v10046 >> 0x3c)
  t123 = (v10055 >> 0x20)
  t124 = (v10057 >> (zext<64>(extract<7:0>(v10048)) & 0x3f))
  t125 = (v10024 * v9984)
  t126 = (v10064 ^ v10042)
  t127 = (v10075 * v10031)
  t128 = (v10071 ^ v10082)
  t129 = concat(0x0, ((v10136 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v10140)
  t131 = (v10152 ^ v10150)
  t132 = (v10154 * v10150)
  t133 = (v10165 >> 0x3c)
  t134 = (v10174 >> 0x20)
  t135 = (v10176 >> (zext<64>(extract<7:0>(v10167)) & 0x3f))
  t136 = (v10183 ^ v10161)
  t137 = (v10190 * v10150)
  t138 = (v10197 ^ v10082)
  t139 = concat(0x0, ((v10216 == 1) ? 0x1 : 0x0))
  t140 = (v10226 ^ v10224)
  t141 = (v10228 * v10224)
  t142 = (v10239 >> 0x3c)
  t143 = (v10248 >> 0x20)
  t144 = (v10250 >> (zext<64>(extract<7:0>(v10241)) & 0x3f))
  t145 = (v10257 ^ v10235)
  t146 = (v10264 * v10224)
  t147 = concat(extract<63:8>(v10275), (((v10136 == 1) ? 0x1 : 0x0) & ((v10216 == 1) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v10275), ((((v10136 == 1) ? 0x1 : 0x0) & ((v10216 == 1) ? 0x1 : 0x0)) & 0x1))
  t149 = zext<?>(v10291)
  t150 = (v10271 ^ v10082)
  t151 = concat(0x0, ((v10316 == 1) ? 0x1 : 0x0))
  t152 = (v10329 ^ v10327)
  t153 = (v10331 * v10327)
  t154 = (v10342 >> 0x3c)
  t155 = (v10351 >> 0x20)
  t156 = (v10353 >> (zext<64>(extract<7:0>(v10344)) & 0x3f))
  t157 = (v10389 * v9978)
  t158 = (v10397 + v10393)
  t159 = (v10418 + v10397)
  t160 = (v10397 - v10428)
  t161 = (v10393 + v10443)
  t162 = (v10418 + v10443)
  t163 = (v10443 + v9980)
  t164 = (v10360 ^ v10338)
  t165 = (v10497 * v10504)
  t166 = (v10506 ^ v10082)
  t167 = (v10532 - v9407)
  t168 = (v10540 - v9539)
  t169 = (v10558 - v10110)
  t170 = (v10574 + v10566)
  t171 = zext<?>(v10617)
  t172 = zext<?>(v10620)
  t173 = (v10576 * v10621)
  t174 = (v10608 + v10639)
  t175 = (v10793 - v10768)
  t176 = (v10795 + v10803)
  t177 = -(v10813)
  t178 = (v10819 - v10768)
  t179 = (v10827 + v10803)
  t180 = (v10805 - v10865)
  t181 = (v10869 - v10813)
  t182 = (v10813 + v10768)
  t183 = (v11204 | v11206)
  t184 = (v11238 + v11240)
  t185 = (v11242 + 0x5867)
  t186 = (v11300 - v11298)
  t187 = (v11302 - v11291)
  t188 = (v11320 + v11318)
  t189 = (v11347 - v11334)
  t190 = (v11363 + v11355)
  t191 = (v11322 - v11334)
  t192 = (v11381 + v11334)
  t193 = (v11373 - v11399)
  t194 = (v11391 + v11399)
  t195 = (v11419 + v11411)
  t196 = (v11403 * v11429)
  t197 = (v11421 + v11431)
  t198 = (v11456 - v11454)
  t199 = -(v11454)
  t200 = (v11454 + v11466)
  t201 = (v11472 - v11466)
  t202 = (v11458 - v11466)
  t203 = (v11480 + v11504)
  t204 = (v11496 - v11504)
  t205 = (v11516 * v11429)
  t206 = (v11524 + v11508)
  t207 = (v10896 + v10865)
  t208 = (v11555 + v11547)
  t209 = (v11565 * v11429)
  t210 = (v11557 + v11567)
  t211 = (v11590 + v8078)
  t212 = (v11629 | v11636)
  t213 = (v11592 * v11647)
  t214 = (v11608 + v11654)
  t215 = (v11693 - v11689)
  t216 = (v11707 - v11689)
  t217 = (v11723 * v11636)
  t218 = (v11737 + v11689)
  t219 = (v11761 + v11753)
  t220 = (v11763 + v11731)
  t221 = (v11798 * v11647)
  t222 = (v11812 + v11806)
  t223 = zext<?>(v11888)
  t224 = concat(extract<63:8>(v11889), (((v10316 == 1) ? 0x1 : 0x0) & ((v10216 == 1) ? 0x1 : 0x0)))
  t225 = concat(extract<63:8>(v11889), ((((v10316 == 1) ? 0x1 : 0x0) & ((v10216 == 1) ? 0x1 : 0x0)) & 0x1))
  t226 = zext<?>(v11907)
  t227 = zext<?>(v11983)
  t228 = zext<?>(v11986)
  t229 = zext<?>(v11989)
  t230 = zext<?>(v12038)
  t231 = (v12053 * v11872)
  t232 = extract<127:64>((zext<?>(v12053) * 0xb703f35c2fafa0a2))
  t233 = (v11880 * v12046)
  t234 = (v12056 + v12060)
  t235 = (v12055 + v11841)
  t236 = ((v12064 + v11858) + zext<?>(v12074))
  t237 = (v12088 + v12072)
  t238 = ((v12098 + v12080) + zext<?>(v12092))
  t239 = (v12257 * v12167)
  t240 = (v12267 + v12275)
  t241 = (v12302 + v10510)
  t242 = (v12441 * v12279)
  t243 = (v12485 + v12449)
  t244 = (v12501 + v12493)
  t245 = (v12503 + v11244)
  t246 = zext<?>(v12597)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2247)
  t304 = extract<55:48>(v2247)
  t305 = extract<47:40>(v2247)
  t306 = extract<39:32>(v2247)
  t307 = extract<31:24>(v2247)
  t308 = extract<23:16>(v2247)
  t309 = extract<15:8>(v2247)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v3199)
  t332 = extract<55:48>(v3199)
  t333 = extract<47:40>(v3199)
  t334 = extract<39:32>(v3199)
  t335 = extract<31:24>(v3199)
  t336 = extract<23:16>(v3199)
  t337 = extract<15:8>(v3199)
  t338 = extract<63:56>(v3447)
  t339 = extract<55:48>(v3447)
  t340 = extract<47:40>(v3447)
  t341 = extract<39:32>(v3447)
  t342 = extract<31:24>(v3447)
  t343 = extract<23:16>(v3447)
  t344 = extract<15:8>(v3447)
  t345 = extract<63:56>(v3918)
  t346 = extract<55:48>(v3918)
  t347 = extract<47:40>(v3918)
  t348 = extract<39:32>(v3918)
  t349 = extract<31:24>(v3918)
  t350 = extract<23:16>(v3918)
  t351 = extract<15:8>(v3918)
  t352 = extract<63:56>(v3931)
  t353 = extract<55:48>(v3931)
  t354 = extract<47:40>(v3931)
  t355 = extract<39:32>(v3931)
  t356 = extract<31:24>(v3931)
  t357 = extract<23:16>(v3931)
  t358 = extract<15:8>(v3931)
  t359 = extract<63:56>(v3944)
  t360 = extract<55:48>(v3944)
  t361 = extract<47:40>(v3944)
  t362 = extract<39:32>(v3944)
  t363 = extract<31:24>(v3944)
  t364 = extract<23:16>(v3944)
  t365 = extract<15:8>(v3944)
  t366 = extract<63:56>(v3957)
  t367 = extract<55:48>(v3957)
  t368 = extract<47:40>(v3957)
  t369 = extract<39:32>(v3957)
  t370 = extract<31:24>(v3957)
  t371 = extract<23:16>(v3957)
  t372 = extract<15:8>(v3957)
  t373 = extract<63:56>(v3970)
  t374 = extract<55:48>(v3970)
  t375 = extract<47:40>(v3970)
  t376 = extract<39:32>(v3970)
  t377 = extract<31:24>(v3970)
  t378 = extract<23:16>(v3970)
  t379 = extract<15:8>(v3970)
  t380 = (v5235 - v5242)
  t381 = extract<31:0>(v5259)
  t382 = ((v5257 == 1) ? 0x1 : 0x0)
  t383 = (v5322 - v5329)
  t384 = ((v5337 == 1) ? 0x1 : 0x0)
  t385 = extract<31:0>(v5405)
  t386 = (v5415 - v5422)
  t387 = ((v5437 == 1) ? 0x1 : 0x0)
  t388 = extract<31:0>(v5439)
  t389 = extract<63:56>(v5549)
  t390 = extract<55:48>(v5549)
  t391 = extract<47:40>(v5549)
  t392 = extract<39:32>(v5549)
  t393 = extract<31:24>(v5549)
  t394 = extract<23:16>(v5549)
  t395 = extract<15:8>(v5549)
  t396 = extract<63:56>(v5572)
  t397 = extract<55:48>(v5572)
  t398 = extract<47:40>(v5572)
  t399 = extract<39:32>(v5572)
  t400 = extract<31:24>(v5572)
  t401 = extract<23:16>(v5572)
  t402 = extract<15:8>(v5572)
  t403 = extract<63:56>(v5591)
  t404 = extract<55:48>(v5591)
  t405 = extract<47:40>(v5591)
  t406 = extract<39:32>(v5591)
  t407 = extract<31:24>(v5591)
  t408 = extract<23:16>(v5591)
  t409 = extract<15:8>(v5591)
  t410 = extract<63:56>(v5631)
  t411 = extract<55:48>(v5631)
  t412 = extract<47:40>(v5631)
  t413 = extract<39:32>(v5631)
  t414 = extract<31:24>(v5631)
  t415 = extract<23:16>(v5631)
  t416 = extract<15:8>(v5631)
  t417 = extract<31:0>(v5878)
  t418 = extract<63:56>(v6554)
  t419 = extract<55:48>(v6554)
  t420 = extract<47:40>(v6554)
  t421 = extract<39:32>(v6554)
  t422 = extract<31:24>(v6554)
  t423 = extract<23:16>(v6554)
  t424 = extract<15:8>(v6554)
  t425 = extract<63:56>(v6647)
  t426 = extract<55:48>(v6647)
  t427 = extract<47:40>(v6647)
  t428 = extract<39:32>(v6647)
  t429 = extract<31:24>(v6647)
  t430 = extract<23:16>(v6647)
  t431 = extract<15:8>(v6647)
  t432 = extract<63:56>(v6690)
  t433 = extract<55:48>(v6690)
  t434 = extract<47:40>(v6690)
  t435 = extract<39:32>(v6690)
  t436 = extract<31:24>(v6690)
  t437 = extract<23:16>(v6690)
  t438 = extract<15:8>(v6690)
  t439 = extract<63:56>(v6777)
  t440 = extract<55:48>(v6777)
  t441 = extract<47:40>(v6777)
  t442 = extract<39:32>(v6777)
  t443 = extract<31:24>(v6777)
  t444 = extract<23:16>(v6777)
  t445 = extract<15:8>(v6777)
  t446 = extract<63:56>(v6890)
  t447 = extract<55:48>(v6890)
  t448 = extract<47:40>(v6890)
  t449 = extract<39:32>(v6890)
  t450 = extract<31:24>(v6890)
  t451 = extract<23:16>(v6890)
  t452 = extract<15:8>(v6890)
  t453 = extract<31:0>(v7019)
  t454 = extract<63:56>(v7425)
  t455 = extract<55:48>(v7425)
  t456 = extract<47:40>(v7425)
  t457 = extract<39:32>(v7425)
  t458 = extract<31:24>(v7425)
  t459 = extract<23:16>(v7425)
  t460 = extract<15:8>(v7425)
  t461 = extract<63:56>(v7644)
  t462 = extract<55:48>(v7644)
  t463 = extract<47:40>(v7644)
  t464 = extract<39:32>(v7644)
  t465 = extract<31:24>(v7644)
  t466 = extract<23:16>(v7644)
  t467 = extract<15:8>(v7644)
  t468 = extract<63:56>(v8078)
  t469 = extract<55:48>(v8078)
  t470 = extract<47:40>(v8078)
  t471 = extract<39:32>(v8078)
  t472 = extract<31:24>(v8078)
  t473 = extract<23:16>(v8078)
  t474 = extract<15:8>(v8078)
  t475 = extract<63:56>(v8326)
  t476 = extract<55:48>(v8326)
  t477 = extract<47:40>(v8326)
  t478 = extract<39:32>(v8326)
  t479 = extract<31:24>(v8326)
  t480 = extract<23:16>(v8326)
  t481 = extract<15:8>(v8326)
  t482 = extract<63:56>(v8810)
  t483 = extract<55:48>(v8810)
  t484 = extract<47:40>(v8810)
  t485 = extract<39:32>(v8810)
  t486 = extract<31:24>(v8810)
  t487 = extract<23:16>(v8810)
  t488 = extract<15:8>(v8810)
  t489 = extract<63:56>(v8823)
  t490 = extract<55:48>(v8823)
  t491 = extract<47:40>(v8823)
  t492 = extract<39:32>(v8823)
  t493 = extract<31:24>(v8823)
  t494 = extract<23:16>(v8823)
  t495 = extract<15:8>(v8823)
  t496 = extract<63:56>(v8836)
  t497 = extract<55:48>(v8836)
  t498 = extract<47:40>(v8836)
  t499 = extract<39:32>(v8836)
  t500 = extract<31:24>(v8836)
  t501 = extract<23:16>(v8836)
  t502 = extract<15:8>(v8836)
  t503 = extract<63:56>(v8849)
  t504 = extract<55:48>(v8849)
  t505 = extract<47:40>(v8849)
  t506 = extract<39:32>(v8849)
  t507 = extract<31:24>(v8849)
  t508 = extract<23:16>(v8849)
  t509 = extract<15:8>(v8849)
  t510 = (v10114 - v10121)
  t511 = extract<31:0>(v10138)
  t512 = ((v10136 == 1) ? 0x1 : 0x0)
  t513 = (v10201 - v10208)
  t514 = ((v10216 == 1) ? 0x1 : 0x0)
  t515 = extract<31:0>(v10284)
  t516 = (v10294 - v10301)
  t517 = ((v10316 == 1) ? 0x1 : 0x0)
  t518 = extract<31:0>(v10318)
  t519 = extract<63:56>(v10428)
  t520 = extract<55:48>(v10428)
  t521 = extract<47:40>(v10428)
  t522 = extract<39:32>(v10428)
  t523 = extract<31:24>(v10428)
  t524 = extract<23:16>(v10428)
  t525 = extract<15:8>(v10428)
  t526 = extract<63:56>(v10451)
  t527 = extract<55:48>(v10451)
  t528 = extract<47:40>(v10451)
  t529 = extract<39:32>(v10451)
  t530 = extract<31:24>(v10451)
  t531 = extract<23:16>(v10451)
  t532 = extract<15:8>(v10451)
  t533 = extract<63:56>(v10470)
  t534 = extract<55:48>(v10470)
  t535 = extract<47:40>(v10470)
  t536 = extract<39:32>(v10470)
  t537 = extract<31:24>(v10470)
  t538 = extract<23:16>(v10470)
  t539 = extract<15:8>(v10470)
  t540 = extract<63:56>(v10510)
  t541 = extract<55:48>(v10510)
  t542 = extract<47:40>(v10510)
  t543 = extract<39:32>(v10510)
  t544 = extract<31:24>(v10510)
  t545 = extract<23:16>(v10510)
  t546 = extract<15:8>(v10510)
  t547 = ((((v10136 == 1) ? 0x1 : 0x0) & ((v10216 == 1) ? 0x1 : 0x0)) & 0x1)
  t548 = zext<?>(v10616)
  t549 = (v10617 & extract<31:0>(v10318))
  t550 = extract<63:56>(v10621)
  t551 = extract<55:48>(v10621)
  t552 = extract<47:40>(v10621)
  t553 = extract<39:32>(v10621)
  t554 = extract<31:24>(v10620)
  t555 = extract<23:16>(v10620)
  t556 = extract<15:8>(v10620)
  t557 = extract<63:56>(v10643)
  t558 = extract<55:48>(v10643)
  t559 = extract<47:40>(v10643)
  t560 = extract<39:32>(v10643)
  t561 = extract<31:24>(v10643)
  t562 = extract<23:16>(v10643)
  t563 = extract<15:8>(v10643)
  t564 = extract<63:56>(v10877)
  t565 = extract<55:48>(v10877)
  t566 = extract<47:40>(v10877)
  t567 = extract<39:32>(v10877)
  t568 = extract<31:24>(v10877)
  t569 = extract<23:16>(v10877)
  t570 = extract<15:8>(v10877)
  t571 = extract<63:56>(v11208)
  t572 = extract<55:48>(v11208)
  t573 = extract<47:40>(v11208)
  t574 = extract<39:32>(v11208)
  t575 = extract<31:24>(v11208)
  t576 = extract<23:16>(v11208)
  t577 = extract<15:8>(v11208)
  t578 = extract<63:56>(v11244)
  t579 = extract<55:48>(v11244)
  t580 = extract<47:40>(v11244)
  t581 = extract<39:32>(v11244)
  t582 = extract<31:24>(v11244)
  t583 = extract<23:16>(v11244)
  t584 = extract<15:8>(v11244)
  t585 = extract<63:56>(v11435)
  t586 = extract<55:48>(v11435)
  t587 = extract<47:40>(v11435)
  t588 = extract<39:32>(v11435)
  t589 = extract<31:24>(v11435)
  t590 = extract<23:16>(v11435)
  t591 = extract<15:8>(v11435)
  t592 = extract<63:56>(v11528)
  t593 = extract<55:48>(v11528)
  t594 = extract<47:40>(v11528)
  t595 = extract<39:32>(v11528)
  t596 = extract<31:24>(v11528)
  t597 = extract<23:16>(v11528)
  t598 = extract<15:8>(v11528)
  t599 = extract<63:56>(v11571)
  t600 = extract<55:48>(v11571)
  t601 = extract<47:40>(v11571)
  t602 = extract<39:32>(v11571)
  t603 = extract<31:24>(v11571)
  t604 = extract<23:16>(v11571)
  t605 = extract<15:8>(v11571)
  t606 = extract<63:56>(v11658)
  t607 = extract<55:48>(v11658)
  t608 = extract<47:40>(v11658)
  t609 = extract<39:32>(v11658)
  t610 = extract<31:24>(v11658)
  t611 = extract<23:16>(v11658)
  t612 = extract<15:8>(v11658)
  t613 = extract<63:56>(v11771)
  t614 = extract<55:48>(v11771)
  t615 = extract<47:40>(v11771)
  t616 = extract<39:32>(v11771)
  t617 = extract<31:24>(v11771)
  t618 = extract<23:16>(v11771)
  t619 = extract<15:8>(v11771)
  t620 = extract<63:56>(v11820)
  t621 = extract<55:48>(v11820)
  t622 = extract<47:40>(v11820)
  t623 = extract<39:32>(v11820)
  t624 = extract<31:24>(v11820)
  t625 = extract<23:16>(v11820)
  t626 = extract<15:8>(v11820)
  t627 = extract<31:0>(v11900)
  t628 = ((((v10316 == 1) ? 0x1 : 0x0) & ((v10216 == 1) ? 0x1 : 0x0)) & 0x1)
  t629 = zext<?>(v11982)
  t630 = (v11986 & v11983)
  t631 = (0x1 | v11989)
  t632 = extract<63:56>(v12090)
  t633 = extract<55:48>(v12090)
  t634 = extract<47:40>(v12090)
  t635 = extract<39:32>(v12090)
  t636 = extract<31:24>(v12090)
  t637 = extract<23:16>(v12090)
  t638 = extract<15:8>(v12090)
  t639 = extract<63:56>(v12100)
  t640 = extract<55:48>(v12100)
  t641 = extract<47:40>(v12100)
  t642 = extract<39:32>(v12100)
  t643 = extract<31:24>(v12100)
  t644 = extract<23:16>(v12100)
  t645 = extract<15:8>(v12100)
  t646 = extract<63:56>(v12281)
  t647 = extract<55:48>(v12281)
  t648 = extract<47:40>(v12281)
  t649 = extract<39:32>(v12281)
  t650 = extract<31:24>(v12281)
  t651 = extract<23:16>(v12281)
  t652 = extract<15:8>(v12281)
  t653 = extract<63:56>(v12310)
  t654 = extract<55:48>(v12310)
  t655 = extract<47:40>(v12310)
  t656 = extract<39:32>(v12310)
  t657 = extract<31:24>(v12310)
  t658 = extract<23:16>(v12310)
  t659 = extract<15:8>(v12310)
  t660 = concat(v12120, v12121, v12122, v12123, v12124, v12125, v12126, v12127, v12109, v12110, v12111, v12112, v12113, v12114, v12115, v12116)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180074b2d: mov rax, qword ptr [r12]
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

    // 0x1808d2986: imul r8, r13
    r8 = v3713;

    // 0x1808d298d: sub rdi, r8
    rdi = t5;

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
    rax = t6;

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

    // 0x1808d2b10: imul rbx, rax
    rbx = v4496;

    // 0x1808d2b14: mov rdx, rsi
    rdx = v4454;

    // 0x1808d2b17: sub rdx, rdi
    rdx = v4508;

    // 0x1808d2b1a: mov r11, rdi
    r11 = v4395;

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

    // 0x1808d2b8f: imul rbx, r15
    rbx = v4572;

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

    // 0x1808d2cc7: add rax, r11
    rax = v5058;

    // 0x1808d2cca: add rax, rcx
    rax = v5071;

    // 0x1808d2ce4: mov r12, qword ptr [rbp - 0x38]
    r12 = v3970;

    // 0x1808d2ce8: imul r11, r12
    r11 = t7;

    // 0x1808d2cf6: mov rax, r11
    rax = v5101;

    // 0x1808d2cf9: xor rax, rsi
    rax = t8;

    // 0x1808d2cfc: imul rax, rsi
    rax = t9;

    // 0x1808d2d00: mov rcx, rax
    rcx = v5116;

    // 0x1808d2d03: shr rcx, 0x3c
    rcx = t10;

    // 0x1808d2d07: mov rdx, rax
    rdx = v5116;

    // 0x1808d2d0a: shr rdx, 0x20
    rdx = t11;

    // 0x1808d2d0e: shr rdx, cl
    rdx = t12;

    // 0x1808d2d11: xor rdx, rax
    rdx = t13;

    // 0x1808d2d1e: mov r8, r11
    r8 = v5101;

    // 0x1808d2d21: xor r8, rdi
    r8 = t14;

    // 0x1808d2d24: imul r8, rdi
    r8 = t15;

    // 0x1808d2d28: mov rcx, r8
    rcx = v5163;

    // 0x1808d2d2b: shr rcx, 0x3c
    rcx = t16;

    // 0x1808d2d2f: mov r9, r8
    r9 = v5163;

    // 0x1808d2d32: shr r9, 0x20
    r9 = t17;

    // 0x1808d2d36: shr r9, cl
    r9 = t18;

    // 0x1808d2d39: imul rdx, rsi
    rdx = t19;

    // 0x1808d2d3d: xor r9, r8
    r9 = t20;

    // 0x1808d2d40: imul r9, rdi
    r9 = t21;

    // 0x1808d2d47: mov r15, qword ptr [rbp - 0x60]
    r15 = v2829;

    // 0x1808d2d59: xor rdx, r9
    rdx = t22;

    // 0x1808d2d6b: sete sil
    rsi = t23;

    // 0x1808d2d6f: mov r8d, esi
    r8 = t24;

    // 0x1808d2d82: mov rsi, r11
    rsi = v5101;

    // 0x1808d2d85: xor rsi, rdx
    rsi = t25;

    // 0x1808d2d88: imul rsi, rdx
    rsi = t26;

    // 0x1808d2d8c: mov rcx, rsi
    rcx = v5282;

    // 0x1808d2d8f: shr rcx, 0x3c
    rcx = t27;

    // 0x1808d2d93: mov rdi, rsi
    rdi = v5282;

    // 0x1808d2d96: shr rdi, 0x20
    rdi = t28;

    // 0x1808d2d9a: shr rdi, cl
    rdi = t29;

    // 0x1808d2d9d: xor rdi, rsi
    rdi = t30;

    // 0x1808d2da0: imul rdi, rdx
    rdi = t31;

    // 0x1808d2da4: xor rdi, r9
    rdi = t32;

    // 0x1808d2db4: sete r13b
    r13 = t33;

    // 0x1808d2dc6: mov rsi, r11
    rsi = v5101;

    // 0x1808d2dc9: xor rsi, rdx
    rsi = t34;

    // 0x1808d2dcc: imul rsi, rdx
    rsi = t35;

    // 0x1808d2dd0: mov rcx, rsi
    rcx = v5356;

    // 0x1808d2dd3: shr rcx, 0x3c
    rcx = t36;

    // 0x1808d2dd7: mov rdi, rsi
    rdi = v5356;

    // 0x1808d2dda: shr rdi, 0x20
    rdi = t37;

    // 0x1808d2dde: shr rdi, cl
    rdi = t38;

    // 0x1808d2de1: xor rdi, rsi
    rdi = t39;

    // 0x1808d2de4: imul rdi, rdx
    rdi = t40;

    // 0x1808d2de8: mov ecx, r8d
    rcx = t24;

    // 0x1808d2deb: and cl, r13b
    rcx = t41;

    // 0x1808d2dee: and cl, r15b
    rcx = t42;

    // 0x1808d2df1: mov r15d, ecx
    r15 = t43;

    // 0x1808d2df4: xor rdi, r9
    rdi = t44;

    // 0x1808d2e07: sete r14b
    r14 = t45;

    // 0x1808d2e1c: mov r10, r11
    r10 = v5101;

    // 0x1808d2e1f: xor r10, rcx
    r10 = t46;

    // 0x1808d2e22: imul r10, rcx
    r10 = t47;

    // 0x1808d2e26: mov rcx, r10
    rcx = v5459;

    // 0x1808d2e29: shr rcx, 0x3c
    rcx = t48;

    // 0x1808d2e2d: mov rsi, r10
    rsi = v5459;

    // 0x1808d2e30: shr rsi, 0x20
    rsi = t49;

    // 0x1808d2e34: shr rsi, cl
    rsi = t50;

    // 0x1808d2e37: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4476;

    // 0x1808d2e3b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4373;

    // 0x1808d2e42: or rdx, r8
    rdx = v5488;

    // 0x1808d2e56: mov rcx, r12
    rcx = v5099;

    // 0x1808d2e59: imul r13, r12
    r13 = t51;

    // 0x1808d2e67: lea rax, [r12 + r13]
    rax = t52;

    // 0x1808d2e6b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3162;

    // 0x1808d2e7a: sub rcx, rax
    rcx = v5512;

    // 0x1808d2e7d: lea rax, [rcx + r12]
    rax = t53;

    // 0x1808d2e81: imul rax, rdx
    rax = v5547;

    // 0x1808d2e8c: sub r12, rax
    r12 = t54;

    // 0x1808d2e8f: add r13, r12
    r13 = t55;

    // 0x1808d2e99: add rcx, r12
    rcx = t56;

    // 0x1808d2ea0: add r12, r11
    r12 = t57;

    // 0x1808d2ea3: xor rsi, r10
    rsi = t58;

    // 0x1808d2eb0: imul rsi, rcx
    rsi = t59;

    // 0x1808d2eb4: xor rsi, r9
    rsi = t60;

    // 0x1808d2ebe: mov rax, rsi
    rax = v5631;

    // 0x1808d2ec1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4518;

    // 0x1808d2ec5: sub rax, rsi
    rax = v5649;

    // 0x1808d2ec8: sub rax, qword ptr [rbp - 0xf8]
    rax = t61;

    // 0x1808d2ecf: sub rax, qword ptr [rbp - 0x30]
    rax = t62;

    // 0x1808d2ed3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5043;

    // 0x1808d2eda: sub rax, rdx
    rax = v5669;

    // 0x1808d2edd: sub rax, rbx
    rax = v5679;

    // 0x1808d2eea: add rcx, rax
    rcx = t63;

    // 0x1808d2eed: add rsi, qword ptr [rbp - 0xc0]
    rsi = v3905;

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
    rsi = t64;

    // 0x1808d2f3d: sub rsi, rcx
    rsi = t65;

    // 0x1808d2f4a: add rsi, r10
    rsi = t66;

    // 0x1808d2f51: add rsi, rcx
    rsi = v5784;

    // 0x1808d2f68: or r14, qword ptr [rbp - 0x68]
    r14 = v4642;

    // 0x1808d2f6c: or r14, qword ptr [rbp - 0x20]
    r14 = v5862;

    // 0x1808d2f7a: imul r15, rdx
    r15 = t67;

    // 0x1808d2f7e: mov rdi, rdx
    rdi = v5793;

    // 0x1808d2f8e: or r14, qword ptr [rbp - 0x48]
    r14 = v5869;

    // 0x1808d2f96: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3957;

    // 0x1808d2f9a: sub rdx, rcx
    rdx = t68;

    // 0x1808d2fa7: add rdx, rax
    rdx = t69;

    // 0x1808d2faa: imul r14, rdx
    r14 = v5923;

    // 0x1808d2fae: mov r11d, r15d
    r11 = t70;

    // 0x1808d2fb1: sub r11, r14
    r11 = t71;

    // 0x1808d2fb4: sub r11, rcx
    r11 = t72;

    // 0x1808d2fb7: add r11, rax
    r11 = t73;

    // 0x1808d2fba: sub rdi, rsi
    rdi = t74;

    // 0x1808d2fbd: add rdi, r10
    rdi = t75;

    // 0x1808d2fc0: mov r10, r8
    r10 = v5490;

    // 0x1808d2fcc: sub rdx, r11
    rdx = v5923;

    // 0x1808d2fd6: add r14, rcx
    r14 = t76;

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

    // 0x1808d3066: imul r9, qword ptr [rbp - 0x58]
    r9 = v6085;

    // 0x1808d306e: sub rax, r10
    rax = v6179;

    // 0x1808d3081: sub r15, rsi
    r15 = t77;

    // 0x1808d3084: sub r15, r10
    r15 = v6213;

    // 0x1808d3087: lea rax, [r10 + r9]
    rax = v6175;

    // 0x1808d308b: sub r15, r9
    r15 = t78;

    // 0x1808d3093: sub rdi, rax
    rdi = t79;

    // 0x1808d3096: sub rdi, rcx
    rdi = v6243;

    // 0x1808d309e: sub r15, rcx
    r15 = v6231;

    // 0x1808d30a1: sub r15, rdi
    r15 = v6263;

    // 0x1808d30ae: add r15, rdx
    r15 = t80;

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
    rsi = t81;

    // 0x1808d312a: sub rsi, rdx
    rsi = t82;

    // 0x1808d312d: mov rdi, rsi
    rdi = v6429;

    // 0x1808d313a: add rsi, rdi
    rsi = t83;

    // 0x1808d313d: mov rax, qword ptr [rbp - 0x20]
    rax = v5893;

    // 0x1808d3141: mov rdi, rax
    rdi = v6449;

    // 0x1808d3144: imul rdi, rsi
    rdi = v6441;

    // 0x1808d3158: sub r8, rdi
    r8 = t84;

    // 0x1808d3165: add r9, r8
    r9 = t85;

    // 0x1808d3168: sub rsi, rdi
    rsi = t86;

    // 0x1808d316e: mov r8, r13
    r8 = v6417;

    // 0x1808d3171: add rdx, rdi
    rdx = t87;

    // 0x1808d3178: sub rsi, r9
    rsi = v6492;

    // 0x1808d317b: add rdx, r9
    rdx = v6510;

    // 0x1808d3188: add rdi, rdx
    rdi = t88;

    // 0x1808d318b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5739;

    // 0x1808d3193: add rdi, rsi
    rdi = v6540;

    // 0x1808d319a: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3447;

    // 0x1808d31a1: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3944;

    // 0x1808d31a8: sub rdi, rsi
    rdi = t89;

    // 0x1808d31ab: imul rax, rdi
    rax = v6577;

    // 0x1808d31af: mov r9, qword ptr [rbp - 0x120]
    r9 = v4011;

    // 0x1808d31b6: sub r9, rsi
    r9 = t90;

    // 0x1808d31b9: add rsi, rax
    rsi = t91;

    // 0x1808d31bc: sub r9, rax
    r9 = t92;

    // 0x1808d31bf: sub rdi, rax
    rdi = t93;

    // 0x1808d31c6: add rsi, r9
    rsi = v6599;

    // 0x1808d31c9: sub rdi, r9
    rdi = v6615;

    // 0x1808d31d0: add rdi, rsi
    rdi = v6627;

    // 0x1808d31d7: add r14, r11
    r14 = v6015;

    // 0x1808d31e4: add rdx, r14
    rdx = t94;

    // 0x1808d31e7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5996;

    // 0x1808d31ef: add rdx, rsi
    rdx = v6676;

    // 0x1808d3203: add rsi, qword ptr [rbp - 0x170]
    rsi = t95;

    // 0x1808d3225: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5492;

    // 0x1808d322c: mov r10, qword ptr [rbp - 0x78]
    r10 = v3162;

    // 0x1808d3230: or rdx, r10
    rdx = v6735;

    // 0x1808d3233: mov r14, qword ptr [rbp - 0x68]
    r14 = v4642;

    // 0x1808d323a: mov r11, qword ptr [rbp - 0x28]
    r11 = v6327;

    // 0x1808d323e: or rdx, r11
    rdx = v6748;

    // 0x1808d3241: mov r13, qword ptr [rbp - 0x48]
    r13 = v5025;

    // 0x1808d3245: or rdx, r13
    rdx = v6757;

    // 0x1808d3248: imul rsi, rdx
    rsi = v6711;

    // 0x1808d324c: add rdi, rsi
    rdi = t96;

    // 0x1808d3256: mov rax, qword ptr [rbp - 0xd0]
    rax = v5572;

    // 0x1808d325d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5524;

    // 0x1808d3264: sub rax, r9
    rax = v6796;

    // 0x1808d3267: imul rax, r14
    rax = v6800;

    // 0x1808d326b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5591;

    // 0x1808d326f: sub rsi, rax
    rsi = t97;

    // 0x1808d3276: sub r12, r9
    r12 = v5610;

    // 0x1808d3279: sub r12, rax
    r12 = t98;

    // 0x1808d327c: sub r12, rsi
    r12 = v6834;

    // 0x1808d3283: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5549;

    // 0x1808d328a: add rdi, r9
    rdi = v6854;

    // 0x1808d328d: add rdi, rax
    rdi = t99;

    // 0x1808d3290: add rdi, rsi
    rdi = v6864;

    // 0x1808d329d: add rax, rdi
    rax = t100;

    // 0x1808d32a0: add rax, r12
    rax = v6882;

    // 0x1808d32c9: imul rsi, rdx
    rsi = v6917;

    // 0x1808d32f1: mov rax, qword ptr [rbp - 0x140]
    rax = v3996;

    // 0x1808d3305: mov r9, qword ptr [rbp - 0x148]
    r9 = v3983;

    // 0x1808d331f: mov ebx, dword ptr [rbp - 0x84]
    rbx = t101;

    // 0x1808d3325: and bl, byte ptr [rbp - 1]
    rbx = t102;

    // 0x1808d3328: mov rax, qword ptr [rbp - 0x60]
    rax = v2829;

    // 0x1808d332c: and bl, al
    rbx = t103;

    // 0x1808d332e: mov r12d, ebx
    r12 = t104;

    // 0x1808d3331: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3330;

    // 0x1808d334d: mov r11, qword ptr [rbp - 0x138]
    r11 = v4088;

    // 0x1808d3378: mov r12d, dword ptr [rbp - 0x88]
    r12 = t105;

    // 0x1808d3399: mov r8, r11
    r8 = v7067;

    // 0x1808d33a8: mov rax, r8
    rax = v7161;

    // 0x1808d33ab: mul rdx
    rax = v6991;

    // 0x1808d33ae: imul r9, r8
    r9 = v6999;

    // 0x1808d33b2: add rdx, r9
    rdx = v7175;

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

    // 0x1808d3445: imul rdx, r14
    rdx = v7340;

    // 0x1808d3449: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3905;

    // 0x1808d3450: add rax, rdi
    rax = v7352;

    // 0x1808d3474: mov r11, r9
    r11 = v7282;

    // 0x1808d3477: add rsi, rdx
    rsi = v7382;

    // 0x1808d348e: add rax, qword ptr [rbp - 0xf0]
    rax = t106;

    // 0x1808d34b4: lea rax, [rsi + rdx]
    rax = v7450;

    // 0x1808d34c0: sub rsi, rax
    rsi = v7446;

    // 0x1808d34cd: add rdi, rsi
    rdi = v7466;

    // 0x1808d34d0: imul rdi, qword ptr [rbp - 0x58]
    rdi = v7468;

    // 0x1808d34e5: imul r8, r14
    r8 = v7490;

    // 0x1808d34ec: mov r10, r8
    r10 = v7498;

    // 0x1808d3500: sub rsi, r8
    rsi = v7502;

    // 0x1808d350b: sub rsi, rdx
    rsi = v7526;

    // 0x1808d351f: add rax, qword ptr [rbp - 0x180]
    rax = v3251;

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

    // 0x1808d2529: mov rbp, rsp
    rbp = v7649;

    // 0x1808d2533: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1808d253b: mov r14, qword ptr [r12 + 0x170]
    r14 = v7295;

    // 0x1808d2543: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7396;

    // 0x1808d256e: mov r15, rcx
    r15 = v7708;

    // 0x1808d2586: mov rsi, r13
    rsi = v7671;

    // 0x1808d25a9: mov r8, rax
    r8 = v7762;

    // 0x1808d25ac: xor r8, rsi
    r8 = v7764;

    // 0x1808d25b3: mov rcx, r8
    rcx = v7775;

    // 0x1808d25ba: mov rdi, r8
    rdi = v7775;

    // 0x1808d25ce: mov r10, rax
    r10 = v7762;

    // 0x1808d25d1: xor r10, r9
    r10 = v7804;

    // 0x1808d25d8: mov rcx, r10
    rcx = v7815;

    // 0x1808d25df: mov r11, r10
    r11 = v7815;

    // 0x1808d2611: mov r9, rax
    r9 = v7762;

    // 0x1808d2614: xor r9, rsi
    r9 = v7882;

    // 0x1808d261b: mov rcx, r9
    rcx = v7893;

    // 0x1808d2622: mov r10, r9
    r10 = v7893;

    // 0x1808d262f: imul rdx, r15
    rdx = v7754;

    // 0x1808d265a: mov r9, rax
    r9 = v7762;

    // 0x1808d265d: xor r9, r8
    r9 = v7969;

    // 0x1808d2664: mov rcx, r9
    rcx = v7980;

    // 0x1808d266b: mov r10, r9
    r10 = v7980;

    // 0x1808d2696: mov r8, rcx
    r8 = v8041;

    // 0x1808d26b2: add rcx, qword ptr [r12 + 0xa0]
    rcx = t107;

    // 0x1808d26e8: mov rcx, r8
    rcx = v8048;

    // 0x1808d26ef: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1808d26f4: mov r13, r12
    r13 = v7634;

    // 0x1808d273d: mov r8, rax
    r8 = v7762;

    // 0x1808d2740: xor r8, rsi
    r8 = v8222;

    // 0x1808d2747: mov rcx, r8
    rcx = v8233;

    // 0x1808d274e: mov r10, r8
    r10 = v8233;

    // 0x1808d2755: shr r10, cl
    r10 = v8248;

    // 0x1808d2769: mov r9, rax
    r9 = v7762;

    // 0x1808d276c: mov rsi, rax
    rsi = v7762;

    // 0x1808d276f: xor r9, r8
    r9 = v8273;

    // 0x1808d2776: mov rcx, r9
    rcx = v8286;

    // 0x1808d277d: mov r12, r9
    r12 = v8286;

    // 0x1808d278e: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x1808d279c: mov r9, rax
    r9 = v8326;

    // 0x1808d27a3: sub r9, rcx
    r9 = t108;

    // 0x1808d27ad: sub r8, rax
    r8 = t109;

    // 0x1808d27d8: mov r11, rsi
    r11 = v8277;

    // 0x1808d27db: xor r11, r10
    r11 = v8396;

    // 0x1808d27e2: mov rcx, r11
    rcx = v8407;

    // 0x1808d27e9: mov rbx, r11
    rbx = v8407;

    // 0x1808d2822: mov r11, rsi
    r11 = v8277;

    // 0x1808d2829: xor r11, rax
    r11 = v8480;

    // 0x1808d2830: mov rcx, r11
    rcx = v8502;

    // 0x1808d2837: mov rbx, r11
    rbx = v8502;

    // 0x1808d2873: imul r8, r15
    r8 = v8353;

    // 0x1808d2877: add r8, r9
    r8 = t110;

    // 0x1808d2884: mov r9, rsi
    r9 = v8277;

    // 0x1808d2887: xor r9, r10
    r9 = v8600;

    // 0x1808d288e: mov rcx, r9
    rcx = v8611;

    // 0x1808d2895: mov r11, r9
    r11 = v8611;

    // 0x1808d28a2: mov rax, r11
    rax = v8640;

    // 0x1808d28af: mov rbx, r14
    rbx = v7673;

    // 0x1808d28b2: xor rbx, r11
    rbx = v8649;

    // 0x1808d28b9: mov rcx, rbx
    rcx = v8660;

    // 0x1808d28c0: mov r9, rbx
    r9 = v8660;

    // 0x1808d28e9: mov r11, r14
    r11 = v7673;

    // 0x1808d28ec: xor r11, rdi
    r11 = v8722;

    // 0x1808d28f3: mov rcx, r11
    rcx = v8733;

    // 0x1808d28fa: mov r10, r11
    r10 = v8733;

    // 0x1808d2912: mov rcx, qword ptr [r13]
    rcx = v6363;

    // 0x1808d291d: mov rcx, qword ptr [r13 + 8]
    rcx = v6349;

    // 0x1808d2928: mov rcx, qword ptr [r13 + 0x38]
    rcx = v6554;

    // 0x1808d2933: mov rcx, qword ptr [r13 + 0x78]
    rcx = v6647;

    // 0x1808d293e: mov rcx, qword ptr [r13 + 0x80]
    rcx = v6690;

    // 0x1808d2949: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v6890;

    // 0x1808d2954: mov rcx, qword ptr [r13 + 0x158]
    rcx = v7215;

    // 0x1808d2962: mov rcx, qword ptr [r13 + 0x150]
    rcx = v7205;

    // 0x1808d297f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v8209;

    // 0x1808d2986: imul r8, r13
    r8 = v8592;

    // 0x1808d298d: sub rdi, r8
    rdi = t111;

    // 0x1808d2990: imul rdi, qword ptr [rbp - 0x60]
    rdi = v8917;

    // 0x1808d29ce: mov r11, r14
    r11 = v7673;

    // 0x1808d29d1: xor r11, r10
    r11 = v8980;

    // 0x1808d29d8: mov rcx, r11
    rcx = v8991;

    // 0x1808d29df: mov rbx, r11
    rbx = v8991;

    // 0x1808d2a10: mov r11, r14
    r11 = v7673;

    // 0x1808d2a13: mov rax, r14
    rax = v7673;

    // 0x1808d2a1d: xor r11, r10
    r11 = v9054;

    // 0x1808d2a24: mov rcx, r11
    rcx = v9078;

    // 0x1808d2a2b: mov r14, r11
    r14 = v9078;

    // 0x1808d2a6a: mov r11, rax
    r11 = v9058;

    // 0x1808d2a6d: xor r11, rsi
    r11 = v9162;

    // 0x1808d2a74: mov rcx, r11
    rcx = v9173;

    // 0x1808d2a7b: mov r14, r11
    r14 = v9173;

    // 0x1808d2a89: add rax, r8
    rax = t112;

    // 0x1808d2a9a: sub r14, rdx
    r14 = v9225;

    // 0x1808d2abb: add rdi, rdx
    rdi = v8939;

    // 0x1808d2ac8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8277;

    // 0x1808d2acc: xor rdx, rax
    rdx = v9282;

    // 0x1808d2ad3: mov rcx, rdx
    rcx = v9293;

    // 0x1808d2ada: mov rsi, rdx
    rsi = v9293;

    // 0x1808d2af5: mov r14, qword ptr [rbp - 0x40]
    r14 = v7675;

    // 0x1808d2b0d: sub rbx, rdi
    rbx = v9373;

    // 0x1808d2b10: imul rbx, rax
    rbx = v9375;

    // 0x1808d2b14: mov rdx, rsi
    rdx = v9333;

    // 0x1808d2b17: sub rdx, rdi
    rdx = v9387;

    // 0x1808d2b1a: mov r11, rdi
    r11 = v9274;

    // 0x1808d2b20: mov r12, rbx
    r12 = v9383;

    // 0x1808d2b2d: mov rdi, r8
    rdi = v9212;

    // 0x1808d2b30: xor rdi, rsi
    rdi = v9409;

    // 0x1808d2b37: mov rcx, rdi
    rcx = v9420;

    // 0x1808d2b3e: mov rax, rdi
    rax = v9420;

    // 0x1808d2b66: mov rsi, r8
    rsi = v9212;

    // 0x1808d2b69: xor rsi, rdx
    rsi = v9470;

    // 0x1808d2b70: mov rcx, rsi
    rcx = v9481;

    // 0x1808d2b77: mov rdi, rsi
    rdi = v9481;

    // 0x1808d2b8f: imul rbx, r15
    rbx = v9451;

    // 0x1808d2bbb: mov rsi, r8
    rsi = v9212;

    // 0x1808d2bbe: xor rsi, rdx
    rsi = v9578;

    // 0x1808d2bc5: mov rcx, rsi
    rcx = v9589;

    // 0x1808d2bcc: mov rdi, rsi
    rdi = v9589;

    // 0x1808d2bd3: shr rdi, cl
    rdi = v9604;

    // 0x1808d2c05: mov rsi, r8
    rsi = v9212;

    // 0x1808d2c0f: xor rsi, rdx
    rsi = v9664;

    // 0x1808d2c16: mov rcx, rsi
    rcx = v9686;

    // 0x1808d2c1d: mov rdi, rsi
    rdi = v9686;

    // 0x1808d2c60: mov rdi, r8
    rdi = v9212;

    // 0x1808d2c63: xor rdi, rsi
    rdi = v9777;

    // 0x1808d2c6a: mov rcx, rdi
    rcx = v9788;

    // 0x1808d2c71: mov r8, rdi
    r8 = v9788;

    // 0x1808d2c89: sub r8, r11
    r8 = v9828;

    // 0x1808d2cc7: add rax, r11
    rax = v9937;

    // 0x1808d2cca: add rax, rcx
    rax = v9950;

    // 0x1808d2ce4: mov r12, qword ptr [rbp - 0x38]
    r12 = v8849;

    // 0x1808d2ce8: imul r11, r12
    r11 = t113;

    // 0x1808d2cf6: mov rax, r11
    rax = v9980;

    // 0x1808d2cf9: xor rax, rsi
    rax = t114;

    // 0x1808d2cfc: imul rax, rsi
    rax = t115;

    // 0x1808d2d00: mov rcx, rax
    rcx = v9995;

    // 0x1808d2d03: shr rcx, 0x3c
    rcx = t116;

    // 0x1808d2d07: mov rdx, rax
    rdx = v9995;

    // 0x1808d2d0a: shr rdx, 0x20
    rdx = t117;

    // 0x1808d2d0e: shr rdx, cl
    rdx = t118;

    // 0x1808d2d11: xor rdx, rax
    rdx = t119;

    // 0x1808d2d1e: mov r8, r11
    r8 = v9980;

    // 0x1808d2d21: xor r8, rdi
    r8 = t120;

    // 0x1808d2d24: imul r8, rdi
    r8 = t121;

    // 0x1808d2d28: mov rcx, r8
    rcx = v10042;

    // 0x1808d2d2b: shr rcx, 0x3c
    rcx = t122;

    // 0x1808d2d2f: mov r9, r8
    r9 = v10042;

    // 0x1808d2d32: shr r9, 0x20
    r9 = t123;

    // 0x1808d2d36: shr r9, cl
    r9 = t124;

    // 0x1808d2d39: imul rdx, rsi
    rdx = t125;

    // 0x1808d2d3d: xor r9, r8
    r9 = t126;

    // 0x1808d2d40: imul r9, rdi
    r9 = t127;

    // 0x1808d2d47: mov r15, qword ptr [rbp - 0x60]
    r15 = v7708;

    // 0x1808d2d55: imul rbx, rcx
    rbx = v9968;

    // 0x1808d2d59: xor rdx, r9
    rdx = t128;

    // 0x1808d2d6b: sete sil
    rsi = t129;

    // 0x1808d2d6f: mov r8d, esi
    r8 = t130;

    // 0x1808d2d82: mov rsi, r11
    rsi = v9980;

    // 0x1808d2d85: xor rsi, rdx
    rsi = t131;

    // 0x1808d2d88: imul rsi, rdx
    rsi = t132;

    // 0x1808d2d8c: mov rcx, rsi
    rcx = v10161;

    // 0x1808d2d8f: shr rcx, 0x3c
    rcx = t133;

    // 0x1808d2d93: mov rdi, rsi
    rdi = v10161;

    // 0x1808d2d96: shr rdi, 0x20
    rdi = t134;

    // 0x1808d2d9a: shr rdi, cl
    rdi = t135;

    // 0x1808d2d9d: xor rdi, rsi
    rdi = t136;

    // 0x1808d2da0: imul rdi, rdx
    rdi = t137;

    // 0x1808d2da4: xor rdi, r9
    rdi = t138;

    // 0x1808d2db4: sete r13b
    r13 = t139;

    // 0x1808d2dc6: mov rsi, r11
    rsi = v9980;

    // 0x1808d2dc9: xor rsi, rdx
    rsi = t140;

    // 0x1808d2dcc: imul rsi, rdx
    rsi = t141;

    // 0x1808d2dd0: mov rcx, rsi
    rcx = v10235;

    // 0x1808d2dd3: shr rcx, 0x3c
    rcx = t142;

    // 0x1808d2dd7: mov rdi, rsi
    rdi = v10235;

    // 0x1808d2dda: shr rdi, 0x20
    rdi = t143;

    // 0x1808d2dde: shr rdi, cl
    rdi = t144;

    // 0x1808d2de1: xor rdi, rsi
    rdi = t145;

    // 0x1808d2de4: imul rdi, rdx
    rdi = t146;

    // 0x1808d2de8: mov ecx, r8d
    rcx = t130;

    // 0x1808d2deb: and cl, r13b
    rcx = t147;

    // 0x1808d2dee: and cl, r15b
    rcx = t148;

    // 0x1808d2df1: mov r15d, ecx
    r15 = t149;

    // 0x1808d2df4: xor rdi, r9
    rdi = t150;

    // 0x1808d2e07: sete r14b
    r14 = t151;

    // 0x1808d2e1c: mov r10, r11
    r10 = v9980;

    // 0x1808d2e1f: xor r10, rcx
    r10 = t152;

    // 0x1808d2e22: imul r10, rcx
    r10 = t153;

    // 0x1808d2e26: mov rcx, r10
    rcx = v10338;

    // 0x1808d2e29: shr rcx, 0x3c
    rcx = t154;

    // 0x1808d2e2d: mov rsi, r10
    rsi = v10338;

    // 0x1808d2e30: shr rsi, 0x20
    rsi = t155;

    // 0x1808d2e34: shr rsi, cl
    rsi = t156;

    // 0x1808d2e37: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9355;

    // 0x1808d2e3b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9252;

    // 0x1808d2e42: or rdx, r8
    rdx = v10367;

    // 0x1808d2e56: mov rcx, r12
    rcx = v9978;

    // 0x1808d2e59: imul r13, r12
    r13 = t157;

    // 0x1808d2e67: lea rax, [r12 + r13]
    rax = t158;

    // 0x1808d2e6b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8041;

    // 0x1808d2e7a: sub rcx, rax
    rcx = v10391;

    // 0x1808d2e7d: lea rax, [rcx + r12]
    rax = t159;

    // 0x1808d2e81: imul rax, rdx
    rax = v10426;

    // 0x1808d2e8c: sub r12, rax
    r12 = t160;

    // 0x1808d2e8f: add r13, r12
    r13 = t161;

    // 0x1808d2e99: add rcx, r12
    rcx = t162;

    // 0x1808d2ea0: add r12, r11
    r12 = t163;

    // 0x1808d2ea3: xor rsi, r10
    rsi = t164;

    // 0x1808d2eb0: imul rsi, rcx
    rsi = t165;

    // 0x1808d2eb4: xor rsi, r9
    rsi = t166;

    // 0x1808d2ebe: mov rax, rsi
    rax = v10510;

    // 0x1808d2ec1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9397;

    // 0x1808d2ec5: sub rax, rsi
    rax = v10528;

    // 0x1808d2ec8: sub rax, qword ptr [rbp - 0xf8]
    rax = t167;

    // 0x1808d2ecf: sub rax, qword ptr [rbp - 0x30]
    rax = t168;

    // 0x1808d2ed3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9922;

    // 0x1808d2eda: sub rax, rdx
    rax = v10548;

    // 0x1808d2edd: sub rax, rbx
    rax = t169;

    // 0x1808d2eea: add rcx, rax
    rcx = t170;

    // 0x1808d2eed: add rsi, qword ptr [rbp - 0xc0]
    rsi = v8784;

    // 0x1808d2ef8: add rsi, rdx
    rsi = v10592;

    // 0x1808d2efe: movzx eax, r15b
    rax = t171;

    // 0x1808d2f02: and eax, r14d
    rax = t172;

    // 0x1808d2f09: imul rcx, rax
    rcx = t173;

    // 0x1808d2f0d: add rsi, rcx
    rsi = t174;

    // 0x1808d2f1e: mov rax, qword ptr [rbp - 0x40]
    rax = v7675;

    // 0x1808d2f2f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8797;

    // 0x1808d2f36: mov rsi, rdx
    rsi = v10675;

    // 0x1808d2f51: add rsi, rcx
    rsi = v10666;

    // 0x1808d2f68: or r14, qword ptr [rbp - 0x68]
    r14 = v9521;

    // 0x1808d2f6c: or r14, qword ptr [rbp - 0x20]
    r14 = v10744;

    // 0x1808d2f7e: mov rdi, rdx
    rdi = v10675;

    // 0x1808d2f8e: or r14, qword ptr [rbp - 0x48]
    r14 = v10751;

    // 0x1808d2f96: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8836;

    // 0x1808d2f9a: sub rdx, rcx
    rdx = t175;

    // 0x1808d2fa7: add rdx, rax
    rdx = t176;

    // 0x1808d2faa: imul r14, rdx
    r14 = v10805;

    // 0x1808d2fb1: sub r11, r14
    r11 = t177;

    // 0x1808d2fb4: sub r11, rcx
    r11 = t178;

    // 0x1808d2fb7: add r11, rax
    r11 = t179;

    // 0x1808d2fc0: mov r10, r8
    r10 = v10369;

    // 0x1808d2fc7: imul r11, qword ptr [rbp - 0x50]
    r11 = v10835;

    // 0x1808d2fcc: sub rdx, r11
    rdx = t180;

    // 0x1808d2fcf: sub rdx, r14
    rdx = t181;

    // 0x1808d2fd6: add r14, rcx
    r14 = t182;

    // 0x1808d2fd9: mov r8, rcx
    r8 = v10768;

    // 0x1808d2fdf: sub r8, r10
    r8 = v10906;

    // 0x1808d2fec: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8277;

    // 0x1808d2ff0: mov rdx, rbx
    rdx = v10924;

    // 0x1808d2ff3: xor rdx, r13
    rdx = v10922;

    // 0x1808d2ffa: mov rcx, rdx
    rcx = v10935;

    // 0x1808d3001: mov rax, rdx
    rax = v10935;

    // 0x1808d3029: xor rbx, rdx
    rbx = v10985;

    // 0x1808d3030: mov rcx, rbx
    rcx = v10994;

    // 0x1808d3037: mov r8, rbx
    r8 = v10994;

    // 0x1808d3066: imul r9, qword ptr [rbp - 0x58]
    r9 = v10966;

    // 0x1808d306e: sub rax, r10
    rax = v11060;

    // 0x1808d3084: sub r15, r10
    r15 = v11094;

    // 0x1808d3087: lea rax, [r10 + r9]
    rax = v11056;

    // 0x1808d308e: imul rcx, qword ptr [rbp - 0x68]
    rcx = v11086;

    // 0x1808d30a1: sub r15, rdi
    r15 = v11144;

    // 0x1808d30b7: add rsi, rdi
    rsi = v11178;

    // 0x1808d30c7: mov rax, qword ptr [rbp - 0x10]
    rax = v10621;

    // 0x1808d30cb: mov r10, qword ptr [rbp - 0x50]
    r10 = v10097;

    // 0x1808d30cf: or rax, r10
    rax = t183;

    // 0x1808d30da: add rdx, r15
    rdx = v11226;

    // 0x1808d30e7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10643;

    // 0x1808d30eb: lea rsi, [rax + rcx]
    rsi = t184;

    // 0x1808d30ef: add rsi, 0x5867
    rsi = t185;

    // 0x1808d30fa: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8138;

    // 0x1808d3112: mov r15, qword ptr [rbp - 0x40]
    r15 = v7675;

    // 0x1808d3119: mov r13, qword ptr [rbp - 0x168]
    r13 = v7671;

    // 0x1808d3120: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8810;

    // 0x1808d3127: sub rsi, r13
    rsi = t186;

    // 0x1808d312a: sub rsi, rdx
    rsi = t187;

    // 0x1808d312d: mov rdi, rsi
    rdi = v11310;

    // 0x1808d313a: add rsi, rdi
    rsi = t188;

    // 0x1808d313d: mov rax, qword ptr [rbp - 0x20]
    rax = v10775;

    // 0x1808d3141: mov rdi, rax
    rdi = v11330;

    // 0x1808d3144: imul rdi, rsi
    rdi = v11322;

    // 0x1808d3158: sub r8, rdi
    r8 = t189;

    // 0x1808d3165: add r9, r8
    r9 = t190;

    // 0x1808d3168: sub rsi, rdi
    rsi = t191;

    // 0x1808d316e: mov r8, r13
    r8 = v11298;

    // 0x1808d3171: add rdx, rdi
    rdx = t192;

    // 0x1808d3174: imul r9, r10
    r9 = v11365;

    // 0x1808d3178: sub rsi, r9
    rsi = t193;

    // 0x1808d317b: add rdx, r9
    rdx = t194;

    // 0x1808d3188: add rdi, rdx
    rdi = t195;

    // 0x1808d318b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10621;

    // 0x1808d318f: imul rsi, rbx
    rsi = t196;

    // 0x1808d3193: add rdi, rsi
    rdi = t197;

    // 0x1808d319a: mov rsi, qword ptr [rbp - 0x158]
    rsi = v8326;

    // 0x1808d31a1: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8823;

    // 0x1808d31a8: sub rdi, rsi
    rdi = t198;

    // 0x1808d31ab: imul rax, rdi
    rax = v11458;

    // 0x1808d31af: mov r9, qword ptr [rbp - 0x120]
    r9 = v8890;

    // 0x1808d31b6: sub r9, rsi
    r9 = t199;

    // 0x1808d31b9: add rsi, rax
    rsi = t200;

    // 0x1808d31bc: sub r9, rax
    r9 = t201;

    // 0x1808d31bf: sub rdi, rax
    rdi = t202;

    // 0x1808d31c2: imul r9, r10
    r9 = v11488;

    // 0x1808d31c6: add rsi, r9
    rsi = t203;

    // 0x1808d31c9: sub rdi, r9
    rdi = t204;

    // 0x1808d31cc: imul rdi, rbx
    rdi = t205;

    // 0x1808d31d0: add rdi, rsi
    rdi = t206;

    // 0x1808d31d7: add r14, r11
    r14 = t207;

    // 0x1808d31e4: add rdx, r14
    rdx = t208;

    // 0x1808d31e7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10877;

    // 0x1808d31eb: imul rsi, rbx
    rsi = t209;

    // 0x1808d31ef: add rdx, rsi
    rdx = t210;

    // 0x1808d3203: add rsi, qword ptr [rbp - 0x170]
    rsi = t211;

    // 0x1808d3225: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10371;

    // 0x1808d322c: mov r10, qword ptr [rbp - 0x78]
    r10 = v8041;

    // 0x1808d3230: or rdx, r10
    rdx = v11616;

    // 0x1808d3233: mov r14, qword ptr [rbp - 0x68]
    r14 = v9521;

    // 0x1808d323a: mov r11, qword ptr [rbp - 0x28]
    r11 = v11208;

    // 0x1808d323e: or rdx, r11
    rdx = t212;

    // 0x1808d3241: mov r13, qword ptr [rbp - 0x48]
    r13 = v9904;

    // 0x1808d3245: or rdx, r13
    rdx = v11638;

    // 0x1808d3248: imul rsi, rdx
    rsi = t213;

    // 0x1808d324c: add rdi, rsi
    rdi = t214;

    // 0x1808d3256: mov rax, qword ptr [rbp - 0xd0]
    rax = v10451;

    // 0x1808d325d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10403;

    // 0x1808d3264: sub rax, r9
    rax = v11677;

    // 0x1808d3267: imul rax, r14
    rax = v11681;

    // 0x1808d326b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10470;

    // 0x1808d326f: sub rsi, rax
    rsi = t215;

    // 0x1808d3276: sub r12, r9
    r12 = v10489;

    // 0x1808d3279: sub r12, rax
    r12 = t216;

    // 0x1808d327c: sub r12, rsi
    r12 = v11715;

    // 0x1808d327f: imul r12, r11
    r12 = t217;

    // 0x1808d3283: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10428;

    // 0x1808d328a: add rdi, r9
    rdi = v11735;

    // 0x1808d328d: add rdi, rax
    rdi = t218;

    // 0x1808d3290: add rdi, rsi
    rdi = v11745;

    // 0x1808d329d: add rax, rdi
    rax = t219;

    // 0x1808d32a0: add rax, r12
    rax = t220;

    // 0x1808d32c9: imul rsi, rdx
    rsi = t221;

    // 0x1808d32da: add rdx, rsi
    rdx = t222;

    // 0x1808d32f1: mov rax, qword ptr [rbp - 0x140]
    rax = v8875;

    // 0x1808d3305: mov r9, qword ptr [rbp - 0x148]
    r9 = v8862;

    // 0x1808d331f: mov ebx, dword ptr [rbp - 0x84]
    rbx = t223;

    // 0x1808d3325: and bl, byte ptr [rbp - 1]
    rbx = t224;

    // 0x1808d3328: mov rax, qword ptr [rbp - 0x60]
    rax = v7708;

    // 0x1808d332c: and bl, al
    rbx = t225;

    // 0x1808d332e: mov r12d, ebx
    r12 = t226;

    // 0x1808d3331: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8209;

    // 0x1808d334d: mov r11, qword ptr [rbp - 0x138]
    r11 = v8967;

    // 0x1808d3374: movzx eax, r12b
    rax = t227;

    // 0x1808d3378: mov r12d, dword ptr [rbp - 0x88]
    r12 = t228;

    // 0x1808d337f: and r12d, eax
    r12 = t229;

    // 0x1808d3399: mov r8, r11
    r8 = v11948;

    // 0x1808d33a2: or r8d, r12d
    r8 = t230;

    // 0x1808d33a5: or r8d, r15d
    r8 = t230;

    // 0x1808d33a8: mov rax, r8
    rax = v12046;

    // 0x1808d33ab: mul rdx
    rax = t231;
    rdx = t232;

    // 0x1808d33ae: imul r9, r8
    r9 = t233;

    // 0x1808d33b2: add rdx, r9
    rdx = t234;

    // 0x1808d33b5: add rax, rsi
    rax = t235;

    // 0x1808d33b8: adc rdx, rdi
    rdx = t236;

    // 0x1808d33c5: add rsi, rax
    rsi = t237;

    // 0x1808d33d2: adc rax, rdx
    rax = t238;

    // 0x1808d33e3: mov rax, qword ptr [rbp - 0x30]
    rax = v10722;

    // 0x1808d33f0: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7673;

    // 0x1808d33f7: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9212;

    // 0x1808d33fe: sub rdx, rsi
    rdx = v12148;

    // 0x1808d3404: mov r9, qword ptr [rbp - 0x10]
    r9 = v10621;

    // 0x1808d3408: or eax, r9d
    rax = t172;

    // 0x1808d340f: add rax, rsi
    rax = v12150;

    // 0x1808d342e: mov rsi, qword ptr [rbp - 0x130]
    rsi = v9333;

    // 0x1808d3435: sub rsi, rax
    rsi = v12213;

    // 0x1808d3445: imul rdx, r14
    rdx = v12225;

    // 0x1808d3449: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8784;

    // 0x1808d3450: add rax, rdi
    rax = v12237;

    // 0x1808d3470: imul rdx, r9
    rdx = t239;

    // 0x1808d3474: mov r11, r9
    r11 = v12167;

    // 0x1808d3477: add rsi, rdx
    rsi = t240;

    // 0x1808d348e: add rax, qword ptr [rbp - 0xf0]
    rax = t241;

    // 0x1808d34b4: lea rax, [rsi + rdx]
    rax = v12335;

    // 0x1808d34c0: sub rsi, rax
    rsi = v12331;

    // 0x1808d34cd: add rdi, rsi
    rdi = v12351;

    // 0x1808d34d0: imul rdi, qword ptr [rbp - 0x58]
    rdi = v12353;

    // 0x1808d34e5: imul r8, r14
    r8 = v12375;

    // 0x1808d34ec: mov r10, r8
    r10 = v12383;

    // 0x1808d3500: sub rsi, r8
    rsi = v12387;

    // 0x1808d3506: imul rdx, qword ptr [rbp - 0x50]
    rdx = v12419;

    // 0x1808d351b: imul r9, r11
    r9 = t242;

    // 0x1808d351f: add rax, qword ptr [rbp - 0x180]
    rax = v8130;

    // 0x1808d352c: add rax, r8
    rax = v12469;

    // 0x1808d3532: add rax, r9
    rax = t243;

    // 0x1808d353f: add rdx, rax
    rdx = t244;

    // 0x1808d3542: add rdx, qword ptr [rbp - 0x18]
    rdx = t245;

    // 0x1808d3546: mov r12, rcx
    r12 = v11263;

    // 0x1808d3550: pop rbp
    rbp = v7644;

    // 0x1803e884b: mov rsp, r12
    rsp = v12519;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11230;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11435;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11528;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11571;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11658;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11771;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11820;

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
    zmm6 = t246;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12180;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e885b: call qword ptr [rax + 0x38]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee7f = t254;
    *(uint8_t*)0x7fff001fee7e = t255;
    *(uint8_t*)0x7fff001fee7d = t256;
    *(uint8_t*)0x7fff001fee7c = t257;
    *(uint8_t*)0x7fff001fee7b = t258;
    *(uint8_t*)0x7fff001fee7a = t259;
    *(uint8_t*)0x7fff001fee79 = t260;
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
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001feebf = t268;
    *(uint8_t*)0x7fff001feebe = t269;
    *(uint8_t*)0x7fff001feebd = t270;
    *(uint8_t*)0x7fff001feebc = t271;
    *(uint8_t*)0x7fff001feebb = t272;
    *(uint8_t*)0x7fff001feeba = t273;
    *(uint8_t*)0x7fff001feeb9 = t274;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t275;
    *(uint8_t*)0x7fff001feec6 = t276;
    *(uint8_t*)0x7fff001feec5 = t277;
    *(uint8_t*)0x7fff001feec4 = t278;
    *(uint8_t*)0x7fff001feec3 = t279;
    *(uint8_t*)0x7fff001feec2 = t280;
    *(uint8_t*)0x7fff001feec1 = t281;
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
    *(uint8_t*)0x7fff001feee7 = t282;
    *(uint8_t*)0x7fff001feee6 = t283;
    *(uint8_t*)0x7fff001feee5 = t284;
    *(uint8_t*)0x7fff001feee4 = t285;
    *(uint8_t*)0x7fff001feee3 = t286;
    *(uint8_t*)0x7fff001feee2 = t287;
    *(uint8_t*)0x7fff001feee1 = t288;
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
    *(uint8_t*)0x7fff001feeff = t289;
    *(uint8_t*)0x7fff001feefe = t290;
    *(uint8_t*)0x7fff001feefd = t291;
    *(uint8_t*)0x7fff001feefc = t292;
    *(uint8_t*)0x7fff001feefb = t293;
    *(uint8_t*)0x7fff001feefa = t294;
    *(uint8_t*)0x7fff001feef9 = t295;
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
    *(uint8_t*)0x7fff001fef0f = t296;
    *(uint8_t*)0x7fff001fef0e = t297;
    *(uint8_t*)0x7fff001fef0d = t298;
    *(uint8_t*)0x7fff001fef0c = t299;
    *(uint8_t*)0x7fff001fef0b = t300;
    *(uint8_t*)0x7fff001fef0a = t301;
    *(uint8_t*)0x7fff001fef09 = t302;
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
    *(uint8_t*)0x7fff001fef37 = t303;
    *(uint8_t*)0x7fff001fef36 = t304;
    *(uint8_t*)0x7fff001fef35 = t305;
    *(uint8_t*)0x7fff001fef34 = t306;
    *(uint8_t*)0x7fff001fef33 = t307;
    *(uint8_t*)0x7fff001fef32 = t308;
    *(uint8_t*)0x7fff001fef31 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef7f = t317;
    *(uint8_t*)0x7fff001fef7e = t318;
    *(uint8_t*)0x7fff001fef7d = t319;
    *(uint8_t*)0x7fff001fef7c = t320;
    *(uint8_t*)0x7fff001fef7b = t321;
    *(uint8_t*)0x7fff001fef7a = t322;
    *(uint8_t*)0x7fff001fef79 = t323;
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
    *(uint8_t*)0x7fff001fefbf = t324;
    *(uint8_t*)0x7fff001fefbe = t325;
    *(uint8_t*)0x7fff001fefbd = t326;
    *(uint8_t*)0x7fff001fefbc = t327;
    *(uint8_t*)0x7fff001fefbb = t328;
    *(uint8_t*)0x7fff001fefba = t329;
    *(uint8_t*)0x7fff001fefb9 = t330;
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

    // 0x180394a50: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180074b3e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180074b4f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808d2528: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808d2555: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf9230cb1d5def475;

    // 0x1808d2568: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf9230cb1d5def476;

    // 0x1808d2571: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2829;

    // 0x1808d2689: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd46355ddb68f7b5b;

    // 0x1808d2699: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3162;

    // 0x1808d26a7: mov qword ptr [rbp - 0x168], r13
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1808d26ba: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t331;
    *(uint8_t*)0x7fff001fecc6 = t332;
    *(uint8_t*)0x7fff001fecc5 = t333;
    *(uint8_t*)0x7fff001fecc4 = t334;
    *(uint8_t*)0x7fff001fecc3 = t335;
    *(uint8_t*)0x7fff001fecc2 = t336;
    *(uint8_t*)0x7fff001fecc1 = t337;
    *(uint64_t*)0x7fff001fecc0 = v3199;

    // 0x1808d26d7: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3224;

    // 0x1808d26f7: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3251;

    // 0x1808d270a: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x1808d270e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x80b7d2c3307fddaf;

    // 0x1808d2715: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3300;

    // 0x1808d2725: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x80b7d2c3307fddb0;

    // 0x1808d272c: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3330;

    // 0x1808d2795: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t338;
    *(uint8_t*)0x7fff001fecde = t339;
    *(uint8_t*)0x7fff001fecdd = t340;
    *(uint8_t*)0x7fff001fecdc = t341;
    *(uint8_t*)0x7fff001fecdb = t342;
    *(uint8_t*)0x7fff001fecda = t343;
    *(uint8_t*)0x7fff001fecd9 = t344;
    *(uint64_t*)0x7fff001fecd8 = v3447;

    // 0x1808d27bf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d280a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d2825: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3398;

    // 0x1808d285b: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d28d1: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3814;

    // 0x1808d290b: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v3259;

    // 0x1808d2916: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3905;

    // 0x1808d2921: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t345;
    *(uint8_t*)0x7fff001fed2e = t346;
    *(uint8_t*)0x7fff001fed2d = t347;
    *(uint8_t*)0x7fff001fed2c = t348;
    *(uint8_t*)0x7fff001fed2b = t349;
    *(uint8_t*)0x7fff001fed2a = t350;
    *(uint8_t*)0x7fff001fed29 = t351;
    *(uint64_t*)0x7fff001fed28 = v3918;

    // 0x1808d292c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t352;
    *(uint8_t*)0x7fff001fed1e = t353;
    *(uint8_t*)0x7fff001fed1d = t354;
    *(uint8_t*)0x7fff001fed1c = t355;
    *(uint8_t*)0x7fff001fed1b = t356;
    *(uint8_t*)0x7fff001fed1a = t357;
    *(uint8_t*)0x7fff001fed19 = t358;
    *(uint64_t*)0x7fff001fed18 = v3931;

    // 0x1808d2937: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t359;
    *(uint8_t*)0x7fff001fed0e = t360;
    *(uint8_t*)0x7fff001fed0d = t361;
    *(uint8_t*)0x7fff001fed0c = t362;
    *(uint8_t*)0x7fff001fed0b = t363;
    *(uint8_t*)0x7fff001fed0a = t364;
    *(uint8_t*)0x7fff001fed09 = t365;
    *(uint64_t*)0x7fff001fed08 = v3944;

    // 0x1808d2945: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t366;
    *(uint8_t*)0x7fff001fedc6 = t367;
    *(uint8_t*)0x7fff001fedc5 = t368;
    *(uint8_t*)0x7fff001fedc4 = t369;
    *(uint8_t*)0x7fff001fedc3 = t370;
    *(uint8_t*)0x7fff001fedc2 = t371;
    *(uint8_t*)0x7fff001fedc1 = t372;
    *(uint64_t*)0x7fff001fedc0 = v3957;

    // 0x1808d2950: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t373;
    *(uint8_t*)0x7fff001fedfe = t374;
    *(uint8_t*)0x7fff001fedfd = t375;
    *(uint8_t*)0x7fff001fedfc = t376;
    *(uint8_t*)0x7fff001fedfb = t377;
    *(uint8_t*)0x7fff001fedfa = t378;
    *(uint8_t*)0x7fff001fedf9 = t379;
    *(uint64_t*)0x7fff001fedf8 = v3970;

    // 0x1808d295b: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3983;

    // 0x1808d2969: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3996;

    // 0x1808d2978: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v4011;

    // 0x1808d29b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1b977aa2bff2af8b;

    // 0x1808d29bd: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v4088;

    // 0x1808d29fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf89e4684251695b5;

    // 0x1808d2a16: mov qword ptr [rbp - 0x150], r14
    *(uint64_t*)0x7fff001fece0 = v2794;

    // 0x1808d2a51: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd98cb2f382bd5813;

    // 0x1808d2ab0: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4373;

    // 0x1808d2aee: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v4454;

    // 0x1808d2aff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4476;

    // 0x1808d2b8b: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v4642;

    // 0x1808d2ba2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf47b95b25f901b9;

    // 0x1808d2bec: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7070b4f9f5c3e45e;

    // 0x1808d2c08: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v4333;

    // 0x1808d2c46: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc795708ed53166e6;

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
    *(bytes<0>*)<sym> = t380;

    // 0x1808d2d6f: mov r8d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x1808d2d72: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001feda8 = t382;
    *(uint32_t*)0x7fff001feda8 = t381;

    // 0x1808d2db1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x1808d2db8: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t384;
    *(uint8_t*)0x7fff001fee2f = t384;

    // 0x1808d2df1: mov r15d, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x1808d2e04: cmp rdi, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x1808d2e0b: mov dword ptr [rbp - 0x84], r14d
    *(uint8_t*)0x7fff001fedac = t387;
    *(uint32_t*)0x7fff001fedac = t388;

    // 0x1808d2e45: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5492;

    // 0x1808d2e73: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5524;

    // 0x1808d2e85: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t389;
    *(uint8_t*)0x7fff001fed56 = t390;
    *(uint8_t*)0x7fff001fed55 = t391;
    *(uint8_t*)0x7fff001fed54 = t392;
    *(uint8_t*)0x7fff001fed53 = t393;
    *(uint8_t*)0x7fff001fed52 = t394;
    *(uint8_t*)0x7fff001fed51 = t395;
    *(uint64_t*)0x7fff001fed50 = v5549;

    // 0x1808d2e92: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t396;
    *(uint8_t*)0x7fff001fed66 = t397;
    *(uint8_t*)0x7fff001fed65 = t398;
    *(uint8_t*)0x7fff001fed64 = t399;
    *(uint8_t*)0x7fff001fed63 = t400;
    *(uint8_t*)0x7fff001fed62 = t401;
    *(uint8_t*)0x7fff001fed61 = t402;
    *(uint64_t*)0x7fff001fed60 = v5572;

    // 0x1808d2e9c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v5591;

    // 0x1808d2eb7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t410;
    *(uint8_t*)0x7fff001fed46 = t411;
    *(uint8_t*)0x7fff001fed45 = t412;
    *(uint8_t*)0x7fff001fed44 = t413;
    *(uint8_t*)0x7fff001fed43 = t414;
    *(uint8_t*)0x7fff001fed42 = t415;
    *(uint8_t*)0x7fff001fed41 = t416;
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
    *(bytes<0>*)<sym> = t417;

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
    *(uint8_t*)0x7fff001fee7f = t418;
    *(uint8_t*)0x7fff001fee7e = t419;
    *(uint8_t*)0x7fff001fee7d = t420;
    *(uint8_t*)0x7fff001fee7c = t421;
    *(uint8_t*)0x7fff001fee7b = t422;
    *(uint8_t*)0x7fff001fee7a = t423;
    *(uint8_t*)0x7fff001fee79 = t424;
    *(uint64_t*)0x7fff001fee78 = v6554;

    // 0x1808d31d3: mov qword ptr [rcx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t425;
    *(uint8_t*)0x7fff001feebe = t426;
    *(uint8_t*)0x7fff001feebd = t427;
    *(uint8_t*)0x7fff001feebc = t428;
    *(uint8_t*)0x7fff001feebb = t429;
    *(uint8_t*)0x7fff001feeba = t430;
    *(uint8_t*)0x7fff001feeb9 = t431;
    *(uint64_t*)0x7fff001feeb8 = v6647;

    // 0x1808d31f2: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t432;
    *(uint8_t*)0x7fff001feec6 = t433;
    *(uint8_t*)0x7fff001feec5 = t434;
    *(uint8_t*)0x7fff001feec4 = t435;
    *(uint8_t*)0x7fff001feec3 = t436;
    *(uint8_t*)0x7fff001feec2 = t437;
    *(uint8_t*)0x7fff001feec1 = t438;
    *(uint64_t*)0x7fff001feec0 = v6690;

    // 0x1808d324f: mov qword ptr [rcx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t439;
    *(uint8_t*)0x7fff001feee6 = t440;
    *(uint8_t*)0x7fff001feee5 = t441;
    *(uint8_t*)0x7fff001feee4 = t442;
    *(uint8_t*)0x7fff001feee3 = t443;
    *(uint8_t*)0x7fff001feee2 = t444;
    *(uint8_t*)0x7fff001feee1 = t445;
    *(uint64_t*)0x7fff001feee0 = v6777;

    // 0x1808d32a3: mov qword ptr [rcx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t446;
    *(uint8_t*)0x7fff001feefe = t447;
    *(uint8_t*)0x7fff001feefd = t448;
    *(uint8_t*)0x7fff001feefc = t449;
    *(uint8_t*)0x7fff001feefb = t450;
    *(uint8_t*)0x7fff001feefa = t451;
    *(uint8_t*)0x7fff001feef9 = t452;
    *(uint64_t*)0x7fff001feef8 = v6890;

    // 0x1808d32dd: mov qword ptr [rcx + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v6939;

    // 0x1808d331f: mov ebx, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t388;

    // 0x1808d332e: mov r12d, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x1808d3378: mov r12d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t381;

    // 0x1808d33d5: mov qword ptr [rcx + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v7205;

    // 0x1808d33dc: mov qword ptr [rcx + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v7215;

    // 0x1808d3412: mov qword ptr [rcx + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7295;

    // 0x1808d347a: mov qword ptr [rcx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7396;

    // 0x1808d3495: mov qword ptr [rcx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t454;
    *(uint8_t*)0x7fff001fefe6 = t455;
    *(uint8_t*)0x7fff001fefe5 = t456;
    *(uint8_t*)0x7fff001fefe4 = t457;
    *(uint8_t*)0x7fff001fefe3 = t458;
    *(uint8_t*)0x7fff001fefe2 = t459;
    *(uint8_t*)0x7fff001fefe1 = t460;
    *(uint64_t*)0x7fff001fefe0 = v7425;

    // 0x1808d2528: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v7644;

    // 0x1808d2555: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1c5042291cb1595f;

    // 0x1808d2558: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1808d2568: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1c5042291cb15960;

    // 0x1808d2571: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7708;

    // 0x1808d2689: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd46355ddb68f7b5b;

    // 0x1808d2699: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8041;

    // 0x1808d26a7: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v7671;

    // 0x1808d26ba: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t468;
    *(uint8_t*)0x7fff001fecc6 = t469;
    *(uint8_t*)0x7fff001fecc5 = t470;
    *(uint8_t*)0x7fff001fecc4 = t471;
    *(uint8_t*)0x7fff001fecc3 = t472;
    *(uint8_t*)0x7fff001fecc2 = t473;
    *(uint8_t*)0x7fff001fecc1 = t474;
    *(uint64_t*)0x7fff001fecc0 = v8078;

    // 0x1808d26d7: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xef;
    *(uint8_t*)0x7fff001fecbe = 0x34;
    *(uint8_t*)0x7fff001fecbd = 0x9d;
    *(uint8_t*)0x7fff001fecbc = 0xe9;
    *(uint8_t*)0x7fff001fecbb = 0xeb;
    *(uint8_t*)0x7fff001fecba = 0x43;
    *(uint8_t*)0x7fff001fecb9 = 0xf4;
    *(uint64_t*)0x7fff001fecb8 = v8103;

    // 0x1808d26f7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v8130;

    // 0x1808d270a: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xf9;
    *(uint8_t*)0x7fff001fedf6 = 0x92;
    *(uint8_t*)0x7fff001fedf5 = 0x17;
    *(uint8_t*)0x7fff001fedf4 = 0xd3;
    *(uint8_t*)0x7fff001fedf3 = 0xa6;
    *(uint8_t*)0x7fff001fedf2 = 0x31;
    *(uint8_t*)0x7fff001fedf1 = 0x5f;
    *(uint64_t*)0x7fff001fedf0 = v7675;

    // 0x1808d270e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa3e5083a77524299;

    // 0x1808d2715: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8179;

    // 0x1808d2725: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa3e5083a7752429a;

    // 0x1808d272c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8209;

    // 0x1808d2795: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t475;
    *(uint8_t*)0x7fff001fecde = t476;
    *(uint8_t*)0x7fff001fecdd = t477;
    *(uint8_t*)0x7fff001fecdc = t478;
    *(uint8_t*)0x7fff001fecdb = t479;
    *(uint8_t*)0x7fff001fecda = t480;
    *(uint8_t*)0x7fff001fecd9 = t481;
    *(uint64_t*)0x7fff001fecd8 = v8326;

    // 0x1808d27bf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d27c8: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1808d280a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d2811: mov dword ptr [rbp - 0xa4], r10d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1808d2825: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8277;

    // 0x1808d285b: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d2866: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1808d28d1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xe2;
    *(uint8_t*)0x7fff001fecd6 = 0x7c;
    *(uint8_t*)0x7fff001fecd5 = 0xef;
    *(uint8_t*)0x7fff001fecd4 = 0x2e;
    *(uint8_t*)0x7fff001fecd3 = 0xd4;
    *(uint8_t*)0x7fff001fecd2 = 0xb7;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v8693;

    // 0x1808d290b: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v8138;

    // 0x1808d2916: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x3a;
    *(uint8_t*)0x7fff001fed76 = 0x4f;
    *(uint8_t*)0x7fff001fed75 = 0xf9;
    *(uint8_t*)0x7fff001fed74 = 0x41;
    *(uint8_t*)0x7fff001fed73 = 0xc;
    *(uint8_t*)0x7fff001fed72 = 0xe8;
    *(uint8_t*)0x7fff001fed71 = 0xef;
    *(uint64_t*)0x7fff001fed70 = v8784;

    // 0x1808d2921: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8797;

    // 0x1808d292c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t482;
    *(uint8_t*)0x7fff001fed1e = t483;
    *(uint8_t*)0x7fff001fed1d = t484;
    *(uint8_t*)0x7fff001fed1c = t485;
    *(uint8_t*)0x7fff001fed1b = t486;
    *(uint8_t*)0x7fff001fed1a = t487;
    *(uint8_t*)0x7fff001fed19 = t488;
    *(uint64_t*)0x7fff001fed18 = v8810;

    // 0x1808d2937: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t489;
    *(uint8_t*)0x7fff001fed0e = t490;
    *(uint8_t*)0x7fff001fed0d = t491;
    *(uint8_t*)0x7fff001fed0c = t492;
    *(uint8_t*)0x7fff001fed0b = t493;
    *(uint8_t*)0x7fff001fed0a = t494;
    *(uint8_t*)0x7fff001fed09 = t495;
    *(uint64_t*)0x7fff001fed08 = v8823;

    // 0x1808d2945: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t496;
    *(uint8_t*)0x7fff001fedc6 = t497;
    *(uint8_t*)0x7fff001fedc5 = t498;
    *(uint8_t*)0x7fff001fedc4 = t499;
    *(uint8_t*)0x7fff001fedc3 = t500;
    *(uint8_t*)0x7fff001fedc2 = t501;
    *(uint8_t*)0x7fff001fedc1 = t502;
    *(uint64_t*)0x7fff001fedc0 = v8836;

    // 0x1808d2950: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t503;
    *(uint8_t*)0x7fff001fedfe = t504;
    *(uint8_t*)0x7fff001fedfd = t505;
    *(uint8_t*)0x7fff001fedfc = t506;
    *(uint8_t*)0x7fff001fedfb = t507;
    *(uint8_t*)0x7fff001fedfa = t508;
    *(uint8_t*)0x7fff001fedf9 = t509;
    *(uint64_t*)0x7fff001fedf8 = v8849;

    // 0x1808d295b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8862;

    // 0x1808d2969: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8875;

    // 0x1808d2978: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8890;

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
    *(uint64_t*)0x7fff001fecf8 = v8967;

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
    *(uint64_t*)0x7fff001fece0 = v7673;

    // 0x1808d2a51: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd98cb2f382bd5813;

    // 0x1808d2a5a: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1808d2ab0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9252;

    // 0x1808d2aee: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x1d;
    *(uint8_t*)0x7fff001fed06 = 0x71;
    *(uint8_t*)0x7fff001fed05 = 0x7d;
    *(uint8_t*)0x7fff001fed04 = 0x3b;
    *(uint8_t*)0x7fff001fed03 = 0xbc;
    *(uint8_t*)0x7fff001fed02 = 0x21;
    *(uint8_t*)0x7fff001fed01 = 0x9e;
    *(uint64_t*)0x7fff001fed00 = v9333;

    // 0x1808d2aff: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9355;

    // 0x1808d2b8b: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9521;

    // 0x1808d2ba2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf47b95b25f901b9;

    // 0x1808d2bab: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1808d2bec: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7070b4f9f5c3e45e;

    // 0x1808d2bf5: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1808d2c08: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9212;

    // 0x1808d2c46: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc795708ed53166e6;

    // 0x1808d2c50: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1808d2c85: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v9397;

    // 0x1808d2c8c: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x89;
    *(uint8_t*)0x7fff001fed3e = 0xb1;
    *(uint8_t*)0x7fff001fed3d = 0xbd;
    *(uint8_t*)0x7fff001fed3c = 0x5;
    *(uint8_t*)0x7fff001fed3b = 0x32;
    *(uint8_t*)0x7fff001fed3a = 0x44;
    *(uint8_t*)0x7fff001fed39 = 0xdd;
    *(uint64_t*)0x7fff001fed38 = v9407;

    // 0x1808d2c96: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v9539;

    // 0x1808d2cb0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9904;

    // 0x1808d2cb8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9922;

    // 0x1808d2cc3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9937;

    // 0x1808d2d51: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10097;

    // 0x1808d2d68: cmp rdx, rcx
    *(bytes<0>*)<sym> = t510;

    // 0x1808d2d6f: mov r8d, esi
    *(bytes<0>*)<sym> = t511;

    // 0x1808d2d72: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t512;
    *(uint32_t*)0x7fff001feda8 = t511;

    // 0x1808d2db1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1808d2db8: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t514;
    *(uint8_t*)0x7fff001fee2f = t514;

    // 0x1808d2df1: mov r15d, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1808d2e04: cmp rdi, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x1808d2e0b: mov dword ptr [rbp - 0x84], r14d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t517;
    *(uint32_t*)0x7fff001fedac = t518;

    // 0x1808d2e45: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10371;

    // 0x1808d2e73: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10403;

    // 0x1808d2e85: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t519;
    *(uint8_t*)0x7fff001fed56 = t520;
    *(uint8_t*)0x7fff001fed55 = t521;
    *(uint8_t*)0x7fff001fed54 = t522;
    *(uint8_t*)0x7fff001fed53 = t523;
    *(uint8_t*)0x7fff001fed52 = t524;
    *(uint8_t*)0x7fff001fed51 = t525;
    *(uint64_t*)0x7fff001fed50 = v10428;

    // 0x1808d2e92: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t526;
    *(uint8_t*)0x7fff001fed66 = t527;
    *(uint8_t*)0x7fff001fed65 = t528;
    *(uint8_t*)0x7fff001fed64 = t529;
    *(uint8_t*)0x7fff001fed63 = t530;
    *(uint8_t*)0x7fff001fed62 = t531;
    *(uint8_t*)0x7fff001fed61 = t532;
    *(uint64_t*)0x7fff001fed60 = v10451;

    // 0x1808d2e9c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t533;
    *(uint8_t*)0x7fff001fedfe = t534;
    *(uint8_t*)0x7fff001fedfd = t535;
    *(uint8_t*)0x7fff001fedfc = t536;
    *(uint8_t*)0x7fff001fedfb = t537;
    *(uint8_t*)0x7fff001fedfa = t538;
    *(uint8_t*)0x7fff001fedf9 = t539;
    *(uint64_t*)0x7fff001fedf8 = v10470;

    // 0x1808d2eb7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t540;
    *(uint8_t*)0x7fff001fed46 = t541;
    *(uint8_t*)0x7fff001fed45 = t542;
    *(uint8_t*)0x7fff001fed44 = t543;
    *(uint8_t*)0x7fff001fed43 = t544;
    *(uint8_t*)0x7fff001fed42 = t545;
    *(uint8_t*)0x7fff001fed41 = t546;
    *(uint64_t*)0x7fff001fed40 = v10510;

    // 0x1808d2efe: movzx eax, r15b
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x1808d2f02: and eax, r14d
    *(bytes<0>*)<sym> = t549;

    // 0x1808d2f05: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t550;
    *(uint8_t*)0x7fff001fee26 = t551;
    *(uint8_t*)0x7fff001fee25 = t552;
    *(uint8_t*)0x7fff001fee24 = t553;
    *(uint8_t*)0x7fff001fee23 = t554;
    *(uint8_t*)0x7fff001fee22 = t555;
    *(uint8_t*)0x7fff001fee21 = t556;
    *(uint64_t*)0x7fff001fee20 = v10621;

    // 0x1808d2f10: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t557;
    *(uint8_t*)0x7fff001fee1e = t558;
    *(uint8_t*)0x7fff001fee1d = t559;
    *(uint8_t*)0x7fff001fee1c = t560;
    *(uint8_t*)0x7fff001fee1b = t561;
    *(uint8_t*)0x7fff001fee1a = t562;
    *(uint8_t*)0x7fff001fee19 = t563;
    *(uint64_t*)0x7fff001fee18 = v10643;

    // 0x1808d2f5d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10722;

    // 0x1808d2f92: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10775;

    // 0x1808d2fd2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t564;
    *(uint8_t*)0x7fff001fedc6 = t565;
    *(uint8_t*)0x7fff001fedc5 = t566;
    *(uint8_t*)0x7fff001fedc4 = t567;
    *(uint8_t*)0x7fff001fedc3 = t568;
    *(uint8_t*)0x7fff001fedc2 = t569;
    *(uint8_t*)0x7fff001fedc1 = t570;
    *(uint64_t*)0x7fff001fedc0 = v10877;

    // 0x1808d30d2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t571;
    *(uint8_t*)0x7fff001fee0e = t572;
    *(uint8_t*)0x7fff001fee0d = t573;
    *(uint8_t*)0x7fff001fee0c = t574;
    *(uint8_t*)0x7fff001fee0b = t575;
    *(uint8_t*)0x7fff001fee0a = t576;
    *(uint8_t*)0x7fff001fee09 = t577;
    *(uint64_t*)0x7fff001fee08 = v11208;

    // 0x1808d30f6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t578;
    *(uint8_t*)0x7fff001fee1e = t579;
    *(uint8_t*)0x7fff001fee1d = t580;
    *(uint8_t*)0x7fff001fee1c = t581;
    *(uint8_t*)0x7fff001fee1b = t582;
    *(uint8_t*)0x7fff001fee1a = t583;
    *(uint8_t*)0x7fff001fee19 = t584;
    *(uint64_t*)0x7fff001fee18 = v11244;

    // 0x1808d3101: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t578;
    *(uint8_t*)0x7fff001fee46 = t579;
    *(uint8_t*)0x7fff001fee45 = t580;
    *(uint8_t*)0x7fff001fee44 = t581;
    *(uint8_t*)0x7fff001fee43 = t582;
    *(uint8_t*)0x7fff001fee42 = t583;
    *(uint8_t*)0x7fff001fee41 = t584;
    *(uint64_t*)0x7fff001fee40 = v11244;

    // 0x1808d3104: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11230;

    // 0x1808d3196: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t585;
    *(uint8_t*)0x7fff001fee7e = t586;
    *(uint8_t*)0x7fff001fee7d = t587;
    *(uint8_t*)0x7fff001fee7c = t588;
    *(uint8_t*)0x7fff001fee7b = t589;
    *(uint8_t*)0x7fff001fee7a = t590;
    *(uint8_t*)0x7fff001fee79 = t591;
    *(uint64_t*)0x7fff001fee78 = v11435;

    // 0x1808d31d3: mov qword ptr [rcx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t592;
    *(uint8_t*)0x7fff001feebe = t593;
    *(uint8_t*)0x7fff001feebd = t594;
    *(uint8_t*)0x7fff001feebc = t595;
    *(uint8_t*)0x7fff001feebb = t596;
    *(uint8_t*)0x7fff001feeba = t597;
    *(uint8_t*)0x7fff001feeb9 = t598;
    *(uint64_t*)0x7fff001feeb8 = v11528;

    // 0x1808d31f2: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t599;
    *(uint8_t*)0x7fff001feec6 = t600;
    *(uint8_t*)0x7fff001feec5 = t601;
    *(uint8_t*)0x7fff001feec4 = t602;
    *(uint8_t*)0x7fff001feec3 = t603;
    *(uint8_t*)0x7fff001feec2 = t604;
    *(uint8_t*)0x7fff001feec1 = t605;
    *(uint64_t*)0x7fff001feec0 = v11571;

    // 0x1808d324f: mov qword ptr [rcx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t606;
    *(uint8_t*)0x7fff001feee6 = t607;
    *(uint8_t*)0x7fff001feee5 = t608;
    *(uint8_t*)0x7fff001feee4 = t609;
    *(uint8_t*)0x7fff001feee3 = t610;
    *(uint8_t*)0x7fff001feee2 = t611;
    *(uint8_t*)0x7fff001feee1 = t612;
    *(uint64_t*)0x7fff001feee0 = v11658;

    // 0x1808d32a3: mov qword ptr [rcx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t613;
    *(uint8_t*)0x7fff001feefe = t614;
    *(uint8_t*)0x7fff001feefd = t615;
    *(uint8_t*)0x7fff001feefc = t616;
    *(uint8_t*)0x7fff001feefb = t617;
    *(uint8_t*)0x7fff001feefa = t618;
    *(uint8_t*)0x7fff001feef9 = t619;
    *(uint64_t*)0x7fff001feef8 = v11771;

    // 0x1808d32dd: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t620;
    *(uint8_t*)0x7fff001fef3e = t621;
    *(uint8_t*)0x7fff001fef3d = t622;
    *(uint8_t*)0x7fff001fef3c = t623;
    *(uint8_t*)0x7fff001fef3b = t624;
    *(uint8_t*)0x7fff001fef3a = t625;
    *(uint8_t*)0x7fff001fef39 = t626;
    *(uint64_t*)0x7fff001fef38 = v11820;

    // 0x1808d331f: mov ebx, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t518;

    // 0x1808d332e: mov r12d, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x1808d3374: movzx eax, r12b
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x1808d3378: mov r12d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t511;

    // 0x1808d337f: and r12d, eax
    *(bytes<0>*)<sym> = t630;

    // 0x1808d33a2: or r8d, r12d
    *(bytes<0>*)<sym> = t631;

    // 0x1808d33d5: mov qword ptr [rcx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t632;
    *(uint8_t*)0x7fff001fef96 = t633;
    *(uint8_t*)0x7fff001fef95 = t634;
    *(uint8_t*)0x7fff001fef94 = t635;
    *(uint8_t*)0x7fff001fef93 = t636;
    *(uint8_t*)0x7fff001fef92 = t637;
    *(uint8_t*)0x7fff001fef91 = t638;
    *(uint64_t*)0x7fff001fef90 = v12090;

    // 0x1808d33dc: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t639;
    *(uint8_t*)0x7fff001fef9e = t640;
    *(uint8_t*)0x7fff001fef9d = t641;
    *(uint8_t*)0x7fff001fef9c = t642;
    *(uint8_t*)0x7fff001fef9b = t643;
    *(uint8_t*)0x7fff001fef9a = t644;
    *(uint8_t*)0x7fff001fef99 = t645;
    *(uint64_t*)0x7fff001fef98 = v12100;

    // 0x1808d3412: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12180;

    // 0x1808d347a: mov qword ptr [rcx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t646;
    *(uint8_t*)0x7fff001fefde = t647;
    *(uint8_t*)0x7fff001fefdd = t648;
    *(uint8_t*)0x7fff001fefdc = t649;
    *(uint8_t*)0x7fff001fefdb = t650;
    *(uint8_t*)0x7fff001fefda = t651;
    *(uint8_t*)0x7fff001fefd9 = t652;
    *(uint64_t*)0x7fff001fefd8 = v12281;

    // 0x1808d3495: mov qword ptr [rcx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t653;
    *(uint8_t*)0x7fff001fefe6 = t654;
    *(uint8_t*)0x7fff001fefe5 = t655;
    *(uint8_t*)0x7fff001fefe4 = t656;
    *(uint8_t*)0x7fff001fefe3 = t657;
    *(uint8_t*)0x7fff001fefe2 = t658;
    *(uint8_t*)0x7fff001fefe1 = t659;
    *(uint64_t*)0x7fff001fefe0 = v12310;

    // 0x1803e884e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x1803e8853;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t660;

    // 0x1803e885b: call qword ptr [rax + 0x38]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x1803e885e;

    // 0x3ece: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
