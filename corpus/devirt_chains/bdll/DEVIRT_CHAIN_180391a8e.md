# Devirtualized pseudocode — chain bdll_180391a8e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180391a8e` |
| seed | `0x93bb0ed3fe193a5` |
| insns_emulated | `4872` |
| expected_insns | `2661` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd340` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2486 |
| raw mem_writes | 6464 |
| stmts after lifting | 4832 |
| constant-only writes before fold | 2994 |
| constant-only writes after fold  | 2994 |
| byte-stores coalesced | 253 |
| stmts killed by DCE | 2273 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd342
```

## CSE common sub-expressions

```
    t1 = (0x10 + v5486)
    t2 = (v5490 & v5488)
    t3 = (v5529 >> 0x25)
    t4 = zext<?>(v5548)
    t5 = (v5549 << 0x25)
    t6 = (v5557 | v5492)
    t7 = (v5564 - v4872)
    t8 = (v5621 - zext<?>(v5615))
    t9 = (v5741 ^ v5739)
   t10 = (v5743 * v5739)
   t11 = (v5754 >> 0x3c)
   t12 = (v5782 >> 0x20)
   t13 = zext<?>(v5793)
   t14 = (v5786 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
   t15 = (v5805 ^ v5803)
   t16 = (v5809 * v5803)
   t17 = (v5820 >> 0x3c)
   t18 = (v5829 >> 0x20)
   t19 = zext<?>(v5840)
   t20 = (v5833 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
   t21 = (v5796 ^ v5750)
   t22 = (v5850 * v5739)
   t23 = (v5843 ^ v5816)
   t24 = (v5861 * v5803)
   t25 = (v5857 ^ v5868)
   t26 = (v5881 ^ v5879)
   t27 = (v5883 * v5879)
   t28 = (v5894 >> 0x3c)
   t29 = (v5903 >> 0x20)
   t30 = zext<?>(v5914)
   t31 = (v5907 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
   t32 = (v5924 + v5872)
   t33 = (v5917 ^ v5890)
   t34 = (v5934 * v5879)
   t35 = (v5941 ^ v5868)
   t36 = (v5963 ^ v5965)
   t37 = (v5967 * v5965)
   t38 = (v5978 >> 0x3c)
   t39 = (v5987 >> 0x20)
   t40 = zext<?>(v5998)
   t41 = (v5991 >> (zext<64>(extract<7:0>(v5980)) & 0x3f))
   t42 = (v6008 ^ v5945)
   t43 = (v6001 ^ v5974)
   t44 = (v6017 * v5965)
   t45 = (v6024 ^ v5868)
   t46 = (v6035 ^ v6028)
   t47 = (v6037 | v6010)
   t48 = concat(0x0, ((v6056 == 1) ? 0x1 : 0x0))
   t49 = (v6062 ^ v6060)
   t50 = (v6064 * v6060)
   t51 = (v6075 >> 0x3c)
   t52 = (v6084 >> 0x20)
   t53 = zext<?>(v6095)
   t54 = (v6088 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t55 = (v6098 ^ v6071)
   t56 = (v6105 * v6060)
   t57 = (v6112 ^ v5868)
   t58 = concat(0x0, ((v6138 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v6188)
   t60 = (v5926 * v6189)
   t61 = (v6299 - v6273)
   t62 = (v6780 - v6787)
   t63 = (v6803 + v6795)
   t64 = (v7078 - v6904)
   t65 = (v7324 - v6904)
   t66 = (v7414 + v7360)
   t67 = (v7528 - v7520)
   t68 = (v7894 - v6904)
   t69 = (v7928 + v7920)
   t70 = (v7520 + v6419)
   t71 = (v7954 + v7946)
   t72 = (v8018 - v8016)
   t73 = (v8100 + v8016)
   t74 = (v8127 - v8134)
   t75 = (v8144 + v8136)
   t76 = (v8180 - v8187)
   t77 = (v8197 + v8189)
   t78 = (v8211 * v8134)
   t79 = -(v8134)
   t80 = (v8243 + v8253)
   t81 = (v8280 + v8272)
   t82 = (v8370 - v8372)
   t83 = (v8405 + v8372)
   t84 = (v8368 + zext<?>(v8598))
   t85 = -(zext<?>(v9185))
   t86 = (v9193 - zext<?>(v9223))
   t87 = (v9576 * v9578)
   t88 = (v9584 * v9578)
   t89 = (v9590 + v9586)
   t90 = (v9612 + v9604)
   t91 = (v9634 + v9626)
   t92 = (v9656 + v9648)
   t93 = (v9678 + v9670)
   t94 = (v9700 + v9692)
   t95 = (v9580 + v4120)
   t96 = (v9770 + v9762)
   t97 = (v9772 + v7968)
   t98 = -(v11257)
   t99 = -(zext<?>(v11272))
  t100 = (v11432 - v11255)
  t101 = -(zext<?>(v11436))
  t102 = (v11280 - zext<?>(v11486))
  t103 = (v11503 + zext<?>(v11524))
  t104 = zext<?>(v13344)
  t105 = zext<?>(v13347)
  t106 = (v13355 >> 0x1e)
  t107 = concat(0x0, ((v13375 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v13383)
  t109 = (v13392 << 0x1e)
  t110 = (v13348 | v13394)
  t111 = (v13408 >> 0x3c)
  t112 = concat(extract<63:8>(v13384), ((v13422 == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, (((v13375 == 1) ? 0x1 : 0x0) & ((v13422 == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, ((((v13375 == 1) ? 0x1 : 0x0) & ((v13422 == 1) ? 0x1 : 0x0)) + extract<7:0>(v13410)))
  t115 = (v13441 & v13401)
  t116 = zext<?>(v13451)
  t117 = (v13452 << 0x3c)
  t118 = (v13443 | v13454)
  t119 = (v13479 - v13461)
  t120 = -((v13357 + zext<?>(v13483)))
  t121 = (v13357 + zext<?>(v13513))
  t122 = -(v13531)
  t123 = -((v13357 + zext<?>(v13535)))
  t124 = (v13533 + v12670)
  t125 = (v13543 + zext<?>(v13555))
  t126 = (v13572 - zext<?>(v13616))
  t127 = (v13523 + zext<?>(v13640))
  t128 = (v13658 ^ v13654)
  t129 = (v13660 * v13654)
  t130 = (v13671 >> 0x3c)
  t131 = (v13689 >> 0x20)
  t132 = zext<?>(v13700)
  t133 = (v13693 >> (zext<64>(extract<7:0>(v13673)) & 0x3f))
  t134 = (v13733 ^ v13731)
  t135 = (v13735 * v13731)
  t136 = (v13746 >> 0x3c)
  t137 = (v13755 >> 0x20)
  t138 = zext<?>(v13766)
  t139 = (v13759 >> (zext<64>(extract<7:0>(v13748)) & 0x3f))
  t140 = (v13703 ^ v13667)
  t141 = (v13776 * v13654)
  t142 = (v13769 ^ v13742)
  t143 = (v13787 * v13731)
  t144 = (v13783 ^ v13794)
  t145 = (v13807 ^ v13805)
  t146 = (v13809 * v13805)
  t147 = (v13820 >> 0x3c)
  t148 = (v13829 >> 0x20)
  t149 = zext<?>(v13840)
  t150 = (v13833 >> (zext<64>(extract<7:0>(v13822)) & 0x3f))
  t151 = (v13850 + v13798)
  t152 = (v13843 ^ v13816)
  t153 = (v13860 * v13805)
  t154 = (v13867 ^ v13794)
  t155 = (v13880 ^ v13878)
  t156 = (v13882 * v13878)
  t157 = (v13893 >> 0x3c)
  t158 = (v13902 >> 0x20)
  t159 = zext<?>(v13913)
  t160 = (v13906 >> (zext<64>(extract<7:0>(v13895)) & 0x3f))
  t161 = (v13923 ^ v13871)
  t162 = (v13916 ^ v13889)
  t163 = (v13932 * v13878)
  t164 = (v13939 ^ v13794)
  t165 = (v13950 ^ v13943)
  t166 = (v13952 | v13925)
  t167 = concat(0x0, ((v13971 == 1) ? 0x1 : 0x0))
  t168 = (v13977 ^ v13975)
  t169 = (v13979 * v13975)
  t170 = (v13990 >> 0x3c)
  t171 = (v13999 >> 0x20)
  t172 = zext<?>(v14012)
  t173 = (v14005 >> (zext<64>(extract<7:0>(v13992)) & 0x3f))
  t174 = (v14015 ^ v14001)
  t175 = (v14022 * v13975)
  t176 = (v14029 ^ v13794)
  t177 = concat(0x0, ((v14048 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v14054)
  t179 = concat(extract<63:8>(v14033), 0x24)
  t180 = zext<?>(v14105)
  t181 = zext<?>(v14161)
  t182 = (v13852 * v14062)
  t183 = (v14217 - v14191)
  t184 = concat(extract<63:8>(v14191), 0x1)
  t185 = zext<?>(v14303)
  t186 = zext<?>(v14322)
  t187 = zext<?>(v14325)
  t188 = zext<?>(v14366)
  t189 = zext<?>(v14401)
  t190 = zext<?>(v14553)
  t191 = (v14620 - v14612)
  t192 = (v14630 + v14622)
  t193 = (v14644 - v14612)
  t194 = (v15083 - v14612)
  t195 = (v15114 + v15106)
  t196 = (v14612 + v11309)
  t197 = (v15148 + v15140)
  t198 = (v15196 - v15194)
  t199 = (v15277 + v15194)
  t200 = (v15365 - v15357)
  t201 = (v15375 + v15367)
  t202 = -(v15469)
  t203 = (v15494 - v15469)
  t204 = -((v15492 + zext<?>(v15536)))
  t205 = (v15552 + zext<?>(v15634))
  t206 = (v15703 - zext<?>(v15697))
  t207 = (v15642 + zext<?>(v15734))
  t208 = zext<?>(v15874)
  t209 = (v15882 + zext<?>(v15904))
  t210 = (v15949 + zext<?>(v15943))
  t211 = (v15951 - zext<?>(v15974))
  t212 = (v15922 + zext<?>(v16009))
  t213 = (v16045 + v11309)
  t214 = (v16047 + v14605)
  t215 = (v16076 * v16078)
  t216 = (v16084 * v16078)
  t217 = (v16090 + v16086)
  t218 = (v16112 + v16104)
  t219 = (v16134 + v16126)
  t220 = (v16156 + v16148)
  t221 = (v16080 + v11322)
  t222 = (v16210 + v16202)
  t223 = (v16212 + v15175)
  t224 = zext<?>(v16302)
  t225 = zext<?>(v16313)
  t226 = (v16420 * v16418)
  t227 = (v16426 >> 0x20)
  t228 = (v16435 >> 0x3c)
  t229 = (v16428 >> (zext<64>(extract<7:0>(v16437)) & 0x3f))
  t230 = (v16444 ^ v16422)
  t231 = (v16451 * v16418)
  t232 = (v16458 ^ v16416)
  t233 = (v16469 * v16462)
  t234 = -(v16471)
  t235 = (v16487 * v16462)
  t236 = -(v16489)
  t237 = (v16505 * v16462)
  t238 = -(v16507)
  t239 = (v16523 * v16462)
  t240 = -(v16525)
  t241 = (v16541 * v16462)
  t242 = (v16547 ^ v16416)
  t243 = (v16549 ^ v16543)
  t244 = (v16563 * v16462)
  t245 = (v16569 - v16565)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2056)
  t261 = extract<55:48>(v2056)
  t262 = extract<47:40>(v2056)
  t263 = extract<39:32>(v2056)
  t264 = extract<31:24>(v2056)
  t265 = extract<23:16>(v2056)
  t266 = extract<15:8>(v2056)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v2055)
  t282 = extract<55:48>(v2055)
  t283 = extract<47:40>(v2055)
  t284 = extract<39:32>(v2055)
  t285 = extract<31:24>(v2055)
  t286 = extract<23:16>(v2055)
  t287 = extract<15:8>(v2055)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2247)
  t303 = extract<55:48>(v2247)
  t304 = extract<47:40>(v2247)
  t305 = extract<39:32>(v2247)
  t306 = extract<31:24>(v2247)
  t307 = extract<23:16>(v2247)
  t308 = extract<15:8>(v2247)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = (v5492 - 0x10)
  t331 = (extract<31:0>(v5533) + zext<?>(v5542))
  t332 = extract<63:56>(v5564)
  t333 = extract<55:48>(v5564)
  t334 = extract<47:40>(v5564)
  t335 = extract<39:32>(v5564)
  t336 = extract<31:24>(v5564)
  t337 = extract<23:16>(v5564)
  t338 = extract<15:8>(v5564)
  t339 = extract<31:0>(v5756)
  t340 = extract<31:0>(v5822)
  t341 = extract<31:0>(v5896)
  t342 = extract<63:56>(v5807)
  t343 = extract<55:48>(v5807)
  t344 = extract<47:40>(v5807)
  t345 = extract<39:32>(v5807)
  t346 = extract<31:24>(v5807)
  t347 = extract<23:16>(v5807)
  t348 = extract<15:8>(v5807)
  t349 = extract<31:0>(v5980)
  t350 = extract<31:0>(v6077)
  t351 = (v6116 - v6123)
  t352 = (extract<31:0>(v6140) & extract<31:0>(v6058))
  t353 = extract<63:56>(v6189)
  t354 = extract<55:48>(v6189)
  t355 = extract<47:40>(v6189)
  t356 = extract<39:32>(v6189)
  t357 = extract<31:24>(v6188)
  t358 = extract<23:16>(v6188)
  t359 = extract<15:8>(v6188)
  t360 = extract<63:56>(v6273)
  t361 = extract<55:48>(v6273)
  t362 = extract<47:40>(v6273)
  t363 = extract<39:32>(v6273)
  t364 = extract<31:24>(v6273)
  t365 = extract<23:16>(v6273)
  t366 = extract<15:8>(v6273)
  t367 = extract<63:56>(v6432)
  t368 = extract<55:48>(v6432)
  t369 = extract<47:40>(v6432)
  t370 = extract<39:32>(v6432)
  t371 = extract<31:24>(v6432)
  t372 = extract<23:16>(v6432)
  t373 = extract<15:8>(v6432)
  t374 = extract<63:56>(v6445)
  t375 = extract<55:48>(v6445)
  t376 = extract<47:40>(v6445)
  t377 = extract<39:32>(v6445)
  t378 = extract<31:24>(v6445)
  t379 = extract<23:16>(v6445)
  t380 = extract<15:8>(v6445)
  t381 = extract<63:56>(v6458)
  t382 = extract<55:48>(v6458)
  t383 = extract<47:40>(v6458)
  t384 = extract<39:32>(v6458)
  t385 = extract<31:24>(v6458)
  t386 = extract<23:16>(v6458)
  t387 = extract<15:8>(v6458)
  t388 = extract<63:56>(v6497)
  t389 = extract<55:48>(v6497)
  t390 = extract<47:40>(v6497)
  t391 = extract<39:32>(v6497)
  t392 = extract<31:24>(v6497)
  t393 = extract<23:16>(v6497)
  t394 = extract<15:8>(v6497)
  t395 = extract<63:56>(v6904)
  t396 = extract<55:48>(v6904)
  t397 = extract<47:40>(v6904)
  t398 = extract<39:32>(v6904)
  t399 = extract<31:24>(v6904)
  t400 = extract<23:16>(v6904)
  t401 = extract<15:8>(v6904)
  t402 = extract<63:56>(v7968)
  t403 = extract<55:48>(v7968)
  t404 = extract<47:40>(v7968)
  t405 = extract<39:32>(v7968)
  t406 = extract<31:24>(v7968)
  t407 = extract<23:16>(v7968)
  t408 = extract<15:8>(v7968)
  t409 = extract<63:56>(v8104)
  t410 = extract<55:48>(v8104)
  t411 = extract<47:40>(v8104)
  t412 = extract<39:32>(v8104)
  t413 = extract<31:24>(v8104)
  t414 = extract<23:16>(v8104)
  t415 = extract<15:8>(v8104)
  t416 = extract<63:56>(v8409)
  t417 = extract<55:48>(v8409)
  t418 = extract<47:40>(v8409)
  t419 = extract<39:32>(v8409)
  t420 = extract<31:24>(v8409)
  t421 = extract<23:16>(v8409)
  t422 = extract<15:8>(v8409)
  t423 = extract<63:56>(v8881)
  t424 = extract<55:48>(v8881)
  t425 = extract<47:40>(v8881)
  t426 = extract<39:32>(v8881)
  t427 = extract<31:24>(v8881)
  t428 = extract<23:16>(v8881)
  t429 = extract<15:8>(v8881)
  t430 = extract<63:56>(v8894)
  t431 = extract<55:48>(v8894)
  t432 = extract<47:40>(v8894)
  t433 = extract<39:32>(v8894)
  t434 = extract<31:24>(v8894)
  t435 = extract<23:16>(v8894)
  t436 = extract<15:8>(v8894)
  t437 = extract<63:56>(v8351)
  t438 = extract<55:48>(v8351)
  t439 = extract<47:40>(v8351)
  t440 = extract<39:32>(v8351)
  t441 = extract<31:24>(v8351)
  t442 = extract<23:16>(v8351)
  t443 = extract<15:8>(v8351)
  t444 = extract<63:56>(v9263)
  t445 = extract<55:48>(v9263)
  t446 = extract<47:40>(v9263)
  t447 = extract<39:32>(v9263)
  t448 = extract<31:24>(v9263)
  t449 = extract<23:16>(v9263)
  t450 = extract<15:8>(v9263)
  t451 = extract<63:56>(v9796)
  t452 = extract<55:48>(v9796)
  t453 = extract<47:40>(v9796)
  t454 = extract<39:32>(v9796)
  t455 = extract<31:24>(v9796)
  t456 = extract<23:16>(v9796)
  t457 = extract<15:8>(v9796)
  t458 = extract<63:56>(v11255)
  t459 = extract<55:48>(v11255)
  t460 = extract<47:40>(v11255)
  t461 = extract<39:32>(v11255)
  t462 = extract<31:24>(v11255)
  t463 = extract<23:16>(v11255)
  t464 = extract<15:8>(v11255)
  t465 = extract<63:56>(v11309)
  t466 = extract<55:48>(v11309)
  t467 = extract<47:40>(v11309)
  t468 = extract<39:32>(v11309)
  t469 = extract<31:24>(v11309)
  t470 = extract<23:16>(v11309)
  t471 = extract<15:8>(v11309)
  t472 = extract<63:56>(v11335)
  t473 = extract<55:48>(v11335)
  t474 = extract<47:40>(v11335)
  t475 = extract<39:32>(v11335)
  t476 = extract<31:24>(v11335)
  t477 = extract<23:16>(v11335)
  t478 = extract<15:8>(v11335)
  t479 = extract<63:56>(v11348)
  t480 = extract<55:48>(v11348)
  t481 = extract<47:40>(v11348)
  t482 = extract<39:32>(v11348)
  t483 = extract<31:24>(v11348)
  t484 = extract<23:16>(v11348)
  t485 = extract<15:8>(v11348)
  t486 = extract<63:56>(v11361)
  t487 = extract<55:48>(v11361)
  t488 = extract<47:40>(v11361)
  t489 = extract<39:32>(v11361)
  t490 = extract<31:24>(v11361)
  t491 = extract<23:16>(v11361)
  t492 = extract<15:8>(v11361)
  t493 = extract<63:56>(v11374)
  t494 = extract<55:48>(v11374)
  t495 = extract<47:40>(v11374)
  t496 = extract<39:32>(v11374)
  t497 = extract<31:24>(v11374)
  t498 = extract<23:16>(v11374)
  t499 = extract<15:8>(v11374)
  t500 = extract<63:56>(v11413)
  t501 = extract<55:48>(v11413)
  t502 = extract<47:40>(v11413)
  t503 = extract<39:32>(v11413)
  t504 = extract<31:24>(v11413)
  t505 = extract<23:16>(v11413)
  t506 = extract<15:8>(v11413)
  t507 = extract<63:56>(v11484)
  t508 = extract<55:48>(v11484)
  t509 = extract<47:40>(v11484)
  t510 = extract<39:32>(v11484)
  t511 = extract<31:24>(v11484)
  t512 = extract<23:16>(v11484)
  t513 = extract<15:8>(v11484)
  t514 = extract<63:56>(v11503)
  t515 = extract<55:48>(v11503)
  t516 = extract<47:40>(v11503)
  t517 = extract<39:32>(v11503)
  t518 = extract<31:24>(v11503)
  t519 = extract<23:16>(v11503)
  t520 = extract<15:8>(v11503)
  t521 = extract<63:56>(v11522)
  t522 = extract<55:48>(v11522)
  t523 = extract<47:40>(v11522)
  t524 = extract<39:32>(v11522)
  t525 = extract<31:24>(v11522)
  t526 = extract<23:16>(v11522)
  t527 = extract<15:8>(v11522)
  t528 = extract<63:56>(v11541)
  t529 = extract<55:48>(v11541)
  t530 = extract<47:40>(v11541)
  t531 = extract<39:32>(v11541)
  t532 = extract<31:24>(v11541)
  t533 = extract<23:16>(v11541)
  t534 = extract<15:8>(v11541)
  t535 = extract<31:0>((0x10 + v13342))
  t536 = (v13344 & 0x3fffffff)
  t537 = (v13347 - 0x10)
  t538 = (extract<31:0>(v13359) + extract<31:0>(v13381))
  t539 = (v13383 & 0x3fffffff)
  t540 = ((((v13375 == 1) ? 0x1 : 0x0) & ((v13422 == 1) ? 0x1 : 0x0)) + extract<7:0>(v13410))
  t541 = zext<?>(v13450)
  t542 = extract<63:56>(v13461)
  t543 = extract<55:48>(v13461)
  t544 = extract<47:40>(v13461)
  t545 = extract<39:32>(v13461)
  t546 = extract<31:24>(v13461)
  t547 = extract<23:16>(v13461)
  t548 = extract<15:8>(v13461)
  t549 = extract<63:56>(v13553)
  t550 = extract<55:48>(v13553)
  t551 = extract<47:40>(v13553)
  t552 = extract<39:32>(v13553)
  t553 = extract<31:24>(v13553)
  t554 = extract<23:16>(v13553)
  t555 = extract<15:8>(v13553)
  t556 = extract<63:56>(v13572)
  t557 = extract<55:48>(v13572)
  t558 = extract<47:40>(v13572)
  t559 = extract<39:32>(v13572)
  t560 = extract<31:24>(v13572)
  t561 = extract<23:16>(v13572)
  t562 = extract<15:8>(v13572)
  t563 = extract<31:0>(v13673)
  t564 = extract<31:0>(v13748)
  t565 = extract<31:0>(v13822)
  t566 = extract<31:0>(v13895)
  t567 = extract<31:0>(v13992)
  t568 = (v14033 - v14040)
  t569 = (extract<31:0>(v14052) & extract<31:0>(v13973))
  t570 = extract<63:56>(v14055)
  t571 = extract<55:48>(v14055)
  t572 = extract<47:40>(v14055)
  t573 = extract<39:32>(v14055)
  t574 = extract<31:24>(v14054)
  t575 = extract<23:16>(v14054)
  t576 = extract<15:8>(v14054)
  t577 = extract<31:0>(v14103)
  t578 = extract<63:56>(v14191)
  t579 = extract<55:48>(v14191)
  t580 = extract<47:40>(v14191)
  t581 = extract<39:32>(v14191)
  t582 = extract<31:24>(v14191)
  t583 = extract<23:16>(v14191)
  t584 = extract<15:8>(v14191)
  t585 = zext<?>(v13646)
  t586 = zext<?>(v13638)
  t587 = concat(v13646, v13638)
  t588 = extract<63:56>(v13646)
  t589 = extract<55:48>(v13646)
  t590 = extract<47:40>(v13646)
  t591 = extract<39:32>(v13646)
  t592 = extract<31:24>(v13646)
  t593 = extract<23:16>(v13646)
  t594 = extract<15:8>(v13646)
  t595 = extract<7:0>(v13646)
  t596 = extract<63:56>(v13638)
  t597 = extract<55:48>(v13638)
  t598 = extract<47:40>(v13638)
  t599 = extract<39:32>(v13638)
  t600 = extract<31:24>(v13638)
  t601 = extract<23:16>(v13638)
  t602 = extract<15:8>(v13638)
  t603 = extract<63:56>(v15175)
  t604 = extract<55:48>(v15175)
  t605 = extract<47:40>(v15175)
  t606 = extract<39:32>(v15175)
  t607 = extract<31:24>(v15175)
  t608 = extract<23:16>(v15175)
  t609 = extract<15:8>(v15175)
  t610 = extract<63:56>(v15281)
  t611 = extract<55:48>(v15281)
  t612 = extract<47:40>(v15281)
  t613 = extract<39:32>(v15281)
  t614 = extract<31:24>(v15281)
  t615 = extract<23:16>(v15281)
  t616 = extract<15:8>(v15281)
  t617 = extract<63:56>(v15524)
  t618 = extract<55:48>(v15524)
  t619 = extract<47:40>(v15524)
  t620 = extract<39:32>(v15524)
  t621 = extract<31:24>(v15524)
  t622 = extract<23:16>(v15524)
  t623 = extract<15:8>(v15524)
  t624 = extract<63:56>(v15732)
  t625 = extract<55:48>(v15732)
  t626 = extract<47:40>(v15732)
  t627 = extract<39:32>(v15732)
  t628 = extract<31:24>(v15732)
  t629 = extract<23:16>(v15732)
  t630 = extract<15:8>(v15732)
  t631 = extract<63:56>(v15759)
  t632 = extract<55:48>(v15759)
  t633 = extract<47:40>(v15759)
  t634 = extract<39:32>(v15759)
  t635 = extract<31:24>(v15759)
  t636 = extract<23:16>(v15759)
  t637 = extract<15:8>(v15759)
  t638 = extract<63:56>(v15959)
  t639 = extract<55:48>(v15959)
  t640 = extract<47:40>(v15959)
  t641 = extract<39:32>(v15959)
  t642 = extract<31:24>(v15959)
  t643 = extract<23:16>(v15959)
  t644 = extract<15:8>(v15959)
  t645 = extract<63:56>(v16015)
  t646 = extract<55:48>(v16015)
  t647 = extract<47:40>(v16015)
  t648 = extract<39:32>(v16015)
  t649 = extract<31:24>(v16015)
  t650 = extract<23:16>(v16015)
  t651 = extract<15:8>(v16015)
  t652 = extract<63:56>(v16007)
  t653 = extract<55:48>(v16007)
  t654 = extract<47:40>(v16007)
  t655 = extract<39:32>(v16007)
  t656 = extract<31:24>(v16007)
  t657 = extract<23:16>(v16007)
  t658 = extract<15:8>(v16007)
  t659 = extract<63:56>(v16055)
  t660 = extract<55:48>(v16055)
  t661 = extract<47:40>(v16055)
  t662 = extract<39:32>(v16055)
  t663 = extract<31:24>(v16055)
  t664 = extract<23:16>(v16055)
  t665 = extract<15:8>(v16055)
  t666 = concat(v15929, v15930, v15931, v15932, v15933, v15934, v15935, v15936, v15962, v15963, v15964, v15965, v15966, v15967, v15968, v15969)
  t667 = concat(v16024, v16025, v16026, v16027, v16028, v16029, v16030, v16031, v16035, v16036, v16037, v16038, v16039, v16040, v16041, v16042)
  t668 = extract<63:56>(v16276)
  t669 = extract<55:48>(v16276)
  t670 = extract<47:40>(v16276)
  t671 = extract<39:32>(v16276)
  t672 = extract<31:24>(v16276)
  t673 = extract<23:16>(v16276)
  t674 = extract<15:8>(v16276)
  t675 = extract<63:56>(v16280)
  t676 = extract<55:48>(v16280)
  t677 = extract<47:40>(v16280)
  t678 = extract<39:32>(v16280)
  t679 = extract<31:24>(v16280)
  t680 = extract<23:16>(v16280)
  t681 = extract<15:8>(v16280)
  t682 = extract<63:56>(v16296)
  t683 = extract<55:48>(v16296)
  t684 = extract<47:40>(v16296)
  t685 = extract<39:32>(v16296)
  t686 = extract<31:24>(v16296)
  t687 = extract<23:16>(v16296)
  t688 = extract<15:8>(v16296)
  t689 = extract<63:56>(v16254)
  t690 = extract<55:48>(v16254)
  t691 = extract<47:40>(v16254)
  t692 = extract<39:32>(v16254)
  t693 = extract<31:24>(v16254)
  t694 = extract<23:16>(v16254)
  t695 = extract<15:8>(v16254)
  t696 = extract<63:56>(v16288)
  t697 = extract<55:48>(v16288)
  t698 = extract<47:40>(v16288)
  t699 = extract<39:32>(v16288)
  t700 = extract<31:24>(v16288)
  t701 = extract<23:16>(v16288)
  t702 = extract<15:8>(v16288)
  t703 = extract<7:0>(v16565)
  t704 = (0x2 * extract<7:0>(v16565))
  t705 = (0x3 * extract<7:0>(v16565))
  t706 = (0x4 * extract<7:0>(v16565))
  t707 = (0x5 * extract<7:0>(v16565))
  t708 = (0x6 * extract<7:0>(v16565))
  t709 = (0x7 * extract<7:0>(v16565))
  t710 = (0x8 * extract<7:0>(v16565))
  t711 = (0x9 * extract<7:0>(v16565))
  t712 = (0xa * extract<7:0>(v16565))
  t713 = (0xb * extract<7:0>(v16565))
  t714 = (0xc * extract<7:0>(v16565))
  t715 = (0xd * extract<7:0>(v16565))
  t716 = (0xe * extract<7:0>(v16565))
  t717 = (0xf * extract<7:0>(v16565))
  t718 = (0x10 * extract<7:0>(v16565))
  t719 = (0x11 * extract<7:0>(v16565))
  t720 = (0x12 * extract<7:0>(v16565))
  t721 = (0x13 * extract<7:0>(v16565))
  t722 = (0x14 * extract<7:0>(v16565))
  t723 = (0x15 * extract<7:0>(v16565))
  t724 = (0x16 * extract<7:0>(v16565))
  t725 = (0x17 * extract<7:0>(v16565))
  t726 = (0x18 * extract<7:0>(v16565))
  t727 = (0x19 * extract<7:0>(v16565))
  t728 = (0x1a * extract<7:0>(v16565))
  t729 = (0x1b * extract<7:0>(v16565))
  t730 = (0x1c * extract<7:0>(v16565))
  t731 = (0x1d * extract<7:0>(v16565))
  t732 = (0x1e * extract<7:0>(v16565))
  t733 = (0x1f * extract<7:0>(v16565))
  t734 = (0x20 * extract<7:0>(v16565))
  t735 = (0x21 * extract<7:0>(v16565))
  t736 = (0x22 * extract<7:0>(v16565))
  t737 = (0x23 * extract<7:0>(v16565))
  t738 = (0x24 * extract<7:0>(v16565))
  t739 = (0x25 * extract<7:0>(v16565))
  t740 = (0x26 * extract<7:0>(v16565))
  t741 = (0x27 * extract<7:0>(v16565))
  t742 = (0x28 * extract<7:0>(v16565))
  t743 = (0x29 * extract<7:0>(v16565))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18141cc32: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ab9504: mov rbp, rsp
    rbp = v2770;

    // 0x180ab950e: mov rax, r12
    rax = v2673;

    // 0x180ab9511: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180ab9519: mov rcx, rax
    rcx = v2792;

    // 0x180ab952d: mov rdx, r12
    rdx = v2794;

    // 0x180ab953f: mov rax, r12
    rax = v2794;

    // 0x180ab954b: mov rbx, rax
    rbx = v2842;

    // 0x180ab955f: mov r10, r12
    r10 = v2794;

    // 0x180ab9562: xor r10, r9
    r10 = v2876;

    // 0x180ab9569: mov rax, r10
    rax = v2887;

    // 0x180ab9570: mov r8, qword ptr [rcx + 0x198]
    r8 = v2731;

    // 0x180ab9585: mov rdi, r10
    rdi = v2887;

    // 0x180ab9593: or rsi, r11
    rsi = v2833;

    // 0x180ab95a0: mov r14, r12
    r14 = v2794;

    // 0x180ab95a3: xor r14, rdx
    r14 = v2951;

    // 0x180ab95aa: mov rax, r14
    rax = v2962;

    // 0x180ab95b1: mov r11, r14
    r11 = v2962;

    // 0x180ab95bf: xor rdi, r10
    rdi = v2887;

    // 0x180ab95da: mov r9, r12
    r9 = v2794;

    // 0x180ab95dd: xor r9, r14
    r9 = v3024;

    // 0x180ab95e4: mov rax, r9
    rax = v3035;

    // 0x180ab95eb: mov r10, r9
    r10 = v3035;

    // 0x180ab960d: xor r10, r9
    r10 = v3035;

    // 0x180ab9642: mov r11, r12
    r11 = v2794;

    // 0x180ab9645: xor r11, r9
    r11 = v3139;

    // 0x180ab964c: mov rax, r11
    rax = v3150;

    // 0x180ab9653: mov r15, r11
    r15 = v3150;

    // 0x180ab9660: xor r15, r11
    r15 = v3150;

    // 0x180ab96b0: mov rdx, rcx
    rdx = v3268;

    // 0x180ab96e6: add r14, rsi
    r14 = v2944;

    // 0x180ab96fc: imul rcx, rax
    rcx = v3346;

    // 0x180ab9737: mov rax, r12
    rax = v2794;

    // 0x180ab974b: mov rcx, r12
    rcx = v2794;

    // 0x180ab976d: or r9, rax
    r9 = v3461;

    // 0x180ab9772: mov rdx, r12
    rdx = v2794;

    // 0x180ab9790: mov r11, r12
    r11 = v2794;

    // 0x180ab9793: xor r11, rsi
    r11 = v3590;

    // 0x180ab979a: mov rax, r11
    rax = v3601;

    // 0x180ab97a9: mov r15, r11
    r15 = v3601;

    // 0x180ab97c4: or r9, rdx
    r9 = v3651;

    // 0x180ab97d8: mov rdx, r12
    rdx = v2794;

    // 0x180ab97db: xor rdx, rsi
    rdx = v3676;

    // 0x180ab97e2: mov rax, rdx
    rax = v3687;

    // 0x180ab97e9: mov r11, rdx
    r11 = v3687;

    // 0x180ab9818: mov rax, r12
    rax = v2794;

    // 0x180ab981b: xor rax, rdi
    rax = v3747;

    // 0x180ab9822: mov rsi, rax
    rsi = v3758;

    // 0x180ab9829: mov r15, rax
    r15 = v3758;

    // 0x180ab986f: mov rax, r12
    rax = v2794;

    // 0x180ab9872: xor rax, r10
    rax = v3848;

    // 0x180ab9879: mov rdx, rax
    rdx = v3859;

    // 0x180ab9880: mov rdi, rax
    rdi = v3859;

    // 0x180ab98b6: mov rax, qword ptr [rbp - 0x20]
    rax = v3367;

    // 0x180ab98bd: add r9, r15
    r9 = v3950;

    // 0x180ab98ce: mov rsi, rcx
    rsi = v3985;

    // 0x180ab98d1: sub rsi, r12
    rsi = v3987;

    // 0x180ab98d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v3215;

    // 0x180ab98d8: mov rax, r10
    rax = v3997;

    // 0x180ab98e6: mov rdx, r14
    rdx = v4005;

    // 0x180ab98e9: sub rdx, r12
    rdx = v4007;

    // 0x180ab98ec: sub rdx, rax
    rdx = v4009;

    // 0x180ab98f3: sub rsi, rax
    rsi = v4025;

    // 0x180ab98f6: add rax, r12
    rax = v2794;

    // 0x180ab98f9: mov r11, qword ptr [rbp - 8]
    r11 = v3354;

    // 0x180ab98fd: imul rdx, r11
    rdx = v4017;

    // 0x180ab9901: add rax, rdx
    rax = v4047;

    // 0x180ab990e: mov r8, rsi
    r8 = v4070;

    // 0x180ab991b: mov r15, qword ptr [rbp - 0x10]
    r15 = v2900;

    // 0x180ab993f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x180ab9946: mov rdx, qword ptr [rdx + 0x50]
    rdx = v2234;

    // 0x180ab9961: mov rax, qword ptr [rbp - 0x18]
    rax = v3424;

    // 0x180ab9969: add rdx, rsi
    rdx = v4143;

    // 0x180ab999f: mov rdi, rbx
    rdi = v2859;

    // 0x180ab99af: or rdx, rax
    rdx = v4210;

    // 0x180ab99b2: mov rax, rcx
    rax = v3985;

    // 0x180ab99bc: mov rcx, r10
    rcx = v3997;

    // 0x180ab99bf: add rax, rdx
    rax = v4255;

    // 0x180ab99c2: mov rdx, r14
    rdx = v4005;

    // 0x180ab99c8: imul rdx, r11
    rdx = v4288;

    // 0x180ab99cc: mov r8, rdx
    r8 = v4296;

    // 0x180ab99e4: mov r14, qword ptr [rbp - 0x30]
    r14 = v3470;

    // 0x180ab99f4: or r11, rdx
    r11 = v4306;

    // 0x180ab99ff: mov r10, qword ptr [rbp - 0x28]
    r10 = v3549;

    // 0x180ab9a1a: or r11, rdx
    r11 = v4389;

    // 0x180ab9a31: add r11, rdx
    r11 = v4425;

    // 0x180ab9a43: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2904;

    // 0x180ab9a4b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3424;

    // 0x180ab9a7f: or rsi, rdx
    rsi = v4521;

    // 0x180ab9a90: add r15, rsi
    r15 = v4553;

    // 0x180ab9a9d: imul rdi, qword ptr [rbp - 8]
    rdi = v4584;

    // 0x180ab9abe: or r8, rdx
    r8 = v4600;

    // 0x180ab9adc: or r8, rdx
    r8 = v4675;

    // 0x180ab9ae6: mov rdx, rcx
    rdx = v4689;

    // 0x180ab9af6: add r8, rdx
    r8 = v4713;

    // 0x180ab9b03: mov rax, qword ptr [rbp - 0x18]
    rax = v3424;

    // 0x180ab9b12: mov r14, qword ptr [rbp - 0x10]
    r14 = v2900;

    // 0x180ab9b57: mov r10, qword ptr [rbp - 0x58]
    r10 = v2859;

    // 0x180ab9b65: or rsi, rdx
    rsi = v4831;

    // 0x180ab9b68: mov r15, rsi
    r15 = v4865;

    // 0x180ab9b82: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4120;

    // 0x180ab9b9e: mov rsi, rcx
    rsi = v4689;

    // 0x180ab9ba4: mov rax, qword ptr [rbp - 0x38]
    rax = v3215;

    // 0x180ab9bb3: mov r9, r8
    r9 = v4939;

    // 0x180ab9bb9: sub r9, rsi
    r9 = v4943;

    // 0x180ab9bbc: add rsi, r15
    rsi = v4872;

    // 0x180ab9bc6: mov rsi, qword ptr [rbp - 8]
    rsi = v3354;

    // 0x180ab9bca: imul r9, rsi
    r9 = v4951;

    // 0x180ab9bd9: mov r9, r10
    r9 = v4846;

    // 0x180ab9be4: or r9, rdx
    r9 = v4916;

    // 0x180ab9be7: mov r10, rcx
    r10 = v4689;

    // 0x180ab9bf1: add r10, r9
    r10 = v5020;

    // 0x180ab9bf4: mov rdx, r8
    rdx = v4939;

    // 0x180ab9bfa: imul rdx, rsi
    rdx = v5051;

    // 0x180ab9bfe: mov r9, rdx
    r9 = v5059;

    // 0x180ab9c15: mov rax, qword ptr [rbp - 0x30]
    rax = v3470;

    // 0x180ab9c1b: mov rsi, rax
    rsi = v5095;

    // 0x180ab9c22: or rbx, rsi
    rbx = v5069;

    // 0x180ab9c46: or rbx, rsi
    rbx = v5152;

    // 0x180ab9c49: mov rax, rcx
    rax = v4689;

    // 0x180ab9c53: mov rcx, rbx
    rcx = v5166;

    // 0x180ab9c60: add rcx, rax
    rcx = v5208;

    // 0x180ab9c63: mov r13, rcx
    r13 = v5216;

    // 0x180ab9c87: mov r9, r14
    r9 = v4765;

    // 0x180ab9caa: mov r14, qword ptr [rbp - 0x18]
    r14 = v3424;

    // 0x180ab9cb2: add rax, rsi
    rax = v5293;

    // 0x180ab9cc6: mov rax, r9
    rax = v5263;

    // 0x180ab9ccc: mov r9, qword ptr [rbp - 0x88]
    r9 = v2792;

    // 0x180ab9cd3: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2398;

    // 0x180ab9d05: sub rdx, rsi
    rdx = v5380;

    // 0x180ab9d25: mov rcx, r8
    rcx = v4939;

    // 0x180ab9d28: add rcx, rsi
    rcx = v5423;

    // 0x180ab9d2b: sub rdx, rsi
    rdx = v5415;

    // 0x180ab9d2e: mov r8, qword ptr [rbp - 0x40]
    r8 = v3268;

    // 0x180ab9d36: add rcx, rdi
    rcx = v5425;

    // 0x180ab9d40: sub rdx, rdi
    rdx = v5433;

    // 0x180ab9d50: mov rdi, rcx
    rdi = v5476;

    // 0x180ab9d53: mov rsi, qword ptr [r9 + 0xb8]
    rsi = v2054;

    // 0x180ab9d5a: lea rcx, [rsi + 0x10]
    rcx = t1;

    // 0x180ab9d68: and rdx, rcx
    rdx = t2;

    // 0x180ab9d81: mov rcx, rsi
    rcx = v5486;

    // 0x180ab9d84: mov r9, rsi
    r9 = v5486;

    // 0x180ab9d87: shr rcx, 0x25
    rcx = t3;

    // 0x180ab9d8f: adc ecx, 0
    rcx = t4;

    // 0x180ab9d92: shl rcx, 0x25
    rcx = t5;

    // 0x180ab9d96: or rcx, rdx
    rcx = t6;

    // 0x180ab9da4: mov rax, r15
    rax = v4872;

    // 0x180ab9db3: sub rcx, r15
    rcx = t7;

    // 0x180ab9db6: mov rdx, rsi
    rdx = v5486;

    // 0x180ab9db9: sbb rdx, r12
    rdx = t8;

    // 0x180ab9dc4: mov rsi, rcx
    rsi = v5635;

    // 0x180ab9dc7: add rsi, r15
    rsi = v4872;

    // 0x180ab9dca: mov rdi, rdx
    rdi = v5631;

    // 0x180ab9dcd: mov r8, r12
    r8 = v2794;

    // 0x180ab9dd3: sub rax, rcx
    rax = v5595;

    // 0x180ab9dd6: sbb r10, rdx
    r10 = v5605;

    // 0x180ab9de7: add rax, rsi
    rax = v5641;

    // 0x180ab9e05: mov r15, r9
    r15 = v5531;

    // 0x180ab9e08: xor r15, rdx
    r15 = t9;

    // 0x180ab9e0b: imul r15, rdx
    r15 = t10;

    // 0x180ab9e0f: mov rdi, r15
    rdi = v5750;

    // 0x180ab9e12: shr rdi, 0x3c
    rdi = t11;

    // 0x180ab9e16: mov rax, qword ptr [rbp - 0x10]
    rax = v2900;

    // 0x180ab9e22: mov r10, r15
    r10 = v5750;

    // 0x180ab9e27: shr r10, cl
    r10 = t12;

    // 0x180ab9e2a: mov ecx, edi
    rcx = t13;

    // 0x180ab9e2c: shr r10, cl
    r10 = t14;

    // 0x180ab9e39: mov r13, r9
    r13 = v5531;

    // 0x180ab9e3c: mov r14, r9
    r14 = v5531;

    // 0x180ab9e3f: xor r13, rsi
    r13 = t15;

    // 0x180ab9e42: imul r13, rsi
    r13 = t16;

    // 0x180ab9e46: mov rdi, r13
    rdi = v5816;

    // 0x180ab9e49: shr rdi, 0x3c
    rdi = t17;

    // 0x180ab9e4d: mov r9, r13
    r9 = v5816;

    // 0x180ab9e52: shr r9, cl
    r9 = t18;

    // 0x180ab9e55: mov ecx, edi
    rcx = t19;

    // 0x180ab9e57: shr r9, cl
    r9 = t20;

    // 0x180ab9e5a: xor r10, r15
    r10 = t21;

    // 0x180ab9e5d: imul r10, rdx
    r10 = t22;

    // 0x180ab9e61: xor r9, r13
    r9 = t23;

    // 0x180ab9e64: imul r9, rsi
    r9 = t24;

    // 0x180ab9e68: xor r10, r9
    r10 = t25;

    // 0x180ab9e75: mov r13, r14
    r13 = v5807;

    // 0x180ab9e78: xor r13, rsi
    r13 = t26;

    // 0x180ab9e7b: imul r13, rsi
    r13 = t27;

    // 0x180ab9e7f: mov rdi, r13
    rdi = v5890;

    // 0x180ab9e82: shr rdi, 0x3c
    rdi = t28;

    // 0x180ab9e86: mov r15, r13
    r15 = v5890;

    // 0x180ab9e8b: shr r15, cl
    r15 = t29;

    // 0x180ab9e8e: mov ecx, edi
    rcx = t30;

    // 0x180ab9e90: shr r15, cl
    r15 = t31;

    // 0x180ab9e9d: add rdx, r10
    rdx = t32;

    // 0x180ab9ea0: xor r15, r13
    r15 = t33;

    // 0x180ab9ea3: imul r15, rsi
    r15 = t34;

    // 0x180ab9ea7: xor r15, r9
    r15 = t35;

    // 0x180ab9eae: mov rsi, r14
    rsi = v5807;

    // 0x180ab9ebb: xor rsi, rax
    rsi = t36;

    // 0x180ab9ebe: imul rsi, rax
    rsi = t37;

    // 0x180ab9ec2: mov rdi, rsi
    rdi = v5974;

    // 0x180ab9ec5: shr rdi, 0x3c
    rdi = t38;

    // 0x180ab9ec9: mov r10, rsi
    r10 = v5974;

    // 0x180ab9ece: shr r10, cl
    r10 = t39;

    // 0x180ab9ed1: mov ecx, edi
    rcx = t40;

    // 0x180ab9ed3: shr r10, cl
    r10 = t41;

    // 0x180ab9ee0: xor rcx, r15
    rcx = t42;

    // 0x180ab9ee3: xor r10, rsi
    r10 = t43;

    // 0x180ab9ee6: imul r10, rax
    r10 = t44;

    // 0x180ab9eea: xor r10, r9
    r10 = t45;

    // 0x180ab9ef7: xor rsi, r10
    rsi = t46;

    // 0x180ab9efd: or rsi, rcx
    rsi = t47;

    // 0x180ab9f00: sete r10b
    r10 = t48;

    // 0x180ab9f0e: mov r15, r14
    r15 = v5807;

    // 0x180ab9f11: xor r15, rsi
    r15 = t49;

    // 0x180ab9f14: imul r15, rsi
    r15 = t50;

    // 0x180ab9f18: mov rdi, r15
    rdi = v6071;

    // 0x180ab9f1b: shr rdi, 0x3c
    rdi = t51;

    // 0x180ab9f1f: mov r13, r15
    r13 = v6071;

    // 0x180ab9f24: shr r13, cl
    r13 = t52;

    // 0x180ab9f27: mov ecx, edi
    rcx = t53;

    // 0x180ab9f29: shr r13, cl
    r13 = t54;

    // 0x180ab9f2c: xor r13, r15
    r13 = t55;

    // 0x180ab9f2f: imul r13, rsi
    r13 = t56;

    // 0x180ab9f33: xor r13, r9
    r13 = t57;

    // 0x180ab9f45: sete sil
    rsi = t58;

    // 0x180ab9f53: mov r15, r12
    r15 = v2794;

    // 0x180ab9f56: xor r15, rax
    r15 = v6142;

    // 0x180ab9f5d: mov rdi, r15
    rdi = v6153;

    // 0x180ab9f64: mov rbx, r15
    rbx = v6153;

    // 0x180ab9f76: and esi, r10d
    rsi = t59;

    // 0x180ab9f87: mov r13, r8
    r13 = v5651;

    // 0x180ab9f8a: xor r13, r9
    r13 = v6207;

    // 0x180ab9f91: mov rdi, r13
    rdi = v6218;

    // 0x180ab9f98: mov r10, r13
    r10 = v6218;

    // 0x180ab9fad: xor r10, r13
    r10 = v6218;

    // 0x180ab9fb4: imul rdx, rsi
    rdx = t60;

    // 0x180ab9fbc: mov r13, qword ptr [rbp - 0x108]
    r13 = v3300;

    // 0x180ab9fd3: sub r9, rdx
    r9 = t61;

    // 0x180aba00b: mov rbx, r8
    rbx = v5651;

    // 0x180aba00e: xor rbx, rsi
    rbx = v6373;

    // 0x180aba015: mov rdi, rbx
    rdi = v6384;

    // 0x180aba01c: mov r15, rbx
    r15 = v6384;

    // 0x180aba02a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x180aba031: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x180aba038: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180aba043: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180aba051: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x180aba07b: mov rcx, qword ptr [rdi + 0x178]
    rcx = v2057;

    // 0x180aba09e: mov rax, qword ptr [rbp - 0x20]
    rax = v3966;

    // 0x180aba0a2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4176;

    // 0x180aba0ad: mov rax, qword ptr [rbp - 0xd0]
    rax = v4051;

    // 0x180aba0b4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4157;

    // 0x180aba0bb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4191;

    // 0x180aba0c6: xor r15, rbx
    r15 = v6384;

    // 0x180aba0f7: mov rbx, r8
    rbx = v5651;

    // 0x180aba0fa: xor rbx, rsi
    rbx = v6601;

    // 0x180aba101: mov rdi, rbx
    rdi = v6612;

    // 0x180aba108: mov r14, rbx
    r14 = v6612;

    // 0x180aba116: xor r14, rbx
    r14 = v6612;

    // 0x180aba152: mov r14, r8
    r14 = v5651;

    // 0x180aba155: xor r14, rsi
    r14 = v6717;

    // 0x180aba15c: mov rdi, r14
    rdi = v6728;

    // 0x180aba163: mov r15, r14
    r15 = v6728;

    // 0x180aba171: mov rax, qword ptr [rbp - 0xb0]
    rax = v4441;

    // 0x180aba182: xor r15, r14
    r15 = v6728;

    // 0x180aba18c: add r9, qword ptr [rbp - 8]
    r9 = v6273;

    // 0x180aba190: sub r15, r9
    r15 = t62;

    // 0x180aba19d: add rdi, r15
    rdi = t63;

    // 0x180aba1a5: mov rbx, rax
    rbx = v6815;

    // 0x180aba1b6: mov r14, r8
    r14 = v5651;

    // 0x180aba1b9: mov r11, r8
    r11 = v5651;

    // 0x180aba1bc: xor r11, r10
    r11 = v6835;

    // 0x180aba1c3: mov rsi, r11
    rsi = v6848;

    // 0x180aba1ca: mov r8, qword ptr [rbp - 0x10]
    r8 = v2900;

    // 0x180aba1d5: mov rdx, r11
    rdx = v6848;

    // 0x180aba1e6: add rdi, r9
    rdi = v6787;

    // 0x180aba1fa: mov r10, r14
    r10 = v6837;

    // 0x180aba1fd: xor r10, r9
    r10 = v6923;

    // 0x180aba204: mov rsi, r10
    rsi = v6934;

    // 0x180aba20b: mov r11, r10
    r11 = v6934;

    // 0x180aba239: mov r11, r14
    r11 = v6837;

    // 0x180aba23c: mov r13, r14
    r13 = v6837;

    // 0x180aba23f: xor r11, r10
    r11 = v6994;

    // 0x180aba246: mov rsi, r11
    rsi = v7007;

    // 0x180aba24d: mov rbx, r11
    rbx = v7007;

    // 0x180aba271: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3268;

    // 0x180aba284: sub r12, rdi
    r12 = t64;

    // 0x180aba296: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4769;

    // 0x180aba29d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4812;

    // 0x180aba2ba: xor r14, r11
    r14 = v7120;

    // 0x180aba2c1: mov rsi, r14
    rsi = v7129;

    // 0x180aba2c8: mov r15, r14
    r15 = v7129;

    // 0x180aba2d5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4729;

    // 0x180aba2dc: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4750;

    // 0x180aba2e7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4895;

    // 0x180aba2ee: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4959;

    // 0x180aba2f5: mov r8, qword ptr [rbp - 0x180]
    r8 = v4980;

    // 0x180aba329: mov r11, rsi
    r11 = v7231;

    // 0x180aba33a: mov r9, r13
    r9 = v6998;

    // 0x180aba33d: xor r9, r8
    r9 = v7251;

    // 0x180aba344: mov rsi, r9
    rsi = v7262;

    // 0x180aba34b: mov r10, r9
    r10 = v7262;

    // 0x180aba369: mov rdx, r10
    rdx = v7306;

    // 0x180aba36c: mov rsi, rdi
    rsi = v6904;

    // 0x180aba376: sub rdx, rdi
    rdx = t65;

    // 0x180aba379: mov r14, r12
    r14 = v7101;

    // 0x180aba383: sub rdx, r12
    rdx = v7339;

    // 0x180aba390: mov r10, r13
    r10 = v6998;

    // 0x180aba393: xor r10, r9
    r10 = v7368;

    // 0x180aba39a: mov rax, r10
    rax = v7379;

    // 0x180aba3a1: mov r8, r10
    r8 = v7379;

    // 0x180aba3bb: add rdi, rdx
    rdi = t66;

    // 0x180aba3cf: mov r9, r13
    r9 = v6998;

    // 0x180aba3d2: xor r9, rdx
    r9 = v7435;

    // 0x180aba3d9: mov rax, r9
    rax = v7446;

    // 0x180aba3e0: mov r10, r9
    r10 = v7446;

    // 0x180aba3f8: mov rax, qword ptr [rbp - 0x10]
    rax = v2900;

    // 0x180aba407: mov r12, qword ptr [rbp - 0x18]
    r12 = v3424;

    // 0x180aba412: add r9, rsi
    r9 = v7326;

    // 0x180aba41f: sub r11, r9
    r11 = t67;

    // 0x180aba453: mov r14, r13
    r14 = v6998;

    // 0x180aba456: xor r14, rdx
    r14 = v7588;

    // 0x180aba45d: mov rax, r14
    rax = v7599;

    // 0x180aba464: mov r15, r14
    r15 = v7599;

    // 0x180aba4a3: mov r15, r13
    r15 = v6998;

    // 0x180aba4a6: mov rdx, r13
    rdx = v6998;

    // 0x180aba4b0: xor r15, r14
    r15 = v7685;

    // 0x180aba4b7: mov rax, r15
    rax = v7709;

    // 0x180aba4be: mov r13, r15
    r13 = v7709;

    // 0x180aba4cb: mov rax, qword ptr [rbp - 0x48]
    rax = v5226;

    // 0x180aba4cf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5307;

    // 0x180aba4d6: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5499;

    // 0x180aba510: xor rdx, r14
    rdx = v7805;

    // 0x180aba517: mov rax, rdx
    rax = v7814;

    // 0x180aba51e: mov r13, rdx
    r13 = v7814;

    // 0x180aba533: mov r12, rax
    r12 = v7856;

    // 0x180aba547: mov rax, r13
    rax = v7876;

    // 0x180aba54a: sub rax, qword ptr [rbp - 0x90]
    rax = t68;

    // 0x180aba551: sub rax, qword ptr [rbp - 0xb0]
    rax = v7896;

    // 0x180aba558: sub rax, rdi
    rax = v7904;

    // 0x180aba55b: sub rax, r11
    rax = v7912;

    // 0x180aba568: add rcx, rax
    rcx = t69;

    // 0x180aba56b: add r9, qword ptr [rbp - 0x68]
    r9 = t70;

    // 0x180aba56f: add r9, r11
    r9 = v7938;

    // 0x180aba57c: add rax, r9
    rax = t71;

    // 0x180aba583: add rax, rcx
    rax = v7956;

    // 0x180aba58a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6688;

    // 0x180aba5b0: mov rdi, qword ptr [rbp - 0x158]
    rdi = v6458;

    // 0x180aba5b7: mov r8, qword ptr [rbp - 0x160]
    r8 = v6432;

    // 0x180aba5be: sub r8, rdi
    r8 = t72;

    // 0x180aba5ec: mov r13, qword ptr [rbp - 0x20]
    r13 = v7231;

    // 0x180aba5ff: imul rax, r8
    rax = v8020;

    // 0x180aba603: add rax, rdi
    rax = t73;

    // 0x180aba617: mov r15, qword ptr [rbp - 0x10]
    r15 = v2900;

    // 0x180aba61e: mov r9, qword ptr [rbp - 0x170]
    r9 = v6445;

    // 0x180aba625: sub rcx, r9
    rcx = t74;

    // 0x180aba632: add rax, rcx
    rax = t75;

    // 0x180aba635: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6815;

    // 0x180aba639: or rcx, qword ptr [rbp - 0x78]
    rcx = v6309;

    // 0x180aba655: lea rcx, [r9 + rax]
    rcx = v8134;

    // 0x180aba659: sub rsi, rcx
    rsi = t76;

    // 0x180aba666: add r8, rsi
    r8 = t77;

    // 0x180aba678: imul rsi, r9
    rsi = t78;

    // 0x180aba67c: add rax, r8
    rax = v8207;

    // 0x180aba67f: sub rsi, rax
    rsi = v8213;

    // 0x180aba685: mov rdi, rax
    rdi = v8233;

    // 0x180aba688: sub rdi, r9
    rdi = t79;

    // 0x180aba698: add rdi, r9
    rdi = t80;

    // 0x180aba69f: sub rdi, rsi
    rdi = v8260;

    // 0x180aba6ac: add r9, rdi
    r9 = t81;

    // 0x180aba6af: add r8, rcx
    r8 = v8187;

    // 0x180aba6b2: sub rax, rsi
    rax = v8233;

    // 0x180aba6b5: add r8, rsi
    r8 = v8290;

    // 0x180aba6b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7538;

    // 0x180aba6c0: sub rax, r9
    rax = v8298;

    // 0x180aba6c3: add r8, r9
    r8 = v8306;

    // 0x180aba6ce: add r8, rax
    r8 = v8328;

    // 0x180aba6d5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5807;

    // 0x180aba6d9: mov rcx, rdi
    rcx = v8368;

    // 0x180aba6dc: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v5564;

    // 0x180aba6e3: sub rcx, r14
    rcx = t82;

    // 0x180aba6ec: or rax, r12
    rax = v8384;

    // 0x180aba6ef: or rax, r13
    rax = v8391;

    // 0x180aba6f2: imul rax, rcx
    rax = v8374;

    // 0x180aba6f6: add rax, r14
    rax = t83;

    // 0x180aba700: mov rax, qword ptr [rbp - 0x130]
    rax = v6484;

    // 0x180aba707: mov r10, rax
    r10 = v8428;

    // 0x180aba712: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6471;

    // 0x180aba719: sbb rdx, rcx
    rdx = v8440;

    // 0x180aba71c: mov r9, qword ptr [rbp - 0x80]
    r9 = v4872;

    // 0x180aba720: sub r9, rax
    r9 = v8452;

    // 0x180aba723: mov r13, qword ptr [rbp - 0x128]
    r13 = v6998;

    // 0x180aba72a: mov rbx, r13
    rbx = v8462;

    // 0x180aba72d: sbb rbx, rcx
    rbx = v8464;

    // 0x180aba73c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3300;

    // 0x180aba748: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6360;

    // 0x180aba759: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3268;

    // 0x180aba764: mov r12, r15
    r12 = v8125;

    // 0x180aba76f: mov r11, r9
    r11 = v8556;

    // 0x180aba77a: sbb rax, rbx
    rax = v8570;

    // 0x180aba77d: sub r10, r9
    r10 = v8432;

    // 0x180aba780: sbb rdx, rbx
    rdx = v8444;

    // 0x180aba783: add r14, r10
    r14 = v8372;

    // 0x180aba786: mov rsi, rdx
    rsi = v8588;

    // 0x180aba789: adc rsi, rdi
    rsi = t84;

    // 0x180aba794: sub r11, r14
    r11 = v8562;

    // 0x180aba797: sbb rax, rsi
    rax = v8572;

    // 0x180aba79a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3424;

    // 0x180aba7a1: mov rdi, rax
    rdi = v8630;

    // 0x180aba7a4: mov r12, qword ptr [rbp - 0x20]
    r12 = v7231;

    // 0x180aba7ac: mov rcx, r11
    rcx = v8622;

    // 0x180aba7b3: sub r10, r14
    r10 = v8580;

    // 0x180aba7b6: sbb rdx, rsi
    rdx = v8588;

    // 0x180aba7b9: add r10, qword ptr [rbp - 0x38]
    r10 = v5166;

    // 0x180aba7c0: sub r10, rcx
    r10 = v8677;

    // 0x180aba7c3: sbb rdx, rdi
    rdx = v8685;

    // 0x180aba7f2: sub r11, rcx
    r11 = v8622;

    // 0x180aba7f5: sbb rax, rdi
    rax = v8630;

    // 0x180aba7f8: sub r11, r10
    r11 = v8755;

    // 0x180aba7fb: sbb rax, rdx
    rax = v8763;

    // 0x180aba80a: add r14, qword ptr [rbp - 0x130]
    r14 = v6484;

    // 0x180aba81b: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v5447;

    // 0x180aba822: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v5514;

    // 0x180aba82e: add r14, r9
    r14 = v8556;

    // 0x180aba834: add r14, rcx
    r14 = v8657;

    // 0x180aba83a: mov r12, qword ptr [rbp - 0x88]
    r12 = v2792;

    // 0x180aba841: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7968;

    // 0x180aba849: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8104;

    // 0x180aba855: add r14, r10
    r14 = v8751;

    // 0x180aba863: add r14, r11
    r14 = v8802;

    // 0x180aba877: mov r15, qword ptr [rbp - 0x128]
    r15 = v6998;

    // 0x180aba882: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6189;

    // 0x180aba894: mov rax, rcx
    rax = v8962;

    // 0x180aba89b: add rax, rdi
    rax = v8956;

    // 0x180aba8aa: add rdx, rcx
    rdx = v8982;

    // 0x180aba8ad: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4872;

    // 0x180aba8b1: add rdi, rdx
    rdi = v9000;

    // 0x180aba8c0: sub rcx, rdi
    rcx = v8982;

    // 0x180aba8c3: add rcx, r8
    rcx = v9014;

    // 0x180aba8c6: add rdx, qword ptr [rbp - 0x38]
    rdx = v5166;

    // 0x180aba8ca: add rax, rdi
    rax = v9010;

    // 0x180aba8cd: sub rdx, rdi
    rdx = v9034;

    // 0x180aba8d0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7231;

    // 0x180aba8d4: or rdi, qword ptr [rbp - 8]
    rdi = v7088;

    // 0x180aba8dc: add rax, rdi
    rax = v9067;

    // 0x180aba8df: sub rdx, rdi
    rdx = v9050;

    // 0x180aba8e2: sub rcx, rdi
    rcx = v9026;

    // 0x180aba8ea: add rax, rdx
    rax = v9095;

    // 0x180aba8ed: sub rcx, rdx
    rcx = v9087;

    // 0x180aba8f5: add rcx, rax
    rcx = v9099;

    // 0x180aba8f8: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v6512;

    // 0x180aba8ff: sub r15, r10
    r15 = v8954;

    // 0x180aba907: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v6499;

    // 0x180aba90e: sbb rdi, r9
    rdi = v9137;

    // 0x180aba911: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8512;

    // 0x180aba915: mov r8, rbx
    r8 = v9149;

    // 0x180aba920: mov rax, rbx
    rax = v9157;

    // 0x180aba923: add rax, r10
    rax = v9127;

    // 0x180aba926: mov rdx, r8
    rdx = v9153;

    // 0x180aba92c: mov r11, qword ptr [rbp - 0x58]
    r11 = v5807;

    // 0x180aba930: sub r11, r10
    r11 = v9181;

    // 0x180aba939: sbb r10, r9
    r10 = t85;

    // 0x180aba93c: mov r9, rbx
    r9 = v9157;

    // 0x180aba948: sbb r13, r8
    r13 = v9211;

    // 0x180aba94b: sub r11, rbx
    r11 = v9183;

    // 0x180aba94e: sbb r10, r8
    r10 = t86;

    // 0x180aba951: mov r8, qword ptr [rbp - 0x40]
    r8 = v8532;

    // 0x180aba95d: add rax, r11
    rax = v9243;

    // 0x180aba963: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8409;

    // 0x180aba972: sub r9, r11
    r9 = v9203;

    // 0x180aba975: mov r8, r13
    r8 = v9213;

    // 0x180aba978: sbb r8, r10
    r8 = v9284;

    // 0x180aba983: mov rsi, r8
    rsi = v9286;

    // 0x180aba986: mov r10, r8
    r10 = v9286;

    // 0x180aba989: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7231;

    // 0x180aba991: mov r8, r9
    r8 = v9276;

    // 0x180aba998: add rax, r8
    rax = v9317;

    // 0x180aba9a6: add r15, r9
    r15 = v9276;

    // 0x180aba9ac: sub r15, r8
    r15 = v9348;

    // 0x180aba9af: sbb rdi, rsi
    rdi = v9356;

    // 0x180aba9b2: mov r14, qword ptr [rbp - 0x10]
    r14 = v8640;

    // 0x180aba9be: add rax, r15
    rax = v9386;

    // 0x180aba9cc: sub r9, r8
    r9 = v9276;

    // 0x180aba9cf: mov rcx, r10
    rcx = v9307;

    // 0x180aba9d2: sbb rcx, rsi
    rcx = v9425;

    // 0x180aba9d5: sub r9, r15
    r9 = v9417;

    // 0x180aba9d8: sbb rcx, rdi
    rcx = v9427;

    // 0x180aba9db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8729;

    // 0x180aba9e7: add r9, rax
    r9 = v9390;

    // 0x180abaa12: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7876;

    // 0x180abaa19: sub rdx, rax
    rdx = v9513;

    // 0x180abaa29: add rax, qword ptr [rbp - 0x68]
    rax = v6419;

    // 0x180abaa3a: mov r11, qword ptr [rbp - 0x48]
    r11 = v7863;

    // 0x180abaa42: add rdx, rcx
    rdx = v9543;

    // 0x180abaa57: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6189;

    // 0x180abaa5b: imul rax, rcx
    rax = t87;

    // 0x180abaa69: imul rdx, rcx
    rdx = t88;

    // 0x180abaa77: add rcx, rdx
    rcx = t89;

    // 0x180abaa7f: sub rdx, rcx
    rdx = v9586;

    // 0x180abaa8c: add rsi, rdx
    rsi = t90;

    // 0x180abaa94: sub rdx, rsi
    rdx = v9604;

    // 0x180abaaa1: add rdi, rdx
    rdi = t91;

    // 0x180abaaa9: sub rdx, rdi
    rdx = v9626;

    // 0x180abaab6: add r8, rdx
    r8 = t92;

    // 0x180abaabd: sub rdx, r8
    rdx = v9648;

    // 0x180abaaca: add r9, rdx
    r9 = t93;

    // 0x180abaad2: sub rdx, r9
    rdx = v9670;

    // 0x180abaadf: add r10, rdx
    r10 = t94;

    // 0x180abaae6: add rax, qword ptr [rbp - 0x140]
    rax = t95;

    // 0x180abaaed: add rax, rcx
    rax = v9714;

    // 0x180abaaf0: add rax, rsi
    rax = v9722;

    // 0x180abaaf3: add rax, rdi
    rax = v9730;

    // 0x180abaaf6: add rax, r8
    rax = v9738;

    // 0x180abaaf9: add rax, r9
    rax = v9746;

    // 0x180abaafc: add rax, r10
    rax = v9754;

    // 0x180abab09: add rcx, rax
    rcx = t96;

    // 0x180abab0c: add rcx, qword ptr [rbp - 0x50]
    rcx = t97;

    // 0x180abab17: pop rbp
    rbp = v2057;

    // 0x1817300f9: mov rbp, rsp
    rbp = v9801;

    // 0x181730103: mov rsi, r12
    rsi = v8879;

    // 0x18173010d: mov r11, qword ptr [r12 + 0x198]
    r11 = v9557;

    // 0x18173014a: mov r14, qword ptr [rsi + 0x170]
    r14 = v9119;

    // 0x181730167: mov rdx, r14
    rdx = v9909;

    // 0x181730184: mov rdx, rcx
    rdx = v9993;

    // 0x18173018b: or rdi, rdx
    rdi = v9933;

    // 0x18173018e: mov rdx, r14
    rdx = v9909;

    // 0x181730195: mov rsi, rdx
    rsi = v10013;

    // 0x1817301bc: or rdi, rdx
    rdi = v10073;

    // 0x1817301c9: mov r9, r14
    r9 = v9909;

    // 0x1817301cc: xor r9, r8
    r9 = v10087;

    // 0x1817301d3: mov rax, r9
    rax = v10098;

    // 0x1817301e5: mov rdx, r9
    rdx = v10098;

    // 0x181730204: mov r9, r14
    r9 = v9909;

    // 0x181730207: xor r9, r8
    r9 = v10159;

    // 0x18173020e: mov rax, r9
    rax = v10170;

    // 0x181730215: mov rsi, r9
    rsi = v10170;

    // 0x181730231: mov r8, rdi
    r8 = v10080;

    // 0x18173026c: mov r9, r14
    r9 = v9909;

    // 0x18173026f: xor r9, rdx
    r9 = v10281;

    // 0x181730276: mov rax, r9
    rax = v10292;

    // 0x18173027d: mov r11, r9
    r11 = v10292;

    // 0x1817302d1: mov r9, r14
    r9 = v9909;

    // 0x1817302d4: xor r9, rdx
    r9 = v10406;

    // 0x1817302db: mov rax, r9
    rax = v10417;

    // 0x1817302e2: mov r11, r9
    r11 = v10417;

    // 0x18173033f: add r9, r8
    r9 = v10218;

    // 0x181730352: mov r8, qword ptr [rbp - 0x20]
    r8 = v9836;

    // 0x181730370: mov rax, r14
    rax = v9909;

    // 0x181730379: mov rdx, rax
    rdx = v10628;

    // 0x181730391: mov rdi, rcx
    rdi = v10681;

    // 0x181730398: or r10, rdi
    r10 = v10619;

    // 0x18173039b: mov rdx, r14
    rdx = v9909;

    // 0x1817303c7: mov r15, r14
    r15 = v9909;

    // 0x1817303ca: xor r15, rbx
    r15 = v10757;

    // 0x1817303d1: mov rax, r15
    rax = v10768;

    // 0x1817303dc: mov rdi, r15
    rdi = v10768;

    // 0x1817303f7: or r10, r11
    r10 = v10810;

    // 0x18173040b: mov rbx, r14
    rbx = v9909;

    // 0x18173040e: xor rbx, r11
    rbx = v10835;

    // 0x181730415: mov rax, rbx
    rax = v10846;

    // 0x18173041c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8879;

    // 0x181730423: mov r12, rbx
    r12 = v10846;

    // 0x181730452: mov rbx, r14
    rbx = v9909;

    // 0x181730455: xor rbx, r11
    rbx = v10908;

    // 0x18173045c: mov rax, rbx
    rax = v10919;

    // 0x181730463: mov r12, rbx
    r12 = v10919;

    // 0x18173048c: mov r11, r10
    r11 = v10817;

    // 0x1817304ab: mov r12, r14
    r12 = v9909;

    // 0x1817304ae: xor r12, r15
    r12 = v11011;

    // 0x1817304b5: mov rax, r12
    rax = v11022;

    // 0x1817304bc: mov r13, r12
    r13 = v11022;

    // 0x1817304fd: add rax, r11
    rax = v10987;

    // 0x181730500: sub rax, r9
    rax = v11119;

    // 0x181730512: mov r8, qword ptr [rbp - 0x20]
    r8 = v9836;

    // 0x181730520: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2398;

    // 0x18173054b: mov r10, rcx
    r10 = v11193;

    // 0x181730572: mov rsi, qword ptr [rdx + 0xb8]
    rsi = v9263;

    // 0x181730579: mov rbx, rsi
    rbx = v11255;

    // 0x181730583: neg rbx
    rbx = t98;

    // 0x18173058c: sbb r15, r15
    r15 = t99;

    // 0x181730596: add rcx, r9
    rcx = v11288;

    // 0x1817305a0: mov rcx, qword ptr [rdx]
    rcx = v8881;

    // 0x1817305aa: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x1817305b5: mov r9, qword ptr [rdx + 0x78]
    r9 = v8894;

    // 0x1817305c0: mov r9, qword ptr [rdx + 0x80]
    r9 = v8351;

    // 0x1817305ce: mov r8, qword ptr [rdx + 0xc8]
    r8 = v2051;

    // 0x1817305dc: mov r11, qword ptr [rdx + 0x120]
    r11 = v2058;

    // 0x1817305ea: mov r11, qword ptr [rdx + 0x148]
    r11 = v8942;

    // 0x1817305f8: mov r11, qword ptr [rdx + 0x140]
    r11 = v8934;

    // 0x181730606: mov r11, qword ptr [rdx + 0x178]
    r11 = v2057;

    // 0x18173060d: mov r12, qword ptr [rdx + 0x180]
    r12 = v9461;

    // 0x181730614: mov r13, qword ptr [rdx + 0x188]
    r13 = v9469;

    // 0x18173061b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11290;

    // 0x181730626: mov rdx, r10
    rdx = v11201;

    // 0x181730629: sub rdx, rsi
    rdx = t100;

    // 0x18173062c: mov rax, rdi
    rax = v11216;

    // 0x18173062f: sbb rax, 0
    rax = t101;

    // 0x181730633: mov rdi, qword ptr [rbp - 0x110]
    rdi = v11237;

    // 0x181730650: sub rbx, rdx
    rbx = v11270;

    // 0x18173065a: sbb r15, rax
    r15 = t102;

    // 0x181730664: add r12, rbx
    r12 = v11484;

    // 0x18173066e: adc r13, r15
    r13 = t103;

    // 0x181730678: mov rsi, r14
    rsi = v9909;

    // 0x18173068c: mov rax, r8
    rax = v11572;

    // 0x18173068f: sub rax, r14
    rax = v11574;

    // 0x181730692: mov rdi, r14
    rdi = v9909;

    // 0x181730699: mov r9, qword ptr [rbp - 0x78]
    r9 = v10535;

    // 0x18173069d: mov r11, r9
    r11 = v11597;

    // 0x1817306a4: add r11, rsi
    r11 = v11564;

    // 0x1817306ac: add rax, rsi
    rax = v11564;

    // 0x1817306b9: mov r10, qword ptr [rbp - 0x20]
    r10 = v9836;

    // 0x1817306ed: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10588;

    // 0x1817306f5: add r13, r15
    r13 = v11673;

    // 0x1817306f8: mov r14, qword ptr [rbp - 0x50]
    r14 = v9896;

    // 0x181730700: sub rax, r11
    rax = v11617;

    // 0x181730703: add r11, rdx
    r11 = v11562;

    // 0x181730721: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9942;

    // 0x181730727: mov r15, rcx
    r15 = v11753;

    // 0x18173072e: or rbx, r15
    rbx = v11727;

    // 0x181730756: or rbx, r15
    rbx = v11817;

    // 0x181730759: mov rsi, r8
    rsi = v11572;

    // 0x18173075f: mov r15, rdx
    r15 = v11562;

    // 0x181730769: mov rdx, r9
    rdx = v11597;

    // 0x18173076c: add rsi, rbx
    rsi = v11843;

    // 0x181730780: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10628;

    // 0x18173078d: or r12, rcx
    r12 = v11871;

    // 0x181730798: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10701;

    // 0x1817307b4: or r12, rcx
    r12 = v11959;

    // 0x1817307b7: mov r11, r8
    r11 = v11572;

    // 0x1817307c5: add r11, r12
    r11 = v11983;

    // 0x1817307c8: mov rax, r10
    rax = v11627;

    // 0x1817307d6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10588;

    // 0x1817307df: sub r11, rsi
    r11 = v11995;

    // 0x1817307e8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9909;

    // 0x181730802: mov r14, qword ptr [rbp - 0x10]
    r14 = v9942;

    // 0x18173080a: mov r13, r15
    r13 = v12105;

    // 0x181730811: or rbx, r13
    rbx = v12079;

    // 0x181730825: mov r9, qword ptr [rbp - 0x48]
    r9 = v10013;

    // 0x18173083d: or rbx, r13
    rbx = v12165;

    // 0x181730840: mov r13, r8
    r13 = v11572;

    // 0x181730854: mov r15, rdx
    r15 = v11855;

    // 0x181730857: add r13, rbx
    r13 = v12191;

    // 0x18173085a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9896;

    // 0x18173086e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10628;

    // 0x18173087b: or r12, rcx
    r12 = v12221;

    // 0x181730883: lea rcx, [rsi + r10]
    rcx = v12189;

    // 0x181730887: mov rbx, qword ptr [rbp - 0x80]
    rbx = v10701;

    // 0x1817308a5: or r12, rsi
    r12 = v12304;

    // 0x1817308a8: mov rax, r8
    rax = v11572;

    // 0x1817308b1: mov r11, r10
    r11 = v12189;

    // 0x1817308b4: mov r8, qword ptr [rbp - 0x60]
    r8 = v11087;

    // 0x1817308bc: add rax, r12
    rax = v12328;

    // 0x1817308bf: mov r10, qword ptr [rbp - 0x20]
    r10 = v9836;

    // 0x1817308dd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10588;

    // 0x1817308ec: sub rax, r13
    rax = v12344;

    // 0x1817308ef: lea rsi, [r11 + r13]
    rsi = v12336;

    // 0x1817308f3: mov r13, r11
    r13 = v12336;

    // 0x1817308fd: mov r12, qword ptr [rbp - 0x58]
    r12 = v9909;

    // 0x18173091b: mov r11, rsi
    r11 = v12465;

    // 0x181730922: or rax, r11
    rax = v12441;

    // 0x181730949: or rax, r11
    rax = v12523;

    // 0x181730953: mov rsi, r9
    rsi = v12537;

    // 0x18173095c: mov r14, r13
    r14 = v12420;

    // 0x181730963: add rsi, rax
    rsi = v12549;

    // 0x181730979: mov r13, qword ptr [rbp - 0x18]
    r13 = v10628;

    // 0x181730981: mov r11, rcx
    r11 = v12603;

    // 0x181730988: or rdi, r11
    rdi = v12577;

    // 0x18173099b: mov rdx, rbx
    rdx = v12279;

    // 0x1817309b2: or rdi, r11
    rdi = v12663;

    // 0x1817309bc: mov rax, rdi
    rax = v12670;

    // 0x1817309c2: mov r11, r9
    r11 = v12537;

    // 0x1817309cc: mov r9, r8
    r9 = v12338;

    // 0x1817309cf: add r11, rax
    r11 = v12690;

    // 0x181730a17: sub r11, rsi
    r11 = v12714;

    // 0x181730a1a: mov r8, qword ptr [rbp - 0x28]
    r8 = v10588;

    // 0x181730a26: add rax, rdi
    rax = v12768;

    // 0x181730a29: mov rdi, r12
    rdi = v12433;

    // 0x181730a4c: or r15, rcx
    r15 = v12827;

    // 0x181730a57: mov r14, rdx
    r14 = v12644;

    // 0x181730a6e: or r15, rcx
    r15 = v12904;

    // 0x181730a89: add rbx, r15
    rbx = v12930;

    // 0x181730aaa: lea rcx, [rsi + rdx]
    rcx = v12928;

    // 0x181730aae: mov r10, rdx
    r10 = v12928;

    // 0x181730ad1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10628;

    // 0x181730ad7: mov rsi, rdx
    rsi = v13028;

    // 0x181730ade: or rax, rsi
    rax = v13002;

    // 0x181730b03: or rax, rsi
    rax = v13085;

    // 0x181730b0d: mov r11, rdx
    r11 = v13106;

    // 0x181730b1a: add r11, rax
    r11 = v13122;

    // 0x181730b2d: mov rax, qword ptr [rbp - 0x10]
    rax = v9942;

    // 0x181730b3a: or r12, rax
    r12 = v13144;

    // 0x181730b4a: mov rax, qword ptr [rbp - 0x48]
    rax = v10013;

    // 0x181730b62: or r12, rax
    r12 = v13214;

    // 0x181730b65: mov rax, rdx
    rax = v13106;

    // 0x181730b70: mov rdx, qword ptr [rbp - 0x120]
    rdx = v11163;

    // 0x181730b87: add rsi, rax
    rsi = v13261;

    // 0x181730b94: mov r12, qword ptr [rbp - 0x20]
    r12 = v9836;

    // 0x181730ba2: mov r9, qword ptr [rbp - 0x50]
    r9 = v9896;

    // 0x181730baa: sub rax, rsi
    rax = v13288;

    // 0x181730bba: add rsi, rdx
    rsi = v13249;

    // 0x181730bc1: mov r14, r8
    r14 = v12795;

    // 0x181730bc4: add rsi, rcx
    rsi = v13320;

    // 0x181730bc7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11255;

    // 0x181730bce: lea eax, [rcx + 0x10]
    rax = t104;

    // 0x181730bd1: and eax, 0x3fffffff
    rax = t105;

    // 0x181730bd6: mov rdx, rcx
    rdx = v13342;

    // 0x181730bd9: mov r8, rcx
    r8 = v13342;

    // 0x181730bdc: shr rdx, 0x1e
    rdx = t106;

    // 0x181730be5: setb cl
    rcx = t107;

    // 0x181730be8: add edx, ecx
    rdx = t108;

    // 0x181730bea: mov rdi, rdx
    rdi = v13384;

    // 0x181730bed: shl rdi, 0x1e
    rdi = t109;

    // 0x181730bf1: or rax, rdi
    rax = t110;

    // 0x181730bf4: mov rdi, r8
    rdi = v13357;

    // 0x181730bf7: shr rdi, 0x3c
    rdi = t111;

    // 0x181730c01: sete dl
    rdx = t112;

    // 0x181730c04: and cl, dl
    rcx = t113;

    // 0x181730c06: add cl, dil
    rcx = t114;

    // 0x181730c13: and rdi, rax
    rdi = t115;

    // 0x181730c16: movzx eax, cl
    rax = t116;

    // 0x181730c19: shl rax, 0x3c
    rax = t117;

    // 0x181730c1d: or rdi, rax
    rdi = t118;

    // 0x181730c24: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11193;

    // 0x181730c2b: sub rcx, rdi
    rcx = t119;

    // 0x181730c2e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11216;

    // 0x181730c35: sbb rdx, r8
    rdx = t120;

    // 0x181730c40: mov rax, rcx
    rax = v13503;

    // 0x181730c43: mov r15, rcx
    r15 = v13503;

    // 0x181730c46: add rax, rdi
    rax = v13461;

    // 0x181730c49: mov rcx, rdx
    rcx = v13499;

    // 0x181730c4c: mov r13, rdx
    r13 = v13499;

    // 0x181730c4f: adc rcx, r8
    rcx = t121;

    // 0x181730c52: mov rdx, rdi
    rdx = v13461;

    // 0x181730c55: neg rdx
    rdx = t122;

    // 0x181730c58: mov r10, qword ptr [rbp - 0x58]
    r10 = v9909;

    // 0x181730c5c: sbb r10, r8
    r10 = t123;

    // 0x181730c63: add rdx, qword ptr [rbp - 0x88]
    rdx = t124;

    // 0x181730c6e: adc r10, 0
    r10 = t125;

    // 0x181730c82: mov r8, rdx
    r8 = v13553;

    // 0x181730c85: sub r8, r15
    r8 = v13612;

    // 0x181730c88: sbb r10, r13
    r10 = t126;

    // 0x181730c93: add r8, rax
    r8 = v13511;

    // 0x181730c96: adc r10, rcx
    r10 = t127;

    // 0x181730ca3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v11361;

    // 0x181730caa: mov r15, r9
    r15 = v13656;

    // 0x181730cad: xor r15, rbx
    r15 = t128;

    // 0x181730cb0: imul r15, rbx
    r15 = t129;

    // 0x181730cb4: mov rdi, r15
    rdi = v13667;

    // 0x181730cb7: shr rdi, 0x3c
    rdi = t130;

    // 0x181730cc0: mov r14, r15
    r14 = v13667;

    // 0x181730cc5: shr r14, cl
    r14 = t131;

    // 0x181730cc8: mov ecx, edi
    rcx = t132;

    // 0x181730cca: shr r14, cl
    r14 = t133;

    // 0x181730ce4: mov r13, r9
    r13 = v13656;

    // 0x181730ce7: xor r13, r11
    r13 = t134;

    // 0x181730cea: imul r13, r11
    r13 = t135;

    // 0x181730cee: mov rdi, r13
    rdi = v13742;

    // 0x181730cf1: shr rdi, 0x3c
    rdi = t136;

    // 0x181730cf5: mov rdx, r13
    rdx = v13742;

    // 0x181730cfa: shr rdx, cl
    rdx = t137;

    // 0x181730cfd: mov ecx, edi
    rcx = t138;

    // 0x181730cff: shr rdx, cl
    rdx = t139;

    // 0x181730d02: xor r14, r15
    r14 = t140;

    // 0x181730d05: imul r14, rbx
    r14 = t141;

    // 0x181730d09: xor rdx, r13
    rdx = t142;

    // 0x181730d0c: imul rdx, r11
    rdx = t143;

    // 0x181730d10: xor r14, rdx
    r14 = t144;

    // 0x181730d1d: mov r13, r9
    r13 = v13656;

    // 0x181730d20: xor r13, r15
    r13 = t145;

    // 0x181730d23: imul r13, r15
    r13 = t146;

    // 0x181730d27: mov rdi, r13
    rdi = v13816;

    // 0x181730d2a: shr rdi, 0x3c
    rdi = t147;

    // 0x181730d2e: mov r11, r13
    r11 = v13816;

    // 0x181730d33: shr r11, cl
    r11 = t148;

    // 0x181730d36: mov ecx, edi
    rcx = t149;

    // 0x181730d38: shr r11, cl
    r11 = t150;

    // 0x181730d45: add rbx, r14
    rbx = t151;

    // 0x181730d48: xor r11, r13
    r11 = t152;

    // 0x181730d4b: imul r11, r15
    r11 = t153;

    // 0x181730d4f: xor r11, rdx
    r11 = t154;

    // 0x181730d5c: mov r15, r9
    r15 = v13656;

    // 0x181730d5f: xor r15, r14
    r15 = t155;

    // 0x181730d62: imul r15, r14
    r15 = t156;

    // 0x181730d66: mov rdi, r15
    rdi = v13889;

    // 0x181730d69: shr rdi, 0x3c
    rdi = t157;

    // 0x181730d6d: mov r13, r15
    r13 = v13889;

    // 0x181730d72: shr r13, cl
    r13 = t158;

    // 0x181730d75: mov ecx, edi
    rcx = t159;

    // 0x181730d77: shr r13, cl
    r13 = t160;

    // 0x181730d84: xor rcx, r11
    rcx = t161;

    // 0x181730d87: xor r13, r15
    r13 = t162;

    // 0x181730d8a: imul r13, r14
    r13 = t163;

    // 0x181730d8e: xor r13, rdx
    r13 = t164;

    // 0x181730d9b: xor rdi, r13
    rdi = t165;

    // 0x181730da1: or rdi, rcx
    rdi = t166;

    // 0x181730da4: sete r11b
    r11 = t167;

    // 0x181730db2: mov rcx, r9
    rcx = v13656;

    // 0x181730db5: xor rcx, r14
    rcx = t168;

    // 0x181730db8: imul rcx, r14
    rcx = t169;

    // 0x181730dbc: mov rdi, rcx
    rdi = v13986;

    // 0x181730dbf: shr rdi, 0x3c
    rdi = t170;

    // 0x181730dc3: mov r15, rcx
    r15 = v13986;

    // 0x181730dc6: mov r9, rcx
    r9 = v13986;

    // 0x181730dcb: shr r15, cl
    r15 = t171;

    // 0x181730dce: mov ecx, edi
    rcx = t172;

    // 0x181730dd0: shr r15, cl
    r15 = t173;

    // 0x181730dd3: xor r15, r9
    r15 = t174;

    // 0x181730dd6: imul r15, r14
    r15 = t175;

    // 0x181730dda: xor r15, rdx
    r15 = t176;

    // 0x181730def: sete al
    rax = t177;

    // 0x181730df2: and eax, r11d
    rax = t178;

    // 0x181730df5: mov r14, rax
    r14 = v14055;

    // 0x181730e06: mov r13, qword ptr [rbp - 0x58]
    r13 = v9909;

    // 0x181730e0a: mov r9, r13
    r9 = v14077;

    // 0x181730e0d: xor r9, rdx
    r9 = v14075;

    // 0x181730e14: mov rax, r9
    rax = v14088;

    // 0x181730e1b: mov rdi, r9
    rdi = v14088;

    // 0x181730e1e: mov r15b, byte ptr [rbp - 0x34]
    r15 = t179;

    // 0x181730e22: mov ecx, r15d
    rcx = t180;

    // 0x181730e3e: mov r9, r13
    r9 = v14077;

    // 0x181730e41: xor r9, rdx
    r9 = v14135;

    // 0x181730e48: mov rax, r9
    rax = v14146;

    // 0x181730e4f: mov r11, r9
    r11 = v14146;

    // 0x181730e52: mov ecx, r15d
    rcx = t181;

    // 0x181730e64: imul rbx, r14
    rbx = t182;

    // 0x181730e6c: mov r12, qword ptr [rbp - 0x50]
    r12 = v9896;

    // 0x181730e80: sub rdx, rbx
    rdx = t183;

    // 0x181730ea5: setne bl
    rbx = t184;

    // 0x181730eb5: mov r11, r13
    r11 = v14077;

    // 0x181730eb8: xor r11, r9
    r11 = v14277;

    // 0x181730ebf: mov rax, r11
    rax = v14288;

    // 0x181730ec6: mov r14, r11
    r14 = v14288;

    // 0x181730ec9: mov ecx, r15d
    rcx = t185;

    // 0x181730ed4: movq xmm0, r10
    zmm0 = t186;

    // 0x181730ed9: movq xmm1, r8
    zmm1 = t187;

    // 0x181730efc: punpcklqdq xmm1, xmm0
    zmm1 = t188;

    // 0x181730f12: mov r9, r13
    r9 = v14077;

    // 0x181730f15: xor r9, r8
    r9 = v14375;

    // 0x181730f1c: mov rax, r9
    rax = v14386;

    // 0x181730f23: mov r10, r9
    r10 = v14386;

    // 0x181730f26: mov ecx, r15d
    rcx = t189;

    // 0x181730f88: mov r10, r13
    r10 = v14077;

    // 0x181730f8b: xor r10, r8
    r10 = v14527;

    // 0x181730f92: mov rax, r10
    rax = v14538;

    // 0x181730f99: mov r12, r10
    r12 = v14538;

    // 0x181730f9c: mov ecx, r15d
    rcx = t190;

    // 0x181730fad: mov rcx, rax
    rcx = v14574;

    // 0x181730fc2: add rdx, qword ptr [rbp - 0x10]
    rdx = v14191;

    // 0x181730fc6: mov rax, r12
    rax = v14605;

    // 0x181730fc9: sub rax, rdx
    rax = t191;

    // 0x181730fd6: add r9, rax
    r9 = t192;

    // 0x181730fe7: sub r11, rdx
    r11 = t193;

    // 0x181730fea: sub r11, r9
    r11 = v14646;

    // 0x181730ff7: mov rsi, r13
    rsi = v14077;

    // 0x181730ffa: xor rsi, rdi
    rsi = v14662;

    // 0x181731001: mov rax, rsi
    rax = v14673;

    // 0x181731008: mov r10, rsi
    r10 = v14673;

    // 0x181731027: mov r15, r13
    r15 = v14077;

    // 0x18173102a: xor r15, rbx
    r15 = v14715;

    // 0x181731031: mov rax, r15
    rax = v14726;

    // 0x181731038: mov rsi, r15
    rsi = v14726;

    // 0x181731051: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10588;

    // 0x18173108a: mov rbx, r13
    rbx = v14077;

    // 0x18173108d: xor rbx, r10
    rbx = v14837;

    // 0x181731094: mov rax, rbx
    rax = v14848;

    // 0x18173109b: mov r15, rbx
    r15 = v14848;

    // 0x1817310d5: mov rax, r13
    rax = v14077;

    // 0x1817310d8: mov r8, r13
    r8 = v14077;

    // 0x1817310db: xor rax, r15
    rax = v14927;

    // 0x1817310e2: mov rdi, rax
    rdi = v14940;

    // 0x1817310e9: mov r13, rax
    r13 = v14940;

    // 0x181731123: mov r15, rax
    r15 = v15021;

    // 0x181731130: xor r8, rdi
    r8 = v15030;

    // 0x181731137: mov rax, r8
    rax = v15039;

    // 0x18173113e: mov r13, r8
    r13 = v15039;

    // 0x181731156: sub r13, rdx
    r13 = t194;

    // 0x181731159: sub r13, r9
    r13 = v15090;

    // 0x18173115c: sub r13, r11
    r13 = v15098;

    // 0x181731169: add rax, r13
    rax = t195;

    // 0x18173116c: add rdx, qword ptr [rbp - 0x118]
    rdx = t196;

    // 0x181731173: add rdx, r9
    rdx = v15124;

    // 0x181731176: add rdx, r11
    rdx = v15132;

    // 0x181731183: add rcx, rdx
    rcx = t197;

    // 0x181731186: mov r8, r15
    r8 = v15028;

    // 0x181731194: add rcx, rax
    rcx = v15150;

    // 0x18173119e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v11335;

    // 0x1817311a5: mov rsi, qword ptr [rbp - 0x130]
    rsi = v11374;

    // 0x1817311ac: sub rsi, rdx
    rsi = t198;

    // 0x1817311b1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v14348;

    // 0x1817311c2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v14485;

    // 0x1817311cb: mov rax, qword ptr [rbp - 0x198]
    rax = v10257;

    // 0x1817311d9: or rax, qword ptr [rbp - 0x190]
    rax = v15235;

    // 0x1817311e7: or r8, qword ptr [rbp - 0x10]
    r8 = v14785;

    // 0x1817311eb: or rax, r8
    rax = v15249;

    // 0x1817311ee: or rax, rdi
    rax = v15263;

    // 0x1817311f1: imul rax, rsi
    rax = v15198;

    // 0x1817311f5: add rax, rdx
    rax = t199;

    // 0x1817311f8: mov r13, qword ptr [rbp - 0xe0]
    r13 = v8879;

    // 0x181731211: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9836;

    // 0x181731235: mov r9, qword ptr [rbp - 0x48]
    r9 = v14227;

    // 0x18173123d: add rsi, rax
    rsi = v15317;

    // 0x181731240: mov rdx, qword ptr [rbp - 0x140]
    rdx = v11348;

    // 0x181731247: sub rdx, rsi
    rdx = t200;

    // 0x181731254: add rax, rdx
    rax = t201;

    // 0x181731257: mov r10, qword ptr [rbp - 0x40]
    r10 = v14574;

    // 0x18173126f: sub rdx, rax
    rdx = v15400;

    // 0x18173127f: add rax, rsi
    rax = v15357;

    // 0x181731293: add rdx, rdi
    rdx = v15436;

    // 0x18173129d: mov rax, qword ptr [rbp - 0x58]
    rax = v9909;

    // 0x1817312a1: mov r15, qword ptr [rbp - 0x60]
    r15 = v13461;

    // 0x1817312a5: sub rax, r15
    rax = t202;

    // 0x1817312a8: mov rdx, r10
    rdx = v15385;

    // 0x1817312ab: or rdx, r9
    rdx = v15351;

    // 0x1817312b2: mov rax, qword ptr [rbp - 0xd8]
    rax = v11255;

    // 0x1817312b9: mov r14, rax
    r14 = v15492;

    // 0x1817312bc: sub r14, r15
    r14 = t203;

    // 0x1817312bf: sub r14, rdx
    r14 = v15496;

    // 0x1817312c2: add rdx, r15
    rdx = v15469;

    // 0x1817312c9: add r14, rdx
    r14 = v15512;

    // 0x1817312cc: mov r9, qword ptr [rbp - 0x148]
    r9 = v11400;

    // 0x1817312d3: sub r9, r15
    r9 = t202;

    // 0x1817312d6: mov rdi, qword ptr [rbp - 0x150]
    rdi = v11387;

    // 0x1817312dd: sbb rdi, rax
    rdi = t204;

    // 0x1817312e0: mov r11, rax
    r11 = v15492;

    // 0x181731308: mov rax, qword ptr [rbp - 0x110]
    rax = v11237;

    // 0x18173130f: or rax, rsi
    rax = v15599;

    // 0x181731319: add rdx, rdi
    rdx = v15615;

    // 0x18173131c: add r15, rax
    r15 = v15469;

    // 0x18173131f: mov r10, rdx
    r10 = v15624;

    // 0x181731322: adc r10, r11
    r10 = t205;

    // 0x181731325: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10588;

    // 0x181731345: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13553;

    // 0x181731349: sub rcx, rax
    rcx = v15693;

    // 0x18173134c: mov rax, qword ptr [rbp - 0x68]
    rax = v13572;

    // 0x181731350: sbb rax, rdx
    rax = t206;

    // 0x181731362: add rcx, r15
    rcx = v15632;

    // 0x181731369: adc rax, r10
    rax = t207;

    // 0x18173136c: mov rcx, rax
    rcx = v15751;

    // 0x181731379: mov r10, qword ptr [rbp - 0x58]
    r10 = v9909;

    // 0x18173138b: mov rax, r10
    rax = v15763;

    // 0x181731392: mov r11, qword ptr [rbp - 0x128]
    r11 = v12768;

    // 0x181731399: add r11, rax
    r11 = v15777;

    // 0x18173139c: mov r15, qword ptr [rbp - 0x48]
    r15 = v14227;

    // 0x1817313a4: add rdx, r11
    rdx = v15789;

    // 0x1817313ae: sub r9, r11
    r9 = v15808;

    // 0x1817313b1: sub rax, r11
    rax = v15773;

    // 0x1817313b4: add rax, qword ptr [rbp - 0x88]
    rax = v12670;

    // 0x1817313bb: mov r13, qword ptr [rbp - 0x40]
    r13 = v14574;

    // 0x1817313c3: add rdx, r9
    rdx = v15838;

    // 0x1817313c6: sub rax, r9
    rax = v15828;

    // 0x1817313cd: add rax, rdx
    rax = v15842;

    // 0x1817313d0: mov r9, qword ptr [rbp - 0x158]
    r9 = v11469;

    // 0x1817313d7: add r9, qword ptr [rbp - 0xd8]
    r9 = v11255;

    // 0x1817313de: mov r11, qword ptr [rbp - 0x168]
    r11 = v11454;

    // 0x1817313e5: adc r11, 0
    r11 = t208;

    // 0x1817313e9: mov r8, qword ptr [rbp - 0x160]
    r8 = v11541;

    // 0x1817313f4: mov rdx, qword ptr [rbp - 0x170]
    rdx = v11522;

    // 0x1817313ff: add r9, rdx
    r9 = v15872;

    // 0x181731402: mov r14, r9
    r14 = v15902;

    // 0x181731405: mov r9, rdx
    r9 = v15898;

    // 0x181731408: adc r11, r8
    r11 = t209;

    // 0x18173140b: mov rbx, r11
    rbx = v15914;

    // 0x18173140e: mov r11, r8
    r11 = v15892;

    // 0x181731411: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8879;

    // 0x18173141f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v11484;

    // 0x181731426: add rsi, r10
    rsi = v15939;

    // 0x181731429: mov r8, qword ptr [rbp - 0x180]
    r8 = v11503;

    // 0x181731430: adc r8, 0
    r8 = t210;

    // 0x181731434: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15732;

    // 0x18173143f: sub rsi, r9
    rsi = v15941;

    // 0x181731442: sbb r8, r11
    r8 = t211;

    // 0x181731454: add rsi, r14
    rsi = v15910;

    // 0x181731457: adc r8, rbx
    r8 = t212;

    // 0x181731472: add rax, qword ptr [rbp - 0x118]
    rax = t213;

    // 0x181731479: add rax, r12
    rax = t214;

    // 0x181731483: mov r12, rdx
    r12 = v15926;

    // 0x181731490: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14055;

    // 0x181731494: imul rax, rcx
    rax = t215;

    // 0x1817314a2: imul rsi, rcx
    rsi = t216;

    // 0x1817314b0: add rdx, rsi
    rdx = t217;

    // 0x1817314b7: sub rsi, rdx
    rsi = v16086;

    // 0x1817314c4: add rdi, rsi
    rdi = t218;

    // 0x1817314cb: sub rsi, rdi
    rsi = v16104;

    // 0x1817314d8: add r8, rsi
    r8 = t219;

    // 0x1817314e0: sub rsi, r8
    rsi = v16126;

    // 0x1817314ed: add r9, rsi
    r9 = t220;

    // 0x1817314f8: add rax, qword ptr [rbp - 0x108]
    rax = t221;

    // 0x1817314ff: add rax, rdx
    rax = v16170;

    // 0x181731502: add rax, rdi
    rax = v16178;

    // 0x181731505: add rax, r8
    rax = v16186;

    // 0x181731508: add rax, r9
    rax = v16194;

    // 0x181731515: add rdx, rax
    rdx = t222;

    // 0x181731518: add rdx, qword ptr [rbp - 0xd0]
    rdx = t223;

    // 0x181731526: pop rbp
    rbp = v9796;

    // 0x1803ad63c: mov rsp, r12
    rsp = v16074;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15281;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15448;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15524;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t224;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15862;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t225;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v16270;

    // 0x180185aa0: mov rbx, rcx
    rbx = v16268;

    // 0x180185aad: mov rdx, rcx
    rdx = v16268;

    // 0x180185ab0: imul rdx, rax
    rdx = t226;

    // 0x180185ab4: mov r15, rdx
    r15 = v16422;

    // 0x180185ab7: shr r15, 0x20
    r15 = t227;

    // 0x180185abb: mov rcx, rdx
    rcx = v16422;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t228;

    // 0x180185ac2: shr r15, cl
    r15 = t229;

    // 0x180185ac5: xor r15, rdx
    r15 = t230;

    // 0x180185ac8: imul r15, rax
    r15 = t231;

    // 0x180185acc: xor r15, rbx
    r15 = t232;

    // 0x180185ad9: imul rax, r15
    rax = t233;

    // 0x180185ae4: neg rax
    rax = t234;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t235;

    // 0x180185b00: neg rax
    rax = t236;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t237;

    // 0x180185b1c: neg rax
    rax = t238;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t239;

    // 0x180185b38: neg rax
    rax = t240;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t241;

    // 0x180185b57: xor r8, rbx
    r8 = t242;

    // 0x180185b5a: xor r8, rax
    r8 = t243;

    // 0x180185b67: imul rax, r15
    rax = t244;

    // 0x180185b72: sub r9, rax
    r9 = t245;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t253;
    *(uint8_t*)0x7fff001fee7e = t254;
    *(uint8_t*)0x7fff001fee7d = t255;
    *(uint8_t*)0x7fff001fee7c = t256;
    *(uint8_t*)0x7fff001fee7b = t257;
    *(uint8_t*)0x7fff001fee7a = t258;
    *(uint8_t*)0x7fff001fee79 = t259;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t267;
    *(uint8_t*)0x7fff001feebe = t268;
    *(uint8_t*)0x7fff001feebd = t269;
    *(uint8_t*)0x7fff001feebc = t270;
    *(uint8_t*)0x7fff001feebb = t271;
    *(uint8_t*)0x7fff001feeba = t272;
    *(uint8_t*)0x7fff001feeb9 = t273;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t274;
    *(uint8_t*)0x7fff001feec6 = t275;
    *(uint8_t*)0x7fff001feec5 = t276;
    *(uint8_t*)0x7fff001feec4 = t277;
    *(uint8_t*)0x7fff001feec3 = t278;
    *(uint8_t*)0x7fff001feec2 = t279;
    *(uint8_t*)0x7fff001feec1 = t280;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t281;
    *(uint8_t*)0x7fff001feee6 = t282;
    *(uint8_t*)0x7fff001feee5 = t283;
    *(uint8_t*)0x7fff001feee4 = t284;
    *(uint8_t*)0x7fff001feee3 = t285;
    *(uint8_t*)0x7fff001feee2 = t286;
    *(uint8_t*)0x7fff001feee1 = t287;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t288;
    *(uint8_t*)0x7fff001feefe = t289;
    *(uint8_t*)0x7fff001feefd = t290;
    *(uint8_t*)0x7fff001feefc = t291;
    *(uint8_t*)0x7fff001feefb = t292;
    *(uint8_t*)0x7fff001feefa = t293;
    *(uint8_t*)0x7fff001feef9 = t294;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t295;
    *(uint8_t*)0x7fff001fef0e = t296;
    *(uint8_t*)0x7fff001fef0d = t297;
    *(uint8_t*)0x7fff001fef0c = t298;
    *(uint8_t*)0x7fff001fef0b = t299;
    *(uint8_t*)0x7fff001fef0a = t300;
    *(uint8_t*)0x7fff001fef09 = t301;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t302;
    *(uint8_t*)0x7fff001fef36 = t303;
    *(uint8_t*)0x7fff001fef35 = t304;
    *(uint8_t*)0x7fff001fef34 = t305;
    *(uint8_t*)0x7fff001fef33 = t306;
    *(uint8_t*)0x7fff001fef32 = t307;
    *(uint8_t*)0x7fff001fef31 = t308;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t316;
    *(uint8_t*)0x7fff001fef7e = t317;
    *(uint8_t*)0x7fff001fef7d = t318;
    *(uint8_t*)0x7fff001fef7c = t319;
    *(uint8_t*)0x7fff001fef7b = t320;
    *(uint8_t*)0x7fff001fef7a = t321;
    *(uint8_t*)0x7fff001fef79 = t322;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t323;
    *(uint8_t*)0x7fff001fefbe = t324;
    *(uint8_t*)0x7fff001fefbd = t325;
    *(uint8_t*)0x7fff001fefbc = t326;
    *(uint8_t*)0x7fff001fefbb = t327;
    *(uint8_t*)0x7fff001fefba = t328;
    *(uint8_t*)0x7fff001fefb9 = t329;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180391aa5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18141cc43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18141cc54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ab9503: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ab951c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180ab9533: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2813;

    // 0x180ab9546: cmp r11, rdx
    *(bytes<0>*)<sym> = v2833;

    // 0x180ab957d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2904;

    // 0x180ab95f4: mov dword ptr [rbp - 0x60], r15d
    *(uint32_t*)0x7fff001fedd0 = 0x888299f8;

    // 0x180ab9674: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe5b51c6b7aba2cbb;

    // 0x180ab9682: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3215;

    // 0x180ab9694: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6bee18a88c3a0247;

    // 0x180ab96aa: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6bee18a88c3a0248;

    // 0x180ab96b3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3268;

    // 0x180ab96c3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfc21515d3f55a428;

    // 0x180ab96c9: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3300;

    // 0x180ab96da: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfc21515d3f55a427;

    // 0x180ab96f8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3354;

    // 0x180ab9700: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3367;

    // 0x180ab970e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5934e33089fda795;

    // 0x180ab9724: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5934e33089fda796;

    // 0x180ab9727: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x180ab972e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3424;

    // 0x180ab9740: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180ab9752: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3470;

    // 0x180ab975f: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x180ab9779: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3549;

    // 0x180ab977d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab98a5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbecaecf193136f2e;

    // 0x180ab98c3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3966;

    // 0x180ab9904: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4051;

    // 0x180ab994a: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v4120;

    // 0x180ab996c: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4157;

    // 0x180ab9977: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4176;

    // 0x180ab9982: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4191;

    // 0x180ab999b: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab99a2: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2859;

    // 0x180ab99e1: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180ab99fd: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9a37: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4441;

    // 0x180ab9a72: cmp rdx, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = v4521;

    // 0x180ab9aaf: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180ab9ac3: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9afc: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v4729;

    // 0x180ab9b0b: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v4750;

    // 0x180ab9b1f: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4769;

    // 0x180ab9b3a: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4812;

    // 0x180ab9b53: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9b8f: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4895;

    // 0x180ab9bbf: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v4959;

    // 0x180ab9bce: mov qword ptr [rbp - 0x180], r9
    *(uint64_t*)0x7fff001fecb0 = v4980;

    // 0x180ab9bd5: cmp rdx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c0f: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c27: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab9c56: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5166;

    // 0x180ab9c69: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5226;

    // 0x180ab9cb5: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5307;

    // 0x180ab9d39: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xec;
    *(uint64_t*)0x7fff001fec70 = v5447;

    // 0x180ab9d6f: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v5499;

    // 0x180ab9d7a: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5514;

    // 0x180ab9d8b: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t330;

    // 0x180ab9d8f: adc ecx, 0
    *(bytes<0>*)<sym> = t331;

    // 0x180ab9d99: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t332;
    *(uint8_t*)0x7fff001fec86 = t333;
    *(uint8_t*)0x7fff001fec85 = t334;
    *(uint8_t*)0x7fff001fec84 = t335;
    *(uint8_t*)0x7fff001fec83 = t336;
    *(uint8_t*)0x7fff001fec82 = t337;
    *(uint8_t*)0x7fff001fec81 = t338;
    *(uint64_t*)0x7fff001fec80 = v5564;

    // 0x180ab9da0: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4872;

    // 0x180ab9dea: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v5701;

    // 0x180ab9df4: mov qword ptr [rbp - 0x190], r10
    *(uint64_t*)0x7fff001feca0 = v5720;

    // 0x180ab9e2a: mov ecx, edi
    *(bytes<0>*)<sym> = t339;

    // 0x180ab9e55: mov ecx, edi
    *(bytes<0>*)<sym> = t340;

    // 0x180ab9e8e: mov ecx, edi
    *(bytes<0>*)<sym> = t341;

    // 0x180ab9eaa: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t342;
    *(uint8_t*)0x7fff001fedde = t343;
    *(uint8_t*)0x7fff001feddd = t344;
    *(uint8_t*)0x7fff001feddc = t345;
    *(uint8_t*)0x7fff001feddb = t346;
    *(uint8_t*)0x7fff001fedda = t347;
    *(uint8_t*)0x7fff001fedd9 = t348;
    *(uint64_t*)0x7fff001fedd8 = v5807;

    // 0x180ab9ed1: mov ecx, edi
    *(bytes<0>*)<sym> = t349;

    // 0x180ab9f27: mov ecx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x180ab9f42: cmp r13, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x180ab9f76: and esi, r10d
    *(bytes<0>*)<sym> = t352;

    // 0x180ab9f79: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t353;
    *(uint8_t*)0x7fff001fedc6 = t354;
    *(uint8_t*)0x7fff001fedc5 = t355;
    *(uint8_t*)0x7fff001fedc4 = t356;
    *(uint8_t*)0x7fff001fedc3 = t357;
    *(uint8_t*)0x7fff001fedc2 = t358;
    *(uint8_t*)0x7fff001fedc1 = t359;
    *(uint64_t*)0x7fff001fedc0 = v6189;

    // 0x180ab9fb8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t360;
    *(uint8_t*)0x7fff001fee2e = t361;
    *(uint8_t*)0x7fff001fee2d = t362;
    *(uint8_t*)0x7fff001fee2c = t363;
    *(uint8_t*)0x7fff001fee2b = t364;
    *(uint8_t*)0x7fff001fee2a = t365;
    *(uint8_t*)0x7fff001fee29 = t366;
    *(uint64_t*)0x7fff001fee28 = v6273;

    // 0x180ab9fd9: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6309;

    // 0x180ab9ff3: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v6342;

    // 0x180ab9ffd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6360;

    // 0x180aba034: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6419;

    // 0x180aba03c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t367;
    *(uint8_t*)0x7fff001fecd6 = t368;
    *(uint8_t*)0x7fff001fecd5 = t369;
    *(uint8_t*)0x7fff001fecd4 = t370;
    *(uint8_t*)0x7fff001fecd3 = t371;
    *(uint8_t*)0x7fff001fecd2 = t372;
    *(uint8_t*)0x7fff001fecd1 = t373;
    *(uint64_t*)0x7fff001fecd0 = v6432;

    // 0x180aba04a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t374;
    *(uint8_t*)0x7fff001fecc6 = t375;
    *(uint8_t*)0x7fff001fecc5 = t376;
    *(uint8_t*)0x7fff001fecc4 = t377;
    *(uint8_t*)0x7fff001fecc3 = t378;
    *(uint8_t*)0x7fff001fecc2 = t379;
    *(uint8_t*)0x7fff001fecc1 = t380;
    *(uint64_t*)0x7fff001fecc0 = v6445;

    // 0x180aba058: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t381;
    *(uint8_t*)0x7fff001fecde = t382;
    *(uint8_t*)0x7fff001fecdd = t383;
    *(uint8_t*)0x7fff001fecdc = t384;
    *(uint8_t*)0x7fff001fecdb = t385;
    *(uint8_t*)0x7fff001fecda = t386;
    *(uint8_t*)0x7fff001fecd9 = t387;
    *(uint64_t*)0x7fff001fecd8 = v6458;

    // 0x180aba066: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v6471;

    // 0x180aba074: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v6484;

    // 0x180aba089: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6499;

    // 0x180aba097: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v6512;

    // 0x180aba0a9: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t388;
    *(uint8_t*)0x7fff001fece6 = t389;
    *(uint8_t*)0x7fff001fece5 = t390;
    *(uint8_t*)0x7fff001fece4 = t391;
    *(uint8_t*)0x7fff001fece3 = t392;
    *(uint8_t*)0x7fff001fece2 = t393;
    *(uint8_t*)0x7fff001fece1 = t394;
    *(uint64_t*)0x7fff001fece0 = v6497;

    // 0x180aba0c2: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v6542;

    // 0x180aba0dd: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v6577;

    // 0x180aba136: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6688;

    // 0x180aba1a8: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6815;

    // 0x180aba28b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7088;

    // 0x180aba2e3: mov dword ptr [rsi + rcx], r10d
    *(uint32_t*)0x7fff001fece0 = 0x968bb34f;

    // 0x180aba2fc: mov qword ptr [r8 + rsi], rcx
    *(uint64_t*)0x7fff001fece0 = v7173;

    // 0x180aba317: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe87583c6e58b409;

    // 0x180aba32c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7231;

    // 0x180aba362: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v7306;

    // 0x180aba36f: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t395;
    *(uint8_t*)0x7fff001feda6 = t396;
    *(uint8_t*)0x7fff001feda5 = t397;
    *(uint8_t*)0x7fff001feda4 = t398;
    *(uint8_t*)0x7fff001feda3 = t399;
    *(uint8_t*)0x7fff001feda2 = t400;
    *(uint8_t*)0x7fff001feda1 = t401;
    *(uint64_t*)0x7fff001feda0 = v6904;

    // 0x180aba37c: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v7101;

    // 0x180aba425: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7538;

    // 0x180aba43c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe5415a4021cd3c0d;

    // 0x180aba443: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180aba48a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfeff220ee4404261;

    // 0x180aba4a9: mov qword ptr [rbp - 0x128], r13
    *(uint64_t*)0x7fff001fed08 = v6998;

    // 0x180aba4dd: mov qword ptr [r12 + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v7744;

    // 0x180aba4f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1cf83752f161d5f9;

    // 0x180aba500: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180aba540: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v7876;

    // 0x180aba586: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t402;
    *(uint8_t*)0x7fff001fede6 = t403;
    *(uint8_t*)0x7fff001fede5 = t404;
    *(uint8_t*)0x7fff001fede4 = t405;
    *(uint8_t*)0x7fff001fede3 = t406;
    *(uint8_t*)0x7fff001fede2 = t407;
    *(uint8_t*)0x7fff001fede1 = t408;
    *(uint64_t*)0x7fff001fede0 = v7968;

    // 0x180aba606: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t409;
    *(uint8_t*)0x7fff001fed46 = t410;
    *(uint8_t*)0x7fff001fed45 = t411;
    *(uint8_t*)0x7fff001fed44 = t412;
    *(uint8_t*)0x7fff001fed43 = t413;
    *(uint8_t*)0x7fff001fed42 = t414;
    *(uint8_t*)0x7fff001fed41 = t415;
    *(uint64_t*)0x7fff001fed40 = v8104;

    // 0x180aba63d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8156;

    // 0x180aba6c6: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v7863;

    // 0x180aba6f9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t416;
    *(uint8_t*)0x7fff001fed3e = t417;
    *(uint8_t*)0x7fff001fed3d = t418;
    *(uint8_t*)0x7fff001fed3c = t419;
    *(uint8_t*)0x7fff001fed3b = t420;
    *(uint8_t*)0x7fff001fed3a = t421;
    *(uint8_t*)0x7fff001fed39 = t422;
    *(uint64_t*)0x7fff001fed38 = v8409;

    // 0x180aba755: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8512;

    // 0x180aba760: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8532;

    // 0x180aba7e6: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v8640;

    // 0x180aba7fe: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v8729;

    // 0x180aba829: movups xmmword ptr [r12 + r13], xmm1
    *(uint128_t*)0x7fff001fece0 = 0x10;

    // 0x180aba845: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t423;
    *(uint8_t*)0x7fff001fee46 = t424;
    *(uint8_t*)0x7fff001fee45 = t425;
    *(uint8_t*)0x7fff001fee44 = t426;
    *(uint8_t*)0x7fff001fee43 = t427;
    *(uint8_t*)0x7fff001fee42 = t428;
    *(uint8_t*)0x7fff001fee41 = t429;
    *(uint64_t*)0x7fff001fee40 = v8881;

    // 0x180aba850: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t430;
    *(uint8_t*)0x7fff001feebe = t431;
    *(uint8_t*)0x7fff001feebd = t432;
    *(uint8_t*)0x7fff001feebc = t433;
    *(uint8_t*)0x7fff001feebb = t434;
    *(uint8_t*)0x7fff001feeba = t435;
    *(uint8_t*)0x7fff001feeb9 = t436;
    *(uint64_t*)0x7fff001feeb8 = v8894;

    // 0x180aba85b: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t437;
    *(uint8_t*)0x7fff001feec6 = t438;
    *(uint8_t*)0x7fff001feec5 = t439;
    *(uint8_t*)0x7fff001feec4 = t440;
    *(uint8_t*)0x7fff001feec3 = t441;
    *(uint8_t*)0x7fff001feec2 = t442;
    *(uint8_t*)0x7fff001feec1 = t443;
    *(uint64_t*)0x7fff001feec0 = v8351;

    // 0x180aba96a: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t444;
    *(uint8_t*)0x7fff001feefe = t445;
    *(uint8_t*)0x7fff001feefd = t446;
    *(uint8_t*)0x7fff001feefc = t447;
    *(uint8_t*)0x7fff001feefb = t448;
    *(uint8_t*)0x7fff001feefa = t449;
    *(uint8_t*)0x7fff001feef9 = t450;
    *(uint64_t*)0x7fff001feef8 = v9263;

    // 0x180aba97b: mov qword ptr [r12 + 0x148], rsi
    *(uint64_t*)0x7fff001fef88 = v8942;

    // 0x180aba99e: mov qword ptr [r12 + 0x140], r14
    *(uint64_t*)0x7fff001fef80 = v8934;

    // 0x180aba9c4: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v9119;

    // 0x180aba9ed: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v9469;

    // 0x180aba9f5: mov qword ptr [r12 + 0x180], r9
    *(uint64_t*)0x7fff001fefc0 = v9461;

    // 0x180abaa45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9557;

    // 0x1817300f8: push rbp
    *(uint8_t*)0x7fff001fee37 = t451;
    *(uint8_t*)0x7fff001fee36 = t452;
    *(uint8_t*)0x7fff001fee35 = t453;
    *(uint8_t*)0x7fff001fee34 = t454;
    *(uint8_t*)0x7fff001fee33 = t455;
    *(uint8_t*)0x7fff001fee32 = t456;
    *(uint8_t*)0x7fff001fee31 = t457;
    *(uint64_t*)0x7fff001fee30 = v9796;

    // 0x181730106: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v8879;

    // 0x181730121: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe20fa93d5b72b609;

    // 0x181730127: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9855;

    // 0x18173013b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe20fa93d5b72b60a;

    // 0x18173013e: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x5a;
    *(uint8_t*)0x7fff001fee16 = 0x52;
    *(uint8_t*)0x7fff001fee15 = 0x68;
    *(uint8_t*)0x7fff001fee14 = 0x1f;
    *(uint8_t*)0x7fff001fee13 = 0x1a;
    *(uint8_t*)0x7fff001fee12 = 0xa6;
    *(uint8_t*)0x7fff001fee11 = 0x6e;
    *(uint64_t*)0x7fff001fee10 = v9836;

    // 0x181730146: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9896;

    // 0x18173015b: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x181730170: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9942;

    // 0x181730176: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18173017b: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730198: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10013;

    // 0x18173019e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730249: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb4d6ad7252fb0b3;

    // 0x181730250: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10257;

    // 0x18173025c: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x181730299: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v10210;

    // 0x1817302ae: cmp r11, rax
    *(bytes<0>*)<sym> = 0x92dc85ccd6c540c3;

    // 0x1817302b4: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10382;

    // 0x1817302c1: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1817302fa: mov dword ptr [rbp - 0xc8], r15d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x181730310: cmp r11, rax
    *(bytes<0>*)<sym> = 0x59f7b69e98524524;

    // 0x181730316: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10499;

    // 0x181730325: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x181730337: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10535;

    // 0x181730356: cmp r8, rax
    *(bytes<0>*)<sym> = 0x963ad9a69984a11a;

    // 0x18173035c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10588;

    // 0x18173036a: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18173037c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10628;

    // 0x181730382: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181730387: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817303a2: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v10701;

    // 0x1817303a9: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730469: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x66;

    // 0x1817304de: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4d4bc075f7dba98f;

    // 0x1817304eb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11087;

    // 0x181730519: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xda;
    *(uint8_t*)0x7fff001fed8e = 0xd4;
    *(uint8_t*)0x7fff001fed8d = 0x1e;
    *(uint8_t*)0x7fff001fed8c = 0xaf;
    *(uint64_t*)0x7fff001fed88 = v11143;

    // 0x18173052a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xda;
    *(uint8_t*)0x7fff001fed16 = 0xd4;
    *(uint8_t*)0x7fff001fed15 = 0x9e;
    *(uint8_t*)0x7fff001fed14 = 0xae;
    *(uint8_t*)0x7fff001fed13 = 0xb0;
    *(uint8_t*)0x7fff001fed12 = 0xde;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v11163;

    // 0x18173054e: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v11193;

    // 0x18173055e: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v11216;

    // 0x18173056b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11237;

    // 0x18173057c: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t458;
    *(uint8_t*)0x7fff001fed5e = t459;
    *(uint8_t*)0x7fff001fed5d = t460;
    *(uint8_t*)0x7fff001fed5c = t461;
    *(uint8_t*)0x7fff001fed5b = t462;
    *(uint8_t*)0x7fff001fed5a = t463;
    *(uint8_t*)0x7fff001fed59 = t464;
    *(uint64_t*)0x7fff001fed58 = v11255;

    // 0x181730599: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v11290;

    // 0x1817305a3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t465;
    *(uint8_t*)0x7fff001fed1e = t466;
    *(uint8_t*)0x7fff001fed1d = t467;
    *(uint8_t*)0x7fff001fed1c = t468;
    *(uint8_t*)0x7fff001fed1b = t469;
    *(uint8_t*)0x7fff001fed1a = t470;
    *(uint8_t*)0x7fff001fed19 = t471;
    *(uint64_t*)0x7fff001fed18 = v11309;

    // 0x1817305ae: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v11322;

    // 0x1817305b9: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t472;
    *(uint8_t*)0x7fff001fecfe = t473;
    *(uint8_t*)0x7fff001fecfd = t474;
    *(uint8_t*)0x7fff001fecfc = t475;
    *(uint8_t*)0x7fff001fecfb = t476;
    *(uint8_t*)0x7fff001fecfa = t477;
    *(uint8_t*)0x7fff001fecf9 = t478;
    *(uint64_t*)0x7fff001fecf8 = v11335;

    // 0x1817305c7: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t479;
    *(uint8_t*)0x7fff001fecf6 = t480;
    *(uint8_t*)0x7fff001fecf5 = t481;
    *(uint8_t*)0x7fff001fecf4 = t482;
    *(uint8_t*)0x7fff001fecf3 = t483;
    *(uint8_t*)0x7fff001fecf2 = t484;
    *(uint8_t*)0x7fff001fecf1 = t485;
    *(uint64_t*)0x7fff001fecf0 = v11348;

    // 0x1817305d5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t486;
    *(uint8_t*)0x7fff001fed76 = t487;
    *(uint8_t*)0x7fff001fed75 = t488;
    *(uint8_t*)0x7fff001fed74 = t489;
    *(uint8_t*)0x7fff001fed73 = t490;
    *(uint8_t*)0x7fff001fed72 = t491;
    *(uint8_t*)0x7fff001fed71 = t492;
    *(uint64_t*)0x7fff001fed70 = v11361;

    // 0x1817305e3: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t493;
    *(uint8_t*)0x7fff001fed06 = t494;
    *(uint8_t*)0x7fff001fed05 = t495;
    *(uint8_t*)0x7fff001fed04 = t496;
    *(uint8_t*)0x7fff001fed03 = t497;
    *(uint8_t*)0x7fff001fed02 = t498;
    *(uint8_t*)0x7fff001fed01 = t499;
    *(uint64_t*)0x7fff001fed00 = v11374;

    // 0x1817305f1: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11387;

    // 0x1817305ff: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11400;

    // 0x181730622: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001fed97 = t500;
    *(uint8_t*)0x7fff001fed96 = t501;
    *(uint8_t*)0x7fff001fed95 = t502;
    *(uint8_t*)0x7fff001fed94 = t503;
    *(uint8_t*)0x7fff001fed93 = t504;
    *(uint8_t*)0x7fff001fed92 = t505;
    *(uint8_t*)0x7fff001fed91 = t506;
    *(uint64_t*)0x7fff001fed90 = v11413;

    // 0x18173063e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11454;

    // 0x181730649: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11469;

    // 0x181730653: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t507;
    *(uint8_t*)0x7fff001fecbe = t508;
    *(uint8_t*)0x7fff001fecbd = t509;
    *(uint8_t*)0x7fff001fecbc = t510;
    *(uint8_t*)0x7fff001fecbb = t511;
    *(uint8_t*)0x7fff001fecba = t512;
    *(uint8_t*)0x7fff001fecb9 = t513;
    *(uint64_t*)0x7fff001fecb8 = v11484;

    // 0x18173065d: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = t514;
    *(uint8_t*)0x7fff001fecb6 = t515;
    *(uint8_t*)0x7fff001fecb5 = t516;
    *(uint8_t*)0x7fff001fecb4 = t517;
    *(uint8_t*)0x7fff001fecb3 = t518;
    *(uint8_t*)0x7fff001fecb2 = t519;
    *(uint8_t*)0x7fff001fecb1 = t520;
    *(uint64_t*)0x7fff001fecb0 = v11503;

    // 0x181730667: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = t521;
    *(uint8_t*)0x7fff001fecc6 = t522;
    *(uint8_t*)0x7fff001fecc5 = t523;
    *(uint8_t*)0x7fff001fecc4 = t524;
    *(uint8_t*)0x7fff001fecc3 = t525;
    *(uint8_t*)0x7fff001fecc2 = t526;
    *(uint8_t*)0x7fff001fecc1 = t527;
    *(uint64_t*)0x7fff001fecc0 = v11522;

    // 0x181730671: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t528;
    *(uint8_t*)0x7fff001fecd6 = t529;
    *(uint8_t*)0x7fff001fecd5 = t530;
    *(uint8_t*)0x7fff001fecd4 = t531;
    *(uint8_t*)0x7fff001fecd3 = t532;
    *(uint8_t*)0x7fff001fecd2 = t533;
    *(uint8_t*)0x7fff001fecd1 = t534;
    *(uint64_t*)0x7fff001fecd0 = v11541;

    // 0x181730695: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9909;

    // 0x18173071a: cmp ebx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730734: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173077c: cmp r12d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x18;

    // 0x181730796: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173079f: mov qword ptr [rax + r11], r13
    *(uint64_t*)0x7fff001fed90 = v11687;

    // 0x1817307fc: cmp ebx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730817: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173086a: cmp r12d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x181730880: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817308fa: mov dword ptr [rax + rsi], ecx
    *(uint32_t*)0x7fff001fed90 = 0xb0764533;

    // 0x181730911: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730928: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730973: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18173098e: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817309b5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12670;

    // 0x181730a10: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x2e;
    *(uint8_t*)0x7fff001fed0e = 0x83;
    *(uint8_t*)0x7fff001fed0d = 0x24;
    *(uint8_t*)0x7fff001fed0c = 0xa4;
    *(uint8_t*)0x7fff001fed0b = 0xef;
    *(uint8_t*)0x7fff001fed0a = 0x83;
    *(uint8_t*)0x7fff001fed09 = 0x72;
    *(uint64_t*)0x7fff001fed08 = v12768;

    // 0x181730a3c: cmp r15d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x20;

    // 0x181730a52: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730abb: mov qword ptr [r11 + rcx], rax
    *(uint64_t*)0x7fff001fed90 = v12805;

    // 0x181730acb: cmp eax, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730ae3: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730b29: cmp r12d, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = 0x20;

    // 0x181730b3d: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181730bce: lea eax, [rcx + 0x10]
    *(bytes<0>*)<sym> = t535;

    // 0x181730bd1: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t536;

    // 0x181730be2: cmp eax, 0x10
    *(bytes<0>*)<sym> = t537;

    // 0x181730be8: add edx, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x181730bfb: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t539;

    // 0x181730c16: movzx eax, cl
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x181730c20: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t542;
    *(uint8_t*)0x7fff001fedd6 = t543;
    *(uint8_t*)0x7fff001fedd5 = t544;
    *(uint8_t*)0x7fff001fedd4 = t545;
    *(uint8_t*)0x7fff001fedd3 = t546;
    *(uint8_t*)0x7fff001fedd2 = t547;
    *(uint8_t*)0x7fff001fedd1 = t548;
    *(uint64_t*)0x7fff001fedd0 = v13461;

    // 0x181730c6a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t549;
    *(uint8_t*)0x7fff001fee1e = t550;
    *(uint8_t*)0x7fff001fee1d = t551;
    *(uint8_t*)0x7fff001fee1c = t552;
    *(uint8_t*)0x7fff001fee1b = t553;
    *(uint8_t*)0x7fff001fee1a = t554;
    *(uint8_t*)0x7fff001fee19 = t555;
    *(uint64_t*)0x7fff001fee18 = v13553;

    // 0x181730c72: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t556;
    *(uint8_t*)0x7fff001fedce = t557;
    *(uint8_t*)0x7fff001fedcd = t558;
    *(uint8_t*)0x7fff001fedcc = t559;
    *(uint8_t*)0x7fff001fedcb = t560;
    *(uint8_t*)0x7fff001fedca = t561;
    *(uint8_t*)0x7fff001fedc9 = t562;
    *(uint64_t*)0x7fff001fedc8 = v13572;

    // 0x181730cc8: mov ecx, edi
    *(bytes<0>*)<sym> = t563;

    // 0x181730cd4: movdqu xmmword ptr [r11 + rcx], xmm0
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint8_t*)0x7fff001fed97 = 0x7d;
    *(uint8_t*)0x7fff001fed96 = 0xf9;
    *(uint8_t*)0x7fff001fed95 = 0xe1;
    *(uint8_t*)0x7fff001fed94 = 0x69;
    *(uint8_t*)0x7fff001fed93 = 0xf8;
    *(uint8_t*)0x7fff001fed92 = 0xc9;
    *(uint8_t*)0x7fff001fed91 = 0xba;
    *(uint128_t*)0x7fff001fed90 = 0xffffffffffffffff7df9e169f8c9babe;

    // 0x181730cfd: mov ecx, edi
    *(bytes<0>*)<sym> = t564;

    // 0x181730d36: mov ecx, edi
    *(bytes<0>*)<sym> = t565;

    // 0x181730d75: mov ecx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x181730dce: mov ecx, edi
    *(bytes<0>*)<sym> = t567;

    // 0x181730de7: cmp r15, rax
    *(bytes<0>*)<sym> = t568;

    // 0x181730df2: and eax, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x181730df8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t570;
    *(uint8_t*)0x7fff001fedb6 = t571;
    *(uint8_t*)0x7fff001fedb5 = t572;
    *(uint8_t*)0x7fff001fedb4 = t573;
    *(uint8_t*)0x7fff001fedb3 = t574;
    *(uint8_t*)0x7fff001fedb2 = t575;
    *(uint8_t*)0x7fff001fedb1 = t576;
    *(uint64_t*)0x7fff001fedb0 = v14055;

    // 0x181730e22: mov ecx, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x181730e52: mov ecx, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x181730e68: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v14191;

    // 0x181730e86: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14227;

    // 0x181730e9e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xe;
    *(uint8_t*)0x7fff001fed76 = 0x46;
    *(uint8_t*)0x7fff001fed75 = 0x93;
    *(uint8_t*)0x7fff001fed74 = 0xb4;
    *(uint8_t*)0x7fff001fed73 = 0x6d;
    *(uint8_t*)0x7fff001fed72 = 0x1;
    *(uint8_t*)0x7fff001fed71 = 0x2a;
    *(uint64_t*)0x7fff001fed70 = v14253;

    // 0x181730ec9: mov ecx, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x181730ed4: movq xmm0, r10
    *(bytes<0>*)<sym> = t585;

    // 0x181730ed9: movq xmm1, r8
    *(bytes<0>*)<sym> = t586;

    // 0x181730ef5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x3;
    *(uint8_t*)0x7fff001fed7e = 0x9a;
    *(uint8_t*)0x7fff001fed7d = 0x95;
    *(uint8_t*)0x7fff001fed7c = 0xdc;
    *(uint8_t*)0x7fff001fed7b = 0x76;
    *(uint8_t*)0x7fff001fed7a = 0xe8;
    *(uint8_t*)0x7fff001fed79 = 0x7d;
    *(uint64_t*)0x7fff001fed78 = v14348;

    // 0x181730efc: punpcklqdq xmm1, xmm0
    *(bytes<0>*)<sym> = t587;

    // 0x181730f26: mov ecx, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x181730f3b: movdqu xmmword ptr [rax + rsi], xmm1
    *(uint8_t*)0x7fff001ff20f = t588;
    *(uint8_t*)0x7fff001ff20e = t589;
    *(uint8_t*)0x7fff001ff20d = t590;
    *(uint8_t*)0x7fff001ff20c = t591;
    *(uint8_t*)0x7fff001ff20b = t592;
    *(uint8_t*)0x7fff001ff20a = t593;
    *(uint8_t*)0x7fff001ff209 = t594;
    *(uint8_t*)0x7fff001ff208 = t595;
    *(uint8_t*)0x7fff001ff207 = t596;
    *(uint8_t*)0x7fff001ff206 = t597;
    *(uint8_t*)0x7fff001ff205 = t598;
    *(uint8_t*)0x7fff001ff204 = t599;
    *(uint8_t*)0x7fff001ff203 = t600;
    *(uint8_t*)0x7fff001ff202 = t601;
    *(uint8_t*)0x7fff001ff201 = t602;
    *(uint128_t*)0x7fff001ff200 = v14366;

    // 0x181730f5c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x74f6904e51e96708;

    // 0x181730f62: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14485;

    // 0x181730f6c: mov byte ptr [rbp - 0x2c], al
    *(uint8_t*)0x7fff001fee04 = 0x1;

    // 0x181730f9c: mov ecx, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x181730fb0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14574;

    // 0x18173105d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14785;

    // 0x181731074: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe8c85fb91baa59a6;

    // 0x18173107d: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1817310c5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc99afb7394885e07;

    // 0x18173110b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc362399f34ff0fdc;

    // 0x181731116: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181731189: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15028;

    // 0x181731197: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t603;
    *(uint8_t*)0x7fff001fed66 = t604;
    *(uint8_t*)0x7fff001fed65 = t605;
    *(uint8_t*)0x7fff001fed64 = t606;
    *(uint8_t*)0x7fff001fed63 = t607;
    *(uint8_t*)0x7fff001fed62 = t608;
    *(uint8_t*)0x7fff001fed61 = t609;
    *(uint64_t*)0x7fff001fed60 = v15175;

    // 0x1817311ff: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t603;
    *(uint8_t*)0x7fff001fee46 = t604;
    *(uint8_t*)0x7fff001fee45 = t605;
    *(uint8_t*)0x7fff001fee44 = t606;
    *(uint8_t*)0x7fff001fee43 = t607;
    *(uint8_t*)0x7fff001fee42 = t608;
    *(uint8_t*)0x7fff001fee41 = t609;
    *(uint64_t*)0x7fff001fee40 = v15175;

    // 0x181731203: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t610;
    *(uint8_t*)0x7fff001feebe = t611;
    *(uint8_t*)0x7fff001feebd = t612;
    *(uint8_t*)0x7fff001feebc = t613;
    *(uint8_t*)0x7fff001feebb = t614;
    *(uint8_t*)0x7fff001feeba = t615;
    *(uint8_t*)0x7fff001feeb9 = t616;
    *(uint64_t*)0x7fff001feeb8 = v15281;

    // 0x181731296: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v15448;

    // 0x181731353: mov qword ptr [r13 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t617;
    *(uint8_t*)0x7fff001feefe = t618;
    *(uint8_t*)0x7fff001feefd = t619;
    *(uint8_t*)0x7fff001feefc = t620;
    *(uint8_t*)0x7fff001feefb = t621;
    *(uint8_t*)0x7fff001feefa = t622;
    *(uint8_t*)0x7fff001feef9 = t623;
    *(uint64_t*)0x7fff001feef8 = v15524;

    // 0x181731365: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t624;
    *(uint8_t*)0x7fff001fee1e = t625;
    *(uint8_t*)0x7fff001fee1d = t626;
    *(uint8_t*)0x7fff001fee1c = t627;
    *(uint8_t*)0x7fff001fee1b = t628;
    *(uint8_t*)0x7fff001fee1a = t629;
    *(uint8_t*)0x7fff001fee19 = t630;
    *(uint64_t*)0x7fff001fee18 = v15732;

    // 0x181731418: mov qword ptr [rdx + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = t631;
    *(uint8_t*)0x7fff001fef8e = t632;
    *(uint8_t*)0x7fff001fef8d = t633;
    *(uint8_t*)0x7fff001fef8c = t634;
    *(uint8_t*)0x7fff001fef8b = t635;
    *(uint8_t*)0x7fff001fef8a = t636;
    *(uint8_t*)0x7fff001fef89 = t637;
    *(uint64_t*)0x7fff001fef88 = v15759;

    // 0x181731438: mov qword ptr [rdx + 0x140], rcx
    *(uint8_t*)0x7fff001fef87 = t638;
    *(uint8_t*)0x7fff001fef86 = t639;
    *(uint8_t*)0x7fff001fef85 = t640;
    *(uint8_t*)0x7fff001fef84 = t641;
    *(uint8_t*)0x7fff001fef83 = t642;
    *(uint8_t*)0x7fff001fef82 = t643;
    *(uint8_t*)0x7fff001fef81 = t644;
    *(uint64_t*)0x7fff001fef80 = v15959;

    // 0x181731445: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15862;

    // 0x18173145a: mov qword ptr [rdx + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t645;
    *(uint8_t*)0x7fff001fefce = t646;
    *(uint8_t*)0x7fff001fefcd = t647;
    *(uint8_t*)0x7fff001fefcc = t648;
    *(uint8_t*)0x7fff001fefcb = t649;
    *(uint8_t*)0x7fff001fefca = t650;
    *(uint8_t*)0x7fff001fefc9 = t651;
    *(uint64_t*)0x7fff001fefc8 = v16015;

    // 0x181731461: mov qword ptr [rdx + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = t652;
    *(uint8_t*)0x7fff001fefc6 = t653;
    *(uint8_t*)0x7fff001fefc5 = t654;
    *(uint8_t*)0x7fff001fefc4 = t655;
    *(uint8_t*)0x7fff001fefc3 = t656;
    *(uint8_t*)0x7fff001fefc2 = t657;
    *(uint8_t*)0x7fff001fefc1 = t658;
    *(uint64_t*)0x7fff001fefc0 = v16007;

    // 0x18173147c: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t659;
    *(uint8_t*)0x7fff001fefde = t660;
    *(uint8_t*)0x7fff001fefdd = t661;
    *(uint8_t*)0x7fff001fefdc = t662;
    *(uint8_t*)0x7fff001fefdb = t663;
    *(uint8_t*)0x7fff001fefda = t664;
    *(uint8_t*)0x7fff001fefd9 = t665;
    *(uint64_t*)0x7fff001fefd8 = v16055;

    // 0x1803ad63f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad644;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t666;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t667;

    // 0x1803ad64c: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad651;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t668;
    *(uint8_t*)0x7fff001feff6 = t669;
    *(uint8_t*)0x7fff001feff5 = t670;
    *(uint8_t*)0x7fff001feff4 = t671;
    *(uint8_t*)0x7fff001feff3 = t672;
    *(uint8_t*)0x7fff001feff2 = t673;
    *(uint8_t*)0x7fff001feff1 = t674;
    *(uint64_t*)0x7fff001feff0 = v16276;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t675;
    *(uint8_t*)0x7fff001fefee = t676;
    *(uint8_t*)0x7fff001fefed = t677;
    *(uint8_t*)0x7fff001fefec = t678;
    *(uint8_t*)0x7fff001fefeb = t679;
    *(uint8_t*)0x7fff001fefea = t680;
    *(uint8_t*)0x7fff001fefe9 = t681;
    *(uint64_t*)0x7fff001fefe8 = v16280;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v16290;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t682;
    *(uint8_t*)0x7fff001fefde = t683;
    *(uint8_t*)0x7fff001fefdd = t684;
    *(uint8_t*)0x7fff001fefdc = t685;
    *(uint8_t*)0x7fff001fefdb = t686;
    *(uint8_t*)0x7fff001fefda = t687;
    *(uint8_t*)0x7fff001fefd9 = t688;
    *(uint64_t*)0x7fff001fefd8 = v16296;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t689;
    *(uint8_t*)0x7fff001fefd6 = t690;
    *(uint8_t*)0x7fff001fefd5 = t691;
    *(uint8_t*)0x7fff001fefd4 = t692;
    *(uint8_t*)0x7fff001fefd3 = t693;
    *(uint8_t*)0x7fff001fefd2 = t694;
    *(uint8_t*)0x7fff001fefd1 = t695;
    *(uint64_t*)0x7fff001fefd0 = v16254;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t696;
    *(uint8_t*)0x7fff001fefce = t697;
    *(uint8_t*)0x7fff001fefcd = t698;
    *(uint8_t*)0x7fff001fefcc = t699;
    *(uint8_t*)0x7fff001fefcb = t700;
    *(uint8_t*)0x7fff001fefca = t701;
    *(uint8_t*)0x7fff001fefc9 = t702;
    *(uint64_t*)0x7fff001fefc8 = v16288;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;
```
