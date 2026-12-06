# Devirtualized pseudocode — chain driver_14045f518

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045f518` |
| seed | `0xe6c4300c39caf0b7` |
| insns_emulated | `4000` |
| expected_insns | `1383` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1345 |
| raw mem_writes | 6381 |
| stmts after lifting | 2770 |
| constant-only writes before fold | 1444 |
| constant-only writes after fold  | 1444 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 829 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259c0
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
   t50 = (v4784 + v4794)
   t51 = (v4899 * v4099)
   t52 = (v4936 + v4913)
   t53 = (v4972 + v4980)
   t54 = (v5114 * v4099)
   t55 = (v5126 + v5122)
   t56 = (v5134 - v5158)
   t57 = (v5170 + v5178)
   t58 = (v6254 ^ v6250)
   t59 = (v6256 * v6250)
   t60 = (v6267 >> 0x3c)
   t61 = (v6276 >> 0x20)
   t62 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
   t63 = (v6285 ^ v6263)
   t64 = (v6301 ^ v6299)
   t65 = (v6305 * v6299)
   t66 = (v6316 >> 0x3c)
   t67 = (v6325 >> 0x20)
   t68 = (v6327 >> (zext<64>(extract<7:0>(v6318)) & 0x3f))
   t69 = (v6292 * v6250)
   t70 = (v6334 ^ v6312)
   t71 = (v6345 * v6299)
   t72 = (v6341 ^ v6352)
   t73 = (v6365 ^ v6363)
   t74 = (v6367 * v6363)
   t75 = (v6378 >> 0x3c)
   t76 = (v6387 >> 0x20)
   t77 = (v6389 >> (zext<64>(extract<7:0>(v6380)) & 0x3f))
   t78 = (v6403 ^ v6356)
   t79 = (v6396 ^ v6374)
   t80 = (v6412 * v6363)
   t81 = (v6419 ^ v6352)
   t82 = (v6430 ^ v6423)
   t83 = (v6432 | v6405)
   t84 = (v6448 ^ v6446)
   t85 = (v6452 * v6446)
   t86 = (v6463 >> 0x3c)
   t87 = (v6472 >> 0x20)
   t88 = (v6474 >> (zext<64>(extract<7:0>(v6465)) & 0x3f))
   t89 = (v6481 ^ v6459)
   t90 = (v6488 * v6446)
   t91 = (v6495 ^ v6352)
   t92 = (v6506 ^ v6499)
   t93 = (v6508 | v6439)
   t94 = concat(0x0, ((v6555 == 1) ? 0x1 : 0x0))
   t95 = (v6586 ^ v6584)
   t96 = (v6588 * v6584)
   t97 = (v6599 >> 0x3c)
   t98 = (v6608 >> 0x20)
   t99 = (v6610 >> (zext<64>(extract<7:0>(v6601)) & 0x3f))
  t100 = (v6617 ^ v6595)
  t101 = (v6641 * v6584)
  t102 = (v6648 ^ v6352)
  t103 = (v6670 - v6084)
  t104 = (v6680 - v6539)
  t105 = (v6696 + v6688)
  t106 = zext<?>(v6706)
  t107 = (v6727 ^ v6725)
  t108 = (v6729 * v6725)
  t109 = (v6740 >> 0x3c)
  t110 = (v6749 >> 0x20)
  t111 = (v6751 >> (zext<64>(extract<7:0>(v6742)) & 0x3f))
  t112 = zext<?>(v6767)
  t113 = (v6758 ^ v6736)
  t114 = (v6786 * v6725)
  t115 = (v6793 ^ v3899)
  t116 = (v6804 - v6084)
  t117 = (v6698 * v6707)
  t118 = (v6820 - v6539)
  t119 = (v6832 - v6828)
  t120 = (v6848 + v6840)
  t121 = (v6884 + v6828)
  t122 = (v6900 + v6892)
  t123 = (v6850 * v6768)
  t124 = (v6902 + v6910)
  t125 = (v6997 - v7266)
  t126 = (v7429 | v6707)
  t127 = (v7473 - v7471)
  t128 = (v7463 ^ v3538)
  t129 = (v7489 - v7471)
  t130 = (v7471 + v7518)
  t131 = (v7554 - v7518)
  t132 = (v7526 + v7564)
  t133 = (v7564 + v7518)
  t134 = -(v7576)
  t135 = (v7584 * v7442)
  t136 = (v7603 + v7568)
  t137 = (v7442 | v7663)
  t138 = (v7630 * v7681)
  t139 = (v7681 | v7709)
  t140 = (v7740 * v7722)
  t141 = (v7746 + v7742)
  t142 = (v7748 * v3486)
  t143 = (v8068 - v8128)
  t144 = (v8173 & v8175)
  t145 = (v8159 & v8175)
  t146 = (v8148 >> 0x27)
  t147 = zext<?>(v8207)
  t148 = zext<?>(v8223)
  t149 = zext<?>(v8247)
  t150 = (v8248 << 0x27)
  t151 = (v8271 - v8136)
  t152 = (v8279 - v8169)
  t153 = (v8287 + v8169)
  t154 = (v8295 * v7442)
  t155 = (v8303 + v8311)
  t156 = (v8402 ^ v8398)
  t157 = (v8404 * v8398)
  t158 = (v8415 >> 0x3c)
  t159 = (v8424 >> 0x20)
  t160 = (v8426 >> (zext<64>(extract<7:0>(v8417)) & 0x3f))
  t161 = (v8433 ^ v8411)
  t162 = (v8400 ^ v8447)
  t163 = (v8449 * v8447)
  t164 = (v8460 >> 0x3c)
  t165 = (v8469 >> 0x20)
  t166 = (v8471 >> (zext<64>(extract<7:0>(v8462)) & 0x3f))
  t167 = (v8440 * v8398)
  t168 = (v8478 ^ v8456)
  t169 = (v8489 * v8447)
  t170 = (v8496 ^ v8485)
  t171 = (v8507 ^ v8500)
  t172 = (v8516 + v8509)
  t173 = (v8526 ^ v8500)
  t174 = (v8542 + v8528)
  t175 = zext<?>(v8552)
  t176 = (v8561 & v8563)
  t177 = (v8572 >> 0x1a)
  t178 = (v8574 & v8563)
  t179 = zext<?>(v8715)
  t180 = (v8544 >> 0x34)
  t181 = zext<?>(v8730)
  t182 = (v8705 & v8788)
  t183 = (v8806 >> 0x27)
  t184 = (v8518 >> 0x26)
  t185 = zext<?>(v8909)
  t186 = (v8707 & v8788)
  t187 = (v8956 << 0x27)
  t188 = (v8974 + v8982)
  t189 = (v8989 * v9017)
  t190 = (v9044 * v7722)
  t191 = (v9050 + v9046)
  t192 = (v9052 * v3525)
  t193 = (v9077 * v9079)
  t194 = (v9109 * v9107)
  t195 = (v9113 + v9081)
  t196 = (v9125 * v9079)
  t197 = (v9135 + v9127)
  t198 = (v9111 * v9075)
  t199 = (v9154 + v9142)
  t200 = (v9164 * v9107)
  t201 = (v9156 + v9150)
  t202 = (v9166 + v9150)
  t203 = (v9117 + v9188)
  t204 = (v9178 - v9188)
  t205 = (v9200 * v9017)
  t206 = (v9210 + v9192)
  t207 = (v9235 - v9233)
  t208 = (v9237 * v9017)
  t209 = (v9245 + v9233)
  t210 = (v9270 * v9272)
  t211 = (v9295 * v9293)
  t212 = (v9299 + v9274)
  t213 = (v9297 * v9268)
  t214 = (v9342 * v9272)
  t215 = (v9344 + v9334)
  t216 = (v9360 - v9398)
  t217 = (v9406 + v9424)
  t218 = (v9424 + v9398)
  t219 = -(v9436)
  t220 = (v9444 * v9208)
  t221 = (v9456 | v9422)
  t222 = (v9272 * v9293)
  t223 = (v9348 + v9320)
  t224 = (v9465 + v9320)
  t225 = (v9303 + v9485)
  t226 = (v9477 - v9485)
  t227 = (v9497 * v9458)
  t228 = (v9505 + v9489)
  t229 = (v9452 + v9428)
  t230 = (v9613 - v9607)
  t231 = (v9631 + v9629)
  t232 = (v9633 * v9667)
  t233 = (v9659 + v9669)
  t234 = (v9806 * v9667)
  t235 = (v9796 - v9814)
  t236 = (v9828 + v9826)
  t237 = (v9830 * v6768)
  t238 = (v9874 + v9814)
  t239 = (v9882 + v9838)
  t240 = (v9898 + v9890)
  t241 = (v9900 + v6942)
  t242 = (v10084 * v10082)
  t243 = (v10090 >> 0x20)
  t244 = (v10099 >> 0x3c)
  t245 = (v10092 >> (zext<64>(extract<7:0>(v10101)) & 0x3f))
  t246 = (v10108 ^ v10086)
  t247 = (v10117 * v10082)
  t248 = (v10124 ^ v10078)
  t249 = (v10149 * v10128)
  t250 = -(v10151)
  t251 = (v10167 * v10128)
  t252 = (v10173 ^ v10078)
  t253 = (v10175 ^ v10169)
  t254 = (v10189 * v10128)
  t255 = (v10195 - v10191)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2403)
  t320 = extract<55:48>(v2403)
  t321 = extract<47:40>(v2403)
  t322 = extract<39:32>(v2403)
  t323 = extract<31:24>(v2403)
  t324 = extract<23:16>(v2403)
  t325 = extract<15:8>(v2403)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v3434)
  t341 = extract<55:48>(v3434)
  t342 = extract<47:40>(v3434)
  t343 = extract<39:32>(v3434)
  t344 = extract<31:24>(v3434)
  t345 = extract<23:16>(v3434)
  t346 = extract<15:8>(v3434)
  t347 = extract<63:56>(v3447)
  t348 = extract<55:48>(v3447)
  t349 = extract<47:40>(v3447)
  t350 = extract<39:32>(v3447)
  t351 = extract<31:24>(v3447)
  t352 = extract<23:16>(v3447)
  t353 = extract<15:8>(v3447)
  t354 = extract<63:56>(v3473)
  t355 = extract<55:48>(v3473)
  t356 = extract<47:40>(v3473)
  t357 = extract<39:32>(v3473)
  t358 = extract<31:24>(v3473)
  t359 = extract<23:16>(v3473)
  t360 = extract<15:8>(v3473)
  t361 = extract<63:56>(v3486)
  t362 = extract<55:48>(v3486)
  t363 = extract<47:40>(v3486)
  t364 = extract<39:32>(v3486)
  t365 = extract<31:24>(v3486)
  t366 = extract<23:16>(v3486)
  t367 = extract<15:8>(v3486)
  t368 = extract<63:56>(v3512)
  t369 = extract<55:48>(v3512)
  t370 = extract<47:40>(v3512)
  t371 = extract<39:32>(v3512)
  t372 = extract<31:24>(v3512)
  t373 = extract<23:16>(v3512)
  t374 = extract<15:8>(v3512)
  t375 = extract<63:56>(v3525)
  t376 = extract<55:48>(v3525)
  t377 = extract<47:40>(v3525)
  t378 = extract<39:32>(v3525)
  t379 = extract<31:24>(v3525)
  t380 = extract<23:16>(v3525)
  t381 = extract<15:8>(v3525)
  t382 = extract<63:56>(v3538)
  t383 = extract<55:48>(v3538)
  t384 = extract<47:40>(v3538)
  t385 = extract<39:32>(v3538)
  t386 = extract<31:24>(v3538)
  t387 = extract<23:16>(v3538)
  t388 = extract<15:8>(v3538)
  t389 = extract<63:56>(v3551)
  t390 = extract<55:48>(v3551)
  t391 = extract<47:40>(v3551)
  t392 = extract<39:32>(v3551)
  t393 = extract<31:24>(v3551)
  t394 = extract<23:16>(v3551)
  t395 = extract<15:8>(v3551)
  t396 = extract<63:56>(v3564)
  t397 = extract<55:48>(v3564)
  t398 = extract<47:40>(v3564)
  t399 = extract<39:32>(v3564)
  t400 = extract<31:24>(v3564)
  t401 = extract<23:16>(v3564)
  t402 = extract<15:8>(v3564)
  t403 = extract<63:56>(v3579)
  t404 = extract<55:48>(v3579)
  t405 = extract<47:40>(v3579)
  t406 = extract<39:32>(v3579)
  t407 = extract<31:24>(v3579)
  t408 = extract<23:16>(v3579)
  t409 = extract<15:8>(v3579)
  t410 = extract<63:56>(v3577)
  t411 = extract<55:48>(v3577)
  t412 = extract<47:40>(v3577)
  t413 = extract<39:32>(v3577)
  t414 = extract<31:24>(v3577)
  t415 = extract<23:16>(v3577)
  t416 = extract<15:8>(v3577)
  t417 = (v3727 - v3675)
  t418 = (extract<31:0>(v3711) + zext<?>(v3736))
  t419 = ((v3742 + 0xffffffff) + 0x1)
  t420 = extract<63:56>(v3783)
  t421 = extract<55:48>(v3783)
  t422 = extract<47:40>(v3783)
  t423 = extract<39:32>(v3783)
  t424 = extract<31:24>(v3783)
  t425 = extract<23:16>(v3783)
  t426 = extract<15:8>(v3783)
  t427 = extract<63:56>(v3899)
  t428 = extract<55:48>(v3899)
  t429 = extract<47:40>(v3899)
  t430 = extract<39:32>(v3899)
  t431 = extract<31:24>(v3899)
  t432 = extract<23:16>(v3899)
  t433 = extract<15:8>(v3899)
  t434 = (v4066 - v4073)
  t435 = (extract<31:0>(v4085) & extract<31:0>(v4013))
  t436 = extract<63:56>(v4798)
  t437 = extract<55:48>(v4798)
  t438 = extract<47:40>(v4798)
  t439 = extract<39:32>(v4798)
  t440 = extract<31:24>(v4798)
  t441 = extract<23:16>(v4798)
  t442 = extract<15:8>(v4798)
  t443 = extract<63:56>(v4099)
  t444 = extract<55:48>(v4099)
  t445 = extract<47:40>(v4099)
  t446 = extract<39:32>(v4099)
  t447 = extract<31:24>(v4087)
  t448 = extract<23:16>(v4087)
  t449 = extract<15:8>(v4087)
  t450 = extract<63:56>(v4984)
  t451 = extract<55:48>(v4984)
  t452 = extract<47:40>(v4984)
  t453 = extract<39:32>(v4984)
  t454 = extract<31:24>(v4984)
  t455 = extract<23:16>(v4984)
  t456 = extract<15:8>(v4984)
  t457 = extract<63:56>(v5182)
  t458 = extract<55:48>(v5182)
  t459 = extract<47:40>(v5182)
  t460 = extract<39:32>(v5182)
  t461 = extract<31:24>(v5182)
  t462 = extract<23:16>(v5182)
  t463 = extract<15:8>(v5182)
  t464 = extract<63:56>(v6652)
  t465 = extract<55:48>(v6652)
  t466 = extract<47:40>(v6652)
  t467 = extract<39:32>(v6652)
  t468 = extract<31:24>(v6652)
  t469 = extract<23:16>(v6652)
  t470 = extract<15:8>(v6652)
  t471 = (extract<31:0>(v6582) & 0x1)
  t472 = extract<63:56>(v6707)
  t473 = extract<55:48>(v6707)
  t474 = extract<47:40>(v6707)
  t475 = extract<39:32>(v6707)
  t476 = extract<31:24>(v6706)
  t477 = extract<23:16>(v6706)
  t478 = extract<15:8>(v6706)
  t479 = (v4087 & 0x1)
  t480 = extract<63:56>(v6768)
  t481 = extract<55:48>(v6768)
  t482 = extract<47:40>(v6768)
  t483 = extract<39:32>(v6768)
  t484 = extract<31:24>(v6767)
  t485 = extract<23:16>(v6767)
  t486 = extract<15:8>(v6767)
  t487 = extract<63:56>(v6942)
  t488 = extract<55:48>(v6942)
  t489 = extract<47:40>(v6942)
  t490 = extract<39:32>(v6942)
  t491 = extract<31:24>(v6942)
  t492 = extract<23:16>(v6942)
  t493 = extract<15:8>(v6942)
  t494 = extract<63:56>(v7442)
  t495 = extract<55:48>(v7442)
  t496 = extract<47:40>(v7442)
  t497 = extract<39:32>(v7442)
  t498 = extract<31:24>(v7442)
  t499 = extract<23:16>(v7442)
  t500 = extract<15:8>(v7442)
  t501 = extract<63:56>(v7607)
  t502 = extract<55:48>(v7607)
  t503 = extract<47:40>(v7607)
  t504 = extract<39:32>(v7607)
  t505 = extract<31:24>(v7607)
  t506 = extract<23:16>(v7607)
  t507 = extract<15:8>(v7607)
  t508 = extract<63:56>(v7722)
  t509 = extract<55:48>(v7722)
  t510 = extract<47:40>(v7722)
  t511 = extract<39:32>(v7722)
  t512 = extract<31:24>(v7722)
  t513 = extract<23:16>(v7722)
  t514 = extract<15:8>(v7722)
  t515 = extract<63:56>(v7950)
  t516 = extract<55:48>(v7950)
  t517 = extract<47:40>(v7950)
  t518 = extract<39:32>(v7950)
  t519 = extract<31:24>(v7950)
  t520 = extract<23:16>(v7950)
  t521 = extract<15:8>(v7950)
  t522 = extract<63:56>(v7974)
  t523 = extract<55:48>(v7974)
  t524 = extract<47:40>(v7974)
  t525 = extract<39:32>(v7974)
  t526 = extract<31:24>(v7974)
  t527 = extract<23:16>(v7974)
  t528 = extract<15:8>(v7974)
  t529 = extract<63:56>(v7692)
  t530 = extract<55:48>(v7692)
  t531 = extract<47:40>(v7692)
  t532 = extract<39:32>(v7692)
  t533 = extract<31:24>(v7692)
  t534 = extract<23:16>(v7692)
  t535 = extract<15:8>(v7692)
  t536 = extract<63:56>(v7756)
  t537 = extract<55:48>(v7756)
  t538 = extract<47:40>(v7756)
  t539 = extract<39:32>(v7756)
  t540 = extract<31:24>(v7756)
  t541 = extract<23:16>(v7756)
  t542 = extract<15:8>(v7756)
  t543 = extract<31:0>(v8191)
  t544 = (v8184 - v8177)
  t545 = (extract<31:0>(v8191) + zext<?>(v8217))
  t546 = (v8223 - (v8207 + zext<?>(v8241)))
  t547 = extract<63:56>(v8315)
  t548 = extract<55:48>(v8315)
  t549 = extract<47:40>(v8315)
  t550 = extract<39:32>(v8315)
  t551 = extract<31:24>(v8315)
  t552 = extract<23:16>(v8315)
  t553 = extract<15:8>(v8315)
  t554 = (0xffffffff + zext<?>(v8546))
  t555 = (v8552 << 0xc)
  t556 = (extract<31:0>(v8723) | v8715)
  t557 = (extract<31:0>(v8808) + zext<?>(v8903))
  t558 = extract<63:56>(v8920)
  t559 = extract<55:48>(v8920)
  t560 = extract<47:40>(v8920)
  t561 = extract<39:32>(v8920)
  t562 = extract<31:24>(v8920)
  t563 = extract<23:16>(v8920)
  t564 = extract<15:8>(v8920)
  t565 = extract<63:56>(v9023)
  t566 = extract<55:48>(v9023)
  t567 = extract<47:40>(v9023)
  t568 = extract<39:32>(v9023)
  t569 = extract<31:24>(v9023)
  t570 = extract<23:16>(v9023)
  t571 = extract<15:8>(v9023)
  t572 = extract<63:56>(v9060)
  t573 = extract<55:48>(v9060)
  t574 = extract<47:40>(v9060)
  t575 = extract<39:32>(v9060)
  t576 = extract<31:24>(v9060)
  t577 = extract<23:16>(v9060)
  t578 = extract<15:8>(v9060)
  t579 = extract<63:56>(v9214)
  t580 = extract<55:48>(v9214)
  t581 = extract<47:40>(v9214)
  t582 = extract<39:32>(v9214)
  t583 = extract<31:24>(v9214)
  t584 = extract<23:16>(v9214)
  t585 = extract<15:8>(v9214)
  t586 = extract<63:56>(v9249)
  t587 = extract<55:48>(v9249)
  t588 = extract<47:40>(v9249)
  t589 = extract<39:32>(v9249)
  t590 = extract<31:24>(v9249)
  t591 = extract<23:16>(v9249)
  t592 = extract<15:8>(v9249)
  t593 = extract<63:56>(v9509)
  t594 = extract<55:48>(v9509)
  t595 = extract<47:40>(v9509)
  t596 = extract<39:32>(v9509)
  t597 = extract<31:24>(v9509)
  t598 = extract<23:16>(v9509)
  t599 = extract<15:8>(v9509)
  t600 = extract<63:56>(v9528)
  t601 = extract<55:48>(v9528)
  t602 = extract<47:40>(v9528)
  t603 = extract<39:32>(v9528)
  t604 = extract<31:24>(v9528)
  t605 = extract<23:16>(v9528)
  t606 = extract<15:8>(v9528)
  t607 = extract<63:56>(v9673)
  t608 = extract<55:48>(v9673)
  t609 = extract<47:40>(v9673)
  t610 = extract<39:32>(v9673)
  t611 = extract<31:24>(v9673)
  t612 = extract<23:16>(v9673)
  t613 = extract<15:8>(v9673)
  t614 = extract<63:56>(v9956)
  t615 = extract<55:48>(v9956)
  t616 = extract<47:40>(v9956)
  t617 = extract<39:32>(v9956)
  t618 = extract<31:24>(v9956)
  t619 = extract<23:16>(v9956)
  t620 = extract<15:8>(v9956)
  t621 = extract<63:56>(v9964)
  t622 = extract<55:48>(v9964)
  t623 = extract<47:40>(v9964)
  t624 = extract<39:32>(v9964)
  t625 = extract<31:24>(v9964)
  t626 = extract<23:16>(v9964)
  t627 = extract<15:8>(v9964)
  t628 = extract<63:56>(v9996)
  t629 = extract<55:48>(v9996)
  t630 = extract<47:40>(v9996)
  t631 = extract<39:32>(v9996)
  t632 = extract<31:24>(v9996)
  t633 = extract<23:16>(v9996)
  t634 = extract<15:8>(v9996)
  t635 = extract<63:56>(v9994)
  t636 = extract<55:48>(v9994)
  t637 = extract<47:40>(v9994)
  t638 = extract<39:32>(v9994)
  t639 = extract<31:24>(v9994)
  t640 = extract<23:16>(v9994)
  t641 = extract<15:8>(v9994)
  t642 = extract<7:0>(v10142)
  t643 = (0x2 * extract<7:0>(v10142))
  t644 = (0x3 * extract<7:0>(v10142))
  t645 = (0x4 * extract<7:0>(v10142))
  t646 = (0x5 * extract<7:0>(v10142))
  t647 = (0x6 * extract<7:0>(v10142))
  t648 = (0x7 * extract<7:0>(v10142))
  t649 = (0x8 * extract<7:0>(v10142))
  t650 = (0x9 * extract<7:0>(v10142))
  t651 = (0xa * extract<7:0>(v10142))
  t652 = (0xb * extract<7:0>(v10142))
  t653 = (0xc * extract<7:0>(v10142))
  t654 = (0xd * extract<7:0>(v10142))
  t655 = (0xe * extract<7:0>(v10142))
  t656 = (0xf * extract<7:0>(v10142))
  t657 = (0x10 * extract<7:0>(v10142))
  t658 = (0x11 * extract<7:0>(v10142))
  t659 = (0x12 * extract<7:0>(v10142))
  t660 = (0x13 * extract<7:0>(v10142))
  t661 = (0x14 * extract<7:0>(v10142))
  t662 = (0x15 * extract<7:0>(v10142))
  t663 = (0x16 * extract<7:0>(v10142))
  t664 = (0x17 * extract<7:0>(v10142))
  t665 = (0x18 * extract<7:0>(v10142))
  t666 = (0x19 * extract<7:0>(v10142))
  t667 = (0x1a * extract<7:0>(v10142))
  t668 = (0x1b * extract<7:0>(v10142))
  t669 = (0x1c * extract<7:0>(v10142))
  t670 = (0x1d * extract<7:0>(v10142))
  t671 = (0x1e * extract<7:0>(v10142))
  t672 = (0x1f * extract<7:0>(v10142))
  t673 = (0x20 * extract<7:0>(v10142))
  t674 = (0x21 * extract<7:0>(v10142))
  t675 = (0x22 * extract<7:0>(v10142))
  t676 = (0x23 * extract<7:0>(v10142))
  t677 = (0x24 * extract<7:0>(v10142))
  t678 = (0x25 * extract<7:0>(v10142))
  t679 = (0x26 * extract<7:0>(v10142))
  t680 = (0x27 * extract<7:0>(v10142))
  t681 = (0x28 * extract<7:0>(v10142))
  t682 = (0x29 * extract<7:0>(v10142))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bee34: mov rax, qword ptr [r12]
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

    // 0x1410effb9: imul rdx, r9
    rdx = v3380;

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

    // 0x1410f0257: imul rax, r9
    rax = v4101;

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

    // 0x1410f043f: imul rcx, r10
    rcx = v4758;

    // 0x1410f0443: add r8, rcx
    r8 = t50;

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
    rdx = t51;

    // 0x1410f04af: sub rax, rcx
    rax = v4928;

    // 0x1410f04b2: add rax, rdx
    rax = t52;

    // 0x1410f04b5: mov rdx, rdi
    rdx = v4821;

    // 0x1410f04bb: mov rdi, r9
    rdi = v4774;

    // 0x1410f04be: add rdx, rcx
    rdx = v4954;

    // 0x1410f04c4: imul rax, r10
    rax = v4944;

    // 0x1410f04c8: add rdx, rax
    rdx = t53;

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
    rsi = t54;

    // 0x1410f054e: sub rax, rdx
    rax = v5046;

    // 0x1410f0551: add rax, rsi
    rax = t55;

    // 0x1410f0557: add r15, rdx
    r15 = v5142;

    // 0x1410f055a: imul r8, rbx
    r8 = v5087;

    // 0x1410f055e: sub rax, r8
    rax = t56;

    // 0x1410f0564: imul rax, r10
    rax = v5162;

    // 0x1410f0568: add r15, rax
    r15 = t57;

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

    // 0x1410f0602: imul rax, r10
    rax = v5272;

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
    rax = t58;

    // 0x1410f091d: imul rax, r9
    rax = t59;

    // 0x1410f0921: mov rcx, rax
    rcx = v6263;

    // 0x1410f0924: shr rcx, 0x3c
    rcx = t60;

    // 0x1410f0928: mov r14, rax
    r14 = v6263;

    // 0x1410f092b: shr r14, 0x20
    r14 = t61;

    // 0x1410f092f: shr r14, cl
    r14 = t62;

    // 0x1410f0932: xor r14, rax
    r14 = t63;

    // 0x1410f093f: mov rax, rdx
    rax = v6252;

    // 0x1410f0942: mov rdi, rdx
    rdi = v6252;

    // 0x1410f0945: xor rax, rsi
    rax = t64;

    // 0x1410f0948: imul rax, rsi
    rax = t65;

    // 0x1410f094c: mov rcx, rax
    rcx = v6312;

    // 0x1410f094f: shr rcx, 0x3c
    rcx = t66;

    // 0x1410f0953: mov rdx, rax
    rdx = v6312;

    // 0x1410f0956: shr rdx, 0x20
    rdx = t67;

    // 0x1410f095a: shr rdx, cl
    rdx = t68;

    // 0x1410f095d: imul r14, r9
    r14 = t69;

    // 0x1410f0961: xor rdx, rax
    rdx = t70;

    // 0x1410f0964: imul rdx, rsi
    rdx = t71;

    // 0x1410f0968: xor r14, rdx
    r14 = t72;

    // 0x1410f0975: mov rsi, rdi
    rsi = v6303;

    // 0x1410f0978: xor rsi, rax
    rsi = t73;

    // 0x1410f097b: imul rsi, rax
    rsi = t74;

    // 0x1410f097f: mov rcx, rsi
    rcx = v6374;

    // 0x1410f0982: shr rcx, 0x3c
    rcx = t75;

    // 0x1410f0986: mov r9, rsi
    r9 = v6374;

    // 0x1410f0989: shr r9, 0x20
    r9 = t76;

    // 0x1410f098d: shr r9, cl
    r9 = t77;

    // 0x1410f099a: xor rcx, r14
    rcx = t78;

    // 0x1410f099d: xor r9, rsi
    r9 = t79;

    // 0x1410f09a0: imul r9, rax
    r9 = t80;

    // 0x1410f09a4: xor r9, rdx
    r9 = t81;

    // 0x1410f09b1: xor r14, r9
    r14 = t82;

    // 0x1410f09b4: or r14, rcx
    r14 = t83;

    // 0x1410f09c1: mov rsi, rdi
    rsi = v6303;

    // 0x1410f09c4: mov r15, rdi
    r15 = v6303;

    // 0x1410f09c7: xor rsi, rax
    rsi = t84;

    // 0x1410f09ca: imul rsi, rax
    rsi = t85;

    // 0x1410f09ce: mov rcx, rsi
    rcx = v6459;

    // 0x1410f09d1: shr rcx, 0x3c
    rcx = t86;

    // 0x1410f09d5: mov r9, rsi
    r9 = v6459;

    // 0x1410f09d8: shr r9, 0x20
    r9 = t87;

    // 0x1410f09dc: shr r9, cl
    r9 = t88;

    // 0x1410f09df: xor r9, rsi
    r9 = t89;

    // 0x1410f09e2: imul r9, rax
    r9 = t90;

    // 0x1410f09e6: xor r9, rdx
    r9 = t91;

    // 0x1410f09f3: xor rax, r9
    rax = t92;

    // 0x1410f09f6: mov rdi, qword ptr [rbp - 8]
    rdi = v2913;

    // 0x1410f0a09: imul r13, rcx
    r13 = v6242;

    // 0x1410f0a0f: or rax, r14
    rax = t93;

    // 0x1410f0a1c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4798;

    // 0x1410f0a2e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4984;

    // 0x1410f0a3d: sete cl
    rcx = t94;

    // 0x1410f0a40: mov r9, rcx
    r9 = v6580;

    // 0x1410f0a4d: mov rsi, r15
    rsi = v6450;

    // 0x1410f0a50: xor rsi, rax
    rsi = t95;

    // 0x1410f0a53: imul rsi, rax
    rsi = t96;

    // 0x1410f0a57: mov rcx, rsi
    rcx = v6595;

    // 0x1410f0a5a: shr rcx, 0x3c
    rcx = t97;

    // 0x1410f0a5e: mov r14, rsi
    r14 = v6595;

    // 0x1410f0a61: shr r14, 0x20
    r14 = t98;

    // 0x1410f0a65: shr r14, cl
    r14 = t99;

    // 0x1410f0a72: mov r15, qword ptr [rbp - 0x68]
    r15 = v5182;

    // 0x1410f0a76: mov r11, qword ptr [rbp - 0x108]
    r11 = v5354;

    // 0x1410f0a81: xor r14, rsi
    r14 = t100;

    // 0x1410f0a84: imul r14, rax
    r14 = t101;

    // 0x1410f0a88: xor r14, rdx
    r14 = t102;

    // 0x1410f0a8f: lea rcx, [r10 + r14]
    rcx = v6652;

    // 0x1410f0a93: sub rcx, rbx
    rcx = t103;

    // 0x1410f0a96: sub rcx, r8
    rcx = v6672;

    // 0x1410f0a99: sub rcx, r13
    rcx = t104;

    // 0x1410f0aa6: add rax, rcx
    rax = t105;

    // 0x1410f0aa9: and r9d, edi
    r9 = t106;

    // 0x1410f0aba: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3783;

    // 0x1410f0ac1: xor rsi, rdx
    rsi = t107;

    // 0x1410f0ac4: imul rsi, rdx
    rsi = t108;

    // 0x1410f0ac8: mov rcx, rsi
    rcx = v6736;

    // 0x1410f0acb: shr rcx, 0x3c
    rcx = t109;

    // 0x1410f0acf: mov r14, rsi
    r14 = v6736;

    // 0x1410f0ad2: shr r14, 0x20
    r14 = t110;

    // 0x1410f0ad6: shr r14, cl
    r14 = t111;

    // 0x1410f0ad9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4099;

    // 0x1410f0add: and ecx, edi
    rcx = t112;

    // 0x1410f0ae3: xor r14, rsi
    r14 = t113;

    // 0x1410f0ae6: imul r14, rdx
    r14 = t114;

    // 0x1410f0aea: xor r14, qword ptr [rbp - 0x58]
    r14 = t115;

    // 0x1410f0aee: add r14, r10
    r14 = v6797;

    // 0x1410f0af1: sub r14, rbx
    r14 = t116;

    // 0x1410f0af4: sub r14, r8
    r14 = v6812;

    // 0x1410f0af7: imul rax, r9
    rax = t117;

    // 0x1410f0afb: sub r14, r13
    r14 = t118;

    // 0x1410f0afe: sub r14, rax
    r14 = t119;

    // 0x1410f0b0b: add rdx, r14
    rdx = t120;

    // 0x1410f0b0e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5537;

    // 0x1410f0b15: add rsi, qword ptr [rbp - 0xe0]
    rsi = v3421;

    // 0x1410f0b1c: add rsi, qword ptr [rbp - 0x100]
    rsi = v6860;

    // 0x1410f0b2d: add rsi, rax
    rsi = t121;

    // 0x1410f0b3a: add rax, rsi
    rax = t122;

    // 0x1410f0b3d: imul rdx, rcx
    rdx = t123;

    // 0x1410f0b41: mov r14, qword ptr [rbp - 0x60]
    r14 = v2807;

    // 0x1410f0b4e: mov r10, r12
    r10 = v6561;

    // 0x1410f0b54: add rax, rdx
    rax = t124;

    // 0x1410f0b5b: mov r11, qword ptr [rbp - 0x30]
    r11 = v2805;

    // 0x1410f0b5f: mov rcx, r11
    rcx = v6961;

    // 0x1410f0b70: mov rax, rcx
    rax = v6965;

    // 0x1410f0b76: mov rsi, rax
    rsi = v6976;

    // 0x1410f0b81: mov r9, qword ptr [rbp - 0x20]
    r9 = v3434;

    // 0x1410f0b85: sub r9, r10
    r9 = v6995;

    // 0x1410f0b88: mov r15, qword ptr [rbp - 0x90]
    r15 = v4846;

    // 0x1410f0b8f: mov rcx, r15
    rcx = v7005;

    // 0x1410f0b92: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5687;

    // 0x1410f0b99: or rcx, r13
    rcx = v7009;

    // 0x1410f0bae: mov rax, r11
    rax = v6961;

    // 0x1410f0bc1: add rax, rsi
    rax = v6981;

    // 0x1410f0bd0: lea rdi, [rax + rsi]
    rdi = v7067;

    // 0x1410f0be1: add rsi, rsi
    rsi = v7073;

    // 0x1410f0be4: mov r11, rdi
    r11 = v7069;

    // 0x1410f0be7: sub rdi, rsi
    rdi = v7069;

    // 0x1410f0bea: mov rsi, rax
    rsi = v7051;

    // 0x1410f0c34: add r10, rcx
    r10 = v7029;

    // 0x1410f0c37: mov r8, rdi
    r8 = v7160;

    // 0x1410f0c3a: sub r8, r10
    r8 = v7242;

    // 0x1410f0c40: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6048;

    // 0x1410f0c47: imul r8, rbx
    r8 = v7252;

    // 0x1410f0c4b: add rcx, r8
    rcx = v7262;

    // 0x1410f0c4e: sub r9, rcx
    r9 = t125;

    // 0x1410f0c51: mov rax, qword ptr [rbp - 0x80]
    rax = v3260;

    // 0x1410f0c59: add rax, qword ptr [rbp - 0x40]
    rax = v3086;

    // 0x1410f0c5d: mov rcx, rax
    rcx = v7291;

    // 0x1410f0c6e: sub rax, r10
    rax = v7303;

    // 0x1410f0c71: mov rsi, r14
    rsi = v6914;

    // 0x1410f0c7c: mov rdx, r12
    rdx = v6561;

    // 0x1410f0c85: sub rdx, r10
    rdx = v7336;

    // 0x1410f0c8b: add r8, r10
    r8 = v7262;

    // 0x1410f0c8e: mov rcx, r9
    rcx = v7274;

    // 0x1410f0c91: mov r10, qword ptr [rbp - 0x28]
    r10 = v6146;

    // 0x1410f0c99: sub rax, rcx
    rax = v7343;

    // 0x1410f0c9c: sub rdx, rcx
    rdx = v7359;

    // 0x1410f0c9f: add r8, rcx
    r8 = v7367;

    // 0x1410f0ca2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6526;

    // 0x1410f0ca9: imul rax, r9
    rax = v7383;

    // 0x1410f0cb3: mov r14, qword ptr [rbp - 0x18]
    r14 = v6768;

    // 0x1410f0cb7: or r14, qword ptr [rbp - 0x50]
    r14 = t126;

    // 0x1410f0cbf: mov r11, r14
    r11 = v7431;

    // 0x1410f0cc2: add r8, rdx
    r8 = v7438;

    // 0x1410f0cdf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3564;

    // 0x1410f0ce3: mov r14, qword ptr [rbp - 0x38]
    r14 = v3447;

    // 0x1410f0ce7: sub r14, rdx
    r14 = t127;

    // 0x1410f0cea: mov rax, qword ptr [rbp - 8]
    rax = v7011;

    // 0x1410f0cf2: xor rcx, qword ptr [rbp - 0xd8]
    rcx = t128;

    // 0x1410f0cf9: sub rcx, rdx
    rcx = t129;

    // 0x1410f0cfc: sub rcx, rax
    rcx = v7496;

    // 0x1410f0cff: mov rsi, rbx
    rsi = v7260;

    // 0x1410f0d02: imul rcx, rbx
    rcx = v7504;

    // 0x1410f0d06: add rcx, rax
    rcx = v7514;

    // 0x1410f0d09: add rdx, rcx
    rdx = t130;

    // 0x1410f0d0c: mov rax, r10
    rax = v7377;

    // 0x1410f0d0f: or r10, r9
    r10 = v7407;

    // 0x1410f0d16: mov rbx, r14
    rbx = v7475;

    // 0x1410f0d19: sub rbx, rcx
    rbx = t131;

    // 0x1410f0d1c: imul rbx, r10
    rbx = v7556;

    // 0x1410f0d20: add rdx, rbx
    rdx = t132;

    // 0x1410f0d23: add rbx, rcx
    rbx = t133;

    // 0x1410f0d26: neg rbx
    rbx = t134;

    // 0x1410f0d2d: imul rbx, r11
    rbx = t135;

    // 0x1410f0d31: add rbx, rdx
    rbx = t136;

    // 0x1410f0d38: mov r14, qword ptr [rbp - 0x10]
    r14 = v3460;

    // 0x1410f0d3c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4456;

    // 0x1410f0d40: sub r14, rcx
    r14 = v7626;

    // 0x1410f0d43: or rsi, r13
    rsi = v7512;

    // 0x1410f0d4d: or rsi, rax
    rsi = v7656;

    // 0x1410f0d54: or r11, rsi
    r11 = t137;

    // 0x1410f0d57: imul r14, r11
    r14 = t138;

    // 0x1410f0d5b: add r14, rcx
    r14 = v7688;

    // 0x1410f0d6a: or r11, rax
    r11 = t139;

    // 0x1410f0d7b: imul rax, r11
    rax = t140;

    // 0x1410f0d89: add rcx, rax
    rcx = t141;

    // 0x1410f0d8c: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t142;

    // 0x1410f0d94: mov rdx, r12
    rdx = v6561;

    // 0x1410f0dbd: or r9, r11
    r9 = v7798;

    // 0x1410f0e0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3139;

    // 0x1410f0e16: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6942;

    // 0x1410f0e21: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7607;

    // 0x1410f0e50: or r8, rax
    r8 = v8036;

    // 0x1410f0e53: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7183;

    // 0x1410f0e5e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3512;

    // 0x1410f0e65: sub rdi, r8
    rdi = v8066;

    // 0x1410f0e68: mov rax, qword ptr [rbp - 8]
    rax = v7011;

    // 0x1410f0e70: mov r10, qword ptr [rbp - 0x60]
    r10 = v2807;

    // 0x1410f0e80: add r8, rax
    r8 = v8078;

    // 0x1410f0e83: sub rdx, r8
    rdx = v8101;

    // 0x1410f0e86: imul rdx, qword ptr [rbp - 0x88]
    rdx = v8116;

    // 0x1410f0e8e: add rax, rdx
    rax = v8124;

    // 0x1410f0e91: mov r11, rdx
    r11 = v8124;

    // 0x1410f0e94: sub rdi, rax
    rdi = t143;

    // 0x1410f0e97: mov rcx, r12
    rcx = v6561;

    // 0x1410f0e9a: mov r9, qword ptr [rbp - 0x138]
    r9 = v3473;

    // 0x1410f0ea1: or rcx, r9
    rcx = v8148;

    // 0x1410f0ea4: lea rax, [r12 + r9]
    rax = v8148;

    // 0x1410f0ea8: mov rdx, rax
    rdx = v8157;

    // 0x1410f0eae: imul rdi, qword ptr [rbp - 0x48]
    rdi = v8138;

    // 0x1410f0eb3: mov rcx, r9
    rcx = v8148;

    // 0x1410f0ec0: and rcx, rbx
    rcx = t144;

    // 0x1410f0ec3: and rdx, rbx
    rdx = t145;

    // 0x1410f0ec6: shr r9, 0x27
    r9 = t146;

    // 0x1410f0ed1: or esi, r9d
    rsi = t147;

    // 0x1410f0ed7: adc r12d, r9d
    r12 = t148;

    // 0x1410f0ee0: sbb r12d, esi
    r12 = t149;

    // 0x1410f0ee3: shl r12, 0x27
    r12 = t150;

    // 0x1410f0ee7: sub rax, r8
    rax = v8232;

    // 0x1410f0eea: add rax, r12
    rax = v8256;

    // 0x1410f0eed: sub rax, r11
    rax = t151;

    // 0x1410f0ef0: add r11, r8
    r11 = v8136;

    // 0x1410f0ef3: sub rax, rdi
    rax = t152;

    // 0x1410f0ef6: add r11, rdi
    r11 = t153;

    // 0x1410f0ef9: imul rax, qword ptr [rbp - 0x40]
    rax = t154;

    // 0x1410f0efe: add r11, rax
    r11 = t155;

    // 0x1410f0f23: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x1410f0f27: add rax, r14
    rax = v8356;

    // 0x1410f0f2a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7663;

    // 0x1410f0f2e: or rcx, qword ptr [rbp - 0x90]
    rcx = v8374;

    // 0x1410f0f35: imul rcx, rax
    rcx = v8366;

    // 0x1410f0f47: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3783;

    // 0x1410f0f4e: mov rsi, r8
    rsi = v8400;

    // 0x1410f0f51: xor rsi, rax
    rsi = t156;

    // 0x1410f0f54: imul rsi, rax
    rsi = t157;

    // 0x1410f0f58: mov rcx, rsi
    rcx = v8411;

    // 0x1410f0f5b: shr rcx, 0x3c
    rcx = t158;

    // 0x1410f0f5f: mov rdx, rsi
    rdx = v8411;

    // 0x1410f0f62: shr rdx, 0x20
    rdx = t159;

    // 0x1410f0f66: shr rdx, cl
    rdx = t160;

    // 0x1410f0f69: xor rdx, rsi
    rdx = t161;

    // 0x1410f0f76: xor r8, rsi
    r8 = t162;

    // 0x1410f0f79: imul r8, rsi
    r8 = t163;

    // 0x1410f0f7d: mov rcx, r8
    rcx = v8456;

    // 0x1410f0f80: shr rcx, 0x3c
    rcx = t164;

    // 0x1410f0f84: mov rdi, r8
    rdi = v8456;

    // 0x1410f0f87: shr rdi, 0x20
    rdi = t165;

    // 0x1410f0f8b: shr rdi, cl
    rdi = t166;

    // 0x1410f0f8e: imul rdx, rax
    rdx = t167;

    // 0x1410f0f92: xor rdi, r8
    rdi = t168;

    // 0x1410f0f95: imul rdi, rsi
    rdi = t169;

    // 0x1410f0f99: xor rdi, rdx
    rdi = t170;

    // 0x1410f0fa6: xor rax, rdi
    rax = t171;

    // 0x1410f0fb3: add rbx, rax
    rbx = t172;

    // 0x1410f0fc0: xor rax, rdi
    rax = t173;

    // 0x1410f0fd0: add r15, rax
    r15 = t174;

    // 0x1410f0fd3: adc r9d, -1
    r9 = t175;

    // 0x1410f0fd7: mov r10, r15
    r10 = v8544;

    // 0x1410f0fdf: and r10, rdx
    r10 = t176;

    // 0x1410f0fe2: mov rax, r15
    rax = v8544;

    // 0x1410f0fe5: shr rax, 0x1a
    rax = t177;

    // 0x1410f0fe9: and rax, rdx
    rax = t178;

    // 0x1410f0fec: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3177;

    // 0x1410f0ffe: mov r13, r10
    r13 = v8565;

    // 0x1410f1001: mov r8, qword ptr [rbp - 0x148]
    r8 = v2943;

    // 0x1410f100c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2957;

    // 0x1410f101e: mov rsi, rax
    rsi = v8623;

    // 0x1410f1025: add rsi, r10
    rsi = v8609;

    // 0x1410f1028: mov r12, r13
    r12 = v8615;

    // 0x1410f102f: add r12, rsi
    r12 = v8636;

    // 0x1410f1046: lea rdx, [r12 + rbx]
    rdx = v8518;

    // 0x1410f104d: add r12, r12
    r12 = v8690;

    // 0x1410f1050: mov r11, rdx
    r11 = v8688;

    // 0x1410f1053: sub rdx, r12
    rdx = v8688;

    // 0x1410f1056: shl r9d, 0xc
    r9 = t179;

    // 0x1410f105a: shr r15, 0x34
    r15 = t180;

    // 0x1410f105e: or r15d, r9d
    r15 = t181;

    // 0x1410f1086: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8653;

    // 0x1410f108d: and r11, r13
    r11 = t182;

    // 0x1410f1090: mov r15, rbx
    r15 = v8518;

    // 0x1410f1093: shr r15, 0x27
    r15 = t183;

    // 0x1410f1097: mov r9, rcx
    r9 = v8670;

    // 0x1410f10bc: shr rbx, 0x26
    rbx = t184;

    // 0x1410f10c8: adc r9d, r15d
    r9 = t185;

    // 0x1410f10cb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3139;

    // 0x1410f10d2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8315;

    // 0x1410f10dd: add r9d, eax
    r9 = t185;

    // 0x1410f10e0: and rdx, r13
    rdx = t186;

    // 0x1410f10e6: sbb r9d, ecx
    r9 = t185;

    // 0x1410f10e9: mov rax, qword ptr [rbp - 0x10]
    rax = v8383;

    // 0x1410f10f0: add r14, rdx
    r14 = v8941;

    // 0x1410f10f3: shl r9, 0x27
    r9 = t187;

    // 0x1410f10f7: add r14, r9
    r14 = t188;

    // 0x1410f10fe: mov rcx, rax
    rcx = v8997;

    // 0x1410f110e: mov r11, qword ptr [rbp - 0x40]
    r11 = v7442;

    // 0x1410f1112: imul r14, r11
    r14 = t189;

    // 0x1410f1116: add rax, r14
    rax = v9019;

    // 0x1410f1119: mov r13, rsi
    r13 = v8918;

    // 0x1410f112d: imul rax, qword ptr [rbp - 0x68]
    rax = t190;

    // 0x1410f113c: add rcx, rax
    rcx = t191;

    // 0x1410f113f: imul rcx, qword ptr [rbp - 0x150]
    rcx = t192;

    // 0x1410f115c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3538;

    // 0x1410f1163: imul rdx, r8
    rdx = t193;

    // 0x1410f1167: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7638;

    // 0x1410f116b: or rdi, qword ptr [rbp - 0x28]
    rdi = v9085;

    // 0x1410f116f: mov r10, qword ptr [rbp - 0x78]
    r10 = v7709;

    // 0x1410f1176: imul rdi, r8
    rdi = v9079;

    // 0x1410f1184: mov rax, rdi
    rax = v9103;

    // 0x1410f1187: mov r9, rdi
    r9 = v9103;

    // 0x1410f118a: imul rax, rsi
    rax = t194;

    // 0x1410f118e: add rax, rdx
    rax = t195;

    // 0x1410f1195: imul rdx, r8
    rdx = t196;

    // 0x1410f11a3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2807;

    // 0x1410f11aa: add rdi, rdx
    rdi = t197;

    // 0x1410f11ad: imul r9, rcx
    r9 = t198;

    // 0x1410f11bb: add rcx, rdi
    rcx = t199;

    // 0x1410f11be: mov rdx, r8
    rdx = v9079;

    // 0x1410f11c1: imul rdx, rsi
    rdx = t200;

    // 0x1410f11c5: add rcx, r9
    rcx = t201;

    // 0x1410f11c8: add rdx, r9
    rdx = t202;

    // 0x1410f11cb: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6526;

    // 0x1410f11d2: imul rcx, r15
    rcx = v9170;

    // 0x1410f11d6: add rax, rcx
    rax = t203;

    // 0x1410f11d9: sub rdx, rcx
    rdx = t204;

    // 0x1410f11dc: mov r14, r11
    r14 = v9017;

    // 0x1410f11df: imul rdx, r11
    rdx = t205;

    // 0x1410f11e3: add rdx, rax
    rdx = t206;

    // 0x1410f11ed: mov rax, qword ptr [rbp - 0x168]
    rax = v3551;

    // 0x1410f11f4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3617;

    // 0x1410f11fb: sub rcx, rax
    rcx = t207;

    // 0x1410f11fe: imul rcx, r11
    rcx = t208;

    // 0x1410f1202: add rcx, rax
    rcx = t209;

    // 0x1410f121a: mov r8, qword ptr [rbp - 0x158]
    r8 = v3577;

    // 0x1410f1221: imul rsi, r8
    rsi = t210;

    // 0x1410f1225: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5687;

    // 0x1410f122c: mov rdi, r10
    rdi = v9094;

    // 0x1410f122f: or rdi, r9
    rdi = v9280;

    // 0x1410f1232: imul rdi, r8
    rdi = v9272;

    // 0x1410f1240: mov rax, rdi
    rax = v9289;

    // 0x1410f1243: mov r12, rdi
    r12 = v9289;

    // 0x1410f1246: imul rax, rcx
    rax = t211;

    // 0x1410f124a: add rax, rsi
    rax = t212;

    // 0x1410f125a: imul r12, rdx
    r12 = t213;

    // 0x1410f1276: imul rdx, r8
    rdx = t214;

    // 0x1410f127a: add rdx, rsi
    rdx = t215;

    // 0x1410f127d: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3579;

    // 0x1410f1284: mov r11, qword ptr [rbp - 0x118]
    r11 = v6567;

    // 0x1410f128b: sub rdi, r11
    rdi = v9356;

    // 0x1410f128e: mov r10, qword ptr [rbp - 8]
    r10 = v7011;

    // 0x1410f1296: sub rsi, r11
    rsi = v9334;

    // 0x1410f1299: sub rsi, r10
    rsi = v9374;

    // 0x1410f129c: mov rbx, r10
    rbx = v9370;

    // 0x1410f129f: mov r10, qword ptr [rbp - 0x88]
    r10 = v6048;

    // 0x1410f12a6: imul rsi, r10
    rsi = v9382;

    // 0x1410f12aa: add rsi, rbx
    rsi = v9394;

    // 0x1410f12ad: add r11, rsi
    r11 = v9398;

    // 0x1410f12b0: sub rdi, rsi
    rdi = t216;

    // 0x1410f12b3: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7536;

    // 0x1410f12b7: imul rdi, rbx
    rdi = v9414;

    // 0x1410f12bb: add r11, rdi
    r11 = t217;

    // 0x1410f12be: add rdi, rsi
    rdi = t218;

    // 0x1410f12c1: neg rdi
    rdi = t219;

    // 0x1410f12c4: imul rdi, r14
    rdi = t220;

    // 0x1410f12c8: mov rsi, r14
    rsi = v9208;

    // 0x1410f12cb: or rsi, rbx
    rsi = t221;

    // 0x1410f12ce: imul r8, rcx
    r8 = t222;

    // 0x1410f12d2: add rdx, r12
    rdx = t223;

    // 0x1410f12d5: add r8, r12
    r8 = t224;

    // 0x1410f12d8: imul rdx, r10
    rdx = v9469;

    // 0x1410f12dc: add rax, rdx
    rax = t225;

    // 0x1410f12df: sub r8, rdx
    r8 = t226;

    // 0x1410f12e2: imul r8, rsi
    r8 = t227;

    // 0x1410f12e6: add r8, rax
    r8 = t228;

    // 0x1410f12f0: add rdi, r11
    rdi = t229;

    // 0x1410f130b: mov rsi, r9
    rsi = v9278;

    // 0x1410f1312: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6175;

    // 0x1410f1319: sub rdx, rax
    rdx = v9563;

    // 0x1410f1329: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6146;

    // 0x1410f1331: add rcx, rax
    rcx = v9559;

    // 0x1410f133e: sub rax, rcx
    rax = v9597;

    // 0x1410f1341: imul rax, r15
    rax = v9599;

    // 0x1410f1345: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6652;

    // 0x1410f1349: sub rdx, rcx
    rdx = v9611;

    // 0x1410f134c: sub rdx, rax
    rdx = t230;

    // 0x1410f134f: mov rdi, rdx
    rdi = v9621;

    // 0x1410f135c: add rdx, rdi
    rdx = t231;

    // 0x1410f135f: add rcx, qword ptr [rbp - 0xe0]
    rcx = v3421;

    // 0x1410f1376: mov r9, qword ptr [rbp - 0x50]
    r9 = v6707;

    // 0x1410f137a: imul rdx, r9
    rdx = t232;

    // 0x1410f137e: add rax, rdx
    rax = t233;

    // 0x1410f139a: mov rax, qword ptr [rbp - 0x90]
    rax = v4846;

    // 0x1410f13af: add rcx, r8
    rcx = v9710;

    // 0x1410f13b6: sub r8, rcx
    r8 = v9706;

    // 0x1410f13c3: add rdx, r8
    rdx = v9732;

    // 0x1410f13c6: imul rdx, r10
    rdx = v9734;

    // 0x1410f13e2: sub r8, rsi
    r8 = v9752;

    // 0x1410f13e5: mov r10, rsi
    r10 = v9768;

    // 0x1410f13f5: imul rsi, r15
    rsi = v9784;

    // 0x1410f1409: imul rdi, r9
    rdi = t234;

    // 0x1410f140d: sub r8, rdi
    r8 = t235;

    // 0x1410f1410: mov r9, r8
    r9 = v9818;

    // 0x1410f141d: add r8, r9
    r8 = t236;

    // 0x1410f1420: imul r8, qword ptr [rbp - 0x18]
    r8 = t237;

    // 0x1410f1425: add rax, qword ptr [rbp - 0xd0]
    rax = v3499;

    // 0x1410f142c: add rax, rcx
    rax = v9842;

    // 0x1410f1432: add rax, r10
    rax = v9858;

    // 0x1410f1438: add rax, rdi
    rax = t238;

    // 0x1410f143b: add rax, r8
    rax = t239;

    // 0x1410f1448: add rcx, rax
    rcx = t240;

    // 0x1410f144b: add rcx, qword ptr [rbp - 0x58]
    rcx = t241;

    // 0x1410f144f: mov r12, r13
    r12 = v9031;

    // 0x1410f1459: pop rbp
    rbp = v2057;

    // 0x14040cca4: mov rsp, r12
    rsp = v9916;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7444;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7974;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7692;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7756;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8920;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9023;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9060;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9214;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9249;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9509;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9528;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9950;

    // 0x14014ff7b: mov rax, rcx
    rax = v9944;

    // 0x14014ff88: mov r10, rsi
    r10 = v10078;

    // 0x14014ff8b: imul r10, r8
    r10 = t242;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10086;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t243;

    // 0x14014ff96: mov rcx, r10
    rcx = v10086;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t244;

    // 0x14014ff9d: shr rbx, cl
    rbx = t245;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10000;

    // 0x14014ffa3: xor rbx, r10
    rbx = t246;

    // 0x14014ffa6: imul rbx, r8
    rbx = t247;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t248;

    // 0x14014ffb1: or rax, r9
    rax = v9974;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t249;

    // 0x14014ffc9: neg rcx
    rcx = t250;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t251;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t252;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t253;

    // 0x14014fff8: imul rdx, rbx
    rdx = t254;

    // 0x140150003: sub r9, rdx
    r9 = t255;

    // 0x140150006: mov rdx, rax
    rdx = v10142;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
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
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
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
    *(uint8_t*)0x7fff001fee97 = t270;
    *(uint8_t*)0x7fff001fee96 = t271;
    *(uint8_t*)0x7fff001fee95 = t272;
    *(uint8_t*)0x7fff001fee94 = t273;
    *(uint8_t*)0x7fff001fee93 = t274;
    *(uint8_t*)0x7fff001fee92 = t275;
    *(uint8_t*)0x7fff001fee91 = t276;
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
    *(uint8_t*)0x7fff001feecf = t277;
    *(uint8_t*)0x7fff001feece = t278;
    *(uint8_t*)0x7fff001feecd = t279;
    *(uint8_t*)0x7fff001feecc = t280;
    *(uint8_t*)0x7fff001feecb = t281;
    *(uint8_t*)0x7fff001feeca = t282;
    *(uint8_t*)0x7fff001feec9 = t283;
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
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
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
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t298;
    *(uint8_t*)0x7fff001fef3e = t299;
    *(uint8_t*)0x7fff001fef3d = t300;
    *(uint8_t*)0x7fff001fef3c = t301;
    *(uint8_t*)0x7fff001fef3b = t302;
    *(uint8_t*)0x7fff001fef3a = t303;
    *(uint8_t*)0x7fff001fef39 = t304;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t305;
    *(uint8_t*)0x7fff001fef46 = t306;
    *(uint8_t*)0x7fff001fef45 = t307;
    *(uint8_t*)0x7fff001fef44 = t308;
    *(uint8_t*)0x7fff001fef43 = t309;
    *(uint8_t*)0x7fff001fef42 = t310;
    *(uint8_t*)0x7fff001fef41 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef97 = t319;
    *(uint8_t*)0x7fff001fef96 = t320;
    *(uint8_t*)0x7fff001fef95 = t321;
    *(uint8_t*)0x7fff001fef94 = t322;
    *(uint8_t*)0x7fff001fef93 = t323;
    *(uint8_t*)0x7fff001fef92 = t324;
    *(uint8_t*)0x7fff001fef91 = t325;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t326;
    *(uint8_t*)0x7fff001fef9e = t327;
    *(uint8_t*)0x7fff001fef9d = t328;
    *(uint8_t*)0x7fff001fef9c = t329;
    *(uint8_t*)0x7fff001fef9b = t330;
    *(uint8_t*)0x7fff001fef9a = t331;
    *(uint8_t*)0x7fff001fef99 = t332;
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
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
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

    // 0x14045f52f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bee45: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bee56: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410efdea: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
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
    *(bytes<0>*)<sym> = 0x3ba9fec2863be076;

    // 0x1410efe30: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xbb;
    *(uint8_t*)0x7fff001fedd6 = 0xb3;
    *(uint8_t*)0x7fff001fedd5 = 0x47;
    *(uint8_t*)0x7fff001fedd4 = 0xbb;
    *(uint8_t*)0x7fff001fedd3 = 0xcd;
    *(uint8_t*)0x7fff001fedd2 = 0xc9;
    *(uint8_t*)0x7fff001fedd1 = 0x29;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1410efe37: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x1410efe3e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2859;

    // 0x1410efe6a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x12687eeedcf022ee;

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
    *(uint8_t*)0x7fff001fee17 = t340;
    *(uint8_t*)0x7fff001fee16 = t341;
    *(uint8_t*)0x7fff001fee15 = t342;
    *(uint8_t*)0x7fff001fee14 = t343;
    *(uint8_t*)0x7fff001fee13 = t344;
    *(uint8_t*)0x7fff001fee12 = t345;
    *(uint8_t*)0x7fff001fee11 = t346;
    *(uint64_t*)0x7fff001fee10 = v3434;

    // 0x1410effde: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t347;
    *(uint8_t*)0x7fff001fedfe = t348;
    *(uint8_t*)0x7fff001fedfd = t349;
    *(uint8_t*)0x7fff001fedfc = t350;
    *(uint8_t*)0x7fff001fedfb = t351;
    *(uint8_t*)0x7fff001fedfa = t352;
    *(uint8_t*)0x7fff001fedf9 = t353;
    *(uint64_t*)0x7fff001fedf8 = v3447;

    // 0x1410effe6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3460;

    // 0x1410effee: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t354;
    *(uint8_t*)0x7fff001fecfe = t355;
    *(uint8_t*)0x7fff001fecfd = t356;
    *(uint8_t*)0x7fff001fecfc = t357;
    *(uint8_t*)0x7fff001fecfb = t358;
    *(uint8_t*)0x7fff001fecfa = t359;
    *(uint8_t*)0x7fff001fecf9 = t360;
    *(uint64_t*)0x7fff001fecf8 = v3473;

    // 0x1410efffc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t361;
    *(uint8_t*)0x7fff001fed7e = t362;
    *(uint8_t*)0x7fff001fed7d = t363;
    *(uint8_t*)0x7fff001fed7c = t364;
    *(uint8_t*)0x7fff001fed7b = t365;
    *(uint8_t*)0x7fff001fed7a = t366;
    *(uint8_t*)0x7fff001fed79 = t367;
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
    *(uint8_t*)0x7fff001fed07 = t368;
    *(uint8_t*)0x7fff001fed06 = t369;
    *(uint8_t*)0x7fff001fed05 = t370;
    *(uint8_t*)0x7fff001fed04 = t371;
    *(uint8_t*)0x7fff001fed03 = t372;
    *(uint8_t*)0x7fff001fed02 = t373;
    *(uint8_t*)0x7fff001fed01 = t374;
    *(uint64_t*)0x7fff001fed00 = v3512;

    // 0x1410f0026: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t375;
    *(uint8_t*)0x7fff001fece6 = t376;
    *(uint8_t*)0x7fff001fece5 = t377;
    *(uint8_t*)0x7fff001fece4 = t378;
    *(uint8_t*)0x7fff001fece3 = t379;
    *(uint8_t*)0x7fff001fece2 = t380;
    *(uint8_t*)0x7fff001fece1 = t381;
    *(uint64_t*)0x7fff001fece0 = v3525;

    // 0x1410f0034: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t382;
    *(uint8_t*)0x7fff001fed5e = t383;
    *(uint8_t*)0x7fff001fed5d = t384;
    *(uint8_t*)0x7fff001fed5c = t385;
    *(uint8_t*)0x7fff001fed5b = t386;
    *(uint8_t*)0x7fff001fed5a = t387;
    *(uint8_t*)0x7fff001fed59 = t388;
    *(uint64_t*)0x7fff001fed58 = v3538;

    // 0x1410f0042: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t389;
    *(uint8_t*)0x7fff001fecce = t390;
    *(uint8_t*)0x7fff001feccd = t391;
    *(uint8_t*)0x7fff001feccc = t392;
    *(uint8_t*)0x7fff001feccb = t393;
    *(uint8_t*)0x7fff001fecca = t394;
    *(uint8_t*)0x7fff001fecc9 = t395;
    *(uint64_t*)0x7fff001fecc8 = v3551;

    // 0x1410f0050: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t396;
    *(uint8_t*)0x7fff001fedee = t397;
    *(uint8_t*)0x7fff001feded = t398;
    *(uint8_t*)0x7fff001fedec = t399;
    *(uint8_t*)0x7fff001fedeb = t400;
    *(uint8_t*)0x7fff001fedea = t401;
    *(uint8_t*)0x7fff001fede9 = t402;
    *(uint64_t*)0x7fff001fede8 = v3564;

    // 0x1410f0062: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t403;
    *(uint8_t*)0x7fff001fecc6 = t404;
    *(uint8_t*)0x7fff001fecc5 = t405;
    *(uint8_t*)0x7fff001fecc4 = t406;
    *(uint8_t*)0x7fff001fecc3 = t407;
    *(uint8_t*)0x7fff001fecc2 = t408;
    *(uint8_t*)0x7fff001fecc1 = t409;
    *(uint64_t*)0x7fff001fecc0 = v3579;

    // 0x1410f009c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v3617;

    // 0x1410f00bd: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t410;
    *(uint8_t*)0x7fff001fecde = t411;
    *(uint8_t*)0x7fff001fecdd = t412;
    *(uint8_t*)0x7fff001fecdc = t413;
    *(uint8_t*)0x7fff001fecdb = t414;
    *(uint8_t*)0x7fff001fecda = t415;
    *(uint8_t*)0x7fff001fecd9 = t416;
    *(uint64_t*)0x7fff001fecd8 = v3577;

    // 0x1410f00f4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x1410f00f7: adc r8d, 0
    *(bytes<0>*)<sym> = t418;

    // 0x1410f00fb: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410f00ff: adc r8d, -1
    *(bytes<0>*)<sym> = t419;

    // 0x1410f0185: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t420;
    *(uint8_t*)0x7fff001fed6e = t421;
    *(uint8_t*)0x7fff001fed6d = t422;
    *(uint8_t*)0x7fff001fed6c = t423;
    *(uint8_t*)0x7fff001fed6b = t424;
    *(uint8_t*)0x7fff001fed6a = t425;
    *(uint8_t*)0x7fff001fed69 = t426;
    *(uint64_t*)0x7fff001fed68 = v3783;

    // 0x1410f01ae: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t427;
    *(uint8_t*)0x7fff001fedde = t428;
    *(uint8_t*)0x7fff001feddd = t429;
    *(uint8_t*)0x7fff001feddc = t430;
    *(uint8_t*)0x7fff001feddb = t431;
    *(uint8_t*)0x7fff001fedda = t432;
    *(uint8_t*)0x7fff001fedd9 = t433;
    *(uint64_t*)0x7fff001fedd8 = v3899;

    // 0x1410f0201: cmp r11, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x1410f020c: and ecx, esi
    *(bytes<0>*)<sym> = t435;

    // 0x1410f025b: mov qword ptr [rax + r12], rsi
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v4120;

    // 0x1410f0372: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4456;

    // 0x1410f0380: cmp r14d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f038b: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0446: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t436;
    *(uint8_t*)0x7fff001fede6 = t437;
    *(uint8_t*)0x7fff001fede5 = t438;
    *(uint8_t*)0x7fff001fede4 = t439;
    *(uint8_t*)0x7fff001fede3 = t440;
    *(uint8_t*)0x7fff001fede2 = t441;
    *(uint8_t*)0x7fff001fede1 = t442;
    *(uint64_t*)0x7fff001fede0 = v4798;

    // 0x1410f04a8: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t443;
    *(uint8_t*)0x7fff001fee1e = t444;
    *(uint8_t*)0x7fff001fee1d = t445;
    *(uint8_t*)0x7fff001fee1c = t446;
    *(uint8_t*)0x7fff001fee1b = t447;
    *(uint8_t*)0x7fff001fee1a = t448;
    *(uint8_t*)0x7fff001fee19 = t449;
    *(uint64_t*)0x7fff001fee18 = v4099;

    // 0x1410f04cb: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t450;
    *(uint8_t*)0x7fff001fedc6 = t451;
    *(uint8_t*)0x7fff001fedc5 = t452;
    *(uint8_t*)0x7fff001fedc4 = t453;
    *(uint8_t*)0x7fff001fedc3 = t454;
    *(uint8_t*)0x7fff001fedc2 = t455;
    *(uint8_t*)0x7fff001fedc1 = t456;
    *(uint64_t*)0x7fff001fedc0 = v4984;

    // 0x1410f056b: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t457;
    *(uint8_t*)0x7fff001fedce = t458;
    *(uint8_t*)0x7fff001fedcd = t459;
    *(uint8_t*)0x7fff001fedcc = t460;
    *(uint8_t*)0x7fff001fedcb = t461;
    *(uint8_t*)0x7fff001fedca = t462;
    *(uint8_t*)0x7fff001fedc9 = t463;
    *(uint64_t*)0x7fff001fedc8 = v5182;

    // 0x1410f0609: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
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
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6567;

    // 0x1410f0a7d: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6628;

    // 0x1410f0a8b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t464;
    *(uint8_t*)0x7fff001fedc6 = t465;
    *(uint8_t*)0x7fff001fedc5 = t466;
    *(uint8_t*)0x7fff001fedc4 = t467;
    *(uint8_t*)0x7fff001fedc3 = t468;
    *(uint8_t*)0x7fff001fedc2 = t469;
    *(uint8_t*)0x7fff001fedc1 = t470;
    *(uint64_t*)0x7fff001fedc0 = v6652;

    // 0x1410f0aa9: and r9d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x1410f0aac: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t472;
    *(uint8_t*)0x7fff001fede6 = t473;
    *(uint8_t*)0x7fff001fede5 = t474;
    *(uint8_t*)0x7fff001fede4 = t475;
    *(uint8_t*)0x7fff001fede3 = t476;
    *(uint8_t*)0x7fff001fede2 = t477;
    *(uint8_t*)0x7fff001fede1 = t478;
    *(uint64_t*)0x7fff001fede0 = v6707;

    // 0x1410f0add: and ecx, edi
    *(bytes<0>*)<sym> = t479;

    // 0x1410f0adf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t480;
    *(uint8_t*)0x7fff001fee1e = t481;
    *(uint8_t*)0x7fff001fee1d = t482;
    *(uint8_t*)0x7fff001fee1c = t483;
    *(uint8_t*)0x7fff001fee1b = t484;
    *(uint8_t*)0x7fff001fee1a = t485;
    *(uint8_t*)0x7fff001fee19 = t486;
    *(uint64_t*)0x7fff001fee18 = v6768;

    // 0x1410f0b57: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t487;
    *(uint8_t*)0x7fff001fedde = t488;
    *(uint8_t*)0x7fff001feddd = t489;
    *(uint8_t*)0x7fff001feddc = t490;
    *(uint8_t*)0x7fff001feddb = t491;
    *(uint8_t*)0x7fff001fedda = t492;
    *(uint8_t*)0x7fff001fedd9 = t493;
    *(uint64_t*)0x7fff001fedd8 = v6942;

    // 0x1410f0b9c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7011;

    // 0x1410f0c0c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0c15: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f0c20: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7183;

    // 0x1410f0d12: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7536;

    // 0x1410f0d29: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t494;
    *(uint8_t*)0x7fff001fedf6 = t495;
    *(uint8_t*)0x7fff001fedf5 = t496;
    *(uint8_t*)0x7fff001fedf4 = t497;
    *(uint8_t*)0x7fff001fedf3 = t498;
    *(uint8_t*)0x7fff001fedf2 = t499;
    *(uint8_t*)0x7fff001fedf1 = t500;
    *(uint64_t*)0x7fff001fedf0 = v7442;

    // 0x1410f0d34: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v7607;

    // 0x1410f0d46: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7638;

    // 0x1410f0d50: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7663;

    // 0x1410f0d66: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7709;

    // 0x1410f0d6d: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t508;
    *(uint8_t*)0x7fff001fedce = t509;
    *(uint8_t*)0x7fff001fedcd = t510;
    *(uint8_t*)0x7fff001fedcc = t511;
    *(uint8_t*)0x7fff001fedcb = t512;
    *(uint8_t*)0x7fff001fedca = t513;
    *(uint8_t*)0x7fff001fedc9 = t514;
    *(uint64_t*)0x7fff001fedc8 = v7722;

    // 0x1410f0de3: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1410f0df5: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x1410f0e02: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x1410f0e0c: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x1410f0e1a: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t515;
    *(uint8_t*)0x7fff001fee46 = t516;
    *(uint8_t*)0x7fff001fee45 = t517;
    *(uint8_t*)0x7fff001fee44 = t518;
    *(uint8_t*)0x7fff001fee43 = t519;
    *(uint8_t*)0x7fff001fee42 = t520;
    *(uint8_t*)0x7fff001fee41 = t521;
    *(uint64_t*)0x7fff001fee40 = v7950;

    // 0x1410f0e1d: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7444;

    // 0x1410f0e25: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t522;
    *(uint8_t*)0x7fff001fee76 = t523;
    *(uint8_t*)0x7fff001fee75 = t524;
    *(uint8_t*)0x7fff001fee74 = t525;
    *(uint8_t*)0x7fff001fee73 = t526;
    *(uint8_t*)0x7fff001fee72 = t527;
    *(uint8_t*)0x7fff001fee71 = t528;
    *(uint64_t*)0x7fff001fee70 = v7974;

    // 0x1410f0e29: mov qword ptr [rax + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t529;
    *(uint8_t*)0x7fff001fee8e = t530;
    *(uint8_t*)0x7fff001fee8d = t531;
    *(uint8_t*)0x7fff001fee8c = t532;
    *(uint8_t*)0x7fff001fee8b = t533;
    *(uint8_t*)0x7fff001fee8a = t534;
    *(uint8_t*)0x7fff001fee89 = t535;
    *(uint64_t*)0x7fff001fee88 = v7692;

    // 0x1410f0e31: mov qword ptr [rax + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t536;
    *(uint8_t*)0x7fff001feece = t537;
    *(uint8_t*)0x7fff001feecd = t538;
    *(uint8_t*)0x7fff001feecc = t539;
    *(uint8_t*)0x7fff001feecb = t540;
    *(uint8_t*)0x7fff001feeca = t541;
    *(uint8_t*)0x7fff001feec9 = t542;
    *(uint64_t*)0x7fff001feec8 = v7756;

    // 0x1410f0ed1: or esi, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x1410f0ed4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x1410f0ed7: adc r12d, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x1410f0edd: cmp rdx, rax
    *(bytes<0>*)<sym> = v8184;

    // 0x1410f0ee0: sbb r12d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x1410f0f01: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t547;
    *(uint8_t*)0x7fff001fee16 = t548;
    *(uint8_t*)0x7fff001fee15 = t549;
    *(uint8_t*)0x7fff001fee14 = t550;
    *(uint8_t*)0x7fff001fee13 = t551;
    *(uint8_t*)0x7fff001fee12 = t552;
    *(uint8_t*)0x7fff001fee11 = t553;
    *(uint64_t*)0x7fff001fee10 = v8315;

    // 0x1410f0f12: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xa3;
    *(uint8_t*)0x7fff001fedfe = 0x5b;
    *(uint8_t*)0x7fff001fedfd = 0x1a;
    *(uint8_t*)0x7fff001fedfc = 0x5e;
    *(uint8_t*)0x7fff001fedfb = 0x35;
    *(uint8_t*)0x7fff001fedfa = 0xdc;
    *(uint8_t*)0x7fff001fedf9 = 0x88;
    *(uint64_t*)0x7fff001fedf8 = v8336;

    // 0x1410f0f39: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x6b;
    *(uint8_t*)0x7fff001fee26 = 0xae;
    *(uint8_t*)0x7fff001fee25 = 0x4a;
    *(uint8_t*)0x7fff001fee24 = 0xcc;
    *(uint8_t*)0x7fff001fee23 = 0x71;
    *(uint8_t*)0x7fff001fee22 = 0x8b;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v8383;

    // 0x1410f0fd3: adc r9d, -1
    *(bytes<0>*)<sym> = t554;

    // 0x1410f0ff7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8590;

    // 0x1410f1042: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8653;

    // 0x1410f1056: shl r9d, 0xc
    *(bytes<0>*)<sym> = t555;

    // 0x1410f105e: or r15d, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x1410f10a1: cmp r10, rsi
    *(bytes<0>*)<sym> = v8609;

    // 0x1410f10a8: cmp rcx, rsi
    *(bytes<0>*)<sym> = v8670;

    // 0x1410f10c5: cmp r11, rdi
    *(bytes<0>*)<sym> = v8799;

    // 0x1410f10c8: adc r9d, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x1410f10d6: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t558;
    *(uint8_t*)0x7fff001fef2e = t559;
    *(uint8_t*)0x7fff001fef2d = t560;
    *(uint8_t*)0x7fff001fef2c = t561;
    *(uint8_t*)0x7fff001fef2b = t562;
    *(uint8_t*)0x7fff001fef2a = t563;
    *(uint8_t*)0x7fff001fef29 = t564;
    *(uint64_t*)0x7fff001fef28 = v8920;

    // 0x1410f10e3: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f111c: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t565;
    *(uint8_t*)0x7fff001fef36 = t566;
    *(uint8_t*)0x7fff001fef35 = t567;
    *(uint8_t*)0x7fff001fef34 = t568;
    *(uint8_t*)0x7fff001fef33 = t569;
    *(uint8_t*)0x7fff001fef32 = t570;
    *(uint8_t*)0x7fff001fef31 = t571;
    *(uint64_t*)0x7fff001fef30 = v9023;

    // 0x1410f1147: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t572;
    *(uint8_t*)0x7fff001fef3e = t573;
    *(uint8_t*)0x7fff001fef3d = t574;
    *(uint8_t*)0x7fff001fef3c = t575;
    *(uint8_t*)0x7fff001fef3b = t576;
    *(uint8_t*)0x7fff001fef3a = t577;
    *(uint8_t*)0x7fff001fef39 = t578;
    *(uint64_t*)0x7fff001fef38 = v9060;

    // 0x1410f11e6: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t579;
    *(uint8_t*)0x7fff001fef46 = t580;
    *(uint8_t*)0x7fff001fef45 = t581;
    *(uint8_t*)0x7fff001fef44 = t582;
    *(uint8_t*)0x7fff001fef43 = t583;
    *(uint8_t*)0x7fff001fef42 = t584;
    *(uint8_t*)0x7fff001fef41 = t585;
    *(uint64_t*)0x7fff001fef40 = v9214;

    // 0x1410f1205: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t586;
    *(uint8_t*)0x7fff001fef66 = t587;
    *(uint8_t*)0x7fff001fef65 = t588;
    *(uint8_t*)0x7fff001fef64 = t589;
    *(uint8_t*)0x7fff001fef63 = t590;
    *(uint8_t*)0x7fff001fef62 = t591;
    *(uint8_t*)0x7fff001fef61 = t592;
    *(uint64_t*)0x7fff001fef60 = v9249;

    // 0x1410f12e9: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t593;
    *(uint8_t*)0x7fff001fef9e = t594;
    *(uint8_t*)0x7fff001fef9d = t595;
    *(uint8_t*)0x7fff001fef9c = t596;
    *(uint8_t*)0x7fff001fef9b = t597;
    *(uint8_t*)0x7fff001fef9a = t598;
    *(uint8_t*)0x7fff001fef99 = t599;
    *(uint64_t*)0x7fff001fef98 = v9509;

    // 0x1410f12f3: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v9528;

    // 0x1410f1381: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t607;
    *(uint8_t*)0x7fff001fefde = t608;
    *(uint8_t*)0x7fff001fefdd = t609;
    *(uint8_t*)0x7fff001fefdc = t610;
    *(uint8_t*)0x7fff001fefdb = t611;
    *(uint8_t*)0x7fff001fefda = t612;
    *(uint8_t*)0x7fff001fefd9 = t613;
    *(uint64_t*)0x7fff001fefd8 = v9673;

    // 0x14040cca7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x14040ccac;

    // 0x14040ccb4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x14040ccb8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t614;
    *(uint8_t*)0x7fff001feff6 = t615;
    *(uint8_t*)0x7fff001feff5 = t616;
    *(uint8_t*)0x7fff001feff4 = t617;
    *(uint8_t*)0x7fff001feff3 = t618;
    *(uint8_t*)0x7fff001feff2 = t619;
    *(uint8_t*)0x7fff001feff1 = t620;
    *(uint64_t*)0x7fff001feff0 = v9956;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t621;
    *(uint8_t*)0x7fff001fefee = t622;
    *(uint8_t*)0x7fff001fefed = t623;
    *(uint8_t*)0x7fff001fefec = t624;
    *(uint8_t*)0x7fff001fefeb = t625;
    *(uint8_t*)0x7fff001fefea = t626;
    *(uint8_t*)0x7fff001fefe9 = t627;
    *(uint64_t*)0x7fff001fefe8 = v9964;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t628;
    *(uint8_t*)0x7fff001fefe6 = t629;
    *(uint8_t*)0x7fff001fefe5 = t630;
    *(uint8_t*)0x7fff001fefe4 = t631;
    *(uint8_t*)0x7fff001fefe3 = t632;
    *(uint8_t*)0x7fff001fefe2 = t633;
    *(uint8_t*)0x7fff001fefe1 = t634;
    *(uint64_t*)0x7fff001fefe0 = v9996;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t635;
    *(uint8_t*)0x7fff001fefde = t636;
    *(uint8_t*)0x7fff001fefdd = t637;
    *(uint8_t*)0x7fff001fefdc = t638;
    *(uint8_t*)0x7fff001fefdb = t639;
    *(uint8_t*)0x7fff001fefda = t640;
    *(uint8_t*)0x7fff001fefd9 = t641;
    *(uint64_t*)0x7fff001fefd8 = v9994;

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
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;
```
