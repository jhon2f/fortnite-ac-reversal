# Devirtualized pseudocode — chain driver_140477155

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477155` |
| seed | `0x45b4d3103982c3f0` |
| insns_emulated | `4000` |
| expected_insns | `1650` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xedd13aa91561e26c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1582 |
| raw mem_writes | 6007 |
| stmts after lifting | 3167 |
| constant-only writes before fold | 1614 |
| constant-only writes after fold  | 1614 |
| byte-stores coalesced | 232 |
| stmts killed by DCE | 960 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x64c37411beecf39b
   rdx = 0x0
   r12 = 0x3000000002
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xedd13aa91561e26e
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
  t139 = (v7848 - v7644)
  t140 = (v7864 + v7856)
  t141 = (v6480 + v2803)
  t142 = (v7874 + v7110)
  t143 = (v7882 + v7413)
  t144 = (v7890 + v7644)
  t145 = (v7898 + v7910)
  t146 = (v7943 & v7939)
  t147 = (v7945 + v7945)
  t148 = (v7939 + v7941)
  t149 = (v7960 - v7952)
  t150 = (v7980 & v7978)
  t151 = (v7968 & v7978)
  t152 = (v7996 >> 0x2a)
  t153 = (v7941 >> 0x29)
  t154 = zext<?>(v8012)
  t155 = (v7970 & v7978)
  t156 = concat(0x0, (((~(v8036) & ~(v8040)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v8044)
  t158 = zext<?>(v8060)
  t159 = zext<?>(v8069)
  t160 = zext<?>(v8078)
  t161 = (v8079 << 0x2a)
  t162 = (v8087 | v8020)
  t163 = (v8103 - v8094)
  t164 = (v8101 * v8119)
  t165 = (v8121 - v8125)
  t166 = (v8133 * v4489)
  t167 = (v8105 - v8147)
  t168 = (v8165 - v8125)
  t169 = (v8167 - v8141)
  t170 = (v8119 * v8163)
  t171 = (v8183 - v8125)
  t172 = (v8219 - v8145)
  t173 = -(v8125)
  t174 = (v8237 - v8145)
  t175 = (v8279 - v8145)
  t176 = (v8227 + v8125)
  t177 = (v8229 - v8303)
  t178 = (v8245 - v8303)
  t179 = (v8287 - v8303)
  t180 = (v8155 - v8303)
  t181 = (v8295 + v8303)
  t182 = (v8359 - v8392)
  t183 = (v8367 - v8392)
  t184 = (v8375 + v8392)
  t185 = (v8417 - v8435)
  t186 = (v8425 + v8435)
  t187 = (v8508 - v8510)
  t188 = (v8500 ^ v3019)
  t189 = (v8524 - v8510)
  t190 = (v8542 - v8520)
  t191 = (v8558 + v8520)
  t192 = (v8510 + v8562)
  t193 = -(v8562)
  t194 = (v8661 & v8663)
  t195 = (v8617 + v8187)
  t196 = (v8707 & v8663)
  t197 = (v8705 >> 0x28)
  t198 = zext<?>(v8772)
  t199 = zext<?>(v8806)
  t200 = (v8831 << 0x28)
  t201 = (v8833 | v8715)
  t202 = (v8840 >> 0x9)
  t203 = (v8738 - v8847)
  t204 = (v8715 >> 0x9)
  t205 = (v8823 << 0x1f)
  t206 = (v9138 | v9131)
  t207 = (v9154 | v9152)
  t208 = (v9163 - v9156)
  t209 = (v9220 - v9124)
  t210 = (v9165 + v9145)
  t211 = (v9145 + v9152)
  t212 = (v9263 & v9271)
  t213 = concat(0x0, ((v9289 == 1) ? 0x1 : 0x0))
  t214 = (v9244 & v9271)
  t215 = (v9297 & v9271)
  t216 = zext<?>(v9321)
  t217 = zext<?>(v9338)
  t218 = (v9339 << 0x28)
  t219 = (v9306 - v9236)
  t220 = (v9371 + v9364)
  t221 = (v9236 + v9399)
  t222 = (v9389 - v9399)
  t223 = (v9456 ^ v9452)
  t224 = (v9458 * v9452)
  t225 = (v9469 >> 0x3c)
  t226 = (v9478 >> 0x20)
  t227 = (v9480 >> (zext<64>(extract<7:0>(v9471)) & 0x3f))
  t228 = (v9487 ^ v9465)
  t229 = (v9504 * v9452)
  t230 = (v9515 - v9454)
  t231 = (v9529 | v9531)
  t232 = (v9533 | v9397)
  t233 = (v9556 | v8385)
  t234 = (v9519 * v9563)
  t235 = (v9581 + v9517)
  t236 = (v9517 ^ v9604)
  t237 = (v9606 * v9604)
  t238 = (v9617 >> 0x3c)
  t239 = (v9626 >> 0x20)
  t240 = (v9628 >> (zext<64>(extract<7:0>(v9619)) & 0x3f))
  t241 = (v9635 ^ v9613)
  t242 = (v9642 * v9604)
  t243 = (v9649 ^ v9511)
  t244 = (v9660 ^ v9653)
  t245 = (v9669 + v9662)
  t246 = (v9683 & v9685)
  t247 = (v9671 + v9446)
  t248 = (v9694 & v9685)
  t249 = (v9671 >> 0x2a)
  t250 = zext<?>(v9740)
  t251 = (v9741 << 0x2a)
  t252 = (v9749 | v9696)
  t253 = (v9765 * v9756)
  t254 = (v9767 - v9705)
  t255 = (v9779 * v9527)
  t256 = (v9799 - v9791)
  t257 = (v9791 + v9705)
  t258 = -(v9813)
  t259 = (v9811 + v9825)
  t260 = (v9803 - v9825)
  t261 = (v9815 - v9825)
  t262 = (v9895 + v9857)
  t263 = (v9922 & v9934)
  t264 = (v9911 >> 0x2a)
  t265 = zext<?>(v9970)
  t266 = zext<?>(v9986)
  t267 = zext<?>(v10010)
  t268 = (v10011 << 0x2a)
  t269 = -(v10087)
  t270 = (v10105 - v10087)
  t271 = (v10097 - v10115)
  t272 = (v10127 + v10115)
  t273 = (v10087 + v10131)
  t274 = -(v10131)
  t275 = (v10178 ^ v9653)
  t276 = (v10187 + v10180)
  t277 = (v10197 & v9934)
  t278 = (v10206 + v10189)
  t279 = (v10208 & v9934)
  t280 = (v10189 >> 0x2a)
  t281 = zext<?>(v10280)
  t282 = (v10281 << 0x2a)
  t283 = (v10289 | v10223)
  t284 = (v10296 * v10303)
  t285 = (v10305 - v10317)
  t286 = (v10319 + v10257)
  t287 = (v10327 * v4489)
  t288 = (v10317 + v10335)
  t289 = (v10311 - v10339)
  t290 = (v10341 + v10257)
  t291 = (v10257 - v10357)
  t292 = (v10369 - v10229)
  t293 = (v10394 + v10371)
  t294 = (v10313 + v10361)
  t295 = (v10410 - v10339)
  t296 = (v10430 - v10335)
  t297 = (v10458 - v10317)
  t298 = (v10460 + v4047)
  t299 = (v10361 + v10238)
  t300 = (v10468 - v10335)
  t301 = (v10484 - v10335)
  t302 = (v10357 + v10339)
  t303 = (v10516 - v10454)
  t304 = (v10524 - v10454)
  t305 = (v10532 + v10454)
  t306 = (v10548 - v10566)
  t307 = (v10556 + v10566)
  t308 = (v10586 + v10578)
  t309 = (v10617 - v10026)
  t310 = (v10610 - v10026)
  t311 = (v10649 + v10641)
  t312 = (v10659 + v10669)
  t313 = (v10661 - v10669)
  t314 = (v10705 - v10707)
  t315 = (v10729 - v10731)
  t316 = (v10733 * v9563)
  t317 = (v10741 + v10731)
  t318 = concat(extract<63:8>(v10703), 0x1)
  t319 = concat(extract<63:8>(v10703), 0x0)
  t320 = (v10988 + v6394)
  t321 = (v10996 * v11014)
  t322 = (v10986 - v11016)
  t323 = (v11006 + v11042)
  t324 = (v11072 + v7796)
  t325 = (v11088 - v11064)
  t326 = (v11112 + v11104)
  t327 = (v11130 + v11122)
  t328 = (v11216 * v11014)
  t329 = -(v11218)
  t330 = (v11230 + v11222)
  t331 = (v11222 - v11240)
  t332 = (v11214 + v11244)
  t333 = (v11272 + v11264)
  t334 = (v11264 - v11282)
  t335 = (v11286 + v11292)
  t336 = (v11320 + v11312)
  t337 = (v11312 - v11330)
  t338 = (v11334 + v11342)
  t339 = (v11344 + 0x6c2fb)
  t340 = (v11364 + v11218)
  t341 = (v11372 + v11240)
  t342 = (v11388 + v11282)
  t343 = (v11404 + v11330)
  t344 = (v11428 + v11420)
  t345 = (v11430 + v10790)
  t346 = (v11612 * v11610)
  t347 = (v11618 >> 0x20)
  t348 = (v11627 >> 0x3c)
  t349 = (v11620 >> (zext<64>(extract<7:0>(v11629)) & 0x3f))
  t350 = (v11636 ^ v11614)
  t351 = (v11645 * v11610)
  t352 = (v11652 ^ v11606)
  t353 = (v11608 << 0x30)
  t354 = (v11663 | v11502)
  t355 = (v11677 * v11656)
  t356 = -(v11679)
  t357 = (v11695 * v11656)
  t358 = (v11701 ^ v11606)
  t359 = (v11703 ^ v11697)
  t360 = (v11717 * v11656)
  t361 = (v11723 - v11719)
  t362 = extract<63:56>(v2048)
  t363 = extract<55:48>(v2048)
  t364 = extract<47:40>(v2048)
  t365 = extract<39:32>(v2048)
  t366 = extract<31:24>(v2048)
  t367 = extract<23:16>(v2048)
  t368 = extract<15:8>(v2048)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2054)
  t377 = extract<55:48>(v2054)
  t378 = extract<47:40>(v2054)
  t379 = extract<39:32>(v2054)
  t380 = extract<31:24>(v2054)
  t381 = extract<23:16>(v2054)
  t382 = extract<15:8>(v2054)
  t383 = extract<63:56>(v2058)
  t384 = extract<55:48>(v2058)
  t385 = extract<47:40>(v2058)
  t386 = extract<39:32>(v2058)
  t387 = extract<31:24>(v2058)
  t388 = extract<23:16>(v2058)
  t389 = extract<15:8>(v2058)
  t390 = extract<63:56>(v2056)
  t391 = extract<55:48>(v2056)
  t392 = extract<47:40>(v2056)
  t393 = extract<39:32>(v2056)
  t394 = extract<31:24>(v2056)
  t395 = extract<23:16>(v2056)
  t396 = extract<15:8>(v2056)
  t397 = extract<63:56>(v2051)
  t398 = extract<55:48>(v2051)
  t399 = extract<47:40>(v2051)
  t400 = extract<39:32>(v2051)
  t401 = extract<31:24>(v2051)
  t402 = extract<23:16>(v2051)
  t403 = extract<15:8>(v2051)
  t404 = extract<63:56>(v2053)
  t405 = extract<55:48>(v2053)
  t406 = extract<47:40>(v2053)
  t407 = extract<39:32>(v2053)
  t408 = extract<31:24>(v2053)
  t409 = extract<23:16>(v2053)
  t410 = extract<15:8>(v2053)
  t411 = extract<63:56>(v2055)
  t412 = extract<55:48>(v2055)
  t413 = extract<47:40>(v2055)
  t414 = extract<39:32>(v2055)
  t415 = extract<31:24>(v2055)
  t416 = extract<23:16>(v2055)
  t417 = extract<15:8>(v2055)
  t418 = extract<63:56>(v2057)
  t419 = extract<55:48>(v2057)
  t420 = extract<47:40>(v2057)
  t421 = extract<39:32>(v2057)
  t422 = extract<31:24>(v2057)
  t423 = extract<23:16>(v2057)
  t424 = extract<15:8>(v2057)
  t425 = extract<63:56>(v2403)
  t426 = extract<55:48>(v2403)
  t427 = extract<47:40>(v2403)
  t428 = extract<39:32>(v2403)
  t429 = extract<31:24>(v2403)
  t430 = extract<23:16>(v2403)
  t431 = extract<15:8>(v2403)
  t432 = extract<63:56>(v2059)
  t433 = extract<55:48>(v2059)
  t434 = extract<47:40>(v2059)
  t435 = extract<39:32>(v2059)
  t436 = extract<31:24>(v2059)
  t437 = extract<23:16>(v2059)
  t438 = extract<15:8>(v2059)
  t439 = extract<63:56>(v2049)
  t440 = extract<55:48>(v2049)
  t441 = extract<47:40>(v2049)
  t442 = extract<39:32>(v2049)
  t443 = extract<31:24>(v2049)
  t444 = extract<23:16>(v2049)
  t445 = extract<15:8>(v2049)
  t446 = extract<63:56>(v2816)
  t447 = extract<55:48>(v2816)
  t448 = extract<47:40>(v2816)
  t449 = extract<39:32>(v2816)
  t450 = extract<31:24>(v2816)
  t451 = extract<23:16>(v2816)
  t452 = extract<15:8>(v2816)
  t453 = extract<63:56>(v2829)
  t454 = extract<55:48>(v2829)
  t455 = extract<47:40>(v2829)
  t456 = extract<39:32>(v2829)
  t457 = extract<31:24>(v2829)
  t458 = extract<23:16>(v2829)
  t459 = extract<15:8>(v2829)
  t460 = extract<63:56>(v2919)
  t461 = extract<55:48>(v2919)
  t462 = extract<47:40>(v2919)
  t463 = extract<39:32>(v2919)
  t464 = extract<31:24>(v2919)
  t465 = extract<23:16>(v2919)
  t466 = extract<15:8>(v2919)
  t467 = extract<63:56>(v2978)
  t468 = extract<55:48>(v2978)
  t469 = extract<47:40>(v2978)
  t470 = extract<39:32>(v2978)
  t471 = extract<31:24>(v2978)
  t472 = extract<23:16>(v2978)
  t473 = extract<15:8>(v2978)
  t474 = extract<63:56>(v3004)
  t475 = extract<55:48>(v3004)
  t476 = extract<47:40>(v3004)
  t477 = extract<39:32>(v3004)
  t478 = extract<31:24>(v3004)
  t479 = extract<23:16>(v3004)
  t480 = extract<15:8>(v3004)
  t481 = extract<63:56>(v3019)
  t482 = extract<55:48>(v3019)
  t483 = extract<47:40>(v3019)
  t484 = extract<39:32>(v3019)
  t485 = extract<31:24>(v3019)
  t486 = extract<23:16>(v3019)
  t487 = extract<15:8>(v3019)
  t488 = extract<63:56>(v3032)
  t489 = extract<55:48>(v3032)
  t490 = extract<47:40>(v3032)
  t491 = extract<39:32>(v3032)
  t492 = extract<31:24>(v3032)
  t493 = extract<23:16>(v3032)
  t494 = extract<15:8>(v3032)
  t495 = extract<63:56>(v2963)
  t496 = extract<55:48>(v2963)
  t497 = extract<47:40>(v2963)
  t498 = extract<39:32>(v2963)
  t499 = extract<31:24>(v2963)
  t500 = extract<23:16>(v2963)
  t501 = extract<15:8>(v2963)
  t502 = extract<63:56>(v3017)
  t503 = extract<55:48>(v3017)
  t504 = extract<47:40>(v3017)
  t505 = extract<39:32>(v3017)
  t506 = extract<31:24>(v3017)
  t507 = extract<23:16>(v3017)
  t508 = extract<15:8>(v3017)
  t509 = (v3656 - 0x8)
  t510 = (extract<31:0>(v3645) + zext<?>(v3665))
  t511 = extract<63:56>(v4252)
  t512 = extract<55:48>(v4252)
  t513 = extract<47:40>(v4252)
  t514 = extract<39:32>(v4252)
  t515 = extract<31:24>(v4252)
  t516 = extract<23:16>(v4252)
  t517 = extract<15:8>(v4252)
  t518 = (v4441 - v4448)
  t519 = (extract<31:0>(v4486) & extract<31:0>(v4388))
  t520 = extract<63:56>(v4489)
  t521 = extract<55:48>(v4489)
  t522 = extract<47:40>(v4489)
  t523 = extract<39:32>(v4489)
  t524 = extract<31:24>(v4488)
  t525 = extract<23:16>(v4488)
  t526 = extract<15:8>(v4488)
  t527 = extract<63:56>(v5141)
  t528 = extract<55:48>(v5141)
  t529 = extract<47:40>(v5141)
  t530 = extract<39:32>(v5141)
  t531 = extract<31:24>(v5141)
  t532 = extract<23:16>(v5141)
  t533 = extract<15:8>(v5141)
  t534 = extract<63:56>(v5246)
  t535 = extract<55:48>(v5246)
  t536 = extract<47:40>(v5246)
  t537 = extract<39:32>(v5246)
  t538 = extract<31:24>(v5246)
  t539 = extract<23:16>(v5246)
  t540 = extract<15:8>(v5246)
  t541 = extract<63:56>(v6394)
  t542 = extract<55:48>(v6394)
  t543 = extract<47:40>(v6394)
  t544 = extract<39:32>(v6394)
  t545 = extract<31:24>(v6394)
  t546 = extract<23:16>(v6394)
  t547 = extract<15:8>(v6394)
  t548 = extract<63:56>(v7110)
  t549 = extract<55:48>(v7110)
  t550 = extract<47:40>(v7110)
  t551 = extract<39:32>(v7110)
  t552 = extract<31:24>(v7110)
  t553 = extract<23:16>(v7110)
  t554 = extract<15:8>(v7110)
  t555 = extract<63:56>(v6866)
  t556 = extract<55:48>(v6866)
  t557 = extract<47:40>(v6866)
  t558 = extract<39:32>(v6866)
  t559 = extract<31:24>(v6866)
  t560 = extract<23:16>(v6866)
  t561 = extract<15:8>(v6866)
  t562 = extract<63:56>(v7920)
  t563 = extract<55:48>(v7920)
  t564 = extract<47:40>(v7920)
  t565 = extract<39:32>(v7920)
  t566 = extract<31:24>(v7920)
  t567 = extract<23:16>(v7920)
  t568 = extract<15:8>(v7920)
  t569 = (extract<31:0>(v8005) & 0x1e36b4)
  t570 = (v8020 - v7989)
  t571 = (extract<31:0>(v8042) | v8012)
  t572 = (v7989 - v7982)
  t573 = (extract<31:0>(v7998) + zext<?>(v8054))
  t574 = (v8060 - v8044)
  t575 = (v8069 + 0x2f1b5a)
  t576 = extract<63:56>(v8470)
  t577 = extract<55:48>(v8470)
  t578 = extract<47:40>(v8470)
  t579 = extract<39:32>(v8470)
  t580 = extract<31:24>(v8470)
  t581 = extract<23:16>(v8470)
  t582 = extract<15:8>(v8470)
  t583 = extract<63:56>(v8524)
  t584 = extract<55:48>(v8524)
  t585 = extract<47:40>(v8524)
  t586 = extract<39:32>(v8524)
  t587 = extract<31:24>(v8524)
  t588 = extract<23:16>(v8524)
  t589 = extract<15:8>(v8524)
  t590 = extract<63:56>(v8590)
  t591 = extract<55:48>(v8590)
  t592 = extract<47:40>(v8590)
  t593 = extract<39:32>(v8590)
  t594 = extract<31:24>(v8590)
  t595 = extract<23:16>(v8590)
  t596 = extract<15:8>(v8590)
  t597 = (0x60 + extract<31:0>(v8729))
  t598 = (v8715 - v8665)
  t599 = (v8772 + zext<?>(v8800))
  t600 = extract<63:56>(v8924)
  t601 = extract<55:48>(v8924)
  t602 = extract<47:40>(v8924)
  t603 = extract<39:32>(v8924)
  t604 = extract<31:24>(v8924)
  t605 = extract<23:16>(v8924)
  t606 = extract<15:8>(v8924)
  t607 = (v9273 - v9152)
  t608 = (v9306 - v9299)
  t609 = (extract<31:0>(v9295) + zext<?>(v9315))
  t610 = (v9273 - v9299)
  t611 = (v9321 - zext<?>(v9332))
  t612 = extract<63:56>(v9425)
  t613 = extract<55:48>(v9425)
  t614 = extract<47:40>(v9425)
  t615 = extract<39:32>(v9425)
  t616 = extract<31:24>(v9425)
  t617 = extract<23:16>(v9425)
  t618 = extract<15:8>(v9425)
  t619 = extract<63:56>(v9563)
  t620 = extract<55:48>(v9563)
  t621 = extract<47:40>(v9563)
  t622 = extract<39:32>(v9563)
  t623 = extract<31:24>(v9563)
  t624 = extract<23:16>(v9563)
  t625 = extract<15:8>(v9563)
  t626 = extract<63:56>(v9585)
  t627 = extract<55:48>(v9585)
  t628 = extract<47:40>(v9585)
  t629 = extract<39:32>(v9585)
  t630 = extract<31:24>(v9585)
  t631 = extract<23:16>(v9585)
  t632 = extract<15:8>(v9585)
  t633 = (v9696 - v9687)
  t634 = ((extract<31:0>(v9725) + 0x1f) + zext<?>(v9734))
  t635 = extract<31:0>(v9950)
  t636 = (extract<31:0>(v9950) + zext<?>(v9980))
  t637 = (v9986 - (v9970 + zext<?>(v10004)))
  t638 = extract<63:56>(v10159)
  t639 = extract<55:48>(v10159)
  t640 = extract<47:40>(v10159)
  t641 = extract<39:32>(v10159)
  t642 = extract<31:24>(v10159)
  t643 = extract<23:16>(v10159)
  t644 = extract<15:8>(v10159)
  t645 = (v10223 - v10199)
  t646 = ((extract<31:0>(v10265) + 0x1f) + zext<?>(v10274))
  t647 = extract<63:56>(v10790)
  t648 = extract<55:48>(v10790)
  t649 = extract<47:40>(v10790)
  t650 = extract<39:32>(v10790)
  t651 = extract<31:24>(v10790)
  t652 = extract<23:16>(v10790)
  t653 = extract<15:8>(v10790)
  t654 = extract<63:56>(v10803)
  t655 = extract<55:48>(v10803)
  t656 = extract<47:40>(v10803)
  t657 = extract<39:32>(v10803)
  t658 = extract<31:24>(v10803)
  t659 = extract<23:16>(v10803)
  t660 = extract<15:8>(v10803)
  t661 = extract<63:56>(v10816)
  t662 = extract<55:48>(v10816)
  t663 = extract<47:40>(v10816)
  t664 = extract<39:32>(v10816)
  t665 = extract<31:24>(v10816)
  t666 = extract<23:16>(v10816)
  t667 = extract<15:8>(v10816)
  t668 = extract<63:56>(v10829)
  t669 = extract<55:48>(v10829)
  t670 = extract<47:40>(v10829)
  t671 = extract<39:32>(v10829)
  t672 = extract<31:24>(v10829)
  t673 = extract<23:16>(v10829)
  t674 = extract<15:8>(v10829)
  t675 = extract<63:56>(v10842)
  t676 = extract<55:48>(v10842)
  t677 = extract<47:40>(v10842)
  t678 = extract<39:32>(v10842)
  t679 = extract<31:24>(v10842)
  t680 = extract<23:16>(v10842)
  t681 = extract<15:8>(v10842)
  t682 = extract<63:56>(v10855)
  t683 = extract<55:48>(v10855)
  t684 = extract<47:40>(v10855)
  t685 = extract<39:32>(v10855)
  t686 = extract<31:24>(v10855)
  t687 = extract<23:16>(v10855)
  t688 = extract<15:8>(v10855)
  t689 = extract<63:56>(v9899)
  t690 = extract<55:48>(v9899)
  t691 = extract<47:40>(v9899)
  t692 = extract<39:32>(v9899)
  t693 = extract<31:24>(v9899)
  t694 = extract<23:16>(v9899)
  t695 = extract<15:8>(v9899)
  t696 = extract<63:56>(v10879)
  t697 = extract<55:48>(v10879)
  t698 = extract<47:40>(v10879)
  t699 = extract<39:32>(v10879)
  t700 = extract<31:24>(v10879)
  t701 = extract<23:16>(v10879)
  t702 = extract<15:8>(v10879)
  t703 = extract<63:56>(v10600)
  t704 = extract<55:48>(v10600)
  t705 = extract<47:40>(v10600)
  t706 = extract<39:32>(v10600)
  t707 = extract<31:24>(v10600)
  t708 = extract<23:16>(v10600)
  t709 = extract<15:8>(v10600)
  t710 = extract<63:56>(v10703)
  t711 = extract<55:48>(v10703)
  t712 = extract<47:40>(v10703)
  t713 = extract<39:32>(v10703)
  t714 = extract<31:24>(v10703)
  t715 = extract<23:16>(v10703)
  t716 = extract<15:8>(v10703)
  t717 = extract<63:56>(v10721)
  t718 = extract<55:48>(v10721)
  t719 = extract<47:40>(v10721)
  t720 = extract<39:32>(v10721)
  t721 = extract<31:24>(v10721)
  t722 = extract<23:16>(v10721)
  t723 = extract<15:8>(v10721)
  t724 = extract<63:56>(v10763)
  t725 = extract<55:48>(v10763)
  t726 = extract<47:40>(v10763)
  t727 = extract<39:32>(v10763)
  t728 = extract<31:24>(v10763)
  t729 = extract<23:16>(v10763)
  t730 = extract<15:8>(v10763)
  t731 = extract<63:56>(v11144)
  t732 = extract<55:48>(v11144)
  t733 = extract<47:40>(v11144)
  t734 = extract<39:32>(v11144)
  t735 = extract<31:24>(v11144)
  t736 = extract<23:16>(v11144)
  t737 = extract<15:8>(v11144)
  t738 = extract<63:56>(v11484)
  t739 = extract<55:48>(v11484)
  t740 = extract<47:40>(v11484)
  t741 = extract<39:32>(v11484)
  t742 = extract<31:24>(v11484)
  t743 = extract<23:16>(v11484)
  t744 = extract<15:8>(v11484)
  t745 = extract<63:56>(v11492)
  t746 = extract<55:48>(v11492)
  t747 = extract<47:40>(v11492)
  t748 = extract<39:32>(v11492)
  t749 = extract<31:24>(v11492)
  t750 = extract<23:16>(v11492)
  t751 = extract<15:8>(v11492)
  t752 = extract<63:56>(v11524)
  t753 = extract<55:48>(v11524)
  t754 = extract<47:40>(v11524)
  t755 = extract<39:32>(v11524)
  t756 = extract<31:24>(v11524)
  t757 = extract<23:16>(v11524)
  t758 = extract<15:8>(v11524)
  t759 = extract<63:56>(v11522)
  t760 = extract<55:48>(v11522)
  t761 = extract<47:40>(v11522)
  t762 = extract<39:32>(v11522)
  t763 = extract<31:24>(v11522)
  t764 = extract<23:16>(v11522)
  t765 = extract<15:8>(v11522)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141569b57: mov rax, qword ptr [r12]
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

    // 0x1421880f5: imul rsi, rdx
    rsi = v3579;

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

    // 0x14218816b: sub r8, rdx
    r8 = t9;

    // 0x14218816e: lea rax, [rdx + r10]
    rax = t10;

    // 0x142188172: imul r8, r15
    r8 = v3729;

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

    // 0x1421881d3: imul r12, r15
    r12 = v3833;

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

    // 0x14218836a: imul rdx, r15
    rdx = v4144;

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

    // 0x142188462: imul rdx, r15
    rdx = v4651;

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

    // 0x142188648: imul rsi, rbx
    rsi = v5125;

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

    // 0x14218883a: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5909;

    // 0x142188849: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4682;

    // 0x142188850: xor rsi, rax
    rsi = v5949;

    // 0x142188857: mov rcx, rsi
    rcx = v5960;

    // 0x14218885e: mov rdi, rsi
    rdi = v5960;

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

    // 0x142188de8: imul rbx, rsi
    rbx = v7467;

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
    rcx = t139;

    // 0x142188e9d: add rax, rcx
    rax = t140;

    // 0x142188ea0: add r13, qword ptr [rbp - 0x120]
    r13 = t141;

    // 0x142188ea7: add r13, qword ptr [rbp - 0xa0]
    r13 = t142;

    // 0x142188eae: add r13, r8
    r13 = t143;

    // 0x142188eb1: add r13, rbx
    r13 = t144;

    // 0x142188ec2: add r13, rcx
    r13 = t145;

    // 0x142188ec5: add r13, rax
    r13 = v7912;

    // 0x142188ed9: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3032;

    // 0x142188ee0: mov rax, rdi
    rax = v7941;

    // 0x142188ee3: and rax, rcx
    rax = t146;

    // 0x142188ee6: add rax, rax
    rax = t147;

    // 0x142188ee9: add rcx, rdi
    rcx = t148;

    // 0x142188eec: mov rdx, rcx
    rdx = v7960;

    // 0x142188eef: sub rcx, rax
    rcx = t149;

    // 0x142188efc: mov rsi, rdi
    rsi = v7941;

    // 0x142188eff: and rsi, r8
    rsi = t150;

    // 0x142188f02: and rdx, r8
    rdx = t151;

    // 0x142188f05: mov rax, rdi
    rax = v7941;

    // 0x142188f08: shr rax, 0x2a
    rax = t152;

    // 0x142188f0c: shr rdi, 0x29
    rdi = t153;

    // 0x142188f10: and edi, 0x1e36b4
    rdi = t154;

    // 0x142188f16: and rcx, r8
    rcx = t155;

    // 0x142188f1e: seta bl
    rbx = t156;

    // 0x142188f21: or ebx, edi
    rbx = t157;

    // 0x142188f26: adc eax, 0
    rax = t158;

    // 0x142188f29: sub eax, ebx
    rax = t159;

    // 0x142188f2b: add eax, 0x2f1b5a
    rax = t160;

    // 0x142188f30: shl rax, 0x2a
    rax = t161;

    // 0x142188f34: or rax, rcx
    rax = t162;

    // 0x142188f37: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2816;

    // 0x142188f3b: mov rdx, rdi
    rdx = v8101;

    // 0x142188f3e: sub rdx, rax
    rdx = t163;

    // 0x142188f41: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6323;

    // 0x142188f53: imul rdi, rsi
    rdi = t164;

    // 0x142188f57: add rax, rcx
    rax = v8094;

    // 0x142188f5a: sub rdi, rax
    rdi = t165;

    // 0x142188f5d: imul rdi, qword ptr [rbp - 0x50]
    rdi = t166;

    // 0x142188f62: mov r11, rdi
    r11 = v8141;

    // 0x142188f65: add rcx, rdi
    rcx = v8141;

    // 0x142188f68: sub rdx, rcx
    rdx = t167;

    // 0x142188f6b: mov r14, qword ptr [rbp - 0x88]
    r14 = v2919;

    // 0x142188f72: mov r8, r14
    r8 = v8163;

    // 0x142188f75: sub r8, rax
    r8 = t168;

    // 0x142188f78: sub r8, rdi
    r8 = t169;

    // 0x142188f7b: imul rsi, r14
    rsi = t170;

    // 0x142188f7f: mov r13, r14
    r13 = v8163;

    // 0x142188f82: mov r14, qword ptr [rbp - 0x78]
    r14 = v3536;

    // 0x142188f8f: mov r10, qword ptr [rbp - 0x80]
    r10 = v4471;

    // 0x142188f93: mov rdi, r10
    rdi = v8208;

    // 0x142188f99: sub rsi, rax
    rsi = t171;

    // 0x142188f9c: mov rbx, r11
    rbx = v8145;

    // 0x142188f9f: sub rsi, r11
    rsi = t172;

    // 0x142188fa2: sub rdi, rax
    rdi = t173;

    // 0x142188fa5: sub rdi, r11
    rdi = t174;

    // 0x142188fb1: mov r9, r10
    r9 = v8208;

    // 0x142188fb7: sub r9, rax
    r9 = t173;

    // 0x142188fba: sub r9, r11
    r9 = t175;

    // 0x142188fbd: add rbx, rax
    rbx = t176;

    // 0x142188fc0: imul r8, qword ptr [rbp - 0x28]
    r8 = v8175;

    // 0x142188fc5: sub rsi, r8
    rsi = t177;

    // 0x142188fc8: sub rdi, r8
    rdi = t178;

    // 0x142188fcb: sub r9, r8
    r9 = t179;

    // 0x142188fce: sub rdx, r8
    rdx = t180;

    // 0x142188fd1: add rbx, r8
    rbx = t181;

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
    r9 = t182;

    // 0x142188ffb: sub rdx, rdi
    rdx = t183;

    // 0x142188ffe: add rbx, rdi
    rbx = t184;

    // 0x142189001: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7631;

    // 0x142189005: imul r9, rsi
    r9 = v8409;

    // 0x142189009: sub rdx, r9
    rdx = t185;

    // 0x14218900c: add rbx, r9
    rbx = t186;

    // 0x142189017: add rbx, rdx
    rbx = v8447;

    // 0x14218903b: mov rax, qword ptr [rbp - 0x110]
    rax = v3017;

    // 0x142189042: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2829;

    // 0x142189049: sub rax, rcx
    rax = t187;

    // 0x14218904c: imul rax, r8
    rax = v8512;

    // 0x142189050: xor rdx, qword ptr [rbp - 0x118]
    rdx = t188;

    // 0x14218905e: sub rdx, rcx
    rdx = t189;

    // 0x142189061: sub rdx, rax
    rdx = t190;

    // 0x142189064: imul rdx, rsi
    rdx = v8550;

    // 0x142189068: add rdx, rax
    rdx = t191;

    // 0x14218906b: add rcx, rdx
    rcx = t192;

    // 0x14218906e: neg rdx
    rdx = t193;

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

    // 0x142189093: lea rdx, [rax + r12]
    rdx = v8615;

    // 0x142189097: mov r9, rax
    r9 = v8609;

    // 0x14218909e: mov r10, r12
    r10 = v8615;

    // 0x1421890b1: mov r11, r13
    r11 = v8187;

    // 0x1421890be: and r11, rax
    r11 = t194;

    // 0x1421890c7: add rdi, rdi
    rdi = v8679;

    // 0x1421890ca: mov rbx, rdx
    rbx = v8617;

    // 0x1421890d0: lea rsi, [rdx + r13]
    rsi = t195;

    // 0x1421890d4: mov r15, r13
    r15 = v8187;

    // 0x1421890d7: sub rsi, rdi
    rsi = v8703;

    // 0x1421890da: and rsi, rax
    rsi = t196;

    // 0x1421890e1: shr r15, 0x28
    r15 = t197;

    // 0x1421890e5: mov rax, r12
    rax = v8615;

    // 0x1421890e8: mov r13, r12
    r13 = v8615;

    // 0x1421890f9: sub rdx, rdi
    rdx = v8617;

    // 0x1421890fc: add eax, r15d
    rax = t198;

    // 0x1421890ff: add eax, r9d
    rax = t198;

    // 0x142189112: adc eax, r12d
    rax = t199;

    // 0x142189118: sbb eax, r10d
    rax = t199;

    // 0x14218911b: mov rdx, rax
    rdx = v8823;

    // 0x14218911e: shl rdx, 0x28
    rdx = t200;

    // 0x142189122: or rdx, rsi
    rdx = t201;

    // 0x142189125: shr rdx, cl
    rdx = t202;

    // 0x142189128: sub r13, rdx
    r13 = t203;

    // 0x142189148: mov r14, qword ptr [rbp - 0x60]
    r14 = v7745;

    // 0x14218914c: or r8, r14
    r8 = v8900;

    // 0x14218915a: add r13, rdx
    r13 = v8847;

    // 0x14218916e: mov r10, qword ptr [rbp - 0x68]
    r10 = v3743;

    // 0x142189172: mov rdi, r10
    rdi = v8945;

    // 0x142189178: add rdi, rdi
    rdi = v8949;

    // 0x14218917b: mov r11, r10
    r11 = v8945;

    // 0x14218917e: sub r11, rdi
    r11 = v8964;

    // 0x142189181: mov r8, r10
    r8 = v8945;

    // 0x142189188: mov rdi, r10
    rdi = v8945;

    // 0x1421891a2: add r9, r11
    r9 = v9007;

    // 0x1421891b2: add r10, rdx
    r10 = v8943;

    // 0x1421891bf: add r11, rdx
    r11 = v8943;

    // 0x1421891e6: shr rsi, 9
    rsi = t204;

    // 0x1421891ea: shl rax, 0x1f
    rax = t205;

    // 0x1421891ee: or rax, rsi
    rax = t206;

    // 0x1421891fb: mov r9, rax
    r9 = v9145;

    // 0x1421891fe: or r9, rsi
    r9 = t207;

    // 0x142189201: mov rdx, rsi
    rdx = v9152;

    // 0x142189204: sub rdx, r9
    rdx = t208;

    // 0x142189218: or r9, qword ptr [rbp - 0x10]
    r9 = v7276;

    // 0x142189223: mov r11, qword ptr [rbp - 0x88]
    r11 = v2919;

    // 0x14218922a: sub r11, rdi
    r11 = t209;

    // 0x14218922d: mov rcx, r11
    rcx = v9222;

    // 0x142189234: add rdi, rcx
    rdi = v9124;

    // 0x142189237: add rdx, rax
    rdx = t210;

    // 0x14218923a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2991;

    // 0x14218923e: mov r9, rbx
    r9 = v9252;

    // 0x142189245: add rax, rsi
    rax = t211;

    // 0x142189252: and rax, r15
    rax = t212;

    // 0x14218925b: setb r10b
    r10 = t213;

    // 0x14218925f: lea rsi, [rdx + rbx]
    rsi = v9244;

    // 0x142189263: and rdx, r15
    rdx = t214;

    // 0x142189266: and rsi, r15
    rsi = t215;

    // 0x14218926c: adc r10d, r9d
    r10 = t216;

    // 0x142189272: sbb r10d, 0
    r10 = t217;

    // 0x142189276: mov rax, qword ptr [rbp - 0xa8]
    rax = v5141;

    // 0x14218927d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5246;

    // 0x142189284: mov r9, qword ptr [rbp - 0x140]
    r9 = v5989;

    // 0x142189290: shl r10, 0x28
    r10 = t218;

    // 0x142189294: sub rsi, rdi
    rsi = t219;

    // 0x142189297: add rsi, r10
    rsi = t220;

    // 0x14218929a: mov rax, r11
    rax = v9222;

    // 0x14218929d: sub rax, rcx
    rax = v9387;

    // 0x1421892a0: mov r12, qword ptr [rbp - 0x48]
    r12 = v7631;

    // 0x1421892a4: imul rsi, r12
    rsi = v9379;

    // 0x1421892a8: add rdi, rsi
    rdi = t221;

    // 0x1421892ab: sub rax, rsi
    rax = t222;

    // 0x1421892b2: mov r13, r14
    r13 = v8900;

    // 0x1421892b5: add rax, rdi
    rax = v9403;

    // 0x1421892c9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2855;

    // 0x1421892de: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2816;

    // 0x1421892e2: mov r9, rbx
    r9 = v9454;

    // 0x1421892e5: xor r9, rdi
    r9 = t223;

    // 0x1421892e8: imul r9, rdi
    r9 = t224;

    // 0x1421892ec: mov rcx, r9
    rcx = v9465;

    // 0x1421892ef: shr rcx, 0x3c
    rcx = t225;

    // 0x1421892f3: mov rdx, r9
    rdx = v9465;

    // 0x1421892f6: shr rdx, 0x20
    rdx = t226;

    // 0x1421892fa: shr rdx, cl
    rdx = t227;

    // 0x14218930a: xor rdx, r9
    rdx = t228;

    // 0x14218930d: imul rdx, rdi
    rdx = t229;

    // 0x142189311: mov rax, qword ptr [rbp - 0xe8]
    rax = v2963;

    // 0x142189318: mov r9, rbx
    r9 = v9454;

    // 0x14218931b: sub rax, rbx
    rax = t230;

    // 0x14218931e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4489;

    // 0x142189322: mov rcx, rbx
    rcx = v9527;

    // 0x142189325: mov r14, qword ptr [rbp - 0x28]
    r14 = v6637;

    // 0x142189329: or rcx, r14
    rcx = t231;

    // 0x14218932c: or rcx, r12
    rcx = t232;

    // 0x14218932f: mov r15, qword ptr [rbp - 0x18]
    r15 = v6761;

    // 0x142189333: or rcx, r15
    rcx = v9540;

    // 0x142189336: or rcx, r13
    rcx = v9549;

    // 0x142189339: or rcx, qword ptr [rbp - 0x20]
    rcx = t233;

    // 0x142189344: imul rax, rcx
    rax = t234;

    // 0x142189348: add rax, r9
    rax = t235;

    // 0x14218935c: xor r9, rdi
    r9 = t236;

    // 0x14218935f: imul r9, rdi
    r9 = t237;

    // 0x142189363: mov rcx, r9
    rcx = v9613;

    // 0x142189366: shr rcx, 0x3c
    rcx = t238;

    // 0x14218936a: mov rax, r9
    rax = v9613;

    // 0x14218936d: shr rax, 0x20
    rax = t239;

    // 0x142189371: shr rax, cl
    rax = t240;

    // 0x142189374: xor rax, r9
    rax = t241;

    // 0x142189377: imul rax, rdi
    rax = t242;

    // 0x14218937b: xor rax, rdx
    rax = t243;

    // 0x142189388: xor rcx, rax
    rcx = t244;

    // 0x142189395: add rdx, rcx
    rdx = t245;

    // 0x14218939d: mov rcx, rdx
    rcx = v9671;

    // 0x1421893aa: and rcx, rdi
    rcx = t246;

    // 0x1421893ad: lea r9, [rdx + r10]
    r9 = t247;

    // 0x1421893b1: and r9, rdi
    r9 = t248;

    // 0x1421893b4: mov rdi, r10
    rdi = v9446;

    // 0x1421893b7: mov r11, r10
    r11 = v9446;

    // 0x1421893c2: shr rdx, 0x2a
    rdx = t249;

    // 0x1421893c9: adc edx, edi
    rdx = t250;

    // 0x1421893cb: shl rdx, 0x2a
    rdx = t251;

    // 0x1421893cf: or rdx, r9
    rdx = t252;

    // 0x1421893e0: imul r10, rdx
    r10 = t253;

    // 0x1421893e4: sub r10, r11
    r10 = t254;

    // 0x1421893e7: sub r10, rsi
    r10 = v9771;

    // 0x1421893ea: imul r10, rbx
    r10 = t255;

    // 0x1421893ee: add r10, rsi
    r10 = v9787;

    // 0x1421893f5: sub rcx, r10
    rcx = t256;

    // 0x1421893f8: lea rdx, [r10 + r11]
    rdx = t257;

    // 0x1421893fc: mov r11, r10
    r11 = v9791;

    // 0x1421893ff: neg r11
    r11 = t258;

    // 0x142189402: mov rsi, r11
    rsi = v9815;

    // 0x142189405: imul rsi, r14
    rsi = v9823;

    // 0x142189409: add rdx, rsi
    rdx = t259;

    // 0x14218940c: sub rcx, rsi
    rcx = t260;

    // 0x14218940f: sub r11, rsi
    r11 = t261;

    // 0x142189416: add rdx, rcx
    rdx = v9829;

    // 0x142189419: sub r11, rcx
    r11 = v9845;

    // 0x14218941c: mov rcx, r12
    rcx = v9397;

    // 0x14218941f: mov r13, r12
    r13 = v9397;

    // 0x142189422: mov r12, qword ptr [rbp - 0x60]
    r12 = v7745;

    // 0x142189426: or rcx, r12
    rcx = v9873;

    // 0x142189429: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8385;

    // 0x142189430: imul r11, rcx
    r11 = v9865;

    // 0x142189434: add r11, rdx
    r11 = t262;

    // 0x142189437: mov r15, qword ptr [rbp - 0x80]
    r15 = v4471;

    // 0x14218943b: mov rcx, r15
    rcx = v9907;

    // 0x14218943e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3004;

    // 0x142189445: or rcx, r9
    rcx = v9911;

    // 0x142189448: lea rdx, [r15 + r9]
    rdx = v9911;

    // 0x14218944c: mov rsi, rdx
    rsi = v9920;

    // 0x142189452: mov rcx, r15
    rcx = v9907;

    // 0x142189462: and rsi, r14
    rsi = t263;

    // 0x142189465: shr r9, 0x2a
    r9 = t264;

    // 0x142189469: mov rbx, r15
    rbx = v9907;

    // 0x14218946c: mov r10, r15
    r10 = v9907;

    // 0x142189476: or r15d, r9d
    r15 = t265;

    // 0x14218947c: adc ebx, r9d
    rbx = t266;

    // 0x142189485: sbb ebx, r15d
    rbx = t267;

    // 0x142189488: shl rbx, 0x2a
    rbx = t268;

    // 0x14218948c: or rbx, rdx
    rbx = v10019;

    // 0x14218948f: mov rcx, r10
    rcx = v9959;

    // 0x1421894a3: mov rsi, r10
    rsi = v9959;

    // 0x1421894b7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2978;

    // 0x1421894be: sub rsi, rdx
    rsi = t269;

    // 0x1421894c1: add rsi, rcx
    rsi = v10089;

    // 0x1421894c4: mov rcx, rbx
    rcx = v10026;

    // 0x1421894c7: sub rcx, rdx
    rcx = t270;

    // 0x1421894ca: imul rcx, rdi
    rcx = v10107;

    // 0x1421894ce: sub rsi, rcx
    rsi = t271;

    // 0x1421894d1: imul rsi, r13
    rsi = v10119;

    // 0x1421894d5: add rsi, rcx
    rsi = t272;

    // 0x1421894d8: add rdx, rsi
    rdx = t273;

    // 0x1421894db: neg rsi
    rsi = t274;

    // 0x1421894e2: add rsi, rdx
    rsi = v10139;

    // 0x1421894f3: xor rcx, rax
    rcx = t275;

    // 0x142189500: add r15, rcx
    r15 = t276;

    // 0x142189503: mov rdx, r15
    rdx = v10189;

    // 0x142189506: and rdx, r14
    rdx = t277;

    // 0x142189509: mov rax, qword ptr [rbp - 0xd8]
    rax = v2855;

    // 0x142189510: add rax, r15
    rax = t278;

    // 0x142189513: and rax, r14
    rax = t279;

    // 0x142189516: mov r10, rax
    r10 = v10216;

    // 0x142189523: mov r13, qword ptr [rbp - 0x78]
    r13 = v3536;

    // 0x14218952a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2991;

    // 0x142189548: shr r15, 0x2a
    r15 = t280;

    // 0x14218954f: adc r15d, dword ptr [rbp - 0x30]
    r15 = t281;

    // 0x142189553: shl r15, 0x2a
    r15 = t282;

    // 0x142189557: or r15, r10
    r15 = t283;

    // 0x142189564: imul r15, rdx
    r15 = t284;

    // 0x142189568: mov r14, qword ptr [rbp - 0x180]
    r14 = v5791;

    // 0x14218956f: mov rdi, r14
    rdi = v10309;

    // 0x142189576: lea rdx, [rsi + r9]
    rdx = v10229;

    // 0x14218957a: sub r15, rdx
    r15 = t285;

    // 0x14218957d: add r15, rax
    r15 = t286;

    // 0x142189580: imul r15, qword ptr [rbp - 0x50]
    r15 = t287;

    // 0x142189585: lea r10, [rdx + r15]
    r10 = t288;

    // 0x142189589: sub rdi, r10
    rdi = t289;

    // 0x14218958c: add rdi, rax
    rdi = t290;

    // 0x14218958f: imul rdi, qword ptr [rbp - 0x28]
    rdi = v10349;

    // 0x142189594: sub rax, rdi
    rax = t291;

    // 0x142189597: mov rcx, rax
    rcx = v10361;

    // 0x14218959a: sub rcx, rsi
    rcx = t292;

    // 0x1421895af: add r8, rcx
    r8 = t293;

    // 0x1421895b2: add r14, rax
    r14 = t294;

    // 0x1421895b5: sub r14, r10
    r14 = t295;

    // 0x1421895bd: sub r8, r9
    r8 = v10402;

    // 0x1421895c0: sub r8, r15
    r8 = t296;

    // 0x1421895c3: sub r8, r14
    r8 = v10438;

    // 0x1421895c6: imul r8, qword ptr [rbp - 0x20]
    r8 = v10446;

    // 0x1421895cb: mov rcx, rax
    rcx = v10361;

    // 0x1421895ce: sub rcx, rdx
    rcx = t297;

    // 0x1421895d1: add rcx, qword ptr [rbp - 0x108]
    rcx = t298;

    // 0x1421895d8: add rax, qword ptr [rbp - 0x40]
    rax = t299;

    // 0x1421895dc: sub rax, r9
    rax = v10476;

    // 0x1421895df: sub rcx, r15
    rcx = t300;

    // 0x1421895e2: sub rax, r15
    rax = t301;

    // 0x1421895e5: add rdi, r10
    rdi = t302;

    // 0x1421895e8: sub rcx, r14
    rcx = v10492;

    // 0x1421895eb: sub rax, r14
    rax = v10500;

    // 0x1421895ee: add rdi, r14
    rdi = v10508;

    // 0x1421895f1: sub rcx, r8
    rcx = t303;

    // 0x1421895f4: sub rax, r8
    rax = t304;

    // 0x1421895f7: add rdi, r8
    rdi = t305;

    // 0x1421895fa: mov r15, qword ptr [rbp - 0x48]
    r15 = v7631;

    // 0x1421895fe: imul rcx, r15
    rcx = v10540;

    // 0x142189602: sub rax, rcx
    rax = t306;

    // 0x142189605: add rdi, rcx
    rdi = t307;

    // 0x142189612: add rcx, rdi
    rcx = t308;

    // 0x142189619: add rcx, rax
    rcx = v10588;

    // 0x142189629: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3004;

    // 0x142189630: sub rsi, rbx
    rsi = t309;

    // 0x142189633: mov r8, qword ptr [rbp - 0x130]
    r8 = v9202;

    // 0x14218963e: sub rax, rbx
    rax = t310;

    // 0x142189641: sub rax, r8
    rax = v10633;

    // 0x14218964e: add rdx, rax
    rdx = t311;

    // 0x142189651: lea rax, [r8 + rbx]
    rax = v10026;

    // 0x142189655: sub rsi, r8
    rsi = v10619;

    // 0x142189658: imul rdx, r15
    rdx = v10651;

    // 0x14218965c: add rax, rdx
    rax = t312;

    // 0x14218965f: sub rsi, rdx
    rsi = t313;

    // 0x142189666: mov rbx, r12
    rbx = v9877;

    // 0x142189669: add rsi, rax
    rsi = v10673;

    // 0x14218966c: mov rax, rsi
    rax = v10695;

    // 0x14218966f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3017;

    // 0x142189676: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8524;

    // 0x14218967d: sub rdx, rsi
    rdx = t314;

    // 0x142189688: add rdx, rsi
    rdx = v10707;

    // 0x14218968b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3019;

    // 0x142189692: mov r9, qword ptr [rbp - 0x100]
    r9 = v3032;

    // 0x142189699: sub rsi, r9
    rsi = t315;

    // 0x14218969c: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t316;

    // 0x1421896a4: mov r10, qword ptr [rbp - 0x68]
    r10 = v9180;

    // 0x1421896af: mov r8, qword ptr [rbp - 0x148]
    r8 = v7252;

    // 0x1421896bd: add rsi, r9
    rsi = t317;

    // 0x1421896c0: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4682;

    // 0x1421896c7: sub r9, rdi
    r9 = v10731;

    // 0x1421896d1: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x1421896d8: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7920;

    // 0x1421896e3: mov r8, qword ptr [rbp - 0x90]
    r8 = v8470;

    // 0x1421896ef: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8590;

    // 0x1421896fb: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8924;

    // 0x142189707: mov r8, qword ptr [rbp - 0x88]
    r8 = v9425;

    // 0x142189713: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9585;

    // 0x14218972a: mov r8, qword ptr [rbp - 0x80]
    r8 = v10159;

    // 0x142189756: setne al
    rax = t318;

    // 0x142189759: or al, byte ptr [rbp - 1]
    rax = t318;

    // 0x14218975c: and al, r10b
    rax = t319;

    // 0x142189762: or rax, rbx
    rax = v10693;

    // 0x142189769: add rax, rdi
    rax = v10771;

    // 0x14218977e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2803;

    // 0x142189788: add rax, qword ptr [rbp - 0x178]
    rax = t320;

    // 0x1421897a0: mov r11, qword ptr [rbp - 0x50]
    r11 = v4489;

    // 0x1421897a4: imul rax, r11
    rax = t321;

    // 0x1421897a8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6019;

    // 0x1421897af: mov r9, qword ptr [rbp - 0x160]
    r9 = v7347;

    // 0x1421897bc: mov rdi, rsi
    rdi = v11032;

    // 0x1421897bf: sub rdx, rax
    rdx = t322;

    // 0x1421897c2: add rcx, rdx
    rcx = t323;

    // 0x1421897c5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6761;

    // 0x1421897cd: add rax, rcx
    rax = v11016;

    // 0x1421897d0: sub rdx, rcx
    rdx = v11042;

    // 0x1421897d3: add rdx, qword ptr [rbp - 0x138]
    rdx = t324;

    // 0x1421897e4: sub rcx, rax
    rcx = t325;

    // 0x1421897e7: mov r10, qword ptr [rbp - 0x10]
    r10 = v7276;

    // 0x1421897ef: sub rdx, rcx
    rdx = v11080;

    // 0x1421897fc: add rsi, rdx
    rsi = t326;

    // 0x1421897ff: add rcx, rax
    rcx = v11064;

    // 0x14218980c: add rax, rcx
    rax = t327;

    // 0x142189813: add rax, rsi
    rax = v11132;

    // 0x14218983c: add rcx, rax
    rcx = v11175;

    // 0x142189851: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6323;

    // 0x142189863: lea rcx, [rdx + rax]
    rcx = v11214;

    // 0x142189867: imul rcx, r11
    rcx = t328;

    // 0x14218986b: sub rdx, rcx
    rdx = t329;

    // 0x142189878: add rsi, rdx
    rsi = t330;

    // 0x14218987b: imul rsi, qword ptr [rbp - 0x28]
    rsi = v11232;

    // 0x142189880: sub rdx, rsi
    rdx = t331;

    // 0x142189883: add rax, rdx
    rax = t332;

    // 0x14218988a: sub rdx, rax
    rdx = v11244;

    // 0x142189897: add r8, rdx
    r8 = t333;

    // 0x14218989a: imul r8, qword ptr [rbp - 0x70]
    r8 = v11274;

    // 0x1421898ad: sub rdx, r8
    rdx = t334;

    // 0x1421898b0: add r9, rdx
    r9 = t335;

    // 0x1421898b7: sub rdx, r9
    rdx = v11292;

    // 0x1421898c4: add r10, rdx
    r10 = t336;

    // 0x1421898c7: imul r10, r15
    r10 = v11322;

    // 0x1421898cb: sub rdx, r10
    rdx = t337;

    // 0x1421898d8: add rdx, r11
    rdx = t338;

    // 0x1421898db: add rdx, 0x6c2fb
    rdx = t339;

    // 0x1421898e6: add rdi, qword ptr [rbp - 0x58]
    rdi = v2965;

    // 0x1421898ea: add rdi, rcx
    rdi = t340;

    // 0x1421898ed: add rdi, rsi
    rdi = t341;

    // 0x1421898f0: add rdi, rax
    rdi = v11380;

    // 0x1421898f3: add rdi, r8
    rdi = t342;

    // 0x1421898f6: add rdi, r9
    rdi = v11396;

    // 0x1421898f9: add rdi, r10
    rdi = t343;

    // 0x1421898fc: add rdi, rdx
    rdi = v11412;

    // 0x142189909: add rax, rdi
    rax = t344;

    // 0x14218990c: add rax, r14
    rax = t345;

    // 0x142189916: pop rbp
    rbp = v2057;

    // 0x14041c44f: mov rsp, r12
    rsp = v10788;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10803;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10816;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10829;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10842;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10855;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10879;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10600;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10703;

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
    rbx = v10721;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10763;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10965;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11478;

    // 0x14014ff7b: mov rax, rcx
    rax = v11472;

    // 0x14014ff88: mov r10, rsi
    r10 = v11606;

    // 0x14014ff8b: imul r10, r8
    r10 = t346;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11614;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t347;

    // 0x14014ff96: mov rcx, r10
    rcx = v11614;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t348;

    // 0x14014ff9d: shr rbx, cl
    rbx = t349;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11528;

    // 0x14014ffa3: xor rbx, r10
    rbx = t350;

    // 0x14014ffa6: imul rbx, r8
    rbx = t351;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t352;

    // 0x14014ffad: shl rax, 0x30
    rax = t353;

    // 0x14014ffb1: or rax, r9
    rax = t354;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t355;

    // 0x14014ffc9: neg rcx
    rcx = t356;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t357;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t358;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t359;

    // 0x14014fff8: imul rdx, rbx
    rdx = t360;

    // 0x140150003: sub r9, rdx
    r9 = t361;

    // 0x140150006: mov rdx, rax
    rdx = v11670;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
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
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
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
    *(uint8_t*)0x7fff001fee97 = t376;
    *(uint8_t*)0x7fff001fee96 = t377;
    *(uint8_t*)0x7fff001fee95 = t378;
    *(uint8_t*)0x7fff001fee94 = t379;
    *(uint8_t*)0x7fff001fee93 = t380;
    *(uint8_t*)0x7fff001fee92 = t381;
    *(uint8_t*)0x7fff001fee91 = t382;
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
    *(uint8_t*)0x7fff001feecf = t383;
    *(uint8_t*)0x7fff001feece = t384;
    *(uint8_t*)0x7fff001feecd = t385;
    *(uint8_t*)0x7fff001feecc = t386;
    *(uint8_t*)0x7fff001feecb = t387;
    *(uint8_t*)0x7fff001feeca = t388;
    *(uint8_t*)0x7fff001feec9 = t389;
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
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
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
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t404;
    *(uint8_t*)0x7fff001fef3e = t405;
    *(uint8_t*)0x7fff001fef3d = t406;
    *(uint8_t*)0x7fff001fef3c = t407;
    *(uint8_t*)0x7fff001fef3b = t408;
    *(uint8_t*)0x7fff001fef3a = t409;
    *(uint8_t*)0x7fff001fef39 = t410;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t411;
    *(uint8_t*)0x7fff001fef46 = t412;
    *(uint8_t*)0x7fff001fef45 = t413;
    *(uint8_t*)0x7fff001fef44 = t414;
    *(uint8_t*)0x7fff001fef43 = t415;
    *(uint8_t*)0x7fff001fef42 = t416;
    *(uint8_t*)0x7fff001fef41 = t417;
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
    *(uint8_t*)0x7fff001fef67 = t418;
    *(uint8_t*)0x7fff001fef66 = t419;
    *(uint8_t*)0x7fff001fef65 = t420;
    *(uint8_t*)0x7fff001fef64 = t421;
    *(uint8_t*)0x7fff001fef63 = t422;
    *(uint8_t*)0x7fff001fef62 = t423;
    *(uint8_t*)0x7fff001fef61 = t424;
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
    *(uint8_t*)0x7fff001fef97 = t425;
    *(uint8_t*)0x7fff001fef96 = t426;
    *(uint8_t*)0x7fff001fef95 = t427;
    *(uint8_t*)0x7fff001fef94 = t428;
    *(uint8_t*)0x7fff001fef93 = t429;
    *(uint8_t*)0x7fff001fef92 = t430;
    *(uint8_t*)0x7fff001fef91 = t431;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t432;
    *(uint8_t*)0x7fff001fef9e = t433;
    *(uint8_t*)0x7fff001fef9d = t434;
    *(uint8_t*)0x7fff001fef9c = t435;
    *(uint8_t*)0x7fff001fef9b = t436;
    *(uint8_t*)0x7fff001fef9a = t437;
    *(uint8_t*)0x7fff001fef99 = t438;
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
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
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

    // 0x14047716c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141569b68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141569b79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142187dea: push rbp
    *(uint8_t*)0x7fff001fee37 = t418;
    *(uint8_t*)0x7fff001fee36 = t419;
    *(uint8_t*)0x7fff001fee35 = t420;
    *(uint8_t*)0x7fff001fee34 = t421;
    *(uint8_t*)0x7fff001fee33 = t422;
    *(uint8_t*)0x7fff001fee32 = t423;
    *(uint8_t*)0x7fff001fee31 = t424;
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
    *(uint8_t*)0x7fff001fee07 = t446;
    *(uint8_t*)0x7fff001fee06 = t447;
    *(uint8_t*)0x7fff001fee05 = t448;
    *(uint8_t*)0x7fff001fee04 = t449;
    *(uint8_t*)0x7fff001fee03 = t450;
    *(uint8_t*)0x7fff001fee02 = t451;
    *(uint8_t*)0x7fff001fee01 = t452;
    *(uint64_t*)0x7fff001fee00 = v2816;

    // 0x142187e15: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t453;
    *(uint8_t*)0x7fff001fed6e = t454;
    *(uint8_t*)0x7fff001fed6d = t455;
    *(uint8_t*)0x7fff001fed6c = t456;
    *(uint8_t*)0x7fff001fed6b = t457;
    *(uint8_t*)0x7fff001fed6a = t458;
    *(uint8_t*)0x7fff001fed69 = t459;
    *(uint64_t*)0x7fff001fed68 = v2829;

    // 0x142187e21: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v2842;

    // 0x142187e52: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa29a635b78db7812;

    // 0x142187e7e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t460;
    *(uint8_t*)0x7fff001fedae = t461;
    *(uint8_t*)0x7fff001fedad = t462;
    *(uint8_t*)0x7fff001fedac = t463;
    *(uint8_t*)0x7fff001fedab = t464;
    *(uint8_t*)0x7fff001fedaa = t465;
    *(uint8_t*)0x7fff001feda9 = t466;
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
    *(uint8_t*)0x7fff001fed3f = t467;
    *(uint8_t*)0x7fff001fed3e = t468;
    *(uint8_t*)0x7fff001fed3d = t469;
    *(uint8_t*)0x7fff001fed3c = t470;
    *(uint8_t*)0x7fff001fed3b = t471;
    *(uint8_t*)0x7fff001fed3a = t472;
    *(uint8_t*)0x7fff001fed39 = t473;
    *(uint64_t*)0x7fff001fed38 = v2978;

    // 0x142187ec1: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2991;

    // 0x142187ecd: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t474;
    *(uint8_t*)0x7fff001fed46 = t475;
    *(uint8_t*)0x7fff001fed45 = t476;
    *(uint8_t*)0x7fff001fed44 = t477;
    *(uint8_t*)0x7fff001fed43 = t478;
    *(uint8_t*)0x7fff001fed42 = t479;
    *(uint8_t*)0x7fff001fed41 = t480;
    *(uint64_t*)0x7fff001fed40 = v3004;

    // 0x142187ee4: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t481;
    *(uint8_t*)0x7fff001fed1e = t482;
    *(uint8_t*)0x7fff001fed1d = t483;
    *(uint8_t*)0x7fff001fed1c = t484;
    *(uint8_t*)0x7fff001fed1b = t485;
    *(uint8_t*)0x7fff001fed1a = t486;
    *(uint8_t*)0x7fff001fed19 = t487;
    *(uint64_t*)0x7fff001fed18 = v3019;

    // 0x142187ef3: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t488;
    *(uint8_t*)0x7fff001fed36 = t489;
    *(uint8_t*)0x7fff001fed35 = t490;
    *(uint8_t*)0x7fff001fed34 = t491;
    *(uint8_t*)0x7fff001fed33 = t492;
    *(uint8_t*)0x7fff001fed32 = t493;
    *(uint8_t*)0x7fff001fed31 = t494;
    *(uint64_t*)0x7fff001fed30 = v3032;

    // 0x142187f04: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec9f = t474;
    *(uint8_t*)0x7fff001fec9e = t475;
    *(uint8_t*)0x7fff001fec9d = t476;
    *(uint8_t*)0x7fff001fec9c = t477;
    *(uint8_t*)0x7fff001fec9b = t478;
    *(uint8_t*)0x7fff001fec9a = t479;
    *(uint8_t*)0x7fff001fec99 = t480;
    *(uint64_t*)0x7fff001fec98 = v3004;

    // 0x142187f3c: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fec9f = t460;
    *(uint8_t*)0x7fff001fec9e = t461;
    *(uint8_t*)0x7fff001fec9d = t462;
    *(uint8_t*)0x7fff001fec9c = t463;
    *(uint8_t*)0x7fff001fec9b = t464;
    *(uint8_t*)0x7fff001fec9a = t465;
    *(uint8_t*)0x7fff001fec99 = t466;
    *(uint64_t*)0x7fff001fec98 = v2919;

    // 0x142187f74: mov qword ptr [rdx + rcx], r14
    *(uint64_t*)0x7fff001fec98 = v2842;

    // 0x142187fac: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fec9f = t495;
    *(uint8_t*)0x7fff001fec9e = t496;
    *(uint8_t*)0x7fff001fec9d = t497;
    *(uint8_t*)0x7fff001fec9c = t498;
    *(uint8_t*)0x7fff001fec9b = t499;
    *(uint8_t*)0x7fff001fec9a = t500;
    *(uint8_t*)0x7fff001fec99 = t501;
    *(uint64_t*)0x7fff001fec98 = v2963;

    // 0x142187fe4: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fec9f = t481;
    *(uint8_t*)0x7fff001fec9e = t482;
    *(uint8_t*)0x7fff001fec9d = t483;
    *(uint8_t*)0x7fff001fec9c = t484;
    *(uint8_t*)0x7fff001fec9b = t485;
    *(uint8_t*)0x7fff001fec9a = t486;
    *(uint8_t*)0x7fff001fec99 = t487;
    *(uint64_t*)0x7fff001fec98 = v3019;

    // 0x14218801f: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fec9f = t502;
    *(uint8_t*)0x7fff001fec9e = t503;
    *(uint8_t*)0x7fff001fec9d = t504;
    *(uint8_t*)0x7fff001fec9c = t505;
    *(uint8_t*)0x7fff001fec9b = t506;
    *(uint8_t*)0x7fff001fec9a = t507;
    *(uint8_t*)0x7fff001fec99 = t508;
    *(uint64_t*)0x7fff001fec98 = v3017;

    // 0x142188026: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t502;
    *(uint8_t*)0x7fff001fed26 = t503;
    *(uint8_t*)0x7fff001fed25 = t504;
    *(uint8_t*)0x7fff001fed24 = t505;
    *(uint8_t*)0x7fff001fed23 = t506;
    *(uint8_t*)0x7fff001fed22 = t507;
    *(uint8_t*)0x7fff001fed21 = t508;
    *(uint64_t*)0x7fff001fed20 = v3017;

    // 0x142188077: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3339;

    // 0x14218807f: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fec98 = v3439;

    // 0x1421880c1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x435f8863ed6a95c1;

    // 0x1421880d5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x435f8863ed6a95c2;

    // 0x1421880e5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t495;
    *(uint8_t*)0x7fff001fed4e = t496;
    *(uint8_t*)0x7fff001fed4d = t497;
    *(uint8_t*)0x7fff001fed4c = t498;
    *(uint8_t*)0x7fff001fed4b = t499;
    *(uint8_t*)0x7fff001fed4a = t500;
    *(uint8_t*)0x7fff001fed49 = t501;
    *(uint64_t*)0x7fff001fed48 = v2963;

    // 0x142188103: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x9c74c234bd5f77c1;

    // 0x142188106: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142188117: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x9c74c234bd5f77c2;

    // 0x142188125: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3624;

    // 0x142188141: cmp r8, 8
    *(bytes<0>*)<sym> = t509;

    // 0x142188145: adc edi, 0
    *(bytes<0>*)<sym> = t510;

    // 0x142188152: mov qword ptr [r9 + rcx], rax
    *(uint8_t*)0x7fff001fec9f = 0xcc;
    *(uint8_t*)0x7fff001fec9e = 0xa5;
    *(uint8_t*)0x7fff001fec9d = 0x45;
    *(uint8_t*)0x7fff001fec9c = 0x17;
    *(uint8_t*)0x7fff001fec9b = 0xd4;
    *(uint8_t*)0x7fff001fec9a = 0xf8;
    *(uint8_t*)0x7fff001fec99 = 0xa8;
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
    *(uint8_t*)0x7fff001fedbf = 0xdd;
    *(uint8_t*)0x7fff001fedbe = 0xc8;
    *(uint8_t*)0x7fff001fedbd = 0x71;
    *(uint8_t*)0x7fff001fedbc = 0xe5;
    *(uint8_t*)0x7fff001fedbb = 0xc6;
    *(uint8_t*)0x7fff001fedba = 0x92;
    *(uint8_t*)0x7fff001fedb9 = 0x8;
    *(uint64_t*)0x7fff001fedb8 = v3536;

    // 0x142188356: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v4252;

    // 0x1421883bc: cmp r14, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x1421883c6: mov qword ptr [r12 + r10], rax
    *(uint8_t*)0x7 = 0x60;
    *(uint8_t*)0x6 = 0x38;
    *(uint8_t*)0x5 = 0x9;
    *(uint8_t*)0x4 = 0xf9;
    *(uint8_t*)0x3 = 0x82;
    *(uint8_t*)0x2 = 0xb6;
    *(uint8_t*)0x1 = 0x41;
    *(uint64_t*)0x0 = v4458;

    // 0x1421883ce: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4471;

    // 0x1421883da: and eax, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1421883e3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t520;
    *(uint8_t*)0x7fff001fede6 = t521;
    *(uint8_t*)0x7fff001fede5 = t522;
    *(uint8_t*)0x7fff001fede4 = t523;
    *(uint8_t*)0x7fff001fede3 = t524;
    *(uint8_t*)0x7fff001fede2 = t525;
    *(uint8_t*)0x7fff001fede1 = t526;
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
    *(uint8_t*)0x7fff001fed8f = t527;
    *(uint8_t*)0x7fff001fed8e = t528;
    *(uint8_t*)0x7fff001fed8d = t529;
    *(uint8_t*)0x7fff001fed8c = t530;
    *(uint8_t*)0x7fff001fed8b = t531;
    *(uint8_t*)0x7fff001fed8a = t532;
    *(uint8_t*)0x7fff001fed89 = t533;
    *(uint64_t*)0x7fff001fed88 = v5141;

    // 0x14218863b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5213;

    // 0x14218864c: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t534;
    *(uint8_t*)0x7fff001fecce = t535;
    *(uint8_t*)0x7fff001feccd = t536;
    *(uint8_t*)0x7fff001feccc = t537;
    *(uint8_t*)0x7fff001feccb = t538;
    *(uint8_t*)0x7fff001fecca = t539;
    *(uint8_t*)0x7fff001fecc9 = t540;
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
    *(uint8_t*)0x7fff001fecbf = t541;
    *(uint8_t*)0x7fff001fecbe = t542;
    *(uint8_t*)0x7fff001fecbd = t543;
    *(uint8_t*)0x7fff001fecbc = t544;
    *(uint8_t*)0x7fff001fecbb = t545;
    *(uint8_t*)0x7fff001fecba = t546;
    *(uint8_t*)0x7fff001fecb9 = t547;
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
    *(uint8_t*)0x7fff001fed97 = t548;
    *(uint8_t*)0x7fff001fed96 = t549;
    *(uint8_t*)0x7fff001fed95 = t550;
    *(uint8_t*)0x7fff001fed94 = t551;
    *(uint8_t*)0x7fff001fed93 = t552;
    *(uint8_t*)0x7fff001fed92 = t553;
    *(uint8_t*)0x7fff001fed91 = t554;
    *(uint64_t*)0x7fff001fed90 = v7110;

    // 0x142188c34: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t555;
    *(uint8_t*)0x7fff001feda6 = t556;
    *(uint8_t*)0x7fff001feda5 = t557;
    *(uint8_t*)0x7fff001feda4 = t558;
    *(uint8_t*)0x7fff001feda3 = t559;
    *(uint8_t*)0x7fff001feda2 = t560;
    *(uint8_t*)0x7fff001feda1 = t561;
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
    *(uint8_t*)0x7fff001fed97 = t562;
    *(uint8_t*)0x7fff001fed96 = t563;
    *(uint8_t*)0x7fff001fed95 = t564;
    *(uint8_t*)0x7fff001fed94 = t565;
    *(uint8_t*)0x7fff001fed93 = t566;
    *(uint8_t*)0x7fff001fed92 = t567;
    *(uint8_t*)0x7fff001fed91 = t568;
    *(uint64_t*)0x7fff001fed90 = v7920;

    // 0x142188f10: and edi, 0x1e36b4
    *(bytes<0>*)<sym> = t569;

    // 0x142188f1b: cmp rcx, rdx
    *(bytes<0>*)<sym> = t570;

    // 0x142188f21: or ebx, edi
    *(bytes<0>*)<sym> = t571;

    // 0x142188f23: cmp rdx, rsi
    *(bytes<0>*)<sym> = t572;

    // 0x142188f26: adc eax, 0
    *(bytes<0>*)<sym> = t573;

    // 0x142188f29: sub eax, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x142188f2b: add eax, 0x2f1b5a
    *(bytes<0>*)<sym> = t575;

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
    *(uint8_t*)0x7fff001feda7 = t576;
    *(uint8_t*)0x7fff001feda6 = t577;
    *(uint8_t*)0x7fff001feda5 = t578;
    *(uint8_t*)0x7fff001feda4 = t579;
    *(uint8_t*)0x7fff001feda3 = t580;
    *(uint8_t*)0x7fff001feda2 = t581;
    *(uint8_t*)0x7fff001feda1 = t582;
    *(uint64_t*)0x7fff001feda0 = v8470;

    // 0x142189057: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t583;
    *(uint8_t*)0x7fff001fed9e = t584;
    *(uint8_t*)0x7fff001fed9d = t585;
    *(uint8_t*)0x7fff001fed9c = t586;
    *(uint8_t*)0x7fff001fed9b = t587;
    *(uint8_t*)0x7fff001fed9a = t588;
    *(uint8_t*)0x7fff001fed99 = t589;
    *(uint64_t*)0x7fff001fed98 = v8524;

    // 0x142189078: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t590;
    *(uint8_t*)0x7fff001fed6e = t591;
    *(uint8_t*)0x7fff001fed6d = t592;
    *(uint8_t*)0x7fff001fed6c = t593;
    *(uint8_t*)0x7fff001fed6b = t594;
    *(uint8_t*)0x7fff001fed6a = t595;
    *(uint8_t*)0x7fff001fed69 = t596;
    *(uint64_t*)0x7fff001fed68 = v8590;

    // 0x1421890f2: cmp r8, rbx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x1421890fc: add eax, r15d
    *(bytes<0>*)<sym> = t597;

    // 0x14218910f: cmp rsi, r11
    *(bytes<0>*)<sym> = t598;

    // 0x142189112: adc eax, r12d
    *(bytes<0>*)<sym> = t599;

    // 0x142189115: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14218913d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8880;

    // 0x14218914f: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8902;

    // 0x14218915d: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t600;
    *(uint8_t*)0x7fff001fed56 = t601;
    *(uint8_t*)0x7fff001fed55 = t602;
    *(uint8_t*)0x7fff001fed54 = t603;
    *(uint8_t*)0x7fff001fed53 = t604;
    *(uint8_t*)0x7fff001fed52 = t605;
    *(uint8_t*)0x7fff001fed51 = t606;
    *(uint64_t*)0x7fff001fed50 = v8924;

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
    *(uint64_t*)0x7fff001fed08 = v9065;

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
    *(uint64_t*)0x7fff001fedc8 = v9180;

    // 0x14218921c: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9202;

    // 0x142189258: cmp rax, rsi
    *(bytes<0>*)<sym> = t607;

    // 0x142189269: cmp rsi, rdx
    *(bytes<0>*)<sym> = t608;

    // 0x14218926c: adc r10d, r9d
    *(bytes<0>*)<sym> = t609;

    // 0x14218926f: cmp rax, rdx
    *(bytes<0>*)<sym> = t610;

    // 0x142189272: sbb r10d, 0
    *(bytes<0>*)<sym> = t611;

    // 0x14218928b: mov qword ptr [rdx + rax - 0x70], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9351;

    // 0x1421892b8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t612;
    *(uint8_t*)0x7fff001fedae = t613;
    *(uint8_t*)0x7fff001fedad = t614;
    *(uint8_t*)0x7fff001fedac = t615;
    *(uint8_t*)0x7fff001fedab = t616;
    *(uint8_t*)0x7fff001fedaa = t617;
    *(uint8_t*)0x7fff001feda9 = t618;
    *(uint64_t*)0x7fff001feda8 = v9425;

    // 0x14218933d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t619;
    *(uint8_t*)0x7fff001fed8e = t620;
    *(uint8_t*)0x7fff001fed8d = t621;
    *(uint8_t*)0x7fff001fed8c = t622;
    *(uint8_t*)0x7fff001fed8b = t623;
    *(uint8_t*)0x7fff001fed8a = t624;
    *(uint8_t*)0x7fff001fed89 = t625;
    *(uint64_t*)0x7fff001fed88 = v9563;

    // 0x14218934b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t626;
    *(uint8_t*)0x7fff001fed4e = t627;
    *(uint8_t*)0x7fff001fed4d = t628;
    *(uint8_t*)0x7fff001fed4c = t629;
    *(uint8_t*)0x7fff001fed4b = t630;
    *(uint8_t*)0x7fff001fed4a = t631;
    *(uint8_t*)0x7fff001fed49 = t632;
    *(uint64_t*)0x7fff001fed48 = v9585;

    // 0x1421893be: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9707;

    // 0x1421893c6: cmp r9, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x1421893c9: adc edx, edi
    *(bytes<0>*)<sym> = t634;

    // 0x142189476: or r15d, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x142189479: cmp rsi, rcx
    *(bytes<0>*)<sym> = v9943;

    // 0x14218947c: adc ebx, r9d
    *(bytes<0>*)<sym> = t636;

    // 0x142189482: cmp rsi, rdx
    *(bytes<0>*)<sym> = v9943;

    // 0x142189485: sbb ebx, r15d
    *(bytes<0>*)<sym> = t637;

    // 0x1421894e5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t638;
    *(uint8_t*)0x7fff001fedb6 = t639;
    *(uint8_t*)0x7fff001fedb5 = t640;
    *(uint8_t*)0x7fff001fedb4 = t641;
    *(uint8_t*)0x7fff001fedb3 = t642;
    *(uint8_t*)0x7fff001fedb2 = t643;
    *(uint8_t*)0x7fff001fedb1 = t644;
    *(uint64_t*)0x7fff001fedb0 = v10159;

    // 0x142189531: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xc0;
    *(uint8_t*)0x7fff001fedf6 = 0x1e;
    *(uint8_t*)0x7fff001fedf5 = 0xf1;
    *(uint8_t*)0x7fff001fedf4 = 0x9c;
    *(uint8_t*)0x7fff001fedf3 = 0x81;
    *(uint8_t*)0x7fff001fedf2 = 0xe0;
    *(uint8_t*)0x7fff001fedf1 = 0xef;
    *(uint64_t*)0x7fff001fedf0 = v10238;

    // 0x14218954c: cmp r10, rdx
    *(bytes<0>*)<sym> = t645;

    // 0x14218954f: adc r15d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t646;

    // 0x1421896df: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t647;
    *(uint8_t*)0x7fff001fee46 = t648;
    *(uint8_t*)0x7fff001fee45 = t649;
    *(uint8_t*)0x7fff001fee44 = t650;
    *(uint8_t*)0x7fff001fee43 = t651;
    *(uint8_t*)0x7fff001fee42 = t652;
    *(uint8_t*)0x7fff001fee41 = t653;
    *(uint64_t*)0x7fff001fee40 = v10790;

    // 0x1421896ea: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t654;
    *(uint8_t*)0x7fff001fee4e = t655;
    *(uint8_t*)0x7fff001fee4d = t656;
    *(uint8_t*)0x7fff001fee4c = t657;
    *(uint8_t*)0x7fff001fee4b = t658;
    *(uint8_t*)0x7fff001fee4a = t659;
    *(uint8_t*)0x7fff001fee49 = t660;
    *(uint64_t*)0x7fff001fee48 = v10803;

    // 0x1421896f6: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t661;
    *(uint8_t*)0x7fff001fee76 = t662;
    *(uint8_t*)0x7fff001fee75 = t663;
    *(uint8_t*)0x7fff001fee74 = t664;
    *(uint8_t*)0x7fff001fee73 = t665;
    *(uint8_t*)0x7fff001fee72 = t666;
    *(uint8_t*)0x7fff001fee71 = t667;
    *(uint64_t*)0x7fff001fee70 = v10816;

    // 0x142189702: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t668;
    *(uint8_t*)0x7fff001fee8e = t669;
    *(uint8_t*)0x7fff001fee8d = t670;
    *(uint8_t*)0x7fff001fee8c = t671;
    *(uint8_t*)0x7fff001fee8b = t672;
    *(uint8_t*)0x7fff001fee8a = t673;
    *(uint8_t*)0x7fff001fee89 = t674;
    *(uint64_t*)0x7fff001fee88 = v10829;

    // 0x14218970e: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t675;
    *(uint8_t*)0x7fff001fee96 = t676;
    *(uint8_t*)0x7fff001fee95 = t677;
    *(uint8_t*)0x7fff001fee94 = t678;
    *(uint8_t*)0x7fff001fee93 = t679;
    *(uint8_t*)0x7fff001fee92 = t680;
    *(uint8_t*)0x7fff001fee91 = t681;
    *(uint64_t*)0x7fff001fee90 = v10842;

    // 0x14218971a: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t682;
    *(uint8_t*)0x7fff001feece = t683;
    *(uint8_t*)0x7fff001feecd = t684;
    *(uint8_t*)0x7fff001feecc = t685;
    *(uint8_t*)0x7fff001feecb = t686;
    *(uint8_t*)0x7fff001feeca = t687;
    *(uint8_t*)0x7fff001feec9 = t688;
    *(uint64_t*)0x7fff001feec8 = v10855;

    // 0x142189722: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t689;
    *(uint8_t*)0x7fff001feeee = t690;
    *(uint8_t*)0x7fff001feeed = t691;
    *(uint8_t*)0x7fff001feeec = t692;
    *(uint8_t*)0x7fff001feeeb = t693;
    *(uint8_t*)0x7fff001feeea = t694;
    *(uint8_t*)0x7fff001feee9 = t695;
    *(uint64_t*)0x7fff001feee8 = v9899;

    // 0x14218972e: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t696;
    *(uint8_t*)0x7fff001fef2e = t697;
    *(uint8_t*)0x7fff001fef2d = t698;
    *(uint8_t*)0x7fff001fef2c = t699;
    *(uint8_t*)0x7fff001fef2b = t700;
    *(uint8_t*)0x7fff001fef2a = t701;
    *(uint8_t*)0x7fff001fef29 = t702;
    *(uint64_t*)0x7fff001fef28 = v10879;

    // 0x142189736: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t703;
    *(uint8_t*)0x7fff001fef36 = t704;
    *(uint8_t*)0x7fff001fef35 = t705;
    *(uint8_t*)0x7fff001fef34 = t706;
    *(uint8_t*)0x7fff001fef33 = t707;
    *(uint8_t*)0x7fff001fef32 = t708;
    *(uint8_t*)0x7fff001fef31 = t709;
    *(uint64_t*)0x7fff001fef30 = v10600;

    // 0x14218973e: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t710;
    *(uint8_t*)0x7fff001fef46 = t711;
    *(uint8_t*)0x7fff001fef45 = t712;
    *(uint8_t*)0x7fff001fef44 = t713;
    *(uint8_t*)0x7fff001fef43 = t714;
    *(uint8_t*)0x7fff001fef42 = t715;
    *(uint8_t*)0x7fff001fef41 = t716;
    *(uint64_t*)0x7fff001fef40 = v10703;

    // 0x142189746: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t717;
    *(uint8_t*)0x7fff001fef96 = t718;
    *(uint8_t*)0x7fff001fef95 = t719;
    *(uint8_t*)0x7fff001fef94 = t720;
    *(uint8_t*)0x7fff001fef93 = t721;
    *(uint8_t*)0x7fff001fef92 = t722;
    *(uint8_t*)0x7fff001fef91 = t723;
    *(uint64_t*)0x7fff001fef90 = v10721;

    // 0x14218974e: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t724;
    *(uint8_t*)0x7fff001fef9e = t725;
    *(uint8_t*)0x7fff001fef9d = t726;
    *(uint8_t*)0x7fff001fef9c = t727;
    *(uint8_t*)0x7fff001fef9b = t728;
    *(uint8_t*)0x7fff001fef9a = t729;
    *(uint8_t*)0x7fff001fef99 = t730;
    *(uint64_t*)0x7fff001fef98 = v10763;

    // 0x14218976c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10965;

    // 0x142189816: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t731;
    *(uint8_t*)0x7fff001fefde = t732;
    *(uint8_t*)0x7fff001fefdd = t733;
    *(uint8_t*)0x7fff001fefdc = t734;
    *(uint8_t*)0x7fff001fefdb = t735;
    *(uint8_t*)0x7fff001fefda = t736;
    *(uint8_t*)0x7fff001fefd9 = t737;
    *(uint64_t*)0x7fff001fefd8 = v11144;

    // 0x14218983f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11187;

    // 0x14041c452: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14041c457;

    // 0x14041c45f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14041c463;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t738;
    *(uint8_t*)0x7fff001feff6 = t739;
    *(uint8_t*)0x7fff001feff5 = t740;
    *(uint8_t*)0x7fff001feff4 = t741;
    *(uint8_t*)0x7fff001feff3 = t742;
    *(uint8_t*)0x7fff001feff2 = t743;
    *(uint8_t*)0x7fff001feff1 = t744;
    *(uint64_t*)0x7fff001feff0 = v11484;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t745;
    *(uint8_t*)0x7fff001fefee = t746;
    *(uint8_t*)0x7fff001fefed = t747;
    *(uint8_t*)0x7fff001fefec = t748;
    *(uint8_t*)0x7fff001fefeb = t749;
    *(uint8_t*)0x7fff001fefea = t750;
    *(uint8_t*)0x7fff001fefe9 = t751;
    *(uint64_t*)0x7fff001fefe8 = v11492;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t752;
    *(uint8_t*)0x7fff001fefe6 = t753;
    *(uint8_t*)0x7fff001fefe5 = t754;
    *(uint8_t*)0x7fff001fefe4 = t755;
    *(uint8_t*)0x7fff001fefe3 = t756;
    *(uint8_t*)0x7fff001fefe2 = t757;
    *(uint8_t*)0x7fff001fefe1 = t758;
    *(uint64_t*)0x7fff001fefe0 = v11524;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t759;
    *(uint8_t*)0x7fff001fefde = t760;
    *(uint8_t*)0x7fff001fefdd = t761;
    *(uint8_t*)0x7fff001fefdc = t762;
    *(uint8_t*)0x7fff001fefdb = t763;
    *(uint8_t*)0x7fff001fefda = t764;
    *(uint8_t*)0x7fff001fefd9 = t765;
    *(uint64_t*)0x7fff001fefd8 = v11522;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
