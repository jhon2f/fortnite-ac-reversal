# Devirtualized pseudocode — chain driver_140394bf6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140394bf6` |
| seed | `0xfd001b6d63062890` |
| insns_emulated | `4117` |
| expected_insns | `1650` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590c89a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1545 |
| raw mem_writes | 6272 |
| stmts after lifting | 3087 |
| constant-only writes before fold | 1629 |
| constant-only writes after fold  | 1629 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 975 |
| CSE duplicate RHS avoided | 87 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590c89c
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
    t9 = (v3823 - v2887)
   t10 = (v3825 + v3370)
   t11 = (v4156 ^ v4152)
   t12 = (v4158 * v4152)
   t13 = (v4169 >> 0x3c)
   t14 = (v4178 >> 0x20)
   t15 = (v4180 >> (zext<64>(extract<7:0>(v4171)) & 0x3f))
   t16 = (v4187 ^ v4165)
   t17 = (v4203 ^ v4201)
   t18 = (v4205 * v4201)
   t19 = (v4216 >> 0x3c)
   t20 = (v4225 >> 0x20)
   t21 = (v4227 >> (zext<64>(extract<7:0>(v4218)) & 0x3f))
   t22 = (v4194 * v4152)
   t23 = (v4234 ^ v4212)
   t24 = (v4245 * v4201)
   t25 = (v4241 ^ v4252)
   t26 = (v4265 ^ v4263)
   t27 = (v4267 * v4263)
   t28 = (v4278 >> 0x3c)
   t29 = (v4287 >> 0x20)
   t30 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t31 = (v4303 ^ v4256)
   t32 = (v4296 ^ v4274)
   t33 = (v4312 * v4263)
   t34 = (v4319 ^ v4252)
   t35 = (v4341 ^ v4323)
   t36 = (v4364 - v4154)
   t37 = (v4343 | v4305)
   t38 = concat(0x0, ((v4386 == 1) ? 0x1 : 0x0))
   t39 = (v4392 ^ v4390)
   t40 = (v4394 * v4390)
   t41 = (v4405 >> 0x3c)
   t42 = (v4414 >> 0x20)
   t43 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
   t44 = (v4423 ^ v4401)
   t45 = (v4430 * v4390)
   t46 = (v4437 ^ v4252)
   t47 = concat(0x0, ((v4456 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4488)
   t49 = (v4366 * v4489)
   t50 = (v2887 - v4154)
   t51 = (v4513 - v4496)
   t52 = (v4535 - v4154)
   t53 = (v4537 - v4496)
   t54 = (v4551 + v4558)
   t55 = (v4566 - v4531)
   t56 = (v4582 + v4574)
   t57 = (v4594 + v4558)
   t58 = (v4496 + v4545)
   t59 = (v4609 + v4531)
   t60 = (v4601 - v4531)
   t61 = (v4649 + v4641)
   t62 = (v5017 * v4905)
   t63 = (v5030 - v5024)
   t64 = (v5045 + v5037)
   t65 = (v5055 + v5024)
   t66 = (v5069 - v5059)
   t67 = (v5084 + v5076)
   t68 = (v5100 - v5059)
   t69 = (v5123 + v5115)
   t70 = (v5059 + v4895)
   t71 = (v6043 ^ v6039)
   t72 = (v6045 * v6039)
   t73 = (v6056 >> 0x3c)
   t74 = (v6065 >> 0x20)
   t75 = (v6067 >> (zext<64>(extract<7:0>(v6058)) & 0x3f))
   t76 = (v6074 ^ v6052)
   t77 = (v6088 ^ v6090)
   t78 = (v6092 * v6090)
   t79 = (v6103 >> 0x3c)
   t80 = (v6112 >> 0x20)
   t81 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
   t82 = (v6081 * v6039)
   t83 = (v6121 ^ v6099)
   t84 = (v6132 * v6090)
   t85 = (v6139 ^ v6128)
   t86 = (v6152 ^ v6150)
   t87 = (v6156 * v6150)
   t88 = (v6167 >> 0x3c)
   t89 = (v6176 >> 0x20)
   t90 = (v6178 >> (zext<64>(extract<7:0>(v6169)) & 0x3f))
   t91 = (v6192 ^ v6143)
   t92 = (v6185 ^ v6163)
   t93 = (v6201 * v6150)
   t94 = (v6208 ^ v6128)
   t95 = (v6219 ^ v6212)
   t96 = (v6221 | v6194)
   t97 = (v6237 ^ v6235)
   t98 = (v6239 * v6235)
   t99 = (v6250 >> 0x3c)
  t100 = (v6259 >> 0x20)
  t101 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
  t102 = (v6268 ^ v6246)
  t103 = (v6275 * v6235)
  t104 = (v6282 ^ v6128)
  t105 = (v6293 ^ v6286)
  t106 = (v6295 | v6228)
  t107 = concat(0x0, ((v6317 == 0) ? 0x1 : 0x0))
  t108 = (v6345 ^ v6343)
  t109 = (v6347 * v6343)
  t110 = (v6358 >> 0x3c)
  t111 = (v6367 >> 0x20)
  t112 = (v6369 >> (zext<64>(extract<7:0>(v6360)) & 0x3f))
  t113 = (v6376 ^ v6354)
  t114 = (v6383 * v6343)
  t115 = (v6390 ^ v4252)
  t116 = (v6426 + v6418)
  t117 = (v6428 * v4489)
  t118 = (v6655 - v6480)
  t119 = (v6848 - v6480)
  t120 = (v6850 - v6669)
  t121 = (v6868 + v6858)
  t122 = (v7110 + v6480)
  t123 = (v7147 - v7145)
  t124 = (v7365 - v6480)
  t125 = (v7367 - v6866)
  t126 = (v7399 + v7391)
  t127 = (v7465 - v7415)
  t128 = (v7814 - v6480)
  t129 = (v7816 - v6866)
  t130 = (v7864 + v7856)
  t131 = (v6480 + v2803)
  t132 = (v7874 + v7110)
  t133 = (v7898 + v7910)
  t134 = (v7943 & v7939)
  t135 = (v7945 + v7945)
  t136 = (v7939 + v7941)
  t137 = (v7960 - v7952)
  t138 = (v7980 & v7978)
  t139 = (v7968 & v7978)
  t140 = (v7996 >> 0x2a)
  t141 = (v7941 >> 0x29)
  t142 = zext<?>(v8012)
  t143 = (v7970 & v7978)
  t144 = concat(0x0, (((~(v8036) & ~(v8040)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v8044)
  t146 = zext<?>(v8060)
  t147 = zext<?>(v8069)
  t148 = zext<?>(v8078)
  t149 = (v8079 << 0x2a)
  t150 = (v8087 | v8020)
  t151 = (v8103 - v8094)
  t152 = (v8101 * v8119)
  t153 = (v8121 - v8125)
  t154 = (v8133 * v4489)
  t155 = (v8105 - v8147)
  t156 = (v8165 - v8125)
  t157 = (v8167 - v8141)
  t158 = (v8119 * v8163)
  t159 = (v8183 - v8125)
  t160 = (v8219 - v8145)
  t161 = (v8212 - v8125)
  t162 = (v8237 - v8145)
  t163 = (v8272 - v8125)
  t164 = (v8279 - v8145)
  t165 = (v8227 + v8125)
  t166 = (v8229 - v8303)
  t167 = (v8245 - v8303)
  t168 = (v8287 - v8303)
  t169 = (v8155 - v8303)
  t170 = (v8295 + v8303)
  t171 = (v8508 - v8510)
  t172 = (v8500 ^ v3019)
  t173 = (v8524 - v8510)
  t174 = (v8661 & v8663)
  t175 = (v8617 + v8187)
  t176 = (v8703 - v8686)
  t177 = (v8707 & v8663)
  t178 = (v8705 >> 0x28)
  t179 = zext<?>(v8772)
  t180 = zext<?>(v8781)
  t181 = zext<?>(v8807)
  t182 = zext<?>(v8824)
  t183 = (v8833 << 0x28)
  t184 = (v8835 | v8715)
  t185 = (v8842 >> 0x2d)
  t186 = (v8738 - v8849)
  t187 = (v8922 + v8849)
  t188 = (v8715 >> 0x9)
  t189 = (v8825 << 0x1f)
  t190 = (v9140 | v9133)
  t191 = (v9156 | v9154)
  t192 = (v9165 - v9158)
  t193 = (v9222 - v9126)
  t194 = (v9126 + v9234)
  t195 = (v9167 + v9147)
  t196 = (v9147 + v9154)
  t197 = (v9265 & v9273)
  t198 = concat(0x0, ((v9291 == 1) ? 0x1 : 0x0))
  t199 = (v9246 & v9273)
  t200 = (v9299 & v9273)
  t201 = zext<?>(v9323)
  t202 = zext<?>(v9340)
  t203 = (v9341 << 0x28)
  t204 = (v9308 - v9238)
  t205 = (v9373 + v9366)
  t206 = (v9389 - v9234)
  t207 = (v9458 ^ v9454)
  t208 = (v9460 * v9454)
  t209 = (v9471 >> 0x3c)
  t210 = (v9480 >> 0x20)
  t211 = (v9482 >> (zext<64>(extract<7:0>(v9473)) & 0x3f))
  t212 = (v9489 ^ v9467)
  t213 = (v9506 * v9454)
  t214 = (v9517 - v9456)
  t215 = (v9531 | v9533)
  t216 = (v9521 * v9565)
  t217 = (v9583 + v9519)
  t218 = (v9519 ^ v9606)
  t219 = (v9608 * v9606)
  t220 = (v9619 >> 0x3c)
  t221 = (v9628 >> 0x20)
  t222 = (v9630 >> (zext<64>(extract<7:0>(v9621)) & 0x3f))
  t223 = (v9637 ^ v9615)
  t224 = (v9644 * v9606)
  t225 = (v9651 ^ v9513)
  t226 = (v9662 ^ v9655)
  t227 = (v9671 + v9664)
  t228 = (v9685 & v9687)
  t229 = (v9673 + v9448)
  t230 = (v9696 & v9687)
  t231 = (v9673 >> 0x2a)
  t232 = zext<?>(v9742)
  t233 = (v9743 << 0x2a)
  t234 = (v9751 | v9698)
  t235 = (v9767 * v9758)
  t236 = (v9769 - v9707)
  t237 = (v9781 * v9529)
  t238 = (v9801 - v9793)
  t239 = (v9793 + v9707)
  t240 = -(v9815)
  t241 = (v9813 + v9827)
  t242 = (v9805 - v9827)
  t243 = (v9817 - v9827)
  t244 = (v9911 | v9913)
  t245 = (v9909 + v9913)
  t246 = (v9922 - v9915)
  t247 = (v9924 & v9936)
  t248 = (v9913 >> 0x2a)
  t249 = zext<?>(v9972)
  t250 = zext<?>(v9988)
  t251 = (v9926 & v9936)
  t252 = zext<?>(v10012)
  t253 = (v10013 << 0x2a)
  t254 = (v10021 | v9997)
  t255 = (v10075 - v10089)
  t256 = (v10091 + v10082)
  t257 = (v10107 - v10089)
  t258 = (v10180 ^ v9655)
  t259 = (v10189 + v10182)
  t260 = (v10199 & v9936)
  t261 = (v10208 + v10191)
  t262 = (v10210 & v9936)
  t263 = (v10191 >> 0x2a)
  t264 = zext<?>(v10282)
  t265 = (v10283 << 0x2a)
  t266 = (v10291 | v10225)
  t267 = (v10298 * v10305)
  t268 = (v10307 - v10319)
  t269 = (v10321 + v10259)
  t270 = (v10329 * v4489)
  t271 = (v10319 + v10337)
  t272 = (v10313 - v10341)
  t273 = (v10343 + v10259)
  t274 = (v10259 - v10359)
  t275 = (v10371 - v10231)
  t276 = (v10396 + v10373)
  t277 = (v10315 + v10363)
  t278 = (v10412 - v10341)
  t279 = (v10432 - v10337)
  t280 = (v10460 - v10319)
  t281 = (v10462 + v4047)
  t282 = (v10363 + v10240)
  t283 = (v10470 - v10337)
  t284 = (v10486 - v10337)
  t285 = (v10359 + v10341)
  t286 = (v10588 + v10580)
  t287 = (v10619 - v10028)
  t288 = (v10612 - v10028)
  t289 = (v10635 - v10631)
  t290 = (v10651 + v10643)
  t291 = (v10631 + v10028)
  t292 = (v10621 - v10631)
  t293 = (v10707 - v10709)
  t294 = (v10719 + v10709)
  t295 = (v10731 - v10733)
  t296 = (v10735 * v9565)
  t297 = (v10743 + v10733)
  t298 = (v10733 - v10773)
  t299 = concat(extract<63:8>(v10705), 0x1)
  t300 = (v10963 + v10773)
  t301 = (v10990 + v6394)
  t302 = (v10998 * v11016)
  t303 = (v10988 - v11018)
  t304 = (v11008 + v11044)
  t305 = (v11074 + v7796)
  t306 = (v11090 - v11066)
  t307 = (v11114 + v11106)
  t308 = (v11132 + v11124)
  t309 = (v11218 * v11016)
  t310 = -(v11220)
  t311 = (v11232 + v11224)
  t312 = (v11224 - v11242)
  t313 = (v11216 + v11246)
  t314 = (v11274 + v11266)
  t315 = (v11288 + v11294)
  t316 = (v11322 + v11314)
  t317 = (v11336 + v11344)
  t318 = (v11346 + 0x6c2fb)
  t319 = (v11366 + v11220)
  t320 = (v11374 + v11242)
  t321 = (v11430 + v11422)
  t322 = (v11432 + v10792)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2816)
  t408 = extract<55:48>(v2816)
  t409 = extract<47:40>(v2816)
  t410 = extract<39:32>(v2816)
  t411 = extract<31:24>(v2816)
  t412 = extract<23:16>(v2816)
  t413 = extract<15:8>(v2816)
  t414 = extract<63:56>(v2829)
  t415 = extract<55:48>(v2829)
  t416 = extract<47:40>(v2829)
  t417 = extract<39:32>(v2829)
  t418 = extract<31:24>(v2829)
  t419 = extract<23:16>(v2829)
  t420 = extract<15:8>(v2829)
  t421 = extract<63:56>(v2919)
  t422 = extract<55:48>(v2919)
  t423 = extract<47:40>(v2919)
  t424 = extract<39:32>(v2919)
  t425 = extract<31:24>(v2919)
  t426 = extract<23:16>(v2919)
  t427 = extract<15:8>(v2919)
  t428 = extract<63:56>(v2978)
  t429 = extract<55:48>(v2978)
  t430 = extract<47:40>(v2978)
  t431 = extract<39:32>(v2978)
  t432 = extract<31:24>(v2978)
  t433 = extract<23:16>(v2978)
  t434 = extract<15:8>(v2978)
  t435 = extract<63:56>(v3004)
  t436 = extract<55:48>(v3004)
  t437 = extract<47:40>(v3004)
  t438 = extract<39:32>(v3004)
  t439 = extract<31:24>(v3004)
  t440 = extract<23:16>(v3004)
  t441 = extract<15:8>(v3004)
  t442 = extract<63:56>(v3019)
  t443 = extract<55:48>(v3019)
  t444 = extract<47:40>(v3019)
  t445 = extract<39:32>(v3019)
  t446 = extract<31:24>(v3019)
  t447 = extract<23:16>(v3019)
  t448 = extract<15:8>(v3019)
  t449 = extract<63:56>(v3032)
  t450 = extract<55:48>(v3032)
  t451 = extract<47:40>(v3032)
  t452 = extract<39:32>(v3032)
  t453 = extract<31:24>(v3032)
  t454 = extract<23:16>(v3032)
  t455 = extract<15:8>(v3032)
  t456 = extract<63:56>(v2963)
  t457 = extract<55:48>(v2963)
  t458 = extract<47:40>(v2963)
  t459 = extract<39:32>(v2963)
  t460 = extract<31:24>(v2963)
  t461 = extract<23:16>(v2963)
  t462 = extract<15:8>(v2963)
  t463 = extract<63:56>(v3017)
  t464 = extract<55:48>(v3017)
  t465 = extract<47:40>(v3017)
  t466 = extract<39:32>(v3017)
  t467 = extract<31:24>(v3017)
  t468 = extract<23:16>(v3017)
  t469 = extract<15:8>(v3017)
  t470 = (v3656 - 0x8)
  t471 = (extract<31:0>(v3645) + zext<?>(v3665))
  t472 = extract<63:56>(v4252)
  t473 = extract<55:48>(v4252)
  t474 = extract<47:40>(v4252)
  t475 = extract<39:32>(v4252)
  t476 = extract<31:24>(v4252)
  t477 = extract<23:16>(v4252)
  t478 = extract<15:8>(v4252)
  t479 = (v4441 - v4448)
  t480 = (extract<31:0>(v4486) & extract<31:0>(v4388))
  t481 = extract<63:56>(v4489)
  t482 = extract<55:48>(v4489)
  t483 = extract<47:40>(v4489)
  t484 = extract<39:32>(v4489)
  t485 = extract<31:24>(v4488)
  t486 = extract<23:16>(v4488)
  t487 = extract<15:8>(v4488)
  t488 = extract<63:56>(v5141)
  t489 = extract<55:48>(v5141)
  t490 = extract<47:40>(v5141)
  t491 = extract<39:32>(v5141)
  t492 = extract<31:24>(v5141)
  t493 = extract<23:16>(v5141)
  t494 = extract<15:8>(v5141)
  t495 = extract<63:56>(v6394)
  t496 = extract<55:48>(v6394)
  t497 = extract<47:40>(v6394)
  t498 = extract<39:32>(v6394)
  t499 = extract<31:24>(v6394)
  t500 = extract<23:16>(v6394)
  t501 = extract<15:8>(v6394)
  t502 = extract<63:56>(v7110)
  t503 = extract<55:48>(v7110)
  t504 = extract<47:40>(v7110)
  t505 = extract<39:32>(v7110)
  t506 = extract<31:24>(v7110)
  t507 = extract<23:16>(v7110)
  t508 = extract<15:8>(v7110)
  t509 = extract<63:56>(v6866)
  t510 = extract<55:48>(v6866)
  t511 = extract<47:40>(v6866)
  t512 = extract<39:32>(v6866)
  t513 = extract<31:24>(v6866)
  t514 = extract<23:16>(v6866)
  t515 = extract<15:8>(v6866)
  t516 = extract<63:56>(v7920)
  t517 = extract<55:48>(v7920)
  t518 = extract<47:40>(v7920)
  t519 = extract<39:32>(v7920)
  t520 = extract<31:24>(v7920)
  t521 = extract<23:16>(v7920)
  t522 = extract<15:8>(v7920)
  t523 = (extract<31:0>(v8005) & 0x1e36b4)
  t524 = (v8020 - v7989)
  t525 = (extract<31:0>(v8042) | v8012)
  t526 = (v7989 - v7982)
  t527 = (extract<31:0>(v7998) + zext<?>(v8054))
  t528 = (v8060 - v8044)
  t529 = (v8069 + 0x2f1b5a)
  t530 = extract<63:56>(v8470)
  t531 = extract<55:48>(v8470)
  t532 = extract<47:40>(v8470)
  t533 = extract<39:32>(v8470)
  t534 = extract<31:24>(v8470)
  t535 = extract<23:16>(v8470)
  t536 = extract<15:8>(v8470)
  t537 = extract<63:56>(v8524)
  t538 = extract<55:48>(v8524)
  t539 = extract<47:40>(v8524)
  t540 = extract<39:32>(v8524)
  t541 = extract<31:24>(v8524)
  t542 = extract<23:16>(v8524)
  t543 = extract<15:8>(v8524)
  t544 = extract<63:56>(v8590)
  t545 = extract<55:48>(v8590)
  t546 = extract<47:40>(v8590)
  t547 = extract<39:32>(v8590)
  t548 = extract<31:24>(v8590)
  t549 = extract<23:16>(v8590)
  t550 = extract<15:8>(v8590)
  t551 = (0x60 + extract<31:0>(v8729))
  t552 = (v8772 + 0x5faeda)
  t553 = (v8715 - v8665)
  t554 = (v8781 + zext<?>(v8801))
  t555 = (v8807 - 0x80)
  t556 = extract<63:56>(v8926)
  t557 = extract<55:48>(v8926)
  t558 = extract<47:40>(v8926)
  t559 = extract<39:32>(v8926)
  t560 = extract<31:24>(v8926)
  t561 = extract<23:16>(v8926)
  t562 = extract<15:8>(v8926)
  t563 = (v9275 - v9154)
  t564 = (v9308 - v9301)
  t565 = (extract<31:0>(v9297) + zext<?>(v9317))
  t566 = (v9275 - v9301)
  t567 = (v9323 - zext<?>(v9334))
  t568 = extract<63:56>(v9427)
  t569 = extract<55:48>(v9427)
  t570 = extract<47:40>(v9427)
  t571 = extract<39:32>(v9427)
  t572 = extract<31:24>(v9427)
  t573 = extract<23:16>(v9427)
  t574 = extract<15:8>(v9427)
  t575 = extract<63:56>(v9565)
  t576 = extract<55:48>(v9565)
  t577 = extract<47:40>(v9565)
  t578 = extract<39:32>(v9565)
  t579 = extract<31:24>(v9565)
  t580 = extract<23:16>(v9565)
  t581 = extract<15:8>(v9565)
  t582 = extract<63:56>(v9587)
  t583 = extract<55:48>(v9587)
  t584 = extract<47:40>(v9587)
  t585 = extract<39:32>(v9587)
  t586 = extract<31:24>(v9587)
  t587 = extract<23:16>(v9587)
  t588 = extract<15:8>(v9587)
  t589 = (v9698 - v9689)
  t590 = ((extract<31:0>(v9727) + 0x1f) + zext<?>(v9736))
  t591 = (0x1b29b4 | extract<31:0>(v9952))
  t592 = (v9945 - v9938)
  t593 = ((0x1b29b4 + extract<31:0>(v9952)) + zext<?>(v9982))
  t594 = (v9945 - v9997)
  t595 = (v9988 - (v9972 + zext<?>(v10006)))
  t596 = extract<63:56>(v10161)
  t597 = extract<55:48>(v10161)
  t598 = extract<47:40>(v10161)
  t599 = extract<39:32>(v10161)
  t600 = extract<31:24>(v10161)
  t601 = extract<23:16>(v10161)
  t602 = extract<15:8>(v10161)
  t603 = (v10225 - v10201)
  t604 = ((extract<31:0>(v10267) + 0x1f) + zext<?>(v10276))
  t605 = extract<63:56>(v10792)
  t606 = extract<55:48>(v10792)
  t607 = extract<47:40>(v10792)
  t608 = extract<39:32>(v10792)
  t609 = extract<31:24>(v10792)
  t610 = extract<23:16>(v10792)
  t611 = extract<15:8>(v10792)
  t612 = extract<63:56>(v10805)
  t613 = extract<55:48>(v10805)
  t614 = extract<47:40>(v10805)
  t615 = extract<39:32>(v10805)
  t616 = extract<31:24>(v10805)
  t617 = extract<23:16>(v10805)
  t618 = extract<15:8>(v10805)
  t619 = extract<63:56>(v10818)
  t620 = extract<55:48>(v10818)
  t621 = extract<47:40>(v10818)
  t622 = extract<39:32>(v10818)
  t623 = extract<31:24>(v10818)
  t624 = extract<23:16>(v10818)
  t625 = extract<15:8>(v10818)
  t626 = extract<63:56>(v10831)
  t627 = extract<55:48>(v10831)
  t628 = extract<47:40>(v10831)
  t629 = extract<39:32>(v10831)
  t630 = extract<31:24>(v10831)
  t631 = extract<23:16>(v10831)
  t632 = extract<15:8>(v10831)
  t633 = extract<63:56>(v10844)
  t634 = extract<55:48>(v10844)
  t635 = extract<47:40>(v10844)
  t636 = extract<39:32>(v10844)
  t637 = extract<31:24>(v10844)
  t638 = extract<23:16>(v10844)
  t639 = extract<15:8>(v10844)
  t640 = extract<63:56>(v10857)
  t641 = extract<55:48>(v10857)
  t642 = extract<47:40>(v10857)
  t643 = extract<39:32>(v10857)
  t644 = extract<31:24>(v10857)
  t645 = extract<23:16>(v10857)
  t646 = extract<15:8>(v10857)
  t647 = extract<63:56>(v9901)
  t648 = extract<55:48>(v9901)
  t649 = extract<47:40>(v9901)
  t650 = extract<39:32>(v9901)
  t651 = extract<31:24>(v9901)
  t652 = extract<23:16>(v9901)
  t653 = extract<15:8>(v9901)
  t654 = extract<63:56>(v10881)
  t655 = extract<55:48>(v10881)
  t656 = extract<47:40>(v10881)
  t657 = extract<39:32>(v10881)
  t658 = extract<31:24>(v10881)
  t659 = extract<23:16>(v10881)
  t660 = extract<15:8>(v10881)
  t661 = extract<63:56>(v10602)
  t662 = extract<55:48>(v10602)
  t663 = extract<47:40>(v10602)
  t664 = extract<39:32>(v10602)
  t665 = extract<31:24>(v10602)
  t666 = extract<23:16>(v10602)
  t667 = extract<15:8>(v10602)
  t668 = extract<63:56>(v10705)
  t669 = extract<55:48>(v10705)
  t670 = extract<47:40>(v10705)
  t671 = extract<39:32>(v10705)
  t672 = extract<31:24>(v10705)
  t673 = extract<23:16>(v10705)
  t674 = extract<15:8>(v10705)
  t675 = extract<63:56>(v10723)
  t676 = extract<55:48>(v10723)
  t677 = extract<47:40>(v10723)
  t678 = extract<39:32>(v10723)
  t679 = extract<31:24>(v10723)
  t680 = extract<23:16>(v10723)
  t681 = extract<15:8>(v10723)
  t682 = extract<63:56>(v10765)
  t683 = extract<55:48>(v10765)
  t684 = extract<47:40>(v10765)
  t685 = extract<39:32>(v10765)
  t686 = extract<31:24>(v10765)
  t687 = extract<23:16>(v10765)
  t688 = extract<15:8>(v10765)
  t689 = extract<63:56>(v10967)
  t690 = extract<55:48>(v10967)
  t691 = extract<47:40>(v10967)
  t692 = extract<39:32>(v10967)
  t693 = extract<31:24>(v10967)
  t694 = extract<23:16>(v10967)
  t695 = extract<15:8>(v10967)
  t696 = extract<63:56>(v11146)
  t697 = extract<55:48>(v11146)
  t698 = extract<47:40>(v11146)
  t699 = extract<39:32>(v11146)
  t700 = extract<31:24>(v11146)
  t701 = extract<23:16>(v11146)
  t702 = extract<15:8>(v11146)
  t703 = extract<7:0>(v11506)
  t704 = (0x2 * extract<7:0>(v11506))
  t705 = (0x3 * extract<7:0>(v11506))
  t706 = (0x4 * extract<7:0>(v11506))
  t707 = (0x5 * extract<7:0>(v11506))
  t708 = (0x6 * extract<7:0>(v11506))
  t709 = (0x7 * extract<7:0>(v11506))
  t710 = (0x8 * extract<7:0>(v11506))
  t711 = (0x9 * extract<7:0>(v11506))
  t712 = (0xa * extract<7:0>(v11506))
  t713 = (0xb * extract<7:0>(v11506))
  t714 = (0xc * extract<7:0>(v11506))
  t715 = (0xd * extract<7:0>(v11506))
  t716 = (0xe * extract<7:0>(v11506))
  t717 = (0xf * extract<7:0>(v11506))
  t718 = (0x10 * extract<7:0>(v11506))
  t719 = (0x11 * extract<7:0>(v11506))
  t720 = (0x12 * extract<7:0>(v11506))
  t721 = (0x13 * extract<7:0>(v11506))
  t722 = (0x14 * extract<7:0>(v11506))
  t723 = (0x15 * extract<7:0>(v11506))
  t724 = (0x16 * extract<7:0>(v11506))
  t725 = (0x17 * extract<7:0>(v11506))
  t726 = (0x18 * extract<7:0>(v11506))
  t727 = (0x19 * extract<7:0>(v11506))
  t728 = (0x1a * extract<7:0>(v11506))
  t729 = (0x1b * extract<7:0>(v11506))
  t730 = (0x1c * extract<7:0>(v11506))
  t731 = (0x1d * extract<7:0>(v11506))
  t732 = (0x1e * extract<7:0>(v11506))
  t733 = (0x1f * extract<7:0>(v11506))
  t734 = (0x20 * extract<7:0>(v11506))
  t735 = (0x21 * extract<7:0>(v11506))
  t736 = (0x22 * extract<7:0>(v11506))
  t737 = (0x23 * extract<7:0>(v11506))
  t738 = (0x24 * extract<7:0>(v11506))
  t739 = (0x25 * extract<7:0>(v11506))
  t740 = (0x26 * extract<7:0>(v11506))
  t741 = (0x27 * extract<7:0>(v11506))
  t742 = (0x28 * extract<7:0>(v11506))
  t743 = (0x29 * extract<7:0>(v11506))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b1dac: mov rax, qword ptr [r12]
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
    r8 = v3708;

    // 0x14218816e: lea rax, [rdx + r10]
    rax = v2887;

    // 0x142188176: mov rax, qword ptr [r8 + rax]
    rax = v3420;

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
    r12 = t9;

    // 0x1421881d0: add r12, r11
    r12 = t10;

    // 0x142188208: mov rcx, r9
    rcx = v3884;

    // 0x142188214: mov r8, rax
    r8 = v3845;

    // 0x142188226: mov r11, rbx
    r11 = v3654;

    // 0x142188280: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2965;

    // 0x1421882ab: sub rdi, rsi
    rdi = v4122;

    // 0x1421882c5: mov r13, qword ptr [rbp - 0x30]
    r13 = v2816;

    // 0x1421882c9: mov r9, r13
    r9 = v4154;

    // 0x1421882cc: xor r9, r8
    r9 = t11;

    // 0x1421882cf: imul r9, r8
    r9 = t12;

    // 0x1421882d3: mov rcx, r9
    rcx = v4165;

    // 0x1421882d6: shr rcx, 0x3c
    rcx = t13;

    // 0x1421882da: mov rdi, r9
    rdi = v4165;

    // 0x1421882dd: shr rdi, 0x20
    rdi = t14;

    // 0x1421882e1: shr rdi, cl
    rdi = t15;

    // 0x1421882e4: xor rdi, r9
    rdi = t16;

    // 0x1421882f1: mov r11, r13
    r11 = v4154;

    // 0x1421882f4: xor r11, r9
    r11 = t17;

    // 0x1421882f7: imul r11, r9
    r11 = t18;

    // 0x1421882fb: mov rcx, r11
    rcx = v4212;

    // 0x1421882fe: shr rcx, 0x3c
    rcx = t19;

    // 0x142188302: mov rax, r11
    rax = v4212;

    // 0x142188305: shr rax, 0x20
    rax = t20;

    // 0x142188309: shr rax, cl
    rax = t21;

    // 0x14218830c: imul rdi, r8
    rdi = t22;

    // 0x142188310: xor rax, r11
    rax = t23;

    // 0x142188313: imul rax, r9
    rax = t24;

    // 0x142188317: xor rdi, rax
    rdi = t25;

    // 0x142188324: mov r9, r13
    r9 = v4154;

    // 0x142188327: xor r9, r8
    r9 = t26;

    // 0x14218832a: imul r9, r8
    r9 = t27;

    // 0x14218832e: mov rcx, r9
    rcx = v4274;

    // 0x142188331: shr rcx, 0x3c
    rcx = t28;

    // 0x142188335: mov r11, r9
    r11 = v4274;

    // 0x142188338: shr r11, 0x20
    r11 = t29;

    // 0x14218833c: shr r11, cl
    r11 = t30;

    // 0x142188349: xor rcx, rdi
    rcx = t31;

    // 0x14218834c: xor r11, r9
    r11 = t32;

    // 0x14218834f: imul r11, r8
    r11 = t33;

    // 0x142188353: xor r11, rax
    r11 = t34;

    // 0x142188364: xor r9, r11
    r9 = t35;

    // 0x142188367: add rsi, r10
    rsi = v2887;

    // 0x142188375: mov rdi, r8
    rdi = v4362;

    // 0x142188378: sub rdi, r13
    rdi = t36;

    // 0x14218837d: or r9, rcx
    r9 = t37;

    // 0x142188380: sete bl
    rbx = t38;

    // 0x14218838d: mov r11, r13
    r11 = v4154;

    // 0x142188390: xor r11, r9
    r11 = t39;

    // 0x142188393: imul r11, r9
    r11 = t40;

    // 0x142188397: mov rcx, r11
    rcx = v4401;

    // 0x14218839a: shr rcx, 0x3c
    rcx = t41;

    // 0x14218839e: mov r14, r11
    r14 = v4401;

    // 0x1421883a1: shr r14, 0x20
    r14 = t42;

    // 0x1421883a5: shr r14, cl
    r14 = t43;

    // 0x1421883a8: xor r14, r11
    r14 = t44;

    // 0x1421883ab: imul r14, r9
    r14 = t45;

    // 0x1421883af: xor r14, rax
    r14 = t46;

    // 0x1421883bf: mov rax, qword ptr [rbp - 0x108]
    rax = v4047;

    // 0x1421883ca: mov rax, qword ptr [rdx + rsi]
    rax = v4458;

    // 0x1421883d7: sete al
    rax = t47;

    // 0x1421883da: and eax, ebx
    rax = t48;

    // 0x1421883dc: imul rdi, rax
    rdi = t49;

    // 0x1421883e0: mov r11, rax
    r11 = v4489;

    // 0x1421883e7: sub r10, r13
    r10 = t50;

    // 0x1421883ea: sub r10, rdi
    r10 = t51;

    // 0x1421883ed: mov r14, qword ptr [rbp - 0x18]
    r14 = v3339;

    // 0x1421883f1: imul r10, r14
    r10 = v4521;

    // 0x1421883f5: mov rax, qword ptr [rbp - 0x58]
    rax = v2965;

    // 0x1421883f9: sub rax, r13
    rax = t52;

    // 0x1421883fc: mov rsi, r13
    rsi = v4154;

    // 0x142188409: mov r13, qword ptr [rbp - 0x78]
    r13 = v3536;

    // 0x142188410: sub rax, rdi
    rax = t53;

    // 0x142188413: add rcx, rax
    rcx = t54;

    // 0x142188416: sub rcx, r10
    rcx = t55;

    // 0x142188423: add rdx, rcx
    rdx = t56;

    // 0x142188433: add rcx, rax
    rcx = t57;

    // 0x142188436: lea rax, [rdi + rsi]
    rax = t58;

    // 0x14218843a: add rax, r10
    rax = t59;

    // 0x14218843d: sub rcx, r10
    rcx = t60;

    // 0x142188440: mov r10, qword ptr [rbp - 0x10]
    r10 = v3624;

    // 0x142188448: add rax, rdx
    rax = v4611;

    // 0x14218844b: sub rcx, rdx
    rcx = v4619;

    // 0x142188458: add rdx, rcx
    rdx = t61;

    // 0x14218845b: mov rbx, r15
    rbx = v3562;

    // 0x142188466: mov rcx, qword ptr [rdx + rax]
    rcx = v4458;

    // 0x142188474: mov rdx, rcx
    rdx = v4676;

    // 0x142188477: mov rdi, rcx
    rdi = v4676;

    // 0x142188481: mov rcx, rdx
    rcx = v4691;

    // 0x142188488: mov rsi, rdx
    rsi = v4691;

    // 0x142188495: mov r15, rsi
    r15 = v4720;

    // 0x1421884a2: mov rsi, rdi
    rsi = v4682;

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

    // 0x1421884ec: mov rcx, rsi
    rcx = v4817;

    // 0x1421884f3: mov rdi, rsi
    rdi = v4817;

    // 0x142188514: mov r12, r9
    r12 = v4791;

    // 0x142188528: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2855;

    // 0x142188548: mov rsi, r15
    rsi = v4797;

    // 0x142188552: mov rcx, rsi
    rcx = v4940;

    // 0x142188559: mov rdi, rsi
    rdi = v4940;

    // 0x142188587: mov eax, r11d
    rax = t48;

    // 0x14218858a: or eax, ecx
    rax = t48;

    // 0x14218858c: imul rax, r8
    rax = t62;

    // 0x14218859d: sub rcx, rax
    rcx = t63;

    // 0x1421885aa: add rdx, rcx
    rdx = t64;

    // 0x1421885ad: imul rdx, r14
    rdx = v5047;

    // 0x1421885b1: add rdx, rax
    rdx = t65;

    // 0x1421885c1: sub rax, rdx
    rax = t66;

    // 0x1421885ce: add rcx, rax
    rcx = t67;

    // 0x1421885e2: sub rax, rdx
    rax = t68;

    // 0x1421885e5: sub rax, rcx
    rax = v5107;

    // 0x1421885f2: add rsi, rax
    rsi = t69;

    // 0x1421885f5: add rdx, r9
    rdx = t70;

    // 0x1421885f8: add rdx, rcx
    rdx = v5133;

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

    // 0x142188814: sub rdi, rsi
    rdi = v5887;

    // 0x142188827: add rax, rsi
    rax = v5917;

    // 0x142188837: mov r8, rcx
    r8 = v5935;

    // 0x142188849: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4682;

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
    rdx = t71;

    // 0x14218889e: imul rdx, rsi
    rdx = t72;

    // 0x1421888a2: mov rcx, rdx
    rcx = v6052;

    // 0x1421888a5: shr rcx, 0x3c
    rcx = t73;

    // 0x1421888a9: mov rax, rdx
    rax = v6052;

    // 0x1421888ac: shr rax, 0x20
    rax = t74;

    // 0x1421888b0: shr rax, cl
    rax = t75;

    // 0x1421888b3: xor rax, rdx
    rax = t76;

    // 0x1421888b6: mov rdi, r8
    rdi = v6041;

    // 0x1421888c3: xor rdi, r10
    rdi = t77;

    // 0x1421888c6: imul rdi, r10
    rdi = t78;

    // 0x1421888ca: mov rcx, rdi
    rcx = v6099;

    // 0x1421888cd: shr rcx, 0x3c
    rcx = t79;

    // 0x1421888d1: mov rdx, rdi
    rdx = v6099;

    // 0x1421888d4: shr rdx, 0x20
    rdx = t80;

    // 0x1421888d8: shr rdx, cl
    rdx = t81;

    // 0x1421888db: imul rax, rsi
    rax = t82;

    // 0x1421888df: xor rdx, rdi
    rdx = t83;

    // 0x1421888e2: imul rdx, r10
    rdx = t84;

    // 0x1421888e6: xor rdx, rax
    rdx = t85;

    // 0x1421888f3: mov rdi, r8
    rdi = v6041;

    // 0x1421888f6: mov r10, r8
    r10 = v6041;

    // 0x1421888f9: xor rdi, rsi
    rdi = t86;

    // 0x1421888fc: imul rdi, rsi
    rdi = t87;

    // 0x142188900: mov rcx, rdi
    rcx = v6163;

    // 0x142188903: shr rcx, 0x3c
    rcx = t88;

    // 0x142188907: mov r8, rdi
    r8 = v6163;

    // 0x14218890a: shr r8, 0x20
    r8 = t89;

    // 0x14218890e: shr r8, cl
    r8 = t90;

    // 0x14218891b: xor rcx, rdx
    rcx = t91;

    // 0x14218891e: xor r8, rdi
    r8 = t92;

    // 0x142188921: imul r8, rsi
    r8 = t93;

    // 0x142188925: xor r8, rax
    r8 = t94;

    // 0x142188932: xor rdx, r8
    rdx = t95;

    // 0x142188935: or rdx, rcx
    rdx = t96;

    // 0x142188942: mov rdi, r10
    rdi = v6154;

    // 0x142188945: xor rdi, rsi
    rdi = t97;

    // 0x142188948: imul rdi, rsi
    rdi = t98;

    // 0x14218894c: mov rcx, rdi
    rcx = v6246;

    // 0x14218894f: shr rcx, 0x3c
    rcx = t99;

    // 0x142188953: mov r8, rdi
    r8 = v6246;

    // 0x142188956: shr r8, 0x20
    r8 = t100;

    // 0x14218895a: shr r8, cl
    r8 = t101;

    // 0x14218895d: xor r8, rdi
    r8 = t102;

    // 0x142188960: imul r8, rsi
    r8 = t103;

    // 0x142188964: xor r8, rax
    r8 = t104;

    // 0x142188971: xor rcx, r8
    rcx = t105;

    // 0x142188981: or rcx, rdx
    rcx = t106;

    // 0x142188989: setne cl
    rcx = t107;

    // 0x14218898f: mov rdi, rcx
    rdi = v6323;

    // 0x1421889a0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2816;

    // 0x1421889a4: xor rsi, rdx
    rsi = t108;

    // 0x1421889a7: imul rsi, rdx
    rsi = t109;

    // 0x1421889ab: mov rcx, rsi
    rcx = v6354;

    // 0x1421889ae: shr rcx, 0x3c
    rcx = t110;

    // 0x1421889b2: mov r8, rsi
    r8 = v6354;

    // 0x1421889b5: shr r8, 0x20
    r8 = t111;

    // 0x1421889b9: shr r8, cl
    r8 = t112;

    // 0x1421889bc: xor r8, rsi
    r8 = t113;

    // 0x1421889bf: imul r8, rdx
    r8 = t114;

    // 0x1421889c3: xor r8, qword ptr [rbp - 0x28]
    r8 = t115;

    // 0x1421889d2: mov rcx, r8
    rcx = v6394;

    // 0x1421889d5: sub rcx, rax
    rcx = v6416;

    // 0x1421889e2: add r13, rcx
    r13 = t116;

    // 0x1421889e5: imul r13, qword ptr [rbp - 0x50]
    r13 = t117;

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
    r8 = t118;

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
    rcx = t119;

    // 0x142188b43: sub rcx, r10
    rcx = t120;

    // 0x142188b46: mov r12, r10
    r12 = v6669;

    // 0x142188b53: add rdx, rcx
    rdx = t121;

    // 0x142188b60: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4682;

    // 0x142188b67: mov rdi, r11
    rdi = v6880;

    // 0x142188b71: mov rcx, rdi
    rcx = v6891;

    // 0x142188b78: mov r8, rdi
    r8 = v6891;

    // 0x142188b7f: shr r8, cl
    r8 = v6906;

    // 0x142188b8c: mov r10, r11
    r10 = v6880;

    // 0x142188b8f: mov rbx, r11
    rbx = v6880;

    // 0x142188b99: mov rcx, r10
    rcx = v6933;

    // 0x142188ba0: mov r11, r10
    r11 = v6933;

    // 0x142188bd9: mov rdi, rbx
    rdi = v6924;

    // 0x142188bdc: mov r10, rbx
    r10 = v6924;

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
    r11 = t122;

    // 0x142188c50: sub rdi, r11
    rdi = t123;

    // 0x142188c5e: mov rcx, rax
    rcx = v6993;

    // 0x142188c71: mov rax, r10
    rax = v7015;

    // 0x142188c7b: mov rcx, r10
    rcx = v7196;

    // 0x142188c82: mov r14, r10
    r14 = v7196;

    // 0x142188cbd: mov rbx, r9
    rbx = v7276;

    // 0x142188cce: mov r10, rax
    r10 = v7187;

    // 0x142188cd8: mov rcx, r10
    rcx = v7307;

    // 0x142188cdf: mov rax, r10
    rax = v7307;

    // 0x142188cfa: mov rcx, rax
    rcx = v7347;

    // 0x142188cfd: sub rcx, r13
    rcx = t124;

    // 0x142188d00: sub rcx, r12
    rcx = t125;

    // 0x142188d03: sub rcx, rdx
    rcx = v7375;

    // 0x142188d06: sub rcx, rdi
    rcx = v7383;

    // 0x142188d13: add r9, rcx
    r9 = t126;

    // 0x142188d1e: add r11, r8
    r11 = v7145;

    // 0x142188d2b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3743;

    // 0x142188d2f: mov r15, rdx
    r15 = v7425;

    // 0x142188d39: mov rcx, r15
    rcx = v7436;

    // 0x142188d40: mov r14, r15
    r14 = v7436;

    // 0x142188d54: sub rbx, r11
    rbx = t127;

    // 0x142188d68: mov r15, rdx
    r15 = v7425;

    // 0x142188d72: mov rcx, r15
    rcx = v7497;

    // 0x142188d79: mov r10, r15
    r10 = v7497;

    // 0x142188d80: shr r10, cl
    r10 = v7512;

    // 0x142188d97: mov r15, rdx
    r15 = v7425;

    // 0x142188da1: mov rcx, r15
    rcx = v7555;

    // 0x142188da8: mov r12, r15
    r12 = v7555;

    // 0x142188dd9: mov rax, qword ptr [rbp - 0x20]
    rax = v3562;

    // 0x142188dfd: mov r15, rdx
    r15 = v7425;

    // 0x142188e07: mov rcx, r15
    rcx = v7668;

    // 0x142188e0e: mov r12, r15
    r12 = v7668;

    // 0x142188e40: mov r15, rax
    r15 = v7738;

    // 0x142188e54: mov rcx, rdx
    rcx = v7756;

    // 0x142188e5b: mov rax, rdx
    rax = v7756;

    // 0x142188e76: mov rcx, rax
    rcx = v7796;

    // 0x142188e79: sub rcx, r13
    rcx = t128;

    // 0x142188e7c: sub rcx, qword ptr [rbp - 0x90]
    rcx = t129;

    // 0x142188e83: sub rcx, qword ptr [rbp - 0x98]
    rcx = v7824;

    // 0x142188e8a: sub rcx, rdi
    rcx = v7832;

    // 0x142188e8d: sub rcx, r9
    rcx = v7840;

    // 0x142188e90: sub rcx, rbx
    rcx = v7848;

    // 0x142188e9d: add rax, rcx
    rax = t130;

    // 0x142188ea0: add r13, qword ptr [rbp - 0x120]
    r13 = t131;

    // 0x142188ea7: add r13, qword ptr [rbp - 0xa0]
    r13 = t132;

    // 0x142188eae: add r13, r8
    r13 = v7882;

    // 0x142188eb1: add r13, rbx
    r13 = v7890;

    // 0x142188ec2: add r13, rcx
    r13 = t133;

    // 0x142188ec5: add r13, rax
    r13 = v7912;

    // 0x142188ed9: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3032;

    // 0x142188ee0: mov rax, rdi
    rax = v7941;

    // 0x142188ee3: and rax, rcx
    rax = t134;

    // 0x142188ee6: add rax, rax
    rax = t135;

    // 0x142188ee9: add rcx, rdi
    rcx = t136;

    // 0x142188eec: mov rdx, rcx
    rdx = v7960;

    // 0x142188eef: sub rcx, rax
    rcx = t137;

    // 0x142188efc: mov rsi, rdi
    rsi = v7941;

    // 0x142188eff: and rsi, r8
    rsi = t138;

    // 0x142188f02: and rdx, r8
    rdx = t139;

    // 0x142188f05: mov rax, rdi
    rax = v7941;

    // 0x142188f08: shr rax, 0x2a
    rax = t140;

    // 0x142188f0c: shr rdi, 0x29
    rdi = t141;

    // 0x142188f10: and edi, 0x1e36b4
    rdi = t142;

    // 0x142188f16: and rcx, r8
    rcx = t143;

    // 0x142188f1e: seta bl
    rbx = t144;

    // 0x142188f21: or ebx, edi
    rbx = t145;

    // 0x142188f26: adc eax, 0
    rax = t146;

    // 0x142188f29: sub eax, ebx
    rax = t147;

    // 0x142188f2b: add eax, 0x2f1b5a
    rax = t148;

    // 0x142188f30: shl rax, 0x2a
    rax = t149;

    // 0x142188f34: or rax, rcx
    rax = t150;

    // 0x142188f37: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2816;

    // 0x142188f3b: mov rdx, rdi
    rdx = v8101;

    // 0x142188f3e: sub rdx, rax
    rdx = t151;

    // 0x142188f41: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6323;

    // 0x142188f53: imul rdi, rsi
    rdi = t152;

    // 0x142188f57: add rax, rcx
    rax = v8094;

    // 0x142188f5a: sub rdi, rax
    rdi = t153;

    // 0x142188f5d: imul rdi, qword ptr [rbp - 0x50]
    rdi = t154;

    // 0x142188f62: mov r11, rdi
    r11 = v8141;

    // 0x142188f65: add rcx, rdi
    rcx = v8141;

    // 0x142188f68: sub rdx, rcx
    rdx = t155;

    // 0x142188f6b: mov r14, qword ptr [rbp - 0x88]
    r14 = v2919;

    // 0x142188f72: mov r8, r14
    r8 = v8163;

    // 0x142188f75: sub r8, rax
    r8 = t156;

    // 0x142188f78: sub r8, rdi
    r8 = t157;

    // 0x142188f7b: imul rsi, r14
    rsi = t158;

    // 0x142188f7f: mov r13, r14
    r13 = v8163;

    // 0x142188f82: mov r14, qword ptr [rbp - 0x78]
    r14 = v3536;

    // 0x142188f8f: mov r10, qword ptr [rbp - 0x80]
    r10 = v4471;

    // 0x142188f93: mov rdi, r10
    rdi = v8208;

    // 0x142188f96: shr rdi, cl
    rdi = v8210;

    // 0x142188f99: sub rsi, rax
    rsi = t159;

    // 0x142188f9c: mov rbx, r11
    rbx = v8145;

    // 0x142188f9f: sub rsi, r11
    rsi = t160;

    // 0x142188fa2: sub rdi, rax
    rdi = t161;

    // 0x142188fa5: sub rdi, r11
    rdi = t162;

    // 0x142188fb1: mov r9, r10
    r9 = v8208;

    // 0x142188fb7: sub r9, rax
    r9 = t163;

    // 0x142188fba: sub r9, r11
    r9 = t164;

    // 0x142188fbd: add rbx, rax
    rbx = t165;

    // 0x142188fc0: imul r8, qword ptr [rbp - 0x28]
    r8 = v8175;

    // 0x142188fc5: sub rsi, r8
    rsi = t166;

    // 0x142188fc8: sub rdi, r8
    rdi = t167;

    // 0x142188fcb: sub r9, r8
    r9 = t168;

    // 0x142188fce: sub rdx, r8
    rdx = t169;

    // 0x142188fd1: add rbx, r8
    rbx = t170;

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

    // 0x142188ff1: mov r8, rax
    r8 = v8385;

    // 0x142188ff8: sub r9, rdi
    r9 = v8359;

    // 0x142188ffb: sub rdx, rdi
    rdx = v8367;

    // 0x142188ffe: add rbx, rdi
    rbx = v8375;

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
    rax = t171;

    // 0x142189050: xor rdx, qword ptr [rbp - 0x118]
    rdx = t172;

    // 0x14218905e: sub rdx, rcx
    rdx = t173;

    // 0x142189061: sub rdx, rax
    rdx = v8542;

    // 0x142189068: add rdx, rax
    rdx = v8520;

    // 0x14218906b: add rcx, rdx
    rcx = v8510;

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
    r11 = t174;

    // 0x1421890ca: mov rbx, rdx
    rbx = v8617;

    // 0x1421890d0: lea rsi, [rdx + r13]
    rsi = t175;

    // 0x1421890d4: mov r15, r13
    r15 = v8187;

    // 0x1421890d7: sub rsi, rdi
    rsi = t176;

    // 0x1421890da: and rsi, rax
    rsi = t177;

    // 0x1421890e1: shr r15, 0x28
    r15 = t178;

    // 0x1421890e5: mov rax, r12
    rax = v8615;

    // 0x1421890e8: mov r13, r12
    r13 = v8615;

    // 0x1421890fc: add eax, r15d
    rax = t179;

    // 0x1421890ff: add eax, r9d
    rax = t180;

    // 0x142189112: adc eax, r12d
    rax = t181;

    // 0x142189118: sbb eax, r10d
    rax = t182;

    // 0x14218911b: mov rdx, rax
    rdx = v8825;

    // 0x14218911e: shl rdx, 0x28
    rdx = t183;

    // 0x142189122: or rdx, rsi
    rdx = t184;

    // 0x142189125: shr rdx, cl
    rdx = t185;

    // 0x142189128: sub r13, rdx
    r13 = t186;

    // 0x142189148: mov r14, qword ptr [rbp - 0x60]
    r14 = v7745;

    // 0x14218914c: or r8, r14
    r8 = v8895;

    // 0x142189156: imul r13, r8
    r13 = v8856;

    // 0x14218915a: add r13, rdx
    r13 = t187;

    // 0x14218916e: mov r10, qword ptr [rbp - 0x68]
    r10 = v3743;

    // 0x142189172: mov rdi, r10
    rdi = v8947;

    // 0x14218917b: mov r11, r10
    r11 = v8947;

    // 0x142189181: mov r8, r10
    r8 = v8947;

    // 0x142189188: mov rdi, r10
    rdi = v8947;

    // 0x1421891e6: shr rsi, 9
    rsi = t188;

    // 0x1421891ea: shl rax, 0x1f
    rax = t189;

    // 0x1421891ee: or rax, rsi
    rax = t190;

    // 0x1421891fb: mov r9, rax
    r9 = v9147;

    // 0x1421891fe: or r9, rsi
    r9 = t191;

    // 0x142189201: mov rdx, rsi
    rdx = v9154;

    // 0x142189204: sub rdx, r9
    rdx = t192;

    // 0x142189218: or r9, qword ptr [rbp - 0x10]
    r9 = v9197;

    // 0x142189223: mov r11, qword ptr [rbp - 0x88]
    r11 = v2919;

    // 0x14218922a: sub r11, rdi
    r11 = t193;

    // 0x14218922d: mov rcx, r11
    rcx = v9224;

    // 0x142189230: imul rcx, r9
    rcx = v9232;

    // 0x142189234: add rdi, rcx
    rdi = t194;

    // 0x142189237: add rdx, rax
    rdx = t195;

    // 0x14218923a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2991;

    // 0x14218923e: mov r9, rbx
    r9 = v9254;

    // 0x142189245: add rax, rsi
    rax = t196;

    // 0x142189252: and rax, r15
    rax = t197;

    // 0x14218925b: setb r10b
    r10 = t198;

    // 0x14218925f: lea rsi, [rdx + rbx]
    rsi = v9246;

    // 0x142189263: and rdx, r15
    rdx = t199;

    // 0x142189266: and rsi, r15
    rsi = t200;

    // 0x14218926c: adc r10d, r9d
    r10 = t201;

    // 0x142189272: sbb r10d, 0
    r10 = t202;

    // 0x142189276: mov rax, qword ptr [rbp - 0xa8]
    rax = v5141;

    // 0x14218927d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5246;

    // 0x142189284: mov r9, qword ptr [rbp - 0x140]
    r9 = v5989;

    // 0x142189290: shl r10, 0x28
    r10 = t203;

    // 0x142189294: sub rsi, rdi
    rsi = t204;

    // 0x142189297: add rsi, r10
    rsi = t205;

    // 0x14218929a: mov rax, r11
    rax = v9224;

    // 0x14218929d: sub rax, rcx
    rax = t206;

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
    r9 = t207;

    // 0x1421892e8: imul r9, rdi
    r9 = t208;

    // 0x1421892ec: mov rcx, r9
    rcx = v9467;

    // 0x1421892ef: shr rcx, 0x3c
    rcx = t209;

    // 0x1421892f3: mov rdx, r9
    rdx = v9467;

    // 0x1421892f6: shr rdx, 0x20
    rdx = t210;

    // 0x1421892fa: shr rdx, cl
    rdx = t211;

    // 0x14218930a: xor rdx, r9
    rdx = t212;

    // 0x14218930d: imul rdx, rdi
    rdx = t213;

    // 0x142189311: mov rax, qword ptr [rbp - 0xe8]
    rax = v2963;

    // 0x142189318: mov r9, rbx
    r9 = v9456;

    // 0x14218931b: sub rax, rbx
    rax = t214;

    // 0x14218931e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4489;

    // 0x142189322: mov rcx, rbx
    rcx = v9529;

    // 0x142189325: mov r14, qword ptr [rbp - 0x28]
    r14 = v6637;

    // 0x142189329: or rcx, r14
    rcx = t215;

    // 0x14218932c: or rcx, r12
    rcx = v9535;

    // 0x14218932f: mov r15, qword ptr [rbp - 0x18]
    r15 = v6761;

    // 0x142189333: or rcx, r15
    rcx = v9542;

    // 0x142189336: or rcx, r13
    rcx = v9551;

    // 0x142189339: or rcx, qword ptr [rbp - 0x20]
    rcx = v9558;

    // 0x142189344: imul rax, rcx
    rax = t216;

    // 0x142189348: add rax, r9
    rax = t217;

    // 0x14218935c: xor r9, rdi
    r9 = t218;

    // 0x14218935f: imul r9, rdi
    r9 = t219;

    // 0x142189363: mov rcx, r9
    rcx = v9615;

    // 0x142189366: shr rcx, 0x3c
    rcx = t220;

    // 0x14218936a: mov rax, r9
    rax = v9615;

    // 0x14218936d: shr rax, 0x20
    rax = t221;

    // 0x142189371: shr rax, cl
    rax = t222;

    // 0x142189374: xor rax, r9
    rax = t223;

    // 0x142189377: imul rax, rdi
    rax = t224;

    // 0x14218937b: xor rax, rdx
    rax = t225;

    // 0x142189388: xor rcx, rax
    rcx = t226;

    // 0x142189395: add rdx, rcx
    rdx = t227;

    // 0x14218939d: mov rcx, rdx
    rcx = v9673;

    // 0x1421893aa: and rcx, rdi
    rcx = t228;

    // 0x1421893ad: lea r9, [rdx + r10]
    r9 = t229;

    // 0x1421893b1: and r9, rdi
    r9 = t230;

    // 0x1421893b4: mov rdi, r10
    rdi = v9448;

    // 0x1421893b7: mov r11, r10
    r11 = v9448;

    // 0x1421893c2: shr rdx, 0x2a
    rdx = t231;

    // 0x1421893c9: adc edx, edi
    rdx = t232;

    // 0x1421893cb: shl rdx, 0x2a
    rdx = t233;

    // 0x1421893cf: or rdx, r9
    rdx = t234;

    // 0x1421893e0: imul r10, rdx
    r10 = t235;

    // 0x1421893e4: sub r10, r11
    r10 = t236;

    // 0x1421893e7: sub r10, rsi
    r10 = v9773;

    // 0x1421893ea: imul r10, rbx
    r10 = t237;

    // 0x1421893ee: add r10, rsi
    r10 = v9789;

    // 0x1421893f5: sub rcx, r10
    rcx = t238;

    // 0x1421893f8: lea rdx, [r10 + r11]
    rdx = t239;

    // 0x1421893fc: mov r11, r10
    r11 = v9793;

    // 0x1421893ff: neg r11
    r11 = t240;

    // 0x142189402: mov rsi, r11
    rsi = v9817;

    // 0x142189405: imul rsi, r14
    rsi = v9825;

    // 0x142189409: add rdx, rsi
    rdx = t241;

    // 0x14218940c: sub rcx, rsi
    rcx = t242;

    // 0x14218940f: sub r11, rsi
    r11 = t243;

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

    // 0x142189434: add r11, rdx
    r11 = v9859;

    // 0x142189437: mov r15, qword ptr [rbp - 0x80]
    r15 = v4471;

    // 0x14218943b: mov rcx, r15
    rcx = v9909;

    // 0x14218943e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3004;

    // 0x142189445: or rcx, r9
    rcx = t244;

    // 0x142189448: lea rdx, [r15 + r9]
    rdx = t245;

    // 0x14218944c: mov rsi, rdx
    rsi = v9922;

    // 0x14218944f: sub rdx, rcx
    rdx = t246;

    // 0x142189452: mov rcx, r15
    rcx = v9909;

    // 0x142189462: and rsi, r14
    rsi = t247;

    // 0x142189465: shr r9, 0x2a
    r9 = t248;

    // 0x142189469: mov rbx, r15
    rbx = v9909;

    // 0x14218946c: mov r10, r15
    r10 = v9909;

    // 0x142189476: or r15d, r9d
    r15 = t249;

    // 0x14218947c: adc ebx, r9d
    rbx = t250;

    // 0x14218947f: and rdx, r14
    rdx = t251;

    // 0x142189485: sbb ebx, r15d
    rbx = t252;

    // 0x142189488: shl rbx, 0x2a
    rbx = t253;

    // 0x14218948c: or rbx, rdx
    rbx = t254;

    // 0x14218948f: mov rcx, r10
    rcx = v9961;

    // 0x1421894a3: mov rsi, r10
    rsi = v9961;

    // 0x1421894b7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2978;

    // 0x1421894be: sub rsi, rdx
    rsi = t255;

    // 0x1421894c1: add rsi, rcx
    rsi = t256;

    // 0x1421894c4: mov rcx, rbx
    rcx = v10028;

    // 0x1421894c7: sub rcx, rdx
    rcx = t257;

    // 0x1421894ce: sub rsi, rcx
    rsi = v10099;

    // 0x1421894d5: add rsi, rcx
    rsi = v10117;

    // 0x1421894d8: add rdx, rsi
    rdx = v10089;

    // 0x1421894e2: add rsi, rdx
    rsi = v10141;

    // 0x1421894f3: xor rcx, rax
    rcx = t258;

    // 0x142189500: add r15, rcx
    r15 = t259;

    // 0x142189503: mov rdx, r15
    rdx = v10191;

    // 0x142189506: and rdx, r14
    rdx = t260;

    // 0x142189509: mov rax, qword ptr [rbp - 0xd8]
    rax = v2855;

    // 0x142189510: add rax, r15
    rax = t261;

    // 0x142189513: and rax, r14
    rax = t262;

    // 0x142189516: mov r10, rax
    r10 = v10218;

    // 0x142189523: mov r13, qword ptr [rbp - 0x78]
    r13 = v3536;

    // 0x14218952a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2991;

    // 0x142189548: shr r15, 0x2a
    r15 = t263;

    // 0x14218954f: adc r15d, dword ptr [rbp - 0x30]
    r15 = t264;

    // 0x142189553: shl r15, 0x2a
    r15 = t265;

    // 0x142189557: or r15, r10
    r15 = t266;

    // 0x142189564: imul r15, rdx
    r15 = t267;

    // 0x142189568: mov r14, qword ptr [rbp - 0x180]
    r14 = v5791;

    // 0x14218956f: mov rdi, r14
    rdi = v10311;

    // 0x142189576: lea rdx, [rsi + r9]
    rdx = v10231;

    // 0x14218957a: sub r15, rdx
    r15 = t268;

    // 0x14218957d: add r15, rax
    r15 = t269;

    // 0x142189580: imul r15, qword ptr [rbp - 0x50]
    r15 = t270;

    // 0x142189585: lea r10, [rdx + r15]
    r10 = t271;

    // 0x142189589: sub rdi, r10
    rdi = t272;

    // 0x14218958c: add rdi, rax
    rdi = t273;

    // 0x14218958f: imul rdi, qword ptr [rbp - 0x28]
    rdi = v10351;

    // 0x142189594: sub rax, rdi
    rax = t274;

    // 0x142189597: mov rcx, rax
    rcx = v10363;

    // 0x14218959a: sub rcx, rsi
    rcx = t275;

    // 0x1421895af: add r8, rcx
    r8 = t276;

    // 0x1421895b2: add r14, rax
    r14 = t277;

    // 0x1421895b5: sub r14, r10
    r14 = t278;

    // 0x1421895bd: sub r8, r9
    r8 = v10404;

    // 0x1421895c0: sub r8, r15
    r8 = t279;

    // 0x1421895c3: sub r8, r14
    r8 = v10440;

    // 0x1421895cb: mov rcx, rax
    rcx = v10363;

    // 0x1421895ce: sub rcx, rdx
    rcx = t280;

    // 0x1421895d1: add rcx, qword ptr [rbp - 0x108]
    rcx = t281;

    // 0x1421895d8: add rax, qword ptr [rbp - 0x40]
    rax = t282;

    // 0x1421895dc: sub rax, r9
    rax = v10478;

    // 0x1421895df: sub rcx, r15
    rcx = t283;

    // 0x1421895e2: sub rax, r15
    rax = t284;

    // 0x1421895e5: add rdi, r10
    rdi = t285;

    // 0x1421895e8: sub rcx, r14
    rcx = v10494;

    // 0x1421895eb: sub rax, r14
    rax = v10502;

    // 0x1421895ee: add rdi, r14
    rdi = v10510;

    // 0x1421895f1: sub rcx, r8
    rcx = v10518;

    // 0x1421895f4: sub rax, r8
    rax = v10526;

    // 0x1421895f7: add rdi, r8
    rdi = v10534;

    // 0x1421895fa: mov r15, qword ptr [rbp - 0x48]
    r15 = v7631;

    // 0x142189602: sub rax, rcx
    rax = v10550;

    // 0x142189605: add rdi, rcx
    rdi = v10558;

    // 0x142189612: add rcx, rdi
    rcx = t286;

    // 0x142189619: add rcx, rax
    rcx = v10590;

    // 0x142189629: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3004;

    // 0x142189630: sub rsi, rbx
    rsi = t287;

    // 0x142189633: mov r8, qword ptr [rbp - 0x130]
    r8 = v9204;

    // 0x14218963a: imul r8, rsi
    r8 = v10621;

    // 0x14218963e: sub rax, rbx
    rax = t288;

    // 0x142189641: sub rax, r8
    rax = t289;

    // 0x14218964e: add rdx, rax
    rdx = t290;

    // 0x142189651: lea rax, [r8 + rbx]
    rax = t291;

    // 0x142189655: sub rsi, r8
    rsi = t292;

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
    rdx = t293;

    // 0x142189680: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v10711;

    // 0x142189688: add rdx, rsi
    rdx = t294;

    // 0x14218968b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3019;

    // 0x142189692: mov r9, qword ptr [rbp - 0x100]
    r9 = v3032;

    // 0x142189699: sub rsi, r9
    rsi = t295;

    // 0x14218969c: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t296;

    // 0x1421896a4: mov r10, qword ptr [rbp - 0x68]
    r10 = v9182;

    // 0x1421896af: mov r8, qword ptr [rbp - 0x148]
    r8 = v7252;

    // 0x1421896bd: add rsi, r9
    rsi = t297;

    // 0x1421896c0: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4682;

    // 0x1421896c7: sub r9, rdi
    r9 = t298;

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
    rax = t299;

    // 0x142189759: or al, byte ptr [rbp - 1]
    rax = t299;

    // 0x14218975c: and al, r10b
    rax = t299;

    // 0x142189762: or rax, rbx
    rax = v10954;

    // 0x142189765: imul rax, r9
    rax = v10775;

    // 0x142189769: add rax, rdi
    rax = t300;

    // 0x14218977e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2803;

    // 0x142189788: add rax, qword ptr [rbp - 0x178]
    rax = t301;

    // 0x1421897a0: mov r11, qword ptr [rbp - 0x50]
    r11 = v4489;

    // 0x1421897a4: imul rax, r11
    rax = t302;

    // 0x1421897a8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6019;

    // 0x1421897af: mov r9, qword ptr [rbp - 0x160]
    r9 = v7347;

    // 0x1421897bc: mov rdi, rsi
    rdi = v11034;

    // 0x1421897bf: sub rdx, rax
    rdx = t303;

    // 0x1421897c2: add rcx, rdx
    rcx = t304;

    // 0x1421897c5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6761;

    // 0x1421897cd: add rax, rcx
    rax = v11018;

    // 0x1421897d0: sub rdx, rcx
    rdx = v11044;

    // 0x1421897d3: add rdx, qword ptr [rbp - 0x138]
    rdx = t305;

    // 0x1421897e4: sub rcx, rax
    rcx = t306;

    // 0x1421897e7: mov r10, qword ptr [rbp - 0x10]
    r10 = v7276;

    // 0x1421897ef: sub rdx, rcx
    rdx = v11082;

    // 0x1421897fc: add rsi, rdx
    rsi = t307;

    // 0x1421897ff: add rcx, rax
    rcx = v11066;

    // 0x14218980c: add rax, rcx
    rax = t308;

    // 0x142189813: add rax, rsi
    rax = v11134;

    // 0x14218983c: add rcx, rax
    rcx = v11177;

    // 0x142189851: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6323;

    // 0x142189863: lea rcx, [rdx + rax]
    rcx = v11216;

    // 0x142189867: imul rcx, r11
    rcx = t309;

    // 0x14218986b: sub rdx, rcx
    rdx = t310;

    // 0x142189878: add rsi, rdx
    rsi = t311;

    // 0x14218987b: imul rsi, qword ptr [rbp - 0x28]
    rsi = v11234;

    // 0x142189880: sub rdx, rsi
    rdx = t312;

    // 0x142189883: add rax, rdx
    rax = t313;

    // 0x14218988a: sub rdx, rax
    rdx = v11246;

    // 0x142189897: add r8, rdx
    r8 = t314;

    // 0x1421898ad: sub rdx, r8
    rdx = v11266;

    // 0x1421898b0: add r9, rdx
    r9 = t315;

    // 0x1421898b7: sub rdx, r9
    rdx = v11294;

    // 0x1421898c4: add r10, rdx
    r10 = t316;

    // 0x1421898cb: sub rdx, r10
    rdx = v11314;

    // 0x1421898d8: add rdx, r11
    rdx = t317;

    // 0x1421898db: add rdx, 0x6c2fb
    rdx = t318;

    // 0x1421898e6: add rdi, qword ptr [rbp - 0x58]
    rdi = v2965;

    // 0x1421898ea: add rdi, rcx
    rdi = t319;

    // 0x1421898ed: add rdi, rsi
    rdi = t320;

    // 0x1421898f0: add rdi, rax
    rdi = v11382;

    // 0x1421898f3: add rdi, r8
    rdi = v11390;

    // 0x1421898f6: add rdi, r9
    rdi = v11398;

    // 0x1421898f9: add rdi, r10
    rdi = v11406;

    // 0x1421898fc: add rdi, rdx
    rdi = v11414;

    // 0x142189909: add rax, rdi
    rax = t321;

    // 0x14218990c: add rax, r14
    rax = t322;

    // 0x142189916: pop rbp
    rbp = v2057;

    // 0x14047b331: mov rsp, r12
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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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

    // 0x14047b341: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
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
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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

    // 0x140394c0d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b1dbd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b1dce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142187dea: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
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
    *(uint8_t*)0x7fff001fee07 = t407;
    *(uint8_t*)0x7fff001fee06 = t408;
    *(uint8_t*)0x7fff001fee05 = t409;
    *(uint8_t*)0x7fff001fee04 = t410;
    *(uint8_t*)0x7fff001fee03 = t411;
    *(uint8_t*)0x7fff001fee02 = t412;
    *(uint8_t*)0x7fff001fee01 = t413;
    *(uint64_t*)0x7fff001fee00 = v2816;

    // 0x142187e15: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t414;
    *(uint8_t*)0x7fff001fed6e = t415;
    *(uint8_t*)0x7fff001fed6d = t416;
    *(uint8_t*)0x7fff001fed6c = t417;
    *(uint8_t*)0x7fff001fed6b = t418;
    *(uint8_t*)0x7fff001fed6a = t419;
    *(uint8_t*)0x7fff001fed69 = t420;
    *(uint64_t*)0x7fff001fed68 = v2829;

    // 0x142187e21: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v2842;

    // 0x142187e52: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5c3fb8dc75c8bae;

    // 0x142187e7e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t421;
    *(uint8_t*)0x7fff001fedae = t422;
    *(uint8_t*)0x7fff001fedad = t423;
    *(uint8_t*)0x7fff001fedac = t424;
    *(uint8_t*)0x7fff001fedab = t425;
    *(uint8_t*)0x7fff001fedaa = t426;
    *(uint8_t*)0x7fff001feda9 = t427;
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
    *(uint8_t*)0x7fff001fed3f = t428;
    *(uint8_t*)0x7fff001fed3e = t429;
    *(uint8_t*)0x7fff001fed3d = t430;
    *(uint8_t*)0x7fff001fed3c = t431;
    *(uint8_t*)0x7fff001fed3b = t432;
    *(uint8_t*)0x7fff001fed3a = t433;
    *(uint8_t*)0x7fff001fed39 = t434;
    *(uint64_t*)0x7fff001fed38 = v2978;

    // 0x142187ec1: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2991;

    // 0x142187ecd: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t435;
    *(uint8_t*)0x7fff001fed46 = t436;
    *(uint8_t*)0x7fff001fed45 = t437;
    *(uint8_t*)0x7fff001fed44 = t438;
    *(uint8_t*)0x7fff001fed43 = t439;
    *(uint8_t*)0x7fff001fed42 = t440;
    *(uint8_t*)0x7fff001fed41 = t441;
    *(uint64_t*)0x7fff001fed40 = v3004;

    // 0x142187ee4: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t442;
    *(uint8_t*)0x7fff001fed1e = t443;
    *(uint8_t*)0x7fff001fed1d = t444;
    *(uint8_t*)0x7fff001fed1c = t445;
    *(uint8_t*)0x7fff001fed1b = t446;
    *(uint8_t*)0x7fff001fed1a = t447;
    *(uint8_t*)0x7fff001fed19 = t448;
    *(uint64_t*)0x7fff001fed18 = v3019;

    // 0x142187ef3: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t449;
    *(uint8_t*)0x7fff001fed36 = t450;
    *(uint8_t*)0x7fff001fed35 = t451;
    *(uint8_t*)0x7fff001fed34 = t452;
    *(uint8_t*)0x7fff001fed33 = t453;
    *(uint8_t*)0x7fff001fed32 = t454;
    *(uint8_t*)0x7fff001fed31 = t455;
    *(uint64_t*)0x7fff001fed30 = v3032;

    // 0x142187f04: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec9f = t435;
    *(uint8_t*)0x7fff001fec9e = t436;
    *(uint8_t*)0x7fff001fec9d = t437;
    *(uint8_t*)0x7fff001fec9c = t438;
    *(uint8_t*)0x7fff001fec9b = t439;
    *(uint8_t*)0x7fff001fec9a = t440;
    *(uint8_t*)0x7fff001fec99 = t441;
    *(uint64_t*)0x7fff001fec98 = v3004;

    // 0x142187f3c: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fec9f = t421;
    *(uint8_t*)0x7fff001fec9e = t422;
    *(uint8_t*)0x7fff001fec9d = t423;
    *(uint8_t*)0x7fff001fec9c = t424;
    *(uint8_t*)0x7fff001fec9b = t425;
    *(uint8_t*)0x7fff001fec9a = t426;
    *(uint8_t*)0x7fff001fec99 = t427;
    *(uint64_t*)0x7fff001fec98 = v2919;

    // 0x142187f74: mov qword ptr [rdx + rcx], r14
    *(uint64_t*)0x7fff001fec98 = v2842;

    // 0x142187fac: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fec9f = t456;
    *(uint8_t*)0x7fff001fec9e = t457;
    *(uint8_t*)0x7fff001fec9d = t458;
    *(uint8_t*)0x7fff001fec9c = t459;
    *(uint8_t*)0x7fff001fec9b = t460;
    *(uint8_t*)0x7fff001fec9a = t461;
    *(uint8_t*)0x7fff001fec99 = t462;
    *(uint64_t*)0x7fff001fec98 = v2963;

    // 0x142187fe4: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fec9f = t442;
    *(uint8_t*)0x7fff001fec9e = t443;
    *(uint8_t*)0x7fff001fec9d = t444;
    *(uint8_t*)0x7fff001fec9c = t445;
    *(uint8_t*)0x7fff001fec9b = t446;
    *(uint8_t*)0x7fff001fec9a = t447;
    *(uint8_t*)0x7fff001fec99 = t448;
    *(uint64_t*)0x7fff001fec98 = v3019;

    // 0x14218801f: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fec9f = t463;
    *(uint8_t*)0x7fff001fec9e = t464;
    *(uint8_t*)0x7fff001fec9d = t465;
    *(uint8_t*)0x7fff001fec9c = t466;
    *(uint8_t*)0x7fff001fec9b = t467;
    *(uint8_t*)0x7fff001fec9a = t468;
    *(uint8_t*)0x7fff001fec99 = t469;
    *(uint64_t*)0x7fff001fec98 = v3017;

    // 0x142188026: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t463;
    *(uint8_t*)0x7fff001fed26 = t464;
    *(uint8_t*)0x7fff001fed25 = t465;
    *(uint8_t*)0x7fff001fed24 = t466;
    *(uint8_t*)0x7fff001fed23 = t467;
    *(uint8_t*)0x7fff001fed22 = t468;
    *(uint8_t*)0x7fff001fed21 = t469;
    *(uint64_t*)0x7fff001fed20 = v3017;

    // 0x142188077: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3339;

    // 0x14218807f: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fec98 = v3439;

    // 0x1421880c1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xa68920963beba95d;

    // 0x1421880d5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xa68920963beba95e;

    // 0x1421880e5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t456;
    *(uint8_t*)0x7fff001fed4e = t457;
    *(uint8_t*)0x7fff001fed4d = t458;
    *(uint8_t*)0x7fff001fed4c = t459;
    *(uint8_t*)0x7fff001fed4b = t460;
    *(uint8_t*)0x7fff001fed4a = t461;
    *(uint8_t*)0x7fff001fed49 = t462;
    *(uint64_t*)0x7fff001fed48 = v2963;

    // 0x142188103: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xff9e5a670be08b5d;

    // 0x142188106: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142188117: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xff9e5a670be08b5e;

    // 0x142188125: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3624;

    // 0x142188141: cmp r8, 8
    *(bytes<0>*)<sym> = t470;

    // 0x142188145: adc edi, 0
    *(bytes<0>*)<sym> = t471;

    // 0x142188152: mov qword ptr [r9 + rcx], rax
    *(uint64_t*)0x7fff001fec98 = v3420;

    // 0x142188164: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3716;

    // 0x142188180: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3743;

    // 0x14218822b: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x162f87bd41;

    // 0x14218824a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffffffffff77feae;

    // 0x142188254: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x1052ce03a9;

    // 0x142188268: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x6c;
    *(uint8_t*)0x7fff001fed2e = 0xa6;
    *(uint8_t*)0x7fff001fed2d = 0xd0;
    *(uint8_t*)0x7fff001fed2c = 0x79;
    *(uint8_t*)0x7fff001fed2b = 0xd7;
    *(uint8_t*)0x7fff001fed2a = 0xaa;
    *(uint8_t*)0x7fff001fed29 = 0x87;
    *(uint64_t*)0x7fff001fed28 = v4047;

    // 0x142188279: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x40;
    *(uint8_t*)0x7fff001fedbe = 0xf2;
    *(uint8_t*)0x7fff001fedbd = 0xa;
    *(uint8_t*)0x7fff001fedbc = 0x18;
    *(uint8_t*)0x7fff001fedbb = 0x15;
    *(uint8_t*)0x7fff001fedba = 0x13;
    *(uint8_t*)0x7fff001fedb9 = 0x1c;
    *(uint64_t*)0x7fff001fedb8 = v3536;

    // 0x142188356: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t472;
    *(uint8_t*)0x7fff001fee0e = t473;
    *(uint8_t*)0x7fff001fee0d = t474;
    *(uint8_t*)0x7fff001fee0c = t475;
    *(uint8_t*)0x7fff001fee0b = t476;
    *(uint8_t*)0x7fff001fee0a = t477;
    *(uint8_t*)0x7fff001fee09 = t478;
    *(uint64_t*)0x7fff001fee08 = v4252;

    // 0x1421883bc: cmp r14, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x1421883c6: mov qword ptr [r12 + r10], rax
    *(uint8_t*)0x7fff001fec9f = 0x6c;
    *(uint8_t*)0x7fff001fec9e = 0xa6;
    *(uint8_t*)0x7fff001fec9d = 0xd0;
    *(uint8_t*)0x7fff001fec9c = 0x79;
    *(uint8_t*)0x7fff001fec9b = 0xd7;
    *(uint8_t*)0x7fff001fec9a = 0xaa;
    *(uint8_t*)0x7fff001fec99 = 0x87;
    *(uint64_t*)0x7fff001fec98 = v4458;

    // 0x1421883ce: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4471;

    // 0x1421883da: and eax, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x1421883e3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t481;
    *(uint8_t*)0x7fff001fede6 = t482;
    *(uint8_t*)0x7fff001fede5 = t483;
    *(uint8_t*)0x7fff001fede4 = t484;
    *(uint8_t*)0x7fff001fede3 = t485;
    *(uint8_t*)0x7fff001fede2 = t486;
    *(uint8_t*)0x7fff001fede1 = t487;
    *(uint64_t*)0x7fff001fede0 = v4489;

    // 0x14218845e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3562;

    // 0x1421884de: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x6c;
    *(uint8_t*)0x7fff001fed66 = 0xa6;
    *(uint8_t*)0x7fff001fed65 = 0xd0;
    *(uint8_t*)0x7fff001fed64 = 0x79;
    *(uint8_t*)0x7fff001fed63 = 0xd7;
    *(uint8_t*)0x7fff001fed62 = 0xaa;
    *(uint8_t*)0x7fff001fed61 = 0x87;
    *(uint64_t*)0x7fff001fed60 = v4682;

    // 0x142188517: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4791;

    // 0x142188577: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x10d15fa6deaa75d0;

    // 0x142188584: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1421885fb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t488;
    *(uint8_t*)0x7fff001fed8e = t489;
    *(uint8_t*)0x7fff001fed8d = t490;
    *(uint8_t*)0x7fff001fed8c = t491;
    *(uint8_t*)0x7fff001fed8b = t492;
    *(uint8_t*)0x7fff001fed8a = t493;
    *(uint8_t*)0x7fff001fed89 = t494;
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
    *(uint8_t*)0x7fff001fecf7 = 0xd7;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0xbe;
    *(uint8_t*)0x7fff001fecf4 = 0x32;
    *(uint8_t*)0x7fff001fecf3 = 0x15;
    *(uint8_t*)0x7fff001fecf2 = 0x90;
    *(uint8_t*)0x7fff001fecf1 = 0xb5;
    *(uint64_t*)0x7fff001fecf0 = v5989;

    // 0x142188880: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xda;
    *(uint8_t*)0x7fff001fed86 = 0xd2;
    *(uint8_t*)0x7fff001fed85 = 0x4d;
    *(uint8_t*)0x7fff001fed84 = 0xfa;
    *(uint8_t*)0x7fff001fed83 = 0x37;
    *(uint8_t*)0x7fff001fed82 = 0x37;
    *(uint8_t*)0x7fff001fed81 = 0x69;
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
    *(uint8_t*)0x7fff001fecbf = t495;
    *(uint8_t*)0x7fff001fecbe = t496;
    *(uint8_t*)0x7fff001fecbd = t497;
    *(uint8_t*)0x7fff001fecbc = t498;
    *(uint8_t*)0x7fff001fecbb = t499;
    *(uint8_t*)0x7fff001fecba = t500;
    *(uint8_t*)0x7fff001fecb9 = t501;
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
    *(uint8_t*)0x7fff001fecdf = 0xdf;
    *(uint8_t*)0x7fff001fecde = 0xf;
    *(uint8_t*)0x7fff001fecdd = 0x9b;
    *(uint8_t*)0x7fff001fecdc = 0x70;
    *(uint8_t*)0x7fff001fecdb = 0xbd;
    *(uint8_t*)0x7fff001fecda = 0xf3;
    *(uint8_t*)0x7fff001fecd9 = 0xb3;
    *(uint64_t*)0x7fff001fecd8 = v6993;

    // 0x142188c11: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x45;
    *(uint8_t*)0x7fff001fece6 = 0xad;
    *(uint8_t*)0x7fff001fece5 = 0x59;
    *(uint8_t*)0x7fff001fece4 = 0xcc;
    *(uint8_t*)0x7fff001fece3 = 0xe1;
    *(uint8_t*)0x7fff001fece2 = 0x62;
    *(uint8_t*)0x7fff001fece1 = 0x28;
    *(uint64_t*)0x7fff001fece0 = v7073;

    // 0x142188c2d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t502;
    *(uint8_t*)0x7fff001fed96 = t503;
    *(uint8_t*)0x7fff001fed95 = t504;
    *(uint8_t*)0x7fff001fed94 = t505;
    *(uint8_t*)0x7fff001fed93 = t506;
    *(uint8_t*)0x7fff001fed92 = t507;
    *(uint8_t*)0x7fff001fed91 = t508;
    *(uint64_t*)0x7fff001fed90 = v7110;

    // 0x142188c34: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t509;
    *(uint8_t*)0x7fff001feda6 = t510;
    *(uint8_t*)0x7fff001feda5 = t511;
    *(uint8_t*)0x7fff001feda4 = t512;
    *(uint8_t*)0x7fff001feda3 = t513;
    *(uint8_t*)0x7fff001feda2 = t514;
    *(uint8_t*)0x7fff001feda1 = t515;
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
    *(uint8_t*)0x7fff001fecef = 0x56;
    *(uint8_t*)0x7fff001fecee = 0x36;
    *(uint8_t*)0x7fff001feced = 0x2f;
    *(uint8_t*)0x7fff001fecec = 0xda;
    *(uint8_t*)0x7fff001feceb = 0x1;
    *(uint8_t*)0x7fff001fecea = 0x63;
    *(uint8_t*)0x7fff001fece9 = 0x67;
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
    *(uint8_t*)0x7fff001fecd7 = 0x55;
    *(uint8_t*)0x7fff001fecd6 = 0x99;
    *(uint8_t*)0x7fff001fecd5 = 0x71;
    *(uint8_t*)0x7fff001fecd4 = 0x25;
    *(uint8_t*)0x7fff001fecd3 = 0xdf;
    *(uint8_t*)0x7fff001fecd2 = 0x9d;
    *(uint8_t*)0x7fff001fecd1 = 0xd;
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
    *(bytes<0>*)<sym> = 0xcc5254109f71aa23;

    // 0x142188e6f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xe1;
    *(uint8_t*)0x7fff001fecfe = 0x5f;
    *(uint8_t*)0x7fff001fecfd = 0xe6;
    *(uint8_t*)0x7fff001fecfc = 0xbc;
    *(uint8_t*)0x7fff001fecfb = 0x20;
    *(uint8_t*)0x7fff001fecfa = 0x40;
    *(uint8_t*)0x7fff001fecf9 = 0x1d;
    *(uint64_t*)0x7fff001fecf8 = v7796;

    // 0x142188ec8: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t516;
    *(uint8_t*)0x7fff001fed96 = t517;
    *(uint8_t*)0x7fff001fed95 = t518;
    *(uint8_t*)0x7fff001fed94 = t519;
    *(uint8_t*)0x7fff001fed93 = t520;
    *(uint8_t*)0x7fff001fed92 = t521;
    *(uint8_t*)0x7fff001fed91 = t522;
    *(uint64_t*)0x7fff001fed90 = v7920;

    // 0x142188f10: and edi, 0x1e36b4
    *(bytes<0>*)<sym> = t523;

    // 0x142188f1b: cmp rcx, rdx
    *(bytes<0>*)<sym> = t524;

    // 0x142188f21: or ebx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x142188f23: cmp rdx, rsi
    *(bytes<0>*)<sym> = t526;

    // 0x142188f26: adc eax, 0
    *(bytes<0>*)<sym> = t527;

    // 0x142188f29: sub eax, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x142188f2b: add eax, 0x2f1b5a
    *(bytes<0>*)<sym> = t529;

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
    *(uint8_t*)0x7fff001feda7 = t530;
    *(uint8_t*)0x7fff001feda6 = t531;
    *(uint8_t*)0x7fff001feda5 = t532;
    *(uint8_t*)0x7fff001feda4 = t533;
    *(uint8_t*)0x7fff001feda3 = t534;
    *(uint8_t*)0x7fff001feda2 = t535;
    *(uint8_t*)0x7fff001feda1 = t536;
    *(uint64_t*)0x7fff001feda0 = v8470;

    // 0x142189057: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t537;
    *(uint8_t*)0x7fff001fed9e = t538;
    *(uint8_t*)0x7fff001fed9d = t539;
    *(uint8_t*)0x7fff001fed9c = t540;
    *(uint8_t*)0x7fff001fed9b = t541;
    *(uint8_t*)0x7fff001fed9a = t542;
    *(uint8_t*)0x7fff001fed99 = t543;
    *(uint64_t*)0x7fff001fed98 = v8524;

    // 0x142189078: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t544;
    *(uint8_t*)0x7fff001fed6e = t545;
    *(uint8_t*)0x7fff001fed6d = t546;
    *(uint8_t*)0x7fff001fed6c = t547;
    *(uint8_t*)0x7fff001fed6b = t548;
    *(uint8_t*)0x7fff001fed6a = t549;
    *(uint8_t*)0x7fff001fed69 = t550;
    *(uint64_t*)0x7fff001fed68 = v8590;

    // 0x1421890f2: cmp r8, rbx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x1421890fc: add eax, r15d
    *(bytes<0>*)<sym> = t551;

    // 0x1421890ff: add eax, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x14218910f: cmp rsi, r11
    *(bytes<0>*)<sym> = t553;

    // 0x142189112: adc eax, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x142189115: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x800;

    // 0x142189118: sbb eax, r10d
    *(bytes<0>*)<sym> = t555;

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
    *(uint8_t*)0x7fff001fed57 = t556;
    *(uint8_t*)0x7fff001fed56 = t557;
    *(uint8_t*)0x7fff001fed55 = t558;
    *(uint8_t*)0x7fff001fed54 = t559;
    *(uint8_t*)0x7fff001fed53 = t560;
    *(uint8_t*)0x7fff001fed52 = t561;
    *(uint8_t*)0x7fff001fed51 = t562;
    *(uint64_t*)0x7fff001fed50 = v8926;

    // 0x1421891b8: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2cd8879b434;

    // 0x1421891c5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x2;
    *(uint8_t*)0x7fff001fed0c = 0xf5;
    *(uint8_t*)0x7fff001fed0b = 0x94;
    *(uint8_t*)0x7fff001fed0a = 0x8b;
    *(uint8_t*)0x7fff001fed09 = 0xfd;
    *(uint64_t*)0x7fff001fed08 = v9067;

    // 0x1421891cc: cmp r10, r11
    *(bytes<0>*)<sym> = 0x1010e00000;

    // 0x1421891d3: cmp r9, r11
    *(bytes<0>*)<sym> = 0xfffffeeabba68be2;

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
    *(bytes<0>*)<sym> = t563;

    // 0x142189269: cmp rsi, rdx
    *(bytes<0>*)<sym> = t564;

    // 0x14218926c: adc r10d, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x14218926f: cmp rax, rdx
    *(bytes<0>*)<sym> = t566;

    // 0x142189272: sbb r10d, 0
    *(bytes<0>*)<sym> = t567;

    // 0x14218928b: mov qword ptr [rdx + rax - 0x70], r9
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v9353;

    // 0x1421892b8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t568;
    *(uint8_t*)0x7fff001fedae = t569;
    *(uint8_t*)0x7fff001fedad = t570;
    *(uint8_t*)0x7fff001fedac = t571;
    *(uint8_t*)0x7fff001fedab = t572;
    *(uint8_t*)0x7fff001fedaa = t573;
    *(uint8_t*)0x7fff001feda9 = t574;
    *(uint64_t*)0x7fff001feda8 = v9427;

    // 0x14218933d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t575;
    *(uint8_t*)0x7fff001fed8e = t576;
    *(uint8_t*)0x7fff001fed8d = t577;
    *(uint8_t*)0x7fff001fed8c = t578;
    *(uint8_t*)0x7fff001fed8b = t579;
    *(uint8_t*)0x7fff001fed8a = t580;
    *(uint8_t*)0x7fff001fed89 = t581;
    *(uint64_t*)0x7fff001fed88 = v9565;

    // 0x14218934b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t582;
    *(uint8_t*)0x7fff001fed4e = t583;
    *(uint8_t*)0x7fff001fed4d = t584;
    *(uint8_t*)0x7fff001fed4c = t585;
    *(uint8_t*)0x7fff001fed4b = t586;
    *(uint8_t*)0x7fff001fed4a = t587;
    *(uint8_t*)0x7fff001fed49 = t588;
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
    *(bytes<0>*)<sym> = t589;

    // 0x1421893c9: adc edx, edi
    *(bytes<0>*)<sym> = t590;

    // 0x142189476: or r15d, r9d
    *(bytes<0>*)<sym> = t591;

    // 0x142189479: cmp rsi, rcx
    *(bytes<0>*)<sym> = t592;

    // 0x14218947c: adc ebx, r9d
    *(bytes<0>*)<sym> = t593;

    // 0x142189482: cmp rsi, rdx
    *(bytes<0>*)<sym> = t594;

    // 0x142189485: sbb ebx, r15d
    *(bytes<0>*)<sym> = t595;

    // 0x1421894e5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t596;
    *(uint8_t*)0x7fff001fedb6 = t597;
    *(uint8_t*)0x7fff001fedb5 = t598;
    *(uint8_t*)0x7fff001fedb4 = t599;
    *(uint8_t*)0x7fff001fedb3 = t600;
    *(uint8_t*)0x7fff001fedb2 = t601;
    *(uint8_t*)0x7fff001fedb1 = t602;
    *(uint64_t*)0x7fff001fedb0 = v10161;

    // 0x142189531: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x5d;
    *(uint8_t*)0x7fff001fedf6 = 0x24;
    *(uint8_t*)0x7fff001fedf5 = 0x8a;
    *(uint8_t*)0x7fff001fedf4 = 0x61;
    *(uint8_t*)0x7fff001fedf3 = 0x52;
    *(uint8_t*)0x7fff001fedf2 = 0x61;
    *(uint8_t*)0x7fff001fedf1 = 0xfb;
    *(uint64_t*)0x7fff001fedf0 = v10240;

    // 0x14218954c: cmp r10, rdx
    *(bytes<0>*)<sym> = t603;

    // 0x14218954f: adc r15d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t604;

    // 0x1421896df: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v10792;

    // 0x1421896ea: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v10805;

    // 0x1421896f6: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t619;
    *(uint8_t*)0x7fff001fee76 = t620;
    *(uint8_t*)0x7fff001fee75 = t621;
    *(uint8_t*)0x7fff001fee74 = t622;
    *(uint8_t*)0x7fff001fee73 = t623;
    *(uint8_t*)0x7fff001fee72 = t624;
    *(uint8_t*)0x7fff001fee71 = t625;
    *(uint64_t*)0x7fff001fee70 = v10818;

    // 0x142189702: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t626;
    *(uint8_t*)0x7fff001fee8e = t627;
    *(uint8_t*)0x7fff001fee8d = t628;
    *(uint8_t*)0x7fff001fee8c = t629;
    *(uint8_t*)0x7fff001fee8b = t630;
    *(uint8_t*)0x7fff001fee8a = t631;
    *(uint8_t*)0x7fff001fee89 = t632;
    *(uint64_t*)0x7fff001fee88 = v10831;

    // 0x14218970e: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t633;
    *(uint8_t*)0x7fff001fee96 = t634;
    *(uint8_t*)0x7fff001fee95 = t635;
    *(uint8_t*)0x7fff001fee94 = t636;
    *(uint8_t*)0x7fff001fee93 = t637;
    *(uint8_t*)0x7fff001fee92 = t638;
    *(uint8_t*)0x7fff001fee91 = t639;
    *(uint64_t*)0x7fff001fee90 = v10844;

    // 0x14218971a: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t640;
    *(uint8_t*)0x7fff001feece = t641;
    *(uint8_t*)0x7fff001feecd = t642;
    *(uint8_t*)0x7fff001feecc = t643;
    *(uint8_t*)0x7fff001feecb = t644;
    *(uint8_t*)0x7fff001feeca = t645;
    *(uint8_t*)0x7fff001feec9 = t646;
    *(uint64_t*)0x7fff001feec8 = v10857;

    // 0x142189722: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t647;
    *(uint8_t*)0x7fff001feeee = t648;
    *(uint8_t*)0x7fff001feeed = t649;
    *(uint8_t*)0x7fff001feeec = t650;
    *(uint8_t*)0x7fff001feeeb = t651;
    *(uint8_t*)0x7fff001feeea = t652;
    *(uint8_t*)0x7fff001feee9 = t653;
    *(uint64_t*)0x7fff001feee8 = v9901;

    // 0x14218972e: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t654;
    *(uint8_t*)0x7fff001fef2e = t655;
    *(uint8_t*)0x7fff001fef2d = t656;
    *(uint8_t*)0x7fff001fef2c = t657;
    *(uint8_t*)0x7fff001fef2b = t658;
    *(uint8_t*)0x7fff001fef2a = t659;
    *(uint8_t*)0x7fff001fef29 = t660;
    *(uint64_t*)0x7fff001fef28 = v10881;

    // 0x142189736: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t661;
    *(uint8_t*)0x7fff001fef36 = t662;
    *(uint8_t*)0x7fff001fef35 = t663;
    *(uint8_t*)0x7fff001fef34 = t664;
    *(uint8_t*)0x7fff001fef33 = t665;
    *(uint8_t*)0x7fff001fef32 = t666;
    *(uint8_t*)0x7fff001fef31 = t667;
    *(uint64_t*)0x7fff001fef30 = v10602;

    // 0x14218973e: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t668;
    *(uint8_t*)0x7fff001fef46 = t669;
    *(uint8_t*)0x7fff001fef45 = t670;
    *(uint8_t*)0x7fff001fef44 = t671;
    *(uint8_t*)0x7fff001fef43 = t672;
    *(uint8_t*)0x7fff001fef42 = t673;
    *(uint8_t*)0x7fff001fef41 = t674;
    *(uint64_t*)0x7fff001fef40 = v10705;

    // 0x142189746: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t675;
    *(uint8_t*)0x7fff001fef96 = t676;
    *(uint8_t*)0x7fff001fef95 = t677;
    *(uint8_t*)0x7fff001fef94 = t678;
    *(uint8_t*)0x7fff001fef93 = t679;
    *(uint8_t*)0x7fff001fef92 = t680;
    *(uint8_t*)0x7fff001fef91 = t681;
    *(uint64_t*)0x7fff001fef90 = v10723;

    // 0x14218974e: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t682;
    *(uint8_t*)0x7fff001fef9e = t683;
    *(uint8_t*)0x7fff001fef9d = t684;
    *(uint8_t*)0x7fff001fef9c = t685;
    *(uint8_t*)0x7fff001fef9b = t686;
    *(uint8_t*)0x7fff001fef9a = t687;
    *(uint8_t*)0x7fff001fef99 = t688;
    *(uint64_t*)0x7fff001fef98 = v10765;

    // 0x14218976c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t689;
    *(uint8_t*)0x7fff001fefb6 = t690;
    *(uint8_t*)0x7fff001fefb5 = t691;
    *(uint8_t*)0x7fff001fefb4 = t692;
    *(uint8_t*)0x7fff001fefb3 = t693;
    *(uint8_t*)0x7fff001fefb2 = t694;
    *(uint8_t*)0x7fff001fefb1 = t695;
    *(uint64_t*)0x7fff001fefb0 = v10967;

    // 0x142189816: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t696;
    *(uint8_t*)0x7fff001fefde = t697;
    *(uint8_t*)0x7fff001fefdd = t698;
    *(uint8_t*)0x7fff001fefdc = t699;
    *(uint8_t*)0x7fff001fefdb = t700;
    *(uint8_t*)0x7fff001fefda = t701;
    *(uint8_t*)0x7fff001fefd9 = t702;
    *(uint64_t*)0x7fff001fefd8 = v11146;

    // 0x14218983f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x68;
    *(uint8_t*)0x7fff001fefe6 = 0xb5;
    *(uint8_t*)0x7fff001fefe5 = 0x3f;
    *(uint8_t*)0x7fff001fefe4 = 0x88;
    *(uint8_t*)0x7fff001fefe3 = 0xe2;
    *(uint8_t*)0x7fff001fefe2 = 0x15;
    *(uint8_t*)0x7fff001fefe1 = 0x8c;
    *(uint64_t*)0x7fff001fefe0 = v11189;

    // 0x14047b334: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14047b339;

    // 0x14047b341: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x14047b345;

    // 0xd7ffbe321590b5d0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t703;
    *(uint8_t*)0xd7ffbe321590b5d0 = t703;

    // 0xd7ffbe321590b5d2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t704;
    *(uint8_t*)0xd7ffbe321590b5d0 = t704;

    // 0xd7ffbe321590b5d4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t705;
    *(uint8_t*)0xd7ffbe321590b5d0 = t705;

    // 0xd7ffbe321590b5d6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t706;
    *(uint8_t*)0xd7ffbe321590b5d0 = t706;

    // 0xd7ffbe321590b5d8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t707;
    *(uint8_t*)0xd7ffbe321590b5d0 = t707;

    // 0xd7ffbe321590b5da: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t708;
    *(uint8_t*)0xd7ffbe321590b5d0 = t708;

    // 0xd7ffbe321590b5dc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t709;
    *(uint8_t*)0xd7ffbe321590b5d0 = t709;

    // 0xd7ffbe321590b5de: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t710;
    *(uint8_t*)0xd7ffbe321590b5d0 = t710;

    // 0xd7ffbe321590b5e0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t711;
    *(uint8_t*)0xd7ffbe321590b5d0 = t711;

    // 0xd7ffbe321590b5e2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t712;
    *(uint8_t*)0xd7ffbe321590b5d0 = t712;

    // 0xd7ffbe321590b5e4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t713;
    *(uint8_t*)0xd7ffbe321590b5d0 = t713;

    // 0xd7ffbe321590b5e6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t714;
    *(uint8_t*)0xd7ffbe321590b5d0 = t714;

    // 0xd7ffbe321590b5e8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t715;
    *(uint8_t*)0xd7ffbe321590b5d0 = t715;

    // 0xd7ffbe321590b5ea: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t716;
    *(uint8_t*)0xd7ffbe321590b5d0 = t716;

    // 0xd7ffbe321590b5ec: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t717;
    *(uint8_t*)0xd7ffbe321590b5d0 = t717;

    // 0xd7ffbe321590b5ee: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t718;
    *(uint8_t*)0xd7ffbe321590b5d0 = t718;

    // 0xd7ffbe321590b5f0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t719;
    *(uint8_t*)0xd7ffbe321590b5d0 = t719;

    // 0xd7ffbe321590b5f2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t720;
    *(uint8_t*)0xd7ffbe321590b5d0 = t720;

    // 0xd7ffbe321590b5f4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t721;
    *(uint8_t*)0xd7ffbe321590b5d0 = t721;

    // 0xd7ffbe321590b5f6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t722;
    *(uint8_t*)0xd7ffbe321590b5d0 = t722;

    // 0xd7ffbe321590b5f8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t723;
    *(uint8_t*)0xd7ffbe321590b5d0 = t723;

    // 0xd7ffbe321590b5fa: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t724;
    *(uint8_t*)0xd7ffbe321590b5d0 = t724;

    // 0xd7ffbe321590b5fc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t725;
    *(uint8_t*)0xd7ffbe321590b5d0 = t725;

    // 0xd7ffbe321590b5fe: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t726;
    *(uint8_t*)0xd7ffbe321590b5d0 = t726;

    // 0xd7ffbe321590b600: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t727;
    *(uint8_t*)0xd7ffbe321590b5d0 = t727;

    // 0xd7ffbe321590b602: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t728;
    *(uint8_t*)0xd7ffbe321590b5d0 = t728;

    // 0xd7ffbe321590b604: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t729;
    *(uint8_t*)0xd7ffbe321590b5d0 = t729;

    // 0xd7ffbe321590b606: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t730;
    *(uint8_t*)0xd7ffbe321590b5d0 = t730;

    // 0xd7ffbe321590b608: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t731;
    *(uint8_t*)0xd7ffbe321590b5d0 = t731;

    // 0xd7ffbe321590b60a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t732;
    *(uint8_t*)0xd7ffbe321590b5d0 = t732;

    // 0xd7ffbe321590b60c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t733;
    *(uint8_t*)0xd7ffbe321590b5d0 = t733;

    // 0xd7ffbe321590b60e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t734;
    *(uint8_t*)0xd7ffbe321590b5d0 = t734;

    // 0xd7ffbe321590b610: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t735;
    *(uint8_t*)0xd7ffbe321590b5d0 = t735;

    // 0xd7ffbe321590b612: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t736;
    *(uint8_t*)0xd7ffbe321590b5d0 = t736;

    // 0xd7ffbe321590b614: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t737;
    *(uint8_t*)0xd7ffbe321590b5d0 = t737;

    // 0xd7ffbe321590b616: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t738;
    *(uint8_t*)0xd7ffbe321590b5d0 = t738;

    // 0xd7ffbe321590b618: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t739;
    *(uint8_t*)0xd7ffbe321590b5d0 = t739;

    // 0xd7ffbe321590b61a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t740;
    *(uint8_t*)0xd7ffbe321590b5d0 = t740;

    // 0xd7ffbe321590b61c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t741;
    *(uint8_t*)0xd7ffbe321590b5d0 = t741;

    // 0xd7ffbe321590b61e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t742;
    *(uint8_t*)0xd7ffbe321590b5d0 = t742;

    // 0xd7ffbe321590b620: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t743;
    *(uint8_t*)0xd7ffbe321590b5d0 = t743;
```
