# Devirtualized pseudocode — chain driver_14042982d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042982d` |
| seed | `0xfa6d2735e20da03d` |
| insns_emulated | `4000` |
| expected_insns | `1650` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1582 |
| raw mem_writes | 6009 |
| stmts after lifting | 3169 |
| constant-only writes before fold | 1659 |
| constant-only writes after fold  | 1659 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 980 |
| CSE duplicate RHS avoided | 87 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257aa
```

## CSE common sub-expressions

```
    t1 = (v3577 - v2887)
    t2 = (v3643 >> 0x28)
    t3 = (0x8 + v3564)
    t4 = (v3652 & v3654)
    t5 = zext<?>(v3671)
    t6 = (v3672 << 0x28)
    t7 = (v3656 - v2887)
    t8 = (v3700 + v3693)
    t9 = (v3708 - v3626)
   t10 = (v3626 + v2887)
   t11 = (v3823 - v2887)
   t12 = (v3825 + v3370)
   t13 = (v4156 ^ v4152)
   t14 = (v4158 * v4152)
   t15 = (v4169 >> 0x3c)
   t16 = (v4178 >> 0x20)
   t17 = (v4180 >> (zext<64>(extract<7:0>(v4171)) & 0x3f))
   t18 = (v4187 ^ v4165)
   t19 = (v4203 ^ v4201)
   t20 = (v4205 * v4201)
   t21 = (v4216 >> 0x3c)
   t22 = (v4225 >> 0x20)
   t23 = (v4227 >> (zext<64>(extract<7:0>(v4218)) & 0x3f))
   t24 = (v4194 * v4152)
   t25 = (v4234 ^ v4212)
   t26 = (v4245 * v4201)
   t27 = (v4241 ^ v4252)
   t28 = (v4265 ^ v4263)
   t29 = (v4267 * v4263)
   t30 = (v4278 >> 0x3c)
   t31 = (v4287 >> 0x20)
   t32 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t33 = (v4303 ^ v4256)
   t34 = (v4296 ^ v4274)
   t35 = (v4312 * v4263)
   t36 = (v4319 ^ v4252)
   t37 = (v4341 ^ v4323)
   t38 = (v4364 - v4154)
   t39 = (v4343 | v4305)
   t40 = concat(0x0, ((v4386 == 1) ? 0x1 : 0x0))
   t41 = (v4392 ^ v4390)
   t42 = (v4394 * v4390)
   t43 = (v4405 >> 0x3c)
   t44 = (v4414 >> 0x20)
   t45 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
   t46 = (v4423 ^ v4401)
   t47 = (v4430 * v4390)
   t48 = (v4437 ^ v4252)
   t49 = concat(0x0, ((v4456 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4488)
   t51 = (v4366 * v4489)
   t52 = (v2887 - v4154)
   t53 = (v4513 - v4496)
   t54 = (v4535 - v4154)
   t55 = (v4537 - v4496)
   t56 = (v4551 + v4558)
   t57 = (v4566 - v4531)
   t58 = (v4582 + v4574)
   t59 = (v4594 + v4558)
   t60 = (v4496 + v4545)
   t61 = (v4609 + v4531)
   t62 = (v4601 - v4531)
   t63 = (v4611 + v4629)
   t64 = (v4619 - v4629)
   t65 = (v4649 + v4641)
   t66 = (v5017 * v4905)
   t67 = (v5030 - v5024)
   t68 = (v5045 + v5037)
   t69 = (v5055 + v5024)
   t70 = (v5069 - v5059)
   t71 = (v5084 + v5076)
   t72 = (v5100 - v5059)
   t73 = (v5107 - v5094)
   t74 = (v5123 + v5115)
   t75 = (v5059 + v4895)
   t76 = (v5133 + v5094)
   t77 = (v6043 ^ v6039)
   t78 = (v6045 * v6039)
   t79 = (v6056 >> 0x3c)
   t80 = (v6065 >> 0x20)
   t81 = (v6067 >> (zext<64>(extract<7:0>(v6058)) & 0x3f))
   t82 = (v6074 ^ v6052)
   t83 = (v6088 ^ v6090)
   t84 = (v6092 * v6090)
   t85 = (v6103 >> 0x3c)
   t86 = (v6112 >> 0x20)
   t87 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
   t88 = (v6081 * v6039)
   t89 = (v6121 ^ v6099)
   t90 = (v6132 * v6090)
   t91 = (v6139 ^ v6128)
   t92 = (v6152 ^ v6150)
   t93 = (v6156 * v6150)
   t94 = (v6167 >> 0x3c)
   t95 = (v6176 >> 0x20)
   t96 = (v6178 >> (zext<64>(extract<7:0>(v6169)) & 0x3f))
   t97 = (v6192 ^ v6143)
   t98 = (v6185 ^ v6163)
   t99 = (v6201 * v6150)
  t100 = (v6208 ^ v6128)
  t101 = (v6219 ^ v6212)
  t102 = (v6221 | v6194)
  t103 = (v6237 ^ v6235)
  t104 = (v6239 * v6235)
  t105 = (v6250 >> 0x3c)
  t106 = (v6259 >> 0x20)
  t107 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
  t108 = (v6268 ^ v6246)
  t109 = (v6275 * v6235)
  t110 = (v6282 ^ v6128)
  t111 = (v6293 ^ v6286)
  t112 = (v6295 | v6228)
  t113 = concat(0x0, ((v6317 == 0) ? 0x1 : 0x0))
  t114 = (v6345 ^ v6343)
  t115 = (v6347 * v6343)
  t116 = (v6358 >> 0x3c)
  t117 = (v6367 >> 0x20)
  t118 = (v6369 >> (zext<64>(extract<7:0>(v6360)) & 0x3f))
  t119 = (v6376 ^ v6354)
  t120 = (v6383 * v6343)
  t121 = (v6390 ^ v4252)
  t122 = (v6426 + v6418)
  t123 = (v6428 * v4489)
  t124 = (v6655 - v6480)
  t125 = (v6848 - v6480)
  t126 = (v6850 - v6669)
  t127 = (v6868 + v6858)
  t128 = (v7110 + v6480)
  t129 = (v7147 - v7145)
  t130 = (v7365 - v6480)
  t131 = (v7367 - v6866)
  t132 = (v7383 - v7170)
  t133 = (v7399 + v7391)
  t134 = (v7145 + v7413)
  t135 = (v7465 - v7415)
  t136 = (v7814 - v6480)
  t137 = (v7816 - v6866)
  t138 = (v7832 - v7170)
  t139 = (v7864 + v7856)
  t140 = (v6480 + v2803)
  t141 = (v7874 + v7110)
  t142 = (v7882 + v7413)
  t143 = (v7898 + v7910)
  t144 = (v7943 & v7939)
  t145 = (v7945 + v7945)
  t146 = (v7939 + v7941)
  t147 = (v7960 - v7952)
  t148 = (v7980 & v7978)
  t149 = (v7968 & v7978)
  t150 = (v7996 >> 0x2a)
  t151 = (v7941 >> 0x29)
  t152 = zext<?>(v8012)
  t153 = (v7970 & v7978)
  t154 = concat(0x0, (((~(v8036) & ~(v8040)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v8044)
  t156 = zext<?>(v8060)
  t157 = zext<?>(v8069)
  t158 = zext<?>(v8078)
  t159 = (v8079 << 0x2a)
  t160 = (v8087 | v8020)
  t161 = (v8103 - v8094)
  t162 = (v8101 * v8119)
  t163 = (v8121 - v8125)
  t164 = (v8133 * v4489)
  t165 = (v8105 - v8147)
  t166 = (v8165 - v8125)
  t167 = (v8167 - v8141)
  t168 = (v8119 * v8163)
  t169 = (v8183 - v8125)
  t170 = (v8219 - v8145)
  t171 = -(v8125)
  t172 = (v8237 - v8145)
  t173 = (v8279 - v8145)
  t174 = (v8227 + v8125)
  t175 = (v8229 - v8303)
  t176 = (v8245 - v8303)
  t177 = (v8287 - v8303)
  t178 = (v8155 - v8303)
  t179 = (v8295 + v8303)
  t180 = (v8359 - v8392)
  t181 = (v8367 - v8392)
  t182 = (v8375 + v8392)
  t183 = (v8508 - v8510)
  t184 = (v8500 ^ v3019)
  t185 = (v8524 - v8510)
  t186 = (v8542 - v8520)
  t187 = (v8510 + v8562)
  t188 = -(v8562)
  t189 = (v8661 & v8663)
  t190 = (v8617 + v8187)
  t191 = (v8703 - v8686)
  t192 = (v8707 & v8663)
  t193 = (v8705 >> 0x28)
  t194 = zext<?>(v8772)
  t195 = zext<?>(v8781)
  t196 = zext<?>(v8807)
  t197 = zext<?>(v8824)
  t198 = (v8833 << 0x28)
  t199 = (v8835 | v8715)
  t200 = (v8842 >> 0x3d)
  t201 = (v8738 - v8849)
  t202 = (v8922 + v8849)
  t203 = (v8715 >> 0x9)
  t204 = (v8825 << 0x1f)
  t205 = (v9140 | v9133)
  t206 = (v9156 | v9154)
  t207 = (v9165 - v9158)
  t208 = (v9222 - v9126)
  t209 = (v9167 + v9147)
  t210 = (v9147 + v9154)
  t211 = (v9265 & v9273)
  t212 = concat(0x0, ((v9291 == 1) ? 0x1 : 0x0))
  t213 = (v9246 & v9273)
  t214 = (v9299 & v9273)
  t215 = zext<?>(v9323)
  t216 = zext<?>(v9340)
  t217 = (v9341 << 0x28)
  t218 = (v9308 - v9238)
  t219 = (v9373 + v9366)
  t220 = (v9458 ^ v9454)
  t221 = (v9460 * v9454)
  t222 = (v9471 >> 0x3c)
  t223 = (v9480 >> 0x20)
  t224 = (v9482 >> (zext<64>(extract<7:0>(v9473)) & 0x3f))
  t225 = (v9489 ^ v9467)
  t226 = (v9506 * v9454)
  t227 = (v9517 - v9456)
  t228 = (v9531 | v9533)
  t229 = (v9558 | v8385)
  t230 = (v9521 * v9565)
  t231 = (v9583 + v9519)
  t232 = (v9519 ^ v9606)
  t233 = (v9608 * v9606)
  t234 = (v9619 >> 0x3c)
  t235 = (v9628 >> 0x20)
  t236 = (v9630 >> (zext<64>(extract<7:0>(v9621)) & 0x3f))
  t237 = (v9637 ^ v9615)
  t238 = (v9644 * v9606)
  t239 = (v9651 ^ v9513)
  t240 = (v9662 ^ v9655)
  t241 = (v9671 + v9664)
  t242 = (v9685 & v9687)
  t243 = (v9673 + v9448)
  t244 = (v9696 & v9687)
  t245 = (v9673 >> 0x2a)
  t246 = zext<?>(v9742)
  t247 = (v9743 << 0x2a)
  t248 = (v9751 | v9698)
  t249 = (v9767 * v9758)
  t250 = (v9769 - v9707)
  t251 = (v9781 * v9529)
  t252 = (v9801 - v9793)
  t253 = (v9793 + v9707)
  t254 = -(v9815)
  t255 = (v9813 + v9827)
  t256 = (v9805 - v9827)
  t257 = (v9817 - v9827)
  t258 = (v9897 + v9859)
  t259 = (v9924 & v9936)
  t260 = (v9913 >> 0x2a)
  t261 = zext<?>(v9972)
  t262 = zext<?>(v9988)
  t263 = zext<?>(v10012)
  t264 = (v10013 << 0x2a)
  t265 = -(v10089)
  t266 = (v10107 - v10089)
  t267 = (v10099 - v10117)
  t268 = (v10089 + v10133)
  t269 = -(v10133)
  t270 = (v10180 ^ v9655)
  t271 = (v10189 + v10182)
  t272 = (v10199 & v9936)
  t273 = (v10208 + v10191)
  t274 = (v10210 & v9936)
  t275 = (v10191 >> 0x2a)
  t276 = zext<?>(v10282)
  t277 = (v10283 << 0x2a)
  t278 = (v10291 | v10225)
  t279 = (v10298 * v10305)
  t280 = (v10307 - v10319)
  t281 = (v10321 + v10259)
  t282 = (v10329 * v4489)
  t283 = (v10319 + v10337)
  t284 = (v10313 - v10341)
  t285 = (v10343 + v10259)
  t286 = (v10259 - v10359)
  t287 = (v10371 - v10231)
  t288 = (v10396 + v10373)
  t289 = (v10315 + v10363)
  t290 = (v10412 - v10341)
  t291 = (v10432 - v10337)
  t292 = (v10460 - v10319)
  t293 = (v10462 + v4047)
  t294 = (v10363 + v10240)
  t295 = (v10470 - v10337)
  t296 = (v10486 - v10337)
  t297 = (v10359 + v10341)
  t298 = (v10518 - v10456)
  t299 = (v10526 - v10456)
  t300 = (v10534 + v10456)
  t301 = (v10588 + v10580)
  t302 = (v10619 - v10028)
  t303 = (v10612 - v10028)
  t304 = (v10651 + v10643)
  t305 = (v10707 - v10709)
  t306 = (v10719 + v10709)
  t307 = (v10731 - v10733)
  t308 = (v10735 * v9565)
  t309 = (v10743 + v10733)
  t310 = concat(extract<63:8>(v10705), 0x1)
  t311 = concat(extract<63:8>(v10705), 0x0)
  t312 = (v10990 + v6394)
  t313 = (v10998 * v11016)
  t314 = (v10988 - v11018)
  t315 = (v11008 + v11044)
  t316 = (v11074 + v7796)
  t317 = (v11090 - v11066)
  t318 = (v11114 + v11106)
  t319 = (v11132 + v11124)
  t320 = (v11218 * v11016)
  t321 = -(v11220)
  t322 = (v11232 + v11224)
  t323 = (v11224 - v11242)
  t324 = (v11216 + v11246)
  t325 = (v11274 + v11266)
  t326 = (v11266 - v11284)
  t327 = (v11288 + v11294)
  t328 = (v11322 + v11314)
  t329 = (v11336 + v11344)
  t330 = (v11346 + 0x6c2fb)
  t331 = (v11366 + v11220)
  t332 = (v11374 + v11242)
  t333 = (v11390 + v11284)
  t334 = (v11430 + v11422)
  t335 = (v11432 + v10792)
  t336 = (v11614 * v11612)
  t337 = (v11620 >> 0x20)
  t338 = (v11629 >> 0x3c)
  t339 = (v11622 >> (zext<64>(extract<7:0>(v11631)) & 0x3f))
  t340 = (v11638 ^ v11616)
  t341 = (v11647 * v11612)
  t342 = (v11654 ^ v11608)
  t343 = (v11610 << 0x30)
  t344 = (v11665 | v11504)
  t345 = (v11679 * v11658)
  t346 = -(v11681)
  t347 = (v11697 * v11658)
  t348 = (v11703 ^ v11608)
  t349 = (v11705 ^ v11699)
  t350 = (v11719 * v11658)
  t351 = (v11725 - v11721)
  t352 = extract<63:56>(v2048)
  t353 = extract<55:48>(v2048)
  t354 = extract<47:40>(v2048)
  t355 = extract<39:32>(v2048)
  t356 = extract<31:24>(v2048)
  t357 = extract<23:16>(v2048)
  t358 = extract<15:8>(v2048)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2058)
  t374 = extract<55:48>(v2058)
  t375 = extract<47:40>(v2058)
  t376 = extract<39:32>(v2058)
  t377 = extract<31:24>(v2058)
  t378 = extract<23:16>(v2058)
  t379 = extract<15:8>(v2058)
  t380 = extract<63:56>(v2056)
  t381 = extract<55:48>(v2056)
  t382 = extract<47:40>(v2056)
  t383 = extract<39:32>(v2056)
  t384 = extract<31:24>(v2056)
  t385 = extract<23:16>(v2056)
  t386 = extract<15:8>(v2056)
  t387 = extract<63:56>(v2051)
  t388 = extract<55:48>(v2051)
  t389 = extract<47:40>(v2051)
  t390 = extract<39:32>(v2051)
  t391 = extract<31:24>(v2051)
  t392 = extract<23:16>(v2051)
  t393 = extract<15:8>(v2051)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2055)
  t402 = extract<55:48>(v2055)
  t403 = extract<47:40>(v2055)
  t404 = extract<39:32>(v2055)
  t405 = extract<31:24>(v2055)
  t406 = extract<23:16>(v2055)
  t407 = extract<15:8>(v2055)
  t408 = extract<63:56>(v2057)
  t409 = extract<55:48>(v2057)
  t410 = extract<47:40>(v2057)
  t411 = extract<39:32>(v2057)
  t412 = extract<31:24>(v2057)
  t413 = extract<23:16>(v2057)
  t414 = extract<15:8>(v2057)
  t415 = extract<63:56>(v2403)
  t416 = extract<55:48>(v2403)
  t417 = extract<47:40>(v2403)
  t418 = extract<39:32>(v2403)
  t419 = extract<31:24>(v2403)
  t420 = extract<23:16>(v2403)
  t421 = extract<15:8>(v2403)
  t422 = extract<63:56>(v2059)
  t423 = extract<55:48>(v2059)
  t424 = extract<47:40>(v2059)
  t425 = extract<39:32>(v2059)
  t426 = extract<31:24>(v2059)
  t427 = extract<23:16>(v2059)
  t428 = extract<15:8>(v2059)
  t429 = extract<63:56>(v2049)
  t430 = extract<55:48>(v2049)
  t431 = extract<47:40>(v2049)
  t432 = extract<39:32>(v2049)
  t433 = extract<31:24>(v2049)
  t434 = extract<23:16>(v2049)
  t435 = extract<15:8>(v2049)
  t436 = extract<63:56>(v2816)
  t437 = extract<55:48>(v2816)
  t438 = extract<47:40>(v2816)
  t439 = extract<39:32>(v2816)
  t440 = extract<31:24>(v2816)
  t441 = extract<23:16>(v2816)
  t442 = extract<15:8>(v2816)
  t443 = extract<63:56>(v2829)
  t444 = extract<55:48>(v2829)
  t445 = extract<47:40>(v2829)
  t446 = extract<39:32>(v2829)
  t447 = extract<31:24>(v2829)
  t448 = extract<23:16>(v2829)
  t449 = extract<15:8>(v2829)
  t450 = extract<63:56>(v2919)
  t451 = extract<55:48>(v2919)
  t452 = extract<47:40>(v2919)
  t453 = extract<39:32>(v2919)
  t454 = extract<31:24>(v2919)
  t455 = extract<23:16>(v2919)
  t456 = extract<15:8>(v2919)
  t457 = extract<63:56>(v2978)
  t458 = extract<55:48>(v2978)
  t459 = extract<47:40>(v2978)
  t460 = extract<39:32>(v2978)
  t461 = extract<31:24>(v2978)
  t462 = extract<23:16>(v2978)
  t463 = extract<15:8>(v2978)
  t464 = extract<63:56>(v3004)
  t465 = extract<55:48>(v3004)
  t466 = extract<47:40>(v3004)
  t467 = extract<39:32>(v3004)
  t468 = extract<31:24>(v3004)
  t469 = extract<23:16>(v3004)
  t470 = extract<15:8>(v3004)
  t471 = extract<63:56>(v3019)
  t472 = extract<55:48>(v3019)
  t473 = extract<47:40>(v3019)
  t474 = extract<39:32>(v3019)
  t475 = extract<31:24>(v3019)
  t476 = extract<23:16>(v3019)
  t477 = extract<15:8>(v3019)
  t478 = extract<63:56>(v3032)
  t479 = extract<55:48>(v3032)
  t480 = extract<47:40>(v3032)
  t481 = extract<39:32>(v3032)
  t482 = extract<31:24>(v3032)
  t483 = extract<23:16>(v3032)
  t484 = extract<15:8>(v3032)
  t485 = extract<63:56>(v2963)
  t486 = extract<55:48>(v2963)
  t487 = extract<47:40>(v2963)
  t488 = extract<39:32>(v2963)
  t489 = extract<31:24>(v2963)
  t490 = extract<23:16>(v2963)
  t491 = extract<15:8>(v2963)
  t492 = extract<63:56>(v3017)
  t493 = extract<55:48>(v3017)
  t494 = extract<47:40>(v3017)
  t495 = extract<39:32>(v3017)
  t496 = extract<31:24>(v3017)
  t497 = extract<23:16>(v3017)
  t498 = extract<15:8>(v3017)
  t499 = (v3656 - 0x8)
  t500 = (extract<31:0>(v3645) + zext<?>(v3665))
  t501 = extract<63:56>(v4252)
  t502 = extract<55:48>(v4252)
  t503 = extract<47:40>(v4252)
  t504 = extract<39:32>(v4252)
  t505 = extract<31:24>(v4252)
  t506 = extract<23:16>(v4252)
  t507 = extract<15:8>(v4252)
  t508 = (v4441 - v4448)
  t509 = (extract<31:0>(v4486) & extract<31:0>(v4388))
  t510 = extract<63:56>(v4489)
  t511 = extract<55:48>(v4489)
  t512 = extract<47:40>(v4489)
  t513 = extract<39:32>(v4489)
  t514 = extract<31:24>(v4488)
  t515 = extract<23:16>(v4488)
  t516 = extract<15:8>(v4488)
  t517 = extract<63:56>(v5141)
  t518 = extract<55:48>(v5141)
  t519 = extract<47:40>(v5141)
  t520 = extract<39:32>(v5141)
  t521 = extract<31:24>(v5141)
  t522 = extract<23:16>(v5141)
  t523 = extract<15:8>(v5141)
  t524 = extract<63:56>(v6394)
  t525 = extract<55:48>(v6394)
  t526 = extract<47:40>(v6394)
  t527 = extract<39:32>(v6394)
  t528 = extract<31:24>(v6394)
  t529 = extract<23:16>(v6394)
  t530 = extract<15:8>(v6394)
  t531 = extract<63:56>(v7110)
  t532 = extract<55:48>(v7110)
  t533 = extract<47:40>(v7110)
  t534 = extract<39:32>(v7110)
  t535 = extract<31:24>(v7110)
  t536 = extract<23:16>(v7110)
  t537 = extract<15:8>(v7110)
  t538 = extract<63:56>(v6866)
  t539 = extract<55:48>(v6866)
  t540 = extract<47:40>(v6866)
  t541 = extract<39:32>(v6866)
  t542 = extract<31:24>(v6866)
  t543 = extract<23:16>(v6866)
  t544 = extract<15:8>(v6866)
  t545 = extract<63:56>(v7920)
  t546 = extract<55:48>(v7920)
  t547 = extract<47:40>(v7920)
  t548 = extract<39:32>(v7920)
  t549 = extract<31:24>(v7920)
  t550 = extract<23:16>(v7920)
  t551 = extract<15:8>(v7920)
  t552 = (extract<31:0>(v8005) & 0x1e36b4)
  t553 = (v8020 - v7989)
  t554 = (extract<31:0>(v8042) | v8012)
  t555 = (v7989 - v7982)
  t556 = (extract<31:0>(v7998) + zext<?>(v8054))
  t557 = (v8060 - v8044)
  t558 = (v8069 + 0x2f1b5a)
  t559 = extract<63:56>(v8470)
  t560 = extract<55:48>(v8470)
  t561 = extract<47:40>(v8470)
  t562 = extract<39:32>(v8470)
  t563 = extract<31:24>(v8470)
  t564 = extract<23:16>(v8470)
  t565 = extract<15:8>(v8470)
  t566 = extract<63:56>(v8524)
  t567 = extract<55:48>(v8524)
  t568 = extract<47:40>(v8524)
  t569 = extract<39:32>(v8524)
  t570 = extract<31:24>(v8524)
  t571 = extract<23:16>(v8524)
  t572 = extract<15:8>(v8524)
  t573 = extract<63:56>(v8590)
  t574 = extract<55:48>(v8590)
  t575 = extract<47:40>(v8590)
  t576 = extract<39:32>(v8590)
  t577 = extract<31:24>(v8590)
  t578 = extract<23:16>(v8590)
  t579 = extract<15:8>(v8590)
  t580 = (0x60 + extract<31:0>(v8729))
  t581 = (v8772 + 0x9eeb73)
  t582 = (v8715 - v8665)
  t583 = (v8781 + zext<?>(v8801))
  t584 = (v8807 - 0xc0)
  t585 = extract<63:56>(v8926)
  t586 = extract<55:48>(v8926)
  t587 = extract<47:40>(v8926)
  t588 = extract<39:32>(v8926)
  t589 = extract<31:24>(v8926)
  t590 = extract<23:16>(v8926)
  t591 = extract<15:8>(v8926)
  t592 = (v9275 - v9154)
  t593 = (v9308 - v9301)
  t594 = (extract<31:0>(v9297) + zext<?>(v9317))
  t595 = (v9275 - v9301)
  t596 = (v9323 - zext<?>(v9334))
  t597 = extract<63:56>(v9565)
  t598 = extract<55:48>(v9565)
  t599 = extract<47:40>(v9565)
  t600 = extract<39:32>(v9565)
  t601 = extract<31:24>(v9565)
  t602 = extract<23:16>(v9565)
  t603 = extract<15:8>(v9565)
  t604 = extract<63:56>(v9587)
  t605 = extract<55:48>(v9587)
  t606 = extract<47:40>(v9587)
  t607 = extract<39:32>(v9587)
  t608 = extract<31:24>(v9587)
  t609 = extract<23:16>(v9587)
  t610 = extract<15:8>(v9587)
  t611 = (v9698 - v9689)
  t612 = ((extract<31:0>(v9727) + 0x1f) + zext<?>(v9736))
  t613 = extract<31:0>(v9952)
  t614 = (extract<31:0>(v9952) + zext<?>(v9982))
  t615 = (v9988 - (v9972 + zext<?>(v10006)))
  t616 = extract<63:56>(v10161)
  t617 = extract<55:48>(v10161)
  t618 = extract<47:40>(v10161)
  t619 = extract<39:32>(v10161)
  t620 = extract<31:24>(v10161)
  t621 = extract<23:16>(v10161)
  t622 = extract<15:8>(v10161)
  t623 = (v10225 - v10201)
  t624 = ((extract<31:0>(v10267) + 0x1f) + zext<?>(v10276))
  t625 = extract<63:56>(v10792)
  t626 = extract<55:48>(v10792)
  t627 = extract<47:40>(v10792)
  t628 = extract<39:32>(v10792)
  t629 = extract<31:24>(v10792)
  t630 = extract<23:16>(v10792)
  t631 = extract<15:8>(v10792)
  t632 = extract<63:56>(v10805)
  t633 = extract<55:48>(v10805)
  t634 = extract<47:40>(v10805)
  t635 = extract<39:32>(v10805)
  t636 = extract<31:24>(v10805)
  t637 = extract<23:16>(v10805)
  t638 = extract<15:8>(v10805)
  t639 = extract<63:56>(v10818)
  t640 = extract<55:48>(v10818)
  t641 = extract<47:40>(v10818)
  t642 = extract<39:32>(v10818)
  t643 = extract<31:24>(v10818)
  t644 = extract<23:16>(v10818)
  t645 = extract<15:8>(v10818)
  t646 = extract<63:56>(v10831)
  t647 = extract<55:48>(v10831)
  t648 = extract<47:40>(v10831)
  t649 = extract<39:32>(v10831)
  t650 = extract<31:24>(v10831)
  t651 = extract<23:16>(v10831)
  t652 = extract<15:8>(v10831)
  t653 = extract<63:56>(v10857)
  t654 = extract<55:48>(v10857)
  t655 = extract<47:40>(v10857)
  t656 = extract<39:32>(v10857)
  t657 = extract<31:24>(v10857)
  t658 = extract<23:16>(v10857)
  t659 = extract<15:8>(v10857)
  t660 = extract<63:56>(v9901)
  t661 = extract<55:48>(v9901)
  t662 = extract<47:40>(v9901)
  t663 = extract<39:32>(v9901)
  t664 = extract<31:24>(v9901)
  t665 = extract<23:16>(v9901)
  t666 = extract<15:8>(v9901)
  t667 = extract<63:56>(v10881)
  t668 = extract<55:48>(v10881)
  t669 = extract<47:40>(v10881)
  t670 = extract<39:32>(v10881)
  t671 = extract<31:24>(v10881)
  t672 = extract<23:16>(v10881)
  t673 = extract<15:8>(v10881)
  t674 = extract<63:56>(v10602)
  t675 = extract<55:48>(v10602)
  t676 = extract<47:40>(v10602)
  t677 = extract<39:32>(v10602)
  t678 = extract<31:24>(v10602)
  t679 = extract<23:16>(v10602)
  t680 = extract<15:8>(v10602)
  t681 = extract<63:56>(v10705)
  t682 = extract<55:48>(v10705)
  t683 = extract<47:40>(v10705)
  t684 = extract<39:32>(v10705)
  t685 = extract<31:24>(v10705)
  t686 = extract<23:16>(v10705)
  t687 = extract<15:8>(v10705)
  t688 = extract<63:56>(v10723)
  t689 = extract<55:48>(v10723)
  t690 = extract<47:40>(v10723)
  t691 = extract<39:32>(v10723)
  t692 = extract<31:24>(v10723)
  t693 = extract<23:16>(v10723)
  t694 = extract<15:8>(v10723)
  t695 = extract<63:56>(v10765)
  t696 = extract<55:48>(v10765)
  t697 = extract<47:40>(v10765)
  t698 = extract<39:32>(v10765)
  t699 = extract<31:24>(v10765)
  t700 = extract<23:16>(v10765)
  t701 = extract<15:8>(v10765)
  t702 = extract<63:56>(v11146)
  t703 = extract<55:48>(v11146)
  t704 = extract<47:40>(v11146)
  t705 = extract<39:32>(v11146)
  t706 = extract<31:24>(v11146)
  t707 = extract<23:16>(v11146)
  t708 = extract<15:8>(v11146)
  t709 = extract<63:56>(v11494)
  t710 = extract<55:48>(v11494)
  t711 = extract<47:40>(v11494)
  t712 = extract<39:32>(v11494)
  t713 = extract<31:24>(v11494)
  t714 = extract<23:16>(v11494)
  t715 = extract<15:8>(v11494)
  t716 = extract<63:56>(v11526)
  t717 = extract<55:48>(v11526)
  t718 = extract<47:40>(v11526)
  t719 = extract<39:32>(v11526)
  t720 = extract<31:24>(v11526)
  t721 = extract<23:16>(v11526)
  t722 = extract<15:8>(v11526)
  t723 = extract<63:56>(v11524)
  t724 = extract<55:48>(v11524)
  t725 = extract<47:40>(v11524)
  t726 = extract<39:32>(v11524)
  t727 = extract<31:24>(v11524)
  t728 = extract<23:16>(v11524)
  t729 = extract<15:8>(v11524)
  t730 = extract<7:0>(v11672)
  t731 = (0x2 * extract<7:0>(v11672))
  t732 = (0x3 * extract<7:0>(v11672))
  t733 = (0x4 * extract<7:0>(v11672))
  t734 = (0x5 * extract<7:0>(v11672))
  t735 = (0x6 * extract<7:0>(v11672))
  t736 = (0x7 * extract<7:0>(v11672))
  t737 = (0x8 * extract<7:0>(v11672))
  t738 = (0x9 * extract<7:0>(v11672))
  t739 = (0xa * extract<7:0>(v11672))
  t740 = (0xb * extract<7:0>(v11672))
  t741 = (0xc * extract<7:0>(v11672))
  t742 = (0xd * extract<7:0>(v11672))
  t743 = (0xe * extract<7:0>(v11672))
  t744 = (0xf * extract<7:0>(v11672))
  t745 = (0x10 * extract<7:0>(v11672))
  t746 = (0x11 * extract<7:0>(v11672))
  t747 = (0x12 * extract<7:0>(v11672))
  t748 = (0x13 * extract<7:0>(v11672))
  t749 = (0x14 * extract<7:0>(v11672))
  t750 = (0x15 * extract<7:0>(v11672))
  t751 = (0x16 * extract<7:0>(v11672))
  t752 = (0x17 * extract<7:0>(v11672))
  t753 = (0x18 * extract<7:0>(v11672))
  t754 = (0x19 * extract<7:0>(v11672))
  t755 = (0x1a * extract<7:0>(v11672))
  t756 = (0x1b * extract<7:0>(v11672))
  t757 = (0x1c * extract<7:0>(v11672))
  t758 = (0x1d * extract<7:0>(v11672))
  t759 = (0x1e * extract<7:0>(v11672))
  t760 = (0x1f * extract<7:0>(v11672))
  t761 = (0x20 * extract<7:0>(v11672))
  t762 = (0x21 * extract<7:0>(v11672))
  t763 = (0x22 * extract<7:0>(v11672))
  t764 = (0x23 * extract<7:0>(v11672))
  t765 = (0x24 * extract<7:0>(v11672))
  t766 = (0x25 * extract<7:0>(v11672))
  t767 = (0x26 * extract<7:0>(v11672))
  t768 = (0x27 * extract<7:0>(v11672))
  t769 = (0x28 * extract<7:0>(v11672))
  t770 = (0x29 * extract<7:0>(v11672))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141caeb6d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142187deb: mov rbp, rsp
    rbp = v2770;

    // 0x142187dfc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142187e07: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142187e10: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142187e28: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142187e30: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142187e60: mov rax, r10
    rax = v2887;

    // 0x142187e66: mov rdx, rax
    rdx = v2891;

    // 0x142187e79: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x142187e85: imul rsi, r11
    rsi = v2911;

    // 0x142187e96: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142187e9e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142187eaa: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142187eb9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142187ec5: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142187ed4: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x142187edc: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x142187eeb: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142187f15: mov rdx, rax
    rdx = v2891;

    // 0x142187f28: imul rsi, r11
    rsi = v3079;

    // 0x142187f4d: mov rdx, rax
    rdx = v2891;

    // 0x142187f60: imul rsi, r11
    rsi = v3141;

    // 0x142187f85: mov rdx, rax
    rdx = v2891;

    // 0x142187f98: imul rsi, r11
    rsi = v3203;

    // 0x142187fbd: mov rdx, rax
    rdx = v2891;

    // 0x142187fd0: imul rsi, r11
    rsi = v3265;

    // 0x142187ff5: mov rdx, rax
    rdx = v2891;

    // 0x142188008: imul rsi, r11
    rsi = v3327;

    // 0x14218800c: mov rdi, r11
    rdi = v2885;

    // 0x142188023: mov r11, rbx
    r11 = v3017;

    // 0x142188074: mov r8, rdi
    r8 = v3339;

    // 0x14218807b: imul rdx, rdi
    rdx = v3402;

    // 0x142188090: mov rdx, r10
    rdx = v2887;

    // 0x142188093: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2965;

    // 0x1421880aa: imul rsi, r8
    rsi = v3506;

    // 0x1421880be: mov r14, r9
    r14 = v2857;

    // 0x1421880e2: mov rbx, r13
    rbx = v2963;

    // 0x1421880ec: mov rdx, r13
    rdx = v2963;

    // 0x1421880ef: sub rdx, r10
    rdx = t1;

    // 0x1421880f2: mov rsi, r15
    rsi = v3562;

    // 0x14218811e: imul rdx, r8
    rdx = v3579;

    // 0x142188122: mov r13, r8
    r13 = v3624;

    // 0x142188129: mov rdi, rbx
    rdi = v3564;

    // 0x14218812c: shr rdi, 0x28
    rdi = t2;

    // 0x142188130: lea r8, [rbx + 8]
    r8 = t3;

    // 0x14218813e: and r8, rbx
    r8 = t4;

    // 0x142188145: adc edi, 0
    rdi = t5;

    // 0x142188156: shl rdi, 0x28
    rdi = t6;

    // 0x14218815a: sub r8, r10
    r8 = t7;

    // 0x14218815d: add r8, rdi
    r8 = t8;

    // 0x142188160: mov rax, qword ptr [rsi + r10]
    rax = v3420;

    // 0x14218816b: sub r8, rdx
    r8 = t9;

    // 0x14218816e: lea rax, [rdx + r10]
    rax = t10;

    // 0x14218817a: mov rsi, rax
    rsi = v3743;

    // 0x14218817d: mov r8, rax
    r8 = v3743;

    // 0x142188192: mov rax, rsi
    rax = v3760;

    // 0x142188198: mov rcx, rax
    rcx = v3771;

    // 0x1421881c6: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3004;

    // 0x1421881cd: sub r12, r10
    r12 = t11;

    // 0x1421881d0: add r12, r11
    r12 = t12;

    // 0x1421881d7: add rax, rcx
    rax = v3776;

    // 0x1421881e6: lea rdi, [rax + rcx]
    rdi = v3861;

    // 0x142188204: lea r9, [rax + rcx]
    r9 = v3882;

    // 0x142188208: mov rcx, r9
    rcx = v3884;

    // 0x142188214: mov r8, rax
    r8 = v3845;

    // 0x142188226: mov r11, rbx
    r11 = v3654;

    // 0x142188280: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2965;

    // 0x1421882a7: imul rsi, r13
    rsi = v4105;

    // 0x1421882c5: mov r13, qword ptr [rbp - 0x30]
    r13 = v2816;

    // 0x1421882c9: mov r9, r13
    r9 = v4154;

    // 0x1421882cc: xor r9, r8
    r9 = t13;

    // 0x1421882cf: imul r9, r8
    r9 = t14;

    // 0x1421882d3: mov rcx, r9
    rcx = v4165;

    // 0x1421882d6: shr rcx, 0x3c
    rcx = t15;

    // 0x1421882da: mov rdi, r9
    rdi = v4165;

    // 0x1421882dd: shr rdi, 0x20
    rdi = t16;

    // 0x1421882e1: shr rdi, cl
    rdi = t17;

    // 0x1421882e4: xor rdi, r9
    rdi = t18;

    // 0x1421882f1: mov r11, r13
    r11 = v4154;

    // 0x1421882f4: xor r11, r9
    r11 = t19;

    // 0x1421882f7: imul r11, r9
    r11 = t20;

    // 0x1421882fb: mov rcx, r11
    rcx = v4212;

    // 0x1421882fe: shr rcx, 0x3c
    rcx = t21;

    // 0x142188302: mov rax, r11
    rax = v4212;

    // 0x142188305: shr rax, 0x20
    rax = t22;

    // 0x142188309: shr rax, cl
    rax = t23;

    // 0x14218830c: imul rdi, r8
    rdi = t24;

    // 0x142188310: xor rax, r11
    rax = t25;

    // 0x142188313: imul rax, r9
    rax = t26;

    // 0x142188317: xor rdi, rax
    rdi = t27;

    // 0x142188324: mov r9, r13
    r9 = v4154;

    // 0x142188327: xor r9, r8
    r9 = t28;

    // 0x14218832a: imul r9, r8
    r9 = t29;

    // 0x14218832e: mov rcx, r9
    rcx = v4274;

    // 0x142188331: shr rcx, 0x3c
    rcx = t30;

    // 0x142188335: mov r11, r9
    r11 = v4274;

    // 0x142188338: shr r11, 0x20
    r11 = t31;

    // 0x14218833c: shr r11, cl
    r11 = t32;

    // 0x142188349: xor rcx, rdi
    rcx = t33;

    // 0x14218834c: xor r11, r9
    r11 = t34;

    // 0x14218834f: imul r11, r8
    r11 = t35;

    // 0x142188353: xor r11, rax
    r11 = t36;

    // 0x142188364: xor r9, r11
    r9 = t37;

    // 0x142188375: mov rdi, r8
    rdi = v4362;

    // 0x142188378: sub rdi, r13
    rdi = t38;

    // 0x14218837d: or r9, rcx
    r9 = t39;

    // 0x142188380: sete bl
    rbx = t40;

    // 0x14218838d: mov r11, r13
    r11 = v4154;

    // 0x142188390: xor r11, r9
    r11 = t41;

    // 0x142188393: imul r11, r9
    r11 = t42;

    // 0x142188397: mov rcx, r11
    rcx = v4401;

    // 0x14218839a: shr rcx, 0x3c
    rcx = t43;

    // 0x14218839e: mov r14, r11
    r14 = v4401;

    // 0x1421883a1: shr r14, 0x20
    r14 = t44;

    // 0x1421883a5: shr r14, cl
    r14 = t45;

    // 0x1421883a8: xor r14, r11
    r14 = t46;

    // 0x1421883ab: imul r14, r9
    r14 = t47;

    // 0x1421883af: xor r14, rax
    r14 = t48;

    // 0x1421883bf: mov rax, qword ptr [rbp - 0x108]
    rax = v4047;

    // 0x1421883d7: sete al
    rax = t49;

    // 0x1421883da: and eax, ebx
    rax = t50;

    // 0x1421883dc: imul rdi, rax
    rdi = t51;

    // 0x1421883e0: mov r11, rax
    r11 = v4489;

    // 0x1421883e7: sub r10, r13
    r10 = t52;

    // 0x1421883ea: sub r10, rdi
    r10 = t53;

    // 0x1421883ed: mov r14, qword ptr [rbp - 0x18]
    r14 = v3339;

    // 0x1421883f1: imul r10, r14
    r10 = v4521;

    // 0x1421883f5: mov rax, qword ptr [rbp - 0x58]
    rax = v2965;

    // 0x1421883f9: sub rax, r13
    rax = t54;

    // 0x1421883fc: mov rsi, r13
    rsi = v4154;

    // 0x142188409: mov r13, qword ptr [rbp - 0x78]
    r13 = v3536;

    // 0x142188410: sub rax, rdi
    rax = t55;

    // 0x142188413: add rcx, rax
    rcx = t56;

    // 0x142188416: sub rcx, r10
    rcx = t57;

    // 0x142188423: add rdx, rcx
    rdx = t58;

    // 0x142188433: add rcx, rax
    rcx = t59;

    // 0x142188436: lea rax, [rdi + rsi]
    rax = t60;

    // 0x14218843a: add rax, r10
    rax = t61;

    // 0x14218843d: sub rcx, r10
    rcx = t62;

    // 0x142188440: mov r10, qword ptr [rbp - 0x10]
    r10 = v3624;

    // 0x142188444: imul rdx, r10
    rdx = v4584;

    // 0x142188448: add rax, rdx
    rax = t63;

    // 0x14218844b: sub rcx, rdx
    rcx = t64;

    // 0x142188458: add rdx, rcx
    rdx = t65;

    // 0x14218845b: mov rbx, r15
    rbx = v3562;

    // 0x142188474: mov rdx, rcx
    rdx = v4676;

    // 0x142188477: mov rdi, rcx
    rdi = v4676;

    // 0x14218847a: xor rdx, rax
    rdx = v4678;

    // 0x142188481: mov rcx, rdx
    rcx = v4691;

    // 0x142188488: mov rsi, rdx
    rsi = v4691;

    // 0x142188495: mov r15, rsi
    r15 = v4720;

    // 0x1421884a2: mov rsi, rdi
    rsi = v4682;

    // 0x1421884a5: xor rsi, r9
    rsi = v4729;

    // 0x1421884ac: mov rcx, rsi
    rcx = v4740;

    // 0x1421884b3: mov rdx, rsi
    rdx = v4740;

    // 0x1421884cb: mov r9, r15
    r9 = v4769;

    // 0x1421884d8: mov rsi, rdi
    rsi = v4682;

    // 0x1421884db: mov r15, rdi
    r15 = v4682;

    // 0x1421884e5: xor rsi, rax
    rsi = v4793;

    // 0x1421884ec: mov rcx, rsi
    rcx = v4817;

    // 0x1421884f3: mov rdi, rsi
    rdi = v4817;

    // 0x1421884fa: shr rdi, cl
    rdi = v4832;

    // 0x142188514: mov r12, r9
    r12 = v4791;

    // 0x142188528: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2855;

    // 0x142188548: mov rsi, r15
    rsi = v4797;

    // 0x14218854b: xor rsi, rdx
    rsi = v4929;

    // 0x142188552: mov rcx, rsi
    rcx = v4940;

    // 0x142188559: mov rdi, rsi
    rdi = v4940;

    // 0x142188587: mov eax, r11d
    rax = t50;

    // 0x14218858a: or eax, ecx
    rax = t50;

    // 0x14218858c: imul rax, r8
    rax = t66;

    // 0x14218859d: sub rcx, rax
    rcx = t67;

    // 0x1421885aa: add rdx, rcx
    rdx = t68;

    // 0x1421885ad: imul rdx, r14
    rdx = v5047;

    // 0x1421885b1: add rdx, rax
    rdx = t69;

    // 0x1421885c1: sub rax, rdx
    rax = t70;

    // 0x1421885ce: add rcx, rax
    rcx = t71;

    // 0x1421885d1: imul rcx, r10
    rcx = v5086;

    // 0x1421885e2: sub rax, rdx
    rax = t72;

    // 0x1421885e5: sub rax, rcx
    rax = t73;

    // 0x1421885f2: add rsi, rax
    rsi = t74;

    // 0x1421885f5: add rdx, r9
    rdx = t75;

    // 0x1421885f8: add rdx, rcx
    rdx = t76;

    // 0x142188607: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2991;

    // 0x14218860b: mov r12, rdi
    r12 = v5162;

    // 0x14218861f: mov rax, r11
    rax = v5187;

    // 0x14218862d: mov r9, r10
    r9 = v5200;

    // 0x14218863f: add r9, rcx
    r9 = v5213;

    // 0x142188642: mov rcx, r9
    rcx = v5228;

    // 0x142188645: add r9, rax
    r9 = v5193;

    // 0x1421886a5: mov rdx, r9
    rdx = v5238;

    // 0x14218870d: mov r12, qword ptr [rbp - 0x40]
    r12 = v2991;

    // 0x142188711: mov rcx, r12
    rcx = v5527;

    // 0x142188736: mov rcx, r8
    rcx = v5301;

    // 0x14218873f: mov rax, qword ptr [rbp - 0xb0]
    rax = v5283;

    // 0x1421887b4: mov rax, qword ptr [rbp - 0x58]
    rax = v2965;

    // 0x1421887b8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5263;

    // 0x1421887d0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3339;

    // 0x1421887d4: imul rax, rbx
    rax = v5825;

    // 0x1421887e2: mov r15, qword ptr [rbp - 0x78]
    r15 = v3536;

    // 0x1421887ef: mov r9, rsi
    r9 = v5850;

    // 0x14218880f: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5870;

    // 0x142188837: mov r8, rcx
    r8 = v5935;

    // 0x142188849: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4682;

    // 0x142188850: xor rsi, rax
    rsi = v5949;

    // 0x142188857: mov rcx, rsi
    rcx = v5960;

    // 0x14218885e: mov rdi, rsi
    rdi = v5960;

    // 0x142188868: add r8, rdx
    r8 = v5943;

    // 0x14218887d: mov r9, rdi
    r9 = v6019;

    // 0x142188891: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2978;

    // 0x142188898: mov rdx, r8
    rdx = v6041;

    // 0x14218889b: xor rdx, rsi
    rdx = t77;

    // 0x14218889e: imul rdx, rsi
    rdx = t78;

    // 0x1421888a2: mov rcx, rdx
    rcx = v6052;

    // 0x1421888a5: shr rcx, 0x3c
    rcx = t79;

    // 0x1421888a9: mov rax, rdx
    rax = v6052;

    // 0x1421888ac: shr rax, 0x20
    rax = t80;

    // 0x1421888b0: shr rax, cl
    rax = t81;

    // 0x1421888b3: xor rax, rdx
    rax = t82;

    // 0x1421888b6: mov rdi, r8
    rdi = v6041;

    // 0x1421888c3: xor rdi, r10
    rdi = t83;

    // 0x1421888c6: imul rdi, r10
    rdi = t84;

    // 0x1421888ca: mov rcx, rdi
    rcx = v6099;

    // 0x1421888cd: shr rcx, 0x3c
    rcx = t85;

    // 0x1421888d1: mov rdx, rdi
    rdx = v6099;

    // 0x1421888d4: shr rdx, 0x20
    rdx = t86;

    // 0x1421888d8: shr rdx, cl
    rdx = t87;

    // 0x1421888db: imul rax, rsi
    rax = t88;

    // 0x1421888df: xor rdx, rdi
    rdx = t89;

    // 0x1421888e2: imul rdx, r10
    rdx = t90;

    // 0x1421888e6: xor rdx, rax
    rdx = t91;

    // 0x1421888f3: mov rdi, r8
    rdi = v6041;

    // 0x1421888f6: mov r10, r8
    r10 = v6041;

    // 0x1421888f9: xor rdi, rsi
    rdi = t92;

    // 0x1421888fc: imul rdi, rsi
    rdi = t93;

    // 0x142188900: mov rcx, rdi
    rcx = v6163;

    // 0x142188903: shr rcx, 0x3c
    rcx = t94;

    // 0x142188907: mov r8, rdi
    r8 = v6163;

    // 0x14218890a: shr r8, 0x20
    r8 = t95;

    // 0x14218890e: shr r8, cl
    r8 = t96;

    // 0x14218891b: xor rcx, rdx
    rcx = t97;

    // 0x14218891e: xor r8, rdi
    r8 = t98;

    // 0x142188921: imul r8, rsi
    r8 = t99;

    // 0x142188925: xor r8, rax
    r8 = t100;

    // 0x142188932: xor rdx, r8
    rdx = t101;

    // 0x142188935: or rdx, rcx
    rdx = t102;

    // 0x142188942: mov rdi, r10
    rdi = v6154;

    // 0x142188945: xor rdi, rsi
    rdi = t103;

    // 0x142188948: imul rdi, rsi
    rdi = t104;

    // 0x14218894c: mov rcx, rdi
    rcx = v6246;

    // 0x14218894f: shr rcx, 0x3c
    rcx = t105;

    // 0x142188953: mov r8, rdi
    r8 = v6246;

    // 0x142188956: shr r8, 0x20
    r8 = t106;

    // 0x14218895a: shr r8, cl
    r8 = t107;

    // 0x14218895d: xor r8, rdi
    r8 = t108;

    // 0x142188960: imul r8, rsi
    r8 = t109;

    // 0x142188964: xor r8, rax
    r8 = t110;

    // 0x142188971: xor rcx, r8
    rcx = t111;

    // 0x142188981: or rcx, rdx
    rcx = t112;

    // 0x142188989: setne cl
    rcx = t113;

    // 0x14218898f: mov rdi, rcx
    rdi = v6323;

    // 0x1421889a0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2816;

    // 0x1421889a4: xor rsi, rdx
    rsi = t114;

    // 0x1421889a7: imul rsi, rdx
    rsi = t115;

    // 0x1421889ab: mov rcx, rsi
    rcx = v6354;

    // 0x1421889ae: shr rcx, 0x3c
    rcx = t116;

    // 0x1421889b2: mov r8, rsi
    r8 = v6354;

    // 0x1421889b5: shr r8, 0x20
    r8 = t117;

    // 0x1421889b9: shr r8, cl
    r8 = t118;

    // 0x1421889bc: xor r8, rsi
    r8 = t119;

    // 0x1421889bf: imul r8, rdx
    r8 = t120;

    // 0x1421889c3: xor r8, qword ptr [rbp - 0x28]
    r8 = t121;

    // 0x1421889d2: mov rcx, r8
    rcx = v6394;

    // 0x1421889d5: sub rcx, rax
    rcx = v6416;

    // 0x1421889e2: add r13, rcx
    r13 = t122;

    // 0x1421889e5: imul r13, qword ptr [rbp - 0x50]
    r13 = t123;

    // 0x1421889f4: mov rdi, r12
    rdi = v5527;

    // 0x1421889f7: xor rdi, rdx
    rdi = v6440;

    // 0x1421889fe: mov rcx, rdi
    rcx = v6451;

    // 0x142188a05: mov rsi, rdi
    rsi = v6451;

    // 0x142188a0f: add r13, rax
    r13 = v6436;

    // 0x142188a23: mov rdi, r12
    rdi = v5527;

    // 0x142188a26: xor rdi, rax
    rdi = v6499;

    // 0x142188a2d: mov rcx, rdi
    rcx = v6510;

    // 0x142188a34: mov rdx, rdi
    rdx = v6510;

    // 0x142188a5f: mov rsi, r12
    rsi = v5527;

    // 0x142188a62: xor rsi, rax
    rsi = v6566;

    // 0x142188a69: mov rcx, rsi
    rcx = v6577;

    // 0x142188a70: mov r8, rsi
    r8 = v6577;

    // 0x142188a94: mov rax, rbx
    rax = v5833;

    // 0x142188aa7: sub r8, r13
    r8 = t124;

    // 0x142188aaa: imul r8, rsi
    r8 = v6657;

    // 0x142188aae: mov r10, r8
    r10 = v6665;

    // 0x142188ac1: mov rdi, r12
    rdi = v5527;

    // 0x142188ac4: xor rdi, rsi
    rdi = v6680;

    // 0x142188acb: mov rcx, rdi
    rcx = v6691;

    // 0x142188ad2: mov r8, rdi
    r8 = v6691;

    // 0x142188b03: mov r14, rsi
    r14 = v6761;

    // 0x142188b14: xor r12, rsi
    r12 = v6781;

    // 0x142188b1b: mov rcx, r12
    rcx = v6790;

    // 0x142188b22: mov r8, r12
    r8 = v6790;

    // 0x142188b3d: mov rcx, r8
    rcx = v6830;

    // 0x142188b40: sub rcx, r13
    rcx = t125;

    // 0x142188b43: sub rcx, r10
    rcx = t126;

    // 0x142188b46: mov r12, r10
    r12 = v6669;

    // 0x142188b53: add rdx, rcx
    rdx = t127;

    // 0x142188b60: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4682;

    // 0x142188b67: mov rdi, r11
    rdi = v6880;

    // 0x142188b6a: xor rdi, rsi
    rdi = v6878;

    // 0x142188b71: mov rcx, rdi
    rcx = v6891;

    // 0x142188b78: mov r8, rdi
    r8 = v6891;

    // 0x142188b8c: mov r10, r11
    r10 = v6880;

    // 0x142188b8f: mov rbx, r11
    rbx = v6880;

    // 0x142188b92: xor r10, r9
    r10 = v6920;

    // 0x142188b99: mov rcx, r10
    rcx = v6933;

    // 0x142188ba0: mov r11, r10
    r11 = v6933;

    // 0x142188bd9: mov rdi, rbx
    rdi = v6924;

    // 0x142188bdc: mov r10, rbx
    r10 = v6924;

    // 0x142188bdf: xor rdi, rsi
    rdi = v7011;

    // 0x142188be6: mov rcx, rdi
    rcx = v7024;

    // 0x142188bed: mov r9, rdi
    r9 = v7024;

    // 0x142188c0e: mov r9, rcx
    r9 = v7073;

    // 0x142188c1f: mov rsi, r15
    rsi = v5841;

    // 0x142188c22: mov r15, qword ptr [rbp - 0x10]
    r15 = v3624;

    // 0x142188c29: lea rdi, [r12 + rdx]
    rdi = v6866;

    // 0x142188c42: lea r11, [rdi + r13]
    r11 = t128;

    // 0x142188c50: sub rdi, r11
    rdi = t129;

    // 0x142188c5a: imul rdi, rcx
    rdi = v7149;

    // 0x142188c5e: mov rcx, rax
    rcx = v6993;

    // 0x142188c71: mov rax, r10
    rax = v7015;

    // 0x142188c74: xor r10, r9
    r10 = v7185;

    // 0x142188c7b: mov rcx, r10
    rcx = v7196;

    // 0x142188c82: mov r14, r10
    r14 = v7196;

    // 0x142188cbd: mov rbx, r9
    rbx = v7276;

    // 0x142188cce: mov r10, rax
    r10 = v7187;

    // 0x142188cd1: xor r10, r9
    r10 = v7296;

    // 0x142188cd8: mov rcx, r10
    rcx = v7307;

    // 0x142188cdf: mov rax, r10
    rax = v7307;

    // 0x142188ce6: shr rax, cl
    rax = v7322;

    // 0x142188cfa: mov rcx, rax
    rcx = v7347;

    // 0x142188cfd: sub rcx, r13
    rcx = t130;

    // 0x142188d00: sub rcx, r12
    rcx = t131;

    // 0x142188d03: sub rcx, rdx
    rcx = v7375;

    // 0x142188d06: sub rcx, rdi
    rcx = t132;

    // 0x142188d13: add r9, rcx
    r9 = t133;

    // 0x142188d1a: lea r8, [rdi + r9]
    r8 = v7170;

    // 0x142188d1e: add r11, r8
    r11 = t134;

    // 0x142188d2b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3743;

    // 0x142188d2f: mov r15, rdx
    r15 = v7425;

    // 0x142188d32: xor r15, r10
    r15 = v7423;

    // 0x142188d39: mov rcx, r15
    rcx = v7436;

    // 0x142188d40: mov r14, r15
    r14 = v7436;

    // 0x142188d54: sub rbx, r11
    rbx = t135;

    // 0x142188d68: mov r15, rdx
    r15 = v7425;

    // 0x142188d6b: xor r15, r11
    r15 = v7486;

    // 0x142188d72: mov rcx, r15
    rcx = v7497;

    // 0x142188d79: mov r10, r15
    r10 = v7497;

    // 0x142188d97: mov r15, rdx
    r15 = v7425;

    // 0x142188d9a: xor r15, r11
    r15 = v7544;

    // 0x142188da1: mov rcx, r15
    rcx = v7555;

    // 0x142188da8: mov r12, r15
    r12 = v7555;

    // 0x142188dd9: mov rax, qword ptr [rbp - 0x20]
    rax = v3562;

    // 0x142188dfd: mov r15, rdx
    r15 = v7425;

    // 0x142188e00: xor r15, r11
    r15 = v7657;

    // 0x142188e07: mov rcx, r15
    rcx = v7668;

    // 0x142188e0e: mov r12, r15
    r12 = v7668;

    // 0x142188e40: mov r15, rax
    r15 = v7738;

    // 0x142188e4d: xor rdx, r10
    rdx = v7747;

    // 0x142188e54: mov rcx, rdx
    rcx = v7756;

    // 0x142188e5b: mov rax, rdx
    rax = v7756;

    // 0x142188e76: mov rcx, rax
    rcx = v7796;

    // 0x142188e79: sub rcx, r13
    rcx = t136;

    // 0x142188e7c: sub rcx, qword ptr [rbp - 0x90]
    rcx = t137;

    // 0x142188e83: sub rcx, qword ptr [rbp - 0x98]
    rcx = v7824;

    // 0x142188e8a: sub rcx, rdi
    rcx = t138;

    // 0x142188e8d: sub rcx, r9
    rcx = v7840;

    // 0x142188e90: sub rcx, rbx
    rcx = v7848;

    // 0x142188e9d: add rax, rcx
    rax = t139;

    // 0x142188ea0: add r13, qword ptr [rbp - 0x120]
    r13 = t140;

    // 0x142188ea7: add r13, qword ptr [rbp - 0xa0]
    r13 = t141;

    // 0x142188eae: add r13, r8
    r13 = t142;

    // 0x142188eb1: add r13, rbx
    r13 = v7890;

    // 0x142188ec2: add r13, rcx
    r13 = t143;

    // 0x142188ec5: add r13, rax
    r13 = v7912;

    // 0x142188ed9: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3032;

    // 0x142188ee0: mov rax, rdi
    rax = v7941;

    // 0x142188ee3: and rax, rcx
    rax = t144;

    // 0x142188ee6: add rax, rax
    rax = t145;

    // 0x142188ee9: add rcx, rdi
    rcx = t146;

    // 0x142188eec: mov rdx, rcx
    rdx = v7960;

    // 0x142188eef: sub rcx, rax
    rcx = t147;

    // 0x142188efc: mov rsi, rdi
    rsi = v7941;

    // 0x142188eff: and rsi, r8
    rsi = t148;

    // 0x142188f02: and rdx, r8
    rdx = t149;

    // 0x142188f05: mov rax, rdi
    rax = v7941;

    // 0x142188f08: shr rax, 0x2a
    rax = t150;

    // 0x142188f0c: shr rdi, 0x29
    rdi = t151;

    // 0x142188f10: and edi, 0x1e36b4
    rdi = t152;

    // 0x142188f16: and rcx, r8
    rcx = t153;

    // 0x142188f1e: seta bl
    rbx = t154;

    // 0x142188f21: or ebx, edi
    rbx = t155;

    // 0x142188f26: adc eax, 0
    rax = t156;

    // 0x142188f29: sub eax, ebx
    rax = t157;

    // 0x142188f2b: add eax, 0x2f1b5a
    rax = t158;

    // 0x142188f30: shl rax, 0x2a
    rax = t159;

    // 0x142188f34: or rax, rcx
    rax = t160;

    // 0x142188f37: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2816;

    // 0x142188f3b: mov rdx, rdi
    rdx = v8101;

    // 0x142188f3e: sub rdx, rax
    rdx = t161;

    // 0x142188f41: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6323;

    // 0x142188f53: imul rdi, rsi
    rdi = t162;

    // 0x142188f57: add rax, rcx
    rax = v8094;

    // 0x142188f5a: sub rdi, rax
    rdi = t163;

    // 0x142188f5d: imul rdi, qword ptr [rbp - 0x50]
    rdi = t164;

    // 0x142188f62: mov r11, rdi
    r11 = v8141;

    // 0x142188f65: add rcx, rdi
    rcx = v8141;

    // 0x142188f68: sub rdx, rcx
    rdx = t165;

    // 0x142188f6b: mov r14, qword ptr [rbp - 0x88]
    r14 = v2919;

    // 0x142188f72: mov r8, r14
    r8 = v8163;

    // 0x142188f75: sub r8, rax
    r8 = t166;

    // 0x142188f78: sub r8, rdi
    r8 = t167;

    // 0x142188f7b: imul rsi, r14
    rsi = t168;

    // 0x142188f7f: mov r13, r14
    r13 = v8163;

    // 0x142188f82: mov r14, qword ptr [rbp - 0x78]
    r14 = v3536;

    // 0x142188f8f: mov r10, qword ptr [rbp - 0x80]
    r10 = v4471;

    // 0x142188f93: mov rdi, r10
    rdi = v8208;

    // 0x142188f99: sub rsi, rax
    rsi = t169;

    // 0x142188f9c: mov rbx, r11
    rbx = v8145;

    // 0x142188f9f: sub rsi, r11
    rsi = t170;

    // 0x142188fa2: sub rdi, rax
    rdi = t171;

    // 0x142188fa5: sub rdi, r11
    rdi = t172;

    // 0x142188fb1: mov r9, r10
    r9 = v8208;

    // 0x142188fb7: sub r9, rax
    r9 = t171;

    // 0x142188fba: sub r9, r11
    r9 = t173;

    // 0x142188fbd: add rbx, rax
    rbx = t174;

    // 0x142188fc0: imul r8, qword ptr [rbp - 0x28]
    r8 = v8175;

    // 0x142188fc5: sub rsi, r8
    rsi = t175;

    // 0x142188fc8: sub rdi, r8
    rdi = t176;

    // 0x142188fcb: sub r9, r8
    r9 = t177;

    // 0x142188fce: sub rdx, r8
    rdx = t178;

    // 0x142188fd1: add rbx, r8
    rbx = t179;

    // 0x142188fd9: sub rdi, rsi
    rdi = v8315;

    // 0x142188fdc: sub r9, rsi
    r9 = v8323;

    // 0x142188fdf: sub rdx, rsi
    rdx = v8331;

    // 0x142188fe2: add rbx, rsi
    rbx = v8339;

    // 0x142188fe5: mov rax, qword ptr [rbp - 0x10]
    rax = v7276;

    // 0x142188fe9: or rax, qword ptr [rbp - 0x70]
    rax = v7157;

    // 0x142188fed: imul rdi, rax
    rdi = v8351;

    // 0x142188ff1: mov r8, rax
    r8 = v8385;

    // 0x142188ff8: sub r9, rdi
    r9 = t180;

    // 0x142188ffb: sub rdx, rdi
    rdx = t181;

    // 0x142188ffe: add rbx, rdi
    rbx = t182;

    // 0x142189001: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7631;

    // 0x142189009: sub rdx, r9
    rdx = v8417;

    // 0x14218900c: add rbx, r9
    rbx = v8425;

    // 0x142189017: add rbx, rdx
    rbx = v8447;

    // 0x14218903b: mov rax, qword ptr [rbp - 0x110]
    rax = v3017;

    // 0x142189042: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2829;

    // 0x142189049: sub rax, rcx
    rax = t183;

    // 0x14218904c: imul rax, r8
    rax = v8512;

    // 0x142189050: xor rdx, qword ptr [rbp - 0x118]
    rdx = t184;

    // 0x14218905e: sub rdx, rcx
    rdx = t185;

    // 0x142189061: sub rdx, rax
    rdx = t186;

    // 0x142189068: add rdx, rax
    rdx = v8520;

    // 0x14218906b: add rcx, rdx
    rcx = t187;

    // 0x14218906e: neg rdx
    rdx = t188;

    // 0x142189075: add rdx, rcx
    rdx = v8570;

    // 0x14218907f: mov rax, qword ptr [rbp - 0xb8]
    rax = v3716;

    // 0x142189086: mov r8, rax
    r8 = v8609;

    // 0x142189089: mov rdi, rax
    rdi = v8609;

    // 0x14218908c: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2842;

    // 0x142189097: mov r9, rax
    r9 = v8609;

    // 0x14218909e: mov r10, r12
    r10 = v8615;

    // 0x1421890b1: mov r11, r13
    r11 = v8187;

    // 0x1421890be: and r11, rax
    r11 = t189;

    // 0x1421890ca: mov rbx, rdx
    rbx = v8617;

    // 0x1421890d0: lea rsi, [rdx + r13]
    rsi = t190;

    // 0x1421890d4: mov r15, r13
    r15 = v8187;

    // 0x1421890d7: sub rsi, rdi
    rsi = t191;

    // 0x1421890da: and rsi, rax
    rsi = t192;

    // 0x1421890e1: shr r15, 0x28
    r15 = t193;

    // 0x1421890e5: mov rax, r12
    rax = v8615;

    // 0x1421890e8: mov r13, r12
    r13 = v8615;

    // 0x1421890fc: add eax, r15d
    rax = t194;

    // 0x1421890ff: add eax, r9d
    rax = t195;

    // 0x142189112: adc eax, r12d
    rax = t196;

    // 0x142189118: sbb eax, r10d
    rax = t197;

    // 0x14218911b: mov rdx, rax
    rdx = v8825;

    // 0x14218911e: shl rdx, 0x28
    rdx = t198;

    // 0x142189122: or rdx, rsi
    rdx = t199;

    // 0x142189125: shr rdx, cl
    rdx = t200;

    // 0x142189128: sub r13, rdx
    r13 = t201;

    // 0x142189148: mov r14, qword ptr [rbp - 0x60]
    r14 = v7745;

    // 0x14218914c: or r8, r14
    r8 = v8895;

    // 0x142189156: imul r13, r8
    r13 = v8856;

    // 0x14218915a: add r13, rdx
    r13 = t202;

    // 0x14218916e: mov r10, qword ptr [rbp - 0x68]
    r10 = v3743;

    // 0x142189172: mov rdi, r10
    rdi = v8947;

    // 0x142189178: add rdi, rdi
    rdi = v8951;

    // 0x14218917b: mov r11, r10
    r11 = v8947;

    // 0x14218917e: sub r11, rdi
    r11 = v8966;

    // 0x142189181: mov r8, r10
    r8 = v8947;

    // 0x142189188: mov rdi, r10
    rdi = v8947;

    // 0x1421891a2: add r9, r11
    r9 = v9009;

    // 0x1421891b2: add r10, rdx
    r10 = v8945;

    // 0x1421891bf: add r11, rdx
    r11 = v8945;

    // 0x1421891e6: shr rsi, 9
    rsi = t203;

    // 0x1421891ea: shl rax, 0x1f
    rax = t204;

    // 0x1421891ee: or rax, rsi
    rax = t205;

    // 0x1421891fb: mov r9, rax
    r9 = v9147;

    // 0x1421891fe: or r9, rsi
    r9 = t206;

    // 0x142189201: mov rdx, rsi
    rdx = v9154;

    // 0x142189204: sub rdx, r9
    rdx = t207;

    // 0x142189218: or r9, qword ptr [rbp - 0x10]
    r9 = v7276;

    // 0x142189223: mov r11, qword ptr [rbp - 0x88]
    r11 = v2919;

    // 0x14218922a: sub r11, rdi
    r11 = t208;

    // 0x14218922d: mov rcx, r11
    rcx = v9224;

    // 0x142189234: add rdi, rcx
    rdi = v9126;

    // 0x142189237: add rdx, rax
    rdx = t209;

    // 0x14218923a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2991;

    // 0x14218923e: mov r9, rbx
    r9 = v9254;

    // 0x142189245: add rax, rsi
    rax = t210;

    // 0x142189252: and rax, r15
    rax = t211;

    // 0x14218925b: setb r10b
    r10 = t212;

    // 0x14218925f: lea rsi, [rdx + rbx]
    rsi = v9246;

    // 0x142189263: and rdx, r15
    rdx = t213;

    // 0x142189266: and rsi, r15
    rsi = t214;

    // 0x14218926c: adc r10d, r9d
    r10 = t215;

    // 0x142189272: sbb r10d, 0
    r10 = t216;

    // 0x142189276: mov rax, qword ptr [rbp - 0xa8]
    rax = v5141;

    // 0x14218927d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5246;

    // 0x142189284: mov r9, qword ptr [rbp - 0x140]
    r9 = v5989;

    // 0x142189290: shl r10, 0x28
    r10 = t217;

    // 0x142189294: sub rsi, rdi
    rsi = t218;

    // 0x142189297: add rsi, r10
    rsi = t219;

    // 0x14218929a: mov rax, r11
    rax = v9224;

    // 0x14218929d: sub rax, rcx
    rax = v9389;

    // 0x1421892a0: mov r12, qword ptr [rbp - 0x48]
    r12 = v7631;

    // 0x1421892a8: add rdi, rsi
    rdi = v9238;

    // 0x1421892ab: sub rax, rsi
    rax = v9391;

    // 0x1421892b2: mov r13, r14
    r13 = v8902;

    // 0x1421892b5: add rax, rdi
    rax = v9405;

    // 0x1421892c9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2855;

    // 0x1421892de: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2816;

    // 0x1421892e2: mov r9, rbx
    r9 = v9456;

    // 0x1421892e5: xor r9, rdi
    r9 = t220;

    // 0x1421892e8: imul r9, rdi
    r9 = t221;

    // 0x1421892ec: mov rcx, r9
    rcx = v9467;

    // 0x1421892ef: shr rcx, 0x3c
    rcx = t222;

    // 0x1421892f3: mov rdx, r9
    rdx = v9467;

    // 0x1421892f6: shr rdx, 0x20
    rdx = t223;

    // 0x1421892fa: shr rdx, cl
    rdx = t224;

    // 0x14218930a: xor rdx, r9
    rdx = t225;

    // 0x14218930d: imul rdx, rdi
    rdx = t226;

    // 0x142189311: mov rax, qword ptr [rbp - 0xe8]
    rax = v2963;

    // 0x142189318: mov r9, rbx
    r9 = v9456;

    // 0x14218931b: sub rax, rbx
    rax = t227;

    // 0x14218931e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4489;

    // 0x142189322: mov rcx, rbx
    rcx = v9529;

    // 0x142189325: mov r14, qword ptr [rbp - 0x28]
    r14 = v6637;

    // 0x142189329: or rcx, r14
    rcx = t228;

    // 0x14218932c: or rcx, r12
    rcx = v9535;

    // 0x14218932f: mov r15, qword ptr [rbp - 0x18]
    r15 = v6761;

    // 0x142189333: or rcx, r15
    rcx = v9542;

    // 0x142189336: or rcx, r13
    rcx = v9551;

    // 0x142189339: or rcx, qword ptr [rbp - 0x20]
    rcx = t229;

    // 0x142189344: imul rax, rcx
    rax = t230;

    // 0x142189348: add rax, r9
    rax = t231;

    // 0x14218935c: xor r9, rdi
    r9 = t232;

    // 0x14218935f: imul r9, rdi
    r9 = t233;

    // 0x142189363: mov rcx, r9
    rcx = v9615;

    // 0x142189366: shr rcx, 0x3c
    rcx = t234;

    // 0x14218936a: mov rax, r9
    rax = v9615;

    // 0x14218936d: shr rax, 0x20
    rax = t235;

    // 0x142189371: shr rax, cl
    rax = t236;

    // 0x142189374: xor rax, r9
    rax = t237;

    // 0x142189377: imul rax, rdi
    rax = t238;

    // 0x14218937b: xor rax, rdx
    rax = t239;

    // 0x142189388: xor rcx, rax
    rcx = t240;

    // 0x142189395: add rdx, rcx
    rdx = t241;

    // 0x14218939d: mov rcx, rdx
    rcx = v9673;

    // 0x1421893aa: and rcx, rdi
    rcx = t242;

    // 0x1421893ad: lea r9, [rdx + r10]
    r9 = t243;

    // 0x1421893b1: and r9, rdi
    r9 = t244;

    // 0x1421893b4: mov rdi, r10
    rdi = v9448;

    // 0x1421893b7: mov r11, r10
    r11 = v9448;

    // 0x1421893c2: shr rdx, 0x2a
    rdx = t245;

    // 0x1421893c9: adc edx, edi
    rdx = t246;

    // 0x1421893cb: shl rdx, 0x2a
    rdx = t247;

    // 0x1421893cf: or rdx, r9
    rdx = t248;

    // 0x1421893e0: imul r10, rdx
    r10 = t249;

    // 0x1421893e4: sub r10, r11
    r10 = t250;

    // 0x1421893e7: sub r10, rsi
    r10 = v9773;

    // 0x1421893ea: imul r10, rbx
    r10 = t251;

    // 0x1421893ee: add r10, rsi
    r10 = v9789;

    // 0x1421893f5: sub rcx, r10
    rcx = t252;

    // 0x1421893f8: lea rdx, [r10 + r11]
    rdx = t253;

    // 0x1421893fc: mov r11, r10
    r11 = v9793;

    // 0x1421893ff: neg r11
    r11 = t254;

    // 0x142189402: mov rsi, r11
    rsi = v9817;

    // 0x142189405: imul rsi, r14
    rsi = v9825;

    // 0x142189409: add rdx, rsi
    rdx = t255;

    // 0x14218940c: sub rcx, rsi
    rcx = t256;

    // 0x14218940f: sub r11, rsi
    r11 = t257;

    // 0x142189416: add rdx, rcx
    rdx = v9831;

    // 0x142189419: sub r11, rcx
    r11 = v9847;

    // 0x14218941c: mov rcx, r12
    rcx = v9399;

    // 0x14218941f: mov r13, r12
    r13 = v9399;

    // 0x142189422: mov r12, qword ptr [rbp - 0x60]
    r12 = v7745;

    // 0x142189426: or rcx, r12
    rcx = v9879;

    // 0x142189429: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8385;

    // 0x14218942d: or rcx, rdi
    rcx = v9888;

    // 0x142189430: imul r11, rcx
    r11 = v9867;

    // 0x142189434: add r11, rdx
    r11 = t258;

    // 0x142189437: mov r15, qword ptr [rbp - 0x80]
    r15 = v4471;

    // 0x14218943b: mov rcx, r15
    rcx = v9909;

    // 0x14218943e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3004;

    // 0x142189445: or rcx, r9
    rcx = v9913;

    // 0x142189448: lea rdx, [r15 + r9]
    rdx = v9913;

    // 0x14218944c: mov rsi, rdx
    rsi = v9922;

    // 0x142189452: mov rcx, r15
    rcx = v9909;

    // 0x142189462: and rsi, r14
    rsi = t259;

    // 0x142189465: shr r9, 0x2a
    r9 = t260;

    // 0x142189469: mov rbx, r15
    rbx = v9909;

    // 0x14218946c: mov r10, r15
    r10 = v9909;

    // 0x142189476: or r15d, r9d
    r15 = t261;

    // 0x14218947c: adc ebx, r9d
    rbx = t262;

    // 0x142189485: sbb ebx, r15d
    rbx = t263;

    // 0x142189488: shl rbx, 0x2a
    rbx = t264;

    // 0x14218948c: or rbx, rdx
    rbx = v10021;

    // 0x14218948f: mov rcx, r10
    rcx = v9961;

    // 0x1421894a3: mov rsi, r10
    rsi = v9961;

    // 0x1421894b7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2978;

    // 0x1421894be: sub rsi, rdx
    rsi = t265;

    // 0x1421894c1: add rsi, rcx
    rsi = v10091;

    // 0x1421894c4: mov rcx, rbx
    rcx = v10028;

    // 0x1421894c7: sub rcx, rdx
    rcx = t266;

    // 0x1421894ca: imul rcx, rdi
    rcx = v10109;

    // 0x1421894ce: sub rsi, rcx
    rsi = t267;

    // 0x1421894d5: add rsi, rcx
    rsi = v10117;

    // 0x1421894d8: add rdx, rsi
    rdx = t268;

    // 0x1421894db: neg rsi
    rsi = t269;

    // 0x1421894e2: add rsi, rdx
    rsi = v10141;

    // 0x1421894f3: xor rcx, rax
    rcx = t270;

    // 0x142189500: add r15, rcx
    r15 = t271;

    // 0x142189503: mov rdx, r15
    rdx = v10191;

    // 0x142189506: and rdx, r14
    rdx = t272;

    // 0x142189509: mov rax, qword ptr [rbp - 0xd8]
    rax = v2855;

    // 0x142189510: add rax, r15
    rax = t273;

    // 0x142189513: and rax, r14
    rax = t274;

    // 0x142189516: mov r10, rax
    r10 = v10218;

    // 0x142189523: mov r13, qword ptr [rbp - 0x78]
    r13 = v3536;

    // 0x14218952a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2991;

    // 0x142189548: shr r15, 0x2a
    r15 = t275;

    // 0x14218954f: adc r15d, dword ptr [rbp - 0x30]
    r15 = t276;

    // 0x142189553: shl r15, 0x2a
    r15 = t277;

    // 0x142189557: or r15, r10
    r15 = t278;

    // 0x142189564: imul r15, rdx
    r15 = t279;

    // 0x142189568: mov r14, qword ptr [rbp - 0x180]
    r14 = v5791;

    // 0x14218956f: mov rdi, r14
    rdi = v10311;

    // 0x142189576: lea rdx, [rsi + r9]
    rdx = v10231;

    // 0x14218957a: sub r15, rdx
    r15 = t280;

    // 0x14218957d: add r15, rax
    r15 = t281;

    // 0x142189580: imul r15, qword ptr [rbp - 0x50]
    r15 = t282;

    // 0x142189585: lea r10, [rdx + r15]
    r10 = t283;

    // 0x142189589: sub rdi, r10
    rdi = t284;

    // 0x14218958c: add rdi, rax
    rdi = t285;

    // 0x14218958f: imul rdi, qword ptr [rbp - 0x28]
    rdi = v10351;

    // 0x142189594: sub rax, rdi
    rax = t286;

    // 0x142189597: mov rcx, rax
    rcx = v10363;

    // 0x14218959a: sub rcx, rsi
    rcx = t287;

    // 0x1421895af: add r8, rcx
    r8 = t288;

    // 0x1421895b2: add r14, rax
    r14 = t289;

    // 0x1421895b5: sub r14, r10
    r14 = t290;

    // 0x1421895bd: sub r8, r9
    r8 = v10404;

    // 0x1421895c0: sub r8, r15
    r8 = t291;

    // 0x1421895c3: sub r8, r14
    r8 = v10440;

    // 0x1421895c6: imul r8, qword ptr [rbp - 0x20]
    r8 = v10448;

    // 0x1421895cb: mov rcx, rax
    rcx = v10363;

    // 0x1421895ce: sub rcx, rdx
    rcx = t292;

    // 0x1421895d1: add rcx, qword ptr [rbp - 0x108]
    rcx = t293;

    // 0x1421895d8: add rax, qword ptr [rbp - 0x40]
    rax = t294;

    // 0x1421895dc: sub rax, r9
    rax = v10478;

    // 0x1421895df: sub rcx, r15
    rcx = t295;

    // 0x1421895e2: sub rax, r15
    rax = t296;

    // 0x1421895e5: add rdi, r10
    rdi = t297;

    // 0x1421895e8: sub rcx, r14
    rcx = v10494;

    // 0x1421895eb: sub rax, r14
    rax = v10502;

    // 0x1421895ee: add rdi, r14
    rdi = v10510;

    // 0x1421895f1: sub rcx, r8
    rcx = t298;

    // 0x1421895f4: sub rax, r8
    rax = t299;

    // 0x1421895f7: add rdi, r8
    rdi = t300;

    // 0x1421895fa: mov r15, qword ptr [rbp - 0x48]
    r15 = v7631;

    // 0x142189602: sub rax, rcx
    rax = v10550;

    // 0x142189605: add rdi, rcx
    rdi = v10558;

    // 0x142189612: add rcx, rdi
    rcx = t301;

    // 0x142189619: add rcx, rax
    rcx = v10590;

    // 0x142189629: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3004;

    // 0x142189630: sub rsi, rbx
    rsi = t302;

    // 0x142189633: mov r8, qword ptr [rbp - 0x130]
    r8 = v9204;

    // 0x14218963e: sub rax, rbx
    rax = t303;

    // 0x142189641: sub rax, r8
    rax = v10635;

    // 0x14218964e: add rdx, rax
    rdx = t304;

    // 0x142189651: lea rax, [r8 + rbx]
    rax = v10028;

    // 0x142189655: sub rsi, r8
    rsi = v10621;

    // 0x14218965c: add rax, rdx
    rax = v10661;

    // 0x14218965f: sub rsi, rdx
    rsi = v10663;

    // 0x142189666: mov rbx, r12
    rbx = v9879;

    // 0x142189669: add rsi, rax
    rsi = v10675;

    // 0x14218966c: mov rax, rsi
    rax = v10697;

    // 0x14218966f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3017;

    // 0x142189676: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8524;

    // 0x14218967d: sub rdx, rsi
    rdx = t305;

    // 0x142189680: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v10711;

    // 0x142189688: add rdx, rsi
    rdx = t306;

    // 0x14218968b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3019;

    // 0x142189692: mov r9, qword ptr [rbp - 0x100]
    r9 = v3032;

    // 0x142189699: sub rsi, r9
    rsi = t307;

    // 0x14218969c: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t308;

    // 0x1421896a4: mov r10, qword ptr [rbp - 0x68]
    r10 = v9182;

    // 0x1421896af: mov r8, qword ptr [rbp - 0x148]
    r8 = v7252;

    // 0x1421896bd: add rsi, r9
    rsi = t309;

    // 0x1421896c0: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4682;

    // 0x1421896c7: sub r9, rdi
    r9 = v10733;

    // 0x1421896d1: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x1421896d8: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7920;

    // 0x1421896e3: mov r8, qword ptr [rbp - 0x90]
    r8 = v8470;

    // 0x1421896ef: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8590;

    // 0x1421896fb: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8926;

    // 0x142189707: mov r8, qword ptr [rbp - 0x88]
    r8 = v9427;

    // 0x142189713: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9587;

    // 0x14218972a: mov r8, qword ptr [rbp - 0x80]
    r8 = v10161;

    // 0x142189756: setne al
    rax = t310;

    // 0x142189759: or al, byte ptr [rbp - 1]
    rax = t310;

    // 0x14218975c: and al, r10b
    rax = t311;

    // 0x142189762: or rax, rbx
    rax = v10695;

    // 0x142189769: add rax, rdi
    rax = v10773;

    // 0x14218977e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2803;

    // 0x142189788: add rax, qword ptr [rbp - 0x178]
    rax = t312;

    // 0x1421897a0: mov r11, qword ptr [rbp - 0x50]
    r11 = v4489;

    // 0x1421897a4: imul rax, r11
    rax = t313;

    // 0x1421897a8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6019;

    // 0x1421897af: mov r9, qword ptr [rbp - 0x160]
    r9 = v7347;

    // 0x1421897bc: mov rdi, rsi
    rdi = v11034;

    // 0x1421897bf: sub rdx, rax
    rdx = t314;

    // 0x1421897c2: add rcx, rdx
    rcx = t315;

    // 0x1421897c5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6761;

    // 0x1421897cd: add rax, rcx
    rax = v11018;

    // 0x1421897d0: sub rdx, rcx
    rdx = v11044;

    // 0x1421897d3: add rdx, qword ptr [rbp - 0x138]
    rdx = t316;

    // 0x1421897e4: sub rcx, rax
    rcx = t317;

    // 0x1421897e7: mov r10, qword ptr [rbp - 0x10]
    r10 = v7276;

    // 0x1421897ef: sub rdx, rcx
    rdx = v11082;

    // 0x1421897fc: add rsi, rdx
    rsi = t318;

    // 0x1421897ff: add rcx, rax
    rcx = v11066;

    // 0x14218980c: add rax, rcx
    rax = t319;

    // 0x142189813: add rax, rsi
    rax = v11134;

    // 0x14218983c: add rcx, rax
    rcx = v11177;

    // 0x142189851: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6323;

    // 0x142189863: lea rcx, [rdx + rax]
    rcx = v11216;

    // 0x142189867: imul rcx, r11
    rcx = t320;

    // 0x14218986b: sub rdx, rcx
    rdx = t321;

    // 0x142189878: add rsi, rdx
    rsi = t322;

    // 0x14218987b: imul rsi, qword ptr [rbp - 0x28]
    rsi = v11234;

    // 0x142189880: sub rdx, rsi
    rdx = t323;

    // 0x142189883: add rax, rdx
    rax = t324;

    // 0x14218988a: sub rdx, rax
    rdx = v11246;

    // 0x142189897: add r8, rdx
    r8 = t325;

    // 0x14218989a: imul r8, qword ptr [rbp - 0x70]
    r8 = v11276;

    // 0x1421898ad: sub rdx, r8
    rdx = t326;

    // 0x1421898b0: add r9, rdx
    r9 = t327;

    // 0x1421898b7: sub rdx, r9
    rdx = v11294;

    // 0x1421898c4: add r10, rdx
    r10 = t328;

    // 0x1421898cb: sub rdx, r10
    rdx = v11314;

    // 0x1421898d8: add rdx, r11
    rdx = t329;

    // 0x1421898db: add rdx, 0x6c2fb
    rdx = t330;

    // 0x1421898e6: add rdi, qword ptr [rbp - 0x58]
    rdi = v2965;

    // 0x1421898ea: add rdi, rcx
    rdi = t331;

    // 0x1421898ed: add rdi, rsi
    rdi = t332;

    // 0x1421898f0: add rdi, rax
    rdi = v11382;

    // 0x1421898f3: add rdi, r8
    rdi = t333;

    // 0x1421898f6: add rdi, r9
    rdi = v11398;

    // 0x1421898f9: add rdi, r10
    rdi = v11406;

    // 0x1421898fc: add rdi, rdx
    rdi = v11414;

    // 0x142189909: add rax, rdi
    rax = t334;

    // 0x14218990c: add rax, r14
    rax = t335;

    // 0x142189916: pop rbp
    rbp = v2057;

    // 0x140394be2: mov rsp, r12
    rsp = v10790;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10805;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10818;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10831;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10844;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10857;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10881;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10602;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10705;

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
    rbx = v10723;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10765;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10967;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11480;

    // 0x14014ff7b: mov rax, rcx
    rax = v11474;

    // 0x14014ff88: mov r10, rsi
    r10 = v11608;

    // 0x14014ff8b: imul r10, r8
    r10 = t336;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11616;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t337;

    // 0x14014ff96: mov rcx, r10
    rcx = v11616;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t338;

    // 0x14014ff9d: shr rbx, cl
    rbx = t339;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11530;

    // 0x14014ffa3: xor rbx, r10
    rbx = t340;

    // 0x14014ffa6: imul rbx, r8
    rbx = t341;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t342;

    // 0x14014ffad: shl rax, 0x30
    rax = t343;

    // 0x14014ffb1: or rax, r9
    rax = t344;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t345;

    // 0x14014ffc9: neg rcx
    rcx = t346;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t347;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t348;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t349;

    // 0x14014fff8: imul rdx, rbx
    rdx = t350;

    // 0x140150003: sub r9, rdx
    r9 = t351;

    // 0x140150006: mov rdx, rax
    rdx = v11672;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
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
    *(uint8_t*)0x7fff001fee77 = t359;
    *(uint8_t*)0x7fff001fee76 = t360;
    *(uint8_t*)0x7fff001fee75 = t361;
    *(uint8_t*)0x7fff001fee74 = t362;
    *(uint8_t*)0x7fff001fee73 = t363;
    *(uint8_t*)0x7fff001fee72 = t364;
    *(uint8_t*)0x7fff001fee71 = t365;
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
    *(uint8_t*)0x7fff001fee97 = t366;
    *(uint8_t*)0x7fff001fee96 = t367;
    *(uint8_t*)0x7fff001fee95 = t368;
    *(uint8_t*)0x7fff001fee94 = t369;
    *(uint8_t*)0x7fff001fee93 = t370;
    *(uint8_t*)0x7fff001fee92 = t371;
    *(uint8_t*)0x7fff001fee91 = t372;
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
    *(uint8_t*)0x7fff001feecf = t373;
    *(uint8_t*)0x7fff001feece = t374;
    *(uint8_t*)0x7fff001feecd = t375;
    *(uint8_t*)0x7fff001feecc = t376;
    *(uint8_t*)0x7fff001feecb = t377;
    *(uint8_t*)0x7fff001feeca = t378;
    *(uint8_t*)0x7fff001feec9 = t379;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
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
    *(uint8_t*)0x7fff001fef2f = t387;
    *(uint8_t*)0x7fff001fef2e = t388;
    *(uint8_t*)0x7fff001fef2d = t389;
    *(uint8_t*)0x7fff001fef2c = t390;
    *(uint8_t*)0x7fff001fef2b = t391;
    *(uint8_t*)0x7fff001fef2a = t392;
    *(uint8_t*)0x7fff001fef29 = t393;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t394;
    *(uint8_t*)0x7fff001fef3e = t395;
    *(uint8_t*)0x7fff001fef3d = t396;
    *(uint8_t*)0x7fff001fef3c = t397;
    *(uint8_t*)0x7fff001fef3b = t398;
    *(uint8_t*)0x7fff001fef3a = t399;
    *(uint8_t*)0x7fff001fef39 = t400;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t401;
    *(uint8_t*)0x7fff001fef46 = t402;
    *(uint8_t*)0x7fff001fef45 = t403;
    *(uint8_t*)0x7fff001fef44 = t404;
    *(uint8_t*)0x7fff001fef43 = t405;
    *(uint8_t*)0x7fff001fef42 = t406;
    *(uint8_t*)0x7fff001fef41 = t407;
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
    *(uint8_t*)0x7fff001fef67 = t408;
    *(uint8_t*)0x7fff001fef66 = t409;
    *(uint8_t*)0x7fff001fef65 = t410;
    *(uint8_t*)0x7fff001fef64 = t411;
    *(uint8_t*)0x7fff001fef63 = t412;
    *(uint8_t*)0x7fff001fef62 = t413;
    *(uint8_t*)0x7fff001fef61 = t414;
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
    *(uint8_t*)0x7fff001fef97 = t415;
    *(uint8_t*)0x7fff001fef96 = t416;
    *(uint8_t*)0x7fff001fef95 = t417;
    *(uint8_t*)0x7fff001fef94 = t418;
    *(uint8_t*)0x7fff001fef93 = t419;
    *(uint8_t*)0x7fff001fef92 = t420;
    *(uint8_t*)0x7fff001fef91 = t421;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint8_t*)0x7fff001fef9b = t426;
    *(uint8_t*)0x7fff001fef9a = t427;
    *(uint8_t*)0x7fff001fef99 = t428;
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
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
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

    // 0x140429844: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141caeb7e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141caeb8f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142187dea: push rbp
    *(uint8_t*)0x7fff001fee37 = t408;
    *(uint8_t*)0x7fff001fee36 = t409;
    *(uint8_t*)0x7fff001fee35 = t410;
    *(uint8_t*)0x7fff001fee34 = t411;
    *(uint8_t*)0x7fff001fee33 = t412;
    *(uint8_t*)0x7fff001fee32 = t413;
    *(uint8_t*)0x7fff001fee31 = t414;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142187df5: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x142187e00: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x6d;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x78;
    *(uint8_t*)0x7fff001fed14 = 0xc6;
    *(uint8_t*)0x7fff001fed13 = 0xd6;
    *(uint8_t*)0x7fff001fed12 = 0xc8;
    *(uint8_t*)0x7fff001fed11 = 0x65;
    *(uint64_t*)0x7fff001fed10 = v2803;

    // 0x142187e0c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t436;
    *(uint8_t*)0x7fff001fee06 = t437;
    *(uint8_t*)0x7fff001fee05 = t438;
    *(uint8_t*)0x7fff001fee04 = t439;
    *(uint8_t*)0x7fff001fee03 = t440;
    *(uint8_t*)0x7fff001fee02 = t441;
    *(uint8_t*)0x7fff001fee01 = t442;
    *(uint64_t*)0x7fff001fee00 = v2816;

    // 0x142187e15: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t443;
    *(uint8_t*)0x7fff001fed6e = t444;
    *(uint8_t*)0x7fff001fed6d = t445;
    *(uint8_t*)0x7fff001fed6c = t446;
    *(uint8_t*)0x7fff001fed6b = t447;
    *(uint8_t*)0x7fff001fed6a = t448;
    *(uint8_t*)0x7fff001fed69 = t449;
    *(uint64_t*)0x7fff001fed68 = v2829;

    // 0x142187e21: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v2842;

    // 0x142187e52: cmp r9, rax
    *(bytes<0>*)<sym> = 0x48839476383023be;

    // 0x142187e7e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t450;
    *(uint8_t*)0x7fff001fedae = t451;
    *(uint8_t*)0x7fff001fedad = t452;
    *(uint8_t*)0x7fff001fedac = t453;
    *(uint8_t*)0x7fff001fedab = t454;
    *(uint8_t*)0x7fff001fedaa = t455;
    *(uint8_t*)0x7fff001feda9 = t456;
    *(uint64_t*)0x7fff001feda8 = v2919;

    // 0x142187e8c: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2855;

    // 0x142187ea6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2965;

    // 0x142187eb2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t457;
    *(uint8_t*)0x7fff001fed3e = t458;
    *(uint8_t*)0x7fff001fed3d = t459;
    *(uint8_t*)0x7fff001fed3c = t460;
    *(uint8_t*)0x7fff001fed3b = t461;
    *(uint8_t*)0x7fff001fed3a = t462;
    *(uint8_t*)0x7fff001fed39 = t463;
    *(uint64_t*)0x7fff001fed38 = v2978;

    // 0x142187ec1: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2991;

    // 0x142187ecd: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t464;
    *(uint8_t*)0x7fff001fed46 = t465;
    *(uint8_t*)0x7fff001fed45 = t466;
    *(uint8_t*)0x7fff001fed44 = t467;
    *(uint8_t*)0x7fff001fed43 = t468;
    *(uint8_t*)0x7fff001fed42 = t469;
    *(uint8_t*)0x7fff001fed41 = t470;
    *(uint64_t*)0x7fff001fed40 = v3004;

    // 0x142187ee4: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t471;
    *(uint8_t*)0x7fff001fed1e = t472;
    *(uint8_t*)0x7fff001fed1d = t473;
    *(uint8_t*)0x7fff001fed1c = t474;
    *(uint8_t*)0x7fff001fed1b = t475;
    *(uint8_t*)0x7fff001fed1a = t476;
    *(uint8_t*)0x7fff001fed19 = t477;
    *(uint64_t*)0x7fff001fed18 = v3019;

    // 0x142187ef3: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t478;
    *(uint8_t*)0x7fff001fed36 = t479;
    *(uint8_t*)0x7fff001fed35 = t480;
    *(uint8_t*)0x7fff001fed34 = t481;
    *(uint8_t*)0x7fff001fed33 = t482;
    *(uint8_t*)0x7fff001fed32 = t483;
    *(uint8_t*)0x7fff001fed31 = t484;
    *(uint64_t*)0x7fff001fed30 = v3032;

    // 0x142187f04: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec9f = t464;
    *(uint8_t*)0x7fff001fec9e = t465;
    *(uint8_t*)0x7fff001fec9d = t466;
    *(uint8_t*)0x7fff001fec9c = t467;
    *(uint8_t*)0x7fff001fec9b = t468;
    *(uint8_t*)0x7fff001fec9a = t469;
    *(uint8_t*)0x7fff001fec99 = t470;
    *(uint64_t*)0x7fff001fec98 = v3004;

    // 0x142187f3c: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fec9f = t450;
    *(uint8_t*)0x7fff001fec9e = t451;
    *(uint8_t*)0x7fff001fec9d = t452;
    *(uint8_t*)0x7fff001fec9c = t453;
    *(uint8_t*)0x7fff001fec9b = t454;
    *(uint8_t*)0x7fff001fec9a = t455;
    *(uint8_t*)0x7fff001fec99 = t456;
    *(uint64_t*)0x7fff001fec98 = v2919;

    // 0x142187f74: mov qword ptr [rdx + rcx], r14
    *(uint64_t*)0x7fff001fec98 = v2842;

    // 0x142187fac: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fec9f = t485;
    *(uint8_t*)0x7fff001fec9e = t486;
    *(uint8_t*)0x7fff001fec9d = t487;
    *(uint8_t*)0x7fff001fec9c = t488;
    *(uint8_t*)0x7fff001fec9b = t489;
    *(uint8_t*)0x7fff001fec9a = t490;
    *(uint8_t*)0x7fff001fec99 = t491;
    *(uint64_t*)0x7fff001fec98 = v2963;

    // 0x142187fe4: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fec9f = t471;
    *(uint8_t*)0x7fff001fec9e = t472;
    *(uint8_t*)0x7fff001fec9d = t473;
    *(uint8_t*)0x7fff001fec9c = t474;
    *(uint8_t*)0x7fff001fec9b = t475;
    *(uint8_t*)0x7fff001fec9a = t476;
    *(uint8_t*)0x7fff001fec99 = t477;
    *(uint64_t*)0x7fff001fec98 = v3019;

    // 0x14218801f: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fec9f = t492;
    *(uint8_t*)0x7fff001fec9e = t493;
    *(uint8_t*)0x7fff001fec9d = t494;
    *(uint8_t*)0x7fff001fec9c = t495;
    *(uint8_t*)0x7fff001fec9b = t496;
    *(uint8_t*)0x7fff001fec9a = t497;
    *(uint8_t*)0x7fff001fec99 = t498;
    *(uint64_t*)0x7fff001fec98 = v3017;

    // 0x142188026: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t492;
    *(uint8_t*)0x7fff001fed26 = t493;
    *(uint8_t*)0x7fff001fed25 = t494;
    *(uint8_t*)0x7fff001fed24 = t495;
    *(uint8_t*)0x7fff001fed23 = t496;
    *(uint8_t*)0x7fff001fed22 = t497;
    *(uint8_t*)0x7fff001fed21 = t498;
    *(uint64_t*)0x7fff001fed20 = v3017;

    // 0x142188077: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3339;

    // 0x14218807f: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fec98 = v3439;

    // 0x1421880c1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe948b97eacbf416d;

    // 0x1421880d5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe948b97eacbf416e;

    // 0x1421880e5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t485;
    *(uint8_t*)0x7fff001fed4e = t486;
    *(uint8_t*)0x7fff001fed4d = t487;
    *(uint8_t*)0x7fff001fed4c = t488;
    *(uint8_t*)0x7fff001fed4b = t489;
    *(uint8_t*)0x7fff001fed4a = t490;
    *(uint8_t*)0x7fff001fed49 = t491;
    *(uint64_t*)0x7fff001fed48 = v2963;

    // 0x142188103: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x425df34f7cb4236d;

    // 0x142188106: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142188117: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x425df34f7cb4236e;

    // 0x142188125: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3624;

    // 0x142188141: cmp r8, 8
    *(bytes<0>*)<sym> = t499;

    // 0x142188145: adc edi, 0
    *(bytes<0>*)<sym> = t500;

    // 0x142188152: mov qword ptr [r9 + rcx], rax
    *(uint64_t*)0x7fff001fec98 = v3420;

    // 0x142188164: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3716;

    // 0x142188180: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3743;

    // 0x14218822b: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xffffff162f87bd41;

    // 0x14218824a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffffffff5f6ffaae;

    // 0x142188254: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x1052ce03a9;

    // 0x142188268: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x60;
    *(uint8_t*)0x7fff001fed2e = 0x38;
    *(uint8_t*)0x7fff001fed2d = 0x9;
    *(uint8_t*)0x7fff001fed2c = 0xf9;
    *(uint8_t*)0x7fff001fed2b = 0x82;
    *(uint8_t*)0x7fff001fed2a = 0xb6;
    *(uint8_t*)0x7fff001fed29 = 0x41;
    *(uint64_t*)0x7fff001fed28 = v4047;

    // 0x142188279: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x83;
    *(uint8_t*)0x7fff001fedbe = 0xb1;
    *(uint8_t*)0x7fff001fedbd = 0xa3;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x85;
    *(uint8_t*)0x7fff001fedba = 0xe6;
    *(uint8_t*)0x7fff001fedb9 = 0xb4;
    *(uint64_t*)0x7fff001fedb8 = v3536;

    // 0x142188356: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t501;
    *(uint8_t*)0x7fff001fee0e = t502;
    *(uint8_t*)0x7fff001fee0d = t503;
    *(uint8_t*)0x7fff001fee0c = t504;
    *(uint8_t*)0x7fff001fee0b = t505;
    *(uint8_t*)0x7fff001fee0a = t506;
    *(uint8_t*)0x7fff001fee09 = t507;
    *(uint64_t*)0x7fff001fee08 = v4252;

    // 0x1421883bc: cmp r14, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x1421883c6: mov qword ptr [r12 + r10], rax
    *(uint8_t*)0x7fff001fec9f = 0x60;
    *(uint8_t*)0x7fff001fec9e = 0x38;
    *(uint8_t*)0x7fff001fec9d = 0x9;
    *(uint8_t*)0x7fff001fec9c = 0xf9;
    *(uint8_t*)0x7fff001fec9b = 0x82;
    *(uint8_t*)0x7fff001fec9a = 0xb6;
    *(uint8_t*)0x7fff001fec99 = 0x41;
    *(uint64_t*)0x7fff001fec98 = v4458;

    // 0x1421883ce: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4471;

    // 0x1421883da: and eax, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1421883e3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t510;
    *(uint8_t*)0x7fff001fede6 = t511;
    *(uint8_t*)0x7fff001fede5 = t512;
    *(uint8_t*)0x7fff001fede4 = t513;
    *(uint8_t*)0x7fff001fede3 = t514;
    *(uint8_t*)0x7fff001fede2 = t515;
    *(uint8_t*)0x7fff001fede1 = t516;
    *(uint64_t*)0x7fff001fede0 = v4489;

    // 0x14218845e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3562;

    // 0x1421884de: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4682;

    // 0x142188517: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4791;

    // 0x142188577: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3037e0f9a6a55294;

    // 0x142188584: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1421885fb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t517;
    *(uint8_t*)0x7fff001fed8e = t518;
    *(uint8_t*)0x7fff001fed8d = t519;
    *(uint8_t*)0x7fff001fed8c = t520;
    *(uint8_t*)0x7fff001fed8b = t521;
    *(uint8_t*)0x7fff001fed8a = t522;
    *(uint8_t*)0x7fff001fed89 = t523;
    *(uint64_t*)0x7fff001fed88 = v5141;

    // 0x14218863b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5213;

    // 0x14218864c: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5246;

    // 0x142188660: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5263;

    // 0x142188671: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5283;

    // 0x1421886b9: cmp r14d, 0x90b5d0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421886c5: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421886ed: cmp r14d, 0xbe3215
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421886f9: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142188746: cmp qword ptr [rbp - 0x60], rax
    *(bytes<0>*)<sym> = v5213;

    // 0x14218874e: cmp r8, rax
    *(bytes<0>*)<sym> = v5301;

    // 0x142188772: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142188781: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421887ad: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xd7;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xbe;
    *(uint8_t*)0x7fff001fecb4 = 0x32;
    *(uint8_t*)0x7fff001fecb3 = 0x15;
    *(uint8_t*)0x7fff001fecb2 = 0x90;
    *(uint8_t*)0x7fff001fecb1 = 0xb5;
    *(uint64_t*)0x7fff001fecb0 = v5791;

    // 0x14218886b: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x14;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v5989;

    // 0x142188880: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xe2;
    *(uint8_t*)0x7fff001fed86 = 0xa5;
    *(uint8_t*)0x7fff001fed85 = 0x99;
    *(uint8_t*)0x7fff001fed84 = 0xc2;
    *(uint8_t*)0x7fff001fed83 = 0x3e;
    *(uint8_t*)0x7fff001fed82 = 0x77;
    *(uint8_t*)0x7fff001fed81 = 0xa9;
    *(uint64_t*)0x7fff001fed80 = v6019;

    // 0x142188992: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6323;

    // 0x1421889c7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t524;
    *(uint8_t*)0x7fff001fecbe = t525;
    *(uint8_t*)0x7fff001fecbd = t526;
    *(uint8_t*)0x7fff001fecbc = t527;
    *(uint8_t*)0x7fff001fecbb = t528;
    *(uint8_t*)0x7fff001fecba = t529;
    *(uint8_t*)0x7fff001fecb9 = t530;
    *(uint64_t*)0x7fff001fecb8 = v6394;

    // 0x142188a99: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6637;

    // 0x142188af2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x417b7eab17403a83;

    // 0x142188b06: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6761;

    // 0x142188b36: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x75;
    *(uint8_t*)0x7fff001fecc6 = 0xe2;
    *(uint8_t*)0x7fff001fecc5 = 0x6d;
    *(uint8_t*)0x7fff001fecc4 = 0x57;
    *(uint8_t*)0x7fff001fecc3 = 0xce;
    *(uint8_t*)0x7fff001fecc2 = 0x89;
    *(uint8_t*)0x7fff001fecc1 = 0x16;
    *(uint64_t*)0x7fff001fecc0 = v6830;

    // 0x142188bc8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x65;
    *(uint8_t*)0x7fff001fecde = 0x8a;
    *(uint8_t*)0x7fff001fecdd = 0xbe;
    *(uint8_t*)0x7fff001fecdc = 0x66;
    *(uint8_t*)0x7fff001fecdb = 0x7e;
    *(uint8_t*)0x7fff001fecda = 0xf4;
    *(uint8_t*)0x7fff001fecd9 = 0xfa;
    *(uint64_t*)0x7fff001fecd8 = v6993;

    // 0x142188c11: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x96;
    *(uint8_t*)0x7fff001fece6 = 0xf2;
    *(uint8_t*)0x7fff001fece5 = 0xd7;
    *(uint8_t*)0x7fff001fece4 = 0x32;
    *(uint8_t*)0x7fff001fece3 = 0x2e;
    *(uint8_t*)0x7fff001fece2 = 0xdc;
    *(uint8_t*)0x7fff001fece1 = 0x68;
    *(uint64_t*)0x7fff001fece0 = v7073;

    // 0x142188c2d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t531;
    *(uint8_t*)0x7fff001fed96 = t532;
    *(uint8_t*)0x7fff001fed95 = t533;
    *(uint8_t*)0x7fff001fed94 = t534;
    *(uint8_t*)0x7fff001fed93 = t535;
    *(uint8_t*)0x7fff001fed92 = t536;
    *(uint8_t*)0x7fff001fed91 = t537;
    *(uint64_t*)0x7fff001fed90 = v7110;

    // 0x142188c34: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t538;
    *(uint8_t*)0x7fff001feda6 = t539;
    *(uint8_t*)0x7fff001feda5 = t540;
    *(uint8_t*)0x7fff001feda4 = t541;
    *(uint8_t*)0x7fff001feda3 = t542;
    *(uint8_t*)0x7fff001feda2 = t543;
    *(uint8_t*)0x7fff001feda1 = t544;
    *(uint64_t*)0x7fff001feda0 = v6866;

    // 0x142188c3b: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v7093;

    // 0x142188c56: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7157;

    // 0x142188ca6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xf0;
    *(uint8_t*)0x7fff001fecee = 0x9a;
    *(uint8_t*)0x7fff001feced = 0x92;
    *(uint8_t*)0x7fff001fecec = 0xb1;
    *(uint8_t*)0x7fff001feceb = 0xa6;
    *(uint8_t*)0x7fff001fecea = 0x22;
    *(uint8_t*)0x7fff001fece9 = 0x5;
    *(uint64_t*)0x7fff001fece8 = v7252;

    // 0x142188cc0: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7276;

    // 0x142188cf3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xcd;
    *(uint8_t*)0x7fff001fecd6 = 0x25;
    *(uint8_t*)0x7fff001fecd5 = 0x59;
    *(uint8_t*)0x7fff001fecd4 = 0x43;
    *(uint8_t*)0x7fff001fecd3 = 0x91;
    *(uint8_t*)0x7fff001fecd2 = 0xaf;
    *(uint8_t*)0x7fff001fecd1 = 0x85;
    *(uint64_t*)0x7fff001fecd0 = v7347;

    // 0x142188de4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7631;

    // 0x142188e2f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9bc780620d156ce4;

    // 0x142188e6f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xd9;
    *(uint8_t*)0x7fff001fecfe = 0x33;
    *(uint8_t*)0x7fff001fecfd = 0xc1;
    *(uint8_t*)0x7fff001fecfc = 0x4b;
    *(uint8_t*)0x7fff001fecfb = 0x5e;
    *(uint8_t*)0x7fff001fecfa = 0xde;
    *(uint8_t*)0x7fff001fecf9 = 0x1;
    *(uint64_t*)0x7fff001fecf8 = v7796;

    // 0x142188ec8: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t545;
    *(uint8_t*)0x7fff001fed96 = t546;
    *(uint8_t*)0x7fff001fed95 = t547;
    *(uint8_t*)0x7fff001fed94 = t548;
    *(uint8_t*)0x7fff001fed93 = t549;
    *(uint8_t*)0x7fff001fed92 = t550;
    *(uint8_t*)0x7fff001fed91 = t551;
    *(uint64_t*)0x7fff001fed90 = v7920;

    // 0x142188f10: and edi, 0x1e36b4
    *(bytes<0>*)<sym> = t552;

    // 0x142188f1b: cmp rcx, rdx
    *(bytes<0>*)<sym> = t553;

    // 0x142188f21: or ebx, edi
    *(bytes<0>*)<sym> = t554;

    // 0x142188f23: cmp rdx, rsi
    *(bytes<0>*)<sym> = t555;

    // 0x142188f26: adc eax, 0
    *(bytes<0>*)<sym> = t556;

    // 0x142188f29: sub eax, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x142188f2b: add eax, 0x2f1b5a
    *(bytes<0>*)<sym> = t558;

    // 0x142188ff4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8385;

    // 0x14218900f: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7745;

    // 0x14218901a: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t559;
    *(uint8_t*)0x7fff001feda6 = t560;
    *(uint8_t*)0x7fff001feda5 = t561;
    *(uint8_t*)0x7fff001feda4 = t562;
    *(uint8_t*)0x7fff001feda3 = t563;
    *(uint8_t*)0x7fff001feda2 = t564;
    *(uint8_t*)0x7fff001feda1 = t565;
    *(uint64_t*)0x7fff001feda0 = v8470;

    // 0x142189057: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t566;
    *(uint8_t*)0x7fff001fed9e = t567;
    *(uint8_t*)0x7fff001fed9d = t568;
    *(uint8_t*)0x7fff001fed9c = t569;
    *(uint8_t*)0x7fff001fed9b = t570;
    *(uint8_t*)0x7fff001fed9a = t571;
    *(uint8_t*)0x7fff001fed99 = t572;
    *(uint64_t*)0x7fff001fed98 = v8524;

    // 0x142189078: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t573;
    *(uint8_t*)0x7fff001fed6e = t574;
    *(uint8_t*)0x7fff001fed6d = t575;
    *(uint8_t*)0x7fff001fed6c = t576;
    *(uint8_t*)0x7fff001fed6b = t577;
    *(uint8_t*)0x7fff001fed6a = t578;
    *(uint8_t*)0x7fff001fed69 = t579;
    *(uint64_t*)0x7fff001fed68 = v8590;

    // 0x1421890f2: cmp r8, rbx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x1421890fc: add eax, r15d
    *(bytes<0>*)<sym> = t580;

    // 0x1421890ff: add eax, r9d
    *(bytes<0>*)<sym> = t581;

    // 0x14218910f: cmp rsi, r11
    *(bytes<0>*)<sym> = t582;

    // 0x142189112: adc eax, r12d
    *(bytes<0>*)<sym> = t583;

    // 0x142189115: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x800;

    // 0x142189118: sbb eax, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x14218913d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8882;

    // 0x14218914f: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8904;

    // 0x14218915d: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t585;
    *(uint8_t*)0x7fff001fed56 = t586;
    *(uint8_t*)0x7fff001fed55 = t587;
    *(uint8_t*)0x7fff001fed54 = t588;
    *(uint8_t*)0x7fff001fed53 = t589;
    *(uint8_t*)0x7fff001fed52 = t590;
    *(uint8_t*)0x7fff001fed51 = t591;
    *(uint64_t*)0x7fff001fed50 = v8926;

    // 0x1421891b8: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421891c5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x38;
    *(uint8_t*)0x7fff001fed0b = 0x1c;
    *(uint8_t*)0x7fff001fed0a = 0xf2;
    *(uint8_t*)0x7fff001fed09 = 0x49;
    *(uint64_t*)0x7fff001fed08 = v9067;

    // 0x1421891cc: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421891d3: cmp r9, r11
    *(bytes<0>*)<sym> = 0x2eabba68be2;

    // 0x14218920d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9182;

    // 0x14218921c: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9204;

    // 0x142189258: cmp rax, rsi
    *(bytes<0>*)<sym> = t592;

    // 0x142189269: cmp rsi, rdx
    *(bytes<0>*)<sym> = t593;

    // 0x14218926c: adc r10d, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x14218926f: cmp rax, rdx
    *(bytes<0>*)<sym> = t595;

    // 0x142189272: sbb r10d, 0
    *(bytes<0>*)<sym> = t596;

    // 0x14218928b: mov qword ptr [rdx + rax - 0x70], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9353;

    // 0x1421892b8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x34;
    *(uint8_t*)0x7fff001fedae = 0x52;
    *(uint8_t*)0x7fff001fedad = 0x8f;
    *(uint8_t*)0x7fff001fedac = 0x22;
    *(uint8_t*)0x7fff001fedab = 0xd8;
    *(uint8_t*)0x7fff001fedaa = 0x98;
    *(uint8_t*)0x7fff001feda9 = 0xd5;
    *(uint64_t*)0x7fff001feda8 = v9427;

    // 0x14218933d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t597;
    *(uint8_t*)0x7fff001fed8e = t598;
    *(uint8_t*)0x7fff001fed8d = t599;
    *(uint8_t*)0x7fff001fed8c = t600;
    *(uint8_t*)0x7fff001fed8b = t601;
    *(uint8_t*)0x7fff001fed8a = t602;
    *(uint8_t*)0x7fff001fed89 = t603;
    *(uint64_t*)0x7fff001fed88 = v9565;

    // 0x14218934b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t604;
    *(uint8_t*)0x7fff001fed4e = t605;
    *(uint8_t*)0x7fff001fed4d = t606;
    *(uint8_t*)0x7fff001fed4c = t607;
    *(uint8_t*)0x7fff001fed4b = t608;
    *(uint8_t*)0x7fff001fed4a = t609;
    *(uint8_t*)0x7fff001fed49 = t610;
    *(uint64_t*)0x7fff001fed48 = v9587;

    // 0x1421893be: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9709;

    // 0x1421893c6: cmp r9, rcx
    *(bytes<0>*)<sym> = t611;

    // 0x1421893c9: adc edx, edi
    *(bytes<0>*)<sym> = t612;

    // 0x142189476: or r15d, r9d
    *(bytes<0>*)<sym> = t613;

    // 0x142189479: cmp rsi, rcx
    *(bytes<0>*)<sym> = v9945;

    // 0x14218947c: adc ebx, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x142189482: cmp rsi, rdx
    *(bytes<0>*)<sym> = v9945;

    // 0x142189485: sbb ebx, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x1421894e5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t616;
    *(uint8_t*)0x7fff001fedb6 = t617;
    *(uint8_t*)0x7fff001fedb5 = t618;
    *(uint8_t*)0x7fff001fedb4 = t619;
    *(uint8_t*)0x7fff001fedb3 = t620;
    *(uint8_t*)0x7fff001fedb2 = t621;
    *(uint8_t*)0x7fff001fedb1 = t622;
    *(uint64_t*)0x7fff001fedb0 = v10161;

    // 0x142189531: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x9e;
    *(uint8_t*)0x7fff001fedf6 = 0x67;
    *(uint8_t*)0x7fff001fedf5 = 0x23;
    *(uint8_t*)0x7fff001fedf4 = 0x79;
    *(uint8_t*)0x7fff001fedf3 = 0xc2;
    *(uint8_t*)0x7fff001fedf2 = 0x94;
    *(uint8_t*)0x7fff001fedf1 = 0x53;
    *(uint64_t*)0x7fff001fedf0 = v10240;

    // 0x14218954c: cmp r10, rdx
    *(bytes<0>*)<sym> = t623;

    // 0x14218954f: adc r15d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t624;

    // 0x1421896df: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t625;
    *(uint8_t*)0x7fff001fee46 = t626;
    *(uint8_t*)0x7fff001fee45 = t627;
    *(uint8_t*)0x7fff001fee44 = t628;
    *(uint8_t*)0x7fff001fee43 = t629;
    *(uint8_t*)0x7fff001fee42 = t630;
    *(uint8_t*)0x7fff001fee41 = t631;
    *(uint64_t*)0x7fff001fee40 = v10792;

    // 0x1421896ea: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t632;
    *(uint8_t*)0x7fff001fee4e = t633;
    *(uint8_t*)0x7fff001fee4d = t634;
    *(uint8_t*)0x7fff001fee4c = t635;
    *(uint8_t*)0x7fff001fee4b = t636;
    *(uint8_t*)0x7fff001fee4a = t637;
    *(uint8_t*)0x7fff001fee49 = t638;
    *(uint64_t*)0x7fff001fee48 = v10805;

    // 0x1421896f6: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t639;
    *(uint8_t*)0x7fff001fee76 = t640;
    *(uint8_t*)0x7fff001fee75 = t641;
    *(uint8_t*)0x7fff001fee74 = t642;
    *(uint8_t*)0x7fff001fee73 = t643;
    *(uint8_t*)0x7fff001fee72 = t644;
    *(uint8_t*)0x7fff001fee71 = t645;
    *(uint64_t*)0x7fff001fee70 = v10818;

    // 0x142189702: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t646;
    *(uint8_t*)0x7fff001fee8e = t647;
    *(uint8_t*)0x7fff001fee8d = t648;
    *(uint8_t*)0x7fff001fee8c = t649;
    *(uint8_t*)0x7fff001fee8b = t650;
    *(uint8_t*)0x7fff001fee8a = t651;
    *(uint8_t*)0x7fff001fee89 = t652;
    *(uint64_t*)0x7fff001fee88 = v10831;

    // 0x14218970e: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = 0x34;
    *(uint8_t*)0x7fff001fee96 = 0x52;
    *(uint8_t*)0x7fff001fee95 = 0x8f;
    *(uint8_t*)0x7fff001fee94 = 0x22;
    *(uint8_t*)0x7fff001fee93 = 0xd8;
    *(uint8_t*)0x7fff001fee92 = 0x98;
    *(uint8_t*)0x7fff001fee91 = 0xd5;
    *(uint64_t*)0x7fff001fee90 = v10844;

    // 0x14218971a: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t653;
    *(uint8_t*)0x7fff001feece = t654;
    *(uint8_t*)0x7fff001feecd = t655;
    *(uint8_t*)0x7fff001feecc = t656;
    *(uint8_t*)0x7fff001feecb = t657;
    *(uint8_t*)0x7fff001feeca = t658;
    *(uint8_t*)0x7fff001feec9 = t659;
    *(uint64_t*)0x7fff001feec8 = v10857;

    // 0x142189722: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t660;
    *(uint8_t*)0x7fff001feeee = t661;
    *(uint8_t*)0x7fff001feeed = t662;
    *(uint8_t*)0x7fff001feeec = t663;
    *(uint8_t*)0x7fff001feeeb = t664;
    *(uint8_t*)0x7fff001feeea = t665;
    *(uint8_t*)0x7fff001feee9 = t666;
    *(uint64_t*)0x7fff001feee8 = v9901;

    // 0x14218972e: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t667;
    *(uint8_t*)0x7fff001fef2e = t668;
    *(uint8_t*)0x7fff001fef2d = t669;
    *(uint8_t*)0x7fff001fef2c = t670;
    *(uint8_t*)0x7fff001fef2b = t671;
    *(uint8_t*)0x7fff001fef2a = t672;
    *(uint8_t*)0x7fff001fef29 = t673;
    *(uint64_t*)0x7fff001fef28 = v10881;

    // 0x142189736: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t674;
    *(uint8_t*)0x7fff001fef36 = t675;
    *(uint8_t*)0x7fff001fef35 = t676;
    *(uint8_t*)0x7fff001fef34 = t677;
    *(uint8_t*)0x7fff001fef33 = t678;
    *(uint8_t*)0x7fff001fef32 = t679;
    *(uint8_t*)0x7fff001fef31 = t680;
    *(uint64_t*)0x7fff001fef30 = v10602;

    // 0x14218973e: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t681;
    *(uint8_t*)0x7fff001fef46 = t682;
    *(uint8_t*)0x7fff001fef45 = t683;
    *(uint8_t*)0x7fff001fef44 = t684;
    *(uint8_t*)0x7fff001fef43 = t685;
    *(uint8_t*)0x7fff001fef42 = t686;
    *(uint8_t*)0x7fff001fef41 = t687;
    *(uint64_t*)0x7fff001fef40 = v10705;

    // 0x142189746: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t688;
    *(uint8_t*)0x7fff001fef96 = t689;
    *(uint8_t*)0x7fff001fef95 = t690;
    *(uint8_t*)0x7fff001fef94 = t691;
    *(uint8_t*)0x7fff001fef93 = t692;
    *(uint8_t*)0x7fff001fef92 = t693;
    *(uint8_t*)0x7fff001fef91 = t694;
    *(uint64_t*)0x7fff001fef90 = v10723;

    // 0x14218974e: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t695;
    *(uint8_t*)0x7fff001fef9e = t696;
    *(uint8_t*)0x7fff001fef9d = t697;
    *(uint8_t*)0x7fff001fef9c = t698;
    *(uint8_t*)0x7fff001fef9b = t699;
    *(uint8_t*)0x7fff001fef9a = t700;
    *(uint8_t*)0x7fff001fef99 = t701;
    *(uint64_t*)0x7fff001fef98 = v10765;

    // 0x14218976c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10967;

    // 0x142189816: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t702;
    *(uint8_t*)0x7fff001fefde = t703;
    *(uint8_t*)0x7fff001fefdd = t704;
    *(uint8_t*)0x7fff001fefdc = t705;
    *(uint8_t*)0x7fff001fefdb = t706;
    *(uint8_t*)0x7fff001fefda = t707;
    *(uint8_t*)0x7fff001fefd9 = t708;
    *(uint64_t*)0x7fff001fefd8 = v11146;

    // 0x14218983f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11189;

    // 0x140394be5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x140394bea;

    // 0x140394bf2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x140394bf6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x34;
    *(uint8_t*)0x7fff001feff6 = 0x52;
    *(uint8_t*)0x7fff001feff5 = 0x8f;
    *(uint8_t*)0x7fff001feff4 = 0x22;
    *(uint8_t*)0x7fff001feff3 = 0xd8;
    *(uint8_t*)0x7fff001feff2 = 0x98;
    *(uint8_t*)0x7fff001feff1 = 0xd5;
    *(uint64_t*)0x7fff001feff0 = v11486;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t709;
    *(uint8_t*)0x7fff001fefee = t710;
    *(uint8_t*)0x7fff001fefed = t711;
    *(uint8_t*)0x7fff001fefec = t712;
    *(uint8_t*)0x7fff001fefeb = t713;
    *(uint8_t*)0x7fff001fefea = t714;
    *(uint8_t*)0x7fff001fefe9 = t715;
    *(uint64_t*)0x7fff001fefe8 = v11494;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t716;
    *(uint8_t*)0x7fff001fefe6 = t717;
    *(uint8_t*)0x7fff001fefe5 = t718;
    *(uint8_t*)0x7fff001fefe4 = t719;
    *(uint8_t*)0x7fff001fefe3 = t720;
    *(uint8_t*)0x7fff001fefe2 = t721;
    *(uint8_t*)0x7fff001fefe1 = t722;
    *(uint64_t*)0x7fff001fefe0 = v11526;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t723;
    *(uint8_t*)0x7fff001fefde = t724;
    *(uint8_t*)0x7fff001fefdd = t725;
    *(uint8_t*)0x7fff001fefdc = t726;
    *(uint8_t*)0x7fff001fefdb = t727;
    *(uint8_t*)0x7fff001fefda = t728;
    *(uint8_t*)0x7fff001fefd9 = t729;
    *(uint64_t*)0x7fff001fefd8 = v11524;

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
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;
```
