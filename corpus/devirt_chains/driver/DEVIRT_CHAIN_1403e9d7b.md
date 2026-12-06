# Devirtualized pseudocode — chain driver_1403e9d7b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e9d7b` |
| seed | `0x6e2b230517c97415` |
| insns_emulated | `4000` |
| expected_insns | `2153` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff46ab88231026ed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2061 |
| raw mem_writes | 4986 |
| stmts after lifting | 3557 |
| constant-only writes before fold | 2112 |
| constant-only writes after fold  | 2112 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 1435 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.63 |

## Final register state (meta.final_regs)

```
   rax = 0xff46ab88231018fb
   rcx = 0x0
   rdx = 0x7fff001ff048
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff46ab88231026ef
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4073)
    t2 = (v4078 ^ v4076)
    t3 = (v4082 * v4076)
    t4 = (v4093 >> 0x3c)
    t5 = (v4102 >> 0x20)
    t6 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
    t7 = (v4111 ^ v4089)
    t8 = (v4125 * v4076)
    t9 = (v4138 ^ v4136)
   t10 = (v4140 * v4136)
   t11 = (v4151 >> 0x3c)
   t12 = (v4160 >> 0x20)
   t13 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t14 = (v4169 ^ v4147)
   t15 = (v4176 * v4136)
   t16 = (v4183 ^ v4132)
   t17 = (v4194 ^ v4187)
   t18 = (v4205 ^ v4203)
   t19 = (v4218 * v4203)
   t20 = (v4229 >> 0x3c)
   t21 = (v4238 >> 0x20)
   t22 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t23 = (v4247 ^ v4225)
   t24 = (v4254 * v4203)
   t25 = (v4261 ^ v4132)
   t26 = (v4283 ^ v4265)
   t27 = (v4285 | v4196)
   t28 = concat(0x0, ((v4304 == 1) ? 0x1 : 0x0))
   t29 = (v4321 ^ v4319)
   t30 = (v4323 * v4319)
   t31 = (v4334 >> 0x3c)
   t32 = (v4343 >> 0x20)
   t33 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t34 = (v4352 ^ v4330)
   t35 = (v4359 * v4319)
   t36 = (v4366 ^ v4132)
   t37 = (v4377 ^ v4370)
   t38 = concat(0x0, ((v4384 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4401)
   t40 = (v4485 | v4454)
   t41 = (v4492 * v4501)
   t42 = (v4515 - v4509)
   t43 = (v4509 + v4535)
   t44 = (v4543 + v4551)
   t45 = (v4734 | v4897)
   t46 = (v4915 | v4888)
   t47 = (v4922 * v4931)
   t48 = (v4943 - v4939)
   t49 = (v4959 + v4939)
   t50 = (v4967 + v4977)
   t51 = (v5136 | v4454)
   t52 = (v5625 | v5618)
   t53 = (v5639 | v5446)
   t54 = (v5646 | v5611)
   t55 = (v5653 * v5662)
   t56 = (v5668 - v5664)
   t57 = (v5684 + v5664)
   t58 = (v5692 + v5700)
   t59 = (v5904 | v4897)
   t60 = (v6058 | v6065)
   t61 = (v6079 | v6072)
   t62 = (v6157 * v5861)
   t63 = (v6113 - v6159)
   t64 = (v6159 + v6138)
   t65 = (v6086 * v6221)
   t66 = (v6233 - v6229)
   t67 = (v6252 + v6219)
   t68 = (v6229 + v6309)
   t69 = (v7031 * v6915)
   t70 = (v7044 - v7038)
   t71 = (v7060 + v7052)
   t72 = (v7074 - v7038)
   t73 = (v7104 - v7038)
   t74 = (v7120 + v6913)
   t75 = (v7138 + v7038)
   t76 = (v7162 + v7172)
   t77 = (v7560 | v7345)
   t78 = (v7562 | v7553)
   t79 = (v7585 * v7576)
   t80 = (v7593 - v7587)
   t81 = (v7611 + v7587)
   t82 = (v7619 + v7627)
   t83 = (v7742 * v7576)
   t84 = (v7748 - v7744)
   t85 = (v7764 + v7744)
   t86 = (v7772 + v7780)
   t87 = (v7839 * v7576)
   t88 = (v7851 - v7847)
   t89 = (v7867 + v7847)
   t90 = (v7875 + v7883)
   t91 = (v8614 | v8382)
   t92 = (v8621 * v6221)
   t93 = (v8643 - v8628)
   t94 = (v6221 - v8628)
   t95 = (v8687 - v8677)
   t96 = (v8694 - v6200)
   t97 = (v8722 + v8714)
   t98 = (v8677 + v6309)
   t99 = (v9574 ^ v9572)
  t100 = (v9576 * v9572)
  t101 = (v9587 >> 0x3c)
  t102 = (v9596 >> 0x20)
  t103 = (v9598 >> (zext<64>(extract<7:0>(v9589)) & 0x3f))
  t104 = (v9605 ^ v9583)
  t105 = (v9622 * v9572)
  t106 = (v9629 ^ v4132)
  t107 = (v9673 + v9665)
  t108 = (v9675 * v4402)
  t109 = (v9760 - v9758)
  t110 = (v9770 + v9762)
  t111 = (v9861 - v9853)
  t112 = (v9871 + v9863)
  t113 = (v10333 - v9754)
  t114 = (v10405 + v10357)
  t115 = (v10681 - v10673)
  t116 = (v10695 - v10673)
  t117 = (v11117 - v10673)
  t118 = (v11127 - v10926)
  t119 = (v11143 + v11135)
  t120 = (v10673 + v2792)
  t121 = (v11161 + v10926)
  t122 = (v11177 + v11169)
  t123 = (v11227 * v11223)
  t124 = (v11233 + v11229)
  t125 = (v11271 + v11281)
  t126 = (v11311 * v11225)
  t127 = (v11317 * v11225)
  t128 = (v11323 * v11225)
  t129 = (v11342 * v11344)
  t130 = (v11350 - v11346)
  t131 = (v11334 - v11346)
  t132 = (v11390 + v11346)
  t133 = (v11438 + v11398)
  t134 = (v11398 + v3087)
  t135 = (v11440 - v11346)
  t136 = (v11448 - v11346)
  t137 = (v11563 + v11540)
  t138 = (v11582 | v8375)
  t139 = (v11596 - v11598)
  t140 = (v11608 * v11600)
  t141 = (v11598 + v11610)
  t142 = (v11624 - v11616)
  t143 = (v11614 - v11640)
  t144 = (v11660 - v11634)
  t145 = (v11711 + v11703)
  t146 = (v11721 + v11695)
  t147 = (v11737 ^ v11733)
  t148 = (v11739 * v11733)
  t149 = (v11750 >> 0x3c)
  t150 = (v11759 >> 0x20)
  t151 = (v11761 >> (zext<64>(extract<7:0>(v11752)) & 0x3f))
  t152 = (v11768 ^ v11746)
  t153 = (v11775 * v11733)
  t154 = (v11788 ^ v11786)
  t155 = (v11790 * v11786)
  t156 = (v11801 >> 0x3c)
  t157 = (v11797 >> 0x20)
  t158 = (v11812 >> (zext<64>(extract<7:0>(v11805)) & 0x3f))
  t159 = (v11819 ^ v11803)
  t160 = (v11826 * v11786)
  t161 = (v11833 ^ v11782)
  t162 = (v11844 ^ v11837)
  t163 = (v11853 * v11846)
  t164 = (v11846 * v11859)
  t165 = (v11878 + v11876)
  t166 = (v11880 + v11855)
  t167 = (v11897 | v4299)
  t168 = concat(0x0, ((v11904 == 0) ? 0x1 : 0x0))
  t169 = (v11878 * v11859)
  t170 = (v11855 + v11876)
  t171 = (v11957 * v11882)
  t172 = (v11945 - v11964)
  t173 = (v11949 + v11968)
  t174 = (v12059 - v12052)
  t175 = (v11589 * v12061)
  t176 = (v12083 - v12069)
  t177 = (v12099 + v12091)
  t178 = (v12061 - v12069)
  t179 = (v12159 - v11964)
  t180 = (v11964 + v11861)
  t181 = (v12195 + v12187)
  t182 = (v12197 + v12175)
  t183 = (v12224 | v4436)
  t184 = (v12270 * v12263)
  t185 = (v12276 + v12272)
  t186 = (v12278 * v12073)
  t187 = (v12069 + v12052)
  t188 = (v12148 + v12303)
  t189 = (v12574 * v12576)
  t190 = (v12582 - v12578)
  t191 = (v12636 - v12578)
  t192 = (v12620 - v12578)
  t193 = (v12628 - v12578)
  t194 = (v12578 + v12564)
  t195 = (v12678 - v12668)
  t196 = (v12684 - v12668)
  t197 = (v12820 - v12836)
  t198 = (v12828 + v12836)
  t199 = (v12848 + v12856)
  t200 = (v12893 - v12891)
  t201 = (v12903 + v12895)
  t202 = -(v12917)
  t203 = (v12943 * v12941)
  t204 = (v13022 - v12945)
  t205 = (v13028 + v12015)
  t206 = (v13050 - v12945)
  t207 = (v13166 + v13158)
  t208 = (v13024 - v12945)
  t209 = (v13248 + v13266)
  t210 = (v13256 - v13266)
  t211 = (v13286 + v13278)
  t212 = (v13323 + v9633)
  t213 = (v13325 * v13333)
  t214 = (v13339 - v13335)
  t215 = (v13349 + v13341)
  t216 = (v13373 - v13365)
  t217 = (v13383 + v13375)
  t218 = (v13399 - v13365)
  t219 = (v13425 - v13409)
  t220 = (v13451 + v13449)
  t221 = (v13409 + v2792)
  t222 = (v13477 + v13469)
  t223 = (v13548 * v13333)
  t224 = -(v13550)
  t225 = (v13554 + v13562)
  t226 = (v13570 + v13546)
  t227 = (v13592 + v13584)
  t228 = (v13546 + v13606)
  t229 = (v13634 + v13626)
  t230 = (v13626 - v13644)
  t231 = (v13648 + v13562)
  t232 = (v13676 + v13550)
  t233 = (v13716 + v13644)
  t234 = (v13740 + v13732)
  t235 = (v13742 + v11204)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2403)
  t300 = extract<55:48>(v2403)
  t301 = extract<47:40>(v2403)
  t302 = extract<39:32>(v2403)
  t303 = extract<31:24>(v2403)
  t304 = extract<23:16>(v2403)
  t305 = extract<15:8>(v2403)
  t306 = extract<63:56>(v2059)
  t307 = extract<55:48>(v2059)
  t308 = extract<47:40>(v2059)
  t309 = extract<39:32>(v2059)
  t310 = extract<31:24>(v2059)
  t311 = extract<23:16>(v2059)
  t312 = extract<15:8>(v2059)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v2946)
  t321 = extract<55:48>(v2946)
  t322 = extract<47:40>(v2946)
  t323 = extract<39:32>(v2946)
  t324 = extract<31:24>(v2946)
  t325 = extract<23:16>(v2946)
  t326 = extract<15:8>(v2946)
  t327 = extract<63:56>(v3023)
  t328 = extract<55:48>(v3023)
  t329 = extract<47:40>(v3023)
  t330 = extract<39:32>(v3023)
  t331 = extract<31:24>(v3023)
  t332 = extract<23:16>(v3023)
  t333 = extract<15:8>(v3023)
  t334 = extract<63:56>(v3048)
  t335 = extract<55:48>(v3048)
  t336 = extract<47:40>(v3048)
  t337 = extract<39:32>(v3048)
  t338 = extract<31:24>(v3048)
  t339 = extract<23:16>(v3048)
  t340 = extract<15:8>(v3048)
  t341 = extract<63:56>(v3074)
  t342 = extract<55:48>(v3074)
  t343 = extract<47:40>(v3074)
  t344 = extract<39:32>(v3074)
  t345 = extract<31:24>(v3074)
  t346 = extract<23:16>(v3074)
  t347 = extract<15:8>(v3074)
  t348 = extract<63:56>(v3087)
  t349 = extract<55:48>(v3087)
  t350 = extract<47:40>(v3087)
  t351 = extract<39:32>(v3087)
  t352 = extract<31:24>(v3087)
  t353 = extract<23:16>(v3087)
  t354 = extract<15:8>(v3087)
  t355 = extract<63:56>(v3100)
  t356 = extract<55:48>(v3100)
  t357 = extract<47:40>(v3100)
  t358 = extract<39:32>(v3100)
  t359 = extract<31:24>(v3100)
  t360 = extract<23:16>(v3100)
  t361 = extract<15:8>(v3100)
  t362 = extract<63:56>(v3113)
  t363 = extract<55:48>(v3113)
  t364 = extract<47:40>(v3113)
  t365 = extract<39:32>(v3113)
  t366 = extract<31:24>(v3113)
  t367 = extract<23:16>(v3113)
  t368 = extract<15:8>(v3113)
  t369 = extract<63:56>(v3126)
  t370 = extract<55:48>(v3126)
  t371 = extract<47:40>(v3126)
  t372 = extract<39:32>(v3126)
  t373 = extract<31:24>(v3126)
  t374 = extract<23:16>(v3126)
  t375 = extract<15:8>(v3126)
  t376 = extract<7:0>(v3048)
  t377 = zext<?>(v4072)
  t378 = extract<63:56>(v4080)
  t379 = extract<55:48>(v4080)
  t380 = extract<47:40>(v4080)
  t381 = extract<39:32>(v4080)
  t382 = extract<31:24>(v4073)
  t383 = extract<23:16>(v4073)
  t384 = extract<15:8>(v4073)
  t385 = extract<63:56>(v4132)
  t386 = extract<55:48>(v4132)
  t387 = extract<47:40>(v4132)
  t388 = extract<39:32>(v4132)
  t389 = extract<31:24>(v4132)
  t390 = extract<23:16>(v4132)
  t391 = extract<15:8>(v4132)
  t392 = extract<63:56>(v4299)
  t393 = extract<55:48>(v4299)
  t394 = extract<47:40>(v4299)
  t395 = extract<39:32>(v4299)
  t396 = extract<31:24>(v4299)
  t397 = extract<23:16>(v4299)
  t398 = extract<15:8>(v4299)
  t399 = extract<63:56>(v4379)
  t400 = extract<55:48>(v4379)
  t401 = extract<47:40>(v4379)
  t402 = extract<39:32>(v4379)
  t403 = extract<31:24>(v4379)
  t404 = extract<23:16>(v4379)
  t405 = extract<15:8>(v4379)
  t406 = (extract<31:0>(v4399) & extract<31:0>(v4317))
  t407 = extract<63:56>(v4402)
  t408 = extract<55:48>(v4402)
  t409 = extract<47:40>(v4402)
  t410 = extract<39:32>(v4402)
  t411 = extract<31:24>(v4401)
  t412 = extract<23:16>(v4401)
  t413 = extract<15:8>(v4401)
  t414 = extract<63:56>(v4436)
  t415 = extract<55:48>(v4436)
  t416 = extract<47:40>(v4436)
  t417 = extract<39:32>(v4436)
  t418 = extract<63:56>(v4454)
  t419 = extract<55:48>(v4454)
  t420 = extract<47:40>(v4454)
  t421 = extract<39:32>(v4454)
  t422 = extract<63:56>(v4897)
  t423 = extract<55:48>(v4897)
  t424 = extract<47:40>(v4897)
  t425 = extract<39:32>(v4897)
  t426 = extract<63:56>(v8742)
  t427 = extract<55:48>(v8742)
  t428 = extract<47:40>(v8742)
  t429 = extract<39:32>(v8742)
  t430 = extract<31:24>(v8742)
  t431 = extract<23:16>(v8742)
  t432 = extract<15:8>(v8742)
  t433 = extract<63:56>(v8878)
  t434 = extract<55:48>(v8878)
  t435 = extract<47:40>(v8878)
  t436 = extract<39:32>(v8878)
  t437 = extract<31:24>(v8878)
  t438 = extract<23:16>(v8878)
  t439 = extract<15:8>(v8878)
  t440 = extract<63:56>(v9633)
  t441 = extract<55:48>(v9633)
  t442 = extract<47:40>(v9633)
  t443 = extract<39:32>(v9633)
  t444 = extract<31:24>(v9633)
  t445 = extract<23:16>(v9633)
  t446 = extract<15:8>(v9633)
  t447 = extract<63:56>(v11204)
  t448 = extract<55:48>(v11204)
  t449 = extract<47:40>(v11204)
  t450 = extract<39:32>(v11204)
  t451 = extract<31:24>(v11204)
  t452 = extract<23:16>(v11204)
  t453 = extract<15:8>(v11204)
  t454 = extract<63:56>(v11861)
  t455 = extract<55:48>(v11861)
  t456 = extract<47:40>(v11861)
  t457 = extract<39:32>(v11861)
  t458 = extract<31:24>(v11861)
  t459 = extract<23:16>(v11861)
  t460 = extract<15:8>(v11861)
  t461 = extract<63:56>(v11908)
  t462 = extract<55:48>(v11908)
  t463 = extract<47:40>(v11908)
  t464 = extract<39:32>(v11908)
  t465 = extract<31:24>(v11908)
  t466 = extract<23:16>(v11908)
  t467 = extract<15:8>(v11908)
  t468 = extract<63:56>(v11567)
  t469 = extract<55:48>(v11567)
  t470 = extract<47:40>(v11567)
  t471 = extract<39:32>(v11567)
  t472 = extract<31:24>(v11567)
  t473 = extract<23:16>(v11567)
  t474 = extract<15:8>(v11567)
  t475 = extract<63:56>(v11725)
  t476 = extract<55:48>(v11725)
  t477 = extract<47:40>(v11725)
  t478 = extract<39:32>(v11725)
  t479 = extract<31:24>(v11725)
  t480 = extract<23:16>(v11725)
  t481 = extract<15:8>(v11725)
  t482 = extract<63:56>(v12205)
  t483 = extract<55:48>(v12205)
  t484 = extract<47:40>(v12205)
  t485 = extract<39:32>(v12205)
  t486 = extract<31:24>(v12205)
  t487 = extract<23:16>(v12205)
  t488 = extract<15:8>(v12205)
  t489 = extract<63:56>(v12286)
  t490 = extract<55:48>(v12286)
  t491 = extract<47:40>(v12286)
  t492 = extract<39:32>(v12286)
  t493 = extract<31:24>(v12286)
  t494 = extract<23:16>(v12286)
  t495 = extract<15:8>(v12286)
  t496 = extract<63:56>(v12311)
  t497 = extract<55:48>(v12311)
  t498 = extract<47:40>(v12311)
  t499 = extract<39:32>(v12311)
  t500 = extract<31:24>(v12311)
  t501 = extract<23:16>(v12311)
  t502 = extract<15:8>(v12311)
  t503 = extract<63:56>(v12870)
  t504 = extract<55:48>(v12870)
  t505 = extract<47:40>(v12870)
  t506 = extract<39:32>(v12870)
  t507 = extract<31:24>(v12870)
  t508 = extract<23:16>(v12870)
  t509 = extract<15:8>(v12870)
  t510 = extract<63:56>(v13302)
  t511 = extract<55:48>(v13302)
  t512 = extract<47:40>(v13302)
  t513 = extract<39:32>(v13302)
  t514 = extract<31:24>(v13302)
  t515 = extract<23:16>(v13302)
  t516 = extract<15:8>(v13302)
  t517 = extract<63:56>(v13491)
  t518 = extract<55:48>(v13491)
  t519 = extract<47:40>(v13491)
  t520 = extract<39:32>(v13491)
  t521 = extract<31:24>(v13491)
  t522 = extract<23:16>(v13491)
  t523 = extract<15:8>(v13491)
  t524 = extract<7:0>(v13816)
  t525 = (0x2 * extract<7:0>(v13816))
  t526 = (0x3 * extract<7:0>(v13816))
  t527 = (0x4 * extract<7:0>(v13816))
  t528 = (0x5 * extract<7:0>(v13816))
  t529 = (0x6 * extract<7:0>(v13816))
  t530 = (0x7 * extract<7:0>(v13816))
  t531 = (0x8 * extract<7:0>(v13816))
  t532 = (0x9 * extract<7:0>(v13816))
  t533 = (0xa * extract<7:0>(v13816))
  t534 = (0xb * extract<7:0>(v13816))
  t535 = (0xc * extract<7:0>(v13816))
  t536 = (0xd * extract<7:0>(v13816))
  t537 = (0xe * extract<7:0>(v13816))
  t538 = (0xf * extract<7:0>(v13816))
  t539 = (0x10 * extract<7:0>(v13816))
  t540 = (0x11 * extract<7:0>(v13816))
  t541 = (0x12 * extract<7:0>(v13816))
  t542 = (0x13 * extract<7:0>(v13816))
  t543 = (0x14 * extract<7:0>(v13816))
  t544 = (0x15 * extract<7:0>(v13816))
  t545 = (0x16 * extract<7:0>(v13816))
  t546 = (0x17 * extract<7:0>(v13816))
  t547 = (0x18 * extract<7:0>(v13816))
  t548 = (0x19 * extract<7:0>(v13816))
  t549 = (0x1a * extract<7:0>(v13816))
  t550 = (0x1b * extract<7:0>(v13816))
  t551 = (0x1c * extract<7:0>(v13816))
  t552 = (0x1d * extract<7:0>(v13816))
  t553 = (0x1e * extract<7:0>(v13816))
  t554 = (0x1f * extract<7:0>(v13816))
  t555 = (0x20 * extract<7:0>(v13816))
  t556 = (0x21 * extract<7:0>(v13816))
  t557 = (0x22 * extract<7:0>(v13816))
  t558 = (0x23 * extract<7:0>(v13816))
  t559 = (0x24 * extract<7:0>(v13816))
  t560 = (0x25 * extract<7:0>(v13816))
  t561 = (0x26 * extract<7:0>(v13816))
  t562 = (0x27 * extract<7:0>(v13816))
  t563 = (0x28 * extract<7:0>(v13816))
  t564 = (0x29 * extract<7:0>(v13816))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428140ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c00db0: mov rbp, rsp
    rbp = v2770;

    // 0x141c00dba: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c00dc5: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141c00dd1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c00de0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141c00df8: mov rsi, rcx
    rsi = v2842;

    // 0x141c00e3c: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141c00e59: sub rcx, rdx
    rcx = v2980;

    // 0x141c00e5f: add rax, rdx
    rax = v2996;

    // 0x141c00e69: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141c00e75: imul rcx, rdi
    rcx = v2988;

    // 0x141c00e7c: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141c00e88: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141c00e97: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c00ea6: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c00eb5: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c00ec4: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141c00ed3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c00efa: mov rdx, r11
    rdx = v3141;

    // 0x141c00efd: xor rdx, rax
    rdx = v3143;

    // 0x141c00f04: mov rcx, rdx
    rcx = v3154;

    // 0x141c00f0b: mov rsi, rdx
    rsi = v3154;

    // 0x141c00f22: mov rdi, r11
    rdi = v3141;

    // 0x141c00f25: xor rdi, rdx
    rdi = v3190;

    // 0x141c00f2c: mov rcx, rdi
    rcx = v3201;

    // 0x141c00f33: mov r8, rdi
    r8 = v3201;

    // 0x141c00f87: mov rdi, r11
    rdi = v3141;

    // 0x141c00f8a: xor rdi, rsi
    rdi = v3301;

    // 0x141c00f91: mov rcx, rdi
    rcx = v3312;

    // 0x141c00f98: mov r9, rdi
    r9 = v3312;

    // 0x141c00fc9: mov r9, r11
    r9 = v3141;

    // 0x141c00fcc: xor r9, rdi
    r9 = v3378;

    // 0x141c00fd3: mov rcx, r9
    rcx = v3389;

    // 0x141c00fda: mov r10, r9
    r10 = v3389;

    // 0x141c0100a: mov r9, r11
    r9 = v3141;

    // 0x141c0100d: xor r9, rdi
    r9 = v3455;

    // 0x141c01014: mov rcx, r9
    rcx = v3466;

    // 0x141c0101b: mov r10, r9
    r10 = v3466;

    // 0x141c0102c: mov rbx, r10
    rbx = v3502;

    // 0x141c01039: mov r9, r11
    r9 = v3141;

    // 0x141c0103c: mov r14, r11
    r14 = v3141;

    // 0x141c0103f: xor r9, rdi
    r9 = v3508;

    // 0x141c01046: mov rcx, r9
    rcx = v3521;

    // 0x141c0104d: mov r10, r9
    r10 = v3521;

    // 0x141c01078: mov r10, r11
    r10 = v3141;

    // 0x141c0107b: xor r10, rdi
    r10 = v3577;

    // 0x141c01082: mov rcx, r10
    rcx = v3588;

    // 0x141c01089: mov r11, r10
    r11 = v3588;

    // 0x141c010c4: mov r10, r14
    r10 = v3512;

    // 0x141c010c7: xor r10, r9
    r10 = v3671;

    // 0x141c010ce: mov rcx, r10
    rcx = v3682;

    // 0x141c010d5: mov r11, r10
    r11 = v3682;

    // 0x141c010fd: mov rbx, r9
    rbx = v3746;

    // 0x141c0110a: mov r11, r14
    r11 = v3512;

    // 0x141c0110d: xor r11, r10
    r11 = v3750;

    // 0x141c01114: mov rcx, r11
    rcx = v3761;

    // 0x141c0111b: mov r9, r11
    r9 = v3761;

    // 0x141c01127: mov r12, rbx
    r12 = v3790;

    // 0x141c0113f: mov r10, r14
    r10 = v3512;

    // 0x141c01142: xor r10, rdi
    r10 = v3821;

    // 0x141c01149: mov rcx, r10
    rcx = v3832;

    // 0x141c01150: mov r11, r10
    r11 = v3832;

    // 0x141c01164: mov rbx, r11
    rbx = v3868;

    // 0x141c0117e: mov r9, r14
    r9 = v3512;

    // 0x141c01181: xor r9, rdi
    r9 = v3890;

    // 0x141c01188: mov rcx, r9
    rcx = v3901;

    // 0x141c0118f: mov r11, r9
    r11 = v3901;

    // 0x141c011ca: mov r10, r14
    r10 = v3512;

    // 0x141c011d1: xor r10, r9
    r10 = v3984;

    // 0x141c011d8: mov rcx, r10
    rcx = v4006;

    // 0x141c011df: mov r11, r10
    r11 = v4006;

    // 0x141c01207: movzx ecx, r15b
    rcx = t1;

    // 0x141c01215: mov r10, rcx
    r10 = v4074;

    // 0x141c01218: mov rbx, rcx
    rbx = v4074;

    // 0x141c0121b: xor r10, r9
    r10 = t2;

    // 0x141c0121e: imul r10, r9
    r10 = t3;

    // 0x141c01222: mov rcx, r10
    rcx = v4089;

    // 0x141c01225: shr rcx, 0x3c
    rcx = t4;

    // 0x141c01229: mov r15, r10
    r15 = v4089;

    // 0x141c0122c: shr r15, 0x20
    r15 = t5;

    // 0x141c01230: shr r15, cl
    r15 = t6;

    // 0x141c01236: xor r15, r10
    r15 = t7;

    // 0x141c01239: imul r15, r9
    r15 = t8;

    // 0x141c01247: mov r9, rbx
    r9 = v4080;

    // 0x141c0124a: xor r9, rdi
    r9 = t9;

    // 0x141c0124d: imul r9, rdi
    r9 = t10;

    // 0x141c01251: mov rcx, r9
    rcx = v4147;

    // 0x141c01254: shr rcx, 0x3c
    rcx = t11;

    // 0x141c01258: mov r10, r9
    r10 = v4147;

    // 0x141c0125b: shr r10, 0x20
    r10 = t12;

    // 0x141c0125f: shr r10, cl
    r10 = t13;

    // 0x141c01262: xor r10, r9
    r10 = t14;

    // 0x141c01265: imul r10, rdi
    r10 = t15;

    // 0x141c01269: xor r10, r15
    r10 = t16;

    // 0x141c01276: xor r9, r10
    r9 = t17;

    // 0x141c01283: mov r10, rbx
    r10 = v4080;

    // 0x141c0128a: xor r10, rdi
    r10 = t18;

    // 0x141c0128d: imul r10, rdi
    r10 = t19;

    // 0x141c01291: mov rcx, r10
    rcx = v4225;

    // 0x141c01294: shr rcx, 0x3c
    rcx = t20;

    // 0x141c01298: mov r11, r10
    r11 = v4225;

    // 0x141c0129b: shr r11, 0x20
    r11 = t21;

    // 0x141c0129f: shr r11, cl
    r11 = t22;

    // 0x141c012a2: xor r11, r10
    r11 = t23;

    // 0x141c012a5: imul r11, rdi
    r11 = t24;

    // 0x141c012a9: xor r11, r15
    r11 = t25;

    // 0x141c012bd: xor rcx, r11
    rcx = t26;

    // 0x141c012c2: or rcx, r9
    rcx = t27;

    // 0x141c012cc: sete dil
    rdi = t28;

    // 0x141c012da: mov r10, rbx
    r10 = v4080;

    // 0x141c012dd: xor r10, r9
    r10 = t29;

    // 0x141c012e0: imul r10, r9
    r10 = t30;

    // 0x141c012e4: mov rcx, r10
    rcx = v4330;

    // 0x141c012e7: shr rcx, 0x3c
    rcx = t31;

    // 0x141c012eb: mov r11, r10
    r11 = v4330;

    // 0x141c012ee: shr r11, 0x20
    r11 = t32;

    // 0x141c012f2: shr r11, cl
    r11 = t33;

    // 0x141c012f5: xor r11, r10
    r11 = t34;

    // 0x141c012f8: imul r11, r9
    r11 = t35;

    // 0x141c012fc: xor r11, r15
    r11 = t36;

    // 0x141c01309: xor rcx, r11
    rcx = t37;

    // 0x141c01318: sete cl
    rcx = t38;

    // 0x141c0131b: and ecx, edi
    rcx = t39;

    // 0x141c01321: or rsi, r13
    rsi = v3376;

    // 0x141c01327: mov rdx, r12
    rdx = v3797;

    // 0x141c0132a: or rdx, rcx
    rdx = v4402;

    // 0x141c01334: or rdx, qword ptr [rbp - 0x38]
    rdx = v4436;

    // 0x141c0133c: mov r9, r8
    r9 = v4118;

    // 0x141c01343: or rsi, r8
    rsi = v4427;

    // 0x141c01346: or rsi, rdx
    rsi = t40;

    // 0x141c01349: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2864;

    // 0x141c01350: imul rsi, rcx
    rsi = t41;

    // 0x141c01354: mov r12, qword ptr [rbp - 8]
    r12 = v2961;

    // 0x141c0135b: sub rax, rsi
    rax = t42;

    // 0x141c0135e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3247;

    // 0x141c01362: mov r13, qword ptr [rbp - 0x58]
    r13 = v2805;

    // 0x141c01369: add rsi, rcx
    rsi = t43;

    // 0x141c0136c: imul rax, qword ptr [rbp - 0x20]
    rax = v4523;

    // 0x141c01371: add rsi, rax
    rsi = t44;

    // 0x141c01398: mov rsi, rax
    rsi = v4585;

    // 0x141c0139b: xor rsi, r8
    rsi = v4587;

    // 0x141c013a2: mov rcx, rsi
    rcx = v4598;

    // 0x141c013a9: mov rdx, rsi
    rdx = v4598;

    // 0x141c013c0: mov rbx, rax
    rbx = v4585;

    // 0x141c013c3: xor rbx, r10
    rbx = v4634;

    // 0x141c013ca: mov rcx, rbx
    rcx = v4645;

    // 0x141c013d1: mov rsi, rbx
    rsi = v4645;

    // 0x141c013f0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2831;

    // 0x141c01425: mov r10, rax
    r10 = v4585;

    // 0x141c01428: xor r10, rdx
    r10 = v4736;

    // 0x141c0142f: mov rcx, r10
    rcx = v4747;

    // 0x141c01436: mov r15, r10
    r15 = v4747;

    // 0x141c01466: xor rax, r10
    rax = v4813;

    // 0x141c0146d: mov rcx, rax
    rcx = v4822;

    // 0x141c01474: mov r15, rax
    r15 = v4822;

    // 0x141c0149a: or rcx, rdx
    rcx = v4886;

    // 0x141c0149d: mov rax, qword ptr [rbp - 0x10]
    rax = v4454;

    // 0x141c014a1: or rax, r9
    rax = v4895;

    // 0x141c014a8: or r14, rax
    r14 = t45;

    // 0x141c014ab: or r14, rcx
    r14 = t46;

    // 0x141c014ae: mov rax, qword ptr [rbp - 0x18]
    rax = v2864;

    // 0x141c014b5: imul r14, rax
    r14 = t47;

    // 0x141c014bc: sub rbx, r14
    rbx = t48;

    // 0x141c014c2: add r8, r14
    r8 = t49;

    // 0x141c014c5: mov r10, qword ptr [rbp - 0x20]
    r10 = v2933;

    // 0x141c014c9: imul rbx, r10
    rbx = v4951;

    // 0x141c014cd: add r8, rbx
    r8 = t50;

    // 0x141c014da: mov r9, qword ptr [rbp - 0x30]
    r9 = v4565;

    // 0x141c014de: mov rax, r9
    rax = v4991;

    // 0x141c014e1: xor rax, rsi
    rax = v4989;

    // 0x141c014e8: mov rcx, rax
    rcx = v5002;

    // 0x141c014ef: mov rdx, rax
    rdx = v5002;

    // 0x141c01506: mov r14, r9
    r14 = v4991;

    // 0x141c01509: xor r14, rbx
    r14 = v5038;

    // 0x141c01510: mov rcx, r14
    rcx = v5049;

    // 0x141c01517: mov rax, r14
    rax = v5049;

    // 0x141c01567: mov rsi, r9
    rsi = v4991;

    // 0x141c0156a: xor rsi, rdx
    rsi = v5138;

    // 0x141c01571: mov rcx, rsi
    rcx = v5149;

    // 0x141c01578: mov r12, rsi
    r12 = v5149;

    // 0x141c015aa: mov rsi, r9
    rsi = v4991;

    // 0x141c015ad: xor rsi, rdx
    rsi = v5215;

    // 0x141c015b4: mov rcx, rsi
    rcx = v5226;

    // 0x141c015bb: mov r12, rsi
    r12 = v5226;

    // 0x141c015f8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3512;

    // 0x141c0160a: mov rax, r12
    rax = v5316;

    // 0x141c0160d: xor rax, r9
    rax = v5318;

    // 0x141c01614: mov rcx, rax
    rcx = v5329;

    // 0x141c0161b: mov rsi, rax
    rsi = v5329;

    // 0x141c01622: shr rsi, cl
    rsi = v5344;

    // 0x141c01632: mov rax, r12
    rax = v5316;

    // 0x141c01635: xor rax, r8
    rax = v5365;

    // 0x141c0163c: mov rcx, rax
    rcx = v5376;

    // 0x141c01643: mov rdx, rax
    rdx = v5376;

    // 0x141c0166d: mov r8, rcx
    r8 = v5444;

    // 0x141c01681: mov rsi, r12
    rsi = v5316;

    // 0x141c01684: xor rsi, rax
    rsi = v5459;

    // 0x141c0168b: mov rcx, rsi
    rcx = v5470;

    // 0x141c01692: mov r9, rsi
    r9 = v5470;

    // 0x141c016c3: xor r12, rax
    r12 = v5536;

    // 0x141c016ca: mov rcx, r12
    rcx = v5545;

    // 0x141c016d1: mov r9, r12
    r9 = v5545;

    // 0x141c016f9: or r12, rsi
    r12 = v5609;

    // 0x141c016fc: or r15, qword ptr [rbp - 0x10]
    r15 = t51;

    // 0x141c01700: or rdi, r13
    rdi = v5294;

    // 0x141c01703: or rdi, r15
    rdi = t52;

    // 0x141c01706: or rdi, qword ptr [rbp - 0x28]
    rdi = v5632;

    // 0x141c0170a: or rdi, r8
    rdi = t53;

    // 0x141c0170d: or rdi, r12
    rdi = t54;

    // 0x141c01710: mov r15, qword ptr [rbp - 0x18]
    r15 = v2864;

    // 0x141c01718: imul rdi, rax
    rdi = t55;

    // 0x141c01720: sub r14, rdi
    r14 = t56;

    // 0x141c01727: add rbx, rdi
    rbx = t57;

    // 0x141c0172a: imul r14, r10
    r14 = v5676;

    // 0x141c0172e: add rbx, r14
    rbx = t58;

    // 0x141c01742: or r11, rax
    r11 = v5714;

    // 0x141c0174f: mov rsi, r11
    rsi = v5727;

    // 0x141c01752: xor rsi, rax
    rsi = v5734;

    // 0x141c01759: mov rcx, rsi
    rcx = v5745;

    // 0x141c01760: mov rdx, rsi
    rdx = v5745;

    // 0x141c0177b: mov rsi, r11
    rsi = v5727;

    // 0x141c0177e: xor rsi, rax
    rsi = v5785;

    // 0x141c01785: mov rcx, rsi
    rcx = v5796;

    // 0x141c0178c: mov r9, rsi
    r9 = v5796;

    // 0x141c017a7: mov r10, qword ptr [rbp - 0x50]
    r10 = v2831;

    // 0x141c017ae: mov r8, r15
    r8 = v5660;

    // 0x141c017b1: mov rbx, r15
    rbx = v5660;

    // 0x141c017eb: mov r9, r11
    r9 = v5727;

    // 0x141c017ee: xor r9, rsi
    r9 = v5906;

    // 0x141c017f5: mov rcx, r9
    rcx = v5917;

    // 0x141c017fc: mov r13, r9
    r13 = v5917;

    // 0x141c0182e: xor r11, rsi
    r11 = v5983;

    // 0x141c01835: mov rcx, r11
    rcx = v5992;

    // 0x141c0183c: mov r9, r11
    r9 = v5992;

    // 0x141c01862: or r15, qword ptr [rbp - 0xd8]
    r15 = v5981;

    // 0x141c01869: or rdi, qword ptr [rbp - 0x60]
    rdi = t59;

    // 0x141c0186d: or r15, rdi
    r15 = t60;

    // 0x141c01873: or rcx, r15
    rcx = t61;

    // 0x141c01876: mov rdi, qword ptr [rbp - 8]
    rdi = v2961;

    // 0x141c0187a: mov rdx, rdi
    rdx = v6093;

    // 0x141c01883: mov rsi, rdx
    rsi = v6105;

    // 0x141c01897: mov r14, qword ptr [rbp - 0x58]
    r14 = v2805;

    // 0x141c018a8: mov rax, rcx
    rax = v6086;

    // 0x141c018ab: imul rax, r8
    rax = t62;

    // 0x141c018af: sub rsi, rax
    rsi = t63;

    // 0x141c018b2: mov r8, qword ptr [rbp - 0x20]
    r8 = v2933;

    // 0x141c018b6: imul rsi, r8
    rsi = v6163;

    // 0x141c018ba: add rax, rdx
    rax = t64;

    // 0x141c018d4: mov rdx, rbx
    rdx = v5849;

    // 0x141c018d7: mov r13, rbx
    r13 = v5849;

    // 0x141c018ea: imul rcx, r13
    rcx = t65;

    // 0x141c018f8: sub rdi, rcx
    rdi = t66;

    // 0x141c018fb: add rdi, rsi
    rdi = t67;

    // 0x141c0191f: imul rdi, r8
    rdi = v6260;

    // 0x141c0193a: add rcx, rsi
    rcx = t68;

    // 0x141c01941: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5296;

    // 0x141c01945: add rcx, qword ptr [rbp - 0x30]
    rcx = v4565;

    // 0x141c01953: mov rdi, rcx
    rdi = v6349;

    // 0x141c01956: mov r9, rcx
    r9 = v6349;

    // 0x141c01959: xor rdi, rsi
    rdi = v6357;

    // 0x141c01960: mov rcx, rdi
    rcx = v6370;

    // 0x141c01967: mov rax, rdi
    rax = v6370;

    // 0x141c0197e: mov r11, r9
    r11 = v6361;

    // 0x141c01981: mov r14, r9
    r14 = v6361;

    // 0x141c01984: xor r11, rdi
    r11 = v6406;

    // 0x141c0198b: mov rcx, r11
    rcx = v6419;

    // 0x141c01992: mov r9, r11
    r9 = v6419;

    // 0x141c019a7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3512;

    // 0x141c019af: add rcx, qword ptr [rbp - 0x10]
    rcx = v5714;

    // 0x141c019b6: mov r15, rax
    r15 = v6448;

    // 0x141c019c3: mov r11, rcx
    r11 = v6472;

    // 0x141c019c6: mov r8, rcx
    r8 = v6472;

    // 0x141c019c9: xor r11, rsi
    r11 = v6489;

    // 0x141c019d0: mov rcx, r11
    rcx = v6502;

    // 0x141c019d7: mov rax, r11
    rax = v6502;

    // 0x141c019ff: mov r9, r8
    r9 = v6493;

    // 0x141c01a02: xor r9, rsi
    r9 = v6551;

    // 0x141c01a09: mov rcx, r9
    rcx = v6562;

    // 0x141c01a10: mov r11, r9
    r11 = v6562;

    // 0x141c01a3b: mov rbx, r8
    rbx = v6493;

    // 0x141c01a3e: mov r12, r8
    r12 = v6493;

    // 0x141c01a48: xor rbx, r11
    rbx = v6618;

    // 0x141c01a4f: mov rcx, rbx
    rcx = v6642;

    // 0x141c01a56: mov rsi, rbx
    rsi = v6642;

    // 0x141c01a6d: mov r8, rax
    r8 = v6547;

    // 0x141c01a81: mov rax, r14
    rax = v6410;

    // 0x141c01a88: mov r11, r14
    r11 = v6410;

    // 0x141c01a8b: xor r11, rdi
    r11 = v6709;

    // 0x141c01a92: mov rcx, r11
    rcx = v6733;

    // 0x141c01a99: mov r14, r11
    r14 = v6733;

    // 0x141c01aba: mov r10, r15
    r10 = v6487;

    // 0x141c01ade: mov rdi, r12
    rdi = v6622;

    // 0x141c01ae1: xor rdi, rsi
    rdi = v6818;

    // 0x141c01ae8: mov rcx, rdi
    rcx = v6829;

    // 0x141c01aef: mov r11, rdi
    r11 = v6829;

    // 0x141c01b1d: mov r8, qword ptr [rbp - 0x50]
    r8 = v2831;

    // 0x141c01b24: mov r11, rdx
    r11 = v6207;

    // 0x141c01b4a: mov r14, rax
    r14 = v6711;

    // 0x141c01b4d: xor r14, rbx
    r14 = v6939;

    // 0x141c01b54: mov rcx, r14
    rcx = v6950;

    // 0x141c01b5b: mov r15, r14
    r15 = v6950;

    // 0x141c01b8a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4436;

    // 0x141c01b91: or rcx, rax
    rcx = v7029;

    // 0x141c01b94: imul rcx, r11
    rcx = t69;

    // 0x141c01b98: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3247;

    // 0x141c01b9f: sub rbx, rcx
    rbx = t70;

    // 0x141c01bac: add rsi, rbx
    rsi = t71;

    // 0x141c01bb4: sub r11, rsi
    r11 = v6915;

    // 0x141c01bb7: sub r11, rcx
    r11 = t72;

    // 0x141c01bbf: mov rbx, qword ptr [rbp - 8]
    rbx = v2961;

    // 0x141c01bc3: sub rbx, rsi
    rbx = v7094;

    // 0x141c01bc9: sub rbx, rcx
    rbx = t73;

    // 0x141c01bcc: sub rbx, r11
    rbx = v7112;

    // 0x141c01bcf: add rbx, rdi
    rbx = t74;

    // 0x141c01bd2: mov r15, qword ptr [rbp - 0x58]
    r15 = v2805;

    // 0x141c01bd9: add r9, rcx
    r9 = t75;

    // 0x141c01bdc: add r9, rsi
    r9 = v7146;

    // 0x141c01bdf: add r9, r11
    r9 = v7154;

    // 0x141c01be2: mov r10, qword ptr [rbp - 0x20]
    r10 = v2933;

    // 0x141c01be6: imul rbx, r10
    rbx = v7128;

    // 0x141c01bea: add r9, rbx
    r9 = t76;

    // 0x141c01c05: mov r9, r12
    r9 = v7186;

    // 0x141c01c0f: mov rcx, r9
    rcx = v7199;

    // 0x141c01c16: mov rdi, r9
    rdi = v7199;

    // 0x141c01c31: mov r9, r12
    r9 = v7186;

    // 0x141c01c3b: mov rcx, r9
    rcx = v7250;

    // 0x141c01c42: mov rax, r9
    rax = v7250;

    // 0x141c01c70: mov r8, rax
    r8 = v7286;

    // 0x141c01c9a: mov rdi, r12
    rdi = v7186;

    // 0x141c01ca4: mov rcx, rdi
    rcx = v7369;

    // 0x141c01cab: mov rbx, rdi
    rbx = v7369;

    // 0x141c01cec: mov rbx, r12
    rbx = v7186;

    // 0x141c01cf6: mov rcx, rbx
    rcx = v7477;

    // 0x141c01cfd: mov r14, rbx
    r14 = v7477;

    // 0x141c01d2a: or rbx, rdi
    rbx = v7551;

    // 0x141c01d2d: mov rax, qword ptr [rbp - 0x60]
    rax = v4897;

    // 0x141c01d31: or rax, rdx
    rax = t77;

    // 0x141c01d34: or rax, rbx
    rax = t78;

    // 0x141c01d37: or rax, qword ptr [rbp - 0x10]
    rax = v7569;

    // 0x141c01d3b: mov r14, qword ptr [rbp - 0x18]
    r14 = v2864;

    // 0x141c01d43: imul rcx, rax
    rcx = t79;

    // 0x141c01d47: mov rdx, qword ptr [rbp - 8]
    rdx = v2961;

    // 0x141c01d4e: sub r11, rcx
    r11 = t80;

    // 0x141c01d51: mov rsi, r15
    rsi = v7136;

    // 0x141c01d57: add r9, rcx
    r9 = t81;

    // 0x141c01d5a: imul r11, r10
    r11 = v7601;

    // 0x141c01d5e: add r9, r11
    r9 = t82;

    // 0x141c01d6b: mov r15, qword ptr [rbp - 0x50]
    r15 = v2831;

    // 0x141c01d7f: mov r11, rsi
    r11 = v7609;

    // 0x141c01d8f: mov rsi, rdi
    rsi = v7662;

    // 0x141c01dc8: imul rdi, rax
    rdi = t83;

    // 0x141c01dcf: sub rsi, rdi
    rsi = t84;

    // 0x141c01dd5: add rcx, rdi
    rcx = t85;

    // 0x141c01dd8: imul rsi, r10
    rsi = v7756;

    // 0x141c01ddc: add rcx, rsi
    rcx = t86;

    // 0x141c01e15: mov rdi, r14
    rdi = v7583;

    // 0x141c01e1b: imul rdi, rax
    rdi = t87;

    // 0x141c01e22: sub rsi, rdi
    rsi = t88;

    // 0x141c01e28: add rcx, rdi
    rcx = t89;

    // 0x141c01e2b: imul rsi, r10
    rsi = v7859;

    // 0x141c01e2f: mov rdx, r10
    rdx = v7170;

    // 0x141c01e32: add rcx, rsi
    rcx = t90;

    // 0x141c01e4a: mov rcx, r12
    rcx = v7186;

    // 0x141c01e51: add rcx, qword ptr [rbp - 0x68]
    rcx = v7914;

    // 0x141c01e5f: mov rdi, rcx
    rdi = v7921;

    // 0x141c01e62: mov r14, rcx
    r14 = v7921;

    // 0x141c01e6c: mov rcx, rdi
    rcx = v7942;

    // 0x141c01e73: mov rax, rdi
    rax = v7942;

    // 0x141c01e87: mov r10, r14
    r10 = v7933;

    // 0x141c01e91: mov rcx, r10
    rcx = v7982;

    // 0x141c01e98: mov r11, r10
    r11 = v7982;

    // 0x141c01ed2: mov r8, r14
    r8 = v7933;

    // 0x141c01ed9: mov r9, r14
    r9 = v7933;

    // 0x141c01ee3: mov rcx, r9
    rcx = v8086;

    // 0x141c01eea: mov r10, r9
    r10 = v8086;

    // 0x141c01ef1: shr r10, cl
    r10 = v8101;

    // 0x141c01efb: mov r14, qword ptr [rbp - 0x38]
    r14 = v2842;

    // 0x141c01f2e: mov r10, r8
    r10 = v8064;

    // 0x141c01f38: mov rcx, r10
    rcx = v8186;

    // 0x141c01f3f: mov r11, r10
    r11 = v8186;

    // 0x141c01f73: imul rcx, qword ptr [rbp - 0x88]
    rcx = v5861;

    // 0x141c01f7b: mov rax, qword ptr [rbp - 0x90]
    rax = v6105;

    // 0x141c01f8c: imul rax, rdx
    rax = v8277;

    // 0x141c01f9b: mov rdx, r12
    rdx = v7186;

    // 0x141c01faf: mov r8, rdx
    r8 = v8319;

    // 0x141c01fb9: mov rcx, r8
    rcx = v8337;

    // 0x141c01fc0: mov rdi, r8
    rdi = v8337;

    // 0x141c01fca: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7345;

    // 0x141c01fce: or rcx, qword ptr [rbp - 0x70]
    rcx = v8366;

    // 0x141c01fd5: mov rax, rcx
    rax = v8375;

    // 0x141c01fed: mov r9, rdx
    r9 = v8319;

    // 0x141c01ff7: mov rcx, r9
    rcx = v8417;

    // 0x141c01ffe: mov rsi, r9
    rsi = v8417;

    // 0x141c0201c: mov r10, rdx
    r10 = v8319;

    // 0x141c02026: mov rcx, r10
    rcx = v8475;

    // 0x141c0202d: mov r8, r10
    r8 = v8475;

    // 0x141c0205f: mov rcx, rdx
    rcx = v8540;

    // 0x141c02066: mov r9, rdx
    r9 = v8540;

    // 0x141c02097: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7011;

    // 0x141c0209b: or rsi, qword ptr [rbp - 0x78]
    rsi = v4402;

    // 0x141c0209f: or rsi, rax
    rsi = t91;

    // 0x141c020a2: imul rsi, r13
    rsi = t92;

    // 0x141c020b1: imul rax, r13
    rax = v6221;

    // 0x141c020b5: sub rax, rsi
    rax = t93;

    // 0x141c020b8: mov r8, qword ptr [rbp - 0x28]
    r8 = v4118;

    // 0x141c020c0: sub r13, rsi
    r13 = t94;

    // 0x141c020c3: sub r13, rax
    r13 = v8661;

    // 0x141c020c6: add rax, rsi
    rax = v8628;

    // 0x141c020d6: sub rcx, rax
    rcx = t95;

    // 0x141c020d9: sub rcx, qword ptr [rbp - 0xa0]
    rcx = t96;

    // 0x141c020e4: sub rcx, r13
    rcx = v8702;

    // 0x141c020f1: add rdx, rcx
    rdx = t97;

    // 0x141c020f4: mov r11, rdx
    r11 = v8724;

    // 0x141c020f7: add rax, qword ptr [rbp - 0xb8]
    rax = t98;

    // 0x141c020fe: add rax, r13
    rax = v8734;

    // 0x141c02132: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2818;

    // 0x141c02139: mov rcx, rsi
    rcx = v8797;

    // 0x141c0214a: mov rax, rcx
    rax = v8801;

    // 0x141c02150: mov rbx, rax
    rbx = v8812;

    // 0x141c0215a: add rcx, rdx
    rcx = v8813;

    // 0x141c0216a: mov rdi, rax
    rdi = v8833;

    // 0x141c02171: sub rdi, rax
    rdi = v8842;

    // 0x141c02181: mov rsi, rax
    rsi = v8859;

    // 0x141c02184: mov r9, rdx
    r9 = v8860;

    // 0x141c02187: add r9, rdi
    r9 = v8849;

    // 0x141c0218a: mov r13, qword ptr [rbp - 0x20]
    r13 = v2933;

    // 0x141c0218e: imul r11, r13
    r11 = v8732;

    // 0x141c0219d: add rsi, rbx
    rsi = v8817;

    // 0x141c021ce: mov rbx, rsi
    rbx = v8897;

    // 0x141c021db: mov rcx, rsi
    rcx = v8897;

    // 0x141c0220d: mov rdx, rsi
    rdx = v8897;

    // 0x141c02269: add r10, r15
    r10 = v9236;

    // 0x141c0226c: mov rax, rcx
    rax = v9218;

    // 0x141c0228c: mov rdi, rax
    rdi = v9274;

    // 0x141c0228f: imul rdx, r13
    rdx = v9264;

    // 0x141c022a4: mov rcx, r12
    rcx = v9297;

    // 0x141c022ab: mov rsi, r12
    rsi = v9297;

    // 0x141c022dc: mov rax, qword ptr [rbp - 0x130]
    rax = v7533;

    // 0x141c022f8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6493;

    // 0x141c022ff: xor r8, rax
    r8 = v9391;

    // 0x141c02306: mov rcx, r8
    rcx = v9402;

    // 0x141c0230d: mov rsi, r8
    rsi = v9402;

    // 0x141c02310: mov r11, r8
    r11 = v9402;

    // 0x141c0231a: mov r9, qword ptr [rbp - 0x40]
    r9 = v7451;

    // 0x141c0232f: mov r10, qword ptr [rbp - 0x48]
    r10 = v6410;

    // 0x141c02333: xor r10, r8
    r10 = v9453;

    // 0x141c0233a: mov rcx, r10
    rcx = v9464;

    // 0x141c02341: mov rdi, r10
    rdi = v9464;

    // 0x141c02360: mov rax, qword ptr [rbp - 0x50]
    rax = v2831;

    // 0x141c0237f: sub rdi, rdx
    rdi = v9552;

    // 0x141c0238c: mov r9, qword ptr [rbp - 0x80]
    r9 = v4080;

    // 0x141c02390: xor r9, r8
    r9 = t99;

    // 0x141c02393: imul r9, r8
    r9 = t100;

    // 0x141c02397: mov rcx, r9
    rcx = v9583;

    // 0x141c0239a: shr rcx, 0x3c
    rcx = t101;

    // 0x141c0239e: mov r10, r9
    r10 = v9583;

    // 0x141c023a1: shr r10, 0x20
    r10 = t102;

    // 0x141c023a5: shr r10, cl
    r10 = t103;

    // 0x141c023b5: xor r10, r9
    r10 = t104;

    // 0x141c023b8: imul r10, r8
    r10 = t105;

    // 0x141c023bc: xor r10, qword ptr [rbp - 0xc0]
    r10 = t106;

    // 0x141c023cf: add rsi, rdx
    rsi = v9560;

    // 0x141c023d2: mov rcx, r10
    rcx = v9633;

    // 0x141c023d5: sub rcx, rsi
    rcx = v9663;

    // 0x141c023e2: add r12, rcx
    r12 = t107;

    // 0x141c023ef: mov r9, qword ptr [rbp - 0x68]
    r9 = v3512;

    // 0x141c023f3: mov rdi, r9
    rdi = v9685;

    // 0x141c023f6: xor rdi, rdx
    rdi = v9683;

    // 0x141c023fd: mov rcx, rdi
    rcx = v9696;

    // 0x141c02404: mov r8, rdi
    r8 = v9696;

    // 0x141c02423: imul r12, qword ptr [rbp - 0x78]
    r12 = t108;

    // 0x141c02428: lea rbx, [rsi + r12]
    rbx = v9754;

    // 0x141c0242c: mov rcx, r8
    rcx = v9736;

    // 0x141c0242f: sub rcx, rbx
    rcx = t109;

    // 0x141c0243c: add r10, rcx
    r10 = t110;

    // 0x141c02449: mov r8, r9
    r8 = v9685;

    // 0x141c0244c: xor r8, rdi
    r8 = v9780;

    // 0x141c02453: mov rcx, r8
    rcx = v9791;

    // 0x141c0245a: mov r9, r8
    r9 = v9791;

    // 0x141c02461: shr r9, cl
    r9 = v9806;

    // 0x141c0247e: add rbx, r10
    rbx = v9758;

    // 0x141c02481: mov rcx, r9
    rcx = v9831;

    // 0x141c02484: sub rcx, rbx
    rcx = t111;

    // 0x141c02491: add r13, rcx
    r13 = t112;

    // 0x141c02494: mov r15, qword ptr [rbp - 0x120]
    r15 = v8155;

    // 0x141c024b0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8297;

    // 0x141c024b7: mov rdi, rdx
    rdi = v9899;

    // 0x141c024c1: mov rcx, rdi
    rcx = v9910;

    // 0x141c024c8: mov r8, rdi
    r8 = v9910;

    // 0x141c024df: mov r14, rdx
    r14 = v9899;

    // 0x141c024e9: mov rcx, r14
    rcx = v9957;

    // 0x141c024f0: mov rdi, r14
    rdi = v9957;

    // 0x141c02522: mov r11, rdx
    r11 = v9899;

    // 0x141c0252c: mov rcx, r11
    rcx = v10035;

    // 0x141c02533: mov r14, r11
    r14 = v10035;

    // 0x141c0256d: mov r11, rdx
    r11 = v9899;

    // 0x141c02577: mov rcx, r11
    rcx = v10122;

    // 0x141c0257e: mov r14, r11
    r14 = v10122;

    // 0x141c025aa: mov r15, rcx
    r15 = v10183;

    // 0x141c025bb: mov r11, qword ptr [rbp - 8]
    r11 = v7933;

    // 0x141c025c6: mov rcx, r11
    rcx = v10214;

    // 0x141c025cd: mov r8, r11
    r8 = v10214;

    // 0x141c025ef: mov r11, rdx
    r11 = v9899;

    // 0x141c025f9: mov rcx, r11
    rcx = v10272;

    // 0x141c02600: mov r14, r11
    r14 = v10272;

    // 0x141c02614: sub r8, rsi
    r8 = v10254;

    // 0x141c0261f: sub r8, r12
    r8 = t113;

    // 0x141c02622: sub r8, r10
    r8 = v10341;

    // 0x141c02625: sub r8, r13
    r8 = v10349;

    // 0x141c02632: mov r9, rdx
    r9 = v9899;

    // 0x141c0263c: mov rcx, r9
    rcx = v10376;

    // 0x141c02643: mov rsi, r9
    rsi = v10376;

    // 0x141c02657: add rax, r8
    rax = t114;

    // 0x141c0266b: mov r8, rdx
    r8 = v9899;

    // 0x141c02675: mov rcx, r8
    rcx = v10437;

    // 0x141c0267c: mov r9, r8
    r9 = v10437;

    // 0x141c026a7: mov r9, rdx
    r9 = v9899;

    // 0x141c026b1: mov rcx, r9
    rcx = v10504;

    // 0x141c026b8: mov r10, r9
    r10 = v10504;

    // 0x141c026ea: mov rcx, rdx
    rcx = v10569;

    // 0x141c026f1: mov r10, rdx
    r10 = v10569;

    // 0x141c0272b: add r13, rbx
    r13 = v9853;

    // 0x141c0272e: add r13, rax
    r13 = v10665;

    // 0x141c0273b: sub rax, r13
    rax = t115;

    // 0x141c0274c: sub rdx, r13
    rdx = t116;

    // 0x141c0274f: sub rdx, rax
    rdx = v10697;

    // 0x141c0275c: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2818;

    // 0x141c02763: mov r8, r10
    r8 = v10715;

    // 0x141c02766: xor r8, rdi
    r8 = v10713;

    // 0x141c0276d: mov rcx, r8
    rcx = v10726;

    // 0x141c02774: mov rsi, r8
    rsi = v10726;

    // 0x141c0278b: mov r11, r10
    r11 = v10715;

    // 0x141c0278e: xor r11, r9
    r11 = v10762;

    // 0x141c02795: mov rcx, r11
    rcx = v10773;

    // 0x141c0279c: mov r8, r11
    r8 = v10773;

    // 0x141c027be: mov r9, r10
    r9 = v10715;

    // 0x141c027c1: mov rbx, r10
    rbx = v10715;

    // 0x141c027c4: xor r9, rdi
    r9 = v10824;

    // 0x141c027cb: mov rcx, r9
    rcx = v10837;

    // 0x141c027d2: mov r11, r9
    r11 = v10837;

    // 0x141c02800: mov r15, qword ptr [rbp - 0x50]
    r15 = v2831;

    // 0x141c02807: mov r14, qword ptr [rbp - 0x20]
    r14 = v2933;

    // 0x141c02812: imul rdx, r8
    rdx = v10705;

    // 0x141c02827: mov r9, r10
    r9 = v10715;

    // 0x141c0282a: xor r9, r8
    r9 = v10939;

    // 0x141c02831: mov rcx, r9
    rcx = v10950;

    // 0x141c02838: mov r11, r9
    r11 = v10950;

    // 0x141c02842: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8742;

    // 0x141c02849: mov r12, qword ptr [rbp - 0x98]
    r12 = v8878;

    // 0x141c02850: mov r10, qword ptr [rbp - 0x90]
    r10 = v9326;

    // 0x141c02862: mov r8, r14
    r8 = v10906;

    // 0x141c02887: mov r11, rdi
    r11 = v11039;

    // 0x141c02894: mov r8, rbx
    r8 = v10828;

    // 0x141c02897: xor r8, rdi
    r8 = v11048;

    // 0x141c0289e: mov rcx, r8
    rcx = v11059;

    // 0x141c028a5: mov r9, r8
    r9 = v11059;

    // 0x141c028c0: mov rcx, r9
    rcx = v11099;

    // 0x141c028c3: sub rcx, r13
    rcx = t117;

    // 0x141c028c6: sub rcx, rax
    rcx = v11119;

    // 0x141c028c9: sub rcx, rdx
    rcx = t118;

    // 0x141c028d6: add rsi, rcx
    rsi = t119;

    // 0x141c028d9: add r13, qword ptr [rbp - 0x110]
    r13 = t120;

    // 0x141c028e0: add r13, rax
    r13 = v11153;

    // 0x141c028e3: add r13, rdx
    r13 = t121;

    // 0x141c028f0: add rax, r13
    rax = t122;

    // 0x141c028f7: mov r13, r11
    r13 = v11046;

    // 0x141c028fe: add rax, rsi
    rax = v11179;

    // 0x141c0290f: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2946;

    // 0x141c02916: mov rax, rdi
    rax = v11225;

    // 0x141c02919: imul rax, rcx
    rax = t123;

    // 0x141c0291d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3113;

    // 0x141c02924: add rdx, rax
    rdx = t124;

    // 0x141c02940: mov r14, r15
    r14 = v10902;

    // 0x141c02943: mov r8, rax
    r8 = v11229;

    // 0x141c02946: sub r8, rdx
    r8 = v11269;

    // 0x141c02956: add r8, rsi
    r8 = t125;

    // 0x141c02959: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7011;

    // 0x141c02961: add r8, rdx
    r8 = v11243;

    // 0x141c0296e: imul rdx, rdi
    rdx = t126;

    // 0x141c0297c: imul rsi, rdi
    rsi = t127;

    // 0x141c02983: imul rcx, rdi
    rcx = t128;

    // 0x141c02987: sub rsi, r8
    rsi = v11319;

    // 0x141c0298a: mov rdi, rsi
    rdi = v11334;

    // 0x141c0298d: mov r10, qword ptr [rbp - 0x78]
    r10 = v4402;

    // 0x141c02991: imul rdi, r10
    rdi = t129;

    // 0x141c02995: sub rcx, r8
    rcx = v11330;

    // 0x141c02998: sub rcx, rdi
    rcx = t130;

    // 0x141c0299b: mov r9, rcx
    r9 = v11358;

    // 0x141c0299e: mov r15, qword ptr [rbp - 0x70]
    r15 = v3790;

    // 0x141c029a6: sub rsi, rdi
    rsi = t131;

    // 0x141c029a9: sub rsi, r9
    rsi = v11374;

    // 0x141c029ac: add rdx, r8
    rdx = v11313;

    // 0x141c029af: sub rax, r8
    rax = v11229;

    // 0x141c029b2: add rdx, rdi
    rdx = t132;

    // 0x141c029b5: mov r12, qword ptr [rbp - 0x28]
    r12 = v4118;

    // 0x141c029c1: add rdx, r8
    rdx = v11406;

    // 0x141c029c4: sub rcx, r8
    rcx = v11358;

    // 0x141c029c7: mov r8, qword ptr [rbp - 0x60]
    r8 = v7662;

    // 0x141c029cb: add r8, rax
    r8 = t133;

    // 0x141c029ce: add rax, qword ptr [rbp - 0x180]
    rax = t134;

    // 0x141c029d5: sub r8, rdi
    r8 = t135;

    // 0x141c029d8: sub rax, rdi
    rax = t136;

    // 0x141c029db: sub r8, r9
    r8 = v11456;

    // 0x141c029de: sub rax, r9
    rax = v11464;

    // 0x141c029e1: sub r8, rsi
    r8 = v11472;

    // 0x141c029e4: sub rax, rsi
    rax = v11480;

    // 0x141c029e7: mov r9, qword ptr [rbp - 0x18]
    r9 = v10183;

    // 0x141c029ef: add rdx, r8
    rdx = v11422;

    // 0x141c029f2: sub rcx, r8
    rcx = v11430;

    // 0x141c029f5: sub rax, r8
    rax = v11496;

    // 0x141c029f8: mov r11, qword ptr [rbp - 8]
    r11 = v10647;

    // 0x141c02a00: add rdx, rcx
    rdx = v11510;

    // 0x141c02a03: sub rax, rcx
    rax = v11526;

    // 0x141c02a06: or r13, qword ptr [rbp - 0x38]
    r13 = v10908;

    // 0x141c02a0a: imul rax, r13
    rax = v11548;

    // 0x141c02a0e: add rax, rdx
    rax = t137;

    // 0x141c02a11: or r12, r10
    r12 = v11344;

    // 0x141c02a14: or r12, rbx
    r12 = v11575;

    // 0x141c02a17: or r12, qword ptr [rbp - 0x30]
    r12 = t138;

    // 0x141c02a1b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3023;

    // 0x141c02a22: mov rdi, qword ptr [rbp - 0x150]
    rdi = v7899;

    // 0x141c02a29: sub rdx, rdi
    rdx = t139;

    // 0x141c02a2c: mov rcx, r12
    rcx = v11589;

    // 0x141c02a2f: imul rcx, rdx
    rcx = t140;

    // 0x141c02a33: mov rsi, rdx
    rsi = v11600;

    // 0x141c02a36: add rdi, rcx
    rdi = t141;

    // 0x141c02a39: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3100;

    // 0x141c02a40: sub rdx, rdi
    rdx = t142;

    // 0x141c02a43: mov r8, rdi
    r8 = v11616;

    // 0x141c02a4a: add rcx, rdx
    rcx = v11610;

    // 0x141c02a4d: mov rdi, rdx
    rdi = v11636;

    // 0x141c02a50: sub rsi, rcx
    rsi = t143;

    // 0x141c02a60: sub rcx, r8
    rcx = t144;

    // 0x141c02a63: add rdx, r8
    rdx = v11634;

    // 0x141c02a66: sub rcx, rdi
    rcx = v11667;

    // 0x141c02a6d: add rdx, rsi
    rdx = v11675;

    // 0x141c02a70: sub rcx, rsi
    rcx = v11683;

    // 0x141c02a7d: add r8, rcx
    r8 = t145;

    // 0x141c02a80: imul r8, r13
    r8 = v11713;

    // 0x141c02a84: add r8, rdx
    r8 = t146;

    // 0x141c02a91: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4080;

    // 0x141c02a95: mov rsi, rdi
    rsi = v11735;

    // 0x141c02a98: xor rsi, rdx
    rsi = t147;

    // 0x141c02a9b: imul rsi, rdx
    rsi = t148;

    // 0x141c02a9f: mov rcx, rsi
    rcx = v11746;

    // 0x141c02aa2: shr rcx, 0x3c
    rcx = t149;

    // 0x141c02aa6: mov r9, rsi
    r9 = v11746;

    // 0x141c02aa9: shr r9, 0x20
    r9 = t150;

    // 0x141c02aad: shr r9, cl
    r9 = t151;

    // 0x141c02ab0: xor r9, rsi
    r9 = t152;

    // 0x141c02ab3: imul r9, rdx
    r9 = t153;

    // 0x141c02ac1: mov rsi, rdi
    rsi = v11735;

    // 0x141c02ac4: xor rsi, rdx
    rsi = t154;

    // 0x141c02ac7: imul rsi, rdx
    rsi = t155;

    // 0x141c02acb: mov rcx, rsi
    rcx = v11797;

    // 0x141c02ace: mov rdi, rsi
    rdi = v11797;

    // 0x141c02ad1: shr rcx, 0x3c
    rcx = t156;

    // 0x141c02ad5: shr rsi, 0x20
    rsi = t157;

    // 0x141c02ad9: shr rsi, cl
    rsi = t158;

    // 0x141c02adc: xor rsi, rdi
    rsi = t159;

    // 0x141c02adf: imul rsi, rdx
    rsi = t160;

    // 0x141c02ae3: xor rsi, r9
    rsi = t161;

    // 0x141c02af0: xor rcx, rsi
    rcx = t162;

    // 0x141c02afd: imul rsi, rcx
    rsi = t163;

    // 0x141c02b0b: imul rcx, r9
    rcx = t164;

    // 0x141c02b1d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3048;

    // 0x141c02b24: lea rdi, [rcx + r11]
    rdi = t165;

    // 0x141c02b28: add rdi, rsi
    rdi = t166;

    // 0x141c02b2d: mov r10, qword ptr [rbp - 0x160]
    r10 = v4379;

    // 0x141c02b34: or r10, qword ptr [rbp - 0x168]
    r10 = t167;

    // 0x141c02b3b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2673;

    // 0x141c02b42: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11204;

    // 0x141c02b51: setne dl
    rdx = t168;

    // 0x141c02b54: imul rcx, r9
    rcx = t169;

    // 0x141c02b58: add rsi, r11
    rsi = t170;

    // 0x141c02b5b: or rdx, r15
    rdx = v11943;

    // 0x141c02b5e: imul rdx, rdi
    rdx = t171;

    // 0x141c02b62: sub rcx, rdx
    rcx = t172;

    // 0x141c02b65: add rsi, rcx
    rsi = t173;

    // 0x141c02bab: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7662;

    // 0x141c02bb2: mov r8, qword ptr [rbp - 0x190]
    r8 = v3074;

    // 0x141c02bb9: sub r8, rbx
    r8 = t174;

    // 0x141c02bbc: imul r12, r8
    r12 = t175;

    // 0x141c02bc0: mov r14, qword ptr [rbp - 0x58]
    r14 = v2805;

    // 0x141c02bca: sub rax, r12
    rax = t176;

    // 0x141c02bd7: add r11, rax
    r11 = t177;

    // 0x141c02bda: mov r9, qword ptr [rbp - 0x28]
    r9 = v4118;

    // 0x141c02be2: mov r15, qword ptr [rbp - 8]
    r15 = v10647;

    // 0x141c02be6: mov rax, r15
    rax = v12115;

    // 0x141c02be9: or rax, r13
    rax = v11556;

    // 0x141c02bec: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10183;

    // 0x141c02bf4: sub r8, r12
    r8 = t178;

    // 0x141c02bf7: sub r8, r11
    r8 = v12132;

    // 0x141c02bfa: imul r8, rax
    r8 = v12140;

    // 0x141c02bfe: or rax, rcx
    rax = v12119;

    // 0x141c02c01: sub rdi, rsi
    rdi = v11882;

    // 0x141c02c04: sub rdi, rdx
    rdi = t179;

    // 0x141c02c07: imul rdi, rax
    rdi = v12167;

    // 0x141c02c0b: add rdx, qword ptr [rbp - 0x30]
    rdx = t180;

    // 0x141c02c0f: add rdx, rsi
    rdx = v12179;

    // 0x141c02c1c: add rax, rdx
    rax = t181;

    // 0x141c02c1f: add rax, rdi
    rax = t182;

    // 0x141c02c26: or r13, r9
    r13 = v11556;

    // 0x141c02c29: or r13, qword ptr [rbp - 0x100]
    r13 = t183;

    // 0x141c02c30: mov r9, qword ptr [rbp - 0x10]
    r9 = v7011;

    // 0x141c02c34: or r13, r9
    r13 = v12231;

    // 0x141c02c37: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9435;

    // 0x141c02c3b: or r13, rdx
    r13 = v12240;

    // 0x141c02c3e: or r13, r15
    r13 = v12249;

    // 0x141c02c41: or r13, rcx
    r13 = v12256;

    // 0x141c02c4e: imul rax, r13
    rax = t184;

    // 0x141c02c5c: add rcx, rax
    rcx = t185;

    // 0x141c02c5f: imul rcx, r14
    rcx = t186;

    // 0x141c02c6a: lea rax, [r12 + rbx]
    rax = t187;

    // 0x141c02c6e: add rax, r11
    rax = v12301;

    // 0x141c02c71: add r8, rax
    r8 = t188;

    // 0x141c02c7b: mov rbx, qword ptr [rbp - 0x158]
    rbx = v7692;

    // 0x141c02c82: mov r10, qword ptr [rbp - 0xa8]
    r10 = v11249;

    // 0x141c02c9d: mov r14, rdx
    r14 = v12247;

    // 0x141c02caa: mov r8, qword ptr [rbp - 0x68]
    r8 = v3512;

    // 0x141c02cae: mov rsi, r8
    rsi = v12360;

    // 0x141c02cb1: xor rsi, rdx
    rsi = v12358;

    // 0x141c02cb8: mov rcx, rsi
    rcx = v12371;

    // 0x141c02cbf: mov rdi, rsi
    rdi = v12371;

    // 0x141c02cc9: add rbx, r10
    rbx = v12332;

    // 0x141c02cdb: mov rsi, r8
    rsi = v12360;

    // 0x141c02cde: xor rsi, rdi
    rsi = v12419;

    // 0x141c02ce5: mov rcx, rsi
    rcx = v12430;

    // 0x141c02cec: mov r11, rsi
    r11 = v12430;

    // 0x141c02d08: mov rdx, r8
    rdx = v12360;

    // 0x141c02d13: mov rcx, r8
    rcx = v12360;

    // 0x141c02d20: or r11, rdx
    r11 = v12501;

    // 0x141c02d43: mov rdi, rax
    rdi = v12342;

    // 0x141c02d4c: add rdx, rdi
    rdx = v12524;

    // 0x141c02d5a: mov r15, r9
    r15 = v12238;

    // 0x141c02d5d: lea r8, [rbx + r13]
    r8 = v12400;

    // 0x141c02d68: mov r10, qword ptr [rbp - 0x78]
    r10 = v4402;

    // 0x141c02d6c: imul rdi, r10
    rdi = t189;

    // 0x141c02d70: sub r11, r13
    r11 = v12532;

    // 0x141c02d73: sub r11, rdi
    r11 = t190;

    // 0x141c02d76: mov r9, qword ptr [rbp - 0x70]
    r9 = v3790;

    // 0x141c02d7e: sub rax, r11
    rax = v12342;

    // 0x141c02d84: sub rcx, r13
    rcx = v12612;

    // 0x141c02d87: sub rdx, r13
    rdx = v12540;

    // 0x141c02d8d: sub rsi, rdi
    rsi = t191;

    // 0x141c02d90: sub rcx, rdi
    rcx = t192;

    // 0x141c02d93: sub rdx, rdi
    rdx = t193;

    // 0x141c02d96: add rdi, r8
    rdi = t194;

    // 0x141c02d99: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9218;

    // 0x141c02dab: sub rdx, r11
    rdx = v12660;

    // 0x141c02dae: sub r8, rdi
    r8 = t195;

    // 0x141c02db1: sub rbx, rdi
    rbx = t196;

    // 0x141c02db4: add rdi, r11
    rdi = v12668;

    // 0x141c02dbc: sub rcx, rsi
    rcx = v12652;

    // 0x141c02dbf: sub rdx, rsi
    rdx = v12692;

    // 0x141c02dc2: sub r8, rsi
    r8 = v12700;

    // 0x141c02dc5: sub rbx, rsi
    rbx = v12708;

    // 0x141c02dc8: add rdi, rsi
    rdi = v12716;

    // 0x141c02dcb: mov r13, qword ptr [rbp - 0x18]
    r13 = v10183;

    // 0x141c02dd3: sub rdx, rcx
    rdx = v12736;

    // 0x141c02dd6: sub r8, rcx
    r8 = v12744;

    // 0x141c02dd9: sub rbx, rcx
    rbx = v12752;

    // 0x141c02ddc: add rdi, rcx
    rdi = v12760;

    // 0x141c02ddf: mov r12, qword ptr [rbp - 8]
    r12 = v10647;

    // 0x141c02de7: sub r8, rdx
    r8 = v12782;

    // 0x141c02dea: sub rbx, rdx
    rbx = v12790;

    // 0x141c02ded: add rdi, rdx
    rdi = v12798;

    // 0x141c02df0: imul r8, qword ptr [rbp - 0x38]
    r8 = v12812;

    // 0x141c02df5: sub rbx, r8
    rbx = t197;

    // 0x141c02df8: add rdi, r8
    rdi = t198;

    // 0x141c02e05: add rdi, rax
    rdi = t199;

    // 0x141c02e0d: add rdi, rbx
    rdi = v12858;

    // 0x141c02e10: mov rax, qword ptr [rbp - 0xf0]
    rax = v2673;

    // 0x141c02e1e: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3126;

    // 0x141c02e25: mov rax, qword ptr [rbp - 0x80]
    rax = v11995;

    // 0x141c02e29: sub rax, rdx
    rax = t200;

    // 0x141c02e36: add rsi, rax
    rsi = t201;

    // 0x141c02e3d: lea rax, [rsi + rdx]
    rax = v12891;

    // 0x141c02e41: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6185;

    // 0x141c02e48: sub r14, rax
    r14 = t202;

    // 0x141c02e4f: add rax, r14
    rax = v12917;

    // 0x141c02e5c: mov rdi, rdx
    rdi = v12891;

    // 0x141c02e5f: mov r15, rdx
    r15 = v12891;

    // 0x141c02e62: imul rdi, rcx
    rdi = t203;

    // 0x141c02e6a: sub rdi, rdx
    rdi = v12947;

    // 0x141c02e6d: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3113;

    // 0x141c02e74: sub rbx, rdx
    rbx = v12961;

    // 0x141c02e7a: mov r8, rdx
    r8 = v12971;

    // 0x141c02e81: sub rdi, r8
    rdi = v12953;

    // 0x141c02e8c: add rax, r9
    rax = v12933;

    // 0x141c02e8f: sub rdx, r9
    rdx = v12971;

    // 0x141c02e95: mov r11, qword ptr [rbp - 0x58]
    r11 = v2805;

    // 0x141c02e9d: sub r11, r15
    r11 = t204;

    // 0x141c02ea0: add r11, qword ptr [rbp - 0xe0]
    r11 = t205;

    // 0x141c02ea7: mov r9, rdx
    r9 = v13007;

    // 0x141c02eaf: mov r10, rbx
    r10 = v12963;

    // 0x141c02eb2: sub r10, r15
    r10 = t206;

    // 0x141c02eb5: sub r10, r8
    r10 = v13052;

    // 0x141c02eb8: sub r10, rdi
    r10 = v13060;

    // 0x141c02ebb: sub r10, r9
    r10 = v13068;

    // 0x141c02ec2: sub rdx, r9
    rdx = v13007;

    // 0x141c02ec5: sub rdx, r10
    rdx = v13088;

    // 0x141c02ec8: mov rbx, r10
    rbx = v13084;

    // 0x141c02ecf: sub r11, rsi
    r11 = v13036;

    // 0x141c02ed2: sub r11, r14
    r11 = v13110;

    // 0x141c02ed5: sub r11, r8
    r11 = v13118;

    // 0x141c02ed8: sub r11, rdi
    r11 = v13126;

    // 0x141c02edb: sub r11, r9
    r11 = v13134;

    // 0x141c02ede: sub r11, r10
    r11 = v13142;

    // 0x141c02ee1: sub r11, rdx
    r11 = v13150;

    // 0x141c02eee: add r10, r11
    r10 = t207;

    // 0x141c02ef1: sub rcx, r15
    rcx = t208;

    // 0x141c02ef4: sub rcx, rsi
    rcx = v13176;

    // 0x141c02ef7: sub rcx, r14
    rcx = v13184;

    // 0x141c02efa: sub rcx, r8
    rcx = v13192;

    // 0x141c02efd: sub rcx, rdi
    rcx = v13200;

    // 0x141c02f00: add rax, r9
    rax = v12999;

    // 0x141c02f03: sub rcx, r9
    rcx = v13208;

    // 0x141c02f06: add rax, rbx
    rax = v13216;

    // 0x141c02f09: sub rcx, rbx
    rcx = v13224;

    // 0x141c02f0c: add rax, rdx
    rax = v13232;

    // 0x141c02f0f: sub rcx, rdx
    rcx = v13240;

    // 0x141c02f12: mov r14, qword ptr [rbp - 0x38]
    r14 = v10908;

    // 0x141c02f16: imul r10, r14
    r10 = v13168;

    // 0x141c02f1a: add rax, r10
    rax = t209;

    // 0x141c02f1d: sub rcx, r10
    rcx = t210;

    // 0x141c02f2a: add rdx, rcx
    rdx = t211;

    // 0x141c02f2d: mov r15, qword ptr [rbp - 0x48]
    r15 = v11046;

    // 0x141c02f35: add rdx, rax
    rdx = v13270;

    // 0x141c02f38: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x141c02f51: add rax, qword ptr [rbp - 0xc0]
    rax = t212;

    // 0x141c02f58: mov r8, qword ptr [rbp - 0x78]
    r8 = v4402;

    // 0x141c02f5c: imul rax, r8
    rax = t213;

    // 0x141c02f60: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9736;

    // 0x141c02f67: sub rdx, rax
    rdx = t214;

    // 0x141c02f74: add rcx, rdx
    rcx = t215;

    // 0x141c02f77: mov r9, qword ptr [rbp - 0x70]
    r9 = v3790;

    // 0x141c02f7f: add rcx, rax
    rcx = v13335;

    // 0x141c02f82: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9831;

    // 0x141c02f89: sub rdx, rcx
    rdx = t216;

    // 0x141c02f96: add rax, rdx
    rax = t217;

    // 0x141c02f99: mov r11, qword ptr [rbp - 0x28]
    r11 = v4118;

    // 0x141c02fa1: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11099;

    // 0x141c02fa8: sub rdx, rcx
    rdx = t218;

    // 0x141c02fab: add rcx, rax
    rcx = v13365;

    // 0x141c02fae: sub rdx, rax
    rdx = v13401;

    // 0x141c02fbb: sub rax, rcx
    rax = t219;

    // 0x141c02fbe: mov r10, qword ptr [rbp - 8]
    r10 = v10647;

    // 0x141c02fc6: sub rdx, rax
    rdx = v13417;

    // 0x141c02fc9: mov rsi, rdx
    rsi = v13441;

    // 0x141c02fd6: add rdx, rsi
    rdx = t220;

    // 0x141c02fd9: add rcx, qword ptr [rbp - 0x110]
    rcx = t221;

    // 0x141c02fe0: add rcx, rax
    rcx = v13461;

    // 0x141c02fed: add rax, rcx
    rax = t222;

    // 0x141c02ff4: add rax, rdx
    rax = v13479;

    // 0x141c03009: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9435;

    // 0x141c03029: add rsi, rcx
    rsi = v13524;

    // 0x141c03031: sub rcx, rsi
    rcx = v13520;

    // 0x141c0303e: lea rdi, [rcx + rdx]
    rdi = v13546;

    // 0x141c03042: imul rdi, r8
    rdi = t223;

    // 0x141c03046: sub rcx, rdi
    rcx = t224;

    // 0x141c03053: lea r8, [rcx + rbx]
    r8 = t225;

    // 0x141c0305b: sub rcx, r8
    rcx = v13554;

    // 0x141c0305e: lea r9, [rcx + rdx]
    r9 = t226;

    // 0x141c03066: sub rcx, r9
    rcx = v13570;

    // 0x141c03073: add r11, rcx
    r11 = t227;

    // 0x141c0307a: sub rcx, r11
    rcx = v13584;

    // 0x141c0307d: add rdx, rcx
    rdx = t228;

    // 0x141c03084: sub rcx, rdx
    rcx = v13606;

    // 0x141c03091: add r10, rcx
    r10 = t229;

    // 0x141c03094: imul r10, r14
    r10 = v13636;

    // 0x141c03098: sub rcx, r10
    rcx = t230;

    // 0x141c0309b: add rcx, rbx
    rcx = t231;

    // 0x141c030a2: add rax, qword ptr [rbp - 0xf8]
    rax = v3061;

    // 0x141c030a9: add rax, rsi
    rax = v13668;

    // 0x141c030ac: add rax, rdi
    rax = t232;

    // 0x141c030af: add rax, r8
    rax = v13684;

    // 0x141c030b2: add rax, r9
    rax = v13692;

    // 0x141c030b5: add rax, r11
    rax = v13700;

    // 0x141c030b8: add rax, rdx
    rax = v13708;

    // 0x141c030bb: add rax, r10
    rax = t233;

    // 0x141c030be: add rax, rcx
    rax = v13724;

    // 0x141c030cb: add rcx, rax
    rcx = t234;

    // 0x141c030ce: add rcx, qword ptr [rbp - 0x20]
    rcx = t235;

    // 0x141c030d9: pop rbp
    rbp = v2057;

    // 0x14042ad7c: mov rsp, r12
    rsp = v13310;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11567;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11725;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12205;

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
    r9 = v12311;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12870;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13302;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042ad8c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee77 = t243;
    *(uint8_t*)0x7fff001fee76 = t244;
    *(uint8_t*)0x7fff001fee75 = t245;
    *(uint8_t*)0x7fff001fee74 = t246;
    *(uint8_t*)0x7fff001fee73 = t247;
    *(uint8_t*)0x7fff001fee72 = t248;
    *(uint8_t*)0x7fff001fee71 = t249;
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
    *(uint8_t*)0x7fff001fee97 = t250;
    *(uint8_t*)0x7fff001fee96 = t251;
    *(uint8_t*)0x7fff001fee95 = t252;
    *(uint8_t*)0x7fff001fee94 = t253;
    *(uint8_t*)0x7fff001fee93 = t254;
    *(uint8_t*)0x7fff001fee92 = t255;
    *(uint8_t*)0x7fff001fee91 = t256;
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
    *(uint8_t*)0x7fff001feecf = t257;
    *(uint8_t*)0x7fff001feece = t258;
    *(uint8_t*)0x7fff001feecd = t259;
    *(uint8_t*)0x7fff001feecc = t260;
    *(uint8_t*)0x7fff001feecb = t261;
    *(uint8_t*)0x7fff001feeca = t262;
    *(uint8_t*)0x7fff001feec9 = t263;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001fef2f = t271;
    *(uint8_t*)0x7fff001fef2e = t272;
    *(uint8_t*)0x7fff001fef2d = t273;
    *(uint8_t*)0x7fff001fef2c = t274;
    *(uint8_t*)0x7fff001fef2b = t275;
    *(uint8_t*)0x7fff001fef2a = t276;
    *(uint8_t*)0x7fff001fef29 = t277;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t278;
    *(uint8_t*)0x7fff001fef3e = t279;
    *(uint8_t*)0x7fff001fef3d = t280;
    *(uint8_t*)0x7fff001fef3c = t281;
    *(uint8_t*)0x7fff001fef3b = t282;
    *(uint8_t*)0x7fff001fef3a = t283;
    *(uint8_t*)0x7fff001fef39 = t284;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t285;
    *(uint8_t*)0x7fff001fef46 = t286;
    *(uint8_t*)0x7fff001fef45 = t287;
    *(uint8_t*)0x7fff001fef44 = t288;
    *(uint8_t*)0x7fff001fef43 = t289;
    *(uint8_t*)0x7fff001fef42 = t290;
    *(uint8_t*)0x7fff001fef41 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef97 = t299;
    *(uint8_t*)0x7fff001fef96 = t300;
    *(uint8_t*)0x7fff001fef95 = t301;
    *(uint8_t*)0x7fff001fef94 = t302;
    *(uint8_t*)0x7fff001fef93 = t303;
    *(uint8_t*)0x7fff001fef92 = t304;
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t306;
    *(uint8_t*)0x7fff001fef9e = t307;
    *(uint8_t*)0x7fff001fef9d = t308;
    *(uint8_t*)0x7fff001fef9c = t309;
    *(uint8_t*)0x7fff001fef9b = t310;
    *(uint8_t*)0x7fff001fef9a = t311;
    *(uint8_t*)0x7fff001fef99 = t312;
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
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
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

    // 0x1403e9d92: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428140fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14281410e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c00daf: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c00dbe: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0x2a;
    *(uint8_t*)0x7fff001fed25 = 0x5d;
    *(uint8_t*)0x7fff001fed24 = 0x69;
    *(uint8_t*)0x7fff001fed23 = 0xda;
    *(uint8_t*)0x7fff001fed22 = 0x3e;
    *(uint8_t*)0x7fff001fed21 = 0x2d;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x141c00dcd: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x141c00dd9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x141c00dfb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2842;

    // 0x141c00e09: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2864;

    // 0x141c00e2d: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x1293e8992474b64;

    // 0x141c00e30: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xc7;
    *(uint8_t*)0x7fff001fede6 = 0x5b;
    *(uint8_t*)0x7fff001fede5 = 0x24;
    *(uint8_t*)0x7fff001fede4 = 0x6;
    *(uint8_t*)0x7fff001fede3 = 0x5b;
    *(uint8_t*)0x7fff001fede2 = 0x6c;
    *(uint8_t*)0x7fff001fede1 = 0x5f;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x141c00e38: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2933;

    // 0x141c00e41: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t320;
    *(uint8_t*)0x7fff001fecbe = t321;
    *(uint8_t*)0x7fff001fecbd = t322;
    *(uint8_t*)0x7fff001fecbc = t323;
    *(uint8_t*)0x7fff001fecbb = t324;
    *(uint8_t*)0x7fff001fecba = t325;
    *(uint8_t*)0x7fff001fecb9 = t326;
    *(uint64_t*)0x7fff001fecb8 = v2946;

    // 0x141c00e52: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2961;

    // 0x141c00e62: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141c00e6e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t327;
    *(uint8_t*)0x7fff001fed56 = t328;
    *(uint8_t*)0x7fff001fed55 = t329;
    *(uint8_t*)0x7fff001fed54 = t330;
    *(uint8_t*)0x7fff001fed53 = t331;
    *(uint8_t*)0x7fff001fed52 = t332;
    *(uint8_t*)0x7fff001fed51 = t333;
    *(uint64_t*)0x7fff001fed50 = v3023;

    // 0x141c00e81: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = t334;
    *(uint8_t*)0x7fff001fecc6 = t335;
    *(uint8_t*)0x7fff001fecc5 = t336;
    *(uint8_t*)0x7fff001fecc4 = t337;
    *(uint8_t*)0x7fff001fecc3 = t338;
    *(uint8_t*)0x7fff001fecc2 = t339;
    *(uint8_t*)0x7fff001fecc1 = t340;
    *(uint64_t*)0x7fff001fecc0 = v3048;

    // 0x141c00e90: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3061;

    // 0x141c00e9f: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t341;
    *(uint8_t*)0x7fff001feca6 = t342;
    *(uint8_t*)0x7fff001feca5 = t343;
    *(uint8_t*)0x7fff001feca4 = t344;
    *(uint8_t*)0x7fff001feca3 = t345;
    *(uint8_t*)0x7fff001feca2 = t346;
    *(uint8_t*)0x7fff001feca1 = t347;
    *(uint64_t*)0x7fff001feca0 = v3074;

    // 0x141c00eae: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t348;
    *(uint8_t*)0x7fff001fecb6 = t349;
    *(uint8_t*)0x7fff001fecb5 = t350;
    *(uint8_t*)0x7fff001fecb4 = t351;
    *(uint8_t*)0x7fff001fecb3 = t352;
    *(uint8_t*)0x7fff001fecb2 = t353;
    *(uint8_t*)0x7fff001fecb1 = t354;
    *(uint64_t*)0x7fff001fecb0 = v3087;

    // 0x141c00ebd: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t355;
    *(uint8_t*)0x7fff001fecae = t356;
    *(uint8_t*)0x7fff001fecad = t357;
    *(uint8_t*)0x7fff001fecac = t358;
    *(uint8_t*)0x7fff001fecab = t359;
    *(uint8_t*)0x7fff001fecaa = t360;
    *(uint8_t*)0x7fff001feca9 = t361;
    *(uint64_t*)0x7fff001feca8 = v3100;

    // 0x141c00ecc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t362;
    *(uint8_t*)0x7fff001fed2e = t363;
    *(uint8_t*)0x7fff001fed2d = t364;
    *(uint8_t*)0x7fff001fed2c = t365;
    *(uint8_t*)0x7fff001fed2b = t366;
    *(uint8_t*)0x7fff001fed2a = t367;
    *(uint8_t*)0x7fff001fed29 = t368;
    *(uint64_t*)0x7fff001fed28 = v3113;

    // 0x141c00edb: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t369;
    *(uint8_t*)0x7fff001fec9e = t370;
    *(uint8_t*)0x7fff001fec9d = t371;
    *(uint8_t*)0x7fff001fec9c = t372;
    *(uint8_t*)0x7fff001fec9b = t373;
    *(uint8_t*)0x7fff001fec9a = t374;
    *(uint8_t*)0x7fff001fec99 = t375;
    *(uint64_t*)0x7fff001fec98 = v3126;

    // 0x141c00f55: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3247;

    // 0x141c00f76: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x876d4953ed1257f0;

    // 0x141c00fb8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5ef6fb473c402bca;

    // 0x141c00ffa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x72c33f5b6a0b6ae1;

    // 0x141c0109d: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v3506;

    // 0x141c010f6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x16b0423511b02f3b;

    // 0x141c0112a: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3790;

    // 0x141c011a0: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v3879;

    // 0x141c011cd: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3512;

    // 0x141c01200: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bc14d5a4fa37ad6;

    // 0x141c01207: movzx ecx, r15b
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x141c01286: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t378;
    *(uint8_t*)0x7fff001fedb6 = t379;
    *(uint8_t*)0x7fff001fedb5 = t380;
    *(uint8_t*)0x7fff001fedb4 = t381;
    *(uint8_t*)0x7fff001fedb3 = t382;
    *(uint8_t*)0x7fff001fedb2 = t383;
    *(uint8_t*)0x7fff001fedb1 = t384;
    *(uint64_t*)0x7fff001fedb0 = v4080;

    // 0x141c012ac: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t385;
    *(uint8_t*)0x7fff001fed76 = t386;
    *(uint8_t*)0x7fff001fed75 = t387;
    *(uint8_t*)0x7fff001fed74 = t388;
    *(uint8_t*)0x7fff001fed73 = t389;
    *(uint8_t*)0x7fff001fed72 = t390;
    *(uint8_t*)0x7fff001fed71 = t391;
    *(uint64_t*)0x7fff001fed70 = v4132;

    // 0x141c012c5: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t392;
    *(uint8_t*)0x7fff001fecce = t393;
    *(uint8_t*)0x7fff001feccd = t394;
    *(uint8_t*)0x7fff001feccc = t395;
    *(uint8_t*)0x7fff001feccb = t396;
    *(uint8_t*)0x7fff001fecca = t397;
    *(uint8_t*)0x7fff001fecc9 = t398;
    *(uint64_t*)0x7fff001fecc8 = v4299;

    // 0x141c0130c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t399;
    *(uint8_t*)0x7fff001fecd6 = t400;
    *(uint8_t*)0x7fff001fecd5 = t401;
    *(uint8_t*)0x7fff001fecd4 = t402;
    *(uint8_t*)0x7fff001fecd3 = t403;
    *(uint8_t*)0x7fff001fecd2 = t404;
    *(uint8_t*)0x7fff001fecd1 = t405;
    *(uint64_t*)0x7fff001fecd0 = v4379;

    // 0x141c0131b: and ecx, edi
    *(bytes<0>*)<sym> = t406;

    // 0x141c0131d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v4402;

    // 0x141c0132d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t414;
    *(uint8_t*)0x7fff001fed36 = t415;
    *(uint8_t*)0x7fff001fed35 = t416;
    *(uint8_t*)0x7fff001fed34 = t417;
    *(uint8_t*)0x7fff001fed33 = t411;
    *(uint8_t*)0x7fff001fed32 = t412;
    *(uint8_t*)0x7fff001fed31 = t413;
    *(uint64_t*)0x7fff001fed30 = v4436;

    // 0x141c01338: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v4454;

    // 0x141c0133f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4118;

    // 0x141c01382: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4565;

    // 0x141c01414: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb9e7cc87f72a684a;

    // 0x141c01456: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5aedea2069d11345;

    // 0x141c01494: cmp r15, rax
    *(bytes<0>*)<sym> = 0x55f38012bae74455;

    // 0x141c014a4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t422;
    *(uint8_t*)0x7fff001fedd6 = t423;
    *(uint8_t*)0x7fff001fedd5 = t424;
    *(uint8_t*)0x7fff001fedd4 = t425;
    *(uint8_t*)0x7fff001fedd3 = t411;
    *(uint8_t*)0x7fff001fedd2 = t412;
    *(uint8_t*)0x7fff001fedd1 = t413;
    *(uint64_t*)0x7fff001fedd0 = v4897;

    // 0x141c01556: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb478c97caab81072;

    // 0x141c01599: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4d88f355efc2ff79;

    // 0x141c015db: cmp r12, rax
    *(bytes<0>*)<sym> = 0x459950302bc0c38c;

    // 0x141c015f4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5296;

    // 0x141c01667: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb0e680cfe4ac2875;

    // 0x141c01670: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5444;

    // 0x141c016b2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x76e502f36214da6b;

    // 0x141c016f2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc25fe7dd20a66851;

    // 0x141c0173e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5714;

    // 0x141c017c4: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5861;

    // 0x141c017da: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb40d256cb5c0bfc2;

    // 0x141c0181d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4e662cd1ea32826f;

    // 0x141c0185c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x15a78231a4532fe8;

    // 0x141c01886: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6105;

    // 0x141c018a1: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6138;

    // 0x141c018c0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6185;

    // 0x141c018f1: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v6200;

    // 0x141c01933: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v6309;

    // 0x141c0193d: mov qword ptr [rdi + rcx], r9
    *(uint64_t*)0x7fff001fec88 = v6287;

    // 0x141c01a41: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v6493;

    // 0x141c01a70: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6547;

    // 0x141c01a84: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6410;

    // 0x141c01abd: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0xe1;
    *(uint8_t*)0x7fff001fecee = 0x22;
    *(uint8_t*)0x7fff001feced = 0xa8;
    *(uint8_t*)0x7fff001fecec = 0xd6;
    *(uint8_t*)0x7fff001feceb = 0x71;
    *(uint8_t*)0x7fff001fecea = 0xce;
    *(uint8_t*)0x7fff001fece9 = 0x8c;
    *(uint64_t*)0x7fff001fece8 = v6487;

    // 0x141c01b79: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2c56d9caf577ed68;

    // 0x141c01b86: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7011;

    // 0x141c01c82: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x77;
    *(uint8_t*)0x7fff001fecfe = 0xad;
    *(uint8_t*)0x7fff001fecfd = 0x87;
    *(uint8_t*)0x7fff001fecfc = 0x9a;
    *(uint8_t*)0x7fff001fecfb = 0x26;
    *(uint8_t*)0x7fff001fecfa = 0xa3;
    *(uint8_t*)0x7fff001fecf9 = 0x49;
    *(uint64_t*)0x7fff001fecf8 = v7327;

    // 0x141c01c8c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7345;

    // 0x141c01cbc: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x56;
    *(uint8_t*)0x7fff001fed0e = 0x59;
    *(uint8_t*)0x7fff001fed0d = 0xe1;
    *(uint8_t*)0x7fff001fed0c = 0x26;
    *(uint8_t*)0x7fff001fed0b = 0xbb;
    *(uint8_t*)0x7fff001fed0a = 0x4;
    *(uint8_t*)0x7fff001fed09 = 0xf3;
    *(uint64_t*)0x7fff001fed08 = v7316;

    // 0x141c01cd4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa0a59cef6fcc554e;

    // 0x141c01cda: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7451;

    // 0x141c01d20: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x81;
    *(uint8_t*)0x7fff001fed06 = 0xa2;
    *(uint8_t*)0x7fff001fed05 = 0x4c;
    *(uint8_t*)0x7fff001fed04 = 0x1f;
    *(uint8_t*)0x7fff001fed03 = 0xf2;
    *(uint8_t*)0x7fff001fed02 = 0x84;
    *(uint8_t*)0x7fff001fed01 = 0xb4;
    *(uint64_t*)0x7fff001fed00 = v7533;

    // 0x141c01d85: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x32;
    *(uint8_t*)0x7fff001fedd6 = 0x1c;
    *(uint8_t*)0x7fff001fedd5 = 0x25;
    *(uint8_t*)0x7fff001fedd4 = 0xb7;
    *(uint8_t*)0x7fff001fedd3 = 0xb1;
    *(uint8_t*)0x7fff001fedd2 = 0xe6;
    *(uint8_t*)0x7fff001fedd1 = 0x70;
    *(uint64_t*)0x7fff001fedd0 = v7662;

    // 0x141c01d95: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x64;
    *(uint8_t*)0x7fff001fecd9 = 0x38;
    *(uint64_t*)0x7fff001fecd8 = v7692;

    // 0x141c01da6: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7692;

    // 0x141c01df8: mov dword ptr [rdi + rcx], esi
    *(uint8_t*)0x7fff001fec8b = 0xb2;
    *(uint8_t*)0x7fff001fec8a = 0x47;
    *(uint8_t*)0x7fff001fec89 = 0x7f;
    *(uint32_t*)0x7fff001fec88 = 0xb2477fa7;

    // 0x141c01e43: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xb2;
    *(uint8_t*)0x7fff001fece2 = 0x47;
    *(uint8_t*)0x7fff001fece1 = 0x7f;
    *(uint64_t*)0x7fff001fece0 = v7899;

    // 0x141c01ec0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8042;

    // 0x141c01ed5: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v7933;

    // 0x141c01f05: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x7b;
    *(uint8_t*)0x7fff001fecf6 = 0x2f;
    *(uint8_t*)0x7fff001fecf5 = 0x5a;
    *(uint8_t*)0x7fff001fecf4 = 0xa5;
    *(uint8_t*)0x7fff001fecf3 = 0x26;
    *(uint8_t*)0x7fff001fecf2 = 0xad;
    *(uint8_t*)0x7fff001fecf1 = 0xaa;
    *(uint64_t*)0x7fff001fecf0 = v8018;

    // 0x141c01f19: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0x57;
    *(uint8_t*)0x7fff001fed15 = 0x20;
    *(uint8_t*)0x7fff001fed14 = 0xd9;
    *(uint8_t*)0x7fff001fed13 = 0xf5;
    *(uint8_t*)0x7fff001fed12 = 0x77;
    *(uint8_t*)0x7fff001fed11 = 0xfe;
    *(uint64_t*)0x7fff001fed10 = v8155;

    // 0x141c01f60: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x8d;
    *(uint8_t*)0x7fff001fed1e = 0x60;
    *(uint8_t*)0x7fff001fed1d = 0xc3;
    *(uint8_t*)0x7fff001fed1c = 0xa8;
    *(uint8_t*)0x7fff001fed1b = 0xca;
    *(uint8_t*)0x7fff001fed1a = 0xb1;
    *(uint8_t*)0x7fff001fed19 = 0x86;
    *(uint64_t*)0x7fff001fed18 = v8235;

    // 0x141c01f94: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8297;

    // 0x141c01fd8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8375;

    // 0x141c02101: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t426;
    *(uint8_t*)0x7fff001fed96 = t427;
    *(uint8_t*)0x7fff001fed95 = t428;
    *(uint8_t*)0x7fff001fed94 = t429;
    *(uint8_t*)0x7fff001fed93 = t430;
    *(uint8_t*)0x7fff001fed92 = t431;
    *(uint8_t*)0x7fff001fed91 = t432;
    *(uint64_t*)0x7fff001fed90 = v8742;

    // 0x141c02192: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t433;
    *(uint8_t*)0x7fff001fed9e = t434;
    *(uint8_t*)0x7fff001fed9d = t435;
    *(uint8_t*)0x7fff001fed9c = t436;
    *(uint8_t*)0x7fff001fed9b = t437;
    *(uint8_t*)0x7fff001fed9a = t438;
    *(uint8_t*)0x7fff001fed99 = t439;
    *(uint64_t*)0x7fff001fed98 = v8878;

    // 0x141c021ea: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c021f0: cmp edx, edi
    *(bytes<0>*)<sym> = 0x231018fb;

    // 0x141c02218: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c02222: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c02236: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x7e8d5710;

    // 0x141c0225b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0x46;
    *(uint8_t*)0x7fff001fed7d = 0xab;
    *(uint8_t*)0x7fff001fed7c = 0x88;
    *(uint8_t*)0x7fff001fed7b = 0x23;
    *(uint8_t*)0x7fff001fed7a = 0x10;
    *(uint8_t*)0x7fff001fed79 = 0x18;
    *(uint64_t*)0x7fff001fed78 = v9218;

    // 0x141c022b8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xff;
    *(uint8_t*)0x7fff001feda6 = 0x46;
    *(uint8_t*)0x7fff001feda5 = 0xab;
    *(uint8_t*)0x7fff001feda4 = 0x88;
    *(uint8_t*)0x7fff001feda3 = 0x23;
    *(uint8_t*)0x7fff001feda2 = 0x10;
    *(uint8_t*)0x7fff001feda1 = 0x18;
    *(uint64_t*)0x7fff001feda0 = v9326;

    // 0x141c02321: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9435;

    // 0x141c023c3: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t440;
    *(uint8_t*)0x7fff001fed76 = t441;
    *(uint8_t*)0x7fff001fed75 = t442;
    *(uint8_t*)0x7fff001fed74 = t443;
    *(uint8_t*)0x7fff001fed73 = t444;
    *(uint8_t*)0x7fff001fed72 = t445;
    *(uint8_t*)0x7fff001fed71 = t446;
    *(uint64_t*)0x7fff001fed70 = v9633;

    // 0x141c0241c: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xb5;
    *(uint8_t*)0x7fff001fed66 = 0xc0;
    *(uint8_t*)0x7fff001fed65 = 0xf;
    *(uint8_t*)0x7fff001fed64 = 0x91;
    *(uint8_t*)0x7fff001fed63 = 0x3c;
    *(uint8_t*)0x7fff001fed62 = 0x1b;
    *(uint8_t*)0x7fff001fed61 = 0xb5;
    *(uint64_t*)0x7fff001fed60 = v9736;

    // 0x141c02472: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x5c;
    *(uint8_t*)0x7fff001fed6e = 0xa9;
    *(uint8_t*)0x7fff001fed6d = 0x67;
    *(uint8_t*)0x7fff001fed6c = 0x6f;
    *(uint8_t*)0x7fff001fed6b = 0x4f;
    *(uint8_t*)0x7fff001fed6a = 0xc3;
    *(uint8_t*)0x7fff001fed69 = 0x36;
    *(uint64_t*)0x7fff001fed68 = v9831;

    // 0x141c0259c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb57ba93f7520d203;

    // 0x141c025ad: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10183;

    // 0x141c02727: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10647;

    // 0x141c0280e: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10908;

    // 0x141c02857: mov qword ptr [r12 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0xff;
    *(uint8_t*)0x7fff001ff00e = 0x46;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0x88;
    *(uint8_t*)0x7fff001ff00b = 0x23;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0x18;
    *(uint64_t*)0x7fff001ff008 = v10983;

    // 0x141c02875: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x63e8e5423aad9648;

    // 0x141c028b9: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x49;
    *(uint8_t*)0x7fff001fed86 = 0x53;
    *(uint8_t*)0x7fff001fed85 = 0x68;
    *(uint8_t*)0x7fff001fed84 = 0xd8;
    *(uint8_t*)0x7fff001fed83 = 0xb8;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xb2;
    *(uint64_t*)0x7fff001fed80 = v11099;

    // 0x141c028fa: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11046;

    // 0x141c02901: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v11204;

    // 0x141c02939: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x4e;
    *(uint8_t*)0x7fff001fed8e = 0x94;
    *(uint8_t*)0x7fff001fed8d = 0x98;
    *(uint8_t*)0x7fff001fed8c = 0x9;
    *(uint8_t*)0x7fff001fed8b = 0xb6;
    *(uint8_t*)0x7fff001fed8a = 0xd3;
    *(uint8_t*)0x7fff001fed89 = 0x29;
    *(uint64_t*)0x7fff001fed88 = v11249;

    // 0x141c02b0f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v11861;

    // 0x141c02b46: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t461;
    *(uint8_t*)0x7fff001fee46 = t462;
    *(uint8_t*)0x7fff001fee45 = t463;
    *(uint8_t*)0x7fff001fee44 = t464;
    *(uint8_t*)0x7fff001fee43 = t465;
    *(uint8_t*)0x7fff001fee42 = t466;
    *(uint8_t*)0x7fff001fee41 = t467;
    *(uint64_t*)0x7fff001fee40 = v11908;

    // 0x141c02b49: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t468;
    *(uint8_t*)0x7fff001fee4e = t469;
    *(uint8_t*)0x7fff001fee4d = t470;
    *(uint8_t*)0x7fff001fee4c = t471;
    *(uint8_t*)0x7fff001fee4b = t472;
    *(uint8_t*)0x7fff001fee4a = t473;
    *(uint8_t*)0x7fff001fee49 = t474;
    *(uint64_t*)0x7fff001fee48 = v11567;

    // 0x141c02b4d: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t475;
    *(uint8_t*)0x7fff001fee76 = t476;
    *(uint8_t*)0x7fff001fee75 = t477;
    *(uint8_t*)0x7fff001fee74 = t478;
    *(uint8_t*)0x7fff001fee73 = t479;
    *(uint8_t*)0x7fff001fee72 = t480;
    *(uint8_t*)0x7fff001fee71 = t481;
    *(uint64_t*)0x7fff001fee70 = v11725;

    // 0x141c02b82: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x50;
    *(uint8_t*)0x7fff001fedb6 = 0x5;
    *(uint8_t*)0x7fff001fedb5 = 0x77;
    *(uint8_t*)0x7fff001fedb4 = 0x41;
    *(uint8_t*)0x7fff001fedb3 = 0xc8;
    *(uint8_t*)0x7fff001fedb2 = 0x5e;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v11995;

    // 0x141c02b93: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x65;
    *(uint8_t*)0x7fff001fed56 = 0xd4;
    *(uint8_t*)0x7fff001fed55 = 0x5c;
    *(uint8_t*)0x7fff001fed54 = 0x3f;
    *(uint8_t*)0x7fff001fed53 = 0x8;
    *(uint8_t*)0x7fff001fed52 = 0xbd;
    *(uint8_t*)0x7fff001fed51 = 0x3a;
    *(uint64_t*)0x7fff001fed50 = v12015;

    // 0x141c02c22: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t482;
    *(uint8_t*)0x7fff001fee96 = t483;
    *(uint8_t*)0x7fff001fee95 = t484;
    *(uint8_t*)0x7fff001fee94 = t485;
    *(uint8_t*)0x7fff001fee93 = t486;
    *(uint8_t*)0x7fff001fee92 = t487;
    *(uint8_t*)0x7fff001fee91 = t488;
    *(uint64_t*)0x7fff001fee90 = v12205;

    // 0x141c02c63: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t489;
    *(uint8_t*)0x7fff001feeee = t490;
    *(uint8_t*)0x7fff001feeed = t491;
    *(uint8_t*)0x7fff001feeec = t492;
    *(uint8_t*)0x7fff001feeeb = t493;
    *(uint8_t*)0x7fff001feeea = t494;
    *(uint8_t*)0x7fff001feee9 = t495;
    *(uint64_t*)0x7fff001feee8 = v12286;

    // 0x141c02c74: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v12311;

    // 0x141c02e17: mov qword ptr [rax + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t503;
    *(uint8_t*)0x7fff001fef36 = t504;
    *(uint8_t*)0x7fff001fef35 = t505;
    *(uint8_t*)0x7fff001fef34 = t506;
    *(uint8_t*)0x7fff001fef33 = t507;
    *(uint8_t*)0x7fff001fef32 = t508;
    *(uint8_t*)0x7fff001fef31 = t509;
    *(uint64_t*)0x7fff001fef30 = v12870;

    // 0x141c02f3f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v13302;

    // 0x141c02ff7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdc = t520;
    *(uint8_t*)0x7fff001fefdb = t521;
    *(uint8_t*)0x7fff001fefda = t522;
    *(uint8_t*)0x7fff001fefd9 = t523;
    *(uint64_t*)0x7fff001fefd8 = v13491;

    // 0x14042ad7f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xad;
    *(uint64_t*)0x7fff001fee38 = 0x14042ad84;

    // 0x14042ad8c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xad;
    *(uint64_t*)0x7fff001feff8 = 0x14042ad90;

    // 0xff46ab88231018fb: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t524;
    *(uint8_t*)0xff46ab88231018fb = t524;

    // 0xff46ab88231018fd: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t525;
    *(uint8_t*)0xff46ab88231018fb = t525;

    // 0xff46ab88231018ff: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t526;
    *(uint8_t*)0xff46ab88231018fb = t526;

    // 0xff46ab8823101901: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t527;
    *(uint8_t*)0xff46ab88231018fb = t527;

    // 0xff46ab8823101903: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t528;
    *(uint8_t*)0xff46ab88231018fb = t528;

    // 0xff46ab8823101905: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t529;
    *(uint8_t*)0xff46ab88231018fb = t529;

    // 0xff46ab8823101907: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t530;
    *(uint8_t*)0xff46ab88231018fb = t530;

    // 0xff46ab8823101909: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t531;
    *(uint8_t*)0xff46ab88231018fb = t531;

    // 0xff46ab882310190b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t532;
    *(uint8_t*)0xff46ab88231018fb = t532;

    // 0xff46ab882310190d: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t533;
    *(uint8_t*)0xff46ab88231018fb = t533;

    // 0xff46ab882310190f: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t534;
    *(uint8_t*)0xff46ab88231018fb = t534;

    // 0xff46ab8823101911: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t535;
    *(uint8_t*)0xff46ab88231018fb = t535;

    // 0xff46ab8823101913: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t536;
    *(uint8_t*)0xff46ab88231018fb = t536;

    // 0xff46ab8823101915: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t537;
    *(uint8_t*)0xff46ab88231018fb = t537;

    // 0xff46ab8823101917: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t538;
    *(uint8_t*)0xff46ab88231018fb = t538;

    // 0xff46ab8823101919: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t539;
    *(uint8_t*)0xff46ab88231018fb = t539;

    // 0xff46ab882310191b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t540;
    *(uint8_t*)0xff46ab88231018fb = t540;

    // 0xff46ab882310191d: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t541;
    *(uint8_t*)0xff46ab88231018fb = t541;

    // 0xff46ab882310191f: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t542;
    *(uint8_t*)0xff46ab88231018fb = t542;

    // 0xff46ab8823101921: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t543;
    *(uint8_t*)0xff46ab88231018fb = t543;

    // 0xff46ab8823101923: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t544;
    *(uint8_t*)0xff46ab88231018fb = t544;

    // 0xff46ab8823101925: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t545;
    *(uint8_t*)0xff46ab88231018fb = t545;

    // 0xff46ab8823101927: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t546;
    *(uint8_t*)0xff46ab88231018fb = t546;

    // 0xff46ab8823101929: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t547;
    *(uint8_t*)0xff46ab88231018fb = t547;

    // 0xff46ab882310192b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t548;
    *(uint8_t*)0xff46ab88231018fb = t548;

    // 0xff46ab882310192d: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t549;
    *(uint8_t*)0xff46ab88231018fb = t549;

    // 0xff46ab882310192f: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t550;
    *(uint8_t*)0xff46ab88231018fb = t550;

    // 0xff46ab8823101931: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t551;
    *(uint8_t*)0xff46ab88231018fb = t551;

    // 0xff46ab8823101933: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t552;
    *(uint8_t*)0xff46ab88231018fb = t552;

    // 0xff46ab8823101935: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t553;
    *(uint8_t*)0xff46ab88231018fb = t553;

    // 0xff46ab8823101937: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t554;
    *(uint8_t*)0xff46ab88231018fb = t554;

    // 0xff46ab8823101939: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t555;
    *(uint8_t*)0xff46ab88231018fb = t555;

    // 0xff46ab882310193b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t556;
    *(uint8_t*)0xff46ab88231018fb = t556;

    // 0xff46ab882310193d: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t557;
    *(uint8_t*)0xff46ab88231018fb = t557;

    // 0xff46ab882310193f: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t558;
    *(uint8_t*)0xff46ab88231018fb = t558;

    // 0xff46ab8823101941: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t559;
    *(uint8_t*)0xff46ab88231018fb = t559;

    // 0xff46ab8823101943: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t560;
    *(uint8_t*)0xff46ab88231018fb = t560;

    // 0xff46ab8823101945: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t561;
    *(uint8_t*)0xff46ab88231018fb = t561;

    // 0xff46ab8823101947: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t562;
    *(uint8_t*)0xff46ab88231018fb = t562;

    // 0xff46ab8823101949: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t563;
    *(uint8_t*)0xff46ab88231018fb = t563;

    // 0xff46ab882310194b: add byte ptr [rax], al
    *(uint8_t*)0xff46ab88231018fb = t564;
    *(uint8_t*)0xff46ab88231018fb = t564;
```
