# Devirtualized pseudocode — chain driver_14040ccb8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040ccb8` |
| seed | `0x1a14cced4f45c3ec` |
| insns_emulated | `4000` |
| expected_insns | `1383` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6ca91c6d69cc3bec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1340 |
| raw mem_writes | 6396 |
| stmts after lifting | 2772 |
| constant-only writes before fold | 1603 |
| constant-only writes after fold  | 1603 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 890 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x6ca91c6d69cc2838
   rcx = 0xfa5f11b3bc92822e
   rdx = 0xff51afd7ed558ccd
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6ca91c6d69cc3bee
```

## CSE common sub-expressions

```
    t1 = (v3671 & v3673)
    t2 = (v3709 >> 0x27)
    t3 = (v3701 & v3673)
    t4 = zext<?>(v3742)
    t5 = zext<?>(v3759)
    t6 = (v3768 << 0x27)
    t7 = (v3776 | v3727)
    t8 = (v3792 ^ v3790)
    t9 = (v3794 * v3790)
   t10 = (v3805 >> 0x3c)
   t11 = (v3814 >> 0x20)
   t12 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t13 = (v3823 ^ v3801)
   t14 = (v3830 * v3790)
   t15 = (v3843 ^ v3841)
   t16 = (v3845 * v3841)
   t17 = (v3856 >> 0x3c)
   t18 = (v3865 >> 0x20)
   t19 = (v3867 >> (zext<64>(extract<7:0>(v3858)) & 0x3f))
   t20 = (v3874 ^ v3852)
   t21 = (v3881 * v3841)
   t22 = (v3837 ^ v3888)
   t23 = (v3901 ^ v3892)
   t24 = (v3912 ^ v3910)
   t25 = (v3925 * v3910)
   t26 = (v3936 >> 0x3c)
   t27 = (v3945 >> 0x20)
   t28 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t29 = (v3954 ^ v3932)
   t30 = (v3961 * v3910)
   t31 = (v3968 ^ v3899)
   t32 = (v3990 ^ v3972)
   t33 = (v3992 | v3903)
   t34 = concat(0x0, ((v4011 == 1) ? 0x1 : 0x0))
   t35 = (v4017 ^ v4015)
   t36 = (v4019 * v4015)
   t37 = (v4030 >> 0x3c)
   t38 = (v4039 >> 0x20)
   t39 = (v4041 >> (zext<64>(extract<7:0>(v4032)) & 0x3f))
   t40 = (v4048 ^ v4026)
   t41 = (v4055 * v4015)
   t42 = (v4062 ^ v3899)
   t43 = concat(0x0, ((v4081 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4087)
   t45 = (v3652 * v4088)
   t46 = (v4095 + v3642)
   t47 = concat(extract<63:8>(v3899), 0x1)
   t48 = (v4724 * v4099)
   t49 = (v4750 + v4738)
   t50 = (v4899 * v4099)
   t51 = (v4936 + v4913)
   t52 = (v5114 * v4099)
   t53 = (v5126 + v5122)
   t54 = (v5134 - v5158)
   t55 = (v6254 ^ v6250)
   t56 = (v6256 * v6250)
   t57 = (v6267 >> 0x3c)
   t58 = (v6276 >> 0x20)
   t59 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
   t60 = (v6285 ^ v6263)
   t61 = (v6301 ^ v6299)
   t62 = (v6305 * v6299)
   t63 = (v6316 >> 0x3c)
   t64 = (v6325 >> 0x20)
   t65 = (v6327 >> (zext<64>(extract<7:0>(v6318)) & 0x3f))
   t66 = (v6292 * v6250)
   t67 = (v6334 ^ v6312)
   t68 = (v6345 * v6299)
   t69 = (v6341 ^ v6352)
   t70 = (v6365 ^ v6363)
   t71 = (v6367 * v6363)
   t72 = (v6378 >> 0x3c)
   t73 = (v6387 >> 0x20)
   t74 = (v6389 >> (zext<64>(extract<7:0>(v6380)) & 0x3f))
   t75 = (v6403 ^ v6356)
   t76 = (v6396 ^ v6374)
   t77 = (v6412 * v6363)
   t78 = (v6419 ^ v6352)
   t79 = (v6430 ^ v6423)
   t80 = (v6432 | v6405)
   t81 = (v6448 ^ v6446)
   t82 = (v6452 * v6446)
   t83 = (v6463 >> 0x3c)
   t84 = (v6472 >> 0x20)
   t85 = (v6474 >> (zext<64>(extract<7:0>(v6465)) & 0x3f))
   t86 = (v6481 ^ v6459)
   t87 = (v6488 * v6446)
   t88 = (v6495 ^ v6352)
   t89 = (v6506 ^ v6499)
   t90 = (v6508 | v6439)
   t91 = concat(0x0, ((v6555 == 1) ? 0x1 : 0x0))
   t92 = (v6586 ^ v6584)
   t93 = (v6588 * v6584)
   t94 = (v6599 >> 0x3c)
   t95 = (v6608 >> 0x20)
   t96 = (v6610 >> (zext<64>(extract<7:0>(v6601)) & 0x3f))
   t97 = (v6617 ^ v6595)
   t98 = (v6641 * v6584)
   t99 = (v6648 ^ v6352)
  t100 = (v6670 - v6084)
  t101 = (v6696 + v6688)
  t102 = (v6726 ^ v6724)
  t103 = (v6728 * v6724)
  t104 = (v6739 >> 0x3c)
  t105 = (v6748 >> 0x20)
  t106 = (v6750 >> (zext<64>(extract<7:0>(v6741)) & 0x3f))
  t107 = (v6757 ^ v6735)
  t108 = (v6784 * v6724)
  t109 = (v6791 ^ v3899)
  t110 = (v6802 - v6084)
  t111 = (v6846 + v6838)
  t112 = (v6993 - v6933)
  t113 = (v6995 - v7264)
  t114 = (v7471 - v7469)
  t115 = (v7461 ^ v3538)
  t116 = (v7487 - v7469)
  t117 = (v7469 + v7516)
  t118 = (v7552 - v7516)
  t119 = -(v7574)
  t120 = (v8064 - v8041)
  t121 = (v8066 - v8126)
  t122 = (v8144 | v8146)
  t123 = (v6561 + v8146)
  t124 = (v8155 - v8148)
  t125 = (v8171 & v8173)
  t126 = (v8157 & v8173)
  t127 = (v8146 >> 0x27)
  t128 = zext<?>(v8205)
  t129 = zext<?>(v8221)
  t130 = (v8159 & v8173)
  t131 = zext<?>(v8245)
  t132 = (v8246 << 0x27)
  t133 = (v8230 - v8106)
  t134 = (v8261 + v8254)
  t135 = (v8269 - v8134)
  t136 = (v8400 ^ v8396)
  t137 = (v8402 * v8396)
  t138 = (v8413 >> 0x3c)
  t139 = (v8422 >> 0x20)
  t140 = (v8424 >> (zext<64>(extract<7:0>(v8415)) & 0x3f))
  t141 = (v8431 ^ v8409)
  t142 = (v8398 ^ v8445)
  t143 = (v8447 * v8445)
  t144 = (v8458 >> 0x3c)
  t145 = (v8467 >> 0x20)
  t146 = (v8469 >> (zext<64>(extract<7:0>(v8460)) & 0x3f))
  t147 = (v8438 * v8396)
  t148 = (v8476 ^ v8454)
  t149 = (v8487 * v8445)
  t150 = (v8494 ^ v8483)
  t151 = (v8505 ^ v8498)
  t152 = (v8514 + v8507)
  t153 = (v8524 ^ v8498)
  t154 = (v8540 + v8526)
  t155 = zext<?>(v8550)
  t156 = (v8559 & v8561)
  t157 = (v8570 >> 0x1a)
  t158 = (v8572 & v8561)
  t159 = zext<?>(v8713)
  t160 = (v8542 >> 0x34)
  t161 = zext<?>(v8728)
  t162 = (v8703 & v8786)
  t163 = (v8804 >> 0x27)
  t164 = (v8516 >> 0x26)
  t165 = zext<?>(v8907)
  t166 = (v8705 & v8786)
  t167 = (v8954 << 0x27)
  t168 = (v8972 + v8980)
  t169 = (v9075 * v9077)
  t170 = (v9107 * v9105)
  t171 = (v9111 + v9079)
  t172 = (v9123 * v9077)
  t173 = (v9133 + v9125)
  t174 = (v9109 * v9073)
  t175 = (v9152 + v9140)
  t176 = (v9162 * v9105)
  t177 = (v9154 + v9148)
  t178 = (v9164 + v9148)
  t179 = (v9233 - v9231)
  t180 = (v9268 * v9270)
  t181 = (v9293 * v9291)
  t182 = (v9297 + v9272)
  t183 = (v9295 * v9266)
  t184 = (v9340 * v9270)
  t185 = (v9342 + v9332)
  t186 = (v9354 - v9356)
  t187 = (v9358 - v9396)
  t188 = (v9270 * v9291)
  t189 = (v9346 + v9318)
  t190 = (v9463 + v9318)
  t191 = (v9301 + v9483)
  t192 = (v9475 - v9483)
  t193 = (v9629 + v9627)
  t194 = (v10082 * v10080)
  t195 = (v10088 >> 0x20)
  t196 = (v10097 >> 0x3c)
  t197 = (v10090 >> (zext<64>(extract<7:0>(v10099)) & 0x3f))
  t198 = (v10106 ^ v10084)
  t199 = (v10115 * v10080)
  t200 = (v10122 ^ v9948)
  t201 = (v10160 * v10126)
  t202 = (v10166 ^ v9948)
  t203 = (v10168 ^ v10162)
  t204 = (v10126 * v10113)
  t205 = (v10186 - v10182)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v3434)
  t291 = extract<55:48>(v3434)
  t292 = extract<47:40>(v3434)
  t293 = extract<39:32>(v3434)
  t294 = extract<31:24>(v3434)
  t295 = extract<23:16>(v3434)
  t296 = extract<15:8>(v3434)
  t297 = extract<63:56>(v3447)
  t298 = extract<55:48>(v3447)
  t299 = extract<47:40>(v3447)
  t300 = extract<39:32>(v3447)
  t301 = extract<31:24>(v3447)
  t302 = extract<23:16>(v3447)
  t303 = extract<15:8>(v3447)
  t304 = extract<63:56>(v3473)
  t305 = extract<55:48>(v3473)
  t306 = extract<47:40>(v3473)
  t307 = extract<39:32>(v3473)
  t308 = extract<31:24>(v3473)
  t309 = extract<23:16>(v3473)
  t310 = extract<15:8>(v3473)
  t311 = extract<63:56>(v3486)
  t312 = extract<55:48>(v3486)
  t313 = extract<47:40>(v3486)
  t314 = extract<39:32>(v3486)
  t315 = extract<31:24>(v3486)
  t316 = extract<23:16>(v3486)
  t317 = extract<15:8>(v3486)
  t318 = extract<63:56>(v3512)
  t319 = extract<55:48>(v3512)
  t320 = extract<47:40>(v3512)
  t321 = extract<39:32>(v3512)
  t322 = extract<31:24>(v3512)
  t323 = extract<23:16>(v3512)
  t324 = extract<15:8>(v3512)
  t325 = extract<63:56>(v3525)
  t326 = extract<55:48>(v3525)
  t327 = extract<47:40>(v3525)
  t328 = extract<39:32>(v3525)
  t329 = extract<31:24>(v3525)
  t330 = extract<23:16>(v3525)
  t331 = extract<15:8>(v3525)
  t332 = extract<63:56>(v3538)
  t333 = extract<55:48>(v3538)
  t334 = extract<47:40>(v3538)
  t335 = extract<39:32>(v3538)
  t336 = extract<31:24>(v3538)
  t337 = extract<23:16>(v3538)
  t338 = extract<15:8>(v3538)
  t339 = extract<63:56>(v3551)
  t340 = extract<55:48>(v3551)
  t341 = extract<47:40>(v3551)
  t342 = extract<39:32>(v3551)
  t343 = extract<31:24>(v3551)
  t344 = extract<23:16>(v3551)
  t345 = extract<15:8>(v3551)
  t346 = extract<63:56>(v3564)
  t347 = extract<55:48>(v3564)
  t348 = extract<47:40>(v3564)
  t349 = extract<39:32>(v3564)
  t350 = extract<31:24>(v3564)
  t351 = extract<23:16>(v3564)
  t352 = extract<15:8>(v3564)
  t353 = extract<63:56>(v3579)
  t354 = extract<55:48>(v3579)
  t355 = extract<47:40>(v3579)
  t356 = extract<39:32>(v3579)
  t357 = extract<31:24>(v3579)
  t358 = extract<23:16>(v3579)
  t359 = extract<15:8>(v3579)
  t360 = extract<63:56>(v3577)
  t361 = extract<55:48>(v3577)
  t362 = extract<47:40>(v3577)
  t363 = extract<39:32>(v3577)
  t364 = extract<31:24>(v3577)
  t365 = extract<23:16>(v3577)
  t366 = extract<15:8>(v3577)
  t367 = (v3727 - v3675)
  t368 = (extract<31:0>(v3711) + zext<?>(v3736))
  t369 = ((v3742 + 0xffffffff) + 0x1)
  t370 = extract<63:56>(v3783)
  t371 = extract<55:48>(v3783)
  t372 = extract<47:40>(v3783)
  t373 = extract<39:32>(v3783)
  t374 = extract<31:24>(v3783)
  t375 = extract<23:16>(v3783)
  t376 = extract<15:8>(v3783)
  t377 = extract<63:56>(v3899)
  t378 = extract<55:48>(v3899)
  t379 = extract<47:40>(v3899)
  t380 = extract<39:32>(v3899)
  t381 = extract<31:24>(v3899)
  t382 = extract<23:16>(v3899)
  t383 = extract<15:8>(v3899)
  t384 = (v4066 - v4073)
  t385 = (extract<31:0>(v4085) & extract<31:0>(v4013))
  t386 = extract<63:56>(v4099)
  t387 = extract<55:48>(v4099)
  t388 = extract<47:40>(v4099)
  t389 = extract<39:32>(v4099)
  t390 = extract<31:24>(v4087)
  t391 = extract<23:16>(v4087)
  t392 = extract<15:8>(v4087)
  t393 = extract<63:56>(v6652)
  t394 = extract<55:48>(v6652)
  t395 = extract<47:40>(v6652)
  t396 = extract<39:32>(v6652)
  t397 = extract<31:24>(v6652)
  t398 = extract<23:16>(v6652)
  t399 = extract<15:8>(v6652)
  t400 = extract<63:56>(v7605)
  t401 = extract<55:48>(v7605)
  t402 = extract<47:40>(v7605)
  t403 = extract<39:32>(v7605)
  t404 = extract<31:24>(v7605)
  t405 = extract<23:16>(v7605)
  t406 = extract<15:8>(v7605)
  t407 = extract<63:56>(v7972)
  t408 = extract<55:48>(v7972)
  t409 = extract<47:40>(v7972)
  t410 = extract<39:32>(v7972)
  t411 = extract<31:24>(v7972)
  t412 = extract<23:16>(v7972)
  t413 = extract<15:8>(v7972)
  t414 = extract<63:56>(v7754)
  t415 = extract<55:48>(v7754)
  t416 = extract<47:40>(v7754)
  t417 = extract<39:32>(v7754)
  t418 = extract<31:24>(v7754)
  t419 = extract<23:16>(v7754)
  t420 = extract<15:8>(v7754)
  t421 = (0x5e7a24 | extract<31:0>(v8189))
  t422 = (v8182 - v8175)
  t423 = ((0x5e7a24 + extract<31:0>(v8189)) + zext<?>(v8215))
  t424 = (v8182 - v8230)
  t425 = (v8221 - (v8205 + zext<?>(v8239)))
  t426 = (0xffffffff + zext<?>(v8544))
  t427 = (v8550 << 0xc)
  t428 = (extract<31:0>(v8721) | v8713)
  t429 = (extract<31:0>(v8806) + zext<?>(v8901))
  t430 = extract<63:56>(v9058)
  t431 = extract<55:48>(v9058)
  t432 = extract<47:40>(v9058)
  t433 = extract<39:32>(v9058)
  t434 = extract<31:24>(v9058)
  t435 = extract<23:16>(v9058)
  t436 = extract<15:8>(v9058)
  t437 = extract<63:56>(v9212)
  t438 = extract<55:48>(v9212)
  t439 = extract<47:40>(v9212)
  t440 = extract<39:32>(v9212)
  t441 = extract<31:24>(v9212)
  t442 = extract<23:16>(v9212)
  t443 = extract<15:8>(v9212)
  t444 = extract<63:56>(v9247)
  t445 = extract<55:48>(v9247)
  t446 = extract<47:40>(v9247)
  t447 = extract<39:32>(v9247)
  t448 = extract<31:24>(v9247)
  t449 = extract<23:16>(v9247)
  t450 = extract<15:8>(v9247)
  t451 = extract<63:56>(v9507)
  t452 = extract<55:48>(v9507)
  t453 = extract<47:40>(v9507)
  t454 = extract<39:32>(v9507)
  t455 = extract<31:24>(v9507)
  t456 = extract<23:16>(v9507)
  t457 = extract<15:8>(v9507)
  t458 = extract<63:56>(v9954)
  t459 = extract<55:48>(v9954)
  t460 = extract<47:40>(v9954)
  t461 = extract<39:32>(v9954)
  t462 = extract<31:24>(v9954)
  t463 = extract<23:16>(v9954)
  t464 = extract<15:8>(v9954)
  t465 = extract<63:56>(v9962)
  t466 = extract<55:48>(v9962)
  t467 = extract<47:40>(v9962)
  t468 = extract<39:32>(v9962)
  t469 = extract<31:24>(v9962)
  t470 = extract<23:16>(v9962)
  t471 = extract<15:8>(v9962)
  t472 = extract<63:56>(v9994)
  t473 = extract<55:48>(v9994)
  t474 = extract<47:40>(v9994)
  t475 = extract<39:32>(v9994)
  t476 = extract<31:24>(v9994)
  t477 = extract<23:16>(v9994)
  t478 = extract<15:8>(v9994)
  t479 = extract<63:56>(v9992)
  t480 = extract<55:48>(v9992)
  t481 = extract<47:40>(v9992)
  t482 = extract<39:32>(v9992)
  t483 = extract<31:24>(v9992)
  t484 = extract<23:16>(v9992)
  t485 = extract<15:8>(v9992)
  t486 = extract<7:0>(v10188)
  t487 = (0x2 * extract<7:0>(v10188))
  t488 = (0x3 * extract<7:0>(v10188))
  t489 = (0x4 * extract<7:0>(v10188))
  t490 = (0x5 * extract<7:0>(v10188))
  t491 = (0x6 * extract<7:0>(v10188))
  t492 = (0x7 * extract<7:0>(v10188))
  t493 = (0x8 * extract<7:0>(v10188))
  t494 = (0x9 * extract<7:0>(v10188))
  t495 = (0xa * extract<7:0>(v10188))
  t496 = (0xb * extract<7:0>(v10188))
  t497 = (0xc * extract<7:0>(v10188))
  t498 = (0xd * extract<7:0>(v10188))
  t499 = (0xe * extract<7:0>(v10188))
  t500 = (0xf * extract<7:0>(v10188))
  t501 = (0x10 * extract<7:0>(v10188))
  t502 = (0x11 * extract<7:0>(v10188))
  t503 = (0x12 * extract<7:0>(v10188))
  t504 = (0x13 * extract<7:0>(v10188))
  t505 = (0x14 * extract<7:0>(v10188))
  t506 = (0x15 * extract<7:0>(v10188))
  t507 = (0x16 * extract<7:0>(v10188))
  t508 = (0x17 * extract<7:0>(v10188))
  t509 = (0x18 * extract<7:0>(v10188))
  t510 = (0x19 * extract<7:0>(v10188))
  t511 = (0x1a * extract<7:0>(v10188))
  t512 = (0x1b * extract<7:0>(v10188))
  t513 = (0x1c * extract<7:0>(v10188))
  t514 = (0x1d * extract<7:0>(v10188))
  t515 = (0x1e * extract<7:0>(v10188))
  t516 = (0x1f * extract<7:0>(v10188))
  t517 = (0x20 * extract<7:0>(v10188))
  t518 = (0x21 * extract<7:0>(v10188))
  t519 = (0x22 * extract<7:0>(v10188))
  t520 = (0x23 * extract<7:0>(v10188))
  t521 = (0x24 * extract<7:0>(v10188))
  t522 = (0x25 * extract<7:0>(v10188))
  t523 = (0x26 * extract<7:0>(v10188))
  t524 = (0x27 * extract<7:0>(v10188))
  t525 = (0x28 * extract<7:0>(v10188))
  t526 = (0x29 * extract<7:0>(v10188))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e6472d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410efdeb: mov rbp, rsp
    rbp = v2770;

    // 0x1410efdf5: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1410efe04: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1410efe0c: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1410efe5a: imul r8, rcx
    r8 = v2890;

    // 0x1410efe79: mov rsi, rdi
    rsi = v2805;

    // 0x1410efe80: mov r9, rdi
    r9 = v2805;

    // 0x1410efe94: mov rcx, rsi
    rcx = v2957;

    // 0x1410efe9e: mov rbx, rdi
    rbx = v2964;

    // 0x1410efeac: mov rsi, r11
    rsi = v2990;

    // 0x1410efeba: mov r13, r9
    r13 = v2943;

    // 0x1410efec4: add rsi, r10
    rsi = v3003;

    // 0x1410efec7: mov r9, rsi
    r9 = v3020;

    // 0x1410efeca: add rsi, rbx
    rsi = v2983;

    // 0x1410efed7: mov r14, rsi
    r14 = v3030;

    // 0x1410efedd: mov rax, rsi
    rax = v3030;

    // 0x1410efee0: add rsi, rbx
    rsi = v3038;

    // 0x1410efee3: add r14, r14
    r14 = v3042;

    // 0x1410efee6: mov r15, rsi
    r15 = v3051;

    // 0x1410efee9: sub rsi, r14
    rsi = v3051;

    // 0x1410eff09: mov rbx, r15
    rbx = v3095;

    // 0x1410eff24: mov r13, r12
    r13 = v2673;

    // 0x1410eff2e: add r12, r15
    r12 = v3135;

    // 0x1410eff35: add rdi, r12
    rdi = v3145;

    // 0x1410eff3c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x1410eff52: add r15, r11
    r15 = v3168;

    // 0x1410eff55: add r15, rdi
    r15 = v3160;

    // 0x1410eff5c: mov rdi, rax
    rdi = v3086;

    // 0x1410effb5: mov r9, qword ptr [rbp - 8]
    r9 = v2913;

    // 0x1410effbd: add r8, rdx
    r8 = v3388;

    // 0x1410effc7: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1410effd2: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1410effda: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x1410effea: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x1410efff5: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1410f0003: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1410f0011: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x1410f001f: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x1410f002d: mov rcx, qword ptr [r13 + 0x100]
    rcx = v2055;

    // 0x1410f003b: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x1410f0049: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x1410f0054: mov r10, qword ptr [r13 + 0x158]
    r10 = v2059;

    // 0x1410f005b: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x1410f0081: mov r15, qword ptr [rbp - 0x60]
    r15 = v2807;

    // 0x1410f00aa: mov rdx, rsi
    rdx = v3636;

    // 0x1410f00b7: mov rax, rcx
    rax = v3617;

    // 0x1410f00c4: mov rcx, r10
    rcx = v3577;

    // 0x1410f00d1: and rcx, r11
    rcx = t1;

    // 0x1410f00d4: mov rsi, r14
    rsi = v3594;

    // 0x1410f00dd: mov rdi, r10
    rdi = v3577;

    // 0x1410f00e0: sub rdi, r14
    rdi = v3699;

    // 0x1410f00e3: mov r8, r10
    r8 = v3577;

    // 0x1410f00e6: shr r8, 0x27
    r8 = t2;

    // 0x1410f00ea: mov r10, r14
    r10 = v3594;

    // 0x1410f00f1: and rdi, r11
    rdi = t3;

    // 0x1410f00f7: adc r8d, 0
    r8 = t4;

    // 0x1410f00ff: adc r8d, -1
    r8 = t5;

    // 0x1410f0103: sub r8d, r10d
    r8 = t5;

    // 0x1410f0106: shl r8, 0x27
    r8 = t6;

    // 0x1410f010a: or r8, rdi
    r8 = t7;

    // 0x1410f0117: mov r10, r8
    r10 = v3783;

    // 0x1410f011a: xor r10, rdi
    r10 = t8;

    // 0x1410f011d: imul r10, rdi
    r10 = t9;

    // 0x1410f0121: mov rcx, r10
    rcx = v3801;

    // 0x1410f0124: shr rcx, 0x3c
    rcx = t10;

    // 0x1410f0128: mov rsi, r10
    rsi = v3801;

    // 0x1410f012b: shr rsi, 0x20
    rsi = t11;

    // 0x1410f012f: shr rsi, cl
    rsi = t12;

    // 0x1410f0132: xor rsi, r10
    rsi = t13;

    // 0x1410f0135: imul rsi, rdi
    rsi = t14;

    // 0x1410f0143: mov r10, r8
    r10 = v3783;

    // 0x1410f0146: xor r10, rdi
    r10 = t15;

    // 0x1410f0149: imul r10, rdi
    r10 = t16;

    // 0x1410f014d: mov rcx, r10
    rcx = v3852;

    // 0x1410f0150: shr rcx, 0x3c
    rcx = t17;

    // 0x1410f0154: mov r11, r10
    r11 = v3852;

    // 0x1410f0157: shr r11, 0x20
    r11 = t18;

    // 0x1410f015b: shr r11, cl
    r11 = t19;

    // 0x1410f015e: xor r11, r10
    r11 = t20;

    // 0x1410f0161: imul r11, rdi
    r11 = t21;

    // 0x1410f0165: xor rsi, r11
    rsi = t22;

    // 0x1410f0168: mov rbx, r11
    rbx = v3888;

    // 0x1410f0175: xor rdi, rsi
    rdi = t23;

    // 0x1410f0182: mov r10, r8
    r10 = v3783;

    // 0x1410f018c: xor r10, rsi
    r10 = t24;

    // 0x1410f018f: imul r10, rsi
    r10 = t25;

    // 0x1410f0193: mov rcx, r10
    rcx = v3932;

    // 0x1410f0196: shr rcx, 0x3c
    rcx = t26;

    // 0x1410f019a: mov r11, r10
    r11 = v3932;

    // 0x1410f019d: shr r11, 0x20
    r11 = t27;

    // 0x1410f01a1: shr r11, cl
    r11 = t28;

    // 0x1410f01a4: xor r11, r10
    r11 = t29;

    // 0x1410f01a7: imul r11, rsi
    r11 = t30;

    // 0x1410f01ab: xor r11, rbx
    r11 = t31;

    // 0x1410f01bc: xor rcx, r11
    rcx = t32;

    // 0x1410f01c1: or rcx, rdi
    rcx = t33;

    // 0x1410f01c4: sete sil
    rsi = t34;

    // 0x1410f01d2: mov r10, r8
    r10 = v3783;

    // 0x1410f01d5: xor r10, rdi
    r10 = t35;

    // 0x1410f01d8: imul r10, rdi
    r10 = t36;

    // 0x1410f01dc: mov rcx, r10
    rcx = v4026;

    // 0x1410f01df: shr rcx, 0x3c
    rcx = t37;

    // 0x1410f01e3: mov r11, r10
    r11 = v4026;

    // 0x1410f01e6: shr r11, 0x20
    r11 = t38;

    // 0x1410f01ea: shr r11, cl
    r11 = t39;

    // 0x1410f01ed: xor r11, r10
    r11 = t40;

    // 0x1410f01f0: imul r11, rdi
    r11 = t41;

    // 0x1410f01f4: xor r11, rbx
    r11 = t42;

    // 0x1410f0209: sete cl
    rcx = t43;

    // 0x1410f020c: and ecx, esi
    rcx = t44;

    // 0x1410f020e: imul rax, rcx
    rax = t45;

    // 0x1410f0212: mov r13, rcx
    r13 = v4088;

    // 0x1410f0215: add rax, rdx
    rax = t46;

    // 0x1410f023c: mov r10, r14
    r10 = v3594;

    // 0x1410f023f: xor r10, rdi
    r10 = v4128;

    // 0x1410f0246: mov rcx, r10
    rcx = v4139;

    // 0x1410f024d: mov rdx, r10
    rdx = v4139;

    // 0x1410f0270: mov rdi, r14
    rdi = v3594;

    // 0x1410f0273: xor rdi, rsi
    rdi = v4194;

    // 0x1410f027a: mov rcx, rdi
    rcx = v4205;

    // 0x1410f0281: mov rax, rdi
    rax = v4205;

    // 0x1410f0288: shr rax, cl
    rax = v4220;

    // 0x1410f029f: mov rdi, r14
    rdi = v3594;

    // 0x1410f02a2: xor rdi, rsi
    rdi = v4252;

    // 0x1410f02a9: mov rcx, rdi
    rcx = v4263;

    // 0x1410f02b0: mov r10, rdi
    r10 = v4263;

    // 0x1410f02eb: mov rdi, r14
    rdi = v3594;

    // 0x1410f02ee: xor rdi, rdx
    rdi = v4335;

    // 0x1410f02f5: mov rcx, rdi
    rcx = v4346;

    // 0x1410f02fc: mov r10, rdi
    r10 = v4346;

    // 0x1410f0327: mov r12, r15
    r12 = v3598;

    // 0x1410f0334: mov rax, r9
    rax = v4413;

    // 0x1410f0337: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3499;

    // 0x1410f0341: mov rcx, rax
    rcx = v4419;

    // 0x1410f0357: setne bl
    rbx = t47;

    // 0x1410f035a: mov rsi, r14
    rsi = v3594;

    // 0x1410f035d: mov r10, r14
    r10 = v3594;

    // 0x1410f0364: mov r11, r14
    r11 = v3594;

    // 0x1410f036f: mov rdi, rsi
    rdi = v4456;

    // 0x1410f03a4: mov r10, rdi
    r10 = v4484;

    // 0x1410f03d1: mov rsi, rdi
    rsi = v4645;

    // 0x1410f03d4: mov r14, rdi
    r14 = v4645;

    // 0x1410f03db: mov rdi, r15
    rdi = v4417;

    // 0x1410f03e8: mov r10, r11
    r10 = v4659;

    // 0x1410f03eb: mov r15, r11
    r15 = v4659;

    // 0x1410f03ee: sub r10, rsi
    r10 = v4667;

    // 0x1410f0404: mov rdx, rdi
    rdx = v4655;

    // 0x1410f041a: mov r11, qword ptr [rbp - 0x28]
    r11 = v2846;

    // 0x1410f041e: imul r10, r11
    r10 = v4687;

    // 0x1410f0422: imul rbx, r13
    rbx = t48;

    // 0x1410f0429: sub rcx, rsi
    rcx = v4742;

    // 0x1410f042c: add rcx, rbx
    rcx = t49;

    // 0x1410f0432: mov r9, rdi
    r9 = v4655;

    // 0x1410f0435: add r8, rsi
    r8 = v4766;

    // 0x1410f043b: mov r10, qword ptr [rbp - 8]
    r10 = v2913;

    // 0x1410f0443: add r8, rcx
    r8 = v4784;

    // 0x1410f0454: mov rbx, r12
    rbx = v4404;

    // 0x1410f046a: mov r12, r14
    r12 = v4649;

    // 0x1410f046d: mov rcx, r14
    rcx = v4649;

    // 0x1410f0474: sub r15, rcx
    r15 = v4669;

    // 0x1410f048a: mov r14, rbx
    r14 = v4819;

    // 0x1410f049d: imul r15, r11
    r15 = v4870;

    // 0x1410f04a1: mov rbx, r11
    rbx = v4732;

    // 0x1410f04a4: imul rdx, r13
    rdx = t50;

    // 0x1410f04af: sub rax, rcx
    rax = v4928;

    // 0x1410f04b2: add rax, rdx
    rax = t51;

    // 0x1410f04b5: mov rdx, rdi
    rdx = v4821;

    // 0x1410f04bb: mov rdi, r9
    rdi = v4774;

    // 0x1410f04be: add rdx, rcx
    rdx = v4954;

    // 0x1410f04c8: add rdx, rax
    rdx = v4972;

    // 0x1410f04dc: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x1410f04e3: mov rcx, rax
    rcx = v5012;

    // 0x1410f04f3: mov r11, rax
    r11 = v5012;

    // 0x1410f0506: mov rdx, r12
    rdx = v4846;

    // 0x1410f051d: sub rsi, rdx
    rsi = v5069;

    // 0x1410f054a: imul rsi, r13
    rsi = t52;

    // 0x1410f054e: sub rax, rdx
    rax = v5046;

    // 0x1410f0551: add rax, rsi
    rax = t53;

    // 0x1410f0557: add r15, rdx
    r15 = v5142;

    // 0x1410f055a: imul r8, rbx
    r8 = v5087;

    // 0x1410f055e: sub rax, r8
    rax = t54;

    // 0x1410f0568: add r15, rax
    r15 = v5170;

    // 0x1410f0599: imul rdx, rbx
    rdx = v5229;

    // 0x1410f059d: mov r15, rbx
    r15 = v4911;

    // 0x1410f05ad: mov r13, r14
    r13 = v4887;

    // 0x1410f05d6: mov r9, rdx
    r9 = v5298;

    // 0x1410f05e3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3460;

    // 0x1410f05e7: mov r8, rdi
    r8 = v5310;

    // 0x1410f05f1: mov rcx, r8
    rcx = v5321;

    // 0x1410f05f8: mov rdx, r8
    rdx = v5321;

    // 0x1410f05ff: shr rdx, cl
    rdx = v5336;

    // 0x1410f0606: add r9, rax
    r9 = v5306;

    // 0x1410f0621: mov r8, rdi
    r8 = v5310;

    // 0x1410f0624: mov rbx, rdi
    rbx = v5310;

    // 0x1410f062e: mov rcx, r8
    rcx = v5397;

    // 0x1410f0635: mov rax, r8
    rax = v5397;

    // 0x1410f0653: mov r8, rdi
    r8 = v5310;

    // 0x1410f065d: mov rcx, r8
    rcx = v5455;

    // 0x1410f0664: mov r9, r8
    r9 = v5455;

    // 0x1410f069c: mov rdi, r12
    rdi = v4846;

    // 0x1410f06a6: mov r8, r12
    r8 = v4846;

    // 0x1410f06c6: mov r9, rbx
    r9 = v5388;

    // 0x1410f06d0: mov rcx, r9
    rcx = v5579;

    // 0x1410f06d7: mov r10, r9
    r10 = v5579;

    // 0x1410f06fe: mov r8, rsi
    r8 = v5643;

    // 0x1410f070b: mov r9, rbx
    r9 = v5388;

    // 0x1410f0715: mov rcx, r9
    rcx = v5658;

    // 0x1410f071c: mov r10, r9
    r10 = v5658;

    // 0x1410f0729: mov r11, r8
    r11 = v5687;

    // 0x1410f0744: mov rsi, rbx
    rsi = v5388;

    // 0x1410f074e: mov rcx, rsi
    rcx = v5729;

    // 0x1410f0755: mov r9, rsi
    r9 = v5729;

    // 0x1410f0762: mov r14, r10
    r14 = v5758;

    // 0x1410f077d: mov rsi, rbx
    rsi = v5388;

    // 0x1410f0787: mov rcx, rsi
    rcx = v5800;

    // 0x1410f078e: mov rax, rsi
    rax = v5800;

    // 0x1410f07b9: mov r10, rbx
    r10 = v5388;

    // 0x1410f07c3: mov rcx, r10
    rcx = v5867;

    // 0x1410f07ca: mov r9, r10
    r9 = v5867;

    // 0x1410f07e8: mov r10, rbx
    r10 = v5388;

    // 0x1410f07eb: mov r12, rbx
    r12 = v5388;

    // 0x1410f07f5: mov rcx, r10
    rcx = v5927;

    // 0x1410f07fc: mov rbx, r10
    rbx = v5927;

    // 0x1410f0852: add rdi, r10
    rdi = v6011;

    // 0x1410f0863: mov r11, r13
    r11 = v5252;

    // 0x1410f0866: mov r8, r15
    r8 = v5241;

    // 0x1410f0873: sub r10, rdi
    r10 = v6005;

    // 0x1410f0880: add rbx, r10
    rbx = v6074;

    // 0x1410f0883: imul rbx, rsi
    rbx = v6076;

    // 0x1410f0890: mov rdi, rsi
    rdi = v6102;

    // 0x1410f089d: mov rsi, r12
    rsi = v5918;

    // 0x1410f08a7: mov rcx, rsi
    rcx = v6117;

    // 0x1410f08ae: mov r9, rsi
    r9 = v6117;

    // 0x1410f08d0: lea rax, [r10 + r9]
    rax = v6175;

    // 0x1410f08e8: lea rcx, [rbx + r8]
    rcx = v6084;

    // 0x1410f08f3: mov rax, r10
    rax = v6066;

    // 0x1410f0910: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3486;

    // 0x1410f0917: mov rax, rdx
    rax = v6252;

    // 0x1410f091a: xor rax, r9
    rax = t55;

    // 0x1410f091d: imul rax, r9
    rax = t56;

    // 0x1410f0921: mov rcx, rax
    rcx = v6263;

    // 0x1410f0924: shr rcx, 0x3c
    rcx = t57;

    // 0x1410f0928: mov r14, rax
    r14 = v6263;

    // 0x1410f092b: shr r14, 0x20
    r14 = t58;

    // 0x1410f092f: shr r14, cl
    r14 = t59;

    // 0x1410f0932: xor r14, rax
    r14 = t60;

    // 0x1410f093f: mov rax, rdx
    rax = v6252;

    // 0x1410f0942: mov rdi, rdx
    rdi = v6252;

    // 0x1410f0945: xor rax, rsi
    rax = t61;

    // 0x1410f0948: imul rax, rsi
    rax = t62;

    // 0x1410f094c: mov rcx, rax
    rcx = v6312;

    // 0x1410f094f: shr rcx, 0x3c
    rcx = t63;

    // 0x1410f0953: mov rdx, rax
    rdx = v6312;

    // 0x1410f0956: shr rdx, 0x20
    rdx = t64;

    // 0x1410f095a: shr rdx, cl
    rdx = t65;

    // 0x1410f095d: imul r14, r9
    r14 = t66;

    // 0x1410f0961: xor rdx, rax
    rdx = t67;

    // 0x1410f0964: imul rdx, rsi
    rdx = t68;

    // 0x1410f0968: xor r14, rdx
    r14 = t69;

    // 0x1410f0975: mov rsi, rdi
    rsi = v6303;

    // 0x1410f0978: xor rsi, rax
    rsi = t70;

    // 0x1410f097b: imul rsi, rax
    rsi = t71;

    // 0x1410f097f: mov rcx, rsi
    rcx = v6374;

    // 0x1410f0982: shr rcx, 0x3c
    rcx = t72;

    // 0x1410f0986: mov r9, rsi
    r9 = v6374;

    // 0x1410f0989: shr r9, 0x20
    r9 = t73;

    // 0x1410f098d: shr r9, cl
    r9 = t74;

    // 0x1410f099a: xor rcx, r14
    rcx = t75;

    // 0x1410f099d: xor r9, rsi
    r9 = t76;

    // 0x1410f09a0: imul r9, rax
    r9 = t77;

    // 0x1410f09a4: xor r9, rdx
    r9 = t78;

    // 0x1410f09b1: xor r14, r9
    r14 = t79;

    // 0x1410f09b4: or r14, rcx
    r14 = t80;

    // 0x1410f09c1: mov rsi, rdi
    rsi = v6303;

    // 0x1410f09c4: mov r15, rdi
    r15 = v6303;

    // 0x1410f09c7: xor rsi, rax
    rsi = t81;

    // 0x1410f09ca: imul rsi, rax
    rsi = t82;

    // 0x1410f09ce: mov rcx, rsi
    rcx = v6459;

    // 0x1410f09d1: shr rcx, 0x3c
    rcx = t83;

    // 0x1410f09d5: mov r9, rsi
    r9 = v6459;

    // 0x1410f09d8: shr r9, 0x20
    r9 = t84;

    // 0x1410f09dc: shr r9, cl
    r9 = t85;

    // 0x1410f09df: xor r9, rsi
    r9 = t86;

    // 0x1410f09e2: imul r9, rax
    r9 = t87;

    // 0x1410f09e6: xor r9, rdx
    r9 = t88;

    // 0x1410f09f3: xor rax, r9
    rax = t89;

    // 0x1410f09f6: mov rdi, qword ptr [rbp - 8]
    rdi = v2913;

    // 0x1410f0a0f: or rax, r14
    rax = t90;

    // 0x1410f0a1c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4798;

    // 0x1410f0a20: mov r12, qword ptr [rax + rsi]
    r12 = v4120;

    // 0x1410f0a2e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4984;

    // 0x1410f0a32: mov rax, qword ptr [rax + rsi]
    rax = v4120;

    // 0x1410f0a3d: sete cl
    rcx = t91;

    // 0x1410f0a40: mov r9, rcx
    r9 = v6580;

    // 0x1410f0a4d: mov rsi, r15
    rsi = v6450;

    // 0x1410f0a50: xor rsi, rax
    rsi = t92;

    // 0x1410f0a53: imul rsi, rax
    rsi = t93;

    // 0x1410f0a57: mov rcx, rsi
    rcx = v6595;

    // 0x1410f0a5a: shr rcx, 0x3c
    rcx = t94;

    // 0x1410f0a5e: mov r14, rsi
    r14 = v6595;

    // 0x1410f0a61: shr r14, 0x20
    r14 = t95;

    // 0x1410f0a65: shr r14, cl
    r14 = t96;

    // 0x1410f0a72: mov r15, qword ptr [rbp - 0x68]
    r15 = v5182;

    // 0x1410f0a76: mov r11, qword ptr [rbp - 0x108]
    r11 = v5354;

    // 0x1410f0a81: xor r14, rsi
    r14 = t97;

    // 0x1410f0a84: imul r14, rax
    r14 = t98;

    // 0x1410f0a88: xor r14, rdx
    r14 = t99;

    // 0x1410f0a8f: lea rcx, [r10 + r14]
    rcx = v6652;

    // 0x1410f0a93: sub rcx, rbx
    rcx = t100;

    // 0x1410f0a96: sub rcx, r8
    rcx = v6672;

    // 0x1410f0a99: sub rcx, r13
    rcx = v6680;

    // 0x1410f0aa6: add rax, rcx
    rax = t101;

    // 0x1410f0aba: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3783;

    // 0x1410f0ac1: xor rsi, rdx
    rsi = t102;

    // 0x1410f0ac4: imul rsi, rdx
    rsi = t103;

    // 0x1410f0ac8: mov rcx, rsi
    rcx = v6735;

    // 0x1410f0acb: shr rcx, 0x3c
    rcx = t104;

    // 0x1410f0acf: mov r14, rsi
    r14 = v6735;

    // 0x1410f0ad2: shr r14, 0x20
    r14 = t105;

    // 0x1410f0ad6: shr r14, cl
    r14 = t106;

    // 0x1410f0ad9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4099;

    // 0x1410f0ae3: xor r14, rsi
    r14 = t107;

    // 0x1410f0ae6: imul r14, rdx
    r14 = t108;

    // 0x1410f0aea: xor r14, qword ptr [rbp - 0x58]
    r14 = t109;

    // 0x1410f0aee: add r14, r10
    r14 = v6795;

    // 0x1410f0af1: sub r14, rbx
    r14 = t110;

    // 0x1410f0af4: sub r14, r8
    r14 = v6810;

    // 0x1410f0afb: sub r14, r13
    r14 = v6818;

    // 0x1410f0afe: sub r14, rax
    r14 = v6830;

    // 0x1410f0b0b: add rdx, r14
    rdx = t111;

    // 0x1410f0b0e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5537;

    // 0x1410f0b15: add rsi, qword ptr [rbp - 0xe0]
    rsi = v3421;

    // 0x1410f0b1c: add rsi, qword ptr [rbp - 0x100]
    rsi = v6858;

    // 0x1410f0b2a: add rsi, r13
    rsi = v6874;

    // 0x1410f0b2d: add rsi, rax
    rsi = v6882;

    // 0x1410f0b41: mov r14, qword ptr [rbp - 0x60]
    r14 = v2807;

    // 0x1410f0b4e: mov r10, r12
    r10 = v6561;

    // 0x1410f0b54: add rax, rdx
    rax = v6900;

    // 0x1410f0b5b: mov r11, qword ptr [rbp - 0x30]
    r11 = v2805;

    // 0x1410f0b5f: mov rcx, r11
    rcx = v6959;

    // 0x1410f0b70: mov rax, rcx
    rax = v6963;

    // 0x1410f0b76: mov rsi, rax
    rsi = v6974;

    // 0x1410f0b81: mov r9, qword ptr [rbp - 0x20]
    r9 = v3434;

    // 0x1410f0b85: sub r9, r10
    r9 = t112;

    // 0x1410f0b88: mov r15, qword ptr [rbp - 0x90]
    r15 = v4846;

    // 0x1410f0b8f: mov rcx, r15
    rcx = v7003;

    // 0x1410f0b92: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5687;

    // 0x1410f0b99: or rcx, r13
    rcx = v7007;

    // 0x1410f0bae: mov rax, r11
    rax = v6959;

    // 0x1410f0bc1: add rax, rsi
    rax = v6979;

    // 0x1410f0bd0: lea rdi, [rax + rsi]
    rdi = v7065;

    // 0x1410f0be1: add rsi, rsi
    rsi = v7071;

    // 0x1410f0be4: mov r11, rdi
    r11 = v7067;

    // 0x1410f0be7: sub rdi, rsi
    rdi = v7067;

    // 0x1410f0bea: mov rsi, rax
    rsi = v7049;

    // 0x1410f0c34: add r10, rcx
    r10 = v6933;

    // 0x1410f0c37: mov r8, rdi
    r8 = v7158;

    // 0x1410f0c40: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6048;

    // 0x1410f0c47: imul r8, rbx
    r8 = v7250;

    // 0x1410f0c4b: add rcx, r8
    rcx = v7260;

    // 0x1410f0c4e: sub r9, rcx
    r9 = t113;

    // 0x1410f0c51: mov rax, qword ptr [rbp - 0x80]
    rax = v3260;

    // 0x1410f0c59: add rax, qword ptr [rbp - 0x40]
    rax = v3086;

    // 0x1410f0c5d: mov rcx, rax
    rcx = v7289;

    // 0x1410f0c71: mov rsi, r14
    rsi = v6912;

    // 0x1410f0c7c: mov rdx, r12
    rdx = v6561;

    // 0x1410f0c8e: mov rcx, r9
    rcx = v7272;

    // 0x1410f0c91: mov r10, qword ptr [rbp - 0x28]
    r10 = v6146;

    // 0x1410f0c99: sub rax, rcx
    rax = v7341;

    // 0x1410f0c9c: sub rdx, rcx
    rdx = v7357;

    // 0x1410f0c9f: add r8, rcx
    r8 = v7365;

    // 0x1410f0ca2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6526;

    // 0x1410f0cad: sub rdx, rax
    rdx = v7389;

    // 0x1410f0cb0: add r8, rax
    r8 = v7397;

    // 0x1410f0cb3: mov r14, qword ptr [rbp - 0x18]
    r14 = v6766;

    // 0x1410f0cb7: or r14, qword ptr [rbp - 0x50]
    r14 = v6706;

    // 0x1410f0cbf: mov r11, r14
    r11 = v7429;

    // 0x1410f0cc2: add r8, rdx
    r8 = v7419;

    // 0x1410f0cdf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3564;

    // 0x1410f0ce3: mov r14, qword ptr [rbp - 0x38]
    r14 = v3447;

    // 0x1410f0ce7: sub r14, rdx
    r14 = t114;

    // 0x1410f0cea: mov rax, qword ptr [rbp - 8]
    rax = v7009;

    // 0x1410f0cf2: xor rcx, qword ptr [rbp - 0xd8]
    rcx = t115;

    // 0x1410f0cf9: sub rcx, rdx
    rcx = t116;

    // 0x1410f0cfc: sub rcx, rax
    rcx = v7494;

    // 0x1410f0cff: mov rsi, rbx
    rsi = v7258;

    // 0x1410f0d02: imul rcx, rbx
    rcx = v7502;

    // 0x1410f0d06: add rcx, rax
    rcx = v7512;

    // 0x1410f0d09: add rdx, rcx
    rdx = t117;

    // 0x1410f0d0c: mov rax, r10
    rax = v7375;

    // 0x1410f0d0f: or r10, r9
    r10 = v7405;

    // 0x1410f0d16: mov rbx, r14
    rbx = v7473;

    // 0x1410f0d19: sub rbx, rcx
    rbx = t118;

    // 0x1410f0d20: add rdx, rbx
    rdx = v7524;

    // 0x1410f0d23: add rbx, rcx
    rbx = v7516;

    // 0x1410f0d26: neg rbx
    rbx = t119;

    // 0x1410f0d31: add rbx, rdx
    rbx = v7566;

    // 0x1410f0d38: mov r14, qword ptr [rbp - 0x10]
    r14 = v3460;

    // 0x1410f0d3c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4456;

    // 0x1410f0d40: sub r14, rcx
    r14 = v7624;

    // 0x1410f0d43: or rsi, r13
    rsi = v7510;

    // 0x1410f0d4a: or rsi, r9
    rsi = v7636;

    // 0x1410f0d4d: or rsi, rax
    rsi = v7654;

    // 0x1410f0d54: or r11, rsi
    r11 = v7661;

    // 0x1410f0d57: imul r14, r11
    r14 = v7628;

    // 0x1410f0d5b: add r14, rcx
    r14 = v7686;

    // 0x1410f0d7b: imul rax, r11
    rax = v7738;

    // 0x1410f0d8c: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v3486;

    // 0x1410f0d94: mov rdx, r12
    rdx = v6561;

    // 0x1410f0e0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3139;

    // 0x1410f0e16: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6940;

    // 0x1410f0e21: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7605;

    // 0x1410f0e50: or r8, rax
    r8 = v8017;

    // 0x1410f0e53: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7181;

    // 0x1410f0e5e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3512;

    // 0x1410f0e65: sub rdi, r8
    rdi = t120;

    // 0x1410f0e68: mov rax, qword ptr [rbp - 8]
    rax = v7009;

    // 0x1410f0e70: mov r10, qword ptr [rbp - 0x60]
    r10 = v2807;

    // 0x1410f0e80: add r8, rax
    r8 = v8041;

    // 0x1410f0e86: imul rdx, qword ptr [rbp - 0x88]
    rdx = v8114;

    // 0x1410f0e8e: add rax, rdx
    rax = v8122;

    // 0x1410f0e91: mov r11, rdx
    r11 = v8122;

    // 0x1410f0e94: sub rdi, rax
    rdi = t121;

    // 0x1410f0e97: mov rcx, r12
    rcx = v6561;

    // 0x1410f0e9a: mov r9, qword ptr [rbp - 0x138]
    r9 = v3473;

    // 0x1410f0ea1: or rcx, r9
    rcx = t122;

    // 0x1410f0ea4: lea rax, [r12 + r9]
    rax = t123;

    // 0x1410f0ea8: mov rdx, rax
    rdx = v8155;

    // 0x1410f0eab: sub rax, rcx
    rax = t124;

    // 0x1410f0eb3: mov rcx, r9
    rcx = v8146;

    // 0x1410f0ec0: and rcx, rbx
    rcx = t125;

    // 0x1410f0ec3: and rdx, rbx
    rdx = t126;

    // 0x1410f0ec6: shr r9, 0x27
    r9 = t127;

    // 0x1410f0ed1: or esi, r9d
    rsi = t128;

    // 0x1410f0ed7: adc r12d, r9d
    r12 = t129;

    // 0x1410f0eda: and rax, rbx
    rax = t130;

    // 0x1410f0ee0: sbb r12d, esi
    r12 = t131;

    // 0x1410f0ee3: shl r12, 0x27
    r12 = t132;

    // 0x1410f0ee7: sub rax, r8
    rax = t133;

    // 0x1410f0eea: add rax, r12
    rax = t134;

    // 0x1410f0eed: sub rax, r11
    rax = t135;

    // 0x1410f0ef3: sub rax, rdi
    rax = v8277;

    // 0x1410f0ef6: add r11, rdi
    r11 = v8285;

    // 0x1410f0efe: add r11, rax
    r11 = v8301;

    // 0x1410f0f23: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x1410f0f27: add rax, r14
    rax = v8354;

    // 0x1410f0f2a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7661;

    // 0x1410f0f2e: or rcx, qword ptr [rbp - 0x90]
    rcx = v8372;

    // 0x1410f0f35: imul rcx, rax
    rcx = v8364;

    // 0x1410f0f47: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3783;

    // 0x1410f0f4e: mov rsi, r8
    rsi = v8398;

    // 0x1410f0f51: xor rsi, rax
    rsi = t136;

    // 0x1410f0f54: imul rsi, rax
    rsi = t137;

    // 0x1410f0f58: mov rcx, rsi
    rcx = v8409;

    // 0x1410f0f5b: shr rcx, 0x3c
    rcx = t138;

    // 0x1410f0f5f: mov rdx, rsi
    rdx = v8409;

    // 0x1410f0f62: shr rdx, 0x20
    rdx = t139;

    // 0x1410f0f66: shr rdx, cl
    rdx = t140;

    // 0x1410f0f69: xor rdx, rsi
    rdx = t141;

    // 0x1410f0f76: xor r8, rsi
    r8 = t142;

    // 0x1410f0f79: imul r8, rsi
    r8 = t143;

    // 0x1410f0f7d: mov rcx, r8
    rcx = v8454;

    // 0x1410f0f80: shr rcx, 0x3c
    rcx = t144;

    // 0x1410f0f84: mov rdi, r8
    rdi = v8454;

    // 0x1410f0f87: shr rdi, 0x20
    rdi = t145;

    // 0x1410f0f8b: shr rdi, cl
    rdi = t146;

    // 0x1410f0f8e: imul rdx, rax
    rdx = t147;

    // 0x1410f0f92: xor rdi, r8
    rdi = t148;

    // 0x1410f0f95: imul rdi, rsi
    rdi = t149;

    // 0x1410f0f99: xor rdi, rdx
    rdi = t150;

    // 0x1410f0fa6: xor rax, rdi
    rax = t151;

    // 0x1410f0fb3: add rbx, rax
    rbx = t152;

    // 0x1410f0fc0: xor rax, rdi
    rax = t153;

    // 0x1410f0fd0: add r15, rax
    r15 = t154;

    // 0x1410f0fd3: adc r9d, -1
    r9 = t155;

    // 0x1410f0fd7: mov r10, r15
    r10 = v8542;

    // 0x1410f0fdf: and r10, rdx
    r10 = t156;

    // 0x1410f0fe2: mov rax, r15
    rax = v8542;

    // 0x1410f0fe5: shr rax, 0x1a
    rax = t157;

    // 0x1410f0fe9: and rax, rdx
    rax = t158;

    // 0x1410f0fec: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3177;

    // 0x1410f0ffe: mov r13, r10
    r13 = v8563;

    // 0x1410f1001: mov r8, qword ptr [rbp - 0x148]
    r8 = v2943;

    // 0x1410f100c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2957;

    // 0x1410f101e: mov rsi, rax
    rsi = v8621;

    // 0x1410f1025: add rsi, r10
    rsi = v8607;

    // 0x1410f1028: mov r12, r13
    r12 = v8613;

    // 0x1410f102f: add r12, rsi
    r12 = v8634;

    // 0x1410f1046: lea rdx, [r12 + rbx]
    rdx = v8516;

    // 0x1410f104d: add r12, r12
    r12 = v8688;

    // 0x1410f1050: mov r11, rdx
    r11 = v8686;

    // 0x1410f1053: sub rdx, r12
    rdx = v8686;

    // 0x1410f1056: shl r9d, 0xc
    r9 = t159;

    // 0x1410f105a: shr r15, 0x34
    r15 = t160;

    // 0x1410f105e: or r15d, r9d
    r15 = t161;

    // 0x1410f1086: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8651;

    // 0x1410f108d: and r11, r13
    r11 = t162;

    // 0x1410f1090: mov r15, rbx
    r15 = v8516;

    // 0x1410f1093: shr r15, 0x27
    r15 = t163;

    // 0x1410f1097: mov r9, rcx
    r9 = v8668;

    // 0x1410f10bc: shr rbx, 0x26
    rbx = t164;

    // 0x1410f10c8: adc r9d, r15d
    r9 = t165;

    // 0x1410f10cb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3139;

    // 0x1410f10d2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8313;

    // 0x1410f10dd: add r9d, eax
    r9 = t165;

    // 0x1410f10e0: and rdx, r13
    rdx = t166;

    // 0x1410f10e6: sbb r9d, ecx
    r9 = t165;

    // 0x1410f10e9: mov rax, qword ptr [rbp - 0x10]
    rax = v8381;

    // 0x1410f10f0: add r14, rdx
    r14 = v8939;

    // 0x1410f10f3: shl r9, 0x27
    r9 = t167;

    // 0x1410f10f7: add r14, r9
    r14 = t168;

    // 0x1410f10fe: mov rcx, rax
    rcx = v8995;

    // 0x1410f110e: mov r11, qword ptr [rbp - 0x40]
    r11 = v7440;

    // 0x1410f1116: add rax, r14
    rax = v9017;

    // 0x1410f1119: mov r13, rsi
    r13 = v8916;

    // 0x1410f112d: imul rax, qword ptr [rbp - 0x68]
    rax = v9042;

    // 0x1410f113f: imul rcx, qword ptr [rbp - 0x150]
    rcx = v3525;

    // 0x1410f115c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3538;

    // 0x1410f1163: imul rdx, r8
    rdx = t169;

    // 0x1410f1167: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7636;

    // 0x1410f116b: or rdi, qword ptr [rbp - 0x28]
    rdi = v9083;

    // 0x1410f116f: mov r10, qword ptr [rbp - 0x78]
    r10 = v7707;

    // 0x1410f1176: imul rdi, r8
    rdi = v9077;

    // 0x1410f1184: mov rax, rdi
    rax = v9101;

    // 0x1410f1187: mov r9, rdi
    r9 = v9101;

    // 0x1410f118a: imul rax, rsi
    rax = t170;

    // 0x1410f118e: add rax, rdx
    rax = t171;

    // 0x1410f1195: imul rdx, r8
    rdx = t172;

    // 0x1410f11a3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2807;

    // 0x1410f11aa: add rdi, rdx
    rdi = t173;

    // 0x1410f11ad: imul r9, rcx
    r9 = t174;

    // 0x1410f11bb: add rcx, rdi
    rcx = t175;

    // 0x1410f11be: mov rdx, r8
    rdx = v9077;

    // 0x1410f11c1: imul rdx, rsi
    rdx = t176;

    // 0x1410f11c5: add rcx, r9
    rcx = t177;

    // 0x1410f11c8: add rdx, r9
    rdx = t178;

    // 0x1410f11cb: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6526;

    // 0x1410f11d6: add rax, rcx
    rax = v9115;

    // 0x1410f11d9: sub rdx, rcx
    rdx = v9176;

    // 0x1410f11dc: mov r14, r11
    r14 = v9015;

    // 0x1410f11e3: add rdx, rax
    rdx = v9190;

    // 0x1410f11ed: mov rax, qword ptr [rbp - 0x168]
    rax = v3551;

    // 0x1410f11f4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3617;

    // 0x1410f11fb: sub rcx, rax
    rcx = t179;

    // 0x1410f1202: add rcx, rax
    rcx = v9231;

    // 0x1410f121a: mov r8, qword ptr [rbp - 0x158]
    r8 = v3577;

    // 0x1410f1221: imul rsi, r8
    rsi = t180;

    // 0x1410f1225: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5687;

    // 0x1410f122c: mov rdi, r10
    rdi = v9092;

    // 0x1410f122f: or rdi, r9
    rdi = v9278;

    // 0x1410f1232: imul rdi, r8
    rdi = v9270;

    // 0x1410f1240: mov rax, rdi
    rax = v9287;

    // 0x1410f1243: mov r12, rdi
    r12 = v9287;

    // 0x1410f1246: imul rax, rcx
    rax = t181;

    // 0x1410f124a: add rax, rsi
    rax = t182;

    // 0x1410f125a: imul r12, rdx
    r12 = t183;

    // 0x1410f1276: imul rdx, r8
    rdx = t184;

    // 0x1410f127a: add rdx, rsi
    rdx = t185;

    // 0x1410f127d: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3579;

    // 0x1410f1284: mov r11, qword ptr [rbp - 0x118]
    r11 = v6567;

    // 0x1410f128b: sub rdi, r11
    rdi = t186;

    // 0x1410f128e: mov r10, qword ptr [rbp - 8]
    r10 = v7009;

    // 0x1410f1299: sub rsi, r10
    rsi = v9372;

    // 0x1410f129c: mov rbx, r10
    rbx = v9368;

    // 0x1410f129f: mov r10, qword ptr [rbp - 0x88]
    r10 = v6048;

    // 0x1410f12a6: imul rsi, r10
    rsi = v9380;

    // 0x1410f12aa: add rsi, rbx
    rsi = v9392;

    // 0x1410f12b0: sub rdi, rsi
    rdi = t187;

    // 0x1410f12b3: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7534;

    // 0x1410f12bb: add r11, rdi
    r11 = v9404;

    // 0x1410f12be: add rdi, rsi
    rdi = v9396;

    // 0x1410f12c8: mov rsi, r14
    rsi = v9206;

    // 0x1410f12cb: or rsi, rbx
    rsi = v9420;

    // 0x1410f12ce: imul r8, rcx
    r8 = t188;

    // 0x1410f12d2: add rdx, r12
    rdx = t189;

    // 0x1410f12d5: add r8, r12
    r8 = t190;

    // 0x1410f12d8: imul rdx, r10
    rdx = v9467;

    // 0x1410f12dc: add rax, rdx
    rax = t191;

    // 0x1410f12df: sub r8, rdx
    r8 = t192;

    // 0x1410f12e6: add r8, rax
    r8 = v9487;

    // 0x1410f12f0: add rdi, r11
    rdi = v9426;

    // 0x1410f130b: mov rsi, r9
    rsi = v9276;

    // 0x1410f1312: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6175;

    // 0x1410f1319: sub rdx, rax
    rdx = v9561;

    // 0x1410f1329: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6146;

    // 0x1410f1331: add rcx, rax
    rcx = v9557;

    // 0x1410f133e: sub rax, rcx
    rax = v9595;

    // 0x1410f1345: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6652;

    // 0x1410f1349: sub rdx, rcx
    rdx = v9609;

    // 0x1410f134c: sub rdx, rax
    rdx = v9611;

    // 0x1410f134f: mov rdi, rdx
    rdi = v9619;

    // 0x1410f135c: add rdx, rdi
    rdx = t193;

    // 0x1410f135f: add rcx, qword ptr [rbp - 0xe0]
    rcx = v3421;

    // 0x1410f1366: add rcx, rax
    rcx = v9639;

    // 0x1410f1376: mov r9, qword ptr [rbp - 0x50]
    r9 = v6706;

    // 0x1410f137e: add rax, rdx
    rax = v9657;

    // 0x1410f139a: mov rax, qword ptr [rbp - 0x90]
    rax = v4846;

    // 0x1410f13af: add rcx, r8
    rcx = v9708;

    // 0x1410f13b6: sub r8, rcx
    r8 = v9704;

    // 0x1410f13c3: add rdx, r8
    rdx = v9730;

    // 0x1410f13c6: imul rdx, r10
    rdx = v9732;

    // 0x1410f13e2: sub r8, rsi
    r8 = v9750;

    // 0x1410f13e5: mov r10, rsi
    r10 = v9766;

    // 0x1410f13f9: sub r8, rsi
    r8 = v9770;

    // 0x1410f140d: sub r8, rdi
    r8 = v9794;

    // 0x1410f1410: mov r9, r8
    r9 = v9816;

    // 0x1410f1425: add rax, qword ptr [rbp - 0xd0]
    rax = v3499;

    // 0x1410f142c: add rax, rcx
    rax = v9840;

    // 0x1410f1432: add rax, r10
    rax = v9856;

    // 0x1410f1435: add rax, rsi
    rax = v9864;

    // 0x1410f1438: add rax, rdi
    rax = v9872;

    // 0x1410f143b: add rax, r8
    rax = v9880;

    // 0x1410f144f: mov r12, r13
    r12 = v9029;

    // 0x1410f1459: pop rbp
    rbp = v2057;

    // 0x1403df09f: mov rsp, r12
    rsp = v9914;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7442;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7972;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7690;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7754;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8918;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9021;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9058;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9212;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9247;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9507;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9526;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002553f: mov rsi, rdx
    rsi = v9998;

    // 0x140025542: mov rax, rcx
    rax = v9942;

    // 0x140025545: movabs rdx, 0xff51afd7ed558ccd
    rdx = 0xff51afd7ed558ccd;

    // 0x14002554f: mov r10, r8
    r10 = v9948;

    // 0x140025552: imul r10, rdx
    r10 = t194;

    // 0x140025556: mov rbx, r10
    rbx = v10084;

    // 0x140025559: shr rbx, 0x20
    rbx = t195;

    // 0x14002555d: mov rcx, r10
    rcx = v10084;

    // 0x140025560: shr rcx, 0x3c
    rcx = t196;

    // 0x140025564: shr rbx, cl
    rbx = t197;

    // 0x140025571: xor rbx, r10
    rbx = t198;

    // 0x140025574: imul rbx, rdx
    rbx = t199;

    // 0x140025578: xor rbx, r8
    rbx = t200;

    // 0x14002557f: or r9, rax
    r9 = 0x8c9efab386cae5b3;

    // 0x140025585: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025598: imul rax, rbx
    rax = t201;

    // 0x1400255a6: xor rdi, r8
    rdi = t202;

    // 0x1400255a9: xor rdi, rax
    rdi = t203;

    // 0x1400255ac: imul rbx, rcx
    rbx = t204;

    // 0x1400255b7: sub rax, rbx
    rax = t205;

    // 0x1400255ba: mov rcx, rdi
    rcx = v10175;

    // 0x1400255bd: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x14040cccf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e6473e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e6474f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410efdea: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410efdfd: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1410efe2d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc6d2ceabeca4370;

    // 0x1410efe30: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x8c;
    *(uint8_t*)0x7fff001fedd6 = 0x76;
    *(uint8_t*)0x7fff001fedd5 = 0x75;
    *(uint8_t*)0x7fff001fedd4 = 0xe4;
    *(uint8_t*)0x7fff001fedd3 = 0x6;
    *(uint8_t*)0x7fff001fedd2 = 0x57;
    *(uint8_t*)0x7fff001fedd1 = 0x8c;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1410efe37: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x1410efe3e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2859;

    // 0x1410efe6a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xe32bad17157e85e8;

    // 0x1410efe70: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2913;

    // 0x1410efe7c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1410efe97: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2957;

    // 0x1410efebd: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2943;

    // 0x1410eff16: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eff44: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3177;

    // 0x1410eff58: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3086;

    // 0x1410eff65: cmp r10, r9
    *(bytes<0>*)<sym> = v3003;

    // 0x1410eff6b: cmp rax, r9
    *(bytes<0>*)<sym> = v3086;

    // 0x1410eff78: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3260;

    // 0x1410eff92: cmp rbx, 0x7a982c1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410effc0: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3139;

    // 0x1410effcb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x1b;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0xa7;
    *(uint8_t*)0x7fff001fed54 = 0x9d;
    *(uint8_t*)0x7fff001fed53 = 0x29;
    *(uint8_t*)0x7fff001fed52 = 0x74;
    *(uint8_t*)0x7fff001fed51 = 0xb7;
    *(uint64_t*)0x7fff001fed50 = v3421;

    // 0x1410effd6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t290;
    *(uint8_t*)0x7fff001fee16 = t291;
    *(uint8_t*)0x7fff001fee15 = t292;
    *(uint8_t*)0x7fff001fee14 = t293;
    *(uint8_t*)0x7fff001fee13 = t294;
    *(uint8_t*)0x7fff001fee12 = t295;
    *(uint8_t*)0x7fff001fee11 = t296;
    *(uint64_t*)0x7fff001fee10 = v3434;

    // 0x1410effde: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t297;
    *(uint8_t*)0x7fff001fedfe = t298;
    *(uint8_t*)0x7fff001fedfd = t299;
    *(uint8_t*)0x7fff001fedfc = t300;
    *(uint8_t*)0x7fff001fedfb = t301;
    *(uint8_t*)0x7fff001fedfa = t302;
    *(uint8_t*)0x7fff001fedf9 = t303;
    *(uint64_t*)0x7fff001fedf8 = v3447;

    // 0x1410effe6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3460;

    // 0x1410effee: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t304;
    *(uint8_t*)0x7fff001fecfe = t305;
    *(uint8_t*)0x7fff001fecfd = t306;
    *(uint8_t*)0x7fff001fecfc = t307;
    *(uint8_t*)0x7fff001fecfb = t308;
    *(uint8_t*)0x7fff001fecfa = t309;
    *(uint8_t*)0x7fff001fecf9 = t310;
    *(uint64_t*)0x7fff001fecf8 = v3473;

    // 0x1410efffc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t311;
    *(uint8_t*)0x7fff001fed7e = t312;
    *(uint8_t*)0x7fff001fed7d = t313;
    *(uint8_t*)0x7fff001fed7c = t314;
    *(uint8_t*)0x7fff001fed7b = t315;
    *(uint8_t*)0x7fff001fed7a = t316;
    *(uint8_t*)0x7fff001fed79 = t317;
    *(uint64_t*)0x7fff001fed78 = v3486;

    // 0x1410f000a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3499;

    // 0x1410f0018: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t318;
    *(uint8_t*)0x7fff001fed06 = t319;
    *(uint8_t*)0x7fff001fed05 = t320;
    *(uint8_t*)0x7fff001fed04 = t321;
    *(uint8_t*)0x7fff001fed03 = t322;
    *(uint8_t*)0x7fff001fed02 = t323;
    *(uint8_t*)0x7fff001fed01 = t324;
    *(uint64_t*)0x7fff001fed00 = v3512;

    // 0x1410f0026: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t325;
    *(uint8_t*)0x7fff001fece6 = t326;
    *(uint8_t*)0x7fff001fece5 = t327;
    *(uint8_t*)0x7fff001fece4 = t328;
    *(uint8_t*)0x7fff001fece3 = t329;
    *(uint8_t*)0x7fff001fece2 = t330;
    *(uint8_t*)0x7fff001fece1 = t331;
    *(uint64_t*)0x7fff001fece0 = v3525;

    // 0x1410f0034: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t332;
    *(uint8_t*)0x7fff001fed5e = t333;
    *(uint8_t*)0x7fff001fed5d = t334;
    *(uint8_t*)0x7fff001fed5c = t335;
    *(uint8_t*)0x7fff001fed5b = t336;
    *(uint8_t*)0x7fff001fed5a = t337;
    *(uint8_t*)0x7fff001fed59 = t338;
    *(uint64_t*)0x7fff001fed58 = v3538;

    // 0x1410f0042: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t339;
    *(uint8_t*)0x7fff001fecce = t340;
    *(uint8_t*)0x7fff001feccd = t341;
    *(uint8_t*)0x7fff001feccc = t342;
    *(uint8_t*)0x7fff001feccb = t343;
    *(uint8_t*)0x7fff001fecca = t344;
    *(uint8_t*)0x7fff001fecc9 = t345;
    *(uint64_t*)0x7fff001fecc8 = v3551;

    // 0x1410f0050: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t346;
    *(uint8_t*)0x7fff001fedee = t347;
    *(uint8_t*)0x7fff001feded = t348;
    *(uint8_t*)0x7fff001fedec = t349;
    *(uint8_t*)0x7fff001fedeb = t350;
    *(uint8_t*)0x7fff001fedea = t351;
    *(uint8_t*)0x7fff001fede9 = t352;
    *(uint64_t*)0x7fff001fede8 = v3564;

    // 0x1410f0062: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t353;
    *(uint8_t*)0x7fff001fecc6 = t354;
    *(uint8_t*)0x7fff001fecc5 = t355;
    *(uint8_t*)0x7fff001fecc4 = t356;
    *(uint8_t*)0x7fff001fecc3 = t357;
    *(uint8_t*)0x7fff001fecc2 = t358;
    *(uint8_t*)0x7fff001fecc1 = t359;
    *(uint64_t*)0x7fff001fecc0 = v3579;

    // 0x1410f009c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x13;
    *(uint8_t*)0x7fff001fecd6 = 0x3b;
    *(uint8_t*)0x7fff001fecd5 = 0x4d;
    *(uint8_t*)0x7fff001fecd4 = 0xd9;
    *(uint8_t*)0x7fff001fecd3 = 0xb5;
    *(uint8_t*)0x7fff001fecd2 = 0xa6;
    *(uint8_t*)0x7fff001fecd1 = 0x4d;
    *(uint64_t*)0x7fff001fecd0 = v3617;

    // 0x1410f00bd: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t360;
    *(uint8_t*)0x7fff001fecde = t361;
    *(uint8_t*)0x7fff001fecdd = t362;
    *(uint8_t*)0x7fff001fecdc = t363;
    *(uint8_t*)0x7fff001fecdb = t364;
    *(uint8_t*)0x7fff001fecda = t365;
    *(uint8_t*)0x7fff001fecd9 = t366;
    *(uint64_t*)0x7fff001fecd8 = v3577;

    // 0x1410f00f4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x1410f00f7: adc r8d, 0
    *(bytes<0>*)<sym> = t368;

    // 0x1410f00fb: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410f00ff: adc r8d, -1
    *(bytes<0>*)<sym> = t369;

    // 0x1410f0185: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t370;
    *(uint8_t*)0x7fff001fed6e = t371;
    *(uint8_t*)0x7fff001fed6d = t372;
    *(uint8_t*)0x7fff001fed6c = t373;
    *(uint8_t*)0x7fff001fed6b = t374;
    *(uint8_t*)0x7fff001fed6a = t375;
    *(uint8_t*)0x7fff001fed69 = t376;
    *(uint64_t*)0x7fff001fed68 = v3783;

    // 0x1410f01ae: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t377;
    *(uint8_t*)0x7fff001fedde = t378;
    *(uint8_t*)0x7fff001feddd = t379;
    *(uint8_t*)0x7fff001feddc = t380;
    *(uint8_t*)0x7fff001feddb = t381;
    *(uint8_t*)0x7fff001fedda = t382;
    *(uint8_t*)0x7fff001fedd9 = t383;
    *(uint64_t*)0x7fff001fedd8 = v3899;

    // 0x1410f0201: cmp r11, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x1410f020c: and ecx, esi
    *(bytes<0>*)<sym> = t385;

    // 0x1410f025b: mov qword ptr [rax + r12], rsi
    *(uint8_t*)0x7fff001fed47 = 0x2f;
    *(uint8_t*)0x7fff001fed46 = 0x3d;
    *(uint8_t*)0x7fff001fed45 = 0x12;
    *(uint8_t*)0x7fff001fed44 = 0x3b;
    *(uint8_t*)0x7fff001fed43 = 0xb9;
    *(uint8_t*)0x7fff001fed42 = 0x61;
    *(uint8_t*)0x7fff001fed41 = 0x62;
    *(uint64_t*)0x7fff001fed40 = v4120;

    // 0x1410f0372: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4456;

    // 0x1410f0380: cmp r14d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f038b: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0446: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4798;

    // 0x1410f04a8: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint8_t*)0x7fff001fee1b = t390;
    *(uint8_t*)0x7fff001fee1a = t391;
    *(uint8_t*)0x7fff001fee19 = t392;
    *(uint64_t*)0x7fff001fee18 = v4099;

    // 0x1410f04cb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4984;

    // 0x1410f056b: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v5182;

    // 0x1410f0609: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x2;
    *(uint8_t*)0x7fff001fed29 = 0x55;
    *(uint64_t*)0x7fff001fed28 = v5354;

    // 0x1410f069f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4846;

    // 0x1410f06ad: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5537;

    // 0x1410f06f7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x15b9de189a522c3b;

    // 0x1410f072c: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5687;

    // 0x1410f0765: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x97;
    *(uint8_t*)0x7fff001fed0e = 0x98;
    *(uint8_t*)0x7fff001fed0d = 0x5a;
    *(uint8_t*)0x7fff001fed0c = 0x43;
    *(uint8_t*)0x7fff001fed0b = 0xa;
    *(uint8_t*)0x7fff001fed0a = 0xc0;
    *(uint8_t*)0x7fff001fed09 = 0xcd;
    *(uint64_t*)0x7fff001fed08 = v5758;

    // 0x1410f0859: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6027;

    // 0x1410f086c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6048;

    // 0x1410f08bb: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6146;

    // 0x1410f08c9: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x5a;
    *(uint8_t*)0x7fff001fed16 = 0xa6;
    *(uint8_t*)0x7fff001fed15 = 0xb;
    *(uint8_t*)0x7fff001fed14 = 0xa;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x73;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v6175;

    // 0x1410f08ec: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xf7;
    *(uint8_t*)0x7fff001fed3e = 0x93;
    *(uint8_t*)0x7fff001fed3d = 0x62;
    *(uint8_t*)0x7fff001fed3c = 0x33;
    *(uint8_t*)0x7fff001fed3b = 0xb4;
    *(uint8_t*)0x7fff001fed3a = 0x7f;
    *(uint8_t*)0x7fff001fed39 = 0xa2;
    *(uint64_t*)0x7fff001fed38 = v6217;

    // 0x1410f0a02: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6526;

    // 0x1410f0a36: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x2f;
    *(uint8_t*)0x7fff001fed1e = 0x3d;
    *(uint8_t*)0x7fff001fed1d = 0x12;
    *(uint8_t*)0x7fff001fed1c = 0x3b;
    *(uint8_t*)0x7fff001fed1b = 0xb9;
    *(uint8_t*)0x7fff001fed1a = 0x61;
    *(uint8_t*)0x7fff001fed19 = 0x62;
    *(uint64_t*)0x7fff001fed18 = v6567;

    // 0x1410f0a7d: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x55;
    *(uint64_t*)0x7fff001ff008 = v6628;

    // 0x1410f0a8b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t393;
    *(uint8_t*)0x7fff001fedc6 = t394;
    *(uint8_t*)0x7fff001fedc5 = t395;
    *(uint8_t*)0x7fff001fedc4 = t396;
    *(uint8_t*)0x7fff001fedc3 = t397;
    *(uint8_t*)0x7fff001fedc2 = t398;
    *(uint8_t*)0x7fff001fedc1 = t399;
    *(uint64_t*)0x7fff001fedc0 = v6652;

    // 0x1410f0aac: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6706;

    // 0x1410f0adf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6766;

    // 0x1410f0b57: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x64;
    *(uint8_t*)0x7fff001fedde = 0xa7;
    *(uint8_t*)0x7fff001feddd = 0x79;
    *(uint8_t*)0x7fff001feddc = 0x46;
    *(uint8_t*)0x7fff001feddb = 0x28;
    *(uint8_t*)0x7fff001fedda = 0xe8;
    *(uint8_t*)0x7fff001fedd9 = 0xc5;
    *(uint64_t*)0x7fff001fedd8 = v6940;

    // 0x1410f0b9c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7009;

    // 0x1410f0c0c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0c15: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0c20: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7181;

    // 0x1410f0d12: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7534;

    // 0x1410f0d29: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7440;

    // 0x1410f0d34: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t400;
    *(uint8_t*)0x7fff001fedfe = t401;
    *(uint8_t*)0x7fff001fedfd = t402;
    *(uint8_t*)0x7fff001fedfc = t403;
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t406;
    *(uint64_t*)0x7fff001fedf8 = v7605;

    // 0x1410f0d46: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7636;

    // 0x1410f0d50: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7661;

    // 0x1410f0d66: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7707;

    // 0x1410f0d6d: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7720;

    // 0x1410f0de3: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410f0df5: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x19f00000;

    // 0x1410f0e02: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xe6100000;

    // 0x1410f0e0c: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x80000;

    // 0x1410f0e1a: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0x64;
    *(uint8_t*)0x7fff001fee46 = 0xa7;
    *(uint8_t*)0x7fff001fee45 = 0x79;
    *(uint8_t*)0x7fff001fee44 = 0x46;
    *(uint8_t*)0x7fff001fee43 = 0x28;
    *(uint8_t*)0x7fff001fee42 = 0xe8;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v7948;

    // 0x1410f0e1d: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x2;
    *(uint8_t*)0x7fff001fee4c = 0xb3;
    *(uint8_t*)0x7fff001fee4b = 0x86;
    *(uint8_t*)0x7fff001fee4a = 0xca;
    *(uint8_t*)0x7fff001fee49 = 0xe5;
    *(uint64_t*)0x7fff001fee48 = v7442;

    // 0x1410f0e25: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t407;
    *(uint8_t*)0x7fff001fee76 = t408;
    *(uint8_t*)0x7fff001fee75 = t409;
    *(uint8_t*)0x7fff001fee74 = t410;
    *(uint8_t*)0x7fff001fee73 = t411;
    *(uint8_t*)0x7fff001fee72 = t412;
    *(uint8_t*)0x7fff001fee71 = t413;
    *(uint64_t*)0x7fff001fee70 = v7972;

    // 0x1410f0e29: mov qword ptr [rax + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7690;

    // 0x1410f0e31: mov qword ptr [rax + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
    *(uint64_t*)0x7fff001feec8 = v7754;

    // 0x1410f0ed1: or esi, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x1410f0ed4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x1410f0ed7: adc r12d, r9d
    *(bytes<0>*)<sym> = t423;

    // 0x1410f0edd: cmp rdx, rax
    *(bytes<0>*)<sym> = t424;

    // 0x1410f0ee0: sbb r12d, esi
    *(bytes<0>*)<sym> = t425;

    // 0x1410f0f01: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x23;
    *(uint8_t*)0x7fff001fee11 = 0x27;
    *(uint64_t*)0x7fff001fee10 = v8313;

    // 0x1410f0f12: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x94;
    *(uint8_t*)0x7fff001fedfe = 0x9e;
    *(uint8_t*)0x7fff001fedfd = 0x28;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0xfe;
    *(uint8_t*)0x7fff001fedfa = 0x42;
    *(uint8_t*)0x7fff001fedf9 = 0x2d;
    *(uint64_t*)0x7fff001fedf8 = v8334;

    // 0x1410f0f39: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x7a;
    *(uint8_t*)0x7fff001fee26 = 0x6b;
    *(uint8_t*)0x7fff001fee25 = 0x3d;
    *(uint8_t*)0x7fff001fee24 = 0x28;
    *(uint8_t*)0x7fff001fee23 = 0xa9;
    *(uint8_t*)0x7fff001fee22 = 0x25;
    *(uint8_t*)0x7fff001fee21 = 0x97;
    *(uint64_t*)0x7fff001fee20 = v8381;

    // 0x1410f0fd3: adc r9d, -1
    *(bytes<0>*)<sym> = t426;

    // 0x1410f0ff7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8588;

    // 0x1410f1042: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8651;

    // 0x1410f1056: shl r9d, 0xc
    *(bytes<0>*)<sym> = t427;

    // 0x1410f105e: or r15d, r9d
    *(bytes<0>*)<sym> = t428;

    // 0x1410f10a1: cmp r10, rsi
    *(bytes<0>*)<sym> = v8607;

    // 0x1410f10a8: cmp rcx, rsi
    *(bytes<0>*)<sym> = v8668;

    // 0x1410f10c5: cmp r11, rdi
    *(bytes<0>*)<sym> = v8797;

    // 0x1410f10c8: adc r9d, r15d
    *(bytes<0>*)<sym> = t429;

    // 0x1410f10d6: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x23;
    *(uint8_t*)0x7fff001fef29 = 0x27;
    *(uint64_t*)0x7fff001fef28 = v8918;

    // 0x1410f10e3: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f111c: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9021;

    // 0x1410f1147: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v9058;

    // 0x1410f11e6: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
    *(uint64_t*)0x7fff001fef40 = v9212;

    // 0x1410f1205: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v9247;

    // 0x1410f12e9: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t451;
    *(uint8_t*)0x7fff001fef9e = t452;
    *(uint8_t*)0x7fff001fef9d = t453;
    *(uint8_t*)0x7fff001fef9c = t454;
    *(uint8_t*)0x7fff001fef9b = t455;
    *(uint8_t*)0x7fff001fef9a = t456;
    *(uint8_t*)0x7fff001fef99 = t457;
    *(uint64_t*)0x7fff001fef98 = v9507;

    // 0x1410f12f3: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v9526;

    // 0x1410f1381: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9671;

    // 0x1403df0a2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1403df0a7;

    // 0x1403df0af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1403df0b3;

    // 0x140025536: push r14
    *(uint8_t*)0x7fff001feff7 = t458;
    *(uint8_t*)0x7fff001feff6 = t459;
    *(uint8_t*)0x7fff001feff5 = t460;
    *(uint8_t*)0x7fff001feff4 = t461;
    *(uint8_t*)0x7fff001feff3 = t462;
    *(uint8_t*)0x7fff001feff2 = t463;
    *(uint8_t*)0x7fff001feff1 = t464;
    *(uint64_t*)0x7fff001feff0 = v9954;

    // 0x140025538: push rsi
    *(uint8_t*)0x7fff001fefef = t465;
    *(uint8_t*)0x7fff001fefee = t466;
    *(uint8_t*)0x7fff001fefed = t467;
    *(uint8_t*)0x7fff001fefec = t468;
    *(uint8_t*)0x7fff001fefeb = t469;
    *(uint8_t*)0x7fff001fefea = t470;
    *(uint8_t*)0x7fff001fefe9 = t471;
    *(uint64_t*)0x7fff001fefe8 = v9962;

    // 0x140025539: push rdi
    *(uint8_t*)0x7fff001fefe7 = t472;
    *(uint8_t*)0x7fff001fefe6 = t473;
    *(uint8_t*)0x7fff001fefe5 = t474;
    *(uint8_t*)0x7fff001fefe4 = t475;
    *(uint8_t*)0x7fff001fefe3 = t476;
    *(uint8_t*)0x7fff001fefe2 = t477;
    *(uint8_t*)0x7fff001fefe1 = t478;
    *(uint64_t*)0x7fff001fefe0 = v9994;

    // 0x14002553a: push rbx
    *(uint8_t*)0x7fff001fefdf = t479;
    *(uint8_t*)0x7fff001fefde = t480;
    *(uint8_t*)0x7fff001fefdd = t481;
    *(uint8_t*)0x7fff001fefdc = t482;
    *(uint8_t*)0x7fff001fefdb = t483;
    *(uint8_t*)0x7fff001fefda = t484;
    *(uint8_t*)0x7fff001fefd9 = t485;
    *(uint64_t*)0x7fff001fefd8 = v9992;

    // 0x140025582: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001ff0b7 = 0x8c;
    *(uint8_t*)0x7fff001ff0b6 = 0x9e;
    *(uint8_t*)0x7fff001ff0b5 = 0xfa;
    *(uint8_t*)0x7fff001ff0b4 = 0xb3;
    *(uint8_t*)0x7fff001ff0b3 = 0x86;
    *(uint8_t*)0x7fff001ff0b2 = 0xca;
    *(uint8_t*)0x7fff001ff0b1 = 0xe5;
    *(uint64_t*)0x7fff001ff0b0 = v10140;

    // 0x1400255bd: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x55;
    *(uint64_t*)0x7fff001fefa8 = 0x1400255bf;

    // 0x6ca91c6d69cc2838: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t486;
    *(uint8_t*)0x6ca91c6d69cc2838 = t486;

    // 0x6ca91c6d69cc283a: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t487;
    *(uint8_t*)0x6ca91c6d69cc2838 = t487;

    // 0x6ca91c6d69cc283c: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t488;
    *(uint8_t*)0x6ca91c6d69cc2838 = t488;

    // 0x6ca91c6d69cc283e: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t489;
    *(uint8_t*)0x6ca91c6d69cc2838 = t489;

    // 0x6ca91c6d69cc2840: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t490;
    *(uint8_t*)0x6ca91c6d69cc2838 = t490;

    // 0x6ca91c6d69cc2842: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t491;
    *(uint8_t*)0x6ca91c6d69cc2838 = t491;

    // 0x6ca91c6d69cc2844: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t492;
    *(uint8_t*)0x6ca91c6d69cc2838 = t492;

    // 0x6ca91c6d69cc2846: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t493;
    *(uint8_t*)0x6ca91c6d69cc2838 = t493;

    // 0x6ca91c6d69cc2848: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t494;
    *(uint8_t*)0x6ca91c6d69cc2838 = t494;

    // 0x6ca91c6d69cc284a: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t495;
    *(uint8_t*)0x6ca91c6d69cc2838 = t495;

    // 0x6ca91c6d69cc284c: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t496;
    *(uint8_t*)0x6ca91c6d69cc2838 = t496;

    // 0x6ca91c6d69cc284e: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t497;
    *(uint8_t*)0x6ca91c6d69cc2838 = t497;

    // 0x6ca91c6d69cc2850: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t498;
    *(uint8_t*)0x6ca91c6d69cc2838 = t498;

    // 0x6ca91c6d69cc2852: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t499;
    *(uint8_t*)0x6ca91c6d69cc2838 = t499;

    // 0x6ca91c6d69cc2854: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t500;
    *(uint8_t*)0x6ca91c6d69cc2838 = t500;

    // 0x6ca91c6d69cc2856: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t501;
    *(uint8_t*)0x6ca91c6d69cc2838 = t501;

    // 0x6ca91c6d69cc2858: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t502;
    *(uint8_t*)0x6ca91c6d69cc2838 = t502;

    // 0x6ca91c6d69cc285a: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t503;
    *(uint8_t*)0x6ca91c6d69cc2838 = t503;

    // 0x6ca91c6d69cc285c: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t504;
    *(uint8_t*)0x6ca91c6d69cc2838 = t504;

    // 0x6ca91c6d69cc285e: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t505;
    *(uint8_t*)0x6ca91c6d69cc2838 = t505;

    // 0x6ca91c6d69cc2860: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t506;
    *(uint8_t*)0x6ca91c6d69cc2838 = t506;

    // 0x6ca91c6d69cc2862: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t507;
    *(uint8_t*)0x6ca91c6d69cc2838 = t507;

    // 0x6ca91c6d69cc2864: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t508;
    *(uint8_t*)0x6ca91c6d69cc2838 = t508;

    // 0x6ca91c6d69cc2866: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t509;
    *(uint8_t*)0x6ca91c6d69cc2838 = t509;

    // 0x6ca91c6d69cc2868: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t510;
    *(uint8_t*)0x6ca91c6d69cc2838 = t510;

    // 0x6ca91c6d69cc286a: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t511;
    *(uint8_t*)0x6ca91c6d69cc2838 = t511;

    // 0x6ca91c6d69cc286c: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t512;
    *(uint8_t*)0x6ca91c6d69cc2838 = t512;

    // 0x6ca91c6d69cc286e: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t513;
    *(uint8_t*)0x6ca91c6d69cc2838 = t513;

    // 0x6ca91c6d69cc2870: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t514;
    *(uint8_t*)0x6ca91c6d69cc2838 = t514;

    // 0x6ca91c6d69cc2872: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t515;
    *(uint8_t*)0x6ca91c6d69cc2838 = t515;

    // 0x6ca91c6d69cc2874: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t516;
    *(uint8_t*)0x6ca91c6d69cc2838 = t516;

    // 0x6ca91c6d69cc2876: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t517;
    *(uint8_t*)0x6ca91c6d69cc2838 = t517;

    // 0x6ca91c6d69cc2878: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t518;
    *(uint8_t*)0x6ca91c6d69cc2838 = t518;

    // 0x6ca91c6d69cc287a: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t519;
    *(uint8_t*)0x6ca91c6d69cc2838 = t519;

    // 0x6ca91c6d69cc287c: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t520;
    *(uint8_t*)0x6ca91c6d69cc2838 = t520;

    // 0x6ca91c6d69cc287e: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t521;
    *(uint8_t*)0x6ca91c6d69cc2838 = t521;

    // 0x6ca91c6d69cc2880: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t522;
    *(uint8_t*)0x6ca91c6d69cc2838 = t522;

    // 0x6ca91c6d69cc2882: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t523;
    *(uint8_t*)0x6ca91c6d69cc2838 = t523;

    // 0x6ca91c6d69cc2884: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t524;
    *(uint8_t*)0x6ca91c6d69cc2838 = t524;

    // 0x6ca91c6d69cc2886: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t525;
    *(uint8_t*)0x6ca91c6d69cc2838 = t525;

    // 0x6ca91c6d69cc2888: add byte ptr [rax], al
    *(uint8_t*)0x6ca91c6d69cc2838 = t526;
    *(uint8_t*)0x6ca91c6d69cc2838 = t526;
```
