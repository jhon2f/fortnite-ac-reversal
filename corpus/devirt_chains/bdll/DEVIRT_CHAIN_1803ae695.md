# Devirtualized pseudocode — chain bdll_1803ae695

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ae695` |
| seed | `0x2e532921c593ac88` |
| insns_emulated | `4775` |
| expected_insns | `2252` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd5b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2127 |
| raw mem_writes | 6856 |
| stmts after lifting | 4241 |
| constant-only writes before fold | 2433 |
| constant-only writes after fold  | 2433 |
| byte-stores coalesced | 297 |
| stmts killed by DCE | 1803 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd5b2
```

## CSE common sub-expressions

```
    t1 = (v3003 + v2053)
    t2 = (v3614 - v3585)
    t3 = (v3604 + v3616)
    t4 = (v3640 - v3634)
    t5 = (v3634 + v3585)
    t6 = -(v3666)
    t7 = (v3676 + v3666)
    t8 = (v3932 - v3905)
    t9 = (v3948 + v3905)
   t10 = (v3964 + v3956)
   t11 = (v3612 - v4212)
   t12 = (v4233 + v4241)
   t13 = (v4265 - v4259)
   t14 = (v4259 + v4212)
   t15 = (v4813 - v4786)
   t16 = (v4805 + v4815)
   t17 = (v4837 - v4831)
   t18 = (v4831 + v4786)
   t19 = (v5656 + v5663)
   t20 = (v5665 - v5160)
   t21 = (v5683 - v5693)
   t22 = (v5724 + v5716)
   t23 = (v5777 - v5775)
   t24 = (v5756 + v5779)
   t25 = (v5841 - v5816)
   t26 = (v5816 + v5857)
   t27 = (v5901 - v5903)
   t28 = (v5905 + v5894)
   t29 = (v5921 + v5913)
   t30 = (v7823 - v7825)
   t31 = (v7889 + v7825)
   t32 = (v7934 - v7927)
   t33 = (v7944 + v7936)
   t34 = (v7960 + v7954)
   t35 = (v8076 * v8078)
   t36 = (v8147 * v8113)
   t37 = (v8149 - v8119)
   t38 = (v8167 - v8163)
   t39 = (v8276 + v8268)
   t40 = (v8794 - v8719)
   t41 = (v8796 - v8738)
   t42 = (v8823 + v8815)
   t43 = (v8738 + v8719)
   t44 = (v8839 + v8833)
   t45 = (v9500 - v9211)
   t46 = (v9502 - v9274)
   t47 = (v9518 + v9510)
   t48 = (v9211 + v9528)
   t49 = (v9530 + v9274)
   t50 = (v9538 + v9546)
   t51 = (v9560 - v9377)
   t52 = (v9586 + v9578)
   t53 = (v9596 + v9377)
   t54 = (v9630 - v9623)
   t55 = (v9640 + v9632)
   t56 = (v9623 + v9528)
   t57 = (v9654 + v9650)
   t58 = (v9688 - v9681)
   t59 = (v9698 + v9690)
   t60 = (v9681 + v9528)
   t61 = (v9712 + v9708)
   t62 = (v9758 - v9751)
   t63 = (v9770 + v9762)
   t64 = (v9751 + v9528)
   t65 = (v9795 + v9791)
   t66 = (v9760 - v9813)
   t67 = (v9828 + v9820)
   t68 = (v9379 - v9528)
   t69 = (v9844 + v9851)
   t70 = (v9859 - v9813)
   t71 = (v9867 - v9838)
   t72 = (v9883 + v9875)
   t73 = (v9955 + v9851)
   t74 = (v9962 - v9813)
   t75 = (v9970 - v9838)
   t76 = (v9978 - v9893)
   t77 = (v9994 + v9986)
   t78 = (v9813 + v9528)
   t79 = (v10004 + v9838)
   t80 = (v10012 + v9893)
   t81 = (v10020 + v10028)
   t82 = zext<?>(v10051)
   t83 = zext<?>(v10056)
   t84 = (v10064 >> 0x1d)
   t85 = concat(0x0, ((v10084 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v10092)
   t87 = (v10101 << 0x1d)
   t88 = (v10057 | v10103)
   t89 = (v10117 >> 0x3a)
   t90 = concat(extract<63:8>(v10093), ((v10131 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((v10084 == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((v10084 == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10119)))
   t93 = (v10150 & v10110)
   t94 = zext<?>(v10160)
   t95 = (v10161 << 0x3a)
   t96 = (v10152 | v10163)
   t97 = (v10066 - zext<?>(v10192))
   t98 = (v10250 + zext<?>(v10233))
   t99 = zext<?>(v10262)
  t100 = zext<?>(v10265)
  t101 = zext<?>(v10273)
  t102 = (v10281 >> 0x1a)
  t103 = zext<?>(v10292)
  t104 = zext<?>(v10295)
  t105 = zext<?>(v10311)
  t106 = zext<?>(v10320)
  t107 = (v10312 << 0x1a)
  t108 = (v10274 | v10328)
  t109 = (v10342 >> 0x34)
  t110 = concat(extract<63:16>(v10344), (extract<15:0>(v10344) + zext<?>(v10353)))
  t111 = (v10367 & v10335)
  t112 = zext<?>(v10377)
  t113 = (v10378 << 0x34)
  t114 = (v10369 | v10380)
  t115 = (v10415 - zext<?>(v10409))
  t116 = (v10407 - v10225)
  t117 = (v10417 - (v10221 + zext<?>(v10427)))
  t118 = (v10464 + v10231)
  t119 = ((v10460 + v10252) + zext<?>(v10470))
  t120 = (v10495 - v10488)
  t121 = (v10505 + v10497)
  t122 = (v10488 + v10283)
  t123 = concat(extract<63:8>(v10519), 0xd2)
  t124 = (v10527 + v10515)
  t125 = (v11122 ^ v11118)
  t126 = (v11124 * v11118)
  t127 = (v11135 >> 0x3c)
  t128 = (v11163 >> 0x1a)
  t129 = zext<?>(v11174)
  t130 = (v11167 >> (zext<64>(extract<7:0>(v11137)) & 0x3f))
  t131 = (v11177 ^ v11131)
  t132 = (v11184 * v11118)
  t133 = (v11197 ^ v11195)
  t134 = (v11199 * v11195)
  t135 = (v11210 >> 0x3c)
  t136 = (v11219 >> 0x1a)
  t137 = zext<?>(v11230)
  t138 = (v11223 >> (zext<64>(extract<7:0>(v11212)) & 0x3f))
  t139 = (v11233 ^ v11206)
  t140 = (v11240 * v11195)
  t141 = (v11191 ^ v11247)
  t142 = (v11296 ^ v11289)
  t143 = concat(0x0, ((v11310 == 1) ? 0x1 : 0x0))
  t144 = (v11340 ^ v11338)
  t145 = (v11342 * v11338)
  t146 = (v11353 >> 0x3c)
  t147 = (v11362 >> 0x1a)
  t148 = zext<?>(v11373)
  t149 = (v11366 >> (zext<64>(extract<7:0>(v11355)) & 0x3f))
  t150 = zext<?>(v11383)
  t151 = zext<?>(v11386)
  t152 = (v11376 ^ v11349)
  t153 = (v11389 * v11338)
  t154 = (v11396 ^ v11247)
  t155 = (v11407 ^ v11400)
  t156 = zext<?>(v11427)
  t157 = concat(extract<63:8>(v10476), ((v11414 == 1) ? 0x1 : 0x0))
  t158 = (v11438 ^ v11436)
  t159 = (v11440 * v11436)
  t160 = (v11451 >> 0x3c)
  t161 = (v11460 >> 0x1a)
  t162 = zext<?>(v11471)
  t163 = (v11464 >> (zext<64>(extract<7:0>(v11453)) & 0x3f))
  t164 = (v11474 ^ v11447)
  t165 = (v11504 * v11436)
  t166 = zext<?>(v11515)
  t167 = concat(extract<63:8>(v11516), (((v11310 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)))
  t168 = concat(extract<63:8>(v11516), ((((v11310 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)) & 0x1))
  t169 = (v11511 ^ v11247)
  t170 = (v11539 ^ v11532)
  t171 = concat(0x0, ((v11553 == 1) ? 0x1 : 0x0))
  t172 = (v11120 ^ v11575)
  t173 = (v11577 * v11575)
  t174 = (v11588 >> 0x3c)
  t175 = (v11597 >> 0x1a)
  t176 = zext<?>(v11608)
  t177 = (v11601 >> (zext<64>(extract<7:0>(v11590)) & 0x3f))
  t178 = (v11611 ^ v11584)
  t179 = (v11618 * v11575)
  t180 = (v11625 ^ v11247)
  t181 = (v11629 - v11110)
  t182 = (v11649 - v11285)
  t183 = (v11749 + v11670)
  t184 = zext<?>(v11828)
  t185 = zext<?>(v11831)
  t186 = (v11751 * v11832)
  t187 = (v11657 + v11850)
  t188 = (v11865 + v11636)
  t189 = (v11875 - v11867)
  t190 = (v12225 - v11850)
  t191 = (v12233 - v11898)
  t192 = (v12249 + v12241)
  t193 = (v11867 + v9325)
  t194 = (v12259 + v11898)
  t195 = (v12275 + v12267)
  t196 = (v12350 - v12332)
  t197 = (v12360 + v12352)
  t198 = (v12409 + v12411)
  t199 = (v12413 + v12402)
  t200 = (v12429 - v12411)
  t201 = (v12431 - v12402)
  t202 = (v12447 + v12439)
  t203 = (v12461 | v11272)
  t204 = (v12526 | v12528)
  t205 = (v12537 * v12449)
  t206 = (v12544 + v12421)
  t207 = zext<?>(v12593)
  t208 = zext<?>(v12622)
  t209 = zext<?>(v12644)
  t210 = (v12645 | v12392)
  t211 = (v12668 - v12661)
  t212 = (v12670 + v12678)
  t213 = (v12652 - v12694)
  t214 = (v12702 + v12678)
  t215 = (v12680 - v12724)
  t216 = (v12759 - v12720)
  t217 = (v12783 + v12775)
  t218 = (v12785 * v12463)
  t219 = (v12797 - v12799)
  t220 = (v12801 * v12463)
  t221 = (v12813 | v12528)
  t222 = (v12824 | v12815)
  t223 = (v12840 * v12362)
  t224 = (v12853 + v12847)
  t225 = (v12882 + v12799)
  t226 = (v12897 - v12889)
  t227 = (v12907 + v12899)
  t228 = (v12915 - v12889)
  t229 = (v12925 + v12907)
  t230 = (v12947 - v12943)
  t231 = (v12955 + v12907)
  t232 = (v12933 - v12943)
  t233 = (v12985 * v12815)
  t234 = (v12997 + v12943)
  t235 = (v13013 - v12993)
  t236 = (v13021 + v12993)
  t237 = (v13045 + v13037)
  t238 = (v13091 - v12720)
  t239 = (v13107 - v12793)
  t240 = (v13123 + v13115)
  t241 = (v12720 + v12694)
  t242 = (v13141 - v12793)
  t243 = (v13149 + v12793)
  t244 = (v13157 - v13175)
  t245 = (v13165 + v13175)
  t246 = (v13195 + v13187)
  t247 = (v13219 - v13221)
  t248 = (v13223 - v12809)
  t249 = (v13239 + v12809)
  t250 = (v13243 + v13221)
  t251 = -(v13243)
  t252 = (v13287 - zext<?>(v13281))
  t253 = zext<?>(v13299)
  t254 = concat(extract<63:8>(v13300), (((v11553 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)))
  t255 = concat(extract<63:8>(v13300), ((((v11553 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)) & 0x1))
  t256 = zext<?>(v13319)
  t257 = zext<?>(v13324)
  t258 = zext<?>(v13350)
  t259 = (v13291 * v13351)
  t260 = (v13362 * v13351)
  t261 = (v13382 + zext<?>(v13376))
  t262 = (v13411 - zext<?>(v13405))
  t263 = -(v13428)
  t264 = -((v13358 + zext<?>(v13432)))
  t265 = (v13403 - v13370)
  t266 = (v13413 - (v13358 + zext<?>(v13448)))
  t267 = (v13374 + v13466)
  t268 = ((v13384 + v13462) + zext<?>(v13472))
  t269 = (v13430 - v13466)
  t270 = (v13438 - (v13462 + zext<?>(v13515)))
  t271 = (v13478 + zext<?>(v13541))
  t272 = -(v13557)
  t273 = (v13559 * v12508)
  t274 = (v13557 + v13567)
  t275 = (v13573 - v13567)
  t276 = (v13606 + v13581)
  t277 = -(v13221)
  t278 = -(zext<?>(v13624))
  t279 = (v13669 | v11305)
  t280 = (v13671 | v11409)
  t281 = concat(0x7fff001fee, ((v13683 == 0) ? 0x1 : 0x0))
  t282 = concat(0x0, ((v13683 == 0) ? 0x1 : 0x0))
  t283 = zext<?>(v13808)
  t284 = zext<?>(v13839)
  t285 = (v14056 * v11832)
  t286 = (v14046 - v14064)
  t287 = (v14076 + v14068)
  t288 = (v14068 - v14086)
  t289 = (v14098 + v14090)
  t290 = (v14128 + v14064)
  t291 = (v14136 + v14086)
  t292 = (v14160 + v14152)
  t293 = (v14162 + v12309)
  t294 = zext<?>(v14254)
  t295 = zext<?>(v14265)
  t296 = (v14372 * v14370)
  t297 = (v14378 >> 0x20)
  t298 = (v14387 >> 0x3c)
  t299 = (v14380 >> (zext<64>(extract<7:0>(v14389)) & 0x3f))
  t300 = (v14396 ^ v14374)
  t301 = (v14403 * v14370)
  t302 = (v14410 ^ v14368)
  t303 = (v14421 * v14414)
  t304 = -(v14423)
  t305 = (v14439 * v14414)
  t306 = -(v14441)
  t307 = (v14457 * v14414)
  t308 = -(v14459)
  t309 = (v14475 * v14414)
  t310 = -(v14477)
  t311 = (v14493 * v14414)
  t312 = (v14499 ^ v14368)
  t313 = (v14501 ^ v14495)
  t314 = (v14515 * v14414)
  t315 = (v14521 - v14517)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2051)
  t366 = extract<55:48>(v2051)
  t367 = extract<47:40>(v2051)
  t368 = extract<39:32>(v2051)
  t369 = extract<31:24>(v2051)
  t370 = extract<23:16>(v2051)
  t371 = extract<15:8>(v2051)
  t372 = extract<63:56>(v2247)
  t373 = extract<55:48>(v2247)
  t374 = extract<47:40>(v2247)
  t375 = extract<39:32>(v2247)
  t376 = extract<31:24>(v2247)
  t377 = extract<23:16>(v2247)
  t378 = extract<15:8>(v2247)
  t379 = extract<63:56>(v2058)
  t380 = extract<55:48>(v2058)
  t381 = extract<47:40>(v2058)
  t382 = extract<39:32>(v2058)
  t383 = extract<31:24>(v2058)
  t384 = extract<23:16>(v2058)
  t385 = extract<15:8>(v2058)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<63:56>(v3032)
  t401 = extract<55:48>(v3032)
  t402 = extract<47:40>(v3032)
  t403 = extract<39:32>(v3032)
  t404 = extract<31:24>(v3032)
  t405 = extract<23:16>(v3032)
  t406 = extract<15:8>(v3032)
  t407 = extract<63:56>(v3045)
  t408 = extract<55:48>(v3045)
  t409 = extract<47:40>(v3045)
  t410 = extract<39:32>(v3045)
  t411 = extract<31:24>(v3045)
  t412 = extract<23:16>(v3045)
  t413 = extract<15:8>(v3045)
  t414 = extract<63:56>(v3058)
  t415 = extract<55:48>(v3058)
  t416 = extract<47:40>(v3058)
  t417 = extract<39:32>(v3058)
  t418 = extract<31:24>(v3058)
  t419 = extract<23:16>(v3058)
  t420 = extract<15:8>(v3058)
  t421 = extract<63:56>(v3071)
  t422 = extract<55:48>(v3071)
  t423 = extract<47:40>(v3071)
  t424 = extract<39:32>(v3071)
  t425 = extract<31:24>(v3071)
  t426 = extract<23:16>(v3071)
  t427 = extract<15:8>(v3071)
  t428 = extract<63:56>(v3084)
  t429 = extract<55:48>(v3084)
  t430 = extract<47:40>(v3084)
  t431 = extract<39:32>(v3084)
  t432 = extract<31:24>(v3084)
  t433 = extract<23:16>(v3084)
  t434 = extract<15:8>(v3084)
  t435 = extract<63:56>(v3110)
  t436 = extract<55:48>(v3110)
  t437 = extract<47:40>(v3110)
  t438 = extract<39:32>(v3110)
  t439 = extract<31:24>(v3110)
  t440 = extract<23:16>(v3110)
  t441 = extract<15:8>(v3110)
  t442 = extract<63:56>(v3680)
  t443 = extract<55:48>(v3680)
  t444 = extract<47:40>(v3680)
  t445 = extract<39:32>(v3680)
  t446 = extract<31:24>(v3680)
  t447 = extract<23:16>(v3680)
  t448 = extract<15:8>(v3680)
  t449 = extract<63:56>(v3980)
  t450 = extract<55:48>(v3980)
  t451 = extract<47:40>(v3980)
  t452 = extract<39:32>(v3980)
  t453 = extract<31:24>(v3980)
  t454 = extract<23:16>(v3980)
  t455 = extract<15:8>(v3980)
  t456 = extract<63:56>(v5726)
  t457 = extract<55:48>(v5726)
  t458 = extract<47:40>(v5726)
  t459 = extract<39:32>(v5726)
  t460 = extract<31:24>(v5726)
  t461 = extract<23:16>(v5726)
  t462 = extract<15:8>(v5726)
  t463 = extract<63:56>(v5884)
  t464 = extract<55:48>(v5884)
  t465 = extract<47:40>(v5884)
  t466 = extract<39:32>(v5884)
  t467 = extract<31:24>(v5884)
  t468 = extract<23:16>(v5884)
  t469 = extract<15:8>(v5884)
  t470 = extract<63:56>(v7893)
  t471 = extract<55:48>(v7893)
  t472 = extract<47:40>(v7893)
  t473 = extract<39:32>(v7893)
  t474 = extract<31:24>(v7893)
  t475 = extract<23:16>(v7893)
  t476 = extract<15:8>(v7893)
  t477 = extract<63:56>(v7968)
  t478 = extract<55:48>(v7968)
  t479 = extract<47:40>(v7968)
  t480 = extract<39:32>(v7968)
  t481 = extract<31:24>(v7968)
  t482 = extract<23:16>(v7968)
  t483 = extract<15:8>(v7968)
  t484 = extract<63:56>(v8057)
  t485 = extract<55:48>(v8057)
  t486 = extract<47:40>(v8057)
  t487 = extract<39:32>(v8057)
  t488 = extract<31:24>(v8057)
  t489 = extract<23:16>(v8057)
  t490 = extract<15:8>(v8057)
  t491 = extract<63:56>(v8088)
  t492 = extract<55:48>(v8088)
  t493 = extract<47:40>(v8088)
  t494 = extract<39:32>(v8088)
  t495 = extract<31:24>(v8088)
  t496 = extract<23:16>(v8088)
  t497 = extract<15:8>(v8088)
  t498 = extract<63:56>(v8692)
  t499 = extract<55:48>(v8692)
  t500 = extract<47:40>(v8692)
  t501 = extract<39:32>(v8692)
  t502 = extract<31:24>(v8692)
  t503 = extract<23:16>(v8692)
  t504 = extract<15:8>(v8692)
  t505 = extract<63:56>(v8719)
  t506 = extract<55:48>(v8719)
  t507 = extract<47:40>(v8719)
  t508 = extract<39:32>(v8719)
  t509 = extract<31:24>(v8719)
  t510 = extract<23:16>(v8719)
  t511 = extract<15:8>(v8719)
  t512 = extract<63:56>(v8796)
  t513 = extract<55:48>(v8796)
  t514 = extract<47:40>(v8796)
  t515 = extract<39:32>(v8796)
  t516 = extract<31:24>(v8796)
  t517 = extract<23:16>(v8796)
  t518 = extract<15:8>(v8796)
  t519 = extract<63:56>(v9338)
  t520 = extract<55:48>(v9338)
  t521 = extract<47:40>(v9338)
  t522 = extract<39:32>(v9338)
  t523 = extract<31:24>(v9338)
  t524 = extract<23:16>(v9338)
  t525 = extract<15:8>(v9338)
  t526 = extract<63:56>(v9351)
  t527 = extract<55:48>(v9351)
  t528 = extract<47:40>(v9351)
  t529 = extract<39:32>(v9351)
  t530 = extract<31:24>(v9351)
  t531 = extract<23:16>(v9351)
  t532 = extract<15:8>(v9351)
  t533 = extract<63:56>(v9364)
  t534 = extract<55:48>(v9364)
  t535 = extract<47:40>(v9364)
  t536 = extract<39:32>(v9364)
  t537 = extract<31:24>(v9364)
  t538 = extract<23:16>(v9364)
  t539 = extract<15:8>(v9364)
  t540 = extract<63:56>(v9394)
  t541 = extract<55:48>(v9394)
  t542 = extract<47:40>(v9394)
  t543 = extract<39:32>(v9394)
  t544 = extract<31:24>(v9394)
  t545 = extract<23:16>(v9394)
  t546 = extract<15:8>(v9394)
  t547 = extract<63:56>(v9377)
  t548 = extract<55:48>(v9377)
  t549 = extract<47:40>(v9377)
  t550 = extract<39:32>(v9377)
  t551 = extract<31:24>(v9377)
  t552 = extract<23:16>(v9377)
  t553 = extract<15:8>(v9377)
  t554 = extract<63:56>(v9600)
  t555 = extract<55:48>(v9600)
  t556 = extract<47:40>(v9600)
  t557 = extract<39:32>(v9600)
  t558 = extract<31:24>(v9600)
  t559 = extract<23:16>(v9600)
  t560 = extract<15:8>(v9600)
  t561 = extract<63:56>(v10032)
  t562 = extract<55:48>(v10032)
  t563 = extract<47:40>(v10032)
  t564 = extract<39:32>(v10032)
  t565 = extract<31:24>(v10032)
  t566 = extract<23:16>(v10032)
  t567 = extract<15:8>(v10032)
  t568 = extract<31:0>((0x10 + v9528))
  t569 = (v10051 & 0x1fffffff)
  t570 = (v10056 - 0x10)
  t571 = (extract<31:0>(v10068) + extract<31:0>(v10090))
  t572 = (v10092 & 0x1fffffff)
  t573 = ((((v10084 == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10119))
  t574 = zext<?>(v10159)
  t575 = extract<63:56>(v10170)
  t576 = extract<55:48>(v10170)
  t577 = extract<47:40>(v10170)
  t578 = extract<39:32>(v10170)
  t579 = extract<31:24>(v10170)
  t580 = extract<23:16>(v10170)
  t581 = extract<15:8>(v10170)
  t582 = extract<31:0>(v10198)
  t583 = (v10262 & 0x3ffffff)
  t584 = (v10051 & 0x3ffffff)
  t585 = extract<31:0>(v10285)
  t586 = (v10292 & 0x3ffffff)
  t587 = (v10273 - v10265)
  t588 = (extract<31:0>(v10285) + zext<?>(v10305))
  t589 = (0x3ffffff & v10311)
  t590 = (v10320 - v10295)
  t591 = (extract<15:0>(v10344) + zext<?>(v10353))
  t592 = zext<?>(v10376)
  t593 = extract<63:56>(v10387)
  t594 = extract<55:48>(v10387)
  t595 = extract<47:40>(v10387)
  t596 = extract<39:32>(v10387)
  t597 = extract<31:24>(v10387)
  t598 = extract<23:16>(v10387)
  t599 = extract<15:8>(v10387)
  t600 = extract<63:56>(v10575)
  t601 = extract<55:48>(v10575)
  t602 = extract<47:40>(v10575)
  t603 = extract<39:32>(v10575)
  t604 = extract<31:24>(v10575)
  t605 = extract<23:16>(v10575)
  t606 = extract<15:8>(v10575)
  t607 = extract<31:0>(v11137)
  t608 = extract<31:0>(v11212)
  t609 = extract<63:56>(v11305)
  t610 = extract<55:48>(v11305)
  t611 = extract<47:40>(v11305)
  t612 = extract<39:32>(v11305)
  t613 = extract<31:24>(v11305)
  t614 = extract<23:16>(v11305)
  t615 = extract<15:8>(v11305)
  t616 = extract<31:0>(v11355)
  t617 = zext<?>(v10476)
  t618 = zext<?>(v10468)
  t619 = extract<63:56>(v11409)
  t620 = extract<55:48>(v11409)
  t621 = extract<47:40>(v11409)
  t622 = extract<39:32>(v11409)
  t623 = extract<31:24>(v11409)
  t624 = extract<23:16>(v11409)
  t625 = extract<15:8>(v11409)
  t626 = concat(v10476, v10468)
  t627 = ((v11414 == 1) ? 0x1 : 0x0)
  t628 = extract<31:0>(v11453)
  t629 = extract<63:56>(v10476)
  t630 = extract<55:48>(v10476)
  t631 = extract<47:40>(v10476)
  t632 = extract<39:32>(v10476)
  t633 = extract<31:24>(v10476)
  t634 = extract<23:16>(v10476)
  t635 = extract<15:8>(v10476)
  t636 = extract<7:0>(v10476)
  t637 = extract<63:56>(v10468)
  t638 = extract<55:48>(v10468)
  t639 = extract<47:40>(v10468)
  t640 = extract<39:32>(v10468)
  t641 = extract<31:24>(v10468)
  t642 = extract<23:16>(v10468)
  t643 = extract<15:8>(v10468)
  t644 = extract<31:0>(v11325)
  t645 = extract<63:56>(v11548)
  t646 = extract<55:48>(v11548)
  t647 = extract<47:40>(v11548)
  t648 = extract<39:32>(v11548)
  t649 = extract<31:24>(v11548)
  t650 = extract<23:16>(v11548)
  t651 = extract<15:8>(v11548)
  t652 = extract<31:0>(v11566)
  t653 = extract<31:0>(v11590)
  t654 = ((((v11310 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)) & 0x1)
  t655 = zext<?>(v11827)
  t656 = (v11828 & extract<31:0>(v11566))
  t657 = extract<63:56>(v11832)
  t658 = extract<55:48>(v11832)
  t659 = extract<47:40>(v11832)
  t660 = extract<39:32>(v11832)
  t661 = extract<31:24>(v11831)
  t662 = extract<23:16>(v11831)
  t663 = extract<15:8>(v11831)
  t664 = extract<63:56>(v12309)
  t665 = extract<55:48>(v12309)
  t666 = extract<47:40>(v12309)
  t667 = extract<39:32>(v12309)
  t668 = extract<31:24>(v12309)
  t669 = extract<23:16>(v12309)
  t670 = extract<15:8>(v12309)
  t671 = extract<63:56>(v12362)
  t672 = extract<55:48>(v12362)
  t673 = extract<47:40>(v12362)
  t674 = extract<39:32>(v12362)
  t675 = extract<31:24>(v12362)
  t676 = extract<23:16>(v12362)
  t677 = extract<15:8>(v12362)
  t678 = extract<63:56>(v12508)
  t679 = extract<55:48>(v12508)
  t680 = extract<47:40>(v12508)
  t681 = extract<39:32>(v12508)
  t682 = extract<31:24>(v12508)
  t683 = extract<23:16>(v12508)
  t684 = extract<15:8>(v12508)
  t685 = extract<63:56>(v12574)
  t686 = extract<55:48>(v12574)
  t687 = extract<47:40>(v12574)
  t688 = extract<39:32>(v12574)
  t689 = extract<31:24>(v12574)
  t690 = extract<23:16>(v12574)
  t691 = extract<15:8>(v12574)
  t692 = (extract<31:0>(v12421) >> 0x14)
  t693 = extract<63:56>(v12594)
  t694 = extract<55:48>(v12594)
  t695 = extract<47:40>(v12594)
  t696 = extract<39:32>(v12594)
  t697 = extract<31:24>(v12593)
  t698 = extract<23:16>(v12593)
  t699 = extract<15:8>(v12593)
  t700 = (v12593 * 0x799a303f)
  t701 = (v12622 & 0x7efa234c)
  t702 = extract<63:56>(v12861)
  t703 = extract<55:48>(v12861)
  t704 = extract<47:40>(v12861)
  t705 = extract<39:32>(v12861)
  t706 = extract<31:24>(v12861)
  t707 = extract<23:16>(v12861)
  t708 = extract<15:8>(v12861)
  t709 = extract<63:56>(v13061)
  t710 = extract<55:48>(v13061)
  t711 = extract<47:40>(v13061)
  t712 = extract<39:32>(v13061)
  t713 = extract<31:24>(v13061)
  t714 = extract<23:16>(v13061)
  t715 = extract<15:8>(v13061)
  t716 = ((((v11553 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)) & 0x1)
  t717 = zext<?>(v13318)
  t718 = (extract<31:0>(v13322) & v13319)
  t719 = (v13324 | 0x1)
  t720 = extract<63:56>(v13687)
  t721 = extract<55:48>(v13687)
  t722 = extract<47:40>(v13687)
  t723 = extract<39:32>(v13687)
  t724 = extract<31:24>(v13687)
  t725 = extract<23:16>(v13687)
  t726 = extract<15:8>(v13687)
  t727 = extract<63:56>(v13700)
  t728 = extract<55:48>(v13700)
  t729 = extract<47:40>(v13700)
  t730 = extract<39:32>(v13700)
  t731 = extract<31:24>(v13700)
  t732 = extract<23:16>(v13700)
  t733 = extract<15:8>(v13700)
  t734 = extract<63:56>(v13713)
  t735 = extract<55:48>(v13713)
  t736 = extract<47:40>(v13713)
  t737 = extract<39:32>(v13713)
  t738 = extract<31:24>(v13713)
  t739 = extract<23:16>(v13713)
  t740 = extract<15:8>(v13713)
  t741 = extract<63:56>(v13209)
  t742 = extract<55:48>(v13209)
  t743 = extract<47:40>(v13209)
  t744 = extract<39:32>(v13209)
  t745 = extract<31:24>(v13209)
  t746 = extract<23:16>(v13209)
  t747 = extract<15:8>(v13209)
  t748 = extract<63:56>(v13737)
  t749 = extract<55:48>(v13737)
  t750 = extract<47:40>(v13737)
  t751 = extract<39:32>(v13737)
  t752 = extract<31:24>(v13737)
  t753 = extract<23:16>(v13737)
  t754 = extract<15:8>(v13737)
  t755 = extract<63:56>(v13267)
  t756 = extract<55:48>(v13267)
  t757 = extract<47:40>(v13267)
  t758 = extract<39:32>(v13267)
  t759 = extract<31:24>(v13267)
  t760 = extract<23:16>(v13267)
  t761 = extract<15:8>(v13267)
  t762 = extract<63:56>(v13547)
  t763 = extract<55:48>(v13547)
  t764 = extract<47:40>(v13547)
  t765 = extract<39:32>(v13547)
  t766 = extract<31:24>(v13547)
  t767 = extract<23:16>(v13547)
  t768 = extract<15:8>(v13547)
  t769 = extract<63:56>(v13539)
  t770 = extract<55:48>(v13539)
  t771 = extract<47:40>(v13539)
  t772 = extract<39:32>(v13539)
  t773 = extract<31:24>(v13539)
  t774 = extract<23:16>(v13539)
  t775 = extract<15:8>(v13539)
  t776 = extract<63:56>(v13618)
  t777 = extract<55:48>(v13618)
  t778 = extract<47:40>(v13618)
  t779 = extract<39:32>(v13618)
  t780 = extract<31:24>(v13618)
  t781 = extract<23:16>(v13618)
  t782 = extract<15:8>(v13618)
  t783 = ((v13683 == 0) ? 0x1 : 0x0)
  t784 = zext<?>(v13807)
  t785 = extract<63:56>(v13845)
  t786 = extract<55:48>(v13845)
  t787 = extract<47:40>(v13845)
  t788 = extract<39:32>(v13845)
  t789 = extract<31:24>(v13845)
  t790 = extract<23:16>(v13845)
  t791 = extract<15:8>(v13845)
  t792 = extract<63:56>(v13837)
  t793 = extract<55:48>(v13837)
  t794 = extract<47:40>(v13837)
  t795 = extract<39:32>(v13837)
  t796 = extract<31:24>(v13837)
  t797 = extract<23:16>(v13837)
  t798 = extract<15:8>(v13837)
  t799 = concat(v13762, v13763, v13764, v13765, v13766, v13767, v13768, v13769, v13773, v13774, v13775, v13776, v13777, v13778, v13779, v13780)
  t800 = concat(v13854, v13855, v13856, v13857, v13858, v13859, v13860, v13861, v13865, v13866, v13867, v13868, v13869, v13870, v13871, v13872)
  t801 = extract<63:56>(v14228)
  t802 = extract<55:48>(v14228)
  t803 = extract<47:40>(v14228)
  t804 = extract<39:32>(v14228)
  t805 = extract<31:24>(v14228)
  t806 = extract<23:16>(v14228)
  t807 = extract<15:8>(v14228)
  t808 = extract<63:56>(v14232)
  t809 = extract<55:48>(v14232)
  t810 = extract<47:40>(v14232)
  t811 = extract<39:32>(v14232)
  t812 = extract<31:24>(v14232)
  t813 = extract<23:16>(v14232)
  t814 = extract<15:8>(v14232)
  t815 = extract<63:56>(v14248)
  t816 = extract<55:48>(v14248)
  t817 = extract<47:40>(v14248)
  t818 = extract<39:32>(v14248)
  t819 = extract<31:24>(v14248)
  t820 = extract<23:16>(v14248)
  t821 = extract<15:8>(v14248)
  t822 = extract<63:56>(v14206)
  t823 = extract<55:48>(v14206)
  t824 = extract<47:40>(v14206)
  t825 = extract<39:32>(v14206)
  t826 = extract<31:24>(v14206)
  t827 = extract<23:16>(v14206)
  t828 = extract<15:8>(v14206)
  t829 = extract<63:56>(v14240)
  t830 = extract<55:48>(v14240)
  t831 = extract<47:40>(v14240)
  t832 = extract<39:32>(v14240)
  t833 = extract<31:24>(v14240)
  t834 = extract<23:16>(v14240)
  t835 = extract<15:8>(v14240)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810006aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810151e8: mov rbp, rsp
    rbp = v2770;

    // 0x1810151f2: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1810151fe: mov rcx, r10
    rcx = v2792;

    // 0x18101520f: mov rdx, rax
    rdx = v2794;

    // 0x18101521c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x181015228: or rcx, rdx
    rcx = v2809;

    // 0x18101523e: mov r9, rdi
    r9 = v2865;

    // 0x181015291: mov r14, r8
    r14 = v2832;

    // 0x1810152a5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1810152ae: mov r8, r15
    r8 = v2980;

    // 0x1810152b4: add r8, qword ptr [r12 + 0x138]
    r8 = t1;

    // 0x1810152bc: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1810152c7: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1810152d3: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1810152e2: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1810152ee: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1810152fd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181015318: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x181015339: mov rcx, r10
    rcx = v2792;

    // 0x181015343: mov rbx, r10
    rbx = v2792;

    // 0x181015346: mov r13, r10
    r13 = v2792;

    // 0x18101535f: or rbx, rax
    rbx = v3189;

    // 0x18101536c: mov r11, r10
    r11 = v2792;

    // 0x18101536f: xor r11, rdi
    r11 = v3226;

    // 0x181015376: mov rax, r11
    rax = v3237;

    // 0x181015388: mov rdx, r11
    rdx = v3237;

    // 0x1810153a7: mov r11, r10
    r11 = v2792;

    // 0x1810153aa: xor r11, rdi
    r11 = v3298;

    // 0x1810153b1: mov rax, r11
    rax = v3309;

    // 0x1810153b8: mov rsi, r11
    rsi = v3309;

    // 0x1810153d0: mov r10, rsi
    r10 = v3349;

    // 0x1810153ea: mov rax, r13
    rax = v3169;

    // 0x1810153ed: xor rax, rsi
    rax = v3371;

    // 0x1810153f4: mov rdx, rax
    rdx = v3382;

    // 0x1810153fb: mov r11, rax
    r11 = v3382;

    // 0x181015435: mov r14, r13
    r14 = v3169;

    // 0x181015438: xor r14, rsi
    r14 = v3457;

    // 0x18101543f: mov rax, r14
    rax = v3468;

    // 0x181015446: mov r11, r14
    r11 = v3468;

    // 0x18101549a: add rcx, rbx
    rcx = v3219;

    // 0x1810154b8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3058;

    // 0x1810154bc: mov rdx, rbx
    rdx = v3612;

    // 0x1810154bf: sub rdx, rcx
    rdx = t2;

    // 0x1810154c2: add rsi, rdx
    rsi = t3;

    // 0x1810154c5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2897;

    // 0x1810154c9: imul rsi, r10
    rsi = v3624;

    // 0x1810154cd: mov rdx, r13
    rdx = v3169;

    // 0x1810154d3: sub rdx, rsi
    rdx = t4;

    // 0x1810154d6: add rsi, rcx
    rsi = t5;

    // 0x1810154d9: mov rcx, r13
    rcx = v3169;

    // 0x1810154dc: mov r14, qword ptr [rbp - 0x28]
    r14 = v3110;

    // 0x1810154e0: sub rcx, r14
    rcx = t6;

    // 0x1810154e3: imul rcx, r10
    rcx = v3668;

    // 0x1810154e7: add rcx, r14
    rcx = t7;

    // 0x1810154ea: mov r12, qword ptr [rbp - 0x48]
    r12 = v2865;

    // 0x1810154fd: mov rax, r13
    rax = v3169;

    // 0x181015510: imul rcx, rax
    rcx = v3722;

    // 0x181015524: mov r11, r13
    r11 = v3169;

    // 0x181015543: or rax, rdx
    rax = v3756;

    // 0x181015549: mov rdx, r13
    rdx = v3169;

    // 0x18101556e: mov rdi, r14
    rdi = v3720;

    // 0x181015574: add rax, rdx
    rax = v3889;

    // 0x181015577: imul r8, r10
    r8 = v3011;

    // 0x18101557b: mov rsi, r13
    rsi = v3169;

    // 0x18101557e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2988;

    // 0x18101558c: sub r15, r8
    r15 = t8;

    // 0x181015592: add r9, r8
    r9 = t9;

    // 0x18101559f: add rdx, r9
    rdx = t10;

    // 0x1810155a2: mov r14, r12
    r14 = v3688;

    // 0x1810155a9: add rdx, r15
    rdx = v3966;

    // 0x1810155ba: mov r15, r13
    r15 = v3169;

    // 0x1810155ce: mov r12, qword ptr [rbp - 0x38]
    r12 = v3171;

    // 0x1810155e1: or r8, rsi
    r8 = v4014;

    // 0x1810155e4: mov rax, rdi
    rax = v3887;

    // 0x1810155ea: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3563;

    // 0x1810155f6: mov rcx, r11
    rcx = v4082;

    // 0x1810155fc: add r8, rax
    r8 = v4059;

    // 0x1810155ff: sub rcx, rax
    rcx = v4086;

    // 0x181015602: imul rcx, r10
    rcx = v4102;

    // 0x181015606: mov r13, qword ptr [rbp - 0x20]
    r13 = v2832;

    // 0x181015637: or r9, rax
    r9 = v4138;

    // 0x18101563a: mov rcx, rdi
    rcx = v3887;

    // 0x181015644: mov rdx, rsi
    rdx = v4076;

    // 0x181015647: add rcx, r9
    rcx = v4189;

    // 0x181015654: mov rsi, r13
    rsi = v4114;

    // 0x181015667: sub rbx, rcx
    rbx = t11;

    // 0x18101566a: add rax, rbx
    rax = t12;

    // 0x18101566d: mov r13, r10
    r13 = v3632;

    // 0x181015670: imul rax, r10
    rax = v4249;

    // 0x181015674: mov r8, r11
    r8 = v4082;

    // 0x18101567a: sub r8, rax
    r8 = t13;

    // 0x18101567d: add rax, rcx
    rax = t14;

    // 0x181015688: mov r9, qword ptr [rbp - 0x40]
    r9 = v3097;

    // 0x1810156ab: mov rsi, r15
    rsi = v4010;

    // 0x1810156cd: or rcx, rax
    rcx = v4353;

    // 0x1810156d0: mov r15, rdi
    r15 = v3887;

    // 0x1810156da: add r15, rcx
    r15 = v4385;

    // 0x1810156dd: mov rax, r11
    rax = v4082;

    // 0x1810156e3: imul rax, r10
    rax = v4416;

    // 0x1810156fb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3765;

    // 0x181015703: mov r11, r9
    r11 = v4458;

    // 0x18101570a: or rcx, r11
    rcx = v4432;

    // 0x181015737: add rcx, r8
    rcx = v4502;

    // 0x18101574a: mov r10, qword ptr [rbp - 0x20]
    r10 = v2832;

    // 0x181015751: mov r9, qword ptr [rbp - 0x28]
    r9 = v3913;

    // 0x181015765: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2988;

    // 0x18101577d: add r9, r11
    r9 = v4593;

    // 0x181015784: mov r15, r14
    r15 = v3974;

    // 0x1810157a0: mov r9, r12
    r9 = v4029;

    // 0x1810157ad: or rcx, rax
    rcx = v4634;

    // 0x1810157b7: mov rax, rdi
    rax = v4675;

    // 0x1810157bd: mov r12, qword ptr [rbp - 0x68]
    r12 = v3563;

    // 0x1810157c9: mov r8, r14
    r8 = v4693;

    // 0x1810157cf: add rcx, rax
    rcx = v4668;

    // 0x1810157d2: sub r8, rax
    r8 = v4697;

    // 0x1810157d5: imul r8, r13
    r8 = v4713;

    // 0x1810157f5: or rcx, rax
    rcx = v4733;

    // 0x1810157f8: mov rax, rdi
    rax = v4675;

    // 0x181015802: add rax, rcx
    rax = v4765;

    // 0x18101581f: mov r8, qword ptr [rbp - 0x78]
    r8 = v3058;

    // 0x181015823: sub r8, rax
    r8 = t15;

    // 0x181015826: add rcx, r8
    rcx = t16;

    // 0x181015829: imul rcx, r13
    rcx = v4823;

    // 0x18101582d: mov r8, r14
    r8 = v4693;

    // 0x181015833: sub r8, rcx
    r8 = t17;

    // 0x181015836: add rcx, rax
    rcx = t18;

    // 0x181015839: mov r11, qword ptr [rbp - 0x40]
    r11 = v3097;

    // 0x181015862: mov rdx, r14
    rdx = v4693;

    // 0x181015890: mov rax, rsi
    rax = v4347;

    // 0x1810158af: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3765;

    // 0x1810158b5: mov rsi, rbx
    rsi = v5003;

    // 0x1810158bc: or r8, rsi
    r8 = v4977;

    // 0x1810158e4: add r8, rcx
    r8 = v5069;

    // 0x181015919: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3171;

    // 0x181015924: or rbx, rcx
    rbx = v5089;

    // 0x181015934: mov r13, r10
    r13 = v4552;

    // 0x18101594c: mov rax, rdi
    rax = v5192;

    // 0x18101595c: lea rcx, [rdi + r9]
    rcx = v5188;

    // 0x181015977: mov r10, r12
    r10 = v4687;

    // 0x18101597e: sub r14, r10
    r14 = v5235;

    // 0x181015981: mov rsi, rdi
    rsi = v5192;

    // 0x1810159a3: mov r11, r9
    r11 = v5296;

    // 0x1810159ad: mov rsi, r11
    rsi = v5314;

    // 0x1810159bf: mov rdi, r11
    rdi = v5314;

    // 0x1810159de: mov r15, r9
    r15 = v5296;

    // 0x1810159e8: mov rsi, r15
    rsi = v5386;

    // 0x1810159ef: mov rax, r15
    rax = v5386;

    // 0x1810159fa: shr rax, cl
    rax = v5403;

    // 0x181015a1e: mov r12, r9
    r12 = v5296;

    // 0x181015a28: mov rsi, r12
    rsi = v5457;

    // 0x181015a2f: mov r11, r12
    r11 = v5457;

    // 0x181015a72: mov r15, r9
    r15 = v5296;

    // 0x181015a7c: mov rsi, r15
    rsi = v5559;

    // 0x181015a83: mov r12, r15
    r12 = v5559;

    // 0x181015aba: add rdx, r14
    rdx = v5249;

    // 0x181015aca: mov r11, qword ptr [rbp - 0x78]
    r11 = v3058;

    // 0x181015ace: add rcx, r11
    rcx = t19;

    // 0x181015ad1: sub rcx, rbx
    rcx = t20;

    // 0x181015ad4: lea rsi, [r10 + rbx]
    rsi = v5160;

    // 0x181015ad8: sub rcx, r10
    rcx = v5673;

    // 0x181015adb: mov r8, qword ptr [rbp - 0x30]
    r8 = v2897;

    // 0x181015adf: imul rdx, r8
    rdx = v5646;

    // 0x181015aed: sub rcx, rdx
    rcx = t21;

    // 0x181015afa: add rdx, rcx
    rdx = t22;

    // 0x181015b28: mov rax, qword ptr [rbp - 0x80]
    rax = v2988;

    // 0x181015b30: mov rdx, r11
    rdx = v5663;

    // 0x181015b33: sub rdx, rsi
    rdx = t23;

    // 0x181015b3d: add r10, rdx
    r10 = t24;

    // 0x181015b40: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3913;

    // 0x181015b47: imul r10, r8
    r10 = v5798;

    // 0x181015b5c: mov rcx, rdx
    rcx = v5822;

    // 0x181015b5f: sub rcx, r10
    rcx = t25;

    // 0x181015b7b: add r10, rdx
    r10 = t26;

    // 0x181015b7e: add r10, rcx
    r10 = v5876;

    // 0x181015b8e: mov rdx, r11
    rdx = v5663;

    // 0x181015b95: sub rdx, rax
    rdx = t27;

    // 0x181015b98: add rdx, rcx
    rdx = t28;

    // 0x181015ba5: add r12, rdx
    r12 = t29;

    // 0x181015bb2: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4347;

    // 0x181015bb9: mov rdi, r8
    rdi = v5933;

    // 0x181015bbc: xor rdi, rdx
    rdi = v5931;

    // 0x181015bc3: mov rsi, rdi
    rsi = v5944;

    // 0x181015bca: mov rax, rdi
    rax = v5944;

    // 0x181015bf2: mov r11, r8
    r11 = v5933;

    // 0x181015bf5: xor r11, rdi
    r11 = v6001;

    // 0x181015bfc: mov rsi, r11
    rsi = v6012;

    // 0x181015c03: mov rdx, r11
    rdx = v6012;

    // 0x181015c1d: mov r15, r8
    r15 = v5933;

    // 0x181015c20: xor r15, r14
    r15 = v6052;

    // 0x181015c27: mov rsi, r15
    rsi = v6063;

    // 0x181015c2e: mov r11, r15
    r11 = v6063;

    // 0x181015c53: mov r14, r8
    r14 = v5933;

    // 0x181015c56: xor r14, rdi
    r14 = v6118;

    // 0x181015c5d: mov rsi, r14
    rsi = v6129;

    // 0x181015c64: mov r15, r14
    r15 = v6129;

    // 0x181015c95: mov rax, qword ptr [rbp - 0x48]
    rax = v2865;

    // 0x181015c99: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5726;

    // 0x181015cc3: mov r12, qword ptr [rbp - 0x18]
    r12 = v5986;

    // 0x181015cee: mov rsi, r8
    rsi = v5933;

    // 0x181015cf1: xor rsi, r14
    rsi = v6302;

    // 0x181015cf8: mov rax, rsi
    rax = v6313;

    // 0x181015cff: mov r12, rsi
    r12 = v6313;

    // 0x181015d2d: mov rdi, rax
    rdi = v6378;

    // 0x181015d3e: xor r8, rax
    r8 = v6398;

    // 0x181015d45: mov rsi, r8
    rsi = v6407;

    // 0x181015d4c: mov r11, r8
    r11 = v6407;

    // 0x181015d6c: mov rax, r11
    rax = v6451;

    // 0x181015d6f: sub rax, r15
    rax = v6473;

    // 0x181015d84: add rcx, r15
    rcx = v6469;

    // 0x181015d87: mov r8, rcx
    r8 = v6497;

    // 0x181015d9b: mov r14, qword ptr [rbp - 0x90]
    r14 = v5192;

    // 0x181015da2: mov rax, r14
    rax = v6520;

    // 0x181015da5: xor rax, rsi
    rax = v6518;

    // 0x181015dac: mov rdx, rax
    rdx = v6531;

    // 0x181015db3: mov r15, rax
    r15 = v6531;

    // 0x181015dd2: mov rdx, r14
    rdx = v6520;

    // 0x181015dd5: xor rdx, rax
    rdx = v6573;

    // 0x181015ddc: mov rdi, rdx
    rdi = v6584;

    // 0x181015de3: mov r12, rdx
    r12 = v6584;

    // 0x181015dfc: mov rax, qword ptr [rbp - 0x20]
    rax = v2832;

    // 0x181015e00: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2897;

    // 0x181015e14: sub r11, r8
    r11 = v6654;

    // 0x181015e17: imul r11, rax
    r11 = v6656;

    // 0x181015e3a: mov rdi, r14
    rdi = v6520;

    // 0x181015e3d: xor rdi, rax
    rdi = v6694;

    // 0x181015e44: mov rdx, rdi
    rdx = v6705;

    // 0x181015e4b: mov r12, rdi
    r12 = v6705;

    // 0x181015e60: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5096;

    // 0x181015e96: mov rdi, r14
    rdi = v6520;

    // 0x181015e99: xor rdi, rax
    rdi = v6793;

    // 0x181015ea0: mov rdx, rdi
    rdx = v6804;

    // 0x181015ea7: mov r12, rdi
    r12 = v6804;

    // 0x181015eb5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5697;

    // 0x181015ebc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6202;

    // 0x181015ec4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6217;

    // 0x181015efb: mov r10, rax
    r10 = v6895;

    // 0x181015f08: xor r14, rax
    r14 = v6904;

    // 0x181015f0f: mov rdx, r14
    rdx = v6913;

    // 0x181015f16: mov rdi, r14
    rdi = v6913;

    // 0x181015f27: mov r12, r10
    r12 = v6946;

    // 0x181015f38: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6497;

    // 0x181015f3f: lea r14, [r8 + r11]
    r14 = v6664;

    // 0x181015f57: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5624;

    // 0x181015f73: mov rdx, r9
    rdx = v7046;

    // 0x181015f7a: mov rdi, r9
    rdi = v7046;

    // 0x181015fa1: mov rax, rdi
    rax = v7090;

    // 0x181015fa7: sub rax, r10
    rax = v7114;

    // 0x181015fc2: add r11, r10
    r11 = v6664;

    // 0x181015fcc: lea rax, [r11 + r8]
    rax = v7155;

    // 0x181015fd0: mov r13, r8
    r13 = v6984;

    // 0x181015fd3: add rax, r12
    rax = v7174;

    // 0x181015fed: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4347;

    // 0x181015ff4: mov rdi, r10
    rdi = v7198;

    // 0x181015ff7: xor rdi, rsi
    rdi = v7196;

    // 0x181015ffe: mov rdx, rdi
    rdx = v7209;

    // 0x181016005: mov r15, qword ptr [rbp - 0x20]
    r15 = v2832;

    // 0x181016010: mov r9, rdi
    r9 = v7209;

    // 0x18101602a: mov r11, r10
    r11 = v7198;

    // 0x18101602d: xor r11, rdi
    r11 = v7268;

    // 0x181016034: mov rdx, r11
    rdx = v7279;

    // 0x18101603b: mov r8, r11
    r8 = v7279;

    // 0x181016060: mov rdi, r10
    rdi = v7198;

    // 0x181016063: xor rdi, rsi
    rdi = v7334;

    // 0x18101606a: mov rdx, rdi
    rdx = v7345;

    // 0x181016071: mov r11, rdi
    r11 = v7345;

    // 0x18101607b: shr r11, cl
    r11 = v7362;

    // 0x1810160a2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2865;

    // 0x1810160c9: mov rdi, r10
    rdi = v7198;

    // 0x1810160cc: xor rdi, rsi
    rdi = v7458;

    // 0x1810160d3: mov rdx, rdi
    rdx = v7469;

    // 0x1810160da: mov r8, rdi
    r8 = v7469;

    // 0x18101610b: mov r8, rdx
    r8 = v7536;

    // 0x181016118: xor r10, rsi
    r10 = v7545;

    // 0x18101611f: mov rdx, r10
    rdx = v7554;

    // 0x181016126: mov r11, r10
    r11 = v7554;

    // 0x181016147: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3019;

    // 0x181016155: add r13, rdi
    r13 = v7607;

    // 0x181016158: mov r10, qword ptr [rbp - 0x68]
    r10 = v3563;

    // 0x18101616a: mov rax, qword ptr [rbp - 0x18]
    rax = v6258;

    // 0x18101617c: sub rdi, r15
    rdi = v7607;

    // 0x181016197: sub r11, qword ptr [rbp - 0x90]
    r11 = v7718;

    // 0x18101619e: sub r11, r12
    r11 = v7726;

    // 0x1810161a1: sub r11, r14
    r11 = v7734;

    // 0x1810161b1: mov rdx, r13
    rdx = v7625;

    // 0x1810161bb: add rdx, r12
    rdx = v7762;

    // 0x1810161be: add rdx, r14
    rdx = v7770;

    // 0x1810161ce: mov rsi, r8
    rsi = v7543;

    // 0x1810161d5: add r9, rax
    r9 = v7788;

    // 0x1810161d8: mov r14, r9
    r14 = v7802;

    // 0x1810161e2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3032;

    // 0x1810161e9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3084;

    // 0x1810161f0: sub r8, r11
    r8 = t30;

    // 0x1810161f3: mov rax, qword ptr [rbp - 0x60]
    rax = v6636;

    // 0x1810161f7: or rax, qword ptr [rbp - 0x30]
    rax = v7835;

    // 0x1810161fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6378;

    // 0x1810161ff: or r10, rdx
    r10 = v7844;

    // 0x181016202: mov rcx, r10
    rcx = v7846;

    // 0x181016205: or rcx, rax
    rcx = v7837;

    // 0x181016208: or rcx, rsi
    rcx = v7855;

    // 0x18101620b: mov r13, rsi
    r13 = v7796;

    // 0x18101620e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6946;

    // 0x181016212: or rcx, rsi
    rcx = v7862;

    // 0x181016215: mov r9, qword ptr [rbp - 0x38]
    r9 = v7019;

    // 0x181016219: or rcx, r9
    rcx = v7873;

    // 0x18101621c: imul r8, rcx
    r8 = v7827;

    // 0x181016220: add r8, r11
    r8 = t31;

    // 0x181016223: mov r11, qword ptr [rbp - 0x100]
    r11 = v2673;

    // 0x18101623f: mov r12, qword ptr [rbp - 0x108]
    r12 = v3045;

    // 0x181016246: sub r12, r8
    r12 = t32;

    // 0x181016253: add r14, r12
    r14 = t33;

    // 0x181016256: imul r14, rcx
    r14 = v7946;

    // 0x181016267: add rcx, r14
    rcx = t34;

    // 0x181016277: mov rdx, r13
    rdx = v7869;

    // 0x181016281: or rax, r13
    rax = v7837;

    // 0x181016284: or rax, rcx
    rax = v8009;

    // 0x181016287: mov r8, qword ptr [rbp - 0x78]
    r8 = v3058;

    // 0x18101628b: mov rcx, r8
    rcx = v8023;

    // 0x18101628e: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4347;

    // 0x181016295: sub rcx, r13
    rcx = v8025;

    // 0x181016298: or rax, rsi
    rax = v8016;

    // 0x18101629b: or rax, r9
    rax = v8037;

    // 0x18101629e: mov rsi, r9
    rsi = v7880;

    // 0x1810162a1: imul rax, rcx
    rax = v8029;

    // 0x1810162a5: add rax, r13
    rax = v8053;

    // 0x1810162b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3071;

    // 0x1810162c0: imul rax, rcx
    rax = t35;

    // 0x1810162c8: add rax, rcx
    rax = v8078;

    // 0x1810162d2: mov r14, qword ptr [rbp - 0x28]
    r14 = v5822;

    // 0x1810162e8: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5775;

    // 0x1810162f2: sub r13, r10
    r13 = v8121;

    // 0x181016302: mov rcx, r8
    rcx = v8023;

    // 0x181016305: imul rcx, rax
    rcx = t36;

    // 0x181016309: sub rcx, r12
    rcx = t37;

    // 0x18101630c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6636;

    // 0x181016310: imul r13, rdx
    r13 = v8139;

    // 0x181016314: sub rcx, r10
    rcx = v8153;

    // 0x181016317: lea r9, [r10 + r13]
    r9 = v8163;

    // 0x18101631f: sub rcx, r13
    rcx = t38;

    // 0x181016322: mov rax, qword ptr [rbp - 0x68]
    rax = v3563;

    // 0x181016326: or rax, rdx
    rax = v8161;

    // 0x181016342: lea r10, [r12 + r8]
    r10 = v8211;

    // 0x181016346: imul r10, rax
    r10 = v8213;

    // 0x18101634a: mov rax, r14
    rax = v8107;

    // 0x181016364: mov r13, qword ptr [rbp - 0x10]
    r13 = v6946;

    // 0x181016370: sub rcx, r13
    rcx = v8188;

    // 0x18101637d: add rax, rcx
    rax = t39;

    // 0x181016380: imul rbx, rdx
    rbx = v7691;

    // 0x181016384: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7681;

    // 0x18101639f: add r15, rbx
    r15 = v8286;

    // 0x1810163a9: add r15, rcx
    r15 = v8318;

    // 0x1810163ac: sub rdi, rcx
    rdi = v8326;

    // 0x1810163bc: mov rbx, r15
    rbx = v8338;

    // 0x1810163bf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7425;

    // 0x1810163c7: sub rdi, r9
    rdi = v8346;

    // 0x1810163db: sub r12, r14
    r12 = v8240;

    // 0x1810163e5: sub r12, r8
    r12 = v8394;

    // 0x1810163f9: sub r12, rsi
    r12 = v8414;

    // 0x181016409: mov r15, qword ptr [rbp - 0x88]
    r15 = v7869;

    // 0x181016418: or r15, rdx
    r15 = v8366;

    // 0x18101641b: mov r12, qword ptr [rbp - 0x28]
    r12 = v8221;

    // 0x18101641f: sub r12, r13
    r12 = v8471;

    // 0x181016422: sub r12, rax
    r12 = v8473;

    // 0x181016429: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5857;

    // 0x181016434: add r15, r13
    r15 = v8264;

    // 0x181016437: add r15, rax
    r15 = v8390;

    // 0x18101643a: add r15, r12
    r15 = v8489;

    // 0x181016444: add r9, rbx
    r9 = v8364;

    // 0x181016454: add rax, rcx
    rax = v8548;

    // 0x18101645e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7643;

    // 0x181016474: add rax, rcx
    rax = v8583;

    // 0x18101648d: add rax, qword ptr [rbp - 0x80]
    rax = v2988;

    // 0x181016494: add rax, r14
    rax = v8624;

    // 0x181016497: add rax, r8
    rax = v8632;

    // 0x18101649a: add rax, rsi
    rax = v8640;

    // 0x18101649d: add rax, rdi
    rax = v8648;

    // 0x1810164b4: mov r12, r11
    r12 = v7901;

    // 0x1810164be: pop rbp
    rbp = v2057;

    // 0x1814b9697: mov rbp, rsp
    rbp = v8697;

    // 0x1814b96a1: mov r8, qword ptr [r12 + 0xb8]
    r8 = v8057;

    // 0x1814b96ad: mov r14, qword ptr [r12 + 0x170]
    r14 = v8519;

    // 0x1814b96b5: mov r15, qword ptr [r12 + 0x198]
    r15 = v8556;

    // 0x1814b96fc: sub rax, r8
    rax = t40;

    // 0x1814b9703: sub rax, rdi
    rax = t41;

    // 0x1814b9710: add rcx, rax
    rcx = t42;

    // 0x1814b9713: imul rcx, rdx
    rcx = v8825;

    // 0x1814b9717: mov r11, rdx
    r11 = v8792;

    // 0x1814b971a: add rdi, r8
    rdi = t43;

    // 0x1814b971d: add rdi, rcx
    rdi = t44;

    // 0x1814b972a: mov r8, r14
    r8 = v8732;

    // 0x1814b972d: xor r8, rax
    r8 = v8855;

    // 0x1814b9734: mov rdx, r8
    rdx = v8866;

    // 0x1814b9744: mov r9, r8
    r9 = v8866;

    // 0x1814b9762: mov r8, r14
    r8 = v8732;

    // 0x1814b9765: xor r8, rax
    r8 = v8927;

    // 0x1814b976c: mov rdx, r8
    rdx = v8938;

    // 0x1814b9773: mov r10, r8
    r10 = v8938;

    // 0x1814b97a3: mov r10, r14
    r10 = v8732;

    // 0x1814b97a6: xor r10, rax
    r10 = v9000;

    // 0x1814b97ad: mov rdx, r10
    rdx = v9011;

    // 0x1814b97b4: mov rbx, r10
    rbx = v9011;

    // 0x1814b97f2: mov r10, r14
    r10 = v8732;

    // 0x1814b97fc: xor r10, r8
    r10 = v9102;

    // 0x1814b9803: mov rdx, r10
    rdx = v9124;

    // 0x1814b980a: mov rbx, r10
    rbx = v9124;

    // 0x1814b9838: mov rdx, rcx
    rdx = v9189;

    // 0x1814b9859: mov r13, r15
    r13 = v8734;

    // 0x1814b987a: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1814b9886: mov r8, r11
    r8 = v8837;

    // 0x1814b9889: imul rax, r11
    rax = v9239;

    // 0x1814b98c0: mov rcx, qword ptr [r12]
    rcx = v7810;

    // 0x1814b98cb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814b98d4: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7893;

    // 0x1814b98e0: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1814b98ef: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v7968;

    // 0x1814b98f7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1814b990b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814b997c: mov r9, qword ptr [rbp - 0x20]
    r9 = v8796;

    // 0x1814b9980: mov rdi, r9
    rdi = v9498;

    // 0x1814b9983: sub rdi, rbx
    rdi = t45;

    // 0x1814b9986: sub rdi, rax
    rdi = t46;

    // 0x1814b9993: add r10, rdi
    r10 = t47;

    // 0x1814b9996: mov r14, qword ptr [rbp - 0x40]
    r14 = v8719;

    // 0x1814b999a: add rbx, r14
    rbx = t48;

    // 0x1814b999d: add rbx, rax
    rbx = t49;

    // 0x1814b99a0: imul r10, rdx
    r10 = v9520;

    // 0x1814b99a4: add rbx, r10
    rbx = t50;

    // 0x1814b99b8: sub rax, rsi
    rax = t51;

    // 0x1814b99c5: add rdi, rax
    rdi = t52;

    // 0x1814b99c8: imul rdi, r8
    rdi = v9588;

    // 0x1814b99cc: add rdi, rsi
    rdi = t53;

    // 0x1814b99ea: mov rdi, r9
    rdi = v9498;

    // 0x1814b99ed: sub rdi, rax
    rdi = t54;

    // 0x1814b99fa: add r10, rdi
    r10 = t55;

    // 0x1814b99fd: imul r10, r8
    r10 = v9642;

    // 0x1814b9a01: add rax, r14
    rax = t56;

    // 0x1814b9a04: add rax, r10
    rax = t57;

    // 0x1814b9a22: mov rdi, r9
    rdi = v9498;

    // 0x1814b9a25: sub rdi, rax
    rdi = t58;

    // 0x1814b9a32: add r10, rdi
    r10 = t59;

    // 0x1814b9a35: imul r10, r8
    r10 = v9700;

    // 0x1814b9a39: add rax, r14
    rax = t60;

    // 0x1814b9a3c: add rax, r10
    rax = t61;

    // 0x1814b9a5a: mov rax, r9
    rax = v9498;

    // 0x1814b9a5d: mov r10, r9
    r10 = v9498;

    // 0x1814b9a60: sub rax, r15
    rax = t62;

    // 0x1814b9a6d: add rdi, rax
    rdi = t63;

    // 0x1814b9a74: imul rdi, r8
    rdi = v9772;

    // 0x1814b9a78: add r15, r14
    r15 = t64;

    // 0x1814b9a7b: add r15, rdi
    r15 = t65;

    // 0x1814b9a8b: sub r10, rdi
    r10 = t66;

    // 0x1814b9a98: add rax, r10
    rax = t67;

    // 0x1814b9a9b: imul rax, r8
    rax = v9830;

    // 0x1814b9aac: sub r11, r14
    r11 = t68;

    // 0x1814b9aaf: add rbx, r11
    rbx = t69;

    // 0x1814b9ab2: sub rbx, rdi
    rbx = t70;

    // 0x1814b9ab5: sub rbx, rax
    rbx = t71;

    // 0x1814b9ac2: add r10, rbx
    r10 = t72;

    // 0x1814b9ac5: imul r10, rdx
    r10 = v9885;

    // 0x1814b9b05: add rbx, r11
    rbx = t73;

    // 0x1814b9b08: sub rbx, rdi
    rbx = t74;

    // 0x1814b9b0b: sub rbx, rax
    rbx = t75;

    // 0x1814b9b0e: sub rbx, r10
    rbx = t76;

    // 0x1814b9b1b: add r8, rbx
    r8 = t77;

    // 0x1814b9b1e: add rdi, r14
    rdi = t78;

    // 0x1814b9b21: add rdi, rax
    rdi = t79;

    // 0x1814b9b24: add rdi, r10
    rdi = t80;

    // 0x1814b9b27: imul r8, rsi
    r8 = v9996;

    // 0x1814b9b2b: add rdi, r8
    rdi = t81;

    // 0x1814b9b32: lea r8d, [r14 + 0x10]
    r8 = t82;

    // 0x1814b9b36: mov eax, r8d
    rax = t82;

    // 0x1814b9b39: and eax, 0x1fffffff
    rax = t83;

    // 0x1814b9b3e: mov r10, r14
    r10 = v9528;

    // 0x1814b9b41: mov r13, r14
    r13 = v9528;

    // 0x1814b9b44: shr r10, 0x1d
    r10 = t84;

    // 0x1814b9b4d: setb bl
    rbx = t85;

    // 0x1814b9b50: add r10d, ebx
    r10 = t86;

    // 0x1814b9b53: mov r14, r10
    r14 = v10093;

    // 0x1814b9b56: shl r14, 0x1d
    r14 = t87;

    // 0x1814b9b5a: or rax, r14
    rax = t88;

    // 0x1814b9b5d: mov r14, r13
    r14 = v10066;

    // 0x1814b9b60: shr r14, 0x3a
    r14 = t89;

    // 0x1814b9b6b: sete r10b
    r10 = t90;

    // 0x1814b9b6f: and bl, r10b
    rbx = t91;

    // 0x1814b9b72: add bl, r14b
    rbx = t92;

    // 0x1814b9b7f: and r14, rax
    r14 = t93;

    // 0x1814b9b82: movzx eax, bl
    rax = t94;

    // 0x1814b9b85: shl rax, 0x3a
    rax = t95;

    // 0x1814b9b89: or r14, rax
    r14 = t96;

    // 0x1814b9b93: mov r11, qword ptr [rbp - 0x18]
    r11 = v9433;

    // 0x1814b9b97: sub r14, r11
    r14 = v10170;

    // 0x1814b9b9a: mov rcx, r13
    rcx = v10066;

    // 0x1814b9b9d: mov r9, qword ptr [rbp - 0x48]
    r9 = v9446;

    // 0x1814b9ba1: sbb r13, r9
    r13 = t97;

    // 0x1814b9bab: imul r13, rdx
    r13 = v10202;

    // 0x1814b9baf: imul r14, rdx
    r14 = v10190;

    // 0x1814b9bb3: mov rdx, r14
    rdx = v10225;

    // 0x1814b9bb6: add rdx, r11
    rdx = v10229;

    // 0x1814b9bc0: mov r12, r13
    r12 = v10221;

    // 0x1814b9bc3: adc r12, r9
    r12 = t98;

    // 0x1814b9bcb: mov r10d, ecx
    r10 = t99;

    // 0x1814b9bce: and r10d, ebx
    r10 = t100;

    // 0x1814b9bd1: and r8d, ebx
    r8 = t101;

    // 0x1814b9bd4: mov rax, rcx
    rax = v10198;

    // 0x1814b9bd7: mov rdi, rcx
    rdi = v10198;

    // 0x1814b9bda: shr rax, 0x1a
    rax = t102;

    // 0x1814b9bde: mov ecx, eax
    rcx = t103;

    // 0x1814b9be0: and ecx, ebx
    rcx = t104;

    // 0x1814b9be5: adc eax, 0
    rax = t105;

    // 0x1814b9be8: and ebx, eax
    rbx = t106;

    // 0x1814b9bea: shl rax, 0x1a
    rax = t107;

    // 0x1814b9bee: or r8, rax
    r8 = t108;

    // 0x1814b9bf1: mov rax, rdi
    rax = v10283;

    // 0x1814b9bf4: shr rax, 0x34
    rax = t109;

    // 0x1814b9bfa: adc ax, 0
    rax = t110;

    // 0x1814b9c08: and rcx, r8
    rcx = t111;

    // 0x1814b9c0b: movzx eax, ax
    rax = t112;

    // 0x1814b9c0e: shl rax, 0x34
    rax = t113;

    // 0x1814b9c12: or rcx, rax
    rcx = t114;

    // 0x1814b9c1c: mov r8, rcx
    r8 = v10387;

    // 0x1814b9c1f: sub r8, r11
    r8 = v10405;

    // 0x1814b9c22: mov rbx, rdi
    rbx = v10283;

    // 0x1814b9c25: sbb rbx, r9
    rbx = t115;

    // 0x1814b9c28: sub r8, r14
    r8 = t116;

    // 0x1814b9c2b: sbb rbx, r13
    rbx = t117;

    // 0x1814b9c38: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9381;

    // 0x1814b9c47: imul rbx, rsi
    rbx = v10433;

    // 0x1814b9c4b: imul r8, rsi
    r8 = v10425;

    // 0x1814b9c4f: add r8, rdx
    r8 = t118;

    // 0x1814b9c52: adc rbx, r12
    rbx = t119;

    // 0x1814b9c5f: mov r13, qword ptr [rbp - 0x38]
    r13 = v9227;

    // 0x1814b9c66: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8796;

    // 0x1814b9c6a: sub rdx, rcx
    rdx = t120;

    // 0x1814b9c77: add rax, rdx
    rax = t121;

    // 0x1814b9c7a: imul rax, qword ptr [rbp - 0x10]
    rax = v10507;

    // 0x1814b9c7f: add rcx, rdi
    rcx = t122;

    // 0x1814b9c82: mov rdi, rcx
    rdi = v10519;

    // 0x1814b9c8f: mov r15, qword ptr [rbp - 0x98]
    r15 = v8732;

    // 0x1814b9c96: mov r9, r15
    r9 = v10531;

    // 0x1814b9c99: xor r9, r14
    r9 = v10529;

    // 0x1814b9ca0: mov rdx, r9
    rdx = v10542;

    // 0x1814b9ca7: mov rsi, r9
    rsi = v10542;

    // 0x1814b9caa: mov cl, byte ptr [rbp - 0x30]
    rcx = t123;

    // 0x1814b9cb5: add rdi, rax
    rdi = t124;

    // 0x1814b9cbf: mov r12, rsi
    r12 = v10594;

    // 0x1814b9ccc: mov r10, r15
    r10 = v10531;

    // 0x1814b9ccf: mov rdi, r15
    rdi = v10531;

    // 0x1814b9cd2: xor r10, rsi
    r10 = v10603;

    // 0x1814b9cd9: mov rdx, r10
    rdx = v10616;

    // 0x1814b9ce7: mov r9, r10
    r9 = v10616;

    // 0x1814b9d14: mov r10, r15
    r10 = v10531;

    // 0x1814b9d17: xor r10, rsi
    r10 = v10699;

    // 0x1814b9d1e: mov rdx, r10
    rdx = v10710;

    // 0x1814b9d25: mov r11, r10
    r11 = v10710;

    // 0x1814b9d53: mov r11, r15
    r11 = v10531;

    // 0x1814b9d56: xor r11, r10
    r11 = v10770;

    // 0x1814b9d5d: mov rdx, r11
    rdx = v10781;

    // 0x1814b9d64: mov r14, r11
    r14 = v10781;

    // 0x1814b9d9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v9272;

    // 0x1814b9dae: sub r11, r14
    r11 = v10866;

    // 0x1814b9db8: imul r11, rdx
    r11 = v10868;

    // 0x1814b9dd0: xor r15, r10
    r15 = v10909;

    // 0x1814b9dd7: mov rdx, r15
    rdx = v10918;

    // 0x1814b9dde: mov r12, r15
    r12 = v10918;

    // 0x1814b9e10: mov r15, rdx
    r15 = v10985;

    // 0x1814b9e21: mov r10, rdi
    r10 = v10607;

    // 0x1814b9e24: xor r10, rsi
    r10 = v11005;

    // 0x1814b9e2b: mov rdx, r10
    rdx = v11016;

    // 0x1814b9e32: mov rdi, r10
    rdi = v11016;

    // 0x1814b9e3c: shr rdi, cl
    rdi = v11033;

    // 0x1814b9e50: add r11, r14
    r11 = v10889;

    // 0x1814b9e53: mov rax, rdi
    rax = v11060;

    // 0x1814b9e6a: add r13, r11
    r13 = v11078;

    // 0x1814b9e77: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8719;

    // 0x1814b9e7b: mov r11, rsi
    r11 = v11120;

    // 0x1814b9e7e: xor r11, r10
    r11 = t125;

    // 0x1814b9e81: imul r11, r10
    r11 = t126;

    // 0x1814b9e85: mov rdx, r11
    rdx = v11131;

    // 0x1814b9e88: shr rdx, 0x3c
    rdx = t127;

    // 0x1814b9e8c: mov r15, qword ptr [rbp - 0x38]
    r15 = v9227;

    // 0x1814b9e97: mov r9, r11
    r9 = v11131;

    // 0x1814b9e9c: shr r9, cl
    r9 = t128;

    // 0x1814b9e9f: mov ecx, edx
    rcx = t129;

    // 0x1814b9ea1: shr r9, cl
    r9 = t130;

    // 0x1814b9ea4: xor r9, r11
    r9 = t131;

    // 0x1814b9ea7: imul r9, r10
    r9 = t132;

    // 0x1814b9eb5: mov r14, rsi
    r14 = v11120;

    // 0x1814b9eb8: xor r14, r10
    r14 = t133;

    // 0x1814b9ebb: imul r14, r10
    r14 = t134;

    // 0x1814b9ebf: mov rdx, r14
    rdx = v11206;

    // 0x1814b9ec2: shr rdx, 0x3c
    rdx = t135;

    // 0x1814b9ec6: mov r11, r14
    r11 = v11206;

    // 0x1814b9ecb: shr r11, cl
    r11 = t136;

    // 0x1814b9ece: mov ecx, edx
    rcx = t137;

    // 0x1814b9ed0: shr r11, cl
    r11 = t138;

    // 0x1814b9ed3: xor r11, r14
    r11 = t139;

    // 0x1814b9ed6: imul r11, r10
    r11 = t140;

    // 0x1814b9edd: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9321;

    // 0x1814b9efb: imul r14, rcx
    r14 = v11264;

    // 0x1814b9eff: xor r9, r11
    r9 = t141;

    // 0x1814b9f0e: xor rcx, r9
    rcx = t142;

    // 0x1814b9f18: sete dl
    rdx = t143;

    // 0x1814b9f1b: mov rdi, rdx
    rdi = v11323;

    // 0x1814b9f2f: mov r10, rsi
    r10 = v11120;

    // 0x1814b9f32: xor r10, r9
    r10 = t144;

    // 0x1814b9f35: imul r10, r9
    r10 = t145;

    // 0x1814b9f39: mov rdx, r10
    rdx = v11349;

    // 0x1814b9f3c: shr rdx, 0x3c
    rdx = t146;

    // 0x1814b9f40: mov r15, r10
    r15 = v11349;

    // 0x1814b9f45: shr r15, cl
    r15 = t147;

    // 0x1814b9f48: mov ecx, edx
    rcx = t148;

    // 0x1814b9f4a: shr r15, cl
    r15 = t149;

    // 0x1814b9f4d: movq xmm0, rbx
    zmm0 = t150;

    // 0x1814b9f52: movq xmm1, r8
    zmm1 = t151;

    // 0x1814b9f57: xor r15, r10
    r15 = t152;

    // 0x1814b9f5a: imul r15, r9
    r15 = t153;

    // 0x1814b9f5e: xor r15, r11
    r15 = t154;

    // 0x1814b9f6b: xor rcx, r15
    rcx = t155;

    // 0x1814b9f75: punpcklqdq xmm1, xmm0
    zmm1 = t156;

    // 0x1814b9f79: sete bl
    rbx = t157;

    // 0x1814b9f89: mov r9, rsi
    r9 = v11120;

    // 0x1814b9f8c: xor r9, r8
    r9 = t158;

    // 0x1814b9f8f: imul r9, r8
    r9 = t159;

    // 0x1814b9f93: mov rdx, r9
    rdx = v11447;

    // 0x1814b9f96: shr rdx, 0x3c
    rdx = t160;

    // 0x1814b9f9a: mov r10, r9
    r10 = v11447;

    // 0x1814b9f9f: shr r10, cl
    r10 = t161;

    // 0x1814b9fa2: mov ecx, edx
    rcx = t162;

    // 0x1814b9fa4: shr r10, cl
    r10 = t163;

    // 0x1814b9fb1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10032;

    // 0x1814b9fba: xor r10, r9
    r10 = t164;

    // 0x1814b9fbd: imul r10, r8
    r10 = t165;

    // 0x1814b9fc1: mov r8d, edi
    r8 = t166;

    // 0x1814b9fc4: and r8b, bl
    r8 = t167;

    // 0x1814b9fc7: and r8b, r12b
    r8 = t168;

    // 0x1814b9fca: xor r10, r11
    r10 = t169;

    // 0x1814b9fd9: xor rcx, r10
    rcx = t170;

    // 0x1814b9fe3: sete dl
    rdx = t171;

    // 0x1814b9ff3: xor rsi, rdi
    rsi = t172;

    // 0x1814b9ff6: imul rsi, rdi
    rsi = t173;

    // 0x1814b9ffa: mov rdx, rsi
    rdx = v11584;

    // 0x1814b9ffd: shr rdx, 0x3c
    rdx = t174;

    // 0x1814ba001: mov r9, rsi
    r9 = v11584;

    // 0x1814ba006: shr r9, cl
    r9 = t175;

    // 0x1814ba009: mov ecx, edx
    rcx = t176;

    // 0x1814ba00b: shr r9, cl
    r9 = t177;

    // 0x1814ba00e: xor r9, rsi
    r9 = t178;

    // 0x1814ba011: imul r9, rdi
    r9 = t179;

    // 0x1814ba015: xor r9, r11
    r9 = t180;

    // 0x1814ba018: mov r12, r13
    r12 = v11110;

    // 0x1814ba01f: sub r9, r13
    r9 = t181;

    // 0x1814ba022: mov rbx, r14
    rbx = v11285;

    // 0x1814ba029: sub r9, r14
    r9 = t182;

    // 0x1814ba048: mov r11, rax
    r11 = v11680;

    // 0x1814ba04b: mov r15, rax
    r15 = v11680;

    // 0x1814ba04e: xor r11, r10
    r11 = v11684;

    // 0x1814ba055: mov rdx, r11
    rdx = v11697;

    // 0x1814ba05c: mov r13, qword ptr [rbp - 0x38]
    r13 = v9227;

    // 0x1814ba067: mov rdi, r11
    rdi = v11697;

    // 0x1814ba07e: add r14, r9
    r14 = t183;

    // 0x1814ba092: mov r10, r15
    r10 = v11688;

    // 0x1814ba095: mov rsi, r15
    rsi = v11688;

    // 0x1814ba098: xor r10, r9
    r10 = v11770;

    // 0x1814ba09f: mov rdx, r10
    rdx = v11783;

    // 0x1814ba0a6: mov r11, r10
    r11 = v11783;

    // 0x1814ba0b0: shr r11, cl
    r11 = v11800;

    // 0x1814ba0ba: movzx ecx, r8b
    rcx = t184;

    // 0x1814ba0be: and ecx, dword ptr [rbp - 0x48]
    rcx = t185;

    // 0x1814ba0c5: imul r14, rcx
    r14 = t186;

    // 0x1814ba0cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9951;

    // 0x1814ba0d6: lea r13, [rbx + r14]
    r13 = t187;

    // 0x1814ba0da: add r13, r12
    r13 = t188;

    // 0x1814ba0e7: sub r9, r13
    r9 = t189;

    // 0x1814ba0f1: imul r9, rcx
    r9 = v11877;

    // 0x1814ba117: mov r10, rsi
    r10 = v11774;

    // 0x1814ba11a: mov rbx, rsi
    rbx = v11774;

    // 0x1814ba11d: xor r10, r8
    r10 = v11925;

    // 0x1814ba124: mov rdx, r10
    rdx = v11938;

    // 0x1814ba12b: mov r11, r10
    r11 = v11938;

    // 0x1814ba142: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9381;

    // 0x1814ba146: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10575;

    // 0x1814ba17b: mov r10, rbx
    r10 = v11929;

    // 0x1814ba185: xor r10, r8
    r10 = v12029;

    // 0x1814ba18c: mov rdx, r10
    rdx = v12051;

    // 0x1814ba193: mov r11, r10
    r11 = v12051;

    // 0x1814ba1d5: xor rbx, r10
    rbx = v12144;

    // 0x1814ba1dc: mov rdx, rbx
    rdx = v12153;

    // 0x1814ba1e3: mov rsi, rbx
    rsi = v12153;

    // 0x1814ba201: mov rax, rsi
    rax = v12197;

    // 0x1814ba20c: sub rax, r14
    rax = t190;

    // 0x1814ba20f: sub rax, r9
    rax = t191;

    // 0x1814ba21c: add rcx, rax
    rcx = t192;

    // 0x1814ba21f: add r13, qword ptr [rbp - 0xd0]
    r13 = t193;

    // 0x1814ba226: add r13, r9
    r13 = t194;

    // 0x1814ba233: add rax, r13
    rax = t195;

    // 0x1814ba245: add rax, rcx
    rax = v12277;

    // 0x1814ba256: mov r13, qword ptr [rbp - 0x38]
    r13 = v9227;

    // 0x1814ba261: mov rax, qword ptr [rbp - 0x78]
    rax = v9338;

    // 0x1814ba265: sub rax, rcx
    rax = t196;

    // 0x1814ba272: add rcx, rax
    rcx = t197;

    // 0x1814ba2aa: mov r8, qword ptr [rbp - 0x40]
    r8 = v8719;

    // 0x1814ba2ae: add rdi, r8
    rdi = t198;

    // 0x1814ba2b1: add rdi, rax
    rdi = t199;

    // 0x1814ba2b4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9377;

    // 0x1814ba2b8: sub rcx, r8
    rcx = t200;

    // 0x1814ba2bb: sub rcx, rax
    rcx = t201;

    // 0x1814ba2c8: add rax, rcx
    rax = t202;

    // 0x1814ba2d0: mov r10, qword ptr [rbp - 0x50]
    r10 = v11832;

    // 0x1814ba2d4: or r10, qword ptr [rbp - 0x58]
    r10 = t203;

    // 0x1814ba2e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8762;

    // 0x1814ba2eb: or rcx, r8
    rcx = v12472;

    // 0x1814ba2ee: mov r11, qword ptr [rbp - 0x30]
    r11 = v10985;

    // 0x1814ba2f2: or rcx, r11
    rcx = v12499;

    // 0x1814ba2f5: or rcx, r10
    rcx = v12463;

    // 0x1814ba2ff: mov r8, rcx
    r8 = v12508;

    // 0x1814ba302: mov r12, qword ptr [rbp - 0x10]
    r12 = v11885;

    // 0x1814ba306: or r8, r12
    r8 = t204;

    // 0x1814ba309: or r8, qword ptr [rbp - 0x18]
    r8 = v12530;

    // 0x1814ba30d: imul r8, rax
    r8 = t205;

    // 0x1814ba323: add r8, rdi
    r8 = t206;

    // 0x1814ba32a: shr edi, cl
    rdi = t207;

    // 0x1814ba339: mov eax, edi
    rax = t207;

    // 0x1814ba33b: imul eax, edx
    rax = t208;

    // 0x1814ba34d: and eax, ecx
    rax = t209;

    // 0x1814ba34f: or rax, rsi
    rax = t210;

    // 0x1814ba35f: mov r8, qword ptr [rbp - 0x88]
    r8 = v9364;

    // 0x1814ba366: sub r8, r9
    r8 = t211;

    // 0x1814ba373: add r8, rdi
    r8 = t212;

    // 0x1814ba376: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9189;

    // 0x1814ba37e: add r9, rsi
    r9 = v12661;

    // 0x1814ba381: sub rax, r9
    rax = t213;

    // 0x1814ba384: add rax, rdi
    rax = t214;

    // 0x1814ba387: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10876;

    // 0x1814ba38b: imul rax, rdx
    rax = v12710;

    // 0x1814ba38f: add rsi, rax
    rsi = v12720;

    // 0x1814ba392: sub r8, rsi
    r8 = t215;

    // 0x1814ba395: mov r14, r8
    r14 = v12732;

    // 0x1814ba398: mov rsi, r8
    rsi = v12732;

    // 0x1814ba39f: mov rcx, r11
    rcx = v12499;

    // 0x1814ba3b2: sub rdi, rax
    rdi = t216;

    // 0x1814ba3b5: sub rdi, r14
    rdi = v12767;

    // 0x1814ba3c2: add r11, rdi
    r11 = t217;

    // 0x1814ba3c5: imul r11, r10
    r11 = t218;

    // 0x1814ba3c9: mov r15, qword ptr [rbp - 0xc8]
    r15 = v10170;

    // 0x1814ba3d0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8719;

    // 0x1814ba3d4: sub r15, rbx
    r15 = t219;

    // 0x1814ba3d7: imul r15, r10
    r15 = t220;

    // 0x1814ba3db: mov rdi, r10
    rdi = v12463;

    // 0x1814ba3de: or rdi, r12
    rdi = t221;

    // 0x1814ba3e1: mov r8, rdx
    r8 = v12718;

    // 0x1814ba3e4: or r8, rcx
    r8 = v12822;

    // 0x1814ba3e7: or r8, rdi
    r8 = t222;

    // 0x1814ba3ea: mov r12, qword ptr [rbp - 0x18]
    r12 = v12287;

    // 0x1814ba3ee: or r8, r12
    r8 = v12831;

    // 0x1814ba3f1: imul r8, qword ptr [rbp - 0x78]
    r8 = t223;

    // 0x1814ba404: add rcx, r8
    rcx = t224;

    // 0x1814ba41b: add r8, rbx
    r8 = t225;

    // 0x1814ba41e: mov r13, qword ptr [rbp - 0x90]
    r13 = v9351;

    // 0x1814ba425: sub r13, r8
    r13 = t226;

    // 0x1814ba432: lea r10, [rbx + r13]
    r10 = t227;

    // 0x1814ba43b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9394;

    // 0x1814ba442: sub rcx, r8
    rcx = t228;

    // 0x1814ba445: sub rcx, r10
    rcx = v12917;

    // 0x1814ba448: add rcx, rbx
    rcx = t229;

    // 0x1814ba44b: mov rdx, rcx
    rdx = v12933;

    // 0x1814ba44e: imul rdx, qword ptr [rbp - 0x20]
    rdx = v12941;

    // 0x1814ba453: sub r13, r10
    r13 = v12899;

    // 0x1814ba456: sub r13, rdx
    r13 = t230;

    // 0x1814ba459: add r13, rbx
    r13 = t231;

    // 0x1814ba45c: mov rbx, r13
    rbx = v12963;

    // 0x1814ba464: sub rcx, rdx
    rcx = t232;

    // 0x1814ba467: sub rcx, rbx
    rcx = v12977;

    // 0x1814ba46a: imul rcx, rdi
    rcx = t233;

    // 0x1814ba46e: add r10, r8
    r10 = v12889;

    // 0x1814ba471: add r10, rdx
    r10 = t234;

    // 0x1814ba474: sub r13, rbx
    r13 = v12963;

    // 0x1814ba477: add r10, rbx
    r10 = v13005;

    // 0x1814ba47a: sub r13, rcx
    r13 = t235;

    // 0x1814ba47d: add r10, rcx
    r10 = t236;

    // 0x1814ba48a: add rcx, r10
    rcx = t237;

    // 0x1814ba491: mov rdx, r12
    rdx = v12838;

    // 0x1814ba494: add rcx, r13
    rcx = v13047;

    // 0x1814ba4a8: mov r12, qword ptr [rbp - 0x38]
    r12 = v9227;

    // 0x1814ba4b2: sub rcx, rax
    rcx = t238;

    // 0x1814ba4b5: sub rcx, r14
    rcx = v13099;

    // 0x1814ba4b8: sub rcx, r11
    rcx = t239;

    // 0x1814ba4c5: add rdi, rcx
    rdi = t240;

    // 0x1814ba4c8: add rax, r9
    rax = t241;

    // 0x1814ba4cb: sub rsi, r14
    rsi = v12742;

    // 0x1814ba4ce: add rax, r14
    rax = v13133;

    // 0x1814ba4d1: sub rsi, r11
    rsi = t242;

    // 0x1814ba4d4: add rax, r11
    rax = t243;

    // 0x1814ba4d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v11885;

    // 0x1814ba4db: imul rdi, r8
    rdi = v13125;

    // 0x1814ba4df: sub rsi, rdi
    rsi = t244;

    // 0x1814ba4e2: add rax, rdi
    rax = t245;

    // 0x1814ba4ef: add r10, rax
    r10 = t246;

    // 0x1814ba4f6: add r10, rsi
    r10 = v13197;

    // 0x1814ba4f9: mov r14, qword ptr [rbp - 0x120]
    r14 = v10387;

    // 0x1814ba500: mov rcx, r14
    rcx = v13217;

    // 0x1814ba503: mov r13, qword ptr [rbp - 0x40]
    r13 = v8719;

    // 0x1814ba507: sub rcx, r13
    rcx = t247;

    // 0x1814ba50a: sub rcx, r15
    rcx = t248;

    // 0x1814ba50d: imul rcx, r8
    rcx = v13231;

    // 0x1814ba511: add rcx, r15
    rcx = t249;

    // 0x1814ba514: lea rax, [rcx + r13]
    rax = t250;

    // 0x1814ba518: neg rcx
    rcx = t251;

    // 0x1814ba51f: mov r11, rdx
    r11 = v13059;

    // 0x1814ba522: add rcx, rax
    rcx = v13251;

    // 0x1814ba525: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9420;

    // 0x1814ba52c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v10170;

    // 0x1814ba533: sub r8, rdi
    r8 = v13277;

    // 0x1814ba536: mov rsi, r13
    rsi = v13221;

    // 0x1814ba539: mov rdx, qword ptr [rbp - 0x148]
    rdx = v9407;

    // 0x1814ba540: sbb rsi, rdx
    rsi = t252;

    // 0x1814ba543: mov eax, dword ptr [rbp - 0x48]
    rax = t253;

    // 0x1814ba546: and al, byte ptr [rbp - 2]
    rax = t254;

    // 0x1814ba549: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v9321;

    // 0x1814ba550: and al, bl
    rax = t255;

    // 0x1814ba552: movzx eax, al
    rax = t256;

    // 0x1814ba555: mov r15, qword ptr [rbp - 0xf8]
    r15 = v11323;

    // 0x1814ba55c: and r15d, eax
    r15 = t257;

    // 0x1814ba55f: mov r9, r12
    r9 = v13082;

    // 0x1814ba56b: or r15d, eax
    r15 = t258;

    // 0x1814ba56e: imul rsi, r15
    rsi = t259;

    // 0x1814ba572: mov rax, r8
    rax = v13279;

    // 0x1814ba575: imul rax, r15
    rax = t260;

    // 0x1814ba579: mov r8, rax
    r8 = v13364;

    // 0x1814ba57c: mov rbx, rax
    rbx = v13364;

    // 0x1814ba57f: mov rax, rdi
    rax = v13275;

    // 0x1814ba582: add r8, rdi
    r8 = v13368;

    // 0x1814ba585: mov rdi, rsi
    rdi = v13358;

    // 0x1814ba588: adc rdi, rdx
    rdi = t261;

    // 0x1814ba58b: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9951;

    // 0x1814ba595: mov r15, r14
    r15 = v13217;

    // 0x1814ba598: sub r15, rax
    r15 = v13401;

    // 0x1814ba59b: mov rax, r13
    rax = v13221;

    // 0x1814ba59e: sbb rax, rdx
    rax = t262;

    // 0x1814ba5a3: mov r14, rbx
    r14 = v13370;

    // 0x1814ba5a6: neg r14
    r14 = t263;

    // 0x1814ba5a9: sbb rdx, rsi
    rdx = t264;

    // 0x1814ba5ac: sub r15, rbx
    r15 = t265;

    // 0x1814ba5af: sbb rax, rsi
    rax = t266;

    // 0x1814ba5b2: imul rax, r9
    rax = v13454;

    // 0x1814ba5b6: imul r15, r9
    r15 = v13446;

    // 0x1814ba5ba: add r8, r15
    r8 = t267;

    // 0x1814ba5bd: adc rdi, rax
    rdi = t268;

    // 0x1814ba5d1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v12016;

    // 0x1814ba5db: sub r14, r15
    r14 = t269;

    // 0x1814ba5de: sbb rdx, rax
    rdx = t270;

    // 0x1814ba5e9: mov r15, r9
    r15 = v13506;

    // 0x1814ba5ec: add r14, r8
    r14 = v13470;

    // 0x1814ba5ef: adc rdx, rdi
    rdx = t271;

    // 0x1814ba5f2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8732;

    // 0x1814ba5f9: mov rax, qword ptr [rbp - 0xd8]
    rax = v12594;

    // 0x1814ba600: sub rsi, rax
    rsi = t272;

    // 0x1814ba603: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t273;

    // 0x1814ba60b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11929;

    // 0x1814ba612: sub rdi, rax
    rdi = t272;

    // 0x1814ba615: add rax, rsi
    rax = t274;

    // 0x1814ba618: sub rdi, rsi
    rdi = t275;

    // 0x1814ba61b: mov rsi, r11
    rsi = v13265;

    // 0x1814ba61e: or rsi, qword ptr [rbp - 0x10]
    rsi = v11885;

    // 0x1814ba622: imul rdi, rsi
    rdi = v13589;

    // 0x1814ba626: add rdi, rax
    rdi = t276;

    // 0x1814ba629: mov r9, rdi
    r9 = v13610;

    // 0x1814ba62c: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9472;

    // 0x1814ba633: sub rdi, r13
    rdi = t277;

    // 0x1814ba636: mov r8, qword ptr [rbp - 0x158]
    r8 = v9459;

    // 0x1814ba63d: sbb r8, 0
    r8 = t278;

    // 0x1814ba647: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12472;

    // 0x1814ba657: mov r12, rbx
    r12 = v13660;

    // 0x1814ba65a: mov rax, qword ptr [rbp - 0x100]
    rax = v11548;

    // 0x1814ba661: or rax, qword ptr [rbp - 0x110]
    rax = t279;

    // 0x1814ba668: or rax, qword ptr [rbp - 0x108]
    rax = t280;

    // 0x1814ba66f: mov rax, qword ptr [rbp - 0x130]
    rax = v8682;

    // 0x1814ba676: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12309;

    // 0x1814ba67d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v12861;

    // 0x1814ba688: mov rbx, qword ptr [rbp - 0x90]
    rbx = v13061;

    // 0x1814ba69a: mov r10, qword ptr [rbp - 0x68]
    r10 = v12574;

    // 0x1814ba6c1: mov r10, rax
    r10 = v13685;

    // 0x1814ba6c4: setne al
    rax = t281;

    // 0x1814ba6c9: or cl, al
    rcx = t282;

    // 0x1814ba6cb: movzx eax, cl
    rax = t283;

    // 0x1814ba6d4: mov rcx, r8
    rcx = v13632;

    // 0x1814ba6db: mov rdx, rdi
    rdx = v13622;

    // 0x1814ba6e2: add rdx, r13
    rdx = v13221;

    // 0x1814ba6e5: adc rcx, 0
    rcx = t284;

    // 0x1814ba6f7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10670;

    // 0x1814ba6fe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11060;

    // 0x1814ba715: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10985;

    // 0x1814ba71d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12197;

    // 0x1814ba727: sub rcx, rax
    rcx = v13905;

    // 0x1814ba72a: mov rsi, rcx
    rsi = v13913;

    // 0x1814ba741: add rdx, rax
    rdx = v13933;

    // 0x1814ba755: add rax, rcx
    rax = v13951;

    // 0x1814ba778: add rax, rcx
    rax = v13988;

    // 0x1814ba77b: imul rax, qword ptr [rbp - 0x20]
    rax = v13990;

    // 0x1814ba794: sub rcx, rdx
    rcx = v14002;

    // 0x1814ba7a4: imul rsi, qword ptr [rbp - 0x58]
    rsi = v14034;

    // 0x1814ba7b9: imul rdi, qword ptr [rbp - 0x50]
    rdi = t285;

    // 0x1814ba7be: sub rcx, rdi
    rcx = t286;

    // 0x1814ba7cb: add r8, rcx
    r8 = t287;

    // 0x1814ba7ce: imul r8, qword ptr [rbp - 0x10]
    r8 = v14078;

    // 0x1814ba7d3: sub rcx, r8
    rcx = t288;

    // 0x1814ba7e0: add r9, rcx
    r9 = t289;

    // 0x1814ba7ee: add rax, rdx
    rax = v14112;

    // 0x1814ba7f4: add rax, rdi
    rax = t290;

    // 0x1814ba7f7: add rax, r8
    rax = t291;

    // 0x1814ba7fa: add rax, r9
    rax = v14144;

    // 0x1814ba807: add rcx, rax
    rcx = t292;

    // 0x1814ba80a: add rcx, qword ptr [rbp - 0x28]
    rcx = t293;

    // 0x1814ba80e: mov r12, r10
    r12 = v13794;

    // 0x1814ba818: pop rbp
    rbp = v8692;

    // 0x1803d8113: mov rsp, r12
    rsp = v14178;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13700;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13713;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13209;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13737;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13267;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8088;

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
    zmm1 = t294;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13618;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t295;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v14222;

    // 0x180185aa0: mov rbx, rcx
    rbx = v14220;

    // 0x180185aad: mov rdx, rcx
    rdx = v14220;

    // 0x180185ab0: imul rdx, rax
    rdx = t296;

    // 0x180185ab4: mov r15, rdx
    r15 = v14374;

    // 0x180185ab7: shr r15, 0x20
    r15 = t297;

    // 0x180185abb: mov rcx, rdx
    rcx = v14374;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t298;

    // 0x180185ac2: shr r15, cl
    r15 = t299;

    // 0x180185ac5: xor r15, rdx
    r15 = t300;

    // 0x180185ac8: imul r15, rax
    r15 = t301;

    // 0x180185acc: xor r15, rbx
    r15 = t302;

    // 0x180185ad9: imul rax, r15
    rax = t303;

    // 0x180185ae4: neg rax
    rax = t304;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t305;

    // 0x180185b00: neg rax
    rax = t306;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t307;

    // 0x180185b1c: neg rax
    rax = t308;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t309;

    // 0x180185b38: neg rax
    rax = t310;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t311;

    // 0x180185b57: xor r8, rbx
    r8 = t312;

    // 0x180185b5a: xor r8, rax
    r8 = t313;

    // 0x180185b67: imul rax, r15
    rax = t314;

    // 0x180185b72: sub r9, rax
    r9 = t315;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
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
    *(uint8_t*)0x7fff001fee7f = t323;
    *(uint8_t*)0x7fff001fee7e = t324;
    *(uint8_t*)0x7fff001fee7d = t325;
    *(uint8_t*)0x7fff001fee7c = t326;
    *(uint8_t*)0x7fff001fee7b = t327;
    *(uint8_t*)0x7fff001fee7a = t328;
    *(uint8_t*)0x7fff001fee79 = t329;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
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
    *(uint8_t*)0x7fff001feebf = t337;
    *(uint8_t*)0x7fff001feebe = t338;
    *(uint8_t*)0x7fff001feebd = t339;
    *(uint8_t*)0x7fff001feebc = t340;
    *(uint8_t*)0x7fff001feebb = t341;
    *(uint8_t*)0x7fff001feeba = t342;
    *(uint8_t*)0x7fff001feeb9 = t343;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t344;
    *(uint8_t*)0x7fff001feec6 = t345;
    *(uint8_t*)0x7fff001feec5 = t346;
    *(uint8_t*)0x7fff001feec4 = t347;
    *(uint8_t*)0x7fff001feec3 = t348;
    *(uint8_t*)0x7fff001feec2 = t349;
    *(uint8_t*)0x7fff001feec1 = t350;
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
    *(uint8_t*)0x7fff001feee7 = t351;
    *(uint8_t*)0x7fff001feee6 = t352;
    *(uint8_t*)0x7fff001feee5 = t353;
    *(uint8_t*)0x7fff001feee4 = t354;
    *(uint8_t*)0x7fff001feee3 = t355;
    *(uint8_t*)0x7fff001feee2 = t356;
    *(uint8_t*)0x7fff001feee1 = t357;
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
    *(uint8_t*)0x7fff001feeff = t358;
    *(uint8_t*)0x7fff001feefe = t359;
    *(uint8_t*)0x7fff001feefd = t360;
    *(uint8_t*)0x7fff001feefc = t361;
    *(uint8_t*)0x7fff001feefb = t362;
    *(uint8_t*)0x7fff001feefa = t363;
    *(uint8_t*)0x7fff001feef9 = t364;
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
    *(uint8_t*)0x7fff001fef0f = t365;
    *(uint8_t*)0x7fff001fef0e = t366;
    *(uint8_t*)0x7fff001fef0d = t367;
    *(uint8_t*)0x7fff001fef0c = t368;
    *(uint8_t*)0x7fff001fef0b = t369;
    *(uint8_t*)0x7fff001fef0a = t370;
    *(uint8_t*)0x7fff001fef09 = t371;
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
    *(uint8_t*)0x7fff001fef37 = t372;
    *(uint8_t*)0x7fff001fef36 = t373;
    *(uint8_t*)0x7fff001fef35 = t374;
    *(uint8_t*)0x7fff001fef34 = t375;
    *(uint8_t*)0x7fff001fef33 = t376;
    *(uint8_t*)0x7fff001fef32 = t377;
    *(uint8_t*)0x7fff001fef31 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint8_t*)0x7fff001fef7f = t386;
    *(uint8_t*)0x7fff001fef7e = t387;
    *(uint8_t*)0x7fff001fef7d = t388;
    *(uint8_t*)0x7fff001fef7c = t389;
    *(uint8_t*)0x7fff001fef7b = t390;
    *(uint8_t*)0x7fff001fef7a = t391;
    *(uint8_t*)0x7fff001fef79 = t392;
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
    *(uint8_t*)0x7fff001fefbf = t393;
    *(uint8_t*)0x7fff001fefbe = t394;
    *(uint8_t*)0x7fff001fefbd = t395;
    *(uint8_t*)0x7fff001fefbc = t396;
    *(uint8_t*)0x7fff001fefbb = t397;
    *(uint8_t*)0x7fff001fefba = t398;
    *(uint8_t*)0x7fff001fefb9 = t399;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ae6ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810006bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810006cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810151e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181015215: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015237: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfd118b29d8bbf0bc;

    // 0x181015241: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x181015251: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6783d46ca5284162;

    // 0x181015258: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2897;

    // 0x181015266: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6783d46ca5284161;

    // 0x181015272: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v2929;

    // 0x181015294: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2832;

    // 0x1810152aa: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2988;

    // 0x1810152c0: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x1810152cc: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t400;
    *(uint8_t*)0x7fff001fed3e = t401;
    *(uint8_t*)0x7fff001fed3d = t402;
    *(uint8_t*)0x7fff001fed3c = t403;
    *(uint8_t*)0x7fff001fed3b = t404;
    *(uint8_t*)0x7fff001fed3a = t405;
    *(uint8_t*)0x7fff001fed39 = t406;
    *(uint64_t*)0x7fff001fed38 = v3032;

    // 0x1810152db: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t407;
    *(uint8_t*)0x7fff001fed2e = t408;
    *(uint8_t*)0x7fff001fed2d = t409;
    *(uint8_t*)0x7fff001fed2c = t410;
    *(uint8_t*)0x7fff001fed2b = t411;
    *(uint8_t*)0x7fff001fed2a = t412;
    *(uint8_t*)0x7fff001fed29 = t413;
    *(uint64_t*)0x7fff001fed28 = v3045;

    // 0x1810152ea: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t414;
    *(uint8_t*)0x7fff001fedbe = t415;
    *(uint8_t*)0x7fff001fedbd = t416;
    *(uint8_t*)0x7fff001fedbc = t417;
    *(uint8_t*)0x7fff001fedbb = t418;
    *(uint8_t*)0x7fff001fedba = t419;
    *(uint8_t*)0x7fff001fedb9 = t420;
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x1810152f6: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t427;
    *(uint64_t*)0x7fff001fed20 = v3071;

    // 0x181015305: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t428;
    *(uint8_t*)0x7fff001fed46 = t429;
    *(uint8_t*)0x7fff001fed45 = t430;
    *(uint8_t*)0x7fff001fed44 = t431;
    *(uint8_t*)0x7fff001fed43 = t432;
    *(uint8_t*)0x7fff001fed42 = t433;
    *(uint8_t*)0x7fff001fed41 = t434;
    *(uint64_t*)0x7fff001fed40 = v3084;

    // 0x181015314: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x181015320: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t435;
    *(uint8_t*)0x7fff001fee0e = t436;
    *(uint8_t*)0x7fff001fee0d = t437;
    *(uint8_t*)0x7fff001fee0c = t438;
    *(uint8_t*)0x7fff001fee0b = t439;
    *(uint8_t*)0x7fff001fee0a = t440;
    *(uint8_t*)0x7fff001fee09 = t441;
    *(uint64_t*)0x7fff001fee08 = v3110;

    // 0x181015324: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x60;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x4;
    *(uint64_t*)0x8 = v3097;

    // 0x181015332: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x18101533f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3149;

    // 0x18101534d: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3171;

    // 0x181015354: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18101541a: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3360;

    // 0x181015472: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe159d8dfcf0b7383;

    // 0x181015492: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3563;

    // 0x1810154f2: mov qword ptr [rdx + rsi], rcx
    *(uint8_t*)0x2ef = t442;
    *(uint8_t*)0x2ee = t443;
    *(uint8_t*)0x2ed = t444;
    *(uint8_t*)0x2ec = t445;
    *(uint8_t*)0x2eb = t446;
    *(uint8_t*)0x2ea = t447;
    *(uint8_t*)0x2e9 = t448;
    *(uint64_t*)0x2e8 = v3680;

    // 0x18101552b: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3765;

    // 0x181015534: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x181015550: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3835;

    // 0x181015554: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015585: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3913;

    // 0x1810155ca: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810155d9: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7 = t449;
    *(uint8_t*)0x6 = t450;
    *(uint8_t*)0x5 = t451;
    *(uint8_t*)0x4 = t452;
    *(uint8_t*)0x3 = t453;
    *(uint8_t*)0x2 = t454;
    *(uint8_t*)0x1 = t455;
    *(uint64_t*)0x0 = v3980;

    // 0x181015610: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4118;

    // 0x18101561e: cmp rax, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v4138;

    // 0x1810156a7: mov dword ptr [r8 + rax], ecx
    *(uint8_t*)0x313 = 0x0;
    *(uint8_t*)0x312 = 0x0;
    *(uint8_t*)0x311 = 0x4;
    *(uint8_t*)0x310 = 0x0;
    *(uint32_t*)0x310 = 0x400;

    // 0x1810156bf: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810156f4: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18101570d: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015787: mov qword ptr [rcx + rax], r9
    *(uint64_t*)0x7fff001fedc0 = v4605;

    // 0x18101579c: cmp rax, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v4634;

    // 0x1810157e7: cmp rax, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x181015851: mov byte ptr [r8 + rcx], al
    *(uint8_t*)0x314 = 0x0;

    // 0x181015893: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4347;

    // 0x1810158a8: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810158bf: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810158fc: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5096;

    // 0x181015912: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x9f86ef7b;

    // 0x181015915: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v5089;

    // 0x181015960: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5192;

    // 0x18101598c: cmp rcx, rax
    *(bytes<0>*)<sym> = v5218;

    // 0x181015a4b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5426;

    // 0x181015aa5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6ed0cb1f01d8e940;

    // 0x181015ab2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5624;

    // 0x181015ae6: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5697;

    // 0x181015afd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
    *(uint64_t*)0x7fff001fee20 = v5726;

    // 0x181015b36: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5775;

    // 0x181015b58: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5822;

    // 0x181015b74: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed83 = 0x8;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0xa2;
    *(uint64_t*)0x7fff001fed80 = v5857;

    // 0x181015be4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5986;

    // 0x181015ca1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6202;

    // 0x181015ca9: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v6217;

    // 0x181015cbd: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0x6078e196;

    // 0x181015cca: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6258;

    // 0x181015d20: cmp r12, rax
    *(bytes<0>*)<sym> = 0xae11805dbed3b7bd;

    // 0x181015d30: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6378;

    // 0x181015d64: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v6451;

    // 0x181015d8a: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6497;

    // 0x181015e06: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6636;

    // 0x181015e2a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x946615934ee68c21;

    // 0x181015e85: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc19262644e18c51e;

    // 0x181015ec0: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fed6f = t463;
    *(uint8_t*)0x7fff001fed6e = t464;
    *(uint8_t*)0x7fff001fed6d = t465;
    *(uint8_t*)0x7fff001fed6c = t466;
    *(uint8_t*)0x7fff001fed6b = t467;
    *(uint8_t*)0x7fff001fed6a = t468;
    *(uint8_t*)0x7fff001fed69 = t469;
    *(uint64_t*)0x7fff001fed68 = v5884;

    // 0x181015ed5: mov word ptr [rcx + rsi], dx
    *(uint16_t*)0x7fff001fedc0 = 0xe196;

    // 0x181015eed: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd948ce9b69834344;

    // 0x181015f2a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6946;

    // 0x181015f46: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6986;

    // 0x181015f5e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7019;

    // 0x181015f96: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v7090;

    // 0x181015faa: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v7108;

    // 0x181015fc5: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v7155;

    // 0x1810160ae: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7425;

    // 0x1810160fb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb894646cb00ddb2b;

    // 0x181016171: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7643;

    // 0x181016178: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7662;

    // 0x18101618c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v7681;

    // 0x1810161db: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v7802;

    // 0x18101622a: mov qword ptr [r11], r14
    *(uint64_t*)0x7fff001fee40 = v7810;

    // 0x18101622d: mov qword ptr [r11 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t470;
    *(uint8_t*)0x7fff001feebe = t471;
    *(uint8_t*)0x7fff001feebd = t472;
    *(uint8_t*)0x7fff001feebc = t473;
    *(uint8_t*)0x7fff001feebb = t474;
    *(uint8_t*)0x7fff001feeba = t475;
    *(uint8_t*)0x7fff001feeb9 = t476;
    *(uint64_t*)0x7fff001feeb8 = v7893;

    // 0x18101626a: mov qword ptr [r11 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t477;
    *(uint8_t*)0x7fff001feee6 = t478;
    *(uint8_t*)0x7fff001feee5 = t479;
    *(uint8_t*)0x7fff001feee4 = t480;
    *(uint8_t*)0x7fff001feee3 = t481;
    *(uint8_t*)0x7fff001feee2 = t482;
    *(uint8_t*)0x7fff001feee1 = t483;
    *(uint64_t*)0x7fff001feee0 = v7968;

    // 0x18101627a: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v7869;

    // 0x1810162a8: mov qword ptr [r11 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t484;
    *(uint8_t*)0x7fff001feefe = t485;
    *(uint8_t*)0x7fff001feefd = t486;
    *(uint8_t*)0x7fff001feefc = t487;
    *(uint8_t*)0x7fff001feefb = t488;
    *(uint8_t*)0x7fff001feefa = t489;
    *(uint8_t*)0x7fff001feef9 = t490;
    *(uint64_t*)0x7fff001feef8 = v8057;

    // 0x1810162cb: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t491;
    *(uint8_t*)0x7fff001fef0e = t492;
    *(uint8_t*)0x7fff001fef0d = t493;
    *(uint8_t*)0x7fff001fef0c = t494;
    *(uint8_t*)0x7fff001fef0b = t495;
    *(uint8_t*)0x7fff001fef0a = t496;
    *(uint8_t*)0x7fff001fef09 = t497;
    *(uint64_t*)0x7fff001fef08 = v8088;

    // 0x18101631b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8175;

    // 0x181016350: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8221;

    // 0x18101643d: mov qword ptr [r11 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v8519;

    // 0x181016457: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8556;

    // 0x181016477: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8591;

    // 0x1814b9696: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v8692;

    // 0x1814b96a9: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t505;
    *(uint8_t*)0x7fff001fedf6 = t506;
    *(uint8_t*)0x7fff001fedf5 = t507;
    *(uint8_t*)0x7fff001fedf4 = t508;
    *(uint8_t*)0x7fff001fedf3 = t509;
    *(uint8_t*)0x7fff001fedf2 = t510;
    *(uint8_t*)0x7fff001fedf1 = t511;
    *(uint64_t*)0x7fff001fedf0 = v8719;

    // 0x1814b96d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6c54aa15a2fe23a9;

    // 0x1814b96dc: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8762;

    // 0x1814b96ef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6c54aa15a2fe23aa;

    // 0x1814b96ff: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t512;
    *(uint8_t*)0x7fff001fee16 = t513;
    *(uint8_t*)0x7fff001fee15 = t514;
    *(uint8_t*)0x7fff001fee14 = t515;
    *(uint8_t*)0x7fff001fee13 = t516;
    *(uint8_t*)0x7fff001fee12 = t517;
    *(uint8_t*)0x7fff001fee11 = t518;
    *(uint64_t*)0x7fff001fee10 = v8796;

    // 0x1814b97cf: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v8923;

    // 0x1814b97f5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8732;

    // 0x1814b982b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x402adc84f3c4b316;

    // 0x1814b983b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9189;

    // 0x1814b987f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v9253;

    // 0x1814b9899: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4eac096d7812c7db;

    // 0x1814b989f: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1814b98b1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4eac096d7812c7dc;

    // 0x1814b98c4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0x8f;
    *(uint8_t*)0x7fff001fed65 = 0x2;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0xcd;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xa7;
    *(uint64_t*)0x7fff001fed60 = v9325;

    // 0x1814b98d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t519;
    *(uint8_t*)0x7fff001fedbe = t520;
    *(uint8_t*)0x7fff001fedbd = t521;
    *(uint8_t*)0x7fff001fedbc = t522;
    *(uint8_t*)0x7fff001fedbb = t523;
    *(uint8_t*)0x7fff001fedba = t524;
    *(uint8_t*)0x7fff001fedb9 = t525;
    *(uint64_t*)0x7fff001fedb8 = v9338;

    // 0x1814b98d9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t526;
    *(uint8_t*)0x7fff001feda6 = t527;
    *(uint8_t*)0x7fff001feda5 = t528;
    *(uint8_t*)0x7fff001feda4 = t529;
    *(uint8_t*)0x7fff001feda3 = t530;
    *(uint8_t*)0x7fff001feda2 = t531;
    *(uint8_t*)0x7fff001feda1 = t532;
    *(uint64_t*)0x7fff001feda0 = v9351;

    // 0x1814b98e8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t533;
    *(uint8_t*)0x7fff001fedae = t534;
    *(uint8_t*)0x7fff001fedad = t535;
    *(uint8_t*)0x7fff001fedac = t536;
    *(uint8_t*)0x7fff001fedab = t537;
    *(uint8_t*)0x7fff001fedaa = t538;
    *(uint8_t*)0x7fff001feda9 = t539;
    *(uint64_t*)0x7fff001feda8 = v9364;

    // 0x1814b9907: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v9381;

    // 0x1814b9913: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t540;
    *(uint8_t*)0x7fff001fecfe = t541;
    *(uint8_t*)0x7fff001fecfd = t542;
    *(uint8_t*)0x7fff001fecfc = t543;
    *(uint8_t*)0x7fff001fecfb = t544;
    *(uint8_t*)0x7fff001fecfa = t545;
    *(uint8_t*)0x7fff001fecf9 = t546;
    *(uint64_t*)0x7fff001fecf8 = v9394;

    // 0x1814b9922: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9407;

    // 0x1814b9931: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9420;

    // 0x1814b9940: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9433;

    // 0x1814b994c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9446;

    // 0x1814b9958: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9459;

    // 0x1814b9967: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9472;

    // 0x1814b9978: mov qword ptr [r10 + rdi], r14
    *(uint64_t*)0x7fff001fecc0 = v8732;

    // 0x1814b99b4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t547;
    *(uint8_t*)0x7fff001fedb6 = t548;
    *(uint8_t*)0x7fff001fedb5 = t549;
    *(uint8_t*)0x7fff001fedb4 = t550;
    *(uint8_t*)0x7fff001fedb3 = t551;
    *(uint8_t*)0x7fff001fedb2 = t552;
    *(uint8_t*)0x7fff001fedb1 = t553;
    *(uint64_t*)0x7fff001fedb0 = v9377;

    // 0x1814b99d9: mov qword ptr [rax + rbx], rdi
    *(uint8_t*)0x7fff001fecc7 = t554;
    *(uint8_t*)0x7fff001fecc6 = t555;
    *(uint8_t*)0x7fff001fecc5 = t556;
    *(uint8_t*)0x7fff001fecc4 = t557;
    *(uint8_t*)0x7fff001fecc3 = t558;
    *(uint8_t*)0x7fff001fecc2 = t559;
    *(uint8_t*)0x7fff001fecc1 = t560;
    *(uint64_t*)0x7fff001fecc0 = v9600;

    // 0x1814b9a11: mov dword ptr [rdi + rax], r15d
    *(uint32_t*)0x7fff001fecc0 = 0x400;

    // 0x1814b9a49: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1814b9a70: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9272;

    // 0x1814b9ad5: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x2cf5e16141968bb1;

    // 0x1814b9adb: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1814b9aed: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xdb;
    *(uint8_t*)0x7fff001fedfe = 0x1f;
    *(uint8_t*)0x7fff001fedfd = 0x2a;
    *(uint8_t*)0x7fff001fedfc = 0xf4;
    *(uint8_t*)0x7fff001fedfb = 0xf5;
    *(uint8_t*)0x7fff001fedfa = 0x4c;
    *(uint8_t*)0x7fff001fedf9 = 0x98;
    *(uint64_t*)0x7fff001fedf8 = v9227;

    // 0x1814b9af1: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x2cf5e16141968bb2;

    // 0x1814b9b2e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t561;
    *(uint8_t*)0x7fff001fede6 = t562;
    *(uint8_t*)0x7fff001fede5 = t563;
    *(uint8_t*)0x7fff001fede4 = t564;
    *(uint8_t*)0x7fff001fede3 = t565;
    *(uint8_t*)0x7fff001fede2 = t566;
    *(uint8_t*)0x7fff001fede1 = t567;
    *(uint64_t*)0x7fff001fede0 = v10032;

    // 0x1814b9b32: lea r8d, [r14 + 0x10]
    *(bytes<0>*)<sym> = t568;

    // 0x1814b9b39: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t569;

    // 0x1814b9b4a: cmp eax, 0x10
    *(bytes<0>*)<sym> = t570;

    // 0x1814b9b50: add r10d, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x1814b9b64: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t572;

    // 0x1814b9b82: movzx eax, bl
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x1814b9b8c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t575;
    *(uint8_t*)0x7fff001fed6e = t576;
    *(uint8_t*)0x7fff001fed6d = t577;
    *(uint8_t*)0x7fff001fed6c = t578;
    *(uint8_t*)0x7fff001fed6b = t579;
    *(uint8_t*)0x7fff001fed6a = t580;
    *(uint8_t*)0x7fff001fed69 = t581;
    *(uint64_t*)0x7fff001fed68 = v10170;

    // 0x1814b9ba4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9321;

    // 0x1814b9bb9: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v8682;

    // 0x1814b9bcb: mov r10d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x1814b9bce: and r10d, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x1814b9bd1: and r8d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1814b9bde: mov ecx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1814b9be0: and ecx, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x1814b9be2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x1814b9be5: adc eax, 0
    *(bytes<0>*)<sym> = t588;

    // 0x1814b9be8: and ebx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x1814b9bf8: cmp ebx, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x1814b9c0b: movzx eax, ax
    *(bytes<0>*)<sym> = t591;
    *(bytes<0>*)<sym> = t592;

    // 0x1814b9c15: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t593;
    *(uint8_t*)0x7fff001fed16 = t594;
    *(uint8_t*)0x7fff001fed15 = t595;
    *(uint8_t*)0x7fff001fed14 = t596;
    *(uint8_t*)0x7fff001fed13 = t597;
    *(uint8_t*)0x7fff001fed12 = t598;
    *(uint8_t*)0x7fff001fed11 = t599;
    *(uint64_t*)0x7fff001fed10 = v10387;

    // 0x1814b9c40: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9951;

    // 0x1814b9cb8: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t600;
    *(uint8_t*)0x7fff001fee1e = t601;
    *(uint8_t*)0x7fff001fee1d = t602;
    *(uint8_t*)0x7fff001fee1c = t603;
    *(uint8_t*)0x7fff001fee1b = t604;
    *(uint8_t*)0x7fff001fee1a = t605;
    *(uint8_t*)0x7fff001fee19 = t606;
    *(uint64_t*)0x7fff001fee18 = v10575;

    // 0x1814b9cfc: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x1a;
    *(uint8_t*)0x7fff001fed0e = 0x64;
    *(uint8_t*)0x7fff001fed0d = 0xc;
    *(uint8_t*)0x7fff001fed0c = 0x19;
    *(uint8_t*)0x7fff001fed0b = 0xb0;
    *(uint8_t*)0x7fff001fed0a = 0x17;
    *(uint8_t*)0x7fff001fed09 = 0x7c;
    *(uint64_t*)0x7fff001fed08 = v10670;

    // 0x1814b9db4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10876;

    // 0x1814b9dff: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4571d11f0a7c1012;

    // 0x1814b9e13: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10985;

    // 0x1814b9e49: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x2b;
    *(uint8_t*)0x7fff001fed1e = 0xd1;
    *(uint8_t*)0x7fff001fed1d = 0x55;
    *(uint8_t*)0x7fff001fed1c = 0x98;
    *(uint8_t*)0x7fff001fed1b = 0x15;
    *(uint8_t*)0x7fff001fed1a = 0xea;
    *(uint8_t*)0x7fff001fed19 = 0xe5;
    *(uint64_t*)0x7fff001fed18 = v11060;

    // 0x1814b9e9f: mov ecx, edx
    *(bytes<0>*)<sym> = t607;

    // 0x1814b9ece: mov ecx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1814b9ef7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11272;

    // 0x1814b9f11: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t609;
    *(uint8_t*)0x7fff001fed26 = t610;
    *(uint8_t*)0x7fff001fed25 = t611;
    *(uint8_t*)0x7fff001fed24 = t612;
    *(uint8_t*)0x7fff001fed23 = t613;
    *(uint8_t*)0x7fff001fed22 = t614;
    *(uint8_t*)0x7fff001fed21 = t615;
    *(uint64_t*)0x7fff001fed20 = v11305;

    // 0x1814b9f1e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11323;

    // 0x1814b9f48: mov ecx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x1814b9f4d: movq xmm0, rbx
    *(bytes<0>*)<sym> = t617;

    // 0x1814b9f52: movq xmm1, r8
    *(bytes<0>*)<sym> = t618;

    // 0x1814b9f6e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t619;
    *(uint8_t*)0x7fff001fed2e = t620;
    *(uint8_t*)0x7fff001fed2d = t621;
    *(uint8_t*)0x7fff001fed2c = t622;
    *(uint8_t*)0x7fff001fed2b = t623;
    *(uint8_t*)0x7fff001fed2a = t624;
    *(uint8_t*)0x7fff001fed29 = t625;
    *(uint64_t*)0x7fff001fed28 = v11409;

    // 0x1814b9f75: punpcklqdq xmm1, xmm0
    *(bytes<0>*)<sym> = t626;

    // 0x1814b9f7c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t627;
    *(uint8_t*)0x7fff001fee2e = t627;

    // 0x1814b9fa2: mov ecx, edx
    *(bytes<0>*)<sym> = t628;

    // 0x1814b9fb5: movdqu xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001ff10f = t629;
    *(uint8_t*)0x7fff001ff10e = t630;
    *(uint8_t*)0x7fff001ff10d = t631;
    *(uint8_t*)0x7fff001ff10c = t632;
    *(uint8_t*)0x7fff001ff10b = t633;
    *(uint8_t*)0x7fff001ff10a = t634;
    *(uint8_t*)0x7fff001ff109 = t635;
    *(uint8_t*)0x7fff001ff108 = t636;
    *(uint8_t*)0x7fff001ff107 = t637;
    *(uint8_t*)0x7fff001ff106 = t638;
    *(uint8_t*)0x7fff001ff105 = t639;
    *(uint8_t*)0x7fff001ff104 = t640;
    *(uint8_t*)0x7fff001ff103 = t641;
    *(uint8_t*)0x7fff001ff102 = t642;
    *(uint8_t*)0x7fff001ff101 = t643;
    *(uint128_t*)0x7fff001ff100 = v11427;

    // 0x1814b9fc1: mov r8d, edi
    *(bytes<0>*)<sym> = t644;

    // 0x1814b9fdc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t645;
    *(uint8_t*)0x7fff001fed36 = t646;
    *(uint8_t*)0x7fff001fed35 = t647;
    *(uint8_t*)0x7fff001fed34 = t648;
    *(uint8_t*)0x7fff001fed33 = t649;
    *(uint8_t*)0x7fff001fed32 = t650;
    *(uint8_t*)0x7fff001fed31 = t651;
    *(uint64_t*)0x7fff001fed30 = v11548;

    // 0x1814b9fe6: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t652;

    // 0x1814ba009: mov ecx, edx
    *(bytes<0>*)<sym> = t653;

    // 0x1814ba01b: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v11110;

    // 0x1814ba025: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v11285;

    // 0x1814ba0ba: movzx ecx, r8b
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x1814ba0be: and ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t656;

    // 0x1814ba0c1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t657;
    *(uint8_t*)0x7fff001fede6 = t658;
    *(uint8_t*)0x7fff001fede5 = t659;
    *(uint8_t*)0x7fff001fede4 = t660;
    *(uint8_t*)0x7fff001fede3 = t661;
    *(uint8_t*)0x7fff001fede2 = t662;
    *(uint8_t*)0x7fff001fede1 = t663;
    *(uint64_t*)0x7fff001fede0 = v11832;

    // 0x1814ba0ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11885;

    // 0x1814ba102: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x58445e0869042c02;

    // 0x1814ba109: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814ba163: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2ba941591e32a8da;

    // 0x1814ba16a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12016;

    // 0x1814ba17e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11929;

    // 0x1814ba1bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf5a805e0aa9bf38;

    // 0x1814ba1c5: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1814ba1fa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x8;
    *(uint8_t*)0x7fff001fed46 = 0x7d;
    *(uint8_t*)0x7fff001fed45 = 0xed;
    *(uint8_t*)0x7fff001fed44 = 0xc2;
    *(uint8_t*)0x7fff001fed43 = 0xb9;
    *(uint8_t*)0x7fff001fed42 = 0x15;
    *(uint8_t*)0x7fff001fed41 = 0x4b;
    *(uint64_t*)0x7fff001fed40 = v12197;

    // 0x1814ba23d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12287;

    // 0x1814ba248: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t664;
    *(uint8_t*)0x7fff001fee0e = t665;
    *(uint8_t*)0x7fff001fee0d = t666;
    *(uint8_t*)0x7fff001fee0c = t667;
    *(uint8_t*)0x7fff001fee0b = t668;
    *(uint8_t*)0x7fff001fee0a = t669;
    *(uint8_t*)0x7fff001fee09 = t670;
    *(uint64_t*)0x7fff001fee08 = v12309;

    // 0x1814ba25d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xd5;
    *(uint8_t*)0x7fff001fedc6 = 0x4a;
    *(uint8_t*)0x7fff001fedc5 = 0x2;
    *(uint8_t*)0x7fff001fedc4 = 0x88;
    *(uint8_t*)0x7fff001fedc3 = 0x25;
    *(uint8_t*)0x7fff001fedc2 = 0x4b;
    *(uint8_t*)0x7fff001fedc1 = 0xc5;
    *(uint64_t*)0x7fff001fedc0 = v12332;

    // 0x1814ba275: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t671;
    *(uint8_t*)0x7fff001fedbe = t672;
    *(uint8_t*)0x7fff001fedbd = t673;
    *(uint8_t*)0x7fff001fedbc = t674;
    *(uint8_t*)0x7fff001fedbb = t675;
    *(uint8_t*)0x7fff001fedba = t676;
    *(uint8_t*)0x7fff001fedb9 = t677;
    *(uint64_t*)0x7fff001fedb8 = v12362;

    // 0x1814ba2e0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12472;

    // 0x1814ba2f8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t678;
    *(uint8_t*)0x7fff001fed96 = t679;
    *(uint8_t*)0x7fff001fed95 = t680;
    *(uint8_t*)0x7fff001fed94 = t681;
    *(uint8_t*)0x7fff001fed93 = t682;
    *(uint8_t*)0x7fff001fed92 = t683;
    *(uint8_t*)0x7fff001fed91 = t684;
    *(uint64_t*)0x7fff001fed90 = v12508;

    // 0x1814ba326: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t685;
    *(uint8_t*)0x7fff001fedce = t686;
    *(uint8_t*)0x7fff001fedcd = t687;
    *(uint8_t*)0x7fff001fedcc = t688;
    *(uint8_t*)0x7fff001fedcb = t689;
    *(uint8_t*)0x7fff001fedca = t690;
    *(uint8_t*)0x7fff001fedc9 = t691;
    *(uint64_t*)0x7fff001fedc8 = v12574;

    // 0x1814ba32a: shr edi, cl
    *(bytes<0>*)<sym> = t692;

    // 0x1814ba32c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t693;
    *(uint8_t*)0x7fff001fed5e = t694;
    *(uint8_t*)0x7fff001fed5d = t695;
    *(uint8_t*)0x7fff001fed5c = t696;
    *(uint8_t*)0x7fff001fed5b = t697;
    *(uint8_t*)0x7fff001fed5a = t698;
    *(uint8_t*)0x7fff001fed59 = t699;
    *(uint64_t*)0x7fff001fed58 = v12594;

    // 0x1814ba33b: imul eax, edx
    *(bytes<0>*)<sym> = t700;

    // 0x1814ba34d: and eax, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x1814ba407: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t702;
    *(uint8_t*)0x7fff001fedae = t703;
    *(uint8_t*)0x7fff001fedad = t704;
    *(uint8_t*)0x7fff001fedac = t705;
    *(uint8_t*)0x7fff001fedab = t706;
    *(uint8_t*)0x7fff001fedaa = t707;
    *(uint8_t*)0x7fff001feda9 = t708;
    *(uint64_t*)0x7fff001feda8 = v12861;

    // 0x1814ba497: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t709;
    *(uint8_t*)0x7fff001feda6 = t710;
    *(uint8_t*)0x7fff001feda5 = t711;
    *(uint8_t*)0x7fff001feda4 = t712;
    *(uint8_t*)0x7fff001feda3 = t713;
    *(uint8_t*)0x7fff001feda2 = t714;
    *(uint8_t*)0x7fff001feda1 = t715;
    *(uint64_t*)0x7fff001feda0 = v13061;

    // 0x1814ba543: mov eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t652;

    // 0x1814ba552: movzx eax, al
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x1814ba55c: and r15d, eax
    *(bytes<0>*)<sym> = t718;

    // 0x1814ba56b: or r15d, eax
    *(bytes<0>*)<sym> = t719;

    // 0x1814ba67a: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t720;
    *(uint8_t*)0x7fff001fee46 = t721;
    *(uint8_t*)0x7fff001fee45 = t722;
    *(uint8_t*)0x7fff001fee44 = t723;
    *(uint8_t*)0x7fff001fee43 = t724;
    *(uint8_t*)0x7fff001fee42 = t725;
    *(uint8_t*)0x7fff001fee41 = t726;
    *(uint64_t*)0x7fff001fee40 = v13687;

    // 0x1814ba684: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t727;
    *(uint8_t*)0x7fff001fee7e = t728;
    *(uint8_t*)0x7fff001fee7d = t729;
    *(uint8_t*)0x7fff001fee7c = t730;
    *(uint8_t*)0x7fff001fee7b = t731;
    *(uint8_t*)0x7fff001fee7a = t732;
    *(uint8_t*)0x7fff001fee79 = t733;
    *(uint64_t*)0x7fff001fee78 = v13700;

    // 0x1814ba68f: mov qword ptr [rax + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t734;
    *(uint8_t*)0x7fff001feebe = t735;
    *(uint8_t*)0x7fff001feebd = t736;
    *(uint8_t*)0x7fff001feebc = t737;
    *(uint8_t*)0x7fff001feebb = t738;
    *(uint8_t*)0x7fff001feeba = t739;
    *(uint8_t*)0x7fff001feeb9 = t740;
    *(uint64_t*)0x7fff001feeb8 = v13713;

    // 0x1814ba693: mov qword ptr [rax + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t741;
    *(uint8_t*)0x7fff001feec6 = t742;
    *(uint8_t*)0x7fff001feec5 = t743;
    *(uint8_t*)0x7fff001feec4 = t744;
    *(uint8_t*)0x7fff001feec3 = t745;
    *(uint8_t*)0x7fff001feec2 = t746;
    *(uint8_t*)0x7fff001feec1 = t747;
    *(uint64_t*)0x7fff001feec0 = v13209;

    // 0x1814ba69e: mov qword ptr [rax + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t748;
    *(uint8_t*)0x7fff001feee6 = t749;
    *(uint8_t*)0x7fff001feee5 = t750;
    *(uint8_t*)0x7fff001feee4 = t751;
    *(uint8_t*)0x7fff001feee3 = t752;
    *(uint8_t*)0x7fff001feee2 = t753;
    *(uint8_t*)0x7fff001feee1 = t754;
    *(uint64_t*)0x7fff001feee0 = v13737;

    // 0x1814ba6a5: mov qword ptr [rax + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t755;
    *(uint8_t*)0x7fff001feefe = t756;
    *(uint8_t*)0x7fff001feefd = t757;
    *(uint8_t*)0x7fff001feefc = t758;
    *(uint8_t*)0x7fff001feefb = t759;
    *(uint8_t*)0x7fff001feefa = t760;
    *(uint8_t*)0x7fff001feef9 = t761;
    *(uint64_t*)0x7fff001feef8 = v13267;

    // 0x1814ba6ac: mov qword ptr [rax + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t762;
    *(uint8_t*)0x7fff001fef8e = t763;
    *(uint8_t*)0x7fff001fef8d = t764;
    *(uint8_t*)0x7fff001fef8c = t765;
    *(uint8_t*)0x7fff001fef8b = t766;
    *(uint8_t*)0x7fff001fef8a = t767;
    *(uint8_t*)0x7fff001fef89 = t768;
    *(uint64_t*)0x7fff001fef88 = v13547;

    // 0x1814ba6b3: mov qword ptr [rax + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = t769;
    *(uint8_t*)0x7fff001fef86 = t770;
    *(uint8_t*)0x7fff001fef85 = t771;
    *(uint8_t*)0x7fff001fef84 = t772;
    *(uint8_t*)0x7fff001fef83 = t773;
    *(uint8_t*)0x7fff001fef82 = t774;
    *(uint8_t*)0x7fff001fef81 = t775;
    *(uint64_t*)0x7fff001fef80 = v13539;

    // 0x1814ba6ba: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t776;
    *(uint8_t*)0x7fff001fefb6 = t777;
    *(uint8_t*)0x7fff001fefb5 = t778;
    *(uint8_t*)0x7fff001fefb4 = t779;
    *(uint8_t*)0x7fff001fefb3 = t780;
    *(uint8_t*)0x7fff001fefb2 = t781;
    *(uint8_t*)0x7fff001fefb1 = t782;
    *(uint64_t*)0x7fff001fefb0 = v13618;

    // 0x1814ba6cb: movzx eax, cl
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x1814ba6e9: mov qword ptr [r10 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t785;
    *(uint8_t*)0x7fff001fefce = t786;
    *(uint8_t*)0x7fff001fefcd = t787;
    *(uint8_t*)0x7fff001fefcc = t788;
    *(uint8_t*)0x7fff001fefcb = t789;
    *(uint8_t*)0x7fff001fefca = t790;
    *(uint8_t*)0x7fff001fefc9 = t791;
    *(uint64_t*)0x7fff001fefc8 = v13845;

    // 0x1814ba6f0: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t792;
    *(uint8_t*)0x7fff001fefc6 = t793;
    *(uint8_t*)0x7fff001fefc5 = t794;
    *(uint8_t*)0x7fff001fefc4 = t795;
    *(uint8_t*)0x7fff001fefc3 = t796;
    *(uint8_t*)0x7fff001fefc2 = t797;
    *(uint8_t*)0x7fff001fefc1 = t798;
    *(uint64_t*)0x7fff001fefc0 = v13837;

    // 0x1814ba758: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13963;

    // 0x1803d8116: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1803d811b;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t799;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t800;

    // 0x1803d8123: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1803d8128;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t801;
    *(uint8_t*)0x7fff001feff6 = t802;
    *(uint8_t*)0x7fff001feff5 = t803;
    *(uint8_t*)0x7fff001feff4 = t804;
    *(uint8_t*)0x7fff001feff3 = t805;
    *(uint8_t*)0x7fff001feff2 = t806;
    *(uint8_t*)0x7fff001feff1 = t807;
    *(uint64_t*)0x7fff001feff0 = v14228;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t808;
    *(uint8_t*)0x7fff001fefee = t809;
    *(uint8_t*)0x7fff001fefed = t810;
    *(uint8_t*)0x7fff001fefec = t811;
    *(uint8_t*)0x7fff001fefeb = t812;
    *(uint8_t*)0x7fff001fefea = t813;
    *(uint8_t*)0x7fff001fefe9 = t814;
    *(uint64_t*)0x7fff001fefe8 = v14232;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v14242;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v14248;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t822;
    *(uint8_t*)0x7fff001fefd6 = t823;
    *(uint8_t*)0x7fff001fefd5 = t824;
    *(uint8_t*)0x7fff001fefd4 = t825;
    *(uint8_t*)0x7fff001fefd3 = t826;
    *(uint8_t*)0x7fff001fefd2 = t827;
    *(uint8_t*)0x7fff001fefd1 = t828;
    *(uint64_t*)0x7fff001fefd0 = v14206;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t829;
    *(uint8_t*)0x7fff001fefce = t830;
    *(uint8_t*)0x7fff001fefcd = t831;
    *(uint8_t*)0x7fff001fefcc = t832;
    *(uint8_t*)0x7fff001fefcb = t833;
    *(uint8_t*)0x7fff001fefca = t834;
    *(uint8_t*)0x7fff001fefc9 = t835;
    *(uint64_t*)0x7fff001fefc8 = v14240;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
