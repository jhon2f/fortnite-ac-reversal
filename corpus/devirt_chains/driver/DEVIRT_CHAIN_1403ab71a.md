# Devirtualized pseudocode — chain driver_1403ab71a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ab71a` |
| seed | `0xffe8ad6a9a6eac2c` |
| insns_emulated | `4000` |
| expected_insns | `3559` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1417ee933` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3621 |
| raw mem_writes | 3040 |
| stmts after lifting | 6661 |
| constant-only writes before fold | 4388 |
| constant-only writes after fold  | 4388 |
| byte-stores coalesced | 302 |
| stmts killed by DCE | 3457 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xd1a8ca323888a623
   rcx = 0xf
   rdx = 0x242947064fbc3f41
   r12 = 0x0
   r13 = 0x551f91bcf6cf7f67
   rsp = 0x7fff001fed38
   rip = 0x1417ee937
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2831)
    t2 = zext<?>(v2834)
    t3 = zext<?>(v2842)
    t4 = zext<?>(v2845)
    t5 = (v2853 >> 0x1d)
    t6 = zext<?>(v2875)
    t7 = zext<?>(v2878)
    t8 = zext<?>(v2894)
    t9 = zext<?>(v2918)
   t10 = (v2895 << 0x1d)
   t11 = (v2846 | v2926)
   t12 = (v2940 >> 0x3a)
   t13 = concat(extract<63:8>(v2942), (extract<7:0>(v2942) + zext<?>(v2951)))
   t14 = zext<?>(v2966)
   t15 = (v2967 << 0x3a)
   t16 = (v2933 & v2976)
   t17 = (v2978 - v2985)
   t18 = (v2987 + v2969)
   t19 = (v8343 ^ v8339)
   t20 = (v8345 * v8339)
   t21 = (v8356 >> 0x3c)
   t22 = (v8365 >> 0x20)
   t23 = (v8367 >> (zext<64>(extract<7:0>(v8358)) & 0x3f))
   t24 = (v8383 ^ v8381)
   t25 = (v8385 * v8381)
   t26 = (v8396 >> 0x3c)
   t27 = (v8405 >> 0x20)
   t28 = (v8407 >> (zext<64>(extract<7:0>(v8398)) & 0x3f))
   t29 = (v8374 ^ v8352)
   t30 = (v8421 * v8339)
   t31 = (v8414 ^ v8392)
   t32 = (v8432 * v8381)
   t33 = (v8439 ^ v8428)
   t34 = (v8450 + v8443)
   t35 = (v8462 ^ v8460)
   t36 = (v8464 * v8460)
   t37 = (v8475 >> 0x3c)
   t38 = (v8484 >> 0x20)
   t39 = (v8486 >> (zext<64>(extract<7:0>(v8477)) & 0x3f))
   t40 = (v8493 ^ v8471)
   t41 = (v8500 * v8460)
   t42 = (v8507 ^ v8428)
   t43 = (v8518 ^ v8511)
   t44 = (v8529 ^ v8527)
   t45 = (v8531 * v8527)
   t46 = (v8542 >> 0x3c)
   t47 = (v8551 >> 0x20)
   t48 = (v8553 >> (zext<64>(extract<7:0>(v8544)) & 0x3f))
   t49 = (v8560 ^ v8538)
   t50 = (v8567 * v8527)
   t51 = (v8574 ^ v8428)
   t52 = (v8585 ^ v8578)
   t53 = (v8587 | v8520)
   t54 = concat(0x0, ((v8612 == 1) ? 0x1 : 0x0))
   t55 = (v8341 ^ v8616)
   t56 = (v8618 * v8616)
   t57 = (v8629 >> 0x3c)
   t58 = (v8638 >> 0x20)
   t59 = (v8640 >> (zext<64>(extract<7:0>(v8631)) & 0x3f))
   t60 = (v8647 ^ v8625)
   t61 = (v8654 * v8616)
   t62 = (v8661 ^ v8428)
   t63 = concat(0x0, ((v8687 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v8733)
   t65 = (v8452 * v8734)
   t66 = (v8809 - v8781)
   t67 = (v8831 - v8823)
   t68 = (v8841 + v8833)
   t69 = -(v8983)
   t70 = (v9006 - v8885)
   t71 = (v9027 + v9008)
   t72 = (v10773 + v9086)
   t73 = (v10775 + v10830)
   t74 = (v11482 - v11484)
   t75 = (v11486 + v11467)
   t76 = (v11520 + v11512)
   t77 = (v11923 - v11484)
   t78 = (v11957 + v11949)
   t79 = (v12110 + v12068)
   t80 = (v12473 + v12453)
   t81 = (v12513 + v12505)
   t82 = (v12626 - v12628)
   t83 = (v12630 + v11467)
   t84 = (v12711 + v12703)
   t85 = (v12721 + v2903)
   t86 = (v12773 + v12771)
   t87 = -(v12862)
   t88 = (v13173 * v13169)
   t89 = (v13214 * v13208)
   t90 = (v13208 * v13220)
   t91 = (v13222 + v13175)
   t92 = (v13270 * v13212)
   t93 = (v13272 + v13216)
   t94 = (v13507 + v13276)
   t95 = (v13509 + v13503)
   t96 = (v13220 * v13212)
   t97 = (v13567 + v13571)
   t98 = (v13212 & v13638)
   t99 = (v13647 | v13640)
  t100 = (v13649 * v13656)
  t101 = (v13670 + v13658)
  t102 = -(v14824)
  t103 = -(v14838)
  t104 = -(v15264)
  t105 = (v15587 - v15597)
  t106 = (v15591 - v15613)
  t107 = (v15593 - v15613)
  t108 = (v15775 * v15777)
  t109 = (v15792 * v15777)
  t110 = (v15805 * v15803)
  t111 = (v15807 + v15779)
  t112 = (v15799 * v15773)
  t113 = (v15851 * v15777)
  t114 = (v15853 + v15819)
  t115 = (v15981 + v15857)
  t116 = (v15988 + v15972)
  t117 = (v15777 * v15803)
  t118 = (v16004 + v15819)
  t119 = concat(extract<63:8>(v16274), 0x0)
  t120 = (v16333 + v15857)
  t121 = (v16340 + v16350)
  t122 = (v16528 - v16499)
  t123 = (v16575 + v16499)
  t124 = (v17114 * v17116)
  t125 = (v17122 * v17116)
  t126 = (v17128 + v17124)
  t127 = (v17142 + v17150)
  t128 = (v17158 + v17166)
  t129 = (v17174 + v17150)
  t130 = (v17166 + v17188)
  t131 = (v17216 + v17208)
  t132 = (v17230 + v17150)
  t133 = (v17118 + v3088)
  t134 = (v17314 + v17306)
  t135 = (v17316 + v12798)
  t136 = zext<?>(v17377)
  t137 = zext<?>(v17380)
  t138 = zext<?>(v17388)
  t139 = zext<?>(v17391)
  t140 = (v17399 >> 0x17)
  t141 = zext<?>(v17421)
  t142 = zext<?>(v17424)
  t143 = zext<?>(v17440)
  t144 = zext<?>(v17451)
  t145 = (v17441 << 0x17)
  t146 = (v17392 | v17459)
  t147 = (v17473 >> 0x2e)
  t148 = zext<?>(v17490)
  t149 = (v17491 << 0x2e)
  t150 = (v17466 & v17506)
  t151 = (v17508 | v17499)
  t152 = concat(extract<63:8>(v17425), 0x0)
  t153 = (v17589 - v17515)
  t154 = (v19008 ^ v19004)
  t155 = (v19010 * v19004)
  t156 = (v19021 >> 0x3c)
  t157 = (v19030 >> 0x20)
  t158 = (v19032 >> (zext<64>(extract<7:0>(v19023)) & 0x3f))
  t159 = (v19039 ^ v19017)
  t160 = (v19058 * v19004)
  t161 = (v19071 ^ v19069)
  t162 = (v19073 * v19069)
  t163 = (v19084 >> 0x3c)
  t164 = (v19093 >> 0x20)
  t165 = (v19095 >> (zext<64>(extract<7:0>(v19086)) & 0x3f))
  t166 = (v19102 ^ v19080)
  t167 = (v19109 * v19069)
  t168 = (v19116 ^ v19065)
  t169 = (v19129 ^ v19127)
  t170 = (v19133 * v19127)
  t171 = (v19144 >> 0x3c)
  t172 = (v19153 >> 0x20)
  t173 = (v19155 >> (zext<64>(extract<7:0>(v19146)) & 0x3f))
  t174 = (v19169 ^ v19120)
  t175 = (v19162 ^ v19140)
  t176 = (v19178 * v19127)
  t177 = (v19185 ^ v19065)
  t178 = (v19196 ^ v19189)
  t179 = (v19198 | v19171)
  t180 = concat(0x0, ((v19285 == 1) ? 0x1 : 0x0))
  t181 = (v19302 ^ v19300)
  t182 = (v19306 * v19300)
  t183 = (v19317 >> 0x3c)
  t184 = (v19326 >> 0x20)
  t185 = (v19328 >> (zext<64>(extract<7:0>(v19319)) & 0x3f))
  t186 = (v19335 ^ v19313)
  t187 = (v19342 * v19300)
  t188 = (v19349 ^ v19065)
  t189 = (v19367 ^ v19360)
  t190 = concat(0x0, ((v19381 == 1) ? 0x1 : 0x0))
  t191 = (v19304 ^ v19396)
  t192 = (v19398 * v19396)
  t193 = (v19409 >> 0x3c)
  t194 = (v19418 >> 0x20)
  t195 = (v19420 >> (zext<64>(extract<7:0>(v19411)) & 0x3f))
  t196 = (v19427 ^ v19405)
  t197 = (v19443 * v19396)
  t198 = (v19450 ^ v19065)
  t199 = (v19454 - v19050)
  t200 = (v19481 ^ v19477)
  t201 = (v19483 * v19477)
  t202 = (v19494 >> 0x3c)
  t203 = (v19503 >> 0x20)
  t204 = (v19505 >> (zext<64>(extract<7:0>(v19496)) & 0x3f))
  t205 = (v19519 + v19469)
  t206 = (v19512 ^ v19490)
  t207 = (v19529 * v19477)
  t208 = (v19542 ^ v19540)
  t209 = (v19544 * v19540)
  t210 = (v19555 >> 0x3c)
  t211 = (v19564 >> 0x20)
  t212 = (v19566 >> (zext<64>(extract<7:0>(v19557)) & 0x3f))
  t213 = (v19573 ^ v19551)
  t214 = (v19580 * v19540)
  t215 = (v19536 ^ v19587)
  t216 = (v19598 ^ v19591)
  t217 = (v19609 ^ v19607)
  t218 = (v19611 * v19607)
  t219 = (v19622 >> 0x3c)
  t220 = (v19631 >> 0x20)
  t221 = (v19633 >> (zext<64>(extract<7:0>(v19624)) & 0x3f))
  t222 = (v19640 ^ v19618)
  t223 = (v19647 * v19607)
  t224 = (v19654 ^ v19587)
  t225 = (v19665 ^ v19658)
  t226 = (v19667 | v19600)
  t227 = concat(extract<63:8>(v19313), ((v19731 == 1) ? 0x1 : 0x0))
  t228 = (v19737 ^ v19735)
  t229 = (v19739 * v19735)
  t230 = (v19750 >> 0x3c)
  t231 = (v19759 >> 0x20)
  t232 = (v19761 >> (zext<64>(extract<7:0>(v19752)) & 0x3f))
  t233 = concat(extract<63:8>(v19313), 0x0)
  t234 = (v19768 ^ v19746)
  t235 = (v19782 * v19735)
  t236 = (v19789 ^ v19587)
  t237 = concat(0x0, ((v19815 == 1) ? 0x1 : 0x0))
  t238 = (v19479 ^ v19821)
  t239 = (v19823 * v19821)
  t240 = (v19834 >> 0x3c)
  t241 = (v19843 >> 0x20)
  t242 = (v19845 >> (zext<64>(extract<7:0>(v19836)) & 0x3f))
  t243 = (v19852 ^ v19830)
  t244 = (v19868 * v19821)
  t245 = (v19875 ^ v19587)
  t246 = (v19879 - v19050)
  t247 = (v19918 + v19910)
  t248 = (v19691 + v17964)
  t249 = (v19944 + v19936)
  t250 = zext<?>(v19992)
  t251 = zext<?>(v19997)
  t252 = zext<?>(v20007)
  t253 = zext<?>(v20010)
  t254 = (v20018 >> 0x17)
  t255 = zext<?>(v20029)
  t256 = zext<?>(v20032)
  t257 = zext<?>(v20076)
  t258 = (v20077 << 0x17)
  t259 = (v20011 | v20087)
  t260 = (v20020 >> 0x2e)
  t261 = zext<?>(v20117)
  t262 = zext<?>(v20128)
  t263 = (v20183 << 0x2e)
  t264 = (v20094 & v20198)
  t265 = (v20200 | v20191)
  t266 = (v20223 - v20207)
  t267 = (v20284 - v20207)
  t268 = (v20375 - v20343)
  t269 = (v20439 - v20308)
  t270 = (v20449 + v20441)
  t271 = (v20516 - v20518)
  t272 = (v20537 | v19280)
  t273 = concat(extract<63:8>(v20539), ((v20544 == 0) ? 0x1 : 0x0))
  t274 = concat(extract<63:8>(v20539), (((v20544 == 0) ? 0x1 : 0x0) | 0x1))
  t275 = concat(extract<63:8>(v20539), ((((v20544 == 0) ? 0x1 : 0x0) | 0x1) & 0xa9))
  t276 = zext<?>(v20563)
  t277 = (v20566 * v20520)
  t278 = (v20573 + v20518)
  t279 = (v20593 * v20589)
  t280 = (v20595 + v20587)
  t281 = (v20607 * v20587)
  t282 = (v20613 * v20589)
  t283 = (v20609 + v20615)
  t284 = (v21004 - v20997)
  t285 = (v21047 + v17964)
  t286 = (v21248 + v20869)
  t287 = (v22694 + v22702)
  t288 = (v22683 + v22717)
  t289 = (v23074 - v23081)
  t290 = (v22694 - v22717)
  t291 = (v23097 + v23052)
  t292 = (v23127 + v23119)
  t293 = (v22717 + v22690)
  t294 = (v23153 + v23145)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<31:0>(v2792)
  t380 = (v2831 & 0x1fffffff)
  t381 = extract<31:0>((0x101 + v2792))
  t382 = (v2842 & 0x1fffffff)
  t383 = extract<63:56>(v2792)
  t384 = extract<55:48>(v2792)
  t385 = extract<47:40>(v2792)
  t386 = extract<39:32>(v2792)
  t387 = extract<31:24>(v2792)
  t388 = extract<23:16>(v2792)
  t389 = extract<15:8>(v2792)
  t390 = extract<31:0>(v2868)
  t391 = (v2875 & 0x1fffffff)
  t392 = (v2845 - v2834)
  t393 = (extract<31:0>(v2868) + zext<?>(v2888))
  t394 = (v2894 & 0x1fffffff)
  t395 = (v2918 - v2878)
  t396 = (extract<7:0>(v2942) + zext<?>(v2951))
  t397 = zext<?>(v2965)
  t398 = extract<63:56>(v3032)
  t399 = extract<55:48>(v3032)
  t400 = extract<47:40>(v3032)
  t401 = extract<39:32>(v3032)
  t402 = extract<31:24>(v3032)
  t403 = extract<23:16>(v3032)
  t404 = extract<15:8>(v3032)
  t405 = extract<63:56>(v3049)
  t406 = extract<55:48>(v3049)
  t407 = extract<47:40>(v3049)
  t408 = extract<39:32>(v3049)
  t409 = extract<31:24>(v3049)
  t410 = extract<23:16>(v3049)
  t411 = extract<15:8>(v3049)
  t412 = extract<63:56>(v3114)
  t413 = extract<55:48>(v3114)
  t414 = extract<47:40>(v3114)
  t415 = extract<39:32>(v3114)
  t416 = extract<31:24>(v3114)
  t417 = extract<23:16>(v3114)
  t418 = extract<15:8>(v3114)
  t419 = extract<63:56>(v3127)
  t420 = extract<55:48>(v3127)
  t421 = extract<47:40>(v3127)
  t422 = extract<39:32>(v3127)
  t423 = extract<31:24>(v3127)
  t424 = extract<23:16>(v3127)
  t425 = extract<15:8>(v3127)
  t426 = extract<63:56>(v3140)
  t427 = extract<55:48>(v3140)
  t428 = extract<47:40>(v3140)
  t429 = extract<39:32>(v3140)
  t430 = extract<31:24>(v3140)
  t431 = extract<23:16>(v3140)
  t432 = extract<15:8>(v3140)
  t433 = extract<63:56>(v3153)
  t434 = extract<55:48>(v3153)
  t435 = extract<47:40>(v3153)
  t436 = extract<39:32>(v3153)
  t437 = extract<31:24>(v3153)
  t438 = extract<23:16>(v3153)
  t439 = extract<15:8>(v3153)
  t440 = (v8665 - v8672)
  t441 = (extract<31:0>(v8689) & extract<31:0>(v8614))
  t442 = extract<63:56>(v8734)
  t443 = extract<55:48>(v8734)
  t444 = extract<47:40>(v8734)
  t445 = extract<39:32>(v8734)
  t446 = extract<31:24>(v8733)
  t447 = extract<23:16>(v8733)
  t448 = extract<15:8>(v8733)
  t449 = extract<63:56>(v8885)
  t450 = extract<55:48>(v8885)
  t451 = extract<47:40>(v8885)
  t452 = extract<39:32>(v8885)
  t453 = extract<31:24>(v8885)
  t454 = extract<23:16>(v8885)
  t455 = extract<15:8>(v8885)
  t456 = extract<63:56>(v8985)
  t457 = extract<55:48>(v8985)
  t458 = extract<47:40>(v8985)
  t459 = extract<39:32>(v8985)
  t460 = extract<31:24>(v8985)
  t461 = extract<23:16>(v8985)
  t462 = extract<15:8>(v8985)
  t463 = extract<63:56>(v9008)
  t464 = extract<55:48>(v9008)
  t465 = extract<47:40>(v9008)
  t466 = extract<39:32>(v9008)
  t467 = extract<31:24>(v9008)
  t468 = extract<23:16>(v9008)
  t469 = extract<15:8>(v9008)
  t470 = extract<63:56>(v9086)
  t471 = extract<55:48>(v9086)
  t472 = extract<47:40>(v9086)
  t473 = extract<39:32>(v9086)
  t474 = extract<31:24>(v9086)
  t475 = extract<23:16>(v9086)
  t476 = extract<15:8>(v9086)
  t477 = extract<63:56>(v12798)
  t478 = extract<55:48>(v12798)
  t479 = extract<47:40>(v12798)
  t480 = extract<39:32>(v12798)
  t481 = extract<31:24>(v12798)
  t482 = extract<23:16>(v12798)
  t483 = extract<15:8>(v12798)
  t484 = extract<63:56>(v13150)
  t485 = extract<55:48>(v13150)
  t486 = extract<47:40>(v13150)
  t487 = extract<39:32>(v13150)
  t488 = extract<31:24>(v13150)
  t489 = extract<23:16>(v13150)
  t490 = extract<15:8>(v13150)
  t491 = extract<63:56>(v13736)
  t492 = extract<55:48>(v13736)
  t493 = extract<47:40>(v13736)
  t494 = extract<39:32>(v13736)
  t495 = extract<31:24>(v13736)
  t496 = extract<23:16>(v13736)
  t497 = extract<15:8>(v13736)
  t498 = extract<63:56>(v15422)
  t499 = extract<55:48>(v15422)
  t500 = extract<47:40>(v15422)
  t501 = extract<39:32>(v15422)
  t502 = extract<31:24>(v15422)
  t503 = extract<23:16>(v15422)
  t504 = extract<15:8>(v15422)
  t505 = extract<63:56>(v16047)
  t506 = extract<55:48>(v16047)
  t507 = extract<47:40>(v16047)
  t508 = extract<39:32>(v16047)
  t509 = extract<31:24>(v16047)
  t510 = extract<23:16>(v16047)
  t511 = extract<15:8>(v16047)
  t512 = extract<63:56>(v16209)
  t513 = extract<55:48>(v16209)
  t514 = extract<47:40>(v16209)
  t515 = extract<39:32>(v16209)
  t516 = extract<31:24>(v16209)
  t517 = extract<23:16>(v16209)
  t518 = extract<15:8>(v16209)
  t519 = extract<63:56>(v16222)
  t520 = extract<55:48>(v16222)
  t521 = extract<47:40>(v16222)
  t522 = extract<39:32>(v16222)
  t523 = extract<31:24>(v16222)
  t524 = extract<23:16>(v16222)
  t525 = extract<15:8>(v16222)
  t526 = extract<63:56>(v16235)
  t527 = extract<55:48>(v16235)
  t528 = extract<47:40>(v16235)
  t529 = extract<39:32>(v16235)
  t530 = extract<31:24>(v16235)
  t531 = extract<23:16>(v16235)
  t532 = extract<15:8>(v16235)
  t533 = extract<63:56>(v16274)
  t534 = extract<55:48>(v16274)
  t535 = extract<47:40>(v16274)
  t536 = extract<39:32>(v16274)
  t537 = extract<31:24>(v16274)
  t538 = extract<23:16>(v16274)
  t539 = extract<15:8>(v16274)
  t540 = extract<63:56>(v15765)
  t541 = extract<55:48>(v15765)
  t542 = extract<47:40>(v15765)
  t543 = extract<39:32>(v15765)
  t544 = extract<31:24>(v15765)
  t545 = extract<23:16>(v15765)
  t546 = extract<15:8>(v15765)
  t547 = extract<63:56>(v16437)
  t548 = extract<55:48>(v16437)
  t549 = extract<47:40>(v16437)
  t550 = extract<39:32>(v16437)
  t551 = extract<31:24>(v16437)
  t552 = extract<23:16>(v16437)
  t553 = extract<15:8>(v16437)
  t554 = extract<63:56>(v16579)
  t555 = extract<55:48>(v16579)
  t556 = extract<47:40>(v16579)
  t557 = extract<39:32>(v16579)
  t558 = extract<31:24>(v16579)
  t559 = extract<23:16>(v16579)
  t560 = extract<15:8>(v16579)
  t561 = extract<63:56>(v17342)
  t562 = extract<55:48>(v17342)
  t563 = extract<47:40>(v17342)
  t564 = extract<39:32>(v17342)
  t565 = extract<31:24>(v17342)
  t566 = extract<23:16>(v17342)
  t567 = extract<15:8>(v17342)
  t568 = extract<31:0>(v17369)
  t569 = (v17377 & 0x7fffff)
  t570 = extract<31:0>((0xd8 + v17369))
  t571 = (v17388 & 0x7fffff)
  t572 = extract<63:56>(v17369)
  t573 = extract<55:48>(v17369)
  t574 = extract<47:40>(v17369)
  t575 = extract<39:32>(v17369)
  t576 = extract<31:24>(v17369)
  t577 = extract<23:16>(v17369)
  t578 = extract<15:8>(v17369)
  t579 = extract<31:0>(v17414)
  t580 = (v17421 & 0x7fffff)
  t581 = (v17391 - v17380)
  t582 = (extract<31:0>(v17414) + zext<?>(v17434))
  t583 = (v17440 & 0x7fffff)
  t584 = (v17451 - v17424)
  t585 = (extract<31:0>(v17475) + zext<?>(v17484))
  t586 = extract<63:56>(v17964)
  t587 = extract<55:48>(v17964)
  t588 = extract<47:40>(v17964)
  t589 = extract<39:32>(v17964)
  t590 = extract<31:24>(v17964)
  t591 = extract<23:16>(v17964)
  t592 = extract<15:8>(v17964)
  t593 = extract<63:56>(v17977)
  t594 = extract<55:48>(v17977)
  t595 = extract<47:40>(v17977)
  t596 = extract<39:32>(v17977)
  t597 = extract<31:24>(v17977)
  t598 = extract<23:16>(v17977)
  t599 = extract<15:8>(v17977)
  t600 = extract<63:56>(v17990)
  t601 = extract<55:48>(v17990)
  t602 = extract<47:40>(v17990)
  t603 = extract<39:32>(v17990)
  t604 = extract<31:24>(v17990)
  t605 = extract<23:16>(v17990)
  t606 = extract<15:8>(v17990)
  t607 = extract<63:56>(v18018)
  t608 = extract<55:48>(v18018)
  t609 = extract<47:40>(v18018)
  t610 = extract<39:32>(v18018)
  t611 = extract<31:24>(v18018)
  t612 = extract<23:16>(v18018)
  t613 = extract<15:8>(v18018)
  t614 = extract<63:56>(v18031)
  t615 = extract<55:48>(v18031)
  t616 = extract<47:40>(v18031)
  t617 = extract<39:32>(v18031)
  t618 = extract<31:24>(v18031)
  t619 = extract<23:16>(v18031)
  t620 = extract<15:8>(v18031)
  t621 = extract<63:56>(v18044)
  t622 = extract<55:48>(v18044)
  t623 = extract<47:40>(v18044)
  t624 = extract<39:32>(v18044)
  t625 = extract<31:24>(v18044)
  t626 = extract<23:16>(v18044)
  t627 = extract<15:8>(v18044)
  t628 = extract<63:56>(v18057)
  t629 = extract<55:48>(v18057)
  t630 = extract<47:40>(v18057)
  t631 = extract<39:32>(v18057)
  t632 = extract<31:24>(v18057)
  t633 = extract<23:16>(v18057)
  t634 = extract<15:8>(v18057)
  t635 = extract<63:56>(v18070)
  t636 = extract<55:48>(v18070)
  t637 = extract<47:40>(v18070)
  t638 = extract<39:32>(v18070)
  t639 = extract<31:24>(v18070)
  t640 = extract<23:16>(v18070)
  t641 = extract<15:8>(v18070)
  t642 = extract<63:56>(v19280)
  t643 = extract<55:48>(v19280)
  t644 = extract<47:40>(v19280)
  t645 = extract<39:32>(v19280)
  t646 = extract<31:24>(v19280)
  t647 = extract<23:16>(v19280)
  t648 = extract<15:8>(v19280)
  t649 = extract<63:56>(v19376)
  t650 = extract<55:48>(v19376)
  t651 = extract<47:40>(v19376)
  t652 = extract<39:32>(v19376)
  t653 = extract<31:24>(v19376)
  t654 = extract<23:16>(v19376)
  t655 = extract<15:8>(v19376)
  t656 = (v19793 - v19800)
  t657 = extract<63:56>(v19971)
  t658 = extract<55:48>(v19971)
  t659 = extract<47:40>(v19971)
  t660 = extract<39:32>(v19971)
  t661 = extract<31:24>(v19971)
  t662 = extract<23:16>(v19971)
  t663 = extract<15:8>(v19971)
  t664 = extract<31:0>(v19990)
  t665 = (v19992 & 0x7fffff)
  t666 = (v20007 & 0x7fffff)
  t667 = extract<31:0>(v20022)
  t668 = (v20029 & 0x7fffff)
  t669 = extract<31:0>(v20101)
  t670 = (v20076 & 0x7fffff)
  t671 = extract<63:56>(v20356)
  t672 = extract<55:48>(v20356)
  t673 = extract<47:40>(v20356)
  t674 = extract<39:32>(v20356)
  t675 = extract<31:24>(v20356)
  t676 = extract<23:16>(v20356)
  t677 = extract<15:8>(v20356)
  t678 = ((((v20544 == 0) ? 0x1 : 0x0) | 0x1) & 0xa9)
  t679 = zext<?>(v20562)
  t680 = extract<63:56>(v20869)
  t681 = extract<55:48>(v20869)
  t682 = extract<47:40>(v20869)
  t683 = extract<39:32>(v20869)
  t684 = extract<31:24>(v20869)
  t685 = extract<23:16>(v20869)
  t686 = extract<15:8>(v20869)
  t687 = extract<63:56>(v20882)
  t688 = extract<55:48>(v20882)
  t689 = extract<47:40>(v20882)
  t690 = extract<39:32>(v20882)
  t691 = extract<31:24>(v20882)
  t692 = extract<23:16>(v20882)
  t693 = extract<15:8>(v20882)
  t694 = extract<63:56>(v20577)
  t695 = extract<55:48>(v20577)
  t696 = extract<47:40>(v20577)
  t697 = extract<39:32>(v20577)
  t698 = extract<31:24>(v20577)
  t699 = extract<23:16>(v20577)
  t700 = extract<15:8>(v20577)
  t701 = extract<63:56>(v20658)
  t702 = extract<55:48>(v20658)
  t703 = extract<47:40>(v20658)
  t704 = extract<39:32>(v20658)
  t705 = extract<31:24>(v20658)
  t706 = extract<23:16>(v20658)
  t707 = extract<15:8>(v20658)
  t708 = extract<63:56>(v21063)
  t709 = extract<55:48>(v21063)
  t710 = extract<47:40>(v21063)
  t711 = extract<39:32>(v21063)
  t712 = extract<31:24>(v21063)
  t713 = extract<23:16>(v21063)
  t714 = extract<15:8>(v21063)
  t715 = extract<63:56>(v21326)
  t716 = extract<55:48>(v21326)
  t717 = extract<47:40>(v21326)
  t718 = extract<39:32>(v21326)
  t719 = extract<31:24>(v21326)
  t720 = extract<23:16>(v21326)
  t721 = extract<15:8>(v21326)
  t722 = extract<63:56>(v21302)
  t723 = extract<55:48>(v21302)
  t724 = extract<47:40>(v21302)
  t725 = extract<39:32>(v21302)
  t726 = extract<31:24>(v21302)
  t727 = extract<23:16>(v21302)
  t728 = extract<15:8>(v21302)
  t729 = extract<63:56>(v21324)
  t730 = extract<55:48>(v21324)
  t731 = extract<47:40>(v21324)
  t732 = extract<39:32>(v21324)
  t733 = extract<31:24>(v21324)
  t734 = extract<23:16>(v21324)
  t735 = extract<15:8>(v21324)
  t736 = extract<63:56>(v21310)
  t737 = extract<55:48>(v21310)
  t738 = extract<47:40>(v21310)
  t739 = extract<39:32>(v21310)
  t740 = extract<31:24>(v21310)
  t741 = extract<23:16>(v21310)
  t742 = extract<15:8>(v21310)
  t743 = extract<63:56>(v21342)
  t744 = extract<55:48>(v21342)
  t745 = extract<47:40>(v21342)
  t746 = extract<39:32>(v21342)
  t747 = extract<31:24>(v21342)
  t748 = extract<23:16>(v21342)
  t749 = extract<15:8>(v21342)
  t750 = extract<63:56>(v21332)
  t751 = extract<55:48>(v21332)
  t752 = extract<47:40>(v21332)
  t753 = extract<39:32>(v21332)
  t754 = extract<31:24>(v21332)
  t755 = extract<23:16>(v21332)
  t756 = extract<15:8>(v21332)
  t757 = extract<63:56>(v21340)
  t758 = extract<55:48>(v21340)
  t759 = extract<47:40>(v21340)
  t760 = extract<39:32>(v21340)
  t761 = extract<31:24>(v21340)
  t762 = extract<23:16>(v21340)
  t763 = extract<15:8>(v21340)
  t764 = extract<63:56>(v21552)
  t765 = extract<55:48>(v21552)
  t766 = extract<47:40>(v21552)
  t767 = extract<39:32>(v21552)
  t768 = extract<31:24>(v21552)
  t769 = extract<23:16>(v21552)
  t770 = extract<15:8>(v21552)
  t771 = extract<63:56>(v21543)
  t772 = extract<55:48>(v21543)
  t773 = extract<47:40>(v21543)
  t774 = extract<39:32>(v21543)
  t775 = extract<31:24>(v21543)
  t776 = extract<23:16>(v21543)
  t777 = extract<15:8>(v21543)
  t778 = extract<63:56>(v21534)
  t779 = extract<55:48>(v21534)
  t780 = extract<47:40>(v21534)
  t781 = extract<39:32>(v21534)
  t782 = extract<31:24>(v21534)
  t783 = extract<23:16>(v21534)
  t784 = extract<15:8>(v21534)
  t785 = extract<63:56>(v21549)
  t786 = extract<55:48>(v21549)
  t787 = extract<47:40>(v21549)
  t788 = extract<39:32>(v21549)
  t789 = extract<31:24>(v21549)
  t790 = extract<23:16>(v21549)
  t791 = extract<15:8>(v21549)
  t792 = extract<63:56>(v21555)
  t793 = extract<55:48>(v21555)
  t794 = extract<47:40>(v21555)
  t795 = extract<39:32>(v21555)
  t796 = extract<31:24>(v21555)
  t797 = extract<23:16>(v21555)
  t798 = extract<15:8>(v21555)
  t799 = extract<63:56>(v21537)
  t800 = extract<55:48>(v21537)
  t801 = extract<47:40>(v21537)
  t802 = extract<39:32>(v21537)
  t803 = extract<31:24>(v21537)
  t804 = extract<23:16>(v21537)
  t805 = extract<15:8>(v21537)
  t806 = extract<63:56>(v21903)
  t807 = extract<55:48>(v21903)
  t808 = extract<47:40>(v21903)
  t809 = extract<39:32>(v21903)
  t810 = extract<31:24>(v21903)
  t811 = extract<23:16>(v21903)
  t812 = extract<15:8>(v21903)
  t813 = extract<63:56>(v21540)
  t814 = extract<55:48>(v21540)
  t815 = extract<47:40>(v21540)
  t816 = extract<39:32>(v21540)
  t817 = extract<31:24>(v21540)
  t818 = extract<23:16>(v21540)
  t819 = extract<15:8>(v21540)
  t820 = extract<63:56>(v22702)
  t821 = extract<55:48>(v22702)
  t822 = extract<47:40>(v22702)
  t823 = extract<39:32>(v22702)
  t824 = extract<31:24>(v22702)
  t825 = extract<23:16>(v22702)
  t826 = extract<15:8>(v22702)
  t827 = extract<63:56>(v22952)
  t828 = extract<55:48>(v22952)
  t829 = extract<47:40>(v22952)
  t830 = extract<39:32>(v22952)
  t831 = extract<31:24>(v22952)
  t832 = extract<23:16>(v22952)
  t833 = extract<15:8>(v22952)
  t834 = extract<63:56>(v22965)
  t835 = extract<55:48>(v22965)
  t836 = extract<47:40>(v22965)
  t837 = extract<39:32>(v22965)
  t838 = extract<31:24>(v22965)
  t839 = extract<23:16>(v22965)
  t840 = extract<15:8>(v22965)
  t841 = extract<63:56>(v22978)
  t842 = extract<55:48>(v22978)
  t843 = extract<47:40>(v22978)
  t844 = extract<39:32>(v22978)
  t845 = extract<31:24>(v22978)
  t846 = extract<23:16>(v22978)
  t847 = extract<15:8>(v22978)
  t848 = extract<63:56>(v22991)
  t849 = extract<55:48>(v22991)
  t850 = extract<47:40>(v22991)
  t851 = extract<39:32>(v22991)
  t852 = extract<31:24>(v22991)
  t853 = extract<23:16>(v22991)
  t854 = extract<15:8>(v22991)
  t855 = extract<63:56>(v23167)
  t856 = extract<55:48>(v23167)
  t857 = extract<47:40>(v23167)
  t858 = extract<39:32>(v23167)
  t859 = extract<31:24>(v23167)
  t860 = extract<23:16>(v23167)
  t861 = extract<15:8>(v23167)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023bc64: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141481d4b: mov rbp, rsp
    rbp = v2770;

    // 0x141481d55: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141481d5d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141481d90: mov eax, esi
    rax = t1;

    // 0x141481d92: and eax, r8d
    rax = t2;

    // 0x141481d95: lea ecx, [rsi + 0x101]
    rcx = t3;

    // 0x141481d9b: and ecx, r8d
    rcx = t4;

    // 0x141481d9e: mov rdx, rsi
    rdx = v2792;

    // 0x141481da1: mov rdi, rsi
    rdi = v2792;

    // 0x141481dab: shr rdx, 0x1d
    rdx = t5;

    // 0x141481daf: mov esi, edx
    rsi = t6;

    // 0x141481db1: and esi, r8d
    rsi = t7;

    // 0x141481db6: adc edx, 0
    rdx = t8;

    // 0x141481db9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141481dc4: mov eax, edx
    rax = t8;

    // 0x141481dc6: and eax, r8d
    rax = t9;

    // 0x141481dc9: shl rdx, 0x1d
    rdx = t10;

    // 0x141481dcd: or rcx, rdx
    rcx = t11;

    // 0x141481dd0: mov rdx, rdi
    rdx = v2855;

    // 0x141481dd3: shr rdx, 0x3a
    rdx = t12;

    // 0x141481dd9: adc dl, 0
    rdx = t13;

    // 0x141481ddc: movzx eax, dl
    rax = t14;

    // 0x141481ddf: shl rax, 0x3a
    rax = t15;

    // 0x141481ded: and rcx, rdx
    rcx = t16;

    // 0x141481df7: sub rcx, rbx
    rcx = t17;

    // 0x141481dfa: add rcx, rax
    rcx = t18;

    // 0x141481e21: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141481e31: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141481e49: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141481e55: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141481e64: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141481e73: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141481e82: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141481e91: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141481ea0: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141481ebd: mov rdi, rcx
    rdi = v3166;

    // 0x141481ec0: mov r10, rcx
    r10 = v3166;

    // 0x141481ec3: xor rdi, rsi
    rdi = v3168;

    // 0x141481eca: mov rcx, rdi
    rcx = v3181;

    // 0x141481ed1: mov r8, rdi
    r8 = v3181;

    // 0x141481ee8: mov r9, r10
    r9 = v3172;

    // 0x141481eeb: xor r9, rdx
    r9 = v3217;

    // 0x141481ef2: mov rcx, r9
    rcx = v3228;

    // 0x141481ef9: mov rdi, r9
    rdi = v3228;

    // 0x141481f11: mov rdx, r8
    rdx = v3257;

    // 0x141481f1e: mov r8, r10
    r8 = v3172;

    // 0x141481f25: xor r8, rsi
    r8 = v3281;

    // 0x141481f2c: mov rcx, r8
    rcx = v3303;

    // 0x141481f33: mov r9, r8
    r9 = v3303;

    // 0x141481f8c: mov r9, r10
    r9 = v3172;

    // 0x141481f8f: xor r9, r8
    r9 = v3416;

    // 0x141481f96: mov rcx, r9
    rcx = v3427;

    // 0x141481f9d: mov r10, r9
    r10 = v3427;

    // 0x141482007: mov r8, r15
    r8 = v3088;

    // 0x14148200d: mov r15, rdx
    r15 = v3530;

    // 0x141482028: add rax, rsi
    rax = v3381;

    // 0x14148202f: add rcx, rsi
    rcx = v3381;

    // 0x141482036: add rdi, rsi
    rdi = v3381;

    // 0x141482074: mov rsi, r10
    rsi = v3684;

    // 0x14148208e: mov rdi, rcx
    rdi = v3748;

    // 0x141482095: or r14, rdi
    r14 = v3699;

    // 0x141482098: mov rdi, r10
    rdi = v3684;

    // 0x1414820cf: mov r11, rdx
    r11 = v3678;

    // 0x1414820d2: xor r11, r8
    r11 = v3828;

    // 0x1414820d9: mov rcx, r11
    rcx = v3839;

    // 0x1414820e0: mov rax, r11
    rax = v3839;

    // 0x1414820e7: shr rax, cl
    rax = v3854;

    // 0x1414820ea: or r14, rdi
    r14 = v3821;

    // 0x1414820fe: mov r8, rdx
    r8 = v3678;

    // 0x141482101: xor r8, rdi
    r8 = v3886;

    // 0x141482108: mov rcx, r8
    rcx = v3897;

    // 0x14148210f: mov r11, r8
    r11 = v3897;

    // 0x141482120: mov r8, r15
    r8 = v3577;

    // 0x14148214b: mov r11, rdx
    r11 = v3678;

    // 0x141482155: xor r11, rdi
    r11 = v3978;

    // 0x14148215c: mov rcx, r11
    rcx = v4000;

    // 0x141482163: mov r15, r11
    r15 = v4000;

    // 0x141482196: mov r11, rdx
    r11 = v3678;

    // 0x141482199: xor r11, rdi
    r11 = v4063;

    // 0x1414821a0: mov rcx, r11
    rcx = v4074;

    // 0x1414821a7: mov r15, r11
    r15 = v4074;

    // 0x1414821e0: mov r15, r10
    r15 = v3684;

    // 0x1414821e3: xor r15, rax
    r15 = v4146;

    // 0x1414821ea: mov rcx, r15
    rcx = v4157;

    // 0x1414821f1: mov r11, r15
    r11 = v4157;

    // 0x141482213: mov r12, r10
    r12 = v3684;

    // 0x141482216: xor r12, rax
    r12 = v4197;

    // 0x14148221d: mov rcx, r12
    rcx = v4219;

    // 0x141482224: mov r15, r12
    r15 = v4219;

    // 0x14148224d: mov rdx, rax
    rdx = v4290;

    // 0x14148225e: mov r13, r10
    r13 = v3684;

    // 0x141482261: xor r13, r11
    r13 = v4305;

    // 0x141482268: mov rcx, r13
    rcx = v4316;

    // 0x14148226f: mov r12, r13
    r12 = v4316;

    // 0x1414822a5: mov rax, r10
    rax = v3684;

    // 0x1414822af: xor rax, r11
    rax = v4391;

    // 0x1414822b6: mov rcx, rax
    rcx = v4413;

    // 0x1414822bd: mov r12, rax
    r12 = v4413;

    // 0x141482317: mov r11, qword ptr [rbp - 0x30]
    r11 = v3172;

    // 0x141482344: mov r11, rcx
    r11 = v4602;

    // 0x141482347: mov r15, rcx
    r15 = v4602;

    // 0x14148234a: xor r11, rdi
    r11 = v4604;

    // 0x141482351: mov rcx, r11
    rcx = v4617;

    // 0x141482358: mov rdx, r11
    rdx = v4617;

    // 0x141482373: mov r11, r15
    r11 = v4608;

    // 0x141482376: mov r12, r15
    r12 = v4608;

    // 0x141482379: xor r11, rdi
    r11 = v4657;

    // 0x141482380: mov rcx, r11
    rcx = v4670;

    // 0x141482387: mov r15, r11
    r15 = v4670;

    // 0x1414823ba: mov r15, r12
    r15 = v4661;

    // 0x1414823bd: mov r13, r12
    r13 = v4661;

    // 0x1414823c4: xor r15, r11
    r15 = v4742;

    // 0x1414823cb: mov rcx, r15
    rcx = v4766;

    // 0x1414823d2: mov r12, r15
    r12 = v4766;

    // 0x141482417: mov r11, r13
    r11 = v4746;

    // 0x14148241a: xor r11, rdi
    r11 = v4862;

    // 0x141482421: mov rcx, r11
    rcx = v4873;

    // 0x141482428: mov r15, r11
    r15 = v4873;

    // 0x14148246a: imul r8, r9
    r8 = v3939;

    // 0x141482471: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2827;

    // 0x141482491: or r14, rsi
    r14 = v4992;

    // 0x141482499: mov rax, qword ptr [rbp - 0x28]
    rax = v3768;

    // 0x1414824c9: mov r11, rbx
    r11 = v5058;

    // 0x1414824cc: xor r11, r10
    r11 = v5078;

    // 0x1414824d3: mov rcx, r11
    rcx = v5089;

    // 0x1414824da: mov rsi, r11
    rsi = v5089;

    // 0x1414824e4: or r14, r8
    r14 = v5071;

    // 0x1414824f8: mov r10, rbx
    r10 = v5058;

    // 0x1414824fb: xor r10, r8
    r10 = v5136;

    // 0x141482502: mov rcx, r10
    rcx = v5147;

    // 0x141482509: mov r11, r10
    r11 = v5147;

    // 0x141482552: mov r8, rbx
    r8 = v5058;

    // 0x141482555: xor r8, rsi
    r8 = v5240;

    // 0x14148255c: mov rcx, r8
    rcx = v5251;

    // 0x141482563: mov r10, r8
    r10 = v5251;

    // 0x14148256a: shr r10, cl
    r10 = v5266;

    // 0x141482591: mov r13, rsi
    r13 = v5326;

    // 0x1414825a5: mov r8, rbx
    r8 = v5058;

    // 0x1414825a8: xor r8, rsi
    r8 = v5341;

    // 0x1414825af: mov rcx, r8
    rcx = v5352;

    // 0x1414825b6: mov r10, r8
    r10 = v5352;

    // 0x1414825f1: or rcx, r9
    rcx = v5431;

    // 0x1414825fb: imul rax, rcx
    rax = v5189;

    // 0x14148261f: mov rax, qword ptr [rbp - 0x38]
    rax = v3075;

    // 0x14148263e: mov r8, r10
    r8 = v5472;

    // 0x141482641: xor r8, rdi
    r8 = v5522;

    // 0x141482648: mov rcx, r8
    rcx = v5533;

    // 0x14148264f: mov rsi, r8
    rsi = v5533;

    // 0x14148267e: mov r8, r10
    r8 = v5472;

    // 0x141482681: xor r8, rdi
    r8 = v5594;

    // 0x141482688: mov rcx, r8
    rcx = v5605;

    // 0x14148268f: mov rdx, r8
    rdx = v5605;

    // 0x1414826ba: mov r8, r10
    r8 = v5472;

    // 0x1414826bd: mov rax, r10
    rax = v5472;

    // 0x1414826c7: xor r8, rsi
    r8 = v5661;

    // 0x1414826ce: mov rcx, r8
    rcx = v5685;

    // 0x1414826d5: mov r10, r8
    r10 = v5685;

    // 0x1414826f8: or rcx, rdi
    rcx = v5654;

    // 0x141482709: mov r8, rax
    r8 = v5665;

    // 0x14148270c: xor r8, rdi
    r8 = v5757;

    // 0x141482713: mov rcx, r8
    rcx = v5768;

    // 0x14148271a: mov r10, r8
    r10 = v5768;

    // 0x14148274c: mov rax, rbx
    rax = v5058;

    // 0x141482757: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3678;

    // 0x14148275e: mov rdx, rcx
    rdx = v5867;

    // 0x141482771: mov r8, rbx
    r8 = v5058;

    // 0x14148278f: mov rdx, rcx
    rdx = v5867;

    // 0x1414827a3: mov rdi, rdx
    rdi = v5939;

    // 0x1414827cd: mov r9, r8
    r9 = v6032;

    // 0x1414827d7: mov rdx, rbx
    rdx = v5058;

    // 0x14148283d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4290;

    // 0x141482854: mov r9, rsi
    r9 = v6218;

    // 0x141482870: mov rdi, rcx
    rdi = v6305;

    // 0x141482879: or rsi, rdi
    rsi = v6315;

    // 0x141482883: sbb rax, rax
    rax = v6344;

    // 0x14148288d: or rsi, rax
    rsi = v6354;

    // 0x14148289a: mov rdi, rsi
    rdi = v6368;

    // 0x14148289d: xor rdi, rax
    rdi = v6375;

    // 0x1414828a4: mov rcx, rdi
    rcx = v6386;

    // 0x1414828ab: mov r9, rdi
    r9 = v6386;

    // 0x1414828c6: xor rsi, rax
    rsi = v6426;

    // 0x1414828cd: mov rcx, rsi
    rcx = v6435;

    // 0x1414828d4: mov rdi, rsi
    rdi = v6435;

    // 0x141482909: mov rax, r12
    rax = v6504;

    // 0x14148294b: mov rsi, r12
    rsi = v6504;

    // 0x141482967: mov r9, rax
    r9 = v6660;

    // 0x1414829a8: mov rcx, r9
    rcx = v6769;

    // 0x1414829b5: mov r9, qword ptr [rbp - 0x48]
    r9 = v6514;

    // 0x1414829ca: mov r13, qword ptr [rbp - 0x28]
    r13 = v5058;

    // 0x1414829d2: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3678;

    // 0x1414829ef: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5939;

    // 0x141482a1b: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5871;

    // 0x141482a28: mov rsi, r10
    rsi = v6974;

    // 0x141482a5b: mov r10, r11
    r10 = v7027;

    // 0x141482a65: mov rcx, r10
    rcx = v7045;

    // 0x141482a6c: mov r8, r10
    r8 = v7045;

    // 0x141482a80: mov rbx, r11
    rbx = v7027;

    // 0x141482a8a: mov rcx, rbx
    rcx = v7085;

    // 0x141482a91: mov r15, rbx
    r15 = v7085;

    // 0x141482ac3: mov r10, r11
    r10 = v7027;

    // 0x141482acd: mov rcx, r10
    rcx = v7163;

    // 0x141482ad4: mov rbx, r10
    rbx = v7163;

    // 0x141482b09: mov rcx, r11
    rcx = v7235;

    // 0x141482b10: mov r10, r11
    r10 = v7235;

    // 0x141482b69: mov rax, qword ptr [rbp - 0xb8]
    rax = v5472;

    // 0x141482b75: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5058;

    // 0x141482ba0: mov rax, qword ptr [rbp - 0xa0]
    rax = v5901;

    // 0x141482bb2: mov rsi, rax
    rsi = v7481;

    // 0x141482bdf: mov r15, r9
    r15 = v7458;

    // 0x141482cc5: mov r9, rdx
    r9 = v7854;

    // 0x141482ccf: mov rcx, r9
    rcx = v7872;

    // 0x141482cd6: mov rax, r9
    rax = v7872;

    // 0x141482cf1: mov r10, rdx
    r10 = v7854;

    // 0x141482cfb: mov rcx, r10
    rcx = v7923;

    // 0x141482d02: mov rsi, r10
    rsi = v7923;

    // 0x141482d20: mov r11, rdx
    r11 = v7854;

    // 0x141482d2a: mov rcx, r11
    rcx = v7981;

    // 0x141482d31: mov r9, r11
    r9 = v7981;

    // 0x141482d63: mov rcx, rdx
    rcx = v8046;

    // 0x141482d6a: mov r10, rdx
    r10 = v8046;

    // 0x141482da3: mov r12, qword ptr [rbp - 0x10]
    r12 = v5849;

    // 0x141482ddd: or rcx, qword ptr [rbp - 0xe8]
    rcx = v5438;

    // 0x141482e04: or rcx, rax
    rcx = v8229;

    // 0x141482e07: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v5564;

    // 0x141482e0f: mov rax, qword ptr [rbp - 0x38]
    rax = v3075;

    // 0x141482e24: mov rdx, rax
    rdx = v8311;

    // 0x141482e41: mov r8, qword ptr [rbp - 0x100]
    r8 = v2792;

    // 0x141482e48: mov rdi, r8
    rdi = v8341;

    // 0x141482e4b: xor rdi, rdx
    rdi = t19;

    // 0x141482e4e: imul rdi, rdx
    rdi = t20;

    // 0x141482e52: mov rcx, rdi
    rcx = v8352;

    // 0x141482e55: shr rcx, 0x3c
    rcx = t21;

    // 0x141482e59: mov rsi, rdi
    rsi = v8352;

    // 0x141482e5c: shr rsi, 0x20
    rsi = t22;

    // 0x141482e60: shr rsi, cl
    rsi = t23;

    // 0x141482e6d: mov r10, r8
    r10 = v8341;

    // 0x141482e70: xor r10, r9
    r10 = t24;

    // 0x141482e73: imul r10, r9
    r10 = t25;

    // 0x141482e77: mov rcx, r10
    rcx = v8392;

    // 0x141482e7a: shr rcx, 0x3c
    rcx = t26;

    // 0x141482e7e: mov r11, r10
    r11 = v8392;

    // 0x141482e81: shr r11, 0x20
    r11 = t27;

    // 0x141482e85: shr r11, cl
    r11 = t28;

    // 0x141482e88: xor rsi, rdi
    rsi = t29;

    // 0x141482e8b: imul rsi, rdx
    rsi = t30;

    // 0x141482e8f: xor r11, r10
    r11 = t31;

    // 0x141482e92: imul r11, r9
    r11 = t32;

    // 0x141482e96: xor r11, rsi
    r11 = t33;

    // 0x141482ea3: add rdx, r11
    rdx = t34;

    // 0x141482eb0: mov r9, r8
    r9 = v8341;

    // 0x141482eb3: xor r9, rdi
    r9 = t35;

    // 0x141482eb6: imul r9, rdi
    r9 = t36;

    // 0x141482eba: mov rcx, r9
    rcx = v8471;

    // 0x141482ebd: shr rcx, 0x3c
    rcx = t37;

    // 0x141482ec1: mov r10, r9
    r10 = v8471;

    // 0x141482ec4: shr r10, 0x20
    r10 = t38;

    // 0x141482ec8: shr r10, cl
    r10 = t39;

    // 0x141482ecb: xor r10, r9
    r10 = t40;

    // 0x141482ece: imul r10, rdi
    r10 = t41;

    // 0x141482ed2: xor r10, rsi
    r10 = t42;

    // 0x141482edf: xor r9, r10
    r9 = t43;

    // 0x141482eec: mov r10, r8
    r10 = v8341;

    // 0x141482eef: xor r10, rdi
    r10 = t44;

    // 0x141482ef2: imul r10, rdi
    r10 = t45;

    // 0x141482ef6: mov rcx, r10
    rcx = v8538;

    // 0x141482ef9: shr rcx, 0x3c
    rcx = t46;

    // 0x141482efd: mov r11, r10
    r11 = v8538;

    // 0x141482f00: shr r11, 0x20
    r11 = t47;

    // 0x141482f04: shr r11, cl
    r11 = t48;

    // 0x141482f07: xor r11, r10
    r11 = t49;

    // 0x141482f0a: imul r11, rdi
    r11 = t50;

    // 0x141482f0e: xor r11, rsi
    r11 = t51;

    // 0x141482f1b: xor rcx, r11
    rcx = t52;

    // 0x141482f1e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2827;

    // 0x141482f28: or rcx, r9
    rcx = t53;

    // 0x141482f2b: sete dil
    rdi = t54;

    // 0x141482f39: xor r8, r9
    r8 = t55;

    // 0x141482f3c: imul r8, r9
    r8 = t56;

    // 0x141482f40: mov rcx, r8
    rcx = v8625;

    // 0x141482f43: shr rcx, 0x3c
    rcx = t57;

    // 0x141482f47: mov r10, r8
    r10 = v8625;

    // 0x141482f4a: shr r10, 0x20
    r10 = t58;

    // 0x141482f4e: shr r10, cl
    r10 = t59;

    // 0x141482f51: xor r10, r8
    r10 = t60;

    // 0x141482f54: imul r10, r9
    r10 = t61;

    // 0x141482f58: xor r10, rsi
    r10 = t62;

    // 0x141482f6b: sete r8b
    r8 = t63;

    // 0x141482f79: mov r9, qword ptr [rbp - 0x30]
    r9 = v3172;

    // 0x141482f7d: xor r9, rsi
    r9 = v8691;

    // 0x141482f84: mov rcx, r9
    rcx = v8702;

    // 0x141482f8b: mov r10, r9
    r10 = v8702;

    // 0x141482f99: and r8d, edi
    r8 = t64;

    // 0x141482fb8: imul rdx, r8
    rdx = t65;

    // 0x141482fbc: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x141482fc2: mov rsi, rbx
    rsi = v8594;

    // 0x141482fd5: sub rax, rdx
    rax = t66;

    // 0x141482fdc: add rax, rdx
    rax = v8781;

    // 0x141482fdf: mov rcx, r10
    rcx = v8763;

    // 0x141482fe2: sub rcx, rax
    rcx = t67;

    // 0x141482fef: add rdx, rcx
    rdx = t68;

    // 0x141482ff2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3503;

    // 0x141482ffc: mov r8, rbx
    r8 = v8594;

    // 0x141483003: add rdx, rax
    rdx = v8823;

    // 0x141483006: mov rdi, rdx
    rdi = v8877;

    // 0x141483013: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4661;

    // 0x141483017: xor rdx, rax
    rdx = v8887;

    // 0x14148301e: mov rcx, rdx
    rcx = v8898;

    // 0x141483025: mov rsi, rdx
    rsi = v8898;

    // 0x141483057: mov rax, rdi
    rax = v8885;

    // 0x14148305a: neg rax
    rax = t69;

    // 0x14148305d: mov rcx, rax
    rcx = v8985;

    // 0x141483067: mov rax, rsi
    rax = v8938;

    // 0x14148306a: sub rax, rdi
    rax = t70;

    // 0x14148307e: add rsi, rax
    rsi = t71;

    // 0x14148309b: sub rcx, rsi
    rcx = v8993;

    // 0x1414830a5: mov rcx, r11
    rcx = v8731;

    // 0x1414830a8: mov r15, r11
    r15 = v8731;

    // 0x1414830b6: mov r9, r11
    r9 = v8731;

    // 0x141483103: mov rax, qword ptr [rbp - 0x20]
    rax = v7462;

    // 0x14148315e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9116;

    // 0x141483169: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v7564;

    // 0x141483184: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9251;

    // 0x14148319c: mov rdx, rdi
    rdx = v9391;

    // 0x1414831ac: mov rsi, rdx
    rsi = v9489;

    // 0x1414831af: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v8731;

    // 0x1414831f7: mov r13, qword ptr [rbp - 0xa8]
    r13 = v8152;

    // 0x141483211: or r11, r14
    r11 = v9633;

    // 0x141483228: or r11, rax
    r11 = v9649;

    // 0x141483235: mov rsi, r11
    rsi = v9665;

    // 0x141483238: xor rsi, rax
    rsi = v9672;

    // 0x14148323f: mov rcx, rsi
    rcx = v9683;

    // 0x141483246: mov r14, rsi
    r14 = v9683;

    // 0x14148325a: mov r9, r11
    r9 = v9665;

    // 0x14148325d: xor r9, rdi
    r9 = v9712;

    // 0x141483264: mov rcx, r9
    rcx = v9723;

    // 0x14148326b: mov r15, r9
    r15 = v9723;

    // 0x14148329d: mov rdi, r11
    rdi = v9665;

    // 0x1414832a0: xor rdi, rsi
    rdi = v9790;

    // 0x1414832a7: mov rcx, rdi
    rcx = v9801;

    // 0x1414832ae: mov r9, rdi
    r9 = v9801;

    // 0x1414832dc: xor r11, rax
    r11 = v9864;

    // 0x1414832e3: mov rcx, r11
    rcx = v9873;

    // 0x1414832ea: mov rdi, r11
    rdi = v9873;

    // 0x141483317: mov rcx, r13
    rcx = v9601;

    // 0x141483321: mov r14, rcx
    r14 = v9963;

    // 0x141483324: mov rax, qword ptr [rbp - 0x28]
    rax = v5058;

    // 0x14148332a: mov r13, rbx
    r13 = v9498;

    // 0x141483354: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5901;

    // 0x14148336a: mov rax, r10
    rax = v10032;

    // 0x14148337b: mov r9, rax
    r9 = v10080;

    // 0x141483399: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9370;

    // 0x1414833a5: or r8, rdi
    r8 = v10142;

    // 0x1414833b5: or r8, rcx
    r8 = v10166;

    // 0x1414833c2: mov rdi, r8
    rdi = v10180;

    // 0x1414833c5: xor rdi, rsi
    rdi = v10187;

    // 0x1414833cc: mov rcx, rdi
    rcx = v10198;

    // 0x1414833d3: mov r10, rdi
    r10 = v10198;

    // 0x1414833ea: mov r11, r8
    r11 = v10180;

    // 0x1414833ed: xor r11, r9
    r11 = v10234;

    // 0x1414833f4: mov rcx, r11
    rcx = v10245;

    // 0x1414833fb: mov rdi, r11
    rdi = v10245;

    // 0x14148341d: mov r9, r8
    r9 = v10180;

    // 0x141483420: xor r9, rsi
    r9 = v10296;

    // 0x141483427: mov rcx, r9
    rcx = v10307;

    // 0x14148342e: mov r11, r9
    r11 = v10307;

    // 0x141483469: xor r8, r9
    r8 = v10379;

    // 0x141483470: mov rcx, r8
    rcx = v10388;

    // 0x141483477: mov r10, r8
    r10 = v10388;

    // 0x14148349f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6841;

    // 0x1414834bb: mov rcx, rdi
    rcx = v10465;

    // 0x141483515: mov rsi, rdx
    rsi = v10662;

    // 0x141483518: xor rsi, rax
    rsi = v10669;

    // 0x14148351f: mov rcx, rsi
    rcx = v10680;

    // 0x141483526: mov rdi, rsi
    rdi = v10680;

    // 0x141483541: mov rsi, rdx
    rsi = v10662;

    // 0x141483544: xor rsi, rax
    rsi = v10720;

    // 0x14148354b: mov rcx, rsi
    rcx = v10731;

    // 0x141483552: mov r8, rsi
    r8 = v10731;

    // 0x141483563: mov r9, r8
    r9 = v10767;

    // 0x141483570: add rax, qword ptr [rbp - 0x88]
    rax = t72;

    // 0x141483581: mov rsi, rdx
    rsi = v10662;

    // 0x141483584: xor rsi, r10
    rsi = v10783;

    // 0x14148358b: mov rcx, rsi
    rcx = v10794;

    // 0x141483592: mov r8, rsi
    r8 = v10794;

    // 0x1414835a9: add rax, r9
    rax = t73;

    // 0x1414835cf: mov r8, rdx
    r8 = v10662;

    // 0x1414835d2: xor r8, rsi
    r8 = v10886;

    // 0x1414835d9: mov rcx, r8
    rcx = v10897;

    // 0x1414835e0: mov r9, r8
    r9 = v10897;

    // 0x1414835f1: mov r15, qword ptr [rbp - 0x50]
    r15 = v2827;

    // 0x141483619: xor rdx, rsi
    rdx = v10972;

    // 0x141483620: mov rcx, rdx
    rcx = v10981;

    // 0x141483627: mov r9, rdx
    r9 = v10981;

    // 0x141483659: mov rdi, r13
    rdi = v9982;

    // 0x14148365c: xor rdi, rsi
    rdi = v11047;

    // 0x141483663: mov rcx, rdi
    rcx = v11058;

    // 0x14148366a: mov rdx, rdi
    rdx = v11058;

    // 0x14148368f: mov rdi, r13
    rdi = v9982;

    // 0x141483692: xor rdi, rsi
    rdi = v11123;

    // 0x141483699: mov rcx, rdi
    rcx = v11134;

    // 0x1414836a0: mov r8, rdi
    r8 = v11134;

    // 0x1414836d5: mov r8, r13
    r8 = v9982;

    // 0x1414836d8: xor r8, rsi
    r8 = v11204;

    // 0x1414836df: mov rcx, r8
    rcx = v11215;

    // 0x1414836e6: mov r9, r8
    r9 = v11215;

    // 0x141483717: mov r9, r13
    r9 = v9982;

    // 0x14148371a: xor r9, r8
    r9 = v11281;

    // 0x141483721: mov rcx, r9
    rcx = v11292;

    // 0x141483728: mov r10, r9
    r10 = v11292;

    // 0x141483760: mov r8, r13
    r8 = v9982;

    // 0x141483763: xor r8, rsi
    r8 = v11372;

    // 0x14148376a: mov rcx, r8
    rcx = v11383;

    // 0x141483771: mov r9, r8
    r9 = v11383;

    // 0x14148378f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2794;

    // 0x14148379c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8938;

    // 0x1414837ad: mov rcx, r9
    rcx = v11430;

    // 0x1414837b0: mov r14, qword ptr [rbp - 0xd0]
    r14 = v8885;

    // 0x1414837b7: sub rcx, r14
    rcx = t74;

    // 0x1414837ba: add rcx, rdx
    rcx = t75;

    // 0x1414837bd: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9071;

    // 0x1414837c4: sub rcx, r12
    rcx = v11494;

    // 0x1414837c7: sub rcx, rax
    rcx = v11504;

    // 0x1414837d4: add rdx, rcx
    rdx = t76;

    // 0x1414837e1: mov r13, qword ptr [rbp - 0x178]
    r13 = v3101;

    // 0x1414837e8: mov rdi, r13
    rdi = v11532;

    // 0x1414837eb: xor rdi, rsi
    rdi = v11530;

    // 0x1414837f2: mov rcx, rdi
    rcx = v11543;

    // 0x1414837f9: mov r8, rdi
    r8 = v11543;

    // 0x141483810: mov r10, r13
    r10 = v11532;

    // 0x141483813: xor r10, r9
    r10 = v11579;

    // 0x14148381a: mov rcx, r10
    rcx = v11590;

    // 0x141483821: mov rdi, r10
    rdi = v11590;

    // 0x141483843: mov r9, r13
    r9 = v11532;

    // 0x141483846: xor r9, rsi
    r9 = v11641;

    // 0x14148384d: mov rcx, r9
    rcx = v11652;

    // 0x141483854: mov r10, r9
    r10 = v11652;

    // 0x14148389e: mov rdi, r13
    rdi = v11532;

    // 0x1414838a1: xor rdi, rsi
    rdi = v11748;

    // 0x1414838a8: mov rcx, rdi
    rcx = v11759;

    // 0x1414838af: mov r9, rdi
    r9 = v11759;

    // 0x1414838d9: mov r10, rsi
    r10 = v11830;

    // 0x1414838e6: mov rdi, r13
    rdi = v11532;

    // 0x1414838e9: xor rdi, rsi
    rdi = v11834;

    // 0x1414838f0: mov rcx, rdi
    rcx = v11845;

    // 0x1414838f7: mov r9, rdi
    r9 = v11845;

    // 0x14148391c: mov rcx, r9
    rcx = v11905;

    // 0x14148391f: sub rcx, r14
    rcx = t77;

    // 0x141483922: sub rcx, r12
    rcx = v11925;

    // 0x141483925: sub rcx, rax
    rcx = v11933;

    // 0x141483928: sub rcx, rdx
    rcx = v11941;

    // 0x141483935: add r8, rcx
    r8 = t78;

    // 0x141483938: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5472;

    // 0x14148393f: mov rcx, r13
    rcx = v11967;

    // 0x141483946: add rcx, qword ptr [rbp - 0x30]
    rcx = v3172;

    // 0x14148394a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4516;

    // 0x141483955: or rsi, rcx
    rsi = v11978;

    // 0x141483965: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4568;

    // 0x141483970: or rcx, rsi
    rcx = v12013;

    // 0x141483988: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9008;

    // 0x14148398f: sub rcx, r10
    rcx = v12042;

    // 0x141483992: sub rcx, rdx
    rcx = v12044;

    // 0x141483995: sub rcx, r8
    rcx = v12052;

    // 0x141483998: mov r9, rcx
    r9 = v12060;

    // 0x1414839a5: mov rdi, rbx
    rdi = v12029;

    // 0x1414839a8: xor rdi, rsi
    rdi = v12070;

    // 0x1414839af: mov rcx, rdi
    rcx = v12081;

    // 0x1414839b6: mov r14, rdi
    r14 = v12081;

    // 0x1414839ca: add r11, r9
    r11 = t79;

    // 0x1414839de: mov rdi, rbx
    rdi = v12029;

    // 0x1414839e1: xor rdi, rsi
    rdi = v12131;

    // 0x1414839e8: mov rcx, rdi
    rcx = v12142;

    // 0x1414839ef: mov r9, rdi
    r9 = v12142;

    // 0x141483a1a: mov r9, rbx
    r9 = v12029;

    // 0x141483a1d: xor r9, rdi
    r9 = v12198;

    // 0x141483a24: mov rcx, r9
    rcx = v12209;

    // 0x141483a2b: mov r15, r9
    r15 = v12209;

    // 0x141483a4c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8275;

    // 0x141483a5e: mov r12, qword ptr [rbp - 0x38]
    r12 = v9053;

    // 0x141483a7e: mov r9, rbx
    r9 = v12029;

    // 0x141483a81: xor r9, rsi
    r9 = v12309;

    // 0x141483a88: mov rcx, r9
    rcx = v12320;

    // 0x141483a8f: mov r15, r9
    r15 = v12320;

    // 0x141483aba: mov r9, rsi
    r9 = v12391;

    // 0x141483ac7: xor rbx, rsi
    rbx = v12395;

    // 0x141483ace: mov rcx, rbx
    rcx = v12404;

    // 0x141483ad5: mov r15, rbx
    r15 = v12404;

    // 0x141483af7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8985;

    // 0x141483afe: sub rcx, r10
    rcx = v12471;

    // 0x141483b01: add rcx, r15
    rcx = t80;

    // 0x141483b04: sub rcx, rdx
    rcx = v12481;

    // 0x141483b07: sub rcx, r8
    rcx = v12489;

    // 0x141483b0a: sub rcx, r11
    rcx = v12497;

    // 0x141483b17: add rbx, rcx
    rbx = t81;

    // 0x141483b23: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5326;

    // 0x141483b35: mov r14, rcx
    r14 = v12548;

    // 0x141483b42: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5058;

    // 0x141483b46: xor rdi, rsi
    rdi = v12557;

    // 0x141483b4d: mov rcx, rdi
    rcx = v12568;

    // 0x141483b54: mov r15, rdi
    r15 = v12568;

    // 0x141483b73: mov rcx, r15
    rcx = v12608;

    // 0x141483b76: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8885;

    // 0x141483b7d: sub rcx, rsi
    rcx = t82;

    // 0x141483b80: add rcx, qword ptr [rbp - 0x98]
    rcx = t83;

    // 0x141483b87: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v12638;

    // 0x141483b8e: sub rcx, rax
    rcx = v12646;

    // 0x141483b95: mov r15, r9
    r15 = v12435;

    // 0x141483b9c: sub rcx, rdx
    rcx = v12654;

    // 0x141483b9f: sub rcx, r8
    rcx = v12679;

    // 0x141483ba2: sub rcx, r11
    rcx = v12687;

    // 0x141483ba5: sub rcx, rbx
    rcx = v12695;

    // 0x141483bb2: add rax, rcx
    rax = t84;

    // 0x141483bb5: mov rcx, rsi
    rcx = v12628;

    // 0x141483bb8: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t85;

    // 0x141483bbf: add rcx, r10
    rcx = v12723;

    // 0x141483bc2: add rcx, rdx
    rcx = v12731;

    // 0x141483bc5: add rcx, r8
    rcx = v12739;

    // 0x141483bc8: add rcx, r11
    rcx = v12747;

    // 0x141483bcb: add rcx, rbx
    rcx = v12755;

    // 0x141483bce: mov rdx, rcx
    rdx = v12763;

    // 0x141483bdb: add rcx, rdx
    rcx = t86;

    // 0x141483be9: add rcx, rax
    rcx = v12775;

    // 0x141483bf3: mov rax, qword ptr [rbp - 0x1b8]
    rax = v7481;

    // 0x141483bfe: mov r9, qword ptr [rbp - 0x80]
    r9 = v7425;

    // 0x141483c02: or r9, rax
    r9 = v12819;

    // 0x141483c1a: or r9, rax
    r9 = v12837;

    // 0x141483c1d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8853;

    // 0x141483c21: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3032;

    // 0x141483c4c: add rcx, rsi
    rcx = v12862;

    // 0x141483c4f: mov r10, rax
    r10 = v12878;

    // 0x141483c52: sub r10, rsi
    r10 = t87;

    // 0x141483c55: lea rdx, [r10 + r9]
    rdx = v12892;

    // 0x141483c59: mov rdi, r12
    rdi = v12276;

    // 0x141483c64: add r9, r10
    r9 = v12892;

    // 0x141483c67: sub r9, rdi
    r9 = v12912;

    // 0x141483c6f: mov rbx, r9
    rbx = v12928;

    // 0x141483c72: sub rdx, rdi
    rdx = v12900;

    // 0x141483c75: sub rdx, r9
    rdx = v12934;

    // 0x141483c78: mov rsi, r13
    rsi = v11967;

    // 0x141483c7f: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3684;

    // 0x141483c8a: add rsi, r10
    rsi = v12892;

    // 0x141483c8d: add r9, r10
    r9 = v12892;

    // 0x141483c90: add rcx, rdi
    rcx = v12882;

    // 0x141483c93: sub rax, rdi
    rax = v12878;

    // 0x141483c96: sub rsi, rdi
    rsi = v12962;

    // 0x141483c99: sub r9, rdi
    r9 = v12970;

    // 0x141483ca1: sub rax, rdx
    rax = v12986;

    // 0x141483ca4: sub rax, rbx
    rax = v13014;

    // 0x141483ca7: sub rsi, rdx
    rsi = v12994;

    // 0x141483caa: sub rsi, rbx
    rsi = v13030;

    // 0x141483cad: sub r9, rdx
    r9 = v13002;

    // 0x141483cb0: sub r9, rbx
    r9 = v13046;

    // 0x141483cb3: add rbx, rcx
    rbx = v12978;

    // 0x141483cb6: add rbx, rdx
    rbx = v13062;

    // 0x141483cb9: mov r13, qword ptr [rbp - 0x68]
    r13 = v11876;

    // 0x141483cc1: sub rsi, rax
    rsi = v13038;

    // 0x141483cc4: sub r9, rax
    r9 = v13054;

    // 0x141483cc7: add rbx, rax
    rbx = v13070;

    // 0x141483ccf: sub r9, rsi
    r9 = v13092;

    // 0x141483cd2: add rbx, rsi
    rbx = v13100;

    // 0x141483cd5: or r14, r15
    r14 = v12666;

    // 0x141483ce0: add rbx, r9
    rbx = v13120;

    // 0x141483cf1: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3049;

    // 0x141483cf8: mov rcx, rdx
    rcx = v13171;

    // 0x141483cfb: imul rcx, rsi
    rcx = t88;

    // 0x141483cff: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3483;

    // 0x141483d17: or r10, r12
    r10 = v13197;

    // 0x141483d1a: mov rbx, r10
    rbx = v13199;

    // 0x141483d1d: imul rbx, rdx
    rbx = v13171;

    // 0x141483d21: mov r12, rdx
    r12 = v13171;

    // 0x141483d28: imul r8, rbx
    r8 = t89;

    // 0x141483d36: imul rbx, r11
    rbx = t90;

    // 0x141483d3a: add rbx, rcx
    rbx = t91;

    // 0x141483d5e: imul r9, r12
    r9 = t92;

    // 0x141483d62: add r9, r8
    r9 = t93;

    // 0x141483d74: mov rdi, rcx
    rdi = v13311;

    // 0x141483d84: or rdx, rdi
    rdx = v13321;

    // 0x141483d8e: sbb rcx, rcx
    rcx = v13352;

    // 0x141483da2: or rdx, rcx
    rdx = v13362;

    // 0x141483daf: mov r14, rdx
    r14 = v13378;

    // 0x141483db2: xor r14, rsi
    r14 = v13385;

    // 0x141483db9: mov rcx, r14
    rcx = v13396;

    // 0x141483dc0: mov rdi, r14
    rdi = v13396;

    // 0x141483dd7: xor rdx, r15
    rdx = v13432;

    // 0x141483dde: mov rcx, rdx
    rcx = v13441;

    // 0x141483de5: mov r14, rdx
    r14 = v13441;

    // 0x141483e22: add rax, r9
    rax = t94;

    // 0x141483e25: add rax, rcx
    rax = t95;

    // 0x141483e28: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8207;

    // 0x141483e2f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8275;

    // 0x141483e3c: mov r15, rsi
    r15 = v13531;

    // 0x141483e3f: mov rdi, rcx
    rdi = v13525;

    // 0x141483e47: mov r15, qword ptr [rbp - 0x10]
    r15 = v11094;

    // 0x141483e4f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11717;

    // 0x141483e53: or rcx, r13
    rcx = v13078;

    // 0x141483e56: imul r11, r12
    r11 = t96;

    // 0x141483e5a: sub r8, rax
    r8 = v13216;

    // 0x141483e5d: add r11, r8
    r11 = t97;

    // 0x141483e84: and r12, rdx
    r12 = t98;

    // 0x141483e8b: or rsi, r12
    rsi = t99;

    // 0x141483e98: imul rsi, rdi
    rsi = t100;

    // 0x141483e9c: sub r9, rax
    r9 = v13276;

    // 0x141483e9f: sub r9, r11
    r9 = v13662;

    // 0x141483ea2: add r9, rsi
    r9 = t101;

    // 0x141483ea5: add rax, rbx
    rax = v13226;

    // 0x141483ea8: sub r8, r11
    r8 = v13571;

    // 0x141483eab: add rax, r11
    rax = v13686;

    // 0x141483eae: mov r11, qword ptr [rbp - 0x30]
    r11 = v12278;

    // 0x141483eb6: sub r8, r9
    r8 = v13694;

    // 0x141483eb9: add rax, r9
    rax = v13702;

    // 0x141483ec1: add rax, r8
    rax = v13724;

    // 0x141483ed5: mov r12, qword ptr [rbp - 0x40]
    r12 = v2794;

    // 0x141483edc: mov rax, qword ptr [rbp - 0x210]
    rax = v3062;

    // 0x141483f00: imul r10, r8
    r10 = v13778;

    // 0x141483f2a: add r10, r9
    r10 = v13795;

    // 0x141483f3e: mov rax, qword ptr [rbp - 0xb8]
    rax = v5472;

    // 0x141483f45: mov r14, rax
    r14 = v13851;

    // 0x141483f48: xor r14, r15
    r14 = v13849;

    // 0x141483f4f: mov rcx, r14
    rcx = v13862;

    // 0x141483f56: mov rdi, r14
    rdi = v13862;

    // 0x141483f6d: xor rax, r14
    rax = v13898;

    // 0x141483f74: mov rcx, rax
    rcx = v13907;

    // 0x141483f7b: mov rsi, rax
    rsi = v13907;

    // 0x141483f82: shr rsi, cl
    rsi = v13922;

    // 0x141483fa3: mov r14, r10
    r14 = v13967;

    // 0x141483fa9: sub r14, r8
    r14 = v13975;

    // 0x141483fc1: sub r15, r8
    r15 = v14003;

    // 0x141483fc4: sub r15, r14
    r15 = v14011;

    // 0x141483fd1: mov r11, qword ptr [rbp - 0x28]
    r11 = v5058;

    // 0x141483fd5: mov rdi, r11
    rdi = v14029;

    // 0x141483fd8: xor rdi, rbx
    rdi = v14027;

    // 0x141483fdf: mov rcx, rdi
    rcx = v14040;

    // 0x141483fe6: mov rax, rdi
    rax = v14040;

    // 0x14148400e: mov rbx, r11
    rbx = v14029;

    // 0x141484011: xor rbx, rdi
    rbx = v14090;

    // 0x141484018: mov rcx, rbx
    rcx = v14101;

    // 0x14148401f: mov r15, rbx
    r15 = v14101;

    // 0x141484056: sub rax, r8
    rax = v14163;

    // 0x141484059: sub rax, r14
    rax = v14175;

    // 0x14148405c: sub rax, rsi
    rax = v14183;

    // 0x14148406c: add r9, r13
    r9 = v13805;

    // 0x14148406f: add r9, r8
    r9 = v14209;

    // 0x141484072: add r9, r14
    r9 = v14217;

    // 0x141484075: add r9, rsi
    r9 = v14225;

    // 0x14148408d: add rax, rcx
    rax = v14243;

    // 0x1414840db: mov r10, qword ptr [rbp - 0x58]
    r10 = v13234;

    // 0x1414840df: or r10, rdx
    r10 = v14344;

    // 0x1414840e2: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3101;

    // 0x1414840e9: sub rax, rdi
    rax = v14329;

    // 0x1414840ec: mov r12, qword ptr [rbp - 0x70]
    r12 = v8853;

    // 0x1414840f4: add rdi, rax
    rdi = v14365;

    // 0x1414840f7: mov rdx, r11
    rdx = v14029;

    // 0x1414840fa: sub rdx, rdi
    rdx = v14377;

    // 0x1414840fd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9053;

    // 0x141484105: imul r10, rcx
    r10 = v14317;

    // 0x141484109: sub r10, rdi
    r10 = v14393;

    // 0x14148410c: mov r8, rdi
    r8 = v14369;

    // 0x14148410f: sub r10, rsi
    r10 = v14397;

    // 0x141484117: sub rdx, rsi
    rdx = v14379;

    // 0x14148411a: sub rdx, r10
    rdx = v14419;

    // 0x141484121: sub r11, r8
    r11 = v14435;

    // 0x141484128: add rax, rsi
    rax = v14389;

    // 0x14148412b: sub r11, rsi
    r11 = v14439;

    // 0x141484133: add rax, r10
    rax = v14415;

    // 0x141484136: sub r11, rdx
    r11 = v14457;

    // 0x141484139: sub r11, r10
    r11 = v14477;

    // 0x14148413c: add r10, rcx
    r10 = v14447;

    // 0x14148413f: add rax, rdx
    rax = v14465;

    // 0x141484142: add r10, rdx
    r10 = v14465;

    // 0x14148414d: sub r11, rax
    r11 = v14485;

    // 0x141484150: add r10, rax
    r10 = v14525;

    // 0x141484153: mov rax, qword ptr [rbp - 0x30]
    rax = v12278;

    // 0x141484157: or rax, qword ptr [rbp - 0x60]
    rax = v13128;

    // 0x141484163: add r10, r11
    r10 = v14565;

    // 0x141484174: mov rsi, qword ptr [rbp - 0x218]
    rsi = v3661;

    // 0x14148417b: mov rcx, rsi
    rcx = v14590;

    // 0x14148418b: mov rax, rcx
    rax = v14594;

    // 0x141484198: mov rbx, r8
    rbx = v14610;

    // 0x14148419f: mov r11, r8
    r11 = v14610;

    // 0x1414841ae: mov r13, rsi
    r13 = v14632;

    // 0x1414841b1: mov r9, r10
    r9 = v14639;

    // 0x1414841b8: mov rsi, r10
    rsi = v14639;

    // 0x1414841bf: add rsi, rax
    rsi = v14605;

    // 0x1414841cb: mov r14, r9
    r14 = v14671;

    // 0x1414841d1: add r11, rsi
    r11 = v14663;

    // 0x1414841e2: add r10, rbx
    r10 = v14713;

    // 0x1414841e9: add r8, r10
    r8 = v14717;

    // 0x1414841f2: mov rax, r14
    rax = v14683;

    // 0x1414841f5: sbb rax, rdx
    rax = v14755;

    // 0x1414841fe: mov rdx, r9
    rdx = v14740;

    // 0x141484201: sbb rdx, r14
    rdx = v14775;

    // 0x14148420e: or rbx, r9
    rbx = v14740;

    // 0x141484230: mov r10, qword ptr [rbp - 0x220]
    r10 = v3114;

    // 0x141484237: sub rbx, r10
    rbx = t102;

    // 0x14148423e: add r10, rbx
    r10 = v14824;

    // 0x141484241: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2794;

    // 0x14148426c: mov rax, rdi
    rax = v14894;

    // 0x141484272: mov r9, rax
    r9 = v14903;

    // 0x141484275: mov r14, rdx
    r14 = v14904;

    // 0x14148427c: mov r15, r13
    r15 = v14643;

    // 0x14148427f: mov rsi, rdi
    rsi = v14912;

    // 0x141484286: mov r8, rdi
    r8 = v14912;

    // 0x14148428d: add r8, rax
    r8 = v14903;

    // 0x141484297: mov rax, r12
    rax = v14886;

    // 0x1414842a0: mov r11, rax
    r11 = v14968;

    // 0x1414842a6: mov rcx, rsi
    rcx = v14944;

    // 0x1414842b2: mov r13, rdx
    r13 = v14978;

    // 0x1414842c3: add rax, r8
    rax = v14936;

    // 0x1414842d7: mov rsi, rcx
    rsi = v14986;

    // 0x1414842da: sbb rsi, r14
    rsi = v15058;

    // 0x1414842e1: add rdi, r11
    rdi = v15039;

    // 0x1414842e4: add rdi, rdx
    rdi = v15002;

    // 0x1414842ea: mov rax, r13
    rax = v15032;

    // 0x1414842ed: sbb rax, rcx
    rax = v15094;

    // 0x1414842f7: mov r12, rdi
    r12 = v15106;

    // 0x1414842fe: or r12, r13
    r12 = v15032;

    // 0x141484301: mov r9, r12
    r9 = v15123;

    // 0x141484304: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14855;

    // 0x141484315: mov rax, qword ptr [rbp - 0xe0]
    rax = v8731;

    // 0x14148431c: mov rdx, rax
    rdx = v15143;

    // 0x14148431f: xor rdx, rsi
    rdx = v15141;

    // 0x141484326: mov rcx, rdx
    rcx = v15154;

    // 0x14148432d: mov r8, rdx
    r8 = v15154;

    // 0x141484344: xor rax, rdx
    rax = v15190;

    // 0x14148434b: mov rcx, rax
    rcx = v15199;

    // 0x141484352: mov r15, rax
    r15 = v15199;

    // 0x14148436a: sub r9, r10
    r9 = t103;

    // 0x14148436d: mov r14, qword ptr [rbp - 0x38]
    r14 = v9053;

    // 0x141484375: add r10, r9
    r10 = v14838;

    // 0x141484378: add r9, rbx
    r9 = v14834;

    // 0x141484389: sub rax, r10
    rax = t104;

    // 0x14148438c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11094;

    // 0x1414843a0: mov rcx, r12
    rcx = v15317;

    // 0x1414843a3: sub rcx, r10
    rcx = t104;

    // 0x1414843a6: sub rcx, rsi
    rcx = v15326;

    // 0x1414843a9: mov r11, qword ptr [rbp - 0x20]
    r11 = v11717;

    // 0x1414843b1: add r9, rsi
    r9 = v15296;

    // 0x1414843b4: add rsi, rcx
    rsi = v15344;

    // 0x1414843b7: add r9, rcx
    r9 = v15344;

    // 0x1414843ba: add r10, rsi
    r10 = v15264;

    // 0x1414843bd: sub rax, rsi
    rax = v15286;

    // 0x1414843c3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11876;

    // 0x1414843cb: add r10, r9
    r10 = v15372;

    // 0x1414843ce: sub rax, r9
    rax = v15380;

    // 0x1414843d6: add rax, r10
    rax = v15402;

    // 0x1414843dd: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3678;

    // 0x1414843f7: mov rax, qword ptr [rbp - 0x180]
    rax = v5939;

    // 0x141484414: mov rax, qword ptr [rbp - 0x188]
    rax = v5871;

    // 0x141484434: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v6903;

    // 0x14148443f: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6858;

    // 0x141484468: mov r8, rdx
    r8 = v15578;

    // 0x14148446f: mov rax, qword ptr [rbp - 0x230]
    rax = v3127;

    // 0x141484476: sub rsi, rax
    rsi = t105;

    // 0x141484479: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8853;

    // 0x141484481: add rax, rsi
    rax = v15597;

    // 0x141484484: sub r8, rax
    r8 = t106;

    // 0x141484487: mov r9, r8
    r9 = v15621;

    // 0x14148448e: sub rdx, rax
    rdx = t107;

    // 0x141484491: add rax, r9
    rax = v15613;

    // 0x141484494: sub rdx, r9
    rdx = v15635;

    // 0x141484497: mov r14, qword ptr [rbp - 0x10]
    r14 = v11094;

    // 0x14148449f: add r9, r14
    r9 = v15661;

    // 0x1414844a2: sub r8, r9
    r8 = v15621;

    // 0x1414844a5: add r9, rsi
    r9 = v15609;

    // 0x1414844ac: sub rdx, r14
    rdx = v15651;

    // 0x1414844af: sub rdx, r8
    rdx = v15693;

    // 0x1414844b2: add r14, rax
    r14 = v15643;

    // 0x1414844b5: add r9, r8
    r9 = v15689;

    // 0x1414844b8: add r14, r8
    r14 = v15709;

    // 0x1414844c2: sub rdx, r9
    rdx = v15701;

    // 0x1414844c5: add r14, r9
    r14 = v15725;

    // 0x1414844cd: add r14, rdx
    r14 = v15753;

    // 0x1414844de: mov r11, qword ptr [rbp - 0x158]
    r11 = v3140;

    // 0x1414844e5: imul r8, r11
    r8 = t108;

    // 0x1414844e9: mov rbx, qword ptr [rbp - 0x100]
    rbx = v8734;

    // 0x1414844f0: or rbx, qword ptr [rbp - 0x48]
    rbx = v15783;

    // 0x1414844f4: or rbx, rcx
    rbx = v15785;

    // 0x1414844f7: imul rbx, r11
    rbx = t109;

    // 0x141484505: mov r9, rbx
    r9 = v15799;

    // 0x141484508: imul r9, rcx
    r9 = t110;

    // 0x14148450c: add r9, r8
    r9 = t111;

    // 0x14148450f: imul rbx, rsi
    rbx = t112;

    // 0x14148452f: imul r13, r11
    r13 = t113;

    // 0x141484533: add r13, rbx
    r13 = t114;

    // 0x141484546: mov rsi, rdi
    rsi = v15106;

    // 0x14148458b: add r10, r13
    r10 = t115;

    // 0x14148458e: add r10, rax
    r10 = t116;

    // 0x141484591: imul r11, rcx
    r11 = t117;

    // 0x141484595: add r11, rbx
    r11 = t118;

    // 0x1414845b7: add r9, r10
    r9 = v15811;

    // 0x1414845ba: sub r11, r10
    r11 = v16008;

    // 0x1414845c9: add r9, r11
    r9 = v16039;

    // 0x1414845d8: mov r15, rbx
    r15 = v16027;

    // 0x1414845df: mov rdi, r12
    rdi = v15317;

    // 0x14148460f: mov rdx, qword ptr [rbp - 0x190]
    rdx = v2673;

    // 0x141484616: mov rax, qword ptr [rbp - 0xa0]
    rax = v12798;

    // 0x141484620: mov rax, qword ptr [rbp - 0x80]
    rax = v13150;

    // 0x141484628: mov rax, qword ptr [rbp - 0xb0]
    rax = v13736;

    // 0x141484633: mov rax, qword ptr [rbp - 0xb8]
    rax = v14255;

    // 0x14148463e: mov rax, qword ptr [rbp - 0x58]
    rax = v14569;

    // 0x141484649: mov rax, qword ptr [rbp - 0x40]
    rax = v15422;

    // 0x141484654: seta al
    rax = t119;

    // 0x14148467e: add r8, r13
    r8 = t120;

    // 0x141484689: add r8, rax
    r8 = t121;

    // 0x14148468c: sub r8, r10
    r8 = v16357;

    // 0x14148468f: sub r8, r11
    r8 = v16365;

    // 0x141484692: mov rax, qword ptr [rbp - 0x158]
    rax = v16047;

    // 0x141484699: sub rax, r11
    rax = v16381;

    // 0x14148469c: mov r12, qword ptr [rbp - 0x20]
    r12 = v11717;

    // 0x1414846a4: add r9, r8
    r9 = v16070;

    // 0x1414846a7: sub rax, r8
    rax = v16383;

    // 0x1414846aa: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11876;

    // 0x1414846ae: mov rcx, qword ptr [rbp - 0x60]
    rcx = v13128;

    // 0x1414846b2: or rcx, rdi
    rcx = v16413;

    // 0x1414846b5: mov r8, qword ptr [rbp - 0x30]
    r8 = v12278;

    // 0x1414846b9: or rcx, r8
    rcx = v16424;

    // 0x1414846c0: add rax, r9
    rax = v16397;

    // 0x1414846c3: mov r9, rdx
    r9 = v16207;

    // 0x1414846cd: mov rax, qword ptr [rbp - 0x128]
    rax = v9528;

    // 0x1414846d8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9502;

    // 0x1414846f0: or rcx, rax
    rcx = v16476;

    // 0x1414846f3: mov rdx, rcx
    rdx = v16492;

    // 0x1414846fc: mov rcx, qword ptr [rbp - 0x228]
    rcx = v4948;

    // 0x141484703: or rcx, rdi
    rcx = v16510;

    // 0x14148470c: mov rax, qword ptr [rbp - 0x238]
    rax = v3153;

    // 0x141484713: sub rax, rdx
    rax = t122;

    // 0x141484716: or rcx, qword ptr [rbp - 0xc0]
    rcx = v16521;

    // 0x14148471d: or rcx, qword ptr [rbp - 0x50]
    rcx = v16538;

    // 0x141484721: or rcx, r12
    rcx = v16545;

    // 0x141484724: or rcx, r8
    rcx = v16552;

    // 0x141484727: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11094;

    // 0x14148472b: or rcx, rbx
    rcx = v16559;

    // 0x14148472e: imul rcx, rax
    rcx = v16530;

    // 0x141484732: add rcx, rdx
    rcx = t123;

    // 0x141484746: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v2903;

    // 0x141484762: sub rsi, r15
    rsi = v16600;

    // 0x14148477e: mov rax, qword ptr [rbp - 0x198]
    rax = v3088;

    // 0x141484789: mov rdi, r11
    rdi = v16656;

    // 0x14148478c: sub rdi, rdx
    rdi = v16658;

    // 0x14148479c: mov r14, qword ptr [rbp - 0xf8]
    r14 = v8938;

    // 0x1414847ab: mov r10, rsi
    r10 = v16624;

    // 0x1414847ae: sub r10, rdx
    r10 = v16692;

    // 0x1414847b1: mov r9, r10
    r9 = v16694;

    // 0x1414847b4: sub r9, r8
    r9 = v16702;

    // 0x1414847d3: sub r11, rbx
    r11 = v16656;

    // 0x1414847dd: sub r11, rdx
    r11 = v16744;

    // 0x1414847ea: mov r13, qword ptr [rbp - 0x98]
    r13 = v11467;

    // 0x1414847fb: mov rax, qword ptr [rbp - 0x88]
    rax = v11905;

    // 0x141484802: sub rax, rbx
    rax = v16784;

    // 0x141484808: sub rax, rdx
    rax = v16794;

    // 0x14148480b: sub rax, r9
    rax = v16802;

    // 0x14148481b: sub r10, rbx
    r10 = v16694;

    // 0x14148481e: mov r12, qword ptr [rbp - 0x68]
    r12 = v11876;

    // 0x141484826: mov rbx, r14
    rbx = v16678;

    // 0x14148482c: sub rbx, r9
    rbx = v16844;

    // 0x14148482f: sub rbx, r11
    rbx = v16852;

    // 0x141484832: mov r14, rbx
    r14 = v16860;

    // 0x14148484e: sub r10, r9
    r10 = v16884;

    // 0x141484851: sub r10, r11
    r10 = v16892;

    // 0x141484854: sub r10, rbx
    r10 = v16900;

    // 0x141484870: sub rsi, rdx
    rsi = v16930;

    // 0x141484876: sub rsi, r8
    rsi = v16946;

    // 0x141484879: sub rsi, r9
    rsi = v16954;

    // 0x14148487c: sub rsi, rdi
    rsi = v16962;

    // 0x14148487f: sub rsi, r11
    rsi = v16970;

    // 0x141484882: sub rsi, rbx
    rsi = v16978;

    // 0x141484885: sub rsi, r14
    rsi = v16986;

    // 0x14148489d: add rdx, r15
    rdx = v16610;

    // 0x1414848a0: add rdx, r8
    rdx = v16688;

    // 0x1414848a3: add rdx, rdi
    rdx = v16730;

    // 0x1414848a6: add rdx, r9
    rdx = v16780;

    // 0x1414848a9: add rdx, r11
    rdx = v16838;

    // 0x1414848ac: add rdx, rbx
    rdx = v16880;

    // 0x1414848af: add rdx, r14
    rdx = v16926;

    // 0x1414848bc: add rax, rdx
    rax = v17072;

    // 0x1414848bf: add rax, r10
    rax = v17074;

    // 0x1414848c2: mov rbx, qword ptr [rbp - 0x190]
    rbx = v2673;

    // 0x1414848e1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8734;

    // 0x1414848e8: imul rax, rdx
    rax = t124;

    // 0x1414848f6: imul rcx, rdx
    rcx = t125;

    // 0x141484904: add rdx, rcx
    rdx = t126;

    // 0x14148490c: sub rcx, rdx
    rcx = v17124;

    // 0x141484919: lea rdi, [rcx + r9]
    rdi = t127;

    // 0x141484922: sub rcx, rdi
    rcx = v17142;

    // 0x14148492f: lea r8, [rcx + rsi]
    r8 = t128;

    // 0x141484938: sub rcx, r8
    rcx = v17158;

    // 0x14148493b: lea r10, [rcx + r9]
    r10 = t129;

    // 0x141484944: sub rcx, r10
    rcx = v17174;

    // 0x141484947: add rsi, rcx
    rsi = t130;

    // 0x14148494f: sub rcx, rsi
    rcx = v17188;

    // 0x14148495c: add r11, rcx
    r11 = t131;

    // 0x141484963: sub rcx, r11
    rcx = v17208;

    // 0x141484966: add rcx, r9
    rcx = t132;

    // 0x14148496e: add rax, qword ptr [rbp - 0x198]
    rax = t133;

    // 0x141484975: add rax, rdx
    rax = v17250;

    // 0x141484978: add rax, rdi
    rax = v17258;

    // 0x14148497b: add rax, r8
    rax = v17266;

    // 0x14148497e: add rax, r10
    rax = v17274;

    // 0x141484981: add rax, rsi
    rax = v17282;

    // 0x141484984: add rax, r11
    rax = v17290;

    // 0x141484987: add rax, rcx
    rax = v17298;

    // 0x141484994: add rcx, rax
    rcx = t134;

    // 0x141484997: add rcx, qword ptr [rbp - 0xa0]
    rcx = t135;

    // 0x14148499e: mov r12, rbx
    r12 = v17090;

    // 0x1414849a8: pop rbp
    rbp = v2057;

    // 0x141f7ab76: mov rbp, rsp
    rbp = v17347;

    // 0x141f7ab80: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141f7ab88: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141f7ab90: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v16616;

    // 0x141f7ab9d: mov ecx, esi
    rcx = t136;

    // 0x141f7ab9f: and ecx, ebx
    rcx = t137;

    // 0x141f7aba1: lea edi, [rsi + 0xd8]
    rdi = t138;

    // 0x141f7aba7: and edi, ebx
    rdi = t139;

    // 0x141f7aba9: mov rdx, rsi
    rdx = v17369;

    // 0x141f7abac: mov r9, rsi
    r9 = v17369;

    // 0x141f7abb3: shr rdx, 0x17
    rdx = t140;

    // 0x141f7abb7: mov esi, edx
    rsi = t141;

    // 0x141f7abb9: and esi, ebx
    rsi = t142;

    // 0x141f7abbd: adc edx, 0
    rdx = t143;

    // 0x141f7abc0: mov ecx, edx
    rcx = t143;

    // 0x141f7abc2: and ecx, ebx
    rcx = t144;

    // 0x141f7abc4: shl rdx, 0x17
    rdx = t145;

    // 0x141f7abc8: or rdi, rdx
    rdi = t146;

    // 0x141f7abcb: mov rdx, r9
    rdx = v17401;

    // 0x141f7abce: shr rdx, 0x2e
    rdx = t147;

    // 0x141f7abd4: adc edx, 0
    rdx = t148;

    // 0x141f7abd7: shl rdx, 0x2e
    rdx = t149;

    // 0x141f7abe5: and rdi, rcx
    rdi = t150;

    // 0x141f7abe8: or rdi, rdx
    rdi = t151;

    // 0x141f7ac09: seta sil
    rsi = t152;

    // 0x141f7ac3f: mov r9, rdx
    r9 = v17587;

    // 0x141f7ac67: sub r9, rdi
    r9 = t153;

    // 0x141f7ac88: mov r10, rsi
    r10 = v17670;

    // 0x141f7ac9b: sub rdx, rcx
    rdx = v17683;

    // 0x141f7acae: add r8, rcx
    r8 = v17709;

    // 0x141f7acb5: mov r11, r10
    r11 = v17672;

    // 0x141f7acbc: add r8, rsi
    r8 = v17717;

    // 0x141f7acbf: mov rax, qword ptr [r12 + 0xf0]
    rax = v16261;

    // 0x141f7acc7: mov rcx, rax
    rcx = v17750;

    // 0x141f7acca: mov r10, rax
    r10 = v17750;

    // 0x141f7ace2: mov rax, rcx
    rax = v17767;

    // 0x141f7ace8: mov rsi, rax
    rsi = v17778;

    // 0x141f7ad1a: mov r15, rdx
    r15 = v17818;

    // 0x141f7ad1d: add rax, rsi
    rax = v17783;

    // 0x141f7ad2d: mov rbx, rax
    rbx = v17824;

    // 0x141f7ad33: add rbx, rbx
    rbx = v17844;

    // 0x141f7ad36: lea rsi, [rax + rdx]
    rsi = v17840;

    // 0x141f7ad3a: mov r10, rsi
    r10 = v17859;

    // 0x141f7ad3d: sub rsi, rbx
    rsi = v17859;

    // 0x141f7ad40: mov rbx, rax
    rbx = v17824;

    // 0x141f7ad78: mov rax, qword ptr [r12]
    rax = v16209;

    // 0x141f7ad80: mov rax, qword ptr [r12 + 8]
    rax = v16222;

    // 0x141f7ad8c: mov rax, qword ptr [r12 + 0x30]
    rax = v16235;

    // 0x141f7ad95: mov r10, qword ptr [r12 + 0x48]
    r10 = v16248;

    // 0x141f7ad9a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141f7ada9: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141f7adb8: mov rdx, qword ptr [r12 + 0x100]
    rdx = v16274;

    // 0x141f7adc7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141f7add3: mov rdx, qword ptr [r12 + 0x158]
    rdx = v16437;

    // 0x141f7addf: mov rdx, qword ptr [r12 + 0x170]
    rdx = v16579;

    // 0x141f7adee: mov rdx, qword ptr [r12 + 0x198]
    rdx = v17082;

    // 0x141f7ae41: add rax, rdx
    rax = v18178;

    // 0x141f7ae5c: mov rdi, r10
    rdi = v18003;

    // 0x141f7ae66: mov rcx, rdi
    rcx = v18222;

    // 0x141f7ae6d: mov rdx, rdi
    rdx = v18222;

    // 0x141f7ae81: mov r9, r10
    r9 = v18003;

    // 0x141f7ae8b: mov rcx, r9
    rcx = v18262;

    // 0x141f7ae92: mov rax, r9
    rax = v18262;

    // 0x141f7aec4: mov rdi, r10
    rdi = v18003;

    // 0x141f7aece: mov rcx, rdi
    rcx = v18341;

    // 0x141f7aed5: mov r8, rdi
    r8 = v18341;

    // 0x141f7af00: mov r8, r10
    r8 = v18003;

    // 0x141f7af0a: mov rcx, r8
    rcx = v18408;

    // 0x141f7af11: mov r9, r8
    r9 = v18408;

    // 0x141f7af44: mov r8, r10
    r8 = v18003;

    // 0x141f7af4e: mov rcx, r8
    rcx = v18491;

    // 0x141f7af55: mov r9, r8
    r9 = v18491;

    // 0x141f7af94: mov rdi, r10
    rdi = v18003;

    // 0x141f7af9e: mov rcx, rdi
    rcx = v18581;

    // 0x141f7afa5: mov rax, rdi
    rax = v18581;

    // 0x141f7afb9: mov r9, r10
    r9 = v18003;

    // 0x141f7afc3: mov rcx, r9
    rcx = v18621;

    // 0x141f7afca: mov rbx, r9
    rbx = v18621;

    // 0x141f7affc: mov r8, r10
    r8 = v18003;

    // 0x141f7b006: mov rcx, r8
    rcx = v18699;

    // 0x141f7b00d: mov r9, r8
    r9 = v18699;

    // 0x141f7b038: mov r9, r10
    r9 = v18003;

    // 0x141f7b049: mov rcx, r9
    rcx = v18777;

    // 0x141f7b050: mov rbx, r9
    rbx = v18777;

    // 0x141f7b08c: sub rbx, rsi
    rbx = v18864;

    // 0x141f7b08f: imul rbx, rdx
    rbx = v18866;

    // 0x141f7b0a1: mov rdi, rcx
    rdi = v18889;

    // 0x141f7b0b9: mov rcx, r10
    rcx = v18918;

    // 0x141f7b0c0: mov r9, r10
    r9 = v18918;

    // 0x141f7b0c7: shr r9, cl
    r9 = v18933;

    // 0x141f7b0db: add rbx, rsi
    rbx = v18874;

    // 0x141f7b0de: mov rax, r9
    rax = v18958;

    // 0x141f7b0fb: mov r10, qword ptr [rbp - 0x10]
    r10 = v18044;

    // 0x141f7b0ff: mov rdx, r10
    rdx = v19006;

    // 0x141f7b102: xor rdx, rax
    rdx = t154;

    // 0x141f7b105: imul rdx, rax
    rdx = t155;

    // 0x141f7b109: mov rcx, rdx
    rcx = v19017;

    // 0x141f7b10c: shr rcx, 0x3c
    rcx = t156;

    // 0x141f7b110: mov r8, rdx
    r8 = v19017;

    // 0x141f7b113: shr r8, 0x20
    r8 = t157;

    // 0x141f7b117: shr r8, cl
    r8 = t158;

    // 0x141f7b11e: add r15, rbx
    r15 = v18976;

    // 0x141f7b121: xor r8, rdx
    r8 = t159;

    // 0x141f7b124: imul r8, rax
    r8 = t160;

    // 0x141f7b132: mov rsi, r10
    rsi = v19006;

    // 0x141f7b135: xor rsi, rdx
    rsi = t161;

    // 0x141f7b138: imul rsi, rdx
    rsi = t162;

    // 0x141f7b13c: mov rcx, rsi
    rcx = v19080;

    // 0x141f7b13f: shr rcx, 0x3c
    rcx = t163;

    // 0x141f7b143: mov rax, rsi
    rax = v19080;

    // 0x141f7b146: shr rax, 0x20
    rax = t164;

    // 0x141f7b14a: shr rax, cl
    rax = t165;

    // 0x141f7b14d: xor rax, rsi
    rax = t166;

    // 0x141f7b150: imul rax, rdx
    rax = t167;

    // 0x141f7b154: xor rax, r8
    rax = t168;

    // 0x141f7b161: mov rsi, r10
    rsi = v19006;

    // 0x141f7b164: mov r9, r10
    r9 = v19006;

    // 0x141f7b167: xor rsi, rdx
    rsi = t169;

    // 0x141f7b16a: imul rsi, rdx
    rsi = t170;

    // 0x141f7b16e: mov rcx, rsi
    rcx = v19140;

    // 0x141f7b171: shr rcx, 0x3c
    rcx = t171;

    // 0x141f7b175: mov r11, rsi
    r11 = v19140;

    // 0x141f7b178: shr r11, 0x20
    r11 = t172;

    // 0x141f7b17c: shr r11, cl
    r11 = t173;

    // 0x141f7b189: xor rcx, rax
    rcx = t174;

    // 0x141f7b18c: xor r11, rsi
    r11 = t175;

    // 0x141f7b18f: imul r11, rdx
    r11 = t176;

    // 0x141f7b193: xor r11, r8
    r11 = t177;

    // 0x141f7b1a0: xor rdx, r11
    rdx = t178;

    // 0x141f7b1ae: mov r10, r14
    r10 = v17373;

    // 0x141f7b1db: or rdx, rcx
    rdx = t179;

    // 0x141f7b1e2: sete al
    rax = t180;

    // 0x141f7b1ef: mov rsi, r9
    rsi = v19131;

    // 0x141f7b1f2: mov r14, r9
    r14 = v19131;

    // 0x141f7b1f5: xor rsi, rdx
    rsi = t181;

    // 0x141f7b1f8: imul rsi, rdx
    rsi = t182;

    // 0x141f7b1fc: mov rcx, rsi
    rcx = v19313;

    // 0x141f7b1ff: shr rcx, 0x3c
    rcx = t183;

    // 0x141f7b203: mov rbx, rsi
    rbx = v19313;

    // 0x141f7b206: shr rbx, 0x20
    rbx = t184;

    // 0x141f7b20a: shr rbx, cl
    rbx = t185;

    // 0x141f7b20d: xor rbx, rsi
    rbx = t186;

    // 0x141f7b210: imul rbx, rdx
    rbx = t187;

    // 0x141f7b217: xor rbx, r8
    rbx = t188;

    // 0x141f7b227: xor rcx, rbx
    rcx = t189;

    // 0x141f7b22e: sete r11b
    r11 = t190;

    // 0x141f7b23c: xor r14, rdx
    r14 = t191;

    // 0x141f7b23f: imul r14, rdx
    r14 = t192;

    // 0x141f7b243: mov rcx, r14
    rcx = v19405;

    // 0x141f7b246: shr rcx, 0x3c
    rcx = t193;

    // 0x141f7b24a: mov rbx, r14
    rbx = v19405;

    // 0x141f7b24d: shr rbx, 0x20
    rbx = t194;

    // 0x141f7b251: shr rbx, cl
    rbx = t195;

    // 0x141f7b25a: xor rbx, r14
    rbx = t196;

    // 0x141f7b25d: imul rbx, rdx
    rbx = t197;

    // 0x141f7b261: xor rbx, r8
    rbx = t198;

    // 0x141f7b264: sub rbx, r15
    rbx = t199;

    // 0x141f7b267: sub rbx, r12
    rbx = v19461;

    // 0x141f7b274: mov rdi, qword ptr [rbp - 0x48]
    rdi = v18057;

    // 0x141f7b278: mov r14, rdi
    r14 = v19479;

    // 0x141f7b27b: xor r14, rax
    r14 = t200;

    // 0x141f7b27e: imul r14, rax
    r14 = t201;

    // 0x141f7b282: mov rcx, r14
    rcx = v19490;

    // 0x141f7b285: shr rcx, 0x3c
    rcx = t202;

    // 0x141f7b289: mov r8, r14
    r8 = v19490;

    // 0x141f7b28c: shr r8, 0x20
    r8 = t203;

    // 0x141f7b290: shr r8, cl
    r8 = t204;

    // 0x141f7b29d: add r9, rbx
    r9 = t205;

    // 0x141f7b2a0: xor r8, r14
    r8 = t206;

    // 0x141f7b2a3: imul r8, rax
    r8 = t207;

    // 0x141f7b2b1: mov rbx, rdi
    rbx = v19479;

    // 0x141f7b2b4: xor rbx, rax
    rbx = t208;

    // 0x141f7b2b7: imul rbx, rax
    rbx = t209;

    // 0x141f7b2bb: mov rcx, rbx
    rcx = v19551;

    // 0x141f7b2be: shr rcx, 0x3c
    rcx = t210;

    // 0x141f7b2c2: mov r13, rbx
    r13 = v19551;

    // 0x141f7b2c5: shr r13, 0x20
    r13 = t211;

    // 0x141f7b2c9: shr r13, cl
    r13 = t212;

    // 0x141f7b2cc: xor r13, rbx
    r13 = t213;

    // 0x141f7b2cf: imul r13, rax
    r13 = t214;

    // 0x141f7b2d3: xor r8, r13
    r8 = t215;

    // 0x141f7b2e0: xor rax, r8
    rax = t216;

    // 0x141f7b2ed: mov rbx, rdi
    rbx = v19479;

    // 0x141f7b2f0: xor rbx, r8
    rbx = t217;

    // 0x141f7b2f3: imul rbx, r8
    rbx = t218;

    // 0x141f7b2f7: mov rcx, rbx
    rcx = v19618;

    // 0x141f7b2fa: shr rcx, 0x3c
    rcx = t219;

    // 0x141f7b2fe: mov r14, rbx
    r14 = v19618;

    // 0x141f7b301: shr r14, 0x20
    r14 = t220;

    // 0x141f7b305: shr r14, cl
    r14 = t221;

    // 0x141f7b308: xor r14, rbx
    r14 = t222;

    // 0x141f7b30b: imul r14, r8
    r14 = t223;

    // 0x141f7b30f: xor r14, r13
    r14 = t224;

    // 0x141f7b31c: xor rcx, r14
    rcx = t225;

    // 0x141f7b326: mov r10, qword ptr [rbp - 0x20]
    r10 = v17672;

    // 0x141f7b331: add r14, r15
    r14 = v19050;

    // 0x141f7b34d: or rcx, rax
    rcx = t226;

    // 0x141f7b350: sete sil
    rsi = t227;

    // 0x141f7b35e: mov rdx, rdi
    rdx = v19479;

    // 0x141f7b361: xor rdx, r8
    rdx = t228;

    // 0x141f7b364: imul rdx, r8
    rdx = t229;

    // 0x141f7b368: mov rcx, rdx
    rcx = v19746;

    // 0x141f7b36b: shr rcx, 0x3c
    rcx = t230;

    // 0x141f7b36f: mov rax, rdx
    rax = v19746;

    // 0x141f7b372: shr rax, 0x20
    rax = t231;

    // 0x141f7b376: shr rax, cl
    rax = t232;

    // 0x141f7b379: and sil, r10b
    rsi = t233;

    // 0x141f7b37c: xor rax, rdx
    rax = t234;

    // 0x141f7b37f: imul rax, r8
    rax = t235;

    // 0x141f7b383: xor rax, r13
    rax = t236;

    // 0x141f7b395: sete dl
    rdx = t237;

    // 0x141f7b398: mov r10, rdx
    r10 = v19817;

    // 0x141f7b3a5: xor rdi, r8
    rdi = t238;

    // 0x141f7b3a8: imul rdi, r8
    rdi = t239;

    // 0x141f7b3ac: mov rcx, rdi
    rcx = v19830;

    // 0x141f7b3af: shr rcx, 0x3c
    rcx = t240;

    // 0x141f7b3b3: mov rdx, rdi
    rdx = v19830;

    // 0x141f7b3b6: shr rdx, 0x20
    rdx = t241;

    // 0x141f7b3ba: shr rdx, cl
    rdx = t242;

    // 0x141f7b3c4: xor rdx, rdi
    rdx = t243;

    // 0x141f7b3c7: imul rdx, r8
    rdx = t244;

    // 0x141f7b3cb: xor rdx, r13
    rdx = t245;

    // 0x141f7b3ce: sub rdx, r15
    rdx = t246;

    // 0x141f7b3d1: sub rdx, r12
    rdx = v19886;

    // 0x141f7b3d4: sub rdx, r9
    rdx = v19894;

    // 0x141f7b3d7: sub rdx, rbx
    rdx = v19902;

    // 0x141f7b3e4: add rax, rdx
    rax = t247;

    // 0x141f7b3e7: add r14, qword ptr [rbp - 0x58]
    r14 = t248;

    // 0x141f7b3eb: add r14, rbx
    r14 = v19928;

    // 0x141f7b3f8: add rcx, r14
    rcx = t249;

    // 0x141f7b3ff: mov r12, r10
    r12 = v19861;

    // 0x141f7b406: add rcx, rax
    rcx = v19946;

    // 0x141f7b40d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18044;

    // 0x141f7b411: mov esi, edx
    rsi = t250;

    // 0x141f7b418: and esi, eax
    rsi = t251;

    // 0x141f7b41a: mov r9, qword ptr [rbp - 0x98]
    r9 = v18096;

    // 0x141f7b421: lea ecx, [r9 + rdx]
    rcx = t252;

    // 0x141f7b425: and ecx, eax
    rcx = t253;

    // 0x141f7b427: mov rdi, rdx
    rdi = v19990;

    // 0x141f7b42a: mov r8, rdx
    r8 = v19990;

    // 0x141f7b42d: shr rdi, 0x17
    rdi = t254;

    // 0x141f7b431: mov ebx, edi
    rbx = t255;

    // 0x141f7b433: and ebx, eax
    rbx = t256;

    // 0x141f7b43b: mov rdx, r9
    rdx = v20005;

    // 0x141f7b44b: add edi, edx
    rdi = t257;

    // 0x141f7b44d: mov esi, edi
    rsi = t257;

    // 0x141f7b44f: shl rdi, 0x17
    rdi = t258;

    // 0x141f7b453: or rcx, rdi
    rcx = t259;

    // 0x141f7b456: shr r8, 0x2e
    r8 = t260;

    // 0x141f7b45a: mov rdi, r9
    rdi = v20005;

    // 0x141f7b461: add edi, r8d
    rdi = t261;

    // 0x141f7b464: mov r8, rdi
    r8 = v20118;

    // 0x141f7b467: and esi, r10d
    rsi = t262;

    // 0x141f7b482: add esi, r8d
    rsi = t261;

    // 0x141f7b485: shl rsi, 0x2e
    rsi = t263;

    // 0x141f7b493: and rcx, rax
    rcx = t264;

    // 0x141f7b496: or rcx, rsi
    rcx = t265;

    // 0x141f7b499: mov r13, r11
    r13 = v19436;

    // 0x141f7b49c: or r13, qword ptr [rbp - 0x70]
    r13 = v19263;

    // 0x141f7b4a0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v17977;

    // 0x141f7b4a7: sub rsi, rcx
    rsi = t266;

    // 0x141f7b4bc: mov r15, qword ptr [rbp - 0x40]
    r15 = v18889;

    // 0x141f7b4c0: or r9, r15
    r9 = v20253;

    // 0x141f7b4c3: or r9, r13
    r9 = v20216;

    // 0x141f7b4ce: mov r8, qword ptr [rbp - 0x38]
    r8 = v17369;

    // 0x141f7b4d2: sub r8, rcx
    r8 = t267;

    // 0x141f7b4d5: lea rdx, [rsi + rcx]
    rdx = v20207;

    // 0x141f7b4d9: sub r8, rsi
    r8 = v20286;

    // 0x141f7b4e6: mov rax, qword ptr [rbp - 0x60]
    rax = v17373;

    // 0x141f7b4ef: or r12, qword ptr [rbp - 0x18]
    r12 = v19709;

    // 0x141f7b4f9: mov rax, qword ptr [rbp - 0x88]
    rax = v18003;

    // 0x141f7b500: mov rsi, rax
    rsi = v20339;

    // 0x141f7b506: mov rcx, r8
    rcx = v20296;

    // 0x141f7b50d: add rcx, rdx
    rcx = v20294;

    // 0x141f7b514: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17990;

    // 0x141f7b518: sub rcx, rsi
    rcx = t268;

    // 0x141f7b51b: or r9, r12
    r9 = v20317;

    // 0x141f7b522: add rcx, rsi
    rcx = v20343;

    // 0x141f7b529: mov rcx, rax
    rcx = v20339;

    // 0x141f7b52c: mov r8, rax
    r8 = v20339;

    // 0x141f7b536: add rcx, rsi
    rcx = v20343;

    // 0x141f7b539: mov rax, qword ptr [rbp - 0xb8]
    rax = v18018;

    // 0x141f7b540: sub rax, rbx
    rax = t269;

    // 0x141f7b54d: add rdx, rax
    rdx = t270;

    // 0x141f7b561: add r10, rdx
    r10 = v20461;

    // 0x141f7b564: mov rax, qword ptr [rbp - 0xd0]
    rax = v17750;

    // 0x141f7b56b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18132;

    // 0x141f7b56f: sub rdx, rax
    rdx = v20483;

    // 0x141f7b576: add rdx, rax
    rdx = v20481;

    // 0x141f7b57d: mov rax, qword ptr [rbp - 0xc8]
    rax = v18031;

    // 0x141f7b584: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v18083;

    // 0x141f7b58b: sub rax, rsi
    rax = t271;

    // 0x141f7b594: mov rdx, qword ptr [rbp - 0x78]
    rdx = v19376;

    // 0x141f7b598: or rdx, qword ptr [rbp - 0x80]
    rdx = t272;

    // 0x141f7b59c: setne dl
    rdx = t273;

    // 0x141f7b59f: or dl, bl
    rdx = t274;

    // 0x141f7b5a1: and dl, dil
    rdx = t275;

    // 0x141f7b5a4: movzx r11d, dl
    r11 = t276;

    // 0x141f7b5a8: or r11, r12
    r11 = v20564;

    // 0x141f7b5ab: imul r11, rax
    r11 = t277;

    // 0x141f7b5af: add r11, rsi
    r11 = t278;

    // 0x141f7b5b2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v18846;

    // 0x141f7b5b6: mov rax, qword ptr [rbp - 0x48]
    rax = v18057;

    // 0x141f7b5ba: imul rdx, rax
    rdx = v20587;

    // 0x141f7b5c8: imul rsi, rdx
    rsi = t279;

    // 0x141f7b5cc: add rsi, rax
    rsi = t280;

    // 0x141f7b5d9: imul rdi, rax
    rdi = t281;

    // 0x141f7b5e7: imul r14, rdx
    r14 = t282;

    // 0x141f7b5eb: add rdi, r14
    rdi = t283;

    // 0x141f7b5f2: add rsi, rdi
    rsi = v20599;

    // 0x141f7b5f5: sub r14, rdi
    r14 = v20615;

    // 0x141f7b5f8: or r12, r13
    r12 = v20216;

    // 0x141f7b5ff: add r14, rsi
    r14 = v20631;

    // 0x141f7b602: mov r12, r8
    r12 = v20417;

    // 0x141f7b630: mov rax, r12
    rax = v20666;

    // 0x141f7b64b: mov rdi, rsi
    rdi = v20770;

    // 0x141f7b652: or rbx, rdi
    rbx = v20727;

    // 0x141f7b676: mov r12, qword ptr [rbp - 0x90]
    r12 = v17332;

    // 0x141f7b67d: mov r15, qword ptr [rbp - 0x20]
    r15 = v19971;

    // 0x141f7b685: mov rax, qword ptr [rbp - 0x38]
    rax = v20356;

    // 0x141f7b68e: mov rax, qword ptr [rbp - 0x30]
    rax = v20396;

    // 0x141f7b6a4: mov rax, qword ptr [rbp - 0x28]
    rax = v20497;

    // 0x141f7b6d8: or rbx, r8
    rbx = v20975;

    // 0x141f7b6db: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v18070;

    // 0x141f7b6e2: sub rcx, rbx
    rcx = t284;

    // 0x141f7b6e9: add rcx, rbx
    rcx = v20997;

    // 0x141f7b70f: add rcx, qword ptr [rbp - 0x58]
    rcx = t285;

    // 0x141f7b713: mov rsi, qword ptr [rbp - 0x40]
    rsi = v18889;

    // 0x141f7b71b: add rcx, rax
    rcx = v21049;

    // 0x141f7b730: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v18552;

    // 0x141f7b753: add rcx, rdx
    rcx = v21096;

    // 0x141f7b756: imul rcx, qword ptr [rbp - 0x50]
    rcx = v21098;

    // 0x141f7b76f: sub rdx, rdi
    rdx = v21110;

    // 0x141f7b784: sub rdx, rsi
    rdx = v21132;

    // 0x141f7b799: sub rdx, r8
    rdx = v21154;

    // 0x141f7b7ae: add rax, qword ptr [rbp - 0xe0]
    rax = v18005;

    // 0x141f7b7b8: add rax, rdi
    rax = v21206;

    // 0x141f7b7bb: add rax, rsi
    rax = v21214;

    // 0x141f7b7be: add rax, r8
    rax = v21222;

    // 0x141f7b7c1: add rax, r10
    rax = v21230;

    // 0x141f7b7d1: add rcx, r15
    rcx = t286;

    // 0x141f7b7db: pop rbp
    rbp = v17342;

    // 0x140429d1d: mov rsp, r12
    rsp = v20867;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20882;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20895;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v20431;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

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
    r9 = v20473;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20930;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20577;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15765;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v20658;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v21018;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023cedb: mov rbx, rdx
    rbx = v21346;

    // 0x14023cede: mov rsi, rcx
    rsi = v21290;

    // 0x14023ceeb: mov r12, r9
    r12 = v21320;

    // 0x14023cef2: mov rdx, r12
    rdx = v21480;

    // 0x14023cef9: mov rcx, r12
    rcx = v21480;

    // 0x14023cf11: mov rax, r15
    rax = v21517;

    // 0x14023cf18: pop rbx
    rbx = v21340;

    // 0x14023cf19: pop rbp
    rbp = v21332;

    // 0x14023cf1a: pop rdi
    rdi = v21342;

    // 0x14023cf1b: pop rsi
    rsi = v21310;

    // 0x14023cf1c: pop r12
    r12 = v21300;

    // 0x14023cf1e: pop r13
    r13 = v21324;

    // 0x14023cf20: pop r14
    r14 = v21302;

    // 0x14023cf22: pop r15
    r15 = v21326;

    // 0x14038d0ae: pop rax
    rax = v21524;

    // 0x14038d0c9: pop rax
    rax = v21781;

    // 0x14038d18b: pop rbx
    rbx = v21534;

    // 0x14038d18c: pop rax
    rax = v21828;

    // 0x1426705d9: mov rax, qword ptr [r12]
    rax = v22177;

    // 0x1417ee450: mov rbp, rsp
    rbp = v22270;

    // 0x1417ee453: sub rsp, 0xf8
    rsp = 0x7fff001fed38;

    // 0x1417ee45a: mov rax, qword ptr [r12 + 0xa8]
    rax = v21815;

    // 0x1417ee462: mov rsi, qword ptr [r12 + 0x198]
    rsi = v22231;

    // 0x1417ee48a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v21890;

    // 0x1417ee4ad: mov r11, r8
    r11 = v22354;

    // 0x1417ee4bd: mov r8, rsi
    r8 = v22294;

    // 0x1417ee4cf: or rdx, rdi
    rdx = v22322;

    // 0x1417ee4f4: add r10, rcx
    r10 = v22403;

    // 0x1417ee511: mov rsi, r8
    rsi = v22368;

    // 0x1417ee524: imul r8, r11
    r8 = v22473;

    // 0x1417ee528: mov r14, r11
    r14 = v22356;

    // 0x1417ee577: mov r11, rsi
    r11 = v22461;

    // 0x1417ee581: sub rdx, rcx
    rdx = v22589;

    // 0x1417ee591: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v21906;

    // 0x1417ee5a0: add r8, rcx
    r8 = v22621;

    // 0x1417ee5a3: add r8, rsi
    r8 = v22629;

    // 0x1417ee5a6: mov rdi, rdx
    rdi = v22615;

    // 0x1417ee5a9: mov rsi, rdx
    rsi = v22615;

    // 0x1417ee5ba: mov rax, rsi
    rax = v22649;

    // 0x1417ee5c0: mov rcx, rax
    rcx = v22660;

    // 0x1417ee5cb: mov r13, r12
    r13 = v22173;

    // 0x1417ee5db: lea r15, [r9 + r12]
    r15 = 0x206fd29313dc32b5;

    // 0x1417ee5ec: mov rax, qword ptr [r13 + 0x150]
    rax = v21903;

    // 0x1417ee5fa: lea rbx, [r11 + rax]
    rbx = t287;

    // 0x1417ee5fe: imul rbx, r14
    rbx = v22715;

    // 0x1417ee60f: mov r14, rdi
    r14 = v22645;

    // 0x1417ee623: add rax, rcx
    rax = v22665;

    // 0x1417ee632: lea rcx, [rax + rsi]
    rcx = v22766;

    // 0x1417ee639: add rsi, rsi
    rsi = v22770;

    // 0x1417ee63c: mov rdi, rcx
    rdi = v22768;

    // 0x1417ee63f: sub rcx, rsi
    rcx = v22768;

    // 0x1417ee642: mov rsi, rax
    rsi = v22750;

    // 0x1417ee658: mov r9, rax
    r9 = v22750;

    // 0x1417ee682: mov rax, qword ptr [r13]
    rax = v22210;

    // 0x1417ee68a: mov rax, qword ptr [r13 + 8]
    rax = v21495;

    // 0x1417ee695: mov rax, qword ptr [r13 + 0x30]
    rax = v21296;

    // 0x1417ee69d: mov rax, qword ptr [r13 + 0x48]
    rax = v21546;

    // 0x1417ee6a8: mov rax, qword ptr [r13 + 0x88]
    rax = v21543;

    // 0x1417ee6b3: mov rax, qword ptr [r13 + 0xf8]
    rax = v21549;

    // 0x1417ee6be: mov rax, qword ptr [r13 + 0x100]
    rax = v21555;

    // 0x1417ee6cc: mov rax, qword ptr [r13 + 0x158]
    rax = v21540;

    // 0x1417ee6d7: mov rax, qword ptr [r13 + 0x170]
    rax = v21502;

    // 0x1417ee6ef: mov r10, qword ptr [rax + r10]
    r10 = 0x0;

    // 0x1417ee716: mov r13, qword ptr [rbp - 0x40]
    r13 = v22461;

    // 0x1417ee71d: add r12, rbx
    r12 = t288;

    // 0x1417ee720: sub rax, r12
    rax = t289;

    // 0x1417ee723: sub r11, rbx
    r11 = t290;

    // 0x1417ee726: add r11, rdx
    r11 = t291;

    // 0x1417ee729: mov r12, qword ptr [rbp - 0x18]
    r12 = v22322;

    // 0x1417ee731: sub rax, r11
    rax = v23089;

    // 0x1417ee73e: add rcx, rax
    rcx = t292;

    // 0x1417ee741: add rbx, r15
    rbx = t293;

    // 0x1417ee744: add rbx, r11
    rbx = v23137;

    // 0x1417ee751: add rax, rbx
    rax = t294;

    // 0x1417ee759: add rax, rcx
    rax = v23155;

    // 0x1417ee782: mov rax, rcx
    rax = v23190;

    // 0x1417ee785: mov r9, rcx
    r9 = v23190;

    // 0x1417ee788: xor rax, rsi
    rax = v23194;

    // 0x1417ee78f: mov rcx, rax
    rcx = v23207;

    // 0x1417ee796: mov rdx, rax
    rdx = v23207;

    // 0x1417ee7ad: mov r8, r9
    r8 = v23198;

    // 0x1417ee7b0: xor r8, rdi
    r8 = v23243;

    // 0x1417ee7b7: mov rcx, r8
    rcx = v23254;

    // 0x1417ee7be: mov rax, r8
    rax = v23254;

    // 0x1417ee7e0: mov rdi, r9
    rdi = v23198;

    // 0x1417ee7e3: mov r11, r9
    r11 = v23198;

    // 0x1417ee7e6: xor rdi, rsi
    rdi = v23305;

    // 0x1417ee7ed: mov rcx, rdi
    rcx = v23318;

    // 0x1417ee7f4: mov r9, rdi
    r9 = v23318;

    // 0x1417ee808: add r8, rdx
    r8 = 0x81e99fb968c98d72;

    // 0x1417ee82c: mov rdi, r11
    rdi = v23309;

    // 0x1417ee836: xor rdi, rdx
    rdi = v23384;

    // 0x1417ee83d: mov rcx, rdi
    rcx = v23406;

    // 0x1417ee844: mov r9, rdi
    r9 = v23406;

    // 0x1417ee877: mov rdi, r11
    rdi = v23309;

    // 0x1417ee87a: xor rdi, rsi
    rdi = v23478;

    // 0x1417ee881: mov rcx, rdi
    rcx = v23489;

    // 0x1417ee888: mov r9, rdi
    r9 = v23489;

    // 0x1417ee88f: shr r9, cl
    r9 = v23504;

    // 0x1417ee8b3: mov r11, rax
    r11 = v23550;

    // 0x1417ee8c4: mov rdx, r10
    rdx = v23019;

    // 0x1417ee8c7: xor rdx, rax
    rdx = v23570;

    // 0x1417ee8ce: mov rcx, rdx
    rcx = v23581;

    // 0x1417ee8d5: mov rdi, rdx
    rdi = v23581;

    // 0x1417ee8ec: mov r9, r10
    r9 = v23019;

    // 0x1417ee8ef: xor r9, rsi
    r9 = v23617;

    // 0x1417ee8f6: mov rcx, r9
    rcx = v23628;

    // 0x1417ee8fd: mov rdx, r9
    rdx = v23628;

    // 0x1417ee907: imul rdi, rax
    rdi = 0x5604add2e5e79ee3;

    // 0x1417ee912: xor rdx, rdi
    rdx = 0x242947064fbc3f41;

    // 0x1417ee915: movabs rax, 0xd1a8ca323888a623
    rax = 0xd1a8ca323888a623;

    // 0x1417ee91f: mov rsi, r10
    rsi = v23019;

    // 0x1417ee922: xor rsi, rax
    rsi = v23679;

    // 0x1417ee925: imul rsi, rax
    rsi = 0xfbfc334c410168c9;

    // 0x1417ee929: mov rcx, rsi
    rcx = v23690;

    // 0x1417ee92c: shr rcx, 0x3c
    rcx = 0xf;

    // 0x1417ee930: mov r9, rsi
    r9 = v23690;

    // 0x1417ee933: shr r9, 0x20
    r9 = 0xfbfc334c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403ab731: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023bc75: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023bc86: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141481d4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141481d6f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe0b5d2f762b7a363;

    // 0x141481d83: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe0b5d2f762b7a364;

    // 0x141481d90: mov eax, esi
    *(bytes<0>*)<sym> = t379;

    // 0x141481d92: and eax, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x141481d95: lea ecx, [rsi + 0x101]
    *(bytes<0>*)<sym> = t381;

    // 0x141481d9b: and ecx, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x141481da4: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t383;
    *(uint8_t*)0x7fff001fed36 = t384;
    *(uint8_t*)0x7fff001fed35 = t385;
    *(uint8_t*)0x7fff001fed34 = t386;
    *(uint8_t*)0x7fff001fed33 = t387;
    *(uint8_t*)0x7fff001fed32 = t388;
    *(uint8_t*)0x7fff001fed31 = t389;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x141481daf: mov esi, edx
    *(bytes<0>*)<sym> = t390;

    // 0x141481db1: and esi, r8d
    *(bytes<0>*)<sym> = t391;

    // 0x141481db4: cmp ecx, eax
    *(bytes<0>*)<sym> = t392;

    // 0x141481db6: adc edx, 0
    *(bytes<0>*)<sym> = t393;

    // 0x141481dbd: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x29;
    *(uint8_t*)0x7fff001fec96 = 0xde;
    *(uint8_t*)0x7fff001fec95 = 0xf5;
    *(uint8_t*)0x7fff001fec94 = 0x4c;
    *(uint8_t*)0x7fff001fec93 = 0xf2;
    *(uint8_t*)0x7fff001fec92 = 0xbf;
    *(uint8_t*)0x7fff001fec91 = 0xd9;
    *(uint64_t*)0x7fff001fec90 = v2903;

    // 0x141481dc6: and eax, r8d
    *(bytes<0>*)<sym> = t394;

    // 0x141481dd7: cmp eax, esi
    *(bytes<0>*)<sym> = t395;

    // 0x141481ddc: movzx eax, dl
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x141481e26: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t398;
    *(uint8_t*)0x7fff001fec3e = t399;
    *(uint8_t*)0x7fff001fec3d = t400;
    *(uint8_t*)0x7fff001fec3c = t401;
    *(uint8_t*)0x7fff001fec3b = t402;
    *(uint8_t*)0x7fff001fec3a = t403;
    *(uint8_t*)0x7fff001fec39 = t404;
    *(uint64_t*)0x7fff001fec38 = v3032;

    // 0x141481e36: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = t405;
    *(uint8_t*)0x7fff001fec2e = t406;
    *(uint8_t*)0x7fff001fec2d = t407;
    *(uint8_t*)0x7fff001fec2c = t408;
    *(uint8_t*)0x7fff001fec2b = t409;
    *(uint8_t*)0x7fff001fec2a = t410;
    *(uint8_t*)0x7fff001fec29 = t411;
    *(uint64_t*)0x7fff001fec28 = v3049;

    // 0x141481e42: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x60;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x4;
    *(uint64_t*)0x7fff001fec20 = v3062;

    // 0x141481e51: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3075;

    // 0x141481e5d: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v3088;

    // 0x141481e6c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3101;

    // 0x141481e7b: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = t412;
    *(uint8_t*)0x7fff001fec16 = t413;
    *(uint8_t*)0x7fff001fec15 = t414;
    *(uint8_t*)0x7fff001fec14 = t415;
    *(uint8_t*)0x7fff001fec13 = t416;
    *(uint8_t*)0x7fff001fec12 = t417;
    *(uint8_t*)0x7fff001fec11 = t418;
    *(uint64_t*)0x7fff001fec10 = v3114;

    // 0x141481e8a: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = t419;
    *(uint8_t*)0x7fff001fec06 = t420;
    *(uint8_t*)0x7fff001fec05 = t421;
    *(uint8_t*)0x7fff001fec04 = t422;
    *(uint8_t*)0x7fff001fec03 = t423;
    *(uint8_t*)0x7fff001fec02 = t424;
    *(uint8_t*)0x7fff001fec01 = t425;
    *(uint64_t*)0x7fff001fec00 = v3127;

    // 0x141481e99: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t426;
    *(uint8_t*)0x7fff001fecde = t427;
    *(uint8_t*)0x7fff001fecdd = t428;
    *(uint8_t*)0x7fff001fecdc = t429;
    *(uint8_t*)0x7fff001fecdb = t430;
    *(uint8_t*)0x7fff001fecda = t431;
    *(uint8_t*)0x7fff001fecd9 = t432;
    *(uint64_t*)0x7fff001fecd8 = v3140;

    // 0x141481ea8: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = t433;
    *(uint8_t*)0x7fff001febfe = t434;
    *(uint8_t*)0x7fff001febfd = t435;
    *(uint8_t*)0x7fff001febfc = t436;
    *(uint8_t*)0x7fff001febfb = t437;
    *(uint8_t*)0x7fff001febfa = t438;
    *(uint8_t*)0x7fff001febf9 = t439;
    *(uint64_t*)0x7fff001febf8 = v3153;

    // 0x141481f21: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3172;

    // 0x141481f54: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3279;

    // 0x141481f77: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0xde;
    *(uint8_t*)0x7fff001fec36 = 0x4f;
    *(uint8_t*)0x7fff001fec35 = 0xf8;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xde;
    *(uint8_t*)0x7fff001fec31 = 0xc;
    *(uint64_t*)0x7fff001fec30 = v3396;

    // 0x141481fc1: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0xf0;
    *(uint8_t*)0x7fff001fec46 = 0x83;
    *(uint8_t*)0x7fff001fec45 = 0xcc;
    *(uint8_t*)0x7fff001fec44 = 0x4;
    *(uint8_t*)0x7fff001fec43 = 0x7d;
    *(uint8_t*)0x7fff001fec42 = 0x9b;
    *(uint8_t*)0x7fff001fec41 = 0x79;
    *(uint64_t*)0x7fff001fec40 = v3483;

    // 0x141481fd9: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x141482020: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3503;

    // 0x141482039: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2827;

    // 0x14148204c: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3661;

    // 0x14148207f: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141482084: cmp r14d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148209f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3768;

    // 0x1414820a3: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482136: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee77a8b44c952e97;

    // 0x14148214e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3678;

    // 0x141482181: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6b94b7ffd54888b7;

    // 0x1414821cb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x621da815517c05e3;

    // 0x14148220c: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x141482247: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482250: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4290;

    // 0x14148228f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482298: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1414822a8: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3684;

    // 0x1414822e0: cmp r12, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414822eb: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141482301: mov qword ptr [rbp - 0x140], r15
    *(uint64_t*)0x7fff001fecf0 = v4516;

    // 0x14148230e: cmp cl, r11b
    *(bytes<0>*)<sym> = 0xff;

    // 0x141482314: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141482325: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4568;

    // 0x1414823c0: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4661;

    // 0x1414823e3: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v4653;

    // 0x141482448: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc95e34c7e42b78fb;

    // 0x14148244e: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14148245c: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4948;

    // 0x141482485: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x20;

    // 0x141482496: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482537: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482541: mov dword ptr [rbp - 0x168], r8d
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x1;
    *(uint32_t*)0x7fff001fecc8 = 0x1;

    // 0x141482577: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x6a;
    *(uint8_t*)0x7fff001fec76 = 0xd2;
    *(uint8_t*)0x7fff001fec75 = 0xf8;
    *(uint8_t*)0x7fff001fec74 = 0xfd;
    *(uint8_t*)0x7fff001fec73 = 0xa2;
    *(uint8_t*)0x7fff001fec72 = 0x94;
    *(uint8_t*)0x7fff001fec71 = 0x8f;
    *(uint64_t*)0x7fff001fec70 = v5183;

    // 0x14148258a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482594: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5326;

    // 0x1414825da: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414825e6: mov dword ptr [rbp - 0x164], esi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint32_t*)0x7fff001feccc = 0x1;

    // 0x1414825f4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5438;

    // 0x141482618: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5476;

    // 0x141482666: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5564;

    // 0x1414826c0: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v5472;

    // 0x141482738: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482745: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v5829;

    // 0x141482753: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5849;

    // 0x141482765: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5871;

    // 0x141482778: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5901;

    // 0x141482789: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14148279a: mov dword ptr [rbp - 0x170], edi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1414827a6: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5939;

    // 0x1414827b1: mov dword ptr [rbp - 0x16c], edx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1414827c0: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1414827d0: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v6032;

    // 0x1414827da: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5058;

    // 0x1414827e0: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1414827f9: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482808: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148281a: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141482820: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148282f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482863: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141482869: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x14148287c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414828e8: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x2e;
    *(uint8_t*)0x7fff001fec66 = 0x14;
    *(uint8_t*)0x7fff001fec65 = 0xe8;
    *(uint8_t*)0x7fff001fec64 = 0xb9;
    *(uint8_t*)0x7fff001fec63 = 0x21;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0x29;
    *(uint64_t*)0x7fff001fec60 = v6475;

    // 0x141482910: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6514;

    // 0x14148291e: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x17783f9b;

    // 0x141482930: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148293d: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148295f: test ecx, ecx
    *(bytes<0>*)<sym> = 0x887c065;

    // 0x14148296a: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x3440dd69;

    // 0x14148297a: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0xbbf2297;

    // 0x14148298a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482992: test ecx, ecx
    *(bytes<0>*)<sym> = 0xbbf2297;

    // 0x1414829ab: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6769;

    // 0x1414829de: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x17;
    *(uint8_t*)0x7fff001fec4a = 0x78;
    *(uint8_t*)0x7fff001fec49 = 0x3f;
    *(uint64_t*)0x7fff001fec48 = v6858;

    // 0x1414829e8: cmp dword ptr [rbp - 0x20], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414829fb: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x34;
    *(uint8_t*)0x7fff001fec52 = 0x40;
    *(uint8_t*)0x7fff001fec51 = 0xdd;
    *(uint64_t*)0x7fff001fec50 = v6903;

    // 0x141482a06: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482a0c: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482a2b: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6974;

    // 0x141482b41: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v6841;

    // 0x141482b8f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7425;

    // 0x141482b96: cmp dword ptr [rbp - 0x98], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482ba9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7462;

    // 0x141482bb5: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7481;

    // 0x141482bc5: mov dword ptr [rbp - 0x130], edx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141482bcb: cmp dword ptr [rbp - 0xd8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482be2: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v7458;

    // 0x141482c00: cmp dword ptr [rbp - 0xa8], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c1b: cmp dword ptr [rbp - 0x88], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c2a: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c44: cmp dword ptr [rbp - 0x74], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c5e: cmp dword ptr [rbp - 0x118], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c69: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c7b: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7564;

    // 0x141482dab: mov dword ptr [rbp - 0x74], edx
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141482dbd: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v8152;

    // 0x141482dd3: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v8207;

    // 0x141482dfd: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8275;

    // 0x141482f68: cmp r10, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x141482f99: and r8d, edi
    *(bytes<0>*)<sym> = t441;

    // 0x141482f9c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t442;
    *(uint8_t*)0x7fff001fed36 = t443;
    *(uint8_t*)0x7fff001fed35 = t444;
    *(uint8_t*)0x7fff001fed34 = t445;
    *(uint8_t*)0x7fff001fed33 = t446;
    *(uint8_t*)0x7fff001fed32 = t447;
    *(uint8_t*)0x7fff001fed31 = t448;
    *(uint64_t*)0x7fff001fed30 = v8734;

    // 0x141482fb1: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x63;
    *(uint8_t*)0x7fff001fece6 = 0x8b;
    *(uint8_t*)0x7fff001fece5 = 0x82;
    *(uint8_t*)0x7fff001fece4 = 0xd;
    *(uint8_t*)0x7fff001fece3 = 0x2;
    *(uint8_t*)0x7fff001fece2 = 0xd7;
    *(uint8_t*)0x7fff001fece1 = 0x39;
    *(uint64_t*)0x7fff001fece0 = v8763;

    // 0x141482fc7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8791;

    // 0x141482ff8: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8853;

    // 0x14148303d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xc9;
    *(uint8_t*)0x7fff001fed3e = 0xd1;
    *(uint8_t*)0x7fff001fed3d = 0xc3;
    *(uint8_t*)0x7fff001fed3c = 0x4d;
    *(uint8_t*)0x7fff001fed3b = 0xb1;
    *(uint8_t*)0x7fff001fed3a = 0x3;
    *(uint8_t*)0x7fff001fed39 = 0x48;
    *(uint64_t*)0x7fff001fed38 = v8938;

    // 0x14148304d: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141483050: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t449;
    *(uint8_t*)0x7fff001fed66 = t450;
    *(uint8_t*)0x7fff001fed65 = t451;
    *(uint8_t*)0x7fff001fed64 = t452;
    *(uint8_t*)0x7fff001fed63 = t453;
    *(uint8_t*)0x7fff001fed62 = t454;
    *(uint8_t*)0x7fff001fed61 = t455;
    *(uint64_t*)0x7fff001fed60 = v8885;

    // 0x141483060: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t456;
    *(uint8_t*)0x7fff001fed16 = t457;
    *(uint8_t*)0x7fff001fed15 = t458;
    *(uint8_t*)0x7fff001fed14 = t459;
    *(uint8_t*)0x7fff001fed13 = t460;
    *(uint8_t*)0x7fff001fed12 = t461;
    *(uint8_t*)0x7fff001fed11 = t462;
    *(uint64_t*)0x7fff001fed10 = v8985;

    // 0x14148306d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t463;
    *(uint8_t*)0x7fff001fed1e = t464;
    *(uint8_t*)0x7fff001fed1d = t465;
    *(uint8_t*)0x7fff001fed1c = t466;
    *(uint8_t*)0x7fff001fed1b = t467;
    *(uint8_t*)0x7fff001fed1a = t468;
    *(uint8_t*)0x7fff001fed19 = t469;
    *(uint64_t*)0x7fff001fed18 = v9008;

    // 0x141483087: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14148308c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9053;

    // 0x141483094: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v9071;

    // 0x14148309e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t470;
    *(uint8_t*)0x7fff001fedae = t471;
    *(uint8_t*)0x7fff001fedad = t472;
    *(uint8_t*)0x7fff001fedac = t473;
    *(uint8_t*)0x7fff001fedab = t474;
    *(uint8_t*)0x7fff001fedaa = t475;
    *(uint8_t*)0x7fff001feda9 = t476;
    *(uint64_t*)0x7fff001feda8 = v9086;

    // 0x1414830b2: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v9116;

    // 0x1414830d5: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v8731;

    // 0x1414830e0: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414830f8: cmp dword ptr [rbp - 0x80], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148310f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9251;

    // 0x141483116: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141483129: cmp dword ptr [rbp - 0x130], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483138: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483149: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483165: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9370;

    // 0x141483181: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x1ef6b57c;

    // 0x141483199: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x1ee0d038;

    // 0x1414831bf: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x1;
    *(uint8_t*)0x7fff001fecfa = 0x9;
    *(uint8_t*)0x7fff001fecf9 = 0x4a;
    *(uint64_t*)0x7fff001fecf8 = v9502;

    // 0x1414831c6: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x1094a84;

    // 0x1414831d0: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x1;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0x2f;
    *(uint64_t*)0x7fff001fed08 = v9528;

    // 0x1414831dd: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x11f2fc7;

    // 0x1414831e4: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9564;

    // 0x14148333b: cmp dword ptr [rbp - 0x98], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483367: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x1ef6b57c;

    // 0x14148337e: cmp dword ptr [rbp - 0xd8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483387: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483396: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x1ee0d038;

    // 0x1414834c7: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v10538;

    // 0x1414834d6: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v9970;

    // 0x1414834ec: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414834f2: cmp cl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414835a2: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v10830;

    // 0x1414835bf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbfcb7ec183f21982;

    // 0x141483608: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe093f7552286ecca;

    // 0x141483648: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x27ceca8dfa9a70ba;

    // 0x14148367a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v11094;

    // 0x1414836c4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9f6c0ee3f4704a7d;

    // 0x141483706: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x301a582ba6893f29;

    // 0x141483749: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc8710f5b0e521acd;

    // 0x141483788: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v11430;

    // 0x1414837a6: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v11467;

    // 0x141483886: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v11717;

    // 0x1414838d2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x622f680cdd41f185;

    // 0x141483907: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v11876;

    // 0x141483915: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v11905;

    // 0x141483a65: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v12278;

    // 0x141483ab3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66b8a478e647c3fc;

    // 0x141483af0: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0xb8;
    *(uint8_t*)0x7fff001fecee = 0x10;
    *(uint8_t*)0x7fff001feced = 0x33;
    *(uint8_t*)0x7fff001fecec = 0x72;
    *(uint8_t*)0x7fff001feceb = 0x3d;
    *(uint8_t*)0x7fff001fecea = 0x4e;
    *(uint8_t*)0x7fff001fece9 = 0xde;
    *(uint64_t*)0x7fff001fece8 = v12453;

    // 0x141483b6c: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x1f;
    *(uint8_t*)0x7fff001fecf6 = 0x3e;
    *(uint8_t*)0x7fff001fecf5 = 0xc2;
    *(uint8_t*)0x7fff001fecf4 = 0x82;
    *(uint8_t*)0x7fff001fecf3 = 0x56;
    *(uint8_t*)0x7fff001fecf2 = 0xe2;
    *(uint8_t*)0x7fff001fecf1 = 0x79;
    *(uint64_t*)0x7fff001fecf0 = v12608;

    // 0x141483b98: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v12435;

    // 0x141483be2: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v12555;

    // 0x141483bec: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t477;
    *(uint8_t*)0x7fff001fed96 = t478;
    *(uint8_t*)0x7fff001fed95 = t479;
    *(uint8_t*)0x7fff001fed94 = t480;
    *(uint8_t*)0x7fff001fed93 = t481;
    *(uint8_t*)0x7fff001fed92 = t482;
    *(uint8_t*)0x7fff001fed91 = t483;
    *(uint64_t*)0x7fff001fed90 = v12798;

    // 0x141483cd8: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v13128;

    // 0x141483ce3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t484;
    *(uint8_t*)0x7fff001fedb6 = t485;
    *(uint8_t*)0x7fff001fedb5 = t486;
    *(uint8_t*)0x7fff001fedb4 = t487;
    *(uint8_t*)0x7fff001fedb3 = t488;
    *(uint8_t*)0x7fff001fedb2 = t489;
    *(uint8_t*)0x7fff001fedb1 = t490;
    *(uint64_t*)0x7fff001fedb0 = v13150;

    // 0x141483d44: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v13234;

    // 0x141483d67: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141483d6d: cmp edi, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141483d87: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483e64: cmp dil, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141483e6b: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483ec4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t491;
    *(uint8_t*)0x7fff001fed86 = t492;
    *(uint8_t*)0x7fff001fed85 = t493;
    *(uint8_t*)0x7fff001fed84 = t494;
    *(uint8_t*)0x7fff001fed83 = t495;
    *(uint8_t*)0x7fff001fed82 = t496;
    *(uint8_t*)0x7fff001fed81 = t497;
    *(uint64_t*)0x7fff001fed80 = v13736;

    // 0x141484090: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v14255;

    // 0x14148415b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14547;

    // 0x141484166: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v14569;

    // 0x1414841ef: cmp rsi, rax
    *(bytes<0>*)<sym> = v14663;

    // 0x1414841fb: cmp r11, rsi
    *(bytes<0>*)<sym> = v14690;

    // 0x14148424b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v14855;

    // 0x1414842d4: cmp r8, r9
    *(bytes<0>*)<sym> = v14936;

    // 0x1414842e7: cmp rax, r8
    *(bytes<0>*)<sym> = v15016;

    // 0x1414843d9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t498;
    *(uint8_t*)0x7fff001fedf6 = t499;
    *(uint8_t*)0x7fff001fedf5 = t500;
    *(uint8_t*)0x7fff001fedf4 = t501;
    *(uint8_t*)0x7fff001fedf3 = t502;
    *(uint8_t*)0x7fff001fedf2 = t503;
    *(uint8_t*)0x7fff001fedf1 = t504;
    *(uint64_t*)0x7fff001fedf0 = v15422;

    // 0x1414843f1: cmp esi, dword ptr [rbp - 0x16c]
    *(bytes<0>*)<sym> = 0x1fa50ea3;

    // 0x14148440e: cmp ecx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = 0x1118606c;

    // 0x141484551: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x1779c000;

    // 0x14148456f: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1eb50b4d;

    // 0x1414845bd: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t505;
    *(uint8_t*)0x7fff001fecde = t506;
    *(uint8_t*)0x7fff001fecdd = t507;
    *(uint8_t*)0x7fff001fecdc = t508;
    *(uint8_t*)0x7fff001fecdb = t509;
    *(uint8_t*)0x7fff001fecda = t510;
    *(uint8_t*)0x7fff001fecd9 = t511;
    *(uint64_t*)0x7fff001fecd8 = v16047;

    // 0x1414845ec: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xf0a304ce;

    // 0x14148460d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xe8188a29;

    // 0x14148461d: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t512;
    *(uint8_t*)0x7fff001fee46 = t513;
    *(uint8_t*)0x7fff001fee45 = t514;
    *(uint8_t*)0x7fff001fee44 = t515;
    *(uint8_t*)0x7fff001fee43 = t516;
    *(uint8_t*)0x7fff001fee42 = t517;
    *(uint8_t*)0x7fff001fee41 = t518;
    *(uint64_t*)0x7fff001fee40 = v16209;

    // 0x141484624: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v16222;

    // 0x14148462f: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t526;
    *(uint8_t*)0x7fff001fee76 = t527;
    *(uint8_t*)0x7fff001fee75 = t528;
    *(uint8_t*)0x7fff001fee74 = t529;
    *(uint8_t*)0x7fff001fee73 = t530;
    *(uint8_t*)0x7fff001fee72 = t531;
    *(uint8_t*)0x7fff001fee71 = t532;
    *(uint64_t*)0x7fff001fee70 = v16235;

    // 0x14148463a: mov qword ptr [rdx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v16248;

    // 0x141484642: mov qword ptr [rdx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v16261;

    // 0x14148464d: mov qword ptr [rdx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t533;
    *(uint8_t*)0x7fff001fef46 = t534;
    *(uint8_t*)0x7fff001fef45 = t535;
    *(uint8_t*)0x7fff001fef44 = t536;
    *(uint8_t*)0x7fff001fef43 = t537;
    *(uint8_t*)0x7fff001fef42 = t538;
    *(uint8_t*)0x7fff001fef41 = t539;
    *(uint64_t*)0x7fff001fef40 = v16274;

    // 0x141484657: mov qword ptr [rdx + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t540;
    *(uint8_t*)0x7fff001fef96 = t541;
    *(uint8_t*)0x7fff001fef95 = t542;
    *(uint8_t*)0x7fff001fef94 = t543;
    *(uint8_t*)0x7fff001fef93 = t544;
    *(uint8_t*)0x7fff001fef92 = t545;
    *(uint8_t*)0x7fff001fef91 = t546;
    *(uint64_t*)0x7fff001fef90 = v15765;

    // 0x14148465e: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x17e775d7;

    // 0x1414846c6: mov qword ptr [rdx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t547;
    *(uint8_t*)0x7fff001fef9e = t548;
    *(uint8_t*)0x7fff001fef9d = t549;
    *(uint8_t*)0x7fff001fef9c = t550;
    *(uint8_t*)0x7fff001fef9b = t551;
    *(uint8_t*)0x7fff001fef9a = t552;
    *(uint8_t*)0x7fff001fef99 = t553;
    *(uint64_t*)0x7fff001fef98 = v16437;

    // 0x141484735: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t554;
    *(uint8_t*)0x7fff001fefb6 = t555;
    *(uint8_t*)0x7fff001fefb5 = t556;
    *(uint8_t*)0x7fff001fefb4 = t557;
    *(uint8_t*)0x7fff001fefb3 = t558;
    *(uint8_t*)0x7fff001fefb2 = t559;
    *(uint8_t*)0x7fff001fefb1 = t560;
    *(uint64_t*)0x7fff001fefb0 = v16579;

    // 0x1414848c9: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v17082;

    // 0x1414848d0: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v16616;

    // 0x141f7ab75: push rbp
    *(uint8_t*)0x7fff001fee37 = t561;
    *(uint8_t*)0x7fff001fee36 = t562;
    *(uint8_t*)0x7fff001fee35 = t563;
    *(uint8_t*)0x7fff001fee34 = t564;
    *(uint8_t*)0x7fff001fee33 = t565;
    *(uint8_t*)0x7fff001fee32 = t566;
    *(uint8_t*)0x7fff001fee31 = t567;
    *(uint64_t*)0x7fff001fee30 = v17342;

    // 0x141f7ab9d: mov ecx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x141f7ab9f: and ecx, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x141f7aba1: lea edi, [rsi + 0xd8]
    *(bytes<0>*)<sym> = t570;

    // 0x141f7aba7: and edi, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x141f7abaf: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t572;
    *(uint8_t*)0x7fff001fedfe = t573;
    *(uint8_t*)0x7fff001fedfd = t574;
    *(uint8_t*)0x7fff001fedfc = t575;
    *(uint8_t*)0x7fff001fedfb = t576;
    *(uint8_t*)0x7fff001fedfa = t577;
    *(uint8_t*)0x7fff001fedf9 = t578;
    *(uint64_t*)0x7fff001fedf8 = v17369;

    // 0x141f7abb7: mov esi, edx
    *(bytes<0>*)<sym> = t579;

    // 0x141f7abb9: and esi, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x141f7abbb: cmp edi, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x141f7abbd: adc edx, 0
    *(bytes<0>*)<sym> = t582;

    // 0x141f7abc2: and ecx, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x141f7abd2: cmp ecx, esi
    *(bytes<0>*)<sym> = t584;

    // 0x141f7abd4: adc edx, 0
    *(bytes<0>*)<sym> = t585;

    // 0x141f7abf5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf1af79a1fd13e8c9;

    // 0x141f7ac06: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf1af79a1fd13e8ca;

    // 0x141f7ac1e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x228055d2a04c351a;

    // 0x141f7ac2f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x228055d2a04c3519;

    // 0x141f7ac81: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd58b7e53ad77a116;

    // 0x141f7acb8: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v17672;

    // 0x141f7accd: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v17750;

    // 0x141f7ad69: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7ad71: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7ad7c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t586;
    *(uint8_t*)0x7fff001fedde = t587;
    *(uint8_t*)0x7fff001feddd = t588;
    *(uint8_t*)0x7fff001feddc = t589;
    *(uint8_t*)0x7fff001feddb = t590;
    *(uint8_t*)0x7fff001fedda = t591;
    *(uint8_t*)0x7fff001fedd9 = t592;
    *(uint64_t*)0x7fff001fedd8 = v17964;

    // 0x141f7ad85: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t593;
    *(uint8_t*)0x7fff001fed86 = t594;
    *(uint8_t*)0x7fff001fed85 = t595;
    *(uint8_t*)0x7fff001fed84 = t596;
    *(uint8_t*)0x7fff001fed83 = t597;
    *(uint8_t*)0x7fff001fed82 = t598;
    *(uint8_t*)0x7fff001fed81 = t599;
    *(uint64_t*)0x7fff001fed80 = v17977;

    // 0x141f7ad91: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t600;
    *(uint8_t*)0x7fff001fee06 = t601;
    *(uint8_t*)0x7fff001fee05 = t602;
    *(uint8_t*)0x7fff001fee04 = t603;
    *(uint8_t*)0x7fff001fee03 = t604;
    *(uint8_t*)0x7fff001fee02 = t605;
    *(uint8_t*)0x7fff001fee01 = t606;
    *(uint64_t*)0x7fff001fee00 = v17990;

    // 0x141f7ada2: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v18005;

    // 0x141f7adb1: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t607;
    *(uint8_t*)0x7fff001fed7e = t608;
    *(uint8_t*)0x7fff001fed7d = t609;
    *(uint8_t*)0x7fff001fed7c = t610;
    *(uint8_t*)0x7fff001fed7b = t611;
    *(uint8_t*)0x7fff001fed7a = t612;
    *(uint8_t*)0x7fff001fed79 = t613;
    *(uint64_t*)0x7fff001fed78 = v18018;

    // 0x141f7adc0: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t614;
    *(uint8_t*)0x7fff001fed6e = t615;
    *(uint8_t*)0x7fff001fed6d = t616;
    *(uint8_t*)0x7fff001fed6c = t617;
    *(uint8_t*)0x7fff001fed6b = t618;
    *(uint8_t*)0x7fff001fed6a = t619;
    *(uint8_t*)0x7fff001fed69 = t620;
    *(uint64_t*)0x7fff001fed68 = v18031;

    // 0x141f7adcf: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v18044;

    // 0x141f7addb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t628;
    *(uint8_t*)0x7fff001fedee = t629;
    *(uint8_t*)0x7fff001feded = t630;
    *(uint8_t*)0x7fff001fedec = t631;
    *(uint8_t*)0x7fff001fedeb = t632;
    *(uint8_t*)0x7fff001fedea = t633;
    *(uint8_t*)0x7fff001fede9 = t634;
    *(uint64_t*)0x7fff001fede8 = v18057;

    // 0x141f7ade7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t635;
    *(uint8_t*)0x7fff001fed5e = t636;
    *(uint8_t*)0x7fff001fed5d = t637;
    *(uint8_t*)0x7fff001fed5c = t638;
    *(uint8_t*)0x7fff001fed5b = t639;
    *(uint8_t*)0x7fff001fed5a = t640;
    *(uint8_t*)0x7fff001fed59 = t641;
    *(uint64_t*)0x7fff001fed58 = v18070;

    // 0x141f7adf6: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v18083;

    // 0x141f7ae01: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v18096;

    // 0x141f7ae19: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v18132;

    // 0x141f7ae4e: mov qword ptr [rcx + r8], rax
    *(uint64_t*)0x7fff001ff008 = v18190;

    // 0x141f7af73: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6998cd79ed0e757e;

    // 0x141f7af83: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v18552;

    // 0x141f7b03b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v18003;

    // 0x141f7b07e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v18846;

    // 0x141f7b0a4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v18889;

    // 0x141f7b0d4: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xe7;
    *(uint8_t*)0x7fff001fed96 = 0x43;
    *(uint8_t*)0x7fff001fed95 = 0xed;
    *(uint8_t*)0x7fff001fed94 = 0x27;
    *(uint8_t*)0x7fff001fed93 = 0x38;
    *(uint8_t*)0x7fff001fed92 = 0xea;
    *(uint8_t*)0x7fff001fed91 = 0x8f;
    *(uint64_t*)0x7fff001fed90 = v18958;

    // 0x141f7b1b1: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v17373;

    // 0x141f7b1bc: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v17332;

    // 0x141f7b1d3: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v19263;

    // 0x141f7b1de: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t642;
    *(uint8_t*)0x7fff001fedb6 = t643;
    *(uint8_t*)0x7fff001fedb5 = t644;
    *(uint8_t*)0x7fff001fedb4 = t645;
    *(uint8_t*)0x7fff001fedb3 = t646;
    *(uint8_t*)0x7fff001fedb2 = t647;
    *(uint8_t*)0x7fff001fedb1 = t648;
    *(uint64_t*)0x7fff001fedb0 = v19280;

    // 0x141f7b22a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t649;
    *(uint8_t*)0x7fff001fedbe = t650;
    *(uint8_t*)0x7fff001fedbd = t651;
    *(uint8_t*)0x7fff001fedbc = t652;
    *(uint8_t*)0x7fff001fedbb = t653;
    *(uint8_t*)0x7fff001fedba = t654;
    *(uint8_t*)0x7fff001fedb9 = t655;
    *(uint64_t*)0x7fff001fedb8 = v19376;

    // 0x141f7b345: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v19709;

    // 0x141f7b392: cmp rax, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x141f7b402: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v19861;

    // 0x141f7b409: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t657;
    *(uint8_t*)0x7fff001fee16 = t658;
    *(uint8_t*)0x7fff001fee15 = t659;
    *(uint8_t*)0x7fff001fee14 = t660;
    *(uint8_t*)0x7fff001fee13 = t661;
    *(uint8_t*)0x7fff001fee12 = t662;
    *(uint8_t*)0x7fff001fee11 = t663;
    *(uint64_t*)0x7fff001fee10 = v19971;

    // 0x141f7b411: mov esi, edx
    *(bytes<0>*)<sym> = t664;

    // 0x141f7b418: and esi, eax
    *(bytes<0>*)<sym> = t665;

    // 0x141f7b421: lea ecx, [r9 + rdx]
    *(bytes<0>*)<sym> = t664;

    // 0x141f7b425: and ecx, eax
    *(bytes<0>*)<sym> = t666;

    // 0x141f7b431: mov ebx, edi
    *(bytes<0>*)<sym> = t667;

    // 0x141f7b433: and ebx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x141f7b444: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b44b: add edi, edx
    *(bytes<0>*)<sym> = t667;

    // 0x141f7b461: add edi, r8d
    *(bytes<0>*)<sym> = t669;

    // 0x141f7b467: and esi, r10d
    *(bytes<0>*)<sym> = t670;

    // 0x141f7b46c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b474: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b4c6: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v20216;

    // 0x141f7b510: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t671;
    *(uint8_t*)0x7fff001fedfe = t672;
    *(uint8_t*)0x7fff001fedfd = t673;
    *(uint8_t*)0x7fff001fedfc = t674;
    *(uint8_t*)0x7fff001fedfb = t675;
    *(uint8_t*)0x7fff001fedfa = t676;
    *(uint8_t*)0x7fff001fedf9 = t677;
    *(uint64_t*)0x7fff001fedf8 = v20356;

    // 0x141f7b525: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v20396;

    // 0x141f7b579: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v20497;

    // 0x141f7b5a4: movzx r11d, dl
    *(bytes<0>*)<sym> = t678;
    *(bytes<0>*)<sym> = t679;

    // 0x141f7b638: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141f7b640: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141f7b65c: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b674: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7b681: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t680;
    *(uint8_t*)0x7fff001fee46 = t681;
    *(uint8_t*)0x7fff001fee45 = t682;
    *(uint8_t*)0x7fff001fee44 = t683;
    *(uint8_t*)0x7fff001fee43 = t684;
    *(uint8_t*)0x7fff001fee42 = t685;
    *(uint8_t*)0x7fff001fee41 = t686;
    *(uint64_t*)0x7fff001fee40 = v20869;

    // 0x141f7b689: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t687;
    *(uint8_t*)0x7fff001fee4e = t688;
    *(uint8_t*)0x7fff001fee4d = t689;
    *(uint8_t*)0x7fff001fee4c = t690;
    *(uint8_t*)0x7fff001fee4b = t691;
    *(uint8_t*)0x7fff001fee4a = t692;
    *(uint8_t*)0x7fff001fee49 = t693;
    *(uint64_t*)0x7fff001fee48 = v20882;

    // 0x141f7b692: mov qword ptr [r12 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v20895;

    // 0x141f7b697: mov qword ptr [r12 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v20431;

    // 0x141f7b69c: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fef28 = v20473;

    // 0x141f7b6a8: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v20930;

    // 0x141f7b6b0: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t694;
    *(uint8_t*)0x7fff001fef46 = t695;
    *(uint8_t*)0x7fff001fef45 = t696;
    *(uint8_t*)0x7fff001fef44 = t697;
    *(uint8_t*)0x7fff001fef43 = t698;
    *(uint8_t*)0x7fff001fef42 = t699;
    *(uint8_t*)0x7fff001fef41 = t700;
    *(uint64_t*)0x7fff001fef40 = v20577;

    // 0x141f7b6b8: mov qword ptr [r12 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t701;
    *(uint8_t*)0x7fff001fef9e = t702;
    *(uint8_t*)0x7fff001fef9d = t703;
    *(uint8_t*)0x7fff001fef9c = t704;
    *(uint8_t*)0x7fff001fef9b = t705;
    *(uint8_t*)0x7fff001fef9a = t706;
    *(uint8_t*)0x7fff001fef99 = t707;
    *(uint64_t*)0x7fff001fef98 = v20658;

    // 0x141f7b6ec: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v21018;

    // 0x141f7b71e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t708;
    *(uint8_t*)0x7fff001fefde = t709;
    *(uint8_t*)0x7fff001fefdd = t710;
    *(uint8_t*)0x7fff001fefdc = t711;
    *(uint8_t*)0x7fff001fefdb = t712;
    *(uint8_t*)0x7fff001fefda = t713;
    *(uint8_t*)0x7fff001fefd9 = t714;
    *(uint64_t*)0x7fff001fefd8 = v21063;

    // 0x140429d2d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x9d;
    *(uint64_t*)0x7fff001feff8 = 0x140429d31;

    // 0x14023cecb: push r15
    *(uint8_t*)0x7fff001feff7 = t715;
    *(uint8_t*)0x7fff001feff6 = t716;
    *(uint8_t*)0x7fff001feff5 = t717;
    *(uint8_t*)0x7fff001feff4 = t718;
    *(uint8_t*)0x7fff001feff3 = t719;
    *(uint8_t*)0x7fff001feff2 = t720;
    *(uint8_t*)0x7fff001feff1 = t721;
    *(uint64_t*)0x7fff001feff0 = v21326;

    // 0x14023cecd: push r14
    *(uint8_t*)0x7fff001fefef = t722;
    *(uint8_t*)0x7fff001fefee = t723;
    *(uint8_t*)0x7fff001fefed = t724;
    *(uint8_t*)0x7fff001fefec = t725;
    *(uint8_t*)0x7fff001fefeb = t726;
    *(uint8_t*)0x7fff001fefea = t727;
    *(uint8_t*)0x7fff001fefe9 = t728;
    *(uint64_t*)0x7fff001fefe8 = v21302;

    // 0x14023cecf: push r13
    *(uint8_t*)0x7fff001fefe7 = t729;
    *(uint8_t*)0x7fff001fefe6 = t730;
    *(uint8_t*)0x7fff001fefe5 = t731;
    *(uint8_t*)0x7fff001fefe4 = t732;
    *(uint8_t*)0x7fff001fefe3 = t733;
    *(uint8_t*)0x7fff001fefe2 = t734;
    *(uint8_t*)0x7fff001fefe1 = t735;
    *(uint64_t*)0x7fff001fefe0 = v21324;

    // 0x14023ced1: push r12
    *(uint64_t*)0x7fff001fefd8 = v21300;

    // 0x14023ced3: push rsi
    *(uint8_t*)0x7fff001fefd7 = t736;
    *(uint8_t*)0x7fff001fefd6 = t737;
    *(uint8_t*)0x7fff001fefd5 = t738;
    *(uint8_t*)0x7fff001fefd4 = t739;
    *(uint8_t*)0x7fff001fefd3 = t740;
    *(uint8_t*)0x7fff001fefd2 = t741;
    *(uint8_t*)0x7fff001fefd1 = t742;
    *(uint64_t*)0x7fff001fefd0 = v21310;

    // 0x14023ced4: push rdi
    *(uint8_t*)0x7fff001fefcf = t743;
    *(uint8_t*)0x7fff001fefce = t744;
    *(uint8_t*)0x7fff001fefcd = t745;
    *(uint8_t*)0x7fff001fefcc = t746;
    *(uint8_t*)0x7fff001fefcb = t747;
    *(uint8_t*)0x7fff001fefca = t748;
    *(uint8_t*)0x7fff001fefc9 = t749;
    *(uint64_t*)0x7fff001fefc8 = v21342;

    // 0x14023ced5: push rbp
    *(uint8_t*)0x7fff001fefc7 = t750;
    *(uint8_t*)0x7fff001fefc6 = t751;
    *(uint8_t*)0x7fff001fefc5 = t752;
    *(uint8_t*)0x7fff001fefc4 = t753;
    *(uint8_t*)0x7fff001fefc3 = t754;
    *(uint8_t*)0x7fff001fefc2 = t755;
    *(uint8_t*)0x7fff001fefc1 = t756;
    *(uint64_t*)0x7fff001fefc0 = v21332;

    // 0x14023ced6: push rbx
    *(uint8_t*)0x7fff001fefbf = t757;
    *(uint8_t*)0x7fff001fefbe = t758;
    *(uint8_t*)0x7fff001fefbd = t759;
    *(uint8_t*)0x7fff001fefbc = t760;
    *(uint8_t*)0x7fff001fefbb = t761;
    *(uint8_t*)0x7fff001fefba = t762;
    *(uint8_t*)0x7fff001fefb9 = t763;
    *(uint64_t*)0x7fff001fefb8 = v21340;

    // 0x14023cf03: test rsi, rsi
    *(bytes<0>*)<sym> = v21474;

    // 0x140429d39: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x9d;
    *(uint64_t*)0x7fff001fee38 = 0x140429d3e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v21495;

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
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x30;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v21296;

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
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x30;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v21546;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t764;
    *(uint8_t*)0x7fff001fee96 = t765;
    *(uint8_t*)0x7fff001fee95 = t766;
    *(uint8_t*)0x7fff001fee94 = t767;
    *(uint8_t*)0x7fff001fee93 = t768;
    *(uint8_t*)0x7fff001fee92 = t769;
    *(uint8_t*)0x7fff001fee91 = t770;
    *(uint64_t*)0x7fff001fee90 = v21552;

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
    *(uint8_t*)0x7fff001feecf = t771;
    *(uint8_t*)0x7fff001feece = t772;
    *(uint8_t*)0x7fff001feecd = t773;
    *(uint8_t*)0x7fff001feecc = t774;
    *(uint8_t*)0x7fff001feecb = t775;
    *(uint8_t*)0x7fff001feeca = t776;
    *(uint8_t*)0x7fff001feec9 = t777;
    *(uint64_t*)0x7fff001feec8 = v21543;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v21524;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v21767;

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
    *(uint64_t*)0x7fff001fee30 = v21781;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v21815;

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
    *(uint64_t*)0x7fff001fee28 = v21828;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t778;
    *(uint8_t*)0x7fff001fee26 = t779;
    *(uint8_t*)0x7fff001fee25 = t780;
    *(uint8_t*)0x7fff001fee24 = t781;
    *(uint8_t*)0x7fff001fee23 = t782;
    *(uint8_t*)0x7fff001fee22 = t783;
    *(uint8_t*)0x7fff001fee21 = t784;
    *(uint64_t*)0x7fff001fee20 = v21534;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v21890;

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
    *(uint8_t*)0x7fff001fef2f = 0x35;
    *(uint8_t*)0x7fff001fef2e = 0x30;
    *(uint8_t*)0x7fff001fef2d = 0x39;
    *(uint8_t*)0x7fff001fef2c = 0x1e;
    *(uint8_t*)0x7fff001fef2b = 0xf0;
    *(uint8_t*)0x7fff001fef2a = 0xf5;
    *(uint8_t*)0x7fff001fef29 = 0xb1;
    *(uint64_t*)0x7fff001fef28 = v21320;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v21906;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t785;
    *(uint8_t*)0x7fff001fef3e = t786;
    *(uint8_t*)0x7fff001fef3d = t787;
    *(uint8_t*)0x7fff001fef3c = t788;
    *(uint8_t*)0x7fff001fef3b = t789;
    *(uint8_t*)0x7fff001fef3a = t790;
    *(uint8_t*)0x7fff001fef39 = t791;
    *(uint64_t*)0x7fff001fef38 = v21549;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t792;
    *(uint8_t*)0x7fff001fef46 = t793;
    *(uint8_t*)0x7fff001fef45 = t794;
    *(uint8_t*)0x7fff001fef44 = t795;
    *(uint8_t*)0x7fff001fef43 = t796;
    *(uint8_t*)0x7fff001fef42 = t797;
    *(uint8_t*)0x7fff001fef41 = t798;
    *(uint64_t*)0x7fff001fef40 = v21555;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v21328;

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
    *(uint8_t*)0x7fff001fef67 = t799;
    *(uint8_t*)0x7fff001fef66 = t800;
    *(uint8_t*)0x7fff001fef65 = t801;
    *(uint8_t*)0x7fff001fef64 = t802;
    *(uint8_t*)0x7fff001fef63 = t803;
    *(uint8_t*)0x7fff001fef62 = t804;
    *(uint8_t*)0x7fff001fef61 = t805;
    *(uint64_t*)0x7fff001fef60 = v21537;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v21334;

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
    *(uint8_t*)0x7fff001fef97 = t806;
    *(uint8_t*)0x7fff001fef96 = t807;
    *(uint8_t*)0x7fff001fef95 = t808;
    *(uint8_t*)0x7fff001fef94 = t809;
    *(uint8_t*)0x7fff001fef93 = t810;
    *(uint8_t*)0x7fff001fef92 = t811;
    *(uint8_t*)0x7fff001fef91 = t812;
    *(uint64_t*)0x7fff001fef90 = v21903;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t813;
    *(uint8_t*)0x7fff001fef9e = t814;
    *(uint8_t*)0x7fff001fef9d = t815;
    *(uint8_t*)0x7fff001fef9c = t816;
    *(uint8_t*)0x7fff001fef9b = t817;
    *(uint8_t*)0x7fff001fef9a = t818;
    *(uint8_t*)0x7fff001fef99 = t819;
    *(uint64_t*)0x7fff001fef98 = v21540;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x28;
    *(uint8_t*)0x7fff001fefb1 = 0xc8;
    *(uint64_t*)0x7fff001fefb0 = v21502;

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

    // 0x140429d48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v22177;

    // 0x1426705ea: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x44;
    *(uint8_t*)0x7fff001fee46 = 0xe0;
    *(uint8_t*)0x7fff001fee45 = 0xa4;
    *(uint8_t*)0x7fff001fee44 = 0x53;
    *(uint8_t*)0x7fff001fee43 = 0x40;
    *(uint8_t*)0x7fff001fee42 = 0xfc;
    *(uint8_t*)0x7fff001fee41 = 0x35;
    *(uint64_t*)0x7fff001fee40 = v22210;

    // 0x1426705fb: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x55;
    *(uint8_t*)0x7fff001fefde = 0x1f;
    *(uint8_t*)0x7fff001fefdd = 0x91;
    *(uint8_t*)0x7fff001fefdc = 0xbc;
    *(uint8_t*)0x7fff001fefdb = 0xf6;
    *(uint8_t*)0x7fff001fefda = 0xcf;
    *(uint8_t*)0x7fff001fefd9 = 0x7f;
    *(uint64_t*)0x7fff001fefd8 = v22231;

    // 0x1417ee44f: push rbp
    *(uint8_t*)0x7fff001fee37 = t799;
    *(uint8_t*)0x7fff001fee36 = t800;
    *(uint8_t*)0x7fff001fee35 = t801;
    *(uint8_t*)0x7fff001fee34 = t802;
    *(uint8_t*)0x7fff001fee33 = t803;
    *(uint8_t*)0x7fff001fee32 = t804;
    *(uint8_t*)0x7fff001fee31 = t805;
    *(uint64_t*)0x7fff001fee30 = v21537;

    // 0x1417ee483: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xd08917defecfbc08;

    // 0x1417ee492: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v22324;

    // 0x1417ee4a6: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1c391f370c358952;

    // 0x1417ee4ba: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1c391f370c358951;

    // 0x1417ee4c8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22372;

    // 0x1417ee4d2: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22322;

    // 0x1417ee52b: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22356;

    // 0x1417ee55f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x6439de5995e16b0a;

    // 0x1417ee566: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22554;

    // 0x1417ee57a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x55;
    *(uint8_t*)0x7fff001fedf6 = 0x1f;
    *(uint8_t*)0x7fff001fedf5 = 0x91;
    *(uint8_t*)0x7fff001fedf4 = 0xbc;
    *(uint8_t*)0x7fff001fedf3 = 0xf6;
    *(uint8_t*)0x7fff001fedf2 = 0xcf;
    *(uint8_t*)0x7fff001fedf1 = 0x7f;
    *(uint64_t*)0x7fff001fedf0 = v22461;

    // 0x1417ee5f3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t820;
    *(uint8_t*)0x7fff001fed5e = t821;
    *(uint8_t*)0x7fff001fed5d = t822;
    *(uint8_t*)0x7fff001fed5c = t823;
    *(uint8_t*)0x7fff001fed5b = t824;
    *(uint8_t*)0x7fff001fed5a = t825;
    *(uint8_t*)0x7fff001fed59 = t826;
    *(uint64_t*)0x7fff001fed58 = v22702;

    // 0x1417ee612: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22645;

    // 0x1417ee66f: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ee678: cmp rdi, r9
    *(bytes<0>*)<sym> = v22829;

    // 0x1417ee67b: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v22679;

    // 0x1417ee686: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x44;
    *(uint8_t*)0x7fff001fedc6 = 0xe0;
    *(uint8_t*)0x7fff001fedc5 = 0xa4;
    *(uint8_t*)0x7fff001fedc4 = 0x53;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0xfc;
    *(uint8_t*)0x7fff001fedc1 = 0x35;
    *(uint64_t*)0x7fff001fedc0 = v22900;

    // 0x1417ee68e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22913;

    // 0x1417ee699: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x30;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22926;

    // 0x1417ee6a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x30;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22939;

    // 0x1417ee6af: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t827;
    *(uint8_t*)0x7fff001fee26 = t828;
    *(uint8_t*)0x7fff001fee25 = t829;
    *(uint8_t*)0x7fff001fee24 = t830;
    *(uint8_t*)0x7fff001fee23 = t831;
    *(uint8_t*)0x7fff001fee22 = t832;
    *(uint8_t*)0x7fff001fee21 = t833;
    *(uint64_t*)0x7fff001fee20 = v22952;

    // 0x1417ee6ba: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t834;
    *(uint8_t*)0x7fff001fee0e = t835;
    *(uint8_t*)0x7fff001fee0d = t836;
    *(uint8_t*)0x7fff001fee0c = t837;
    *(uint8_t*)0x7fff001fee0b = t838;
    *(uint8_t*)0x7fff001fee0a = t839;
    *(uint8_t*)0x7fff001fee09 = t840;
    *(uint64_t*)0x7fff001fee08 = v22965;

    // 0x1417ee6c5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t841;
    *(uint8_t*)0x7fff001fed6e = t842;
    *(uint8_t*)0x7fff001fed6d = t843;
    *(uint8_t*)0x7fff001fed6c = t844;
    *(uint8_t*)0x7fff001fed6b = t845;
    *(uint8_t*)0x7fff001fed6a = t846;
    *(uint8_t*)0x7fff001fed69 = t847;
    *(uint64_t*)0x7fff001fed68 = v22978;

    // 0x1417ee6d3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t848;
    *(uint8_t*)0x7fff001fedce = t849;
    *(uint8_t*)0x7fff001fedcd = t850;
    *(uint8_t*)0x7fff001fedcc = t851;
    *(uint8_t*)0x7fff001fedcb = t852;
    *(uint8_t*)0x7fff001fedca = t853;
    *(uint8_t*)0x7fff001fedc9 = t854;
    *(uint64_t*)0x7fff001fedc8 = v22991;

    // 0x1417ee6de: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x28;
    *(uint8_t*)0x7fff001fed51 = 0xc8;
    *(uint64_t*)0x7fff001fed50 = v23004;

    // 0x1417ee705: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xbb;
    *(uint8_t*)0x7fff001fed76 = 0x7b;
    *(uint8_t*)0x7fff001fed75 = 0xa0;
    *(uint8_t*)0x7fff001fed74 = 0xad;
    *(uint8_t*)0x7fff001fed73 = 0xc3;
    *(uint8_t*)0x7fff001fed72 = 0x7b;
    *(uint8_t*)0x7fff001fed71 = 0xaa;
    *(uint64_t*)0x7fff001fed70 = v23052;

    // 0x1417ee766: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = t855;
    *(uint8_t*)0x7fff001ff00e = t856;
    *(uint8_t*)0x7fff001ff00d = t857;
    *(uint8_t*)0x7fff001ff00c = t858;
    *(uint8_t*)0x7fff001ff00b = t859;
    *(uint8_t*)0x7fff001ff00a = t860;
    *(uint8_t*)0x7fff001ff009 = t861;
    *(uint64_t*)0x7fff001ff008 = v23167;

    // 0x1417ee82f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23309;

    // 0x1417ee8a6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa865a3e6e1e51f9a;

    // 0x1417ee8b6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v23550;
```
