# Devirtualized pseudocode — chain driver_14049935e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049935e` |
| seed | `0xb55b9c86111ea8e0` |
| insns_emulated | `4000` |
| expected_insns | `1093` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c02` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1067 |
| raw mem_writes | 6812 |
| stmts after lifting | 2347 |
| constant-only writes before fold | 1191 |
| constant-only writes after fold  | 1191 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 681 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c04
```

## CSE common sub-expressions

```
    t1 = (v3767 & v3765)
    t2 = (v3796 >> 0x17)
    t3 = (v3798 & v3765)
    t4 = (v3763 >> 0x2e)
    t5 = (v3923 & v3966)
    t6 = (v4004 >> 0x24)
    t7 = (v3900 >> 0x23)
    t8 = zext<?>(v4155)
    t9 = (v3925 & v4172)
   t10 = zext<?>(v4189)
   t11 = (v4190 << 0x24)
   t12 = (v4198 | v4174)
   t13 = (v4434 - v4205)
   t14 = (v4492 - v4205)
   t15 = (v4500 - v4477)
   t16 = (v4516 + v4508)
   t17 = (v4477 + v4441)
   t18 = (v4534 + v4526)
   t19 = zext<?>(v4552)
   t20 = zext<?>(v4555)
   t21 = zext<?>(v4563)
   t22 = zext<?>(v4566)
   t23 = (v4574 >> 0x1c)
   t24 = zext<?>(v4596)
   t25 = zext<?>(v4599)
   t26 = zext<?>(v4615)
   t27 = zext<?>(v4624)
   t28 = (v4616 << 0x1c)
   t29 = (v4567 | v4632)
   t30 = (v4646 >> 0x38)
   t31 = concat(extract<63:8>(v4648), (extract<7:0>(v4648) + zext<?>(v4657)))
   t32 = (v4671 & v4639)
   t33 = zext<?>(v4681)
   t34 = (v4682 << 0x38)
   t35 = (v4673 | v4684)
   t36 = (v4819 - v4698)
   t37 = (v5724 ^ v5722)
   t38 = (v5726 * v5722)
   t39 = (v5737 >> 0x3c)
   t40 = (v5746 >> 0x20)
   t41 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
   t42 = (v5755 ^ v5733)
   t43 = (v5774 * v5722)
   t44 = (v5787 ^ v5785)
   t45 = (v5789 * v5785)
   t46 = (v5800 >> 0x3c)
   t47 = (v5809 >> 0x20)
   t48 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t49 = (v5818 ^ v5796)
   t50 = (v5825 * v5785)
   t51 = (v5781 ^ v5832)
   t52 = (v5845 ^ v5843)
   t53 = (v5847 * v5843)
   t54 = (v5858 >> 0x3c)
   t55 = (v5867 >> 0x20)
   t56 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
   t57 = (v5883 ^ v5836)
   t58 = (v5876 ^ v5854)
   t59 = (v5892 * v5843)
   t60 = (v5899 ^ v5832)
   t61 = (v5910 ^ v5903)
   t62 = (v5912 | v5885)
   t63 = concat(0x0, ((v5975 == 1) ? 0x1 : 0x0))
   t64 = (v5981 ^ v5979)
   t65 = (v5983 * v5979)
   t66 = (v5994 >> 0x3c)
   t67 = (v6003 >> 0x20)
   t68 = (v6005 >> (zext<64>(extract<7:0>(v5996)) & 0x3f))
   t69 = concat(0x0, (((v5975 == 1) ? 0x1 : 0x0) & 0x1))
   t70 = (v6012 ^ v5990)
   t71 = (v6026 * v5979)
   t72 = (v6033 ^ v5832)
   t73 = concat(0x0, ((v6059 == 1) ? 0x1 : 0x0))
   t74 = (v6067 ^ v6065)
   t75 = (v6069 * v6065)
   t76 = (v6080 >> 0x3c)
   t77 = (v6089 >> 0x20)
   t78 = (v6091 >> (zext<64>(extract<7:0>(v6082)) & 0x3f))
   t79 = zext<?>(v6106)
   t80 = zext<?>(v6109)
   t81 = (v6098 ^ v6076)
   t82 = (v6117 * v6065)
   t83 = (v6124 ^ v5832)
   t84 = (v6128 - v5766)
   t85 = (v6135 - v5966)
   t86 = (v6153 ^ v6151)
   t87 = (v6155 * v6151)
   t88 = (v6166 >> 0x3c)
   t89 = (v6175 >> 0x20)
   t90 = (v6177 >> (zext<64>(extract<7:0>(v6168)) & 0x3f))
   t91 = (v6191 + v6143)
   t92 = (v6184 ^ v6162)
   t93 = (v6201 * v6151)
   t94 = (v6214 ^ v6212)
   t95 = (v6216 * v6212)
   t96 = (v6227 >> 0x3c)
   t97 = (v6236 >> 0x20)
   t98 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
   t99 = (v6245 ^ v6223)
  t100 = (v6252 * v6212)
  t101 = (v6259 ^ v6208)
  t102 = (v6270 ^ v6263)
  t103 = (v6281 ^ v6279)
  t104 = (v6283 * v6279)
  t105 = (v6294 >> 0x3c)
  t106 = (v6303 >> 0x20)
  t107 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
  t108 = (v6312 ^ v6290)
  t109 = (v6319 * v6279)
  t110 = (v6326 ^ v6208)
  t111 = (v6337 ^ v6330)
  t112 = (v6193 * v6110)
  t113 = (v5966 + v6346)
  t114 = (v6361 + v5766)
  t115 = (v6371 - v6363)
  t116 = (v6339 | v6272)
  t117 = concat(0x5d26c6, ((v6403 == 1) ? 0x1 : 0x0))
  t118 = (v6409 ^ v6407)
  t119 = (v6411 * v6407)
  t120 = (v6422 >> 0x3c)
  t121 = (v6431 >> 0x20)
  t122 = (v6433 >> (zext<64>(extract<7:0>(v6424)) & 0x3f))
  t123 = concat(0x5d26c6, (((v6403 == 1) ? 0x1 : 0x0) & 0x1))
  t124 = (v6440 ^ v6418)
  t125 = (v6454 * v6407)
  t126 = (v6461 ^ v6208)
  t127 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
  t128 = (v4804 ^ v6493)
  t129 = (v6495 * v6493)
  t130 = (v6506 >> 0x3c)
  t131 = (v6515 >> 0x20)
  t132 = (v6517 >> (zext<64>(extract<7:0>(v6508)) & 0x3f))
  t133 = zext<?>(v6532)
  t134 = zext<?>(v6535)
  t135 = (v6524 ^ v6502)
  t136 = (v6543 * v6493)
  t137 = (v6550 ^ v6208)
  t138 = (v6572 - v5766)
  t139 = (v6574 - v5966)
  t140 = (v6582 - v6346)
  t141 = (v6590 - v6394)
  t142 = (v6606 + v6598)
  t143 = (v6363 + v4711)
  t144 = (v6616 + v6394)
  t145 = (v6632 + v6624)
  t146 = (v6608 * v6536)
  t147 = (v6634 + v6642)
  t148 = concat(extract<63:8>(v6642), 0x0)
  t149 = concat(extract<63:8>(v6642), 0x10)
  t150 = (v6696 - v6698)
  t151 = (v6721 * v6700)
  t152 = -(v6698)
  t153 = (v6728 + v6698)
  t154 = (v6758 - v6728)
  t155 = (v6700 - v6728)
  t156 = (v6766 + v6786)
  t157 = (v6798 - v6786)
  t158 = (v6800 * v6536)
  t159 = (v6819 + v6790)
  t160 = (v6842 - v6844)
  t161 = concat(extract<63:8>(v6823), 0x0)
  t162 = concat(extract<63:8>(v6823), 0x10)
  t163 = (v6890 * v6872)
  t164 = (v6892 + v6844)
  t165 = (v6931 * v6938)
  t166 = (v6951 | v6110)
  t167 = (v6965 * v6938)
  t168 = (v6973 * v6971)
  t169 = (v6975 + v6940)
  t170 = (v6987 * v6938)
  t171 = (v6967 * v7147)
  t172 = (v6989 + v7149)
  t173 = (v7193 * v7195)
  t174 = (v7197 + v7149)
  t175 = (v6979 + v7209)
  t176 = (v7201 - v7209)
  t177 = (v7221 * v6536)
  t178 = (v7229 + v7213)
  t179 = (v7273 & 0xffffffffffffff00)
  t180 = (v7282 | v7275)
  t181 = (v7291 * v7284)
  t182 = (v7299 * v7284)
  t183 = zext<?>(v7311)
  t184 = zext<?>(v7319)
  t185 = (v7332 + v7301)
  t186 = (v6958 * v7334)
  t187 = (v7297 + v7353)
  t188 = zext<?>(v7376)
  t189 = zext<?>(v7381)
  t190 = zext<?>(v7389)
  t191 = (v7415 >> 0x17)
  t192 = zext<?>(v7424)
  t193 = zext<?>(v7427)
  t194 = zext<?>(v7435)
  t195 = zext<?>(v7438)
  t196 = concat(0x0, (((~(v7472) & ~(v7476)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7490)
  t198 = zext<?>(v7506)
  t199 = zext<?>(v7515)
  t200 = (v7507 << 0x17)
  t201 = (v7309 >> 0x2e)
  t202 = zext<?>(v7553)
  t203 = concat(0x0, (((~(v7625) & ~(v7629)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7693)
  t205 = zext<?>(v7702)
  t206 = concat(0x0, ((v7723 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7727)
  t208 = zext<?>(v7735)
  t209 = zext<?>(v7743)
  t210 = zext<?>(v7752)
  t211 = zext<?>(v7769)
  t212 = (v7530 & v7778)
  t213 = (v7301 - v7353)
  t214 = (v7787 + v7780)
  t215 = (v7770 << 0x2e)
  t216 = (v7795 + v7803)
  t217 = (v7818 - v7353)
  t218 = (v7834 + v7830)
  t219 = (v7820 - v7830)
  t220 = (v7844 * v7852)
  t221 = (v7854 + v7836)
  t222 = -(v7889)
  t223 = (v7889 + v7901)
  t224 = -(v7905)
  t225 = (v7939 - v7931)
  t226 = (v7913 - v7955)
  t227 = (v7955 + v7921)
  t228 = (v7975 - v7921)
  t229 = (v7985 - v7957)
  t230 = (v8001 * v8003)
  t231 = (v7967 + v8005)
  t232 = (v7993 - v8005)
  t233 = (v7959 - v8005)
  t234 = (v8009 + v8033)
  t235 = (v8045 - v8033)
  t236 = (v8047 * v7852)
  t237 = (v8055 + v8037)
  t238 = (v8082 * v6872)
  t239 = (v8113 + v6554)
  t240 = (v8115 * v7852)
  t241 = (v8125 + v8133)
  t242 = (v8238 * v8003)
  t243 = (v8228 - v8246)
  t244 = (v8258 + v8250)
  t245 = (v8250 - v8268)
  t246 = (v8280 + v8272)
  t247 = (v8282 * v7852)
  t248 = (v8318 + v8246)
  t249 = (v8326 + v8268)
  t250 = (v8334 + v8290)
  t251 = (v8350 + v8342)
  t252 = (v8352 + v6646)
  t253 = (v8534 * v8532)
  t254 = (v8540 >> 0x20)
  t255 = (v8549 >> 0x3c)
  t256 = (v8542 >> (zext<64>(extract<7:0>(v8551)) & 0x3f))
  t257 = (v8558 ^ v8536)
  t258 = (v8567 * v8532)
  t259 = (v8574 ^ v8528)
  t260 = (v8530 << 0x30)
  t261 = (v8585 | v8424)
  t262 = (v8599 * v8578)
  t263 = -(v8601)
  t264 = (v8617 * v8578)
  t265 = (v8623 ^ v8528)
  t266 = (v8625 ^ v8619)
  t267 = (v8639 * v8578)
  t268 = (v8645 - v8641)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v3986)
  t354 = extract<55:48>(v3986)
  t355 = extract<47:40>(v3986)
  t356 = extract<39:32>(v3986)
  t357 = extract<31:24>(v3986)
  t358 = extract<23:16>(v3986)
  t359 = extract<15:8>(v3986)
  t360 = (extract<31:0>(v4006) + zext<?>(v4149))
  t361 = (v4145 - v4174)
  t362 = (v4155 - zext<?>(v4183))
  t363 = extract<63:56>(v4205)
  t364 = extract<55:48>(v4205)
  t365 = extract<47:40>(v4205)
  t366 = extract<39:32>(v4205)
  t367 = extract<31:24>(v4205)
  t368 = extract<23:16>(v4205)
  t369 = extract<15:8>(v4205)
  t370 = extract<63:56>(v4454)
  t371 = extract<55:48>(v4454)
  t372 = extract<47:40>(v4454)
  t373 = extract<39:32>(v4454)
  t374 = extract<31:24>(v4454)
  t375 = extract<23:16>(v4454)
  t376 = extract<15:8>(v4454)
  t377 = extract<31:0>(v4548)
  t378 = (v4552 & 0xfffffff)
  t379 = extract<31:0>((0x28 + v4548))
  t380 = (v4563 & 0xfffffff)
  t381 = extract<63:56>(v4548)
  t382 = extract<55:48>(v4548)
  t383 = extract<47:40>(v4548)
  t384 = extract<39:32>(v4548)
  t385 = extract<31:24>(v4548)
  t386 = extract<23:16>(v4548)
  t387 = extract<15:8>(v4548)
  t388 = extract<31:0>(v4589)
  t389 = (v4596 & 0xfffffff)
  t390 = (v4566 - v4555)
  t391 = (extract<31:0>(v4589) + zext<?>(v4609))
  t392 = (0xfffffff & v4615)
  t393 = (v4624 - v4599)
  t394 = (extract<7:0>(v4648) + zext<?>(v4657))
  t395 = zext<?>(v4680)
  t396 = extract<63:56>(v4691)
  t397 = extract<55:48>(v4691)
  t398 = extract<47:40>(v4691)
  t399 = extract<39:32>(v4691)
  t400 = extract<31:24>(v4691)
  t401 = extract<23:16>(v4691)
  t402 = extract<15:8>(v4691)
  t403 = extract<63:56>(v4724)
  t404 = extract<55:48>(v4724)
  t405 = extract<47:40>(v4724)
  t406 = extract<39:32>(v4724)
  t407 = extract<31:24>(v4724)
  t408 = extract<23:16>(v4724)
  t409 = extract<15:8>(v4724)
  t410 = extract<63:56>(v4737)
  t411 = extract<55:48>(v4737)
  t412 = extract<47:40>(v4737)
  t413 = extract<39:32>(v4737)
  t414 = extract<31:24>(v4737)
  t415 = extract<23:16>(v4737)
  t416 = extract<15:8>(v4737)
  t417 = extract<63:56>(v4752)
  t418 = extract<55:48>(v4752)
  t419 = extract<47:40>(v4752)
  t420 = extract<39:32>(v4752)
  t421 = extract<31:24>(v4752)
  t422 = extract<23:16>(v4752)
  t423 = extract<15:8>(v4752)
  t424 = extract<63:56>(v4765)
  t425 = extract<55:48>(v4765)
  t426 = extract<47:40>(v4765)
  t427 = extract<39:32>(v4765)
  t428 = extract<31:24>(v4765)
  t429 = extract<23:16>(v4765)
  t430 = extract<15:8>(v4765)
  t431 = extract<63:56>(v4778)
  t432 = extract<55:48>(v4778)
  t433 = extract<47:40>(v4778)
  t434 = extract<39:32>(v4778)
  t435 = extract<31:24>(v4778)
  t436 = extract<23:16>(v4778)
  t437 = extract<15:8>(v4778)
  t438 = extract<63:56>(v4791)
  t439 = extract<55:48>(v4791)
  t440 = extract<47:40>(v4791)
  t441 = extract<39:32>(v4791)
  t442 = extract<31:24>(v4791)
  t443 = extract<23:16>(v4791)
  t444 = extract<15:8>(v4791)
  t445 = extract<63:56>(v4806)
  t446 = extract<55:48>(v4806)
  t447 = extract<47:40>(v4806)
  t448 = extract<39:32>(v4806)
  t449 = extract<31:24>(v4806)
  t450 = extract<23:16>(v4806)
  t451 = extract<15:8>(v4806)
  t452 = extract<63:56>(v4940)
  t453 = extract<55:48>(v4940)
  t454 = extract<47:40>(v4940)
  t455 = extract<39:32>(v4940)
  t456 = extract<31:24>(v4940)
  t457 = extract<23:16>(v4940)
  t458 = extract<15:8>(v4940)
  t459 = extract<63:56>(v4538)
  t460 = extract<55:48>(v4538)
  t461 = extract<47:40>(v4538)
  t462 = extract<39:32>(v4538)
  t463 = extract<31:24>(v4538)
  t464 = extract<23:16>(v4538)
  t465 = extract<15:8>(v4538)
  t466 = (v6037 - v6044)
  t467 = (((v5975 == 1) ? 0x1 : 0x0) & 0x1)
  t468 = zext<?>(v6105)
  t469 = (extract<31:0>(v6063) & v6106)
  t470 = (v6465 - v6472)
  t471 = (((v6403 == 1) ? 0x1 : 0x0) & 0x1)
  t472 = zext<?>(v6531)
  t473 = (extract<31:0>(v6491) & v6532)
  t474 = extract<63:56>(v6554)
  t475 = extract<55:48>(v6554)
  t476 = extract<47:40>(v6554)
  t477 = extract<39:32>(v6554)
  t478 = extract<31:24>(v6554)
  t479 = extract<23:16>(v6554)
  t480 = extract<15:8>(v6554)
  t481 = extract<63:56>(v6646)
  t482 = extract<55:48>(v6646)
  t483 = extract<47:40>(v6646)
  t484 = extract<39:32>(v6646)
  t485 = extract<31:24>(v6646)
  t486 = extract<23:16>(v6646)
  t487 = extract<15:8>(v6646)
  t488 = extract<63:56>(v6110)
  t489 = extract<55:48>(v6110)
  t490 = extract<47:40>(v6110)
  t491 = extract<39:32>(v6110)
  t492 = extract<31:24>(v6109)
  t493 = extract<23:16>(v6109)
  t494 = extract<15:8>(v6109)
  t495 = extract<63:56>(v6536)
  t496 = extract<55:48>(v6536)
  t497 = extract<47:40>(v6536)
  t498 = extract<39:32>(v6536)
  t499 = extract<31:24>(v6535)
  t500 = extract<23:16>(v6535)
  t501 = extract<15:8>(v6535)
  t502 = extract<63:56>(v6823)
  t503 = extract<55:48>(v6823)
  t504 = extract<47:40>(v6823)
  t505 = extract<39:32>(v6823)
  t506 = extract<31:24>(v6823)
  t507 = extract<23:16>(v6823)
  t508 = extract<15:8>(v6823)
  t509 = extract<63:56>(v6872)
  t510 = extract<55:48>(v6872)
  t511 = extract<47:40>(v6872)
  t512 = extract<39:32>(v6872)
  t513 = extract<63:56>(v6896)
  t514 = extract<55:48>(v6896)
  t515 = extract<47:40>(v6896)
  t516 = extract<39:32>(v6896)
  t517 = extract<31:24>(v6896)
  t518 = extract<23:16>(v6896)
  t519 = extract<15:8>(v6896)
  t520 = extract<63:56>(v7233)
  t521 = extract<55:48>(v7233)
  t522 = extract<47:40>(v7233)
  t523 = extract<39:32>(v7233)
  t524 = extract<31:24>(v7233)
  t525 = extract<23:16>(v7233)
  t526 = extract<15:8>(v7233)
  t527 = extract<31:0>(v7309)
  t528 = extract<63:56>(v7334)
  t529 = extract<55:48>(v7334)
  t530 = extract<47:40>(v7334)
  t531 = extract<39:32>(v7334)
  t532 = extract<31:24>(v7334)
  t533 = extract<23:16>(v7334)
  t534 = extract<15:8>(v7334)
  t535 = extract<63:56>(v7357)
  t536 = extract<55:48>(v7357)
  t537 = extract<47:40>(v7357)
  t538 = extract<39:32>(v7357)
  t539 = extract<31:24>(v7357)
  t540 = extract<23:16>(v7357)
  t541 = extract<15:8>(v7357)
  t542 = (v7376 & 0x7fffff)
  t543 = (v7319 & 0x7fffff)
  t544 = extract<31:0>(v7417)
  t545 = (v7424 & 0x7fffff)
  t546 = -(v7389)
  t547 = (v7435 & 0x7fffff)
  t548 = -(extract<31:0>(v7478))
  t549 = (0x7fffff & v7506)
  t550 = extract<31:0>(v7544)
  t551 = (v7515 - v7490)
  t552 = extract<63:56>(v7639)
  t553 = extract<55:48>(v7639)
  t554 = extract<47:40>(v7639)
  t555 = extract<39:32>(v7639)
  t556 = extract<31:24>(v7639)
  t557 = extract<23:16>(v7639)
  t558 = extract<15:8>(v7639)
  t559 = extract<63:56>(v7652)
  t560 = extract<55:48>(v7652)
  t561 = extract<47:40>(v7652)
  t562 = extract<39:32>(v7652)
  t563 = extract<31:24>(v7652)
  t564 = extract<23:16>(v7652)
  t565 = extract<15:8>(v7652)
  t566 = extract<63:56>(v7665)
  t567 = extract<55:48>(v7665)
  t568 = extract<47:40>(v7665)
  t569 = extract<39:32>(v7665)
  t570 = extract<31:24>(v7665)
  t571 = extract<23:16>(v7665)
  t572 = extract<15:8>(v7665)
  t573 = extract<63:56>(v7678)
  t574 = extract<55:48>(v7678)
  t575 = extract<47:40>(v7678)
  t576 = extract<39:32>(v7678)
  t577 = extract<31:24>(v7678)
  t578 = extract<23:16>(v7678)
  t579 = extract<15:8>(v7678)
  t580 = (v7438 + extract<31:0>(v7478))
  t581 = -(v7693)
  t582 = (v7702 & 0x7fffff)
  t583 = (extract<31:0>(v7725) & extract<31:0>(v7478))
  t584 = (v7727 | extract<31:0>(v7691))
  t585 = (v7735 + v7553)
  t586 = (v7752 - v7743)
  t587 = extract<63:56>(v7858)
  t588 = extract<55:48>(v7858)
  t589 = extract<47:40>(v7858)
  t590 = extract<39:32>(v7858)
  t591 = extract<31:24>(v7858)
  t592 = extract<23:16>(v7858)
  t593 = extract<15:8>(v7858)
  t594 = extract<63:56>(v8059)
  t595 = extract<55:48>(v8059)
  t596 = extract<47:40>(v8059)
  t597 = extract<39:32>(v8059)
  t598 = extract<31:24>(v8059)
  t599 = extract<23:16>(v8059)
  t600 = extract<15:8>(v8059)
  t601 = extract<63:56>(v8094)
  t602 = extract<55:48>(v8094)
  t603 = extract<47:40>(v8094)
  t604 = extract<39:32>(v8094)
  t605 = extract<31:24>(v8094)
  t606 = extract<23:16>(v8094)
  t607 = extract<15:8>(v8094)
  t608 = extract<63:56>(v8137)
  t609 = extract<55:48>(v8137)
  t610 = extract<47:40>(v8137)
  t611 = extract<39:32>(v8137)
  t612 = extract<31:24>(v8137)
  t613 = extract<23:16>(v8137)
  t614 = extract<15:8>(v8137)
  t615 = extract<63:56>(v8406)
  t616 = extract<55:48>(v8406)
  t617 = extract<47:40>(v8406)
  t618 = extract<39:32>(v8406)
  t619 = extract<31:24>(v8406)
  t620 = extract<23:16>(v8406)
  t621 = extract<15:8>(v8406)
  t622 = extract<63:56>(v8414)
  t623 = extract<55:48>(v8414)
  t624 = extract<47:40>(v8414)
  t625 = extract<39:32>(v8414)
  t626 = extract<31:24>(v8414)
  t627 = extract<23:16>(v8414)
  t628 = extract<15:8>(v8414)
  t629 = extract<63:56>(v8446)
  t630 = extract<55:48>(v8446)
  t631 = extract<47:40>(v8446)
  t632 = extract<39:32>(v8446)
  t633 = extract<31:24>(v8446)
  t634 = extract<23:16>(v8446)
  t635 = extract<15:8>(v8446)
  t636 = extract<63:56>(v8444)
  t637 = extract<55:48>(v8444)
  t638 = extract<47:40>(v8444)
  t639 = extract<39:32>(v8444)
  t640 = extract<31:24>(v8444)
  t641 = extract<23:16>(v8444)
  t642 = extract<15:8>(v8444)
  t643 = extract<7:0>(v8592)
  t644 = (0x2 * extract<7:0>(v8592))
  t645 = (0x3 * extract<7:0>(v8592))
  t646 = (0x4 * extract<7:0>(v8592))
  t647 = (0x5 * extract<7:0>(v8592))
  t648 = (0x6 * extract<7:0>(v8592))
  t649 = (0x7 * extract<7:0>(v8592))
  t650 = (0x8 * extract<7:0>(v8592))
  t651 = (0x9 * extract<7:0>(v8592))
  t652 = (0xa * extract<7:0>(v8592))
  t653 = (0xb * extract<7:0>(v8592))
  t654 = (0xc * extract<7:0>(v8592))
  t655 = (0xd * extract<7:0>(v8592))
  t656 = (0xe * extract<7:0>(v8592))
  t657 = (0xf * extract<7:0>(v8592))
  t658 = (0x10 * extract<7:0>(v8592))
  t659 = (0x11 * extract<7:0>(v8592))
  t660 = (0x12 * extract<7:0>(v8592))
  t661 = (0x13 * extract<7:0>(v8592))
  t662 = (0x14 * extract<7:0>(v8592))
  t663 = (0x15 * extract<7:0>(v8592))
  t664 = (0x16 * extract<7:0>(v8592))
  t665 = (0x17 * extract<7:0>(v8592))
  t666 = (0x18 * extract<7:0>(v8592))
  t667 = (0x19 * extract<7:0>(v8592))
  t668 = (0x1a * extract<7:0>(v8592))
  t669 = (0x1b * extract<7:0>(v8592))
  t670 = (0x1c * extract<7:0>(v8592))
  t671 = (0x1d * extract<7:0>(v8592))
  t672 = (0x1e * extract<7:0>(v8592))
  t673 = (0x1f * extract<7:0>(v8592))
  t674 = (0x20 * extract<7:0>(v8592))
  t675 = (0x21 * extract<7:0>(v8592))
  t676 = (0x22 * extract<7:0>(v8592))
  t677 = (0x23 * extract<7:0>(v8592))
  t678 = (0x24 * extract<7:0>(v8592))
  t679 = (0x25 * extract<7:0>(v8592))
  t680 = (0x26 * extract<7:0>(v8592))
  t681 = (0x27 * extract<7:0>(v8592))
  t682 = (0x28 * extract<7:0>(v8592))
  t683 = (0x29 * extract<7:0>(v8592))
  t684 = (0x2a * extract<7:0>(v8592))
  t685 = (0x2b * extract<7:0>(v8592))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14227993d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bc101e: mov rbp, rsp
    rbp = v2770;

    // 0x142bc1028: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142bc1034: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142bc1061: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142bc1090: imul rax, r15
    rax = v2871;

    // 0x142bc10a5: mov rdi, rbx
    rdi = v2840;

    // 0x142bc10b6: mov rax, rdi
    rax = v2905;

    // 0x142bc10bc: mov rcx, rax
    rcx = v2916;

    // 0x142bc10d8: mov rax, rsi
    rax = v2896;

    // 0x142bc10e4: add rax, rcx
    rax = v2921;

    // 0x142bc111d: mov rcx, rax
    rcx = v2969;

    // 0x142bc112f: mov r8, rax
    r8 = v2969;

    // 0x142bc1165: mov rdi, rax
    rdi = v2969;

    // 0x142bc11a4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142bc1221: imul r11, r15
    r11 = v3428;

    // 0x142bc1229: imul rsi, r15
    rsi = v3393;

    // 0x142bc1231: imul rcx, r15
    rcx = v3420;

    // 0x142bc127d: mov rcx, rdi
    rcx = v3373;

    // 0x142bc1280: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2792;

    // 0x142bc1297: imul rsi, rdx
    rsi = v3594;

    // 0x142bc12e2: imul rcx, rdx
    rcx = v3677;

    // 0x142bc130c: imul rdx, r15
    rdx = v3716;

    // 0x142bc1317: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x142bc1321: mov r11, r10
    r11 = v3763;

    // 0x142bc1324: and r11, rdx
    r11 = t1;

    // 0x142bc132b: mov r8, rbx
    r8 = v2840;

    // 0x142bc1331: mov rax, r10
    rax = v3763;

    // 0x142bc1334: shr rax, 0x17
    rax = t2;

    // 0x142bc1338: and rax, rdx
    rax = t3;

    // 0x142bc133b: mov rsi, rbx
    rsi = v2840;

    // 0x142bc1345: shr r10, 0x2e
    r10 = t4;

    // 0x142bc134d: mov r13, r8
    r13 = v3789;

    // 0x142bc1358: mov r14, r13
    r14 = v3845;

    // 0x142bc135f: add r14, r8
    r14 = v3841;

    // 0x142bc1362: mov rdx, rsi
    rdx = v3821;

    // 0x142bc1369: mov r15, rdx
    r15 = v3868;

    // 0x142bc1370: add r15, r14
    r15 = v3858;

    // 0x142bc137a: mov r12, qword ptr [r12 + 0x120]
    r12 = v2057;

    // 0x142bc1382: mov r9, r15
    r9 = v3881;

    // 0x142bc1385: mov rcx, r15
    rcx = v3881;

    // 0x142bc1388: lea rdi, [r15 + r12]
    rdi = v3900;

    // 0x142bc138f: add r15, r15
    r15 = v3908;

    // 0x142bc1392: mov rbx, rdi
    rbx = v3906;

    // 0x142bc1395: sub rdi, r15
    rdi = v3906;

    // 0x142bc139b: mov r15, qword ptr [rbp - 0x80]
    r15 = v2840;

    // 0x142bc13c8: and rbx, rax
    rbx = t5;

    // 0x142bc13cf: mov r11, r12
    r11 = v3900;

    // 0x142bc13d2: shr r11, 0x24
    r11 = t6;

    // 0x142bc13d6: mov rbx, r9
    rbx = v3959;

    // 0x142bc140a: shr r12, 0x23
    r12 = t7;

    // 0x142bc1414: mov rax, qword ptr [rbp - 0x30]
    rax = v3986;

    // 0x142bc141c: adc ebx, r11d
    rbx = t8;

    // 0x142bc141f: add ebx, ecx
    rbx = t8;

    // 0x142bc142b: and rdi, rcx
    rdi = t9;

    // 0x142bc1431: sbb ebx, r9d
    rbx = t10;

    // 0x142bc1434: shl rbx, 0x24
    rbx = t11;

    // 0x142bc1438: or rbx, rdi
    rbx = t12;

    // 0x142bc143b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2840;

    // 0x142bc143f: mov rcx, rdi
    rcx = v4212;

    // 0x142bc1450: mov rax, rcx
    rax = v4216;

    // 0x142bc1456: mov rsi, rax
    rsi = v4227;

    // 0x142bc146e: mov r10, rdi
    r10 = v4212;

    // 0x142bc147e: add rax, rsi
    rax = v4232;

    // 0x142bc148d: lea rcx, [rax + rsi]
    rcx = v4280;

    // 0x142bc1494: add rsi, rsi
    rsi = v4284;

    // 0x142bc1497: mov r8, rcx
    r8 = v4282;

    // 0x142bc149a: sub rcx, rsi
    rcx = v4282;

    // 0x142bc149d: mov rsi, rax
    rsi = v4264;

    // 0x142bc14b3: mov rdi, rax
    rdi = v4264;

    // 0x142bc14e8: mov r9, rbx
    r9 = v4205;

    // 0x142bc14f2: sub rdx, rbx
    rdx = t13;

    // 0x142bc14f5: mov rax, rdx
    rax = v4454;

    // 0x142bc14ff: mov r11, qword ptr [rbp - 0x18]
    r11 = v3637;

    // 0x142bc1503: imul rax, r11
    rax = v4462;

    // 0x142bc1511: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x142bc151f: sub rcx, rbx
    rcx = t14;

    // 0x142bc1522: sub rcx, rax
    rcx = t15;

    // 0x142bc152f: add rbx, rcx
    rbx = t16;

    // 0x142bc1532: add rax, r9
    rax = t17;

    // 0x142bc1535: imul rbx, qword ptr [rbp - 0x20]
    rbx = v4518;

    // 0x142bc153a: add rbx, rax
    rbx = t18;

    // 0x142bc153d: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x142bc1544: mov rdi, qword ptr [r9 + 0x88]
    rdi = v2058;

    // 0x142bc1550: mov edx, edi
    rdx = t19;

    // 0x142bc1552: and edx, ecx
    rdx = t20;

    // 0x142bc1554: lea eax, [rdi + 0x28]
    rax = t21;

    // 0x142bc1557: and eax, ecx
    rax = t22;

    // 0x142bc1559: mov rsi, rdi
    rsi = v4548;

    // 0x142bc155c: mov r8, rdi
    r8 = v4548;

    // 0x142bc1563: shr rsi, 0x1c
    rsi = t23;

    // 0x142bc1567: mov edi, esi
    rdi = t24;

    // 0x142bc1569: and edi, ecx
    rdi = t25;

    // 0x142bc156d: adc esi, 0
    rsi = t26;

    // 0x142bc1570: and ecx, esi
    rcx = t27;

    // 0x142bc1572: shl rsi, 0x1c
    rsi = t28;

    // 0x142bc1576: or rax, rsi
    rax = t29;

    // 0x142bc1579: mov rdx, r8
    rdx = v4576;

    // 0x142bc157c: shr rdx, 0x38
    rdx = t30;

    // 0x142bc1582: adc dl, 0
    rdx = t31;

    // 0x142bc158f: and rcx, rax
    rcx = t32;

    // 0x142bc1592: movzx eax, dl
    rax = t33;

    // 0x142bc1595: shl rax, 0x38
    rax = t34;

    // 0x142bc1599: or rcx, rax
    rcx = t35;

    // 0x142bc159c: mov rsi, rcx
    rsi = v4691;

    // 0x142bc15a6: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x142bc15b0: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x142bc15b8: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x142bc15c4: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x142bc15cf: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x142bc15dd: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x142bc15eb: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x142bc15f9: mov r12, qword ptr [r9 + 0x158]
    r12 = v2059;

    // 0x142bc1600: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x142bc1615: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2879;

    // 0x142bc1623: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3436;

    // 0x142bc1632: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3451;

    // 0x142bc163e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3466;

    // 0x142bc164a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3518;

    // 0x142bc1651: or rdx, r11
    rdx = v4475;

    // 0x142bc1654: sub rax, rsi
    rax = t36;

    // 0x142bc1657: mov r8, rax
    r8 = v4890;

    // 0x142bc1664: mov rdi, r15
    rdi = v4750;

    // 0x142bc166e: mov rcx, rdi
    rcx = v4911;

    // 0x142bc1675: mov rax, rdi
    rax = v4911;

    // 0x142bc167f: imul r8, rdx
    r8 = v4898;

    // 0x142bc169b: mov rsi, r15
    rsi = v4750;

    // 0x142bc16a5: mov rcx, rsi
    rcx = v4977;

    // 0x142bc16ac: mov rdi, rsi
    rdi = v4977;

    // 0x142bc16d7: mov rdi, r15
    rdi = v4750;

    // 0x142bc16e1: mov rcx, rdi
    rcx = v5045;

    // 0x142bc16e8: mov rdx, rdi
    rdx = v5045;

    // 0x142bc1706: mov rdi, r15
    rdi = v4750;

    // 0x142bc1710: mov rcx, rdi
    rcx = v5103;

    // 0x142bc1717: mov r8, rdi
    r8 = v5103;

    // 0x142bc175e: mov rcx, r15
    rcx = v5193;

    // 0x142bc1765: mov rdi, r15
    rdi = v5193;

    // 0x142bc178b: mov rdi, rcx
    rdi = v5257;

    // 0x142bc1798: mov rsi, r10
    rsi = v4255;

    // 0x142bc179b: xor rsi, rax
    rsi = v5261;

    // 0x142bc17a2: mov rcx, rsi
    rcx = v5272;

    // 0x142bc17a9: mov r15, rsi
    r15 = v5272;

    // 0x142bc17bd: mov r8, qword ptr [rbp - 0x50]
    r8 = v3744;

    // 0x142bc17c7: mov r8, rdi
    r8 = v5316;

    // 0x142bc17e2: mov rsi, r10
    rsi = v4255;

    // 0x142bc17e5: xor rsi, rdx
    rsi = v5347;

    // 0x142bc17ec: mov rcx, rsi
    rcx = v5358;

    // 0x142bc17f3: mov rax, rsi
    rax = v5358;

    // 0x142bc1811: mov rsi, r10
    rsi = v4255;

    // 0x142bc1814: xor rsi, rdx
    rsi = v5405;

    // 0x142bc181b: mov rcx, rsi
    rcx = v5416;

    // 0x142bc1822: mov rdi, rsi
    rdi = v5416;

    // 0x142bc1854: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3559;

    // 0x142bc1867: sub rax, r14
    rax = v5496;

    // 0x142bc1871: imul rax, rsi
    rax = v5498;

    // 0x142bc1888: mov rdi, r10
    rdi = v4255;

    // 0x142bc188b: xor rdi, rsi
    rdi = v5539;

    // 0x142bc1892: mov rcx, rdi
    rcx = v5550;

    // 0x142bc1899: mov r8, rdi
    r8 = v5550;

    // 0x142bc18c0: mov r9, rsi
    r9 = v5614;

    // 0x142bc18cd: mov rdi, r10
    rdi = v4255;

    // 0x142bc18d0: xor rdi, rsi
    rdi = v5618;

    // 0x142bc18d7: mov rcx, rdi
    rcx = v5629;

    // 0x142bc18de: mov r8, rdi
    r8 = v5629;

    // 0x142bc18fc: add rax, r14
    rax = v5519;

    // 0x142bc1919: mov rdi, r12
    rdi = v4804;

    // 0x142bc191c: xor rdi, rsi
    rdi = t37;

    // 0x142bc191f: imul rdi, rsi
    rdi = t38;

    // 0x142bc1923: mov rcx, rdi
    rcx = v5733;

    // 0x142bc1926: shr rcx, 0x3c
    rcx = t39;

    // 0x142bc192a: mov rdx, rdi
    rdx = v5733;

    // 0x142bc192d: shr rdx, 0x20
    rdx = t40;

    // 0x142bc1931: shr rdx, cl
    rdx = t41;

    // 0x142bc1938: add r14, rax
    r14 = v5696;

    // 0x142bc193b: xor rdx, rdi
    rdx = t42;

    // 0x142bc193e: imul rdx, rsi
    rdx = t43;

    // 0x142bc194c: mov rdi, r12
    rdi = v4804;

    // 0x142bc194f: xor rdi, rsi
    rdi = t44;

    // 0x142bc1952: imul rdi, rsi
    rdi = t45;

    // 0x142bc1956: mov rcx, rdi
    rcx = v5796;

    // 0x142bc1959: shr rcx, 0x3c
    rcx = t46;

    // 0x142bc195d: mov rax, rdi
    rax = v5796;

    // 0x142bc1960: shr rax, 0x20
    rax = t47;

    // 0x142bc1964: shr rax, cl
    rax = t48;

    // 0x142bc1967: xor rax, rdi
    rax = t49;

    // 0x142bc196a: imul rax, rsi
    rax = t50;

    // 0x142bc196e: xor rdx, rax
    rdx = t51;

    // 0x142bc197b: mov rdi, r12
    rdi = v4804;

    // 0x142bc197e: xor rdi, rsi
    rdi = t52;

    // 0x142bc1981: imul rdi, rsi
    rdi = t53;

    // 0x142bc1985: mov rcx, rdi
    rcx = v5854;

    // 0x142bc1988: shr rcx, 0x3c
    rcx = t54;

    // 0x142bc198c: mov r8, rdi
    r8 = v5854;

    // 0x142bc198f: shr r8, 0x20
    r8 = t55;

    // 0x142bc1993: shr r8, cl
    r8 = t56;

    // 0x142bc19a0: xor rcx, rdx
    rcx = t57;

    // 0x142bc19a3: xor r8, rdi
    r8 = t58;

    // 0x142bc19a6: imul r8, rsi
    r8 = t59;

    // 0x142bc19aa: xor r8, rax
    r8 = t60;

    // 0x142bc19b7: xor rdx, r8
    rdx = t61;

    // 0x142bc19c6: mov r9, qword ptr [rbp - 0x18]
    r9 = v3637;

    // 0x142bc19e1: imul r15, rsi
    r15 = v5945;

    // 0x142bc19e5: or rdx, rcx
    rdx = t62;

    // 0x142bc19e8: sete sil
    rsi = t63;

    // 0x142bc19f6: mov rdi, r12
    rdi = v4804;

    // 0x142bc19f9: xor rdi, rdx
    rdi = t64;

    // 0x142bc19fc: imul rdi, rdx
    rdi = t65;

    // 0x142bc1a00: mov rcx, rdi
    rcx = v5990;

    // 0x142bc1a03: shr rcx, 0x3c
    rcx = t66;

    // 0x142bc1a07: mov r8, rdi
    r8 = v5990;

    // 0x142bc1a0a: shr r8, 0x20
    r8 = t67;

    // 0x142bc1a0e: shr r8, cl
    r8 = t68;

    // 0x142bc1a11: and sil, r9b
    rsi = t69;

    // 0x142bc1a14: xor r8, rdi
    r8 = t70;

    // 0x142bc1a17: imul r8, rdx
    r8 = t71;

    // 0x142bc1a1b: xor r8, rax
    r8 = t72;

    // 0x142bc1a2d: sete dl
    rdx = t73;

    // 0x142bc1a30: mov r9, rdx
    r9 = v6061;

    // 0x142bc1a3d: mov r8, r12
    r8 = v4804;

    // 0x142bc1a40: xor r8, rdi
    r8 = t74;

    // 0x142bc1a43: imul r8, rdi
    r8 = t75;

    // 0x142bc1a47: mov rcx, r8
    rcx = v6076;

    // 0x142bc1a4a: shr rcx, 0x3c
    rcx = t76;

    // 0x142bc1a4e: mov rdx, r8
    rdx = v6076;

    // 0x142bc1a51: shr rdx, 0x20
    rdx = t77;

    // 0x142bc1a55: shr rdx, cl
    rdx = t78;

    // 0x142bc1a58: movzx ecx, sil
    rcx = t79;

    // 0x142bc1a5c: and r9d, ecx
    r9 = t80;

    // 0x142bc1a5f: xor rdx, r8
    rdx = t81;

    // 0x142bc1a62: imul rdx, rdi
    rdx = t82;

    // 0x142bc1a66: xor rdx, rax
    rdx = t83;

    // 0x142bc1a69: sub rdx, r14
    rdx = t84;

    // 0x142bc1a6c: sub rdx, r15
    rdx = t85;

    // 0x142bc1a79: mov rdi, r12
    rdi = v4804;

    // 0x142bc1a7c: xor rdi, rsi
    rdi = t86;

    // 0x142bc1a7f: imul rdi, rsi
    rdi = t87;

    // 0x142bc1a83: mov rcx, rdi
    rcx = v6162;

    // 0x142bc1a86: shr rcx, 0x3c
    rcx = t88;

    // 0x142bc1a8a: mov rax, rdi
    rax = v6162;

    // 0x142bc1a8d: shr rax, 0x20
    rax = t89;

    // 0x142bc1a91: shr rax, cl
    rax = t90;

    // 0x142bc1a9e: add r10, rdx
    r10 = t91;

    // 0x142bc1aa1: xor rax, rdi
    rax = t92;

    // 0x142bc1aa4: imul rax, rsi
    rax = t93;

    // 0x142bc1ab2: mov rsi, r12
    rsi = v4804;

    // 0x142bc1ab5: xor rsi, rdx
    rsi = t94;

    // 0x142bc1ab8: imul rsi, rdx
    rsi = t95;

    // 0x142bc1abc: mov rcx, rsi
    rcx = v6223;

    // 0x142bc1abf: shr rcx, 0x3c
    rcx = t96;

    // 0x142bc1ac3: mov r8, rsi
    r8 = v6223;

    // 0x142bc1ac6: shr r8, 0x20
    r8 = t97;

    // 0x142bc1aca: shr r8, cl
    r8 = t98;

    // 0x142bc1acd: xor r8, rsi
    r8 = t99;

    // 0x142bc1ad0: imul r8, rdx
    r8 = t100;

    // 0x142bc1ad4: xor r8, rax
    r8 = t101;

    // 0x142bc1ae1: xor rdi, r8
    rdi = t102;

    // 0x142bc1aee: mov rsi, r12
    rsi = v4804;

    // 0x142bc1af1: xor rsi, rdx
    rsi = t103;

    // 0x142bc1af4: imul rsi, rdx
    rsi = t104;

    // 0x142bc1af8: mov rcx, rsi
    rcx = v6290;

    // 0x142bc1afb: shr rcx, 0x3c
    rcx = t105;

    // 0x142bc1aff: mov r8, rsi
    r8 = v6290;

    // 0x142bc1b02: shr r8, 0x20
    r8 = t106;

    // 0x142bc1b06: shr r8, cl
    r8 = t107;

    // 0x142bc1b09: xor r8, rsi
    r8 = t108;

    // 0x142bc1b0c: imul r8, rdx
    r8 = t109;

    // 0x142bc1b10: xor r8, rax
    r8 = t110;

    // 0x142bc1b1d: xor rcx, r8
    rcx = t111;

    // 0x142bc1b20: imul r10, r9
    r10 = t112;

    // 0x142bc1b27: mov r13, qword ptr [rbp - 0x20]
    r13 = v2838;

    // 0x142bc1b2e: lea rdx, [r15 + r10]
    rdx = t113;

    // 0x142bc1b32: add rdx, r14
    rdx = t114;

    // 0x142bc1b3f: sub rsi, rdx
    rsi = t115;

    // 0x142bc1b4a: imul rsi, r8
    rsi = v6373;

    // 0x142bc1b4e: or rcx, rdi
    rcx = t116;

    // 0x142bc1b51: sete bl
    rbx = t117;

    // 0x142bc1b5e: mov r8, r12
    r8 = v4804;

    // 0x142bc1b61: xor r8, rdi
    r8 = t118;

    // 0x142bc1b64: imul r8, rdi
    r8 = t119;

    // 0x142bc1b68: mov rcx, r8
    rcx = v6418;

    // 0x142bc1b6b: shr rcx, 0x3c
    rcx = t120;

    // 0x142bc1b6f: mov r11, r8
    r11 = v6418;

    // 0x142bc1b72: shr r11, 0x20
    r11 = t121;

    // 0x142bc1b76: shr r11, cl
    r11 = t122;

    // 0x142bc1b79: and bl, r13b
    rbx = t123;

    // 0x142bc1b7c: xor r11, r8
    r11 = t124;

    // 0x142bc1b7f: imul r11, rdi
    r11 = t125;

    // 0x142bc1b83: xor r11, rax
    r11 = t126;

    // 0x142bc1b95: sete dil
    rdi = t127;

    // 0x142bc1b99: mov r11, rdi
    r11 = v6489;

    // 0x142bc1ba6: xor r12, rdi
    r12 = t128;

    // 0x142bc1ba9: imul r12, rdi
    r12 = t129;

    // 0x142bc1bad: mov rcx, r12
    rcx = v6502;

    // 0x142bc1bb0: shr rcx, 0x3c
    rcx = t130;

    // 0x142bc1bb4: mov r8, r12
    r8 = v6502;

    // 0x142bc1bb7: shr r8, 0x20
    r8 = t131;

    // 0x142bc1bbb: shr r8, cl
    r8 = t132;

    // 0x142bc1bbe: movzx ecx, bl
    rcx = t133;

    // 0x142bc1bc1: and r11d, ecx
    r11 = t134;

    // 0x142bc1bc4: xor r8, r12
    r8 = t135;

    // 0x142bc1bc7: imul r8, rdi
    r8 = t136;

    // 0x142bc1bcb: xor r8, rax
    r8 = t137;

    // 0x142bc1bd5: mov rax, r8
    rax = v6554;

    // 0x142bc1bd8: sub rax, r14
    rax = t138;

    // 0x142bc1bdb: sub rax, r15
    rax = t139;

    // 0x142bc1bde: sub rax, r10
    rax = t140;

    // 0x142bc1be1: sub rax, rsi
    rax = t141;

    // 0x142bc1bee: add rcx, rax
    rcx = t142;

    // 0x142bc1bf1: add rdx, qword ptr [rbp - 0x90]
    rdx = t143;

    // 0x142bc1bf8: add rdx, rsi
    rdx = t144;

    // 0x142bc1c05: add rax, rdx
    rax = t145;

    // 0x142bc1c08: imul rcx, r11
    rcx = t146;

    // 0x142bc1c0c: add rax, rcx
    rax = t147;

    // 0x142bc1c18: mov cl, byte ptr [rbp - 2]
    rcx = t148;

    // 0x142bc1c1b: or cl, r14b
    rcx = t149;

    // 0x142bc1c1e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5660;

    // 0x142bc1c2c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4724;

    // 0x142bc1c30: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4778;

    // 0x142bc1c37: sub rdi, r8
    rdi = t150;

    // 0x142bc1c44: or eax, r9d
    rax = t80;

    // 0x142bc1c47: imul rax, rdi
    rax = t151;

    // 0x142bc1c4b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x142bc1c55: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4853;

    // 0x142bc1c5c: sub rdx, r8
    rdx = t152;

    // 0x142bc1c5f: lea rcx, [rax + r8]
    rcx = t153;

    // 0x142bc1c63: sub rdx, rax
    rdx = t154;

    // 0x142bc1c66: sub rdi, rax
    rdi = t155;

    // 0x142bc1c69: mov r15, qword ptr [rbp - 0x38]
    r15 = v6381;

    // 0x142bc1c6d: imul rdx, r15
    rdx = v6768;

    // 0x142bc1c71: add rcx, rdx
    rcx = t156;

    // 0x142bc1c74: mov rax, rdi
    rax = v6776;

    // 0x142bc1c77: sub rax, rdx
    rax = t157;

    // 0x142bc1c7e: imul rax, r11
    rax = t158;

    // 0x142bc1c82: add rax, rcx
    rax = t159;

    // 0x142bc1c89: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4737;

    // 0x142bc1c8d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4791;

    // 0x142bc1c94: sub rcx, rdx
    rcx = t160;

    // 0x142bc1c97: mov al, byte ptr [rbp - 0x68]
    rax = t161;

    // 0x142bc1c9a: or al, r14b
    rax = t162;

    // 0x142bc1ca3: or rdi, r11
    rdi = v6536;

    // 0x142bc1caa: mov rax, rcx
    rax = v6846;

    // 0x142bc1cad: imul rax, rdi
    rax = t163;

    // 0x142bc1cb1: add rax, rdx
    rax = t164;

    // 0x142bc1cbc: or r14, qword ptr [rbp - 0x98]
    r14 = v3518;

    // 0x142bc1cd0: mov r13, qword ptr [rbp - 0x30]
    r13 = v4548;

    // 0x142bc1cd4: imul rax, r13
    rax = t165;

    // 0x142bc1cd8: or r14, qword ptr [rbp - 0x48]
    r14 = v5953;

    // 0x142bc1cdc: or r14, rsi
    r14 = v6944;

    // 0x142bc1cdf: or r14, r9
    r14 = t166;

    // 0x142bc1ce2: mov rbx, r14
    rbx = v6958;

    // 0x142bc1ce5: imul rbx, r13
    rbx = t167;

    // 0x142bc1cf3: mov r10, rbx
    r10 = v6967;

    // 0x142bc1cf6: imul r10, rcx
    r10 = t168;

    // 0x142bc1cfa: add r10, rax
    r10 = t169;

    // 0x142bc1d01: imul rdx, r13
    rdx = t170;

    // 0x142bc1d05: mov rax, qword ptr [rbp - 0xd0]
    rax = v4823;

    // 0x142bc1d15: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4838;

    // 0x142bc1d29: mov rcx, r8
    rcx = v7006;

    // 0x142bc1d48: or r12, rdi
    r12 = v7064;

    // 0x142bc1d7b: imul rbx, rax
    rbx = t171;

    // 0x142bc1d8c: add rdx, rbx
    rdx = t172;

    // 0x142bc1d8f: add rdx, r12
    rdx = v7162;

    // 0x142bc1d96: add rdx, r11
    rdx = v7170;

    // 0x142bc1d99: mov rax, r13
    rax = v6938;

    // 0x142bc1da6: imul rax, rcx
    rax = t173;

    // 0x142bc1daa: add rax, rbx
    rax = t174;

    // 0x142bc1dad: imul rdx, r15
    rdx = v7185;

    // 0x142bc1db1: add r10, rdx
    r10 = t175;

    // 0x142bc1db4: sub rax, rdx
    rax = t176;

    // 0x142bc1db7: imul rax, qword ptr [rbp - 0x18]
    rax = t177;

    // 0x142bc1dbc: add rax, r10
    rax = t178;

    // 0x142bc1dc3: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x142bc1dcb: mov rcx, rax
    rcx = v7261;

    // 0x142bc1dce: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4752;

    // 0x142bc1dd2: mov rax, rdx
    rax = v7271;

    // 0x142bc1dd5: and rax, 0xffffffffffffff00
    rax = t179;

    // 0x142bc1dde: or rcx, rax
    rcx = t180;

    // 0x142bc1deb: imul rax, rcx
    rax = t181;

    // 0x142bc1def: mov rdi, rax
    rdi = v7293;

    // 0x142bc1dfc: imul rbx, rcx
    rbx = t182;

    // 0x142bc1e00: mov r13, qword ptr [rbp - 0x58]
    r13 = v4853;

    // 0x142bc1e07: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4765;

    // 0x142bc1e0e: or ecx, r11d
    rcx = t183;

    // 0x142bc1e11: lea r10d, [r11 + r13]
    r10 = t184;

    // 0x142bc1e15: mov esi, r10d
    rsi = t184;

    // 0x142bc1e1b: mov rax, rdx
    rax = v7271;

    // 0x142bc1e1e: add rax, rbx
    rax = t185;

    // 0x142bc1e25: imul r14, rax
    r14 = t186;

    // 0x142bc1e29: add rdi, r14
    rdi = t187;

    // 0x142bc1e30: mov ecx, r11d
    rcx = t188;

    // 0x142bc1e38: and ecx, eax
    rcx = t189;

    // 0x142bc1e3a: and esi, eax
    rsi = t190;

    // 0x142bc1e45: mov r15, r13
    r15 = v7305;

    // 0x142bc1e4c: mov rdx, r11
    rdx = v7309;

    // 0x142bc1e4f: shr rdx, 0x17
    rdx = t191;

    // 0x142bc1e53: mov edi, edx
    rdi = t192;

    // 0x142bc1e55: and edi, r8d
    rdi = t193;

    // 0x142bc1e58: lea eax, [r15 + rdx]
    rax = t194;

    // 0x142bc1e5c: or edx, r15d
    rdx = t195;

    // 0x142bc1e6e: seta r9b
    r9 = t196;

    // 0x142bc1e72: add eax, r12d
    rax = t194;

    // 0x142bc1e75: mov ecx, eax
    rcx = t194;

    // 0x142bc1e77: and ecx, r8d
    rcx = t197;

    // 0x142bc1e7c: sub eax, r9d
    rax = t198;

    // 0x142bc1e7f: and r8d, eax
    r8 = t199;

    // 0x142bc1e82: shl rax, 0x17
    rax = t200;

    // 0x142bc1e86: or r10, rax
    r10 = v7523;

    // 0x142bc1e8d: shr r11, 0x2e
    r11 = t201;

    // 0x142bc1e94: or eax, r11d
    rax = t202;

    // 0x142bc1eb9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4691;

    // 0x142bc1ec0: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4940;

    // 0x142bc1ecb: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x142bc1ed2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6646;

    // 0x142bc1eda: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6823;

    // 0x142bc1ee3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6896;

    // 0x142bc1eec: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7233;

    // 0x142bc1ef8: seta sil
    rsi = t203;

    // 0x142bc1efc: add edx, r9d
    rdx = t204;

    // 0x142bc1eff: neg edx
    rdx = t205;

    // 0x142bc1f09: sete cl
    rcx = t206;

    // 0x142bc1f0c: and ecx, r9d
    rcx = t207;

    // 0x142bc1f0f: or ecx, esi
    rcx = t208;

    // 0x142bc1f11: add ecx, eax
    rcx = t209;

    // 0x142bc1f13: add r13d, r11d
    r13 = t210;

    // 0x142bc1f16: add r13d, edi
    r13 = t210;

    // 0x142bc1f19: sub r13d, ecx
    r13 = t211;

    // 0x142bc1f26: and r10, rax
    r10 = t212;

    // 0x142bc1f29: sub rbx, r14
    rbx = t213;

    // 0x142bc1f2c: add rbx, r10
    rbx = t214;

    // 0x142bc1f2f: shl r13, 0x2e
    r13 = t215;

    // 0x142bc1f33: add rbx, r13
    rbx = t216;

    // 0x142bc1f36: mov rax, qword ptr [rbp - 0x10]
    rax = v7334;

    // 0x142bc1f3a: sub rax, r14
    rax = t217;

    // 0x142bc1f3d: mov r11, qword ptr [rbp - 0x38]
    r11 = v6381;

    // 0x142bc1f41: imul rbx, r11
    rbx = v7810;

    // 0x142bc1f45: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7357;

    // 0x142bc1f49: add rcx, rbx
    rcx = t218;

    // 0x142bc1f4c: sub rax, rbx
    rax = t219;

    // 0x142bc1f4f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6536;

    // 0x142bc1f53: imul rax, rbx
    rax = t220;

    // 0x142bc1f57: add rax, rcx
    rax = t221;

    // 0x142bc1f62: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2840;

    // 0x142bc1f66: mov rax, rsi
    rax = v7877;

    // 0x142bc1f7a: mov rax, qword ptr [rbp - 0x108]
    rax = v4205;

    // 0x142bc1f81: sub rcx, rax
    rcx = t222;

    // 0x142bc1f84: mov r9, qword ptr [rbp - 0x50]
    r9 = v5506;

    // 0x142bc1f88: imul rcx, r9
    rcx = v7891;

    // 0x142bc1f8c: add rax, rcx
    rax = t223;

    // 0x142bc1f8f: sub rsi, rax
    rsi = t224;

    // 0x142bc1f92: mov r8, rax
    r8 = v7905;

    // 0x142bc1f95: mov rdx, rsi
    rdx = v7913;

    // 0x142bc1f98: mov r15, qword ptr [rbp - 0x40]
    r15 = v5660;

    // 0x142bc1fa0: add rcx, rdx
    rcx = v7901;

    // 0x142bc1fa3: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4454;

    // 0x142bc1faa: sub rdi, rcx
    rdi = t225;

    // 0x142bc1fad: mov r10, qword ptr [rbp - 0x48]
    r10 = v5953;

    // 0x142bc1fb1: imul rdi, r10
    rdi = v7941;

    // 0x142bc1fb5: lea rax, [rdx + rdi]
    rax = v7951;

    // 0x142bc1fb9: mov rcx, rdi
    rcx = v7951;

    // 0x142bc1fbc: sub rsi, rax
    rsi = t226;

    // 0x142bc1fbf: add rax, r8
    rax = t227;

    // 0x142bc1fc2: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3346;

    // 0x142bc1fc9: sub rdi, r8
    rdi = t228;

    // 0x142bc1fcc: sub rdi, rdx
    rdi = v7977;

    // 0x142bc1fcf: sub rdi, rcx
    rdi = t229;

    // 0x142bc1fd2: mov rcx, rsi
    rcx = v7959;

    // 0x142bc1fd5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6110;

    // 0x142bc1fdc: imul rcx, r14
    rcx = t230;

    // 0x142bc1fe0: add rax, rcx
    rax = t231;

    // 0x142bc1fe3: sub rdi, rcx
    rdi = t232;

    // 0x142bc1fe6: sub rsi, rcx
    rsi = t233;

    // 0x142bc1fe9: imul rdi, r11
    rdi = v8017;

    // 0x142bc1fed: add rax, rdi
    rax = t234;

    // 0x142bc1ff0: mov rcx, rsi
    rcx = v8025;

    // 0x142bc1ff3: sub rcx, rdi
    rcx = t235;

    // 0x142bc1ff6: imul rcx, rbx
    rcx = t236;

    // 0x142bc1ffa: add rcx, rax
    rcx = t237;

    // 0x142bc2005: mov rax, qword ptr [rbp - 0x100]
    rax = v4806;

    // 0x142bc200c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4868;

    // 0x142bc2010: sub rax, rcx
    rax = v8078;

    // 0x142bc2013: imul rax, qword ptr [rbp - 0x68]
    rax = t238;

    // 0x142bc2018: add rax, rcx
    rax = v8090;

    // 0x142bc202d: add rax, qword ptr [rbp - 0xb8]
    rax = t239;

    // 0x142bc2045: imul rax, rbx
    rax = t240;

    // 0x142bc2049: add rcx, rax
    rcx = t241;

    // 0x142bc205e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5316;

    // 0x142bc2081: add rdx, rax
    rdx = v8170;

    // 0x142bc2084: imul rdx, r9
    rdx = v8172;

    // 0x142bc209c: sub rax, rsi
    rax = v8184;

    // 0x142bc20ac: imul rdi, r10
    rdi = v8216;

    // 0x142bc20c0: imul r8, r14
    r8 = t242;

    // 0x142bc20c4: sub rax, r8
    rax = t243;

    // 0x142bc20d1: add r9, rax
    r9 = t244;

    // 0x142bc20d4: imul r9, r11
    r9 = v8260;

    // 0x142bc20d8: sub rax, r9
    rax = t245;

    // 0x142bc20e5: add r10, rax
    r10 = t246;

    // 0x142bc20e8: imul r10, rbx
    r10 = t247;

    // 0x142bc20ec: add rcx, qword ptr [rbp - 0xa0]
    rcx = v3293;

    // 0x142bc20f6: add rcx, rsi
    rcx = v8302;

    // 0x142bc20fc: add rcx, r8
    rcx = t248;

    // 0x142bc20ff: add rcx, r9
    rcx = t249;

    // 0x142bc2102: add rcx, r10
    rcx = t250;

    // 0x142bc210f: add rax, rcx
    rax = t251;

    // 0x142bc2112: add rax, qword ptr [rbp - 0x20]
    rax = t252;

    // 0x142bc211d: pop rbp
    rbp = v2057;

    // 0x1403b5669: mov rsp, r12
    rsp = v7637;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7652;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7665;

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
    rsi = v7678;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7858;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8059;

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
    rdx = v8094;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8400;

    // 0x14014ff7b: mov rax, rcx
    rax = v8394;

    // 0x14014ff88: mov r10, rsi
    r10 = v8528;

    // 0x14014ff8b: imul r10, r8
    r10 = t253;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8536;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t254;

    // 0x14014ff96: mov rcx, r10
    rcx = v8536;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t255;

    // 0x14014ff9d: shr rbx, cl
    rbx = t256;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8450;

    // 0x14014ffa3: xor rbx, r10
    rbx = t257;

    // 0x14014ffa6: imul rbx, r8
    rbx = t258;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t259;

    // 0x14014ffad: shl rax, 0x30
    rax = t260;

    // 0x14014ffb1: or rax, r9
    rax = t261;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t262;

    // 0x14014ffc9: neg rcx
    rcx = t263;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t264;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t265;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t266;

    // 0x14014fff8: imul rdx, rbx
    rdx = t267;

    // 0x140150003: sub r9, rdx
    r9 = t268;

    // 0x140150006: mov rdx, rax
    rdx = v8592;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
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
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x140499375: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14227994e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14227995f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bc101d: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bc1030: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142bc1046: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2dae208f95398cf;

    // 0x142bc105a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2dae208f95398d0;

    // 0x142bc1094: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2879;

    // 0x142bc1140: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1147: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x2c1f0;

    // 0x142bc1185: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1195: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc11a2: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x160f53;

    // 0x142bc11ac: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3293;

    // 0x142bc11d3: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x14;
    *(uint8_t*)0x7fff001fed1e = 0xa;
    *(uint8_t*)0x7fff001fed1d = 0x4b;
    *(uint8_t*)0x7fff001fed1c = 0x7;
    *(uint8_t*)0x7fff001fed1b = 0xa9;
    *(uint8_t*)0x7fff001fed1a = 0x82;
    *(uint8_t*)0x7fff001fed19 = 0xc1;
    *(uint64_t*)0x7fff001fed18 = v3346;

    // 0x142bc1225: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3436;

    // 0x142bc122d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3451;

    // 0x142bc1235: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3466;

    // 0x142bc1239: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x142bc1256: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2c96983c7e97f87b;

    // 0x142bc125c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3518;

    // 0x142bc126f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2c96983c7e97f87c;

    // 0x142bc1272: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x142bc1279: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3559;

    // 0x142bc12a5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1d072d0054a9b557;

    // 0x142bc12a8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142bc12b8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1d072d0054a9b558;

    // 0x142bc12be: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3637;

    // 0x142bc1313: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3744;

    // 0x142bc1327: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2840;

    // 0x142bc1373: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142bc13c4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3968;

    // 0x142bc13cb: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t353;
    *(uint8_t*)0x7fff001fee06 = t354;
    *(uint8_t*)0x7fff001fee05 = t355;
    *(uint8_t*)0x7fff001fee04 = t356;
    *(uint8_t*)0x7fff001fee03 = t357;
    *(uint8_t*)0x7fff001fee02 = t358;
    *(uint8_t*)0x7fff001fee01 = t359;
    *(uint64_t*)0x7fff001fee00 = v3986;

    // 0x142bc13e7: cmp r8, r14
    *(bytes<0>*)<sym> = v3841;

    // 0x142bc13f9: cmp r9, r14
    *(bytes<0>*)<sym> = v3959;

    // 0x142bc1418: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v4145;

    // 0x142bc141c: adc ebx, r11d
    *(bytes<0>*)<sym> = t360;

    // 0x142bc142e: cmp rax, rdi
    *(bytes<0>*)<sym> = t361;

    // 0x142bc1431: sbb ebx, r9d
    *(bytes<0>*)<sym> = t362;

    // 0x142bc14ca: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc14d3: cmp r8, rdi
    *(bytes<0>*)<sym> = v4343;

    // 0x142bc14eb: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t363;
    *(uint8_t*)0x7fff001fed2e = t364;
    *(uint8_t*)0x7fff001fed2d = t365;
    *(uint8_t*)0x7fff001fed2c = t366;
    *(uint8_t*)0x7fff001fed2b = t367;
    *(uint8_t*)0x7fff001fed2a = t368;
    *(uint8_t*)0x7fff001fed29 = t369;
    *(uint64_t*)0x7fff001fed28 = v4205;

    // 0x142bc14f8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t370;
    *(uint8_t*)0x7fff001fed26 = t371;
    *(uint8_t*)0x7fff001fed25 = t372;
    *(uint8_t*)0x7fff001fed24 = t373;
    *(uint8_t*)0x7fff001fed23 = t374;
    *(uint8_t*)0x7fff001fed22 = t375;
    *(uint8_t*)0x7fff001fed21 = t376;
    *(uint64_t*)0x7fff001fed20 = v4454;

    // 0x142bc1550: mov edx, edi
    *(bytes<0>*)<sym> = t377;

    // 0x142bc1552: and edx, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x142bc1554: lea eax, [rdi + 0x28]
    *(bytes<0>*)<sym> = t379;

    // 0x142bc1557: and eax, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x142bc155f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t381;
    *(uint8_t*)0x7fff001fee06 = t382;
    *(uint8_t*)0x7fff001fee05 = t383;
    *(uint8_t*)0x7fff001fee04 = t384;
    *(uint8_t*)0x7fff001fee03 = t385;
    *(uint8_t*)0x7fff001fee02 = t386;
    *(uint8_t*)0x7fff001fee01 = t387;
    *(uint64_t*)0x7fff001fee00 = v4548;

    // 0x142bc1567: mov edi, esi
    *(bytes<0>*)<sym> = t388;

    // 0x142bc1569: and edi, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x142bc156b: cmp eax, edx
    *(bytes<0>*)<sym> = t390;

    // 0x142bc156d: adc esi, 0
    *(bytes<0>*)<sym> = t391;

    // 0x142bc1570: and ecx, esi
    *(bytes<0>*)<sym> = t392;

    // 0x142bc1580: cmp ecx, edi
    *(bytes<0>*)<sym> = t393;

    // 0x142bc1592: movzx eax, dl
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x142bc159f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t396;
    *(uint8_t*)0x7fff001fed3e = t397;
    *(uint8_t*)0x7fff001fed3d = t398;
    *(uint8_t*)0x7fff001fed3c = t399;
    *(uint8_t*)0x7fff001fed3b = t400;
    *(uint8_t*)0x7fff001fed3a = t401;
    *(uint8_t*)0x7fff001fed39 = t402;
    *(uint64_t*)0x7fff001fed38 = v4691;

    // 0x142bc15a9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x2f;
    *(uint8_t*)0x7fff001feda6 = 0xd5;
    *(uint8_t*)0x7fff001feda5 = 0x41;
    *(uint8_t*)0x7fff001feda4 = 0x6b;
    *(uint8_t*)0x7fff001feda3 = 0x9a;
    *(uint8_t*)0x7fff001feda2 = 0x9c;
    *(uint8_t*)0x7fff001feda1 = 0xe2;
    *(uint64_t*)0x7fff001feda0 = v4711;

    // 0x142bc15b4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t403;
    *(uint8_t*)0x7fff001fedc6 = t404;
    *(uint8_t*)0x7fff001fedc5 = t405;
    *(uint8_t*)0x7fff001fedc4 = t406;
    *(uint8_t*)0x7fff001fedc3 = t407;
    *(uint8_t*)0x7fff001fedc2 = t408;
    *(uint8_t*)0x7fff001fedc1 = t409;
    *(uint64_t*)0x7fff001fedc0 = v4724;

    // 0x142bc15bc: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t410;
    *(uint8_t*)0x7fff001fedbe = t411;
    *(uint8_t*)0x7fff001fedbd = t412;
    *(uint8_t*)0x7fff001fedbc = t413;
    *(uint8_t*)0x7fff001fedbb = t414;
    *(uint8_t*)0x7fff001fedba = t415;
    *(uint8_t*)0x7fff001fedb9 = t416;
    *(uint64_t*)0x7fff001fedb8 = v4737;

    // 0x142bc15cb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
    *(uint64_t*)0x7fff001fee20 = v4752;

    // 0x142bc15d6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t424;
    *(uint8_t*)0x7fff001fed4e = t425;
    *(uint8_t*)0x7fff001fed4d = t426;
    *(uint8_t*)0x7fff001fed4c = t427;
    *(uint8_t*)0x7fff001fed4b = t428;
    *(uint8_t*)0x7fff001fed4a = t429;
    *(uint8_t*)0x7fff001fed49 = t430;
    *(uint64_t*)0x7fff001fed48 = v4765;

    // 0x142bc15e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t431;
    *(uint8_t*)0x7fff001fed76 = t432;
    *(uint8_t*)0x7fff001fed75 = t433;
    *(uint8_t*)0x7fff001fed74 = t434;
    *(uint8_t*)0x7fff001fed73 = t435;
    *(uint8_t*)0x7fff001fed72 = t436;
    *(uint8_t*)0x7fff001fed71 = t437;
    *(uint64_t*)0x7fff001fed70 = v4778;

    // 0x142bc15f2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t438;
    *(uint8_t*)0x7fff001fed6e = t439;
    *(uint8_t*)0x7fff001fed6d = t440;
    *(uint8_t*)0x7fff001fed6c = t441;
    *(uint8_t*)0x7fff001fed6b = t442;
    *(uint8_t*)0x7fff001fed6a = t443;
    *(uint8_t*)0x7fff001fed69 = t444;
    *(uint64_t*)0x7fff001fed68 = v4791;

    // 0x142bc1607: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t445;
    *(uint8_t*)0x7fff001fed36 = t446;
    *(uint8_t*)0x7fff001fed35 = t447;
    *(uint8_t*)0x7fff001fed34 = t448;
    *(uint8_t*)0x7fff001fed33 = t449;
    *(uint8_t*)0x7fff001fed32 = t450;
    *(uint8_t*)0x7fff001fed31 = t451;
    *(uint64_t*)0x7fff001fed30 = v4806;

    // 0x142bc161c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4823;

    // 0x142bc162b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4838;

    // 0x142bc163a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4853;

    // 0x142bc1646: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4868;

    // 0x142bc1683: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t452;
    *(uint8_t*)0x7fff001fed46 = t453;
    *(uint8_t*)0x7fff001fed45 = t454;
    *(uint8_t*)0x7fff001fed44 = t455;
    *(uint8_t*)0x7fff001fed43 = t456;
    *(uint8_t*)0x7fff001fed42 = t457;
    *(uint8_t*)0x7fff001fed41 = t458;
    *(uint64_t*)0x7fff001fed40 = v4940;

    // 0x142bc1785: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x53049640c50bd5e3;

    // 0x142bc17c1: mov qword ptr [rcx + r8], rbx
    *(uint8_t*)0x7fff001ff00f = t459;
    *(uint8_t*)0x7fff001ff00e = t460;
    *(uint8_t*)0x7fff001ff00d = t461;
    *(uint8_t*)0x7fff001ff00c = t462;
    *(uint8_t*)0x7fff001ff00b = t463;
    *(uint8_t*)0x7fff001ff00a = t464;
    *(uint8_t*)0x7fff001ff009 = t465;
    *(uint64_t*)0x7fff001ff008 = v4538;

    // 0x142bc17ca: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5316;

    // 0x142bc186d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5506;

    // 0x142bc18b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd481a2803b22c964;

    // 0x142bc18ee: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x142bc19c0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x10;

    // 0x142bc19dd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5953;

    // 0x142bc1a2a: cmp r8, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x142bc1a58: movzx ecx, sil
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x142bc1a5c: and r9d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x142bc1b46: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6381;

    // 0x142bc1b92: cmp r11, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x142bc1bbe: movzx ecx, bl
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x142bc1bc1: and r11d, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x142bc1bce: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t478;
    *(uint8_t*)0x7fff001fed7a = t479;
    *(uint8_t*)0x7fff001fed79 = t480;
    *(uint64_t*)0x7fff001fed78 = v6554;

    // 0x142bc1c0f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t481;
    *(uint8_t*)0x7fff001fee16 = t482;
    *(uint8_t*)0x7fff001fee15 = t483;
    *(uint8_t*)0x7fff001fee14 = t484;
    *(uint8_t*)0x7fff001fee13 = t485;
    *(uint8_t*)0x7fff001fee12 = t486;
    *(uint8_t*)0x7fff001fee11 = t487;
    *(uint64_t*)0x7fff001fee10 = v6646;

    // 0x142bc1c3d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t488;
    *(uint8_t*)0x7fff001fed86 = t489;
    *(uint8_t*)0x7fff001fed85 = t490;
    *(uint8_t*)0x7fff001fed84 = t491;
    *(uint8_t*)0x7fff001fed83 = t492;
    *(uint8_t*)0x7fff001fed82 = t493;
    *(uint8_t*)0x7fff001fed81 = t494;
    *(uint64_t*)0x7fff001fed80 = v6110;

    // 0x142bc1c7a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t495;
    *(uint8_t*)0x7fff001fee1e = t496;
    *(uint8_t*)0x7fff001fee1d = t497;
    *(uint8_t*)0x7fff001fee1c = t498;
    *(uint8_t*)0x7fff001fee1b = t499;
    *(uint8_t*)0x7fff001fee1a = t500;
    *(uint8_t*)0x7fff001fee19 = t501;
    *(uint64_t*)0x7fff001fee18 = v6536;

    // 0x142bc1c85: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t502;
    *(uint8_t*)0x7fff001fedc6 = t503;
    *(uint8_t*)0x7fff001fedc5 = t504;
    *(uint8_t*)0x7fff001fedc4 = t505;
    *(uint8_t*)0x7fff001fedc3 = t506;
    *(uint8_t*)0x7fff001fedc2 = t507;
    *(uint8_t*)0x7fff001fedc1 = t508;
    *(uint64_t*)0x7fff001fedc0 = v6823;

    // 0x142bc1ca6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t509;
    *(uint8_t*)0x7fff001fedce = t510;
    *(uint8_t*)0x7fff001fedcd = t511;
    *(uint8_t*)0x7fff001fedcc = t512;
    *(uint8_t*)0x7fff001fedcb = t499;
    *(uint8_t*)0x7fff001fedca = t500;
    *(uint8_t*)0x7fff001fedc9 = t501;
    *(uint64_t*)0x7fff001fedc8 = v6872;

    // 0x142bc1cb4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t513;
    *(uint8_t*)0x7fff001fedbe = t514;
    *(uint8_t*)0x7fff001fedbd = t515;
    *(uint8_t*)0x7fff001fedbc = t516;
    *(uint8_t*)0x7fff001fedbb = t517;
    *(uint8_t*)0x7fff001fedba = t518;
    *(uint8_t*)0x7fff001fedb9 = t519;
    *(uint64_t*)0x7fff001fedb8 = v6896;

    // 0x142bc1d35: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1d54: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1d5e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1dbf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t520;
    *(uint8_t*)0x7fff001fee06 = t521;
    *(uint8_t*)0x7fff001fee05 = t522;
    *(uint8_t*)0x7fff001fee04 = t523;
    *(uint8_t*)0x7fff001fee03 = t524;
    *(uint8_t*)0x7fff001fee02 = t525;
    *(uint8_t*)0x7fff001fee01 = t526;
    *(uint64_t*)0x7fff001fee00 = v7233;

    // 0x142bc1e0e: or ecx, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x142bc1e11: lea r10d, [r11 + r13]
    *(bytes<0>*)<sym> = t527;

    // 0x142bc1e21: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t528;
    *(uint8_t*)0x7fff001fee26 = t529;
    *(uint8_t*)0x7fff001fee25 = t530;
    *(uint8_t*)0x7fff001fee24 = t531;
    *(uint8_t*)0x7fff001fee23 = t532;
    *(uint8_t*)0x7fff001fee22 = t533;
    *(uint8_t*)0x7fff001fee21 = t534;
    *(uint64_t*)0x7fff001fee20 = v7334;

    // 0x142bc1e2c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t535;
    *(uint8_t*)0x7fff001fee0e = t536;
    *(uint8_t*)0x7fff001fee0d = t537;
    *(uint8_t*)0x7fff001fee0c = t538;
    *(uint8_t*)0x7fff001fee0b = t539;
    *(uint8_t*)0x7fff001fee0a = t540;
    *(uint8_t*)0x7fff001fee09 = t541;
    *(uint64_t*)0x7fff001fee08 = v7357;

    // 0x142bc1e30: mov ecx, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x142bc1e38: and ecx, eax
    *(bytes<0>*)<sym> = t542;

    // 0x142bc1e3a: and esi, eax
    *(bytes<0>*)<sym> = t543;

    // 0x142bc1e53: mov edi, edx
    *(bytes<0>*)<sym> = t544;

    // 0x142bc1e55: and edi, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x142bc1e58: lea eax, [r15 + rdx]
    *(bytes<0>*)<sym> = t544;

    // 0x142bc1e5c: or edx, r15d
    *(bytes<0>*)<sym> = t544;

    // 0x142bc1e62: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1e6b: cmp r10d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x142bc1e77: and ecx, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x142bc1e7c: sub eax, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x142bc1e7f: and r8d, eax
    *(bytes<0>*)<sym> = t549;

    // 0x142bc1e94: or eax, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x142bc1e99: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1ea4: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1eb6: cmp r8d, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x142bc1ed6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t552;
    *(uint8_t*)0x7fff001fee46 = t553;
    *(uint8_t*)0x7fff001fee45 = t554;
    *(uint8_t*)0x7fff001fee44 = t555;
    *(uint8_t*)0x7fff001fee43 = t556;
    *(uint8_t*)0x7fff001fee42 = t557;
    *(uint8_t*)0x7fff001fee41 = t558;
    *(uint64_t*)0x7fff001fee40 = v7639;

    // 0x142bc1ede: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t559;
    *(uint8_t*)0x7fff001fee4e = t560;
    *(uint8_t*)0x7fff001fee4d = t561;
    *(uint8_t*)0x7fff001fee4c = t562;
    *(uint8_t*)0x7fff001fee4b = t563;
    *(uint8_t*)0x7fff001fee4a = t564;
    *(uint8_t*)0x7fff001fee49 = t565;
    *(uint64_t*)0x7fff001fee48 = v7652;

    // 0x142bc1ee7: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t566;
    *(uint8_t*)0x7fff001fee76 = t567;
    *(uint8_t*)0x7fff001fee75 = t568;
    *(uint8_t*)0x7fff001fee74 = t569;
    *(uint8_t*)0x7fff001fee73 = t570;
    *(uint8_t*)0x7fff001fee72 = t571;
    *(uint8_t*)0x7fff001fee71 = t572;
    *(uint64_t*)0x7fff001fee70 = v7665;

    // 0x142bc1ef0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t573;
    *(uint8_t*)0x7fff001feece = t574;
    *(uint8_t*)0x7fff001feecd = t575;
    *(uint8_t*)0x7fff001feecc = t576;
    *(uint8_t*)0x7fff001feecb = t577;
    *(uint8_t*)0x7fff001feeca = t578;
    *(uint8_t*)0x7fff001feec9 = t579;
    *(uint64_t*)0x7fff001feec8 = v7678;

    // 0x142bc1efc: add edx, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x142bc1eff: neg edx
    *(bytes<0>*)<sym> = t581;

    // 0x142bc1f03: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t582;

    // 0x142bc1f0c: and ecx, r9d
    *(bytes<0>*)<sym> = t583;

    // 0x142bc1f0f: or ecx, esi
    *(bytes<0>*)<sym> = t584;

    // 0x142bc1f11: add ecx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x142bc1f13: add r13d, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x142bc1f19: sub r13d, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x142bc1f5a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t587;
    *(uint8_t*)0x7fff001fef2e = t588;
    *(uint8_t*)0x7fff001fef2d = t589;
    *(uint8_t*)0x7fff001fef2c = t590;
    *(uint8_t*)0x7fff001fef2b = t591;
    *(uint8_t*)0x7fff001fef2a = t592;
    *(uint8_t*)0x7fff001fef29 = t593;
    *(uint64_t*)0x7fff001fef28 = v7858;

    // 0x142bc1ffd: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t594;
    *(uint8_t*)0x7fff001fef36 = t595;
    *(uint8_t*)0x7fff001fef35 = t596;
    *(uint8_t*)0x7fff001fef34 = t597;
    *(uint8_t*)0x7fff001fef33 = t598;
    *(uint8_t*)0x7fff001fef32 = t599;
    *(uint8_t*)0x7fff001fef31 = t600;
    *(uint64_t*)0x7fff001fef30 = v8059;

    // 0x142bc201b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v8094;

    // 0x142bc204c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t608;
    *(uint8_t*)0x7fff001fefde = t609;
    *(uint8_t*)0x7fff001fefdd = t610;
    *(uint8_t*)0x7fff001fefdc = t611;
    *(uint8_t*)0x7fff001fefdb = t612;
    *(uint8_t*)0x7fff001fefda = t613;
    *(uint8_t*)0x7fff001fefd9 = t614;
    *(uint64_t*)0x7fff001fefd8 = v8137;

    // 0x1403b566c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x1403b5671;

    // 0x1403b5679: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x1403b567d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t615;
    *(uint8_t*)0x7fff001feff6 = t616;
    *(uint8_t*)0x7fff001feff5 = t617;
    *(uint8_t*)0x7fff001feff4 = t618;
    *(uint8_t*)0x7fff001feff3 = t619;
    *(uint8_t*)0x7fff001feff2 = t620;
    *(uint8_t*)0x7fff001feff1 = t621;
    *(uint64_t*)0x7fff001feff0 = v8406;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t622;
    *(uint8_t*)0x7fff001fefee = t623;
    *(uint8_t*)0x7fff001fefed = t624;
    *(uint8_t*)0x7fff001fefec = t625;
    *(uint8_t*)0x7fff001fefeb = t626;
    *(uint8_t*)0x7fff001fefea = t627;
    *(uint8_t*)0x7fff001fefe9 = t628;
    *(uint64_t*)0x7fff001fefe8 = v8414;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t629;
    *(uint8_t*)0x7fff001fefe6 = t630;
    *(uint8_t*)0x7fff001fefe5 = t631;
    *(uint8_t*)0x7fff001fefe4 = t632;
    *(uint8_t*)0x7fff001fefe3 = t633;
    *(uint8_t*)0x7fff001fefe2 = t634;
    *(uint8_t*)0x7fff001fefe1 = t635;
    *(uint64_t*)0x7fff001fefe0 = v8446;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t636;
    *(uint8_t*)0x7fff001fefde = t637;
    *(uint8_t*)0x7fff001fefdd = t638;
    *(uint8_t*)0x7fff001fefdc = t639;
    *(uint8_t*)0x7fff001fefdb = t640;
    *(uint8_t*)0x7fff001fefda = t641;
    *(uint8_t*)0x7fff001fefd9 = t642;
    *(uint64_t*)0x7fff001fefd8 = v8444;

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
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;
```
