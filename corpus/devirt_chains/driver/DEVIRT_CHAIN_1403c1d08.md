# Devirtualized pseudocode — chain driver_1403c1d08

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c1d08` |
| seed | `0x8b0757ddc27dfb92` |
| insns_emulated | `4000` |
| expected_insns | `5598` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6bca965e8af35406` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2663 |
| raw mem_writes | 4356 |
| stmts after lifting | 4939 |
| constant-only writes before fold | 2746 |
| constant-only writes after fold  | 2746 |
| byte-stores coalesced | 221 |
| stmts killed by DCE | 2068 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.92 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4c5432be8336ae4e
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6bca965e8af35408
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3061 + v2055)
    t3 = (v3266 + v3478)
    t4 = (v7167 - v7042)
    t5 = (v7177 - v7000)
    t6 = (v7185 - v7122)
    t7 = (v7380 - v7406)
    t8 = (v7410 + v6996)
    t9 = (v7418 + v7447)
   t10 = (v7481 - v7474)
   t11 = (v7491 + v7483)
   t12 = (v7534 + v7528)
   t13 = concat(extract<63:8>(v7447), 0x1)
   t14 = (v8753 + v8751)
   t15 = (v8743 - v8757)
   t16 = (v8769 + v8761)
   t17 = -(v8791)
   t18 = (v8753 - v8783)
   t19 = (v8805 - v8801)
   t20 = (v8813 + v8751)
   t21 = (v8801 + v8783)
   t22 = -(v8845)
   t23 = (v8879 - v8783)
   t24 = (v8881 + v8861)
   t25 = (v8889 - v8801)
   t26 = -(v8953)
   t27 = (v8989 + v8981)
   t28 = (v8783 + v8713)
   t29 = (v8999 + v8801)
   t30 = (v9031 - v9055)
   t31 = (v9047 + v9055)
   t32 = (v9075 + v9067)
   t33 = (v9077 + v9085)
   t34 = zext<?>(v9110)
   t35 = zext<?>(v9115)
   t36 = zext<?>(v9125)
   t37 = zext<?>(v9128)
   t38 = zext<?>(v9136)
   t39 = zext<?>(v9145)
   t40 = zext<?>(v9154)
   t41 = zext<?>(v9162)
   t42 = zext<?>(v9171)
   t43 = zext<?>(v9180)
   t44 = zext<?>(v9189)
   t45 = (v9197 >> 0x1d)
   t46 = zext<?>(v9206)
   t47 = zext<?>(v9209)
   t48 = (v9219 >> 0x1c)
   t49 = zext<?>(v9228)
   t50 = concat(0x0, (((~(v9245) & ~(v9249)) == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v9261)
   t52 = zext<?>(v9289)
   t53 = zext<?>(v9298)
   t54 = (v9299 << 0x1d)
   t55 = (v9190 | v9309)
   t56 = zext<?>(v9323)
   t57 = zext<?>(v9331)
   t58 = (v9339 >> 0x3a)
   t59 = (v9348 >> 0x39)
   t60 = concat(extract<63:8>(v9350), (extract<7:0>(v9350) & 0x2e))
   t61 = zext<?>(v9364)
   t62 = zext<?>(v9372)
   t63 = concat(extract<63:8>(v9373), ((v9386 == 1) ? 0x1 : 0x0))
   t64 = concat(0x0, ((((~(v9245) & ~(v9249)) == 1) ? 0x1 : 0x0) & ((v9386 == 1) ? 0x1 : 0x0)))
   t65 = concat(extract<63:8>(v9373), (((~(v9399) & ~(v9403)) == 1) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v9373), ((((~(v9399) & ~(v9403)) == 1) ? 0x1 : 0x0) | ((((~(v9245) & ~(v9249)) == 1) ? 0x1 : 0x0) & ((v9386 == 1) ? 0x1 : 0x0))))
   t67 = concat(extract<63:8>(v9373), (((((~(v9399) & ~(v9403)) == 1) ? 0x1 : 0x0) | ((((~(v9245) & ~(v9249)) == 1) ? 0x1 : 0x0) & ((v9386 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9350) & 0x2e)))
   t68 = concat(extract<63:8>(v9341), (extract<7:0>(v9341) + zext<?>(v9423)))
   t69 = (v9316 & v9437)
   t70 = concat(extract<63:8>(v9341), ((extract<7:0>(v9341) + zext<?>(v9423)) - (((((~(v9399) & ~(v9403)) == 1) ? 0x1 : 0x0) | ((((~(v9245) & ~(v9249)) == 1) ? 0x1 : 0x0) & ((v9386 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9350) & 0x2e))))
   t71 = concat(extract<63:8>(v9341), (((extract<7:0>(v9341) + zext<?>(v9423)) - (((((~(v9399) & ~(v9403)) == 1) ? 0x1 : 0x0) | ((((~(v9245) & ~(v9249)) == 1) ? 0x1 : 0x0) & ((v9386 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9350) & 0x2e))) + 0x37))
   t72 = zext<?>(v9463)
   t73 = (v9464 << 0x3a)
   t74 = (v9439 | v9466)
   t75 = (v9482 * v9480)
   t76 = (v9484 + v9108)
   t77 = (v9496 * v9473)
   t78 = (v9502 * v9473)
   t79 = (v9509 - v9517)
   t80 = (v9498 + v9535)
   t81 = (v9488 - v9535)
   t82 = -(v9535)
   t83 = (v9543 + v9571)
   t84 = (v9551 - v9571)
   t85 = (v9559 - v9571)
   t86 = (v9713 + v9697)
   t87 = (v10101 - v10094)
   t88 = (v10111 + v10103)
   t89 = (v10406 + v10400)
   t90 = (v10450 - v10460)
   t91 = (v10437 + v10478)
   t92 = (v10458 - v10478)
   t93 = -(v10478)
   t94 = (v10486 + v10514)
   t95 = (v10494 - v10514)
   t96 = (v10502 - v10514)
   t97 = (v10660 + v10642)
   t98 = (v10762 + v10758)
   t99 = (v10758 - v10774)
  t100 = (v10748 + v10780)
  t101 = (v10818 + v10800)
  t102 = (v10764 - v10800)
  t103 = (v10844 + v10808)
  t104 = (v10822 + v10854)
  t105 = (v10830 - v10854)
  t106 = (v10808 - v10854)
  t107 = (v10884 + v10900)
  t108 = (v10968 + v10960)
  t109 = (v11016 + v11000)
  t110 = (v11302 - v7042)
  t111 = (v11304 + v11312)
  t112 = (v11357 * v11349)
  t113 = (v11363 * v11351)
  t114 = (v11359 + v11365)
  t115 = (v11533 - v11529)
  t116 = (v11535 + v11543)
  t117 = (v11529 + v7235)
  t118 = -(v11569)
  t119 = (v11561 + v11569)
  t120 = (v11581 + v11591)
  t121 = (v11616 * v11349)
  t122 = (v11351 * v11622)
  t123 = (v11624 + v11618)
  t124 = (v11622 * v11349)
  t125 = (v11349 * v11640)
  t126 = (v11642 + v8861)
  t127 = (v11636 + v11385)
  t128 = (v11646 + v11385)
  t129 = (v11654 - v11395)
  t130 = (v11670 + v11694)
  t131 = (v11385 - v11694)
  t132 = (v11760 - v11395)
  t133 = (v11804 + v11802)
  t134 = (v11369 - v11814)
  t135 = (v11854 + v11872)
  t136 = (v11862 - v11872)
  t137 = (v11894 + v11876)
  t138 = (v12417 - v12415)
  t139 = zext<?>(v12598)
  t140 = zext<?>(v12601)
  t141 = zext<?>(v12609)
  t142 = zext<?>(v12612)
  t143 = (v12620 >> 0x18)
  t144 = zext<?>(v12629)
  t145 = zext<?>(v12632)
  t146 = zext<?>(v12648)
  t147 = zext<?>(v12657)
  t148 = (v12649 << 0x18)
  t149 = (v12613 | v12665)
  t150 = (v12690 >> 0x30)
  t151 = concat(extract<63:16>(v12692), (extract<15:0>(v12692) + zext<?>(v12701)))
  t152 = (v12911 & v12672)
  t153 = zext<?>(v12921)
  t154 = (v12922 << 0x30)
  t155 = (v12913 | v12924)
  t156 = (v12940 - v12931)
  t157 = (v13841 * v13826)
  t158 = (v13843 - v13824)
  t159 = (v13960 - v13962)
  t160 = (v13964 + v13940)
  t161 = (v13980 + v13972)
  t162 = (v13994 ^ v13990)
  t163 = (v13996 * v13990)
  t164 = (v14007 >> 0x3c)
  t165 = (v14016 >> 0x20)
  t166 = (v14018 >> (zext<64>(extract<7:0>(v14009)) & 0x3f))
  t167 = (v14034 ^ v14032)
  t168 = (v14038 * v14032)
  t169 = (v14049 >> 0x3c)
  t170 = (v14058 >> 0x20)
  t171 = (v14060 >> (zext<64>(extract<7:0>(v14051)) & 0x3f))
  t172 = (v14025 ^ v14003)
  t173 = (v14074 * v13990)
  t174 = (v14067 ^ v14045)
  t175 = (v14085 * v14032)
  t176 = (v14098 ^ v14096)
  t177 = (v14100 * v14096)
  t178 = (v14111 >> 0x3c)
  t179 = (v14120 >> 0x20)
  t180 = (v14122 >> (zext<64>(extract<7:0>(v14113)) & 0x3f))
  t181 = (v14129 ^ v14107)
  t182 = (v14136 * v14096)
  t183 = (v14143 ^ v14081)
  t184 = (v14156 ^ v14154)
  t185 = (v14158 * v14154)
  t186 = (v14169 >> 0x3c)
  t187 = (v14178 >> 0x20)
  t188 = (v14180 >> (zext<64>(extract<7:0>(v14171)) & 0x3f))
  t189 = (v14194 ^ v14147)
  t190 = (v14187 ^ v14165)
  t191 = (v14203 * v14154)
  t192 = (v14210 ^ v14081)
  t193 = (v14221 ^ v14214)
  t194 = (v14245 + v13962)
  t195 = (v14092 ^ v14081)
  t196 = (v14286 + v14268)
  t197 = (v14223 | v14196)
  t198 = concat(0x0, ((v14308 == 1) ? 0x1 : 0x0))
  t199 = (v14314 ^ v14312)
  t200 = (v14316 * v14312)
  t201 = (v14327 >> 0x3c)
  t202 = (v14336 >> 0x20)
  t203 = (v14338 >> (zext<64>(extract<7:0>(v14329)) & 0x3f))
  t204 = (v14345 ^ v14323)
  t205 = (v14352 * v14312)
  t206 = (v14359 ^ v14081)
  t207 = concat(0x0, ((v14378 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v14384)
  t209 = (v14288 * v14392)
  t210 = (v14773 - v14592)
  t211 = (v14783 + v14775)
  t212 = (v14793 + v14592)
  t213 = (v15014 - v14797)
  t214 = (v15218 - v14797)
  t215 = (v15220 - v15028)
  t216 = (v15276 + v15228)
  t217 = (v15301 + v14797)
  t218 = (v15322 - v15314)
  t219 = (v15343 - v14797)
  t220 = (v15354 - v15028)
  t221 = (v15370 - v15350)
  t222 = (v15386 + v15378)
  t223 = (v15400 ^ v15396)
  t224 = (v15402 * v15396)
  t225 = (v15413 >> 0x3c)
  t226 = (v15422 >> 0x20)
  t227 = (v15424 >> (zext<64>(extract<7:0>(v15415)) & 0x3f))
  t228 = (v15440 ^ v15438)
  t229 = (v15442 * v15438)
  t230 = (v15453 >> 0x3c)
  t231 = (v15462 >> 0x20)
  t232 = (v15464 >> (zext<64>(extract<7:0>(v15455)) & 0x3f))
  t233 = (v15431 ^ v15409)
  t234 = (v15478 * v15396)
  t235 = (v15471 ^ v15449)
  t236 = (v15489 * v15438)
  t237 = (v15496 ^ v15485)
  t238 = concat(0x0, ((v15548 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v15552)
  t240 = (v15398 ^ v15562)
  t241 = (v15566 * v15562)
  t242 = (v15577 >> 0x3c)
  t243 = (v15586 >> 0x20)
  t244 = (v15588 >> (zext<64>(extract<7:0>(v15579)) & 0x3f))
  t245 = (v15595 ^ v15573)
  t246 = (v15602 * v15562)
  t247 = zext<?>(v15615)
  t248 = (v15609 ^ v15485)
  t249 = concat(0x0, ((v15645 == 1) ? 0x1 : 0x0))
  t250 = (v15651 ^ v15649)
  t251 = (v15655 * v15649)
  t252 = (v15666 >> 0x3c)
  t253 = (v15675 >> 0x20)
  t254 = (v15677 >> (zext<64>(extract<7:0>(v15668)) & 0x3f))
  t255 = (v15684 ^ v15662)
  t256 = (v15708 * v15649)
  t257 = (v15715 ^ v15485)
  t258 = concat(0x0, ((v15741 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v15745)
  t260 = zext<?>(v15748)
  t261 = zext<?>(v15756)
  t262 = (v15653 ^ v15766)
  t263 = (v15768 * v15766)
  t264 = (v15779 >> 0x3c)
  t265 = (v15788 >> 0x20)
  t266 = (v15790 >> (zext<64>(extract<7:0>(v15781)) & 0x3f))
  t267 = (v15797 ^ v15775)
  t268 = (v15804 * v15766)
  t269 = (v15811 ^ v15485)
  t270 = (v15815 - v14797)
  t271 = (v15822 - v15028)
  t272 = (v15838 - v15350)
  t273 = (v15846 - v15522)
  t274 = (v15862 + v15854)
  t275 = (v14797 + v12711)
  t276 = (v15872 + v15301)
  t277 = (v15880 + v15350)
  t278 = (v15888 + v15522)
  t279 = (v15904 + v15896)
  t280 = (v15864 * v15764)
  t281 = (v15906 + v15914)
  t282 = (v15996 + v15994)
  t283 = (v16004 * v15996)
  t284 = (v16006 + v16038)
  t285 = (v16038 + v15996)
  t286 = (v16054 - v16072)
  t287 = (v16062 - v16072)
  t288 = (v16084 - v16102)
  t289 = (v16092 + v16102)
  t290 = (v16122 + v16114)
  t291 = (v16106 * v15764)
  t292 = (v16124 + v16132)
  t293 = (v16168 & v16170)
  t294 = (v16172 + v16172)
  t295 = (v16187 + v16170)
  t296 = (v16189 - v16179)
  t297 = (v16209 & v16207)
  t298 = (v16197 & v16207)
  t299 = (v16225 >> 0x26)
  t300 = (v16170 >> 0x25)
  t301 = zext<?>(v16241)
  t302 = zext<?>(v16257)
  t303 = (v16199 & v16207)
  t304 = zext<?>(v16281)
  t305 = zext<?>(v16290)
  t306 = (v16291 << 0x26)
  t307 = (v16299 | v16266)
  t308 = (v16358 - v16306)
  t309 = (v16360 * v16351)
  t310 = (v16368 + v16306)
  t311 = (v16391 | v15918)
  t312 = (v16400 | v16100)
  t313 = (v16416 * v16407)
  t314 = (v16422 + v16418)
  t315 = (v16424 * v12752)
  t316 = zext<?>(v16447)
  t317 = zext<?>(v16457)
  t318 = zext<?>(v16465)
  t319 = zext<?>(v16484)
  t320 = zext<?>(v16506)
  t321 = (v16674 * v16351)
  t322 = (v16723 * v16407)
  t323 = (v16743 + v16731)
  t324 = (v16770 - v13204)
  t325 = (v16780 + v16772)
  t326 = (v16782 * v16351)
  t327 = (v16790 + v13225)
  t328 = (v16813 | v16414)
  t329 = (v16827 * v16820)
  t330 = (v16833 + v16829)
  t331 = (v16835 * v12858)
  t332 = (v16879 & 0xffffffffffffff00)
  t333 = (v16888 | v16881)
  t334 = (v16939 * v16890)
  t335 = (v16941 - v16877)
  t336 = (v16881 - v16877)
  t337 = (v17045 - v17024)
  t338 = (v17053 + v17043)
  t339 = (v17069 + v17024)
  t340 = (v17012 + v17073)
  t341 = -(v17073)
  t342 = (v17089 * v17097)
  t343 = (v17099 + v17081)
  t344 = (v17122 * v13826)
  t345 = (v17124 + v12871)
  t346 = (v17128 + v17138)
  t347 = (v17152 - v17150)
  t348 = (v17154 * v17097)
  t349 = (v17162 + v17142)
  t350 = (v17185 + v14268)
  t351 = (v17187 * v17195)
  t352 = (v17201 - v17197)
  t353 = (v17211 + v17203)
  t354 = (v17223 + v17197)
  t355 = (v17235 - v17227)
  t356 = (v17247 + v17227)
  t357 = (v17259 - v17251)
  t358 = (v17269 + v17261)
  t359 = (v17293 - v17285)
  t360 = (v17285 + v12711)
  t361 = (v17311 + v17303)
  t362 = (v17313 + v17321)
  t363 = (v17344 | v17195)
  t364 = (v17353 * v17346)
  t365 = (v17366 * v17346)
  t366 = (v17372 + v17368)
  t367 = (v17368 - v17382)
  t368 = (v17394 + v17386)
  t369 = (v17386 - v17404)
  t370 = (v17416 + v17408)
  t371 = (v17408 - v17426)
  t372 = (v17438 + v17430)
  t373 = (v17440 * v17097)
  t374 = (v17355 + v16717)
  t375 = (v17452 + v17382)
  t376 = (v17460 + v17404)
  t377 = (v17468 + v17426)
  t378 = (v17476 + v17448)
  t379 = (v17492 + v17484)
  t380 = (v17494 + v15920)
  t381 = (v17676 * v17674)
  t382 = (v17682 >> 0x20)
  t383 = (v17691 >> 0x3c)
  t384 = (v17684 >> (zext<64>(extract<7:0>(v17693)) & 0x3f))
  t385 = (v17700 ^ v17678)
  t386 = (v17709 * v17674)
  t387 = (v17716 ^ v17670)
  t388 = (v17672 << 0x30)
  t389 = (v17727 | v17566)
  t390 = (v17741 * v17720)
  t391 = -(v17743)
  t392 = (v17759 * v17720)
  t393 = (v17765 ^ v17670)
  t394 = (v17767 ^ v17761)
  t395 = (v17781 * v17720)
  t396 = (v17787 - v17783)
  t397 = extract<63:56>(v2048)
  t398 = extract<55:48>(v2048)
  t399 = extract<47:40>(v2048)
  t400 = extract<39:32>(v2048)
  t401 = extract<31:24>(v2048)
  t402 = extract<23:16>(v2048)
  t403 = extract<15:8>(v2048)
  t404 = extract<63:56>(v2050)
  t405 = extract<55:48>(v2050)
  t406 = extract<47:40>(v2050)
  t407 = extract<39:32>(v2050)
  t408 = extract<31:24>(v2050)
  t409 = extract<23:16>(v2050)
  t410 = extract<15:8>(v2050)
  t411 = extract<63:56>(v2054)
  t412 = extract<55:48>(v2054)
  t413 = extract<47:40>(v2054)
  t414 = extract<39:32>(v2054)
  t415 = extract<31:24>(v2054)
  t416 = extract<23:16>(v2054)
  t417 = extract<15:8>(v2054)
  t418 = extract<63:56>(v2058)
  t419 = extract<55:48>(v2058)
  t420 = extract<47:40>(v2058)
  t421 = extract<39:32>(v2058)
  t422 = extract<31:24>(v2058)
  t423 = extract<23:16>(v2058)
  t424 = extract<15:8>(v2058)
  t425 = extract<63:56>(v2056)
  t426 = extract<55:48>(v2056)
  t427 = extract<47:40>(v2056)
  t428 = extract<39:32>(v2056)
  t429 = extract<31:24>(v2056)
  t430 = extract<23:16>(v2056)
  t431 = extract<15:8>(v2056)
  t432 = extract<63:56>(v2051)
  t433 = extract<55:48>(v2051)
  t434 = extract<47:40>(v2051)
  t435 = extract<39:32>(v2051)
  t436 = extract<31:24>(v2051)
  t437 = extract<23:16>(v2051)
  t438 = extract<15:8>(v2051)
  t439 = extract<63:56>(v2053)
  t440 = extract<55:48>(v2053)
  t441 = extract<47:40>(v2053)
  t442 = extract<39:32>(v2053)
  t443 = extract<31:24>(v2053)
  t444 = extract<23:16>(v2053)
  t445 = extract<15:8>(v2053)
  t446 = extract<63:56>(v2055)
  t447 = extract<55:48>(v2055)
  t448 = extract<47:40>(v2055)
  t449 = extract<39:32>(v2055)
  t450 = extract<31:24>(v2055)
  t451 = extract<23:16>(v2055)
  t452 = extract<15:8>(v2055)
  t453 = extract<63:56>(v2057)
  t454 = extract<55:48>(v2057)
  t455 = extract<47:40>(v2057)
  t456 = extract<39:32>(v2057)
  t457 = extract<31:24>(v2057)
  t458 = extract<23:16>(v2057)
  t459 = extract<15:8>(v2057)
  t460 = extract<63:56>(v2403)
  t461 = extract<55:48>(v2403)
  t462 = extract<47:40>(v2403)
  t463 = extract<39:32>(v2403)
  t464 = extract<31:24>(v2403)
  t465 = extract<23:16>(v2403)
  t466 = extract<15:8>(v2403)
  t467 = extract<63:56>(v2059)
  t468 = extract<55:48>(v2059)
  t469 = extract<47:40>(v2059)
  t470 = extract<39:32>(v2059)
  t471 = extract<31:24>(v2059)
  t472 = extract<23:16>(v2059)
  t473 = extract<15:8>(v2059)
  t474 = extract<63:56>(v2049)
  t475 = extract<55:48>(v2049)
  t476 = extract<47:40>(v2049)
  t477 = extract<39:32>(v2049)
  t478 = extract<31:24>(v2049)
  t479 = extract<23:16>(v2049)
  t480 = extract<15:8>(v2049)
  t481 = extract<63:56>(v3065)
  t482 = extract<55:48>(v3065)
  t483 = extract<47:40>(v3065)
  t484 = extract<39:32>(v3065)
  t485 = extract<31:24>(v3065)
  t486 = extract<23:16>(v3065)
  t487 = extract<15:8>(v3065)
  t488 = extract<63:56>(v3097)
  t489 = extract<55:48>(v3097)
  t490 = extract<47:40>(v3097)
  t491 = extract<39:32>(v3097)
  t492 = extract<31:24>(v3097)
  t493 = extract<23:16>(v3097)
  t494 = extract<15:8>(v3097)
  t495 = extract<63:56>(v3110)
  t496 = extract<55:48>(v3110)
  t497 = extract<47:40>(v3110)
  t498 = extract<39:32>(v3110)
  t499 = extract<31:24>(v3110)
  t500 = extract<23:16>(v3110)
  t501 = extract<15:8>(v3110)
  t502 = extract<63:56>(v3136)
  t503 = extract<55:48>(v3136)
  t504 = extract<47:40>(v3136)
  t505 = extract<39:32>(v3136)
  t506 = extract<31:24>(v3136)
  t507 = extract<23:16>(v3136)
  t508 = extract<15:8>(v3136)
  t509 = extract<63:56>(v3201)
  t510 = extract<55:48>(v3201)
  t511 = extract<47:40>(v3201)
  t512 = extract<39:32>(v3201)
  t513 = extract<31:24>(v3201)
  t514 = extract<23:16>(v3201)
  t515 = extract<15:8>(v3201)
  t516 = extract<63:56>(v3214)
  t517 = extract<55:48>(v3214)
  t518 = extract<47:40>(v3214)
  t519 = extract<39:32>(v3214)
  t520 = extract<31:24>(v3214)
  t521 = extract<23:16>(v3214)
  t522 = extract<15:8>(v3214)
  t523 = extract<63:56>(v3227)
  t524 = extract<55:48>(v3227)
  t525 = extract<47:40>(v3227)
  t526 = extract<39:32>(v3227)
  t527 = extract<31:24>(v3227)
  t528 = extract<23:16>(v3227)
  t529 = extract<15:8>(v3227)
  t530 = extract<63:56>(v3240)
  t531 = extract<55:48>(v3240)
  t532 = extract<47:40>(v3240)
  t533 = extract<39:32>(v3240)
  t534 = extract<31:24>(v3240)
  t535 = extract<23:16>(v3240)
  t536 = extract<15:8>(v3240)
  t537 = extract<63:56>(v3253)
  t538 = extract<55:48>(v3253)
  t539 = extract<47:40>(v3253)
  t540 = extract<39:32>(v3253)
  t541 = extract<31:24>(v3253)
  t542 = extract<23:16>(v3253)
  t543 = extract<15:8>(v3253)
  t544 = extract<63:56>(v3493)
  t545 = extract<55:48>(v3493)
  t546 = extract<47:40>(v3493)
  t547 = extract<39:32>(v3493)
  t548 = extract<31:24>(v3493)
  t549 = extract<23:16>(v3493)
  t550 = extract<15:8>(v3493)
  t551 = extract<63:56>(v7451)
  t552 = extract<55:48>(v7451)
  t553 = extract<47:40>(v7451)
  t554 = extract<39:32>(v7451)
  t555 = extract<31:24>(v7451)
  t556 = extract<23:16>(v7451)
  t557 = extract<15:8>(v7451)
  t558 = extract<63:56>(v7542)
  t559 = extract<55:48>(v7542)
  t560 = extract<47:40>(v7542)
  t561 = extract<39:32>(v7542)
  t562 = extract<31:24>(v7542)
  t563 = extract<23:16>(v7542)
  t564 = extract<15:8>(v7542)
  t565 = extract<63:56>(v9089)
  t566 = extract<55:48>(v9089)
  t567 = extract<47:40>(v9089)
  t568 = extract<39:32>(v9089)
  t569 = extract<31:24>(v9089)
  t570 = extract<23:16>(v9089)
  t571 = extract<15:8>(v9089)
  t572 = extract<31:0>(v9108)
  t573 = (v9110 & 0x1fffffff)
  t574 = (v9125 & 0xebfa7cd)
  t575 = (v9128 + v9128)
  t576 = (0xebfa7cd + extract<31:0>(v9108))
  t577 = (v9145 & 0x1fffffff)
  t578 = -(v9136)
  t579 = (v9162 + extract<31:0>(v9108))
  t580 = (v9171 + 0xebfa7cd)
  t581 = (v9180 & 0x1fffffff)
  t582 = extract<31:0>(v9199)
  t583 = (v9206 & 0x1fffffff)
  t584 = (extract<31:0>(v9221) & 0x16474942)
  t585 = (v9189 - v9154)
  t586 = (v9154 - v9115)
  t587 = ((extract<31:0>(v9199) + 0xb23a4a1) + zext<?>(v9255))
  t588 = (v9261 - v9228)
  t589 = (v9289 - extract<31:0>(v9251))
  t590 = (v9298 & 0x1fffffff)
  t591 = (v9261 & 0x1fffffff)
  t592 = (v9228 | extract<31:0>(v9251))
  t593 = -(v9364)
  t594 = (v9372 & 0x1fffffff)
  t595 = (v9323 - v9331)
  t596 = (v9331 - v9209)
  t597 = (((extract<7:0>(v9341) + zext<?>(v9423)) - (((((~(v9399) & ~(v9403)) == 1) ? 0x1 : 0x0) | ((((~(v9245) & ~(v9249)) == 1) ? 0x1 : 0x0) & ((v9386 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9350) & 0x2e))) + 0x37)
  t598 = zext<?>(v9462)
  t599 = extract<63:56>(v10205)
  t600 = extract<55:48>(v10205)
  t601 = extract<47:40>(v10205)
  t602 = extract<39:32>(v10205)
  t603 = extract<31:24>(v10205)
  t604 = extract<23:16>(v10205)
  t605 = extract<15:8>(v10205)
  t606 = extract<63:56>(v10218)
  t607 = extract<55:48>(v10218)
  t608 = extract<47:40>(v10218)
  t609 = extract<39:32>(v10218)
  t610 = extract<31:24>(v10218)
  t611 = extract<23:16>(v10218)
  t612 = extract<15:8>(v10218)
  t613 = extract<63:56>(v10244)
  t614 = extract<55:48>(v10244)
  t615 = extract<47:40>(v10244)
  t616 = extract<39:32>(v10244)
  t617 = extract<31:24>(v10244)
  t618 = extract<23:16>(v10244)
  t619 = extract<15:8>(v10244)
  t620 = extract<63:56>(v9717)
  t621 = extract<55:48>(v9717)
  t622 = extract<47:40>(v9717)
  t623 = extract<39:32>(v9717)
  t624 = extract<31:24>(v9717)
  t625 = extract<23:16>(v9717)
  t626 = extract<15:8>(v9717)
  t627 = extract<63:56>(v10414)
  t628 = extract<55:48>(v10414)
  t629 = extract<47:40>(v10414)
  t630 = extract<39:32>(v10414)
  t631 = extract<31:24>(v10414)
  t632 = extract<23:16>(v10414)
  t633 = extract<15:8>(v10414)
  t634 = extract<63:56>(v10664)
  t635 = extract<55:48>(v10664)
  t636 = extract<47:40>(v10664)
  t637 = extract<39:32>(v10664)
  t638 = extract<31:24>(v10664)
  t639 = extract<23:16>(v10664)
  t640 = extract<15:8>(v10664)
  t641 = extract<63:56>(v11020)
  t642 = extract<55:48>(v11020)
  t643 = extract<47:40>(v11020)
  t644 = extract<39:32>(v11020)
  t645 = extract<31:24>(v11020)
  t646 = extract<23:16>(v11020)
  t647 = extract<15:8>(v11020)
  t648 = extract<63:56>(v11283)
  t649 = extract<55:48>(v11283)
  t650 = extract<47:40>(v11283)
  t651 = extract<39:32>(v11283)
  t652 = extract<31:24>(v11283)
  t653 = extract<23:16>(v11283)
  t654 = extract<15:8>(v11283)
  t655 = extract<63:56>(v11595)
  t656 = extract<55:48>(v11595)
  t657 = extract<47:40>(v11595)
  t658 = extract<39:32>(v11595)
  t659 = extract<31:24>(v11595)
  t660 = extract<23:16>(v11595)
  t661 = extract<15:8>(v11595)
  t662 = extract<63:56>(v11898)
  t663 = extract<55:48>(v11898)
  t664 = extract<47:40>(v11898)
  t665 = extract<39:32>(v11898)
  t666 = extract<31:24>(v11898)
  t667 = extract<23:16>(v11898)
  t668 = extract<15:8>(v11898)
  t669 = extract<63:56>(v12375)
  t670 = extract<55:48>(v12375)
  t671 = extract<47:40>(v12375)
  t672 = extract<39:32>(v12375)
  t673 = extract<31:24>(v12375)
  t674 = extract<23:16>(v12375)
  t675 = extract<15:8>(v12375)
  t676 = extract<31:0>(v12415)
  t677 = (v12598 & 0xffffff)
  t678 = extract<31:0>((0x10 + v12415))
  t679 = (v12609 & 0xffffff)
  t680 = extract<31:0>(v12622)
  t681 = (v12629 & 0xffffff)
  t682 = (v12612 - v12601)
  t683 = (extract<31:0>(v12622) + zext<?>(v12642))
  t684 = (0xffffff & v12648)
  t685 = extract<63:56>(v12415)
  t686 = extract<55:48>(v12415)
  t687 = extract<47:40>(v12415)
  t688 = extract<39:32>(v12415)
  t689 = extract<31:24>(v12415)
  t690 = extract<23:16>(v12415)
  t691 = extract<15:8>(v12415)
  t692 = (v12657 - v12632)
  t693 = extract<63:56>(v12726)
  t694 = extract<55:48>(v12726)
  t695 = extract<47:40>(v12726)
  t696 = extract<39:32>(v12726)
  t697 = extract<31:24>(v12726)
  t698 = extract<23:16>(v12726)
  t699 = extract<15:8>(v12726)
  t700 = extract<63:56>(v12739)
  t701 = extract<55:48>(v12739)
  t702 = extract<47:40>(v12739)
  t703 = extract<39:32>(v12739)
  t704 = extract<31:24>(v12739)
  t705 = extract<23:16>(v12739)
  t706 = extract<15:8>(v12739)
  t707 = extract<63:56>(v12752)
  t708 = extract<55:48>(v12752)
  t709 = extract<47:40>(v12752)
  t710 = extract<39:32>(v12752)
  t711 = extract<31:24>(v12752)
  t712 = extract<23:16>(v12752)
  t713 = extract<15:8>(v12752)
  t714 = extract<63:56>(v12765)
  t715 = extract<55:48>(v12765)
  t716 = extract<47:40>(v12765)
  t717 = extract<39:32>(v12765)
  t718 = extract<31:24>(v12765)
  t719 = extract<23:16>(v12765)
  t720 = extract<15:8>(v12765)
  t721 = extract<63:56>(v12819)
  t722 = extract<55:48>(v12819)
  t723 = extract<47:40>(v12819)
  t724 = extract<39:32>(v12819)
  t725 = extract<31:24>(v12819)
  t726 = extract<23:16>(v12819)
  t727 = extract<15:8>(v12819)
  t728 = extract<63:56>(v12845)
  t729 = extract<55:48>(v12845)
  t730 = extract<47:40>(v12845)
  t731 = extract<39:32>(v12845)
  t732 = extract<31:24>(v12845)
  t733 = extract<23:16>(v12845)
  t734 = extract<15:8>(v12845)
  t735 = extract<63:56>(v12858)
  t736 = extract<55:48>(v12858)
  t737 = extract<47:40>(v12858)
  t738 = extract<39:32>(v12858)
  t739 = extract<31:24>(v12858)
  t740 = extract<23:16>(v12858)
  t741 = extract<15:8>(v12858)
  t742 = extract<63:56>(v12871)
  t743 = extract<55:48>(v12871)
  t744 = extract<47:40>(v12871)
  t745 = extract<39:32>(v12871)
  t746 = extract<31:24>(v12871)
  t747 = extract<23:16>(v12871)
  t748 = extract<15:8>(v12871)
  t749 = (extract<15:0>(v12692) + zext<?>(v12701))
  t750 = zext<?>(v12920)
  t751 = extract<63:56>(v13826)
  t752 = extract<55:48>(v13826)
  t753 = extract<47:40>(v13826)
  t754 = extract<39:32>(v13826)
  t755 = extract<31:24>(v13826)
  t756 = extract<23:16>(v13826)
  t757 = extract<15:8>(v13826)
  t758 = extract<63:56>(v13843)
  t759 = extract<55:48>(v13843)
  t760 = extract<47:40>(v13843)
  t761 = extract<39:32>(v13843)
  t762 = extract<31:24>(v13843)
  t763 = extract<23:16>(v13843)
  t764 = extract<15:8>(v13843)
  t765 = extract<63:56>(v13866)
  t766 = extract<55:48>(v13866)
  t767 = extract<47:40>(v13866)
  t768 = extract<39:32>(v13866)
  t769 = extract<31:24>(v13866)
  t770 = extract<23:16>(v13866)
  t771 = extract<15:8>(v13866)
  t772 = extract<63:56>(v14249)
  t773 = extract<55:48>(v14249)
  t774 = extract<47:40>(v14249)
  t775 = extract<39:32>(v14249)
  t776 = extract<31:24>(v14249)
  t777 = extract<23:16>(v14249)
  t778 = extract<15:8>(v14249)
  t779 = extract<63:56>(v14268)
  t780 = extract<55:48>(v14268)
  t781 = extract<47:40>(v14268)
  t782 = extract<39:32>(v14268)
  t783 = extract<31:24>(v14268)
  t784 = extract<23:16>(v14268)
  t785 = extract<15:8>(v14268)
  t786 = (v14363 - v14370)
  t787 = (extract<31:0>(v14382) & extract<31:0>(v14310))
  t788 = extract<63:56>(v14385)
  t789 = extract<55:48>(v14385)
  t790 = extract<47:40>(v14385)
  t791 = extract<39:32>(v14385)
  t792 = extract<31:24>(v14384)
  t793 = extract<23:16>(v14384)
  t794 = extract<15:8>(v14384)
  t795 = extract<63:56>(v15028)
  t796 = extract<55:48>(v15028)
  t797 = extract<47:40>(v15028)
  t798 = extract<39:32>(v15028)
  t799 = extract<31:24>(v15028)
  t800 = extract<23:16>(v15028)
  t801 = extract<15:8>(v15028)
  t802 = extract<63:56>(v15301)
  t803 = extract<55:48>(v15301)
  t804 = extract<47:40>(v15301)
  t805 = extract<39:32>(v15301)
  t806 = extract<31:24>(v15301)
  t807 = extract<23:16>(v15301)
  t808 = extract<15:8>(v15301)
  t809 = (v15526 - v15533)
  t810 = extract<31:0>(v15550)
  t811 = ((v15548 == 1) ? 0x1 : 0x0)
  t812 = (v15552 & 0x1)
  t813 = (v15623 - v15630)
  t814 = extract<63:56>(v15693)
  t815 = extract<55:48>(v15693)
  t816 = extract<47:40>(v15693)
  t817 = extract<39:32>(v15693)
  t818 = extract<31:24>(v15693)
  t819 = extract<23:16>(v15693)
  t820 = extract<15:8>(v15693)
  t821 = (v15719 - v15726)
  t822 = extract<31:0>(v15647)
  t823 = (v15745 & extract<31:0>(v15743))
  t824 = (v15748 & v15615)
  t825 = extract<63:56>(v15920)
  t826 = extract<55:48>(v15920)
  t827 = extract<47:40>(v15920)
  t828 = extract<39:32>(v15920)
  t829 = extract<31:24>(v15920)
  t830 = extract<23:16>(v15920)
  t831 = extract<15:8>(v15920)
  t832 = extract<63:56>(v15928)
  t833 = extract<55:48>(v15928)
  t834 = extract<47:40>(v15928)
  t835 = extract<39:32>(v15928)
  t836 = extract<31:24>(v15928)
  t837 = extract<23:16>(v15928)
  t838 = extract<15:8>(v15928)
  t839 = extract<63:56>(v16136)
  t840 = extract<55:48>(v16136)
  t841 = extract<47:40>(v16136)
  t842 = extract<39:32>(v16136)
  t843 = extract<31:24>(v16136)
  t844 = extract<23:16>(v16136)
  t845 = extract<15:8>(v16136)
  t846 = (extract<31:0>(v16234) & 0x3ca1a4d)
  t847 = (v16218 - v16211)
  t848 = (extract<31:0>(v16227) + zext<?>(v16251))
  t849 = (v16218 - v16266)
  t850 = (v16257 - (v16241 + zext<?>(v16275)))
  t851 = (v16281 + 0x3e50d26)
  t852 = extract<63:56>(v15918)
  t853 = extract<55:48>(v15918)
  t854 = extract<47:40>(v15918)
  t855 = extract<39:32>(v15918)
  t856 = extract<31:24>(v15756)
  t857 = extract<23:16>(v15756)
  t858 = extract<15:8>(v15756)
  t859 = extract<63:56>(v16372)
  t860 = extract<55:48>(v16372)
  t861 = extract<47:40>(v16372)
  t862 = extract<39:32>(v16372)
  t863 = extract<31:24>(v16372)
  t864 = extract<23:16>(v16372)
  t865 = extract<15:8>(v16372)
  t866 = extract<63:56>(v16432)
  t867 = extract<55:48>(v16432)
  t868 = extract<47:40>(v16432)
  t869 = extract<39:32>(v16432)
  t870 = extract<31:24>(v16432)
  t871 = extract<23:16>(v16432)
  t872 = extract<15:8>(v16432)
  t873 = (extract<31:0>(v15647) & extract<31:0>(v15550))
  t874 = (extract<31:0>(v15743) & 0x1)
  t875 = (v16447 & v16457)
  t876 = (v16465 | 0x1)
  t877 = (0x1 | v16484)
  t878 = extract<63:56>(v16686)
  t879 = extract<55:48>(v16686)
  t880 = extract<47:40>(v16686)
  t881 = extract<39:32>(v16686)
  t882 = extract<31:24>(v16686)
  t883 = extract<23:16>(v16686)
  t884 = extract<15:8>(v16686)
  t885 = extract<63:56>(v16751)
  t886 = extract<55:48>(v16751)
  t887 = extract<47:40>(v16751)
  t888 = extract<39:32>(v16751)
  t889 = extract<31:24>(v16751)
  t890 = extract<23:16>(v16751)
  t891 = extract<15:8>(v16751)
  t892 = extract<63:56>(v16794)
  t893 = extract<55:48>(v16794)
  t894 = extract<47:40>(v16794)
  t895 = extract<39:32>(v16794)
  t896 = extract<31:24>(v16794)
  t897 = extract<23:16>(v16794)
  t898 = extract<15:8>(v16794)
  t899 = extract<63:56>(v16843)
  t900 = extract<55:48>(v16843)
  t901 = extract<47:40>(v16843)
  t902 = extract<39:32>(v16843)
  t903 = extract<31:24>(v16843)
  t904 = extract<23:16>(v16843)
  t905 = extract<15:8>(v16843)
  t906 = extract<63:56>(v17103)
  t907 = extract<55:48>(v17103)
  t908 = extract<47:40>(v17103)
  t909 = extract<39:32>(v17103)
  t910 = extract<31:24>(v17103)
  t911 = extract<23:16>(v17103)
  t912 = extract<15:8>(v17103)
  t913 = extract<63:56>(v17166)
  t914 = extract<55:48>(v17166)
  t915 = extract<47:40>(v17166)
  t916 = extract<39:32>(v17166)
  t917 = extract<31:24>(v17166)
  t918 = extract<23:16>(v17166)
  t919 = extract<15:8>(v17166)
  t920 = extract<63:56>(v17325)
  t921 = extract<55:48>(v17325)
  t922 = extract<47:40>(v17325)
  t923 = extract<39:32>(v17325)
  t924 = extract<31:24>(v17325)
  t925 = extract<23:16>(v17325)
  t926 = extract<15:8>(v17325)
  t927 = extract<63:56>(v17548)
  t928 = extract<55:48>(v17548)
  t929 = extract<47:40>(v17548)
  t930 = extract<39:32>(v17548)
  t931 = extract<31:24>(v17548)
  t932 = extract<23:16>(v17548)
  t933 = extract<15:8>(v17548)
  t934 = extract<63:56>(v17556)
  t935 = extract<55:48>(v17556)
  t936 = extract<47:40>(v17556)
  t937 = extract<39:32>(v17556)
  t938 = extract<31:24>(v17556)
  t939 = extract<23:16>(v17556)
  t940 = extract<15:8>(v17556)
  t941 = extract<63:56>(v17588)
  t942 = extract<55:48>(v17588)
  t943 = extract<47:40>(v17588)
  t944 = extract<39:32>(v17588)
  t945 = extract<31:24>(v17588)
  t946 = extract<23:16>(v17588)
  t947 = extract<15:8>(v17588)
  t948 = extract<63:56>(v17586)
  t949 = extract<55:48>(v17586)
  t950 = extract<47:40>(v17586)
  t951 = extract<39:32>(v17586)
  t952 = extract<31:24>(v17586)
  t953 = extract<23:16>(v17586)
  t954 = extract<15:8>(v17586)
  t955 = extract<7:0>(v17734)
  t956 = (0x2 * extract<7:0>(v17734))
  t957 = (0x3 * extract<7:0>(v17734))
  t958 = (0x4 * extract<7:0>(v17734))
  t959 = (0x5 * extract<7:0>(v17734))
  t960 = (0x6 * extract<7:0>(v17734))
  t961 = (0x7 * extract<7:0>(v17734))
  t962 = (0x8 * extract<7:0>(v17734))
  t963 = (0x9 * extract<7:0>(v17734))
  t964 = (0xa * extract<7:0>(v17734))
  t965 = (0xb * extract<7:0>(v17734))
  t966 = (0xc * extract<7:0>(v17734))
  t967 = (0xd * extract<7:0>(v17734))
  t968 = (0xe * extract<7:0>(v17734))
  t969 = (0xf * extract<7:0>(v17734))
  t970 = (0x10 * extract<7:0>(v17734))
  t971 = (0x11 * extract<7:0>(v17734))
  t972 = (0x12 * extract<7:0>(v17734))
  t973 = (0x13 * extract<7:0>(v17734))
  t974 = (0x14 * extract<7:0>(v17734))
  t975 = (0x15 * extract<7:0>(v17734))
  t976 = (0x16 * extract<7:0>(v17734))
  t977 = (0x17 * extract<7:0>(v17734))
  t978 = (0x18 * extract<7:0>(v17734))
  t979 = (0x19 * extract<7:0>(v17734))
  t980 = (0x1a * extract<7:0>(v17734))
  t981 = (0x1b * extract<7:0>(v17734))
  t982 = (0x1c * extract<7:0>(v17734))
  t983 = (0x1d * extract<7:0>(v17734))
  t984 = (0x1e * extract<7:0>(v17734))
  t985 = (0x1f * extract<7:0>(v17734))
  t986 = (0x20 * extract<7:0>(v17734))
  t987 = (0x21 * extract<7:0>(v17734))
  t988 = (0x22 * extract<7:0>(v17734))
  t989 = (0x23 * extract<7:0>(v17734))
  t990 = (0x24 * extract<7:0>(v17734))
  t991 = (0x25 * extract<7:0>(v17734))
  t992 = (0x26 * extract<7:0>(v17734))
  t993 = (0x27 * extract<7:0>(v17734))
  t994 = (0x28 * extract<7:0>(v17734))
  t995 = (0x29 * extract<7:0>(v17734))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14130e89f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e503d3: mov rbp, rsp
    rbp = v2770;

    // 0x140e503dd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140e503e5: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140e50439: imul rax, rdi
    rax = v2861;

    // 0x140e50444: mov rcx, rsi
    rcx = v2792;

    // 0x140e5044b: mov r8, rcx
    r8 = v2894;

    // 0x140e50455: mov rcx, rsi
    rcx = v2792;

    // 0x140e5045c: mov rdx, rcx
    rdx = v2916;

    // 0x140e50480: sete bl
    rbx = t1;

    // 0x140e5048c: or rdi, rdx
    rdi = v2940;

    // 0x140e504a7: or rdi, rcx
    rdi = v3032;

    // 0x140e504bb: mov rcx, rdi
    rcx = v3039;

    // 0x140e504c2: add rcx, qword ptr [r12 + 0x100]
    rcx = t2;

    // 0x140e504d1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140e504dc: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140e504e8: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140e50500: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140e5050f: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140e5051b: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140e50548: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140e50557: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140e50566: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140e50575: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140e50584: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140e50593: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x140e505b0: mov rdx, r14
    rdx = v3270;

    // 0x140e505b3: xor rdx, rax
    rdx = v3272;

    // 0x140e505ba: mov rcx, rdx
    rcx = v3283;

    // 0x140e505c1: mov rsi, rdx
    rsi = v3283;

    // 0x140e505d2: mov rdi, rsi
    rdi = v3319;

    // 0x140e505df: mov rsi, r14
    rsi = v3270;

    // 0x140e505e2: xor rsi, rdx
    rsi = v3325;

    // 0x140e505e9: mov rcx, rsi
    rcx = v3336;

    // 0x140e505f0: mov rax, rsi
    rax = v3336;

    // 0x140e50604: mov r11, rdi
    r11 = v3323;

    // 0x140e50611: mov rsi, r14
    rsi = v3270;

    // 0x140e50614: xor rsi, rdx
    rsi = v3385;

    // 0x140e5061b: mov rcx, rsi
    rcx = v3396;

    // 0x140e50622: mov rdi, rsi
    rdi = v3396;

    // 0x140e50654: mov rsi, rax
    rsi = v3465;

    // 0x140e50661: mov rax, rbx
    rax = v3149;

    // 0x140e5066f: add r9, rax
    r9 = t3;

    // 0x140e506be: mov r8, r14
    r8 = v3270;

    // 0x140e506c1: xor r8, rsi
    r8 = v3587;

    // 0x140e506c8: mov rcx, r8
    rcx = v3598;

    // 0x140e506cf: mov r9, r8
    r9 = v3598;

    // 0x140e50708: mov r9, r14
    r9 = v3270;

    // 0x140e5070b: xor r9, r8
    r9 = v3674;

    // 0x140e50712: mov rcx, r9
    rcx = v3685;

    // 0x140e50719: mov rsi, r9
    rsi = v3685;

    // 0x140e5073b: mov r8, r14
    r8 = v3270;

    // 0x140e5073e: xor r8, rdi
    r8 = v3743;

    // 0x140e50745: mov rcx, r8
    rcx = v3754;

    // 0x140e5074c: mov r9, r8
    r9 = v3754;

    // 0x140e50777: mov r11, r14
    r11 = v3270;

    // 0x140e5077a: xor r11, r9
    r11 = v3810;

    // 0x140e50781: mov rcx, r11
    rcx = v3821;

    // 0x140e50788: mov r8, r11
    r8 = v3821;

    // 0x140e507a6: mov r11, r14
    r11 = v3270;

    // 0x140e507a9: xor r11, r9
    r11 = v3868;

    // 0x140e507b0: mov rcx, r11
    rcx = v3879;

    // 0x140e507b7: mov rbx, r11
    rbx = v3879;

    // 0x140e507ee: mov rax, r14
    rax = v3270;

    // 0x140e508b6: or rsi, r15
    rsi = v4261;

    // 0x140e508d8: mov r14, rax
    r14 = v3960;

    // 0x140e508e7: mov rax, r11
    rax = v4324;

    // 0x140e508fd: mov r15, r14
    r15 = v4307;

    // 0x140e5097e: mov r14, rax
    r14 = v4543;

    // 0x140e50988: mov rcx, r14
    rcx = v4590;

    // 0x140e5098f: mov r8, r14
    r8 = v4590;

    // 0x140e509b2: mov r14, rax
    r14 = v4543;

    // 0x140e509bc: mov rcx, r14
    rcx = v4657;

    // 0x140e509c3: mov r9, r14
    r9 = v4657;

    // 0x140e509e1: mov r14, rax
    r14 = v4543;

    // 0x140e509f2: mov rcx, r14
    rcx = v4726;

    // 0x140e509f9: mov r12, r14
    r12 = v4726;

    // 0x140e50a34: mov r14, rax
    r14 = v4543;

    // 0x140e50a3e: mov rcx, r14
    rcx = v4809;

    // 0x140e50a45: mov r12, r14
    r12 = v4809;

    // 0x140e50a7e: or rsi, rax
    rsi = v4274;

    // 0x140e50a81: imul rsi, r13
    rsi = v3552;

    // 0x140e50a8f: mov rax, qword ptr [rbp - 0x10]
    rax = v3514;

    // 0x140e50a99: mov r13, qword ptr [rbp - 0x110]
    r13 = v3162;

    // 0x140e50aa6: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4941;

    // 0x140e50abc: mov r15, r10
    r15 = v2794;

    // 0x140e50ac6: mov r14, qword ptr [rbp - 0x68]
    r14 = v3149;

    // 0x140e50ae9: mov r12, qword ptr [rbp - 0x38]
    r12 = v2792;

    // 0x140e50afb: mov r8, rdx
    r8 = v5046;

    // 0x140e50afe: xor r8, rdi
    r8 = v5048;

    // 0x140e50b05: mov rcx, r8
    rcx = v5059;

    // 0x140e50b0c: mov rsi, r8
    rsi = v5059;

    // 0x140e50b20: mov r11, rdx
    r11 = v5046;

    // 0x140e50b23: xor r11, r9
    r11 = v5088;

    // 0x140e50b2a: mov rcx, r11
    rcx = v5099;

    // 0x140e50b31: mov rax, r11
    rax = v5099;

    // 0x140e50b4c: mov r11, rax
    r11 = v5146;

    // 0x140e50b6e: mov rax, rdx
    rax = v5046;

    // 0x140e50b78: mov rdi, rdx
    rdi = v5046;

    // 0x140e50b7b: xor rdi, rsi
    rdi = v5175;

    // 0x140e50b82: mov rcx, rdi
    rcx = v5199;

    // 0x140e50b89: mov r8, rdi
    r8 = v5199;

    // 0x140e50b9d: mov rdx, r11
    rdx = v5157;

    // 0x140e50bc6: mov rdi, rax
    rdi = v5177;

    // 0x140e50bc9: xor rdi, rsi
    rdi = v5275;

    // 0x140e50bd0: mov rcx, rdi
    rcx = v5286;

    // 0x140e50bd7: mov r8, rdi
    r8 = v5286;

    // 0x140e50c0a: mov rsi, r14
    rsi = v5012;

    // 0x140e50c33: imul r10, rax
    r10 = v5036;

    // 0x140e50c3a: mov r11, rdx
    r11 = v5422;

    // 0x140e50c61: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3010;

    // 0x140e50c72: mov rbx, r12
    rbx = v5044;

    // 0x140e50c75: mov rax, r12
    rax = v5044;

    // 0x140e50c89: mov r10, rsi
    r10 = v5529;

    // 0x140e50c96: mov r9, qword ptr [rbp - 0x88]
    r9 = v4307;

    // 0x140e50c9d: mov r8, r9
    r8 = v5540;

    // 0x140e50ca0: xor r8, rsi
    r8 = v5538;

    // 0x140e50ca7: mov rcx, r8
    rcx = v5551;

    // 0x140e50cae: mov rdi, r8
    rdi = v5551;

    // 0x140e50ccc: mov r8, r9
    r8 = v5540;

    // 0x140e50ccf: mov r12, r9
    r12 = v5540;

    // 0x140e50cd2: xor r8, rsi
    r8 = v5598;

    // 0x140e50cd9: mov rcx, r8
    rcx = v5611;

    // 0x140e50ce0: mov rax, r8
    rax = v5611;

    // 0x140e50d0b: mov r8, r9
    r8 = v5540;

    // 0x140e50d0e: xor r8, rdi
    r8 = v5667;

    // 0x140e50d15: mov rcx, r8
    rcx = v5678;

    // 0x140e50d1c: mov r9, r8
    r9 = v5678;

    // 0x140e50d23: shr r9, cl
    r9 = v5693;

    // 0x140e50d3d: mov rdi, rcx
    rdi = v5727;

    // 0x140e50d43: imul r11, qword ptr [rbp - 0x40]
    r11 = v5430;

    // 0x140e50d4f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2916;

    // 0x140e50d75: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4261;

    // 0x140e50d94: mov r13, rcx
    r13 = v5831;

    // 0x140e50d97: mov r15, rcx
    r15 = v5831;

    // 0x140e50d9e: imul r13, r14
    r13 = v5838;

    // 0x140e50dbb: mov rdi, r12
    rdi = v5602;

    // 0x140e50dbe: xor rdi, rsi
    rdi = v5886;

    // 0x140e50dc5: mov rcx, rdi
    rcx = v5897;

    // 0x140e50dcc: mov r8, rdi
    r8 = v5897;

    // 0x140e50df9: mov r8, rcx
    r8 = v5971;

    // 0x140e50e06: mov rdi, r12
    rdi = v5602;

    // 0x140e50e09: mov r11, r12
    r11 = v5602;

    // 0x140e50e0c: xor rdi, rsi
    rdi = v5975;

    // 0x140e50e13: mov rcx, rdi
    rcx = v5988;

    // 0x140e50e1a: mov r9, rdi
    r9 = v5988;

    // 0x140e50e21: shr r9, cl
    r9 = v6003;

    // 0x140e50e4c: mov rdx, r11
    rdx = v5979;

    // 0x140e50e4f: xor rdx, rax
    rdx = v6063;

    // 0x140e50e56: mov rcx, rdx
    rcx = v6074;

    // 0x140e50e5d: mov rsi, rdx
    rsi = v6074;

    // 0x140e50e8e: imul r11, r15
    r11 = v6136;

    // 0x140e50e9e: sub r11, r12
    r11 = v6138;

    // 0x140e50ea8: mov rcx, r11
    rcx = v6163;

    // 0x140e50eab: imul rcx, rax
    rcx = v6184;

    // 0x140e50eb6: mov rsi, rcx
    rsi = v6186;

    // 0x140e50ecd: mov rax, qword ptr [rbp - 0x58]
    rax = v3714;

    // 0x140e50ee7: sub r8, r15
    r8 = v6192;

    // 0x140e50efb: lea rax, [rsi + r15]
    rax = v6200;

    // 0x140e50f06: mov r10, r11
    r10 = v6163;

    // 0x140e50f0c: sub r10, r8
    r10 = v6295;

    // 0x140e50f0f: lea rcx, [r10 + r14]
    rcx = v5838;

    // 0x140e50f13: mov rax, qword ptr [rbp - 0x78]
    rax = v4897;

    // 0x140e50f24: sub r10, rcx
    r10 = v6303;

    // 0x140e50f2e: mov rcx, r10
    rcx = v6337;

    // 0x140e50f3c: sub r10, rcx
    r10 = v6337;

    // 0x140e50f49: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x140e50f4d: mov rdx, rsi
    rdx = v6385;

    // 0x140e50f50: xor rdx, rdi
    rdx = v6383;

    // 0x140e50f57: mov rcx, rdx
    rcx = v6396;

    // 0x140e50f5e: mov rax, rdx
    rax = v6396;

    // 0x140e50f72: add r14, r10
    r14 = v6425;

    // 0x140e50f86: mov rdi, rsi
    rdi = v6385;

    // 0x140e50f89: xor rdi, rdx
    rdi = v6446;

    // 0x140e50f90: mov rcx, rdi
    rcx = v6457;

    // 0x140e50f97: mov r10, rdi
    r10 = v6457;

    // 0x140e50fa8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x140e50fb6: imul r14, rcx
    r14 = v6427;

    // 0x140e50fdc: mov rdx, rsi
    rdx = v6385;

    // 0x140e50fdf: xor rdx, rax
    rdx = v6544;

    // 0x140e50fe6: mov rcx, rdx
    rcx = v6555;

    // 0x140e50fed: mov rdi, rdx
    rdi = v6555;

    // 0x140e5101e: xor rsi, rax
    rsi = v6618;

    // 0x140e51025: mov rcx, rsi
    rcx = v6627;

    // 0x140e5102c: mov rdi, rsi
    rdi = v6627;

    // 0x140e51033: shr rdi, cl
    rdi = v6642;

    // 0x140e5105a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4971;

    // 0x140e51081: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5046;

    // 0x140e51088: xor rsi, rax
    rsi = v6730;

    // 0x140e5108f: mov rcx, rsi
    rcx = v6741;

    // 0x140e51096: mov rdi, rsi
    rdi = v6741;

    // 0x140e510bf: sub r11, r15
    r11 = v6807;

    // 0x140e510c2: sub r11, r8
    r11 = v6815;

    // 0x140e510c5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6315;

    // 0x140e510cc: sub r11, rcx
    r11 = v6823;

    // 0x140e510cf: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6360;

    // 0x140e510d6: sub r11, rsi
    r11 = v6833;

    // 0x140e510f0: add r13, r12
    r13 = v6869;

    // 0x140e510fa: add r13, r8
    r13 = v6885;

    // 0x140e510fd: add r13, rcx
    r13 = v6893;

    // 0x140e51100: add r13, rsi
    r13 = v6901;

    // 0x140e51116: imul rax, rdx
    rax = v6861;

    // 0x140e5111a: mov rsi, rdx
    rsi = v6935;

    // 0x140e51131: mov r10, qword ptr [rbp - 0x30]
    r10 = v2794;

    // 0x140e51142: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4543;

    // 0x140e51150: mov r8, rcx
    r8 = v6971;

    // 0x140e51161: imul r12, qword ptr [rbp - 0x48]
    r12 = v6998;

    // 0x140e5117d: mov r15, qword ptr [rbp - 0x70]
    r15 = v6017;

    // 0x140e51185: lea rdi, [r12 + r14]
    rdi = v7000;

    // 0x140e51189: mov r11, r8
    r11 = v6994;

    // 0x140e511b6: mov rdi, rcx
    rdi = v7112;

    // 0x140e511b9: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7120;

    // 0x140e511c4: mov r8, rax
    r8 = v7134;

    // 0x140e511d6: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3097;

    // 0x140e511dd: sub rbx, r11
    rbx = t4;

    // 0x140e511e0: sub rbx, r14
    rbx = v7169;

    // 0x140e511e3: sub rbx, r12
    rbx = t5;

    // 0x140e511e6: sub rbx, rdi
    rbx = t6;

    // 0x140e511e9: add rdi, r8
    rdi = v7122;

    // 0x140e511ec: sub rax, r8
    rax = v7134;

    // 0x140e511ef: sub rdx, r8
    rdx = v7148;

    // 0x140e511f2: sub rbx, r8
    rbx = v7193;

    // 0x140e5120c: add r12, r14
    r12 = v7254;

    // 0x140e51215: mov rdi, rcx
    rdi = v7270;

    // 0x140e5121d: sub rax, rdi
    rax = v7209;

    // 0x140e51220: sub rcx, rdi
    rcx = v7270;

    // 0x140e51223: sub rdx, rdi
    rdx = v7217;

    // 0x140e51226: sub rbx, rdi
    rbx = v7225;

    // 0x140e51229: add r12, rdi
    r12 = v7278;

    // 0x140e51231: sub rcx, rax
    rcx = v7300;

    // 0x140e51234: sub rdx, rax
    rdx = v7308;

    // 0x140e51237: sub rbx, rax
    rbx = v7316;

    // 0x140e5123a: add r12, rax
    r12 = v7324;

    // 0x140e51242: sub rdx, rcx
    rdx = v7344;

    // 0x140e51245: sub rbx, rcx
    rbx = v7352;

    // 0x140e51248: add r12, rcx
    r12 = v7360;

    // 0x140e51258: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v7398;

    // 0x140e51260: sub rbx, rdx
    rbx = t7;

    // 0x140e51266: add rbx, r9
    rbx = t8;

    // 0x140e51269: mov rdi, rsi
    rdi = v6946;

    // 0x140e51273: imul rbx, rsi
    rbx = v7426;

    // 0x140e51277: add r12, rbx
    r12 = t9;

    // 0x140e5128b: mov rsi, r10
    rsi = v6969;

    // 0x140e51291: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3110;

    // 0x140e51298: sub rdx, rax
    rdx = t10;

    // 0x140e512a5: add rcx, rdx
    rcx = t11;

    // 0x140e512b5: or rdx, rdi
    rdx = v7434;

    // 0x140e512b8: imul rdx, rcx
    rdx = v7493;

    // 0x140e512c9: add rcx, rdx
    rcx = t12;

    // 0x140e512d3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6695;

    // 0x140e512f8: mov r9, rax
    r9 = v7600;

    // 0x140e51302: mov rcx, r9
    rcx = v7613;

    // 0x140e51309: mov r8, r9
    r8 = v7613;

    // 0x140e5131d: mov r11, rax
    r11 = v7600;

    // 0x140e51327: mov rcx, r11
    rcx = v7653;

    // 0x140e5132e: mov rdx, r11
    rdx = v7653;

    // 0x140e51360: mov r9, rax
    r9 = v7600;

    // 0x140e5136a: mov rcx, r9
    rcx = v7731;

    // 0x140e51371: mov r10, r9
    r10 = v7731;

    // 0x140e513a3: mov rcx, rax
    rcx = v7796;

    // 0x140e513aa: mov r10, rax
    r10 = v7796;

    // 0x140e513e0: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x140e51406: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2916;

    // 0x140e51419: or rdx, rcx
    rdx = v7914;

    // 0x140e51424: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2894;

    // 0x140e51445: or rdx, rcx
    rdx = v7997;

    // 0x140e51464: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3123;

    // 0x140e5146e: mov rcx, rsi
    rcx = v8025;

    // 0x140e51471: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8033;

    // 0x140e51483: mov r11, r9
    r11 = v8056;

    // 0x140e5148a: or rax, r11
    rax = v7893;

    // 0x140e51494: sete bl
    rbx = t13;

    // 0x140e514a8: or rax, rdi
    rax = v8107;

    // 0x140e514b6: add rcx, r9
    rcx = v8035;

    // 0x140e514c9: mov r15, qword ptr [rbp - 0x88]
    r15 = v4307;

    // 0x140e514d0: mov rbx, r15
    rbx = v8161;

    // 0x140e514d3: xor rbx, rdi
    rbx = v8159;

    // 0x140e514da: mov rcx, rbx
    rcx = v8172;

    // 0x140e514e1: mov r11, rbx
    r11 = v8172;

    // 0x140e514e8: shr r11, cl
    r11 = v8187;

    // 0x140e514f8: xor r15, rbx
    r15 = v8208;

    // 0x140e514ff: mov rcx, r15
    rcx = v8217;

    // 0x140e51506: mov r14, r15
    r14 = v8217;

    // 0x140e5152b: mov rdi, r13
    rdi = v7887;

    // 0x140e5152e: mov rcx, r13
    rcx = v7887;

    // 0x140e5153f: add rcx, r8
    rcx = v8121;

    // 0x140e51542: sub rcx, r9
    rcx = v8287;

    // 0x140e51545: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8295;

    // 0x140e51550: mov r11, rsi
    r11 = v8315;

    // 0x140e51553: mov r13, qword ptr [rbp - 0x58]
    r13 = v3714;

    // 0x140e5155b: mov r14, rbx
    r14 = v8270;

    // 0x140e5158e: mov rdi, r12
    rdi = v7931;

    // 0x140e515d5: or rbx, r14
    rbx = v8488;

    // 0x140e515e9: sub rbx, r9
    rbx = v8508;

    // 0x140e515ef: sub rbx, r11
    rbx = v8524;

    // 0x140e515f2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6233;

    // 0x140e515fe: add rdx, r14
    rdx = v8546;

    // 0x140e51601: sub rsi, r14
    rsi = v8315;

    // 0x140e5160b: sub rax, r9
    rax = v8568;

    // 0x140e51611: sub rax, r11
    rax = v8584;

    // 0x140e51614: sub rax, rbx
    rax = v8592;

    // 0x140e51617: mov rcx, rsi
    rcx = v8556;

    // 0x140e5161a: mov r8, qword ptr [rbp - 0x78]
    r8 = v4897;

    // 0x140e51622: add rdx, rcx
    rdx = v8612;

    // 0x140e51625: sub rax, rcx
    rax = v8600;

    // 0x140e51628: sub rsi, rcx
    rsi = v8556;

    // 0x140e5162b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6345;

    // 0x140e51633: add rdx, rax
    rdx = v8642;

    // 0x140e51636: sub rsi, rax
    rsi = v8632;

    // 0x140e51639: mov r12, qword ptr [rbp - 0x98]
    r12 = v6946;

    // 0x140e51640: mov rax, r12
    rax = v8662;

    // 0x140e51643: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6499;

    // 0x140e51651: imul rsi, rax
    rsi = v8654;

    // 0x140e51655: add rsi, rdx
    rsi = v8686;

    // 0x140e51669: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3149;

    // 0x140e51682: mov rcx, rdx
    rcx = v8726;

    // 0x140e5168f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x140e516a3: mov r15, qword ptr [rbp - 0x158]
    r15 = v3493;

    // 0x140e516aa: lea r10, [r15 + r9]
    r10 = t14;

    // 0x140e516ae: imul r10, qword ptr [rbp - 0x28]
    r10 = v8755;

    // 0x140e516b3: sub rdx, r10
    rdx = t15;

    // 0x140e516c0: add rcx, rdx
    rcx = t16;

    // 0x140e516c8: add rcx, r10
    rcx = v8757;

    // 0x140e516cb: mov rdx, rcx
    rdx = v8783;

    // 0x140e516ce: neg rdx
    rdx = t17;

    // 0x140e516d1: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8793;

    // 0x140e516d6: sub r15, rcx
    r15 = t18;

    // 0x140e516d9: sub r15, rdx
    r15 = t19;

    // 0x140e516dc: add r15, r9
    r15 = t20;

    // 0x140e516df: mov r10, r15
    r10 = v8821;

    // 0x140e516e6: lea r9, [rdx + rcx]
    r9 = t21;

    // 0x140e516ea: add r9, r10
    r9 = v8835;

    // 0x140e516ed: mov r11, r9
    r11 = v8837;

    // 0x140e516f0: neg r11
    r11 = t22;

    // 0x140e51708: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3478;

    // 0x140e5170f: sub rsi, rcx
    rsi = t23;

    // 0x140e51712: add rsi, rdi
    rsi = t24;

    // 0x140e51715: sub rsi, rdx
    rsi = t25;

    // 0x140e51718: sub rsi, r10
    rsi = v8897;

    // 0x140e5171b: add r10, r11
    r10 = v8855;

    // 0x140e5171e: add r9, r11
    r9 = v8837;

    // 0x140e51721: sub rsi, r11
    rsi = v8905;

    // 0x140e51724: sub r15, r10
    r15 = v8821;

    // 0x140e51727: mov r11, r15
    r11 = v8937;

    // 0x140e5172e: mov r13, r8
    r13 = v8610;

    // 0x140e51731: add r9, r11
    r9 = v8921;

    // 0x140e51734: neg r9
    r9 = t26;

    // 0x140e5173b: sub rsi, r9
    rsi = v8929;

    // 0x140e5173e: sub rsi, r11
    rsi = v8973;

    // 0x140e5174b: add rbx, rsi
    rbx = t27;

    // 0x140e5174e: add rcx, rax
    rcx = t28;

    // 0x140e51751: add rcx, rdx
    rcx = t29;

    // 0x140e51754: add rcx, r10
    rcx = v9007;

    // 0x140e51757: sub r15, r9
    r15 = v8937;

    // 0x140e5175a: sub r15, r11
    r15 = v9023;

    // 0x140e5175d: add rcx, r11
    rcx = v9015;

    // 0x140e51760: add rcx, r9
    rcx = v9039;

    // 0x140e51763: imul rbx, r14
    rbx = v8991;

    // 0x140e51767: sub r15, rbx
    r15 = t30;

    // 0x140e5176a: add rcx, rbx
    rcx = t31;

    // 0x140e51777: add rax, rcx
    rax = t32;

    // 0x140e5177a: imul r15, r12
    r15 = v9059;

    // 0x140e5177e: add rax, r15
    rax = t33;

    // 0x140e51788: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3136;

    // 0x140e5178f: mov r11d, esi
    r11 = t34;

    // 0x140e51797: and r11d, edi
    r11 = t35;

    // 0x140e517a0: mov eax, esi
    rax = t36;

    // 0x140e517a2: and eax, r14d
    rax = t37;

    // 0x140e517a5: add eax, eax
    rax = t38;

    // 0x140e517a7: add r14d, esi
    r14 = t39;

    // 0x140e517aa: and r14d, edi
    r14 = t40;

    // 0x140e517ad: neg eax
    rax = t41;

    // 0x140e517af: add eax, esi
    rax = t42;

    // 0x140e517b1: add eax, 0xebfa7cd
    rax = t43;

    // 0x140e517b6: and eax, edi
    rax = t44;

    // 0x140e517b8: mov rcx, rsi
    rcx = v9108;

    // 0x140e517bb: shr rcx, 0x1d
    rcx = t45;

    // 0x140e517bf: mov edx, ecx
    rdx = t46;

    // 0x140e517c1: and edx, edi
    rdx = t47;

    // 0x140e517c9: mov r10, rsi
    r10 = v9108;

    // 0x140e517cc: shr r10, 0x1c
    r10 = t48;

    // 0x140e517d0: and r10d, 0x16474942
    r10 = t49;

    // 0x140e517dc: seta bl
    rbx = t50;

    // 0x140e517e2: adc ecx, 0xb23a4a1
    rcx = t51;

    // 0x140e517ef: mov r8, qword ptr [rbp - 0x138]
    r8 = v5451;

    // 0x140e517f6: mov r11, qword ptr [rbp - 0x130]
    r11 = v5743;

    // 0x140e51801: mov r11d, ecx
    r11 = t51;

    // 0x140e51804: sub r11d, r10d
    r11 = t52;

    // 0x140e51807: sub r11d, ebx
    r11 = t53;

    // 0x140e5180a: mov r14d, r11d
    r14 = t53;

    // 0x140e5180d: shl r11, 0x1d
    r11 = t54;

    // 0x140e51811: or rax, r11
    rax = t55;

    // 0x140e51814: and r14d, r9d
    r14 = t56;

    // 0x140e51817: and ecx, r9d
    rcx = t57;

    // 0x140e5181a: mov r11, rsi
    r11 = v9108;

    // 0x140e5181d: shr r11, 0x3a
    r11 = t58;

    // 0x140e51821: mov r15, rsi
    r15 = v9108;

    // 0x140e51824: shr r15, 0x39
    r15 = t59;

    // 0x140e51828: and r15b, 0x2e
    r15 = t60;

    // 0x140e5182c: or r10d, ebx
    r10 = t61;

    // 0x140e5182f: neg r10d
    r10 = t62;

    // 0x140e51839: sete r10b
    r10 = t63;

    // 0x140e5183d: and bl, r10b
    rbx = t64;

    // 0x140e51843: seta r10b
    r10 = t65;

    // 0x140e51847: or r10b, bl
    r10 = t66;

    // 0x140e5184a: or r10b, r15b
    r10 = t67;

    // 0x140e5184f: adc r11b, 0
    r11 = t68;

    // 0x140e5185d: and rax, rcx
    rax = t69;

    // 0x140e51860: sub r11b, r10b
    r11 = t70;

    // 0x140e51863: add r11b, 0x37
    r11 = t71;

    // 0x140e51867: movzx ecx, r11b
    rcx = t72;

    // 0x140e5186b: shl rcx, 0x3a
    rcx = t73;

    // 0x140e5186f: or rax, rcx
    rax = t74;

    // 0x140e5187c: mov r10, rax
    r10 = v9473;

    // 0x140e5187f: imul r10, rcx
    r10 = t75;

    // 0x140e51883: add r10, rsi
    r10 = t76;

    // 0x140e51890: imul rdx, rax
    rdx = t77;

    // 0x140e51897: imul rcx, rax
    rcx = t78;

    // 0x140e5189b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5831;

    // 0x140e5189f: mov rax, rdi
    rax = v9513;

    // 0x140e518a2: imul rax, r10
    rax = v9488;

    // 0x140e518a6: sub rcx, rax
    rcx = t79;

    // 0x140e518a9: mov r12, qword ptr [rbp - 0x70]
    r12 = v6017;

    // 0x140e518b1: add rcx, rax
    rcx = v9517;

    // 0x140e518b4: add rdx, rcx
    rdx = t80;

    // 0x140e518b7: sub r10, rcx
    r10 = t81;

    // 0x140e518ba: neg rcx
    rcx = t82;

    // 0x140e518bd: mov rax, rcx
    rax = v9559;

    // 0x140e518c0: mov r8, qword ptr [rbp - 0x18]
    r8 = v6171;

    // 0x140e518c4: imul rax, r8
    rax = v9567;

    // 0x140e518c8: add rdx, rax
    rdx = t83;

    // 0x140e518cb: sub r10, rax
    r10 = t84;

    // 0x140e518ce: sub rcx, rax
    rcx = t85;

    // 0x140e518d1: mov rax, r10
    rax = v9583;

    // 0x140e518d4: mov r9, qword ptr [rbp - 0x58]
    r9 = v3714;

    // 0x140e518dc: add rdx, rax
    rdx = v9575;

    // 0x140e518df: sub rcx, rax
    rcx = v9591;

    // 0x140e518e2: sub r10, rax
    r10 = v9583;

    // 0x140e518e5: mov rax, rcx
    rax = v9615;

    // 0x140e518ed: add rdx, rax
    rdx = v9607;

    // 0x140e518f0: sub r10, rax
    r10 = v9623;

    // 0x140e518f3: sub rcx, rax
    rcx = v9615;

    // 0x140e518f6: mov rax, r10
    rax = v9645;

    // 0x140e518fd: add rdx, rax
    rdx = v9637;

    // 0x140e51900: sub rcx, rax
    rcx = v9653;

    // 0x140e51903: sub r10, rax
    r10 = v9645;

    // 0x140e51906: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6345;

    // 0x140e5190e: add rdx, rcx
    rdx = v9667;

    // 0x140e51911: sub r10, rcx
    r10 = v9683;

    // 0x140e51914: imul r10, qword ptr [rbp - 0x10]
    r10 = v9705;

    // 0x140e51919: add r10, rdx
    r10 = t86;

    // 0x140e5193b: mov r15, qword ptr [rbp - 0x180]
    r15 = v3175;

    // 0x140e51942: mov rcx, r15
    rcx = v9775;

    // 0x140e51953: mov rax, rcx
    rax = v9779;

    // 0x140e51967: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3188;

    // 0x140e51976: add r11, rdx
    r11 = v9788;

    // 0x140e51979: add r11, r14
    r11 = v9794;

    // 0x140e5197c: add rax, r15
    rax = v9775;

    // 0x140e51993: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x140e51997: lea rcx, [rax + r15]
    rcx = v9851;

    // 0x140e5199b: imul rcx, rdi
    rcx = v9855;

    // 0x140e519a9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2794;

    // 0x140e519c4: add r14, rcx
    r14 = v9857;

    // 0x140e519c7: mov rbx, r14
    rbx = v9894;

    // 0x140e519cd: mov rdx, rbx
    rdx = v9904;

    // 0x140e519d0: imul rdx, r8
    rdx = v9912;

    // 0x140e519d4: mov rcx, rax
    rcx = v9853;

    // 0x140e519dd: lea r12, [rcx + r15]
    r12 = v9851;

    // 0x140e519e8: sub rbx, r12
    rbx = v9942;

    // 0x140e519eb: mov rax, rbx
    rax = v9950;

    // 0x140e519f3: sub rcx, r12
    rcx = v9928;

    // 0x140e519f6: sub rcx, rax
    rcx = v9964;

    // 0x140e519f9: add rcx, r15
    rcx = v9851;

    // 0x140e519ff: add rdx, r12
    rdx = v9938;

    // 0x140e51a02: sub rbx, rax
    rbx = v9950;

    // 0x140e51a05: add rdx, rax
    rdx = v9960;

    // 0x140e51a08: mov rax, rcx
    rax = v9980;

    // 0x140e51a0f: sub rbx, rax
    rbx = v10004;

    // 0x140e51a12: sub rcx, rax
    rcx = v9980;

    // 0x140e51a15: add rdx, rax
    rdx = v10022;

    // 0x140e51a1c: sub rcx, rbx
    rcx = v10034;

    // 0x140e51a1f: add rdx, rbx
    rdx = v10050;

    // 0x140e51a2c: add r12, rdx
    r12 = v10070;

    // 0x140e51a2f: imul rcx, qword ptr [rbp - 0x10]
    rcx = v10054;

    // 0x140e51a44: mov rax, qword ptr [rbp - 0x198]
    rax = v3201;

    // 0x140e51a4b: sub rax, r8
    rax = t87;

    // 0x140e51a58: add r14, rax
    r14 = t88;

    // 0x140e51a6c: mov rax, qword ptr [rbp - 0x178]
    rax = v3654;

    // 0x140e51a8e: mov rax, qword ptr [rbp - 0x140]
    rax = v5953;

    // 0x140e51a9c: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x140e51aa3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6948;

    // 0x140e51aad: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7451;

    // 0x140e51ab8: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7542;

    // 0x140e51ac3: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8690;

    // 0x140e51ace: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9089;

    // 0x140e51ae7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9824;

    // 0x140e51afc: mov rdi, rax
    rdi = v10190;

    // 0x140e51b08: mov rax, qword ptr [rbp - 0x48]
    rax = v4261;

    // 0x140e51b21: mov r11, r13
    r11 = v8951;

    // 0x140e51b30: mov r12, qword ptr [rbp - 0x10]
    r12 = v8668;

    // 0x140e51b34: or rcx, r12
    rcx = v10391;

    // 0x140e51b37: imul rcx, r14
    rcx = v10113;

    // 0x140e51b48: add rax, rcx
    rax = t89;

    // 0x140e51b5c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3039;

    // 0x140e51b78: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5831;

    // 0x140e51b7c: mov rcx, rbx
    rcx = v10454;

    // 0x140e51b7f: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3065;

    // 0x140e51b86: imul rcx, rsi
    rcx = v10458;

    // 0x140e51b8a: sub rdx, rcx
    rdx = t90;

    // 0x140e51b8d: mov r15, qword ptr [rbp - 0x70]
    r15 = v6017;

    // 0x140e51b95: add rdx, rcx
    rdx = v10460;

    // 0x140e51b98: add rax, rdx
    rax = t91;

    // 0x140e51b9b: sub rsi, rdx
    rsi = t92;

    // 0x140e51b9e: neg rdx
    rdx = t93;

    // 0x140e51ba1: mov rcx, rdx
    rcx = v10502;

    // 0x140e51ba4: mov r10, qword ptr [rbp - 0x18]
    r10 = v6171;

    // 0x140e51ba8: imul rcx, r10
    rcx = v10510;

    // 0x140e51bac: add rax, rcx
    rax = t94;

    // 0x140e51baf: sub rsi, rcx
    rsi = t95;

    // 0x140e51bb2: sub rdx, rcx
    rdx = t96;

    // 0x140e51bb5: mov rcx, rsi
    rcx = v10526;

    // 0x140e51bbc: add rax, rcx
    rax = v10518;

    // 0x140e51bbf: sub rdx, rcx
    rdx = v10534;

    // 0x140e51bc2: sub rsi, rcx
    rsi = v10526;

    // 0x140e51bc5: mov rcx, rdx
    rcx = v10556;

    // 0x140e51bc8: mov r13, qword ptr [rbp - 0x60]
    r13 = v6233;

    // 0x140e51bd0: add rax, rcx
    rax = v10548;

    // 0x140e51bd3: sub rsi, rcx
    rsi = v10564;

    // 0x140e51bd6: sub rdx, rcx
    rdx = v10556;

    // 0x140e51bd9: mov rcx, rsi
    rcx = v10588;

    // 0x140e51be0: mov r8, r11
    r8 = v10366;

    // 0x140e51be3: add rax, rcx
    rax = v10580;

    // 0x140e51be6: sub rdx, rcx
    rdx = v10596;

    // 0x140e51be9: sub rsi, rcx
    rsi = v10588;

    // 0x140e51bec: mov r14, qword ptr [rbp - 0x20]
    r14 = v6345;

    // 0x140e51bf4: add rax, rdx
    rax = v10612;

    // 0x140e51bf7: mov rcx, rsi
    rcx = v10628;

    // 0x140e51bfa: sub rcx, rdx
    rcx = v10650;

    // 0x140e51bfd: imul rcx, r12
    rcx = v10652;

    // 0x140e51c01: add rcx, rax
    rcx = t97;

    // 0x140e51c15: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x140e51c59: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3214;

    // 0x140e51c60: add rdx, rax
    rdx = t98;

    // 0x140e51c63: mov r9, rdx
    r9 = v10764;

    // 0x140e51c66: imul r9, rbx
    r9 = v10772;

    // 0x140e51c6a: mov r11, rbx
    r11 = v10454;

    // 0x140e51c6d: sub rax, r9
    rax = t99;

    // 0x140e51c70: add rcx, rax
    rcx = t100;

    // 0x140e51c77: add r9, rcx
    r9 = v10774;

    // 0x140e51c7a: sub rax, rcx
    rax = v10780;

    // 0x140e51c8b: add rsi, r9
    rsi = t101;

    // 0x140e51c8e: sub rdx, r9
    rdx = t102;

    // 0x140e51c91: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8270;

    // 0x140e51c9c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7235;

    // 0x140e51ca3: add rcx, rax
    rcx = t103;

    // 0x140e51ca6: imul rcx, r10
    rcx = v10846;

    // 0x140e51caa: add rsi, rcx
    rsi = t104;

    // 0x140e51cad: sub rdx, rcx
    rdx = t105;

    // 0x140e51cb0: sub rax, rcx
    rax = t106;

    // 0x140e51cc0: mov rdi, rdx
    rdi = v10866;

    // 0x140e51cc3: mov r10, qword ptr [rbp - 0x58]
    r10 = v3714;

    // 0x140e51ccb: sub rax, rdi
    rax = v10874;

    // 0x140e51cce: add rcx, rax
    rcx = t107;

    // 0x140e51cd5: add rdi, rcx
    rdi = v10916;

    // 0x140e51cd8: add rsi, rdi
    rsi = v10858;

    // 0x140e51cdb: sub rdx, rdi
    rdx = v10866;

    // 0x140e51cde: sub rax, rcx
    rax = v10900;

    // 0x140e51ce1: mov rcx, rdx
    rcx = v10936;

    // 0x140e51ce4: mov rbx, r8
    rbx = v10610;

    // 0x140e51ceb: sub rax, rcx
    rax = v10944;

    // 0x140e51cf8: add rdi, rax
    rdi = t108;

    // 0x140e51cfb: add rsi, rcx
    rsi = v10928;

    // 0x140e51cfe: mov rax, rdx
    rax = v10936;

    // 0x140e51d01: sub rax, rcx
    rax = v10986;

    // 0x140e51d08: add rsi, rdi
    rsi = v10978;

    // 0x140e51d0b: sub rax, rdi
    rax = v10988;

    // 0x140e51d0e: imul rax, r12
    rax = v11008;

    // 0x140e51d12: add rax, rsi
    rax = t109;

    // 0x140e51d15: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x140e51d2d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2792;

    // 0x140e51d47: mov rax, r11
    rax = v11049;

    // 0x140e51d58: add rax, rcx
    rax = v11045;

    // 0x140e51d6d: add rcx, rdi
    rcx = v11055;

    // 0x140e51d74: add rax, rcx
    rax = v11091;

    // 0x140e51d77: sub rdi, rcx
    rdi = v11055;

    // 0x140e51d82: add rdx, qword ptr [rbp - 0x1b8]
    rdx = v3227;

    // 0x140e51d89: add rsi, rdi
    rsi = v11103;

    // 0x140e51d8c: add rdx, rdi
    rdx = v11119;

    // 0x140e51d8f: mov rcx, rdi
    rcx = v11103;

    // 0x140e51d92: mov r15, qword ptr [rbp - 0x18]
    r15 = v6171;

    // 0x140e51d9a: sub rsi, rdi
    rsi = v11127;

    // 0x140e51d9d: mov r9, rsi
    r9 = v11151;

    // 0x140e51da8: add rax, r10
    rax = v11165;

    // 0x140e51dab: sub rcx, r10
    rcx = v11143;

    // 0x140e51dae: mov r10, rcx
    r10 = v11175;

    // 0x140e51db5: sub rsi, r9
    rsi = v11151;

    // 0x140e51db8: sub rsi, r10
    rsi = v11189;

    // 0x140e51dc3: add rax, r11
    rax = v11209;

    // 0x140e51dc6: sub rcx, r11
    rcx = v11175;

    // 0x140e51dc9: sub rdx, rdi
    rdx = v11135;

    // 0x140e51dcc: sub rdx, r9
    rdx = v11227;

    // 0x140e51dcf: sub rdx, r10
    rdx = v11235;

    // 0x140e51dd2: sub rdx, rsi
    rdx = v11243;

    // 0x140e51dd9: add rax, rcx
    rax = v11259;

    // 0x140e51ddc: sub rdx, rcx
    rdx = v11251;

    // 0x140e51ddf: imul rdx, r12
    rdx = v11271;

    // 0x140e51de3: add rdx, rax
    rdx = v11279;

    // 0x140e51ded: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v3240;

    // 0x140e51df4: sub rbx, qword ptr [rbp - 0xd8]
    rbx = t110;

    // 0x140e51e05: add rbx, rax
    rbx = t111;

    // 0x140e51e08: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10316;

    // 0x140e51e26: mov r14, qword ptr [rbp - 0x28]
    r14 = v5831;

    // 0x140e51e2a: imul rcx, r14
    rcx = v11335;

    // 0x140e51e2e: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v3253;

    // 0x140e51e35: imul r14, r12
    r14 = v11349;

    // 0x140e51e47: imul rdi, r12
    rdi = t112;

    // 0x140e51e55: imul r11, r14
    r11 = t113;

    // 0x140e51e59: add rdi, r11
    rdi = t114;

    // 0x140e51e5c: mov r8, rdi
    r8 = v11369;

    // 0x140e51e5f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6017;

    // 0x140e51e67: sub r11, r8
    r11 = v11365;

    // 0x140e51e6a: mov r9, r11
    r9 = v11385;

    // 0x140e51e6d: imul r9, r15
    r9 = v11393;

    // 0x140e51e86: sub rcx, rax
    rcx = v11345;

    // 0x140e51e8d: mov rax, rcx
    rax = v11424;

    // 0x140e51e90: mov rcx, r15
    rcx = v11145;

    // 0x140e51e93: imul rax, r15
    rax = v11443;

    // 0x140e51eb3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6233;

    // 0x140e51ebf: mov r13, qword ptr [rbp - 0x20]
    r13 = v6345;

    // 0x140e51ec3: or rcx, r13
    rcx = v11511;

    // 0x140e51ec6: mov rdx, rbx
    rdx = v11314;

    // 0x140e51ec9: imul rcx, rbx
    rcx = v11314;

    // 0x140e51ecd: mov r15, qword ptr [rbp - 0xe8]
    r15 = v7085;

    // 0x140e51ed4: sub r15, rcx
    r15 = t115;

    // 0x140e51ee1: add r15, rbx
    r15 = t116;

    // 0x140e51ee7: add rcx, qword ptr [rbp - 0xb0]
    rcx = t117;

    // 0x140e51eee: imul r15, qword ptr [rbp - 0xc0]
    r15 = v11545;

    // 0x140e51ef6: sub rdx, r15
    rdx = t118;

    // 0x140e51ef9: add rcx, r15
    rcx = t119;

    // 0x140e51efc: mov r10, qword ptr [rbp - 0x98]
    r10 = v6946;

    // 0x140e51f03: imul rdx, r10
    rdx = v11573;

    // 0x140e51f07: add rcx, rdx
    rcx = t120;

    // 0x140e51f0a: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x140e51f22: imul rdx, r12
    rdx = t121;

    // 0x140e51f30: imul r14, rcx
    r14 = t122;

    // 0x140e51f34: add r14, rdx
    r14 = t123;

    // 0x140e51f37: imul rcx, r12
    rcx = t124;

    // 0x140e51f45: imul r12, rax
    r12 = t125;

    // 0x140e51f49: add r12, qword ptr [rbp - 0x68]
    r12 = t126;

    // 0x140e51f4d: add rcx, r11
    rcx = t127;

    // 0x140e51f50: add r12, r11
    r12 = t128;

    // 0x140e51f53: add r14, r8
    r14 = v11628;

    // 0x140e51f56: sub rcx, r9
    rcx = t129;

    // 0x140e51f59: mov rdx, rcx
    rdx = v11678;

    // 0x140e51f5c: mov rax, qword ptr [rbp - 0x58]
    rax = v3714;

    // 0x140e51f64: lea rbx, [r9 + rdx]
    rbx = v11395;

    // 0x140e51f68: add r14, rbx
    r14 = t130;

    // 0x140e51f6b: sub r11, rbx
    r11 = t131;

    // 0x140e51f6e: mov rbx, r11
    rbx = v11704;

    // 0x140e51f75: sub rcx, rdx
    rcx = v11678;

    // 0x140e51f78: sub rcx, rbx
    rcx = v11718;

    // 0x140e51f84: add r14, r15
    r14 = v11696;

    // 0x140e51f87: sub r11, r15
    r11 = v11704;

    // 0x140e51f8e: mov r15, r12
    r15 = v11662;

    // 0x140e51f91: sub r15, r9
    r15 = t132;

    // 0x140e51f94: sub r15, rdx
    r15 = v11762;

    // 0x140e51f97: sub r15, rbx
    r15 = v11770;

    // 0x140e51f9a: sub r15, rcx
    r15 = v11778;

    // 0x140e51f9d: sub r15, r11
    r15 = v11786;

    // 0x140e51fa0: mov r12, r15
    r12 = v11794;

    // 0x140e51fad: add r15, r12
    r15 = t133;

    // 0x140e51fb0: add r9, r8
    r9 = v11395;

    // 0x140e51fb3: sub rdi, r9
    rdi = t134;

    // 0x140e51fb6: sub rdi, rdx
    rdi = v11822;

    // 0x140e51fb9: sub rdi, rbx
    rdi = v11830;

    // 0x140e51fbc: sub rdi, rcx
    rdi = v11838;

    // 0x140e51fbf: add r14, r11
    r14 = v11740;

    // 0x140e51fc2: sub rdi, r11
    rdi = v11846;

    // 0x140e51fc5: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6499;

    // 0x140e51fcc: imul r15, r13
    r15 = v11806;

    // 0x140e51fd0: add r14, r15
    r14 = t135;

    // 0x140e51fd3: sub rdi, r15
    rdi = t136;

    // 0x140e51fd6: mov r15, r10
    r15 = v11589;

    // 0x140e51fd9: imul rdi, r10
    rdi = v11884;

    // 0x140e51fdd: add rdi, r14
    rdi = t137;

    // 0x140e51fe0: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x140e51fef: mov r10, qword ptr [rbp - 0x18]
    r10 = v11471;

    // 0x140e52001: imul rcx, r10
    rcx = v11928;

    // 0x140e52005: mov rdx, qword ptr [rbp - 0x170]
    rdx = v6114;

    // 0x140e5201c: mov r11, rax
    r11 = v11688;

    // 0x140e52023: sub rdx, rdi
    rdx = v11936;

    // 0x140e52026: mov r14, rdi
    r14 = v11956;

    // 0x140e52029: mov rdi, rdx
    rdi = v11960;

    // 0x140e52043: imul r10, rdi
    r10 = v11982;

    // 0x140e52047: mov rax, rsi
    rax = v11500;

    // 0x140e5204e: sub rcx, r14
    rcx = v11930;

    // 0x140e52051: sub rcx, rdx
    rcx = v11994;

    // 0x140e52054: mov r8, rcx
    r8 = v12002;

    // 0x140e52057: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4897;

    // 0x140e5205f: mov r9, rcx
    r9 = v12002;

    // 0x140e52062: sub r9, r8
    r9 = v12018;

    // 0x140e5206f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6345;

    // 0x140e52077: sub rcx, r8
    rcx = v12036;

    // 0x140e5207a: sub rcx, r9
    rcx = v12050;

    // 0x140e52091: add r10, r14
    r10 = v12076;

    // 0x140e52094: add r10, rdx
    r10 = v12084;

    // 0x140e52097: add r10, r8
    r10 = v12092;

    // 0x140e5209a: add r10, r9
    r10 = v12100;

    // 0x140e520aa: imul rdi, r15
    rdi = v12068;

    // 0x140e520b1: mov r14, r12
    r14 = v11906;

    // 0x140e520bc: mov r9, qword ptr [rbp - 0x38]
    r9 = v11424;

    // 0x140e520c0: mov r12, qword ptr [rbp - 0x30]
    r12 = v11447;

    // 0x140e520d1: lea rdx, [r9 + r8]
    rdx = v12163;

    // 0x140e520d9: sub r9, rdx
    r9 = v12155;

    // 0x140e520dc: mov rdi, r9
    rdi = v12171;

    // 0x140e520e3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5831;

    // 0x140e520e7: imul rcx, r8
    rcx = v12163;

    // 0x140e520eb: sub r9, rdi
    r9 = v12171;

    // 0x140e520ee: add r8, r9
    r8 = v12163;

    // 0x140e520f5: sub r9, r8
    r9 = v12191;

    // 0x140e520f8: mov r11, r8
    r11 = v12207;

    // 0x140e520fb: mov r8, rbx
    r8 = v12044;

    // 0x140e52102: sub r9, r8
    r9 = v12211;

    // 0x140e52105: mov rbx, r8
    rbx = v12223;

    // 0x140e52112: add r8, r9
    r8 = v12237;

    // 0x140e52115: imul r8, r13
    r8 = v12239;

    // 0x140e5211c: mov r10, r9
    r10 = v12251;

    // 0x140e5212c: imul r9, r15
    r9 = v12263;

    // 0x140e52137: add rcx, qword ptr [rbp - 0x48]
    rcx = v12275;

    // 0x140e5213e: add rcx, rdx
    rcx = v12291;

    // 0x140e52141: add rcx, rdi
    rcx = v12299;

    // 0x140e52144: add rcx, r11
    rcx = v12307;

    // 0x140e52147: add rcx, rbx
    rcx = v12315;

    // 0x140e52164: mov r12, r14
    r12 = v12138;

    // 0x140e5216e: pop rbp
    rbp = v2057;

    // 0x1406addb4: mov rbp, rsp
    rbp = v12380;

    // 0x1406addbe: mov r13, r12
    r13 = v12365;

    // 0x1406addc8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v11595;

    // 0x1406addd7: sub rcx, rdx
    rcx = t138;

    // 0x1406addda: mov r14, qword ptr [r12 + 0x198]
    r14 = v12130;

    // 0x1406ade3e: mov rsi, rdi
    rsi = v12525;

    // 0x1406ade41: or rsi, r12
    rsi = v12476;

    // 0x1406ade48: imul rcx, rsi
    rcx = v12419;

    // 0x1406ade71: mov r9d, edx
    r9 = t139;

    // 0x1406ade74: and r9d, ebx
    r9 = t140;

    // 0x1406ade77: lea edi, [rdx + 0x10]
    rdi = t141;

    // 0x1406ade7a: and edi, ebx
    rdi = t142;

    // 0x1406ade7c: mov r10, rdx
    r10 = v12415;

    // 0x1406ade7f: shr r10, 0x18
    r10 = t143;

    // 0x1406ade83: mov r11d, r10d
    r11 = t144;

    // 0x1406ade86: and r11d, ebx
    r11 = t145;

    // 0x1406ade8c: adc r10d, 0
    r10 = t146;

    // 0x1406ade90: and ebx, r10d
    rbx = t147;

    // 0x1406ade93: shl r10, 0x18
    r10 = t148;

    // 0x1406ade97: or rdi, r10
    rdi = t149;

    // 0x1406ade9e: mov r9, rdx
    r9 = v12415;

    // 0x1406adea1: shr r9, 0x30
    r9 = t150;

    // 0x1406adeb2: mov rax, qword ptr [r13]
    rax = v10192;

    // 0x1406adec1: mov rax, qword ptr [r13 + 8]
    rax = v10205;

    // 0x1406adecc: mov rax, qword ptr [r13 + 0x30]
    rax = v10218;

    // 0x1406aded7: mov rax, qword ptr [r13 + 0x50]
    rax = v10244;

    // 0x1406adee2: mov rax, qword ptr [r13 + 0x88]
    rax = v9717;

    // 0x1406adeed: mov r15, qword ptr [r13 + 0xa8]
    r15 = v2315;

    // 0x1406adef4: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1406adeff: mov rax, qword ptr [r13 + 0xd8]
    rax = v10279;

    // 0x1406adf0d: mov rax, qword ptr [r13 + 0xe0]
    rax = v9843;

    // 0x1406adf1b: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1406adf29: mov rax, qword ptr [r13 + 0xf0]
    rax = v10084;

    // 0x1406adf34: mov rax, qword ptr [r13 + 0x100]
    rax = v10664;

    // 0x1406adf42: mov rax, qword ptr [r13 + 0x150]
    rax = v11283;

    // 0x1406adf50: mov rax, qword ptr [r13 + 0x170]
    rax = v11898;

    // 0x1406adf60: adc r9w, 0
    r9 = t151;

    // 0x1406adf6f: and rcx, rdi
    rcx = t152;

    // 0x1406adf72: movzx edi, r9w
    rdi = t153;

    // 0x1406adf76: shl rdi, 0x30
    rdi = t154;

    // 0x1406adf7a: or rcx, rdi
    rcx = t155;

    // 0x1406adf84: mov rdi, r10
    rdi = v12938;

    // 0x1406adf87: sub rdi, rcx
    rdi = t156;

    // 0x1406adf8a: imul rdi, rsi
    rdi = v12942;

    // 0x1406adfa1: mov rax, r15
    rax = v12778;

    // 0x1406adfb7: mov rdx, rax
    rdx = v12978;

    // 0x1406adfcb: imul rsi, r12
    rsi = v13018;

    // 0x1406adfee: mov r9, rax
    r9 = v13030;

    // 0x1406adff1: xor r9, rdi
    r9 = v13049;

    // 0x1406adff8: mov rcx, r9
    rcx = v13060;

    // 0x1406adfff: mov rdx, r9
    rdx = v13060;

    // 0x1406ae027: mov rdi, rax
    rdi = v13030;

    // 0x1406ae02a: xor rdi, rsi
    rdi = v13110;

    // 0x1406ae031: mov rcx, rdi
    rcx = v13121;

    // 0x1406ae038: mov r11, rdi
    r11 = v13121;

    // 0x1406ae049: imul rbx, qword ptr [rbp - 8]
    rbx = v13091;

    // 0x1406ae055: mov r8, r12
    r8 = v13165;

    // 0x1406ae05b: mov r13, r8
    r13 = v13169;

    // 0x1406ae092: mov rsi, rdx
    rsi = v13106;

    // 0x1406ae0bb: mov rdi, rax
    rdi = v13030;

    // 0x1406ae0c5: mov rdx, rax
    rdx = v13030;

    // 0x1406ae0c8: xor rdx, r11
    rdx = v13290;

    // 0x1406ae0cf: mov rcx, rdx
    rcx = v13314;

    // 0x1406ae0d6: mov rax, rdx
    rax = v13314;

    // 0x1406ae0dd: shr rax, cl
    rax = v13329;

    // 0x1406ae109: or rcx, r10
    rcx = v13270;

    // 0x1406ae11f: xor rdi, rax
    rdi = v13426;

    // 0x1406ae126: mov rcx, rdi
    rcx = v13435;

    // 0x1406ae12d: mov r10, rdi
    r10 = v13435;

    // 0x1406ae16a: imul r9, rcx
    r9 = v13244;

    // 0x1406ae16e: mov r11, rcx
    r11 = v13525;

    // 0x1406ae18e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12780;

    // 0x1406ae195: mov rdx, rcx
    rdx = v13557;

    // 0x1406ae1b5: mov r13, qword ptr [rbp - 0x30]
    r13 = v12476;

    // 0x1406ae1b9: imul r10, r13
    r10 = v13586;

    // 0x1406ae1c0: imul r9, r13
    r9 = v13538;

    // 0x1406ae1ce: mov rax, rsi
    rax = v13564;

    // 0x1406ae1d1: mov r9, rsi
    r9 = v13564;

    // 0x1406ae22f: imul rdx, r11
    rdx = v13680;

    // 0x1406ae236: imul rdx, r13
    rdx = v13746;

    // 0x1406ae249: imul rcx, r11
    rcx = v13707;

    // 0x1406ae254: imul rcx, r13
    rcx = v13788;

    // 0x1406ae265: mov rsi, rax
    rsi = v13809;

    // 0x1406ae268: mov rax, qword ptr [rbp - 0x80]
    rax = v12871;

    // 0x1406ae26c: imul rsi, rax
    rsi = v13824;

    // 0x1406ae281: imul rdx, rsi
    rdx = t157;

    // 0x1406ae28c: sub rdx, rax
    rdx = t158;

    // 0x1406ae28f: add rdx, qword ptr [rcx + r10]
    rdx = v13858;

    // 0x1406ae29a: imul rdi, qword ptr [rbp - 8]
    rdi = v13734;

    // 0x1406ae2b6: imul rbx, r11
    rbx = v13918;

    // 0x1406ae2ca: mov r15, r14
    r15 = v12427;

    // 0x1406ae2d4: mov rcx, r9
    rcx = v13651;

    // 0x1406ae2d7: mov r14, qword ptr [rbp - 0x58]
    r14 = v12415;

    // 0x1406ae2db: sub rcx, r14
    rcx = t159;

    // 0x1406ae2de: add rcx, rax
    rcx = t160;

    // 0x1406ae2eb: add r11, rcx
    r11 = t161;

    // 0x1406ae2f8: mov r9, qword ptr [rbp - 0x68]
    r9 = v12765;

    // 0x1406ae2fc: mov rsi, r9
    rsi = v13992;

    // 0x1406ae2ff: xor rsi, rax
    rsi = t162;

    // 0x1406ae302: imul rsi, rax
    rsi = t163;

    // 0x1406ae306: mov rcx, rsi
    rcx = v14003;

    // 0x1406ae309: shr rcx, 0x3c
    rcx = t164;

    // 0x1406ae30d: mov rdx, rsi
    rdx = v14003;

    // 0x1406ae310: shr rdx, 0x20
    rdx = t165;

    // 0x1406ae314: shr rdx, cl
    rdx = t166;

    // 0x1406ae321: mov r8, r9
    r8 = v13992;

    // 0x1406ae324: mov r10, r9
    r10 = v13992;

    // 0x1406ae327: xor r8, rdi
    r8 = t167;

    // 0x1406ae32a: imul r8, rdi
    r8 = t168;

    // 0x1406ae32e: mov rcx, r8
    rcx = v14045;

    // 0x1406ae331: shr rcx, 0x3c
    rcx = t169;

    // 0x1406ae335: mov r9, r8
    r9 = v14045;

    // 0x1406ae338: shr r9, 0x20
    r9 = t170;

    // 0x1406ae33c: shr r9, cl
    r9 = t171;

    // 0x1406ae33f: xor rdx, rsi
    rdx = t172;

    // 0x1406ae342: imul rdx, rax
    rdx = t173;

    // 0x1406ae346: xor r9, r8
    r9 = t174;

    // 0x1406ae349: imul r9, rdi
    r9 = t175;

    // 0x1406ae357: mov rdi, r10
    rdi = v14036;

    // 0x1406ae35a: xor rdi, rsi
    rdi = t176;

    // 0x1406ae35d: imul rdi, rsi
    rdi = t177;

    // 0x1406ae361: mov rcx, rdi
    rcx = v14107;

    // 0x1406ae364: shr rcx, 0x3c
    rcx = t178;

    // 0x1406ae368: mov rax, rdi
    rax = v14107;

    // 0x1406ae36b: shr rax, 0x20
    rax = t179;

    // 0x1406ae36f: shr rax, cl
    rax = t180;

    // 0x1406ae372: xor rax, rdi
    rax = t181;

    // 0x1406ae375: imul rax, rsi
    rax = t182;

    // 0x1406ae379: xor rax, rdx
    rax = t183;

    // 0x1406ae386: mov rdi, r10
    rdi = v14036;

    // 0x1406ae389: xor rdi, rsi
    rdi = t184;

    // 0x1406ae38c: imul rdi, rsi
    rdi = t185;

    // 0x1406ae390: mov rcx, rdi
    rcx = v14165;

    // 0x1406ae393: shr rcx, 0x3c
    rcx = t186;

    // 0x1406ae397: mov r8, rdi
    r8 = v14165;

    // 0x1406ae39a: shr r8, 0x20
    r8 = t187;

    // 0x1406ae39e: shr r8, cl
    r8 = t188;

    // 0x1406ae3ab: xor rcx, rax
    rcx = t189;

    // 0x1406ae3ae: xor r8, rdi
    r8 = t190;

    // 0x1406ae3b1: imul r8, rsi
    r8 = t191;

    // 0x1406ae3b5: xor r8, rdx
    r8 = t192;

    // 0x1406ae3c2: xor rdi, r8
    rdi = t193;

    // 0x1406ae3c5: imul rbx, r13
    rbx = v13930;

    // 0x1406ae3d0: imul r11, r13
    r11 = v13982;

    // 0x1406ae3d4: add r11, r14
    r11 = t194;

    // 0x1406ae3db: xor r9, rdx
    r9 = t195;

    // 0x1406ae3ef: add rax, r9
    rax = t196;

    // 0x1406ae3f4: or rdi, rcx
    rdi = t197;

    // 0x1406ae3f7: sete sil
    rsi = t198;

    // 0x1406ae405: mov r8, r10
    r8 = v14036;

    // 0x1406ae408: xor r8, rdi
    r8 = t199;

    // 0x1406ae40b: imul r8, rdi
    r8 = t200;

    // 0x1406ae40f: mov rcx, r8
    rcx = v14323;

    // 0x1406ae412: shr rcx, 0x3c
    rcx = t201;

    // 0x1406ae416: mov r9, r8
    r9 = v14323;

    // 0x1406ae419: shr r9, 0x20
    r9 = t202;

    // 0x1406ae41d: shr r9, cl
    r9 = t203;

    // 0x1406ae420: xor r9, r8
    r9 = t204;

    // 0x1406ae423: imul r9, rdi
    r9 = t205;

    // 0x1406ae427: xor r9, rdx
    r9 = t206;

    // 0x1406ae43c: sete cl
    rcx = t207;

    // 0x1406ae43f: and ecx, esi
    rcx = t208;

    // 0x1406ae441: mov r11, rcx
    r11 = v14385;

    // 0x1406ae455: mov r10, qword ptr [rbp - 0x60]
    r10 = v12832;

    // 0x1406ae459: mov rdx, r10
    rdx = v14407;

    // 0x1406ae45c: xor rdx, rdi
    rdx = v14405;

    // 0x1406ae463: mov rcx, rdx
    rcx = v14418;

    // 0x1406ae46a: mov rsi, rdx
    rsi = v14418;

    // 0x1406ae481: mov r9, r10
    r9 = v14407;

    // 0x1406ae484: xor r9, r8
    r9 = v14454;

    // 0x1406ae48b: mov rcx, r9
    rcx = v14465;

    // 0x1406ae492: mov rdx, r9
    rdx = v14465;

    // 0x1406ae4b4: mov r8, r10
    r8 = v14407;

    // 0x1406ae4b7: xor r8, rdi
    r8 = v14516;

    // 0x1406ae4be: mov rcx, r8
    rcx = v14527;

    // 0x1406ae4c5: mov r9, r8
    r9 = v14527;

    // 0x1406ae4f3: imul rax, r11
    rax = t209;

    // 0x1406ae4f9: or rdi, rcx
    rdi = v14558;

    // 0x1406ae50a: mov r8, r10
    r8 = v14407;

    // 0x1406ae50d: xor r8, rdi
    r8 = v14612;

    // 0x1406ae514: mov rcx, r8
    rcx = v14623;

    // 0x1406ae51b: mov r9, r8
    r9 = v14623;

    // 0x1406ae546: mov r8, rcx
    r8 = v14684;

    // 0x1406ae55a: mov rdi, r10
    rdi = v14407;

    // 0x1406ae55d: xor rdi, rsi
    rdi = v14704;

    // 0x1406ae564: mov rcx, rdi
    rcx = v14715;

    // 0x1406ae56b: mov r9, rdi
    r9 = v14715;

    // 0x1406ae586: mov rcx, r9
    rcx = v14755;

    // 0x1406ae589: sub rcx, rax
    rcx = t210;

    // 0x1406ae596: add rsi, rcx
    rsi = t211;

    // 0x1406ae599: imul rsi, r8
    rsi = v14785;

    // 0x1406ae59d: add rsi, rax
    rsi = t212;

    // 0x1406ae5aa: mov rdi, r10
    rdi = v14407;

    // 0x1406ae5ad: xor rdi, rdx
    rdi = v14805;

    // 0x1406ae5b4: mov rcx, rdi
    rcx = v14816;

    // 0x1406ae5bb: mov rax, rdi
    rax = v14816;

    // 0x1406ae5cf: mov r9, r10
    r9 = v14407;

    // 0x1406ae5d2: mov r11, r10
    r11 = v14407;

    // 0x1406ae5d5: xor r9, r8
    r9 = v14845;

    // 0x1406ae5dc: mov rcx, r9
    rcx = v14858;

    // 0x1406ae5e3: mov r10, r9
    r10 = v14858;

    // 0x1406ae615: mov r8, r11
    r8 = v14849;

    // 0x1406ae618: xor r8, rdi
    r8 = v14925;

    // 0x1406ae61f: mov rcx, r8
    rcx = v14936;

    // 0x1406ae626: mov r9, r8
    r9 = v14936;

    // 0x1406ae64a: mov r10, qword ptr [rbp - 8]
    r10 = v12495;

    // 0x1406ae662: sub r8, rsi
    r8 = t213;

    // 0x1406ae665: imul r8, rdi
    r8 = v15016;

    // 0x1406ae669: mov rbx, r8
    rbx = v15024;

    // 0x1406ae67c: mov r8, r11
    r8 = v14849;

    // 0x1406ae67f: xor r8, rdi
    r8 = v15039;

    // 0x1406ae686: mov rcx, r8
    rcx = v15050;

    // 0x1406ae68d: mov r9, r8
    r9 = v15050;

    // 0x1406ae69e: mov rdi, r10
    rdi = v14994;

    // 0x1406ae6b9: mov r9, rdx
    r9 = v15123;

    // 0x1406ae6ca: mov r8, r11
    r8 = v14849;

    // 0x1406ae6cd: xor r8, rdi
    r8 = v15129;

    // 0x1406ae6d4: mov rcx, r8
    rcx = v15140;

    // 0x1406ae6db: mov r10, r8
    r10 = v15140;

    // 0x1406ae6e8: mov r12, r9
    r12 = v15169;

    // 0x1406ae700: mov rax, r10
    rax = v15200;

    // 0x1406ae703: sub rax, rsi
    rax = t214;

    // 0x1406ae706: sub rax, rbx
    rax = t215;

    // 0x1406ae713: mov r11, qword ptr [rbp - 0x88]
    r11 = v13030;

    // 0x1406ae71a: xor r11, r9
    r11 = v15236;

    // 0x1406ae721: mov rcx, r11
    rcx = v15247;

    // 0x1406ae728: mov rdx, r11
    rdx = v15247;

    // 0x1406ae73c: add r8, rax
    r8 = t216;

    // 0x1406ae74a: lea rax, [rbx + r8]
    rax = v15028;

    // 0x1406ae755: add rax, rsi
    rax = t217;

    // 0x1406ae762: sub r15, rax
    r15 = t218;

    // 0x1406ae770: imul r15, qword ptr [rbp - 0x10]
    r15 = v15324;

    // 0x1406ae775: sub rdx, rsi
    rdx = t219;

    // 0x1406ae778: sub rdx, rbx
    rdx = t220;

    // 0x1406ae77b: sub rdx, r8
    rdx = v15362;

    // 0x1406ae77e: sub rdx, r15
    rdx = t221;

    // 0x1406ae78b: add r9, rdx
    r9 = t222;

    // 0x1406ae798: mov r10, r14
    r10 = v13962;

    // 0x1406ae79b: mov r11, r14
    r11 = v13962;

    // 0x1406ae79e: xor r11, r12
    r11 = t223;

    // 0x1406ae7a1: imul r11, r12
    r11 = t224;

    // 0x1406ae7a5: mov rcx, r11
    rcx = v15409;

    // 0x1406ae7a8: shr rcx, 0x3c
    rcx = t225;

    // 0x1406ae7ac: mov rdx, r11
    rdx = v15409;

    // 0x1406ae7af: shr rdx, 0x20
    rdx = t226;

    // 0x1406ae7b3: shr rdx, cl
    rdx = t227;

    // 0x1406ae7c0: mov rax, r14
    rax = v13962;

    // 0x1406ae7c3: xor rax, rbx
    rax = t228;

    // 0x1406ae7c6: imul rax, rbx
    rax = t229;

    // 0x1406ae7ca: mov rcx, rax
    rcx = v15449;

    // 0x1406ae7cd: shr rcx, 0x3c
    rcx = t230;

    // 0x1406ae7d1: mov r14, rax
    r14 = v15449;

    // 0x1406ae7d4: shr r14, 0x20
    r14 = t231;

    // 0x1406ae7d8: shr r14, cl
    r14 = t232;

    // 0x1406ae7db: xor rdx, r11
    rdx = t233;

    // 0x1406ae7de: imul rdx, r12
    rdx = t234;

    // 0x1406ae7e2: xor r14, rax
    r14 = t235;

    // 0x1406ae7e5: imul r14, rbx
    r14 = t236;

    // 0x1406ae7e9: mov rax, qword ptr [rbp - 0x38]
    rax = v13536;

    // 0x1406ae7ed: mov rbx, qword ptr [rbp - 0x30]
    rbx = v12476;

    // 0x1406ae7f7: imul r9, rax
    r9 = v15388;

    // 0x1406ae7fb: xor r14, rdx
    r14 = t237;

    // 0x1406ae80d: sete cl
    rcx = t238;

    // 0x1406ae810: mov edi, ecx
    rdi = t239;

    // 0x1406ae81f: mov r14, r10
    r14 = v15398;

    // 0x1406ae822: xor r10, rax
    r10 = t240;

    // 0x1406ae825: imul r10, rax
    r10 = t241;

    // 0x1406ae829: mov rcx, r10
    rcx = v15573;

    // 0x1406ae82c: shr rcx, 0x3c
    rcx = t242;

    // 0x1406ae830: mov r11, r10
    r11 = v15573;

    // 0x1406ae833: shr r11, 0x20
    r11 = t243;

    // 0x1406ae837: shr r11, cl
    r11 = t244;

    // 0x1406ae83a: xor r11, r10
    r11 = t245;

    // 0x1406ae83d: imul r11, rax
    r11 = t246;

    // 0x1406ae841: mov eax, edi
    rax = t239;

    // 0x1406ae843: and eax, ebx
    rax = t247;

    // 0x1406ae845: xor r11, rdx
    r11 = t248;

    // 0x1406ae857: sete bl
    rbx = t249;

    // 0x1406ae864: mov r11, r14
    r11 = v15564;

    // 0x1406ae867: mov rdi, r14
    rdi = v15564;

    // 0x1406ae86a: xor r11, r10
    r11 = t250;

    // 0x1406ae86d: imul r11, r10
    r11 = t251;

    // 0x1406ae871: mov rcx, r11
    rcx = v15662;

    // 0x1406ae874: shr rcx, 0x3c
    rcx = t252;

    // 0x1406ae878: mov r14, r11
    r14 = v15662;

    // 0x1406ae87b: shr r14, 0x20
    r14 = t253;

    // 0x1406ae87f: shr r14, cl
    r14 = t254;

    // 0x1406ae882: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13897;

    // 0x1406ae886: mov r12, qword ptr [rbp - 0x18]
    r12 = v14249;

    // 0x1406ae88a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v14230;

    // 0x1406ae896: xor r14, r11
    r14 = t255;

    // 0x1406ae899: imul r14, r10
    r14 = t256;

    // 0x1406ae89d: xor r14, rdx
    r14 = t257;

    // 0x1406ae8b0: sete r11b
    r11 = t258;

    // 0x1406ae8b4: mov ecx, ebx
    rcx = t259;

    // 0x1406ae8b6: and ecx, r11d
    rcx = t260;

    // 0x1406ae8b9: and ecx, eax
    rcx = t261;

    // 0x1406ae8bb: mov r12, rcx
    r12 = v15757;

    // 0x1406ae8c8: xor rdi, rax
    rdi = t262;

    // 0x1406ae8cb: imul rdi, rax
    rdi = t263;

    // 0x1406ae8cf: mov rcx, rdi
    rcx = v15775;

    // 0x1406ae8d2: shr rcx, 0x3c
    rcx = t264;

    // 0x1406ae8d6: mov r14, rdi
    r14 = v15775;

    // 0x1406ae8d9: shr r14, 0x20
    r14 = t265;

    // 0x1406ae8dd: shr r14, cl
    r14 = t266;

    // 0x1406ae8e0: xor r14, rdi
    r14 = t267;

    // 0x1406ae8e3: imul r14, rax
    r14 = t268;

    // 0x1406ae8e7: xor r14, rdx
    r14 = t269;

    // 0x1406ae8ea: sub r14, rsi
    r14 = t270;

    // 0x1406ae8ed: sub r14, qword ptr [rbp - 0x98]
    r14 = t271;

    // 0x1406ae8f4: sub r14, r8
    r14 = v15830;

    // 0x1406ae8f7: sub r14, r15
    r14 = t272;

    // 0x1406ae8fa: sub r14, r9
    r14 = t273;

    // 0x1406ae907: add rax, r14
    rax = t274;

    // 0x1406ae90a: add rsi, qword ptr [rbp - 0x90]
    rsi = t275;

    // 0x1406ae911: add rsi, qword ptr [rbp - 0xa0]
    rsi = t276;

    // 0x1406ae918: add rsi, r15
    rsi = t277;

    // 0x1406ae91b: add rsi, r9
    rsi = t278;

    // 0x1406ae928: add rcx, rsi
    rcx = t279;

    // 0x1406ae92b: imul rax, r12
    rax = t280;

    // 0x1406ae92f: mov r15, r12
    r15 = v15764;

    // 0x1406ae932: add rcx, rax
    rcx = t281;

    // 0x1406ae935: mov r14, rcx
    r14 = v15920;

    // 0x1406ae93c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v12427;

    // 0x1406ae952: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12525;

    // 0x1406ae956: or rdx, rax
    rdx = v15949;

    // 0x1406ae959: or rdx, qword ptr [rbp - 8]
    rdx = v15169;

    // 0x1406ae96b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v12726;

    // 0x1406ae972: lea rdi, [rsi + rax]
    rdi = t282;

    // 0x1406ae984: imul rdx, rsi
    rdx = t283;

    // 0x1406ae98b: mov r13, r8
    r13 = v15941;

    // 0x1406ae994: mov r9, qword ptr [rbp - 0x78]
    r9 = v13760;

    // 0x1406ae99b: sub rax, rdi
    rax = v15994;

    // 0x1406ae99e: add rdx, rax
    rdx = t284;

    // 0x1406ae9a1: add r9, rax
    r9 = v16038;

    // 0x1406ae9a4: add rax, rsi
    rax = t285;

    // 0x1406ae9a7: mov r10, qword ptr [rbp - 0x10]
    r10 = v13809;

    // 0x1406ae9ab: imul rdx, r10
    rdx = v16046;

    // 0x1406ae9af: sub r9, rdx
    r9 = t286;

    // 0x1406ae9b2: sub rax, rdx
    rax = t287;

    // 0x1406ae9b5: add rdx, rdi
    rdx = v16072;

    // 0x1406ae9b8: mov r8, qword ptr [rbp - 0x38]
    r8 = v15504;

    // 0x1406ae9bc: imul r9, r8
    r9 = v16076;

    // 0x1406ae9c0: sub rax, r9
    rax = t288;

    // 0x1406ae9c3: add rdx, r9
    rdx = t289;

    // 0x1406ae9d0: add rcx, rdx
    rcx = t290;

    // 0x1406ae9d3: imul rax, r12
    rax = t291;

    // 0x1406ae9d7: add rcx, rax
    rcx = t292;

    // 0x1406ae9da: mov r12, qword ptr [rbp - 0xb0]
    r12 = v12365;

    // 0x1406ae9f4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12765;

    // 0x1406ae9f8: and rax, rsi
    rax = t293;

    // 0x1406ae9fb: add rax, rax
    rax = t294;

    // 0x1406aea08: add rcx, rsi
    rcx = t295;

    // 0x1406aea0b: mov rdx, rcx
    rdx = v16189;

    // 0x1406aea0e: sub rcx, rax
    rcx = t296;

    // 0x1406aea1b: mov r9, rsi
    r9 = v16170;

    // 0x1406aea1e: and r9, r14
    r9 = t297;

    // 0x1406aea21: and rdx, r14
    rdx = t298;

    // 0x1406aea24: mov rax, rsi
    rax = v16170;

    // 0x1406aea27: shr rax, 0x26
    rax = t299;

    // 0x1406aea2b: shr rsi, 0x25
    rsi = t300;

    // 0x1406aea2f: and esi, 0x3ca1a4d
    rsi = t301;

    // 0x1406aea38: adc eax, 0
    rax = t302;

    // 0x1406aea3b: and rcx, r14
    rcx = t303;

    // 0x1406aea41: sbb eax, esi
    rax = t304;

    // 0x1406aea43: add eax, 0x3e50d26
    rax = t305;

    // 0x1406aea48: shl rax, 0x26
    rax = t306;

    // 0x1406aea4c: or rax, rcx
    rax = t307;

    // 0x1406aea4f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v13499;

    // 0x1406aea56: or rcx, qword ptr [rbp - 0xf8]
    rcx = v13388;

    // 0x1406aea5d: mov rdi, qword ptr [rbp - 0x158]
    rdi = v12446;

    // 0x1406aea68: or rdi, r15
    rdi = v15918;

    // 0x1406aea6b: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13277;

    // 0x1406aea72: or rsi, rdi
    rsi = v16335;

    // 0x1406aea75: or rsi, rcx
    rsi = v16344;

    // 0x1406aea78: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12739;

    // 0x1406aea7f: sub rcx, rax
    rcx = t308;

    // 0x1406aea82: imul rcx, rsi
    rcx = t309;

    // 0x1406aea86: add rcx, rax
    rcx = t310;

    // 0x1406aea8e: mov r9, r10
    r9 = v16070;

    // 0x1406aea91: or r9, r15
    r9 = t311;

    // 0x1406aea94: or r9, qword ptr [rbp - 0x40]
    r9 = v16393;

    // 0x1406aea98: or r9, r8
    r9 = t312;

    // 0x1406aea9b: mov r15, r8
    r15 = v16100;

    // 0x1406aeaa8: imul rax, r9
    rax = t313;

    // 0x1406aeab6: add rcx, rax
    rcx = t314;

    // 0x1406aeab9: imul rcx, qword ptr [rbp - 0x140]
    rcx = t315;

    // 0x1406aeac6: and ebx, dword ptr [rbp - 0x44]
    rbx = t316;

    // 0x1406aeac9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12476;

    // 0x1406aeacd: and r11d, ecx
    r11 = t317;

    // 0x1406aead0: and ebx, r11d
    rbx = t318;

    // 0x1406aead3: mov r11, r13
    r11 = v16012;

    // 0x1406aeadb: or ebx, eax
    rbx = t319;

    // 0x1406aeae3: or ecx, ebx
    rcx = t320;

    // 0x1406aeae5: mov rbx, qword ptr [rbp - 0x148]
    rbx = v12806;

    // 0x1406aeaec: mov r10, rbx
    r10 = v16514;

    // 0x1406aeaf3: mov r13, qword ptr [rbp - 0x150]
    r13 = v12793;

    // 0x1406aeafa: mov rax, r13
    rax = v16522;

    // 0x1406aeb00: mov rcx, rdx
    rcx = v16527;

    // 0x1406aeb03: or rcx, r10
    rcx = v16518;

    // 0x1406aeb25: add rdx, r10
    rdx = v16548;

    // 0x1406aeb28: add rdx, rcx
    rdx = v16542;

    // 0x1406aeb2b: add rax, r13
    rax = v16522;

    // 0x1406aeb41: mov r8, qword ptr [rbp - 0x78]
    r8 = v13760;

    // 0x1406aeb45: mov rax, r8
    rax = v16611;

    // 0x1406aeb59: mov rcx, r8
    rcx = v16611;

    // 0x1406aeb63: or rcx, rax
    rcx = v16658;

    // 0x1406aeb66: mov rax, qword ptr [rbp - 0x160]
    rax = v12819;

    // 0x1406aeb6d: sub rax, rcx
    rax = v16672;

    // 0x1406aeb70: imul rax, rsi
    rax = t321;

    // 0x1406aeb74: add rax, rcx
    rax = v16682;

    // 0x1406aeb89: add rax, qword ptr [rbp - 0x60]
    rax = v16705;

    // 0x1406aeb97: mov r14, qword ptr [rbp - 0x70]
    r14 = v12780;

    // 0x1406aeba2: imul rax, r9
    rax = t322;

    // 0x1406aebc1: add rdx, rax
    rdx = t323;

    // 0x1406aebcc: mov rcx, qword ptr [rbp - 0x168]
    rcx = v12845;

    // 0x1406aebd3: sub rcx, qword ptr [rbp - 0x128]
    rcx = t324;

    // 0x1406aebe4: add rax, rcx
    rax = t325;

    // 0x1406aebe7: imul rax, rsi
    rax = t326;

    // 0x1406aebeb: add rax, qword ptr [rbp - 0x138]
    rax = t327;

    // 0x1406aebfa: or rdi, qword ptr [rbp - 0x18]
    rdi = v16335;

    // 0x1406aebfe: or rdi, r15
    rdi = t328;

    // 0x1406aec0b: imul rax, rdi
    rax = t329;

    // 0x1406aec19: add rcx, rax
    rcx = t330;

    // 0x1406aec1c: imul rcx, qword ptr [rbp - 0x170]
    rcx = t331;

    // 0x1406aec2c: mov rax, r11
    rax = v16473;

    // 0x1406aec33: mov rcx, rax
    rcx = v16867;

    // 0x1406aec36: mov r8, qword ptr [rbp - 0x58]
    r8 = v12415;

    // 0x1406aec3a: mov rax, r8
    rax = v16877;

    // 0x1406aec3d: and rax, 0xffffffffffffff00
    rax = t332;

    // 0x1406aec47: or r9, rax
    r9 = t333;

    // 0x1406aec54: mov r13, qword ptr [rbp - 0x88]
    r13 = v13030;

    // 0x1406aec5b: mov rdi, r13
    rdi = v16899;

    // 0x1406aec5e: xor rdi, rsi
    rdi = v16897;

    // 0x1406aec65: mov rcx, rdi
    rcx = v16910;

    // 0x1406aec6c: mov r10, rdi
    r10 = v16910;

    // 0x1406aec73: shr r10, cl
    r10 = v16925;

    // 0x1406aec80: imul rdx, r9
    rdx = t334;

    // 0x1406aec8e: xor r13, r9
    r13 = v16945;

    // 0x1406aec95: mov rcx, r13
    rcx = v16954;

    // 0x1406aec9c: mov rbx, r13
    rbx = v16954;

    // 0x1406aeca3: shr rbx, cl
    rbx = v16969;

    // 0x1406aecb6: mov rsi, r8
    rsi = v16877;

    // 0x1406aecb9: sub rdx, r8
    rdx = t335;

    // 0x1406aecbc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13809;

    // 0x1406aecc0: imul rdx, rdi
    rdx = v17014;

    // 0x1406aecd0: sub rax, r8
    rax = t336;

    // 0x1406aecd3: sub rax, rdx
    rax = t337;

    // 0x1406aecd6: add rax, rcx
    rax = t338;

    // 0x1406aecd9: imul rax, r15
    rax = v17061;

    // 0x1406aecdd: add rax, rdx
    rax = t339;

    // 0x1406aece0: add rsi, rax
    rsi = t340;

    // 0x1406aece3: neg rax
    rax = t341;

    // 0x1406aece6: mov r11, qword ptr [rbp - 0x20]
    r11 = v15918;

    // 0x1406aecea: imul rax, r11
    rax = t342;

    // 0x1406aecee: add rax, rsi
    rax = t343;

    // 0x1406aed03: imul rax, qword ptr [rbp - 0x118]
    rax = t344;

    // 0x1406aed0b: add rax, qword ptr [rbp - 0x80]
    rax = t345;

    // 0x1406aed0f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v13866;

    // 0x1406aed16: imul rcx, r15
    rcx = v17136;

    // 0x1406aed1a: add rax, rcx
    rax = t346;

    // 0x1406aed1d: mov rdx, rcx
    rdx = v17138;

    // 0x1406aed20: mov rcx, qword ptr [rbp - 0x120]
    rcx = v13843;

    // 0x1406aed27: sub rcx, rdx
    rcx = t347;

    // 0x1406aed2a: imul rcx, r11
    rcx = t348;

    // 0x1406aed2e: add rcx, rax
    rcx = t349;

    // 0x1406aed43: add rax, qword ptr [rbp - 0xf0]
    rax = t350;

    // 0x1406aed4a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v14385;

    // 0x1406aed51: imul rax, rsi
    rax = t351;

    // 0x1406aed55: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v14755;

    // 0x1406aed5c: sub rdx, rax
    rdx = t352;

    // 0x1406aed69: add rcx, rdx
    rcx = t353;

    // 0x1406aed6c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v14684;

    // 0x1406aed73: imul rcx, r8
    rcx = v17213;

    // 0x1406aed77: add rcx, rax
    rcx = t354;

    // 0x1406aed84: sub rax, rcx
    rax = t355;

    // 0x1406aed87: mov r9, qword ptr [rbp - 0xc8]
    r9 = v14996;

    // 0x1406aed8e: imul rax, r9
    rax = v17237;

    // 0x1406aed92: add rax, rcx
    rax = t356;

    // 0x1406aed95: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15200;

    // 0x1406aed9c: sub rdx, rax
    rdx = t357;

    // 0x1406aeda9: add rcx, rdx
    rcx = t358;

    // 0x1406aedac: mov r10, qword ptr [rbp - 8]
    r10 = v15169;

    // 0x1406aedb4: add rcx, rax
    rcx = v17251;

    // 0x1406aedc1: sub rax, rcx
    rax = t359;

    // 0x1406aedc4: add rcx, qword ptr [rbp - 0x90]
    rcx = t360;

    // 0x1406aedd5: add rdx, rcx
    rdx = t361;

    // 0x1406aedd8: imul rax, rdi
    rax = v17295;

    // 0x1406aeddc: add rdx, rax
    rdx = t362;

    // 0x1406aede7: mov rcx, r8
    rcx = v17221;

    // 0x1406aedea: or rcx, rsi
    rcx = t363;

    // 0x1406aedf7: imul rax, rcx
    rax = t364;

    // 0x1406aedfb: or r10, r9
    r10 = v17245;

    // 0x1406aee08: imul rdx, rcx
    rdx = t365;

    // 0x1406aee16: add rcx, rdx
    rcx = t366;

    // 0x1406aee19: imul rcx, r10
    rcx = v17374;

    // 0x1406aee1d: sub rdx, rcx
    rdx = t367;

    // 0x1406aee2a: add rsi, rdx
    rsi = t368;

    // 0x1406aee2d: imul rsi, rdi
    rsi = v17396;

    // 0x1406aee31: sub rdx, rsi
    rdx = t369;

    // 0x1406aee3e: add rdi, rdx
    rdi = t370;

    // 0x1406aee41: imul rdi, r15
    rdi = v17418;

    // 0x1406aee45: sub rdx, rdi
    rdx = t371;

    // 0x1406aee52: add r9, rdx
    r9 = t372;

    // 0x1406aee55: imul r9, r11
    r9 = t373;

    // 0x1406aee59: add rax, r14
    rax = t374;

    // 0x1406aee5c: add rax, rcx
    rax = t375;

    // 0x1406aee5f: add rax, rsi
    rax = t376;

    // 0x1406aee62: add rax, rdi
    rax = t377;

    // 0x1406aee65: add rax, r9
    rax = t378;

    // 0x1406aee72: add rcx, rax
    rcx = t379;

    // 0x1406aee75: add rcx, qword ptr [rbp - 0x28]
    rcx = t380;

    // 0x1406aee80: pop rbp
    rbp = v12375;

    // 0x140432358: mov rsp, r12
    rsp = v16144;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16136;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16372;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10231;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v16432;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9717;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16686;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16751;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10414;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16794;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11020;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16843;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v17103;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17166;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v17542;

    // 0x14014ff7b: mov rax, rcx
    rax = v17536;

    // 0x14014ff88: mov r10, rsi
    r10 = v17670;

    // 0x14014ff8b: imul r10, r8
    r10 = t381;

    // 0x14014ff8f: mov rbx, r10
    rbx = v17678;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t382;

    // 0x14014ff96: mov rcx, r10
    rcx = v17678;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t383;

    // 0x14014ff9d: shr rbx, cl
    rbx = t384;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v17592;

    // 0x14014ffa3: xor rbx, r10
    rbx = t385;

    // 0x14014ffa6: imul rbx, r8
    rbx = t386;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t387;

    // 0x14014ffad: shl rax, 0x30
    rax = t388;

    // 0x14014ffb1: or rax, r9
    rax = t389;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t390;

    // 0x14014ffc9: neg rcx
    rcx = t391;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t392;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t393;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t394;

    // 0x14014fff8: imul rdx, rbx
    rdx = t395;

    // 0x140150003: sub r9, rdx
    r9 = t396;

    // 0x140150006: mov rdx, rax
    rdx = v17734;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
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
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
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
    *(uint8_t*)0x7fff001fee97 = t411;
    *(uint8_t*)0x7fff001fee96 = t412;
    *(uint8_t*)0x7fff001fee95 = t413;
    *(uint8_t*)0x7fff001fee94 = t414;
    *(uint8_t*)0x7fff001fee93 = t415;
    *(uint8_t*)0x7fff001fee92 = t416;
    *(uint8_t*)0x7fff001fee91 = t417;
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
    *(uint8_t*)0x7fff001feecf = t418;
    *(uint8_t*)0x7fff001feece = t419;
    *(uint8_t*)0x7fff001feecd = t420;
    *(uint8_t*)0x7fff001feecc = t421;
    *(uint8_t*)0x7fff001feecb = t422;
    *(uint8_t*)0x7fff001feeca = t423;
    *(uint8_t*)0x7fff001feec9 = t424;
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
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t432;
    *(uint8_t*)0x7fff001fef2e = t433;
    *(uint8_t*)0x7fff001fef2d = t434;
    *(uint8_t*)0x7fff001fef2c = t435;
    *(uint8_t*)0x7fff001fef2b = t436;
    *(uint8_t*)0x7fff001fef2a = t437;
    *(uint8_t*)0x7fff001fef29 = t438;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t439;
    *(uint8_t*)0x7fff001fef3e = t440;
    *(uint8_t*)0x7fff001fef3d = t441;
    *(uint8_t*)0x7fff001fef3c = t442;
    *(uint8_t*)0x7fff001fef3b = t443;
    *(uint8_t*)0x7fff001fef3a = t444;
    *(uint8_t*)0x7fff001fef39 = t445;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t446;
    *(uint8_t*)0x7fff001fef46 = t447;
    *(uint8_t*)0x7fff001fef45 = t448;
    *(uint8_t*)0x7fff001fef44 = t449;
    *(uint8_t*)0x7fff001fef43 = t450;
    *(uint8_t*)0x7fff001fef42 = t451;
    *(uint8_t*)0x7fff001fef41 = t452;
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
    *(uint8_t*)0x7fff001fef67 = t453;
    *(uint8_t*)0x7fff001fef66 = t454;
    *(uint8_t*)0x7fff001fef65 = t455;
    *(uint8_t*)0x7fff001fef64 = t456;
    *(uint8_t*)0x7fff001fef63 = t457;
    *(uint8_t*)0x7fff001fef62 = t458;
    *(uint8_t*)0x7fff001fef61 = t459;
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
    *(uint8_t*)0x7fff001fef97 = t460;
    *(uint8_t*)0x7fff001fef96 = t461;
    *(uint8_t*)0x7fff001fef95 = t462;
    *(uint8_t*)0x7fff001fef94 = t463;
    *(uint8_t*)0x7fff001fef93 = t464;
    *(uint8_t*)0x7fff001fef92 = t465;
    *(uint8_t*)0x7fff001fef91 = t466;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t467;
    *(uint8_t*)0x7fff001fef9e = t468;
    *(uint8_t*)0x7fff001fef9d = t469;
    *(uint8_t*)0x7fff001fef9c = t470;
    *(uint8_t*)0x7fff001fef9b = t471;
    *(uint8_t*)0x7fff001fef9a = t472;
    *(uint8_t*)0x7fff001fef99 = t473;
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
    *(uint8_t*)0x7fff001fefb7 = t474;
    *(uint8_t*)0x7fff001fefb6 = t475;
    *(uint8_t*)0x7fff001fefb5 = t476;
    *(uint8_t*)0x7fff001fefb4 = t477;
    *(uint8_t*)0x7fff001fefb3 = t478;
    *(uint8_t*)0x7fff001fefb2 = t479;
    *(uint8_t*)0x7fff001fefb1 = t480;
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

    // 0x1403c1d1f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14130e8b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14130e8c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e503d2: push rbp
    *(uint8_t*)0x7fff001fee37 = t453;
    *(uint8_t*)0x7fff001fee36 = t454;
    *(uint8_t*)0x7fff001fee35 = t455;
    *(uint8_t*)0x7fff001fee34 = t456;
    *(uint8_t*)0x7fff001fee33 = t457;
    *(uint8_t*)0x7fff001fee32 = t458;
    *(uint8_t*)0x7fff001fee31 = t459;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e50404: cmp r10, rax
    *(bytes<0>*)<sym> = 0x72324b0c655e34d1;

    // 0x140e50417: cmp r10, rax
    *(bytes<0>*)<sym> = 0x72324b0c655e34d2;

    // 0x140e5041e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2836;

    // 0x140e50440: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140e5044e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2894;

    // 0x140e5045f: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2916;

    // 0x140e50472: cmp edi, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5047a: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e50492: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3010;

    // 0x140e504aa: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3039;

    // 0x140e504ca: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t481;
    *(uint8_t*)0x7fff001fec8e = t482;
    *(uint8_t*)0x7fff001fec8d = t483;
    *(uint8_t*)0x7fff001fec8c = t484;
    *(uint8_t*)0x7fff001fec8b = t485;
    *(uint8_t*)0x7fff001fec8a = t486;
    *(uint8_t*)0x7fff001fec89 = t487;
    *(uint64_t*)0x7fff001fec88 = v3065;

    // 0x140e504d5: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3084;

    // 0x140e504e1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t488;
    *(uint8_t*)0x7fff001fed86 = t489;
    *(uint8_t*)0x7fff001fed85 = t490;
    *(uint8_t*)0x7fff001fed84 = t491;
    *(uint8_t*)0x7fff001fed83 = t492;
    *(uint8_t*)0x7fff001fed82 = t493;
    *(uint8_t*)0x7fff001fed81 = t494;
    *(uint64_t*)0x7fff001fed80 = v3097;

    // 0x140e504ed: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t495;
    *(uint8_t*)0x7fff001fed56 = t496;
    *(uint8_t*)0x7fff001fed55 = t497;
    *(uint8_t*)0x7fff001fed54 = t498;
    *(uint8_t*)0x7fff001fed53 = t499;
    *(uint8_t*)0x7fff001fed52 = t500;
    *(uint8_t*)0x7fff001fed51 = t501;
    *(uint64_t*)0x7fff001fed50 = v3110;

    // 0x140e504f9: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3123;

    // 0x140e50508: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t502;
    *(uint8_t*)0x7fff001fecce = t503;
    *(uint8_t*)0x7fff001feccd = t504;
    *(uint8_t*)0x7fff001feccc = t505;
    *(uint8_t*)0x7fff001feccb = t506;
    *(uint8_t*)0x7fff001fecca = t507;
    *(uint8_t*)0x7fff001fecc9 = t508;
    *(uint64_t*)0x7fff001fecc8 = v3136;

    // 0x140e50517: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3149;

    // 0x140e50523: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3162;

    // 0x140e50532: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3175;

    // 0x140e50541: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3188;

    // 0x140e50550: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t509;
    *(uint8_t*)0x7fff001fec9e = t510;
    *(uint8_t*)0x7fff001fec9d = t511;
    *(uint8_t*)0x7fff001fec9c = t512;
    *(uint8_t*)0x7fff001fec9b = t513;
    *(uint8_t*)0x7fff001fec9a = t514;
    *(uint8_t*)0x7fff001fec99 = t515;
    *(uint64_t*)0x7fff001fec98 = v3201;

    // 0x140e5055f: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t516;
    *(uint8_t*)0x7fff001fec86 = t517;
    *(uint8_t*)0x7fff001fec85 = t518;
    *(uint8_t*)0x7fff001fec84 = t519;
    *(uint8_t*)0x7fff001fec83 = t520;
    *(uint8_t*)0x7fff001fec82 = t521;
    *(uint8_t*)0x7fff001fec81 = t522;
    *(uint64_t*)0x7fff001fec80 = v3214;

    // 0x140e5056e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t523;
    *(uint8_t*)0x7fff001fec7e = t524;
    *(uint8_t*)0x7fff001fec7d = t525;
    *(uint8_t*)0x7fff001fec7c = t526;
    *(uint8_t*)0x7fff001fec7b = t527;
    *(uint8_t*)0x7fff001fec7a = t528;
    *(uint8_t*)0x7fff001fec79 = t529;
    *(uint64_t*)0x7fff001fec78 = v3227;

    // 0x140e5057d: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t530;
    *(uint8_t*)0x7fff001fec76 = t531;
    *(uint8_t*)0x7fff001fec75 = t532;
    *(uint8_t*)0x7fff001fec74 = t533;
    *(uint8_t*)0x7fff001fec73 = t534;
    *(uint8_t*)0x7fff001fec72 = t535;
    *(uint8_t*)0x7fff001fec71 = t536;
    *(uint64_t*)0x7fff001fec70 = v3240;

    // 0x140e5058c: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t537;
    *(uint8_t*)0x7fff001fec6e = t538;
    *(uint8_t*)0x7fff001fec6d = t539;
    *(uint8_t*)0x7fff001fec6c = t540;
    *(uint8_t*)0x7fff001fec6b = t541;
    *(uint8_t*)0x7fff001fec6a = t542;
    *(uint8_t*)0x7fff001fec69 = t543;
    *(uint64_t*)0x7fff001fec68 = v3253;

    // 0x140e50643: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3383;

    // 0x140e50668: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3478;

    // 0x140e50672: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t544;
    *(uint8_t*)0x7fff001fecde = t545;
    *(uint8_t*)0x7fff001fecdd = t546;
    *(uint8_t*)0x7fff001fecdc = t547;
    *(uint8_t*)0x7fff001fecdb = t548;
    *(uint8_t*)0x7fff001fecda = t549;
    *(uint8_t*)0x7fff001fecd9 = t550;
    *(uint64_t*)0x7fff001fecd8 = v3493;

    // 0x140e50686: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3514;

    // 0x140e506a9: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0xd3;
    *(uint8_t*)0x7fff001feca6 = 0xa6;
    *(uint8_t*)0x7fff001feca5 = 0x5f;
    *(uint8_t*)0x7fff001feca4 = 0x9e;
    *(uint8_t*)0x7fff001feca3 = 0x75;
    *(uint8_t*)0x7fff001feca2 = 0xed;
    *(uint8_t*)0x7fff001feca1 = 0xfa;
    *(uint64_t*)0x7fff001feca0 = v3567;

    // 0x140e506f3: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3654;

    // 0x140e50726: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3714;

    // 0x140e50803: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5082d: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140e50837: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5084e: cmp r9w, 9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5085a: test r11d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e50871: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e508b2: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4261;

    // 0x140e508df: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e50900: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4307;

    // 0x140e50929: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0x503;

    // 0x140e50943: test r14d, r14d
    *(bytes<0>*)<sym> = 0x5;

    // 0x140e50956: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x3;

    // 0x140e509e4: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4543;

    // 0x140e50a7a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4897;

    // 0x140e50aae: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4971;

    // 0x140e50abf: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x140e50b59: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e50b71: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5046;

    // 0x140e50ba0: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5157;

    // 0x140e50bb1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e50bfd: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e50c04: mov dword ptr [rbp - 0x104], edi
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x140e50c2c: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5400;

    // 0x140e50c5a: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v5451;

    // 0x140e50d48: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v5743;

    // 0x140e50d5f: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140e50d69: mov dword ptr [rbp - 0x7c], edx
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140e50d80: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v5818;

    // 0x140e50d9a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5831;

    // 0x140e50da7: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v5866;

    // 0x140e50def: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v5953;

    // 0x140e50e27: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v6017;

    // 0x140e50e72: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v6114;

    // 0x140e50ea4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6171;

    // 0x140e50eb9: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6186;

    // 0x140e50edd: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6233;

    // 0x140e50ee1: mov dword ptr [rbp - 0x108], edx
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x140e50eff: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6280;

    // 0x140e50f1b: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v6315;

    // 0x140e50f2a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6345;

    // 0x140e50f35: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v6360;

    // 0x140e50faf: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6499;

    // 0x140e50fc7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x20deaf0380b3e01a;

    // 0x140e5100b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x65a7c020b94f0778;

    // 0x140e5104d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfe4ce46f6b24bbf1;

    // 0x140e51062: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6695;

    // 0x140e510ae: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v6781;

    // 0x140e51120: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v6948;

    // 0x140e511a9: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v7085;

    // 0x140e511cf: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v7042;

    // 0x140e51202: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v7235;

    // 0x140e5126c: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6946;

    // 0x140e5127a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t551;
    *(uint8_t*)0x7fff001fed66 = t552;
    *(uint8_t*)0x7fff001fed65 = t553;
    *(uint8_t*)0x7fff001fed64 = t554;
    *(uint8_t*)0x7fff001fed63 = t555;
    *(uint8_t*)0x7fff001fed62 = t556;
    *(uint8_t*)0x7fff001fed61 = t557;
    *(uint64_t*)0x7fff001fed60 = v7451;

    // 0x140e512cc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t558;
    *(uint8_t*)0x7fff001fed56 = t559;
    *(uint8_t*)0x7fff001fed55 = t560;
    *(uint8_t*)0x7fff001fed54 = t561;
    *(uint8_t*)0x7fff001fed53 = t562;
    *(uint8_t*)0x7fff001fed52 = t563;
    *(uint8_t*)0x7fff001fed51 = t564;
    *(uint64_t*)0x7fff001fed50 = v7542;

    // 0x140e513c8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd72906839af2215a;

    // 0x140e51403: cmp edx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = 0x1b;

    // 0x140e5141e: cmp edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e51478: cmp eax, 0x1b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5148d: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5155e: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v8270;

    // 0x140e51584: cmp dword ptr [rbp - 0x7c], ebx
    *(bytes<0>*)<sym> = 0xf83c4268;

    // 0x140e515a1: cmp dword ptr [rbp - 0x90], r12d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140e515ac: test r15d, r15d
    *(bytes<0>*)<sym> = 0x2;

    // 0x140e5164d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8668;

    // 0x140e51658: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v8690;

    // 0x140e51704: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v8861;

    // 0x140e51781: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t565;
    *(uint8_t*)0x7fff001fed96 = t566;
    *(uint8_t*)0x7fff001fed95 = t567;
    *(uint8_t*)0x7fff001fed94 = t568;
    *(uint8_t*)0x7fff001fed93 = t569;
    *(uint8_t*)0x7fff001fed92 = t570;
    *(uint8_t*)0x7fff001fed91 = t571;
    *(uint64_t*)0x7fff001fed90 = v9089;

    // 0x140e5178f: mov r11d, esi
    *(bytes<0>*)<sym> = t572;

    // 0x140e51797: and r11d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x140e517a0: mov eax, esi
    *(bytes<0>*)<sym> = t572;

    // 0x140e517a2: and eax, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x140e517a5: add eax, eax
    *(bytes<0>*)<sym> = t575;

    // 0x140e517a7: add r14d, esi
    *(bytes<0>*)<sym> = t576;

    // 0x140e517aa: and r14d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x140e517ad: neg eax
    *(bytes<0>*)<sym> = t578;

    // 0x140e517af: add eax, esi
    *(bytes<0>*)<sym> = t579;

    // 0x140e517b1: add eax, 0xebfa7cd
    *(bytes<0>*)<sym> = t580;

    // 0x140e517b6: and eax, edi
    *(bytes<0>*)<sym> = t581;

    // 0x140e517bf: mov edx, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x140e517c1: and edx, edi
    *(bytes<0>*)<sym> = t583;

    // 0x140e517d0: and r10d, 0x16474942
    *(bytes<0>*)<sym> = t584;

    // 0x140e517d9: cmp eax, r14d
    *(bytes<0>*)<sym> = t585;

    // 0x140e517df: cmp r14d, r11d
    *(bytes<0>*)<sym> = t586;

    // 0x140e517e2: adc ecx, 0xb23a4a1
    *(bytes<0>*)<sym> = t587;

    // 0x140e517fd: mov qword ptr [r11 + rdi], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x40;
    *(uint8_t*)0x7fff001fec62 = 0x27;
    *(uint8_t*)0x7fff001fec61 = 0xc2;
    *(uint64_t*)0x7fff001fec60 = v9272;

    // 0x140e51804: sub r11d, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x140e51807: sub r11d, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x140e51814: and r14d, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x140e51817: and ecx, r9d
    *(bytes<0>*)<sym> = t591;

    // 0x140e5182c: or r10d, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x140e5182f: neg r10d
    *(bytes<0>*)<sym> = t593;

    // 0x140e51832: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t594;

    // 0x140e51840: cmp r14d, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x140e5184d: cmp ecx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x140e51867: movzx ecx, r11b
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x140e5197f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9824;

    // 0x140e51a82: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x140e51aaa: mov qword ptr [rax], rdi
    *(uint64_t*)0x7fff001fee40 = v10192;

    // 0x140e51ab4: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t599;
    *(uint8_t*)0x7fff001fee4e = t600;
    *(uint8_t*)0x7fff001fee4d = t601;
    *(uint8_t*)0x7fff001fee4c = t602;
    *(uint8_t*)0x7fff001fee4b = t603;
    *(uint8_t*)0x7fff001fee4a = t604;
    *(uint8_t*)0x7fff001fee49 = t605;
    *(uint64_t*)0x7fff001fee48 = v10205;

    // 0x140e51abf: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t606;
    *(uint8_t*)0x7fff001fee76 = t607;
    *(uint8_t*)0x7fff001fee75 = t608;
    *(uint8_t*)0x7fff001fee74 = t609;
    *(uint8_t*)0x7fff001fee73 = t610;
    *(uint8_t*)0x7fff001fee72 = t611;
    *(uint8_t*)0x7fff001fee71 = t612;
    *(uint64_t*)0x7fff001fee70 = v10218;

    // 0x140e51aca: mov qword ptr [rax + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10231;

    // 0x140e51ad5: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t613;
    *(uint8_t*)0x7fff001fee96 = t614;
    *(uint8_t*)0x7fff001fee95 = t615;
    *(uint8_t*)0x7fff001fee94 = t616;
    *(uint8_t*)0x7fff001fee93 = t617;
    *(uint8_t*)0x7fff001fee92 = t618;
    *(uint8_t*)0x7fff001fee91 = t619;
    *(uint64_t*)0x7fff001fee90 = v10244;

    // 0x140e51ad9: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t620;
    *(uint8_t*)0x7fff001feece = t621;
    *(uint8_t*)0x7fff001feecd = t622;
    *(uint8_t*)0x7fff001feecc = t623;
    *(uint8_t*)0x7fff001feecb = t624;
    *(uint8_t*)0x7fff001feeca = t625;
    *(uint8_t*)0x7fff001feec9 = t626;
    *(uint64_t*)0x7fff001feec8 = v9717;

    // 0x140e51ae0: mov qword ptr [rax + 0xe0], r11
    *(uint64_t*)0x7fff001fef20 = v9843;

    // 0x140e51aee: mov qword ptr [rax + 0xd8], rsi
    *(uint64_t*)0x7fff001fef18 = v10279;

    // 0x140e51af5: mov qword ptr [rax + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v10084;

    // 0x140e51b0e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10316;

    // 0x140e51b4b: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t627;
    *(uint8_t*)0x7fff001fef3e = t628;
    *(uint8_t*)0x7fff001fef3d = t629;
    *(uint8_t*)0x7fff001fef3c = t630;
    *(uint8_t*)0x7fff001fef3b = t631;
    *(uint8_t*)0x7fff001fef3a = t632;
    *(uint8_t*)0x7fff001fef39 = t633;
    *(uint64_t*)0x7fff001fef38 = v10414;

    // 0x140e51c04: mov qword ptr [rdi + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t634;
    *(uint8_t*)0x7fff001fef46 = t635;
    *(uint8_t*)0x7fff001fef45 = t636;
    *(uint8_t*)0x7fff001fef44 = t637;
    *(uint8_t*)0x7fff001fef43 = t638;
    *(uint8_t*)0x7fff001fef42 = t639;
    *(uint8_t*)0x7fff001fef41 = t640;
    *(uint64_t*)0x7fff001fef40 = v10664;

    // 0x140e51d1c: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t641;
    *(uint8_t*)0x7fff001fef66 = t642;
    *(uint8_t*)0x7fff001fef65 = t643;
    *(uint8_t*)0x7fff001fef64 = t644;
    *(uint8_t*)0x7fff001fef63 = t645;
    *(uint8_t*)0x7fff001fef62 = t646;
    *(uint8_t*)0x7fff001fef61 = t647;
    *(uint64_t*)0x7fff001fef60 = v11020;

    // 0x140e51de6: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t648;
    *(uint8_t*)0x7fff001fef96 = t649;
    *(uint8_t*)0x7fff001fef95 = t650;
    *(uint8_t*)0x7fff001fef94 = t651;
    *(uint8_t*)0x7fff001fef93 = t652;
    *(uint8_t*)0x7fff001fef92 = t653;
    *(uint8_t*)0x7fff001fef91 = t654;
    *(uint64_t*)0x7fff001fef90 = v11283;

    // 0x140e51e82: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11409;

    // 0x140e51e89: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11424;

    // 0x140e51e97: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11447;

    // 0x140e51ea3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11471;

    // 0x140e51f11: mov qword ptr [rax + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t655;
    *(uint8_t*)0x7fff001fef9e = t656;
    *(uint8_t*)0x7fff001fef9d = t657;
    *(uint8_t*)0x7fff001fef9c = t658;
    *(uint8_t*)0x7fff001fef9b = t659;
    *(uint8_t*)0x7fff001fef9a = t660;
    *(uint8_t*)0x7fff001fef99 = t661;
    *(uint64_t*)0x7fff001fef98 = v11595;

    // 0x140e51fe7: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t662;
    *(uint8_t*)0x7fff001fefb6 = t663;
    *(uint8_t*)0x7fff001fefb5 = t664;
    *(uint8_t*)0x7fff001fefb4 = t665;
    *(uint8_t*)0x7fff001fefb3 = t666;
    *(uint8_t*)0x7fff001fefb2 = t667;
    *(uint8_t*)0x7fff001fefb1 = t668;
    *(uint64_t*)0x7fff001fefb0 = v11898;

    // 0x140e520b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12130;

    // 0x1406addb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t669;
    *(uint8_t*)0x7fff001fee36 = t670;
    *(uint8_t*)0x7fff001fee35 = t671;
    *(uint8_t*)0x7fff001fee34 = t672;
    *(uint8_t*)0x7fff001fee33 = t673;
    *(uint8_t*)0x7fff001fee32 = t674;
    *(uint8_t*)0x7fff001fee31 = t675;
    *(uint64_t*)0x7fff001fee30 = v12375;

    // 0x1406addc1: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v12365;

    // 0x1406addee: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe2dfc77e2be89fb;

    // 0x1406addf5: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12446;

    // 0x1406ade09: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe2dfc77e2be89fc;

    // 0x1406ade1c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ced2711b85934fa;

    // 0x1406ade23: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v12495;

    // 0x1406ade33: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ced2711b85934f9;

    // 0x1406ade3a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v12525;

    // 0x1406ade44: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12476;

    // 0x1406ade71: mov r9d, edx
    *(bytes<0>*)<sym> = t676;

    // 0x1406ade74: and r9d, ebx
    *(bytes<0>*)<sym> = t677;

    // 0x1406ade77: lea edi, [rdx + 0x10]
    *(bytes<0>*)<sym> = t678;

    // 0x1406ade7a: and edi, ebx
    *(bytes<0>*)<sym> = t679;

    // 0x1406ade83: mov r11d, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x1406ade86: and r11d, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x1406ade89: cmp edi, r9d
    *(bytes<0>*)<sym> = t682;

    // 0x1406ade8c: adc r10d, 0
    *(bytes<0>*)<sym> = t683;

    // 0x1406ade90: and ebx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x1406ade9a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t685;
    *(uint8_t*)0x7fff001fedde = t686;
    *(uint8_t*)0x7fff001feddd = t687;
    *(uint8_t*)0x7fff001feddc = t688;
    *(uint8_t*)0x7fff001feddb = t689;
    *(uint8_t*)0x7fff001fedda = t690;
    *(uint8_t*)0x7fff001fedd9 = t691;
    *(uint64_t*)0x7fff001fedd8 = v12415;

    // 0x1406adea5: cmp ebx, r11d
    *(bytes<0>*)<sym> = t692;

    // 0x1406adeb6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x1;
    *(uint8_t*)0x7fff001feda6 = 0xd8;
    *(uint8_t*)0x7fff001feda5 = 0x1c;
    *(uint8_t*)0x7fff001feda4 = 0x5a;
    *(uint8_t*)0x7fff001feda3 = 0xe4;
    *(uint8_t*)0x7fff001feda2 = 0x18;
    *(uint8_t*)0x7fff001feda1 = 0x63;
    *(uint64_t*)0x7fff001feda0 = v12711;

    // 0x1406adec5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t693;
    *(uint8_t*)0x7fff001fed2e = t694;
    *(uint8_t*)0x7fff001fed2d = t695;
    *(uint8_t*)0x7fff001fed2c = t696;
    *(uint8_t*)0x7fff001fed2b = t697;
    *(uint8_t*)0x7fff001fed2a = t698;
    *(uint8_t*)0x7fff001fed29 = t699;
    *(uint64_t*)0x7fff001fed28 = v12726;

    // 0x1406aded0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t700;
    *(uint8_t*)0x7fff001fed06 = t701;
    *(uint8_t*)0x7fff001fed05 = t702;
    *(uint8_t*)0x7fff001fed04 = t703;
    *(uint8_t*)0x7fff001fed03 = t704;
    *(uint8_t*)0x7fff001fed02 = t705;
    *(uint8_t*)0x7fff001fed01 = t706;
    *(uint64_t*)0x7fff001fed00 = v12739;

    // 0x1406adedb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t707;
    *(uint8_t*)0x7fff001fecf6 = t708;
    *(uint8_t*)0x7fff001fecf5 = t709;
    *(uint8_t*)0x7fff001fecf4 = t710;
    *(uint8_t*)0x7fff001fecf3 = t711;
    *(uint8_t*)0x7fff001fecf2 = t712;
    *(uint8_t*)0x7fff001fecf1 = t713;
    *(uint64_t*)0x7fff001fecf0 = v12752;

    // 0x1406adee9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t714;
    *(uint8_t*)0x7fff001fedce = t715;
    *(uint8_t*)0x7fff001fedcd = t716;
    *(uint8_t*)0x7fff001fedcc = t717;
    *(uint8_t*)0x7fff001fedcb = t718;
    *(uint8_t*)0x7fff001fedca = t719;
    *(uint8_t*)0x7fff001fedc9 = t720;
    *(uint64_t*)0x7fff001fedc8 = v12765;

    // 0x1406adefb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v12780;

    // 0x1406adf06: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12793;

    // 0x1406adf14: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12806;

    // 0x1406adf22: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t721;
    *(uint8_t*)0x7fff001fecd6 = t722;
    *(uint8_t*)0x7fff001fecd5 = t723;
    *(uint8_t*)0x7fff001fecd4 = t724;
    *(uint8_t*)0x7fff001fecd3 = t725;
    *(uint8_t*)0x7fff001fecd2 = t726;
    *(uint8_t*)0x7fff001fecd1 = t727;
    *(uint64_t*)0x7fff001fecd0 = v12819;

    // 0x1406adf30: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12832;

    // 0x1406adf3b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t728;
    *(uint8_t*)0x7fff001fecce = t729;
    *(uint8_t*)0x7fff001feccd = t730;
    *(uint8_t*)0x7fff001feccc = t731;
    *(uint8_t*)0x7fff001feccb = t732;
    *(uint8_t*)0x7fff001fecca = t733;
    *(uint8_t*)0x7fff001fecc9 = t734;
    *(uint64_t*)0x7fff001fecc8 = v12845;

    // 0x1406adf49: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t735;
    *(uint8_t*)0x7fff001fecc6 = t736;
    *(uint8_t*)0x7fff001fecc5 = t737;
    *(uint8_t*)0x7fff001fecc4 = t738;
    *(uint8_t*)0x7fff001fecc3 = t739;
    *(uint8_t*)0x7fff001fecc2 = t740;
    *(uint8_t*)0x7fff001fecc1 = t741;
    *(uint64_t*)0x7fff001fecc0 = v12858;

    // 0x1406adf57: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t742;
    *(uint8_t*)0x7fff001fedb6 = t743;
    *(uint8_t*)0x7fff001fedb5 = t744;
    *(uint8_t*)0x7fff001fedb4 = t745;
    *(uint8_t*)0x7fff001fedb3 = t746;
    *(uint8_t*)0x7fff001fedb2 = t747;
    *(uint8_t*)0x7fff001fedb1 = t748;
    *(uint64_t*)0x7fff001fedb0 = v12871;

    // 0x1406adf5b: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x57;
    *(uint8_t*)0x7fff001fecb6 = 0x40;
    *(uint8_t*)0x7fff001fecb5 = 0x51;
    *(uint8_t*)0x7fff001fecb4 = 0xe4;
    *(uint8_t*)0x7fff001fecb3 = 0x90;
    *(uint8_t*)0x7fff001fecb2 = 0x6a;
    *(uint128_t*)0x7fff001fecb0 = 0x574051e4906ad04c;

    // 0x1406adf72: movzx edi, r9w
    *(bytes<0>*)<sym> = t749;
    *(bytes<0>*)<sym> = t750;

    // 0x1406adf9d: mov word ptr [rdi + rcx], si
    *(uint8_t*)0x7fff001fecb1 = 0x30;
    *(uint16_t*)0x7fff001fecb0 = 0x3094;

    // 0x1406adfba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12978;

    // 0x1406ae074: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xc8;
    *(uint8_t*)0x7fff001fed0e = 0xa;
    *(uint8_t*)0x7fff001fed0d = 0xd7;
    *(uint8_t*)0x7fff001fed0c = 0xbd;
    *(uint8_t*)0x7fff001fed0b = 0xbb;
    *(uint8_t*)0x7fff001fed0a = 0x4d;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v13204;

    // 0x1406ae088: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf1;
    *(uint64_t*)0x7fff001fecf8 = v13225;

    // 0x1406ae0aa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13277;

    // 0x1406ae0be: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13030;

    // 0x1406ae0ea: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v13252;

    // 0x1406ae100: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13388;

    // 0x1406ae112: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1406ae14d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ae153: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13499;

    // 0x1406ae162: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1406ae1c4: mov qword ptr [r9 + rbx], rdx
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v13610;

    // 0x1406ae245: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13760;

    // 0x1406ae24d: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v13536;

    // 0x1406ae261: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13809;

    // 0x1406ae270: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t751;
    *(uint8_t*)0x7fff001fed1e = t752;
    *(uint8_t*)0x7fff001fed1d = t753;
    *(uint8_t*)0x7fff001fed1c = t754;
    *(uint8_t*)0x7fff001fed1b = t755;
    *(uint8_t*)0x7fff001fed1a = t756;
    *(uint8_t*)0x7fff001fed19 = t757;
    *(uint64_t*)0x7fff001fed18 = v13826;

    // 0x1406ae285: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t758;
    *(uint8_t*)0x7fff001fed16 = t759;
    *(uint8_t*)0x7fff001fed15 = t760;
    *(uint8_t*)0x7fff001fed14 = t761;
    *(uint8_t*)0x7fff001fed13 = t762;
    *(uint8_t*)0x7fff001fed12 = t763;
    *(uint8_t*)0x7fff001fed11 = t764;
    *(uint64_t*)0x7fff001fed10 = v13843;

    // 0x1406ae293: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t765;
    *(uint8_t*)0x7fff001fed26 = t766;
    *(uint8_t*)0x7fff001fed25 = t767;
    *(uint8_t*)0x7fff001fed24 = t768;
    *(uint8_t*)0x7fff001fed23 = t769;
    *(uint8_t*)0x7fff001fed22 = t770;
    *(uint8_t*)0x7fff001fed21 = t771;
    *(uint64_t*)0x7fff001fed20 = v13866;

    // 0x1406ae2a5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v13897;

    // 0x1406ae2cd: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xa2;
    *(uint8_t*)0x7fff001fed8e = 0x26;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xc3;
    *(uint8_t*)0x7fff001fed8a = 0xc3;
    *(uint8_t*)0x7fff001fed89 = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v12427;

    // 0x1406ae3c9: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x2d;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x19;
    *(uint8_t*)0x7fff001fed7c = 0xe4;
    *(uint8_t*)0x7fff001fed7b = 0x8f;
    *(uint8_t*)0x7fff001fed7a = 0xb5;
    *(uint8_t*)0x7fff001fed79 = 0x50;
    *(uint64_t*)0x7fff001fed78 = v14230;

    // 0x1406ae3d7: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t772;
    *(uint8_t*)0x7fff001fee1e = t773;
    *(uint8_t*)0x7fff001fee1d = t774;
    *(uint8_t*)0x7fff001fee1c = t775;
    *(uint8_t*)0x7fff001fee1b = t776;
    *(uint8_t*)0x7fff001fee1a = t777;
    *(uint8_t*)0x7fff001fee19 = t778;
    *(uint64_t*)0x7fff001fee18 = v14249;

    // 0x1406ae3de: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t779;
    *(uint8_t*)0x7fff001fed46 = t780;
    *(uint8_t*)0x7fff001fed45 = t781;
    *(uint8_t*)0x7fff001fed44 = t782;
    *(uint8_t*)0x7fff001fed43 = t783;
    *(uint8_t*)0x7fff001fed42 = t784;
    *(uint8_t*)0x7fff001fed41 = t785;
    *(uint64_t*)0x7fff001fed40 = v14268;

    // 0x1406ae434: cmp r9, rcx
    *(bytes<0>*)<sym> = t786;

    // 0x1406ae43f: and ecx, esi
    *(bytes<0>*)<sym> = t787;

    // 0x1406ae444: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t788;
    *(uint8_t*)0x7fff001fed56 = t789;
    *(uint8_t*)0x7fff001fed55 = t790;
    *(uint8_t*)0x7fff001fed54 = t791;
    *(uint8_t*)0x7fff001fed53 = t792;
    *(uint8_t*)0x7fff001fed52 = t793;
    *(uint8_t*)0x7fff001fed51 = t794;
    *(uint64_t*)0x7fff001fed50 = v14385;

    // 0x1406ae539: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ae549: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14684;

    // 0x1406ae57f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xaf;
    *(uint8_t*)0x7fff001fed5e = 0x67;
    *(uint8_t*)0x7fff001fed5d = 0x5b;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0xf4;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0x5b;
    *(uint64_t*)0x7fff001fed58 = v14755;

    // 0x1406ae651: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14996;

    // 0x1406ae6b3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e1eeebabebdda4f;

    // 0x1406ae6eb: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15169;

    // 0x1406ae6f9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x66;
    *(uint8_t*)0x7fff001fed76 = 0xe6;
    *(uint8_t*)0x7fff001fed75 = 0x88;
    *(uint8_t*)0x7fff001fed74 = 0xdb;
    *(uint8_t*)0x7fff001fed73 = 0xc6;
    *(uint8_t*)0x7fff001fed72 = 0x3e;
    *(uint8_t*)0x7fff001fed71 = 0x46;
    *(uint64_t*)0x7fff001fed70 = v15200;

    // 0x1406ae743: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t795;
    *(uint8_t*)0x7fff001fed9e = t796;
    *(uint8_t*)0x7fff001fed9d = t797;
    *(uint8_t*)0x7fff001fed9c = t798;
    *(uint8_t*)0x7fff001fed9b = t799;
    *(uint8_t*)0x7fff001fed9a = t800;
    *(uint8_t*)0x7fff001fed99 = t801;
    *(uint64_t*)0x7fff001fed98 = v15028;

    // 0x1406ae74e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t802;
    *(uint8_t*)0x7fff001fed96 = t803;
    *(uint8_t*)0x7fff001fed95 = t804;
    *(uint8_t*)0x7fff001fed94 = t805;
    *(uint8_t*)0x7fff001fed93 = t806;
    *(uint8_t*)0x7fff001fed92 = t807;
    *(uint8_t*)0x7fff001fed91 = t808;
    *(uint64_t*)0x7fff001fed90 = v15301;

    // 0x1406ae7f3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15504;

    // 0x1406ae80a: cmp r14, rax
    *(bytes<0>*)<sym> = t809;

    // 0x1406ae810: mov edi, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x1406ae812: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t811;
    *(uint32_t*)0x7fff001fedec = t810;

    // 0x1406ae843: and eax, ebx
    *(bytes<0>*)<sym> = t812;

    // 0x1406ae854: cmp r11, rcx
    *(bytes<0>*)<sym> = t813;

    // 0x1406ae891: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = t814;
    *(uint8_t*)0x7fff001ff00e = t815;
    *(uint8_t*)0x7fff001ff00d = t816;
    *(uint8_t*)0x7fff001ff00c = t817;
    *(uint8_t*)0x7fff001ff00b = t818;
    *(uint8_t*)0x7fff001ff00a = t819;
    *(uint8_t*)0x7fff001ff009 = t820;
    *(uint64_t*)0x7fff001ff008 = v15693;

    // 0x1406ae8ad: cmp r14, rcx
    *(bytes<0>*)<sym> = t821;

    // 0x1406ae8b4: mov ecx, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x1406ae8b6: and ecx, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x1406ae8b9: and ecx, eax
    *(bytes<0>*)<sym> = t824;

    // 0x1406ae938: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t825;
    *(uint8_t*)0x7fff001fee0e = t826;
    *(uint8_t*)0x7fff001fee0d = t827;
    *(uint8_t*)0x7fff001fee0c = t828;
    *(uint8_t*)0x7fff001fee0b = t829;
    *(uint8_t*)0x7fff001fee0a = t830;
    *(uint8_t*)0x7fff001fee09 = t831;
    *(uint64_t*)0x7fff001fee08 = v15920;

    // 0x1406ae94e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15949;

    // 0x1406ae95d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15976;

    // 0x1406ae9e1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t832;
    *(uint8_t*)0x7fff001fee46 = t833;
    *(uint8_t*)0x7fff001fee45 = t834;
    *(uint8_t*)0x7fff001fee44 = t835;
    *(uint8_t*)0x7fff001fee43 = t836;
    *(uint8_t*)0x7fff001fee42 = t837;
    *(uint8_t*)0x7fff001fee41 = t838;
    *(uint64_t*)0x7fff001fee40 = v15928;

    // 0x1406ae9e5: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t839;
    *(uint8_t*)0x7fff001fee4e = t840;
    *(uint8_t*)0x7fff001fee4d = t841;
    *(uint8_t*)0x7fff001fee4c = t842;
    *(uint8_t*)0x7fff001fee4b = t843;
    *(uint8_t*)0x7fff001fee4a = t844;
    *(uint8_t*)0x7fff001fee49 = t845;
    *(uint64_t*)0x7fff001fee48 = v16136;

    // 0x1406aea2f: and esi, 0x3ca1a4d
    *(bytes<0>*)<sym> = t846;

    // 0x1406aea35: cmp rdx, r9
    *(bytes<0>*)<sym> = t847;

    // 0x1406aea38: adc eax, 0
    *(bytes<0>*)<sym> = t848;

    // 0x1406aea3e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t849;

    // 0x1406aea41: sbb eax, esi
    *(bytes<0>*)<sym> = t850;

    // 0x1406aea43: add eax, 0x3e50d26
    *(bytes<0>*)<sym> = t851;

    // 0x1406aea64: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t852;
    *(uint8_t*)0x7fff001fee16 = t853;
    *(uint8_t*)0x7fff001fee15 = t854;
    *(uint8_t*)0x7fff001fee14 = t855;
    *(uint8_t*)0x7fff001fee13 = t856;
    *(uint8_t*)0x7fff001fee12 = t857;
    *(uint8_t*)0x7fff001fee11 = t858;
    *(uint64_t*)0x7fff001fee10 = v15918;

    // 0x1406aea89: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t859;
    *(uint8_t*)0x7fff001fee76 = t860;
    *(uint8_t*)0x7fff001fee75 = t861;
    *(uint8_t*)0x7fff001fee74 = t862;
    *(uint8_t*)0x7fff001fee73 = t863;
    *(uint8_t*)0x7fff001fee72 = t864;
    *(uint8_t*)0x7fff001fee71 = t865;
    *(uint64_t*)0x7fff001fee70 = v16372;

    // 0x1406aeac1: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t866;
    *(uint8_t*)0x7fff001fee96 = t867;
    *(uint8_t*)0x7fff001fee95 = t868;
    *(uint8_t*)0x7fff001fee94 = t869;
    *(uint8_t*)0x7fff001fee93 = t870;
    *(uint8_t*)0x7fff001fee92 = t871;
    *(uint8_t*)0x7fff001fee91 = t872;
    *(uint64_t*)0x7fff001fee90 = v16432;

    // 0x1406aeac6: and ebx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t873;

    // 0x1406aeacd: and r11d, ecx
    *(bytes<0>*)<sym> = t874;

    // 0x1406aead0: and ebx, r11d
    *(bytes<0>*)<sym> = t875;

    // 0x1406aeadb: or ebx, eax
    *(bytes<0>*)<sym> = t876;

    // 0x1406aeae3: or ecx, ebx
    *(bytes<0>*)<sym> = t877;

    // 0x1406aeb31: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v16581;

    // 0x1406aeb39: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v16573;

    // 0x1406aeb77: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t878;
    *(uint8_t*)0x7fff001fef2e = t879;
    *(uint8_t*)0x7fff001fef2d = t880;
    *(uint8_t*)0x7fff001fef2c = t881;
    *(uint8_t*)0x7fff001fef2b = t882;
    *(uint8_t*)0x7fff001fef2a = t883;
    *(uint8_t*)0x7fff001fef29 = t884;
    *(uint64_t*)0x7fff001fef28 = v16686;

    // 0x1406aebc4: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t885;
    *(uint8_t*)0x7fff001fef36 = t886;
    *(uint8_t*)0x7fff001fef35 = t887;
    *(uint8_t*)0x7fff001fef34 = t888;
    *(uint8_t*)0x7fff001fef33 = t889;
    *(uint8_t*)0x7fff001fef32 = t890;
    *(uint8_t*)0x7fff001fef31 = t891;
    *(uint64_t*)0x7fff001fef30 = v16751;

    // 0x1406aebf2: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t892;
    *(uint8_t*)0x7fff001fef46 = t893;
    *(uint8_t*)0x7fff001fef45 = t894;
    *(uint8_t*)0x7fff001fef44 = t895;
    *(uint8_t*)0x7fff001fef43 = t896;
    *(uint8_t*)0x7fff001fef42 = t897;
    *(uint8_t*)0x7fff001fef41 = t898;
    *(uint64_t*)0x7fff001fef40 = v16794;

    // 0x1406aec24: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t899;
    *(uint8_t*)0x7fff001fef96 = t900;
    *(uint8_t*)0x7fff001fef95 = t901;
    *(uint8_t*)0x7fff001fef94 = t902;
    *(uint8_t*)0x7fff001fef93 = t903;
    *(uint8_t*)0x7fff001fef92 = t904;
    *(uint8_t*)0x7fff001fef91 = t905;
    *(uint64_t*)0x7fff001fef90 = v16843;

    // 0x1406aecf1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t906;
    *(uint8_t*)0x7fff001fef9e = t907;
    *(uint8_t*)0x7fff001fef9d = t908;
    *(uint8_t*)0x7fff001fef9c = t909;
    *(uint8_t*)0x7fff001fef9b = t910;
    *(uint8_t*)0x7fff001fef9a = t911;
    *(uint8_t*)0x7fff001fef99 = t912;
    *(uint64_t*)0x7fff001fef98 = v17103;

    // 0x1406aed31: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t913;
    *(uint8_t*)0x7fff001fefb6 = t914;
    *(uint8_t*)0x7fff001fefb5 = t915;
    *(uint8_t*)0x7fff001fefb4 = t916;
    *(uint8_t*)0x7fff001fefb3 = t917;
    *(uint8_t*)0x7fff001fefb2 = t918;
    *(uint8_t*)0x7fff001fefb1 = t919;
    *(uint64_t*)0x7fff001fefb0 = v17166;

    // 0x1406aeddf: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t920;
    *(uint8_t*)0x7fff001fefde = t921;
    *(uint8_t*)0x7fff001fefdd = t922;
    *(uint8_t*)0x7fff001fefdc = t923;
    *(uint8_t*)0x7fff001fefdb = t924;
    *(uint8_t*)0x7fff001fefda = t925;
    *(uint8_t*)0x7fff001fefd9 = t926;
    *(uint64_t*)0x7fff001fefd8 = v17325;

    // 0x14043235b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x140432360;

    // 0x140432368: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x14043236c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t927;
    *(uint8_t*)0x7fff001feff6 = t928;
    *(uint8_t*)0x7fff001feff5 = t929;
    *(uint8_t*)0x7fff001feff4 = t930;
    *(uint8_t*)0x7fff001feff3 = t931;
    *(uint8_t*)0x7fff001feff2 = t932;
    *(uint8_t*)0x7fff001feff1 = t933;
    *(uint64_t*)0x7fff001feff0 = v17548;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t934;
    *(uint8_t*)0x7fff001fefee = t935;
    *(uint8_t*)0x7fff001fefed = t936;
    *(uint8_t*)0x7fff001fefec = t937;
    *(uint8_t*)0x7fff001fefeb = t938;
    *(uint8_t*)0x7fff001fefea = t939;
    *(uint8_t*)0x7fff001fefe9 = t940;
    *(uint64_t*)0x7fff001fefe8 = v17556;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t941;
    *(uint8_t*)0x7fff001fefe6 = t942;
    *(uint8_t*)0x7fff001fefe5 = t943;
    *(uint8_t*)0x7fff001fefe4 = t944;
    *(uint8_t*)0x7fff001fefe3 = t945;
    *(uint8_t*)0x7fff001fefe2 = t946;
    *(uint8_t*)0x7fff001fefe1 = t947;
    *(uint64_t*)0x7fff001fefe0 = v17588;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t948;
    *(uint8_t*)0x7fff001fefde = t949;
    *(uint8_t*)0x7fff001fefdd = t950;
    *(uint8_t*)0x7fff001fefdc = t951;
    *(uint8_t*)0x7fff001fefdb = t952;
    *(uint8_t*)0x7fff001fefda = t953;
    *(uint8_t*)0x7fff001fefd9 = t954;
    *(uint64_t*)0x7fff001fefd8 = v17586;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x6bca965e8af34b96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x6bca965e8af34b98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x6bca965e8af34b9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x6bca965e8af34b9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x6bca965e8af34b9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x6bca965e8af34ba0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x6bca965e8af34ba2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x6bca965e8af34ba4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x6bca965e8af34ba6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x6bca965e8af34ba8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x6bca965e8af34baa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x6bca965e8af34bac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x6bca965e8af34bae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x6bca965e8af34bb0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x6bca965e8af34bb2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x6bca965e8af34bb4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x6bca965e8af34bb6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x6bca965e8af34bb8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x6bca965e8af34bba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x6bca965e8af34bbc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x6bca965e8af34bbe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x6bca965e8af34bc0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x6bca965e8af34bc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x6bca965e8af34bc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x6bca965e8af34bc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x6bca965e8af34bc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x6bca965e8af34bca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x6bca965e8af34bcc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x6bca965e8af34bce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x6bca965e8af34bd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x6bca965e8af34bd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x6bca965e8af34bd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x6bca965e8af34bd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x6bca965e8af34bd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x6bca965e8af34bda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x6bca965e8af34bdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x6bca965e8af34bde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x6bca965e8af34be0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x6bca965e8af34be2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x6bca965e8af34be4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x6bca965e8af34be6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;
```
