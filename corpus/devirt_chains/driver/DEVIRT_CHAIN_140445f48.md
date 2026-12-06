# Devirtualized pseudocode — chain driver_140445f48

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140445f48` |
| seed | `0x85141fe8e7da389b` |
| insns_emulated | `4000` |
| expected_insns | `817` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140c7887d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3509 |
| raw mem_writes | 3740 |
| stmts after lifting | 7249 |
| constant-only writes before fold | 5328 |
| constant-only writes after fold  | 5328 |
| byte-stores coalesced | 399 |
| stmts killed by DCE | 3585 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb34d656248db2227
   rcx = 0x0
   rdx = 0x2f55a8e0e5c8b72e
   r12 = 0x0
   r13 = 0x80005
   rsp = 0x7fff001fe9a0
   rip = 0x140c78881
```

## CSE common sub-expressions

```
    t1 = (v3250 ^ v3248)
    t2 = (v3254 * v3248)
    t3 = (v3265 >> 0x3c)
    t4 = (v3274 >> 0x20)
    t5 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
    t6 = (v3292 ^ v3290)
    t7 = (v3296 * v3290)
    t8 = (v3307 >> 0x3c)
    t9 = (v3316 >> 0x20)
   t10 = (v3318 >> (zext<64>(extract<7:0>(v3309)) & 0x3f))
   t11 = (v3283 ^ v3261)
   t12 = (v3332 * v3248)
   t13 = (v3325 ^ v3303)
   t14 = (v3343 * v3290)
   t15 = (v3350 ^ v3339)
   t16 = (v3361 ^ v3354)
   t17 = (v3383 ^ v3370)
   t18 = (v3385 * v3370)
   t19 = (v3396 >> 0x3c)
   t20 = (v3405 >> 0x20)
   t21 = (v3407 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t22 = (v3414 ^ v3392)
   t23 = (v3421 * v3370)
   t24 = (v3428 ^ v3339)
   t25 = (v3450 ^ v3443)
   t26 = (v3452 | v3363)
   t27 = concat(extract<63:8>(v3363), ((v3488 == 1) ? 0x1 : 0x0))
   t28 = (v3494 ^ v3492)
   t29 = (v3496 * v3492)
   t30 = (v3507 >> 0x3c)
   t31 = (v3516 >> 0x20)
   t32 = (v3518 >> (zext<64>(extract<7:0>(v3509)) & 0x3f))
   t33 = (v3525 ^ v3503)
   t34 = (v3532 * v3492)
   t35 = concat(extract<63:8>(v3363), (((v3488 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v3539 ^ v3339)
   t37 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3572)
   t39 = zext<?>(v3575)
   t40 = (v3931 ^ v3929)
   t41 = (v3935 * v3929)
   t42 = (v3946 >> 0x3c)
   t43 = (v3955 >> 0x20)
   t44 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t45 = (v3964 ^ v3942)
   t46 = (v3971 * v3929)
   t47 = (v3984 ^ v3982)
   t48 = (v3986 * v3982)
   t49 = (v3997 >> 0x3c)
   t50 = (v4006 >> 0x20)
   t51 = (v4008 >> (zext<64>(extract<7:0>(v3999)) & 0x3f))
   t52 = (v4015 ^ v3993)
   t53 = (v4022 * v3982)
   t54 = (v3978 ^ v4029)
   t55 = (v4042 ^ v4040)
   t56 = (v4055 * v4040)
   t57 = (v4066 >> 0x3c)
   t58 = (v4075 >> 0x20)
   t59 = (v4077 >> (zext<64>(extract<7:0>(v4068)) & 0x3f))
   t60 = (v4091 ^ v4033)
   t61 = (v4084 ^ v4062)
   t62 = (v4100 * v4040)
   t63 = (v4107 ^ v4029)
   t64 = (v4129 ^ v4111)
   t65 = (v4131 | v4093)
   t66 = (v4147 ^ v4145)
   t67 = (v4149 * v4145)
   t68 = (v4160 >> 0x3c)
   t69 = (v4169 >> 0x20)
   t70 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t71 = (v4178 ^ v4156)
   t72 = (v4185 * v4145)
   t73 = (v4192 ^ v4029)
   t74 = (v4203 ^ v4196)
   t75 = (v4205 | v4138)
   t76 = concat(0x0, ((v4248 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4254)
   t78 = (v4286 | v4273)
   t79 = (v4339 | v4288)
   t80 = (v4355 | v4346)
   t81 = (v4369 * v4362)
   t82 = (v4375 + v4371)
   t83 = (v4377 * v2057)
   t84 = (v4452 - v5179)
   t85 = (v5419 - v5401)
   t86 = (v5435 + v5427)
   t87 = (v5458 - v5445)
   t88 = (v5474 + v5466)
   t89 = (v5492 + v5445)
   t90 = (v5508 + v5500)
   t91 = (v5510 + v5488)
   t92 = (v5607 ^ v5605)
   t93 = (v5609 * v5605)
   t94 = (v5620 >> 0x3c)
   t95 = (v5629 >> 0x20)
   t96 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
   t97 = (v5638 ^ v5616)
   t98 = (v5645 * v5605)
   t99 = (v5652 ^ v3339)
  t100 = (v5656 - v5683)
  t101 = (v5699 + v5691)
  t102 = (v5701 * v5709)
  t103 = (v5711 + v5683)
  t104 = (v5781 - v5715)
  t105 = (v5795 - v5715)
  t106 = (v5797 - v5791)
  t107 = (v5817 ^ v5813)
  t108 = (v5819 * v5813)
  t109 = (v5830 >> 0x3c)
  t110 = (v5839 >> 0x20)
  t111 = (v5841 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
  t112 = (v5855 + v5805)
  t113 = (v5848 ^ v5826)
  t114 = (v5865 * v5813)
  t115 = (v5872 ^ v4029)
  t116 = (v5889 + v5715)
  t117 = (v5899 - v5715)
  t118 = (v5901 - v5791)
  t119 = (v5925 - v5891)
  t120 = (v5917 - v5935)
  t121 = (v5947 + v5939)
  t122 = (v5891 + v4413)
  t123 = (v5957 + v5935)
  t124 = (v5973 + v5965)
  t125 = (v5949 * v4255)
  t126 = (v5975 + v5983)
  t127 = (v6006 & v5815)
  t128 = (v6008 + v6008)
  t129 = (v6023 + v5815)
  t130 = (v6025 - v6015)
  t131 = (v6043 | v5677)
  t132 = (v6054 & v6052)
  t133 = (v6033 & v6052)
  t134 = (v6070 >> 0x2a)
  t135 = (v5815 >> 0x29)
  t136 = zext<?>(v6086)
  t137 = zext<?>(v6102)
  t138 = (v6035 & v6052)
  t139 = zext<?>(v6126)
  t140 = zext<?>(v6135)
  t141 = (v6136 << 0x2a)
  t142 = (v6111 - v6151)
  t143 = (v6153 + v6144)
  t144 = (v6161 * v6045)
  t145 = (v6151 + v6169)
  t146 = (v6181 - v6173)
  t147 = -(v6173)
  t148 = (v6173 + v6191)
  t149 = (v6169 + v6191)
  t150 = (v6195 - v6191)
  t151 = -(v6205)
  t152 = (v6243 * v6251)
  t153 = (v6253 + v6235)
  t154 = (v6293 - v6300)
  t155 = (v6310 + v6302)
  t156 = (v6312 * v6251)
  t157 = (v6320 + v6300)
  t158 = (v6388 * v6381)
  t159 = (v6394 + v6390)
  t160 = (v6396 * v6404)
  t161 = (v6404 - v6410)
  t162 = (v6412 * v6251)
  t163 = (v6420 + v6410)
  t164 = (v6527 * v6553)
  t165 = (v6545 + v6555)
  t166 = (v6347 - v6602)
  t167 = (v6612 + v6604)
  t168 = (v6614 * v6251)
  t169 = (v6622 + v6602)
  t170 = (v6649 + v5876)
  t171 = (v6691 + v6683)
  t172 = (v6693 * v6553)
  t173 = (v6725 + v6733)
  t174 = (v6794 * v3576)
  t175 = (v6784 - v6802)
  t176 = (v6814 + v6806)
  t177 = (v6806 - v6824)
  t178 = (v6836 + v6828)
  t179 = (v6858 + v6850)
  t180 = (v6850 - v6868)
  t181 = (v6880 + v6872)
  t182 = (v6882 * v6553)
  t183 = (v6902 + v6802)
  t184 = (v6910 + v6824)
  t185 = (v6926 + v6868)
  t186 = (v6934 + v6890)
  t187 = (v6950 + v6942)
  t188 = (v6952 + v5987)
  t189 = concat(extract<63:8>(v7563), 0x0)
  t190 = zext<?>(v8341)
  t191 = concat(extract<63:8>(v8342), 0x0)
  t192 = (v8534 + v8515)
  t193 = (v8596 + v8577)
  t194 = zext<?>(v8720)
  t195 = zext<?>(v19838)
  t196 = zext<?>(v19843)
  t197 = zext<?>(v19852)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v3294)
  t283 = extract<55:48>(v3294)
  t284 = extract<47:40>(v3294)
  t285 = extract<39:32>(v3294)
  t286 = extract<31:24>(v3294)
  t287 = extract<23:16>(v3294)
  t288 = extract<15:8>(v3294)
  t289 = extract<63:56>(v3339)
  t290 = extract<55:48>(v3339)
  t291 = extract<47:40>(v3339)
  t292 = extract<39:32>(v3339)
  t293 = extract<31:24>(v3339)
  t294 = extract<23:16>(v3339)
  t295 = extract<15:8>(v3339)
  t296 = (v3550 - v3557)
  t297 = (((v3488 == 1) ? 0x1 : 0x0) & 0x1)
  t298 = zext<?>(v3571)
  t299 = (extract<31:0>(v3569) & v3572)
  t300 = extract<63:56>(v3576)
  t301 = extract<55:48>(v3576)
  t302 = extract<47:40>(v3576)
  t303 = extract<39:32>(v3576)
  t304 = extract<31:24>(v3575)
  t305 = extract<23:16>(v3575)
  t306 = extract<15:8>(v3575)
  t307 = extract<63:56>(v3933)
  t308 = extract<55:48>(v3933)
  t309 = extract<47:40>(v3933)
  t310 = extract<39:32>(v3933)
  t311 = extract<31:24>(v3933)
  t312 = extract<23:16>(v3933)
  t313 = extract<15:8>(v3933)
  t314 = extract<63:56>(v4029)
  t315 = extract<55:48>(v4029)
  t316 = extract<47:40>(v4029)
  t317 = extract<39:32>(v4029)
  t318 = extract<31:24>(v4029)
  t319 = extract<23:16>(v4029)
  t320 = extract<15:8>(v4029)
  t321 = (extract<31:0>(v4252) & 0x1)
  t322 = extract<63:56>(v4255)
  t323 = extract<55:48>(v4255)
  t324 = extract<47:40>(v4255)
  t325 = extract<39:32>(v4255)
  t326 = extract<31:24>(v4254)
  t327 = extract<23:16>(v4254)
  t328 = extract<15:8>(v4254)
  t329 = extract<63:56>(v4288)
  t330 = extract<55:48>(v4288)
  t331 = extract<47:40>(v4288)
  t332 = extract<39:32>(v4288)
  t333 = extract<31:24>(v4288)
  t334 = extract<23:16>(v4288)
  t335 = extract<15:8>(v4288)
  t336 = extract<63:56>(v4398)
  t337 = extract<55:48>(v4398)
  t338 = extract<47:40>(v4398)
  t339 = extract<39:32>(v4398)
  t340 = extract<31:24>(v4398)
  t341 = extract<23:16>(v4398)
  t342 = extract<15:8>(v4398)
  t343 = extract<63:56>(v4426)
  t344 = extract<55:48>(v4426)
  t345 = extract<47:40>(v4426)
  t346 = extract<39:32>(v4426)
  t347 = extract<31:24>(v4426)
  t348 = extract<23:16>(v4426)
  t349 = extract<15:8>(v4426)
  t350 = extract<63:56>(v4439)
  t351 = extract<55:48>(v4439)
  t352 = extract<47:40>(v4439)
  t353 = extract<39:32>(v4439)
  t354 = extract<31:24>(v4439)
  t355 = extract<23:16>(v4439)
  t356 = extract<15:8>(v4439)
  t357 = extract<63:56>(v4456)
  t358 = extract<55:48>(v4456)
  t359 = extract<47:40>(v4456)
  t360 = extract<39:32>(v4456)
  t361 = extract<31:24>(v4456)
  t362 = extract<23:16>(v4456)
  t363 = extract<15:8>(v4456)
  t364 = extract<63:56>(v4469)
  t365 = extract<55:48>(v4469)
  t366 = extract<47:40>(v4469)
  t367 = extract<39:32>(v4469)
  t368 = extract<31:24>(v4469)
  t369 = extract<23:16>(v4469)
  t370 = extract<15:8>(v4469)
  t371 = extract<63:56>(v4452)
  t372 = extract<55:48>(v4452)
  t373 = extract<47:40>(v4452)
  t374 = extract<39:32>(v4452)
  t375 = extract<31:24>(v4452)
  t376 = extract<23:16>(v4452)
  t377 = extract<15:8>(v4452)
  t378 = extract<63:56>(v5558)
  t379 = extract<55:48>(v5558)
  t380 = extract<47:40>(v5558)
  t381 = extract<39:32>(v5558)
  t382 = extract<31:24>(v5558)
  t383 = extract<23:16>(v5558)
  t384 = extract<15:8>(v5558)
  t385 = extract<63:56>(v5987)
  t386 = extract<55:48>(v5987)
  t387 = extract<47:40>(v5987)
  t388 = extract<39:32>(v5987)
  t389 = extract<31:24>(v5987)
  t390 = extract<23:16>(v5987)
  t391 = extract<15:8>(v5987)
  t392 = (extract<31:0>(v6079) & 0x317413)
  t393 = (v6063 - v6056)
  t394 = (extract<31:0>(v6072) + zext<?>(v6096))
  t395 = (v6063 - v6111)
  t396 = (v6102 - (v6086 + zext<?>(v6120)))
  t397 = (v6126 + 0x18ba09)
  t398 = extract<63:56>(v6257)
  t399 = extract<55:48>(v6257)
  t400 = extract<47:40>(v6257)
  t401 = extract<39:32>(v6257)
  t402 = extract<31:24>(v6257)
  t403 = extract<23:16>(v6257)
  t404 = extract<15:8>(v6257)
  t405 = extract<63:56>(v6324)
  t406 = extract<55:48>(v6324)
  t407 = extract<47:40>(v6324)
  t408 = extract<39:32>(v6324)
  t409 = extract<31:24>(v6324)
  t410 = extract<23:16>(v6324)
  t411 = extract<15:8>(v6324)
  t412 = extract<63:56>(v6424)
  t413 = extract<55:48>(v6424)
  t414 = extract<47:40>(v6424)
  t415 = extract<39:32>(v6424)
  t416 = extract<31:24>(v6424)
  t417 = extract<23:16>(v6424)
  t418 = extract<15:8>(v6424)
  t419 = extract<63:56>(v6559)
  t420 = extract<55:48>(v6559)
  t421 = extract<47:40>(v6559)
  t422 = extract<39:32>(v6559)
  t423 = extract<31:24>(v6559)
  t424 = extract<23:16>(v6559)
  t425 = extract<15:8>(v6559)
  t426 = extract<63:56>(v6578)
  t427 = extract<55:48>(v6578)
  t428 = extract<47:40>(v6578)
  t429 = extract<39:32>(v6578)
  t430 = extract<31:24>(v6578)
  t431 = extract<23:16>(v6578)
  t432 = extract<15:8>(v6578)
  t433 = extract<63:56>(v6406)
  t434 = extract<55:48>(v6406)
  t435 = extract<47:40>(v6406)
  t436 = extract<39:32>(v6406)
  t437 = extract<31:24>(v6406)
  t438 = extract<23:16>(v6406)
  t439 = extract<15:8>(v6406)
  t440 = extract<63:56>(v6626)
  t441 = extract<55:48>(v6626)
  t442 = extract<47:40>(v6626)
  t443 = extract<39:32>(v6626)
  t444 = extract<31:24>(v6626)
  t445 = extract<23:16>(v6626)
  t446 = extract<15:8>(v6626)
  t447 = extract<63:56>(v6737)
  t448 = extract<55:48>(v6737)
  t449 = extract<47:40>(v6737)
  t450 = extract<39:32>(v6737)
  t451 = extract<31:24>(v6737)
  t452 = extract<23:16>(v6737)
  t453 = extract<15:8>(v6737)
  t454 = extract<63:56>(v7030)
  t455 = extract<55:48>(v7030)
  t456 = extract<47:40>(v7030)
  t457 = extract<39:32>(v7030)
  t458 = extract<31:24>(v7030)
  t459 = extract<23:16>(v7030)
  t460 = extract<15:8>(v7030)
  t461 = extract<63:56>(v7006)
  t462 = extract<55:48>(v7006)
  t463 = extract<47:40>(v7006)
  t464 = extract<39:32>(v7006)
  t465 = extract<31:24>(v7006)
  t466 = extract<23:16>(v7006)
  t467 = extract<15:8>(v7006)
  t468 = extract<63:56>(v7028)
  t469 = extract<55:48>(v7028)
  t470 = extract<47:40>(v7028)
  t471 = extract<39:32>(v7028)
  t472 = extract<31:24>(v7028)
  t473 = extract<23:16>(v7028)
  t474 = extract<15:8>(v7028)
  t475 = extract<63:56>(v7014)
  t476 = extract<55:48>(v7014)
  t477 = extract<47:40>(v7014)
  t478 = extract<39:32>(v7014)
  t479 = extract<31:24>(v7014)
  t480 = extract<23:16>(v7014)
  t481 = extract<15:8>(v7014)
  t482 = extract<63:56>(v7046)
  t483 = extract<55:48>(v7046)
  t484 = extract<47:40>(v7046)
  t485 = extract<39:32>(v7046)
  t486 = extract<31:24>(v7046)
  t487 = extract<23:16>(v7046)
  t488 = extract<15:8>(v7046)
  t489 = extract<63:56>(v7036)
  t490 = extract<55:48>(v7036)
  t491 = extract<47:40>(v7036)
  t492 = extract<39:32>(v7036)
  t493 = extract<31:24>(v7036)
  t494 = extract<23:16>(v7036)
  t495 = extract<15:8>(v7036)
  t496 = extract<63:56>(v7044)
  t497 = extract<55:48>(v7044)
  t498 = extract<47:40>(v7044)
  t499 = extract<39:32>(v7044)
  t500 = extract<31:24>(v7044)
  t501 = extract<23:16>(v7044)
  t502 = extract<15:8>(v7044)
  t503 = extract<63:56>(v6994)
  t504 = extract<55:48>(v6994)
  t505 = extract<47:40>(v6994)
  t506 = extract<39:32>(v6994)
  t507 = extract<31:24>(v6994)
  t508 = extract<23:16>(v6994)
  t509 = extract<15:8>(v6994)
  t510 = extract<63:56>(v7000)
  t511 = extract<55:48>(v7000)
  t512 = extract<47:40>(v7000)
  t513 = extract<39:32>(v7000)
  t514 = extract<31:24>(v7000)
  t515 = extract<23:16>(v7000)
  t516 = extract<15:8>(v7000)
  t517 = extract<63:56>(v7212)
  t518 = extract<55:48>(v7212)
  t519 = extract<47:40>(v7212)
  t520 = extract<39:32>(v7212)
  t521 = extract<31:24>(v7212)
  t522 = extract<23:16>(v7212)
  t523 = extract<15:8>(v7212)
  t524 = extract<63:56>(v7203)
  t525 = extract<55:48>(v7203)
  t526 = extract<47:40>(v7203)
  t527 = extract<39:32>(v7203)
  t528 = extract<31:24>(v7203)
  t529 = extract<23:16>(v7203)
  t530 = extract<15:8>(v7203)
  t531 = extract<63:56>(v7194)
  t532 = extract<55:48>(v7194)
  t533 = extract<47:40>(v7194)
  t534 = extract<39:32>(v7194)
  t535 = extract<31:24>(v7194)
  t536 = extract<23:16>(v7194)
  t537 = extract<15:8>(v7194)
  t538 = extract<63:56>(v7024)
  t539 = extract<55:48>(v7024)
  t540 = extract<47:40>(v7024)
  t541 = extract<39:32>(v7024)
  t542 = extract<31:24>(v7024)
  t543 = extract<23:16>(v7024)
  t544 = extract<15:8>(v7024)
  t545 = extract<63:56>(v7209)
  t546 = extract<55:48>(v7209)
  t547 = extract<47:40>(v7209)
  t548 = extract<39:32>(v7209)
  t549 = extract<31:24>(v7209)
  t550 = extract<23:16>(v7209)
  t551 = extract<15:8>(v7209)
  t552 = extract<63:56>(v7215)
  t553 = extract<55:48>(v7215)
  t554 = extract<47:40>(v7215)
  t555 = extract<39:32>(v7215)
  t556 = extract<31:24>(v7215)
  t557 = extract<23:16>(v7215)
  t558 = extract<15:8>(v7215)
  t559 = extract<63:56>(v7197)
  t560 = extract<55:48>(v7197)
  t561 = extract<47:40>(v7197)
  t562 = extract<39:32>(v7197)
  t563 = extract<31:24>(v7197)
  t564 = extract<23:16>(v7197)
  t565 = extract<15:8>(v7197)
  t566 = extract<63:56>(v7563)
  t567 = extract<55:48>(v7563)
  t568 = extract<47:40>(v7563)
  t569 = extract<39:32>(v7563)
  t570 = extract<31:24>(v7563)
  t571 = extract<23:16>(v7563)
  t572 = extract<15:8>(v7563)
  t573 = extract<63:56>(v7200)
  t574 = extract<55:48>(v7200)
  t575 = extract<47:40>(v7200)
  t576 = extract<39:32>(v7200)
  t577 = extract<31:24>(v7200)
  t578 = extract<23:16>(v7200)
  t579 = extract<15:8>(v7200)
  t580 = extract<63:56>(v7050)
  t581 = extract<55:48>(v7050)
  t582 = extract<47:40>(v7050)
  t583 = extract<39:32>(v7050)
  t584 = extract<31:24>(v7050)
  t585 = extract<23:16>(v7050)
  t586 = extract<15:8>(v7050)
  t587 = extract<31:0>(v8284)
  t588 = extract<63:56>(v8536)
  t589 = extract<55:48>(v8536)
  t590 = extract<47:40>(v8536)
  t591 = extract<39:32>(v8536)
  t592 = extract<31:24>(v8536)
  t593 = extract<23:16>(v8536)
  t594 = extract<15:8>(v8536)
  t595 = extract<63:56>(v8598)
  t596 = extract<55:48>(v8598)
  t597 = extract<47:40>(v8598)
  t598 = extract<39:32>(v8598)
  t599 = extract<31:24>(v8598)
  t600 = extract<23:16>(v8598)
  t601 = extract<15:8>(v8598)
  t602 = extract<63:56>(v8681)
  t603 = extract<55:48>(v8681)
  t604 = extract<47:40>(v8681)
  t605 = extract<39:32>(v8681)
  t606 = extract<31:24>(v8681)
  t607 = extract<23:16>(v8681)
  t608 = extract<15:8>(v8681)
  t609 = extract<63:56>(v8694)
  t610 = extract<55:48>(v8694)
  t611 = extract<47:40>(v8694)
  t612 = extract<39:32>(v8694)
  t613 = extract<31:24>(v8694)
  t614 = extract<23:16>(v8694)
  t615 = extract<15:8>(v8694)
  t616 = extract<63:56>(v8707)
  t617 = extract<55:48>(v8707)
  t618 = extract<47:40>(v8707)
  t619 = extract<39:32>(v8707)
  t620 = extract<31:24>(v8707)
  t621 = extract<23:16>(v8707)
  t622 = extract<15:8>(v8707)
  t623 = extract<31:0>(v7200)
  t624 = extract<63:56>(v8721)
  t625 = extract<55:48>(v8721)
  t626 = extract<47:40>(v8721)
  t627 = extract<39:32>(v8721)
  t628 = extract<63:56>(v8760)
  t629 = extract<55:48>(v8760)
  t630 = extract<47:40>(v8760)
  t631 = extract<39:32>(v8760)
  t632 = extract<31:24>(v8760)
  t633 = extract<23:16>(v8760)
  t634 = extract<15:8>(v8760)
  t635 = (extract<31:0>(v8707) * 0x201008cb)
  t636 = (v19838 - 0xda9a3b13)
  t637 = (v19843 + 0x598b8f13)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141491e7d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14091a2da: mov rbp, rsp
    rbp = v2770;

    // 0x14091a2e4: mov rdx, r12
    rdx = v2673;

    // 0x14091a2e7: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14091a2f3: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14091a30f: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14091a33e: imul rcx, r13
    rcx = v2859;

    // 0x14091a36e: mov r15, rcx
    r15 = v2929;

    // 0x14091a37b: mov rdi, r10
    rdi = v2828;

    // 0x14091a37e: xor rdi, rax
    rdi = v2933;

    // 0x14091a385: mov rcx, rdi
    rcx = v2944;

    // 0x14091a38c: mov r14, rdi
    r14 = v2944;

    // 0x14091a3a0: mov r8, r10
    r8 = v2828;

    // 0x14091a3a3: xor r8, rsi
    r8 = v2973;

    // 0x14091a3aa: mov rcx, r8
    rcx = v2984;

    // 0x14091a3b1: mov r9, r8
    r9 = v2984;

    // 0x14091a3e7: mov rdi, r10
    rdi = v2828;

    // 0x14091a3ea: xor rdi, rax
    rdi = v3051;

    // 0x14091a3f1: mov rcx, rdi
    rcx = v3073;

    // 0x14091a3f8: mov r8, rdi
    r8 = v3073;

    // 0x14091a42f: mov rdi, r10
    rdi = v2828;

    // 0x14091a432: xor rdi, rsi
    rdi = v3156;

    // 0x14091a439: mov rcx, rdi
    rcx = v3167;

    // 0x14091a440: mov r8, rdi
    r8 = v3167;

    // 0x14091a46f: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x14091a480: mov rdi, rcx
    rdi = v3246;

    // 0x14091a483: mov r9, rcx
    r9 = v3246;

    // 0x14091a486: xor rdi, rax
    rdi = t1;

    // 0x14091a489: imul rdi, rax
    rdi = t2;

    // 0x14091a48d: mov rcx, rdi
    rcx = v3261;

    // 0x14091a490: shr rcx, 0x3c
    rcx = t3;

    // 0x14091a494: mov r10, rdi
    r10 = v3261;

    // 0x14091a497: shr r10, 0x20
    r10 = t4;

    // 0x14091a49b: shr r10, cl
    r10 = t5;

    // 0x14091a4a8: mov r8, r9
    r8 = v3252;

    // 0x14091a4ab: mov r14, r9
    r14 = v3252;

    // 0x14091a4ae: xor r8, rsi
    r8 = t6;

    // 0x14091a4b1: imul r8, rsi
    r8 = t7;

    // 0x14091a4b5: mov rcx, r8
    rcx = v3303;

    // 0x14091a4b8: shr rcx, 0x3c
    rcx = t8;

    // 0x14091a4bc: mov r9, r8
    r9 = v3303;

    // 0x14091a4bf: shr r9, 0x20
    r9 = t9;

    // 0x14091a4c3: shr r9, cl
    r9 = t10;

    // 0x14091a4c6: xor r10, rdi
    r10 = t11;

    // 0x14091a4c9: imul r10, rax
    r10 = t12;

    // 0x14091a4cd: xor r9, r8
    r9 = t13;

    // 0x14091a4d0: imul r9, rsi
    r9 = t14;

    // 0x14091a4d4: xor r9, r10
    r9 = t15;

    // 0x14091a4e1: xor rax, r9
    rax = t16;

    // 0x14091a4f2: mov rdi, r14
    rdi = v3294;

    // 0x14091a4f5: xor rdi, rsi
    rdi = t17;

    // 0x14091a4f8: imul rdi, rsi
    rdi = t18;

    // 0x14091a4fc: mov rcx, rdi
    rcx = v3392;

    // 0x14091a4ff: shr rcx, 0x3c
    rcx = t19;

    // 0x14091a503: mov r8, rdi
    r8 = v3392;

    // 0x14091a506: shr r8, 0x20
    r8 = t20;

    // 0x14091a50a: shr r8, cl
    r8 = t21;

    // 0x14091a50d: xor r8, rdi
    r8 = t22;

    // 0x14091a510: imul r8, rsi
    r8 = t23;

    // 0x14091a51b: xor r8, r10
    r8 = t24;

    // 0x14091a528: xor rcx, r8
    rcx = t25;

    // 0x14091a53c: or rcx, rax
    rcx = t26;

    // 0x14091a53f: sete al
    rax = t27;

    // 0x14091a54c: mov rdi, r14
    rdi = v3294;

    // 0x14091a54f: xor rdi, rsi
    rdi = t28;

    // 0x14091a552: imul rdi, rsi
    rdi = t29;

    // 0x14091a556: mov rcx, rdi
    rcx = v3503;

    // 0x14091a559: shr rcx, 0x3c
    rcx = t30;

    // 0x14091a55d: mov r8, rdi
    r8 = v3503;

    // 0x14091a560: shr r8, 0x20
    r8 = t31;

    // 0x14091a564: shr r8, cl
    r8 = t32;

    // 0x14091a567: xor r8, rdi
    r8 = t33;

    // 0x14091a56a: imul r8, rsi
    r8 = t34;

    // 0x14091a56e: and al, r15b
    rax = t35;

    // 0x14091a571: xor r8, r10
    r8 = t36;

    // 0x14091a586: sete cl
    rcx = t37;

    // 0x14091a589: movzx eax, al
    rax = t38;

    // 0x14091a58c: and ecx, eax
    rcx = t39;

    // 0x14091a5a0: mov r9, rcx
    r9 = v3594;

    // 0x14091a5a3: mov r8, rcx
    r8 = v3594;

    // 0x14091a5ad: mov rcx, r9
    rcx = v3609;

    // 0x14091a5b4: mov rdi, r9
    rdi = v3609;

    // 0x14091a5c8: mov r14, r8
    r14 = v3600;

    // 0x14091a5cb: mov r10, r8
    r10 = v3600;

    // 0x14091a5d5: mov rcx, r14
    rcx = v3651;

    // 0x14091a5dc: mov r8, r14
    r8 = v3651;

    // 0x14091a5f7: mov r9, r8
    r9 = v3698;

    // 0x14091a611: mov r8, r10
    r8 = v3642;

    // 0x14091a61b: mov rdi, r10
    rdi = v3642;

    // 0x14091a625: mov rcx, rdi
    rcx = v3744;

    // 0x14091a62c: mov r14, rdi
    r14 = v3744;

    // 0x14091a640: mov r10, r9
    r10 = v3709;

    // 0x14091a661: mov rdi, r8
    rdi = v3722;

    // 0x14091a66b: mov rcx, rdi
    rcx = v3824;

    // 0x14091a672: mov r14, rdi
    r14 = v3824;

    // 0x14091a696: mov r8, qword ptr [rbp - 0x78]
    r8 = v2899;

    // 0x14091a6ac: mov r10, rdx
    r10 = v2792;

    // 0x14091a6af: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x14091a6c0: mov r9, rax
    r9 = v3927;

    // 0x14091a6c3: mov rdx, rax
    rdx = v3927;

    // 0x14091a6c6: xor r9, rsi
    r9 = t40;

    // 0x14091a6c9: imul r9, rsi
    r9 = t41;

    // 0x14091a6cd: mov rcx, r9
    rcx = v3942;

    // 0x14091a6d0: shr rcx, 0x3c
    rcx = t42;

    // 0x14091a6d4: mov rax, r9
    rax = v3942;

    // 0x14091a6d7: shr rax, 0x20
    rax = t43;

    // 0x14091a6db: shr rax, cl
    rax = t44;

    // 0x14091a6de: xor rax, r9
    rax = t45;

    // 0x14091a6e1: imul rax, rsi
    rax = t46;

    // 0x14091a6ef: mov r9, rdx
    r9 = v3933;

    // 0x14091a6f2: xor r9, rsi
    r9 = t47;

    // 0x14091a6f5: imul r9, rsi
    r9 = t48;

    // 0x14091a6f9: mov rcx, r9
    rcx = v3993;

    // 0x14091a6fc: shr rcx, 0x3c
    rcx = t49;

    // 0x14091a700: mov r14, r9
    r14 = v3993;

    // 0x14091a703: shr r14, 0x20
    r14 = t50;

    // 0x14091a707: shr r14, cl
    r14 = t51;

    // 0x14091a70a: xor r14, r9
    r14 = t52;

    // 0x14091a70d: imul r14, rsi
    r14 = t53;

    // 0x14091a711: xor rax, r14
    rax = t54;

    // 0x14091a71e: mov r15, rdx
    r15 = v3933;

    // 0x14091a728: xor r15, rsi
    r15 = t55;

    // 0x14091a72b: imul r15, rsi
    r15 = t56;

    // 0x14091a72f: mov rcx, r15
    rcx = v4062;

    // 0x14091a732: shr rcx, 0x3c
    rcx = t57;

    // 0x14091a736: mov r9, r15
    r9 = v4062;

    // 0x14091a739: shr r9, 0x20
    r9 = t58;

    // 0x14091a73d: shr r9, cl
    r9 = t59;

    // 0x14091a74a: xor rcx, rax
    rcx = t60;

    // 0x14091a74d: xor r9, r15
    r9 = t61;

    // 0x14091a750: imul r9, rsi
    r9 = t62;

    // 0x14091a754: xor r9, r14
    r9 = t63;

    // 0x14091a765: xor rax, r9
    rax = t64;

    // 0x14091a768: or rax, rcx
    rax = t65;

    // 0x14091a775: mov r9, rdx
    r9 = v3933;

    // 0x14091a778: xor r9, rsi
    r9 = t66;

    // 0x14091a77b: imul r9, rsi
    r9 = t67;

    // 0x14091a77f: mov rcx, r9
    rcx = v4156;

    // 0x14091a782: shr rcx, 0x3c
    rcx = t68;

    // 0x14091a786: mov r15, r9
    r15 = v4156;

    // 0x14091a789: shr r15, 0x20
    r15 = t69;

    // 0x14091a78d: shr r15, cl
    r15 = t70;

    // 0x14091a790: xor r15, r9
    r15 = t71;

    // 0x14091a793: imul r15, rsi
    r15 = t72;

    // 0x14091a797: xor r15, r14
    r15 = t73;

    // 0x14091a7a4: xor rcx, r15
    rcx = t74;

    // 0x14091a7a7: mov r9, qword ptr [rbp - 0x28]
    r9 = v3912;

    // 0x14091a7b2: mov r14, r8
    r14 = v3887;

    // 0x14091a7bb: or rcx, rax
    rcx = t75;

    // 0x14091a7c3: sete al
    rax = t76;

    // 0x14091a7c6: and eax, r13d
    rax = t77;

    // 0x14091a7d5: mov rdx, rax
    rdx = v4255;

    // 0x14091a7d8: or rdx, rcx
    rdx = t78;

    // 0x14091a7f2: or rax, rcx
    rax = v4306;

    // 0x14091a7f5: or rax, r9
    rax = v4332;

    // 0x14091a7f8: or rax, rdx
    rax = t79;

    // 0x14091a7fb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3228;

    // 0x14091a7ff: or rcx, qword ptr [rbp - 0x30]
    rcx = v3576;

    // 0x14091a803: or rcx, rax
    rcx = t80;

    // 0x14091a810: imul rax, rcx
    rax = t81;

    // 0x14091a81e: add rcx, rax
    rcx = t82;

    // 0x14091a830: imul rcx, qword ptr [r10 + 0x120]
    rcx = t83;

    // 0x14091a83f: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x14091a846: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x14091a851: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x14091a85c: mov r8, qword ptr [r10 + 0x50]
    r8 = v2054;

    // 0x14091a860: mov r15, qword ptr [r10 + 0xc0]
    r15 = v2390;

    // 0x14091a867: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x14091a875: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x14091a883: mov rax, qword ptr [rbp - 0x10]
    rax = v2867;

    // 0x14091a8a8: imul rsi, r13
    rsi = v4514;

    // 0x14091a8ce: imul rsi, r13
    rsi = v4564;

    // 0x14091a8f4: imul rsi, r13
    rsi = v4614;

    // 0x14091a91a: imul rsi, r13
    rsi = v4664;

    // 0x14091a940: imul rsi, r13
    rsi = v4714;

    // 0x14091a965: imul rsi, r13
    rsi = v4756;

    // 0x14091a98b: imul rsi, r13
    rsi = v4806;

    // 0x14091a9b1: imul rsi, r13
    rsi = v4856;

    // 0x14091a9d1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x14091a9db: mov rsi, rax
    rsi = v4908;

    // 0x14091a9e1: imul rsi, r13
    rsi = v4918;

    // 0x14091aa07: imul rdi, r13
    rdi = v4968;

    // 0x14091aa2c: imul rdi, r13
    rdi = v5010;

    // 0x14091aa62: mov r10, r14
    r10 = v4232;

    // 0x14091aa65: imul rcx, r14
    rcx = v5066;

    // 0x14091aa9d: mov rax, r15
    rax = v4454;

    // 0x14091aab6: mov r14, rax
    r14 = v5143;

    // 0x14091aac6: imul r15, r13
    r15 = v5163;

    // 0x14091aad0: imul rdi, r13
    rdi = v5107;

    // 0x14091ab12: imul rdi, qword ptr [rbp - 0x98]
    rdi = v5272;

    // 0x14091ab4a: imul rax, r13
    rax = v5245;

    // 0x14091ab58: imul r9, r10
    r9 = v5311;

    // 0x14091ab87: sub r8, r14
    r8 = t84;

    // 0x14091ab8a: sub r8, rdi
    r8 = t85;

    // 0x14091ab97: add r9, r8
    r9 = t86;

    // 0x14091ab9a: imul r9, r10
    r9 = v5437;

    // 0x14091abae: sub rcx, r9
    rcx = t87;

    // 0x14091abbb: add rax, rcx
    rax = t88;

    // 0x14091abbe: imul rdx, r13
    rdx = v5380;

    // 0x14091abc2: imul rax, r13
    rax = v5476;

    // 0x14091abc9: add rdi, r9
    rdi = t89;

    // 0x14091abd6: add r9, rdi
    r9 = t90;

    // 0x14091abe3: mov r15, qword ptr [rbp - 0x68]
    r15 = v2828;

    // 0x14091abe7: xor r15, rdi
    r15 = v5518;

    // 0x14091abee: mov rcx, r15
    rcx = v5529;

    // 0x14091abf5: mov r13, r15
    r13 = v5529;

    // 0x14091abff: add r9, rax
    r9 = t91;

    // 0x14091ac28: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3294;

    // 0x14091ac2c: xor rdi, rdx
    rdi = t92;

    // 0x14091ac2f: imul rdi, rdx
    rdi = t93;

    // 0x14091ac33: mov rcx, rdi
    rcx = v5616;

    // 0x14091ac36: shr rcx, 0x3c
    rcx = t94;

    // 0x14091ac3a: mov r9, rdi
    r9 = v5616;

    // 0x14091ac3d: shr r9, 0x20
    r9 = t95;

    // 0x14091ac41: shr r9, cl
    r9 = t96;

    // 0x14091ac44: xor r9, rdi
    r9 = t97;

    // 0x14091ac47: imul r9, rdx
    r9 = t98;

    // 0x14091ac4b: xor r9, qword ptr [rbp - 0xd0]
    r9 = t99;

    // 0x14091ac61: sub rcx, rax
    rcx = v5667;

    // 0x14091ac64: mov r14, qword ptr [rbp - 0x40]
    r14 = v4306;

    // 0x14091ac68: imul rcx, r14
    rcx = v5669;

    // 0x14091ac6c: add rcx, rax
    rcx = v5679;

    // 0x14091ac6f: sub r9, rcx
    r9 = t100;

    // 0x14091ac7c: add rbx, r9
    rbx = t101;

    // 0x14091ac7f: mov r13, qword ptr [rbp - 0x30]
    r13 = v3576;

    // 0x14091ac83: imul rbx, r13
    rbx = t102;

    // 0x14091ac87: add rbx, rcx
    rbx = t103;

    // 0x14091ac94: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3642;

    // 0x14091aca2: mov rcx, rdx
    rcx = v5734;

    // 0x14091aca9: mov r10, rdx
    r10 = v5734;

    // 0x14091accb: sub rax, rbx
    rax = t104;

    // 0x14091acce: imul rax, qword ptr [rbp - 8]
    rax = v5783;

    // 0x14091acd3: mov rdi, r10
    rdi = v5774;

    // 0x14091acd6: sub rdi, rbx
    rdi = t105;

    // 0x14091acd9: sub rdi, rax
    rdi = t106;

    // 0x14091ace6: mov r11, qword ptr [rbp - 0x90]
    r11 = v3933;

    // 0x14091aced: mov r9, r11
    r9 = v5815;

    // 0x14091acf0: xor r9, rdx
    r9 = t107;

    // 0x14091acf3: imul r9, rdx
    r9 = t108;

    // 0x14091acf7: mov rcx, r9
    rcx = v5826;

    // 0x14091acfa: shr rcx, 0x3c
    rcx = t109;

    // 0x14091acfe: mov r8, r9
    r8 = v5826;

    // 0x14091ad01: shr r8, 0x20
    r8 = t110;

    // 0x14091ad05: shr r8, cl
    r8 = t111;

    // 0x14091ad12: add rcx, rdi
    rcx = t112;

    // 0x14091ad15: xor r8, r9
    r8 = t113;

    // 0x14091ad18: imul r8, rdx
    r8 = t114;

    // 0x14091ad1c: xor r8, qword ptr [rbp - 0x80]
    r8 = t115;

    // 0x14091ad20: mov r12, qword ptr [rbp - 0x28]
    r12 = v4214;

    // 0x14091ad28: lea rdx, [rax + rcx]
    rdx = v5791;

    // 0x14091ad2c: add rdx, rbx
    rdx = t116;

    // 0x14091ad2f: mov rdi, r8
    rdi = v5876;

    // 0x14091ad32: sub rdi, rbx
    rdi = t117;

    // 0x14091ad35: sub rdi, rax
    rdi = t118;

    // 0x14091ad38: sub rdi, rcx
    rdi = v5909;

    // 0x14091ad45: sub rax, rdx
    rax = t119;

    // 0x14091ad48: imul rax, qword ptr [rbp - 0x48]
    rax = v5927;

    // 0x14091ad4d: sub rdi, rax
    rdi = t120;

    // 0x14091ad5a: add r9, rdi
    r9 = t121;

    // 0x14091ad5d: add rdx, qword ptr [rbp - 0x58]
    rdx = t122;

    // 0x14091ad61: add rdx, rax
    rdx = t123;

    // 0x14091ad6e: add r15, rdx
    r15 = t124;

    // 0x14091ad71: imul r9, qword ptr [rbp - 0x50]
    r9 = t125;

    // 0x14091ad76: add r15, r9
    r15 = t126;

    // 0x14091ad87: and rax, r11
    rax = t127;

    // 0x14091ad8a: add rax, rax
    rax = t128;

    // 0x14091ad97: add rdi, r11
    rdi = t129;

    // 0x14091ad9a: mov rdx, rdi
    rdx = v6025;

    // 0x14091ad9d: sub rdi, rax
    rdi = t130;

    // 0x14091ada0: mov rax, r13
    rax = v5709;

    // 0x14091ada3: or rax, r14
    rax = t131;

    // 0x14091adb0: mov rbx, r11
    rbx = v5815;

    // 0x14091adb3: and rbx, r9
    rbx = t132;

    // 0x14091adb6: and rdx, r9
    rdx = t133;

    // 0x14091adb9: mov r14, r11
    r14 = v5815;

    // 0x14091adbc: shr r14, 0x2a
    r14 = t134;

    // 0x14091adc0: shr r11, 0x29
    r11 = t135;

    // 0x14091adc4: and r11d, 0x317413
    r11 = t136;

    // 0x14091adce: adc r14d, 0
    r14 = t137;

    // 0x14091add2: and rdi, r9
    rdi = t138;

    // 0x14091add8: sbb r14d, r11d
    r14 = t139;

    // 0x14091addb: add r14d, 0x18ba09
    r14 = t140;

    // 0x14091ade2: shl r14, 0x2a
    r14 = t141;

    // 0x14091ade6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4426;

    // 0x14091aded: sub rdi, rcx
    rdi = t142;

    // 0x14091adf0: add rdi, r14
    rdi = t143;

    // 0x14091adf3: imul rdi, rax
    rdi = t144;

    // 0x14091adf7: add rcx, rdi
    rcx = t145;

    // 0x14091ae04: sub rax, rcx
    rax = t146;

    // 0x14091ae07: imul rax, qword ptr [rbp - 8]
    rax = v6183;

    // 0x14091ae0c: sub rsi, rcx
    rsi = t147;

    // 0x14091ae0f: lea rdx, [rcx + rax]
    rdx = t148;

    // 0x14091ae13: add rdi, rax
    rdi = t149;

    // 0x14091ae16: sub rsi, rax
    rsi = t150;

    // 0x14091ae19: neg rdi
    rdi = t151;

    // 0x14091ae1c: mov r13, r12
    r13 = v5883;

    // 0x14091ae23: add rdx, rdi
    rdx = v6203;

    // 0x14091ae26: sub rsi, rdi
    rsi = v6213;

    // 0x14091ae29: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4288;

    // 0x14091ae30: imul rsi, r14
    rsi = t152;

    // 0x14091ae34: add rsi, rdx
    rsi = t153;

    // 0x14091ae37: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3925;

    // 0x14091ae51: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2807;

    // 0x14091ae58: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4439;

    // 0x14091ae5f: sub rax, rsi
    rax = t154;

    // 0x14091ae6c: add rdx, rax
    rdx = t155;

    // 0x14091ae6f: imul rdx, r14
    rdx = t156;

    // 0x14091ae73: add rdx, rsi
    rdx = t157;

    // 0x14091ae85: mov rdx, rdi
    rdx = v6291;

    // 0x14091ae96: or rdx, r13
    rdx = v6229;

    // 0x14091ae99: mov rsi, rdx
    rsi = v6372;

    // 0x14091ae9c: or rdx, r14
    rdx = v6251;

    // 0x14091aea9: imul rdi, rdx
    rdi = t158;

    // 0x14091aeb7: add rdx, rdi
    rdx = t159;

    // 0x14091aeba: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4469;

    // 0x14091aec1: imul rdx, rdi
    rdx = t160;

    // 0x14091aec5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4456;

    // 0x14091aecc: sub rdi, rcx
    rdi = t161;

    // 0x14091aecf: imul rdi, r14
    rdi = t162;

    // 0x14091aed3: add rdi, rcx
    rdi = t163;

    // 0x14091aee8: add rdi, qword ptr [rbp - 0x68]
    rdi = v6443;

    // 0x14091aef6: mov r15, qword ptr [rbp - 0x88]
    r15 = v5179;

    // 0x14091af0c: sub r9, rsi
    r9 = v6469;

    // 0x14091af2a: sub rdi, rsi
    rdi = v6461;

    // 0x14091af2d: add rsi, r9
    rsi = v6501;

    // 0x14091af30: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4273;

    // 0x14091af34: imul r11, rcx
    r11 = v6491;

    // 0x14091af4b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4255;

    // 0x14091af4f: imul rdi, rbx
    rdi = t164;

    // 0x14091af53: add r9, rdi
    r9 = t165;

    // 0x14091af5e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4398;

    // 0x14091af75: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3294;

    // 0x14091af79: sub rax, rsi
    rax = t166;

    // 0x14091af86: add rdx, rax
    rdx = t167;

    // 0x14091af89: imul rdx, r14
    rdx = t168;

    // 0x14091af8d: add rdx, rsi
    rdx = t169;

    // 0x14091afa2: mov r9, qword ptr [rbp - 8]
    r9 = v4319;

    // 0x14091afa6: imul rax, r9
    rax = v6645;

    // 0x14091afba: add rax, r8
    rax = t170;

    // 0x14091afc1: sub rax, rdx
    rax = v6671;

    // 0x14091afce: add rsi, rax
    rsi = t171;

    // 0x14091afdb: imul rax, r9
    rax = v6701;

    // 0x14091afe3: add rax, rdx
    rax = v6707;

    // 0x14091aff3: imul rsi, rbx
    rsi = t172;

    // 0x14091aff7: add rdx, rsi
    rdx = t173;

    // 0x14091b00c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3228;

    // 0x14091b02c: add rdx, rsi
    rdx = v6770;

    // 0x14091b02f: imul rdx, qword ptr [rbp - 0x40]
    rdx = v6772;

    // 0x14091b044: imul rdi, qword ptr [rbp - 0x30]
    rdi = t174;

    // 0x14091b049: sub rsi, rdi
    rsi = t175;

    // 0x14091b056: add r8, rsi
    r8 = t176;

    // 0x14091b059: imul r8, r9
    r8 = v6816;

    // 0x14091b05d: sub rsi, r8
    rsi = t177;

    // 0x14091b06a: add r9, rsi
    r9 = t178;

    // 0x14091b071: sub rsi, r9
    rsi = v6828;

    // 0x14091b07e: add r10, rsi
    r10 = t179;

    // 0x14091b081: imul r10, rcx
    r10 = v6860;

    // 0x14091b085: sub rsi, r10
    rsi = t180;

    // 0x14091b092: add r11, rsi
    r11 = t181;

    // 0x14091b095: imul r11, rbx
    r11 = t182;

    // 0x14091b099: add rax, r15
    rax = v6455;

    // 0x14091b09f: add rax, rdi
    rax = t183;

    // 0x14091b0a2: add rax, r8
    rax = t184;

    // 0x14091b0a5: add rax, r9
    rax = v6918;

    // 0x14091b0a8: add rax, r10
    rax = t185;

    // 0x14091b0ab: add rax, r11
    rax = t186;

    // 0x14091b0b8: add rdx, rax
    rdx = t187;

    // 0x14091b0bb: add rdx, qword ptr [rbp - 0x20]
    rdx = t188;

    // 0x14091b0c6: pop rbp
    rbp = v2057;

    // 0x14039a3d2: mov rsp, r12
    rsp = v6265;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6257;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6324;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v6424;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6559;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6578;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6406;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6626;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000470a: pop rbx
    rbx = v7044;

    // 0x14000470b: pop rbp
    rbp = v7036;

    // 0x14000470c: pop rdi
    rdi = v7046;

    // 0x14000470d: pop rsi
    rsi = v7014;

    // 0x14000470e: pop r12
    r12 = v7004;

    // 0x140004710: pop r13
    r13 = v7028;

    // 0x140004712: pop r14
    r14 = v7006;

    // 0x140004714: pop r15
    r15 = v7030;

    // 0x14038d0ae: pop rax
    rax = v7184;

    // 0x14038d0c9: pop rax
    rax = v7441;

    // 0x14038d18b: pop rbx
    rbx = v7194;

    // 0x14038d18c: pop rax
    rax = v7488;

    // 0x14280a2e8: mov rax, qword ptr [r12]
    rax = v7837;

    // 0x140c756ea: mov rbp, rsp
    rbp = v7930;

    // 0x140c756ed: sub rsp, 0x490
    rsp = 0x7fff001fe9a0;

    // 0x140c756f4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v7475;

    // 0x140c75700: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7566;

    // 0x140c7570c: mov r13, qword ptr [r12 + 0x198]
    r13 = v7891;

    // 0x140c75738: mov r8, rax
    r8 = v8010;

    // 0x140c7574e: mov rdx, rcx
    rdx = v8031;

    // 0x140c75751: mov rdi, rcx
    rdi = v8031;

    // 0x140c7575b: mov rcx, rdx
    rcx = v8046;

    // 0x140c75762: mov rsi, rdx
    rsi = v8046;

    // 0x140c7577a: mov r9, rsi
    r9 = v8084;

    // 0x140c75787: mov rsi, rdi
    rsi = v8037;

    // 0x140c7578a: mov r11, rdi
    r11 = v8037;

    // 0x140c75794: mov rcx, rsi
    rcx = v8103;

    // 0x140c7579b: mov rdi, rsi
    rdi = v8103;

    // 0x140c757a2: mov rdx, r8
    rdx = v8018;

    // 0x140c757c7: mov r10, rax
    r10 = v8176;

    // 0x140c757db: mov rdi, r11
    rdi = v8094;

    // 0x140c757de: mov r14, r11
    r14 = v8094;

    // 0x140c757ef: mov rcx, rdi
    rcx = v8215;

    // 0x140c757f6: mov r8, rdi
    r8 = v8215;

    // 0x140c7580a: mov r11, r9
    r11 = v8088;

    // 0x140c7581e: sete bl
    rbx = t189;

    // 0x140c7582e: mov r8, r14
    r8 = v8195;

    // 0x140c75838: mov rcx, r8
    rcx = v8301;

    // 0x140c7583f: mov r9, r8
    r9 = v8301;

    // 0x140c75850: mov eax, ebx
    rax = t190;

    // 0x140c75852: and al, r10b
    rax = t191;

    // 0x140c758ab: sub r9, rdx
    r9 = v8441;

    // 0x140c758c6: mov rax, qword ptr [r12 + 0xc0]
    rax = v7550;

    // 0x140c758f3: mov rsi, qword ptr [r12 + 8]
    rsi = v6994;

    // 0x140c758f8: add rsi, rax
    rsi = t192;

    // 0x140c7592a: mov rax, qword ptr [r12 + 0x30]
    rax = v7000;

    // 0x140c7592f: add rax, rsi
    rax = t193;

    // 0x140c75946: mov rax, r15
    rax = v8075;

    // 0x140c75949: mov r13, qword ptr [rbp - 0x50]
    r13 = v7952;

    // 0x140c75964: lea rax, [rdx + r15]
    rax = v8075;

    // 0x140c75968: mov rcx, qword ptr [r12]
    rcx = v7870;

    // 0x140c75973: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7212;

    // 0x140c7597f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7024;

    // 0x140c7598e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7197;

    // 0x140c7599d: mov ecx, dword ptr [r12 + 0x158]
    rcx = t194;

    // 0x140c759ca: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7050;

    // 0x140c75a48: mov r14, rdi
    r14 = v8799;

    // 0x140c75a4b: xor r14, rax
    r14 = v8927;

    // 0x140c75a52: mov rcx, r14
    rcx = v8938;

    // 0x140c75a59: mov r11, r14
    r11 = v8938;

    // 0x140c75a74: mov r12, rdi
    r12 = v8799;

    // 0x140c75a77: xor r12, r15
    r12 = v8967;

    // 0x140c75a7e: mov rcx, r12
    rcx = v8989;

    // 0x140c75a85: mov r10, r12
    r10 = v8989;

    // 0x140c75ab7: mov r11, rdi
    r11 = v8799;

    // 0x140c75aba: xor r11, rax
    r11 = v9056;

    // 0x140c75ac1: mov rcx, r11
    rcx = v9067;

    // 0x140c75ac8: mov r15, r11
    r15 = v9067;

    // 0x140c75af6: xor rdi, r11
    rdi = v9130;

    // 0x140c75afd: mov rcx, rdi
    rcx = v9139;

    // 0x140c75b04: mov r14, rdi
    r14 = v9139;

    // 0x140c75b45: mov r11, qword ptr [rbp - 0x40]
    r11 = v8630;

    // 0x140c75b4d: imul rax, rdi
    rax = v9256;

    // 0x140c75b5e: mov rbx, rcx
    rbx = v9264;

    // 0x140c75b6a: mov r10, qword ptr [rbp - 0x100]
    r10 = v8419;

    // 0x140c75b75: add rsi, r8
    rsi = v9298;

    // 0x140c75b90: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7978;

    // 0x140c75bab: imul rsi, rdi
    rsi = v9345;

    // 0x140c75bc3: add rcx, rax
    rcx = v9386;

    // 0x140c75be4: imul rsi, rdi
    rsi = v9425;

    // 0x140c75bf8: mov r13, r10
    r13 = v9306;

    // 0x140c75bfb: add r8, rax
    r8 = v9455;

    // 0x140c75c36: mov rax, r12
    rax = v9322;

    // 0x140c75c41: or r8, rax
    r8 = v9545;

    // 0x140c75c4e: mov rax, r8
    rax = v9552;

    // 0x140c75c51: xor rax, rdx
    rax = v9559;

    // 0x140c75c58: mov rcx, rax
    rcx = v9570;

    // 0x140c75c5f: mov r11, rax
    r11 = v9570;

    // 0x140c75c73: mov rbx, r8
    rbx = v9552;

    // 0x140c75c76: xor rbx, r9
    rbx = v9599;

    // 0x140c75c7d: mov rcx, rbx
    rcx = v9610;

    // 0x140c75c84: mov r10, rbx
    r10 = v9610;

    // 0x140c75cd6: mov r11, r8
    r11 = v9552;

    // 0x140c75cd9: xor r11, rax
    r11 = v9703;

    // 0x140c75ce0: mov rcx, r11
    rcx = v9714;

    // 0x140c75ce7: mov r14, r11
    r14 = v9714;

    // 0x140c75d1a: xor r8, rax
    r8 = v9777;

    // 0x140c75d21: mov rcx, r8
    rcx = v9786;

    // 0x140c75d28: mov r11, r8
    r11 = v9786;

    // 0x140c75d5f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8630;

    // 0x140c75d66: imul rax, rcx
    rax = v9883;

    // 0x140c75d7c: add rbx, r9
    rbx = v9919;

    // 0x140c75d7f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7965;

    // 0x140c75d95: lea r9, [rax + rcx]
    r9 = v9941;

    // 0x140c75da3: mov rdi, r9
    rdi = v9972;

    // 0x140c75dad: mov rcx, rdi
    rcx = v9985;

    // 0x140c75db4: mov r8, rdi
    r8 = v9985;

    // 0x140c75dcb: mov r10, r9
    r10 = v9972;

    // 0x140c75dd5: mov rcx, r10
    rcx = v10032;

    // 0x140c75ddc: mov r14, r10
    r14 = v10032;

    // 0x140c75e20: mov rdx, rcx
    rdx = v10119;

    // 0x140c75e34: mov r8, r9
    r8 = v9972;

    // 0x140c75e3e: mov rcx, r8
    rcx = v10145;

    // 0x140c75e45: mov r15, r8
    r15 = v10145;

    // 0x140c75e6b: mov rsi, rcx
    rsi = v10209;

    // 0x140c75e86: mov rcx, r9
    rcx = v10233;

    // 0x140c75e8d: mov r15, r9
    r15 = v10233;

    // 0x140c75ea1: mov r14, rsi
    r14 = v10211;

    // 0x140c75ec7: mov rdi, rcx
    rdi = v10310;

    // 0x140c75ece: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9494;

    // 0x140c75eda: mov rax, qword ptr [rbp - 0x78]
    rax = v9479;

    // 0x140c75ee9: or rdx, rax
    rdx = v10343;

    // 0x140c75f03: mov r13, rdx
    r13 = v10370;

    // 0x140c75f06: xor r13, rsi
    r13 = v10377;

    // 0x140c75f0d: mov rcx, r13
    rcx = v10388;

    // 0x140c75f14: mov r12, r13
    r12 = v10388;

    // 0x140c75f2b: mov rax, rdx
    rax = v10370;

    // 0x140c75f2e: xor rax, r13
    rax = v10424;

    // 0x140c75f35: mov rcx, rax
    rcx = v10435;

    // 0x140c75f3c: mov r15, rax
    r15 = v10435;

    // 0x140c75f72: mov r15, rdx
    r15 = v10370;

    // 0x140c75f75: xor r15, rax
    r15 = v10505;

    // 0x140c75f7c: mov rcx, r15
    rcx = v10516;

    // 0x140c75f83: mov rsi, r15
    rsi = v10516;

    // 0x140c75fb5: xor rdx, rax
    rdx = v10582;

    // 0x140c75fbc: mov rcx, rdx
    rcx = v10591;

    // 0x140c75fc3: mov rsi, rdx
    rsi = v10591;

    // 0x140c75fe9: or rcx, r15
    rcx = v10655;

    // 0x140c75fec: mov r9, qword ptr [rbp - 0x330]
    r9 = v9232;

    // 0x140c75ff3: mov rax, r9
    rax = v10664;

    // 0x140c75ff9: or rax, r14
    rax = v10668;

    // 0x140c76009: mov rax, qword ptr [rbp - 0x40]
    rax = v8630;

    // 0x140c76010: imul r13, rax
    r13 = v10709;

    // 0x140c7602a: add r10, r11
    r10 = v10745;

    // 0x140c7602d: mov rcx, qword ptr [rbp - 8]
    rcx = v9322;

    // 0x140c7603f: mov rdx, rcx
    rdx = v10767;

    // 0x140c76042: mov rdi, rcx
    rdi = v10767;

    // 0x140c76045: xor rdx, rax
    rdx = v10774;

    // 0x140c7604c: mov rcx, rdx
    rcx = v10787;

    // 0x140c76053: mov r12, rdx
    r12 = v10787;

    // 0x140c7606a: mov rsi, rdi
    rsi = v10778;

    // 0x140c7606d: xor rsi, rdx
    rsi = v10823;

    // 0x140c76074: mov rcx, rsi
    rcx = v10834;

    // 0x140c7607b: mov r8, rsi
    r8 = v10834;

    // 0x140c760da: mov rdx, rdi
    rdx = v10778;

    // 0x140c760dd: xor rdx, rax
    rdx = v10929;

    // 0x140c760e4: mov rcx, rdx
    rcx = v10951;

    // 0x140c760eb: mov rsi, rdx
    rsi = v10951;

    // 0x140c76129: mov rdx, rdi
    rdx = v10778;

    // 0x140c7612c: xor rdx, rax
    rdx = v11038;

    // 0x140c76133: mov rcx, rdx
    rcx = v11049;

    // 0x140c7613a: mov rsi, rdx
    rsi = v11049;

    // 0x140c7618e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9494;

    // 0x140c76199: or r10, rax
    r10 = v11153;

    // 0x140c7619c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9479;

    // 0x140c761b1: or r10, rcx
    r10 = v11189;

    // 0x140c761be: mov rdx, r10
    rdx = v11205;

    // 0x140c761c1: xor rdx, rbx
    rdx = v11212;

    // 0x140c761c8: mov rcx, rdx
    rcx = v11223;

    // 0x140c761cf: mov rax, rdx
    rax = v11223;

    // 0x140c761e6: mov r13, r10
    r13 = v11205;

    // 0x140c761e9: xor r13, rdx
    r13 = v11259;

    // 0x140c761f0: mov rcx, r13
    rcx = v11270;

    // 0x140c761f7: mov rsi, r13
    rsi = v11270;

    // 0x140c76221: mov r8, rdx
    r8 = v11338;

    // 0x140c76235: mov rdx, r10
    rdx = v11205;

    // 0x140c76238: xor rdx, rax
    rdx = v11353;

    // 0x140c7623f: mov rcx, rdx
    rcx = v11364;

    // 0x140c76246: mov r13, rdx
    r13 = v11364;

    // 0x140c76276: xor r10, rax
    r10 = v11430;

    // 0x140c7627d: mov rcx, r10
    rcx = v11439;

    // 0x140c76284: mov rdx, r10
    rdx = v11439;

    // 0x140c762ba: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10209;

    // 0x140c762c5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10119;

    // 0x140c762cf: or rdx, rcx
    rdx = v11534;

    // 0x140c762d2: mov rcx, rdi
    rcx = v11133;

    // 0x140c762d5: or rcx, r9
    rcx = v11557;

    // 0x140c762db: or rsi, rbx
    rsi = v11503;

    // 0x140c762eb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8630;

    // 0x140c762f3: imul rax, rcx
    rax = v11607;

    // 0x140c762f7: mov r8, qword ptr [rbp - 0x38]
    r8 = v9280;

    // 0x140c76301: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7952;

    // 0x140c7630b: mov r9, qword ptr [rbp - 0x100]
    r9 = v8419;

    // 0x140c76316: add r11, r14
    r11 = v11641;

    // 0x140c76323: movdqu xmm0, xmmword ptr [rax + r11]
    zmm0 = 0x0;

    // 0x140c76333: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7978;

    // 0x140c76350: imul rsi, rcx
    rsi = v11688;

    // 0x140c76361: add rax, rdx
    rax = v11724;

    // 0x140c76380: mov r8, qword ptr [rbp - 0x240]
    r8 = v8481;

    // 0x140c763a2: imul rdi, rcx
    rdi = v11779;

    // 0x140c763c0: add rdx, rsi
    rdx = v11819;

    // 0x140c763f0: imul rdi, rcx
    rdi = v11862;

    // 0x140c76404: add rdx, rsi
    rdx = v11892;

    // 0x140c76437: pshufd xmm4, xmm3, 0xee
    zmm4 = 0x0;

    // 0x140c76463: mov rax, r9
    rax = v12019;

    // 0x140c76466: mov rdi, qword ptr [rbp - 8]
    rdi = v9322;

    // 0x140c764a3: movdqu xmm1, xmmword ptr [rsi + rdx]
    zmm1 = 0x0;

    // 0x140c764cc: or rax, rcx
    rax = v12138;

    // 0x140c764d6: mov r9, rcx
    r9 = v12161;

    // 0x140c764f4: mov rsi, rdi
    rsi = v12206;

    // 0x140c764f7: mov r8, rdi
    r8 = v12206;

    // 0x140c76512: or rax, rsi
    rax = v12223;

    // 0x140c7655a: or rax, rcx
    rax = v12344;

    // 0x140c7655d: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x140c76562: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x140c7656e: mov r10, rcx
    r10 = v12371;

    // 0x140c7657b: mov r11, rsi
    r11 = v12384;

    // 0x140c76586: mov rdx, rsi
    rdx = v12405;

    // 0x140c76589: mov rdi, rsi
    rdi = v12405;

    // 0x140c765a4: or rax, rdx
    rax = v12422;

    // 0x140c765e6: or rax, rcx
    rax = v12536;

    // 0x140c765fe: mov rsi, rdi
    rsi = v12587;

    // 0x140c76601: mov r8, rdi
    r8 = v12587;

    // 0x140c7661c: or rax, rsi
    rax = v12604;

    // 0x140c76664: or rax, rcx
    rax = v12725;

    // 0x140c76671: mov rdx, rax
    rdx = v12741;

    // 0x140c76674: xor rdx, rdi
    rdx = v12748;

    // 0x140c7667b: mov rcx, rdx
    rcx = v12759;

    // 0x140c76682: mov rsi, rdx
    rsi = v12759;

    // 0x140c76689: shr rsi, cl
    rsi = v12774;

    // 0x140c76699: mov r9, rax
    r9 = v12741;

    // 0x140c7669c: xor r9, r8
    r9 = v12795;

    // 0x140c766a3: mov rcx, r9
    rcx = v12806;

    // 0x140c766aa: mov rdx, r9
    rdx = v12806;

    // 0x140c766e6: mov rdi, rax
    rdi = v12741;

    // 0x140c766e9: xor rdi, rsi
    rdi = v12887;

    // 0x140c766f0: mov rcx, rdi
    rcx = v12898;

    // 0x140c766f7: mov r8, rdi
    r8 = v12898;

    // 0x140c7672f: xor rax, rsi
    rax = v12975;

    // 0x140c76736: mov rcx, rax
    rcx = v12984;

    // 0x140c7673d: mov rdi, rax
    rdi = v12984;

    // 0x140c7676a: mov rdx, r10
    rdx = v12375;

    // 0x140c76779: mov rcx, r11
    rcx = v12388;

    // 0x140c76782: mov rdi, rdx
    rdi = v13099;

    // 0x140c76791: mov rsi, r10
    rsi = v12375;

    // 0x140c76798: mov rdx, r11
    rdx = v12388;

    // 0x140c767cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v12161;

    // 0x140c767fe: mov r9, r8
    r9 = v13305;

    // 0x140c76818: mov rax, r14
    rax = v11985;

    // 0x140c76826: mov rdi, r11
    rdi = v13237;

    // 0x140c7682d: mov rax, r13
    rax = v11965;

    // 0x140c7683b: mov r8, r12
    r8 = v12185;

    // 0x140c7683e: mov r11, r12
    r11 = v12185;

    // 0x140c76871: mov rsi, r13
    rsi = v11965;

    // 0x140c76878: mov rcx, r14
    rcx = v11985;

    // 0x140c76888: mov r8, rdi
    r8 = v13516;

    // 0x140c768a3: mov rsi, r13
    rsi = v11965;

    // 0x140c768aa: mov rdi, r14
    rdi = v11985;

    // 0x140c768ad: mov r12, r14
    r12 = v11985;

    // 0x140c768dd: mov rax, r10
    rax = v12375;

    // 0x140c768e5: mov r14, qword ptr [rbp - 0x48]
    r14 = v12388;

    // 0x140c768f8: mov r8, rdi
    r8 = v13702;

    // 0x140c76913: mov rsi, r10
    rsi = v12375;

    // 0x140c7691a: mov rdi, r14
    rdi = v13683;

    // 0x140c76957: mov rsi, rdx
    rsi = v13849;

    // 0x140c7695a: xor rsi, r8
    rsi = v13856;

    // 0x140c76961: mov rcx, rsi
    rcx = v13867;

    // 0x140c76968: mov rdi, rsi
    rdi = v13867;

    // 0x140c7697f: mov r10, rdx
    r10 = v13849;

    // 0x140c76982: xor r10, r9
    r10 = v13903;

    // 0x140c76989: mov rcx, r10
    rcx = v13914;

    // 0x140c76990: mov rsi, r10
    rsi = v13914;

    // 0x140c76997: shr rsi, cl
    rsi = v13929;

    // 0x140c769cd: mov r8, rdx
    r8 = v13849;

    // 0x140c769d0: xor r8, rdi
    r8 = v13995;

    // 0x140c769d7: mov rcx, r8
    rcx = v14006;

    // 0x140c769de: mov r9, r8
    r9 = v14006;

    // 0x140c76a16: xor rdx, rdi
    rdx = v14083;

    // 0x140c76a1d: mov rcx, rdx
    rcx = v14092;

    // 0x140c76a24: mov r8, rdx
    r8 = v14092;

    // 0x140c76a55: mov rsi, r13
    rsi = v11965;

    // 0x140c76a65: mov rdx, r12
    rdx = v13582;

    // 0x140c76a6f: mov rdi, rsi
    rdi = v14218;

    // 0x140c76a82: mov rsi, r12
    rsi = v13582;

    // 0x140c76aaa: mov r12, qword ptr [rbp - 0x38]
    r12 = v12161;

    // 0x140c76aae: mov rdx, r12
    rdx = v14336;

    // 0x140c76ab5: mov r13, r11
    r13 = v13400;

    // 0x140c76ab8: mov rsi, r11
    rsi = v13400;

    // 0x140c76ace: mov r9, rdi
    r9 = v14381;

    // 0x140c76adb: mov r8, rdx
    r8 = v14398;

    // 0x140c76ae5: mov rdx, r12
    rdx = v14336;

    // 0x140c76ae8: mov r10, r12
    r10 = v14336;

    // 0x140c76aef: mov rdi, r11
    rdi = v13400;

    // 0x140c76b4d: mov r8, rdi
    r8 = v14571;

    // 0x140c76bc2: mov rdi, rsi
    rdi = v14762;

    // 0x140c76c13: mov rdx, r14
    rdx = v13683;

    // 0x140c76c1e: mov rcx, rax
    rcx = v13672;

    // 0x140c76c2d: mov rdx, r8
    rdx = v14953;

    // 0x140c76c34: or rbx, rdx
    rbx = v14957;

    // 0x140c76c7c: or rbx, rcx
    rbx = v15070;

    // 0x140c76c90: mov rdx, rsi
    rdx = v15119;

    // 0x140c76c93: mov rdi, rsi
    rdi = v15119;

    // 0x140c76cae: or rbx, rdx
    rbx = v15136;

    // 0x140c76cf1: or rbx, rcx
    rbx = v15248;

    // 0x140c76cf4: mov rdx, r10
    rdx = v14420;

    // 0x140c76cfb: mov rcx, r13
    rcx = v14347;

    // 0x140c76d07: mov rdx, rsi
    rdx = v15297;

    // 0x140c76d0a: mov rdi, rsi
    rdi = v15297;

    // 0x140c76d25: or rbx, rdx
    rbx = v15314;

    // 0x140c76d28: mov rax, qword ptr [rbp - 0x60]
    rax = v13582;

    // 0x140c76d2c: mov rdx, rax
    rdx = v15337;

    // 0x140c76d3a: mov r14, qword ptr [rbp - 0x58]
    r14 = v11965;

    // 0x140c76d3e: mov rdx, r14
    rdx = v15359;

    // 0x140c76d51: mov rdx, rax
    rdx = v15337;

    // 0x140c76d5f: mov rdx, r10
    rdx = v14420;

    // 0x140c76d66: mov rsi, r14
    rsi = v15359;

    // 0x140c76d69: mov r8, r14
    r8 = v15359;

    // 0x140c76d77: mov rsi, r13
    rsi = v14347;

    // 0x140c76dad: or rbx, rcx
    rbx = v15512;

    // 0x140c76db0: mov rdx, r10
    rdx = v14420;

    // 0x140c76db7: mov rcx, r13
    rcx = v14347;

    // 0x140c76dc3: mov rdx, rsi
    rdx = v15561;

    // 0x140c76dc6: mov rdi, rsi
    rdi = v15561;

    // 0x140c76de1: or rbx, rdx
    rbx = v15578;

    // 0x140c76de4: mov rdx, rax
    rdx = v15337;

    // 0x140c76df2: mov rdx, r14
    rdx = v15359;

    // 0x140c76e05: mov rdx, rax
    rdx = v15337;

    // 0x140c76e13: mov rdx, r10
    rdx = v14420;

    // 0x140c76e1a: mov rsi, r14
    rsi = v15359;

    // 0x140c76e28: mov rsi, r13
    rsi = v14347;

    // 0x140c76e5e: or rbx, rcx
    rbx = v15770;

    // 0x140c76e6b: mov rdi, rbx
    rdi = v15786;

    // 0x140c76e6e: xor rdi, rdx
    rdi = v15793;

    // 0x140c76e75: mov rcx, rdi
    rcx = v15804;

    // 0x140c76e7c: mov r9, rdi
    r9 = v15804;

    // 0x140c76e90: mov r10, rbx
    r10 = v15786;

    // 0x140c76e93: xor r10, rsi
    r10 = v15833;

    // 0x140c76e9a: mov rcx, r10
    rcx = v15844;

    // 0x140c76ea1: mov r14, r10
    r14 = v15844;

    // 0x140c76ee3: mov r9, r8
    r9 = v15427;

    // 0x140c76f32: mov rax, qword ptr [rbp - 0x38]
    rax = v12161;

    // 0x140c76f5c: mov r9, rdi
    r9 = v16143;

    // 0x140c76f69: mov r10, rcx
    r10 = v16160;

    // 0x140c76fb4: mov rcx, r15
    rcx = v14732;

    // 0x140c76fbb: mov rdi, r12
    rdi = v14743;

    // 0x140c76fca: mov rsi, rdx
    rsi = v16312;

    // 0x140c76fe9: mov r14, qword ptr [rbp - 0x48]
    r14 = v12388;

    // 0x140c76fed: mov rcx, r14
    rcx = v16367;

    // 0x140c76ff5: mov rdx, r12
    rdx = v14743;

    // 0x140c7700d: mov r8, qword ptr [rbp - 0x70]
    r8 = v13672;

    // 0x140c7703a: mov rsi, rdx
    rsi = v16444;

    // 0x140c770c6: mov rdx, rsi
    rdx = v16691;

    // 0x140c770cd: or r9, rdx
    r9 = v16695;

    // 0x140c770e7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13351;

    // 0x140c77115: or r9, rax
    r9 = v16798;

    // 0x140c77118: mov rcx, r8
    rcx = v16422;

    // 0x140c7711f: mov r10, r14
    r10 = v16367;

    // 0x140c77122: mov rdx, r14
    rdx = v16367;

    // 0x140c77130: mov rcx, rsi
    rcx = v16851;

    // 0x140c7714b: or r9, rcx
    r9 = v16866;

    // 0x140c77155: mov rcx, r8
    rcx = v16422;

    // 0x140c7715c: mov rdi, r14
    rdi = v16367;

    // 0x140c77194: or r9, rax
    r9 = v16989;

    // 0x140c771a8: mov rcx, rdx
    rcx = v17038;

    // 0x140c771ab: mov rsi, rdx
    rsi = v17038;

    // 0x140c771c6: or r9, rcx
    r9 = v17055;

    // 0x140c771cd: mov rcx, r15
    rcx = v14732;

    // 0x140c771d4: mov rdx, r12
    rdx = v14743;

    // 0x140c77209: or r9, rax
    r9 = v17167;

    // 0x140c7720c: mov rcx, r15
    rcx = v14732;

    // 0x140c77213: mov rax, r12
    rax = v14743;

    // 0x140c7721f: mov rcx, rdx
    rcx = v17216;

    // 0x140c77222: mov rsi, rdx
    rsi = v17216;

    // 0x140c7723d: or r9, rcx
    r9 = v17233;

    // 0x140c77244: mov rcx, r15
    rcx = v14732;

    // 0x140c7724b: mov rdx, r12
    rdx = v14743;

    // 0x140c77280: or r9, rax
    r9 = v17345;

    // 0x140c7728d: mov rdx, r9
    rdx = v17361;

    // 0x140c77290: xor rdx, r8
    rdx = v17368;

    // 0x140c77297: mov rcx, rdx
    rcx = v17379;

    // 0x140c7729e: mov rax, rdx
    rax = v17379;

    // 0x140c772a5: shr rax, cl
    rax = v17394;

    // 0x140c772b2: mov rsi, r9
    rsi = v17361;

    // 0x140c772b5: xor rsi, rdi
    rsi = v17408;

    // 0x140c772bc: mov rcx, rsi
    rcx = v17419;

    // 0x140c772c3: mov r14, rsi
    r14 = v17419;

    // 0x140c772f7: mov rdx, r12
    rdx = v14743;

    // 0x140c77302: mov rcx, r15
    rcx = v14732;

    // 0x140c7730b: mov rdi, rdx
    rdi = v17534;

    // 0x140c7731a: mov rsi, r12
    rsi = v14743;

    // 0x140c77321: mov rdx, r15
    rdx = v14732;

    // 0x140c77347: mov r8, r10
    r8 = v16830;

    // 0x140c7734a: mov rcx, r10
    rcx = v16830;

    // 0x140c77351: mov r11, qword ptr [rbp - 0x70]
    r11 = v13672;

    // 0x140c77355: mov rdx, r11
    rdx = v17667;

    // 0x140c7737b: mov rcx, r8
    rcx = v17656;

    // 0x140c77382: mov rsi, r11
    rsi = v17667;

    // 0x140c773c9: mov rcx, r8
    rcx = v17656;

    // 0x140c773d4: mov rsi, rdx
    rsi = v17865;

    // 0x140c77427: mov rdx, r15
    rdx = v14732;

    // 0x140c7742e: mov rcx, r12
    rcx = v14743;

    // 0x140c77479: mov r11, qword ptr [rbp - 0x38]
    r11 = v12161;

    // 0x140c77480: mov rdi, qword ptr [rbp - 0x158]
    rdi = v14347;

    // 0x140c774a2: mov rcx, r8
    rcx = v18166;

    // 0x140c774a9: or rax, rcx
    rax = v18206;

    // 0x140c774f0: or rax, rcx
    rax = v18318;

    // 0x140c774f3: mov rcx, r11
    rcx = v18152;

    // 0x140c774fa: mov rdx, rdi
    rdx = v18156;

    // 0x140c774fd: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11965;

    // 0x140c77510: mov rcx, r13
    rcx = v18376;

    // 0x140c77524: or rax, rcx
    rax = v18380;

    // 0x140c77527: mov rcx, r11
    rcx = v18152;

    // 0x140c7752e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v13582;

    // 0x140c7756c: or rax, rcx
    rax = v18489;

    // 0x140c7756f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v15363;

    // 0x140c77576: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v15341;

    // 0x140c77583: mov rcx, rdx
    rcx = v18524;

    // 0x140c7759b: or rax, rcx
    rax = v18539;

    // 0x140c7759e: mov rcx, rsi
    rcx = v18512;

    // 0x140c775a6: mov rsi, rcx
    rsi = v18572;

    // 0x140c775b7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15398;

    // 0x140c775e5: or rax, rcx
    rax = v18641;

    // 0x140c775e8: mov rdx, qword ptr [rbp - 0x3c0]
    rdx = v15603;

    // 0x140c775f1: mov rdi, qword ptr [rbp - 0x3c8]
    rdi = v15623;

    // 0x140c775fe: mov rdx, rsi
    rdx = v18678;

    // 0x140c77619: or rax, rdx
    rax = v18693;

    // 0x140c7761f: mov rdx, rdi
    rdx = v18668;

    // 0x140c77627: mov rdi, rdx
    rdi = v18733;

    // 0x140c77637: mov rcx, qword ptr [rbp - 0x110]
    rcx = v15658;

    // 0x140c77662: or rax, rcx
    rax = v18802;

    // 0x140c7766f: mov r11, rax
    r11 = v18818;

    // 0x140c77672: xor r11, rdx
    r11 = v18825;

    // 0x140c77679: mov rcx, r11
    rcx = v18836;

    // 0x140c77680: mov r8, r11
    r8 = v18836;

    // 0x140c77694: mov r15, rax
    r15 = v18818;

    // 0x140c77697: xor r15, rsi
    r15 = v18865;

    // 0x140c7769e: mov rcx, r15
    rcx = v18876;

    // 0x140c776a5: mov r12, r15
    r12 = v18876;

    // 0x140c776de: mov rsi, rbx
    rsi = v15786;

    // 0x140c776e1: xor rsi, rdx
    rsi = v18953;

    // 0x140c776e8: mov rcx, rsi
    rcx = v18964;

    // 0x140c776ef: mov r11, rsi
    r11 = v18964;

    // 0x140c77700: mov rdi, qword ptr [rbp - 0x268]
    rdi = v15880;

    // 0x140c7772a: mov rsi, rax
    rsi = v18818;

    // 0x140c7772d: xor rsi, rdx
    rsi = v19043;

    // 0x140c77734: mov rcx, rsi
    rcx = v19054;

    // 0x140c7773b: mov r11, rsi
    r11 = v19054;

    // 0x140c7776d: mov rsi, r9
    rsi = v17361;

    // 0x140c77770: xor rsi, rdx
    rsi = v19120;

    // 0x140c77777: mov rcx, rsi
    rcx = v19131;

    // 0x140c7777e: mov r11, rsi
    r11 = v19131;

    // 0x140c777b5: xor rax, rdx
    rax = v19208;

    // 0x140c777bc: mov rcx, rax
    rcx = v19217;

    // 0x140c777c3: mov rsi, rax
    rsi = v19217;

    // 0x140c777fa: xor r9, rdx
    r9 = v19294;

    // 0x140c77801: mov rcx, r9
    rcx = v19303;

    // 0x140c77808: mov rax, r9
    rax = v19303;

    // 0x140c7783a: xor rbx, rax
    rbx = v19369;

    // 0x140c77841: mov rcx, rbx
    rcx = v19378;

    // 0x140c77848: mov rdx, rbx
    rdx = v19378;

    // 0x140c77879: mov rax, qword ptr [rbp - 0xa0]
    rax = v8094;

    // 0x140c7788e: mov rcx, rax
    rcx = v19455;

    // 0x140c778a0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9941;

    // 0x140c778a4: add rdx, qword ptr [rbp - 0x1f8]
    rdx = v19504;

    // 0x140c778b5: mov r10, rdx
    r10 = v19506;

    // 0x140c778c3: mov rcx, r10
    rcx = v19536;

    // 0x140c778ca: mov r8, r10
    r8 = v19536;

    // 0x140c778e5: mov rcx, rdx
    rcx = v19574;

    // 0x140c778ec: mov r14, rdx
    r14 = v19574;

    // 0x140c778f6: mov rax, qword ptr [rbp - 0x210]
    rax = v10675;

    // 0x140c7790b: or rax, qword ptr [rbp - 0x2e0]
    rax = v19612;

    // 0x140c77912: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v13048;

    // 0x140c77923: mov rax, qword ptr [rbp - 0x280]
    rax = v14070;

    // 0x140c7792a: or rax, qword ptr [rbp - 0x2b0]
    rax = v13982;

    // 0x140c77931: or rax, qword ptr [rbp - 0x278]
    rax = v14156;

    // 0x140c77938: or rax, rcx
    rax = v19635;

    // 0x140c7793b: or rax, qword ptr [rbp - 0x3b8]
    rax = v19658;

    // 0x140c77942: or r11, qword ptr [rbp - 0x110]
    r11 = v19195;

    // 0x140c77949: or r11, rax
    r11 = v19665;

    // 0x140c7794c: or r15, qword ptr [rbp - 0x270]
    r15 = v15930;

    // 0x140c77953: or r15, r11
    r15 = v19679;

    // 0x140c77956: or r12, qword ptr [rbp - 0x48]
    r12 = v19030;

    // 0x140c7795a: or r12, qword ptr [rbp - 0x108]
    r12 = v19281;

    // 0x140c77961: or r12, r15
    r12 = v19693;

    // 0x140c77964: or r12, rsi
    r12 = v19714;

    // 0x140c77971: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7978;

    // 0x140c7797b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7952;

    // 0x140c7797f: mov rsi, rdi
    rsi = v19739;

    // 0x140c77982: mov r11, qword ptr [rbp - 0x240]
    r11 = v8481;

    // 0x140c7798f: mov rcx, qword ptr [rbp - 0x300]
    rcx = v11942;

    // 0x140c77996: imul rcx, r12
    rcx = v19761;

    // 0x140c7799a: mov rax, qword ptr [rbp - 0x318]
    rax = v11914;

    // 0x140c779a7: mov rbx, rcx
    rbx = v19763;

    // 0x140c779bd: mov r11, qword ptr [rbp - 0x100]
    r11 = v8419;

    // 0x140c779c8: add rax, rcx
    rax = v19805;

    // 0x140c779cb: mov rbx, rax
    rbx = v19819;

    // 0x140c779d7: imul esi, dword ptr [rbp - 0x218], 0x201008cb
    rsi = t195;

    // 0x140c779e1: sub esi, ecx
    rsi = t196;

    // 0x140c779e3: add esi, 0x598b8f13
    rsi = t197;

    // 0x140c779ed: mov rax, r11
    rax = v19813;

    // 0x140c77a12: mov rsi, rdi
    rsi = v19739;

    // 0x140c77a15: mov rbx, rdi
    rbx = v19739;

    // 0x140c77a75: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8515;

    // 0x140c77a94: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8630;

    // 0x140c77abb: imul rsi, r12
    rsi = v20065;

    // 0x140c77ad6: add r15, r11
    r15 = v20095;

    // 0x140c77afa: mov r15, r9
    r15 = v19730;

    // 0x140c77b25: add rsi, r11
    rsi = v20174;

    // 0x140c77b2f: mov r9, qword ptr [rbp - 0x38]
    r9 = v19486;

    // 0x140c77bbe: mov r8, qword ptr [rbp - 0x18]
    r8 = v19506;

    // 0x140c77bc2: mov rdx, r8
    rdx = v20346;

    // 0x140c77bcc: mov rcx, rdx
    rcx = v20357;

    // 0x140c77bd3: mov rsi, rdx
    rsi = v20357;

    // 0x140c77c1b: mov rdx, r8
    rdx = v20346;

    // 0x140c77c25: mov rcx, rdx
    rcx = v20474;

    // 0x140c77c2c: mov rsi, rdx
    rsi = v20474;

    // 0x140c77c74: mov rsi, r8
    rsi = v20346;

    // 0x140c77c82: mov rcx, rsi
    rcx = v20587;

    // 0x140c77c9a: mov rdx, qword ptr [rbp - 0x230]
    rdx = v10778;

    // 0x140c77ca1: xor rdx, rax
    rdx = v20625;

    // 0x140c77ca8: mov rcx, rdx
    rcx = v20636;

    // 0x140c77caf: mov r14, rdx
    r14 = v20636;

    // 0x140c77cd6: mov rax, qword ptr [rbp - 0x1b0]
    rax = v12125;

    // 0x140c77ce6: mov rbx, qword ptr [rbp - 0x170]
    rbx = v12206;

    // 0x140c77cfc: mov rax, qword ptr [rbp - 0x1a8]
    rax = v12331;

    // 0x140c77d0f: mov rax, qword ptr [rbp - 0xe8]
    rax = v12405;

    // 0x140c77d22: mov rax, qword ptr [rbp - 0xb0]
    rax = v12523;

    // 0x140c77d35: mov rax, qword ptr [rbp - 0xc8]
    rax = v12587;

    // 0x140c77d48: mov rax, qword ptr [rbp - 0x1c8]
    rax = v12712;

    // 0x140c77d6d: or rbx, rax
    rbx = v20888;

    // 0x140c77d8f: or rbx, rax
    rbx = v20915;

    // 0x140c77d92: mov rax, qword ptr [rbp - 0x290]
    rax = v14381;

    // 0x140c77daa: or rbx, rax
    rbx = v20940;

    // 0x140c77dad: mov rax, qword ptr [rbp - 0x378]
    rax = v14485;

    // 0x140c77dc5: or rbx, rax
    rbx = v20965;

    // 0x140c77dc8: mov rax, qword ptr [rbp - 0x1b8]
    rax = v14571;

    // 0x140c77de0: or rbx, rax
    rbx = v20990;

    // 0x140c77de3: mov rax, qword ptr [rbp - 0x128]
    rax = v14696;

    // 0x140c77dfb: or rbx, rax
    rbx = v21015;

    // 0x140c77dfe: mov rax, qword ptr [rbp - 0x288]
    rax = v14762;

    // 0x140c77e16: or rbx, rax
    rbx = v21040;

    // 0x140c77e19: mov rax, qword ptr [rbp - 0x168]
    rax = v14878;

    // 0x140c77e31: or rbx, rax
    rbx = v21065;

    // 0x140c77e3e: mov r8, rbx
    r8 = v21081;

    // 0x140c77e41: xor r8, r10
    r8 = v21088;

    // 0x140c77e48: mov rcx, r8
    rcx = v21099;

    // 0x140c77e4f: mov rdi, r8
    rdi = v21099;

    // 0x140c77e63: mov r15, rbx
    r15 = v21081;

    // 0x140c77e66: xor r15, r9
    r15 = v21128;

    // 0x140c77e6d: mov rcx, r15
    rcx = v21139;

    // 0x140c77e74: mov r12, r15
    r12 = v21139;

    // 0x140c77e98: mov rcx, rsi
    rcx = v21183;

    // 0x140c77e9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20274;

    // 0x140c77e9f: sub rcx, rdx
    rcx = v21190;

    // 0x140c77ec1: add rax, rdx
    rax = v21192;

    // 0x140c77ec4: sub r14, rax
    r14 = v20700;

    // 0x140c77f08: mov rax, qword ptr [rbp - 0x130]
    rax = v11025;

    // 0x140c77f30: sub rcx, rsi
    rcx = v21281;

    // 0x140c77f4b: mov rax, qword ptr [rbp - 0x258]
    rax = v16785;

    // 0x140c77f5b: mov r10, qword ptr [rbp - 0x250]
    r10 = v16851;

    // 0x140c77f73: mov rax, qword ptr [rbp - 0xe0]
    rax = v16976;

    // 0x140c77f88: mov rax, qword ptr [rbp - 0x350]
    rax = v17038;

    // 0x140c77f9d: mov rax, qword ptr [rbp - 0x90]
    rax = v17154;

    // 0x140c77fb2: mov rax, qword ptr [rbp - 0x248]
    rax = v17216;

    // 0x140c77fc7: mov rax, qword ptr [rbp - 0x160]
    rax = v17332;

    // 0x140c77fee: or r10, rax
    r10 = v21623;

    // 0x140c78010: or r10, rax
    r10 = v21650;

    // 0x140c78013: mov rax, qword ptr [rbp - 0x3f0]
    rax = v17701;

    // 0x140c7802b: or r10, rax
    r10 = v21675;

    // 0x140c7802e: mov rax, qword ptr [rbp - 0x228]
    rax = v17808;

    // 0x140c78046: or r10, rax
    r10 = v21700;

    // 0x140c78049: mov rax, qword ptr [rbp - 0x3e8]
    rax = v17865;

    // 0x140c78061: or r10, rax
    r10 = v21725;

    // 0x140c78064: mov rax, qword ptr [rbp - 0xd0]
    rax = v17969;

    // 0x140c7807c: or r10, rax
    r10 = v21750;

    // 0x140c7807f: mov rax, qword ptr [rbp - 0x150]
    rax = v18033;

    // 0x140c78097: or r10, rax
    r10 = v21775;

    // 0x140c7809a: mov rax, qword ptr [rbp - 0x70]
    rax = v18168;

    // 0x140c780af: or r10, rax
    r10 = v21800;

    // 0x140c780bc: mov rdx, r10
    rdx = v21816;

    // 0x140c780bf: xor rdx, rax
    rdx = v21823;

    // 0x140c780c6: mov rcx, rdx
    rcx = v21834;

    // 0x140c780cd: mov r11, rdx
    r11 = v21834;

    // 0x140c780e1: mov r8, r10
    r8 = v21816;

    // 0x140c780e4: xor r8, rsi
    r8 = v21863;

    // 0x140c780eb: mov rcx, r8
    rcx = v21874;

    // 0x140c780f2: mov r9, r8
    r9 = v21874;

    // 0x140c78121: mov rax, qword ptr [rbp - 0x3d8]
    rax = v18305;

    // 0x140c78142: mov rax, qword ptr [rbp - 0x158]
    rax = v18476;

    // 0x140c78157: mov rax, qword ptr [rbp - 0x58]
    rax = v18524;

    // 0x140c78169: mov rax, qword ptr [rbp - 0xd8]
    rax = v18628;

    // 0x140c7817e: mov rax, qword ptr [rbp - 0x1a0]
    rax = v18678;

    // 0x140c78193: mov rax, qword ptr [rbp - 0x60]
    rax = v18789;

    // 0x140c781b0: or r13, rax
    r13 = v22117;

    // 0x140c781cb: or r13, rax
    r13 = v22133;

    // 0x140c781ce: mov rax, qword ptr [rbp - 0x1d8]
    rax = v13305;

    // 0x140c781dc: or r13, rax
    r13 = v22158;

    // 0x140c781df: mov rax, qword ptr [rbp - 0x198]
    rax = v13454;

    // 0x140c781f7: or r13, rax
    r13 = v22181;

    // 0x140c781fa: mov rax, qword ptr [rbp - 0x1d0]
    rax = v13516;

    // 0x140c78208: or r13, rax
    r13 = v22206;

    // 0x140c7820b: mov rax, qword ptr [rbp - 0x78]
    rax = v13636;

    // 0x140c78220: or r13, rax
    r13 = v22229;

    // 0x140c78223: mov rax, qword ptr [rbp - 0x1c0]
    rax = v13702;

    // 0x140c78231: or r13, rax
    r13 = v22254;

    // 0x140c78234: mov rax, qword ptr [rbp - 0xa8]
    rax = v13820;

    // 0x140c78242: or r13, rax
    r13 = v22277;

    // 0x140c7824f: mov r8, r13
    r8 = v22291;

    // 0x140c78252: xor r8, rsi
    r8 = v22298;

    // 0x140c78259: mov rcx, r8
    rcx = v22309;

    // 0x140c78260: mov rax, r8
    rax = v22309;

    // 0x140c78274: mov r14, r13
    r14 = v22291;

    // 0x140c78277: xor r14, r9
    r14 = v22338;

    // 0x140c7827e: mov rcx, r14
    rcx = v22349;

    // 0x140c78285: mov rdx, r14
    rdx = v22349;

    // 0x140c782b7: mov rsi, r13
    rsi = v22291;

    // 0x140c782c1: xor rsi, rax
    rsi = v22417;

    // 0x140c782c8: mov rcx, rsi
    rcx = v22432;

    // 0x140c782cf: mov r8, rsi
    r8 = v22432;

    // 0x140c782fa: mov rsi, r10
    rsi = v21816;

    // 0x140c78304: xor rsi, rax
    rsi = v22489;

    // 0x140c7830b: mov rcx, rsi
    rcx = v22504;

    // 0x140c78312: mov r8, rsi
    r8 = v22504;

    // 0x140c7834c: mov rsi, rbx
    rsi = v21081;

    // 0x140c78356: xor rsi, rax
    rsi = v22574;

    // 0x140c7835d: mov rcx, rsi
    rcx = v22589;

    // 0x140c78364: mov r8, rsi
    r8 = v22589;

    // 0x140c78375: mov rdi, qword ptr [rbp - 0x40]
    rdi = v21307;

    // 0x140c78390: mov rax, qword ptr [rbp - 0x308]
    rax = v15057;

    // 0x140c783a0: mov rsi, qword ptr [rbp - 0x118]
    rsi = v15119;

    // 0x140c783bb: mov rcx, qword ptr [rbp - 0x358]
    rcx = v15235;

    // 0x140c783d6: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v15297;

    // 0x140c783f0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v15499;

    // 0x140c783fc: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v15561;

    // 0x140c78416: mov rcx, qword ptr [rbp - 0x190]
    rcx = v15757;

    // 0x140c78422: mov rcx, r9
    rcx = v22533;

    // 0x140c78429: or rax, rcx
    rax = v22844;

    // 0x140c7844b: or rax, rcx
    rax = v22880;

    // 0x140c7844e: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v16143;

    // 0x140c7845c: or rax, rcx
    rax = v22896;

    // 0x140c7846c: mov rcx, qword ptr [rbp - 0x360]
    rcx = v16241;

    // 0x140c78477: or rax, rcx
    rax = v22928;

    // 0x140c7847a: mov rcx, qword ptr [rbp - 0x188]
    rcx = v16312;

    // 0x140c78492: or rax, rcx
    rax = v22944;

    // 0x140c784a2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16446;

    // 0x140c784ad: or rax, rcx
    rax = v22978;

    // 0x140c784b0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v16444;

    // 0x140c784be: or rax, rcx
    rax = v22994;

    // 0x140c784ce: mov rcx, qword ptr [rbp - 0x120]
    rcx = v16641;

    // 0x140c784d9: or rax, rcx
    rax = v23026;

    // 0x140c784e6: mov r14, rax
    r14 = v23033;

    // 0x140c784e9: xor r14, r9
    r14 = v23040;

    // 0x140c784f0: mov rcx, r14
    rcx = v23051;

    // 0x140c784f7: mov r8, r14
    r8 = v23051;

    // 0x140c7850b: mov r12, rax
    r12 = v23033;

    // 0x140c7850e: xor r12, r15
    r12 = v23080;

    // 0x140c78515: mov rcx, r12
    rcx = v23091;

    // 0x140c7851c: mov rsi, r12
    rsi = v23091;

    // 0x140c78559: xor rbx, r8
    rbx = v23159;

    // 0x140c78560: mov rcx, rbx
    rcx = v23174;

    // 0x140c78567: mov r9, rbx
    r9 = v23174;

    // 0x140c78595: xor r13, r8
    r13 = v23231;

    // 0x140c7859c: mov rcx, r13
    rcx = v23242;

    // 0x140c785a3: mov r9, r13
    r9 = v23242;

    // 0x140c785d9: xor r10, rdx
    r10 = v23299;

    // 0x140c785e0: mov rcx, r10
    rcx = v23314;

    // 0x140c785e7: mov rdi, r10
    rdi = v23314;

    // 0x140c78612: mov rdi, rax
    rdi = v23033;

    // 0x140c78620: xor rdi, rdx
    rdi = v23371;

    // 0x140c78627: mov rcx, rdi
    rcx = v23388;

    // 0x140c7862e: mov r8, rdi
    r8 = v23388;

    // 0x140c78664: xor rax, rdx
    rax = v23445;

    // 0x140c7866b: mov rcx, rax
    rcx = v23460;

    // 0x140c78672: mov rdi, rax
    rdi = v23460;

    // 0x140c786ed: movabs r10, 0x8a91c99dac4a34b3
    r10 = 0x8a91c99dac4a34b3;

    // 0x140c786f7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7965;

    // 0x140c786fb: mov rdx, rsi
    rdx = v23645;

    // 0x140c78705: mov rcx, rdx
    rcx = v23656;

    // 0x140c7870c: mov r15, rdx
    r15 = v23656;

    // 0x140c78720: mov r8, rsi
    r8 = v23645;

    // 0x140c78723: mov r11, rsi
    r11 = v23645;

    // 0x140c7872d: mov rcx, r8
    rcx = v23698;

    // 0x140c78734: mov rsi, r8
    rsi = v23698;

    // 0x140c78749: mov rax, qword ptr [rbp - 0x80]
    rax = v21399;

    // 0x140c78751: mov r14, qword ptr [rbp - 0x38]
    r14 = v20220;

    // 0x140c78755: mov r13, qword ptr [rbp - 0x48]
    r13 = v21234;

    // 0x140c78759: sub r14, r13
    r14 = v23751;

    // 0x140c78760: mov r12, qword ptr [rbp - 0xc8]
    r12 = v21384;

    // 0x140c7876b: sub r14, r12
    r14 = v23755;

    // 0x140c7876e: sub r14, rax
    r14 = v23787;

    // 0x140c78771: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8380;

    // 0x140c78778: mov r9, qword ptr [rbp - 0x18]
    r9 = v23630;

    // 0x140c78792: or r9, rbx
    r9 = v23827;

    // 0x140c787a9: imul r14, r9
    r14 = 0x0;

    // 0x140c787ad: mov rcx, r13
    rcx = v23753;

    // 0x140c787b0: add rcx, r12
    rcx = v23774;

    // 0x140c787ba: sub rcx, r14
    rcx = v23898;

    // 0x140c787bd: sub rcx, rax
    rcx = v23906;

    // 0x140c787ca: add r9, rcx
    r9 = v23922;

    // 0x140c787d0: imul r15, r10
    r15 = 0xb143154c6586908c;

    // 0x140c787db: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7978;

    // 0x140c787e4: mov r8, qword ptr [rbp - 0x100]
    r8 = v8419;

    // 0x140c787f2: imul r9, rax
    r9 = 0x0;

    // 0x140c78824: mov rdx, r11
    rdx = v23689;

    // 0x140c7882e: mov rcx, rdx
    rcx = v24039;

    // 0x140c78835: mov rsi, rdx
    rsi = v24039;

    // 0x140c78846: and ebx, r8d
    rbx = 0x0;

    // 0x140c7884f: xor rsi, r15
    rsi = 0xb627db83071e7b4b;

    // 0x140c78861: sete cl
    rcx = 0x0;

    // 0x140c7886a: movabs rax, 0xb34d656248db2227
    rax = 0xb34d656248db2227;

    // 0x140c78874: mov rdx, r11
    rdx = v23689;

    // 0x140c78877: mov r13, r11
    r13 = v23689;

    // 0x140c7887d: imul rdx, rax
    rdx = 0x2f55a8e0e5c8b72e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140445f5f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141491e8e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141491e9f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14091a2d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14091a2ef: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x14091a308: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4768cec867e21c0;

    // 0x14091a342: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x14091a352: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe426a5fe95a4060;

    // 0x14091a358: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2899;

    // 0x14091a368: cmp r11, rax
    *(bytes<0>*)<sym> = 0x952d7ea2bdf63c38;

    // 0x14091a3e3: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v2828;

    // 0x14091a409: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x14091a45e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x40ee501aafa11ab5;

    // 0x14091a46b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3228;

    // 0x14091a4ee: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t282;
    *(uint8_t*)0x7fff001fedd6 = t283;
    *(uint8_t*)0x7fff001fedd5 = t284;
    *(uint8_t*)0x7fff001fedd4 = t285;
    *(uint8_t*)0x7fff001fedd3 = t286;
    *(uint8_t*)0x7fff001fedd2 = t287;
    *(uint8_t*)0x7fff001fedd1 = t288;
    *(uint64_t*)0x7fff001fedd0 = v3294;

    // 0x14091a514: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t289;
    *(uint8_t*)0x7fff001fed66 = t290;
    *(uint8_t*)0x7fff001fed65 = t291;
    *(uint8_t*)0x7fff001fed64 = t292;
    *(uint8_t*)0x7fff001fed63 = t293;
    *(uint8_t*)0x7fff001fed62 = t294;
    *(uint8_t*)0x7fff001fed61 = t295;
    *(uint64_t*)0x7fff001fed60 = v3339;

    // 0x14091a52b: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v2931;

    // 0x14091a57e: cmp r8, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x14091a589: movzx eax, al
    *(bytes<0>*)<sym> = t297;
    *(bytes<0>*)<sym> = t298;

    // 0x14091a58c: and ecx, eax
    *(bytes<0>*)<sym> = t299;

    // 0x14091a58e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t300;
    *(uint8_t*)0x7fff001fee06 = t301;
    *(uint8_t*)0x7fff001fee05 = t302;
    *(uint8_t*)0x7fff001fee04 = t303;
    *(uint8_t*)0x7fff001fee03 = t304;
    *(uint8_t*)0x7fff001fee02 = t305;
    *(uint8_t*)0x7fff001fee01 = t306;
    *(uint64_t*)0x7fff001fee00 = v3576;

    // 0x14091a614: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3642;

    // 0x14091a643: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3709;

    // 0x14091a6a8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3912;

    // 0x14091a721: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t307;
    *(uint8_t*)0x7fff001feda6 = t308;
    *(uint8_t*)0x7fff001feda5 = t309;
    *(uint8_t*)0x7fff001feda4 = t310;
    *(uint8_t*)0x7fff001feda3 = t311;
    *(uint8_t*)0x7fff001feda2 = t312;
    *(uint8_t*)0x7fff001feda1 = t313;
    *(uint64_t*)0x7fff001feda0 = v3933;

    // 0x14091a757: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t314;
    *(uint8_t*)0x7fff001fedb6 = t315;
    *(uint8_t*)0x7fff001fedb5 = t316;
    *(uint8_t*)0x7fff001fedb4 = t317;
    *(uint8_t*)0x7fff001fedb3 = t318;
    *(uint8_t*)0x7fff001fedb2 = t319;
    *(uint8_t*)0x7fff001fedb1 = t320;
    *(uint64_t*)0x7fff001fedb0 = v4029;

    // 0x14091a7ae: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4214;

    // 0x14091a7c6: and eax, r13d
    *(bytes<0>*)<sym> = t321;

    // 0x14091a7c9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t322;
    *(uint8_t*)0x7fff001fede6 = t323;
    *(uint8_t*)0x7fff001fede5 = t324;
    *(uint8_t*)0x7fff001fede4 = t325;
    *(uint8_t*)0x7fff001fede3 = t326;
    *(uint8_t*)0x7fff001fede2 = t327;
    *(uint8_t*)0x7fff001fede1 = t328;
    *(uint64_t*)0x7fff001fede0 = v4255;

    // 0x14091a7d1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4273;

    // 0x14091a7db: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t329;
    *(uint8_t*)0x7fff001fed6e = t330;
    *(uint8_t*)0x7fff001fed6d = t331;
    *(uint8_t*)0x7fff001fed6c = t332;
    *(uint8_t*)0x7fff001fed6b = t333;
    *(uint8_t*)0x7fff001fed6a = t334;
    *(uint8_t*)0x7fff001fed69 = t335;
    *(uint64_t*)0x7fff001fed68 = v4288;

    // 0x14091a7e6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4306;

    // 0x14091a7ee: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4319;

    // 0x14091a821: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3925;

    // 0x14091a838: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t336;
    *(uint8_t*)0x7fff001fed4e = t337;
    *(uint8_t*)0x7fff001fed4d = t338;
    *(uint8_t*)0x7fff001fed4c = t339;
    *(uint8_t*)0x7fff001fed4b = t340;
    *(uint8_t*)0x7fff001fed4a = t341;
    *(uint8_t*)0x7fff001fed49 = t342;
    *(uint64_t*)0x7fff001fed48 = v4398;

    // 0x14091a842: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4413;

    // 0x14091a84a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t343;
    *(uint8_t*)0x7fff001fed96 = t344;
    *(uint8_t*)0x7fff001fed95 = t345;
    *(uint8_t*)0x7fff001fed94 = t346;
    *(uint8_t*)0x7fff001fed93 = t347;
    *(uint8_t*)0x7fff001fed92 = t348;
    *(uint8_t*)0x7fff001fed91 = t349;
    *(uint64_t*)0x7fff001fed90 = v4426;

    // 0x14091a855: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t350;
    *(uint8_t*)0x7fff001fed76 = t351;
    *(uint8_t*)0x7fff001fed75 = t352;
    *(uint8_t*)0x7fff001fed74 = t353;
    *(uint8_t*)0x7fff001fed73 = t354;
    *(uint8_t*)0x7fff001fed72 = t355;
    *(uint8_t*)0x7fff001fed71 = t356;
    *(uint64_t*)0x7fff001fed70 = v4439;

    // 0x14091a86e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t357;
    *(uint8_t*)0x7fff001fed56 = t358;
    *(uint8_t*)0x7fff001fed55 = t359;
    *(uint8_t*)0x7fff001fed54 = t360;
    *(uint8_t*)0x7fff001fed53 = t361;
    *(uint8_t*)0x7fff001fed52 = t362;
    *(uint8_t*)0x7fff001fed51 = t363;
    *(uint64_t*)0x7fff001fed50 = v4456;

    // 0x14091a87c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t364;
    *(uint8_t*)0x7fff001fed5e = t365;
    *(uint8_t*)0x7fff001fed5d = t366;
    *(uint8_t*)0x7fff001fed5c = t367;
    *(uint8_t*)0x7fff001fed5b = t368;
    *(uint8_t*)0x7fff001fed5a = t369;
    *(uint8_t*)0x7fff001fed59 = t370;
    *(uint64_t*)0x7fff001fed58 = v4469;

    // 0x14091a887: mov qword ptr [rax + r12], r8
    *(uint8_t*)0x7fff002006f5 = t371;
    *(uint8_t*)0x7fff002006f4 = t372;
    *(uint8_t*)0x7fff002006f3 = t373;
    *(uint8_t*)0x7fff002006f2 = t374;
    *(uint8_t*)0x7fff002006f1 = t375;
    *(uint8_t*)0x7fff002006f0 = t376;
    *(uint8_t*)0x7fff002006ef = t377;
    *(uint64_t*)0x7fff002006ee = v4452;

    // 0x14091a8ac: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff002006ef = 0x0;
    *(uint8_t*)0x7fff002006ed = 0x0;
    *(uint8_t*)0x7fff002006ec = 0x0;
    *(uint8_t*)0x7fff002006eb = 0x0;
    *(uint8_t*)0x7fff002006ea = 0x0;
    *(uint8_t*)0x7fff002006e9 = 0x0;
    *(uint8_t*)0x7fff002006e8 = 0x0;
    *(uint8_t*)0x7fff002006e7 = 0x0;
    *(uint8_t*)0x7fff002006e6 = 0x0;
    *(uint8_t*)0x7fff002006e5 = 0x0;
    *(uint8_t*)0x7fff002006e4 = 0x0;
    *(uint8_t*)0x7fff002006e3 = 0x0;
    *(uint8_t*)0x7fff002006e2 = 0x0;
    *(uint8_t*)0x7fff002006e1 = 0x0;
    *(uint128_t*)0x7fff002006e0 = 0x0;

    // 0x14091a8d2: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff002006df = 0x0;
    *(uint8_t*)0x7fff002006de = 0x0;
    *(uint8_t*)0x7fff002006dd = 0x0;
    *(uint8_t*)0x7fff002006dc = 0x0;
    *(uint8_t*)0x7fff002006db = 0x0;
    *(uint8_t*)0x7fff002006da = 0x0;
    *(uint8_t*)0x7fff002006d9 = 0x0;
    *(uint8_t*)0x7fff002006d8 = 0x0;
    *(uint8_t*)0x7fff002006d7 = 0x0;
    *(uint8_t*)0x7fff002006d6 = 0x0;
    *(uint8_t*)0x7fff002006d5 = 0x0;
    *(uint8_t*)0x7fff002006d4 = 0x0;
    *(uint8_t*)0x7fff002006d3 = 0x0;
    *(uint8_t*)0x7fff002006d2 = 0x0;
    *(uint8_t*)0x7fff002006d1 = 0x0;
    *(uint128_t*)0x7fff002006d0 = 0x0;

    // 0x14091a8f8: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff002006cf = 0x0;
    *(uint8_t*)0x7fff002006ce = 0x0;
    *(uint8_t*)0x7fff002006cd = 0x0;
    *(uint8_t*)0x7fff002006cc = 0x0;
    *(uint8_t*)0x7fff002006cb = 0x0;
    *(uint8_t*)0x7fff002006ca = 0x0;
    *(uint8_t*)0x7fff002006c9 = 0x0;
    *(uint8_t*)0x7fff002006c8 = 0x0;
    *(uint8_t*)0x7fff002006c7 = 0x0;
    *(uint8_t*)0x7fff002006c6 = 0x0;
    *(uint8_t*)0x7fff002006c5 = 0x0;
    *(uint8_t*)0x7fff002006c4 = 0x0;
    *(uint8_t*)0x7fff002006c3 = 0x0;
    *(uint8_t*)0x7fff002006c2 = 0x0;
    *(uint8_t*)0x7fff002006c1 = 0x0;
    *(uint128_t*)0x7fff002006c0 = 0x0;

    // 0x14091a91e: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff002006bf = 0x0;
    *(uint8_t*)0x7fff002006be = 0x0;
    *(uint8_t*)0x7fff002006bd = 0x0;
    *(uint8_t*)0x7fff002006bc = 0x0;
    *(uint8_t*)0x7fff002006bb = 0x0;
    *(uint8_t*)0x7fff002006ba = 0x0;
    *(uint8_t*)0x7fff002006b9 = 0x0;
    *(uint8_t*)0x7fff002006b8 = 0x0;
    *(uint8_t*)0x7fff002006b7 = 0x0;
    *(uint8_t*)0x7fff002006b6 = 0x0;
    *(uint8_t*)0x7fff002006b5 = 0x0;
    *(uint8_t*)0x7fff002006b4 = 0x0;
    *(uint8_t*)0x7fff002006b3 = 0x0;
    *(uint8_t*)0x7fff002006b2 = 0x0;
    *(uint8_t*)0x7fff002006b1 = 0x0;
    *(uint128_t*)0x7fff002006b0 = 0x0;

    // 0x14091a944: mov qword ptr [rsi + r12], r8
    *(uint8_t*)0x7fff002006a5 = t371;
    *(uint8_t*)0x7fff002006a4 = t372;
    *(uint8_t*)0x7fff002006a3 = t373;
    *(uint8_t*)0x7fff002006a2 = t374;
    *(uint8_t*)0x7fff002006a1 = t375;
    *(uint8_t*)0x7fff002006a0 = t376;
    *(uint8_t*)0x7fff0020069f = t377;
    *(uint64_t*)0x7fff0020069e = v4452;

    // 0x14091a969: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff0020069f = 0x0;
    *(uint8_t*)0x7fff0020069d = 0x0;
    *(uint8_t*)0x7fff0020069c = 0x0;
    *(uint8_t*)0x7fff0020069b = 0x0;
    *(uint8_t*)0x7fff0020069a = 0x0;
    *(uint8_t*)0x7fff00200699 = 0x0;
    *(uint8_t*)0x7fff00200698 = 0x0;
    *(uint8_t*)0x7fff00200697 = 0x0;
    *(uint8_t*)0x7fff00200696 = 0x0;
    *(uint8_t*)0x7fff00200695 = 0x0;
    *(uint8_t*)0x7fff00200694 = 0x0;
    *(uint8_t*)0x7fff00200693 = 0x0;
    *(uint8_t*)0x7fff00200692 = 0x0;
    *(uint8_t*)0x7fff00200691 = 0x0;
    *(uint128_t*)0x7fff00200690 = 0x0;

    // 0x14091a98f: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff0020068f = 0x0;
    *(uint8_t*)0x7fff0020068e = 0x0;
    *(uint8_t*)0x7fff0020068d = 0x0;
    *(uint8_t*)0x7fff0020068c = 0x0;
    *(uint8_t*)0x7fff0020068b = 0x0;
    *(uint8_t*)0x7fff0020068a = 0x0;
    *(uint8_t*)0x7fff00200689 = 0x0;
    *(uint8_t*)0x7fff00200688 = 0x0;
    *(uint8_t*)0x7fff00200687 = 0x0;
    *(uint8_t*)0x7fff00200686 = 0x0;
    *(uint8_t*)0x7fff00200685 = 0x0;
    *(uint8_t*)0x7fff00200684 = 0x0;
    *(uint8_t*)0x7fff00200683 = 0x0;
    *(uint8_t*)0x7fff00200682 = 0x0;
    *(uint8_t*)0x7fff00200681 = 0x0;
    *(uint128_t*)0x7fff00200680 = 0x0;

    // 0x14091a9b5: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff0020067f = 0x0;
    *(uint8_t*)0x7fff0020067e = 0x0;
    *(uint8_t*)0x7fff0020067d = 0x0;
    *(uint8_t*)0x7fff0020067c = 0x0;
    *(uint8_t*)0x7fff0020067b = 0x0;
    *(uint8_t*)0x7fff0020067a = 0x0;
    *(uint8_t*)0x7fff00200679 = 0x0;
    *(uint8_t*)0x7fff00200678 = 0x0;
    *(uint8_t*)0x7fff00200677 = 0x0;
    *(uint8_t*)0x7fff00200676 = 0x0;
    *(uint8_t*)0x7fff00200675 = 0x0;
    *(uint8_t*)0x7fff00200674 = 0x0;
    *(uint8_t*)0x7fff00200673 = 0x0;
    *(uint8_t*)0x7fff00200672 = 0x0;
    *(uint8_t*)0x7fff00200671 = 0x0;
    *(uint128_t*)0x7fff00200670 = 0x0;

    // 0x14091a9e5: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff0020066f = 0x0;
    *(uint8_t*)0x7fff0020066e = 0x0;
    *(uint8_t*)0x7fff0020066d = 0x0;
    *(uint8_t*)0x7fff0020066c = 0x0;
    *(uint8_t*)0x7fff0020066b = 0x0;
    *(uint8_t*)0x7fff0020066a = 0x0;
    *(uint8_t*)0x7fff00200669 = 0x0;
    *(uint8_t*)0x7fff00200668 = 0x0;
    *(uint8_t*)0x7fff00200667 = 0x0;
    *(uint8_t*)0x7fff00200666 = 0x0;
    *(uint8_t*)0x7fff00200665 = 0x0;
    *(uint8_t*)0x7fff00200664 = 0x0;
    *(uint8_t*)0x7fff00200663 = 0x0;
    *(uint8_t*)0x7fff00200662 = 0x0;
    *(uint8_t*)0x7fff00200661 = 0x0;
    *(uint128_t*)0x7fff00200660 = 0x0;

    // 0x14091aa0b: mov qword ptr [rdi + r12], r8
    *(uint8_t*)0x7fff001ff037 = t371;
    *(uint8_t*)0x7fff001ff036 = t372;
    *(uint8_t*)0x7fff001ff035 = t373;
    *(uint8_t*)0x7fff001ff034 = t374;
    *(uint8_t*)0x7fff001ff033 = t375;
    *(uint8_t*)0x7fff001ff032 = t376;
    *(uint8_t*)0x7fff001ff031 = t377;
    *(uint64_t*)0x7fff001ff030 = v4452;

    // 0x14091aa30: mov qword ptr [rdi + r12], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x20;
    *(uint8_t*)0x7fff001ff029 = 0x6;
    *(uint64_t*)0x7fff001ff028 = v4908;

    // 0x14091aa3e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe426a5fe95a405f;

    // 0x14091aa8c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5115;

    // 0x14091aad4: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x20;
    *(uint8_t*)0x7fff001ff021 = 0x6;
    *(uint64_t*)0x7fff001ff020 = v5195;

    // 0x14091ab79: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x14091ab80: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5179;

    // 0x14091ac02: mov qword ptr [rdx + r12], r9
    *(uint8_t*)0x7fff001ff00f = t378;
    *(uint8_t*)0x7fff001ff00e = t379;
    *(uint8_t*)0x7fff001ff00d = t380;
    *(uint8_t*)0x7fff001ff00c = t381;
    *(uint8_t*)0x7fff001ff00b = t382;
    *(uint8_t*)0x7fff001ff00a = t383;
    *(uint8_t*)0x7fff001ff009 = t384;
    *(uint64_t*)0x7fff001ff008 = v5558;

    // 0x14091ad79: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t385;
    *(uint8_t*)0x7fff001fee16 = t386;
    *(uint8_t*)0x7fff001fee15 = t387;
    *(uint8_t*)0x7fff001fee14 = t388;
    *(uint8_t*)0x7fff001fee13 = t389;
    *(uint8_t*)0x7fff001fee12 = t390;
    *(uint8_t*)0x7fff001fee11 = t391;
    *(uint64_t*)0x7fff001fee10 = v5987;

    // 0x14091adc4: and r11d, 0x317413
    *(bytes<0>*)<sym> = t392;

    // 0x14091adcb: cmp rdx, rbx
    *(bytes<0>*)<sym> = t393;

    // 0x14091adce: adc r14d, 0
    *(bytes<0>*)<sym> = t394;

    // 0x14091add5: cmp rdx, rdi
    *(bytes<0>*)<sym> = t395;

    // 0x14091add8: sbb r14d, r11d
    *(bytes<0>*)<sym> = t396;

    // 0x14091addb: add r14d, 0x18ba09
    *(bytes<0>*)<sym> = t397;

    // 0x14091ae3e: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t385;
    *(uint8_t*)0x7fff001fee46 = t386;
    *(uint8_t*)0x7fff001fee45 = t387;
    *(uint8_t*)0x7fff001fee44 = t388;
    *(uint8_t*)0x7fff001fee43 = t389;
    *(uint8_t*)0x7fff001fee42 = t390;
    *(uint8_t*)0x7fff001fee41 = t391;
    *(uint64_t*)0x7fff001fee40 = v5987;

    // 0x14091ae42: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v6257;

    // 0x14091ae76: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
    *(uint64_t*)0x7fff001fee70 = v6324;

    // 0x14091aed6: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v6424;

    // 0x14091af56: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t419;
    *(uint8_t*)0x7fff001fef36 = t420;
    *(uint8_t*)0x7fff001fef35 = t421;
    *(uint8_t*)0x7fff001fef34 = t422;
    *(uint8_t*)0x7fff001fef33 = t423;
    *(uint8_t*)0x7fff001fef32 = t424;
    *(uint8_t*)0x7fff001fef31 = t425;
    *(uint64_t*)0x7fff001fef30 = v6559;

    // 0x14091af65: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
    *(uint64_t*)0x7fff001fef60 = v6578;

    // 0x14091af6d: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t433;
    *(uint8_t*)0x7fff001fef9e = t434;
    *(uint8_t*)0x7fff001fef9d = t435;
    *(uint8_t*)0x7fff001fef9c = t436;
    *(uint8_t*)0x7fff001fef9b = t437;
    *(uint8_t*)0x7fff001fef9a = t438;
    *(uint8_t*)0x7fff001fef99 = t439;
    *(uint64_t*)0x7fff001fef98 = v6406;

    // 0x14091af90: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
    *(uint64_t*)0x7fff001fefb0 = v6626;

    // 0x14091affa: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t447;
    *(uint8_t*)0x7fff001fefde = t448;
    *(uint8_t*)0x7fff001fefdd = t449;
    *(uint8_t*)0x7fff001fefdc = t450;
    *(uint8_t*)0x7fff001fefdb = t451;
    *(uint8_t*)0x7fff001fefda = t452;
    *(uint8_t*)0x7fff001fefd9 = t453;
    *(uint64_t*)0x7fff001fefd8 = v6737;

    // 0x14039a3e2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x14039a3e6;

    // 0x140004610: push r15
    *(uint8_t*)0x7fff001feff7 = t454;
    *(uint8_t*)0x7fff001feff6 = t455;
    *(uint8_t*)0x7fff001feff5 = t456;
    *(uint8_t*)0x7fff001feff4 = t457;
    *(uint8_t*)0x7fff001feff3 = t458;
    *(uint8_t*)0x7fff001feff2 = t459;
    *(uint8_t*)0x7fff001feff1 = t460;
    *(uint64_t*)0x7fff001feff0 = v7030;

    // 0x140004612: push r14
    *(uint8_t*)0x7fff001fefef = t461;
    *(uint8_t*)0x7fff001fefee = t462;
    *(uint8_t*)0x7fff001fefed = t463;
    *(uint8_t*)0x7fff001fefec = t464;
    *(uint8_t*)0x7fff001fefeb = t465;
    *(uint8_t*)0x7fff001fefea = t466;
    *(uint8_t*)0x7fff001fefe9 = t467;
    *(uint64_t*)0x7fff001fefe8 = v7006;

    // 0x140004614: push r13
    *(uint8_t*)0x7fff001fefe7 = t468;
    *(uint8_t*)0x7fff001fefe6 = t469;
    *(uint8_t*)0x7fff001fefe5 = t470;
    *(uint8_t*)0x7fff001fefe4 = t471;
    *(uint8_t*)0x7fff001fefe3 = t472;
    *(uint8_t*)0x7fff001fefe2 = t473;
    *(uint8_t*)0x7fff001fefe1 = t474;
    *(uint64_t*)0x7fff001fefe0 = v7028;

    // 0x140004616: push r12
    *(uint64_t*)0x7fff001fefd8 = v7004;

    // 0x140004618: push rsi
    *(uint8_t*)0x7fff001fefd7 = t475;
    *(uint8_t*)0x7fff001fefd6 = t476;
    *(uint8_t*)0x7fff001fefd5 = t477;
    *(uint8_t*)0x7fff001fefd4 = t478;
    *(uint8_t*)0x7fff001fefd3 = t479;
    *(uint8_t*)0x7fff001fefd2 = t480;
    *(uint8_t*)0x7fff001fefd1 = t481;
    *(uint64_t*)0x7fff001fefd0 = v7014;

    // 0x140004619: push rdi
    *(uint8_t*)0x7fff001fefcf = t482;
    *(uint8_t*)0x7fff001fefce = t483;
    *(uint8_t*)0x7fff001fefcd = t484;
    *(uint8_t*)0x7fff001fefcc = t485;
    *(uint8_t*)0x7fff001fefcb = t486;
    *(uint8_t*)0x7fff001fefca = t487;
    *(uint8_t*)0x7fff001fefc9 = t488;
    *(uint64_t*)0x7fff001fefc8 = v7046;

    // 0x14000461a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t489;
    *(uint8_t*)0x7fff001fefc6 = t490;
    *(uint8_t*)0x7fff001fefc5 = t491;
    *(uint8_t*)0x7fff001fefc4 = t492;
    *(uint8_t*)0x7fff001fefc3 = t493;
    *(uint8_t*)0x7fff001fefc2 = t494;
    *(uint8_t*)0x7fff001fefc1 = t495;
    *(uint64_t*)0x7fff001fefc0 = v7036;

    // 0x14000461b: push rbx
    *(uint8_t*)0x7fff001fefbf = t496;
    *(uint8_t*)0x7fff001fefbe = t497;
    *(uint8_t*)0x7fff001fefbd = t498;
    *(uint8_t*)0x7fff001fefbc = t499;
    *(uint8_t*)0x7fff001fefbb = t500;
    *(uint8_t*)0x7fff001fefba = t501;
    *(uint8_t*)0x7fff001fefb9 = t502;
    *(uint64_t*)0x7fff001fefb8 = v7044;

    // 0x140004620: test rcx, rcx
    *(bytes<0>*)<sym> = v6994;

    // 0x14039a3ee: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x14039a3f3;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t503;
    *(uint8_t*)0x7fff001fee4e = t504;
    *(uint8_t*)0x7fff001fee4d = t505;
    *(uint8_t*)0x7fff001fee4c = t506;
    *(uint8_t*)0x7fff001fee4b = t507;
    *(uint8_t*)0x7fff001fee4a = t508;
    *(uint8_t*)0x7fff001fee49 = t509;
    *(uint64_t*)0x7fff001fee48 = v6994;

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
    *(uint8_t*)0x7fff001fee77 = t510;
    *(uint8_t*)0x7fff001fee76 = t511;
    *(uint8_t*)0x7fff001fee75 = t512;
    *(uint8_t*)0x7fff001fee74 = t513;
    *(uint8_t*)0x7fff001fee73 = t514;
    *(uint8_t*)0x7fff001fee72 = t515;
    *(uint8_t*)0x7fff001fee71 = t516;
    *(uint64_t*)0x7fff001fee70 = v7000;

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
    *(uint64_t*)0x7fff001fee88 = v7206;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t517;
    *(uint8_t*)0x7fff001fee96 = t518;
    *(uint8_t*)0x7fff001fee95 = t519;
    *(uint8_t*)0x7fff001fee94 = t520;
    *(uint8_t*)0x7fff001fee93 = t521;
    *(uint8_t*)0x7fff001fee92 = t522;
    *(uint8_t*)0x7fff001fee91 = t523;
    *(uint64_t*)0x7fff001fee90 = v7212;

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
    *(uint8_t*)0x7fff001feecf = t524;
    *(uint8_t*)0x7fff001feece = t525;
    *(uint8_t*)0x7fff001feecd = t526;
    *(uint8_t*)0x7fff001feecc = t527;
    *(uint8_t*)0x7fff001feecb = t528;
    *(uint8_t*)0x7fff001feeca = t529;
    *(uint8_t*)0x7fff001feec9 = t530;
    *(uint64_t*)0x7fff001feec8 = v7203;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7184;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7427;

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
    *(uint64_t*)0x7fff001fee30 = v7441;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7475;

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
    *(uint64_t*)0x7fff001fee28 = v7488;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v7194;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v7550;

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
    *(uint8_t*)0x7fff001fef2f = t538;
    *(uint8_t*)0x7fff001fef2e = t539;
    *(uint8_t*)0x7fff001fef2d = t540;
    *(uint8_t*)0x7fff001fef2c = t541;
    *(uint8_t*)0x7fff001fef2b = t542;
    *(uint8_t*)0x7fff001fef2a = t543;
    *(uint8_t*)0x7fff001fef29 = t544;
    *(uint64_t*)0x7fff001fef28 = v7024;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x8;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7566;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t545;
    *(uint8_t*)0x7fff001fef3e = t546;
    *(uint8_t*)0x7fff001fef3d = t547;
    *(uint8_t*)0x7fff001fef3c = t548;
    *(uint8_t*)0x7fff001fef3b = t549;
    *(uint8_t*)0x7fff001fef3a = t550;
    *(uint8_t*)0x7fff001fef39 = t551;
    *(uint64_t*)0x7fff001fef38 = v7209;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t552;
    *(uint8_t*)0x7fff001fef46 = t553;
    *(uint8_t*)0x7fff001fef45 = t554;
    *(uint8_t*)0x7fff001fef44 = t555;
    *(uint8_t*)0x7fff001fef43 = t556;
    *(uint8_t*)0x7fff001fef42 = t557;
    *(uint8_t*)0x7fff001fef41 = t558;
    *(uint64_t*)0x7fff001fef40 = v7215;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7032;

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
    *(uint8_t*)0x7fff001fef67 = t559;
    *(uint8_t*)0x7fff001fef66 = t560;
    *(uint8_t*)0x7fff001fef65 = t561;
    *(uint8_t*)0x7fff001fef64 = t562;
    *(uint8_t*)0x7fff001fef63 = t563;
    *(uint8_t*)0x7fff001fef62 = t564;
    *(uint8_t*)0x7fff001fef61 = t565;
    *(uint64_t*)0x7fff001fef60 = v7197;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7038;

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
    *(uint8_t*)0x7fff001fef97 = t566;
    *(uint8_t*)0x7fff001fef96 = t567;
    *(uint8_t*)0x7fff001fef95 = t568;
    *(uint8_t*)0x7fff001fef94 = t569;
    *(uint8_t*)0x7fff001fef93 = t570;
    *(uint8_t*)0x7fff001fef92 = t571;
    *(uint8_t*)0x7fff001fef91 = t572;
    *(uint64_t*)0x7fff001fef90 = v7563;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t573;
    *(uint8_t*)0x7fff001fef9e = t574;
    *(uint8_t*)0x7fff001fef9d = t575;
    *(uint8_t*)0x7fff001fef9c = t576;
    *(uint8_t*)0x7fff001fef9b = t577;
    *(uint8_t*)0x7fff001fef9a = t578;
    *(uint8_t*)0x7fff001fef99 = t579;
    *(uint64_t*)0x7fff001fef98 = v7200;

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
    *(uint8_t*)0x7fff001fefb7 = t580;
    *(uint8_t*)0x7fff001fefb6 = t581;
    *(uint8_t*)0x7fff001fefb5 = t582;
    *(uint8_t*)0x7fff001fefb4 = t583;
    *(uint8_t*)0x7fff001fefb3 = t584;
    *(uint8_t*)0x7fff001fefb2 = t585;
    *(uint8_t*)0x7fff001fefb1 = t586;
    *(uint64_t*)0x7fff001fefb0 = v7050;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039a3fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7837;

    // 0x14280a2f9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x44;
    *(uint8_t*)0x7fff001fee46 = 0xfa;
    *(uint8_t*)0x7fff001fee45 = 0x2c;
    *(uint8_t*)0x7fff001fee44 = 0xc6;
    *(uint8_t*)0x7fff001fee43 = 0x17;
    *(uint8_t*)0x7fff001fee42 = 0xae;
    *(uint8_t*)0x7fff001fee41 = 0xf0;
    *(uint64_t*)0x7fff001fee40 = v7870;

    // 0x14280a30a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x3a;
    *(uint8_t*)0x7fff001fefde = 0x2;
    *(uint8_t*)0x7fff001fefdd = 0xee;
    *(uint8_t*)0x7fff001fefdc = 0x5f;
    *(uint8_t*)0x7fff001fefdb = 0xfc;
    *(uint8_t*)0x7fff001fefda = 0x1c;
    *(uint8_t*)0x7fff001fefd9 = 0x40;
    *(uint64_t*)0x7fff001fefd8 = v7891;

    // 0x140c756e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t559;
    *(uint8_t*)0x7fff001fee36 = t560;
    *(uint8_t*)0x7fff001fee35 = t561;
    *(uint8_t*)0x7fff001fee34 = t562;
    *(uint8_t*)0x7fff001fee33 = t563;
    *(uint8_t*)0x7fff001fee32 = t564;
    *(uint8_t*)0x7fff001fee31 = t565;
    *(uint64_t*)0x7fff001fee30 = v7197;

    // 0x140c756fc: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7952;

    // 0x140c75708: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x8;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7965;

    // 0x140c75724: mov qword ptr [rbp - 0x480], rcx
    *(uint8_t*)0x7fff001fe9b7 = 0xfd;
    *(uint8_t*)0x7fff001fe9b6 = 0xa1;
    *(uint8_t*)0x7fff001fe9b5 = 0x63;
    *(uint8_t*)0x7fff001fe9b4 = 0x39;
    *(uint8_t*)0x7fff001fe9b3 = 0x52;
    *(uint8_t*)0x7fff001fe9b2 = 0x6f;
    *(uint8_t*)0x7fff001fe9b1 = 0x77;
    *(uint64_t*)0x7fff001fe9b0 = v7989;

    // 0x140c7573b: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x7f;
    *(uint8_t*)0x7fff001fe9bc = 0xff;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x1f;
    *(uint8_t*)0x7fff001fe9b9 = 0xf8;
    *(uint64_t*)0x7fff001fe9b8 = v8010;

    // 0x140c757ca: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8176;

    // 0x140c757e1: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v8094;

    // 0x140c7580d: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v8088;

    // 0x140c75821: mov byte ptr [rbp - 0x2b], bl
    *(uint8_t*)0x7fff001fee05 = 0x0;

    // 0x140c75850: mov eax, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x140c7586d: mov dword ptr [rbp - 0x348], ebx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x140c75878: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8380;

    // 0x140c75890: cmp r13, rax
    *(bytes<0>*)<sym> = 0xad28837d7cf72f9e;

    // 0x140c75897: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8419;

    // 0x140c758bc: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x3a;
    *(uint8_t*)0x7fff001fed7e = 0x2;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0x5f;
    *(uint8_t*)0x7fff001fed7b = 0xfc;
    *(uint8_t*)0x7fff001fed7a = 0x1c;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v7978;

    // 0x140c758ce: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint8_t*)0x7fff001febf3 = 0x40;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x3d;
    *(uint64_t*)0x7fff001febf0 = v8481;

    // 0x140c758d8: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0xc3;
    *(uint8_t*)0x7fff001feb6e = 0xe2;
    *(uint8_t*)0x7fff001feb6d = 0xec;
    *(uint8_t*)0x7fff001feb6c = 0x64;
    *(uint8_t*)0x7fff001feb6b = 0xa8;
    *(uint8_t*)0x7fff001feb6a = 0xa9;
    *(uint8_t*)0x7fff001feb69 = 0xe1;
    *(uint64_t*)0x7fff001feb68 = v8494;

    // 0x140c758ec: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v8515;

    // 0x140c758fb: mov qword ptr [rbp - 0x430], rsi
    *(uint8_t*)0x7fff001fea07 = t588;
    *(uint8_t*)0x7fff001fea06 = t589;
    *(uint8_t*)0x7fff001fea05 = t590;
    *(uint8_t*)0x7fff001fea04 = t591;
    *(uint8_t*)0x7fff001fea03 = t592;
    *(uint8_t*)0x7fff001fea02 = t593;
    *(uint8_t*)0x7fff001fea01 = t594;
    *(uint64_t*)0x7fff001fea00 = v8536;

    // 0x140c7590f: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0xd8;
    *(uint8_t*)0x7fff001feb66 = 0x3d;
    *(uint8_t*)0x7fff001feb65 = 0xf8;
    *(uint8_t*)0x7fff001feb64 = 0xb3;
    *(uint8_t*)0x7fff001feb63 = 0x1a;
    *(uint8_t*)0x7fff001feb62 = 0xd7;
    *(uint8_t*)0x7fff001feb61 = 0x43;
    *(uint64_t*)0x7fff001feb60 = v8557;

    // 0x140c75923: mov qword ptr [rbp - 0x440], rsi
    *(uint8_t*)0x7fff001fe9f7 = 0xff;
    *(uint8_t*)0x7fff001fe9f6 = 0xff;
    *(uint8_t*)0x7fff001fe9f5 = 0xff;
    *(uint8_t*)0x7fff001fe9f4 = 0xff;
    *(uint8_t*)0x7fff001fe9f3 = 0xff;
    *(uint8_t*)0x7fff001fe9f2 = 0xff;
    *(uint8_t*)0x7fff001fe9f1 = 0xfd;
    *(uint64_t*)0x7fff001fe9f0 = v8577;

    // 0x140c75932: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t595;
    *(uint8_t*)0x7fff001feb76 = t596;
    *(uint8_t*)0x7fff001feb75 = t597;
    *(uint8_t*)0x7fff001feb74 = t598;
    *(uint8_t*)0x7fff001feb73 = t599;
    *(uint8_t*)0x7fff001feb72 = t600;
    *(uint8_t*)0x7fff001feb71 = t601;
    *(uint64_t*)0x7fff001feb70 = v8598;

    // 0x140c75950: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8630;

    // 0x140c7596c: mov qword ptr [rbp - 0x338], rcx
    *(uint64_t*)0x7fff001feaf8 = v8668;

    // 0x140c75978: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t602;
    *(uint8_t*)0x7fff001feb0e = t603;
    *(uint8_t*)0x7fff001feb0d = t604;
    *(uint8_t*)0x7fff001feb0c = t605;
    *(uint8_t*)0x7fff001feb0b = t606;
    *(uint8_t*)0x7fff001feb0a = t607;
    *(uint8_t*)0x7fff001feb09 = t608;
    *(uint64_t*)0x7fff001feb08 = v8681;

    // 0x140c75987: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = t609;
    *(uint8_t*)0x7fff001fe9fe = t610;
    *(uint8_t*)0x7fff001fe9fd = t611;
    *(uint8_t*)0x7fff001fe9fc = t612;
    *(uint8_t*)0x7fff001fe9fb = t613;
    *(uint8_t*)0x7fff001fe9fa = t614;
    *(uint8_t*)0x7fff001fe9f9 = t615;
    *(uint64_t*)0x7fff001fe9f8 = v8694;

    // 0x140c75996: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t616;
    *(uint8_t*)0x7fff001fec1e = t617;
    *(uint8_t*)0x7fff001fec1d = t618;
    *(uint8_t*)0x7fff001fec1c = t619;
    *(uint8_t*)0x7fff001fec1b = t620;
    *(uint8_t*)0x7fff001fec1a = t621;
    *(uint8_t*)0x7fff001fec19 = t622;
    *(uint64_t*)0x7fff001fec18 = v8707;

    // 0x140c7599d: mov ecx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t623;

    // 0x140c759a5: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = t624;
    *(uint8_t*)0x7fff001fea0e = t625;
    *(uint8_t*)0x7fff001fea0d = t626;
    *(uint8_t*)0x7fff001fea0c = t627;
    *(uint8_t*)0x7fff001fea0b = t577;
    *(uint8_t*)0x7fff001fea0a = t578;
    *(uint8_t*)0x7fff001fea09 = t579;
    *(uint64_t*)0x7fff001fea08 = v8721;

    // 0x140c759b4: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v8734;

    // 0x140c759c3: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v8747;

    // 0x140c759d2: mov qword ptr [rbp - 0x470], rcx
    *(uint8_t*)0x7fff001fe9c7 = t628;
    *(uint8_t*)0x7fff001fe9c6 = t629;
    *(uint8_t*)0x7fff001fe9c5 = t630;
    *(uint8_t*)0x7fff001fe9c4 = t631;
    *(uint8_t*)0x7fff001fe9c3 = t632;
    *(uint8_t*)0x7fff001fe9c2 = t633;
    *(uint8_t*)0x7fff001fe9c1 = t634;
    *(uint64_t*)0x7fff001fe9c0 = v8760;

    // 0x140c759e1: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v8773;

    // 0x140c759f0: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v8786;

    // 0x140c75a1b: cmp ax, 1
    *(bytes<0>*)<sym> = 0xffff;

    // 0x140c75a22: cmp bx, ax
    *(bytes<0>*)<sym> = 0x60;

    // 0x140c75a6d: mov qword ptr [rbp - 0x388], r12
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x7f;
    *(uint8_t*)0x7fff001feaac = 0xff;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x1f;
    *(uint8_t*)0x7fff001feaa9 = 0xee;
    *(uint64_t*)0x7fff001feaa8 = v7833;

    // 0x140c75b39: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v9232;

    // 0x140c75baf: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v9280;

    // 0x140c75c0c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9479;

    // 0x140c75c1f: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9494;

    // 0x140c75c39: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9322;

    // 0x140c75cc3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd4bed6c61661df0;

    // 0x140c75cc9: mov byte ptr [rbp - 0xa], dl
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x140c75d05: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe3a695255d6bf36f;

    // 0x140c75d0c: mov byte ptr [rbp - 0xb], sil
    *(uint8_t*)0x7fff001fee25 = 0x1;

    // 0x140c75d46: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6ec2e28666837766;

    // 0x140c75d4c: mov byte ptr [rbp - 9], cl
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x140c75d87: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9941;

    // 0x140c75d8e: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v9959;

    // 0x140c75e1a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8dbe26bb59be1d02;

    // 0x140c75e23: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v10119;

    // 0x140c75e65: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd259fad6ebfd29db;

    // 0x140c75e6e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10209;

    // 0x140c75eb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6d56ff3f65f0a07f;

    // 0x140c75eca: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10310;

    // 0x140c75ee2: mov qword ptr [rbp - 0x450], rax
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v10343;

    // 0x140c75f61: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd92f083f7fdeb1bd;

    // 0x140c75fa4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x45a8cbf74c4f5bd1;

    // 0x140c75fe3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf8b77576e87fc2d0;

    // 0x140c75ffc: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10675;

    // 0x140c760c3: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x140c760d3: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10778;

    // 0x140c760fc: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fec17 = 0xf2;
    *(uint8_t*)0x7fff001fec16 = 0x72;
    *(uint8_t*)0x7fff001fec15 = 0x1b;
    *(uint8_t*)0x7fff001fec14 = 0xb2;
    *(uint8_t*)0x7fff001fec13 = 0x8d;
    *(uint8_t*)0x7fff001fec12 = 0xd5;
    *(uint8_t*)0x7fff001fec11 = 0xdd;
    *(uint64_t*)0x7fff001fec10 = v10874;

    // 0x140c76118: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11025;

    // 0x140c7615c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa799ecabca0cdd11;

    // 0x140c76171: mov dword ptr [rbp - 0x1e0], ecx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x140c7617b: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11133;

    // 0x140c76187: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v11153;

    // 0x140c7621b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6a5bcfd510673f64;

    // 0x140c76224: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11338;

    // 0x140c76266: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4d91b4e26bb8e360;

    // 0x140c762a4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xceea952e6b11bc8d;

    // 0x140c762b3: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v11519;

    // 0x140c762de: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v11573;

    // 0x140c76414: mov qword ptr [rbp - 0x318], rax
    *(uint64_t*)0x7fff001feb18 = v11914;

    // 0x140c7642b: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x7f;
    *(uint8_t*)0x7fff001feb34 = 0xfd;
    *(uint8_t*)0x7fff001feb33 = 0xbf;
    *(uint8_t*)0x7fff001feb32 = 0xed;
    *(uint8_t*)0x7fff001feb31 = 0x35;
    *(uint64_t*)0x7fff001feb30 = v11942;

    // 0x140c7648b: mov qword ptr [rbp - 0x200], r9
    *(uint64_t*)0x7fff001fec30 = v12069;

    // 0x140c76492: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c764a8: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c764b4: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v12125;

    // 0x140c764d9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12161;

    // 0x140c764fa: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v12206;

    // 0x140c76532: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76538: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76542: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12331;

    // 0x140c7658c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12405;

    // 0x140c765b8: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c765c3: mov byte ptr [rbp - 0x2e], bl
    *(uint8_t*)0x7fff001fee02 = 0x0;

    // 0x140c765c6: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c765ce: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12523;

    // 0x140c76604: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v12587;

    // 0x140c76639: mov byte ptr [rbp - 0x22], bl
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x140c7663c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76642: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7664c: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v12712;

    // 0x140c766ce: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd88fd35eff0256d6;

    // 0x140c766d5: mov qword ptr [rbp - 0x2e0], rdi
    *(uint64_t*)0x7fff001feb50 = v12874;

    // 0x140c76717: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc1e6bc5f941fec84;

    // 0x140c7671e: mov qword ptr [rbp - 0x2d8], rsi
    *(uint64_t*)0x7fff001feb58 = v12962;

    // 0x140c7675d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3ffd5d663445c613;

    // 0x140c76763: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint64_t*)0x7fff001feb78 = v13048;

    // 0x140c76775: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v12388;

    // 0x140c76785: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13099;

    // 0x140c7679f: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c767aa: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c767b0: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v13186;

    // 0x140c767c6: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140c767e1: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x140c76801: mov qword ptr [rbp - 0x1d8], r8
    *(uint64_t*)0x7fff001fec58 = v13305;

    // 0x140c7680f: mov qword ptr [rbp - 0x380], rdi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v13329;

    // 0x140c7681f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13351;

    // 0x140c76834: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001fec08 = v13380;

    // 0x140c7684b: mov byte ptr [rbp - 0x1f], bl
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x140c7684e: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76854: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7685e: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13454;

    // 0x140c7688b: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13516;

    // 0x140c768ba: mov byte ptr [rbp - 0x2f], bl
    *(uint8_t*)0x7fff001fee01 = 0x0;

    // 0x140c768bd: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c768c3: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c768cd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13636;

    // 0x140c768fb: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v13702;

    // 0x140c76921: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7692d: mov byte ptr [rbp - 0x2d], bl
    *(uint8_t*)0x7fff001fee03 = 0x0;

    // 0x140c76930: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7693a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13820;

    // 0x140c769b5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c769bc: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v13982;

    // 0x140c769fe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a05: mov qword ptr [rbp - 0x280], rdi
    *(uint64_t*)0x7fff001febb0 = v14070;

    // 0x140c76a44: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a4a: mov qword ptr [rbp - 0x278], rdx
    *(uint64_t*)0x7fff001febb8 = v14156;

    // 0x140c76a51: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v11965;

    // 0x140c76a61: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v13582;

    // 0x140c76a72: mov qword ptr [rbp - 0x2a0], rsi
    *(uint64_t*)0x7fff001feb90 = v14218;

    // 0x140c76a8d: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a94: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a9a: mov qword ptr [rbp - 0x298], r13
    *(uint64_t*)0x7fff001feb98 = v14301;

    // 0x140c76ad1: mov qword ptr [rbp - 0x290], rdi
    *(uint64_t*)0x7fff001feba0 = v14381;

    // 0x140c76ade: mov qword ptr [rbp - 0x410], rdx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v14398;

    // 0x140c76afc: mov byte ptr [rbp - 0x29], bl
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x140c76aff: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b05: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b11: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v14485;

    // 0x140c76b1b: mov dword ptr [rbp - 0x340], edx
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x140c76b24: mov qword ptr [rbp - 0x468], rcx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v14512;

    // 0x140c76b50: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v14571;

    // 0x140c76b78: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b85: mov byte ptr [rbp - 0x2c], sil
    *(uint8_t*)0x7fff001fee04 = 0x0;

    // 0x140c76b89: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b92: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v14696;

    // 0x140c76bc5: mov qword ptr [rbp - 0x288], rsi
    *(uint64_t*)0x7fff001feba8 = v14762;

    // 0x140c76bed: mov byte ptr [rbp - 0x1b], dil
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x140c76bf1: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76bf7: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76c00: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14878;

    // 0x140c76c1a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v13672;

    // 0x140c76c4c: mov qword ptr [rbp - 0x310], r8
    *(uint64_t*)0x7fff001feb20 = v15007;

    // 0x140c76c53: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76c5a: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76c64: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v15057;

    // 0x140c76c96: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v15119;

    // 0x140c76cc6: mov byte ptr [rbp - 0x26], dil
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x140c76cca: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76cd0: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76cd9: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v15235;

    // 0x140c76d0d: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v15297;

    // 0x140c76d33: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v15341;

    // 0x140c76d45: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v15363;

    // 0x140c76d58: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v15398;

    // 0x140c76d70: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v15429;

    // 0x140c76d82: mov byte ptr [rbp - 0x1d], dil
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x140c76d86: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76d8c: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76d95: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v15499;

    // 0x140c76dc9: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v15561;

    // 0x140c76deb: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v15603;

    // 0x140c76df9: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v15623;

    // 0x140c76e0c: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v15658;

    // 0x140c76e21: mov qword ptr [rbp - 0x3d0], rsi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v15687;

    // 0x140c76e33: mov byte ptr [rbp - 0x1e], dil
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x140c76e37: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76e3d: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76e46: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15757;

    // 0x140c76eb2: mov qword ptr [rbp - 0x268], r9
    *(uint64_t*)0x7fff001febc8 = v15880;

    // 0x140c76ecf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76ed5: mov qword ptr [rbp - 0x270], rdx
    *(uint64_t*)0x7fff001febc0 = v15930;

    // 0x140c76eeb: mov byte ptr [rbp - 0xbc], dl
    *(uint8_t*)0x7fff001fed74 = 0x0;

    // 0x140c76f0a: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f11: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f17: mov dword ptr [rbp - 0xc0], r8d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140c76f2b: mov qword ptr [rbp - 0x460], r8
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v16067;

    // 0x140c76f40: mov qword ptr [rbp - 0x158], r13
    *(uint64_t*)0x7fff001fecd8 = v14347;

    // 0x140c76f5f: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint64_t*)0x7fff001feb48 = v16143;

    // 0x140c76f6c: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v16160;

    // 0x140c76f86: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f8c: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f95: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v16241;

    // 0x140c76f9f: mov dword ptr [rbp - 0x33c], ecx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x140c76fcd: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16312;

    // 0x140c77000: mov byte ptr [rbp - 0x27], sil
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x140c77004: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7700a: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77023: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16446;

    // 0x140c7703d: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16444;

    // 0x140c77066: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140c77078: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140c77085: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77090: mov byte ptr [rbp - 0x23], dl
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x140c77093: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7709d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v16641;

    // 0x140c770dd: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v16733;

    // 0x140c770e4: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c770f1: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c770fd: mov qword ptr [rbp - 0x258], rax
    *(uint64_t*)0x7fff001febd8 = v16785;

    // 0x140c77133: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v16851;

    // 0x140c77163: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77171: mov byte ptr [rbp - 0x21], dl
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x140c77174: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7717c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v16976;

    // 0x140c771ae: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v17038;

    // 0x140c771df: mov byte ptr [rbp - 0x25], sil
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x140c771e3: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c771e9: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c771f1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17154;

    // 0x140c77225: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v17216;

    // 0x140c77256: mov byte ptr [rbp - 0x1a], sil
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x140c7725a: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77260: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77268: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17332;

    // 0x140c772ea: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c772f0: mov qword ptr [rbp - 0x3b8], rdx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v17494;

    // 0x140c7730e: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v17534;

    // 0x140c77328: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77333: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77339: mov qword ptr [rbp - 0x400], rsi
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v17621;

    // 0x140c77369: mov qword ptr [rbp - 0x3f0], rdi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v17701;

    // 0x140c77374: mov qword ptr [rbp - 0x418], r10
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v17716;

    // 0x140c7738d: mov byte ptr [rbp - 0x2a], dil
    *(uint8_t*)0x7fff001fee06 = 0x0;

    // 0x140c77391: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77397: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c773a0: mov qword ptr [rbp - 0x448], rdx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v17795;

    // 0x140c773aa: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v17808;

    // 0x140c773b6: mov dword ptr [rbp - 0x344], ecx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x140c773d7: mov qword ptr [rbp - 0x3e8], rdx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v17865;

    // 0x140c773f6: mov byte ptr [rbp - 0x1c], cl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x140c773f9: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77405: cmp r13b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77414: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17969;

    // 0x140c7743e: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v18033;

    // 0x140c77469: mov byte ptr [rbp - 0x24], dl
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x140c7746c: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77473: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77492: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18168;

    // 0x140c774c2: mov qword ptr [rbp - 0x3e0], r8
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v18255;

    // 0x140c774c9: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c774cf: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c774d8: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v18305;

    // 0x140c77541: mov byte ptr [rbp - 0x19], sil
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x140c77545: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7754b: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77554: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v18476;

    // 0x140c77586: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18524;

    // 0x140c775b4: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c775c1: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c775cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18628;

    // 0x140c77601: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18678;

    // 0x140c77635: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77641: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7764d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18789;

    // 0x140c776cd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77716: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7771c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v19030;

    // 0x140c7775c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7779e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c777a4: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v19195;

    // 0x140c777e3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c777e9: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v19281;

    // 0x140c77829: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77868: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77887: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x55;
    *(uint8_t*)0x7fff001fed96 = 0xe4;
    *(uint8_t*)0x7fff001fed95 = 0x46;
    *(uint8_t*)0x7fff001fed94 = 0x7a;
    *(uint8_t*)0x7fff001fed93 = 0x84;
    *(uint8_t*)0x7fff001fed92 = 0x2c;
    *(uint8_t*)0x7fff001fed91 = 0x1c;
    *(uint64_t*)0x7fff001fed90 = v19455;

    // 0x140c7789c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v19486;

    // 0x140c778b8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v19506;

    // 0x140c779d7: imul esi, dword ptr [rbp - 0x218], 0x201008cb
    *(bytes<0>*)<sym> = t635;

    // 0x140c779e1: sub esi, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x140c779e3: add esi, 0x598b8f13
    *(bytes<0>*)<sym> = t637;

    // 0x140c77a02: mov dword ptr [rsi + rbx], ecx
    *(uint8_t*)0x7fff001fe9a3 = 0x81;
    *(uint8_t*)0x7fff001fe9a2 = 0xe;
    *(uint8_t*)0x7fff001fe9a1 = 0xac;
    *(uint8_t*)0x7fff001fe9a0 = 0x0;
    *(uint32_t*)0x7fff001fe9a0 = 0x810eac00;

    // 0x140c77a50: mov qword ptr [r11 + rdi], r15
    *(uint8_t*)0x7fff001fea87 = 0x69;
    *(uint8_t*)0x7fff001fea86 = 0xdb;
    *(uint8_t*)0x7fff001fea85 = 0xeb;
    *(uint8_t*)0x7fff001fea84 = 0x8b;
    *(uint8_t*)0x7fff001fea83 = 0x23;
    *(uint8_t*)0x7fff001fea82 = 0x83;
    *(uint8_t*)0x7fff001fea81 = 0x54;
    *(uint64_t*)0x7fff001fea80 = v19944;

    // 0x140c77a80: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x69;
    *(uint8_t*)0x7fff001fed46 = 0xdb;
    *(uint8_t*)0x7fff001fed45 = 0xeb;
    *(uint8_t*)0x7fff001fed44 = 0x89;
    *(uint8_t*)0x7fff001fed43 = 0xe3;
    *(uint8_t*)0x7fff001fed42 = 0x50;
    *(uint8_t*)0x7fff001fed41 = 0x9d;
    *(uint64_t*)0x7fff001fed40 = v20000;

    // 0x140c77ad9: mov qword ptr [rbp - 0x2e0], r15
    *(uint8_t*)0x7fff001feb57 = 0x15;
    *(uint8_t*)0x7fff001feb56 = 0xd1;
    *(uint8_t*)0x7fff001feb55 = 0x1a;
    *(uint8_t*)0x7fff001feb54 = 0xb6;
    *(uint8_t*)0x7fff001feb53 = 0x26;
    *(uint8_t*)0x7fff001feb52 = 0x1;
    *(uint8_t*)0x7fff001feb51 = 0x22;
    *(uint64_t*)0x7fff001feb50 = v20107;

    // 0x140c77b28: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x40;
    *(uint8_t*)0x7fff001feb5a = 0x27;
    *(uint8_t*)0x7fff001feb59 = 0xbf;
    *(uint64_t*)0x7fff001feb58 = v20186;

    // 0x140c77b4c: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v20220;

    // 0x140c77b87: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v20274;

    // 0x140c77b9c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe127f8ab99a3823b;

    // 0x140c77ba2: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v20320;

    // 0x140c77bae: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x140c77be4: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v20260;

    // 0x140c77bf9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe128e6889e55afb8;

    // 0x140c77bff: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v20439;

    // 0x140c77c0b: mov dword ptr [rbp - 0x2b8], ecx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x140c77c54: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x54e845ce8f0cd276;

    // 0x140c77c5a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v20554;

    // 0x140c77c64: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140c77c7e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v20587;

    // 0x140c77cf3: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v20730;

    // 0x140c77d62: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v20875;

    // 0x140c77d77: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v20902;

    // 0x140c77eba: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21212;

    // 0x140c77ec7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v21234;

    // 0x140c77ee8: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0xbb;
    *(uint8_t*)0x7fff001feb1e = 0x87;
    *(uint8_t*)0x7fff001feb1d = 0x3d;
    *(uint8_t*)0x7fff001feb1c = 0xcc;
    *(uint8_t*)0x7fff001feb1b = 0x8a;
    *(uint8_t*)0x7fff001feb1a = 0xd9;
    *(uint8_t*)0x7fff001feb19 = 0xd7;
    *(uint64_t*)0x7fff001feb18 = v21281;

    // 0x140c77ef6: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v21307;

    // 0x140c77f01: add qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x44;
    *(uint8_t*)0x7fff001feafe = 0xfa;
    *(uint8_t*)0x7fff001feafd = 0x2c;
    *(uint8_t*)0x7fff001feafc = 0xc6;
    *(uint8_t*)0x7fff001feafb = 0x17;
    *(uint8_t*)0x7fff001feafa = 0xae;
    *(uint8_t*)0x7fff001feaf9 = 0xf0;
    *(uint64_t*)0x7fff001feaf8 = v8668;

    // 0x140c77f1e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21366;

    // 0x140c77f29: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21384;

    // 0x140c77f33: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v21399;

    // 0x140c77f44: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77f69: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v21465;

    // 0x140c77fe3: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v21610;

    // 0x140c77ff8: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v21637;

    // 0x140c78117: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78138: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v21970;

    // 0x140c782aa: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c782ed: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78324: mov qword ptr [rbp - 0x280], r9
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v22533;

    // 0x140c7833f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78386: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c783aa: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22671;

    // 0x140c783b4: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v22689;

    // 0x140c783c5: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140c78440: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v22867;

    // 0x140c78541: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78585: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c785c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78605: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7864c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78690: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c786e9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v23630;

    // 0x140c78745: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23727;

    // 0x140c7875c: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x6;
    *(uint8_t*)0x7fff001fedfe = 0xc;
    *(uint8_t*)0x7fff001fedfd = 0x35;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0xcf;
    *(uint8_t*)0x7fff001fedfa = 0x66;
    *(uint8_t*)0x7fff001fedf9 = 0x80;
    *(uint64_t*)0x7fff001fedf8 = v23755;

    // 0x140c78767: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23747;

    // 0x140c7877f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23807;

    // 0x140c7878b: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v23827;

    // 0x140c78795: mov qword ptr [rbp - 0x310], r9
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v23845;

    // 0x140c787b3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23879;

    // 0x140c787ee: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23960;

    // 0x140c787f6: mov qword ptr [rbp - 0x258], r9
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v23978;

    // 0x140c7880c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe175a3e0327e98c3;

    // 0x140c78814: mov dword ptr [rbp - 0x2e8], ecx
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x140c78849: mov dword ptr [rbp - 0x250], ebx
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x140c7885e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3e8ecca51bb435c3;

    // 0x140c78864: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;
```
