# Devirtualized pseudocode — chain driver_1403d99fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d99fc` |
| seed | `0x9180d7367aa3b40c` |
| insns_emulated | `4000` |
| expected_insns | `8125` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ce39e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2630 |
| raw mem_writes | 4261 |
| stmts after lifting | 6891 |
| constant-only writes before fold | 5117 |
| constant-only writes after fold  | 5117 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 4384 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ce3a0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v2866 - v2805)
    t3 = (v2878 - v2811)
    t4 = (v2901 + v2893)
    t5 = (v2811 + v2876)
    t6 = (v3023 + v3014)
    t7 = (v3039 + v3031)
    t8 = (v3170 - v3163)
    t9 = (v3180 + v3172)
   t10 = zext<?>(v3190)
   t11 = concat(extract<63:8>(v3191), 0x1)
   t12 = (v3163 + v2876)
   t13 = (v3217 + v3213)
   t14 = (v3392 - v3225)
   t15 = (v3394 - v3385)
   t16 = (v3426 + v3434)
   t17 = (v4100 - v3385)
   t18 = (v4102 + v4110)
   t19 = (v4133 + v3413)
   t20 = (v4135 + v3385)
   t21 = (v4120 - v4164)
   t22 = (v4164 + v4143)
   t23 = (v4201 + v2868)
   t24 = (v3394 + v4201)
   t25 = (v4599 - v4609)
   t26 = (v4192 + v3225)
   t27 = (v4621 + v4609)
   t28 = (v4629 + v4637)
   t29 = (v7097 - v7093)
   t30 = (v7093 + v4143)
   t31 = (v7259 ^ v7255)
   t32 = (v7261 * v7255)
   t33 = (v7272 >> 0x3c)
   t34 = (v7300 >> 0x20)
   t35 = zext<?>(v7311)
   t36 = (v7304 >> (zext<64>(extract<7:0>(v7274)) & 0x3f))
   t37 = (v7330 ^ v7328)
   t38 = (v7332 * v7328)
   t39 = (v7343 >> 0x3c)
   t40 = (v7352 >> 0x20)
   t41 = zext<?>(v7363)
   t42 = (v7356 >> (zext<64>(extract<7:0>(v7345)) & 0x3f))
   t43 = (v7314 ^ v7268)
   t44 = (v7373 * v7255)
   t45 = (v7366 ^ v7339)
   t46 = (v7384 * v7328)
   t47 = (v7397 ^ v7395)
   t48 = (v7399 * v7395)
   t49 = (v7410 >> 0x3c)
   t50 = (v7419 >> 0x20)
   t51 = zext<?>(v7430)
   t52 = (v7423 >> (zext<64>(extract<7:0>(v7412)) & 0x3f))
   t53 = (v7433 ^ v7406)
   t54 = (v7440 * v7395)
   t55 = (v7391 ^ v7380)
   t56 = (v7469 + v7451)
   t57 = (v7447 ^ v7380)
   t58 = concat(0x0, ((v7501 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v7505)
   t60 = (v7517 ^ v7515)
   t61 = (v7519 * v7515)
   t62 = (v7530 >> 0x3c)
   t63 = (v7539 >> 0x20)
   t64 = zext<?>(v7550)
   t65 = (v7543 >> (zext<64>(extract<7:0>(v7532)) & 0x3f))
   t66 = (v7553 ^ v7526)
   t67 = (v7560 * v7515)
   t68 = (v7567 ^ v7380)
   t69 = concat(0x0, ((v7593 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v7597)
   t71 = (v7609 ^ v7607)
   t72 = (v7611 * v7607)
   t73 = (v7622 >> 0x3c)
   t74 = (v7631 >> 0x20)
   t75 = zext<?>(v7642)
   t76 = (v7635 >> (zext<64>(extract<7:0>(v7624)) & 0x3f))
   t77 = (v7645 ^ v7618)
   t78 = (v7652 * v7607)
   t79 = (v7659 ^ v7380)
   t80 = zext<?>(v7672)
   t81 = concat(0x0, ((v7695 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v7960)
   t83 = (v7471 * v7961)
   t84 = (v8116 - v7979)
   t85 = (v8126 + v8118)
   t86 = (v8136 + v7979)
   t87 = (v8247 - v8140)
   t88 = (v8272 - v8140)
   t89 = (v8290 + v8282)
   t90 = (v8306 ^ v8302)
   t91 = (v8308 * v8302)
   t92 = (v8319 >> 0x3c)
   t93 = (v8328 >> 0x3a)
   t94 = zext<?>(v8339)
   t95 = (v8332 >> (zext<64>(extract<7:0>(v8321)) & 0x3f))
   t96 = (v8342 ^ v8315)
   t97 = (v8349 * v8302)
   t98 = (v8362 ^ v8360)
   t99 = (v8364 * v8360)
  t100 = (v8375 >> 0x3c)
  t101 = (v8384 >> 0x3a)
  t102 = zext<?>(v8395)
  t103 = (v8388 >> (zext<64>(extract<7:0>(v8377)) & 0x3f))
  t104 = (v8398 ^ v8371)
  t105 = (v8405 * v8360)
  t106 = (v8356 ^ v8412)
  t107 = (v8476 ^ v8469)
  t108 = concat(0x0, ((v8483 == 0) ? 0x1 : 0x0))
  t109 = (v8504 ^ v8502)
  t110 = (v8506 * v8502)
  t111 = (v8517 >> 0x3c)
  t112 = (v8526 >> 0x3a)
  t113 = zext<?>(v8537)
  t114 = (v8530 >> (zext<64>(extract<7:0>(v8519)) & 0x3f))
  t115 = (v8540 ^ v8513)
  t116 = (v8547 * v8502)
  t117 = (v8554 ^ v8412)
  t118 = (v8565 ^ v8558)
  t119 = concat(extract<63:8>(v8558), ((v8572 == 0) ? 0x1 : 0x0))
  t120 = (v8593 ^ v8591)
  t121 = (v8595 * v8591)
  t122 = (v8606 >> 0x3c)
  t123 = (v8615 >> 0x3a)
  t124 = zext<?>(v8628)
  t125 = (v8621 >> (zext<64>(extract<7:0>(v8608)) & 0x3f))
  t126 = (v8631 ^ v8617)
  t127 = (v8649 * v8591)
  t128 = (v8656 ^ v8412)
  t129 = zext<?>(v8667)
  t130 = concat(extract<63:8>(v8668), (((v8572 == 0) ? 0x1 : 0x0) | ((v8483 == 0) ? 0x1 : 0x0)))
  t131 = (v8677 ^ v8660)
  t132 = concat(0x0, ((v8684 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v8668), ((((v8572 == 0) ? 0x1 : 0x0) | ((v8483 == 0) ? 0x1 : 0x0)) | ((v8684 == 0) ? 0x1 : 0x0)))
  t134 = zext<?>(v8727)
  t135 = (v8880 - v8140)
  t136 = (v8882 + v8843)
  t137 = (v8918 + v8910)
  t138 = (v8961 - v8953)
  t139 = (v9423 - v8140)
  t140 = (v9465 + v9457)
  t141 = (v8140 + v9475)
  t142 = (v9509 + v9501)
  t143 = (v9564 | v8025)
  t144 = (v9603 * v9596)
  t145 = (v9609 + v9605)
  t146 = (v9611 * v3096)
  t147 = (v9705 | v8567)
  t148 = (v9707 | v8478)
  t149 = concat(extract<63:8>(v9770), ((v9775 == 1) ? 0x1 : 0x0))
  t150 = concat(extract<63:8>(v9770), (((v9775 == 1) ? 0x1 : 0x0) | 0x1))
  t151 = concat(extract<63:8>(v9770), ((((v9775 == 1) ? 0x1 : 0x0) | 0x1) | 0x1))
  t152 = concat(extract<63:8>(v9770), (((((v9775 == 1) ? 0x1 : 0x0) | 0x1) | 0x1) & 0x1))
  t153 = zext<?>(v9861)
  t154 = (v9864 * v9762)
  t155 = (v9896 + v7451)
  t156 = zext<?>(v9923)
  t157 = zext<?>(v9926)
  t158 = zext<?>(v9934)
  t159 = concat(0x0, ((v8572 == 0) ? 0x1 : 0x0))
  t160 = concat(0x0, (((v8572 == 0) ? 0x1 : 0x0) | ((v8684 == 0) ? 0x1 : 0x0)))
  t161 = concat(0x0, ((((v8572 == 0) ? 0x1 : 0x0) | ((v8684 == 0) ? 0x1 : 0x0)) | ((v8483 == 0) ? 0x1 : 0x0)))
  t162 = zext<?>(v10036)
  t163 = (v10437 + v3225)
  t164 = (v10439 + v2938)
  t165 = zext<?>(v10457)
  t166 = zext<?>(v10466)
  t167 = zext<?>(v10471)
  t168 = zext<?>(v10482)
  t169 = zext<?>(v10497)
  t170 = zext<?>(v10506)
  t171 = zext<?>(v10515)
  t172 = zext<?>(v10518)
  t173 = zext<?>(v10527)
  t174 = zext<?>(v10536)
  t175 = zext<?>(v10569)
  t176 = (v10626 >> 0x20)
  t177 = zext<?>(v10635)
  t178 = zext<?>(v10644)
  t179 = zext<?>(v10649)
  t180 = zext<?>(v10660)
  t181 = zext<?>(v10682)
  t182 = zext<?>(v10691)
  t183 = (v10447 >> 0x20)
  t184 = zext<?>(v10711)
  t185 = zext<?>(v10720)
  t186 = zext<?>(v10729)
  t187 = zext<?>(v10756)
  t188 = (v10963 * v10965)
  t189 = (v10971 * v10965)
  t190 = (v10977 + v10973)
  t191 = (v10973 - v10987)
  t192 = (v10999 + v10991)
  t193 = (v11030 + v11022)
  t194 = (v11052 + v11044)
  t195 = (v11074 + v11066)
  t196 = (v10967 + v3122)
  t197 = (v11088 + v10987)
  t198 = (v11136 + v11128)
  t199 = (v11138 + v9534)
  t200 = (v11305 - v11303)
  t201 = (v11296 + v11307)
  t202 = (v11323 + v11315)
  t203 = concat(v10798, v10799, v10800, v10801, v10613, v10614, v10615, v10616)
  t204 = (v11573 + v11307)
  t205 = (v11588 + v11580)
  t206 = (v11615 + v11307)
  t207 = (v11630 + v11622)
  t208 = (v11676 + v11307)
  t209 = (v11691 + v11683)
  t210 = (v11761 + v11241)
  t211 = (v11845 + v11835)
  t212 = (v11852 - v11831)
  t213 = (v11868 + v11860)
  t214 = (v11241 + v12067)
  t215 = -(v12085)
  t216 = (v12093 + v11179)
  t217 = (v12101 + 0xfffffffffffffea8)
  t218 = (v12111 + v12103)
  t219 = (v12067 + v11835)
  t220 = (v12479 - v12040)
  t221 = (v12487 - v12378)
  t222 = (v12503 + v12495)
  t223 = (v12546 + v12556)
  t224 = (v13673 ^ v13669)
  t225 = (v13675 * v13669)
  t226 = (v13686 >> 0x3c)
  t227 = (v13695 >> 0x26)
  t228 = zext<?>(v13706)
  t229 = (v13699 >> (zext<64>(extract<7:0>(v13688)) & 0x3f))
  t230 = (v13709 ^ v13682)
  t231 = (v13716 * v13669)
  t232 = (v13729 ^ v13727)
  t233 = (v13731 * v13727)
  t234 = (v13742 >> 0x3c)
  t235 = (v13751 >> 0x26)
  t236 = zext<?>(v13762)
  t237 = (v13755 >> (zext<64>(extract<7:0>(v13744)) & 0x3f))
  t238 = (v13765 ^ v13738)
  t239 = (v13772 * v13727)
  t240 = (v13779 ^ v13723)
  t241 = (v13790 ^ v13783)
  t242 = (v13801 ^ v13799)
  t243 = (v13803 * v13799)
  t244 = (v13814 >> 0x3c)
  t245 = (v13823 >> 0x26)
  t246 = zext<?>(v13834)
  t247 = (v13827 >> (zext<64>(extract<7:0>(v13816)) & 0x3f))
  t248 = (v13837 ^ v13810)
  t249 = (v13844 * v13799)
  t250 = (v13851 ^ v13723)
  t251 = (v13862 ^ v13855)
  t252 = (v13864 | v13792)
  t253 = concat(extract<63:8>(v13792), ((v13893 == 1) ? 0x1 : 0x0))
  t254 = concat(extract<63:8>(v13792), (((v13893 == 1) ? 0x1 : 0x0) & v11822))
  t255 = (v13906 ^ v13904)
  t256 = (v13908 * v13904)
  t257 = (v13919 >> 0x3c)
  t258 = (v13928 >> 0x26)
  t259 = zext<?>(v13939)
  t260 = (v13932 >> (zext<64>(extract<7:0>(v13921)) & 0x3f))
  t261 = (v13942 ^ v13915)
  t262 = (v13949 * v13904)
  t263 = (v13956 ^ v13723)
  t264 = concat(0x0, ((v13975 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v13982)
  t266 = zext<?>(v13985)
  t267 = (v14008 ^ v14006)
  t268 = (v14010 * v14006)
  t269 = (v14021 >> 0x3c)
  t270 = (v14030 >> 0x26)
  t271 = zext<?>(v14041)
  t272 = (v14034 >> (zext<64>(extract<7:0>(v14023)) & 0x3f))
  t273 = (v14044 ^ v14017)
  t274 = (v14051 * v14006)
  t275 = (v14058 ^ v13723)
  t276 = (v14088 - v14080)
  t277 = (v14098 + v14090)
  t278 = (v14100 * v13993)
  t279 = (v14125 - v14108)
  t280 = concat(extract<63:8>(v14062), 0x20)
  t281 = zext<?>(v14169)
  t282 = (v14258 - v14108)
  t283 = (v14266 - v14241)
  t284 = (v14282 + v14274)
  t285 = zext<?>(v14320)
  t286 = zext<?>(v14323)
  t287 = zext<?>(v14379)
  t288 = (v14727 - v14108)
  t289 = (v14735 - v14743)
  t290 = (v14761 + v14753)
  t291 = (v13307 + v14775)
  t292 = (v14802 + v14108)
  t293 = (v14810 + v14743)
  t294 = (v14834 + v14826)
  t295 = (v14971 - v14962)
  t296 = (v14981 + v14973)
  t297 = (v15002 | v13986)
  t298 = (v15023 * v14983)
  t299 = (v15036 + v15030)
  t300 = (v15318 - v15325)
  t301 = (v15381 + v15327)
  t302 = (v15383 + v15472)
  t303 = (v15325 + v15487)
  t304 = concat(extract<63:8>(v15759), 0x0)
  t305 = concat(extract<63:8>(v15759), 0x1)
  t306 = (v15863 - v15867)
  t307 = (v15877 + v15869)
  t308 = -(v15899)
  t309 = (v15944 | v15951)
  t310 = (v15985 * v15969)
  t311 = (v15989 + v11744)
  t312 = (v16074 | v16056)
  t313 = (v16076 * v16046)
  t314 = (v16034 + v16083)
  t315 = (v16097 - v16083)
  t316 = (v16046 - v16083)
  t317 = (v16087 + v16121)
  t318 = (v16113 - v16121)
  t319 = (v16168 * v15969)
  t320 = (v16254 & 0xffffffffffffff00)
  t321 = (v16278 | v16256)
  t322 = (v16256 - v16252)
  t323 = (v16287 + v16297)
  t324 = (v16307 * v16280)
  t325 = (v16317 + v16313)
  t326 = (v16309 - v16319)
  t327 = -(v16349)
  t328 = (v16408 - v16406)
  t329 = (v16399 * v16410)
  t330 = (v16410 - v16418)
  t331 = (v16418 + v16406)
  t332 = (v15472 - v16430)
  t333 = (v16430 + v16446)
  t334 = (v16422 - v16446)
  t335 = (v16543 - v16523)
  t336 = (v16533 + v16545)
  t337 = (v16545 + v14199)
  t338 = (v16406 - v16523)
  t339 = (v16591 * v16607)
  t340 = (v16583 + v16609)
  t341 = (v16599 - v16609)
  t342 = (v16629 + v16621)
  t343 = (v16718 * v16607)
  t344 = (v16736 + v16744)
  t345 = (v16789 + v16541)
  t346 = (v16664 + v16541)
  t347 = (v16799 + v16801)
  t348 = (v16781 - v16805)
  t349 = (v16821 + v16813)
  t350 = (v16831 + v16664)
  t351 = (v16833 + v16801)
  t352 = (v16849 + v16841)
  t353 = (v16823 * v16607)
  t354 = (v16851 + v16859)
  t355 = (v16791 + v14062)
  t356 = (v16939 * v16607)
  t357 = (v16929 - v16947)
  t358 = (v16959 + v16951)
  t359 = (v16951 - v16969)
  t360 = (v16983 + v16981)
  t361 = (v17005 + v16997)
  t362 = (v17027 + v16947)
  t363 = (v17035 + v16969)
  t364 = (v17067 + v17059)
  t365 = (v17069 + v14861)
  t366 = extract<63:56>(v2048)
  t367 = extract<55:48>(v2048)
  t368 = extract<47:40>(v2048)
  t369 = extract<39:32>(v2048)
  t370 = extract<31:24>(v2048)
  t371 = extract<23:16>(v2048)
  t372 = extract<15:8>(v2048)
  t373 = extract<63:56>(v2050)
  t374 = extract<55:48>(v2050)
  t375 = extract<47:40>(v2050)
  t376 = extract<39:32>(v2050)
  t377 = extract<31:24>(v2050)
  t378 = extract<23:16>(v2050)
  t379 = extract<15:8>(v2050)
  t380 = extract<63:56>(v2054)
  t381 = extract<55:48>(v2054)
  t382 = extract<47:40>(v2054)
  t383 = extract<39:32>(v2054)
  t384 = extract<31:24>(v2054)
  t385 = extract<23:16>(v2054)
  t386 = extract<15:8>(v2054)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2056)
  t395 = extract<55:48>(v2056)
  t396 = extract<47:40>(v2056)
  t397 = extract<39:32>(v2056)
  t398 = extract<31:24>(v2056)
  t399 = extract<23:16>(v2056)
  t400 = extract<15:8>(v2056)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2053)
  t409 = extract<55:48>(v2053)
  t410 = extract<47:40>(v2053)
  t411 = extract<39:32>(v2053)
  t412 = extract<31:24>(v2053)
  t413 = extract<23:16>(v2053)
  t414 = extract<15:8>(v2053)
  t415 = extract<63:56>(v2055)
  t416 = extract<55:48>(v2055)
  t417 = extract<47:40>(v2055)
  t418 = extract<39:32>(v2055)
  t419 = extract<31:24>(v2055)
  t420 = extract<23:16>(v2055)
  t421 = extract<15:8>(v2055)
  t422 = extract<63:56>(v2057)
  t423 = extract<55:48>(v2057)
  t424 = extract<47:40>(v2057)
  t425 = extract<39:32>(v2057)
  t426 = extract<31:24>(v2057)
  t427 = extract<23:16>(v2057)
  t428 = extract<15:8>(v2057)
  t429 = extract<63:56>(v2403)
  t430 = extract<55:48>(v2403)
  t431 = extract<47:40>(v2403)
  t432 = extract<39:32>(v2403)
  t433 = extract<31:24>(v2403)
  t434 = extract<23:16>(v2403)
  t435 = extract<15:8>(v2403)
  t436 = extract<63:56>(v2059)
  t437 = extract<55:48>(v2059)
  t438 = extract<47:40>(v2059)
  t439 = extract<39:32>(v2059)
  t440 = extract<31:24>(v2059)
  t441 = extract<23:16>(v2059)
  t442 = extract<15:8>(v2059)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<63:56>(v2868)
  t451 = extract<55:48>(v2868)
  t452 = extract<47:40>(v2868)
  t453 = extract<39:32>(v2868)
  t454 = extract<31:24>(v2868)
  t455 = extract<23:16>(v2868)
  t456 = extract<15:8>(v2868)
  t457 = extract<63:56>(v3096)
  t458 = extract<55:48>(v3096)
  t459 = extract<47:40>(v3096)
  t460 = extract<39:32>(v3096)
  t461 = extract<31:24>(v3096)
  t462 = extract<23:16>(v3096)
  t463 = extract<15:8>(v3096)
  t464 = extract<63:56>(v3109)
  t465 = extract<55:48>(v3109)
  t466 = extract<47:40>(v3109)
  t467 = extract<39:32>(v3109)
  t468 = extract<31:24>(v3109)
  t469 = extract<23:16>(v3109)
  t470 = extract<15:8>(v3109)
  t471 = extract<63:56>(v3135)
  t472 = extract<55:48>(v3135)
  t473 = extract<47:40>(v3135)
  t474 = extract<39:32>(v3135)
  t475 = extract<31:24>(v3135)
  t476 = extract<23:16>(v3135)
  t477 = extract<15:8>(v3135)
  t478 = extract<31:0>(v2828)
  t479 = extract<63:56>(v3394)
  t480 = extract<55:48>(v3394)
  t481 = extract<47:40>(v3394)
  t482 = extract<39:32>(v3394)
  t483 = extract<31:24>(v3394)
  t484 = extract<23:16>(v3394)
  t485 = extract<15:8>(v3394)
  t486 = extract<63:56>(v3225)
  t487 = extract<55:48>(v3225)
  t488 = extract<47:40>(v3225)
  t489 = extract<39:32>(v3225)
  t490 = extract<31:24>(v3225)
  t491 = extract<23:16>(v3225)
  t492 = extract<15:8>(v3225)
  t493 = extract<63:56>(v3436)
  t494 = extract<55:48>(v3436)
  t495 = extract<47:40>(v3436)
  t496 = extract<39:32>(v3436)
  t497 = extract<31:24>(v3436)
  t498 = extract<23:16>(v3436)
  t499 = extract<15:8>(v3436)
  t500 = extract<63:56>(v4112)
  t501 = extract<55:48>(v4112)
  t502 = extract<47:40>(v4112)
  t503 = extract<39:32>(v4112)
  t504 = extract<31:24>(v4112)
  t505 = extract<23:16>(v4112)
  t506 = extract<15:8>(v4112)
  t507 = extract<63:56>(v4143)
  t508 = extract<55:48>(v4143)
  t509 = extract<47:40>(v4143)
  t510 = extract<39:32>(v4143)
  t511 = extract<31:24>(v4143)
  t512 = extract<23:16>(v4143)
  t513 = extract<15:8>(v4143)
  t514 = extract<63:56>((v3394 + v4201))
  t515 = extract<55:48>((v3394 + v4201))
  t516 = extract<47:40>((v3394 + v4201))
  t517 = extract<39:32>((v3394 + v4201))
  t518 = extract<31:24>((v3394 + v4201))
  t519 = extract<23:16>((v3394 + v4201))
  t520 = extract<15:8>((v3394 + v4201))
  t521 = extract<63:56>(v4641)
  t522 = extract<55:48>(v4641)
  t523 = extract<47:40>(v4641)
  t524 = extract<39:32>(v4641)
  t525 = extract<31:24>(v4641)
  t526 = extract<23:16>(v4641)
  t527 = extract<15:8>(v4641)
  t528 = extract<63:56>(v7107)
  t529 = extract<55:48>(v7107)
  t530 = extract<47:40>(v7107)
  t531 = extract<39:32>(v7107)
  t532 = extract<31:24>(v7107)
  t533 = extract<23:16>(v7107)
  t534 = extract<15:8>(v7107)
  t535 = extract<63:56>(v7122)
  t536 = extract<55:48>(v7122)
  t537 = extract<47:40>(v7122)
  t538 = extract<39:32>(v7122)
  t539 = extract<31:24>(v7122)
  t540 = extract<23:16>(v7122)
  t541 = extract<15:8>(v7122)
  t542 = extract<31:0>(v7274)
  t543 = extract<31:0>(v7345)
  t544 = extract<31:0>(v7412)
  t545 = extract<63:56>(v7451)
  t546 = extract<55:48>(v7451)
  t547 = extract<47:40>(v7451)
  t548 = extract<39:32>(v7451)
  t549 = extract<31:24>(v7451)
  t550 = extract<23:16>(v7451)
  t551 = extract<15:8>(v7451)
  t552 = (v7479 - v7486)
  t553 = extract<31:0>(v7503)
  t554 = extract<31:0>(v7532)
  t555 = (v7571 - v7578)
  t556 = extract<31:0>(v7595)
  t557 = extract<31:0>(v7624)
  t558 = (v7597 & v7505)
  t559 = (v7663 - v7680)
  t560 = extract<31:0>(v7697)
  t561 = (v7672 & extract<31:0>(v7697))
  t562 = extract<63:56>(v7961)
  t563 = extract<55:48>(v7961)
  t564 = extract<47:40>(v7961)
  t565 = extract<39:32>(v7961)
  t566 = extract<31:24>(v7960)
  t567 = extract<23:16>(v7960)
  t568 = extract<15:8>(v7960)
  t569 = extract<31:0>(v8321)
  t570 = extract<31:0>(v8377)
  t571 = extract<63:56>(v8478)
  t572 = extract<55:48>(v8478)
  t573 = extract<47:40>(v8478)
  t574 = extract<39:32>(v8478)
  t575 = extract<31:24>(v8478)
  t576 = extract<23:16>(v8478)
  t577 = extract<15:8>(v8478)
  t578 = extract<31:0>(v8519)
  t579 = extract<63:56>(v8567)
  t580 = extract<55:48>(v8567)
  t581 = extract<47:40>(v8567)
  t582 = extract<39:32>(v8567)
  t583 = extract<31:24>(v8567)
  t584 = extract<23:16>(v8567)
  t585 = extract<15:8>(v8567)
  t586 = extract<31:0>(v8608)
  t587 = extract<31:0>(v8585)
  t588 = extract<63:56>(v8679)
  t589 = extract<55:48>(v8679)
  t590 = extract<47:40>(v8679)
  t591 = extract<39:32>(v8679)
  t592 = extract<31:24>(v8679)
  t593 = extract<23:16>(v8679)
  t594 = extract<15:8>(v8679)
  t595 = ((v8684 == 0) ? 0x1 : 0x0)
  t596 = ((((v8572 == 0) ? 0x1 : 0x0) | ((v8483 == 0) ? 0x1 : 0x0)) | ((v8684 == 0) ? 0x1 : 0x0))
  t597 = zext<?>(v8726)
  t598 = extract<63:56>(v9534)
  t599 = extract<55:48>(v9534)
  t600 = extract<47:40>(v9534)
  t601 = extract<39:32>(v9534)
  t602 = extract<31:24>(v9534)
  t603 = extract<23:16>(v9534)
  t604 = extract<15:8>(v9534)
  t605 = extract<63:56>(v9542)
  t606 = extract<55:48>(v9542)
  t607 = extract<47:40>(v9542)
  t608 = extract<39:32>(v9542)
  t609 = extract<31:24>(v9542)
  t610 = extract<23:16>(v9542)
  t611 = extract<15:8>(v9542)
  t612 = extract<63:56>(v9619)
  t613 = extract<55:48>(v9619)
  t614 = extract<47:40>(v9619)
  t615 = extract<39:32>(v9619)
  t616 = extract<31:24>(v9619)
  t617 = extract<23:16>(v9619)
  t618 = extract<15:8>(v9619)
  t619 = (((((v9775 == 1) ? 0x1 : 0x0) | 0x1) | 0x1) & 0x1)
  t620 = zext<?>(v9860)
  t621 = extract<63:56>(v9875)
  t622 = extract<55:48>(v9875)
  t623 = extract<47:40>(v9875)
  t624 = extract<39:32>(v9875)
  t625 = extract<31:24>(v9875)
  t626 = extract<23:16>(v9875)
  t627 = extract<15:8>(v9875)
  t628 = extract<63:56>(v9904)
  t629 = extract<55:48>(v9904)
  t630 = extract<47:40>(v9904)
  t631 = extract<39:32>(v9904)
  t632 = extract<31:24>(v9904)
  t633 = extract<23:16>(v9904)
  t634 = extract<15:8>(v9904)
  t635 = (v9923 & extract<31:0>(v7697))
  t636 = (v9926 & extract<31:0>(v7595))
  t637 = extract<31:24>(v9934)
  t638 = extract<23:16>(v9934)
  t639 = extract<15:8>(v9934)
  t640 = ((((v8572 == 0) ? 0x1 : 0x0) | ((v8684 == 0) ? 0x1 : 0x0)) | ((v8483 == 0) ? 0x1 : 0x0))
  t641 = zext<?>(v10035)
  t642 = (extract<31:0>(v10455) - 0x2649429b)
  t643 = (v10457 * v9934)
  t644 = (v10466 + 0x2649429b)
  t645 = (0xc96fd46d - v10471)
  t646 = (0x2e52d99 - v10471)
  t647 = (v10497 - v10482)
  t648 = extract<31:0>(v10447)
  t649 = (v10515 - v10471)
  t650 = (v10471 + v10482)
  t651 = (v10518 - v10482)
  t652 = (0x72b55087 - v10527)
  t653 = extract<31:24>(v10527)
  t654 = extract<23:16>(v10527)
  t655 = extract<15:8>(v10527)
  t656 = (extract<31:0>(v10628) - 0xe4bd7c64)
  t657 = (v10635 * v9934)
  t658 = (v10644 + 0xe4bd7c64)
  t659 = (0x33d6838f - v10649)
  t660 = (0x2eea57a6 - v10649)
  t661 = (v10682 - v10660)
  t662 = (extract<31:0>(v10704) - v10649)
  t663 = (v10649 + v10660)
  t664 = (v10711 - v10660)
  t665 = (0x921c9937 - v10720)
  t666 = extract<31:24>(v10720)
  t667 = extract<23:16>(v10720)
  t668 = extract<15:8>(v10720)
  t669 = extract<7:0>(v10720)
  t670 = extract<63:56>(v11162)
  t671 = extract<55:48>(v11162)
  t672 = extract<47:40>(v11162)
  t673 = extract<39:32>(v11162)
  t674 = extract<31:24>(v11162)
  t675 = extract<23:16>(v11162)
  t676 = extract<15:8>(v11162)
  t677 = extract<63:56>(v11189)
  t678 = extract<55:48>(v11189)
  t679 = extract<47:40>(v11189)
  t680 = extract<39:32>(v11189)
  t681 = extract<31:24>(v11189)
  t682 = extract<23:16>(v11189)
  t683 = extract<15:8>(v11189)
  t684 = extract<63:56>(v11202)
  t685 = extract<55:48>(v11202)
  t686 = extract<47:40>(v11202)
  t687 = extract<39:32>(v11202)
  t688 = extract<31:24>(v11202)
  t689 = extract<23:16>(v11202)
  t690 = extract<15:8>(v11202)
  t691 = extract<63:56>(v11215)
  t692 = extract<55:48>(v11215)
  t693 = extract<47:40>(v11215)
  t694 = extract<39:32>(v11215)
  t695 = extract<31:24>(v11215)
  t696 = extract<23:16>(v11215)
  t697 = extract<15:8>(v11215)
  t698 = extract<63:56>(v11228)
  t699 = extract<55:48>(v11228)
  t700 = extract<47:40>(v11228)
  t701 = extract<39:32>(v11228)
  t702 = extract<31:24>(v11228)
  t703 = extract<23:16>(v11228)
  t704 = extract<15:8>(v11228)
  t705 = extract<63:56>(v11365)
  t706 = extract<55:48>(v11365)
  t707 = extract<47:40>(v11365)
  t708 = extract<39:32>(v11365)
  t709 = extract<31:24>(v11365)
  t710 = extract<23:16>(v11365)
  t711 = extract<15:8>(v11365)
  t712 = extract<63:56>(v11378)
  t713 = extract<55:48>(v11378)
  t714 = extract<47:40>(v11378)
  t715 = extract<39:32>(v11378)
  t716 = extract<31:24>(v11378)
  t717 = extract<23:16>(v11378)
  t718 = extract<15:8>(v11378)
  t719 = extract<63:56>(v11391)
  t720 = extract<55:48>(v11391)
  t721 = extract<47:40>(v11391)
  t722 = extract<39:32>(v11391)
  t723 = extract<31:24>(v11391)
  t724 = extract<23:16>(v11391)
  t725 = extract<15:8>(v11391)
  t726 = extract<31:0>(v13688)
  t727 = extract<31:0>(v13744)
  t728 = extract<31:0>(v13816)
  t729 = extract<31:0>(v13921)
  t730 = (v13960 - v13967)
  t731 = (((v13893 == 1) ? 0x1 : 0x0) & v11822)
  t732 = zext<?>(v13981)
  t733 = (extract<31:0>(v13979) & v13982)
  t734 = extract<63:56>(v13986)
  t735 = extract<55:48>(v13986)
  t736 = extract<47:40>(v13986)
  t737 = extract<39:32>(v13986)
  t738 = extract<31:24>(v13985)
  t739 = extract<23:16>(v13985)
  t740 = extract<15:8>(v13985)
  t741 = extract<31:0>(v14023)
  t742 = extract<63:56>(v14062)
  t743 = extract<55:48>(v14062)
  t744 = extract<47:40>(v14062)
  t745 = extract<39:32>(v14062)
  t746 = extract<31:24>(v14062)
  t747 = extract<23:16>(v14062)
  t748 = extract<15:8>(v14062)
  t749 = extract<31:0>(v14167)
  t750 = extract<63:56>(v14241)
  t751 = extract<55:48>(v14241)
  t752 = extract<47:40>(v14241)
  t753 = extract<39:32>(v14241)
  t754 = extract<31:24>(v14241)
  t755 = extract<23:16>(v14241)
  t756 = extract<15:8>(v14241)
  t757 = extract<63:56>(v14775)
  t758 = extract<55:48>(v14775)
  t759 = extract<47:40>(v14775)
  t760 = extract<39:32>(v14775)
  t761 = extract<31:24>(v14775)
  t762 = extract<23:16>(v14775)
  t763 = extract<15:8>(v14775)
  t764 = extract<63:56>(v14861)
  t765 = extract<55:48>(v14861)
  t766 = extract<47:40>(v14861)
  t767 = extract<39:32>(v14861)
  t768 = extract<31:24>(v14861)
  t769 = extract<23:16>(v14861)
  t770 = extract<15:8>(v14861)
  t771 = extract<63:56>(v15044)
  t772 = extract<55:48>(v15044)
  t773 = extract<47:40>(v15044)
  t774 = extract<39:32>(v15044)
  t775 = extract<31:24>(v15044)
  t776 = extract<23:16>(v15044)
  t777 = extract<15:8>(v15044)
  t778 = extract<63:56>(v15491)
  t779 = extract<55:48>(v15491)
  t780 = extract<47:40>(v15491)
  t781 = extract<39:32>(v15491)
  t782 = extract<31:24>(v15491)
  t783 = extract<23:16>(v15491)
  t784 = extract<15:8>(v15491)
  t785 = extract<63:56>(v15733)
  t786 = extract<55:48>(v15733)
  t787 = extract<47:40>(v15733)
  t788 = extract<39:32>(v15733)
  t789 = extract<31:24>(v15733)
  t790 = extract<23:16>(v15733)
  t791 = extract<15:8>(v15733)
  t792 = extract<63:56>(v15759)
  t793 = extract<55:48>(v15759)
  t794 = extract<47:40>(v15759)
  t795 = extract<39:32>(v15759)
  t796 = extract<31:24>(v15759)
  t797 = extract<23:16>(v15759)
  t798 = extract<15:8>(v15759)
  t799 = extract<63:56>(v15921)
  t800 = extract<55:48>(v15921)
  t801 = extract<47:40>(v15921)
  t802 = extract<39:32>(v15921)
  t803 = extract<31:24>(v15921)
  t804 = extract<23:16>(v15921)
  t805 = extract<15:8>(v15921)
  t806 = extract<63:56>(v15993)
  t807 = extract<55:48>(v15993)
  t808 = extract<47:40>(v15993)
  t809 = extract<39:32>(v15993)
  t810 = extract<31:24>(v15993)
  t811 = extract<23:16>(v15993)
  t812 = extract<15:8>(v15993)
  t813 = extract<63:56>(v16056)
  t814 = extract<55:48>(v16056)
  t815 = extract<47:40>(v16056)
  t816 = extract<39:32>(v16056)
  t817 = extract<63:56>(v16147)
  t818 = extract<55:48>(v16147)
  t819 = extract<47:40>(v16147)
  t820 = extract<39:32>(v16147)
  t821 = extract<31:24>(v16147)
  t822 = extract<23:16>(v16147)
  t823 = extract<15:8>(v16147)
  t824 = extract<63:56>(v16180)
  t825 = extract<55:48>(v16180)
  t826 = extract<47:40>(v16180)
  t827 = extract<39:32>(v16180)
  t828 = extract<31:24>(v16180)
  t829 = extract<23:16>(v16180)
  t830 = extract<15:8>(v16180)
  t831 = extract<63:56>(v16369)
  t832 = extract<55:48>(v16369)
  t833 = extract<47:40>(v16369)
  t834 = extract<39:32>(v16369)
  t835 = extract<31:24>(v16369)
  t836 = extract<23:16>(v16369)
  t837 = extract<15:8>(v16369)
  t838 = extract<63:56>(v16470)
  t839 = extract<55:48>(v16470)
  t840 = extract<47:40>(v16470)
  t841 = extract<39:32>(v16470)
  t842 = extract<31:24>(v16470)
  t843 = extract<23:16>(v16470)
  t844 = extract<15:8>(v16470)
  t845 = extract<63:56>(v16645)
  t846 = extract<55:48>(v16645)
  t847 = extract<47:40>(v16645)
  t848 = extract<39:32>(v16645)
  t849 = extract<31:24>(v16645)
  t850 = extract<23:16>(v16645)
  t851 = extract<15:8>(v16645)
  t852 = extract<63:56>(v16748)
  t853 = extract<55:48>(v16748)
  t854 = extract<47:40>(v16748)
  t855 = extract<39:32>(v16748)
  t856 = extract<31:24>(v16748)
  t857 = extract<23:16>(v16748)
  t858 = extract<15:8>(v16748)
  t859 = extract<63:56>(v16863)
  t860 = extract<55:48>(v16863)
  t861 = extract<47:40>(v16863)
  t862 = extract<39:32>(v16863)
  t863 = extract<31:24>(v16863)
  t864 = extract<23:16>(v16863)
  t865 = extract<15:8>(v16863)
  t866 = extract<63:56>(v16882)
  t867 = extract<55:48>(v16882)
  t868 = extract<47:40>(v16882)
  t869 = extract<39:32>(v16882)
  t870 = extract<31:24>(v16882)
  t871 = extract<23:16>(v16882)
  t872 = extract<15:8>(v16882)
  t873 = extract<63:56>(v17133)
  t874 = extract<55:48>(v17133)
  t875 = extract<47:40>(v17133)
  t876 = extract<39:32>(v17133)
  t877 = extract<31:24>(v17133)
  t878 = extract<23:16>(v17133)
  t879 = extract<15:8>(v17133)
  t880 = extract<63:56>(v17165)
  t881 = extract<55:48>(v17165)
  t882 = extract<47:40>(v17165)
  t883 = extract<39:32>(v17165)
  t884 = extract<31:24>(v17165)
  t885 = extract<23:16>(v17165)
  t886 = extract<15:8>(v17165)
  t887 = extract<63:56>(v17163)
  t888 = extract<55:48>(v17163)
  t889 = extract<47:40>(v17163)
  t890 = extract<39:32>(v17163)
  t891 = extract<31:24>(v17163)
  t892 = extract<23:16>(v17163)
  t893 = extract<15:8>(v17163)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141efec2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142031ce6: mov rbp, rsp
    rbp = v2770;

    // 0x142031cf0: mov r8, r12
    r8 = v2673;

    // 0x142031cfa: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142031d02: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142031d24: setb bl
    rbx = t1;

    // 0x142031d3d: mov rsi, rdi
    rsi = v2851;

    // 0x142031d4e: sub r9, rdx
    r9 = t2;

    // 0x142031d51: mov rdi, rdx
    rdi = v2805;

    // 0x142031d54: mov rcx, r9
    rcx = v2868;

    // 0x142031d57: mov r14, r9
    r14 = v2868;

    // 0x142031d5e: sub rcx, rax
    rcx = t3;

    // 0x142031d6b: add rdx, rcx
    rdx = t4;

    // 0x142031d85: mov r9, rsi
    r9 = v2932;

    // 0x142031d9f: sub rcx, rdx
    rcx = v2956;

    // 0x142031daf: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x142031dbb: add rax, rdi
    rax = t5;

    // 0x142031dbe: add rax, rdx
    rax = v2988;

    // 0x142031dc1: add rax, rsi
    rax = v2996;

    // 0x142031dd1: mov rdx, rdi
    rdx = v2876;

    // 0x142031dd4: sub rdx, r12
    rdx = v3021;

    // 0x142031dd7: add rdx, rcx
    rdx = t6;

    // 0x142031de4: add rcx, rdx
    rcx = t7;

    // 0x142031de7: mov rdx, qword ptr [r8]
    rdx = v2710;

    // 0x142031dfc: add rcx, r12
    rcx = v2982;

    // 0x142031e03: mov rdx, qword ptr [r8 + 8]
    rdx = v2048;

    // 0x142031e0e: mov rdx, qword ptr [r8 + 0x50]
    rdx = v2054;

    // 0x142031e19: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x142031e27: mov rdx, qword ptr [r8 + 0x170]
    rdx = v2049;

    // 0x142031e50: mov rcx, r14
    rcx = v2880;

    // 0x142031e53: sub rcx, rax
    rcx = t8;

    // 0x142031e60: add rdx, rcx
    rdx = t9;

    // 0x142031e63: mov ecx, ebx
    rcx = t10;

    // 0x142031e65: or cl, r9b
    rcx = t11;

    // 0x142031e6f: imul rdx, rcx
    rdx = v3182;

    // 0x142031e73: add rax, rdi
    rax = t12;

    // 0x142031e76: mov r10, rdi
    r10 = v2876;

    // 0x142031e79: add rax, rdx
    rax = t13;

    // 0x142031e94: mov rsi, rcx
    rsi = v3237;

    // 0x142031e97: mov r9, rcx
    r9 = v3237;

    // 0x142031e9a: xor rsi, rax
    rsi = v3239;

    // 0x142031ea1: mov rdx, rsi
    rdx = v3252;

    // 0x142031eb7: mov rdi, rsi
    rdi = v3252;

    // 0x142031ec5: xor rdi, rsi
    rdi = v3252;

    // 0x142031ecc: mov rbx, rdi
    rbx = v3320;

    // 0x142031ed9: mov rsi, r9
    rsi = v3243;

    // 0x142031edc: mov r15, r9
    r15 = v3243;

    // 0x142031edf: xor rsi, rax
    rsi = v3326;

    // 0x142031ee6: mov rdx, rsi
    rdx = v3339;

    // 0x142031eed: mov rdi, rsi
    rdi = v3339;

    // 0x142031efb: xor rdi, rsi
    rdi = v3339;

    // 0x142031f16: sub rax, r10
    rax = t14;

    // 0x142031f1d: mov r9, r10
    r9 = v3225;

    // 0x142031f27: sub rax, rsi
    rax = t15;

    // 0x142031f34: add rax, rcx
    rax = t16;

    // 0x142031f3b: mov r14, rbx
    r14 = v3324;

    // 0x142031f69: mov rax, r15
    rax = v3330;

    // 0x142031f70: mov r10, r15
    r10 = v3330;

    // 0x142031f73: xor r10, rdi
    r10 = v3496;

    // 0x142031f7a: mov rdx, r10
    rdx = v3520;

    // 0x142031f81: mov r11, r10
    r11 = v3520;

    // 0x142031f8f: xor r11, r10
    r11 = v3520;

    // 0x142031fc6: mov r10, rax
    r10 = v3498;

    // 0x142031fc9: xor r10, rdi
    r10 = v3614;

    // 0x142031fd0: mov rdx, r10
    rdx = v3625;

    // 0x142031fd7: mov r11, r10
    r11 = v3625;

    // 0x142031fe5: xor r11, r10
    r11 = v3625;

    // 0x142032022: mov r11, rax
    r11 = v3717;

    // 0x142032025: xor r11, rdi
    r11 = v3719;

    // 0x14203202c: mov rdx, r11
    rdx = v3730;

    // 0x142032033: mov rbx, r11
    rbx = v3730;

    // 0x142032041: xor rbx, r11
    rbx = v3730;

    // 0x142032044: mov r12, rbx
    r12 = v3763;

    // 0x142032051: mov rbx, rax
    rbx = v3717;

    // 0x142032054: xor rbx, r11
    rbx = v3772;

    // 0x14203205b: mov rdx, rbx
    rdx = v3783;

    // 0x142032062: mov r14, rbx
    r14 = v3783;

    // 0x142032074: xor r14, rbx
    r14 = v3783;

    // 0x1420320aa: mov rbx, rax
    rbx = v3717;

    // 0x1420320ad: xor rbx, r11
    rbx = v3870;

    // 0x1420320b4: mov rdx, rbx
    rdx = v3892;

    // 0x1420320bb: mov r14, rbx
    r14 = v3892;

    // 0x1420320c9: xor r14, rbx
    r14 = v3892;

    // 0x1420320fc: xor rax, rbx
    rax = v3979;

    // 0x142032103: mov rdx, rax
    rdx = v3988;

    // 0x14203210a: mov r15, rax
    r15 = v3988;

    // 0x142032118: xor r15, rax
    r15 = v3988;

    // 0x14203214f: or r13, r10
    r13 = v4091;

    // 0x142032152: mov rax, qword ptr [rbp - 0x10]
    rax = v2868;

    // 0x142032156: sub rax, rsi
    rax = t17;

    // 0x142032163: add rax, rcx
    rax = t18;

    // 0x142032166: mov rcx, rax
    rcx = v4112;

    // 0x142032177: add rdx, r9
    rdx = t19;

    // 0x14203217a: add rdx, rsi
    rdx = t20;

    // 0x142032181: mov rax, r13
    rax = v4093;

    // 0x142032184: imul rax, qword ptr [rbp - 0x70]
    rax = v3436;

    // 0x142032189: sub rcx, rax
    rcx = t21;

    // 0x14203218c: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4168;

    // 0x142032191: add rax, rdx
    rax = t22;

    // 0x1420321c0: add rcx, rdx
    rcx = v4226;

    // 0x1420321e3: mov r10, rdx
    r10 = v4188;

    // 0x1420321e6: mov r14, rdx
    r14 = v4188;

    // 0x1420321e9: xor r10, rsi
    r10 = v4262;

    // 0x1420321f0: mov rdx, r10
    rdx = v4275;

    // 0x1420321f7: mov r11, r10
    r11 = v4275;

    // 0x142032208: xor r11, r10
    r11 = v4275;

    // 0x142032219: mov rbx, r14
    rbx = v4266;

    // 0x14203221c: xor rbx, r10
    rbx = v4321;

    // 0x142032223: mov rdx, rbx
    rdx = v4332;

    // 0x14203222a: mov rsi, rbx
    rsi = v4332;

    // 0x142032238: xor rsi, rbx
    rsi = v4332;

    // 0x142032259: mov r8, r14
    r8 = v4266;

    // 0x142032263: mov rbx, r14
    rbx = v4266;

    // 0x142032266: xor rbx, r11
    rbx = v4392;

    // 0x14203226d: mov rdx, rbx
    rdx = v4416;

    // 0x142032274: mov r14, rbx
    r14 = v4416;

    // 0x142032286: xor r14, rbx
    r14 = v4416;

    // 0x1420322a7: mov r14, r8
    r14 = v4394;

    // 0x1420322aa: xor r14, rbx
    r14 = v4480;

    // 0x1420322b1: mov rdx, r14
    rdx = v4491;

    // 0x1420322b8: mov r15, r14
    r15 = v4491;

    // 0x1420322c9: xor r15, r14
    r15 = v4491;

    // 0x1420322ea: or rdi, r13
    rdi = v4093;

    // 0x1420322f1: add rax, qword ptr [rbp - 0x10]
    rax = t23;

    // 0x1420322f5: mov rcx, qword ptr [rbp - 0x18]
    rcx = t24;

    // 0x1420322f9: imul rcx, rdi
    rcx = v4607;

    // 0x1420322fd: sub rax, rcx
    rax = t25;

    // 0x142032300: add r9, qword ptr [rbp - 0x130]
    r9 = t26;

    // 0x142032307: add r9, rcx
    r9 = t27;

    // 0x14203230a: imul rax, qword ptr [rbp - 0x20]
    rax = v4613;

    // 0x14203230f: add r9, rax
    r9 = t28;

    // 0x14203242d: add r9, rdx
    r9 = v5065;

    // 0x142032577: mov r12, r15
    r12 = v5276;

    // 0x142032600: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5308;

    // 0x14203260c: mov r15, rax
    r15 = v5818;

    // 0x14203268d: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5348;

    // 0x1420328de: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4641;

    // 0x1420328e8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3330;

    // 0x1420328ec: mov rcx, rdi
    rcx = v6973;

    // 0x1420328fc: mov r9, qword ptr [rbp - 0x110]
    r9 = v4266;

    // 0x142032918: or rdi, rsi
    rdi = v6990;

    // 0x142032922: sub r8, rdi
    r8 = v7034;

    // 0x142032925: mov r10, qword ptr [rbp - 0x50]
    r10 = v4581;

    // 0x142032929: imul r8, r10
    r8 = v7036;

    // 0x142032934: sub rcx, rdi
    rcx = v7050;

    // 0x142032937: lea rsi, [r8 + rdi]
    rsi = v7046;

    // 0x14203293e: mov r8, qword ptr [rbp - 0x20]
    r8 = v3200;

    // 0x142032942: imul rcx, r8
    rcx = v7062;

    // 0x142032946: mov rdi, rcx
    rdi = v7072;

    // 0x142032956: mov rcx, r10
    rcx = v7044;

    // 0x142032959: imul rcx, qword ptr [rbp - 0x70]
    rcx = v3436;

    // 0x14203295e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4112;

    // 0x142032962: sub rdx, rcx
    rdx = t29;

    // 0x142032965: imul rdx, r8
    rdx = v7099;

    // 0x14203296d: add rcx, qword ptr [rbp - 0x48]
    rcx = t30;

    // 0x1420329c1: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3109;

    // 0x1420329c8: mov r8, r15
    r8 = v7257;

    // 0x1420329cb: xor r8, rax
    r8 = t31;

    // 0x1420329ce: imul r8, rax
    r8 = t32;

    // 0x1420329d2: mov rsi, r8
    rsi = v7268;

    // 0x1420329d5: shr rsi, 0x3c
    rsi = t33;

    // 0x1420329d9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x1420329e5: mov rdi, r8
    rdi = v7268;

    // 0x1420329ea: shr rdi, cl
    rdi = t34;

    // 0x1420329ed: mov ecx, esi
    rcx = t35;

    // 0x1420329ef: shr rdi, cl
    rdi = t36;

    // 0x1420329ff: mov r10, r15
    r10 = v7257;

    // 0x142032a02: xor r10, r9
    r10 = t37;

    // 0x142032a05: imul r10, r9
    r10 = t38;

    // 0x142032a09: mov rsi, r10
    rsi = v7339;

    // 0x142032a0c: shr rsi, 0x3c
    rsi = t39;

    // 0x142032a10: mov r11, r10
    r11 = v7339;

    // 0x142032a15: shr r11, cl
    r11 = t40;

    // 0x142032a18: mov ecx, esi
    rcx = t41;

    // 0x142032a1a: shr r11, cl
    r11 = t42;

    // 0x142032a1d: xor rdi, r8
    rdi = t43;

    // 0x142032a20: imul rdi, rax
    rdi = t44;

    // 0x142032a24: xor r11, r10
    r11 = t45;

    // 0x142032a27: imul r11, r9
    r11 = t46;

    // 0x142032a35: mov r8, r15
    r8 = v7257;

    // 0x142032a38: xor r8, rax
    r8 = t47;

    // 0x142032a3b: imul r8, rax
    r8 = t48;

    // 0x142032a3f: mov rsi, r8
    rsi = v7406;

    // 0x142032a42: shr rsi, 0x3c
    rsi = t49;

    // 0x142032a46: mov r9, r8
    r9 = v7406;

    // 0x142032a4b: shr r9, cl
    r9 = t50;

    // 0x142032a4e: mov ecx, esi
    rcx = t51;

    // 0x142032a50: shr r9, cl
    r9 = t52;

    // 0x142032a53: xor r9, r8
    r9 = t53;

    // 0x142032a56: imul r9, rax
    r9 = t54;

    // 0x142032a5a: xor r11, rdi
    r11 = t55;

    // 0x142032a6e: add rax, r11
    rax = t56;

    // 0x142032a71: xor r9, rdi
    r9 = t57;

    // 0x142032a83: sete sil
    rsi = t58;

    // 0x142032a87: mov r11d, esi
    r11 = t59;

    // 0x142032a97: mov r9, r15
    r9 = v7257;

    // 0x142032a9a: xor r9, r8
    r9 = t60;

    // 0x142032a9d: imul r9, r8
    r9 = t61;

    // 0x142032aa1: mov rsi, r9
    rsi = v7526;

    // 0x142032aa4: shr rsi, 0x3c
    rsi = t62;

    // 0x142032aa8: mov r10, r9
    r10 = v7526;

    // 0x142032aad: shr r10, cl
    r10 = t63;

    // 0x142032ab0: mov ecx, esi
    rcx = t64;

    // 0x142032ab2: shr r10, cl
    r10 = t65;

    // 0x142032ab5: xor r10, r9
    r10 = t66;

    // 0x142032ab8: imul r10, r8
    r10 = t67;

    // 0x142032abc: xor r10, rdi
    r10 = t68;

    // 0x142032ace: sete sil
    rsi = t69;

    // 0x142032ad2: mov r14d, esi
    r14 = t70;

    // 0x142032ae2: mov r9, r15
    r9 = v7257;

    // 0x142032ae5: xor r9, r8
    r9 = t71;

    // 0x142032ae8: imul r9, r8
    r9 = t72;

    // 0x142032aec: mov rsi, r9
    rsi = v7618;

    // 0x142032aef: shr rsi, 0x3c
    rsi = t73;

    // 0x142032af3: mov r10, r9
    r10 = v7618;

    // 0x142032af8: shr r10, cl
    r10 = t74;

    // 0x142032afb: mov ecx, esi
    rcx = t75;

    // 0x142032afd: shr r10, cl
    r10 = t76;

    // 0x142032b00: xor r10, r9
    r10 = t77;

    // 0x142032b03: imul r10, r8
    r10 = t78;

    // 0x142032b07: xor r10, rdi
    r10 = t79;

    // 0x142032b0a: mov r12d, r14d
    r12 = t70;

    // 0x142032b0d: and r12d, r11d
    r12 = t80;

    // 0x142032b1f: sete bl
    rbx = t81;

    // 0x142032b32: mov r15, qword ptr [rbp - 0x60]
    r15 = v2982;

    // 0x142032b36: mov r8, r15
    r8 = v7708;

    // 0x142032b39: xor r8, rdi
    r8 = v7706;

    // 0x142032b40: mov rsi, r8
    rsi = v7719;

    // 0x142032b47: mov r9, r8
    r9 = v7719;

    // 0x142032b65: mov r10, r15
    r10 = v7708;

    // 0x142032b68: xor r10, r8
    r10 = v7763;

    // 0x142032b6f: mov rsi, r10
    rsi = v7774;

    // 0x142032b76: mov rdi, r10
    rdi = v7774;

    // 0x142032ba4: mov r10, r15
    r10 = v7708;

    // 0x142032ba7: xor r10, r9
    r10 = v7834;

    // 0x142032bae: mov rsi, r10
    rsi = v7845;

    // 0x142032bb5: mov r11, r10
    r11 = v7845;

    // 0x142032be3: mov r11, r15
    r11 = v7708;

    // 0x142032be6: xor r11, r10
    r11 = v7905;

    // 0x142032bed: mov rsi, r11
    rsi = v7916;

    // 0x142032bf4: mov r14, r11
    r14 = v7916;

    // 0x142032c08: and r12d, ebx
    r12 = t82;

    // 0x142032c0f: imul rax, r12
    rax = t83;

    // 0x142032c2b: or r9, r8
    r9 = v7827;

    // 0x142032c33: mov r10, rsi
    r10 = v8025;

    // 0x142032c44: xor r15, r8
    r15 = v8045;

    // 0x142032c4b: mov rsi, r15
    rsi = v8054;

    // 0x142032c52: mov r11, r15
    r11 = v8054;

    // 0x142032c70: mov rcx, r11
    rcx = v8098;

    // 0x142032c73: sub rcx, rax
    rcx = t84;

    // 0x142032c80: add r12, rcx
    r12 = t85;

    // 0x142032c83: imul r12, r10
    r12 = v8128;

    // 0x142032c87: add r12, rax
    r12 = t86;

    // 0x142032c94: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3717;

    // 0x142032c9b: xor rcx, rax
    rcx = v8148;

    // 0x142032ca2: mov rdx, rcx
    rdx = v8159;

    // 0x142032ca9: mov r9, rcx
    r9 = v8159;

    // 0x142032cac: mov rsi, rcx
    rsi = v8159;

    // 0x142032cbe: xor r9, rsi
    r9 = v8174;

    // 0x142032cd3: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x142032cd7: mov r8, qword ptr [rbp - 0x120]
    r8 = v2851;

    // 0x142032cef: sub rcx, r12
    rcx = t87;

    // 0x142032cfa: mov rax, r9
    rax = v8207;

    // 0x142032cfd: sub rax, r12
    rax = t88;

    // 0x142032d00: sub rax, rcx
    rax = v8274;

    // 0x142032d0d: add rcx, rax
    rcx = t89;

    // 0x142032d10: mov r11, rcx
    r11 = v8292;

    // 0x142032d1d: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3109;

    // 0x142032d24: mov rsi, r9
    rsi = v8304;

    // 0x142032d27: xor rsi, rax
    rsi = t90;

    // 0x142032d2a: imul rsi, rax
    rsi = t91;

    // 0x142032d2e: mov rdx, rsi
    rdx = v8315;

    // 0x142032d31: shr rdx, 0x3c
    rdx = t92;

    // 0x142032d35: mov r10, rsi
    r10 = v8315;

    // 0x142032d3b: shr r10, cl
    r10 = t93;

    // 0x142032d3e: mov ecx, edx
    rcx = t94;

    // 0x142032d40: shr r10, cl
    r10 = t95;

    // 0x142032d43: xor r10, rsi
    r10 = t96;

    // 0x142032d46: imul r10, rax
    r10 = t97;

    // 0x142032d54: mov rsi, r9
    rsi = v8304;

    // 0x142032d57: xor rsi, rax
    rsi = t98;

    // 0x142032d5a: imul rsi, rax
    rsi = t99;

    // 0x142032d5e: mov rdx, rsi
    rdx = v8371;

    // 0x142032d61: shr rdx, 0x3c
    rdx = t100;

    // 0x142032d65: mov rdi, rsi
    rdi = v8371;

    // 0x142032d6b: shr rdi, cl
    rdi = t101;

    // 0x142032d6e: mov ecx, edx
    rcx = t102;

    // 0x142032d70: shr rdi, cl
    rdi = t103;

    // 0x142032d73: xor rdi, rsi
    rdi = t104;

    // 0x142032d76: imul rdi, rax
    rdi = t105;

    // 0x142032da5: xor r10, rdi
    r10 = t106;

    // 0x142032db2: xor rcx, r10
    rcx = t107;

    // 0x142032dbc: setne bl
    rbx = t108;

    // 0x142032dcf: mov r11, r9
    r11 = v8304;

    // 0x142032dd2: xor r11, r10
    r11 = t109;

    // 0x142032dd5: imul r11, r10
    r11 = t110;

    // 0x142032dd9: mov rdx, r11
    rdx = v8513;

    // 0x142032ddc: shr rdx, 0x3c
    rdx = t111;

    // 0x142032de0: mov r14, r11
    r14 = v8513;

    // 0x142032de6: shr r14, cl
    r14 = t112;

    // 0x142032de9: mov ecx, edx
    rcx = t113;

    // 0x142032deb: shr r14, cl
    r14 = t114;

    // 0x142032dee: xor r14, r11
    r14 = t115;

    // 0x142032df1: imul r14, r10
    r14 = t116;

    // 0x142032df5: xor r14, rdi
    r14 = t117;

    // 0x142032e02: xor rcx, r14
    rcx = t118;

    // 0x142032e0c: setne r14b
    r14 = t119;

    // 0x142032e1e: mov rcx, r9
    rcx = v8304;

    // 0x142032e21: xor rcx, r10
    rcx = t120;

    // 0x142032e24: imul rcx, r10
    rcx = t121;

    // 0x142032e28: mov rdx, rcx
    rdx = v8602;

    // 0x142032e2b: shr rdx, 0x3c
    rdx = t122;

    // 0x142032e2f: mov r11, rcx
    r11 = v8602;

    // 0x142032e32: mov r8, rcx
    r8 = v8602;

    // 0x142032e38: shr r11, cl
    r11 = t123;

    // 0x142032e3b: mov ecx, edx
    rcx = t124;

    // 0x142032e3d: shr r11, cl
    r11 = t125;

    // 0x142032e40: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7122;

    // 0x142032e44: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7107;

    // 0x142032e4c: xor r11, r8
    r11 = t126;

    // 0x142032e4f: imul r11, r10
    r11 = t127;

    // 0x142032e53: xor r11, rdi
    r11 = t128;

    // 0x142032e56: mov ecx, r14d
    rcx = t129;

    // 0x142032e59: or cl, bl
    rcx = t130;

    // 0x142032e65: xor rdx, r11
    rdx = t131;

    // 0x142032e6f: setne bl
    rbx = t132;

    // 0x142032e81: or cl, bl
    rcx = t133;

    // 0x142032e83: movzx ecx, cl
    rcx = t134;

    // 0x142032e92: mov r8, rcx
    r8 = v8751;

    // 0x142032ea3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3330;

    // 0x142032ea7: xor rsi, rax
    rsi = v8771;

    // 0x142032eae: mov rdx, rsi
    rdx = v8782;

    // 0x142032eb5: mov rdi, rsi
    rdi = v8782;

    // 0x142032ec6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2807;

    // 0x142032ed5: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8207;

    // 0x142032ef8: mov rax, rdi
    rax = v8862;

    // 0x142032efb: sub rax, r12
    rax = t135;

    // 0x142032efe: add rax, rdx
    rax = t136;

    // 0x142032f01: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8257;

    // 0x142032f05: sub rax, rdx
    rax = v8890;

    // 0x142032f08: mov r13, qword ptr [rbp - 0x140]
    r13 = v8454;

    // 0x142032f0f: sub rax, r13
    rax = v8900;

    // 0x142032f1c: add rdi, rax
    rdi = t137;

    // 0x142032f2e: add rax, r12
    rax = v8140;

    // 0x142032f31: add rax, rdi
    rax = v8945;

    // 0x142032f3e: sub rbx, rax
    rbx = t138;

    // 0x142032f5e: mov r14, r15
    r14 = v8975;

    // 0x142032f61: xor r14, r9
    r14 = v8979;

    // 0x142032f68: mov rdx, r14
    rdx = v8990;

    // 0x142032f75: mov r11, r14
    r11 = v8990;

    // 0x142032f8f: mov r10, r15
    r10 = v8975;

    // 0x142032f92: xor r10, r14
    r10 = v9047;

    // 0x142032f99: mov r8, r10
    r8 = v9058;

    // 0x142032fa0: mov rdx, r10
    rdx = v9058;

    // 0x142032fb9: mov r14, qword ptr [rbp - 0x128]
    r14 = v2934;

    // 0x142032ff4: mov r10, r15
    r10 = v8975;

    // 0x142032ff7: xor r10, r8
    r10 = v9167;

    // 0x142032ffe: mov rdx, r10
    rdx = v9178;

    // 0x142033005: mov r9, r10
    r9 = v9178;

    // 0x142033044: mov rdx, r15
    rdx = v8975;

    // 0x142033047: xor rdx, rsi
    rdx = v9264;

    // 0x14203304e: mov r8, rdx
    r8 = v9275;

    // 0x142033055: mov r9, rdx
    r9 = v9275;

    // 0x142033098: xor r15, rsi
    r15 = v9363;

    // 0x14203309f: mov rdx, r15
    rdx = v9372;

    // 0x1420330a6: mov r14, r15
    r14 = v9372;

    // 0x1420330bd: mov rax, r14
    rax = v9416;

    // 0x1420330c0: sub rax, r12
    rax = t139;

    // 0x1420330c3: sub rax, qword ptr [rbp - 0x48]
    rax = v9425;

    // 0x1420330c7: sub rax, r13
    rax = v9433;

    // 0x1420330ca: sub rax, rdi
    rax = v9441;

    // 0x1420330cd: sub rax, rbx
    rax = v9449;

    // 0x1420330da: add rcx, rax
    rcx = t140;

    // 0x1420330dd: mov r13, qword ptr [rbp - 0x148]
    r13 = v3049;

    // 0x1420330e4: add r12, r13
    r12 = t141;

    // 0x1420330e7: add r12, qword ptr [rbp - 0xb8]
    r12 = v9477;

    // 0x1420330ee: add r12, rdi
    r12 = v9485;

    // 0x1420330f1: add r12, rbx
    r12 = v9493;

    // 0x1420330fe: add rax, r12
    rax = t142;

    // 0x14203310c: add rax, rcx
    rax = v9511;

    // 0x14203310f: mov r12, rax
    r12 = v9534;

    // 0x142033116: or r8, qword ptr [rbp - 0x58]
    r8 = v9117;

    // 0x14203311a: mov rax, qword ptr [rbp - 0x18]
    rax = v8229;

    // 0x14203311e: or rax, qword ptr [rbp - 0x70]
    rax = v7961;

    // 0x142033122: or rax, qword ptr [rbp - 0x10]
    rax = t143;

    // 0x142033126: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8436;

    // 0x14203312d: or rax, rdi
    rax = v9571;

    // 0x142033130: or rax, r8
    rax = v9580;

    // 0x142033133: mov r11, qword ptr [rbp - 0x50]
    r11 = v8751;

    // 0x142033137: or rax, r11
    rax = v9587;

    // 0x142033144: imul rdx, rax
    rdx = t144;

    // 0x142033152: add rcx, rdx
    rcx = t145;

    // 0x142033155: imul rcx, qword ptr [rbp - 0x150]
    rcx = t146;

    // 0x142033173: mov r9, qword ptr [rbp - 0x60]
    r9 = v2982;

    // 0x142033177: sub rsi, r9
    rsi = v9627;

    // 0x142033194: sub rdx, rsi
    rdx = v9645;

    // 0x142033197: sub r9, rsi
    r9 = v9653;

    // 0x14203319e: add rdi, rdx
    rdi = v9673;

    // 0x1420331a1: sub r9, rdx
    r9 = v9665;

    // 0x1420331a8: add r9, rdi
    r9 = v9677;

    // 0x1420331ab: mov rax, qword ptr [rbp - 0xc0]
    rax = v8679;

    // 0x1420331b2: or rax, qword ptr [rbp - 0xc8]
    rax = t147;

    // 0x1420331b9: mov r10, qword ptr [rbp - 0x28]
    r10 = v2807;

    // 0x1420331db: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3135;

    // 0x1420331e2: mov r15, qword ptr [rbp - 0x78]
    r15 = v3330;

    // 0x1420331e6: sub rdx, r15
    rdx = v9758;

    // 0x1420331e9: or rax, qword ptr [rbp - 0xd0]
    rax = t148;

    // 0x1420331f0: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2673;

    // 0x142033205: mov r9, rsi
    r9 = v9777;

    // 0x142033208: sete al
    rax = t149;

    // 0x14203321a: or al, r11b
    rax = t150;

    // 0x14203321d: or al, sil
    rax = t151;

    // 0x142033220: and al, bl
    rax = t152;

    // 0x142033222: movzx eax, al
    rax = t153;

    // 0x142033225: or rax, r8
    rax = v9862;

    // 0x142033228: imul rax, rdx
    rax = t154;

    // 0x14203322c: add rax, r15
    rax = v9871;

    // 0x142033243: add rax, qword ptr [rbp - 0xe8]
    rax = t155;

    // 0x14203324e: mov eax, dword ptr [rbp - 0x20]
    rax = t156;

    // 0x142033251: and eax, dword ptr [rbp - 0xe0]
    rax = t157;

    // 0x142033257: and eax, dword ptr [rbp - 0x68]
    rax = t158;

    // 0x142033264: mov rcx, r10
    rcx = v9949;

    // 0x142033267: mov rax, qword ptr [rbp - 0x120]
    rax = v2851;

    // 0x142033294: mov dil, byte ptr [rbp - 0x38]
    rdi = t159;

    // 0x142033298: or dil, byte ptr [rbp - 0x34]
    rdi = t160;

    // 0x14203329c: or dil, byte ptr [rbp - 0xd8]
    rdi = t161;

    // 0x1420332a5: movzx edi, dil
    rdi = t162;

    // 0x1420332c1: mov rax, qword ptr [rbp - 0xf8]
    rax = v8843;

    // 0x142033332: mov rax, qword ptr [rbp - 0x128]
    rax = v2934;

    // 0x142033355: mov rax, r13
    rax = v9475;

    // 0x142033368: mov rdx, rax
    rdx = v10260;

    // 0x14203336b: mov rax, qword ptr [rbp - 0x138]
    rax = v3122;

    // 0x142033402: add rcx, qword ptr [rbp - 0x130]
    rcx = t163;

    // 0x142033409: add rcx, qword ptr [rbp - 0x160]
    rcx = t164;

    // 0x142033410: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9904;

    // 0x142033414: sub esi, r8d
    rsi = t165;

    // 0x142033417: imul esi, dword ptr [rbp - 0x20]
    rsi = t166;

    // 0x14203341b: add esi, r8d
    rsi = t167;

    // 0x142033423: sub edi, esi
    rdi = t168;

    // 0x142033425: imul edi, dword ptr [rbp - 0x10]
    rdi = t168;

    // 0x14203342c: sub edx, esi
    rdx = t169;

    // 0x14203342e: sub edx, edi
    rdx = t170;

    // 0x142033430: mov eax, ecx
    rax = t171;

    // 0x142033432: sub eax, esi
    rax = t172;

    // 0x142033434: add esi, edi
    rsi = t173;

    // 0x142033436: sub eax, edi
    rax = t174;

    // 0x14203343e: add esi, edx
    rsi = t173;

    // 0x142033440: sub eax, edx
    rax = t174;

    // 0x142033447: sub edx, esi
    rdx = t175;

    // 0x14203344c: add esi, edx
    rsi = t173;

    // 0x14203344e: sub eax, edx
    rax = t174;

    // 0x142033454: add eax, esi
    rax = t173;

    // 0x142033456: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2673;

    // 0x142033467: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9904;

    // 0x14203346b: shr rdx, 0x20
    rdx = t176;

    // 0x14203346f: sub edx, r8d
    rdx = t177;

    // 0x142033472: imul edx, dword ptr [rbp - 0x20]
    rdx = t178;

    // 0x142033476: add edx, r8d
    rdx = t179;

    // 0x14203347e: sub eax, edx
    rax = t180;

    // 0x142033480: mov r8, qword ptr [rbp - 0x10]
    r8 = v8025;

    // 0x142033484: imul eax, r8d
    rax = t180;

    // 0x14203348c: sub r13d, edx
    r13 = t181;

    // 0x14203348f: sub r13d, eax
    r13 = t182;

    // 0x142033496: shr rcx, 0x20
    rcx = t183;

    // 0x14203349a: sub ecx, edx
    rcx = t184;

    // 0x14203349c: add edx, eax
    rdx = t185;

    // 0x14203349e: sub ecx, eax
    rcx = t186;

    // 0x1420334a0: add edx, r13d
    rdx = t185;

    // 0x1420334a3: sub ecx, r13d
    rcx = t186;

    // 0x1420334ab: sub eax, edx
    rax = t187;

    // 0x1420334b0: add edx, eax
    rdx = t185;

    // 0x1420334b2: sub ecx, eax
    rcx = t186;

    // 0x1420334b8: add ecx, edx
    rcx = t185;

    // 0x1420334c9: mov rax, qword ptr [rbp - 0xa8]
    rax = v10388;

    // 0x1420334e7: mov rax, qword ptr [rbp - 0xb0]
    rax = v10415;

    // 0x14203350d: mov rax, qword ptr [rbp - 0x80]
    rax = v10103;

    // 0x142033511: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10154;

    // 0x14203353a: mov r12, rsi
    r12 = v10610;

    // 0x142033547: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7961;

    // 0x14203354b: imul rax, rcx
    rax = t188;

    // 0x142033559: imul rdx, rcx
    rdx = t189;

    // 0x142033567: add rcx, rdx
    rcx = t190;

    // 0x14203356a: imul rcx, r8
    rcx = v10979;

    // 0x14203356e: sub rdx, rcx
    rdx = t191;

    // 0x14203357b: add rsi, rdx
    rsi = t192;

    // 0x142033583: mov r8, qword ptr [rbp - 0x50]
    r8 = v8751;

    // 0x142033587: or r8, qword ptr [rbp - 0x90]
    r8 = v8436;

    // 0x14203358e: sub rdx, rsi
    rdx = v10991;

    // 0x14203359b: add rdi, rdx
    rdi = t193;

    // 0x1420335a2: sub rdx, rdi
    rdx = v11022;

    // 0x1420335af: add r8, rdx
    r8 = t194;

    // 0x1420335b7: sub rdx, r8
    rdx = v11044;

    // 0x1420335c4: add r9, rdx
    r9 = t195;

    // 0x1420335cf: add rax, qword ptr [rbp - 0x138]
    rax = t196;

    // 0x1420335d6: add rax, rcx
    rax = t197;

    // 0x1420335d9: add rax, rsi
    rax = v11096;

    // 0x1420335dc: add rax, rdi
    rax = v11104;

    // 0x1420335df: add rax, r8
    rax = v11112;

    // 0x1420335e2: add rax, r9
    rax = v11120;

    // 0x1420335ef: add rcx, rax
    rcx = t198;

    // 0x1420335f2: add rcx, qword ptr [rbp - 0x48]
    rcx = t199;

    // 0x1420335fd: pop rbp
    rbp = v2057;

    // 0x141a5498c: mov rbp, rsp
    rbp = v11167;

    // 0x141a54996: mov rax, qword ptr [r12]
    rax = v9542;

    // 0x141a549a1: mov rax, qword ptr [r12 + 8]
    rax = v9619;

    // 0x141a549aa: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a549b3: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141a549c2: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141a54a14: mov rsi, rax
    rsi = v11241;

    // 0x141a54a17: sub rsi, r8
    rsi = t200;

    // 0x141a54a1a: add rcx, rsi
    rcx = t201;

    // 0x141a54a27: add rdx, rcx
    rdx = t202;

    // 0x141a54a2a: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141a54a32: imul rdx, r15
    rdx = v11325;

    // 0x141a54a36: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141a54a45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9697;

    // 0x141a54a54: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141a54a63: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141a54a72: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9875;

    // 0x141a54a81: mov rcx, qword ptr [r12 + 0x198]
    rcx = t203;

    // 0x141a54abc: mov r9, rdx
    r9 = v11443;

    // 0x141a54ace: mov r10, r9
    r10 = v11482;

    // 0x141a54ad5: or rdi, r10
    rdi = v11449;

    // 0x141a54b04: add rdi, r9
    rdi = v11555;

    // 0x141a54b14: add r9, rsi
    r9 = t204;

    // 0x141a54b21: add r10, r9
    r10 = t205;

    // 0x141a54b24: imul rdi, r15
    rdi = v11563;

    // 0x141a54b2d: imul r10, r15
    r10 = v11590;

    // 0x141a54b43: add rdi, rsi
    rdi = t206;

    // 0x141a54b50: add r9, rdi
    r9 = t207;

    // 0x141a54b6d: imul r9, r15
    r9 = v11632;

    // 0x141a54b82: add rdi, rsi
    rdi = t208;

    // 0x141a54b8f: add rsi, rdi
    rsi = t209;

    // 0x141a54b92: imul rsi, r15
    rsi = v11693;

    // 0x141a54b96: mov r13, r15
    r13 = v11292;

    // 0x141a54ba8: mov r9, r8
    r9 = v11303;

    // 0x141a54c0b: mov r15, r9
    r15 = v11724;

    // 0x141a54c0e: mov rdi, r8
    rdi = v11812;

    // 0x141a54c11: imul rdi, r10
    rdi = v11825;

    // 0x141a54c15: add r11, rax
    r11 = t210;

    // 0x141a54c25: add r9, r11
    r9 = t211;

    // 0x141a54c28: sub r9, rdi
    r9 = t212;

    // 0x141a54c35: add rbx, r9
    rbx = t213;

    // 0x141a54c3b: imul rbx, r13
    rbx = v11870;

    // 0x141a54c4d: mov rdi, r8
    rdi = v11901;

    // 0x141a54c65: mov r9, rdi
    r9 = v11949;

    // 0x141a54c6c: or rbx, r9
    rbx = v11905;

    // 0x141a54c6f: mov r9, r8
    r9 = v11901;

    // 0x141a54c93: add rbx, rcx
    rbx = v12022;

    // 0x141a54cc4: add rax, r10
    rax = t214;

    // 0x141a54cc7: neg rax
    rax = t215;

    // 0x141a54cca: lea rcx, [rax + rbp]
    rcx = t216;

    // 0x141a54cce: add rcx, -0x158
    rcx = t217;

    // 0x141a54cdf: add r8, rcx
    r8 = t218;

    // 0x141a54ce2: imul rbx, r13
    rbx = v12030;

    // 0x141a54cf5: mov r15, rax
    r15 = v12125;

    // 0x141a54cf8: xor r15, rbx
    r15 = v12127;

    // 0x141a54cff: mov rdx, r15
    rdx = v12138;

    // 0x141a54d11: mov r14, r15
    r14 = v12138;

    // 0x141a54d36: mov r12, rax
    r12 = v12125;

    // 0x141a54d39: xor r12, r15
    r12 = v12199;

    // 0x141a54d40: mov rdx, r12
    rdx = v12221;

    // 0x141a54d47: mov rbx, r12
    rbx = v12221;

    // 0x141a54d51: shr rbx, cl
    rbx = v12238;

    // 0x141a54d75: mov r12, rax
    r12 = v12125;

    // 0x141a54d7f: xor r12, r14
    r12 = v12281;

    // 0x141a54d86: mov rdx, r12
    rdx = v12303;

    // 0x141a54d8d: mov r13, r12
    r13 = v12303;

    // 0x141a54db9: imul r9, qword ptr [rbp - 0x10]
    r9 = v12057;

    // 0x141a54dd2: xor rax, r15
    rax = v12398;

    // 0x141a54dd9: mov rdx, rax
    rdx = v12407;

    // 0x141a54de0: mov r13, rax
    r13 = v12407;

    // 0x141a54e0f: add r10, r11
    r10 = t219;

    // 0x141a54e12: sub r10, rdi
    r10 = t220;

    // 0x141a54e15: sub r10, r9
    r10 = t221;

    // 0x141a54e22: add rcx, r10
    rcx = t222;

    // 0x141a54e29: mov r10, rax
    r10 = v12472;

    // 0x141a54e30: add rcx, r8
    rcx = v12505;

    // 0x141a54e3d: mov r11, qword ptr [rbp - 0x18]
    r11 = v11705;

    // 0x141a54e41: imul rcx, r11
    rcx = v12530;

    // 0x141a54e45: add rdi, rcx
    rdi = t223;

    // 0x141a54e60: mov r8, qword ptr [rbp - 0x48]
    r8 = v11243;

    // 0x141a54e67: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11333;

    // 0x141a54e89: mov rcx, rsi
    rcx = v12583;

    // 0x141a54eaa: add rax, rdx
    rax = v12643;

    // 0x141a54ead: mov r12, rax
    r12 = v12655;

    // 0x141a54ec7: mov r10, r14
    r10 = v12570;

    // 0x141a54eca: xor r10, rdi
    r10 = v12674;

    // 0x141a54ed1: mov rsi, r10
    rsi = v12685;

    // 0x141a54edb: mov rbx, r8
    rbx = v12574;

    // 0x141a54ee4: mov r9, r10
    r9 = v12685;

    // 0x141a54f1a: mov r10, r14
    r10 = v12570;

    // 0x141a54f1d: xor r10, rax
    r10 = v12777;

    // 0x141a54f24: mov rsi, r10
    rsi = v12788;

    // 0x141a54f2b: mov rdi, r10
    rdi = v12788;

    // 0x141a54f59: mov r10, r14
    r10 = v12570;

    // 0x141a54f5c: mov r8, r14
    r8 = v12570;

    // 0x141a54f5f: xor r10, r9
    r10 = v12849;

    // 0x141a54f66: mov rsi, r10
    rsi = v12862;

    // 0x141a54f6d: mov r14, r10
    r14 = v12862;

    // 0x141a54f9b: mov r14, r8
    r14 = v12853;

    // 0x141a54fa5: xor r14, r9
    r14 = v12922;

    // 0x141a54fac: mov rsi, r14
    rsi = v12944;

    // 0x141a54fb3: mov r15, r14
    r15 = v12944;

    // 0x141a54fd7: imul r12, r11
    r12 = v12663;

    // 0x141a54ff3: mov r14, r8
    r14 = v12853;

    // 0x141a54ff6: xor r14, r10
    r14 = v13035;

    // 0x141a54ffd: mov rsi, r14
    rsi = v13046;

    // 0x141a55004: mov r15, r14
    r15 = v13046;

    // 0x141a55039: mov r15, qword ptr [rbp - 0xc0]
    r15 = v11430;

    // 0x141a55040: mov r14, r15
    r14 = v13118;

    // 0x141a5504a: mov rsi, r14
    rsi = v13129;

    // 0x141a55059: mov rdi, r14
    rdi = v13129;

    // 0x141a55063: shr rdi, cl
    rdi = v13163;

    // 0x141a5507e: mov r10, r15
    r10 = v13118;

    // 0x141a55088: mov rsi, r10
    rsi = v13212;

    // 0x141a5508f: mov rax, r10
    rax = v13212;

    // 0x141a550a5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11812;

    // 0x141a550bc: sub r14, r8
    r14 = v13278;

    // 0x141a550cd: imul r14, rcx
    r14 = v13299;

    // 0x141a550f7: mov r10, r15
    r10 = v13118;

    // 0x141a550fa: mov r11, r15
    r11 = v13118;

    // 0x141a55104: mov rsi, r10
    rsi = v13360;

    // 0x141a5510b: mov r15, r10
    r15 = v13360;

    // 0x141a5514d: mov r10, r11
    r10 = v13351;

    // 0x141a55157: mov rsi, r10
    rsi = v13460;

    // 0x141a5515e: mov r15, r10
    r15 = v13460;

    // 0x141a551ae: mov r9, r11
    r9 = v13351;

    // 0x141a551b8: mov rsi, r9
    rsi = v13583;

    // 0x141a551bf: mov r10, r9
    r10 = v13583;

    // 0x141a551dd: lea r13, [r8 + r14]
    r13 = v13307;

    // 0x141a551e1: mov rax, r10
    rax = v13627;

    // 0x141a551f4: mov rdi, rcx
    rdi = v13659;

    // 0x141a55201: mov r8, qword ptr [rbp - 0x40]
    r8 = v11215;

    // 0x141a55205: mov r10, r8
    r10 = v13671;

    // 0x141a55208: xor r10, r9
    r10 = t224;

    // 0x141a5520b: imul r10, r9
    r10 = t225;

    // 0x141a5520f: mov rsi, r10
    rsi = v13682;

    // 0x141a55212: shr rsi, 0x3c
    rsi = t226;

    // 0x141a55216: mov rax, r10
    rax = v13682;

    // 0x141a5521b: shr rax, cl
    rax = t227;

    // 0x141a5521e: mov ecx, esi
    rcx = t228;

    // 0x141a55220: shr rax, cl
    rax = t229;

    // 0x141a55223: xor rax, r10
    rax = t230;

    // 0x141a55226: imul rax, r9
    rax = t231;

    // 0x141a55234: mov r10, r8
    r10 = v13671;

    // 0x141a55237: xor r10, r9
    r10 = t232;

    // 0x141a5523a: imul r10, r9
    r10 = t233;

    // 0x141a5523e: mov rsi, r10
    rsi = v13738;

    // 0x141a55241: shr rsi, 0x3c
    rsi = t234;

    // 0x141a55245: mov r15, r10
    r15 = v13738;

    // 0x141a5524a: shr r15, cl
    r15 = t235;

    // 0x141a5524d: mov ecx, esi
    rcx = t236;

    // 0x141a5524f: shr r15, cl
    r15 = t237;

    // 0x141a55252: xor r15, r10
    r15 = t238;

    // 0x141a55255: imul r15, r9
    r15 = t239;

    // 0x141a55259: xor r15, rax
    r15 = t240;

    // 0x141a55266: xor r9, r15
    r9 = t241;

    // 0x141a55273: mov r15, r8
    r15 = v13671;

    // 0x141a55276: xor r15, r10
    r15 = t242;

    // 0x141a55279: imul r15, r10
    r15 = t243;

    // 0x141a5527d: mov rsi, r15
    rsi = v13810;

    // 0x141a55280: shr rsi, 0x3c
    rsi = t244;

    // 0x141a55284: mov r12, r15
    r12 = v13810;

    // 0x141a55289: shr r12, cl
    r12 = t245;

    // 0x141a5528c: mov ecx, esi
    rcx = t246;

    // 0x141a5528e: shr r12, cl
    r12 = t247;

    // 0x141a55291: xor r12, r15
    r12 = t248;

    // 0x141a55294: imul r12, r10
    r12 = t249;

    // 0x141a55298: xor r12, rax
    r12 = t250;

    // 0x141a552a5: xor rcx, r12
    rcx = t251;

    // 0x141a552a8: mov r12, rdi
    r12 = v13667;

    // 0x141a552b3: or rcx, r9
    rcx = t252;

    // 0x141a552b6: sete r9b
    r9 = t253;

    // 0x141a552ba: and r9b, byte ptr [rbp - 0x10]
    r9 = t254;

    // 0x141a552c8: mov r11, r8
    r11 = v13671;

    // 0x141a552cb: xor r11, r10
    r11 = t255;

    // 0x141a552ce: imul r11, r10
    r11 = t256;

    // 0x141a552d2: mov rsi, r11
    rsi = v13915;

    // 0x141a552d5: shr rsi, 0x3c
    rsi = t257;

    // 0x141a552d9: mov r15, r11
    r15 = v13915;

    // 0x141a552de: shr r15, cl
    r15 = t258;

    // 0x141a552e1: mov ecx, esi
    rcx = t259;

    // 0x141a552e3: shr r15, cl
    r15 = t260;

    // 0x141a552e6: xor r15, r11
    r15 = t261;

    // 0x141a552e9: imul r15, r10
    r15 = t262;

    // 0x141a552ed: xor r15, rax
    r15 = t263;

    // 0x141a55302: sete sil
    rsi = t264;

    // 0x141a55306: movzx ecx, r9b
    rcx = t265;

    // 0x141a5530a: and esi, ecx
    rsi = t266;

    // 0x141a5530c: mov rdi, rsi
    rdi = v13986;

    // 0x141a5531d: mov r10, r8
    r10 = v13671;

    // 0x141a55320: xor r10, r9
    r10 = t267;

    // 0x141a55323: imul r10, r9
    r10 = t268;

    // 0x141a55327: mov rsi, r10
    rsi = v14017;

    // 0x141a5532a: shr rsi, 0x3c
    rsi = t269;

    // 0x141a5532e: mov r8, r10
    r8 = v14017;

    // 0x141a55333: shr r8, cl
    r8 = t270;

    // 0x141a55336: mov ecx, esi
    rcx = t271;

    // 0x141a55338: shr r8, cl
    r8 = t272;

    // 0x141a5533b: xor r8, r10
    r8 = t273;

    // 0x141a5533e: imul r8, r9
    r8 = t274;

    // 0x141a55342: xor r8, rax
    r8 = t275;

    // 0x141a5534c: add r13, r12
    r13 = v13645;

    // 0x141a5534f: mov rax, r8
    rax = v14062;

    // 0x141a55352: sub rax, r13
    rax = t276;

    // 0x141a5535f: add r11, rax
    r11 = t277;

    // 0x141a55362: imul r11, rdi
    r11 = t278;

    // 0x141a55377: sub r9, r11
    r9 = t279;

    // 0x141a55384: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v12125;

    // 0x141a5538b: xor rsi, rax
    rsi = v14141;

    // 0x141a55392: mov rdx, rsi
    rdx = v14152;

    // 0x141a55399: mov rdi, rsi
    rdi = v14152;

    // 0x141a5539c: mov r8b, byte ptr [rbp - 1]
    r8 = t280;

    // 0x141a553a0: mov ecx, r8d
    rcx = t281;

    // 0x141a553bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v11705;

    // 0x141a553ce: imul r9, rax
    r9 = v14133;

    // 0x141a553d6: mov rcx, rdi
    rcx = v14199;

    // 0x141a553dc: sub rcx, r11
    rcx = t282;

    // 0x141a553df: sub rcx, r9
    rcx = t283;

    // 0x141a553ec: add r13, rcx
    r13 = t284;

    // 0x141a553f9: mov r12, qword ptr [rbp - 0xb0]
    r12 = v11352;

    // 0x141a55400: mov rbx, r12
    rbx = v14294;

    // 0x141a55403: xor rbx, rsi
    rbx = v14292;

    // 0x141a5540a: mov rdx, rbx
    rdx = v14305;

    // 0x141a55411: mov r9, rbx
    r9 = v14305;

    // 0x141a55414: mov ecx, r8d
    rcx = t285;

    // 0x141a55417: mov edi, r8d
    rdi = t286;

    // 0x141a55433: mov r15, r12
    r15 = v14294;

    // 0x141a55436: xor r15, rbx
    r15 = v14353;

    // 0x141a5543d: mov rdx, r15
    rdx = v14364;

    // 0x141a55444: mov rsi, r15
    rsi = v14364;

    // 0x141a55447: mov ecx, r8d
    rcx = t287;

    // 0x141a55459: mov rax, qword ptr [rbp - 0x28]
    rax = v12472;

    // 0x141a5545d: mov r8, r10
    r8 = v14217;

    // 0x141a5548a: mov rax, r12
    rax = v14294;

    // 0x141a5548d: mov r15, r12
    r15 = v14294;

    // 0x141a55490: xor r15, r9
    r15 = v14461;

    // 0x141a55497: mov rdx, r15
    rdx = v14474;

    // 0x141a5549e: mov r12, r15
    r12 = v14474;

    // 0x141a554a1: mov ecx, edi
    rcx = t286;

    // 0x141a554a3: mov r10d, edi
    r10 = t286;

    // 0x141a554d9: mov r15, rax
    r15 = v14463;

    // 0x141a554dc: mov rdi, rax
    rdi = v14463;

    // 0x141a554df: xor r15, r9
    r15 = v14553;

    // 0x141a554e6: mov rdx, r15
    rdx = v14566;

    // 0x141a554ed: mov r12, r15
    r12 = v14566;

    // 0x141a554f0: mov ecx, r10d
    rcx = t286;

    // 0x141a55502: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12747;

    // 0x141a55506: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13004;

    // 0x141a55534: xor rdi, r9
    rdi = v14653;

    // 0x141a5553b: mov rdx, rdi
    rdx = v14662;

    // 0x141a55542: mov r12, rdi
    r12 = v14662;

    // 0x141a55545: mov ecx, r10d
    rcx = t286;

    // 0x141a55563: sub r12, r11
    r12 = t288;

    // 0x141a55566: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14241;

    // 0x141a5556a: sub r12, rdi
    r12 = t289;

    // 0x141a5556d: sub r12, r13
    r12 = v14745;

    // 0x141a5557a: add rcx, r12
    rcx = t290;

    // 0x141a5557d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11189;

    // 0x141a55584: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13186;

    // 0x141a5558b: add rdx, rsi
    rdx = v14771;

    // 0x141a55592: add r14, rdx
    r14 = t291;

    // 0x141a55595: add r14, qword ptr [rbp - 0x68]
    r14 = v14794;

    // 0x141a55599: add r14, r11
    r14 = t292;

    // 0x141a5559c: add r14, rdi
    r14 = t293;

    // 0x141a5559f: add r14, r13
    r14 = v14818;

    // 0x141a555ac: add rdx, r14
    rdx = t294;

    // 0x141a555af: mov rdi, rax
    rdi = v14702;

    // 0x141a555ba: add rdx, rcx
    rdx = v14836;

    // 0x141a555c1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11243;

    // 0x141a555c9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v12853;

    // 0x141a555d0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11202;

    // 0x141a555d4: sub rdx, rsi
    rdx = v14888;

    // 0x141a555df: mov r8, qword ptr [rbp - 0x28]
    r8 = v14413;

    // 0x141a555e3: or r8, rdi
    r8 = v14844;

    // 0x141a555e6: mov rax, qword ptr [rbp - 0x88]
    rax = v11262;

    // 0x141a555ed: or rax, r9
    rax = v14900;

    // 0x141a555f4: or rax, r8
    rax = v14909;

    // 0x141a555ff: mov rdi, rax
    rdi = v14954;

    // 0x141a5560f: mov rbx, rcx
    rbx = v14880;

    // 0x141a55612: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11215;

    // 0x141a55616: sub rdx, rax
    rdx = t295;

    // 0x141a55623: add rcx, rdx
    rcx = t296;

    // 0x141a55626: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11782;

    // 0x141a5562a: or rdx, r9
    rdx = v14900;

    // 0x141a5562d: mov r12, qword ptr [rbp - 0x20]
    r12 = v14228;

    // 0x141a55631: or rdx, r12
    rdx = v15000;

    // 0x141a55634: or rdx, qword ptr [rbp - 0x10]
    rdx = t297;

    // 0x141a55638: or rdx, qword ptr [rbp - 0x78]
    rdx = v15009;

    // 0x141a5563c: or rdx, r8
    rdx = v15016;

    // 0x141a5563f: imul rdx, rcx
    rdx = t298;

    // 0x141a55650: add rcx, rdx
    rcx = t299;

    // 0x141a55657: add rdi, rsi
    rdi = v14886;

    // 0x141a55661: mov r11, qword ptr [rbp - 0xa8]
    r11 = v12125;

    // 0x141a55708: mov r14, qword ptr [rbp - 0x90]
    r14 = v11228;

    // 0x141a5570f: sub rax, r14
    rax = t300;

    // 0x141a5571c: mov rbx, r11
    rbx = v15082;

    // 0x141a5571f: xor rbx, rdi
    rbx = v15335;

    // 0x141a55726: mov rdx, rbx
    rdx = v15346;

    // 0x141a5572d: mov r15, rbx
    r15 = v15346;

    // 0x141a55748: add r9, rax
    r9 = t301;

    // 0x141a55752: mov rdi, r15
    rdi = v15398;

    // 0x141a55763: mov rbx, r11
    rbx = v15082;

    // 0x141a55766: xor rbx, rax
    rbx = v15415;

    // 0x141a5576d: mov rdx, rbx
    rdx = v15426;

    // 0x141a55774: mov r15, rbx
    r15 = v15426;

    // 0x141a55790: add r9, r13
    r9 = t302;

    // 0x141a55793: imul r9, r12
    r9 = v15479;

    // 0x141a55797: add r14, r9
    r14 = t303;

    // 0x141a557a1: mov r14, rdi
    r14 = v15402;

    // 0x141a55825: mov r11, qword ptr [rbp - 0x128]
    r11 = v10961;

    // 0x141a5582c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14861;

    // 0x141a55833: mov rsi, qword ptr [rbp - 0x88]
    rsi = v15063;

    // 0x141a5583e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v15044;

    // 0x141a5584d: sete sil
    rsi = t304;

    // 0x141a55851: and sil, dl
    rsi = t304;

    // 0x141a55854: or sil, bl
    rsi = t304;

    // 0x141a55857: xor sil, cl
    rsi = t305;

    // 0x141a55893: mov rdx, qword ptr [rbp - 0x90]
    rdx = v15491;

    // 0x141a5589a: sub rcx, rdx
    rcx = t306;

    // 0x141a558a7: add rax, rcx
    rax = t307;

    // 0x141a558af: add rdx, rax
    rdx = v15867;

    // 0x141a558b2: add rax, r9
    rax = v15487;

    // 0x141a558b5: neg rax
    rax = t308;

    // 0x141a558b8: mov r12, qword ptr [rbp - 0x38]
    r12 = v14702;

    // 0x141a558c0: add rax, rdx
    rax = v15891;

    // 0x141a558ca: mov r9, qword ptr [rbp - 0x20]
    r9 = v14228;

    // 0x141a558ce: mov rax, r9
    rax = v15940;

    // 0x141a558d8: mov r8, qword ptr [rbp - 0x10]
    r8 = v13986;

    // 0x141a558dc: or rax, r8
    rax = t309;

    // 0x141a558df: or rax, qword ptr [rbp - 0x78]
    rax = v15953;

    // 0x141a558e3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14909;

    // 0x141a558e7: or rax, rdi
    rax = v15960;

    // 0x141a558fc: imul rcx, rax
    rcx = t310;

    // 0x141a55900: add rcx, qword ptr [rbp - 0xd0]
    rcx = t311;

    // 0x141a5590e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v13535;

    // 0x141a5591c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v13427;

    // 0x141a55930: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11417;

    // 0x141a55949: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11352;

    // 0x141a55950: add rsi, rdx
    rsi = v16040;

    // 0x141a55953: mov r14, qword ptr [rbp - 0x50]
    r14 = v11782;

    // 0x141a55957: or r14, r8
    r14 = v15951;

    // 0x141a5595e: mov r10, rbx
    r10 = v16023;

    // 0x141a55961: or r10, r14
    r10 = t312;

    // 0x141a55964: imul r10, rsi
    r10 = t313;

    // 0x141a55968: add rcx, r10
    rcx = t314;

    // 0x141a5596b: mov r8, qword ptr [rbp - 0x130]
    r8 = v11901;

    // 0x141a55972: add rdx, r8
    rdx = v16040;

    // 0x141a55975: sub rdx, r10
    rdx = t315;

    // 0x141a55978: sub rsi, r10
    rsi = t316;

    // 0x141a5597b: imul rdx, r9
    rdx = v16105;

    // 0x141a5597f: mov r14, r9
    r14 = v15940;

    // 0x141a55982: add rcx, rdx
    rcx = t317;

    // 0x141a55985: sub rsi, rdx
    rsi = t318;

    // 0x141a5598c: add rsi, rcx
    rsi = v16127;

    // 0x141a55996: mov rcx, qword ptr [rbp - 0x138]
    rcx = v11365;

    // 0x141a5599d: sub rcx, r8
    rcx = v16166;

    // 0x141a559a0: imul rcx, rax
    rcx = t319;

    // 0x141a559a4: add rcx, r8
    rcx = v16176;

    // 0x141a559bc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11243;

    // 0x141a559e5: mov r8, qword ptr [rbp - 0x140]
    r8 = v11378;

    // 0x141a559ec: mov rsi, r8
    rsi = v16252;

    // 0x141a559ef: and rsi, 0xffffffffffffff00
    rsi = t320;

    // 0x141a55a02: or rdi, rsi
    rdi = t321;

    // 0x141a55a05: sub rsi, r8
    rsi = t322;

    // 0x141a55a08: mov r9, r8
    r9 = v16252;

    // 0x141a55a0f: add rsi, r8
    rsi = t323;

    // 0x141a55a1c: imul r8, rdi
    r8 = t324;

    // 0x141a55a20: imul rsi, r14
    rsi = v16299;

    // 0x141a55a24: mov rdi, r9
    rdi = v16295;

    // 0x141a55a27: add rdi, rsi
    rdi = t325;

    // 0x141a55a2a: sub r8, rdi
    r8 = t326;

    // 0x141a55a2d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14413;

    // 0x141a55a35: add rdi, r8
    rdi = v16319;

    // 0x141a55a38: add r8, rsi
    r8 = v16313;

    // 0x141a55a3b: neg r8
    r8 = t327;

    // 0x141a55a42: add r8, rdi
    r8 = v16341;

    // 0x141a55a4c: mov r12, qword ptr [rbp - 0x78]
    r12 = v13554;

    // 0x141a55a50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v14900;

    // 0x141a55a54: or rsi, r12
    rsi = v16388;

    // 0x141a55a57: or rsi, qword ptr [rbp - 0x50]
    rsi = v16056;

    // 0x141a55a5b: mov r9, qword ptr [rbp - 0x148]
    r9 = v11404;

    // 0x141a55a62: mov rdi, qword ptr [rbp - 0x150]
    rdi = v11391;

    // 0x141a55a69: sub rdi, r9
    rdi = t328;

    // 0x141a55a6c: imul rsi, rdi
    rsi = t329;

    // 0x141a55a70: sub rdi, rsi
    rdi = t330;

    // 0x141a55a73: add rsi, r9
    rsi = t331;

    // 0x141a55a76: sub r13, rsi
    r13 = t332;

    // 0x141a55a79: imul r13, r14
    r13 = v16438;

    // 0x141a55a7d: add rsi, r13
    rsi = t333;

    // 0x141a55a80: sub rdi, r13
    rdi = t334;

    // 0x141a55a88: add rdi, rsi
    rdi = v16450;

    // 0x141a55a96: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v12853;

    // 0x141a55a9d: sub rax, rdi
    rax = v16489;

    // 0x141a55aad: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v13260;

    // 0x141a55ab4: imul rsi, rbx
    rsi = v16509;

    // 0x141a55ab8: add rsi, rdi
    rsi = v16519;

    // 0x141a55acc: mov r8, qword ptr [rbp - 0xe8]
    r8 = v11189;

    // 0x141a55ad3: mov rdi, r8
    rdi = v16541;

    // 0x141a55ad6: sub rdi, rsi
    rdi = t335;

    // 0x141a55ad9: add rax, rdi
    rax = t336;

    // 0x141a55adc: add rdi, qword ptr [rbp - 0x100]
    rdi = t337;

    // 0x141a55ae7: mov r14, r12
    r14 = v16388;

    // 0x141a55aea: sub r9, rsi
    r9 = t338;

    // 0x141a55aed: add rsi, rax
    rsi = v16523;

    // 0x141a55af0: sub r9, rax
    r9 = v16575;

    // 0x141a55af3: sub rdi, rax
    rdi = v16561;

    // 0x141a55af6: mov r15, qword ptr [rbp - 0x10]
    r15 = v13986;

    // 0x141a55afa: imul r9, r15
    r9 = t339;

    // 0x141a55afe: add rsi, r9
    rsi = t340;

    // 0x141a55b01: sub rdi, r9
    rdi = t341;

    // 0x141a55b0e: add rax, rdi
    rax = t342;

    // 0x141a55b15: mov r12, rcx
    r12 = v16335;

    // 0x141a55b18: add rax, rsi
    rax = v16613;

    // 0x141a55b22: mov r9, qword ptr [rbp - 0xe0]
    r9 = v11339;

    // 0x141a55b3c: imul rax, rbx
    rax = v16684;

    // 0x141a55b40: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11417;

    // 0x141a55b4d: mov rdi, rdx
    rdi = v16706;

    // 0x141a55b6d: imul rdx, r15
    rdx = t343;

    // 0x141a55b71: add rcx, rdx
    rcx = t344;

    // 0x141a55b80: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13186;

    // 0x141a55b87: sub rax, rcx
    rax = v16767;

    // 0x141a55b8a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v11430;

    // 0x141a55b91: sub rdi, rcx
    rdi = v16779;

    // 0x141a55b9e: add rcx, r8
    rcx = t345;

    // 0x141a55ba1: lea rdx, [r9 + r8]
    rdx = t346;

    // 0x141a55ba5: imul rax, rbx
    rax = v16771;

    // 0x141a55ba9: add rdx, rax
    rdx = t347;

    // 0x141a55bac: sub rdi, rdx
    rdi = t348;

    // 0x141a55bb9: add rdx, rdi
    rdx = t349;

    // 0x141a55bbc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v14775;

    // 0x141a55bc0: add rdi, r9
    rdi = t350;

    // 0x141a55bc3: add rdi, rax
    rdi = t351;

    // 0x141a55bd0: add rax, rdi
    rax = t352;

    // 0x141a55bd3: imul rdx, r15
    rdx = t353;

    // 0x141a55bd7: add rax, rdx
    rax = t354;

    // 0x141a55be1: add rcx, qword ptr [rbp - 0x118]
    rcx = t355;

    // 0x141a55bf9: mov rdi, rbx
    rdi = v16517;

    // 0x141a55bfc: imul rax, rbx
    rax = v16901;

    // 0x141a55c0a: imul rdi, rcx
    rdi = v16909;

    // 0x141a55c1f: sub rdi, rcx
    rdi = v16911;

    // 0x141a55c2f: imul rdx, r15
    rdx = t356;

    // 0x141a55c33: sub rdi, rdx
    rdi = t357;

    // 0x141a55c40: add rsi, rdi
    rsi = t358;

    // 0x141a55c43: imul rsi, qword ptr [rbp - 0x20]
    rsi = v16961;

    // 0x141a55c48: sub rdi, rsi
    rdi = t359;

    // 0x141a55c4b: mov r10, rdi
    r10 = v16973;

    // 0x141a55c58: add rdi, r10
    rdi = t360;

    // 0x141a55c5f: sub r10, rdi
    r10 = v16981;

    // 0x141a55c6c: add r8, r10
    r8 = t361;

    // 0x141a55c77: add rax, rcx
    rax = v17019;

    // 0x141a55c7a: add rax, rdx
    rax = t362;

    // 0x141a55c7d: add rax, rsi
    rax = t363;

    // 0x141a55c80: add rax, rdi
    rax = v17043;

    // 0x141a55c83: add rax, r8
    rax = v17051;

    // 0x141a55c90: add rcx, rax
    rcx = t364;

    // 0x141a55c93: add rcx, qword ptr [rbp - 0x18]
    rcx = t365;

    // 0x141a55c97: mov r12, r11
    r12 = v15731;

    // 0x141a55ca1: pop rbp
    rbp = v11162;

    // 0x14042a09c: mov rsp, r12
    rsp = v17085;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15746;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15759;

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
    rsi = v15921;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16147;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16180;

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
    rbx = v16369;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v17169;

    // 0x1401b0888: mov rdi, rcx
    rdi = v17113;

    // 0x1401b0895: mov rdx, rcx
    rdx = v17113;

    // 0x1401b089c: mov rbx, rdx
    rbx = v17243;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v17243;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v17265;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v17279;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v17296;

    // 0x1401b08d2: xor rcx, rax
    rcx = v17298;

    // 0x1401b08ed: xor r8, rax
    r8 = v17318;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v17333;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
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
    *(uint8_t*)0x7fff001fee77 = t373;
    *(uint8_t*)0x7fff001fee76 = t374;
    *(uint8_t*)0x7fff001fee75 = t375;
    *(uint8_t*)0x7fff001fee74 = t376;
    *(uint8_t*)0x7fff001fee73 = t377;
    *(uint8_t*)0x7fff001fee72 = t378;
    *(uint8_t*)0x7fff001fee71 = t379;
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
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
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
    *(uint8_t*)0x7fff001feecf = t387;
    *(uint8_t*)0x7fff001feece = t388;
    *(uint8_t*)0x7fff001feecd = t389;
    *(uint8_t*)0x7fff001feecc = t390;
    *(uint8_t*)0x7fff001feecb = t391;
    *(uint8_t*)0x7fff001feeca = t392;
    *(uint8_t*)0x7fff001feec9 = t393;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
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
    *(uint8_t*)0x7fff001fef2f = t401;
    *(uint8_t*)0x7fff001fef2e = t402;
    *(uint8_t*)0x7fff001fef2d = t403;
    *(uint8_t*)0x7fff001fef2c = t404;
    *(uint8_t*)0x7fff001fef2b = t405;
    *(uint8_t*)0x7fff001fef2a = t406;
    *(uint8_t*)0x7fff001fef29 = t407;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t408;
    *(uint8_t*)0x7fff001fef3e = t409;
    *(uint8_t*)0x7fff001fef3d = t410;
    *(uint8_t*)0x7fff001fef3c = t411;
    *(uint8_t*)0x7fff001fef3b = t412;
    *(uint8_t*)0x7fff001fef3a = t413;
    *(uint8_t*)0x7fff001fef39 = t414;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t415;
    *(uint8_t*)0x7fff001fef46 = t416;
    *(uint8_t*)0x7fff001fef45 = t417;
    *(uint8_t*)0x7fff001fef44 = t418;
    *(uint8_t*)0x7fff001fef43 = t419;
    *(uint8_t*)0x7fff001fef42 = t420;
    *(uint8_t*)0x7fff001fef41 = t421;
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
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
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
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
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
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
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

    // 0x1403d9a13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141efec40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141efec51: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142031ce5: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142031cf3: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x142031d21: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbd344e9183006449;

    // 0x142031d27: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x142031d36: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbd344e918300644a;

    // 0x142031d40: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v2851;

    // 0x142031d5a: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x142031d7e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x920ac61409a00e10;

    // 0x142031d95: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x6e;
    *(uint8_t*)0x7fff001fecd6 = 0xec;
    *(uint8_t*)0x7fff001fecd5 = 0xfc;
    *(uint8_t*)0x7fff001fecd4 = 0x1e;
    *(uint8_t*)0x7fff001fecd3 = 0x2c;
    *(uint8_t*)0x7fff001fecd2 = 0xe8;
    *(uint8_t*)0x7fff001fecd1 = 0x92;
    *(uint64_t*)0x7fff001fecd0 = v2938;

    // 0x142031dea: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3049;

    // 0x142031df1: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v2934;

    // 0x142031dff: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2982;

    // 0x142031e07: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t457;
    *(uint8_t*)0x7fff001fece6 = t458;
    *(uint8_t*)0x7fff001fece5 = t459;
    *(uint8_t*)0x7fff001fece4 = t460;
    *(uint8_t*)0x7fff001fece3 = t461;
    *(uint8_t*)0x7fff001fece2 = t462;
    *(uint8_t*)0x7fff001fece1 = t463;
    *(uint64_t*)0x7fff001fece0 = v3096;

    // 0x142031e12: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t464;
    *(uint8_t*)0x7fff001fed96 = t465;
    *(uint8_t*)0x7fff001fed95 = t466;
    *(uint8_t*)0x7fff001fed94 = t467;
    *(uint8_t*)0x7fff001fed93 = t468;
    *(uint8_t*)0x7fff001fed92 = t469;
    *(uint8_t*)0x7fff001fed91 = t470;
    *(uint64_t*)0x7fff001fed90 = v3109;

    // 0x142031e20: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3122;

    // 0x142031e2e: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t471;
    *(uint8_t*)0x7fff001fecde = t472;
    *(uint8_t*)0x7fff001fecdd = t473;
    *(uint8_t*)0x7fff001fecdc = t474;
    *(uint8_t*)0x7fff001fecdb = t475;
    *(uint8_t*)0x7fff001fecda = t476;
    *(uint8_t*)0x7fff001fecd9 = t477;
    *(uint64_t*)0x7fff001fecd8 = v3135;

    // 0x142031e3f: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x53f = 0x0;
    *(uint8_t*)0x53e = 0x0;
    *(uint8_t*)0x53d = 0x0;
    *(uint8_t*)0x53c = 0x0;
    *(uint8_t*)0x53b = 0x0;
    *(uint8_t*)0x53a = 0x0;
    *(uint8_t*)0x539 = 0x0;
    *(uint64_t*)0x538 = v3077;

    // 0x142031e63: mov ecx, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x142031e6b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3200;

    // 0x142031ea8: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x142031f19: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t479;
    *(uint8_t*)0x7fff001fee1e = t480;
    *(uint8_t*)0x7fff001fee1d = t481;
    *(uint8_t*)0x7fff001fee1c = t482;
    *(uint8_t*)0x7fff001fee1b = t483;
    *(uint8_t*)0x7fff001fee1a = t484;
    *(uint8_t*)0x7fff001fee19 = t485;
    *(uint64_t*)0x7fff001fee18 = v3394;

    // 0x142031f20: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t486;
    *(uint8_t*)0x7fff001fed06 = t487;
    *(uint8_t*)0x7fff001fed05 = t488;
    *(uint8_t*)0x7fff001fed04 = t489;
    *(uint8_t*)0x7fff001fed03 = t490;
    *(uint8_t*)0x7fff001fed02 = t491;
    *(uint8_t*)0x7fff001fed01 = t492;
    *(uint64_t*)0x7fff001fed00 = v3225;

    // 0x142031f37: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t493;
    *(uint8_t*)0x7fff001fedc6 = t494;
    *(uint8_t*)0x7fff001fedc5 = t495;
    *(uint8_t*)0x7fff001fedc4 = t496;
    *(uint8_t*)0x7fff001fedc3 = t497;
    *(uint8_t*)0x7fff001fedc2 = t498;
    *(uint8_t*)0x7fff001fedc1 = t499;
    *(uint64_t*)0x7fff001fedc0 = v3436;

    // 0x142031f4d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x52802d553b064a43;

    // 0x142031f55: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142031f5b: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x142031f6c: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3330;

    // 0x142031f99: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v3455;

    // 0x142031fac: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6a1041ff443f4963;

    // 0x142031fb8: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x142032001: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3b02bb9388cf8b99;

    // 0x14203200a: mov dword ptr [rbp - 0xf8], edx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142032093: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1420320a3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3717;

    // 0x1420320d3: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v3816;

    // 0x1420320ec: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14203212e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeabc7935ef9721c;

    // 0x142032134: mov dword ptr [rbp - 0x84], edx
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142032169: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t500;
    *(uint8_t*)0x7fff001fedde = t501;
    *(uint8_t*)0x7fff001feddd = t502;
    *(uint8_t*)0x7fff001feddc = t503;
    *(uint8_t*)0x7fff001feddb = t504;
    *(uint8_t*)0x7fff001fedda = t505;
    *(uint8_t*)0x7fff001fedd9 = t506;
    *(uint64_t*)0x7fff001fedd8 = v4112;

    // 0x14203217d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t507;
    *(uint8_t*)0x7fff001fedee = t508;
    *(uint8_t*)0x7fff001feded = t509;
    *(uint8_t*)0x7fff001fedec = t510;
    *(uint8_t*)0x7fff001fedeb = t511;
    *(uint8_t*)0x7fff001fedea = t512;
    *(uint8_t*)0x7fff001fede9 = t513;
    *(uint64_t*)0x7fff001fede8 = v4143;

    // 0x1420321b2: add qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t514;
    *(uint8_t*)0x7fff001fee1e = t515;
    *(uint8_t*)0x7fff001fee1d = t516;
    *(uint8_t*)0x7fff001fee1c = t517;
    *(uint8_t*)0x7fff001fee1b = t518;
    *(uint8_t*)0x7fff001fee1a = t519;
    *(uint8_t*)0x7fff001fee19 = t520;
    *(uint64_t*)0x7fff001fee18 = t24;

    // 0x1420321d2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffffffe000007fff;

    // 0x14203225c: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v4266;

    // 0x1420322ed: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4581;

    // 0x142032312: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t521;
    *(uint8_t*)0x7fff001fed46 = t522;
    *(uint8_t*)0x7fff001fed45 = t523;
    *(uint8_t*)0x7fff001fed44 = t524;
    *(uint8_t*)0x7fff001fed43 = t525;
    *(uint8_t*)0x7fff001fed42 = t526;
    *(uint8_t*)0x7fff001fed41 = t527;
    *(uint64_t*)0x7fff001fed40 = v4641;

    // 0x142032375: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14203237f: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420323a9: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420323b4: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420323c5: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420323d3: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14203244c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420324ba: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x1bac;

    // 0x1420324c0: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5308;

    // 0x1420324c8: cmp ax, di
    *(bytes<0>*)<sym> = 0x897;

    // 0x1420324ce: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5348;

    // 0x1420324e0: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420324e6: mov dword ptr [rbp - 0x38], r14d
    *(uint32_t*)0x7fff001fedf8 = 0x30ee;

    // 0x1420324ed: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142032500: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v5419;

    // 0x142032562: cmp r15w, di
    *(bytes<0>*)<sym> = 0xd77e;

    // 0x142032573: cmp r15w, cx
    *(bytes<0>*)<sym> = 0xe800;

    // 0x14203257f: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1420325a3: mov dword ptr [rbp - 0xd0], edi
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1420325c7: cmp word ptr [rbp - 0x18], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420325d0: mov dword ptr [rbp - 0x34], edx
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x14203260f: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5818;

    // 0x142032642: mov dword ptr [rbp - 0xb8], r10d
    *(uint32_t*)0x7fff001fed78 = 0x2b12;

    // 0x14203264c: mov dword ptr [rbp - 0xc8], r12d
    *(uint32_t*)0x7fff001fed68 = 0x31d0;

    // 0x142032655: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0xd88;

    // 0x14203265b: cmp word ptr [rbp - 0x18], r12w
    *(bytes<0>*)<sym> = 0xe9dc;

    // 0x14203267c: cmp word ptr [rbp - 0x38], ax
    *(bytes<0>*)<sym> = 0xfa1e;

    // 0x142032686: test r9w, r9w
    *(bytes<0>*)<sym> = 0x5e2;

    // 0x1420326a1: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0xfe3f;

    // 0x1420326c2: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x1e1d;

    // 0x1420326d8: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x21e3;

    // 0x1420326f7: cmp di, word ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x142032708: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x17e6;

    // 0x14203270f: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x17e6;

    // 0x14203275f: cmp r11w, word ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0xdbb8;

    // 0x1420327a9: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xfff9;

    // 0x1420327b1: test si, si
    *(bytes<0>*)<sym> = 0x7;

    // 0x1420327c8: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x142032839: cmp bx, di
    *(bytes<0>*)<sym> = 0xfd51;

    // 0x142032852: cmp di, r8w
    *(bytes<0>*)<sym> = 0xfee0;

    // 0x142032892: cmp r9w, cx
    *(bytes<0>*)<sym> = 0xc700;

    // 0x1420328af: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0xff6c;

    // 0x1420328b8: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x794;

    // 0x14203290e: cmp rsi, rcx
    *(bytes<0>*)<sym> = v6990;

    // 0x142032969: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t528;
    *(uint8_t*)0x7fff001fedde = t529;
    *(uint8_t*)0x7fff001feddd = t530;
    *(uint8_t*)0x7fff001feddc = t531;
    *(uint8_t*)0x7fff001feddb = t532;
    *(uint8_t*)0x7fff001fedda = t533;
    *(uint8_t*)0x7fff001fedd9 = t534;
    *(uint64_t*)0x7fff001fedd8 = v7107;

    // 0x142032971: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t535;
    *(uint8_t*)0x7fff001fede6 = t536;
    *(uint8_t*)0x7fff001fede5 = t537;
    *(uint8_t*)0x7fff001fede4 = t538;
    *(uint8_t*)0x7fff001fede3 = t539;
    *(uint8_t*)0x7fff001fede2 = t540;
    *(uint8_t*)0x7fff001fede1 = t541;
    *(uint64_t*)0x7fff001fede0 = v7122;

    // 0x142032990: cmp si, dx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1420329a5: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420329ed: mov ecx, esi
    *(bytes<0>*)<sym> = t542;

    // 0x142032a18: mov ecx, esi
    *(bytes<0>*)<sym> = t543;

    // 0x142032a4e: mov ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x142032a5d: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t545;
    *(uint8_t*)0x7fff001fed4e = t546;
    *(uint8_t*)0x7fff001fed4d = t547;
    *(uint8_t*)0x7fff001fed4c = t548;
    *(uint8_t*)0x7fff001fed4b = t549;
    *(uint8_t*)0x7fff001fed4a = t550;
    *(uint8_t*)0x7fff001fed49 = t551;
    *(uint64_t*)0x7fff001fed48 = v7451;

    // 0x142032a80: cmp r9, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x142032a87: mov r11d, esi
    *(bytes<0>*)<sym> = t553;

    // 0x142032a8a: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = t553;

    // 0x142032ab0: mov ecx, esi
    *(bytes<0>*)<sym> = t554;

    // 0x142032acb: cmp r10, rcx
    *(bytes<0>*)<sym> = t555;

    // 0x142032ad2: mov r14d, esi
    *(bytes<0>*)<sym> = t556;

    // 0x142032ad5: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = t556;

    // 0x142032afb: mov ecx, esi
    *(bytes<0>*)<sym> = t557;

    // 0x142032b0d: and r12d, r11d
    *(bytes<0>*)<sym> = t558;

    // 0x142032b1c: cmp r10, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x142032b22: mov dword ptr [rbp - 0xe0], ebx
    *(uint32_t*)0x7fff001fed50 = t560;

    // 0x142032c08: and r12d, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x142032c0b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t562;
    *(uint8_t*)0x7fff001fedc6 = t563;
    *(uint8_t*)0x7fff001fedc5 = t564;
    *(uint8_t*)0x7fff001fedc4 = t565;
    *(uint8_t*)0x7fff001fedc3 = t566;
    *(uint8_t*)0x7fff001fedc2 = t567;
    *(uint8_t*)0x7fff001fedc1 = t568;
    *(uint64_t*)0x7fff001fedc0 = v7961;

    // 0x142032c22: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142032c36: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8025;

    // 0x142032c69: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x39;
    *(uint8_t*)0x7fff001fed46 = 0x53;
    *(uint8_t*)0x7fff001fed45 = 0xf5;
    *(uint8_t*)0x7fff001fed44 = 0x71;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0x23;
    *(uint64_t*)0x7fff001fed40 = v8098;

    // 0x142032ccc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9b = 0xa9;
    *(uint8_t*)0x7fff001fed9a = 0x40;
    *(uint8_t*)0x7fff001fed99 = 0xe6;
    *(uint64_t*)0x7fff001fed98 = v8207;

    // 0x142032ce1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8229;

    // 0x142032cf6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8257;

    // 0x142032d3e: mov ecx, edx
    *(bytes<0>*)<sym> = t569;

    // 0x142032d6e: mov ecx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x142032d93: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8436;

    // 0x142032d9e: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v8454;

    // 0x142032db5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t571;
    *(uint8_t*)0x7fff001fed66 = t572;
    *(uint8_t*)0x7fff001fed65 = t573;
    *(uint8_t*)0x7fff001fed64 = t574;
    *(uint8_t*)0x7fff001fed63 = t575;
    *(uint8_t*)0x7fff001fed62 = t576;
    *(uint8_t*)0x7fff001fed61 = t577;
    *(uint64_t*)0x7fff001fed60 = v8478;

    // 0x142032de9: mov ecx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x142032e05: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t579;
    *(uint8_t*)0x7fff001fed6e = t580;
    *(uint8_t*)0x7fff001fed6d = t581;
    *(uint8_t*)0x7fff001fed6c = t582;
    *(uint8_t*)0x7fff001fed6b = t583;
    *(uint8_t*)0x7fff001fed6a = t584;
    *(uint8_t*)0x7fff001fed69 = t585;
    *(uint64_t*)0x7fff001fed68 = v8567;

    // 0x142032e3b: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x142032e48: mov dword ptr [rdx + rcx], r13d
    *(uint8_t*)0x7fff001feccb = 0x61;
    *(uint8_t*)0x7fff001fecca = 0xe5;
    *(uint8_t*)0x7fff001fecc9 = 0x39;
    *(uint8_t*)0x7fff001fecc8 = 0xa4;
    *(uint32_t*)0x7fff001fecc8 = 0x61e539a4;

    // 0x142032e56: mov ecx, r14d
    *(bytes<0>*)<sym> = t587;

    // 0x142032e68: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t588;
    *(uint8_t*)0x7fff001fed76 = t589;
    *(uint8_t*)0x7fff001fed75 = t590;
    *(uint8_t*)0x7fff001fed74 = t591;
    *(uint8_t*)0x7fff001fed73 = t592;
    *(uint8_t*)0x7fff001fed72 = t593;
    *(uint8_t*)0x7fff001fed71 = t594;
    *(uint64_t*)0x7fff001fed70 = v8679;

    // 0x142032e72: mov byte ptr [rbp - 0x34], bl
    *(uint8_t*)0x7fff001fedfc = t595;
    *(uint8_t*)0x7fff001fedfc = t595;

    // 0x142032e7e: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142032e83: movzx ecx, cl
    *(bytes<0>*)<sym> = t596;
    *(bytes<0>*)<sym> = t597;

    // 0x142032e95: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8751;

    // 0x142032edf: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v8843;

    // 0x142032ef1: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v8862;

    // 0x142032f27: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v8932;

    // 0x142032fc9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9117;

    // 0x142032fe0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb58fc42355594d32;

    // 0x142032fe7: mov dword ptr [rbp - 0x3c], esi
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x14203302f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x97322002ef50916b;

    // 0x142033036: mov dword ptr [rbp - 0x30], r14d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142033077: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x63162bead90dfedd;

    // 0x142033082: mov dword ptr [rbp - 0x2c], edx
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x142033101: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v9356;

    // 0x142033112: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t598;
    *(uint8_t*)0x7fff001fedee = t599;
    *(uint8_t*)0x7fff001feded = t600;
    *(uint8_t*)0x7fff001fedec = t601;
    *(uint8_t*)0x7fff001fedeb = t602;
    *(uint8_t*)0x7fff001fedea = t603;
    *(uint8_t*)0x7fff001fede9 = t604;
    *(uint64_t*)0x7fff001fede8 = v9534;

    // 0x1420331f7: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v9542;

    // 0x1420331fa: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v9619;

    // 0x1420331fe: mov qword ptr [rsi + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v9697;

    // 0x142033222: movzx eax, al
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x14203322f: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t621;
    *(uint8_t*)0x7fff001fefb6 = t622;
    *(uint8_t*)0x7fff001fefb5 = t623;
    *(uint8_t*)0x7fff001fefb4 = t624;
    *(uint8_t*)0x7fff001fefb3 = t625;
    *(uint8_t*)0x7fff001fefb2 = t626;
    *(uint8_t*)0x7fff001fefb1 = t627;
    *(uint64_t*)0x7fff001fefb0 = v9875;

    // 0x14203324a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t628;
    *(uint8_t*)0x7fff001fedd6 = t629;
    *(uint8_t*)0x7fff001fedd5 = t630;
    *(uint8_t*)0x7fff001fedd4 = t631;
    *(uint8_t*)0x7fff001fedd3 = t632;
    *(uint8_t*)0x7fff001fedd2 = t633;
    *(uint8_t*)0x7fff001fedd1 = t634;
    *(uint64_t*)0x7fff001fedd0 = v9904;

    // 0x14203324e: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t553;

    // 0x142033251: and eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t635;

    // 0x142033257: and eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t636;

    // 0x14203325a: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t637;
    *(uint8_t*)0x7fff001fee12 = t638;
    *(uint8_t*)0x7fff001fee11 = t639;
    *(uint32_t*)0x7fff001fee10 = v9934;

    // 0x142033270: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1420332a5: movzx edi, dil
    *(bytes<0>*)<sym> = t640;
    *(bytes<0>*)<sym> = t641;

    // 0x1420332ec: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v10103;

    // 0x142033311: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v10154;

    // 0x1420333dc: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v10388;

    // 0x1420333ee: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v10415;

    // 0x142033414: sub esi, r8d
    *(bytes<0>*)<sym> = t642;

    // 0x142033417: imul esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t643;

    // 0x14203341b: add esi, r8d
    *(bytes<0>*)<sym> = t644;

    // 0x142033423: sub edi, esi
    *(bytes<0>*)<sym> = t645;

    // 0x14203342c: sub edx, esi
    *(bytes<0>*)<sym> = t646;

    // 0x14203342e: sub edx, edi
    *(bytes<0>*)<sym> = t647;

    // 0x142033430: mov eax, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x142033432: sub eax, esi
    *(bytes<0>*)<sym> = t649;

    // 0x142033434: add esi, edi
    *(bytes<0>*)<sym> = t650;

    // 0x142033436: sub eax, edi
    *(bytes<0>*)<sym> = t651;

    // 0x142033447: sub edx, esi
    *(bytes<0>*)<sym> = t652;

    // 0x14203345d: mov dword ptr [rsi + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t653;
    *(uint8_t*)0x7fff001fefda = t654;
    *(uint8_t*)0x7fff001fefd9 = t655;
    *(uint32_t*)0x7fff001fefd8 = v10527;

    // 0x14203346f: sub edx, r8d
    *(bytes<0>*)<sym> = t656;

    // 0x142033472: imul edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t657;

    // 0x142033476: add edx, r8d
    *(bytes<0>*)<sym> = t658;

    // 0x14203347e: sub eax, edx
    *(bytes<0>*)<sym> = t659;

    // 0x14203348c: sub r13d, edx
    *(bytes<0>*)<sym> = t660;

    // 0x14203348f: sub r13d, eax
    *(bytes<0>*)<sym> = t661;

    // 0x14203349a: sub ecx, edx
    *(bytes<0>*)<sym> = t662;

    // 0x14203349c: add edx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x14203349e: sub ecx, eax
    *(bytes<0>*)<sym> = t664;

    // 0x1420334ab: sub eax, edx
    *(bytes<0>*)<sym> = t665;

    // 0x1420334ba: mov dword ptr [rsi + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = t666;
    *(uint8_t*)0x7fff001fefde = t667;
    *(uint8_t*)0x7fff001fefdd = t668;
    *(uint8_t*)0x7fff001fefdc = t669;
    *(uint32_t*)0x7fff001fefdc = v10720;

    // 0x1420334d8: mov dword ptr [rsi + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x5deba2de;

    // 0x1420334f6: mov dword ptr [rsi + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0xe5530e7b;

    // 0x142033507: mov dword ptr [rsi + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0x391a41e6;

    // 0x14203351c: mov dword ptr [rsi + 0x1ac], eax
    *(uint32_t*)0x7fff001fefec = 0xda721d42;

    // 0x142033528: mov dword ptr [rsi + 0x1b0], r9d
    *(uint32_t*)0x7fff001feff0 = 0x5b78380b;

    // 0x142033533: mov dword ptr [rsi + 0x1b4], r15d
    *(uint32_t*)0x7fff001feff4 = 0xc3156036;

    // 0x141a5498b: push rbp
    *(uint8_t*)0x7fff001fee37 = t670;
    *(uint8_t*)0x7fff001fee36 = t671;
    *(uint8_t*)0x7fff001fee35 = t672;
    *(uint8_t*)0x7fff001fee34 = t673;
    *(uint8_t*)0x7fff001fee33 = t674;
    *(uint8_t*)0x7fff001fee32 = t675;
    *(uint8_t*)0x7fff001fee31 = t676;
    *(uint64_t*)0x7fff001fee30 = v11162;

    // 0x141a5499a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t677;
    *(uint8_t*)0x7fff001fed4e = t678;
    *(uint8_t*)0x7fff001fed4d = t679;
    *(uint8_t*)0x7fff001fed4c = t680;
    *(uint8_t*)0x7fff001fed4b = t681;
    *(uint8_t*)0x7fff001fed4a = t682;
    *(uint8_t*)0x7fff001fed49 = t683;
    *(uint64_t*)0x7fff001fed48 = v11189;

    // 0x141a549a6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t684;
    *(uint8_t*)0x7fff001fee06 = t685;
    *(uint8_t*)0x7fff001fee05 = t686;
    *(uint8_t*)0x7fff001fee04 = t687;
    *(uint8_t*)0x7fff001fee03 = t688;
    *(uint8_t*)0x7fff001fee02 = t689;
    *(uint8_t*)0x7fff001fee01 = t690;
    *(uint64_t*)0x7fff001fee00 = v11202;

    // 0x141a549af: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t691;
    *(uint8_t*)0x7fff001fedf6 = t692;
    *(uint8_t*)0x7fff001fedf5 = t693;
    *(uint8_t*)0x7fff001fedf4 = t694;
    *(uint8_t*)0x7fff001fedf3 = t695;
    *(uint8_t*)0x7fff001fedf2 = t696;
    *(uint8_t*)0x7fff001fedf1 = t697;
    *(uint64_t*)0x7fff001fedf0 = v11215;

    // 0x141a549bb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t698;
    *(uint8_t*)0x7fff001feda6 = t699;
    *(uint8_t*)0x7fff001feda5 = t700;
    *(uint8_t*)0x7fff001feda4 = t701;
    *(uint8_t*)0x7fff001feda3 = t702;
    *(uint8_t*)0x7fff001feda2 = t703;
    *(uint8_t*)0x7fff001feda1 = t704;
    *(uint64_t*)0x7fff001feda0 = v11228;

    // 0x141a549de: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2218ab257d4c2eb7;

    // 0x141a549e5: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v11262;

    // 0x141a549f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2218ab257d4c2eb8;

    // 0x141a54a3e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v11339;

    // 0x141a54a4d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11352;

    // 0x141a54a5c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t705;
    *(uint8_t*)0x7fff001fecfe = t706;
    *(uint8_t*)0x7fff001fecfd = t707;
    *(uint8_t*)0x7fff001fecfc = t708;
    *(uint8_t*)0x7fff001fecfb = t709;
    *(uint8_t*)0x7fff001fecfa = t710;
    *(uint8_t*)0x7fff001fecf9 = t711;
    *(uint64_t*)0x7fff001fecf8 = v11365;

    // 0x141a54a6b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t712;
    *(uint8_t*)0x7fff001fecf6 = t713;
    *(uint8_t*)0x7fff001fecf5 = t714;
    *(uint8_t*)0x7fff001fecf4 = t715;
    *(uint8_t*)0x7fff001fecf3 = t716;
    *(uint8_t*)0x7fff001fecf2 = t717;
    *(uint8_t*)0x7fff001fecf1 = t718;
    *(uint64_t*)0x7fff001fecf0 = v11378;

    // 0x141a54a7a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t719;
    *(uint8_t*)0x7fff001fece6 = t720;
    *(uint8_t*)0x7fff001fece5 = t721;
    *(uint8_t*)0x7fff001fece4 = t722;
    *(uint8_t*)0x7fff001fece3 = t723;
    *(uint8_t*)0x7fff001fece2 = t724;
    *(uint8_t*)0x7fff001fece1 = t725;
    *(uint64_t*)0x7fff001fece0 = v11391;

    // 0x141a54a89: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = v10798;
    *(uint8_t*)0x7fff001fecee = v10799;
    *(uint8_t*)0x7fff001feced = v10800;
    *(uint8_t*)0x7fff001fecec = v10801;
    *(uint8_t*)0x7fff001feceb = v10613;
    *(uint8_t*)0x7fff001fecea = v10614;
    *(uint8_t*)0x7fff001fece9 = v10615;
    *(uint64_t*)0x7fff001fece8 = v11404;

    // 0x141a54a98: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xe5;
    *(uint8_t*)0x7fff001fed5e = 0x53;
    *(uint8_t*)0x7fff001fed5d = 0xe;
    *(uint8_t*)0x7fff001fed5c = 0x7b;
    *(uint8_t*)0x7fff001fed5b = 0x5d;
    *(uint8_t*)0x7fff001fed5a = 0xeb;
    *(uint8_t*)0x7fff001fed59 = 0xa2;
    *(uint64_t*)0x7fff001fed58 = v11417;

    // 0x141a54aa7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0x72;
    *(uint8_t*)0x7fff001fed75 = 0x1d;
    *(uint8_t*)0x7fff001fed74 = 0x42;
    *(uint8_t*)0x7fff001fed73 = 0x39;
    *(uint8_t*)0x7fff001fed72 = 0x1a;
    *(uint8_t*)0x7fff001fed71 = 0x41;
    *(uint64_t*)0x7fff001fed70 = v11430;

    // 0x141a54ac5: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54adc: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54b31: mov word ptr [r10 + r8], di
    *(uint8_t*)0x3d1 = 0x0;
    *(uint8_t*)0x3d0 = 0x0;
    *(uint16_t*)0x3d0 = 0x0;

    // 0x141a54b71: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x257 = 0x0;
    *(uint8_t*)0x256 = 0x5c;
    *(uint8_t*)0x255 = 0x0;
    *(uint8_t*)0x254 = 0x3f;
    *(uint8_t*)0x253 = 0x0;
    *(uint8_t*)0x252 = 0x3f;
    *(uint8_t*)0x251 = 0x0;
    *(uint64_t*)0x250 = v11651;

    // 0x141a54bab: mov word ptr [rsi + r8], di
    *(uint8_t*)0x259 = 0x0;
    *(uint8_t*)0x258 = 0x0;
    *(uint16_t*)0x258 = 0x0;

    // 0x141a54bba: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v11333;

    // 0x141a54bc2: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x49;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x9c;
    *(uint8_t*)0x7fff001fed64 = 0xa7;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0x56;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v11744;

    // 0x141a54be4: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4d77a026a1e60819;

    // 0x141a54beb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v11782;

    // 0x141a54bfc: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4d77a026a1e6081a;

    // 0x141a54c03: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11812;

    // 0x141a54c3f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v11705;

    // 0x141a54c50: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11901;

    // 0x141a54c5d: cmp ebx, 0x1a
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54c76: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54cc0: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xc3;
    *(uint8_t*)0x7fff001fedee = 0x15;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x36;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0x78;
    *(uint8_t*)0x7fff001fede9 = 0x38;
    *(uint64_t*)0x7fff001fede8 = v11243;

    // 0x141a54d2f: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v10961;

    // 0x141a54d78: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12125;

    // 0x141a54d92: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141a54da8: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v12261;

    // 0x141a54e01: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4f415bca0193e8f4;

    // 0x141a54e2c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12472;

    // 0x141a54f05: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12747;

    // 0x141a54f9e: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12853;

    // 0x141a54fdb: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v13004;

    // 0x141a55028: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcd84037ad8d6fd06;

    // 0x141a550ab: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13260;

    // 0x141a550bf: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13186;

    // 0x141a550e6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13334;

    // 0x141a55135: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13427;

    // 0x141a55184: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ad405c23b34aab8;

    // 0x141a5518b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13535;

    // 0x141a551a0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13554;

    // 0x141a551d6: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xae;
    *(uint8_t*)0x7fff001fed16 = 0x98;
    *(uint8_t*)0x7fff001fed15 = 0x8c;
    *(uint8_t*)0x7fff001fed14 = 0xe8;
    *(uint8_t*)0x7fff001fed13 = 0x91;
    *(uint8_t*)0x7fff001fed12 = 0xa1;
    *(uint8_t*)0x7fff001fed11 = 0x13;
    *(uint64_t*)0x7fff001fed10 = v13627;

    // 0x141a5521e: mov ecx, esi
    *(bytes<0>*)<sym> = t726;

    // 0x141a5524d: mov ecx, esi
    *(bytes<0>*)<sym> = t727;

    // 0x141a5528c: mov ecx, esi
    *(bytes<0>*)<sym> = t728;

    // 0x141a552af: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v13873;

    // 0x141a552e1: mov ecx, esi
    *(bytes<0>*)<sym> = t729;

    // 0x141a552fa: cmp r15, rcx
    *(bytes<0>*)<sym> = t730;

    // 0x141a55306: movzx ecx, r9b
    *(bytes<0>*)<sym> = t731;
    *(bytes<0>*)<sym> = t732;

    // 0x141a5530a: and esi, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x141a5530f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t734;
    *(uint8_t*)0x7fff001fee26 = t735;
    *(uint8_t*)0x7fff001fee25 = t736;
    *(uint8_t*)0x7fff001fee24 = t737;
    *(uint8_t*)0x7fff001fee23 = t738;
    *(uint8_t*)0x7fff001fee22 = t739;
    *(uint8_t*)0x7fff001fee21 = t740;
    *(uint64_t*)0x7fff001fee20 = v13986;

    // 0x141a55336: mov ecx, esi
    *(bytes<0>*)<sym> = t741;

    // 0x141a55345: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t742;
    *(uint8_t*)0x7fff001fed1e = t743;
    *(uint8_t*)0x7fff001fed1d = t744;
    *(uint8_t*)0x7fff001fed1c = t745;
    *(uint8_t*)0x7fff001fed1b = t746;
    *(uint8_t*)0x7fff001fed1a = t747;
    *(uint8_t*)0x7fff001fed19 = t748;
    *(uint64_t*)0x7fff001fed18 = v14062;

    // 0x141a55366: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v14080;

    // 0x141a553a0: mov ecx, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x141a553b6: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xcf;
    *(uint8_t*)0x7fff001fed36 = 0x45;
    *(uint8_t*)0x7fff001fed35 = 0xae;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x9b;
    *(uint8_t*)0x7fff001fed31 = 0xa0;
    *(uint64_t*)0x7fff001fed30 = v14199;

    // 0x141a553ca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14228;

    // 0x141a553d2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t750;
    *(uint8_t*)0x7fff001fedde = t751;
    *(uint8_t*)0x7fff001feddd = t752;
    *(uint8_t*)0x7fff001feddc = t753;
    *(uint8_t*)0x7fff001feddb = t754;
    *(uint8_t*)0x7fff001fedda = t755;
    *(uint8_t*)0x7fff001fedd9 = t756;
    *(uint64_t*)0x7fff001fedd8 = v14241;

    // 0x141a55414: mov ecx, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x141a55417: mov edi, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x141a55447: mov ecx, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x141a55463: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14413;

    // 0x141a5547a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1d4c424764d153f4;

    // 0x141a554c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfd3f6717f32a89c6;

    // 0x141a5550a: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v14601;

    // 0x141a55524: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4f157168081299b8;

    // 0x141a5558e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t757;
    *(uint8_t*)0x7fff001fedc6 = t758;
    *(uint8_t*)0x7fff001fedc5 = t759;
    *(uint8_t*)0x7fff001fedc4 = t760;
    *(uint8_t*)0x7fff001fedc3 = t761;
    *(uint8_t*)0x7fff001fedc2 = t762;
    *(uint8_t*)0x7fff001fedc1 = t763;
    *(uint64_t*)0x7fff001fedc0 = v14775;

    // 0x141a555b2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14702;

    // 0x141a555bd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t764;
    *(uint8_t*)0x7fff001fee1e = t765;
    *(uint8_t*)0x7fff001fee1d = t766;
    *(uint8_t*)0x7fff001fee1c = t767;
    *(uint8_t*)0x7fff001fee1b = t768;
    *(uint8_t*)0x7fff001fee1a = t769;
    *(uint8_t*)0x7fff001fee19 = t770;
    *(uint64_t*)0x7fff001fee18 = v14861;

    // 0x141a555f0: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14900;

    // 0x141a555f7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14909;

    // 0x141a55653: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t771;
    *(uint8_t*)0x7fff001fedd6 = t772;
    *(uint8_t*)0x7fff001fedd5 = t773;
    *(uint8_t*)0x7fff001fedd4 = t774;
    *(uint8_t*)0x7fff001fedd3 = t775;
    *(uint8_t*)0x7fff001fedd2 = t776;
    *(uint8_t*)0x7fff001fedd1 = t777;
    *(uint64_t*)0x7fff001fedd0 = v15044;

    // 0x141a5565a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15063;

    // 0x141a5566d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141a55687: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141a5568a: cmp al, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a556b2: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a556d6: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141a556dc: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a55755: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x6d;
    *(uint8_t*)0x7fff001fedf6 = 0x4a;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0xe5;
    *(uint8_t*)0x7fff001fedf3 = 0x6a;
    *(uint8_t*)0x7fff001fedf2 = 0x2c;
    *(uint8_t*)0x7fff001fedf1 = 0xec;
    *(uint64_t*)0x7fff001fedf0 = v15398;

    // 0x141a5579a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t778;
    *(uint8_t*)0x7fff001feda6 = t779;
    *(uint8_t*)0x7fff001feda5 = t780;
    *(uint8_t*)0x7fff001feda4 = t781;
    *(uint8_t*)0x7fff001feda3 = t782;
    *(uint8_t*)0x7fff001feda2 = t783;
    *(uint8_t*)0x7fff001feda1 = t784;
    *(uint64_t*)0x7fff001feda0 = v15491;

    // 0x141a557c7: cmp byte ptr [rbp - 2], bl
    *(bytes<0>*)<sym> = 0xec;

    // 0x141a557eb: cmp byte ptr [rbp - 3], r8b
    *(bytes<0>*)<sym> = 0xf5;

    // 0x141a557f3: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x141a55821: cmp byte ptr [rbp - 0x58], r10b
    *(bytes<0>*)<sym> = 0xe9;

    // 0x141a55830: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t785;
    *(uint8_t*)0x7fff001fee46 = t786;
    *(uint8_t*)0x7fff001fee45 = t787;
    *(uint8_t*)0x7fff001fee44 = t788;
    *(uint8_t*)0x7fff001fee43 = t789;
    *(uint8_t*)0x7fff001fee42 = t790;
    *(uint8_t*)0x7fff001fee41 = t791;
    *(uint64_t*)0x7fff001fee40 = v15733;

    // 0x141a5583a: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v15746;

    // 0x141a55842: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t792;
    *(uint8_t*)0x7fff001fee76 = t793;
    *(uint8_t*)0x7fff001fee75 = t794;
    *(uint8_t*)0x7fff001fee74 = t795;
    *(uint8_t*)0x7fff001fee73 = t796;
    *(uint8_t*)0x7fff001fee72 = t797;
    *(uint8_t*)0x7fff001fee71 = t798;
    *(uint64_t*)0x7fff001fee70 = v15759;

    // 0x141a55849: test r12b, 0x1f
    *(bytes<0>*)<sym> = 0x17;

    // 0x141a558c3: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t799;
    *(uint8_t*)0x7fff001feece = t800;
    *(uint8_t*)0x7fff001feecd = t801;
    *(uint8_t*)0x7fff001feecc = t802;
    *(uint8_t*)0x7fff001feecb = t803;
    *(uint8_t*)0x7fff001feeca = t804;
    *(uint8_t*)0x7fff001feec9 = t805;
    *(uint64_t*)0x7fff001feec8 = v15921;

    // 0x141a55907: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t806;
    *(uint8_t*)0x7fff001feeee = t807;
    *(uint8_t*)0x7fff001feeed = t808;
    *(uint8_t*)0x7fff001feeec = t809;
    *(uint8_t*)0x7fff001feeeb = t810;
    *(uint8_t*)0x7fff001feeea = t811;
    *(uint8_t*)0x7fff001feee9 = t812;
    *(uint64_t*)0x7fff001feee8 = v15993;

    // 0x141a5595a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t813;
    *(uint8_t*)0x7fff001fede6 = t814;
    *(uint8_t*)0x7fff001fede5 = t815;
    *(uint8_t*)0x7fff001fede4 = t816;
    *(uint8_t*)0x7fff001fede3 = t738;
    *(uint8_t*)0x7fff001fede2 = t739;
    *(uint8_t*)0x7fff001fede1 = t740;
    *(uint64_t*)0x7fff001fede0 = v16056;

    // 0x141a5598f: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t817;
    *(uint8_t*)0x7fff001fef36 = t818;
    *(uint8_t*)0x7fff001fef35 = t819;
    *(uint8_t*)0x7fff001fef34 = t820;
    *(uint8_t*)0x7fff001fef33 = t821;
    *(uint8_t*)0x7fff001fef32 = t822;
    *(uint8_t*)0x7fff001fef31 = t823;
    *(uint64_t*)0x7fff001fef30 = v16147;

    // 0x141a559a7: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t824;
    *(uint8_t*)0x7fff001fef46 = t825;
    *(uint8_t*)0x7fff001fef45 = t826;
    *(uint8_t*)0x7fff001fef44 = t827;
    *(uint8_t*)0x7fff001fef43 = t828;
    *(uint8_t*)0x7fff001fef42 = t829;
    *(uint8_t*)0x7fff001fef41 = t830;
    *(uint64_t*)0x7fff001fef40 = v16180;

    // 0x141a55a45: mov qword ptr [r11 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t831;
    *(uint8_t*)0x7fff001fef96 = t832;
    *(uint8_t*)0x7fff001fef95 = t833;
    *(uint8_t*)0x7fff001fef94 = t834;
    *(uint8_t*)0x7fff001fef93 = t835;
    *(uint8_t*)0x7fff001fef92 = t836;
    *(uint8_t*)0x7fff001fef91 = t837;
    *(uint64_t*)0x7fff001fef90 = v16369;

    // 0x141a55a8b: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t838;
    *(uint8_t*)0x7fff001fefb6 = t839;
    *(uint8_t*)0x7fff001fefb5 = t840;
    *(uint8_t*)0x7fff001fefb4 = t841;
    *(uint8_t*)0x7fff001fefb3 = t842;
    *(uint8_t*)0x7fff001fefb2 = t843;
    *(uint8_t*)0x7fff001fefb1 = t844;
    *(uint64_t*)0x7fff001fefb0 = v16470;

    // 0x141a55b1b: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t845;
    *(uint8_t*)0x7fff001fefde = t846;
    *(uint8_t*)0x7fff001fefdd = t847;
    *(uint8_t*)0x7fff001fefdc = t848;
    *(uint8_t*)0x7fff001fefdb = t849;
    *(uint8_t*)0x7fff001fefda = t850;
    *(uint8_t*)0x7fff001fefd9 = t851;
    *(uint64_t*)0x7fff001fefd8 = v16645;

    // 0x141a55b74: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t852;
    *(uint8_t*)0x7fff001fefe6 = t853;
    *(uint8_t*)0x7fff001fefe5 = t854;
    *(uint8_t*)0x7fff001fefe4 = t855;
    *(uint8_t*)0x7fff001fefe3 = t856;
    *(uint8_t*)0x7fff001fefe2 = t857;
    *(uint8_t*)0x7fff001fefe1 = t858;
    *(uint64_t*)0x7fff001fefe0 = v16748;

    // 0x141a55bda: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t859;
    *(uint8_t*)0x7fff001fefee = t860;
    *(uint8_t*)0x7fff001fefed = t861;
    *(uint8_t*)0x7fff001fefec = t862;
    *(uint8_t*)0x7fff001fefeb = t863;
    *(uint8_t*)0x7fff001fefea = t864;
    *(uint8_t*)0x7fff001fefe9 = t865;
    *(uint64_t*)0x7fff001fefe8 = v16863;

    // 0x141a55be8: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t866;
    *(uint8_t*)0x7fff001feff6 = t867;
    *(uint8_t*)0x7fff001feff5 = t868;
    *(uint8_t*)0x7fff001feff4 = t869;
    *(uint8_t*)0x7fff001feff3 = t870;
    *(uint8_t*)0x7fff001feff2 = t871;
    *(uint8_t*)0x7fff001feff1 = t872;
    *(uint64_t*)0x7fff001feff0 = v16882;

    // 0x14042a09f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14042a0a4;

    // 0x14042a0ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14042a0b0;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t873;
    *(uint8_t*)0x7fff001feff6 = t874;
    *(uint8_t*)0x7fff001feff5 = t875;
    *(uint8_t*)0x7fff001feff4 = t876;
    *(uint8_t*)0x7fff001feff3 = t877;
    *(uint8_t*)0x7fff001feff2 = t878;
    *(uint8_t*)0x7fff001feff1 = t879;
    *(uint64_t*)0x7fff001feff0 = v17133;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t880;
    *(uint8_t*)0x7fff001fefee = t881;
    *(uint8_t*)0x7fff001fefed = t882;
    *(uint8_t*)0x7fff001fefec = t883;
    *(uint8_t*)0x7fff001fefeb = t884;
    *(uint8_t*)0x7fff001fefea = t885;
    *(uint8_t*)0x7fff001fefe9 = t886;
    *(uint64_t*)0x7fff001fefe8 = v17165;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t887;
    *(uint8_t*)0x7fff001fefe6 = t888;
    *(uint8_t*)0x7fff001fefe5 = t889;
    *(uint8_t*)0x7fff001fefe4 = t890;
    *(uint8_t*)0x7fff001fefe3 = t891;
    *(uint8_t*)0x7fff001fefe2 = t892;
    *(uint8_t*)0x7fff001fefe1 = t893;
    *(uint64_t*)0x7fff001fefe0 = v17163;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60ce39e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
