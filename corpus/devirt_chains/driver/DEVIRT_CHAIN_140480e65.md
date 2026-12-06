# Devirtualized pseudocode — chain driver_140480e65

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140480e65` |
| seed | `0x28eeff483282d432` |
| insns_emulated | `3758` |
| expected_insns | `1041` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd71ed4e5154043e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 6472 |
| stmts after lifting | 2342 |
| constant-only writes before fold | 1407 |
| constant-only writes after fold  | 1407 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 697 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0xd71ed4e5153efd6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xd71ed4e51540440
```

## CSE common sub-expressions

```
    t1 = (v2908 - v2906)
    t2 = (v2920 + v2910)
    t3 = (v2935 + v2927)
    t4 = (v2870 + v2947)
    t5 = -(v2954)
    t6 = (v2962 + v2808)
    t7 = (v2970 + 0xfffffffffffffe88)
    t8 = (v2986 + v2978)
    t9 = (v2947 + v2910)
   t10 = (v3422 + v3414)
   t11 = (v3424 + v3439)
   t12 = (v4709 ^ v4705)
   t13 = (v4711 * v4705)
   t14 = (v4722 >> 0x3c)
   t15 = (v4731 >> 0x20)
   t16 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t17 = (v4740 ^ v4718)
   t18 = (v4757 * v4705)
   t19 = (v4770 ^ v4768)
   t20 = (v4774 * v4768)
   t21 = (v4785 >> 0x3c)
   t22 = (v4794 >> 0x20)
   t23 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t24 = (v4803 ^ v4781)
   t25 = (v4810 * v4768)
   t26 = (v4764 ^ v4817)
   t27 = (v4832 ^ v4825)
   t28 = concat(0x0, ((v4846 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4861)
   t30 = (v4873 ^ v4871)
   t31 = (v4875 * v4871)
   t32 = (v4886 >> 0x3c)
   t33 = (v4895 >> 0x20)
   t34 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
   t35 = (v4904 ^ v4882)
   t36 = (v4911 * v4871)
   t37 = (v4918 ^ v4817)
   t38 = (v4938 ^ v4931)
   t39 = concat(0x0, ((v4952 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4967)
   t41 = (v4979 ^ v4977)
   t42 = (v4981 * v4977)
   t43 = (v4992 >> 0x3c)
   t44 = (v5001 >> 0x20)
   t45 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t46 = (v5010 ^ v4988)
   t47 = (v5017 * v4977)
   t48 = (v5024 ^ v4817)
   t49 = (v5035 ^ v5028)
   t50 = concat(0x0, ((v5042 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5068)
   t52 = (v5098 ^ v5096)
   t53 = (v5100 * v5096)
   t54 = (v5111 >> 0x3c)
   t55 = (v5120 >> 0x20)
   t56 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t57 = (v5129 ^ v5107)
   t58 = (v5136 * v5096)
   t59 = (v5143 ^ v4817)
   t60 = (v5183 + v5175)
   t61 = (v5334 ^ v5330)
   t62 = (v5336 * v5330)
   t63 = (v5347 >> 0x3c)
   t64 = (v5356 >> 0x20)
   t65 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
   t66 = (v5365 ^ v5343)
   t67 = (v5382 * v5330)
   t68 = (v5395 ^ v5393)
   t69 = (v5397 * v5393)
   t70 = (v5408 >> 0x3c)
   t71 = (v5417 >> 0x20)
   t72 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
   t73 = (v5426 ^ v5404)
   t74 = (v5433 * v5393)
   t75 = (v5389 ^ v5440)
   t76 = concat(0x0, ((v5488 == 1) ? 0x1 : 0x0))
   t77 = (v5494 ^ v5492)
   t78 = (v5496 * v5492)
   t79 = (v5507 >> 0x3c)
   t80 = (v5516 >> 0x20)
   t81 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t82 = (v5525 ^ v5503)
   t83 = (v5532 * v5492)
   t84 = (v5539 ^ v5440)
   t85 = concat(0x0, ((v5572 == 1) ? 0x1 : 0x0))
   t86 = (v5578 ^ v5576)
   t87 = (v5580 * v5576)
   t88 = (v5591 >> 0x3c)
   t89 = (v5600 >> 0x20)
   t90 = (v5602 >> (zext<64>(extract<7:0>(v5593)) & 0x3f))
   t91 = (v5609 ^ v5587)
   t92 = (v5616 * v5576)
   t93 = (v5623 ^ v5440)
   t94 = concat(0x0, ((v5642 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5648)
   t96 = (v5660 ^ v5658)
   t97 = (v5662 * v5658)
   t98 = (v5673 >> 0x3c)
   t99 = (v5682 >> 0x20)
  t100 = (v5684 >> (zext<64>(extract<7:0>(v5675)) & 0x3f))
  t101 = (v5691 ^ v5669)
  t102 = (v5716 * v5658)
  t103 = (v5723 ^ v5440)
  t104 = (v5766 + v5758)
  t105 = zext<?>(v5837)
  t106 = zext<?>(v5840)
  t107 = zext<?>(v5850)
  t108 = zext<?>(v5853)
  t109 = zext<?>(v5861)
  t110 = zext<?>(v5870)
  t111 = zext<?>(v5879)
  t112 = zext<?>(v5887)
  t113 = zext<?>(v5896)
  t114 = zext<?>(v5905)
  t115 = zext<?>(v5914)
  t116 = (v5922 >> 0x18)
  t117 = zext<?>(v5931)
  t118 = zext<?>(v5934)
  t119 = (v5942 >> 0x17)
  t120 = zext<?>(v5953)
  t121 = concat(0x0, (((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v5986)
  t123 = zext<?>(v5997)
  t124 = zext<?>(v6006)
  t125 = (v6007 << 0x18)
  t126 = (v5915 | v6017)
  t127 = zext<?>(v6031)
  t128 = zext<?>(v6039)
  t129 = (v6049 >> 0x30)
  t130 = (v6047 >> 0x2f)
  t131 = zext<?>(v6065)
  t132 = concat(0x0, (((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6090)
  t134 = zext<?>(v6098)
  t135 = concat(0x0, ((v6119 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6123)
  t137 = zext<?>(v6131)
  t138 = zext<?>(v6139)
  t139 = concat(extract<63:16>(v6051), (extract<15:0>(v6051) + zext<?>(v6150)))
  t140 = zext<?>(v6181)
  t141 = (v6190 & v6024)
  t142 = zext<?>(v6199)
  t143 = (v6200 << 0x30)
  t144 = (v6192 | v6208)
  t145 = -(v6215)
  t146 = (v6280 * v6287)
  t147 = (v6287 + v6250)
  t148 = (v6289 + v6316)
  t149 = (v6916 + v6925)
  t150 = (v7046 | v4947)
  t151 = (v7048 | v4841)
  t152 = concat(0x0, ((v7074 == 0) ? 0x1 : 0x0))
  t153 = concat(0x0, (((v7074 == 0) ? 0x1 : 0x0) | 0x1))
  t154 = zext<?>(v7115)
  t155 = zext<?>(v7118)
  t156 = (v7133 * v7126)
  t157 = (v7139 + v7135)
  t158 = (v7141 * v2844)
  t159 = (v7153 * v7126)
  t160 = (v7159 + v7155)
  t161 = (v7161 * v3013)
  t162 = concat(extract<63:8>(v7169), 0x1)
  t163 = (v7392 * v7399)
  t164 = -(v7494)
  t165 = zext<?>(v7608)
  t166 = zext<?>(v7618)
  t167 = zext<?>(v7621)
  t168 = (v7638 + v5147)
  t169 = zext<?>(v7719)
  t170 = zext<?>(v7722)
  t171 = (v7646 >> 0x20)
  t172 = zext<?>(v7808)
  t173 = (v8290 * v8288)
  t174 = (v8296 >> 0x20)
  t175 = (v8305 >> 0x3c)
  t176 = (v8298 >> (zext<64>(extract<7:0>(v8307)) & 0x3f))
  t177 = (v8314 ^ v8292)
  t178 = (v8321 * v8288)
  t179 = (v8328 ^ v8286)
  t180 = (v8339 * v8332)
  t181 = -(v8341)
  t182 = (v8357 * v8332)
  t183 = -(v8359)
  t184 = (v8375 * v8332)
  t185 = (v8381 ^ v8286)
  t186 = (v8383 ^ v8377)
  t187 = (v8415 * v8332)
  t188 = (v8421 - v8417)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2050)
  t197 = extract<55:48>(v2050)
  t198 = extract<47:40>(v2050)
  t199 = extract<39:32>(v2050)
  t200 = extract<31:24>(v2050)
  t201 = extract<23:16>(v2050)
  t202 = extract<15:8>(v2050)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2056)
  t218 = extract<55:48>(v2056)
  t219 = extract<47:40>(v2056)
  t220 = extract<39:32>(v2056)
  t221 = extract<31:24>(v2056)
  t222 = extract<23:16>(v2056)
  t223 = extract<15:8>(v2056)
  t224 = extract<63:56>(v2051)
  t225 = extract<55:48>(v2051)
  t226 = extract<47:40>(v2051)
  t227 = extract<39:32>(v2051)
  t228 = extract<31:24>(v2051)
  t229 = extract<23:16>(v2051)
  t230 = extract<15:8>(v2051)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2055)
  t239 = extract<55:48>(v2055)
  t240 = extract<47:40>(v2055)
  t241 = extract<39:32>(v2055)
  t242 = extract<31:24>(v2055)
  t243 = extract<23:16>(v2055)
  t244 = extract<15:8>(v2055)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v2403)
  t253 = extract<55:48>(v2403)
  t254 = extract<47:40>(v2403)
  t255 = extract<39:32>(v2403)
  t256 = extract<31:24>(v2403)
  t257 = extract<23:16>(v2403)
  t258 = extract<15:8>(v2403)
  t259 = extract<63:56>(v2059)
  t260 = extract<55:48>(v2059)
  t261 = extract<47:40>(v2059)
  t262 = extract<39:32>(v2059)
  t263 = extract<31:24>(v2059)
  t264 = extract<23:16>(v2059)
  t265 = extract<15:8>(v2059)
  t266 = extract<63:56>(v2049)
  t267 = extract<55:48>(v2049)
  t268 = extract<47:40>(v2049)
  t269 = extract<39:32>(v2049)
  t270 = extract<31:24>(v2049)
  t271 = extract<23:16>(v2049)
  t272 = extract<15:8>(v2049)
  t273 = extract<63:56>(v2831)
  t274 = extract<55:48>(v2831)
  t275 = extract<47:40>(v2831)
  t276 = extract<39:32>(v2831)
  t277 = extract<31:24>(v2831)
  t278 = extract<23:16>(v2831)
  t279 = extract<15:8>(v2831)
  t280 = extract<63:56>(v2844)
  t281 = extract<55:48>(v2844)
  t282 = extract<47:40>(v2844)
  t283 = extract<39:32>(v2844)
  t284 = extract<31:24>(v2844)
  t285 = extract<23:16>(v2844)
  t286 = extract<15:8>(v2844)
  t287 = extract<63:56>(v3013)
  t288 = extract<55:48>(v3013)
  t289 = extract<47:40>(v3013)
  t290 = extract<39:32>(v3013)
  t291 = extract<31:24>(v3013)
  t292 = extract<23:16>(v3013)
  t293 = extract<15:8>(v3013)
  t294 = extract<63:56>(v3039)
  t295 = extract<55:48>(v3039)
  t296 = extract<47:40>(v3039)
  t297 = extract<39:32>(v3039)
  t298 = extract<31:24>(v3039)
  t299 = extract<23:16>(v3039)
  t300 = extract<15:8>(v3039)
  t301 = extract<63:56>(v3052)
  t302 = extract<55:48>(v3052)
  t303 = extract<47:40>(v3052)
  t304 = extract<39:32>(v3052)
  t305 = extract<31:24>(v3052)
  t306 = extract<23:16>(v3052)
  t307 = extract<15:8>(v3052)
  t308 = extract<63:56>(v3065)
  t309 = extract<55:48>(v3065)
  t310 = extract<47:40>(v3065)
  t311 = extract<39:32>(v3065)
  t312 = extract<31:24>(v3065)
  t313 = extract<23:16>(v3065)
  t314 = extract<15:8>(v3065)
  t315 = extract<63:56>(v4841)
  t316 = extract<55:48>(v4841)
  t317 = extract<47:40>(v4841)
  t318 = extract<39:32>(v4841)
  t319 = extract<31:24>(v4841)
  t320 = extract<23:16>(v4841)
  t321 = extract<15:8>(v4841)
  t322 = extract<31:0>(v4859)
  t323 = ((v4846 == 1) ? 0x1 : 0x0)
  t324 = extract<63:56>(v4947)
  t325 = extract<55:48>(v4947)
  t326 = extract<47:40>(v4947)
  t327 = extract<39:32>(v4947)
  t328 = extract<31:24>(v4947)
  t329 = extract<23:16>(v4947)
  t330 = extract<15:8>(v4947)
  t331 = extract<31:0>(v4965)
  t332 = ((v4952 == 1) ? 0x1 : 0x0)
  t333 = extract<63:56>(v5037)
  t334 = extract<55:48>(v5037)
  t335 = extract<47:40>(v5037)
  t336 = extract<39:32>(v5037)
  t337 = extract<31:24>(v5037)
  t338 = extract<23:16>(v5037)
  t339 = extract<15:8>(v5037)
  t340 = ((v5042 == 1) ? 0x1 : 0x0)
  t341 = extract<31:0>(v5057)
  t342 = (v4967 & extract<31:0>(v5057))
  t343 = extract<63:56>(v5147)
  t344 = extract<55:48>(v5147)
  t345 = extract<47:40>(v5147)
  t346 = extract<39:32>(v5147)
  t347 = extract<31:24>(v5147)
  t348 = extract<23:16>(v5147)
  t349 = extract<15:8>(v5147)
  t350 = (v5466 - v5473)
  t351 = (v5550 - v5557)
  t352 = (v5627 - v5634)
  t353 = (extract<31:0>(v5646) & extract<31:0>(v5574))
  t354 = extract<31:0>(v5835)
  t355 = (v5837 & 0xffffff)
  t356 = (v5850 & 0x5587f4)
  t357 = (v5853 + v5853)
  t358 = (0x5587f4 + extract<31:0>(v5835))
  t359 = (v5870 & 0xffffff)
  t360 = -(v5861)
  t361 = (v5887 + extract<31:0>(v5835))
  t362 = (v5896 + 0x5587f4)
  t363 = (v5905 & 0xffffff)
  t364 = extract<31:0>(v5924)
  t365 = (v5931 & 0xffffff)
  t366 = (extract<31:0>(v5946) & 0xff88b72e)
  t367 = (v5914 - v5879)
  t368 = (v5879 - v5840)
  t369 = ((extract<31:0>(v5924) + 0xffc45b97) + zext<?>(v5980))
  t370 = (v5986 - v5953)
  t371 = (v5997 - extract<31:0>(v5976))
  t372 = (v6006 & 0xffffff)
  t373 = (v5986 & 0xffffff)
  t374 = (extract<31:0>(v6058) & 0x1a615)
  t375 = (v6031 - v6039)
  t376 = (v5953 | extract<31:0>(v5976))
  t377 = -(v6090)
  t378 = (v6098 & 0xffffff)
  t379 = (extract<31:0>(v6121) & extract<31:0>(v5976))
  t380 = (v6123 | extract<31:0>(v6088))
  t381 = (v6131 + v6065)
  t382 = (v6039 - v5934)
  t383 = (extract<31:0>(v6156) - v6139)
  t384 = (v6181 + 0xffffd30a)
  t385 = extract<63:56>(v6293)
  t386 = extract<55:48>(v6293)
  t387 = extract<47:40>(v6293)
  t388 = extract<39:32>(v6293)
  t389 = extract<31:24>(v6293)
  t390 = extract<23:16>(v6293)
  t391 = extract<15:8>(v6293)
  t392 = extract<63:56>(v6366)
  t393 = extract<55:48>(v6366)
  t394 = extract<47:40>(v6366)
  t395 = extract<39:32>(v6366)
  t396 = extract<31:24>(v6366)
  t397 = extract<23:16>(v6366)
  t398 = extract<15:8>(v6366)
  t399 = (((v7074 == 0) ? 0x1 : 0x0) | 0x1)
  t400 = zext<?>(v7114)
  t401 = (v7115 & 0x1)
  t402 = extract<63:56>(v7038)
  t403 = extract<55:48>(v7038)
  t404 = extract<47:40>(v7038)
  t405 = extract<39:32>(v7038)
  t406 = extract<31:24>(v7038)
  t407 = extract<23:16>(v7038)
  t408 = extract<15:8>(v7038)
  t409 = extract<63:56>(v7149)
  t410 = extract<55:48>(v7149)
  t411 = extract<47:40>(v7149)
  t412 = extract<39:32>(v7149)
  t413 = extract<31:24>(v7149)
  t414 = extract<23:16>(v7149)
  t415 = extract<15:8>(v7149)
  t416 = extract<63:56>(v7169)
  t417 = extract<55:48>(v7169)
  t418 = extract<47:40>(v7169)
  t419 = extract<39:32>(v7169)
  t420 = extract<31:24>(v7169)
  t421 = extract<23:16>(v7169)
  t422 = extract<15:8>(v7169)
  t423 = extract<63:56>(v7542)
  t424 = extract<55:48>(v7542)
  t425 = extract<47:40>(v7542)
  t426 = extract<39:32>(v7542)
  t427 = extract<31:24>(v7542)
  t428 = extract<23:16>(v7542)
  t429 = extract<15:8>(v7542)
  t430 = (v7618 & extract<31:0>(v5057))
  t431 = extract<31:0>(v7646)
  t432 = (v7719 - 0x23dd0015)
  t433 = (extract<31:0>(v7801) - 0xac3b5d78)
  t434 = extract<63:56>(v8176)
  t435 = extract<55:48>(v8176)
  t436 = extract<47:40>(v8176)
  t437 = extract<39:32>(v8176)
  t438 = extract<31:24>(v8176)
  t439 = extract<23:16>(v8176)
  t440 = extract<15:8>(v8176)
  t441 = extract<63:56>(v8152)
  t442 = extract<55:48>(v8152)
  t443 = extract<47:40>(v8152)
  t444 = extract<31:24>(v8152)
  t445 = extract<23:16>(v8152)
  t446 = extract<15:8>(v8152)
  t447 = extract<63:56>(v8160)
  t448 = extract<55:48>(v8160)
  t449 = extract<47:40>(v8160)
  t450 = extract<31:24>(v8160)
  t451 = extract<23:16>(v8160)
  t452 = extract<15:8>(v8160)
  t453 = extract<63:56>(v8190)
  t454 = extract<55:48>(v8190)
  t455 = extract<47:40>(v8190)
  t456 = extract<39:32>(v8190)
  t457 = extract<31:24>(v8190)
  t458 = extract<23:16>(v8190)
  t459 = extract<15:8>(v8190)
  t460 = extract<7:0>(v8423)
  t461 = (0x2 * extract<7:0>(v8423))
  t462 = (0x3 * extract<7:0>(v8423))
  t463 = (0x4 * extract<7:0>(v8423))
  t464 = (0x5 * extract<7:0>(v8423))
  t465 = (0x6 * extract<7:0>(v8423))
  t466 = (0x7 * extract<7:0>(v8423))
  t467 = (0x8 * extract<7:0>(v8423))
  t468 = (0x9 * extract<7:0>(v8423))
  t469 = (0xa * extract<7:0>(v8423))
  t470 = (0xb * extract<7:0>(v8423))
  t471 = (0xc * extract<7:0>(v8423))
  t472 = (0xd * extract<7:0>(v8423))
  t473 = (0xe * extract<7:0>(v8423))
  t474 = (0xf * extract<7:0>(v8423))
  t475 = (0x10 * extract<7:0>(v8423))
  t476 = (0x11 * extract<7:0>(v8423))
  t477 = (0x12 * extract<7:0>(v8423))
  t478 = (0x13 * extract<7:0>(v8423))
  t479 = (0x14 * extract<7:0>(v8423))
  t480 = (0x15 * extract<7:0>(v8423))
  t481 = (0x16 * extract<7:0>(v8423))
  t482 = (0x17 * extract<7:0>(v8423))
  t483 = (0x18 * extract<7:0>(v8423))
  t484 = (0x19 * extract<7:0>(v8423))
  t485 = (0x1a * extract<7:0>(v8423))
  t486 = (0x1b * extract<7:0>(v8423))
  t487 = (0x1c * extract<7:0>(v8423))
  t488 = (0x1d * extract<7:0>(v8423))
  t489 = (0x1e * extract<7:0>(v8423))
  t490 = (0x1f * extract<7:0>(v8423))
  t491 = (0x20 * extract<7:0>(v8423))
  t492 = (0x21 * extract<7:0>(v8423))
  t493 = (0x22 * extract<7:0>(v8423))
  t494 = (0x23 * extract<7:0>(v8423))
  t495 = (0x24 * extract<7:0>(v8423))
  t496 = (0x25 * extract<7:0>(v8423))
  t497 = (0x26 * extract<7:0>(v8423))
  t498 = (0x27 * extract<7:0>(v8423))
  t499 = (0x28 * extract<7:0>(v8423))
  t500 = (0x29 * extract<7:0>(v8423))
  t501 = (0x2a * extract<7:0>(v8423))
  t502 = (0x2b * extract<7:0>(v8423))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14226a8ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140df7798: mov rbp, rsp
    rbp = v2796;

    // 0x140df77a2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140df77ad: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140df77b6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140df77c5: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140df77d1: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140df77d9: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x140df77f4: mov rdx, rsi
    rdx = v2891;

    // 0x140df7802: mov rsi, rax
    rsi = v2870;

    // 0x140df7805: sub rsi, r9
    rsi = t1;

    // 0x140df7815: add rcx, rsi
    rcx = t2;

    // 0x140df7822: add r8, rcx
    r8 = t3;

    // 0x140df7832: add rax, rdi
    rax = t4;

    // 0x140df7835: neg rax
    rax = t5;

    // 0x140df7838: add rax, rbp
    rax = t6;

    // 0x140df783b: add rax, -0x178
    rax = t7;

    // 0x140df784b: add r10, rax
    r10 = t8;

    // 0x140df784e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140df7861: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140df7870: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140df787f: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140df788b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140df789a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140df78a9: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2742;

    // 0x140df78bf: mov r14, rax
    r14 = v3080;

    // 0x140df78c2: xor r14, rbx
    r14 = v3082;

    // 0x140df78c9: mov rcx, r14
    rcx = v3093;

    // 0x140df78d0: mov r8, r14
    r8 = v3093;

    // 0x140df78e7: mov r15, rax
    r15 = v3080;

    // 0x140df78ea: xor r15, r14
    r15 = v3129;

    // 0x140df78f1: mov rcx, r15
    rcx = v3140;

    // 0x140df78ff: mov r12, r15
    r12 = v3140;

    // 0x140df793d: mov r14, rax
    r14 = v3080;

    // 0x140df7940: xor r14, rbx
    r14 = v3228;

    // 0x140df7947: mov rcx, r14
    rcx = v3250;

    // 0x140df794e: mov r15, r14
    r15 = v3250;

    // 0x140df7981: xor rax, r12
    rax = v3323;

    // 0x140df7988: mov rcx, rax
    rcx = v3332;

    // 0x140df798f: mov r15, rax
    r15 = v3332;

    // 0x140df79be: add rdi, rsi
    rdi = t9;

    // 0x140df79cb: add rcx, rdi
    rcx = t10;

    // 0x140df79d1: imul r10, r12
    r10 = v2988;

    // 0x140df79d5: add rcx, r10
    rcx = t11;

    // 0x140df79d8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2891;

    // 0x140df7a0d: mov rdx, r11
    rdx = v2872;

    // 0x140df7a1e: mov r11, rax
    r11 = v3512;

    // 0x140df7a21: mov rax, qword ptr [rbp - 0x20]
    rax = v2857;

    // 0x140df7a66: sub rsi, rcx
    rsi = v3585;

    // 0x140df7a76: imul r9, r12
    r9 = v3573;

    // 0x140df7a80: add r10, rcx
    r10 = v3623;

    // 0x140df7a87: add r10, rdi
    r10 = v3631;

    // 0x140df7a98: mov rax, rdx
    rax = v3497;

    // 0x140df7aab: mov r15, rax
    r15 = v3664;

    // 0x140df7add: add rax, rsi
    rax = v3723;

    // 0x140df7aee: mov rax, qword ptr [rbp - 0xb8]
    rax = v3026;

    // 0x140df7af5: mov rdi, rax
    rdi = v3756;

    // 0x140df7af8: xor rdi, rsi
    rdi = v3754;

    // 0x140df7aff: mov rcx, rdi
    rcx = v3767;

    // 0x140df7b06: mov r14, rdi
    r14 = v3767;

    // 0x140df7b1a: mov r10, rax
    r10 = v3756;

    // 0x140df7b1d: xor r10, r9
    r10 = v3796;

    // 0x140df7b24: mov rcx, r10
    rcx = v3807;

    // 0x140df7b2b: mov rdx, r10
    rdx = v3807;

    // 0x140df7b4d: mov rdi, rax
    rdi = v3756;

    // 0x140df7b50: xor rdi, rsi
    rdi = v3858;

    // 0x140df7b57: mov rcx, rdi
    rcx = v3869;

    // 0x140df7b5e: mov r10, rdi
    r10 = v3869;

    // 0x140df7baf: mov r10, rax
    r10 = v3756;

    // 0x140df7bb2: xor r10, rdi
    r10 = v3979;

    // 0x140df7bb9: mov rcx, r10
    rcx = v3990;

    // 0x140df7bc0: mov r14, r10
    r14 = v3990;

    // 0x140df7c04: mov rdi, rax
    rdi = v3756;

    // 0x140df7c07: xor rdi, rsi
    rdi = v4083;

    // 0x140df7c0e: mov rcx, rdi
    rcx = v4094;

    // 0x140df7c15: mov r10, rdi
    r10 = v4094;

    // 0x140df7c52: mov rdi, r13
    rdi = v3078;

    // 0x140df7c5c: mov rcx, rdi
    rcx = v4196;

    // 0x140df7c63: mov rsi, rdi
    rsi = v4196;

    // 0x140df7c7e: mov rdi, r13
    rdi = v3078;

    // 0x140df7c88: mov rcx, rdi
    rcx = v4247;

    // 0x140df7c8f: mov r10, rdi
    r10 = v4247;

    // 0x140df7cb3: mov rbx, r11
    rbx = v3514;

    // 0x140df7cc6: sub rdx, r9
    rdx = v4333;

    // 0x140df7cf6: mov r10, r13
    r10 = v3078;

    // 0x140df7d00: mov rcx, r10
    rcx = v4401;

    // 0x140df7d07: mov r14, r10
    r14 = v4401;

    // 0x140df7d4c: mov r14, r13
    r14 = v3078;

    // 0x140df7d56: mov rcx, r14
    rcx = v4515;

    // 0x140df7d5d: mov r15, r14
    r15 = v4515;

    // 0x140df7da3: mov rcx, r13
    rcx = v4609;

    // 0x140df7daa: mov r11, r13
    r11 = v4609;

    // 0x140df7db6: mov r14, rax
    r14 = v4638;

    // 0x140df7dd1: add rdx, r9
    rdx = v4307;

    // 0x140df7dd4: mov rax, r11
    rax = v4669;

    // 0x140df7dd7: sub rax, rdx
    rax = v4695;

    // 0x140df7de4: mov r11, qword ptr [rbp - 0x90]
    r11 = v3013;

    // 0x140df7deb: mov r10, r11
    r10 = v4707;

    // 0x140df7dee: xor r10, r9
    r10 = t12;

    // 0x140df7df1: imul r10, r9
    r10 = t13;

    // 0x140df7df5: mov rcx, r10
    rcx = v4718;

    // 0x140df7df8: shr rcx, 0x3c
    rcx = t14;

    // 0x140df7dfc: mov rsi, r10
    rsi = v4718;

    // 0x140df7dff: shr rsi, 0x20
    rsi = t15;

    // 0x140df7e03: shr rsi, cl
    rsi = t16;

    // 0x140df7e13: xor rsi, r10
    rsi = t17;

    // 0x140df7e16: imul rsi, r9
    rsi = t18;

    // 0x140df7e24: mov r10, r11
    r10 = v4707;

    // 0x140df7e27: mov r15, r11
    r15 = v4707;

    // 0x140df7e2a: xor r10, r9
    r10 = t19;

    // 0x140df7e2d: imul r10, r9
    r10 = t20;

    // 0x140df7e31: mov rcx, r10
    rcx = v4781;

    // 0x140df7e34: shr rcx, 0x3c
    rcx = t21;

    // 0x140df7e38: mov rax, r10
    rax = v4781;

    // 0x140df7e3b: shr rax, 0x20
    rax = t22;

    // 0x140df7e3f: shr rax, cl
    rax = t23;

    // 0x140df7e42: xor rax, r10
    rax = t24;

    // 0x140df7e45: imul rax, r9
    rax = t25;

    // 0x140df7e4d: xor rsi, rax
    rsi = t26;

    // 0x140df7e5c: xor r9, rsi
    r9 = t27;

    // 0x140df7e66: sete cl
    rcx = t28;

    // 0x140df7e69: mov r11d, ecx
    r11 = t29;

    // 0x140df7e79: mov r9, r15
    r9 = v4772;

    // 0x140df7e7c: xor r9, rsi
    r9 = t30;

    // 0x140df7e7f: imul r9, rsi
    r9 = t31;

    // 0x140df7e83: mov rcx, r9
    rcx = v4882;

    // 0x140df7e86: shr rcx, 0x3c
    rcx = t32;

    // 0x140df7e8a: mov r10, r9
    r10 = v4882;

    // 0x140df7e8d: shr r10, 0x20
    r10 = t33;

    // 0x140df7e91: shr r10, cl
    r10 = t34;

    // 0x140df7e94: xor r10, r9
    r10 = t35;

    // 0x140df7e97: imul r10, rsi
    r10 = t36;

    // 0x140df7e9b: mov esi, r11d
    rsi = t29;

    // 0x140df7ea0: xor r10, rax
    r10 = t37;

    // 0x140df7eaf: xor r9, r10
    r9 = t38;

    // 0x140df7eb9: sete cl
    rcx = t39;

    // 0x140df7ebc: mov ebx, ecx
    rbx = t40;

    // 0x140df7ecb: mov r10, r15
    r10 = v4772;

    // 0x140df7ece: xor r10, r9
    r10 = t41;

    // 0x140df7ed1: imul r10, r9
    r10 = t42;

    // 0x140df7ed5: mov rcx, r10
    rcx = v4988;

    // 0x140df7ed8: shr rcx, 0x3c
    rcx = t43;

    // 0x140df7edc: mov r14, r10
    r14 = v4988;

    // 0x140df7edf: shr r14, 0x20
    r14 = t44;

    // 0x140df7ee3: shr r14, cl
    r14 = t45;

    // 0x140df7ee6: xor r14, r10
    r14 = t46;

    // 0x140df7ee9: imul r14, r9
    r14 = t47;

    // 0x140df7eed: xor r14, rax
    r14 = t48;

    // 0x140df7efa: xor rcx, r14
    rcx = t49;

    // 0x140df7f0a: sete r9b
    r9 = t50;

    // 0x140df7f12: mov ecx, ebx
    rcx = t40;

    // 0x140df7f14: and ecx, r9d
    rcx = t51;

    // 0x140df7f19: mov r11, rcx
    r11 = v5076;

    // 0x140df7f2d: mov r9, r15
    r9 = v4772;

    // 0x140df7f30: xor r9, rsi
    r9 = t52;

    // 0x140df7f33: imul r9, rsi
    r9 = t53;

    // 0x140df7f37: mov rcx, r9
    rcx = v5107;

    // 0x140df7f3a: shr rcx, 0x3c
    rcx = t54;

    // 0x140df7f3e: mov r10, r9
    r10 = v5107;

    // 0x140df7f41: shr r10, 0x20
    r10 = t55;

    // 0x140df7f45: shr r10, cl
    r10 = t56;

    // 0x140df7f48: xor r10, r9
    r10 = t57;

    // 0x140df7f4b: imul r10, rsi
    r10 = t58;

    // 0x140df7f4f: xor r10, rax
    r10 = t59;

    // 0x140df7f59: add rdi, rdx
    rdi = v4687;

    // 0x140df7f5c: mov rax, r10
    rax = v5147;

    // 0x140df7f5f: sub rax, rdi
    rax = v5173;

    // 0x140df7f6c: add rsi, rax
    rsi = t60;

    // 0x140df7f79: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3080;

    // 0x140df7f80: xor rdx, rax
    rdx = v5193;

    // 0x140df7f87: mov rcx, rdx
    rcx = v5204;

    // 0x140df7f8e: mov r9, rdx
    r9 = v5204;

    // 0x140df7fad: mov r11, qword ptr [rbp - 0x38]
    r11 = v2891;

    // 0x140df7fc8: sub rdx, r8
    rdx = v5279;

    // 0x140df7fd6: sub r9, rdi
    r9 = v5244;

    // 0x140df7fd9: sub r9, rsi
    r9 = v5306;

    // 0x140df7fdc: sub r9, rdx
    r9 = v5314;

    // 0x140df7fe9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3039;

    // 0x140df7fed: mov r15, rbx
    r15 = v5332;

    // 0x140df7ff0: xor r15, r10
    r15 = t61;

    // 0x140df7ff3: imul r15, r10
    r15 = t62;

    // 0x140df7ff7: mov rcx, r15
    rcx = v5343;

    // 0x140df7ffa: shr rcx, 0x3c
    rcx = t63;

    // 0x140df7ffe: mov r14, r15
    r14 = v5343;

    // 0x140df8001: shr r14, 0x20
    r14 = t64;

    // 0x140df8005: shr r14, cl
    r14 = t65;

    // 0x140df8015: xor r14, r15
    r14 = t66;

    // 0x140df8018: imul r14, r10
    r14 = t67;

    // 0x140df8026: mov r15, rbx
    r15 = v5332;

    // 0x140df8029: xor r15, r10
    r15 = t68;

    // 0x140df802c: imul r15, r10
    r15 = t69;

    // 0x140df8030: mov rcx, r15
    rcx = v5404;

    // 0x140df8033: shr rcx, 0x3c
    rcx = t70;

    // 0x140df8037: mov r9, r15
    r9 = v5404;

    // 0x140df803a: shr r9, 0x20
    r9 = t71;

    // 0x140df803e: shr r9, cl
    r9 = t72;

    // 0x140df8041: xor r9, r15
    r9 = t73;

    // 0x140df8044: imul r9, r10
    r9 = t74;

    // 0x140df8056: xor r14, r9
    r14 = t75;

    // 0x140df8069: sete r10b
    r10 = t76;

    // 0x140df8077: mov r15, rbx
    r15 = v5332;

    // 0x140df807a: xor r15, r14
    r15 = t77;

    // 0x140df807d: imul r15, r14
    r15 = t78;

    // 0x140df8081: mov rcx, r15
    rcx = v5503;

    // 0x140df8084: shr rcx, 0x3c
    rcx = t79;

    // 0x140df8088: mov r12, r15
    r12 = v5503;

    // 0x140df808b: shr r12, 0x20
    r12 = t80;

    // 0x140df808f: shr r12, cl
    r12 = t81;

    // 0x140df8092: xor r12, r15
    r12 = t82;

    // 0x140df8095: imul r12, r14
    r12 = t83;

    // 0x140df809c: xor r12, r9
    r12 = t84;

    // 0x140df80af: sete r14b
    r14 = t85;

    // 0x140df80bd: mov r12, rbx
    r12 = v5332;

    // 0x140df80c0: xor r12, r15
    r12 = t86;

    // 0x140df80c3: imul r12, r15
    r12 = t87;

    // 0x140df80c7: mov rcx, r12
    rcx = v5587;

    // 0x140df80ca: shr rcx, 0x3c
    rcx = t88;

    // 0x140df80ce: mov r13, r12
    r13 = v5587;

    // 0x140df80d1: shr r13, 0x20
    r13 = t89;

    // 0x140df80d5: shr r13, cl
    r13 = t90;

    // 0x140df80d8: xor r13, r12
    r13 = t91;

    // 0x140df80db: imul r13, r15
    r13 = t92;

    // 0x140df80df: xor r13, r9
    r13 = t93;

    // 0x140df80f4: sete cl
    rcx = t94;

    // 0x140df80f7: and ecx, r14d
    rcx = t95;

    // 0x140df80fa: mov r12, rcx
    r12 = v5649;

    // 0x140df8107: mov r11, rbx
    r11 = v5332;

    // 0x140df810a: xor r11, r14
    r11 = t96;

    // 0x140df810d: imul r11, r14
    r11 = t97;

    // 0x140df8111: mov rcx, r11
    rcx = v5669;

    // 0x140df8114: shr rcx, 0x3c
    rcx = t98;

    // 0x140df8118: mov r15, r11
    r15 = v5669;

    // 0x140df811b: shr r15, 0x20
    r15 = t99;

    // 0x140df811f: shr r15, cl
    r15 = t100;

    // 0x140df8129: xor r15, r11
    r15 = t101;

    // 0x140df812c: imul r15, r14
    r15 = t102;

    // 0x140df8130: xor r15, r9
    r15 = t103;

    // 0x140df8133: sub r15, rdi
    r15 = v5727;

    // 0x140df8136: sub r15, rsi
    r15 = v5734;

    // 0x140df8139: sub r15, rdx
    r15 = v5742;

    // 0x140df813c: sub r15, rax
    r15 = v5750;

    // 0x140df8149: add rcx, r15
    rcx = t104;

    // 0x140df814c: add r8, qword ptr [rbp - 0xd0]
    r8 = v2818;

    // 0x140df8153: add r8, rdx
    r8 = v5776;

    // 0x140df8156: add r8, rax
    r8 = v5784;

    // 0x140df816a: add rax, rcx
    rax = v5802;

    // 0x140df8179: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2844;

    // 0x140df8180: mov r9d, r8d
    r9 = t105;

    // 0x140df8183: and r9d, esi
    r9 = t106;

    // 0x140df818c: mov eax, r8d
    rax = t107;

    // 0x140df818f: and eax, r10d
    rax = t108;

    // 0x140df8192: add eax, eax
    rax = t109;

    // 0x140df8194: add r10d, r8d
    r10 = t110;

    // 0x140df8197: and r10d, esi
    r10 = t111;

    // 0x140df819a: neg eax
    rax = t112;

    // 0x140df819c: add eax, r8d
    rax = t113;

    // 0x140df819f: add eax, 0x5587f4
    rax = t114;

    // 0x140df81a4: and eax, esi
    rax = t115;

    // 0x140df81a6: mov rcx, r8
    rcx = v5835;

    // 0x140df81a9: shr rcx, 0x18
    rcx = t116;

    // 0x140df81ad: mov edx, ecx
    rdx = t117;

    // 0x140df81af: and edx, esi
    rdx = t118;

    // 0x140df81b1: mov rdi, r8
    rdi = v5835;

    // 0x140df81b4: mov r11, r8
    r11 = v5835;

    // 0x140df81b7: shr rdi, 0x17
    rdi = t119;

    // 0x140df81bb: and edi, 0xff88b72e
    rdi = t120;

    // 0x140df81c7: seta r8b
    r8 = t121;

    // 0x140df81ce: adc ecx, 0xffc45b97
    rcx = t122;

    // 0x140df81d4: mov r9d, ecx
    r9 = t122;

    // 0x140df81d7: sub r9d, edi
    r9 = t123;

    // 0x140df81da: sub r9d, r8d
    r9 = t124;

    // 0x140df81dd: mov r10d, r9d
    r10 = t124;

    // 0x140df81e0: shl r9, 0x18
    r9 = t125;

    // 0x140df81e4: or rax, r9
    rax = t126;

    // 0x140df81e7: and r10d, esi
    r10 = t127;

    // 0x140df81ea: and ecx, esi
    rcx = t128;

    // 0x140df81ec: mov r9, r11
    r9 = v5944;

    // 0x140df81ef: mov rsi, r11
    rsi = v5944;

    // 0x140df81f2: shr rsi, 0x30
    rsi = t129;

    // 0x140df81f6: shr r9, 0x2f
    r9 = t130;

    // 0x140df81fa: and r9d, 0x1a615
    r9 = t131;

    // 0x140df8207: seta r11b
    r11 = t132;

    // 0x140df820b: or edi, r8d
    rdi = t133;

    // 0x140df820e: neg edi
    rdi = t134;

    // 0x140df8219: sete r10b
    r10 = t135;

    // 0x140df821d: and r10d, r8d
    r10 = t136;

    // 0x140df8220: or r10d, r11d
    r10 = t137;

    // 0x140df8223: add r10d, r9d
    r10 = t138;

    // 0x140df8228: adc si, 0
    rsi = t139;

    // 0x140df8236: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3643;

    // 0x140df823a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3735;

    // 0x140df8242: sub esi, r10d
    rsi = t140;

    // 0x140df824f: and rcx, rax
    rcx = t141;

    // 0x140df8252: add esi, 0xffffd30a
    rsi = t142;

    // 0x140df8258: shl rsi, 0x30
    rsi = t143;

    // 0x140df825c: or rcx, rsi
    rcx = t144;

    // 0x140df825f: mov rax, rcx
    rax = v6215;

    // 0x140df8286: add rax, rcx
    rax = v6215;

    // 0x140df8289: mov rdx, rax
    rdx = v6240;

    // 0x140df828c: sub rdi, rcx
    rdi = t145;

    // 0x140df828f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4638;

    // 0x140df8296: or rax, qword ptr [rbp - 0x20]
    rax = v4315;

    // 0x140df829a: mov rcx, rax
    rcx = v6260;

    // 0x140df82a4: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x140df82a8: imul rsi, rax
    rsi = t146;

    // 0x140df82ac: add rax, rdi
    rax = t147;

    // 0x140df82b7: sub rdi, rax
    rdi = v6250;

    // 0x140df82ba: add rsi, rdi
    rsi = t148;

    // 0x140df82cc: add rax, rsi
    rax = v6332;

    // 0x140df82d6: add rdx, rax
    rdx = v6248;

    // 0x140df82e0: mov r13, qword ptr [rbp - 0x140]
    r13 = v3499;

    // 0x140df8313: mov rcx, r13
    rcx = v6385;

    // 0x140df831a: mov rax, r13
    rax = v6385;

    // 0x140df8360: mov r10, r13
    r10 = v6385;

    // 0x140df8367: mov r15, r13
    r15 = v6385;

    // 0x140df83e8: mov r14, r13
    r14 = v6385;

    // 0x140df8433: sub rdi, qword ptr [rbp - 0xd8]
    rdi = v6316;

    // 0x140df843a: btr rdx, 0x3f
    rdx = v6776;

    // 0x140df843f: add rdi, rdx
    rdi = t149;

    // 0x140df844e: add rdi, rax
    rdi = v6927;

    // 0x140df8451: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6293;

    // 0x140df8455: sub rsi, qword ptr [rbp - 0xe0]
    rsi = v6966;

    // 0x140df845c: mov rax, rdi
    rax = v6958;

    // 0x140df845f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5289;

    // 0x140df8467: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6366;

    // 0x140df846e: add rdx, rax
    rdx = v6984;

    // 0x140df8471: sub rsi, rax
    rsi = v6968;

    // 0x140df8474: sub rdi, rax
    rdi = v6958;

    // 0x140df8477: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5444;

    // 0x140df8482: add rdx, rsi
    rdx = v6986;

    // 0x140df8485: sub rdi, rsi
    rdi = v7002;

    // 0x140df8488: mov rax, qword ptr [rbp - 0x18]
    rax = v5698;

    // 0x140df8490: add rdi, rdx
    rdi = v7016;

    // 0x140df8493: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5037;

    // 0x140df849a: or rdx, qword ptr [rbp - 0x108]
    rdx = t150;

    // 0x140df84a1: or rax, rcx
    rax = v6978;

    // 0x140df84a4: or rax, r13
    rax = v7010;

    // 0x140df84a7: or rdx, qword ptr [rbp - 0x110]
    rdx = t151;

    // 0x140df84ae: setne cl
    rcx = t152;

    // 0x140df84bf: or cl, bl
    rcx = t153;

    // 0x140df84c1: mov r10, qword ptr [rbp - 0x30]
    r10 = v6260;

    // 0x140df84c8: movzx ecx, cl
    rcx = t154;

    // 0x140df84cb: and ecx, edx
    rcx = t155;

    // 0x140df84cd: or rcx, rax
    rcx = v7119;

    // 0x140df84da: imul rdx, rcx
    rdx = t156;

    // 0x140df84e8: add rsi, rdx
    rsi = t157;

    // 0x140df84eb: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t158;

    // 0x140df84fd: imul rdx, rcx
    rdx = t159;

    // 0x140df850b: add rcx, rdx
    rcx = t160;

    // 0x140df850e: imul rcx, qword ptr [rbp - 0x90]
    rcx = t161;

    // 0x140df8516: mov r8, qword ptr [rbp - 0x128]
    r8 = v4564;

    // 0x140df8524: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3664;

    // 0x140df8536: mov r12, qword ptr [rbp - 0x160]
    r12 = v2673;

    // 0x140df853d: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5814;

    // 0x140df8560: setne cl
    rcx = t162;

    // 0x140df8569: or cl, bl
    rcx = t162;

    // 0x140df8570: mov r14, qword ptr [rbp - 0x88]
    r14 = v5076;

    // 0x140df857a: mov rdx, rcx
    rdx = v7284;

    // 0x140df857d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3026;

    // 0x140df85b2: add rdi, rdx
    rdi = v7313;

    // 0x140df85b5: add rsi, r8
    rsi = v7293;

    // 0x140df85bc: add rdi, rsi
    rdi = v7325;

    // 0x140df85c7: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4289;

    // 0x140df85ce: mov rdx, r9
    rdx = v7356;

    // 0x140df85f1: add rdx, r8
    rdx = v7293;

    // 0x140df85f4: sub rdi, r8
    rdi = v7366;

    // 0x140df85fa: mov r8, qword ptr [rbp - 0x168]
    r8 = v3052;

    // 0x140df8601: imul rsi, r8
    rsi = t163;

    // 0x140df8605: add r8, rdi
    r8 = v7399;

    // 0x140df8608: add rsi, rdi
    rsi = v7401;

    // 0x140df860b: mov rdi, r10
    rdi = v7105;

    // 0x140df8612: add rdx, rdi
    rdx = v7423;

    // 0x140df8615: sub rsi, rdi
    rsi = v7413;

    // 0x140df8618: sub r8, rdi
    r8 = v7405;

    // 0x140df861f: add rdx, rsi
    rdx = v7451;

    // 0x140df8622: sub r8, rsi
    r8 = v7443;

    // 0x140df8629: add r8, rdx
    r8 = v7455;

    // 0x140df8634: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3065;

    // 0x140df864d: add rdx, rsi
    rdx = v7494;

    // 0x140df8650: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3080;

    // 0x140df8657: sub rdi, rsi
    rdi = t164;

    // 0x140df8668: add rsi, rdi
    rsi = v7516;

    // 0x140df866f: add rsi, rdx
    rsi = v7506;

    // 0x140df8684: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2818;

    // 0x140df869d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3514;

    // 0x140df86ac: mov edx, dword ptr [rbp - 0x40]
    rdx = t165;

    // 0x140df86b1: mov r11d, dword ptr [rbp - 0x48]
    r11 = t166;

    // 0x140df86b5: and r11d, dword ptr [rbp - 0x44]
    r11 = t167;

    // 0x140df86c9: add rcx, qword ptr [rbp - 0x120]
    rcx = t168;

    // 0x140df86ff: mov edi, ecx
    rdi = t169;

    // 0x140df8701: sub edi, esi
    rdi = t170;

    // 0x140df872b: shr rcx, 0x20
    rcx = t171;

    // 0x140df872f: sub ecx, esi
    rcx = t172;

    // 0x140df877f: mov rcx, r9
    rcx = v7356;

    // 0x140df87ad: add rsi, rax
    rsi = v7926;

    // 0x140df87b5: sub rax, rsi
    rax = v7897;

    // 0x140df87c2: add rdi, rax
    rdi = v7948;

    // 0x140df87cd: sub rax, rdi
    rax = v7940;

    // 0x140df87d0: add rdx, rax
    rdx = v7920;

    // 0x140df87d7: sub rax, rdx
    rax = v7962;

    // 0x140df87e4: lea r9, [rax + r8]
    r9 = v7990;

    // 0x140df87ed: sub rax, r9
    rax = v7982;

    // 0x140df87fa: add r10, rax
    r10 = v8006;

    // 0x140df8801: sub rax, r10
    rax = v7998;

    // 0x140df8804: add rax, r8
    rax = v7990;

    // 0x140df880c: add rcx, qword ptr [rbp - 0xc8]
    rcx = v2996;

    // 0x140df8813: add rcx, rsi
    rcx = v8040;

    // 0x140df8816: add rcx, rdi
    rcx = v8048;

    // 0x140df8819: add rcx, rdx
    rcx = v8056;

    // 0x140df881c: add rcx, r9
    rcx = v8064;

    // 0x140df881f: add rcx, r10
    rcx = v8072;

    // 0x140df8822: add rcx, rax
    rcx = v8080;

    // 0x140df883c: pop rbp
    rbp = v2057;

    // 0x140398e11: mov rsp, r12
    rsp = v7200;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7038;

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
    rsi = v7149;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7169;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7337;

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
    rdi = v7475;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7542;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b8fb8: mov rax, rcx
    rax = v8140;

    // 0x1401b8fc5: mov r8, rcx
    r8 = v8140;

    // 0x1401b8fc8: imul r8, rdx
    r8 = t173;

    // 0x1401b8fcc: mov r14, r8
    r14 = v8292;

    // 0x1401b8fcf: shr r14, 0x20
    r14 = t174;

    // 0x1401b8fd3: mov rcx, r8
    rcx = v8292;

    // 0x1401b8fd6: shr rcx, 0x3c
    rcx = t175;

    // 0x1401b8fda: shr r14, cl
    r14 = t176;

    // 0x1401b8fdd: xor r14, r8
    r14 = t177;

    // 0x1401b8fe0: imul r14, rdx
    r14 = t178;

    // 0x1401b8fe4: xor r14, rax
    r14 = t179;

    // 0x1401b8ff1: imul rcx, r14
    rcx = t180;

    // 0x1401b8ffc: neg rcx
    rcx = t181;

    // 0x1401b900d: imul rdx, r14
    rdx = t182;

    // 0x1401b9018: neg rdx
    rdx = t183;

    // 0x1401b901b: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x1401b9029: imul r8, r14
    r8 = t184;

    // 0x1401b9037: xor rsi, rax
    rsi = t185;

    // 0x1401b903a: xor rsi, r8
    rsi = t186;

    // 0x1401b903d: movabs rdi, 0xffffffffffff
    rdi = 0xffffffffffff;

    // 0x1401b9047: mov r9, rcx
    r9 = v8355;

    // 0x1401b904a: and r9, rdi
    r9 = 0x0;

    // 0x1401b904d: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401b905b: imul r15, r14
    r15 = t187;

    // 0x1401b9066: sub rax, r15
    rax = t188;

    // 0x1401b9069: mov r8, rsi
    r8 = v8390;

    // 0x1401b906c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t189;
    *(uint8_t*)0x7fff001fee4e = t190;
    *(uint8_t*)0x7fff001fee4d = t191;
    *(uint8_t*)0x7fff001fee4c = t192;
    *(uint8_t*)0x7fff001fee4b = t193;
    *(uint8_t*)0x7fff001fee4a = t194;
    *(uint8_t*)0x7fff001fee49 = t195;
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
    *(uint8_t*)0x7fff001fee77 = t196;
    *(uint8_t*)0x7fff001fee76 = t197;
    *(uint8_t*)0x7fff001fee75 = t198;
    *(uint8_t*)0x7fff001fee74 = t199;
    *(uint8_t*)0x7fff001fee73 = t200;
    *(uint8_t*)0x7fff001fee72 = t201;
    *(uint8_t*)0x7fff001fee71 = t202;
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
    *(uint8_t*)0x7fff001fee97 = t203;
    *(uint8_t*)0x7fff001fee96 = t204;
    *(uint8_t*)0x7fff001fee95 = t205;
    *(uint8_t*)0x7fff001fee94 = t206;
    *(uint8_t*)0x7fff001fee93 = t207;
    *(uint8_t*)0x7fff001fee92 = t208;
    *(uint8_t*)0x7fff001fee91 = t209;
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
    *(uint8_t*)0x7fff001feecf = t210;
    *(uint8_t*)0x7fff001feece = t211;
    *(uint8_t*)0x7fff001feecd = t212;
    *(uint8_t*)0x7fff001feecc = t213;
    *(uint8_t*)0x7fff001feecb = t214;
    *(uint8_t*)0x7fff001feeca = t215;
    *(uint8_t*)0x7fff001feec9 = t216;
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
    *(uint8_t*)0x7fff001fee27 = t217;
    *(uint8_t*)0x7fff001fee26 = t218;
    *(uint8_t*)0x7fff001fee25 = t219;
    *(uint8_t*)0x7fff001fee24 = t220;
    *(uint8_t*)0x7fff001fee23 = t221;
    *(uint8_t*)0x7fff001fee22 = t222;
    *(uint8_t*)0x7fff001fee21 = t223;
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
    *(uint8_t*)0x7fff001fef2f = t224;
    *(uint8_t*)0x7fff001fef2e = t225;
    *(uint8_t*)0x7fff001fef2d = t226;
    *(uint8_t*)0x7fff001fef2c = t227;
    *(uint8_t*)0x7fff001fef2b = t228;
    *(uint8_t*)0x7fff001fef2a = t229;
    *(uint8_t*)0x7fff001fef29 = t230;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t231;
    *(uint8_t*)0x7fff001fef3e = t232;
    *(uint8_t*)0x7fff001fef3d = t233;
    *(uint8_t*)0x7fff001fef3c = t234;
    *(uint8_t*)0x7fff001fef3b = t235;
    *(uint8_t*)0x7fff001fef3a = t236;
    *(uint8_t*)0x7fff001fef39 = t237;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t238;
    *(uint8_t*)0x7fff001fef46 = t239;
    *(uint8_t*)0x7fff001fef45 = t240;
    *(uint8_t*)0x7fff001fef44 = t241;
    *(uint8_t*)0x7fff001fef43 = t242;
    *(uint8_t*)0x7fff001fef42 = t243;
    *(uint8_t*)0x7fff001fef41 = t244;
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
    *(uint8_t*)0x7fff001fef67 = t245;
    *(uint8_t*)0x7fff001fef66 = t246;
    *(uint8_t*)0x7fff001fef65 = t247;
    *(uint8_t*)0x7fff001fef64 = t248;
    *(uint8_t*)0x7fff001fef63 = t249;
    *(uint8_t*)0x7fff001fef62 = t250;
    *(uint8_t*)0x7fff001fef61 = t251;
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
    *(uint8_t*)0x7fff001fef97 = t252;
    *(uint8_t*)0x7fff001fef96 = t253;
    *(uint8_t*)0x7fff001fef95 = t254;
    *(uint8_t*)0x7fff001fef94 = t255;
    *(uint8_t*)0x7fff001fef93 = t256;
    *(uint8_t*)0x7fff001fef92 = t257;
    *(uint8_t*)0x7fff001fef91 = t258;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t259;
    *(uint8_t*)0x7fff001fef9e = t260;
    *(uint8_t*)0x7fff001fef9d = t261;
    *(uint8_t*)0x7fff001fef9c = t262;
    *(uint8_t*)0x7fff001fef9b = t263;
    *(uint8_t*)0x7fff001fef9a = t264;
    *(uint8_t*)0x7fff001fef99 = t265;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t266;
    *(uint8_t*)0x7fff001fefb6 = t267;
    *(uint8_t*)0x7fff001fefb5 = t268;
    *(uint8_t*)0x7fff001fefb4 = t269;
    *(uint8_t*)0x7fff001fefb3 = t270;
    *(uint8_t*)0x7fff001fefb2 = t271;
    *(uint8_t*)0x7fff001fefb1 = t272;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140480e7c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14226a8fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14226a909: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14226a91b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14226a930: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140df7797: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140df77a6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x12;
    *(uint8_t*)0x7fff001fed66 = 0x57;
    *(uint8_t*)0x7fff001fed65 = 0x68;
    *(uint8_t*)0x7fff001fed64 = 0x86;
    *(uint8_t*)0x7fff001fed63 = 0xce;
    *(uint8_t*)0x7fff001fed62 = 0x94;
    *(uint8_t*)0x7fff001fed61 = 0x1b;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x140df77b2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x140df77be: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t280;
    *(uint8_t*)0x7fff001fed96 = t281;
    *(uint8_t*)0x7fff001fed95 = t282;
    *(uint8_t*)0x7fff001fed94 = t283;
    *(uint8_t*)0x7fff001fed93 = t284;
    *(uint8_t*)0x7fff001fed92 = t285;
    *(uint8_t*)0x7fff001fed91 = t286;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x140df77cd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x140df77ed: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa8acb1fa294c4cf0;

    // 0x140df77f7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2891;

    // 0x140df7856: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2996;

    // 0x140df7869: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t287;
    *(uint8_t*)0x7fff001feda6 = t288;
    *(uint8_t*)0x7fff001feda5 = t289;
    *(uint8_t*)0x7fff001feda4 = t290;
    *(uint8_t*)0x7fff001feda3 = t291;
    *(uint8_t*)0x7fff001feda2 = t292;
    *(uint8_t*)0x7fff001feda1 = t293;
    *(uint64_t*)0x7fff001feda0 = v3013;

    // 0x140df7878: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3026;

    // 0x140df7887: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t294;
    *(uint8_t*)0x7fff001fee1e = t295;
    *(uint8_t*)0x7fff001fee1d = t296;
    *(uint8_t*)0x7fff001fee1c = t297;
    *(uint8_t*)0x7fff001fee1b = t298;
    *(uint8_t*)0x7fff001fee1a = t299;
    *(uint8_t*)0x7fff001fee19 = t300;
    *(uint64_t*)0x7fff001fee18 = v3039;

    // 0x140df7893: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t301;
    *(uint8_t*)0x7fff001fecce = t302;
    *(uint8_t*)0x7fff001feccd = t303;
    *(uint8_t*)0x7fff001feccc = t304;
    *(uint8_t*)0x7fff001feccb = t305;
    *(uint8_t*)0x7fff001fecca = t306;
    *(uint8_t*)0x7fff001fecc9 = t307;
    *(uint64_t*)0x7fff001fecc8 = v3052;

    // 0x140df78a2: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t308;
    *(uint8_t*)0x7fff001fecc6 = t309;
    *(uint8_t*)0x7fff001fecc5 = t310;
    *(uint8_t*)0x7fff001fecc4 = t311;
    *(uint8_t*)0x7fff001fecc3 = t312;
    *(uint8_t*)0x7fff001fecc2 = t313;
    *(uint8_t*)0x7fff001fecc1 = t314;
    *(uint64_t*)0x7fff001fecc0 = v3065;

    // 0x140df78f8: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x140df7923: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df7929: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x140df7936: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3080;

    // 0x140df796e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df7974: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x140df79b5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df79bb: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x140df79f7: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfd6af40dbc0f5eef;

    // 0x140df79fa: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140df7a0a: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfd6af40dbc0f5ef0;

    // 0x140df7a14: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3499;

    // 0x140df7a8a: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3643;

    // 0x140df7aae: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x8d;
    *(uint8_t*)0x7fff001fed9e = 0x4f;
    *(uint8_t*)0x7fff001fed9d = 0xfb;
    *(uint8_t*)0x7fff001fed9c = 0xc1;
    *(uint8_t*)0x7fff001fed9b = 0x4e;
    *(uint8_t*)0x7fff001fed9a = 0x30;
    *(uint8_t*)0x7fff001fed99 = 0x83;
    *(uint64_t*)0x7fff001fed98 = v3664;

    // 0x140df7ae0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3735;

    // 0x140df7b72: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x19;
    *(uint8_t*)0x7fff001fecde = 0xb9;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x25;
    *(uint8_t*)0x7fff001fecdb = 0x17;
    *(uint8_t*)0x7fff001fecda = 0x46;
    *(uint8_t*)0x7fff001fecd9 = 0xa7;
    *(uint64_t*)0x7fff001fecd8 = v3909;

    // 0x140df7b97: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf8ebcbf864b8ef83;

    // 0x140df7b9e: mov dword ptr [rbp - 0x64], edi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x140df7be0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8f5b47c2e152232;

    // 0x140df7be7: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x140df7bf7: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x140df7c37: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa81a71d111ce8002;

    // 0x140df7c3d: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x140df7c45: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x140df7ca5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4289;

    // 0x140df7cb8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4315;

    // 0x140df7cdf: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x59;
    *(uint8_t*)0x7fff001fecee = 0x10;
    *(uint8_t*)0x7fff001feced = 0x6;
    *(uint8_t*)0x7fff001fecec = 0x16;
    *(uint8_t*)0x7fff001feceb = 0x5e;
    *(uint8_t*)0x7fff001fecea = 0x64;
    *(uint8_t*)0x7fff001fece9 = 0xea;
    *(uint64_t*)0x7fff001fece8 = v4363;

    // 0x140df7ce9: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140df7d1c: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3514;

    // 0x140df7d35: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x73;
    *(uint8_t*)0x7fff001fecfe = 0x2d;
    *(uint8_t*)0x7fff001fecfd = 0xb1;
    *(uint8_t*)0x7fff001fecfc = 0x1b;
    *(uint8_t*)0x7fff001fecfb = 0x8d;
    *(uint8_t*)0x7fff001fecfa = 0xe9;
    *(uint8_t*)0x7fff001fecf9 = 0xe3;
    *(uint64_t*)0x7fff001fecf8 = v4477;

    // 0x140df7d3f: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140df7d7e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x25;
    *(uint8_t*)0x7fff001fed0e = 0x2b;
    *(uint8_t*)0x7fff001fed0d = 0xfa;
    *(uint8_t*)0x7fff001fed0c = 0x8a;
    *(uint8_t*)0x7fff001fed0b = 0x8;
    *(uint8_t*)0x7fff001fed0a = 0x7c;
    *(uint8_t*)0x7fff001fed09 = 0x8c;
    *(uint64_t*)0x7fff001fed08 = v4564;

    // 0x140df7d8d: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140df7db9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4638;

    // 0x140df7dca: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x28;
    *(uint8_t*)0x7fff001fece6 = 0xe5;
    *(uint8_t*)0x7fff001fece5 = 0xde;
    *(uint8_t*)0x7fff001fece4 = 0x46;
    *(uint8_t*)0x7fff001fece3 = 0xb0;
    *(uint8_t*)0x7fff001fece2 = 0xce;
    *(uint8_t*)0x7fff001fece1 = 0xef;
    *(uint64_t*)0x7fff001fece0 = v4669;

    // 0x140df7e5f: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t315;
    *(uint8_t*)0x7fff001fed26 = t316;
    *(uint8_t*)0x7fff001fed25 = t317;
    *(uint8_t*)0x7fff001fed24 = t318;
    *(uint8_t*)0x7fff001fed23 = t319;
    *(uint8_t*)0x7fff001fed22 = t320;
    *(uint8_t*)0x7fff001fed21 = t321;
    *(uint64_t*)0x7fff001fed20 = v4841;

    // 0x140df7e69: mov r11d, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x140df7e6c: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = t323;
    *(uint32_t*)0x7fff001fede8 = t322;

    // 0x140df7eb2: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t324;
    *(uint8_t*)0x7fff001fed2e = t325;
    *(uint8_t*)0x7fff001fed2d = t326;
    *(uint8_t*)0x7fff001fed2c = t327;
    *(uint8_t*)0x7fff001fed2b = t328;
    *(uint8_t*)0x7fff001fed2a = t329;
    *(uint8_t*)0x7fff001fed29 = t330;
    *(uint64_t*)0x7fff001fed28 = v4947;

    // 0x140df7ebc: mov ebx, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x140df7ebe: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = t332;
    *(uint32_t*)0x7fff001fedf0 = t331;

    // 0x140df7efd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t333;
    *(uint8_t*)0x7fff001fed36 = t334;
    *(uint8_t*)0x7fff001fed35 = t335;
    *(uint8_t*)0x7fff001fed34 = t336;
    *(uint8_t*)0x7fff001fed33 = t337;
    *(uint8_t*)0x7fff001fed32 = t338;
    *(uint8_t*)0x7fff001fed31 = t339;
    *(uint64_t*)0x7fff001fed30 = v5037;

    // 0x140df7f0e: mov dword ptr [rbp - 0x44], r9d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t340;
    *(uint32_t*)0x7fff001fedec = t341;

    // 0x140df7f14: and ecx, r9d
    *(bytes<0>*)<sym> = t342;

    // 0x140df7f1c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5076;

    // 0x140df7f52: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t343;
    *(uint8_t*)0x7fff001fed16 = t344;
    *(uint8_t*)0x7fff001fed15 = t345;
    *(uint8_t*)0x7fff001fed14 = t346;
    *(uint8_t*)0x7fff001fed13 = t347;
    *(uint8_t*)0x7fff001fed12 = t348;
    *(uint8_t*)0x7fff001fed11 = t349;
    *(uint64_t*)0x7fff001fed10 = v5147;

    // 0x140df7fa2: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0xad;
    *(uint8_t*)0x7fff001fed1e = 0xe5;
    *(uint8_t*)0x7fff001fed1d = 0x50;
    *(uint8_t*)0x7fff001fed1c = 0xb7;
    *(uint8_t*)0x7fff001fed1b = 0x72;
    *(uint8_t*)0x7fff001fed1a = 0x2b;
    *(uint8_t*)0x7fff001fed19 = 0xcd;
    *(uint64_t*)0x7fff001fed18 = v5244;

    // 0x140df7fce: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5289;

    // 0x140df804b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5444;

    // 0x140df8066: cmp r14, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x140df80ac: cmp r12, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x140df80ec: cmp r13, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x140df80f7: and ecx, r14d
    *(bytes<0>*)<sym> = t353;

    // 0x140df8125: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5698;

    // 0x140df816d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x3f;
    *(uint8_t*)0x7fff001fed46 = 0x49;
    *(uint8_t*)0x7fff001fed45 = 0x71;
    *(uint8_t*)0x7fff001fed44 = 0xa5;
    *(uint8_t*)0x7fff001fed43 = 0x60;
    *(uint8_t*)0x7fff001fed42 = 0x74;
    *(uint8_t*)0x7fff001fed41 = 0xd8;
    *(uint64_t*)0x7fff001fed40 = v5814;

    // 0x140df8180: mov r9d, r8d
    *(bytes<0>*)<sym> = t354;

    // 0x140df8183: and r9d, esi
    *(bytes<0>*)<sym> = t355;

    // 0x140df818c: mov eax, r8d
    *(bytes<0>*)<sym> = t354;

    // 0x140df818f: and eax, r10d
    *(bytes<0>*)<sym> = t356;

    // 0x140df8192: add eax, eax
    *(bytes<0>*)<sym> = t357;

    // 0x140df8194: add r10d, r8d
    *(bytes<0>*)<sym> = t358;

    // 0x140df8197: and r10d, esi
    *(bytes<0>*)<sym> = t359;

    // 0x140df819a: neg eax
    *(bytes<0>*)<sym> = t360;

    // 0x140df819c: add eax, r8d
    *(bytes<0>*)<sym> = t361;

    // 0x140df819f: add eax, 0x5587f4
    *(bytes<0>*)<sym> = t362;

    // 0x140df81a4: and eax, esi
    *(bytes<0>*)<sym> = t363;

    // 0x140df81ad: mov edx, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x140df81af: and edx, esi
    *(bytes<0>*)<sym> = t365;

    // 0x140df81bb: and edi, 0xff88b72e
    *(bytes<0>*)<sym> = t366;

    // 0x140df81c4: cmp eax, r10d
    *(bytes<0>*)<sym> = t367;

    // 0x140df81cb: cmp r10d, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x140df81ce: adc ecx, 0xffc45b97
    *(bytes<0>*)<sym> = t369;

    // 0x140df81d7: sub r9d, edi
    *(bytes<0>*)<sym> = t370;

    // 0x140df81da: sub r9d, r8d
    *(bytes<0>*)<sym> = t371;

    // 0x140df81e7: and r10d, esi
    *(bytes<0>*)<sym> = t372;

    // 0x140df81ea: and ecx, esi
    *(bytes<0>*)<sym> = t373;

    // 0x140df81fa: and r9d, 0x1a615
    *(bytes<0>*)<sym> = t374;

    // 0x140df8204: cmp r10d, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x140df820b: or edi, r8d
    *(bytes<0>*)<sym> = t376;

    // 0x140df820e: neg edi
    *(bytes<0>*)<sym> = t377;

    // 0x140df8213: test edi, 0xffffff
    *(bytes<0>*)<sym> = t378;

    // 0x140df821d: and r10d, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x140df8220: or r10d, r11d
    *(bytes<0>*)<sym> = t380;

    // 0x140df8223: add r10d, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x140df8226: cmp ecx, edx
    *(bytes<0>*)<sym> = t382;

    // 0x140df823e: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v6168;

    // 0x140df8242: sub esi, r10d
    *(bytes<0>*)<sym> = t383;

    // 0x140df8252: add esi, 0xffffd30a
    *(bytes<0>*)<sym> = t384;

    // 0x140df829d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6260;

    // 0x140df82af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t385;
    *(uint8_t*)0x7fff001fee0e = t386;
    *(uint8_t*)0x7fff001fee0d = t387;
    *(uint8_t*)0x7fff001fee0c = t388;
    *(uint8_t*)0x7fff001fee0b = t389;
    *(uint8_t*)0x7fff001fee0a = t390;
    *(uint8_t*)0x7fff001fee09 = t391;
    *(uint64_t*)0x7fff001fee08 = v6293;

    // 0x140df82c5: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6332;

    // 0x140df82cf: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6347;

    // 0x140df82d9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t392;
    *(uint8_t*)0x7fff001fed4e = t393;
    *(uint8_t*)0x7fff001fed4d = t394;
    *(uint8_t*)0x7fff001fed4c = t395;
    *(uint8_t*)0x7fff001fed4b = t396;
    *(uint8_t*)0x7fff001fed4a = t397;
    *(uint8_t*)0x7fff001fed49 = t398;
    *(uint64_t*)0x7fff001fed48 = v6366;

    // 0x140df8329: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df832f: mov dword ptr [rbp - 0x10], r8d
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140df8335: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df8378: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df8380: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df8395: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x140df839e: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df83ae: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df83fd: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df840a: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df8416: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df8428: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140df84c8: movzx ecx, cl
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x140df84cb: and ecx, edx
    *(bytes<0>*)<sym> = t401;

    // 0x140df8544: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x3f;
    *(uint8_t*)0x7fff001fee46 = 0x49;
    *(uint8_t*)0x7fff001fee45 = 0x71;
    *(uint8_t*)0x7fff001fee44 = 0xa5;
    *(uint8_t*)0x7fff001fee43 = 0x60;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0xd8;
    *(uint64_t*)0x7fff001fee40 = v7202;

    // 0x140df8548: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t402;
    *(uint8_t*)0x7fff001fee4e = t403;
    *(uint8_t*)0x7fff001fee4d = t404;
    *(uint8_t*)0x7fff001fee4c = t405;
    *(uint8_t*)0x7fff001fee4b = t406;
    *(uint8_t*)0x7fff001fee4a = t407;
    *(uint8_t*)0x7fff001fee49 = t408;
    *(uint64_t*)0x7fff001fee48 = v7038;

    // 0x140df854d: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
    *(uint64_t*)0x7fff001feec8 = v7149;

    // 0x140df8555: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v7169;

    // 0x140df85bf: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7337;

    // 0x140df862c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7475;

    // 0x140df8672: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
    *(uint64_t*)0x7fff001fefb0 = v7542;

    // 0x140df86ac: mov edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t331;

    // 0x140df86b1: mov r11d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t322;

    // 0x140df86b5: and r11d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t430;

    // 0x140df86ff: mov edi, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x140df8701: sub edi, esi
    *(bytes<0>*)<sym> = t432;

    // 0x140df8712: mov dword ptr [r12 + 0x198], esi
    *(uint32_t*)0x7fff001fefd8 = 0x23dd0015;

    // 0x140df872f: sub ecx, esi
    *(bytes<0>*)<sym> = t433;

    // 0x140df8742: mov dword ptr [r12 + 0x19c], edx
    *(uint32_t*)0x7fff001fefdc = 0xac3b5d78;

    // 0x140df874a: mov dword ptr [r12 + 0x1a0], 0x5a58c5d4
    *(uint32_t*)0x7fff001fefe0 = 0x5a58c5d4;

    // 0x140df8760: mov qword ptr [r12 + 0x1a4], rax
    *(uint64_t*)0x7fff001fefe4 = v7870;

    // 0x140df878d: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v7901;

    // 0x140398e14: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x140398e19;

    // 0x140398e21: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x140398e25;

    // 0x1401b8fad: push r15
    *(uint8_t*)0x7fff001feff7 = t434;
    *(uint8_t*)0x7fff001feff6 = t435;
    *(uint8_t*)0x7fff001feff5 = t436;
    *(uint8_t*)0x7fff001feff4 = t437;
    *(uint8_t*)0x7fff001feff3 = t438;
    *(uint8_t*)0x7fff001feff2 = t439;
    *(uint8_t*)0x7fff001feff1 = t440;
    *(uint64_t*)0x7fff001feff0 = v8176;

    // 0x1401b8faf: push r14
    *(uint8_t*)0x7fff001fefef = t441;
    *(uint8_t*)0x7fff001fefee = t442;
    *(uint8_t*)0x7fff001fefed = t443;
    *(uint8_t*)0x7fff001fefeb = t444;
    *(uint8_t*)0x7fff001fefea = t445;
    *(uint8_t*)0x7fff001fefe9 = t446;
    *(uint64_t*)0x7fff001fefe8 = v8152;

    // 0x1401b8fb1: push rsi
    *(uint8_t*)0x7fff001fefe7 = t447;
    *(uint8_t*)0x7fff001fefe6 = t448;
    *(uint8_t*)0x7fff001fefe5 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint64_t*)0x7fff001fefe0 = v8160;

    // 0x1401b8fb2: push rdi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8192;

    // 0x1401b8fb3: push rbx
    *(uint8_t*)0x7fff001fefd7 = t453;
    *(uint8_t*)0x7fff001fefd6 = t454;
    *(uint8_t*)0x7fff001fefd5 = t455;
    *(uint8_t*)0x7fff001fefd4 = t456;
    *(uint8_t*)0x7fff001fefd3 = t457;
    *(uint8_t*)0x7fff001fefd2 = t458;
    *(uint8_t*)0x7fff001fefd1 = t459;
    *(uint64_t*)0x7fff001fefd0 = v8190;

    // 0x1401b906c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0x90;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b906e;

    // 0xd71ed4e5153efd6: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t460;
    *(uint8_t*)0xd71ed4e5153efd6 = t460;

    // 0xd71ed4e5153efd8: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t461;
    *(uint8_t*)0xd71ed4e5153efd6 = t461;

    // 0xd71ed4e5153efda: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t462;
    *(uint8_t*)0xd71ed4e5153efd6 = t462;

    // 0xd71ed4e5153efdc: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t463;
    *(uint8_t*)0xd71ed4e5153efd6 = t463;

    // 0xd71ed4e5153efde: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t464;
    *(uint8_t*)0xd71ed4e5153efd6 = t464;

    // 0xd71ed4e5153efe0: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t465;
    *(uint8_t*)0xd71ed4e5153efd6 = t465;

    // 0xd71ed4e5153efe2: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t466;
    *(uint8_t*)0xd71ed4e5153efd6 = t466;

    // 0xd71ed4e5153efe4: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t467;
    *(uint8_t*)0xd71ed4e5153efd6 = t467;

    // 0xd71ed4e5153efe6: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t468;
    *(uint8_t*)0xd71ed4e5153efd6 = t468;

    // 0xd71ed4e5153efe8: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t469;
    *(uint8_t*)0xd71ed4e5153efd6 = t469;

    // 0xd71ed4e5153efea: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t470;
    *(uint8_t*)0xd71ed4e5153efd6 = t470;

    // 0xd71ed4e5153efec: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t471;
    *(uint8_t*)0xd71ed4e5153efd6 = t471;

    // 0xd71ed4e5153efee: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t472;
    *(uint8_t*)0xd71ed4e5153efd6 = t472;

    // 0xd71ed4e5153eff0: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t473;
    *(uint8_t*)0xd71ed4e5153efd6 = t473;

    // 0xd71ed4e5153eff2: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t474;
    *(uint8_t*)0xd71ed4e5153efd6 = t474;

    // 0xd71ed4e5153eff4: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t475;
    *(uint8_t*)0xd71ed4e5153efd6 = t475;

    // 0xd71ed4e5153eff6: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t476;
    *(uint8_t*)0xd71ed4e5153efd6 = t476;

    // 0xd71ed4e5153eff8: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t477;
    *(uint8_t*)0xd71ed4e5153efd6 = t477;

    // 0xd71ed4e5153effa: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t478;
    *(uint8_t*)0xd71ed4e5153efd6 = t478;

    // 0xd71ed4e5153effc: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t479;
    *(uint8_t*)0xd71ed4e5153efd6 = t479;

    // 0xd71ed4e5153effe: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t480;
    *(uint8_t*)0xd71ed4e5153efd6 = t480;

    // 0xd71ed4e5153f000: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t481;
    *(uint8_t*)0xd71ed4e5153efd6 = t481;

    // 0xd71ed4e5153f002: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t482;
    *(uint8_t*)0xd71ed4e5153efd6 = t482;

    // 0xd71ed4e5153f004: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t483;
    *(uint8_t*)0xd71ed4e5153efd6 = t483;

    // 0xd71ed4e5153f006: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t484;
    *(uint8_t*)0xd71ed4e5153efd6 = t484;

    // 0xd71ed4e5153f008: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t485;
    *(uint8_t*)0xd71ed4e5153efd6 = t485;

    // 0xd71ed4e5153f00a: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t486;
    *(uint8_t*)0xd71ed4e5153efd6 = t486;

    // 0xd71ed4e5153f00c: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t487;
    *(uint8_t*)0xd71ed4e5153efd6 = t487;

    // 0xd71ed4e5153f00e: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t488;
    *(uint8_t*)0xd71ed4e5153efd6 = t488;

    // 0xd71ed4e5153f010: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t489;
    *(uint8_t*)0xd71ed4e5153efd6 = t489;

    // 0xd71ed4e5153f012: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t490;
    *(uint8_t*)0xd71ed4e5153efd6 = t490;

    // 0xd71ed4e5153f014: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t491;
    *(uint8_t*)0xd71ed4e5153efd6 = t491;

    // 0xd71ed4e5153f016: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t492;
    *(uint8_t*)0xd71ed4e5153efd6 = t492;

    // 0xd71ed4e5153f018: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t493;
    *(uint8_t*)0xd71ed4e5153efd6 = t493;

    // 0xd71ed4e5153f01a: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t494;
    *(uint8_t*)0xd71ed4e5153efd6 = t494;

    // 0xd71ed4e5153f01c: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t495;
    *(uint8_t*)0xd71ed4e5153efd6 = t495;

    // 0xd71ed4e5153f01e: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t496;
    *(uint8_t*)0xd71ed4e5153efd6 = t496;

    // 0xd71ed4e5153f020: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t497;
    *(uint8_t*)0xd71ed4e5153efd6 = t497;

    // 0xd71ed4e5153f022: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t498;
    *(uint8_t*)0xd71ed4e5153efd6 = t498;

    // 0xd71ed4e5153f024: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t499;
    *(uint8_t*)0xd71ed4e5153efd6 = t499;

    // 0xd71ed4e5153f026: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t500;
    *(uint8_t*)0xd71ed4e5153efd6 = t500;

    // 0xd71ed4e5153f028: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t501;
    *(uint8_t*)0xd71ed4e5153efd6 = t501;

    // 0xd71ed4e5153f02a: add byte ptr [rax], al
    *(uint8_t*)0xd71ed4e5153efd6 = t502;
    *(uint8_t*)0xd71ed4e5153efd6 = t502;
```
